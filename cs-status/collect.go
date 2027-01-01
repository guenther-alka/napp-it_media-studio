package main

import (
	"bytes"
	"context"
	"encoding/json"
	"fmt"
	"os"
	"os/exec"
	"path/filepath"
	"regexp"
	"runtime"
	"sort"
	"strconv"
	"strings"
	"sync"
	"time"
)

// levels of the lamps
const (
	off    = 0 // grey: not used or not known
	green  = 1
	yellow = 2
	red    = 3
)

type Net struct {
	Name  string  `json:"name"`
	Up    bool    `json:"up"`
	Speed int64   `json:"speed"` // bytes per second of the link, 0 = not known
	Rx    float64 `json:"rx"`
	Tx    float64 `json:"tx"`
}

type Disk struct {
	Name   string   `json:"name"`
	Model  string   `json:"model"`
	Serial string   `json:"serial"`
	Size   int64    `json:"size"`
	Kind   string   `json:"kind"` // HDD, SSD, NVMe, USB
	Pool   string   `json:"pool"`
	State  string   `json:"state"` // state in the pool
	Read   float64  `json:"read"`
	Write  float64  `json:"write"`
	Busy   float64  `json:"busy"`
	Temp   int      `json:"temp"`
	Hours  int64    `json:"hours"`
	Smart  string   `json:"smart"` // ok, warn, failed, standby, ""
	Errors [3]int64 `json:"errors"`
	Level  int      `json:"level"`
}

type Pool struct {
	Name   string  `json:"name"`
	State  string  `json:"state"`
	Size   int64   `json:"size"`
	Alloc  int64   `json:"alloc"`
	Pct    int     `json:"pct"`
	Scan   string  `json:"scan"` // SCRUB, RESILVER or ""
	Done   float64 `json:"done"`
	Eta    int64   `json:"eta"`
	Errors int64   `json:"errors"`
	Level  int     `json:"level"`
}

type Service struct {
	Name  string `json:"name"`
	Level int    `json:"level"`
}

type Msg struct {
	Time  int64  `json:"time"`
	End   int64  `json:"end"` // 0 = still present
	Level int    `json:"level"`
	Count int    `json:"count"`
	De    string `json:"de"`
	En    string `json:"en"`
	key   string
	event bool // event of the kernel log, not a state
}

type Status struct {
	Host     string          `json:"host"`
	Version  string          `json:"version"`
	Model    string          `json:"model"`
	Kernel   string          `json:"kernel"`
	Cores    int             `json:"cores"`
	Uptime   int64           `json:"uptime"`
	Time     int64           `json:"time"`
	Level    int             `json:"level"`
	Cpu      float64         `json:"cpu"`
	CpuTemp  int             `json:"cputemp"`
	Load     string          `json:"load"`
	MemTotal int64           `json:"memtotal"`
	MemUsed  int64           `json:"memused"` // without the cache of ZFS
	Arc      int64           `json:"arc"`
	RootSize int64           `json:"rootsize"`
	RootUsed int64           `json:"rootused"`
	Zfs      string          `json:"zfs"` // ok, wait, hang
	Read     float64         `json:"read"`
	Write    float64         `json:"write"`
	Nets     []Net           `json:"nets"`
	Pools    []Pool          `json:"pools"`
	Disks    []Disk          `json:"disks"`
	Services []Service       `json:"services"`
	Msgs     []Msg           `json:"msgs"`
	Updates  int             `json:"updates"` // counted once a week by cs-update
	Blocked  []string        `json:"blocked"` // services restricted by cs-firewall
	Vpn      json.RawMessage `json:"vpn"`     // of cs-vpn, without keys
	Alert    alertInfo       `json:"alert"`
}

type alertInfo struct {
	On   bool   `json:"on"`
	Open int    `json:"open"` // problems that were sent and are still there
	Last string `json:"last"` // "ok" or the reason why the last one could not be sent
	When int64  `json:"when"`
}

type issue struct {
	level  int
	de, en string
}

type Collector struct {
	mu    sync.Mutex
	st    Status
	msgs  []*Msg
	found map[string]map[string]issue // source -> key -> issue
	smart map[string]Disk
	vdev  map[string]Disk // disk name -> pool, state, errors
	limit AlertConf       // limits for space and temperature
	last  struct {
		t         time.Time
		busy, all uint64
		net       map[string][2]uint64
		disk      map[string][3]uint64
		cpuHighs  int
		journal   float64
	}
}

func run(limit time.Duration, name string, arg ...string) ([]byte, error) {
	ctx, cancel := context.WithTimeout(context.Background(), limit)
	defer cancel()
	c := exec.CommandContext(ctx, name, arg...)
	c.Env = append(os.Environ(), "LC_ALL=C", "HOME=/root", "PATH=/usr/sbin:/usr/bin:/sbin:/bin")
	var out bytes.Buffer
	c.Stdout = &out
	done := make(chan error, 1) // a command that hangs in the kernel (suspended pool) must not stop the display
	if err := c.Start(); err != nil {
		return nil, err
	}
	go func() { done <- c.Wait() }()
	select {
	case err := <-done:
		return out.Bytes(), err
	case <-time.After(limit + time.Second):
		return nil, context.DeadlineExceeded
	}
}

func read(p string) string { b, _ := os.ReadFile(p); return strings.TrimSpace(string(b)) }
func num(s string) int64   { n, _ := strconv.ParseInt(strings.TrimSpace(s), 10, 64); return n }
func unum(s string) uint64 { n, _ := strconv.ParseUint(strings.TrimSpace(s), 10, 64); return n }
func rate(now, old uint64, sec float64) float64 {
	if now < old || sec <= 0 {
		return 0
	}
	return float64(now-old) / sec
}

func newCollector() *Collector {
	c := &Collector{found: map[string]map[string]issue{}, smart: map[string]Disk{}, vdev: map[string]Disk{}, limit: loadAlerts(alertConf)}
	c.last.net, c.last.disk = map[string][2]uint64{}, map[string][3]uint64{}
	c.st.Host, _ = os.Hostname()
	c.st.Kernel = read("/proc/sys/kernel/osrelease")
	c.st.Version = read("/usr/share/cs-iso/version")
	c.st.Cores = runtime.NumCPU()
	for _, l := range strings.Split(read("/proc/cpuinfo"), "\n") {
		if k, v, ok := strings.Cut(l, ":"); ok && strings.TrimSpace(k) == "model name" {
			c.st.Model = strings.TrimSpace(v)
			break
		}
	}
	return c
}

func (c *Collector) loop() {
	every := func(d time.Duration, f func()) {
		for {
			f()
			time.Sleep(d)
		}
	}
	c.fast()
	go every(2*time.Second, c.fast)
	go every(10*time.Second, c.pools)
	go every(30*time.Second, func() { c.services(); c.journal() })
	go func() { time.Sleep(3 * time.Second); every(10*time.Minute, c.smartAll) }()
	go func() { time.Sleep(5 * time.Second); every(time.Minute, c.extra) }()
	go c.alerting()
}

// report replaces all issues of one source, new and solved ones go into the message field
func (c *Collector) report(src string, now map[string]issue) {
	t := time.Now().Unix()
	old := c.found[src]
	for k, i := range now {
		o, there := old[k]
		if there && o.level == i.level {
			for _, m := range c.msgs { // same problem, new numbers
				if m.key == k && m.End == 0 {
					m.De, m.En = i.de, i.en
				}
			}
			continue
		}
		if there { // got worse or better: one message, not a solved and a new one
			for n, m := range c.msgs {
				if m.key == k && m.End == 0 {
					c.msgs = append(c.msgs[:n], c.msgs[n+1:]...)
					break
				}
			}
		}
		c.add(&Msg{Time: t, Level: i.level, Count: 1, De: i.de, En: i.en, key: k})
	}
	for k := range old {
		if _, there := now[k]; !there {
			c.close(k, t)
		}
	}
	c.found[src] = now
}

func (c *Collector) close(key string, t int64) {
	for _, m := range c.msgs {
		if m.key == key && m.End == 0 && !m.event {
			m.End = t
		}
	}
}

func (c *Collector) add(m *Msg) {
	c.msgs = append(c.msgs, m)
	if len(c.msgs) > 200 { // oldest solved one or event first
		for i, o := range c.msgs {
			if o.End != 0 || o.event {
				c.msgs = append(c.msgs[:i], c.msgs[i+1:]...)
				break
			}
		}
	}
}

// snapshot for the page
func (c *Collector) snapshot() Status {
	c.mu.Lock()
	defer c.mu.Unlock()
	s := c.st
	now := time.Now().Unix()
	s.Time, s.Level = now, green
	s.Msgs = make([]Msg, 0, len(c.msgs))
	for _, m := range c.msgs {
		s.Msgs = append(s.Msgs, *m)
		if (m.event && now-m.Time < 3600 || !m.event && m.End == 0) && m.Level > s.Level {
			s.Level = m.Level
		}
	}
	sort.SliceStable(s.Msgs, func(a, b int) bool {
		x, y := s.Msgs[a], s.Msgs[b]
		ax, ay := !x.event && x.End == 0, !y.event && y.End == 0
		if ax != ay {
			return ax
		}
		if ax && x.Level != y.Level {
			return x.Level > y.Level
		}
		return x.Time > y.Time
	})
	return s
}

// --- every 2 seconds: CPU, RAM, network, disks
func (c *Collector) fast() {
	now := time.Now()
	stat, mem := read("/proc/stat"), map[string]int64{}
	for _, l := range strings.Split(read("/proc/meminfo"), "\n") {
		if f := strings.Fields(l); len(f) > 1 {
			mem[strings.TrimSuffix(f[0], ":")] = num(f[1]) * 1024
		}
	}
	var arc int64
	for _, l := range strings.Split(read("/proc/spl/kstat/zfs/arcstats"), "\n") {
		if f := strings.Fields(l); len(f) == 3 && f[0] == "size" {
			arc = num(f[2])
		}
	}
	temp := cpuTemp()
	nets, netNow := readNets()
	diskNow := map[string][3]uint64{}
	for _, l := range strings.Split(read("/proc/diskstats"), "\n") {
		if f := strings.Fields(l); len(f) > 12 {
			diskNow[f[2]] = [3]uint64{unum(f[5]) * 512, unum(f[9]) * 512, unum(f[12])}
		}
	}
	rootSize, rootUsed := space("/")

	c.mu.Lock()
	defer c.mu.Unlock()
	sec := now.Sub(c.last.t).Seconds()
	if c.last.t.IsZero() {
		sec = 0
	}
	if f := strings.Fields(strings.SplitN(stat, "\n", 2)[0]); len(f) > 8 {
		var all uint64
		for _, x := range f[1:9] {
			all += unum(x)
		}
		busy := all - unum(f[4]) - unum(f[5])
		if d := all - c.last.all; c.last.all > 0 && d > 0 && all > c.last.all {
			c.st.Cpu = 100 * float64(busy-min(busy, c.last.busy)) / float64(d)
		}
		c.last.all, c.last.busy = all, busy
	}
	c.st.CpuTemp = temp
	if f := strings.Fields(read("/proc/loadavg")); len(f) > 2 {
		c.st.Load = strings.Join(f[:3], "  ")
	}
	if f := strings.Fields(read("/proc/uptime")); len(f) > 0 {
		u, _ := strconv.ParseFloat(f[0], 64)
		c.st.Uptime = int64(u)
	}
	c.st.MemTotal, c.st.Arc = mem["MemTotal"], arc
	c.st.MemUsed = max(mem["MemTotal"]-mem["MemAvailable"]-arc, 0)
	c.st.RootSize, c.st.RootUsed = rootSize, rootUsed
	for i := range nets {
		n, o := netNow[nets[i].Name], c.last.net[nets[i].Name]
		if o != [2]uint64{} {
			nets[i].Rx, nets[i].Tx = rate(n[0], o[0], sec), rate(n[1], o[1], sec)
		}
	}
	c.st.Nets, c.last.net = nets, netNow
	c.st.Read, c.st.Write = 0, 0
	disks := append([]Disk(nil), c.st.Disks...)
	for i := range disks {
		n, o := diskNow[disks[i].Name], c.last.disk[disks[i].Name]
		if o != [3]uint64{} {
			disks[i].Read, disks[i].Write = rate(n[0], o[0], sec), rate(n[1], o[1], sec)
			disks[i].Busy = min(rate(n[2], o[2], sec)/10, 100)
		}
		c.st.Read += disks[i].Read
		c.st.Write += disks[i].Write
	}
	c.st.Disks, c.last.disk, c.last.t = disks, diskNow, now

	is := map[string]issue{}
	if c.st.Cpu > 95 {
		c.last.cpuHighs++
	} else {
		c.last.cpuHighs = 0
	}
	if c.last.cpuHighs > 150 { // 5 minutes
		is["cpu"] = issue{yellow, "CPU seit über 5 Minuten voll ausgelastet", "CPU fully used for more than 5 minutes"}
	}
	if temp >= 95 {
		is["cputemp"] = issue{red, fmt.Sprintf("CPU ist sehr heiß: %d °C", temp), fmt.Sprintf("CPU is very hot: %d °C", temp)}
	} else if temp >= 85 {
		is["cputemp"] = issue{yellow, fmt.Sprintf("CPU ist heiß: %d °C", temp), fmt.Sprintf("CPU is hot: %d °C", temp)}
	}
	if t := c.st.MemTotal; t > 0 {
		p := 100 * float64(c.st.MemUsed) / float64(t)
		if p >= 95 {
			is["mem"] = issue{red, "Arbeitsspeicher ist fast voll, Programme können beendet werden", "Memory is almost full, programs may be stopped"}
		} else if p >= 88 {
			is["mem"] = issue{yellow, "Arbeitsspeicher wird knapp", "Memory is getting short"}
		}
	}
	if rootSize > 0 {
		p := 100 * float64(rootUsed) / float64(rootSize)
		if p >= 95 || p >= float64(c.limit.Space) {
			is["root"] = issue{red, fmt.Sprintf("Systemlaufwerk ist zu %.0f %% voll", p), fmt.Sprintf("System drive is %.0f %% full", p)}
		} else if p >= 88 {
			is["root"] = issue{yellow, "Systemlaufwerk ist fast voll", "System drive is almost full"}
		}
	}
	c.report("fast", is)
}

func cpuTemp() int {
	best := 0
	names, _ := filepath.Glob("/sys/class/hwmon/hwmon*/name")
	for _, n := range names {
		switch read(n) {
		case "coretemp", "k10temp", "zenpower", "cpu_thermal":
			in, _ := filepath.Glob(filepath.Dir(n) + "/temp*_input")
			for _, f := range in {
				if t := int(num(read(f)) / 1000); t > best && t < 150 {
					best = t
				}
			}
		}
	}
	return best
}

func readNets() ([]Net, map[string][2]uint64) {
	var nets []Net
	now := map[string][2]uint64{}
	all, _ := filepath.Glob("/sys/class/net/*")
	for _, p := range all {
		if _, err := os.Stat(p + "/device"); err != nil {
			continue // only real cards
		}
		n := Net{Name: filepath.Base(p), Up: read(p+"/carrier") == "1"}
		if s := num(read(p + "/speed")); n.Up && s > 0 {
			n.Speed = s * 1000000 / 8
		}
		v := [2]uint64{unum(read(p + "/statistics/rx_bytes")), unum(read(p + "/statistics/tx_bytes"))}
		// RDMA (SMB Direct) does not appear in the counters of the network card
		ib, _ := filepath.Glob(p + "/device/infiniband/*/ports/1/counters")
		for _, d := range ib {
			v[0] += unum(read(d+"/port_rcv_data")) * 4
			v[1] += unum(read(d+"/port_xmit_data")) * 4
		}
		now[n.Name] = v
		nets = append(nets, n)
	}
	sort.SliceStable(nets, func(a, b int) bool { return nets[a].Up && !nets[b].Up })
	return nets, now
}

// --- every 10 seconds: disks and pools
type vdev struct {
	Name  string          `json:"name"`
	Type  string          `json:"vdev_type"`
	Path  string          `json:"path"`
	State string          `json:"state"`
	Read  int64           `json:"read_errors"`
	Write int64           `json:"write_errors"`
	Cksum int64           `json:"checksum_errors"`
	Vdevs map[string]vdev `json:"vdevs"`
}

type zstatus struct {
	Pools map[string]struct {
		State string `json:"state"`
		Scan  struct {
			Function string `json:"function"`
			State    string `json:"state"`
			Start    int64  `json:"pass_start"`
			Examine  int64  `json:"to_examine"`
			Skipped  int64  `json:"skipped"`
			Issued   int64  `json:"issued"`
			Errors   int64  `json:"errors"`
		} `json:"scan_stats"`
		Vdevs  map[string]vdev `json:"vdevs"`
		L2     map[string]vdev `json:"l2cache"`
		Logs   map[string]vdev `json:"logs"`
		Spec   map[string]vdev `json:"special"`
		Dedup  map[string]vdev `json:"dedup"`
		Spares map[string]vdev `json:"spares"`
		Errors json.Number     `json:"error_count"`
	} `json:"pools"`
}

type zlist struct {
	Pools map[string]struct {
		Prop map[string]struct {
			Value json.Number `json:"value"`
		} `json:"properties"`
	} `json:"pools"`
}

// diskOf gives the disk of a partition: /dev/disk/by-id/...-part1 -> sda
func diskOf(path string) string {
	p, err := filepath.EvalSymlinks(path)
	if err != nil {
		return ""
	}
	n := filepath.Base(p)
	if d, err := filepath.EvalSymlinks("/sys/class/block/" + n); err == nil {
		if _, err := os.Stat(d + "/partition"); err == nil {
			return filepath.Base(filepath.Dir(d))
		}
	}
	return n
}

func (c *Collector) pools() {
	disks := listDisks()
	l := loadAlerts(alertConf)
	c.mu.Lock()
	c.limit = l
	c.mu.Unlock()
	is, vd := map[string]issue{}, map[string]Disk{}
	pools, zfs := []Pool{}, "ok"
	if _, err := os.Stat("/sys/module/zfs"); err != nil {
		zfs = "wait"
	} else {
		var zs zstatus
		var zl zlist
		out, err := run(8*time.Second, "zpool", "status", "-jP", "--json-int")
		if err == context.DeadlineExceeded {
			zfs = "hang"
			is["zfs"] = issue{red, "ZFS antwortet nicht mehr, ein Pool ist vermutlich blockiert (Platte oder Kabel prüfen)", "ZFS does not answer, a pool is probably blocked (check disk or cable)"}
		} else if json.Unmarshal(out, &zs) == nil {
			if o, e := run(8*time.Second, "zpool", "list", "-jp", "--json-int", "-o", "name,size,allocated"); e == nil {
				json.Unmarshal(o, &zl)
			}
			names := make([]string, 0)
			for n := range zs.Pools {
				names = append(names, n)
			}
			sort.Strings(names)
			for _, n := range names {
				z := zs.Pools[n]
				p := Pool{Name: n, State: z.State, Level: green}
				p.Errors, _ = z.Errors.Int64()
				p.Size, _ = zl.Pools[n].Prop["size"].Value.Int64()
				p.Alloc, _ = zl.Pools[n].Prop["allocated"].Value.Int64()
				if p.Size > 0 {
					p.Pct = int(100 * p.Alloc / p.Size)
				}
				if s := z.Scan; s.State == "SCANNING" {
					p.Scan = s.Function
					if t := s.Examine - s.Skipped; t > 0 {
						p.Done = min(100*float64(s.Issued)/float64(t), 100)
						if e := time.Now().Unix() - s.Start; e > 5 && s.Issued > 0 {
							p.Eta = int64(float64(max(t-s.Issued, 0)) / (float64(s.Issued) / float64(e)))
						}
					}
				}
				for _, m := range []map[string]vdev{z.Vdevs, z.L2, z.Logs, z.Spec, z.Dedup, z.Spares} {
					walk(m, func(v vdev) {
						if v.State == "CANT_OPEN" { // name used by zpool status without -j
							v.State = "UNAVAIL"
						}
						key := "vdev:" + n + ":" + v.Name
						name := filepath.Base(v.Path)
						d := diskOf(v.Path)
						if d != "" {
							name = d
							vd[d] = Disk{Pool: n, State: v.State, Errors: [3]int64{v.Read, v.Write, v.Cksum}}
						}
						if m := modelOf(disks, d); m != "" {
							name += " (" + m + ")"
						}
						switch {
						case v.State == "OFFLINE":
							p.Level = max(p.Level, yellow)
							is[key] = issue{yellow, fmt.Sprintf("Pool %s: Platte %s ist abgeschaltet (OFFLINE)", n, name), fmt.Sprintf("Pool %s: disk %s is switched off (OFFLINE)", n, name)}
						case v.State != "ONLINE" && v.State != "AVAIL" && v.State != "INUSE":
							p.Level = max(p.Level, red)
							is[key] = issue{red, fmt.Sprintf("Pool %s: Platte %s ist ausgefallen (%s)", n, name, v.State), fmt.Sprintf("Pool %s: disk %s has failed (%s)", n, name, v.State)}
						case v.Read+v.Write+v.Cksum > 0:
							p.Level = max(p.Level, yellow)
							is[key] = issue{yellow, fmt.Sprintf("Pool %s: Platte %s hat Fehler (Lesen %d, Schreiben %d, Prüfsumme %d)", n, name, v.Read, v.Write, v.Cksum), fmt.Sprintf("Pool %s: disk %s has errors (read %d, write %d, checksum %d)", n, name, v.Read, v.Write, v.Cksum)}
						}
					})
				}
				switch {
				case p.State == "DEGRADED":
					p.Level = red
					is["pool:"+n] = issue{red, fmt.Sprintf("Pool %s läuft mit eingeschränkter Redundanz (DEGRADED). Die Daten sind da, die defekte Platte bald ersetzen.", n), fmt.Sprintf("Pool %s runs with reduced redundancy (DEGRADED). The data are there, replace the failed disk soon.", n)}
				case p.State != "ONLINE":
					p.Level = red
					is["pool:"+n] = issue{red, fmt.Sprintf("Pool %s ist nicht verfügbar (%s)", n, p.State), fmt.Sprintf("Pool %s is not available (%s)", n, p.State)}
				}
				if p.Errors > 0 {
					p.Level = red
					is["data:"+n] = issue{red, fmt.Sprintf("Pool %s: %d Dateien sind beschädigt (zpool status -v zeigt sie)", n, p.Errors), fmt.Sprintf("Pool %s: %d files are damaged (zpool status -v shows them)", n, p.Errors)}
				}
				if p.Pct >= l.Space {
					p.Level = max(p.Level, red)
					is["full:"+n] = issue{red, fmt.Sprintf("Pool %s ist zu %d %% voll", n, p.Pct), fmt.Sprintf("Pool %s is %d %% full", n, p.Pct)}
				} else if p.Pct >= 80 {
					p.Level = max(p.Level, yellow)
					is["full:"+n] = issue{yellow, fmt.Sprintf("Pool %s ist zu %d %% voll, ab 80 %% wird er langsamer", n, p.Pct), fmt.Sprintf("Pool %s is %d %% full, it gets slower above 80 %%", n, p.Pct)}
				}
				pools = append(pools, p)
			}
		}
	}
	c.mu.Lock()
	defer c.mu.Unlock()
	old := map[string]Disk{}
	for _, d := range c.st.Disks {
		old[d.Name] = d
	}
	if zfs != "hang" {
		c.st.Pools, c.vdev = pools, vd
	} else {
		for i := range c.st.Pools {
			c.st.Pools[i].Level = red
		}
	}
	c.st.Zfs, c.st.Disks = zfs, disks
	for i := range disks {
		o := old[disks[i].Name]
		disks[i].Read, disks[i].Write, disks[i].Busy = o.Read, o.Write, o.Busy
	}
	c.merge()
	c.report("pools", is)
}

func walk(m map[string]vdev, f func(vdev)) {
	keys := make([]string, 0, len(m))
	for k := range m {
		keys = append(keys, k)
	}
	sort.Strings(keys)
	for _, k := range keys {
		if len(m[k].Vdevs) > 0 {
			walk(m[k].Vdevs, f)
		} else if v := m[k]; v.Type == "disk" || v.Type == "file" {
			f(v)
		}
	}
}

func modelOf(l []Disk, name string) string {
	for _, d := range l {
		if d.Name == name && name != "" {
			return strings.TrimSpace(d.Model + " " + d.Serial)
		}
	}
	return ""
}

func listDisks() []Disk {
	out, err := run(8*time.Second, "lsblk", "-J", "-b", "-d", "-o", "NAME,SIZE,MODEL,SERIAL,ROTA,TRAN,TYPE")
	if err != nil {
		return nil
	}
	var l struct {
		B []struct {
			Name, Model, Serial, Tran, Type string
			Size                            int64
			Rota                            bool
		} `json:"blockdevices"`
	}
	if json.Unmarshal(out, &l) != nil {
		return nil
	}
	disks := []Disk{}
	for _, b := range l.B {
		if b.Type != "disk" || b.Size == 0 || strings.HasPrefix(b.Name, "zd") || strings.HasPrefix(b.Name, "zram") || strings.HasPrefix(b.Name, "ram") {
			continue
		}
		d := Disk{Name: b.Name, Model: strings.TrimSpace(b.Model), Serial: strings.TrimSpace(b.Serial), Size: b.Size, Kind: "SSD"}
		switch {
		case b.Tran == "usb":
			d.Kind = "USB"
		case b.Tran == "nvme":
			d.Kind = "NVMe"
		case b.Rota:
			d.Kind = "HDD"
		}
		disks = append(disks, d)
	}
	return disks
}

// merge puts SMART and pool data into the list of disks and sets the lamps (locked by the caller)
func (c *Collector) merge() {
	for i := range c.st.Disks {
		d := &c.st.Disks[i]
		s, v := c.smart[d.Name+d.Serial], c.vdev[d.Name]
		d.Temp, d.Hours, d.Smart = s.Temp, s.Hours, s.Smart
		d.Pool, d.State, d.Errors = v.Pool, v.State, v.Errors
		d.Level = max(green, s.Level)
		if v.State != "" && v.State != "ONLINE" && v.State != "AVAIL" && v.State != "INUSE" {
			d.Level = red
		} else if v.Errors != [3]int64{} {
			d.Level = max(d.Level, yellow)
		}
	}
}

// --- every 10 minutes: SMART (sleeping disks are not woken up)
func (c *Collector) smartAll() {
	is, res := map[string]issue{}, map[string]Disk{}
	for _, d := range listDisks() {
		key := d.Name + d.Serial
		out, _ := run(20*time.Second, "smartctl", "-j", "-H", "-A", "-i", "-n", "standby", "/dev/"+d.Name)
		var s struct {
			Smartctl struct {
				Exit int `json:"exit_status"`
			} `json:"smartctl"`
			Power  struct{ Name string } `json:"power_mode"`
			Status *struct {
				Passed bool `json:"passed"`
			} `json:"smart_status"`
			Temp struct {
				Current int `json:"current"`
			} `json:"temperature"`
			Hours struct {
				Hours int64 `json:"hours"`
			} `json:"power_on_time"`
			Ata struct {
				Table []struct {
					ID  int `json:"id"`
					Raw struct {
						Value int64 `json:"value"`
					} `json:"raw"`
				} `json:"table"`
			} `json:"ata_smart_attributes"`
			Nvme *struct {
				Crit  int64 `json:"critical_warning"`
				Used  int64 `json:"percentage_used"`
				Media int64 `json:"media_errors"`
			} `json:"nvme_smart_health_information_log"`
			Grown int64 `json:"scsi_grown_defect_list"`
		}
		if json.Unmarshal(out, &s) != nil {
			continue
		}
		c.mu.Lock()
		o, known := c.smart[key]
		c.mu.Unlock()
		if s.Smartctl.Exit == 2 && s.Status == nil && strings.Contains(strings.ToUpper(string(out)), "STANDBY") { // asleep: keep the last values
			if known && o.Smart != "" {
				o.Smart = "standby"
			}
			res[key] = o
			continue
		}
		r := Disk{Temp: s.Temp.Current, Hours: s.Hours.Hours}
		if s.Status != nil {
			r.Smart, r.Level = "ok", green
		}
		name := strings.TrimSpace(d.Name + " (" + strings.TrimSpace(d.Model+" "+d.Serial) + ")")
		set := func(k string, l int, state, de, en string) {
			r.Level = max(r.Level, l)
			if state != "" {
				r.Smart = state
			}
			is["smart:"+key+k] = issue{l, "Platte " + name + ": " + de, "Disk " + name + ": " + en}
		}
		var realloc, pend int64
		for _, a := range s.Ata.Table {
			switch a.ID {
			case 5:
				realloc = a.Raw.Value & 0xffffffff
			case 197, 198:
				pend = max(pend, a.Raw.Value&0xffffffff)
			}
		}
		realloc = max(realloc, s.Grown)
		if realloc > 0 {
			set("realloc", yellow, "warn", fmt.Sprintf("%d ersetzte Sektoren, die Platte altert", realloc), fmt.Sprintf("%d reallocated sectors, the disk is ageing", realloc))
		}
		if pend > 0 {
			set("pend", yellow, "warn", fmt.Sprintf("%d unlesbare Sektoren, bald ersetzen", pend), fmt.Sprintf("%d unreadable sectors, replace it soon", pend))
		}
		if s.Nvme != nil {
			if s.Nvme.Used >= 90 {
				set("used", yellow, "warn", fmt.Sprintf("Lebensdauer zu %d %% verbraucht", s.Nvme.Used), fmt.Sprintf("%d %% of the lifetime is used", s.Nvme.Used))
			}
			if s.Nvme.Media > 0 {
				set("media", yellow, "warn", fmt.Sprintf("%d Datenfehler gemeldet", s.Nvme.Media), fmt.Sprintf("%d media errors reported", s.Nvme.Media))
			}
			if s.Nvme.Crit != 0 {
				set("crit", red, "failed", "meldet einen kritischen Zustand", "reports a critical state")
			}
		}
		if s.Status != nil && !s.Status.Passed {
			set("failed", red, "failed", "SMART meldet einen baldigen Ausfall, Daten sichern und ersetzen", "SMART predicts a failure, back up the data and replace it")
		}
		warm, hot := 55, 65
		if d.Kind == "NVMe" {
			warm, hot = 72, 82
		}
		if x := loadAlerts(alertConf).Temp; x > 0 {
			warm, hot = x-5, x
		}
		if r.Temp >= hot {
			set("temp", red, "", fmt.Sprintf("%d °C, viel zu heiß", r.Temp), fmt.Sprintf("%d °C, much too hot", r.Temp))
		} else if r.Temp >= warm {
			set("temp", yellow, "", fmt.Sprintf("%d °C, zu warm", r.Temp), fmt.Sprintf("%d °C, too warm", r.Temp))
		}
		res[key] = r
	}
	c.mu.Lock()
	defer c.mu.Unlock()
	c.smart = res
	c.merge()
	c.report("smart", is)
}

// --- every 30 seconds: services and errors of the system
// port: a program listens there. Without a connection, each one would be an error line in the log of cs-team
func port(p string) bool {
	h := fmt.Sprintf(":%04X", num(p))
	for _, l := range strings.Split(read("/proc/net/tcp")+"\n"+read("/proc/net/tcp6"), "\n") {
		if f := strings.Fields(l); len(f) > 3 && f[3] == "0A" && strings.HasSuffix(f[1], h) {
			return true
		}
	}
	return false
}

func (c *Collector) services() {
	is := map[string]issue{}
	_, e := run(5*time.Second, "systemctl", "-q", "is-enabled", "napp-it_cs")
	team := strings.Contains("\n"+read("/opt/csweb-gui/_cfg/team/team.par"), "\nautostart=yes")
	up := num(strings.SplitN(read("/proc/uptime"), ".", 2)[0])
	list := []Service{}
	for _, s := range []struct {
		name, port string
		want       bool
	}{{"napp-it cs", "443", e == nil}, {"cs-team", "9004", team}, {"SMB", "445", false}, {"KI / AI", "11434", false}} {
		l := off
		if port(s.port) {
			l = green
		} else if s.want && up > 900 {
			l = red
			is["svc:"+s.name] = issue{red, s.name + " läuft nicht, ist aber für den Autostart eingeschaltet", s.name + " is not running although its autostart is on"}
		}
		list = append(list, Service{s.name, l})
	}
	out, _ := run(5*time.Second, "systemctl", "--failed", "--no-legend", "--plain")
	for _, l := range strings.Split(string(out), "\n") {
		if f := strings.Fields(l); len(f) > 0 && f[0] != "zfs-load-module.service" && f[0] != "systemd-modules-load.service" {
			is["unit:"+f[0]] = issue{yellow, "Dienst " + f[0] + " ist fehlgeschlagen", "Service " + f[0] + " has failed"}
		}
	}
	var up2date struct{ Count int }
	var fw struct{ Names []string }
	json.Unmarshal([]byte(read("/var/lib/cs-iso/updates.json")), &up2date)
	json.Unmarshal([]byte(read("/etc/cs-firewall.json")), &fw)
	c.mu.Lock()
	defer c.mu.Unlock()
	c.st.Services, c.st.Updates, c.st.Blocked = list, up2date.Count, fw.Names
	c.report("services", is)
}

var kernel = []struct {
	re     *regexp.Regexp
	level  int
	de, en string
}{
	{regexp.MustCompile(`(?:I/O error, dev |critical \w+ error, dev )(\w+)`), yellow, "Platte $1: Lese- oder Schreibfehler", "Disk $1: read or write error"},
	{regexp.MustCompile(`(nvme\d+).*(?:timeout|controller is down|resetting controller)`), yellow, "NVMe $1 antwortet zeitweise nicht", "NVMe $1 does not answer at times"},
	{regexp.MustCompile(`(ata\d+(?:\.\d+)?): (?:exception|failed command|hard resetting)`), yellow, "SATA-Anschluss $1: Übertragungsfehler, Kabel oder Platte prüfen", "SATA port $1: transfer errors, check cable or disk"},
	{regexp.MustCompile(`Pool '([^']+)' has encountered an uncorrectable I/O failure`), red, "Pool $1 ist nach einem Fehler angehalten", "Pool $1 is suspended after a failure"},
	{regexp.MustCompile(`Out of memory: Killed process \d+ \(([^)]+)\)`), red, "Speicher voll, Programm $1 wurde beendet", "Out of memory, program $1 was stopped"},
	{regexp.MustCompile(`EXT4-fs error \(device (\w+)\)`), red, "Dateisystemfehler auf $1", "File system error on $1"},
	{regexp.MustCompile(`(?:\[Hardware Error\]|EDAC .*(?:CE|UE) )()`), yellow, "Hardwarefehler gemeldet (CPU oder RAM)", "Hardware error reported (CPU or RAM)"},
	{regexp.MustCompile(`usb ([\d.-]+): (?:device descriptor read|device not accepting address)`), yellow, "USB-Gerät an Anschluss $1 antwortet nicht", "USB device at port $1 does not answer"},
}

func (c *Collector) journal() {
	arg := []string{"-k", "-b", "-q", "--no-pager", "--no-hostname", "-o", "short-unix", "-p", "5"}
	c.mu.Lock()
	since := c.last.journal
	c.mu.Unlock()
	if since > 0 {
		arg = append(arg, "--since", fmt.Sprintf("@%.0f", since))
	}
	out, err := run(15*time.Second, "journalctl", arg...)
	if err != nil {
		return
	}
	c.mu.Lock()
	defer c.mu.Unlock()
	for _, l := range strings.Split(string(out), "\n") {
		ts, text, ok := strings.Cut(l, " ")
		t, err := strconv.ParseFloat(ts, 64)
		if !ok || err != nil || t <= since {
			continue
		}
		c.last.journal = max(c.last.journal, t)
		for _, k := range kernel {
			m := k.re.FindStringSubmatch(text)
			if m == nil {
				continue
			}
			key := "log:" + strings.ReplaceAll(k.en, "$1", m[1])
			if i := c.event(key); i != nil { // same error again: only count it
				i.Count++
				i.Time = int64(t)
			} else {
				c.add(&Msg{Time: int64(t), Level: k.level, Count: 1, De: strings.ReplaceAll(k.de, "$1", m[1]), En: strings.ReplaceAll(k.en, "$1", m[1]), key: key, event: true})
			}
			break
		}
	}
}

func (c *Collector) event(key string) *Msg {
	for _, m := range c.msgs {
		if m.key == key {
			return m
		}
	}
	return nil
}
