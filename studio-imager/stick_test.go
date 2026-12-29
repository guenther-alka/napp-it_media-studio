package main

import (
	"bytes"
	"compress/gzip"
	"crypto/sha256"
	"encoding/hex"
	"errors"
	"fmt"
	"io"
	"math/rand"
	"net/http"
	"net/http/httptest"
	"os"
	"path/filepath"
	"testing"
)

// memDev: a disk in memory; bad = reads back one wrong byte there, fail = write error from this position on
type memDev struct {
	b         []byte
	bad, fail int64
}

func (m *memDev) ReadAt(p []byte, off int64) (int, error) {
	n := copy(p, m.b[off:])
	if m.bad > 0 && m.bad >= off && m.bad < off+int64(n) {
		p[m.bad-off] ^= 1
	}
	return n, nil
}
func (m *memDev) WriteAt(p []byte, off int64) (int, error) {
	if off%sector != 0 || len(p)%sector != 0 {
		return 0, fmt.Errorf("not aligned: %d %d", off, len(p))
	}
	if m.fail > 0 && off+int64(len(p)) > m.fail && off < int64(len(m.b))-head {
		return 0, errors.New("write error")
	}
	return copy(m.b[off:], p), nil
}
func (m *memDev) flush() error { return nil }
func (m *memDev) Close() error { return nil }

func image(n int) []byte {
	b := make([]byte, n)
	rand.New(rand.NewSource(1)).Read(b)
	b[510], b[511] = 0x55, 0xAA
	return b
}

func disk(n int) *memDev { return &memDev{b: bytes.Repeat([]byte{0xEE}, n)} }

func run(t *testing.T, img []byte, r io.Reader, m ...*memDev) []error {
	t.Helper()
	first := make([]byte, chunk)
	n, err := readFull(r, first)
	if err != nil && err != io.EOF {
		t.Fatal(err)
	}
	var devs []dev
	var ds []Disk
	for i, x := range m {
		devs, ds = append(devs, x), append(ds, Disk{Name: fmt.Sprint(i), Size: int64(len(x.b))})
	}
	return writeAll(r, first[:n], err == io.EOF, int64(len(img)), devs, ds)
}

func TestWrite(t *testing.T) {
	for _, n := range []int{head, chunk, chunk + 512, 3 * chunk, 5*chunk + 4096 + 512, 9*chunk + 7} {
		img := image(n)
		a, b := disk(12*chunk), disk(11*chunk)
		for i, e := range run(t, img, bytes.NewReader(img), a, b) {
			if e != nil {
				t.Fatal(n, i, e)
			}
		}
		if !bytes.Equal(a.b[:n], img) || !bytes.Equal(b.b[:n], img) {
			t.Fatal(n, "content")
		}
		if !bytes.Equal(a.b[len(a.b)-head:], make([]byte, head)) {
			t.Fatal(n, "end not cleared")
		}
	}
}

func TestWriteErrors(t *testing.T) {
	img := image(6 * chunk)
	good, bad, broken, small := disk(8*chunk), disk(8*chunk), disk(8*chunk), disk(5*chunk)
	bad.bad, broken.fail = 3*chunk+77, 2*chunk
	e := run(t, img, bytes.NewReader(img), good, bad, broken, small)
	if e[0] != nil || e[1] == nil || e[2] == nil || e[3] == nil {
		t.Fatal(e)
	}
	if !bytes.Equal(good.b[:len(img)], img) {
		t.Fatal("good disk")
	}
	for i, m := range []*memDev{bad, broken, small} { // never bootable
		if m.b[510] != 0 || m.b[511] != 0 {
			t.Fatal(i, "start sector written")
		}
	}
}

func TestTruncatedGzip(t *testing.T) {
	img := image(6 * chunk)
	var z bytes.Buffer
	w := gzip.NewWriter(&z)
	w.Write(img)
	w.Close()
	r, _ := gzip.NewReader(bytes.NewReader(z.Bytes()[:z.Len()-chunk]))
	m := disk(8 * chunk)
	if e := run(t, img, r, m); e[0] == nil || m.b[511] != 0 {
		t.Fatal("truncated image accepted")
	}
}

func TestBoot(t *testing.T) {
	if checkBoot(image(head)) != nil || checkBoot(make([]byte, head)) == nil || checkBoot(nil) == nil {
		t.Fatal()
	}
}

func TestSaveAndOpen(t *testing.T) {
	img := image(3*chunk + head)
	f := filepath.Join(t.TempDir(), "x.img.gz")
	o, _ := os.Create(f)
	sum, err := saveTo(bytes.NewReader(img), int64(len(img)), o)
	o.Close()
	if err != nil {
		t.Fatal(err)
	}
	s, err := openImage(f)
	if err != nil || s.n != int64(len(img)) {
		t.Fatal(err, s.n)
	}
	b, err := io.ReadAll(s)
	s.Close()
	h := sha256.Sum256(b)
	if err != nil || !bytes.Equal(b, img) || !bytes.Equal(h[:], sum) {
		t.Fatal("content", err)
	}
}

func TestLayout(t *testing.T) {
	b := image(8 << 20)
	clear(b[446:510])
	b[446+4], b[446+12] = 0xEE, 1
	if n := layout(bytes.NewReader(b), int64(len(b))); n != int64(len(b)) {
		t.Fatal("GPT", n)
	}
	clear(b[446:510]) // ISO: type 0, sectors 64 to 6000
	b[446+8], b[446+12], b[446+13] = 64, 0x30, 0x17
	if n := layout(bytes.NewReader(b), int64(len(b))); n != 3<<20 {
		t.Fatal("ISO", n)
	}
}

func TestDownload(t *testing.T) {
	img := image(2*chunk + 5)
	h := sha256.Sum256(img)
	sum, cut := hex.EncodeToString(h[:]), true
	var srv *httptest.Server
	srv = httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.URL.Path == "/api" {
			fmt.Fprintf(w, `{"assets":[{"name":"studio-imager-linux-amd64","size":1,"digest":"sha256:%s"},{"name":"media-studio-1.iso","size":%d,"digest":"sha256:%s","browser_download_url":"%s/f"}]}`, sum, len(img), sum, srv.URL)
			return
		}
		var from int
		fmt.Sscanf(r.Header.Get("Range"), "bytes=%d-", &from)
		w.Header().Set("Content-Length", fmt.Sprint(len(img)-from))
		if from > 0 {
			w.WriteHeader(206)
		}
		if cut { // the connection ends in the middle
			cut = false
			w.Write(img[from : from+chunk])
			return
		}
		w.Write(img[from:])
	}))
	defer srv.Close()
	dir := t.TempDir()
	f, err := downloadFrom(srv.URL+"/api", dir)
	if err != nil {
		t.Fatal(err)
	}
	if b, _ := os.ReadFile(f); !bytes.Equal(b, img) {
		t.Fatal("content")
	}
	if _, err = downloadFrom(srv.URL+"/api", dir); err != nil { // second time: already there
		t.Fatal(err)
	}
	os.Remove(f)
	sum = "00" + sum[2:]
	if _, err = downloadFrom(srv.URL+"/api", dir); err == nil {
		t.Fatal("wrong checksum accepted")
	}
	if l, _ := os.ReadDir(dir); len(l) != 0 {
		t.Fatal("wrong file left")
	}
}
