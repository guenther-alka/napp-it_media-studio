//go:build !linux

package main

import "errors"

type plan struct {
	kind, user, pwfile, copies string
	autologin                  bool
	disks                      []string
	file                       string
}

func inStudio() bool { return false }

func liveMedium() string { return "" }

func isLive() bool { return false }

func keyboard() string { return "" }

func setKeyboard(string) error { return errors.New("live system only") }

func targets() ([]Disk, error) { return nil, nil }

func askUser(*plan) error { return nil }

func makeSystem(plan, []string) error {
	return errors.New(t("das geht nur in einem laufenden napp-it media-studio", "this works only in a running napp-it media-studio"))
}
