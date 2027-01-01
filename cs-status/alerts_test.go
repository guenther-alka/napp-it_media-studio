package main

import (
	"errors"
	"os"
	"path/filepath"
	"strings"
	"testing"
	"time"
)

func TestAlertRules(t *testing.T) {
	var sent []string
	var fail error
	f := filepath.Join(t.TempDir(), "a.json")
	send := func(s, x string) error {
		if fail != nil {
			return fail
		}
		sent = append(sent, s+"|"+x)
		return nil
	}
	a := newAlerts(f, send)
	c := defaults()
	now := time.Unix(1800000000, 0)
	at := func(d time.Duration) time.Time { return now.Add(d) }
	pool := Msg{key: "pool:tank", Time: now.Unix(), Level: red, De: "Pool kaputt", En: "pool broken"}
	warm := Msg{key: "smart:sda", Time: now.Unix(), Level: yellow, De: "warm", En: "warm"}
	a.step(c, "h", []Msg{pool, warm}, at(time.Minute))
	if len(sent) != 0 {
		t.Fatal("sent too early")
	}
	a.step(c, "h", []Msg{pool, warm}, at(3*time.Minute))
	a.step(c, "h", []Msg{pool, warm}, at(4*time.Minute))
	if len(sent) != 1 || !strings.HasPrefix(sent[0], "h: pool broken|") || strings.Contains(sent[0], "warm") {
		t.Fatal("once, only the error:", sent)
	}
	a = newAlerts(f, send) // restart of the service
	a.step(c, "h", []Msg{pool}, at(5*time.Minute))
	if len(sent) != 1 {
		t.Fatal("sent again after a restart")
	}
	gone := pool
	gone.End = at(6 * time.Minute).Unix()
	a.step(c, "h", []Msg{gone}, at(6*time.Minute))
	a.step(c, "h", []Msg{pool}, at(7*time.Minute)) // back again: no all-clear, no second alert
	a.step(c, "h", []Msg{gone}, at(8*time.Minute))
	if len(sent) != 1 {
		t.Fatal("flapping:", sent)
	}
	a.step(c, "h", []Msg{gone}, at(11*time.Minute))
	if len(sent) != 2 || !strings.Contains(sent[1], "solved: pool broken") {
		t.Fatal("all-clear:", sent)
	}
	// cs-team down: nothing is lost, sent later
	fail = errors.New("down")
	disk := Msg{key: "vdev:tank:sdb", Time: now.Unix(), Level: red, De: "Platte", En: "disk"}
	a.step(c, "h", []Msg{disk}, at(20*time.Minute))
	a.step(c, "h", []Msg{disk}, at(20*time.Minute+10*time.Second))
	fail = nil
	a.step(c, "h", []Msg{disk}, at(20*time.Minute+30*time.Second))
	if len(sent) != 2 {
		t.Fatal("has to wait a minute")
	}
	a.step(c, "h", []Msg{disk}, at(22*time.Minute))
	if len(sent) != 3 {
		t.Fatal("not sent later")
	}
	// several together, group off, warnings on
	c.Off, c.Yellow = []string{"space"}, true
	full := Msg{key: "full:tank", Time: now.Unix(), Level: red, De: "voll", En: "full"}
	cpu := Msg{key: "cpu", Time: now.Unix(), Level: yellow, De: "cpu", En: "cpu"}
	a.step(c, "h", []Msg{disk, full, cpu, warm}, at(30*time.Minute))
	if len(sent) != 4 || !strings.Contains(sent[3], "and 1 more") || strings.Contains(sent[3], "full") {
		t.Fatal("together:", sent[3:])
	}
	ev := Msg{key: "log:Disk sda: read or write error", Time: at(40 * time.Minute).Unix(), Level: yellow, De: "x", En: "x", event: true}
	a.step(c, "h", []Msg{ev, disk, cpu, warm}, at(41*time.Minute))
	a.step(c, "h", []Msg{ev, disk, cpu, warm}, at(42*time.Minute))
	if len(sent) != 5 {
		t.Fatal("event once a day:", len(sent))
	}
}

func TestJobs(t *testing.T) {
	d, now := t.TempDir(), time.Now()
	put := func(n, s string, age time.Duration) {
		f := filepath.Join(d, n)
		os.WriteFile(f, []byte(s), 0600)
		os.Chtimes(f, now.Add(-age), now.Add(-age))
	}
	h := time.Hour
	put("1.par", "job=snap\nstatus=active\nmonth=every\nday=every\nhour=every\nmin=0\npool=tank\n", 900*h)
	put("1.final", "ok: done", 30*time.Minute)
	put("2.par", "job=replicate\nstatus=active\nmonth=every\nday=every\nhour=2\nmin=0\nsource=tank/a\n", 900*h)
	put("2.final", "ok: done", 60*h)
	put("3.par", "job=scrub\nstatus=active\nmonth=every\nday=1\nhour=2\nmin=0\n", 900*h)
	put("3.final", "error: no pool", h)
	put("4.par", "job=snap\nstatus=manual\n", 9000*h)
	put("5.par", "job=report\nstatus=active\n", 9000*h)
	put("6.par", "job=snap\nstatus=active\nmonth=every\nday=sat\nhour=2\nmin=0\n", 200*h) // new, weekly
	is := jobIssues(d, now, 48*h)
	if len(is) != 2 || !strings.Contains(is["job:2"].en, "Replication tank/a is overdue") || !strings.Contains(is["job:3"].en, "failed") {
		t.Fatal(is)
	}
	if is = jobIssues(d, now, h); len(is) != 1 {
		t.Fatal("computer was off:", is)
	}
	for v, want := range map[string]time.Duration{"every-15": 15 * time.Minute, "5": h} {
		if g := interval(map[string]string{"month": "every", "day": "every", "hour": "every", "min": v}); g != want {
			t.Fatal(v, g)
		}
	}
}

func TestConf(t *testing.T) {
	f := filepath.Join(t.TempDir(), "c.json")
	if err := alertsSet(strings.NewReader(`{"on":true,"space":85,"off":["x","disk"],"watch":["10.0.0.2","nas.local:443"],"lang":"de"}`), f); err != nil {
		t.Fatal(err)
	}
	if a := loadAlerts(f); a.Space != 85 || len(a.Off) != 1 || len(a.Watch) != 2 || a.Lang != "de" {
		t.Fatal(a)
	}
	for _, s := range []string{`{"space":10}`, `{"watch":["-x"]}`, `{"watch":["a b"]}`, `{"temp":20}`, `[`} {
		if alertsSet(strings.NewReader(s), f) == nil {
			t.Fatal("accepted:", s)
		}
	}
	for k, g := range map[string]string{"pool:a": "pool", "log:Pool x": "pool", "log:Disk sda: e": "disk", "mem": "system", "svc:SMB": "service", "root": "space", "job:1": "backup"} {
		if groupOf(k) != g {
			t.Fatal(k, groupOf(k))
		}
	}
}
