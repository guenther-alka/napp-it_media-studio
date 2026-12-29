package main

import (
	"encoding/binary"
	"errors"
	"fmt"
	"os"
	"strings"
	"syscall"
	"time"
	"unsafe"
)

const exampleDisk = "2"

var (
	k32      = syscall.NewLazyDLL("kernel32.dll")
	shell32  = syscall.NewLazyDLL("shell32.dll")
	setCP    = k32.NewProc("SetConsoleOutputCP")
	uiLang   = k32.NewProc("GetUserDefaultUILanguage")
	winDir   = k32.NewProc("GetSystemWindowsDirectoryW")
	findVol  = k32.NewProc("FindFirstVolumeW")
	nextVol  = k32.NewProc("FindNextVolumeW")
	closeVol = k32.NewProc("FindVolumeClose")
	volPaths = k32.NewProc("GetVolumePathNamesForVolumeNameW")
	isAdmin  = shell32.NewProc("IsUserAnAdmin")
	execute  = shell32.NewProc("ShellExecuteW")
)

const (
	ioctlQuery    = 0x002D1400 // IOCTL_STORAGE_QUERY_PROPERTY
	ioctlGeometry = 0x000700A0 // IOCTL_DISK_GET_DRIVE_GEOMETRY_EX
	ioctlExtents  = 0x00560000 // IOCTL_VOLUME_GET_VOLUME_DISK_EXTENTS
	ioctlDelete   = 0x0007C100 // IOCTL_DISK_DELETE_DRIVE_LAYOUT
	ioctlUpdate   = 0x00070140 // IOCTL_DISK_UPDATE_PROPERTIES
	fsctlLock     = 0x00090018
	fsctlDismount = 0x00090020
	busUSB        = 7
)

func console() { setCP.Call(65001) }

func german() bool {
	if v := os.Getenv("STUDIO_IMAGER_LANG"); v != "" {
		return v == "de"
	}
	l, _, _ := uiLang.Call()
	return l&0x3FF == 7
}

// elevate: disks need administrator rights. The menu opens again in a window with these rights.
func elevate(isMenu bool) bool {
	if r, _, _ := isAdmin.Call(); r != 0 {
		return true
	}
	if !isMenu {
		die(errors.New(t("bitte in einem Terminal mit Administratorrechten starten", "please start it in a terminal with administrator rights")))
	}
	self, err := os.Executable()
	if err != nil {
		die(err)
	}
	r, _, _ := execute.Call(0, uintptr(unsafe.Pointer(p16("runas"))), uintptr(unsafe.Pointer(p16(self))), 0, 0, 1)
	if r <= 32 {
		die(errors.New(t("ohne Administratorrechte geht es nicht", "it does not work without administrator rights")))
	}
	return false
}

func p16(s string) *uint16 {
	p, _ := syscall.UTF16PtrFromString(s)
	return p
}

func open(path string, access uint32) (syscall.Handle, error) {
	p, err := syscall.UTF16PtrFromString(path)
	if err != nil {
		return 0, err
	}
	return syscall.CreateFile(p, access, syscall.FILE_SHARE_READ|syscall.FILE_SHARE_WRITE, nil, syscall.OPEN_EXISTING, 0, 0)
}

func ctl(h syscall.Handle, code uint32, in, out []byte) (int, error) {
	var n uint32
	var pi, po *byte
	if len(in) > 0 {
		pi = &in[0]
	}
	if len(out) > 0 {
		po = &out[0]
	}
	err := syscall.DeviceIoControl(h, code, pi, uint32(len(in)), po, uint32(len(out)), &n, nil)
	return int(n), err
}

func utf16s(b []uint16) string { return syscall.UTF16ToString(b) }

type volume struct {
	name  string // \\?\Volume{...}
	disks []uint32
	paths []string // C:\
}

// volumes: all volumes, also without a drive letter, and the disks they are on
func volumes() []volume {
	var r []volume
	buf := make([]uint16, 512)
	h, _, _ := findVol.Call(uintptr(unsafe.Pointer(&buf[0])), uintptr(len(buf)))
	if h == ^uintptr(0) {
		return nil
	}
	defer closeVol.Call(h)
	for {
		full := utf16s(buf)
		v := volume{name: strings.TrimSuffix(full, `\`)}
		if f, err := open(v.name, 0); err == nil {
			out := make([]byte, 1024)
			if n, err := ctl(f, ioctlExtents, nil, out); err == nil && n >= 8 {
				for i := 0; i < int(binary.LittleEndian.Uint32(out)) && 8+24*i+4 <= n; i++ {
					v.disks = append(v.disks, binary.LittleEndian.Uint32(out[8+24*i:]))
				}
			}
			syscall.CloseHandle(f)
		}
		p := make([]uint16, 1024)
		var n uint32
		if ok, _, _ := volPaths.Call(uintptr(unsafe.Pointer(p16(full))), uintptr(unsafe.Pointer(&p[0])), uintptr(len(p)), uintptr(unsafe.Pointer(&n))); ok != 0 {
			for len(p) > 0 && p[0] != 0 {
				s := utf16s(p)
				v.paths = append(v.paths, s)
				p = p[len(syscall.StringToUTF16(s)):]
			}
		}
		r = append(r, v)
		if ok, _, _ := nextVol.Call(h, uintptr(unsafe.Pointer(&buf[0])), uintptr(len(buf))); ok == 0 {
			return r
		}
	}
}

func (v volume) on(n uint32) bool {
	for _, d := range v.disks {
		if d == n {
			return true
		}
	}
	return false
}

// listDisks: only disks at USB, never the disk of Windows
func listDisks() ([]Disk, error) {
	vols := volumes()
	if vols == nil {
		return nil, errors.New("FindFirstVolume")
	}
	w := make([]uint16, 300)
	winDir.Call(uintptr(unsafe.Pointer(&w[0])), uintptr(len(w)))
	win := strings.ToUpper(utf16s(w)[:2])
	var r []Disk
	for n := uint32(0); n < 64; n++ {
		path := fmt.Sprintf(`\\.\PhysicalDrive%d`, n)
		h, err := open(path, 0)
		if err != nil {
			continue
		}
		q, g := make([]byte, 2048), make([]byte, 512)
		k, e1 := ctl(h, ioctlQuery, make([]byte, 12), q)
		_, e2 := ctl(h, ioctlGeometry, nil, g)
		syscall.CloseHandle(h)
		if e1 != nil || e2 != nil || k < 36 || binary.LittleEndian.Uint32(q[28:]) != busUSB {
			continue
		}
		str := func(o int) string {
			i := int(binary.LittleEndian.Uint32(q[o:]))
			if i == 0 || i >= k {
				return ""
			}
			s, _, _ := strings.Cut(string(q[i:k]), "\x00")
			return strings.TrimSpace(s)
		}
		d := Disk{Path: path, Name: fmt.Sprint(n), Bus: "usb", Size: int64(binary.LittleEndian.Uint64(g[24:])), Model: strings.TrimSpace(str(12) + " " + str(16)), Serial: str(24)}
		system := d.Size < 1e9
		for _, v := range vols {
			if v.on(n) {
				d.Used = append(d.Used, v.paths...)
				for _, p := range v.paths {
					system = system || strings.HasPrefix(strings.ToUpper(p), win)
				}
			}
		}
		if !system {
			r = append(r, d)
		}
	}
	return r, nil
}

type winDev struct {
	*os.File
	h     syscall.Handle
	locks []syscall.Handle
	rw    bool
}

func (d *winDev) flush() error {
	if !d.rw {
		return nil
	}
	return syscall.FlushFileBuffers(d.h)
}

func (d *winDev) Close() error {
	if d.rw {
		syscall.FlushFileBuffers(d.h)
		ctl(d.h, ioctlUpdate, nil, nil) // Windows reads the new partition table
	}
	err := d.File.Close()
	for _, l := range d.locks {
		syscall.CloseHandle(l)
	}
	return err
}

func openDisk(d Disk, rw bool) (dev, error) {
	var n uint32
	fmt.Sscan(d.Name, &n)
	w := &winDev{rw: rw}
	fail := func(err error) (dev, error) {
		for _, l := range w.locks {
			syscall.CloseHandle(l)
		}
		return nil, err
	}
	for _, v := range volumes() { // lock and dismount every volume of the disk, the locks stay until the end
		if !v.on(n) {
			continue
		}
		h, err := open(v.name, syscall.GENERIC_READ|syscall.GENERIC_WRITE)
		if err != nil {
			return fail(err)
		}
		w.locks = append(w.locks, h)
		for i := 0; ; i++ {
			if _, err = ctl(h, fsctlLock, nil, nil); err == nil {
				break
			}
			if i == 20 {
				return fail(fmt.Errorf(t("%s wird benutzt, bitte offene Fenster und Dateien schließen (%v)", "%s is in use, please close windows and files (%v)"), strings.Join(v.paths, " "), err))
			}
			time.Sleep(250 * time.Millisecond)
		}
		if _, err = ctl(h, fsctlDismount, nil, nil); err != nil {
			return fail(err)
		}
	}
	access := uint32(syscall.GENERIC_READ)
	if rw {
		access |= syscall.GENERIC_WRITE
	}
	h, err := open(d.Path, access)
	if err != nil {
		return fail(err)
	}
	if rw {
		ctl(h, ioctlDelete, nil, nil) // old partitions away, so that Windows does not mount them while writing
		ctl(h, ioctlUpdate, nil, nil)
	}
	w.h, w.File = h, os.NewFile(uintptr(h), d.Path)
	return w, nil
}
