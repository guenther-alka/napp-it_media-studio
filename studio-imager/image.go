package main

import (
	"bufio"
	"compress/gzip"
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"net/http"
	"os"
	"path/filepath"
	"regexp"
	"strconv"
	"strings"
	"time"
)

const releaseURL = "https://api.github.com/repos/guenther-alka/napp-it_media-studio/releases/latest"

func now() time.Time { return time.Now() }

// progress: one line, at most two times per second
type progress struct {
	what        string
	total, done int64
	start, last time.Time
}

func newProgress(what string, total int64) *progress {
	return &progress{what: what, total: total, start: time.Now()}
}

func (p *progress) add(n int64) {
	p.done += n
	if time.Since(p.last) >= 500*time.Millisecond {
		p.last = time.Now()
		p.print()
	}
}

func (p *progress) Write(b []byte) (int, error) { p.add(int64(len(b))); return len(b), nil }

func (p *progress) print() {
	s := time.Since(p.start).Seconds()
	v := float64(p.done) / (s + 0.001)
	x := fmt.Sprintf("%s  %s", p.what, size(p.done))
	if p.total > 0 {
		x = fmt.Sprintf("%s %3d%%  %s / %s", p.what, p.done*100/p.total, size(p.done), size(p.total))
	}
	x += fmt.Sprintf("  %.0f MB/s", v/1e6)
	if p.total > p.done && s > 3 && v > 0 {
		x += t("  noch ", "  left ") + (time.Duration(float64(p.total-p.done)/v) * time.Second).String()
	}
	fmt.Printf("\r%-78s", x)
}

func (p *progress) end() {
	p.print()
	fmt.Println()
}

// source: an image, plain or .gz; n = size of the content, 0 if it is not known
type source struct {
	io.Reader
	f *os.File
	n int64
}

func (s *source) Close() error { return s.f.Close() }

func openImage(name string) (*source, error) {
	f, err := os.Open(name)
	if err != nil {
		return nil, err
	}
	st, err := f.Stat()
	if err != nil || !st.Mode().IsRegular() {
		f.Close()
		return nil, fmt.Errorf(t("%s ist keine Image-Datei", "%s is not an image file"), name)
	}
	s := &source{f: f, n: st.Size(), Reader: f}
	var magic [2]byte
	f.ReadAt(magic[:], 0)
	if magic == [2]byte{0x1f, 0x8b} {
		z, err := gzip.NewReader(bufio.NewReaderSize(f, 1<<20))
		if err != nil {
			f.Close()
			return nil, err
		}
		s.Reader, s.n = z, 0
		if v, ok := strings.CutPrefix(z.Comment, "studio-imager size="); ok { // written by save
			s.n, _ = strconv.ParseInt(v, 10, 64)
		}
	}
	return s, nil
}

// checkBoot: the first sector of an image that a PC can start has the signature 55 AA
func checkBoot(b []byte) error {
	if len(b) < 512 || b[510] != 0x55 || b[511] != 0xAA {
		return errors.New(t("die Datei ist kein bootfähiges Image (Signatur fehlt)", "the file is not a bootable image (signature missing)"))
	}
	return nil
}

type asset struct {
	Name   string `json:"name"`
	URL    string `json:"browser_download_url"`
	Digest string `json:"digest"`
	Size   int64  `json:"size"`
}

// newest: the .iso file of the release and its SHA256
func newest(url string) (asset, string, error) {
	var r struct {
		Assets []asset `json:"assets"`
	}
	c := &http.Client{Timeout: 60 * time.Second}
	resp, err := c.Get(url)
	if err != nil {
		return asset{}, "", err
	}
	defer resp.Body.Close()
	if resp.StatusCode != 200 {
		return asset{}, "", fmt.Errorf("GitHub: %s", resp.Status)
	}
	if err := json.NewDecoder(io.LimitReader(resp.Body, 8<<20)).Decode(&r); err != nil {
		return asset{}, "", err
	}
	re := regexp.MustCompile(`^media-studio-[0-9A-Za-z._-]+\.iso$`)
	for _, a := range r.Assets {
		h := strings.TrimPrefix(a.Digest, "sha256:")
		if re.MatchString(a.Name) && len(h) == 64 {
			return a, strings.ToLower(h), nil
		}
	}
	return asset{}, "", errors.New(t("im neuesten Release fehlt das Image oder seine Prüfsumme", "the newest release has no image or no checksum"))
}

func fileSum(name string) (string, error) {
	f, err := os.Open(name)
	if err != nil {
		return "", err
	}
	defer f.Close()
	st, err := f.Stat()
	if err != nil {
		return "", err
	}
	h := sha256.New()
	p := newProgress(t("Prüfe ", "Check "), st.Size())
	_, err = io.CopyBuffer(io.MultiWriter(h, p), f, make([]byte, 1<<20))
	p.end()
	return hex.EncodeToString(h.Sum(nil)), err
}

// download: newest image from GitHub, checked with SHA256; an interrupted download goes on where it stopped
func download(dir string) (string, error) { return downloadFrom(releaseURL, dir) }

func downloadFrom(url, dir string) (string, error) {
	a, sum, err := newest(url)
	if err != nil {
		return "", err
	}
	name := filepath.Join(dir, a.Name)
	fmt.Printf("%s  %s\n", a.Name, size(a.Size))
	if st, err := os.Stat(name); err == nil && st.Size() == a.Size {
		if h, err := fileSum(name); err == nil && h == sum {
			say("Schon vorhanden, die Prüfsumme stimmt.", "Already there, the checksum is right.")
			return name, nil
		}
	}
	part := name + ".part"
	f, err := os.OpenFile(part, os.O_CREATE|os.O_RDWR, 0o644)
	if err != nil {
		return "", err
	}
	defer f.Close()
	for try := 0; ; try++ {
		if err = fetch(a, f); err == nil {
			break
		}
		if try == 4 {
			return "", fmt.Errorf(t("Laden abgebrochen, beim nächsten Mal geht es dort weiter: %w", "download stopped, next time it goes on from there: %w"), err)
		}
		time.Sleep(3 * time.Second)
	}
	if err := f.Close(); err != nil {
		return "", err
	}
	h, err := fileSum(part)
	if err != nil {
		return "", err
	}
	if h != sum {
		os.Remove(part)
		return "", errors.New(t("die Prüfsumme stimmt nicht, die Datei wurde gelöscht", "wrong checksum, the file was deleted"))
	}
	os.Remove(name)
	if err := os.Rename(part, name); err != nil {
		return "", err
	}
	say("Die Prüfsumme stimmt: "+name, "The checksum is right: "+name)
	return name, nil
}

func fetch(a asset, f *os.File) error {
	pos, err := f.Seek(0, io.SeekEnd)
	if err != nil {
		return err
	}
	if pos == a.Size {
		return nil
	}
	if pos > a.Size {
		pos = 0
	}
	req, err := http.NewRequest("GET", a.URL, nil)
	if err != nil {
		return err
	}
	if pos > 0 {
		req.Header.Set("Range", fmt.Sprintf("bytes=%d-", pos))
	}
	resp, err := http.DefaultClient.Do(req)
	if err != nil {
		return err
	}
	defer resp.Body.Close()
	switch resp.StatusCode {
	case 200:
		pos = 0
	case 206:
	default:
		return errors.New(resp.Status)
	}
	if err := f.Truncate(pos); err != nil {
		return err
	}
	if _, err := f.Seek(pos, io.SeekStart); err != nil {
		return err
	}
	p := newProgress(t("Lade  ", "Load  "), a.Size-pos)
	n, err := io.CopyBuffer(io.MultiWriter(f, p), io.LimitReader(resp.Body, a.Size-pos), make([]byte, 1<<20))
	p.end()
	if err == nil && pos+n != a.Size {
		err = io.ErrUnexpectedEOF
	}
	return err
}
