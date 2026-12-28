#!/bin/bash
# build-usb.sh: makes the USB stick image <project>.usb out of a finished build (called by build.sh)
#   partition 1  FAT32 "MEDIASTUDIO": boot (UEFI + BIOS), live system, folder "packages" (writable under Windows too)
#   partition 2  ext4 "persistence": keeps all settings, grows to the size of the stick at the first start (cs-live)
set -e -o pipefail
BIN=$1; IMG=$2; LABEL=${3:-MEDIASTUDIO}; PERS=${PERS:-128}; FREE=${FREE:-16}   # MiB: persistence partition in the image (grows at the first start), free space of partition 1
T=$(mktemp -d); M=$(( $(du -sm --exclude=live/vmlinuz --exclude=live/initrd.img $BIN | cut -f1) + 60 + FREE ))
rm -f $IMG; truncate -s $((M+PERS+2))M $IMG
printf 'label: dos\nstart=1MiB, size=%dMiB, type=c, bootable\nstart=%dMiB, size=%dMiB, type=83\n' $M $((M+1)) $PERS | sfdisk -q $IMG
L=$(losetup -fP --show $IMG); trap 'set +e; umount $T 2>/dev/null; losetup -d $L 2>/dev/null; rmdir $T 2>/dev/null' EXIT
mkfs.vfat -F 32 -n $LABEL ${L}p1 >/dev/null; mount ${L}p1 $T
# the kernel is there twice (hard links in the ISO), FAT has no links: only the names with version, used by the boot menu
rsync -rtL --no-perms --no-owner --no-group --exclude=/live/vmlinuz --exclude=/live/initrd.img --exclude=/debian --exclude=/isolinux --exclude=/tools --exclude=/install $BIN/ $T/
mkdir -p $T/packages; printf 'Optional: put zfs-modules-<kernel>.deb here (made by the system after the first build, /var/lib/cs-iso/).\r\nThen OpenZFS is installed within seconds instead of being built.\r\n' > $T/packages/readme.txt
grub-install --target=i386-pc --boot-directory=$T/boot --modules="part_msdos fat" $L 2>&1 | tail -1
sync; umount $T
mkfs.ext4 -q -b 4096 -L persistence -E lazy_itable_init=1,resize=268435456 ${L}p2; mount ${L}p2 $T; echo '/ union' > $T/persistence.conf; mkdir -m 755 $T/rw $T/work; umount $T   # without rw the very first start in read-only mode ends in a kernel panic (live-boot)
fsck.vfat -n ${L}p1 | tail -1; e2fsck -fn ${L}p2 2>&1 | tail -1
echo "USB image $(basename $IMG): $(du -m --apparent-size $IMG | cut -f1) MB"
