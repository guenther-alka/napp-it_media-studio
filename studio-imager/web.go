package main

import (
	"bufio"
	"crypto/rand"
	"crypto/subtle"
	"embed"
	"encoding/hex"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"io/fs"
	"net"
	"net/http"
	"os"
	"os/exec"
	"path/filepath"
	"regexp"
	"sort"
	"strconv"
	"strings"
	"sync"
	"time"
)

// The window: a small web server only for this computer, with a random key in the address. Every job is this program again
// as a child process with the same commands as in the terminal, the server only shows its output.

//go:embed web
var webFiles embed.FS

type job struct {
	sync.Mutex
	Title   string   `json:"title"`
	Running bool     `json:"running"`
	Percent int      `json:"percent"` // -1: not known
	Line    string   `json:"line"`
	Log     []string `json:"log"`
	Error   string   `json:"error"`
	Done    bool     `json:"done"`
	Restart string   `json:"restart"` // installation from the live system: its medium, cd or usb
	cmd     *exec.Cmd
	stopped bool
}

var percent = regexp.MustCompile(`(^|\s)(\d{1,3})%`)

func (j *job) output(s string) {
	s = strings.TrimSpace(s)
	if s == "" {
		return
	}
	j.Lock()
	defer j.Unlock()
	if m := percent.FindStringSubmatch(s); m != nil {
		j.Percent, _ = strconv.Atoi(m[2])
		j.Line = strings.Join(strings.Fields(s), " ")
		return
	}
	j.Percent, j.Line = -1, s
	if j.Log = append(j.Log, s); len(j.Log) > 300 {
		j.Log = j.Log[100:]
	}
}

// lines: ends with \n or \r (progress)
func lines(b []byte, eof bool) (int, []byte, error) {
	for i, c := range b {
		if c == '\n' || c == '\r' {
			return i + 1, b[:i], nil
		}
	}
	if eof && len(b) > 0 {
		return len(b), b, nil
	}
	return 0, nil, nil
}

var ansi = regexp.MustCompile("\x1b(\\[[0-9;?]*[A-Za-z]|\\(B)")

func (j *job) start(title string, args ...string) error {
	j.Lock()
	defer j.Unlock()
	if j.Running {
		return errors.New(t("es läuft schon eine Aufgabe", "a job is running already"))
	}
	self, err := os.Executable()
	if err != nil {
		return err
	}
	c := exec.Command(self, args...)
	c.Env = append(os.Environ(), "STUDIO_IMAGER_LANG="+t("de", "en"))
	r, w := io.Pipe()
	c.Stdout, c.Stderr = w, w
	background(c)
	if err := c.Start(); err != nil {
		return err
	}
	j.Title, j.Running, j.Percent, j.Line, j.Log, j.Error, j.Done, j.cmd, j.stopped = title, true, -1, "", nil, "", false, c, false
	read := make(chan struct{})
	go func() {
		s := bufio.NewScanner(r)
		s.Buffer(make([]byte, 64<<10), 1<<20)
		s.Split(lines)
		for s.Scan() {
			j.output(ansi.ReplaceAllString(s.Text(), ""))
		}
		io.Copy(io.Discard, r)
		close(read)
	}()
	go func() {
		err := c.Wait()
		w.Close()
		<-read
		j.Lock()
		defer j.Unlock()
		j.Running, j.Done = false, err == nil
		if err != nil {
			j.Error = t("nicht fertig, siehe Protokoll", "not finished, see the log")
			if j.stopped {
				j.Error = t("abgebrochen", "stopped")
			} else if n := len(j.Log); n > 0 {
				j.Error = j.Log[n-1]
			}
		} else {
			j.Percent = 100
		}
	}()
	return nil
}

func (j *job) stop() {
	j.Lock()
	defer j.Unlock()
	if j.Running {
		j.stopped = true
		interrupt(j.cmd)
	}
}

type entry struct {
	Name string `json:"name"`
	Dir  bool   `json:"dir"`
	Size string `json:"size"`
}

var imageName = regexp.MustCompile(`(?i)\.(iso|img|usb)(\.gz)?$`)

// browse: folders and image files of a folder
func browse(dir string) (string, []entry, error) {
	if dir == "" {
		dir = startDir()
	}
	dir, err := filepath.Abs(dir)
	if err != nil {
		return "", nil, err
	}
	l, err := os.ReadDir(dir)
	if err != nil {
		return dir, nil, err
	}
	r := []entry{}
	for _, e := range l {
		if strings.HasPrefix(e.Name(), ".") || strings.HasPrefix(e.Name(), "$") {
			continue
		}
		st, err := os.Stat(filepath.Join(dir, e.Name()))
		if err != nil {
			continue
		}
		if st.IsDir() {
			r = append(r, entry{Name: e.Name(), Dir: true})
		} else if st.Mode().IsRegular() && imageName.MatchString(e.Name()) {
			r = append(r, entry{Name: e.Name(), Size: size(st.Size())})
		}
	}
	sort.SliceStable(r, func(a, b int) bool { return r[a].Dir && !r[b].Dir })
	return dir, r, nil
}

// zfsState: ok, build, package, secureboot, error; set by cs-zfs-setup at the start
func zfsState() string {
	b, _ := os.ReadFile("/run/cs-iso/zfs.state")
	return strings.TrimSpace(string(b))
}

// zfsProgress: percent and seconds left (-1: not known yet) while cs-zfs-setup builds the module
func zfsProgress() (p, left int) {
	b, _ := os.ReadFile("/run/cs-iso/zfs.progress")
	if n, _ := fmt.Sscan(string(b), &p, &left); n != 2 {
		return 0, -1
	}
	return p, left
}

type request struct {
	Action    string   `json:"action"` // make, write, save, download
	Kind      string   `json:"kind"`
	Copies    bool     `json:"copies"`
	Disks     []string `json:"disks"` // name:serial, as shown in the list
	File      string   `json:"file"`
	Dir       string   `json:"dir"`
	User      string   `json:"user"`
	Password  string   `json:"password"`
	Autologin bool     `json:"autologin"`
	Confirm   string   `json:"confirm"`
}

// arguments for the child process; nothing is run by a shell
func (q request) args() (string, []string, error) {
	var names, yes []string
	for _, d := range q.Disks {
		n, _, _ := strings.Cut(d, ":")
		if n == "" || strings.HasPrefix(n, "-") {
			return "", nil, errors.New("disk")
		}
		names, yes = append(names, n), append(yes, "--yes="+d)
	}
	overwrite := len(names) > 0 && q.Action != "save"
	if overwrite && strings.Join(strings.Fields(q.Confirm), " ") != strings.Join(names, " ") {
		return "", nil, errors.New(t("nicht bestätigt", "not confirmed"))
	}
	if q.File != "" && !filepath.IsAbs(q.File) {
		return "", nil, errors.New(t("bitte einen vollständigen Pfad angeben", "please enter a full path"))
	}
	switch q.Action {
	case "download":
		return t("Neuestes Image laden", "Load the newest image"), []string{"download", q.Dir}, nil
	case "write":
		if q.File == "" || len(names) == 0 {
			return "", nil, errors.New(t("Image und Ziel wählen", "choose image and target"))
		}
		return t("Image schreiben", "Write image"), append(append([]string{"write"}, yes...), append([]string{q.File}, names...)...), nil
	case "save":
		if q.File == "" || len(names) != 1 {
			return "", nil, errors.New(t("einen Stick und die Datei wählen", "choose one stick and the file"))
		}
		return t("Image vom Stick erstellen", "Make an image of the stick"), []string{"save", names[0], q.File}, nil
	case "make":
		a := []string{"make", "--kind=" + q.Kind}
		if q.Copies {
			a = append(a, "--copies=2")
		}
		if len(names) == 0 && q.File == "" {
			return "", nil, errors.New(t("Ziel wählen", "choose the target"))
		}
		if len(names) > 0 {
			a = append(append(a, yes...), "--to="+strings.Join(names, ","))
		} else {
			a = append(a, "--to="+q.File)
		}
		if q.User != "" {
			if err := checkPassword(q.Password); err != nil {
				return "", nil, err
			}
			f, err := os.CreateTemp(privateDir(), "imager-")
			if err != nil {
				return "", nil, err
			}
			fmt.Fprintln(f, q.Password)
			f.Close()
			a = append(a, "--user="+q.User, "--pwfile="+f.Name())
			if q.Autologin {
				a = append(a, "--autologin")
			}
		}
		title := t("System-Backup erstellen", "Make a system backup")
		if q.Kind == "master" {
			title = t("Master erstellen", "Make a master")
		} else if isLive() {
			title = t("System installieren", "Install the system")
		}
		return title, a, nil
	}
	return "", nil, errors.New("action")
}

func diskJSON(l []Disk) []map[string]any {
	r := []map[string]any{}
	for _, d := range l {
		r = append(r, map[string]any{"id": d.Name + ":" + d.Serial, "name": d.Name, "model": d.Model, "serial": d.Serial, "size": size(d.Size), "bytes": d.Size, "usb": d.Bus == "usb", "used": strings.Join(d.Used, " ")})
	}
	return r
}

// serve: ready gets the address; ends when alive is closed and no job is running
func serve(ready func(url string), alive <-chan struct{}) error {
	k := make([]byte, 24)
	if _, err := rand.Read(k); err != nil {
		return err
	}
	key := hex.EncodeToString(k)
	l, err := net.Listen("tcp4", "127.0.0.1:0")
	if err != nil {
		return err
	}
	host := l.Addr().String()
	j := &job{}
	sub, _ := fs.Sub(webFiles, "web")
	files := http.FileServer(http.FS(sub))
	reply := func(w http.ResponseWriter, v any, err error) {
		w.Header().Set("Content-Type", "application/json")
		if err != nil {
			w.WriteHeader(400)
			v = map[string]string{"error": err.Error()}
		}
		json.NewEncoder(w).Encode(v)
	}
	api := http.NewServeMux()
	api.HandleFunc("GET /api/info", func(w http.ResponseWriter, r *http.Request) {
		p, left := zfsProgress()
		reply(w, map[string]any{"zfsPct": p, "zfsLeft": left, "version": version, "de": de, "studio": inStudio(), "live": isLive(), "kbd": keyboard(), "zfs": zfsState(), "dir": startDir()}, nil)
	})
	api.HandleFunc("GET /api/disks", func(w http.ResponseWriter, r *http.Request) {
		var l []Disk
		var err error
		if r.FormValue("make") != "" {
			l, err = targets()
		} else if r.FormValue("write") != "" {
			l, err = writable()
		} else {
			l, err = listDisks()
		}
		reply(w, diskJSON(l), err)
	})
	api.HandleFunc("GET /api/files", func(w http.ResponseWriter, r *http.Request) {
		d, l, err := browse(r.FormValue("dir"))
		reply(w, map[string]any{"dir": d, "parent": filepath.Dir(d), "sep": string(filepath.Separator), "entries": l, "roots": roots()}, err)
	})
	api.HandleFunc("GET /api/job", func(w http.ResponseWriter, r *http.Request) {
		j.Lock()
		defer j.Unlock()
		reply(w, j, nil)
	})
	api.HandleFunc("POST /api/start", func(w http.ResponseWriter, r *http.Request) {
		var q request
		err := json.NewDecoder(io.LimitReader(r.Body, 64<<10)).Decode(&q)
		var title string
		var a []string
		if err == nil {
			title, a, err = q.args()
		}
		if err == nil {
			err = j.start(title, a...)
		}
		if err == nil {
			j.Lock()
			if j.Restart = ""; q.Action == "make" && len(q.Disks) > 0 && isLive() {
				j.Restart = liveMedium()
			}
			j.Unlock()
		}
		reply(w, map[string]bool{"ok": true}, err)
	})
	api.HandleFunc("POST /api/keyboard", func(w http.ResponseWriter, r *http.Request) {
		var q struct {
			Layout string `json:"layout"`
		}
		err := json.NewDecoder(io.LimitReader(r.Body, 1024)).Decode(&q)
		if err == nil {
			err = setKeyboard(q.Layout)
		}
		reply(w, map[string]bool{"ok": true}, err)
	})
	api.HandleFunc("POST /api/restart", func(w http.ResponseWriter, r *http.Request) {
		j.Lock()
		ok := j.Done && j.Restart != ""
		j.Unlock()
		if !ok {
			reply(w, nil, errors.New("restart"))
			return
		}
		reply(w, map[string]bool{"ok": true}, exec.Command("systemctl", "reboot").Run())
	})
	api.HandleFunc("POST /api/stop", func(w http.ResponseWriter, r *http.Request) { j.stop(); reply(w, map[string]bool{"ok": true}, nil) })
	s := &http.Server{ReadHeaderTimeout: 5 * time.Second, ReadTimeout: 10 * time.Second, IdleTimeout: time.Minute, MaxHeaderBytes: 16384}
	s.Handler = http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		h := w.Header()
		h.Set("Cache-Control", "no-store")
		h.Set("Content-Security-Policy", "default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'")
		h.Set("X-Content-Type-Options", "nosniff")
		h.Set("Referrer-Policy", "no-referrer")
		if r.Host != host {
			http.Error(w, "only for this computer", http.StatusForbidden)
			return
		}
		if !strings.HasPrefix(r.URL.Path, "/api/") { // page without data; the key is behind # and never sent
			files.ServeHTTP(w, r)
			return
		}
		if subtle.ConstantTimeCompare([]byte(r.Header.Get("X-Key")), []byte(key)) != 1 {
			http.Error(w, "key", http.StatusForbidden)
			return
		}
		api.ServeHTTP(w, r)
	})
	go func() {
		<-alive
		for {
			j.Lock()
			run := j.Running
			j.Unlock()
			if !run {
				os.Exit(0)
			}
			time.Sleep(time.Second)
		}
	}()
	ready("http://" + host + "/#" + key)
	return s.Serve(l)
}
