package main

import (
	"errors"
	"fmt"
	"os"
	"os/exec"
	"os/signal"
	"os/user"
	"path/filepath"
	"regexp"
	"strconv"
	"strings"
	"syscall"
)

const installer = "/usr/sbin/cs-install"

// inStudio: this is a running napp-it media-studio
func inStudio() bool {
	_, e1 := os.Stat(installer)
	_, e2 := os.Stat("/usr/share/cs-iso/version")
	return e1 == nil && e2 == nil
}

func isLive() bool { _, err := os.Stat("/run/live/medium"); return err == nil }

// liveMedium: what the live system was started from
func liveMedium() string {
	b, _ := exec.Command("findmnt", "-no", "SOURCE", "/run/live/medium").Output()
	if strings.HasPrefix(string(b), "/dev/sr") {
		return "cd"
	}
	return "usb"
}

const keyboardFile = "/etc/default/keyboard"

var layoutLine = regexp.MustCompile(`(?m)^XKBLAYOUT=.*$`)

// keyboard of the live system: the new password is typed with it, and the installation takes it over
func keyboard() string {
	b, _ := os.ReadFile(keyboardFile)
	return strings.Trim(strings.TrimPrefix(layoutLine.FindString(string(b)), "XKBLAYOUT="), "\"' ")
}

func setKeyboard(l string) error {
	if !isLive() || !regexp.MustCompile(`^[a-z]{2}$`).MatchString(l) {
		return errors.New("keyboard")
	}
	b, err := os.ReadFile(keyboardFile)
	if err != nil {
		return err
	}
	if err = os.WriteFile(keyboardFile, layoutLine.ReplaceAll(b, []byte(`XKBLAYOUT="`+l+`"`)), 0644); err != nil {
		return err
	}
	exec.Command("setupcon", "-k", "--force").Run() // text consoles
	u, err := user.LookupId("1000")
	if err != nil {
		return err
	}
	c := exec.Command("setxkbmap", l) // this desktop, at once
	c.Env = append(os.Environ(), "DISPLAY=:0", "XAUTHORITY="+u.HomeDir+"/.Xauthority")
	return c.Run()
}

type plan struct {
	kind, user, pwfile, copies string
	autologin                  bool
	disks                      []string
	file                       string
}

func query(kind, copies, what string) (string, error) {
	c := exec.Command(installer, "system", "--"+what)
	c.Env = append(os.Environ(), "CSI_KIND="+kind, "CSI_COPIES="+copies)
	var e strings.Builder
	c.Stderr = &e
	b, err := c.Output()
	if err != nil {
		return "", errors.New(strings.TrimSpace(e.String() + " " + err.Error()))
	}
	return strings.TrimSpace(string(b)), nil
}

// targets: disks on which the running system can be installed
func targets() ([]Disk, error) {
	s, err := query("backup", "", "targets")
	if err != nil {
		return nil, err
	}
	var r []Disk
	for _, l := range strings.Split(s, "\n") {
		f := strings.Split(l, "|")
		if len(f) == 6 {
			n, _ := strconv.ParseInt(f[1], 10, 64)
			d := Disk{Path: f[0], Name: filepath.Base(f[0]), Size: n, Bus: f[2], Model: f[3], Serial: f[4]}
			if f[5] != "" {
				d.Used = []string{f[5]}
			}
			r = append(r, d)
		}
	}
	return r, nil
}

// makeSystem: running system -> disk(s) or image file
func makeSystem(p plan, yes []string) error {
	if !inStudio() {
		return errors.New(t("das geht nur in einem laufenden napp-it media-studio", "this works only in a running napp-it media-studio"))
	}
	if p.kind != "backup" && p.kind != "master" {
		return errors.New("--kind=backup|master")
	}
	if p.file != "" {
		return makeImage(p)
	}
	l, err := targets()
	if err != nil {
		return err
	}
	var ds []Disk
	for _, n := range p.disks {
		i := len(ds)
		for _, d := range l {
			if d.Name == n || d.Path == n {
				ds = append(ds, d)
			}
		}
		if len(ds) == i {
			return fmt.Errorf(t("%s ist keine freie Platte", "%s is not a free disk"), n)
		}
	}
	if len(ds) == 0 || len(ds) > 2 {
		return errors.New(t("eine Platte wählen, für einen Mirror zwei", "choose one disk, two for a mirror"))
	}
	if err := confirm(ds, yes); err != nil {
		return err
	}
	var paths []string
	for _, d := range ds {
		openMounts(d.Path)
		paths = append(paths, d.Path)
	}
	return install(p, strings.Join(paths, " "), false)
}

// openMounts: partitions mounted by the desktop are unmounted
func openMounts(disk string) {
	n := filepath.Base(disk)
	ids := map[string]bool{readLine("/sys/block", n, "dev"): true}
	parts, _ := filepath.Glob("/sys/block/" + n + "/" + n + "*/dev")
	for _, p := range parts {
		ids[readLine(p)] = true
	}
	for _, m := range mounts() {
		if ids[m.dev] && auto(m.dir) {
			syscall.Unmount(m.dir, 0)
		}
	}
}

func install(p plan, disks string, image bool) error {
	c := exec.Command(installer, "system", "--batch")
	c.Env = append(os.Environ(), "CSI_DISKS="+disks, "CSI_KIND="+p.kind, "CSI_USER="+p.user, "CSI_PWFILE="+p.pwfile, "CSI_COPIES="+p.copies, "TERM=dumb")
	if p.autologin {
		c.Env = append(c.Env, "CSI_AUTOLOGIN=1")
	}
	if image {
		c.Env = append(c.Env, "CSI_IMAGE=1")
	}
	c.Stdout, c.Stderr = os.Stdout, os.Stderr
	// stop: only cs-install gets the signal and cleans up, this program waits for it
	sig := make(chan os.Signal, 1)
	signal.Notify(sig, os.Interrupt, syscall.SIGTERM)
	defer signal.Stop(sig)
	c.SysProcAttr = &syscall.SysProcAttr{Setpgid: true}
	if err := c.Start(); err != nil {
		return err
	}
	go func() {
		if _, ok := <-sig; ok {
			syscall.Kill(-c.Process.Pid, syscall.SIGTERM)
		}
	}()
	if err := c.Wait(); err != nil {
		return fmt.Errorf("cs-install: %w", err)
	}
	return nil
}

// askUser: new user for the copy, the password is typed without echo
func askUser(p *plan) error {
	fmt.Println(t("admin ist in Debian ein normaler Benutzer, kein root. Fuer root-Zugriff per SSH (PuTTY, WinSCP) gibt es root, sein Passwort fragt der erste Start.", "In Debian admin is an ordinary user, not root. For root access over SSH (PuTTY, WinSCP) there is root, the first start asks for its password."))
	if p.user = ask("Benutzer, Enter = admin (ein Passwort auch fuer napp-it cs und cs-team): ", "User, Enter = admin (one password also for napp-it cs and cs-team): "); p.user == "" {
		p.user = "admin"
	}
	hidden := func(d, e string) string {
		stty := func(a string) { c := exec.Command("stty", a); c.Stdin = os.Stdin; c.Run() }
		stty("-echo")
		defer func() { stty("echo"); fmt.Println() }()
		return ask(d, e)
	}
	a := hidden("Passwort (ab 8 Zeichen): ", "Password (8 characters or more): ")
	if err := checkPassword(a); err != nil {
		return err
	}
	if a != hidden("Wiederholen: ", "Repeat: ") {
		return errors.New(t("die Passwörter sind verschieden", "the passwords are different"))
	}
	f, err := os.CreateTemp(privateDir(), "imager-")
	if err != nil {
		return err
	}
	defer f.Close()
	p.pwfile = f.Name()
	p.autologin = strings.HasPrefix(strings.ToLower(ask("Beim Start automatisch anmelden? [j/N]: ", "Sign in automatically at the start? [y/N]: ")), t("j", "y"))
	_, err = fmt.Fprintln(f, a)
	return err
}

func freeSpace(dir string) int64 {
	var s syscall.Statfs_t
	if syscall.Statfs(dir, &s) != nil {
		return 0
	}
	return int64(s.Bavail) * int64(s.Bsize)
}

// makeImage: a sparse file as small as possible is the disk for cs-install, then it is compressed
func makeImage(p plan) error {
	file := p.file
	if !strings.HasSuffix(file, ".img.gz") { // cs-install never copies files with this name
		file = strings.TrimSuffix(strings.TrimSuffix(file, ".gz"), ".img") + ".img.gz"
	}
	if _, err := os.Stat(file); err == nil {
		return fmt.Errorf(t("%s gibt es schon", "%s exists already"), file)
	}
	fmt.Println(t("Größe wird ermittelt ...", "Checking the size ..."))
	s, err := query(p.kind, p.copies, "need")
	if err != nil {
		return err
	}
	mb, err := strconv.ParseInt(s, 10, 64)
	if err != nil {
		return err
	}
	mb += mb/10 + 300
	dir := filepath.Dir(file)
	if f := freeSpace(dir); f < mb<<20 {
		return fmt.Errorf(t("zu wenig Platz in %s: frei %s, nötig sind bis zu %s", "not enough space in %s: free %s, up to %s needed"), dir, size(f), size(mb<<20))
	}
	raw := file + ".raw"
	f, err := os.OpenFile(raw, os.O_CREATE|os.O_EXCL|os.O_RDWR, 0o600)
	if err != nil {
		return err
	}
	defer os.Remove(raw)
	defer f.Close()
	if err := f.Truncate(mb << 20); err != nil {
		return err
	}
	b, err := exec.Command("losetup", "-fP", "--show", raw).Output()
	if err != nil {
		return fmt.Errorf("losetup: %w", err)
	}
	loop := strings.TrimSpace(string(b))
	err = install(p, loop, true)
	exec.Command("udevadm", "settle").Run()
	if e := exec.Command("losetup", "-d", loop).Run(); err == nil && e != nil {
		err = fmt.Errorf("losetup -d: %w", e)
	}
	if err != nil {
		return err
	}
	return packTo(f, mb<<20, file)
}

func init() {
	// language of the desktop also with sudo
	if os.Getenv("LANG") == "" {
		for _, l := range strings.Split(readLine("/etc/default/locale"), "\n") {
			if v, ok := strings.CutPrefix(l, "LANG="); ok {
				os.Setenv("LANG", strings.Trim(v, `"`))
			}
		}
	}
}
