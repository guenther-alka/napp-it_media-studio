package main

// alerts.go: problems that stay are sent to the admins. cs-team sends them (mail, chat), see "cs-team alert"; if cs-team is down,
// cs-send takes over with the mail server of the reports of napp-it cs, otherwise the alert waits until cs-team is back.
// Rules: after two minutes, every problem once, several together, one all-clear when it is solved.
// The service only reads /etc/cs-status.json. It is written by "cs-status alerts-set" (root, over the window Status).

import (
	"bytes"
	"context"
	"crypto/x509"
	"encoding/json"
	"encoding/pem"
	"errors"
	"fmt"
	"io"
	"net"
	"os"
	"os/exec"
	"path/filepath"
	"regexp"
	"strings"
	"time"
)

const (
	alertConf  = "/etc/cs-status.json"
	alertState = "/var/lib/cs-status/alerts.json"
	nappit     = "/opt/csweb-gui"
	holdOn     = 2 * time.Minute // a problem has to stay this long
	holdOff    = 2 * time.Minute // and be away this long
)

// groups of the settings; the key of a message says to which one it belongs
var groups = []string{"pool", "disk", "space", "backup", "service", "system", "watch"}

func groupOf(key string) string {
	p, _, _ := strings.Cut(key, ":")
	switch p {
	case "pool", "vdev", "data", "zfs":
		return "pool"
	case "smart":
		return "disk"
	case "full", "root":
		return "space"
	case "job":
		return "backup"
	case "svc", "unit":
		return "service"
	case "watch":
		return "watch"
	case "log":
		if regexp.MustCompile(`^log:(Disk|NVMe|SATA)`).MatchString(key) {
			return "disk"
		}
		if strings.HasPrefix(key, "log:Pool") {
			return "pool"
		}
	}
	return "system"
}

type AlertConf struct {
	On     bool     `json:"on"`
	Off    []string `json:"off"`    // groups that are switched off
	Yellow bool     `json:"yellow"` // warnings too, not only errors
	Space  int      `json:"space"`  // percent of a pool or the system drive
	Temp   int      `json:"temp"`   // degrees of a disk, 0 = limits for its type
	Watch  []string `json:"watch"`  // other computers, name or address
	Weekly bool     `json:"weekly"` // report every monday
	Lang   string   `json:"lang"`   // de, en
}

func defaults() AlertConf {
	return AlertConf{On: true, Space: 92, Lang: "en", Off: []string{}, Watch: []string{}}
}

var hostRe = regexp.MustCompile(`^[A-Za-z0-9]([A-Za-z0-9.:-]{0,251}[A-Za-z0-9])?$`)

func (a *AlertConf) check() error {
	if a.Space < 50 || a.Space > 99 {
		return errors.New("space: 50 - 99")
	}
	if a.Temp != 0 && (a.Temp < 40 || a.Temp > 95) {
		return errors.New("temp: 40 - 95")
	}
	if a.Lang != "de" {
		a.Lang = "en"
	}
	if len(a.Watch) > 20 {
		return errors.New("watch: max. 20")
	}
	for _, h := range a.Watch {
		if !hostRe.MatchString(h) {
			return errors.New("watch: " + h)
		}
	}
	off := []string{}
	for _, g := range groups {
		for _, o := range a.Off {
			if o == g {
				off = append(off, g)
				break
			}
		}
	}
	a.Off = off
	if a.Watch == nil {
		a.Watch = []string{}
	}
	return nil
}

func (a AlertConf) wants(m Msg) bool {
	if m.Level < red && !a.Yellow || m.Level < yellow {
		return false
	}
	g := groupOf(m.key)
	for _, o := range a.Off {
		if o == g {
			return false
		}
	}
	return true
}

func loadAlerts(file string) AlertConf {
	a := defaults()
	b, err := os.ReadFile(file)
	if err != nil { // never set: language of the system
		if strings.Contains(read("/etc/default/locale"), "LANG=de") {
			a.Lang = "de"
		}
		return a
	}
	if json.Unmarshal(b, &a) != nil || a.check() != nil {
		return defaults()
	}
	return a
}

// what was sent is kept over a restart, so nothing is sent twice
type sentOne struct {
	Time  int64  `json:"time"`
	Level int    `json:"level"`
	De    string `json:"de"`
	En    string `json:"en"`
	Event bool   `json:"event"`
	Gone  int64  `json:"gone"` // since when it is solved, 0 = still there
}

type sentState struct {
	Open map[string]*sentOne `json:"open"`
	Week string              `json:"week"` // last weekly report
	Last string              `json:"last"` // result of the last attempt
	When int64               `json:"when"`
}

type alerts struct {
	file  string
	state sentState
	send  func(subject, text string) error
	retry time.Time
	fails int
}

func newAlerts(file string, send func(string, string) error) *alerts {
	a := &alerts{file: file, send: send}
	json.Unmarshal([]byte(read(file)), &a.state)
	if a.state.Open == nil {
		a.state.Open = map[string]*sentOne{}
	}
	return a
}

func (a *alerts) save() {
	b, _ := json.MarshalIndent(a.state, "", " ")
	if os.WriteFile(a.file+".new", b, 0600) == nil {
		os.Rename(a.file+".new", a.file)
	}
}

func pick(lang, de, en string) string {
	if lang == "de" {
		return de
	}
	return en
}

// step looks at the present messages; called every 15 seconds
func (a *alerts) step(c AlertConf, host string, msgs []Msg, now time.Time) {
	if !c.On {
		if len(a.state.Open) > 0 {
			a.state.Open = map[string]*sentOne{}
			a.save()
		}
		return
	}
	if now.Before(a.retry) {
		return
	}
	t, seen := now.Unix(), map[string]bool{}
	var fresh []Msg
	var solved []string
	change := false
	for _, m := range msgs {
		if !c.wants(m) {
			continue
		}
		o := a.state.Open[m.key]
		if m.event { // error of the kernel log: once a day
			if t-m.Time < 3600 && (o == nil || t-o.Time > 86400) {
				fresh = append(fresh, m)
			}
			continue
		}
		if m.End != 0 {
			continue
		}
		seen[m.key] = true
		if o != nil && o.Gone != 0 {
			o.Gone, change = 0, true
		}
		if (o == nil || o.Level < m.Level) && now.Sub(time.Unix(m.Time, 0)) >= holdOn {
			fresh = append(fresh, m)
		}
	}
	for k, o := range a.state.Open {
		switch {
		case o.Event:
			if t-o.Time > 86400 {
				delete(a.state.Open, k)
				change = true
			}
		case !seen[k] && o.Gone == 0:
			o.Gone, change = t, true
		case !seen[k] && now.Sub(time.Unix(o.Gone, 0)) >= holdOff:
			solved = append(solved, k)
		}
	}
	if len(fresh) == 0 && len(solved) == 0 {
		if change {
			a.save()
		}
		return
	}
	var b strings.Builder
	head := host + ": "
	if len(fresh) > 0 {
		for _, m := range fresh {
			b.WriteString("- " + pick(c.Lang, m.De, m.En) + "\n")
		}
		head += pick(c.Lang, fresh[0].De, fresh[0].En)
		if len(fresh) > 1 {
			head += fmt.Sprintf(pick(c.Lang, " (und %d weitere)", " (and %d more)"), len(fresh)-1)
		}
	} else {
		head += pick(c.Lang, "behoben: ", "solved: ") + pick(c.Lang, a.state.Open[solved[0]].De, a.state.Open[solved[0]].En)
	}
	if len(solved) > 0 {
		if len(fresh) > 0 {
			b.WriteString("\n" + pick(c.Lang, "Behoben:", "Solved:") + "\n")
		}
		for _, k := range solved {
			b.WriteString("- " + pick(c.Lang, a.state.Open[k].De, a.state.Open[k].En) + "\n")
		}
	}
	b.WriteString("\n" + pick(c.Lang, "Einstellen: Symbol Status auf dem Desktop, Alarme.", "Settings: icon Status on the desktop, alerts.") + "\n")
	if !a.try(head, b.String(), now) {
		return
	}
	for _, m := range fresh {
		a.state.Open[m.key] = &sentOne{Time: t, Level: m.Level, De: m.De, En: m.En, Event: m.event}
	}
	for _, k := range solved {
		delete(a.state.Open, k)
	}
	a.save()
}

func (a *alerts) try(subject, text string, now time.Time) bool {
	if len(subject) > 180 { // not in the middle of a letter
		r := []rune(subject)
		for len(string(r)) > 176 {
			r = r[:len(r)-1]
		}
		subject = string(r) + " ..."
	}
	err := a.send(subject, text)
	a.state.When, a.state.Last = now.Unix(), "ok"
	if err != nil { // later again: 1, 2, 4 ... 30 minutes
		a.state.Last = err.Error()
		a.retry = now.Add(min(time.Minute<<min(a.fails, 5), 30*time.Minute))
		a.fails++
		a.save()
		return false
	}
	a.fails = 0
	return true
}

// weekly report, monday from 8 o'clock
func (a *alerts) weekly(c AlertConf, s Status, now time.Time) {
	y, w := now.ISOWeek()
	week := fmt.Sprintf("%d-%d", y, w)
	if !c.On || !c.Weekly || now.Weekday() != time.Monday || now.Hour() < 8 || a.state.Week == week || now.Before(a.retry) {
		return
	}
	if a.try(s.Host+": "+pick(c.Lang, "Wochenbericht", "weekly report"), report(c.Lang, s, now), now) {
		a.state.Week = week
		a.save()
	}
}

func report(lang string, s Status, now time.Time) string {
	var b strings.Builder
	p := func(de, en string, v ...any) { fmt.Fprintf(&b, pick(lang, de, en)+"\n", v...) }
	n := 0
	for _, m := range s.Msgs {
		if m.End == 0 {
			n++
			b.WriteString("- " + pick(lang, m.De, m.En) + "\n")
		}
	}
	if n == 0 {
		p("Keine Fehler.", "No errors.")
	}
	b.WriteString("\n")
	for _, x := range s.Pools {
		p("Pool %s: %s, %d %% belegt", "Pool %s: %s, %d %% used", x.Name, x.State, x.Pct)
	}
	if s.Updates > 0 {
		p("Updates: %d (Symbol Add-ons & Updates)", "Updates: %d (icon Add-ons & Updates)", s.Updates)
	}
	if _, err := os.Stat("/run/reboot-required"); err == nil {
		p("Ein Neustart steht noch aus.", "A restart is still necessary.")
	}
	if d := certDays(nappit+"/_cfg/cs-proxy-cert.pem", now); d >= 0 && d < 30 {
		p("Das Zertifikat der Web-Oberflächen läuft in %d Tagen ab.", "The certificate of the web pages expires in %d days.", d)
	}
	p("Läuft seit %d Tagen.", "Up for %d days.", s.Uptime/86400)
	return b.String()
}

func certDays(file string, now time.Time) int {
	b, err := os.ReadFile(file)
	if err != nil {
		return -1
	}
	p, _ := pem.Decode(b)
	if p == nil {
		return -1
	}
	c, err := x509.ParseCertificate(p.Bytes)
	if err != nil {
		return -1
	}
	return max(int(c.NotAfter.Sub(now).Hours()/24), 0)
}

// --- ways out
func sendAlert(subject, text string) error {
	ctx, cancel := context.WithTimeout(context.Background(), 60*time.Second)
	defer cancel()
	host, _ := os.Hostname() // cs-team puts the name of the computer in front itself
	c := exec.CommandContext(ctx, nappit+"/_my/tools/cs-team/linux.amd64/cs-team", "alert", strings.TrimPrefix(subject, host+": "), "-")
	c.Stdin = strings.NewReader(text)
	out, err := c.CombinedOutput()
	if err == nil {
		return nil
	}
	if sendMail(subject, text) == nil {
		return nil
	}
	s := strings.TrimSpace(string(out))
	if s == "" {
		s = err.Error()
	}
	return errors.New("cs-team: " + s[:min(len(s), 200)])
}

// parameters of a job of napp-it cs: lines NAME=VALUE
func params(file string) map[string]string {
	m := map[string]string{}
	for _, l := range strings.Split(read(file), "\n") {
		if k, v, ok := strings.Cut(strings.TrimRight(l, "\r"), "="); ok {
			m[k] = v
		}
	}
	return m
}

// mail server of an active report job; the password is in a file of root and given to cs-send as it expects it
func sendMail(subject, text string) error {
	l, _ := filepath.Glob(nappit + "/_cfg/jobs/*.par")
	for _, f := range l {
		p := params(f)
		if p["job"] != "report" || p["server"] == "" || p["status"] != "active" || !strings.Contains(p["to"], "@") {
			continue
		}
		ctx, cancel := context.WithTimeout(context.Background(), 60*time.Second)
		defer cancel()
		a := []string{"mail", "--to", p["to"], "--subject", subject, "--text", text, "--smtp-host", p["server"]}
		for k, o := range map[string]string{"user": "--user", "pw": "--key", "from": "--from"} {
			if p[k] != "" {
				a = append(a, o, p[k])
			}
		}
		if exec.CommandContext(ctx, nappit+"/_my/tools/cs-send/linux.amd64/cs-send", a...).Run() == nil {
			return nil
		}
	}
	return errors.New("no mail server")
}

// --- new checks: jobs of napp-it cs, other computers
var jobNames = map[string][2]string{"snap": {"Snapshot-Job", "Snapshot job"}, "replicate": {"Replikation", "Replication"}, "scrub": {"Scrub", "Scrub"}, "s3backup": {"S3-Sicherung", "S3 backup"}, "restic": {"Restic-Sicherung", "Restic backup"}, "backup": {"Sicherung", "Backup"}}
var everyRe = regexp.MustCompile(`^every-(\d+)$`)

// interval of a job from its schedule: the longest time between two runs
func interval(p map[string]string) time.Duration {
	day := 24 * time.Hour
	part := func(v string, unit, fixed time.Duration) time.Duration { // "every" = 0: the next smaller field decides
		if v == "" || v == "every" {
			return 0
		}
		if m := everyRe.FindStringSubmatch(v); m != nil {
			return time.Duration(num(m[1])) * unit
		}
		return fixed
	}
	if d := part(p["month"], 31*day, 366*day); d > 0 {
		return d
	}
	weekly := 32 * day
	if regexp.MustCompile(`(?i)mon|tue|wed|thu|fri|sat|sun`).MatchString(p["day"]) {
		weekly = 7 * day
	}
	if d := part(p["day"], day, weekly); d > 0 {
		return d
	}
	if d := part(p["hour"], time.Hour, day); d > 0 {
		return d
	}
	if d := part(p["min"], time.Minute, time.Hour); d > 0 {
		return d
	}
	return time.Minute
}

func jobIssues(dir string, now time.Time, uptime time.Duration) map[string]issue {
	is := map[string]issue{}
	l, _ := filepath.Glob(dir + "/*.par")
	for _, f := range l {
		p := params(f)
		n, known := jobNames[p["job"]]
		if !known || p["status"] != "active" {
			continue
		}
		id := strings.TrimSuffix(filepath.Base(f), ".par")
		what := ""
		for _, k := range []string{"filesystem", "source", "fs", "zfs", "pool"} {
			if p[k] != "" {
				what = " " + p[k]
				break
			}
		}
		last := time.Time{}
		for _, x := range []string{".final", ".last", ".par"} { // a new job: since it was set up
			if s, err := os.Stat(dir + "/" + id + x); err == nil && (x != ".par" || last.IsZero()) && s.ModTime().After(last) {
				last = s.ModTime()
			}
		}
		state := strings.ToLower(read(dir + "/" + id + ".final"))
		switch limit := 2*interval(p) + time.Hour; {
		case strings.HasPrefix(state, "error") || strings.HasPrefix(state, "runerror"):
			is["job:"+id] = issue{red, fmt.Sprintf("%s%s ist fehlgeschlagen (napp-it cs, Jobs)", n[0], what), fmt.Sprintf("%s%s has failed (napp-it cs, jobs)", n[1], what)}
		case now.Sub(last) > limit && uptime > min(limit, 24*time.Hour): // the computer was off: first give it the time
			is["job:"+id] = issue{red, fmt.Sprintf("%s%s ist überfällig, letzter Lauf %s", n[0], what, last.Format("02.01. 15:04")), fmt.Sprintf("%s%s is overdue, last run %s", n[1], what, last.Format("2006-01-02 15:04"))}
		}
	}
	return is
}

func reachable(h string) bool { // one of the usual ports answers or refuses, or ping
	host, port, err := net.SplitHostPort(h)
	ports := []string{"443", "22", "445", "9004"}
	if err == nil {
		ports = []string{port}
	} else {
		host = h
	}
	for _, p := range ports {
		c, e := net.DialTimeout("tcp", net.JoinHostPort(host, p), 2*time.Second)
		if e == nil {
			c.Close()
			return true
		}
		if err != nil && strings.Contains(e.Error(), "refused") {
			return true
		}
	}
	if err == nil {
		return false
	}
	_, e := run(4*time.Second, "ping", "-c", "1", "-W", "2", "--", host)
	return e == nil
}

func (c *Collector) extra() { // every minute
	a := loadAlerts(alertConf)
	up := time.Duration(num(strings.SplitN(read("/proc/uptime"), ".", 2)[0])) * time.Second
	jobs, w := jobIssues(nappit+"/_cfg/jobs", time.Now(), up), map[string]issue{}
	for _, h := range a.Watch {
		if !reachable(h) {
			w["watch:"+h] = issue{red, h + " ist nicht erreichbar", h + " cannot be reached"}
		}
	}
	out, _ := run(5*time.Second, "/usr/sbin/cs-vpn", "json")
	if !json.Valid(out) {
		out = []byte("null")
	}
	c.mu.Lock()
	defer c.mu.Unlock()
	c.st.Vpn = json.RawMessage(bytes.TrimSpace(out))
	c.report("jobs", jobs)
	c.report("watch", w)
}

func (c *Collector) alerting() {
	a := newAlerts(alertState, sendAlert)
	ready := time.Now().Add(90 * time.Second) // after a start services are still coming up
	for {
		conf := loadAlerts(alertConf)
		s := c.snapshot()
		now := time.Now()
		if now.After(ready) {
			a.step(conf, s.Host, s.Msgs, now)
			a.weekly(conf, s, now)
		}
		c.mu.Lock()
		c.st.Alert = alertInfo{On: conf.On, Open: len(a.state.Open), Last: a.state.Last, When: a.state.When}
		c.mu.Unlock()
		time.Sleep(15 * time.Second)
	}
}

// --- commands of root, called by the window over pkexec
func alertsSet(r io.Reader, file string) error {
	a := defaults()
	b, err := io.ReadAll(io.LimitReader(r, 16384))
	if err != nil {
		return err
	}
	if err = json.Unmarshal(b, &a); err != nil {
		return err
	}
	if err = a.check(); err != nil {
		return err
	}
	if b, err = json.MarshalIndent(a, "", " "); err != nil {
		return err
	}
	if err = os.WriteFile(file+".new", append(b, '\n'), 0644); err != nil {
		return err
	}
	return os.Rename(file+".new", file)
}

func alertTest() error {
	h, _ := os.Hostname()
	l := loadAlerts(alertConf).Lang
	return sendAlert(h+": "+pick(l, "Testalarm", "test alert"), pick(l, "So kommen Meldungen von Status an. Es ist nichts passiert.\n", "This is how messages of Status arrive. Nothing has happened.\n"))
}
