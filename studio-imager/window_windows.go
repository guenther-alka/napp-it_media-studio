package main

import (
	"errors"
	"fmt"
	"os"
	"os/exec"
	"syscall"
)

func background(c *exec.Cmd) {
	c.SysProcAttr = &syscall.SysProcAttr{HideWindow: true, CreationFlags: 0x08000000} // CREATE_NO_WINDOW
}

func interrupt(c *exec.Cmd) { c.Process.Kill() }

func privateDir() string { return "" }

func roots() []string {
	r := []string{}
	for c := 'C'; c <= 'Z'; c++ {
		if _, err := os.Stat(string(c) + `:\`); err == nil {
			r = append(r, string(c)+`:\`)
		}
	}
	return r
}

func startDir() string { return workDir() }

// window: this program has administrator rights here, the page opens in the normal browser
func window() error {
	if !elevate(true) {
		return nil
	}
	return serve(func(u string) {
		say("studio-imager läuft. Dieses Fenster offen lassen, Schließen beendet das Programm.", "studio-imager is running. Leave this window open, closing it ends the program.")
		fmt.Println(u)
		exec.Command("explorer.exe", u).Run()
	}, make(chan struct{}))
}

func serveRoot() error { return errors.New("serve: Linux") }
