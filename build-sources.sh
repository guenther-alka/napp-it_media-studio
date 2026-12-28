#!/bin/bash
# build-sources.sh CHROOT NAME: source packages of all Debian packages in the image as NAME-sources-1.tar, -2.tar ... (each below 2 GB)
# The GPL asks for the source next to the binary: put these files into the same GitHub release as the image.
# Exact versions: from the Debian archive, older ones from snapshot.debian.org, all checked with their checksum. Downloads stay in $D for the next build.
set -e
C=$1; NAME=$2; D=${SRCDIR:-/root/iso-src}; MAX=2000000000; M=https://deb.debian.org/debian; A='main contrib non-free non-free-firmware'
SKIP=${SKIP:-fonts-noto fonts-noto-cjk fonts-noto-color-emoji}   # 1.3 GB, font license OFL: no source necessary
OWN='goose artcraft-launcher'                                      # original packages of other projects, MIT or Apache-2.0
[ -d "$C/var/lib/dpkg" ] && [ -n "$NAME" ] || { echo "usage: build-sources.sh CHROOT NAME"; exit 1; }
mkdir -p $D/lists/partial $D/files; cd $D
printf 'deb-src %s trixie %s\ndeb-src %s trixie-updates %s\ndeb-src %s trixie-backports %s\ndeb-src https://security.debian.org/debian-security trixie-security %s\n' $M "$A" $M "$A" $M "$A" "$A" > sources.list
O="-o Dir::Etc::sourcelist=$D/sources.list -o Dir::Etc::sourceparts=- -o Dir::State::lists=$D/lists -o APT::Sandbox::User=root"
apt-get $O update -qq
# packages in the image, packages for cs-install, boot loader of this computer, and sources that were built in (Built-Using)
F='${source:Package}=${source:Version}\n'
{ chroot $C dpkg-query -W -f "$F"
  for d in $C/usr/share/cs-iso/debs/*.deb; do dpkg-deb --showformat="$F" -W $d; done
  dpkg-query -W -f "$F" grub-pc-bin grub-efi-amd64-bin grub-efi-ia32-bin shim-signed shim-unsigned 2>/dev/null || true
  chroot $C dpkg-query -W -f '${Built-Using}\n' | tr ',' '\n' | sed -nE 's/^ *([^ ]+) \(= *([^)]+)\).*/\1=\2/p'
} | grep -v '^=' | sort -u > want
for p in $SKIP $OWN; do sed -i "/^$p=/d" want; done
python3 - $D $NAME $MAX "$O" "$SKIP" <<'EOF'
import sys, os, re, json, hashlib, subprocess, urllib.request, urllib.parse, time
D, NAME, MAX, O, SKIP = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4].split(), sys.argv[5]
def get(u):
    for i in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'napp-it-build'}), timeout=120)
        except Exception as e:
            err = e; time.sleep(5 * (i + 1))
    raise SystemExit('BUILD FAILED: %s: %s' % (u, err))
def ok(p, algo, h):
    if not os.path.exists(p): return False
    x = hashlib.new(algo)
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): x.update(b)
    return x.hexdigest() == h
files, snap = {}, []
for p in open(D + '/want').read().split():
    r = subprocess.run(['apt-get'] + O + ['source', '--print-uris', '--download-only', p], capture_output=True, text=True).stdout
    l = re.findall(r"^'([^']+)' (\S+) (\d+) (\w+):([0-9a-f]+)", r, re.M)
    if l:
        for u, n, s, a, h in l: files[n] = (u, a.lower().replace('sum', ''), h)
        continue
    n, v = p.split('=', 1); snap.append(p); j = json.load(get('https://snapshot.debian.org/mr/package/%s/%s/srcfiles?fileinfo=1' % (n, urllib.parse.quote(v))))
    for e in j['result']: files[j['fileinfo'][e['hash']][0]['name']] = ('https://snapshot.debian.org/file/' + e['hash'], 'sha1', e['hash'])
print('sources: %d packages, %d files, %d packages from snapshot.debian.org' % (len(open(D + '/want').read().split()), len(files), len(snap)), flush=True)
for n, (u, a, h) in sorted(files.items()):
    p = D + '/files/' + n
    if ok(p, a, h): continue
    with get(u) as r, open(p + '.new', 'wb') as f:
        for b in iter(lambda: r.read(1 << 20), b''): f.write(b)
    if not ok(p + '.new', a, h): raise SystemExit('BUILD FAILED: checksum of ' + n)
    os.rename(p + '.new', p)
for n in os.listdir(D + '/files'):
    if n not in files: os.remove(D + '/files/' + n)
vol = []   # big files first, each into the first volume with enough space
for n in sorted(files, key=lambda n: -os.path.getsize(D + '/files/' + n)):
    s = (os.path.getsize(D + '/files/' + n) + 1535) // 512 * 512
    for v in vol:
        if v[0] + s < MAX - 100000: v[0] += s; v[1].append(n); break
    else: vol.append([s, [n]])
for i, v in enumerate(vol, 1):
    open(D + '/vol', 'w').write('\n'.join(sorted(v[1])) + '\n'); t = '%s-sources-%d.tar' % (NAME, i)
    subprocess.run(['tar', '--format=gnu', '--owner=0', '--group=0', '-cf', t, '-C', D + '/files', '-T', D + '/vol'], check=True)
    print(os.path.basename(t), os.path.getsize(t), len(v[1]), 'files')
EOF
