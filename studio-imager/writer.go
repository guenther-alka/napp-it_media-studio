package main

import (
	"bytes"
	"compress/gzip"
	"crypto/sha256"
	"encoding/binary"
	"errors"
	"fmt"
	"hash"
	"io"
	"os"
	"strings"
	"sync"
)

// Disk: a USB disk that is offered as target
type Disk struct {
	Path, Name, Model, Serial string
	Size                      int64
	Bus                       string
	Used                      []string // drive letters or mount points
}

// dev: an opened disk, alone in use by this program
type dev interface {
	io.ReaderAt
	io.WriterAt
	flush() error // write all to the disk, forget all what is in the cache
	Close() error
}

const (
	chunk  = 4 << 20
	head   = 1 << 20 // written last: an interrupted stick does not start and is not mounted
	sector = 4096
)

// readFull: like io.ReadFull, but io.EOF only for a clean end (a truncated .gz is an error)
func readFull(r io.Reader, b []byte) (int, error) {
	n := 0
	for n < len(b) {
		m, err := r.Read(b[n:])
		n += m
		if err != nil {
			return n, err
		}
	}
	return n, nil
}

func write(file string, disks []Disk, yes []string) error {
	s, err := openImage(file)
	if err != nil {
		return err
	}
	defer s.Close()
	first := make([]byte, chunk)
	n, err := readFull(s, first)
	if err != nil && err != io.EOF {
		return err
	}
	end := err == io.EOF
	if err := checkBoot(first[:n]); err != nil {
		return err
	}
	for _, d := range disks {
		if s.n > d.Size {
			return fmt.Errorf(t("%s ist zu klein: %s, das Image braucht %s", "%s is too small: %s, the image needs %s"), d.Name, size(d.Size), size(s.n))
		}
	}
	if err := confirm(disks, yes); err != nil {
		return err
	}
	return writeTo(s, first[:n], end, disks)
}

// confirm: the name of every disk has to be typed, or its serial number is in --yes
func confirm(disks []Disk, yes []string) error {
	say("\nALLE DATEN auf diesen Datenträgern werden GELÖSCHT:", "\nALL DATA on these disks will be DELETED:")
	show(disks)
	for _, d := range disks {
		ok := false
		for _, y := range yes {
			ok = ok || (d.Serial != "" && y == d.Serial) || y == d.Name+":"+d.Serial // disks without a serial number: name with a colon
		}
		if !ok && len(yes) > 0 {
			return fmt.Errorf(t("%s: die Seriennummer passt nicht zu --yes", "%s: the serial number does not match --yes"), d.Name)
		}
		if !ok && !strings.EqualFold(ask("Zum Bestätigen eingeben: "+d.Name+" : ", "Type to confirm: "+d.Name+" : "), d.Name) {
			return errors.New(t("nicht bestätigt, nichts geändert", "not confirmed, nothing changed"))
		}
	}
	return nil
}

func writeTo(s *source, first []byte, end bool, disks []Disk) error {
	var devs []dev
	var ds []Disk
	defer func() {
		for _, v := range devs {
			if v != nil {
				v.Close()
			}
		}
	}()
	for _, d := range disks {
		v, err := openDisk(d, true)
		if err != nil {
			return fmt.Errorf("%s: %w", d.Name, err)
		}
		devs, ds = append(devs, v), append(ds, d)
	}
	errs := writeAll(s, first, end, s.n, devs, ds)
	bad := 0
	for i, d := range ds {
		if errs[i] == nil {
			errs[i] = devs[i].Close()
		} else {
			devs[i].Close()
		}
		devs[i] = nil
		if errs[i] != nil {
			bad++
			fmt.Printf("  %-6s %s  %s: %v\n", d.Name, d.Serial, t("FEHLER", "ERROR"), errs[i])
		} else {
			fmt.Printf("  %-6s %s  %s\n", d.Name, d.Serial, t("fertig, geprüft", "done, checked"))
		}
	}
	if bad > 0 {
		return fmt.Errorf(t("%d von %d nicht geschrieben", "%d of %d not written"), bad, len(ds))
	}
	return nil
}

// each: runs f for every disk without an error, at the same time
func each(devs []dev, errs []error, f func(i int) error) {
	var w sync.WaitGroup
	for i := range devs {
		if errs[i] == nil {
			w.Add(1)
			go func() { defer w.Done(); errs[i] = f(i) }()
		}
	}
	w.Wait()
}

func left(errs []error) bool {
	for _, e := range errs {
		if e == nil {
			return true
		}
	}
	return false
}

type piece struct {
	b    []byte
	err  error
	last bool
}

// writeAll: first = the first piece of the image (already read). Order: clear start and end of the disk, everything except the
// first MiB, read back and compare, then the first MiB with the partition table.
func writeAll(r io.Reader, first []byte, end bool, total int64, devs []dev, ds []Disk) []error {
	errs := make([]error, len(devs))
	top := make([]byte, head)
	copy(top, first)
	zero := make([]byte, head)
	each(devs, errs, func(i int) error {
		if _, err := devs[i].WriteAt(zero, 0); err != nil {
			return err
		}
		_, err := devs[i].WriteAt(zero, (ds[i].Size-head)/sector*sector) // second partition table of an old GPT
		return err
	})
	// reader: one piece ahead of the writers
	free, full := make(chan []byte, 3), make(chan piece, 1)
	for i := 0; i < 3; i++ {
		free <- make([]byte, chunk)
	}
	stop := make(chan struct{})
	defer close(stop)
	go func() {
		p := piece{b: first, last: end}
		for {
			select {
			case full <- p:
			case <-stop:
				return
			}
			if p.last || p.err != nil {
				return
			}
			var b []byte
			select {
			case b = <-free:
			case <-stop:
				return
			}
			n, err := readFull(r, b[:chunk])
			p = piece{b: b[:n], last: err == io.EOF}
			if err != nil && err != io.EOF {
				p.err = err
			}
		}
	}()
	h := sha256.New()
	pr := newProgress(t("Schreibe", "Write   "), total)
	var off int64
	for {
		p := <-full
		if p.err != nil {
			for i := range errs {
				if errs[i] == nil {
					errs[i] = fmt.Errorf(t("Image nicht lesbar: %w", "image not readable: %w"), p.err)
				}
			}
			break
		}
		b := p.b
		if x := len(b) % sector; x != 0 { // whole sectors
			b = append(b, make([]byte, sector-x)...)
		}
		if off == 0 { // without the first MiB for now
			b = append(make([]byte, 0, len(b)), b...)
			copy(b, zero[:min(len(zero), len(b))])
		}
		h.Write(b)
		if len(b) > 0 {
			each(devs, errs, func(i int) error {
				if off+int64(len(b)) > ds[i].Size {
					return errors.New(t("das Image ist größer als der Datenträger", "the image is larger than the disk"))
				}
				_, err := devs[i].WriteAt(b, off)
				return err
			})
		}
		off += int64(len(b))
		pr.add(int64(len(p.b)))
		if p.last || !left(errs) {
			break
		}
		if &p.b[0] != &first[0] {
			free <- p.b[:chunk]
		}
	}
	pr.end()
	each(devs, errs, func(i int) error { return devs[i].flush() })
	if left(errs) {
		verify(devs, errs, off, h)
	}
	each(devs, errs, func(i int) error { // the start sector, now the stick is complete
		if _, err := devs[i].WriteAt(top, 0); err != nil {
			return err
		}
		if err := devs[i].flush(); err != nil {
			return err
		}
		b := make([]byte, head)
		if _, err := devs[i].ReadAt(b, 0); err != nil {
			return err
		}
		if !bytes.Equal(b, top) {
			return errors.New(t("Kontrolle: der Anfang ist anders", "check: the start is different"))
		}
		return nil
	})
	return errs
}

func verify(devs []dev, errs []error, n int64, want hash.Hash) {
	w := want.Sum(nil)
	k := int64(0)
	for _, e := range errs {
		if e == nil {
			k++
		}
	}
	pr := newProgress(t("Prüfe   ", "Check   "), n*k)
	var mu sync.Mutex
	each(devs, errs, func(i int) error {
		h, b := sha256.New(), make([]byte, chunk)
		for off := int64(0); off < n; {
			x := b[:min(int64(chunk), n-off)]
			if _, err := devs[i].ReadAt(x, off); err != nil {
				return err
			}
			h.Write(x)
			off += int64(len(x))
			mu.Lock()
			pr.add(int64(len(x)))
			mu.Unlock()
		}
		if !bytes.Equal(h.Sum(nil), w) {
			return errors.New(t("Kontrolle: die Daten sind anders als im Image, der Datenträger ist vermutlich defekt", "check: the data differ from the image, the disk is probably defective"))
		}
		return nil
	})
	pr.end()
}

// save: disk -> .img.gz, 1:1 up to the end of the last partition
func save(d Disk, file string) error {
	if !strings.HasSuffix(strings.ToLower(file), ".gz") {
		file += ".gz"
	}
	if _, err := os.Stat(file); err == nil {
		return fmt.Errorf(t("%s gibt es schon", "%s exists already"), file)
	}
	v, err := openDisk(d, false)
	if err != nil {
		return fmt.Errorf("%s: %w", d.Name, err)
	}
	defer v.Close()
	return packTo(v, layout(v, d.Size), file)
}

// layout: how much of the disk belongs to the image: end of the last partition, whole MiB
func layout(r io.ReaderAt, disk int64) int64 {
	s := make([]byte, sector)
	if _, err := r.ReadAt(s, 0); err != nil || s[510] != 0x55 || s[511] != 0xAA {
		return disk
	}
	var end int64
	for i := 0; i < 4; i++ {
		p := s[446+16*i:]
		start, n := int64(binary.LittleEndian.Uint32(p[8:]))*512, int64(binary.LittleEndian.Uint32(p[12:]))*512
		if p[4] == 0xEE || p[4] == 5 || p[4] == 0xF || start+n > disk { // GPT, extended partitions: the whole disk
			return disk
		}
		if n > 0 { // the first partition of an ISO has the type 0
			end = max(end, start+n)
		}
	}
	if end == 0 {
		return disk
	}
	return min((end+head-1)/head*head, disk)
}

// packTo: disk or raw image file -> .img.gz
func packTo(v io.ReaderAt, n int64, file string) error {
	part := file + ".part"
	f, err := os.OpenFile(part, os.O_CREATE|os.O_TRUNC|os.O_WRONLY, 0o600) // it holds passwords and keys
	if err != nil {
		return err
	}
	ok := false
	defer func() {
		if !ok {
			f.Close()
			os.Remove(part)
		}
	}()
	sum, err := saveTo(v, n, f)
	if err != nil {
		return err
	}
	if err := f.Sync(); err != nil {
		return err
	}
	st, _ := f.Stat()
	if err := f.Close(); err != nil {
		return err
	}
	s, err := openImage(part) // read the file again
	if err != nil {
		return err
	}
	h := sha256.New()
	p := newProgress(t("Prüfe   ", "Check   "), n)
	_, err = io.CopyBuffer(io.MultiWriter(h, p), s, make([]byte, 1<<20))
	p.end()
	s.Close()
	if err != nil {
		return err
	}
	if !bytes.Equal(h.Sum(nil), sum) {
		return errors.New(t("Kontrolle: die Image-Datei ist fehlerhaft", "check: the image file is wrong"))
	}
	if err := os.Rename(part, file); err != nil {
		return err
	}
	ok = true
	fmt.Printf(t("Fertig, geprüft: %s  (%s, Inhalt %s)\n", "Done, checked: %s  (%s, content %s)\n"), file, size(st.Size()), size(n))
	say("Nur für den Einsatz im eigenen Haus. Ein Backup enthält alle Passwörter, Schlüssel und Daten: bitte sicher aufbewahren.\nDer Datenträger, auf den es geschrieben wird, muss mindestens so groß sein wie der Inhalt.",
		"For in-house use only. A backup holds all passwords, keys and data: please keep it safe.\nThe disk it is written to has to be at least as large as the content.")
	return nil
}

func saveTo(v io.ReaderAt, n int64, w io.Writer) ([]byte, error) {
	z, err := gzip.NewWriterLevel(w, gzip.BestSpeed)
	if err != nil {
		return nil, err
	}
	z.Comment = fmt.Sprintf("studio-imager size=%d", n)
	h, b := sha256.New(), make([]byte, chunk)
	p := newProgress(t("Sichere ", "Save    "), n)
	for off := int64(0); off < n; {
		x := b[:min(int64(chunk), n-off)]
		if _, err := v.ReadAt(x, off); err != nil {
			return nil, err
		}
		h.Write(x)
		if _, err := z.Write(x); err != nil {
			return nil, err
		}
		off += int64(len(x))
		p.add(int64(len(x)))
	}
	p.end()
	return h.Sum(nil), z.Close()
}
