#!/bin/bash
# build.sh: builds the napp-it live/install ISO (run as root on Debian 13 in the folder of this file)
#   ./build.sh            image without a finished OpenZFS module (built at the first start), package beside the ISO
#   ZFS_PREBUILT=1 ./build.sh   finished module in the image
set -e -o pipefail
SRC=$(cd "$(dirname "$0")" && pwd); W=${W:-/root/iso-work}; DL=/root/iso-dl; OUT=/root/iso-out; GH=https://github.com
PROJECT=${PROJECT:-media-studio}   # name: napp-it <PROJECT>, also host name and file name (letters, digits, -; at most 15 characters)
SUBTITLE=${SUBTITLE:-AI managed Debian on USB with ZFS Web-GUI, SMB Direct with Windows-alike ACL, server-side copy, snaps as previous versions, LDAP Server, Team Cloud, ArtCraft Apps and Proxmox VM Launcher}
VER=${VER:-$(tr -d "\r\n " < $SRC/VERSION)}; NAME=$PROJECT-$VER   # 0.1rc1, 0.1rc2 ... 0.1; tag of the GitHub release: v$VER
mkdir -p $W $DL $OUT; cd $W; lb clean >/dev/null 2>&1 || true; rm -rf config auto versions.new
lb config noauto --mode debian --distribution trixie --architecture amd64 \
  --archive-areas "main contrib non-free non-free-firmware" --backports true --security true --updates true \
  --binary-images iso-hybrid --linux-flavours amd64 --linux-packages "linux-image linux-headers" \
  --bootloaders "grub-pc grub-efi" --debian-installer none --memtest none --chroot-squashfs-compression-type zstd --chroot-squashfs-compression-level 19 --apt-recommends false --firmware-chroot false --firmware-binary false \
  --bootappend-live "boot=live components quiet hostname=$PROJECT" \
  --iso-application "napp-it $PROJECT" --iso-publisher "napp-it.org" --iso-volume "NAPPIT_$(echo $PROJECT | tr a-z- A-Z_)" --checksums sha256
mkdir -p config/bootloaders
cp -a /usr/share/live/build/bootloaders/grub-pc config/bootloaders/
cp -a $SRC/config/. config/
mkdir -p config/includes.binary config/includes.chroot/usr/share/cs-iso; cp $SRC/README.md config/includes.binary/README.md; cp $SRC/README.md config/includes.chroot/usr/share/cs-iso/README.md

# --- ArtCraft: unchanged original packages, checked with SHA256SUMS of the release
mkdir -p config/packages.chroot; : > config/package-lists/artcraft.list.chroot
gh_get() { # repo regex -> file in $DL (name printed)
  local j n c=$DL/api_${1//\//_}.json   # release data are kept for 12 h: GitHub allows 60 anonymous calls per hour
  [ -s $c ] && [ -n "$(find $c -mmin -720)" ] || { curl -fsSL -o $c.new https://api.github.com/repos/$1/releases/latest && mv $c.new $c || { rm -f $c.new; echo "GitHub API: no answer for $1 (limit?)" >&2; return 1; }; }
  j=$(cat $c); n=$(echo "$j" | jq -r --arg r "$2" '[.assets[].name|select(test($r))][0]')
  [ -n "$n" ] && [ "$n" != null ] || { echo "no asset $2 in $1" >&2; return 1; }
  local u=$GH/$1/releases/download/$(echo "$j" | jq -r .tag_name); echo "$j" | jq -r .tag_name > $DL/$n.tag
  [ -f $DL/$n ] && [ "$(cat $DL/$n.got 2>/dev/null)" = "$(cat $DL/$n.tag)" ] || { curl -fsSL -o $DL/$n $u/$n && cp $DL/$n.tag $DL/$n.got; }
  if [ "$3" = github ]; then   # no checksum file in the release: digest of the GitHub API
    echo "$(echo "$j" | jq -r --arg n "$n" '.assets[]|select(.name==$n).digest' | sed 's/^sha256://')  $n" | (cd $DL; sha256sum -c - >&2) || return 1; echo $n; return; fi
  curl -fsSL $u/SHA256SUMS.txt | grep -E "[ *](\./)?$n\$" | sed "s|[ *]*\(\./\)\?$n\$|  $n|" | (cd $DL; sha256sum -c - >&2) || { echo "checksum of $n wrong" >&2; return 1; }
  echo $n; }
# only the launcher is in the image, it loads the apps from the internet
for r in craft-launcher; do
  n=$(gh_get storytold/$r 'linux-x86_64\.deb$'); p=$(dpkg-deb -f $DL/$n Package); v=$(dpkg-deb -f $DL/$n Version)
  cp $DL/$n "config/packages.chroot/${p}_${v//:/%3a}_amd64.deb"; echo $p >> config/package-lists/artcraft.list.chroot; echo "$p $v" >> $W/versions.new
done
# --- Goose, AI assistant (Apache-2.0): unchanged package of the project
n=$(gh_get aaif-goose/goose '^goose_[0-9.]+_amd64\.deb$' github); cp $DL/$n config/packages.chroot/$n; echo goose >> config/package-lists/artcraft.list.chroot; echo "goose $(dpkg-deb -f $DL/$n Version)" >> $W/versions.new
ln -sf mediastudio-config config/includes.chroot/usr/sbin/cs-config   # short old name
# --- napp-it cs from napp-it.org (NAPPIT_ZIP=file: other version), without the settings folder, Windows Perl and proxies of other systems
B=config/includes.chroot/opt/csweb-gui; mkdir -p $B; Z=${NAPPIT_ZIP:-$DL/napp-it_cs.zip}
[ -n "$NAPPIT_ZIP" ] || { [ -s $Z ] && O="-z $Z" || O=; curl -fsSL $O -o $Z https://www.napp-it.org/doc/downloads/napp-it_cs.zip; }
unzip -q -o $Z 'csweb-gui/*' -x 'csweb-gui/_cfg/*' 'csweb-gui/tmp/*' '*/_doc.disabled/*' '*.lock' -d config/includes.chroot/opt
find $B/data/cs_server/proxy -mindepth 1 -maxdepth 1 -type d ! -name 'linux*' -exec rm -rf {} +; mkdir -p $B/tmp $B/_cfg/{edit,group,jobs,keys,maps,monitor,s3,webserver}
echo "napp-it cs $(sed -n 's/^\$sys{"version"}="\([^"]*\)".*/\1/p' $B/data/wwwroot/cgi-bin/admin.pl | head -1)" >> $W/versions.new
# --- cs-team from its release on GitHub
n=$(gh_get guenther-alka/cs-team '^cs-team-linux-amd64$' github); mkdir -p $B/_my/tools/cs-team/linux.amd64; install -m 755 $DL/$n $B/_my/tools/cs-team/linux.amd64/cs-team; echo "cs-team $(cat $DL/$n.tag)" >> $W/versions.new
# web apps and cs-imageindex are not in the image (290 MB), cs-craft loads them at the first start
# --- icons of the apps for the ArtCraft Launcher, unchanged, out of their sources (the apps themselves are loaded later: too large for the image)
I=config/includes.chroot/usr/share/cs-iso/icons; mkdir -p $I; RAW=https://raw.githubusercontent.com
for r in anicraft cadcraft craft-anything deckcraft designcraft effectcraft figcraft filmcraft gridcraft lightcraft materialcraft pdfcraft photocraft soundcraft texturecraft vectorcraft wordcraft; do
  [ -s $DL/icon_$r.svg ] && [ -n "$(find $DL/icon_$r.svg -mtime -30)" ] || { v=$(curl -fsSL $GH/storytold/$r/releases/latest/download/SHA256SUMS.txt | sed -n "s/.*$r-\([0-9][0-9.]*\)-linux-x86_64\.deb\$/\1/p" | head -1); p=$RAW/storytold/$r/v$v/assets/app-icon/hicolor
    curl -fsSL -o $DL/icon.new $p/scalable/apps/ai.storyteller.$r.svg || { curl -fsSL -o $DL/icon.png $p/256x256/apps/ai.storyteller.$r.png   # no vector picture
      echo "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 256 256\"><image width=\"256\" height=\"256\" href=\"data:image/png;base64,$(base64 -w0 $DL/icon.png)\"/></svg>" > $DL/icon.new; }; mv $DL/icon.new $DL/icon_$r.svg; }
  cp $DL/icon_$r.svg $I/$r.svg
done
[ -s $I/mailcraft.svg ] || cp config/includes.chroot/usr/share/cs-iso/addons/mailcraft.svg $I/mailcraft.svg
# --- cs-status, the live status page, belongs to this project: built from its sources (standard library of Go only)
command -v go >/dev/null || apt-get install -y -qq golang-go >/dev/null
mkdir -p config/includes.chroot/usr/sbin; (cd $SRC/cs-status; CGO_ENABLED=0 GOFLAGS=-buildvcs=false go build -trimpath -ldflags '-s -w' -o $W/config/includes.chroot/usr/sbin/cs-status .); echo "cs-status $VER" >> $W/versions.new
mkdir -p config/includes.chroot/usr/share/cs-iso/status; cp $SRC/cs-status/web/* config/includes.chroot/usr/share/cs-iso/status/   # the same page for the window Status
# --- studio-imager: for the image and as single programs of the release (Linux, Windows)
SI() { (cd $SRC/studio-imager; CGO_ENABLED=0 GOFLAGS=-buildvcs=false GOOS=$1 go build -trimpath -ldflags "-s -w -X main.version=$VER" -o "$2" .); }
mkdir -p config/includes.chroot/usr/bin; SI linux $W/config/includes.chroot/usr/bin/studio-imager; echo "studio-imager $VER" >> $W/versions.new
# --- napp-it cs tools from their releases
for r in cs-sync cs-aihelp cs-send cs-sleeper; do n=$(gh_get guenther-alka/$r "^$r-linux\\.amd64\\.tar\\.gz\$" github); mkdir -p $B/_my/tools/$r; tar -xzf $DL/$n -C $B/_my/tools/$r; done
for r in cs-console cs-freeze4snap cs-s3gateway cs-stream; do n=$(gh_get guenther-alka/$r "^$r-linux-amd64\$" github); mkdir -p $B/_my/tools/$r/linux.amd64; install -m 755 $DL/$n $B/_my/tools/$r/linux.amd64/$r; done
# binaries in $CS_NEW (names cs-team, cs-aihelp ...) replace the released ones, for a test before their release
CS_NEW=${CS_NEW:-/root/cs-new}; for f in $CS_NEW/cs-*; do [ -f "$f" ] || continue; r=$(basename $f); install -m 755 $f $B/_my/tools/$r/linux.amd64/$r; echo "NOTE: $r from $CS_NEW, not from the release"; echo "$r test build" >> $W/versions.new; done
for r in cs-sync cs-aihelp cs-send cs-sleeper cs-console cs-freeze4snap cs-s3gateway cs-stream; do chmod 755 $B/_my/tools/$r/linux.amd64 $B/_my/tools/$r/linux.amd64/$r; [ -x $B/_my/tools/$r/linux.amd64/$r ] || { echo "$r is missing"; exit 1; }; echo "$r $(cat $DL/$r-linux*.tag | head -1)" >> $W/versions.new; done
grep -rlIE --exclude-dir=csweb-gui '@(PROJECT|VERSION)@' config | xargs -r sed -i "s/@PROJECT@/$PROJECT/g; s/@SUBTITLE@/$SUBTITLE/g; s/@VERSION@/$VER/g"
cp $SRC/media-studio.info $B/data/howto.ai/media-studio.info   # knowledge for the AI Helpdesk: the state of this version, not the one in the napp-it cs package
echo "napp-it $PROJECT $VER ($(date +%F))" > config/includes.chroot/usr/share/cs-iso/version
chmod -R go-w,u+rwX config/includes.chroot; find config/includes.chroot -name '*.lock' -delete; chown -R root:root config/includes.chroot
chmod 755 config/includes.chroot/usr/lib/cs-iso/* config/includes.chroot/usr/lib/cs-iso/rdp/* config/includes.chroot/usr/sbin/* config/includes.chroot/usr/bin/*
[ -n "$ZFS_PREBUILT" ] && { mkdir -p config/includes.chroot/root; : > config/includes.chroot/root/zfs.prebuilt; }
lb build 2>&1 | tee $W/build.log | grep -E '^P: |^E: |cs-iso|ERROR' || true
[ -n "$ZFS_PREBUILT" ] || [ -z "$(find chroot -xdev \( -name 'zfs.ko*' -o -name 'zfs-modules-*.deb' \) | head -1)" ] || { echo "BUILD FAILED: finished OpenZFS module in the image"; exit 1; }
[ -f live-image-amd64.hybrid.iso ] || { echo "BUILD FAILED"; tail -30 $W/build.log; exit 1; }
rm -f $OUT/*.deb $OUT/*.packages.txt; cp chroot/root/iso-out/*.deb $OUT/ 2>/dev/null || true
rm -f $OUT/*.tar $OUT/*.tgz $OUT/*.iso $OUT/*.usb $OUT/studio-imager* $OUT/*.zip $OUT/*.squashfs $OUT/*.sha256 $OUT/*.versions.txt; mv live-image-amd64.hybrid.iso $OUT/$NAME.iso; echo "napp-it $PROJECT $VER" > $OUT/$NAME.versions.txt; cat $W/versions.new >> $OUT/$NAME.versions.txt; rm $W/versions.new;
chroot chroot dpkg-query -W -f '${Package} ${Version}\n' linux-image-amd64 zfs-dkms zfsutils-linux rdma-core firefox-esr xfce4 mesa-vulkan-drivers >> $OUT/$NAME.versions.txt
chroot chroot dpkg-query -W -f '${Package} ${Version} ${source:Package} ${source:Version}\n' > $OUT/$NAME.packages.txt   # all packages with their Debian source
for p in xserver-xorg-input-libinput xserver-xorg-video-all xfwm4 lightdm network-manager qemu-guest-agent spice-vdagent; do grep -q "^$p " $OUT/$NAME.packages.txt || { echo "MISSING in the image: $p"; exit 1; }; done   # 0.4.0 had no mouse and keyboard: xorgxrdp provides xorg-driver-input
SI linux $OUT/studio-imager-linux-amd64; SI windows $OUT/studio-imager-windows-amd64.exe
# source packages for the release (NO_SOURCES=1: not for a test)
[ -n "$NO_SOURCES" ] && echo "NOTE: no source packages, only for tests, do not publish" || bash $SRC/build-sources.sh $W/chroot $OUT/$NAME
# update package for installed systems (mediastudio-config, item 10)
(cd $W/config/includes.chroot; tar -czf $OUT/$PROJECT-update.tgz --owner=0 --group=0 usr/sbin/cs-* usr/sbin/mediastudio-config usr/sbin/goose-config usr/bin/studio-imager usr/lib/cs-iso usr/share/cs-iso usr/share/applications/cs-iso-* usr/share/polkit-1/actions/org.napp-it.* usr/local/share/icons usr/local/share/applications etc/systemd/system/cs-* etc/profile.d/cs-rdp.sh etc/systemd/system/napp-it_cs.service etc/systemd/system.conf.d/cs-stop.conf etc/systemd/user.conf.d/cs-stop.conf etc/systemd/system/user@.service.d/cs-stop.conf etc/udev/rules.d/80-cs-zvol.rules etc/udev/rules.d/90-cs-chelsio.rules etc/systemd/system/power-profiles-daemon.service.d/cs-laptop.conf etc/modprobe.d/cs-media-studio.conf etc/xdg/autostart/cs-welcome.desktop usr/share/lightdm/lightdm.conf.d/50-cs-users.conf)
(cd $OUT; sha256sum $NAME.iso studio-imager-* $PROJECT-update.tgz $(ls $NAME-sources-*.tar 2>/dev/null) > $NAME.sha256; ls -la; [ $(stat -c %s $NAME.iso) -lt 2147483648 ] || echo "NOTE: $NAME.iso is over 2 GB (limit of GitHub releases)"); echo BUILD-DONE
