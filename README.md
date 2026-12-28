# napp-it media-studio

**AI managed Debian on USB with ZFS Web-GUI, SMB Direct with Windows-alike ACL, server-side copy, snaps as previous versions, LDAP Server, Team Cloud, ArtCraft Apps and Proxmox VM Launcher**

Linux media workstation, video server, team cloud and NAS from a USB stick.

A Debian 13 live system for a USB stick or USB disk (a USB SSD is best). It is a media workstation and, at the same time, an SMB / SMB Direct (RDMA) video server and ZFS NAS. **Status: first release candidate.**

**Download:** [Releases](https://github.com/guenther-alka/napp-it_media-studio/releases) · **Manual (PDF):** [English](https://www.napp-it.org/pdf/napp-it_media-studio_en.pdf) · [Deutsch](https://www.napp-it.org/pdf/napp-it_media-studio_de.pdf)

## What is inside

- **Desktop:** XFCE, Firefox, VLC, ffmpeg, Midnight Commander
- **ArtCraft apps:** FilmCraft (video editor), EffectCraft (motion graphics) and PhotoCraft (photos) as icons on the desktop, loaded from the internet at the first start or with the first click. The ArtCraft Launcher loads all other apps. WordCraft, GridCraft, DeckCraft, PdfCraft, DesignCraft, PhotoCraft, FilmCraft, EffectCraft and SoundCraft are loaded as web versions for the browser and cs-team
- **napp-it cs tools:** cs-sync, cs-stream, cs-send, cs-freeze4snap, cs-sleeper, cs-console, cs-s3gateway and cs-aihelp (AI Helpdesk) are included, cs-imageindex is loaded with the web apps
- **NVIDIA cards:** the free driver works at once. If `mediastudio-config` finds an NVIDIA card while loading the programs, it offers the NVIDIA driver from Debian (150 MB, Secure Boot off, not yet tested on real hardware)
- **Read-only start:** a boot menu entry starts the stick with all its programs and settings, but writes nothing to it. Changes stay in RAM and are gone at power off, unless `mediastudio-config`, item 9, writes them to the stick. ZFS pools stay writable. Move the data of cs-team to a pool before (`mediastudio-config`, item 8)
- **napp-it cs:** web GUI for ZFS storage, https://localhost/
- **cs-team:** SMB server with SMB Direct (RDMA), calendar, files, text and calc for teams, https://localhost:9004/
- **Status page:** desktop icon *Status*, http://localhost:9010/. Lamps and gauges for CPU, RAM, network, pools and disks, with a field for errors in plain words. It only shows and changes nothing. Only for this computer, not reachable from the network. Source: `cs-status/`, Go without other libraries
- **OpenZFS** from Debian backports
- **Network:** drivers and firmware for common cards. RDMA: Mellanox from ConnectX-3, Intel E810/E820/X722, Chelsio T4 to T6
- **AI assistant Goose** (Apache-2.0, Agentic AI Foundation at the Linux Foundation, no account needed): knows this system, asks before every action and has no administrator rights unless you allow them. `goose-config` sets the model or an LLM with API key, the safety rules, the ArtCraft apps and own MCP servers. Optional: Ollama with a local model, chosen by the memory of the graphics card (see below)
- **ArtCraft and Goose:** the apps have MCP servers. Goose can cut video, edit photos, and read and write XLSX, DOCX and PDF with them. **This needs a large LLM such as DeepSeek 4, Claude 5 (Anthropic) or Mistral Large 4**, directly at the provider or over OpenRouter (API key); a local model rather needs a graphics card with 24 GB for it and is less reliable. Switch on only what you need: `goose-config`, item 4

## Files

| File | Content |
|---|---|
| `media-studio-<version>.usb` | image for a USB stick or USB disk (recommended): keeps all settings |
| `media-studio-<version>.iso` | for a VM, a DVD or to install to a disk |

## Versions

`0.1rc1`, `0.1rc2` ... are release candidates for tests, `0.1` is the release after them. The number is in the file name, the boot menu and at the top of `mediastudio-config`. For a build it is in the file `VERSION`, the GitHub release gets the tag `v` + number.

## Please note: answers of the local AI are often wrong

The model for computers without a graphics card is very small. **Simple models like this often give wrong answers, and they sound convincing all the same.** Use it for simple questions, translations and summaries only.

- Never run commands it suggests without checking them, above all commands for disks, pools and user rights. A wrong command can destroy data.
- **For real help switch to a large cloud model** (for example from Anthropic or OpenAI, needs an API key): Goose: `goose-config`, item 2. napp-it cs: System > Services > AI Helpdesk, mode "provider". In cs-team: Settings > AI.
- Privacy: with a cloud model your questions and their context leave your computer and go to the provider. The local model works only on this computer.
- Which local model? The first setup marks the one for the NVIDIA card, Enter is enough. All four understand pictures and can use tools. The sizes of the cards are calculated, not yet tested on real hardware.

| Use | Graphics card | Model | Download |
|---|---|---|---|
| only for tests | none necessary | Qwen 3.5 4B | 3.4 GB |
| simple tasks | 8 GB | Qwen 3.5 9B | 6.6 GB |
| technical and office tasks | 16 GB | Ministral 3 14B | 9.1 GB |
| media apps controlled by the local AI too | rather 24 GB | Qwen 3.8 27B | 18 GB |
| important projects | | large cloud LLM | |

- Other models: `goose-config`, item 1, enter the name as on ollama.com/library. The four suggestions are in `usr/share/cs-iso/models.txt` and are checked for every new version; `mediastudio-config`, item 14, then offers the new model.
- Goose can run commands on this computer. Keep the questions before every action on, read every command and use "Allow once", not "Always allow". Administrator rights are off by default: Goose is started with "no new privileges", so `sudo` cannot work even if the model tries it.

## Recommended way

1. **Start from the USB stick** and answer the questions for passwords and SSH.
2. **Load the programs**, Enter is enough: FilmCraft, EffectCraft, PhotoCraft, the web apps and the local AI (Ollama and a small model), about 6.5 GB. They are not in the image to keep it small. Later: `mediastudio-config`, item 20. The AI Helpdesk in napp-it cs and the assistant in cs-team use the loaded model automatically.
3. **Install** to a hard disk, SSD or another USB stick: `mediastudio-config`, item 10, 11 or 12. Programs, models and settings are copied.
4. **Clone the boot stick** as a spare: `mediastudio-config`, item 13.
5. **Recommended: enter a large cloud model** with your own API key (`goose-config`, item 2) and let the AI do special setup steps, for example pools, shares, network, RDMA, VMs or replication.

Step 3 is optional, the stick can be used permanently without an installation. Without AI just skip steps 2 and 5.

## Start

1. **Stick or USB disk: write `media-studio-<version>.usb`** with Rufus, balenaEtcher or dd (16 GB or more, 32 GB recommended, all data on it is lost). Settings are kept on the stick from the beginning, the storage area grows to the full size at the first start. For a VM, a DVD or to install only: `media-studio-<version>.iso` (on a stick in Rufus **DD mode**).
2. Start the computer from it. Secure Boot has to be off, or enrol the key: `sudo mokutil --import /var/lib/dkms/mok.pub`
3. Answer the questions for the root password and SSH, then the menu `mediastudio-config` opens (network, ZFS pool, SMB share, RDMA, updates and more).
4. **Keep your settings** (only with the .iso, the .usb does it already): `mediastudio-config`, item 9, makes a storage area on the free part of the stick. Without it everything except data on your own disks is lost at power off. The stick then holds passwords and keys, please keep it safe.

The OpenZFS module is not part of the ISO. It is built from the included source at the first start, without internet, in about 2 to 5 minutes. With the storage area this happens only once.

Faster, optional: after the build the finished package is in `/var/lib/cs-iso/zfs-modules-<kernel>.deb`. Copy it to a folder `packages` on the boot stick (the .usb image has this folder, also writable under Windows) or on any stick or partition with the label `CSPACKAGES`; then it is installed at the start within seconds. It fits only this kernel (this ISO).

napp-it cs and cs-team: user `admin` with the password of the first setup. If none was set, the random start password is on the desktop in "Login data". The live user is `user`, password `live`; it cannot sign in over SSH.

## Install to a disk or another stick

`mediastudio-config` copies the **running** system: programs, updates, settings, passwords and the OpenZFS module are kept, only the live user is replaced by your own one. All data on the target disk are deleted.

| Item | Target | Starts with |
|---|---|---|
| 10 | hard disk or SSD, ext4 | UEFI and BIOS (GRUB) |
| 11 | hard disk, SSD or mirror of two disks, ZFS with boot environments | UEFI only (ZFSBootMenu) |
| 12 | another USB stick or USB disk, ZFS with boot environments | UEFI only (ZFSBootMenu) |
| 13 | clone of this boot stick as a spare: same passwords, keys, users and data, larger or smaller stick possible | like this stick |

- **Use good disks and sticks.** A system on ZFS writes more than the live stick. For item 12 a USB SSD or a fast brand stick from 16 GB is recommended.
- **ZFSBootMenu** (about 80 MB) is not in the image, it is loaded from github.com/zbm-dev/zfsbootmenu when needed. Offline: put `zfsbootmenu-release-x86_64-...EFI` into the folder `packages` of the stick.
- **Boot environments:** `mediastudio-config`, item 17: create, choose, delete. An update (item 14) creates one automatically, so the state before the update can be started again. Users (/home), cs-team data and AI models are outside of the boot environments and are not changed by going back.
- Do not run `zpool upgrade` on rpool or usbpool, the boot manager has to know all features of the pool.
- Sticks copied with dd have the same pool ID. That does not matter as long as two of them are never used at the same computer at the same time.
- Secure Boot has to be off.

## Run a VM of a Proxmox server

`mediastudio-config`, item 18, or `cs-vm`: starts full virtual machines (KVM/QEMU) of a Proxmox server from a napp-it replication. Not for containers (LXC).

1. On Proxmox: napp-it cs replication job, **recursive**, "Include regular folders" = `/etc/pve`, target is a pool of this computer. The same works with a pool moved here that has such snaps.
2. `cs-vm setup` installs QEMU, UEFI, TPM and a viewer (about 40 MB).
3. `cs-vm import`: choose the snap and the VM. The disks are clones of the snap (at once, nearly no space) or full copies. The replication goes on unchanged.
4. `cs-vm start ID`: **test** (own NAT network, the original may run), **moved** (same MAC and IP, the original must be off) or **copied** (new MAC, new IP by DHCP; change a static IP inside the VM).
5. `cs-vm stop ID`, `view ID`, `auto ID` (start with the computer), `destroy ID` (deletes only the imported copy).

Passed-through cards are not taken over, ISO files have to be copied to `/<pool>/vm/iso`. Proxmox is a registered trademark of Proxmox Server Solutions GmbH, this project is not connected with them.

## Make your own master stick and clone it

A clone has everything on board and needs no internet.

1. Write `media-studio-<version>.usb` to a stick (32 GB recommended) and start it. OpenZFS is built once.
2. Load the apps you want with the ArtCraft Launcher.
3. Optional: `mediastudio-config`, item 16, loads Ollama and a model. Answer the question about the pool with **no**, so that the model is on the stick.
4. Optional: `mediastudio-config`, item 14, updates.
5. `mediastudio-config`, item 15, **reset for cloning**: deletes passwords, keys, settings, cs-team data and the live user, keeps OpenZFS, programs, updates, Ollama and models, and switches the computer off. Without this step all clones would have the same passwords and keys.
6. Copy the whole stick 1:1 (Rufus: save as image, or `dd`). The new stick must not be smaller, not even by a few MB.

Every clone starts with the first setup. If you give clones to others, a finished OpenZFS module is passed on (license question GPL/CDDL), and deleted data may be recoverable: item 15 offers to overwrite the free space.

## SMB shares and cs-team data

- `mediastudio-config`, item 6 creates a ZFS share. Default: open for everybody in the network (`guest` / `guest`, no signing, no encryption, fastest way for a protected editing network), or only for cs-team users with password and ACL. Change it per share in cs-team: Settings > SMB. Without a share nothing is open.
- cs-team works without a ZFS pool, its data are in `/opt/cs-team-data` on the stick. For permanent use move them to a pool: `mediastudio-config`, item 8.

## Updates

**Live stick:** write the new image to a second stick and take your settings with you: `mediastudio-config`, item 19 on the old stick (saves them on the pool), item 5 and 19 on the new one. The old stick stays as it is, it is the way back. In between, item 14 updates Debian, the kernel stays at the version of the image.

**Installed system:** `mediastudio-config`, item 14: first mediastudio-config, cs-install and cs-vm from the latest release of this project, then the local AI (newer Ollama, better model of the new list), then Debian, kernel and OpenZFS. On a system with ZFS a boot environment with the old state is made before.

**napp-it cs, cs-team and web apps** have their own versions: napp-it cs in the browser, About > Frontend Update, Backend Update, CS Tools Download and Webcraft Downloads. `mediastudio-config`, item 14, also updates the media and web apps, the ArtCraft launcher its own apps.

## Build

On a computer or VM with Debian 13, 60 GB free space and internet, as root:

```
apt install live-build git curl unzip jq
git clone https://github.com/guenther-alka/napp-it_media-studio
cd napp-it_media-studio && ./build.sh
```

After about 15 minutes `/root/iso-out` has `media-studio-<version>.iso`, `media-studio-<version>.usb`, `media-studio-update.tgz` (for item 14 of installed systems), checksums, the list of versions, the list of all packages and the Debian source packages (`-sources-1.tar` ..., about 3.5 GB more to download; `NO_SOURCES=1` leaves them out for a test). All are below the 2 GB limit of GitHub releases.

| Part | Source |
|---|---|
| Debian, kernel, OpenZFS | Debian 13, OpenZFS from backports |
| napp-it cs | https://www.napp-it.org/doc/downloads/napp-it_cs.zip, other file: `NAPPIT_ZIP=/path/napp-it_cs.zip ./build.sh` |
| cs-team and all other cs tools | latest release on GitHub, checked with SHA256 |
| ArtCraft launcher and web apps | latest release on GitHub, checked with SHA256 |

The manual is made with `manual/build_manual.py de out.pdf` (or `en`); it needs Python with reportlab and the DejaVu fonts (Debian package fonts-dejavu) in `manual/fonts`.

`config/` has the package lists, services and scripts, `build-usb.sh` makes the stick image out of the live system. The tag of a release is `v` + the number in `VERSION` (`v0.1rc7`), item 14 compares it with the installed version. `ZFS_PREBUILT=1` puts a finished OpenZFS module into the image (license question GPL/CDDL).

## Licenses

This project (scripts, `cs-status`, manual): BSD 2-Clause, see `LICENSE`. It does not cover the programs in the image, they keep their own licenses. napp-it cs: conditions in its menu About.

**Source code:** the source packages of the Debian packages in the image are in the same release, `media-studio-<version>-sources-1.tar` and following, in exactly the versions of the image. `media-studio-<version>.packages.txt` lists every package with its source. Unpack one with `dpkg-source -x <package>.dsc`. Only the fonts Noto (license OFL) are left out, their source is on packages.debian.org.

Debian packages: their own licenses. OpenZFS: CDDL. ArtCraft apps: MIT or Apache-2.0, unchanged original packages, names and logos belong to ArtCraft. Ollama: MIT (loaded on request, not part of the image). Goose: Apache-2.0, unchanged original package. Qwen 3.5: Apache-2.0. Firmware: non-free, may be passed on unchanged.
