// cs-status: live status page of napp-it media-studio (CPU, RAM, network, pools, disks, messages).
// It only shows, it cannot change anything, and it is only for this computer (no access from the network).
//
//	cs-status serve     http://localhost:9010
//	cs-status json      prints the values once
package main

import (
	"embed"
	"encoding/json"
	"fmt"
	"io/fs"
	"log"
	"net"
	"net/http"
	"os"
	"time"
)

const address = "127.0.0.1:9010"

//go:embed web
var web embed.FS

func main() {
	switch append(os.Args[1:], "")[0] {
	case "serve":
		serve()
	case "json":
		c := newCollector()
		c.pools()
		c.smartAll()
		c.services()
		c.journal()
		c.fast()
		time.Sleep(2 * time.Second)
		c.fast()
		e := json.NewEncoder(os.Stdout)
		e.SetIndent("", " ")
		e.Encode(c.snapshot())
	default:
		fmt.Println("cs-status serve | json")
	}
}

func serve() {
	c := newCollector()
	c.loop()
	sub, _ := fs.Sub(web, "web")
	mux := http.NewServeMux()
	mux.Handle("/", http.FileServer(http.FS(sub)))
	mux.HandleFunc("/status.json", func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		json.NewEncoder(w).Encode(c.snapshot())
	})
	s := &http.Server{Addr: address, ReadHeaderTimeout: 5 * time.Second, ReadTimeout: 10 * time.Second, WriteTimeout: 20 * time.Second, IdleTimeout: time.Minute, MaxHeaderBytes: 16384}
	s.Handler = http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		host, _, _ := net.SplitHostPort(r.Host) // a web page of the internet must not read the values over a trick with DNS
		if host != "localhost" && host != "127.0.0.1" {
			http.Error(w, "only for this computer", http.StatusForbidden)
			return
		}
		if r.Method != http.MethodGet && r.Method != http.MethodHead {
			http.Error(w, "read only", http.StatusMethodNotAllowed)
			return
		}
		h := w.Header()
		h.Set("Cache-Control", "no-store")
		h.Set("Content-Security-Policy", "default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'")
		h.Set("X-Content-Type-Options", "nosniff")
		h.Set("Referrer-Policy", "no-referrer")
		mux.ServeHTTP(w, r)
	})
	log.Fatal(s.ListenAndServe())
}
