// studio-imager: in a running napp-it media-studio it copies this system to a disk, a stick or into an image file, as
// installation, backup or master, always ZFS with a boot menu. Everywhere it writes images to USB sticks and saves sticks as image files.
// One file for Linux and Windows, no other libraries. Without parameters it opens a window, with --text a menu in the terminal.
package main

import (
	"bufio"
	"errors"
	"fmt"
	"os"
	"path/filepath"
	"strconv"
	"strings"
)

var version = "0.3.0" // the build sets -X main.version

var de bool
var in = bufio.NewReader(os.Stdin)

// t: text in the language of the system (German or English)
func t(d, e string) string {
	if de {
		return d
	}
	return e
}

func say(d, e string) { fmt.Println(t(d, e)) }

func ask(d, e string) string {
	fmt.Print(t(d, e))
	s, err := in.ReadString('\n')
	if err != nil && s == "" {
		fmt.Println()
		return ""
	}
	return strings.TrimSpace(s)
}

func size(n int64) string {
	switch {
	case n >= 1e9:
		return fmt.Sprintf("%.1f GB", float64(n)/1e9)
	case n >= 1e6:
		return fmt.Sprintf("%.0f MB", float64(n)/1e6)
	}
	return fmt.Sprintf("%d KB", n/1000)
}

func usage() {
	fmt.Println("studio-imager " + version)
	say(`  studio-imager                          Fenster
  studio-imager --text                   Menü im Terminal
Im laufenden media-studio, dieses System auf Platte, Stick oder in eine Image-Datei kopieren (ZFS mit Bootmenü):
  studio-imager make --kind=backup|master --to=DISK[,DISK]|DATEI.img.gz [--copies=2]
                [--user=NAME --pwfile=DATEI [--autologin]]   (neuer Benutzer, nur vom Live-System aus)
Überall, auch unter Windows:
  studio-imager list                     mögliche Ziele anzeigen: USB, im media-studio auch freie Platten
  studio-imager download [ORDNER]        neuestes media-studio Image laden und prüfen
  studio-imager write IMAGE DISK...      Image auf einen oder mehrere Datenträger schreiben (.iso .img, auch .gz)
  studio-imager save DISK DATEI.img.gz   USB-Datenträger als komprimiertes Image sichern
Beispiel: studio-imager write media-studio-0.3.0.iso `+exampleDisk+`
Vor dem Schreiben wird immer gefragt. Für Skripte: --yes=SERIENNUMMER (je Datenträger).`,
		`  studio-imager                          window
  studio-imager --text                   menu in the terminal
In a running media-studio, copy this system to a disk, a stick or into an image file (ZFS with boot menu):
  studio-imager make --kind=backup|master --to=DISK[,DISK]|FILE.img.gz [--copies=2]
                [--user=NAME --pwfile=FILE [--autologin]]   (new user, only from the live system)
Everywhere, also with Windows:
  studio-imager list                     show possible targets: USB, in media-studio also free disks
  studio-imager download [FOLDER]        load and check the newest media-studio image
  studio-imager write IMAGE DISK...      write an image to one or more disks (.iso .img, also .gz)
  studio-imager save DISK FILE.img.gz    save a USB disk as compressed image
Example: studio-imager write media-studio-0.3.0.iso `+exampleDisk+`
There is always a question before writing. For scripts: --yes=SERIALNUMBER (per disk).`)
}

func main() {
	console()
	de = german()
	var args, yes []string
	p := plan{kind: "backup"}
	for _, a := range os.Args[1:] {
		k, v, _ := strings.Cut(a, "=")
		switch k {
		case "--yes":
			yes = append(yes, v)
		case "--kind":
			p.kind = v
		case "--user":
			p.user = v
		case "--pwfile":
			p.pwfile = v
		case "--copies":
			p.copies = v
		case "--autologin":
			p.autologin = true
		case "--to":
			if imageName.MatchString(v) || strings.ContainsAny(v, `/\`) && !strings.HasPrefix(v, "/dev/") {
				p.file = v
			} else {
				p.disks = strings.Split(v, ",")
			}
		default:
			args = append(args, a)
		}
	}
	cmd := ""
	if len(args) > 0 {
		cmd = args[0]
	}
	switch cmd {
	case "":
		if err := window(); err != nil {
			die(err)
		}
		return
	case "serve":
		if len(args) > 1 {
			de = args[1] == "de"
		}
		if err := serveRoot(); err != nil {
			die(err)
		}
		return
	case "version", "-v", "--version":
		fmt.Println("studio-imager " + version)
		return
	case "help", "-h", "--help", "/?":
		usage()
		return
	case "download":
		dir := "."
		if len(args) > 1 {
			dir = args[1]
		}
		if _, err := download(dir); err != nil {
			die(err)
		}
		return
	}
	if !elevate(cmd == "--text") { // menu: started again with administrator rights
		return
	}
	var err error
	var l []Disk
	switch {
	case cmd == "--text":
		menu()
	case cmd == "make":
		err = makeSystem(p, yes)
	case cmd == "list":
		if l, err = writable(); err == nil {
			show(l)
		}
	case cmd == "write" && len(args) >= 3:
		if l, err = pick(writable, args[2:]); err == nil {
			err = write(args[1], l, yes)
		}
	case cmd == "save" && len(args) == 3:
		if l, err = pick(listDisks, args[1:2]); err == nil {
			err = save(l[0], args[2])
		}
	default:
		usage()
		os.Exit(2)
	}
	if err != nil {
		die(err)
	}
}

func die(err error) {
	fmt.Fprintln(os.Stderr, t("FEHLER: ", "ERROR: ")+err.Error())
	os.Exit(1)
}

func show(l []Disk) {
	if len(l) == 0 {
		say("  Kein freier Datenträger gefunden.", "  No free disk found.")
	}
	for i, d := range l {
		fmt.Printf("  %d) %-6s %9s  %-28s %-20s %s\n", i+1, d.Name, size(d.Size), d.Model, d.Serial, strings.Join(d.Used, " "))
	}
}

// writable: targets for an image: USB disks, in a running media-studio also free built-in disks (restore of a backup)
func writable() ([]Disk, error) {
	l, err := listDisks()
	if err == nil && inStudio() {
		if m, e := targets(); e == nil {
			for _, d := range m {
				if d.Bus != "usb" {
					l = append(l, d)
				}
			}
		}
	}
	return l, err
}

// pick: disks by name, only from this list
func pick(list func() ([]Disk, error), names []string) ([]Disk, error) {
	l, err := list()
	if err != nil {
		return nil, err
	}
	var r []Disk
	seen := map[string]bool{}
	for _, n := range names {
		ok := false
		for _, d := range l {
			if strings.EqualFold(n, d.Name) || strings.EqualFold(n, d.Path) {
				ok = true
				if !seen[d.Path] {
					r = append(r, d)
				}
				seen[d.Path] = true
			}
		}
		if !ok {
			return nil, fmt.Errorf(t("%s ist kein freier Datenträger (studio-imager list zeigt sie)", "%s is not a free disk (studio-imager list shows them)"), n)
		}
	}
	return r, nil
}

func menu() {
	for {
		fmt.Println("\n== napp-it studio-imager " + version + " ==")
		if inStudio() {
			say("  1) Dieses System installieren, sichern oder als Master kopieren (Platte, Stick, Image-Datei)", "  1) Install this system, make a backup or a master of it (disk, stick, image file)")
		}
		say("  2) Image auf USB-Sticks schreiben (auch mehrere zugleich)\n  3) Eingesteckten Stick als Image-Datei sichern\n  4) Neuestes media-studio Image laden\n  5) Mögliche Ziele anzeigen\n  0) Ende",
			"  2) Write an image to USB sticks (also several at once)\n  3) Save a plugged in stick as image file\n  4) Load the newest media-studio image\n  5) Show possible targets\n  0) End")
		var err error
		switch ask("Auswahl: ", "Choice: ") {
		case "1":
			err = menuMake()
		case "2":
			err = menuWrite()
		case "3":
			err = menuSave()
		case "4":
			_, err = download(workDir())
		case "5":
			var l []Disk
			if l, err = writable(); err == nil {
				show(l)
			}
		case "0", "":
			return
		}
		if err != nil {
			fmt.Println(t("FEHLER: ", "ERROR: ") + err.Error())
		}
	}
}

// workDir: folder of the program, the images are there; the current folder if it is not writable
func workDir() string {
	if e, err := os.Executable(); err == nil {
		d := filepath.Dir(e)
		if f, err := os.CreateTemp(d, ".studio-imager"); err == nil {
			f.Close()
			os.Remove(f.Name())
			return d
		}
	}
	return "."
}

func menuWrite() error {
	var files []string
	for _, p := range []string{"*.iso", "*.img", "*.img.gz"} {
		m, _ := filepath.Glob(filepath.Join(workDir(), p))
		files = append(files, m...)
	}
	for i, f := range files {
		if st, err := os.Stat(f); err == nil {
			fmt.Printf("  %d) %s  %s\n", i+1, filepath.Base(f), size(st.Size()))
		}
	}
	a := ask("Image: Nummer, Dateiname, oder L = neuestes laden: ", "Image: number, file name, or L = load the newest: ")
	if a == "" {
		return nil
	}
	f := strings.Trim(a, `"'`)
	if strings.EqualFold(a, "l") {
		var err error
		if f, err = download(workDir()); err != nil {
			return err
		}
	} else if n, err := strconv.Atoi(a); err == nil && n >= 1 && n <= len(files) {
		f = files[n-1]
	}
	l, err := choose(writable, "Ziel (Nummer, mehrere mit Leerzeichen): ", "Target (number, several with spaces): ")
	if err != nil || len(l) == 0 {
		return err
	}
	return write(f, l, nil)
}

// menuMake: the questions of the window in the terminal
func menuMake() error {
	p := plan{kind: "backup"}
	if ask("1) Installation oder Backup (alles bleibt)   2) Master (ohne Passwörter, Benutzer, Daten) [1]: ", "1) Installation or backup (everything stays)   2) Master (no passwords, users, data) [1]: ") == "2" {
		p.kind = "master"
	}
	l, err := targets()
	if err != nil {
		return err
	}
	show(l)
	a := ask("Ziel: Nummer (zwei ergeben einen Mirror) oder Image-Datei mit Pfad: ", "Target: number (two make a mirror) or image file with path: ")
	if a == "" {
		return nil
	}
	if strings.HasPrefix(a, "/") {
		p.file = a
	} else {
		for _, x := range strings.Fields(a) {
			n, err := strconv.Atoi(x)
			if err != nil || n < 1 || n > len(l) {
				return fmt.Errorf(t("ungültige Auswahl: %s", "invalid choice: %s"), x)
			}
			p.disks = append(p.disks, l[n-1].Name)
		}
	}
	if len(p.disks) < 2 && strings.HasPrefix(strings.ToLower(ask("Alles doppelt speichern (copies=2)? [j/N]: ", "Store everything twice (copies=2)? [y/N]: ")), t("j", "y")) {
		p.copies = "2"
	}
	if isLive() && p.kind != "master" {
		if err := askUser(&p); err != nil {
			return err
		}
	}
	return makeSystem(p, nil)
}

func menuSave() error {
	l, err := choose(listDisks, "Welchen Datenträger sichern (Nummer): ", "Which disk to save (number): ")
	if err != nil || len(l) == 0 {
		return err
	}
	if len(l) > 1 {
		return errors.New(t("bitte nur einen", "only one please"))
	}
	def := filepath.Join(workDir(), "backup-"+now().Format("2006-01-02_1504")+".img.gz")
	f := ask("Datei ["+def+"]: ", "File ["+def+"]: ")
	if f == "" {
		f = def
	}
	return save(l[0], strings.Trim(f, `"'`))
}

func choose(list func() ([]Disk, error), d, e string) ([]Disk, error) {
	l, err := list()
	if err != nil {
		return nil, err
	}
	show(l)
	if len(l) == 0 {
		return nil, nil
	}
	var r []Disk
	seen := map[int]bool{}
	for _, x := range strings.Fields(strings.ReplaceAll(ask(d, e), ",", " ")) {
		n, err := strconv.Atoi(x)
		if err != nil || n < 1 || n > len(l) {
			return nil, fmt.Errorf(t("ungültige Auswahl: %s", "invalid choice: %s"), x)
		}
		if !seen[n] {
			r = append(r, l[n-1])
		}
		seen[n] = true
	}
	return r, nil
}
