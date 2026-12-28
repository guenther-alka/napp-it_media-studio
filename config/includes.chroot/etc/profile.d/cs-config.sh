# console without desktop: questions/menu at the first start, later the status
if [ "$(tty 2>/dev/null)" = /dev/tty1 ] && [ -n "$PS1" ] && ! systemctl -q is-active display-manager; then
    if [ -f /var/lib/cs-iso/config.done ]; then sudo /usr/sbin/mediastudio-config --status; echo; echo "mediastudio-config = settings"; else sudo /usr/sbin/mediastudio-config --first; fi
fi