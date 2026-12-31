# lib.sh: language, questions and cs-team for the text tools of napp-it @PROJECT@ (read with ".", not started)
[ -n "$LANG" ] || . /etc/default/locale 2>/dev/null
case "$LANG" in de*) DE=1 ;; *) DE=0 ;; esac
b=$(tput bold 2>/dev/null); n=$(tput sgr0 2>/dev/null)
t() { if [ $DE = 1 ]; then echo "$1"; else echo "$2"; fi; }                      # one line in the language of the user
ask() { local a; read -r -p "$1" a || a=; echo "$a"; }
yes_no() { local a; a=$(ask "$1 $(t '[j/N]' '[y/N]') "); case "$a" in [jJyY]*) return 0 ;; esac; return 1; }
title() { echo; echo "${b}$1${n}"; }
team_stop() {   # cs-team ends its connections first, that takes up to 20 seconds; 1 = still running
    local i; systemctl stop cs-team-start.service; pkill -x cs-team
    for i in $(seq 1 40); do pgrep -x cs-team >/dev/null || return 0; sleep 0.5; done; return 1; }
