package main

import (
	"bufio"
	"errors"
	"fmt"
	"io"
	"os"
	"os/exec"
	"path/filepath"
	"strings"
	"syscall"
)

// background: own process group, so that a stop reaches the child and not the window
func background(c *exec.Cmd) { c.SysProcAttr = &syscall.SysProcAttr{Setpgid: true} }

func interrupt(c *exec.Cmd) { syscall.Kill(c.Process.Pid, syscall.SIGINT) }

func privateDir() string { return "/run" }

// roots: places for image files: pools and USB disks
func roots() []string {
	r := []string{}
	for _, m := range mounts() {
		if (m.fs == "zfs" || auto(m.dir)) && m.dir != "/" && !strings.HasPrefix(m.dir, "/opt/") && !strings.HasPrefix(m.dir, "/var/") && !strings.HasPrefix(m.dir, "/run/live") {
			r = append(r, m.dir)
		}
	}
	return append(r, "/home")
}

func startDir() string {
	if r := roots(); len(r) > 1 {
		return r[0]
	}
	if l, _ := filepath.Glob("/home/*"); len(l) > 0 {
		return l[0]
	}
	return "/"
}

// window: the part with root rights prints the address, this part opens it as the user of the desktop
func window() error {
	if os.Getenv("DISPLAY") == "" && os.Getenv("WAYLAND_DISPLAY") == "" {
		return errors.New(t("kein Desktop, bitte: studio-imager --text", "no desktop, please use: studio-imager --text"))
	}
	self, err := os.Executable()
	if err != nil {
		return err
	}
	a := []string{self, "serve", t("de", "en")}
	if os.Geteuid() != 0 {
		if exec.Command("sudo", "-n", "true").Run() == nil {
			a = append([]string{"sudo", "-n"}, a...)
		} else {
			a = append([]string{"pkexec"}, a...)
		}
	}
	c := exec.Command(a[0], a[1:]...)
	c.Stderr = os.Stderr
	in, err := c.StdinPipe() // closed with the window: the server ends when no job is running
	if err != nil {
		return err
	}
	out, err := c.StdoutPipe()
	if err != nil {
		return err
	}
	if err := c.Start(); err != nil {
		return err
	}
	url, err := bufio.NewReader(out).ReadString('\n')
	if err != nil {
		return errors.New(t("ohne Administratorrechte geht es nicht", "it does not work without administrator rights"))
	}
	url = strings.TrimSpace(url)
	b := exec.Command("/usr/lib/cs-iso/studio-imager-window", "studio-imager", "1020", "900") // Firefox without address bar
	b.Env = append(os.Environ(), "CS_URL="+url)                                               // not as an argument: other users can read those, and it contains the key
	if _, err := os.Stat(b.Path); err != nil {
		p, err := os.CreateTemp(os.Getenv("XDG_RUNTIME_DIR"), "studio-imager-*.html") // private file that leads to the address
		if err != nil {
			return err
		}
		defer os.Remove(p.Name())
		fmt.Fprintf(p, `<!DOCTYPE html><meta http-equiv="refresh" content="0;url=%s">`, url)
		p.Close()
		b = exec.Command("xdg-open", p.Name())
		b.Run()
		fmt.Println(url)
		ask("Mit Enter beenden ", "Press Enter to quit ")
	} else {
		b.Run()
	}
	in.Close()
	return c.Wait()
}

// serveRoot: started by window()
func serveRoot() error {
	alive := make(chan struct{})
	go func() { io.Copy(io.Discard, os.Stdin); close(alive) }()
	return serve(func(u string) { fmt.Println(u) }, alive)
}
