package main

import (
	"errors"
	"fmt"
	"os"
	"os/exec"
	"path/filepath"
	"strconv"
	"strings"
	"syscall"
	"time"
)

const exampleDisk = "sdb"

func console() {}

func german() bool {
	if v := os.Getenv("STUDIO_IMAGER_LANG"); v != "" {
		return v == "de"
	}
	for _, k := range []string{"LC_ALL", "LC_MESSAGES", "LANG"} {
		if v := os.Getenv(k); v != "" {
			return strings.HasPrefix(v, "de")
		}
	}
	return false
}

// elevate: root is needed for disks; starts the program again with sudo
func elevate(bool) bool {
	if os.Geteuid() == 0 {
		return true
	}
	self, err := os.Executable()
	if err != nil {
		die(err)
	}
	s, err := exec.LookPath("sudo")
	if err != nil {
		die(errors.New(t("bitte als root starten", "please start as root")))
	}
	die(syscall.Exec(s, append([]string{"sudo", "--preserve-env=LANG", self}, os.Args[1:]...), os.Environ()))
	return false
}

func readLine(p ...string) string {
	b, _ := os.ReadFile(filepath.Join(p...))
	return strings.TrimSpace(string(b))
}

type mount struct{ dev, dir, fs string }

// mounts: block devices with their mount points
func mounts() []mount {
	var r []mount
	b, _ := os.ReadFile("/proc/self/mountinfo")
	un := strings.NewReplacer(`\040`, " ", `\011`, "\t", `\012`, "\n", `\134`, `\`)
	for _, l := range strings.Split(string(b), "\n") {
		f := strings.Fields(l)
		if len(f) > 5 {
			_, x, _ := strings.Cut(l, " - ")
			r = append(r, mount{f[2], un.Replace(f[4]), strings.Fields(x + " -")[0]}) // major:minor, directory, file system
		}
	}
	return r
}

// auto: mounted by the desktop, can be unmounted. Everything else is in use by the system.
func auto(dir string) bool {
	return strings.HasPrefix(dir, "/media/") || strings.HasPrefix(dir, "/run/media/") || strings.HasPrefix(dir, "/mnt")
}

// listDisks: only disks at USB; the disk of the running system and disks in use are left out
func listDisks() ([]Disk, error) {
	l, err := os.ReadDir("/sys/block")
	if err != nil {
		return nil, err
	}
	var r []Disk
	for _, e := range l {
		n := e.Name()
		sys, err := filepath.EvalSymlinks("/sys/block/" + n)
		if err != nil || !strings.Contains(sys, "/usb") || strings.Contains(sys, "/virtual/") {
			continue
		}
		s, _ := strconv.ParseInt(readLine(sys, "size"), 10, 64)
		if s*512 < 1e9 || readLine(sys, "ro") == "1" {
			continue // empty card reader, CD drive, write protected
		}
		d := Disk{Path: "/dev/" + n, Name: n, Size: s * 512, Bus: "usb", Model: strings.TrimSpace(readLine(sys, "device/vendor") + " " + readLine(sys, "device/model"))}
		for p := filepath.Dir(sys); strings.Contains(p, "/usb"); p = filepath.Dir(p) { // serial number of the USB device
			if x := readLine(p, "serial"); x != "" {
				d.Serial = x
				break
			}
		}
		ids := map[string]bool{readLine(sys, "dev"): true}
		parts, _ := filepath.Glob(filepath.Join(sys, n+"*", "dev"))
		for _, p := range parts {
			ids[readLine(p)] = true
		}
		system := false
		for _, m := range mounts() {
			if ids[m.dev] {
				d.Used = append(d.Used, m.dir)
				system = system || !auto(m.dir)
			}
		}
		// swap, LVM, RAID, ZFS: opened exclusively by the kernel, openDisk refuses them
		if !system {
			r = append(r, d)
		}
	}
	return r, nil
}

type linDev struct{ *os.File }

func ioctl(f *os.File, req uintptr) error {
	if _, _, e := syscall.Syscall(syscall.SYS_IOCTL, f.Fd(), req, 0); e != 0 {
		return e
	}
	return nil
}

func (d linDev) flush() error {
	if err := d.Sync(); err != nil {
		return err
	}
	ioctl(d.File, 0x1261) // BLKFLSBUF: the check reads from the disk, not from the memory
	return nil
}

func (d linDev) Close() error {
	d.Sync()
	for i := 0; i < 10; i++ { // BLKRRPART: read the new partition table
		if ioctl(d.File, 0x125F) == nil {
			break
		}
		time.Sleep(300 * time.Millisecond)
	}
	return d.File.Close()
}

type linRead struct{ *os.File }

func (linRead) flush() error { return nil }

func openDisk(d Disk, rw bool) (dev, error) {
	for _, m := range d.Used {
		if !auto(m) {
			return nil, fmt.Errorf(t("wird benutzt: %s", "is in use: %s"), m)
		}
		if err := syscall.Unmount(m, 0); err != nil && err != syscall.EINVAL {
			return nil, fmt.Errorf(t("%s lässt sich nicht aushängen: %w", "%s can not be unmounted: %w"), m, err)
		}
	}
	// O_EXCL: the kernel refuses a disk that is mounted or used by swap, LVM, RAID or ZFS
	mode := os.O_RDONLY
	if rw {
		mode = os.O_RDWR | syscall.O_DIRECT
	}
	f, err := os.OpenFile(d.Path, mode|syscall.O_EXCL|syscall.O_CLOEXEC, 0)
	if errors.Is(err, syscall.EBUSY) {
		return nil, errors.New(t("wird gerade benutzt (eingehängt, Swap, RAID oder ZFS-Pool)", "is in use (mounted, swap, RAID or ZFS pool)"))
	}
	if err != nil {
		return nil, err
	}
	if rw {
		return linDev{f}, nil
	}
	return linRead{f}, nil
}
