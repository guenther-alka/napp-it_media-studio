# remote desktop session: Firefox with its own profile (the one of the screen may be open)
if [ -n "$XRDP_SESSION" ]; then PATH=/usr/lib/cs-iso/rdp:$PATH; export PATH; fi
