# napp-it media-studio

**AI managed Debian on USB with ZFS Web-GUI, SMB Direct with Windows-alike ACL, server-side copy, snaps as previous versions, LDAP Server, Team Cloud, ArtCraft Apps and Proxmox VM Launcher**

Linux media workstation, video server, team cloud and NAS on ZFS, ready in a few minutes.

Start a Debian 13 live system from a USB stick and install it from there to a disk, an SSD or a second stick. The result is a media workstation and, at the same time, an SMB / SMB Direct (RDMA) video server and ZFS NAS, always on ZFS with a boot menu: every update can be undone.

**Download:** [Releases](https://github.com/guenther-alka/napp-it_media-studio/releases) · **Manual (PDF):** [English](https://www.napp-it.org/pdf/napp-it_media-studio_en.pdf) · [Deutsch](https://www.napp-it.org/pdf/napp-it_media-studio_de.pdf)

## Features

**Debian based media workstation, NAS and cloud**, with an AI desktop for system management and media editing

- **Boot:** starts from USB stick, disk or M.2 with a ZFS boot menu (boot environments)
- **studio-imager:** makes boot sticks, boot disks or boot images from the running system (based on ZFS snapshots)
- **ArtCraft apps:** launcher for the Linux apps, the browser based web apps and free fonts
- **Team cloud:** multi-user text, calc, calendar, chat and ticket system
- **SMB Direct server** for RDMA network cards (25 to 100G)
  - optimized for video editing, also on a Mac without RDMA
  - workgroup: one media-studio as the server, the others connect with SMB Direct
  - Windows-alike ACL with inheritance and SID as ACL reference
  - ZFS snaps as Previous Versions, server-side copy for large files
- **User management:** LDAP server with groups in groups
- **Proxmox VM launcher:** starts VMs of a Proxmox server from a ZFS replication

**License**

- Debian, OpenZFS, SMB server and cs-team: open source, free to use
- napp-it cs web GUI: free for a single server, also for commercial use. For noncommercial home use also free for a cluster of up to three servers

![Desktop of napp-it media-studio](docs/desktop.png)

<p><a href="docs/napp-it_cs.png"><img src="docs/napp-it_cs.png" width="24%" alt="napp-it cs: ZFS file systems" title="napp-it cs: ZFS file systems"></a> <a href="docs/cs-team.png"><img src="docs/cs-team.png" width="24%" alt="cs-team" title="cs-team"></a> <a href="docs/artcraft.png"><img src="docs/artcraft.png" width="24%" alt="ArtCraft Launcher" title="ArtCraft Launcher"></a> <a href="docs/goose.png"><img src="docs/goose.png" width="24%" alt="AI assistant Goose" title="AI assistant Goose"></a></p>

## New in 0.5.1

- **ArtCraft Launcher:** one desktop icon for all ArtCraft apps instead of three. It shows what is installed and what is available: 18 apps for Linux, 17 of them also as web apps for the browser (the same ones as in cs-team), and more than 4000 free fonts for your user. WordCraft, GridCraft and PDFCraft are now loaded by the first setup too
- **Desktop:** the icons are in fixed groups and keep their places. Short names: *Settings* is `mediastudio-config`, *Remote* is Remote Access, *Add-ons* is Add-ons & Updates
- **Login:** the user is already selected, only the password is asked
- **Fixed:** no keyboard and mouse after the start if a PS/2 mouse or touchpad was moved in the boot menu (seen in VMware). Installed systems get it with the update. If you are locked out: restart and do not touch the mouse until the login window is there
- **Fixed:** the live system asked for a password after a pause or a closed lid, and it set the clock of the computer to UTC, so that Windows was wrong by some hours afterwards

## New in 0.5.0

- **Add-ons sorted by purpose**, new: OBS Studio, HandBrake, Thunderbird, Simple Scan, KeePassXC, Remmina, MailCraft (only for testing). Sunshine now brings Moonlight, so every media-studio can use the desktop of another one
- **VPN** in Remote Access (WireGuard): every device gets a key of its own, for another media-studio, a phone (QR code) or any WireGuard program (.conf). One port in the router, 51820/udp. Devices can be blocked and removed, they only reach this computer (`cs-vpn lan on` admits the network behind it)
- **Firewall:** for each service *everybody*, *addresses only*, *local only* or *blocked*, with a warning if somebody who is connected now would be cut off. Settings of 0.4.0 are kept
- **Alerts:** Status reports failed disks and pools, SMART warnings, little space, failed or overdue snapshots and replications, stopped services and other computers that are gone, by mail and chat to all administrators of cs-team 0.91.0
- **Laptop:** with a battery the screen locks itself and the processor saves power
- **Fixed:** the desktop of 0.4.0 took no input of mouse and keyboard: the driver for the X server was missing in the image. Installed systems get it with the update to 0.5.0
- **Installation:** it ends with the button "Restart now", a CD is ejected. If the boot stick or the CD is still there, its menu starts the installed system by itself. The live system has a light desktop of its own with "media-studio live", so that the two cannot be mixed up
- **VMware:** open-vm-tools are in the image, please do not use "Install VMware Tools"
- **Fixed:** the add-ons Kdenlive and digiKam could not be installed in 0.4.0 (wrong name of a Debian package). Chelsio cards stay awake, their ports for RDMA could stall after a power saving state

## New in 0.4.0

- **Add-ons & Updates:** new desktop icon (also `mediastudio-config`, item 10). It installs and removes the ArtCraft apps, the local AI (Ollama), the NVIDIA driver and optional programs: Kdenlive, mpv, Audacity, darktable, digiKam (simple), DisplayCAL, Jellyfin, Sunshine (medium), Immich, Portainer (complex). The tab Updates shows installed and newest versions of everything (Debian, kernel, OpenZFS, media-studio, napp-it cs, cs-team, tools, apps, add-ons, AI models) and installs them. Once a week Status shows whether there are updates, nothing is installed by itself
- **Remote Access:** new desktop icon that shows cs-team, SMB server and web apps and switches cs-team, SSH, remote desktop (RDP, for example from a Windows laptop) and Sunshine (smooth video and sound for editing, with the app Moonlight) on and off and shows address, user and state. Everything is off by default. In the live system the user gets a random password when remote access is switched on, the window shows it
- **Firewall** in Remote Access: block single services in the network for a while, also the ports of Docker. With an RDMA card blocking SMB also switches off SMB Direct
- **One user, one password:** the installation creates the user `admin` (another name is possible). Its password is valid for the desktop, SSH, napp-it cs, cs-team and Portainer and is changed in one place: `mediastudio-config`, item 8
- **VM Launcher:** new desktop icon, a window for `cs-vm`: state, start, stop, restart, screen, autostart and import of VMs from a Proxmox replication, plus state and start of Portainer
- **LXC containers** of a Proxmox server start from a replication too, with a terminal in the window (Debian packages lxc, dnsmasq-base, loaded with the first import)
- **Portainer** (Community Edition) as add-on for your own Docker services: user admin with the password of cs-team, HTTPS only, four templates, settings and volumes on the data pool in `media-studio/docker`. Docker starts only when this pool is there
- **Security:** the key of a window and the screens of VMs can no longer be read by other services of the computer, AppArmor is active for Docker and containers, every computer gets its own iSCSI name, a master keeps no paired Bluetooth devices and no files of root
- **Snapshots and scrub:** hourly snapshots of /home and the cs-team data (two ordinary jobs in napp-it cs), a scrub that was missed because the computer was off is made up for
- New data are always below `<pool>/media-studio/`, file systems of earlier versions are used further on. The first setup asks fewer questions
- A boot environment is made before every change. Jellyfin only reads the media folders. Immich keeps photos and database together on the data pool and is found again after a new installation

## New in 0.3.0

- **New look:** napp-it cs and cs-team have a common interface, light by default, also dark or automatic (napp-it cs: About > Settings, cs-team: Settings > Basics)
- **napp-it cs 26.12.30:** user menu with user, group and ACL overview, fixes in S3 menus and in the update check
- **cs-team 0.90.0:** clearer layout, better on small windows and phones
- The login of the live system (`user` / `live`) is shown at the text console and in the login window
- **Please update napp-it cs and cs-team on installed systems:** napp-it cs in the browser, About > Frontend Update and CS Tools Download

## Status

- **Stable:** Debian 13 and OpenZFS
- **Mature, in use for years:** the web GUI napp-it cs
- **Release candidate:** cs-team with its SMB server
- **Release candidate, new:** installation and `studio-imager`. Tested in virtual machines and on real hardware (Intel, UEFI and BIOS): installation, boot environments and backup to a USB disk
- **Partly alpha:** ArtCraft media apps
- **SMB Direct:** tested with Chelsio T6225 (25G)
- **Not yet tested:** other RDMA cards, NVIDIA cards

As always, keep a separate backup of important data.

## What is inside

- **Desktop:** XFCE, Firefox, VLC, ffmpeg, Midnight Commander
- **Printing:** CUPS. Network printers (AirPrint, IPP) and most USB printers are found without a driver; `mediastudio-config`, item 17, sets up a printer and loads additional drivers for older ones. Nothing is shared in the network
- **ArtCraft apps:** the ArtCraft Launcher on the desktop loads, opens and removes them. The first setup loads WordCraft (texts), GridCraft (spreadsheets), PDFCraft, FilmCraft (video editor), EffectCraft (motion graphics) and PhotoCraft (photos). WordCraft, GridCraft, DeckCraft, PdfCraft, DesignCraft, PhotoCraft, FilmCraft, EffectCraft and SoundCraft are loaded as web versions for the browser and cs-team, the launcher has more of them
- **napp-it cs tools:** cs-sync, cs-stream, cs-send, cs-freeze4snap, cs-sleeper, cs-console, cs-s3gateway and cs-aihelp (AI Helpdesk) are included, cs-imageindex is loaded with the web apps
- **NVIDIA cards:** the free driver works at once. If `mediastudio-config` finds an NVIDIA card while loading the programs, it offers the NVIDIA driver from Debian (150 MB, Secure Boot off, not yet tested on real hardware)
- **studio-imager:** icon on the desktop. Installs the running system, makes a backup or a master of it, on a disk, a stick or as an image file. Writes images to several USB sticks at once and checks them. Also a single program for any Linux and for Windows
- **napp-it cs:** web GUI for ZFS storage, https://localhost/
- **cs-team:** SMB server with SMB Direct (RDMA), calendar, files, text and calc for teams, https://localhost:9004/
- **Status page:** desktop icon *Status*, http://localhost:9010/. Lamps and gauges for CPU, RAM, network, pools and disks, with a field for errors in plain words. It only shows and changes nothing, alerts are set in its window. Only for this computer, not reachable from the network. Source: `cs-status/`, Go without other libraries
- **OpenZFS** from Debian backports
- **Network:** drivers and firmware for common cards. RDMA: Mellanox from ConnectX-3, Intel E810/E820/X722, Chelsio T4 to T6
- **AI assistant Goose** (Apache-2.0, Agentic AI Foundation at the Linux Foundation, no account needed): knows this system, asks before every action and has no administrator rights unless you allow them. `goose-config` sets the model or an LLM with API key, the safety rules, the ArtCraft apps and own MCP servers. Optional: Ollama with a local model, chosen by the memory of the graphics card (see below)
- **ArtCraft and Goose:** the apps have MCP servers. Goose can cut video, edit photos, and read and write XLSX, DOCX and PDF with them. **This needs a large LLM such as DeepSeek 4, Claude 5 (Anthropic) or Mistral Large 4**, directly at the provider or over OpenRouter (API key); a local model rather needs a graphics card with 24 GB for it and is less reliable. Switch on only what you need: `goose-config`, item 4

## Files

| File | Content |
|---|---|
| `media-studio-<version>.iso` | the live system: for a USB stick, a VM or a DVD |
| `studio-imager-windows-amd64.exe`, `studio-imager-linux-amd64` | writes the image to USB sticks and checks it (any other program such as Rufus or balenaEtcher works too) |

## Versions

The present version is `0.5.1` (release candidate), the one before was `0.5.0`. The number is in the file name, the boot menu and at the top of `mediastudio-config`. For a build it is in the file `VERSION`, the GitHub release gets the tag `v` + number.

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

- Other models: `goose-config`, item 1, enter the name as on ollama.com/library. The four suggestions are in `usr/share/cs-iso/models.txt` and are checked for every new version.
- Goose can run commands on this computer. Keep the questions before every action on, read every command and use "Allow once", not "Always allow". Administrator rights are off by default: Goose is started with "no new privileges", so `sudo` cannot work even if the model tries it.

## Two kinds of boot media

| | Boot stick (live) | ZFS boot disk or stick (normal use) |
|---|---|---|
| Made from | the downloaded `.iso` | the running system, with `studio-imager` |
| Used for | installation, trying it out, emergency | every day |
| Keeps settings, programs, users | no, nothing is saved | yes, everything |
| Starts with | UEFI and BIOS | UEFI and BIOS, always with a boot menu |

Keep the boot stick: it is always clean and starts every PC in an emergency, for example to import the pools of another computer.

**The boot stick as a server in an emergency:** napp-it cs and cs-team start by themselves, `admin` gets a new random password at every start (desktop icon "Login data"), SSH is off. No passwords are saved on the stick. Two steps bring back the usual environment until power off: `mediastudio-config`, item 5 (import the data pool), then item 14 (take over the settings saved on the pool before). Start the stick once after writing it, then it keeps the finished OpenZFS module and is ready at once.

## First installation

1. **Make the boot stick:** write `media-studio-<version>.iso` to a stick of 4 GB or more, with `studio-imager`, balenaEtcher or Rufus (**DD mode**). All data on it is lost.
2. **Start from it.** Secure Boot has to be off. The OpenZFS module is not part of the image, it is built from the included source at the first start, without internet, in about 2 to 5 minutes. The stick keeps the finished module, later starts take seconds.

   **Login of the live system: user `user`, password `live`** (desktop and text console open without it and the screen never locks, you need it only after logging out). `sudo -i` gives a root shell.
   In the live system `admin` is only the login of the web pages of napp-it cs and cs-team. Its password is random and new at every start, see "Login data" on the desktop, in a console `sudo cat /var/lib/cs-iso/cs-team-login.txt`.

3. **Install** in the first window. Choose a disk, an SSD or a second stick (16 GB or more, 32 GB recommended, a USB SSD is best; two disks make a mirror) and enter a user and a password. This takes 1 to 3 minutes. **All data on the target are lost.**
4. **Click "Restart now"** and remove the boot stick as soon as the screen turns black (a CD is ejected). If it stays plugged in, the boot menu starts the installed system by itself. Now the first setup asks for time zone, passwords and SSH and loads the programs, Enter is enough: six ArtCraft apps for office and media, the web apps and the local AI, about 7.5 GB.
5. **Recommended: enter a large cloud model** with your own API key (`goose-config`, item 2) and let the AI help with special setup steps, for example pools, shares, network, RDMA, VMs or replication.

User `admin` with the password of the installation: desktop, SSH, napp-it cs, cs-team and Portainer. Change it with `mediastudio-config`, item 8, then it is valid everywhere. If none was set, the random start password is on the desktop in "Login data". The live user is `user`, password `live`; for remote access it gets a random password (desktop icon "Remote").

## studio-imager: install, backup, master

It copies the **running** system: programs, updates, settings and the OpenZFS module. In a terminal: `studio-imager --text`.

| | Backup or installation | Master |
|---|---|---|
| Programs, updates, AI models | yes | yes |
| Settings, passwords, users, data | yes | no, the first start asks again |
| For | this computer, a spare, moving to another disk | several computers in your own house |

- **Source:** a ZFS snapshot of all file systems at the same moment. Open files are no problem and the system can be used during the copy, cs-team stops only for a moment. On the boot stick (no ZFS) the live system is copied directly.
- **Target:** a disk, an SSD, a USB stick, a mirror of two disks, or an image file `.img.gz`. Only free disks are shown, never the running system or a disk of an imported pool. The target can be smaller than the original, the data have to fit.
- **Image files** are as small as possible. Written to a stick they grow to its size at the first start.
- **copies=2** (option): ZFS stores everything twice and repairs single bad sectors, also with only one disk or stick.
- **Boot environments:** `mediastudio-config`, item 12: create, choose, delete. An update or an add-on creates one automatically, so the state before the update can be started again. Users (/home), cs-team data and AI models are outside of the boot environments and are not changed by going back.
- **Image of a plugged in stick:** 1:1. It fits on sticks of the same size or larger. For a smaller one start from the stick and copy the system there.
- **ZFSBootMenu** (about 80 MB) is not in the image, it is loaded from github.com/zbm-dev/zfsbootmenu when needed. Without internet: put `zfsbootmenu-release-x86_64-...EFI` on the partition `CSPACKAGES` of the boot stick (made at the first start) or on any stick with this label.
- Do not run `zpool upgrade` on rpool or usbpool, the boot manager has to know all features of the pool.
- Never start a computer with a stick and its backup plugged in at the same time.
- A master holds a finished OpenZFS module. It is for your own computers; passing it on to others is a license question (GPL/CDDL).

## Run a VM of a Proxmox server

Desktop icon **VM Launcher**, `mediastudio-config`, item 13, or `cs-vm`: starts virtual machines (KVM/QEMU) and LXC containers of a Proxmox server from a napp-it replication. Containers need ZFS storage; folders of the server, passed-through devices and own lxc lines are not taken over.

1. On Proxmox: napp-it cs replication job, **recursive**, "Include regular folders" = `/etc/pve`, target is a pool of this computer. The same works with a pool moved here that has such snaps.
2. The first import loads QEMU, UEFI, TPM and a viewer (about 40 MB) or LXC (3 MB); `cs-vm setup` does it separately.
3. `cs-vm import`: choose the snap and the VM. The disks are clones of the snap (at once, nearly no space) or full copies. The replication goes on unchanged.
4. `cs-vm start ID`: **test** (own NAT network, the original may run), **moved** (same MAC and IP, the original must be off) or **copied** (new MAC, new IP by DHCP; change a static IP inside the VM).
5. `cs-vm stop ID`, `restart ID`, `view ID`, `shell ID` (terminal in a container), `auto ID` (start with the computer), `destroy ID` (deletes only the imported copy).

Passed-through cards are not taken over, ISO files have to be copied to `/<pool>/media-studio/vms/iso` (or `/<pool>/vm/iso` without a file system media-studio). Proxmox is a registered trademark of Proxmox Server Solutions GmbH, this project is not connected with them.

## SMB shares and cs-team data

- `mediastudio-config`, item 6 creates a ZFS share. Default: open for everybody in the network (`guest` / `guest`, no signing, no encryption, fastest way for a protected editing network), or only for cs-team users with password and ACL. Change it per share in cs-team: Settings > SMB. Without a share nothing is open.
- **Workgroup:** `mediastudio-config`, item 16, connects a share of another server (media-studio, cs-team, Samba, Windows) as a folder in `/media`, also after every restart. If both computers have an RDMA card, it offers the SMB Direct client: Debian builds its kernel without it, so `cs-smb` compiles the module `cifs` from the Debian source of the installed kernel (150 MB download, 2 minutes, once). **A new kernel needs a new module:** the update in Add-ons & Updates builds it, otherwise item 16. Until then the connection uses normal SMB. Measured between two media-studio systems with Chelsio T6225 (25G), reading with 8 requests of 1 MB: 2.98 GB/s with SMB Direct, 1.58 GB/s with normal SMB.
- cs-team works without a ZFS pool, its data are in `/opt/cs-team-data` on the system disk. For many data move them to a data pool: `mediastudio-config`, item 8.

## Updates

**Installed system:** desktop icon Add-ons & Updates, or `mediastudio-config`, item 10, then u: Debian with kernel and OpenZFS, the programs of this project, napp-it cs, cs-team and tools, apps, add-ons and AI models, single ones or all. A boot environment with the old state is made before, the boot menu starts it again if something goes wrong.

**Boot stick:** nothing to update, write the new image.

**napp-it cs, cs-team and web apps** can still be updated in napp-it cs in the browser too: About > Frontend Update, Backend Update, CS Tools Download and Webcraft Downloads.

**New installation** with the old settings: `mediastudio-config`, item 14, saves them on a data pool; on the new system item 5 (import the pool) and item 14.

## Build

On a computer or VM with Debian 13, 60 GB free space and internet, as root:

```
apt install live-build git curl unzip jq
git clone https://github.com/guenther-alka/napp-it_media-studio
cd napp-it_media-studio && ./build.sh
```

After about 15 minutes `/root/iso-out` has `media-studio-<version>.iso`, `studio-imager` for Linux and Windows, `media-studio-update.tgz` (for Add-ons & Updates of installed systems), checksums, the list of versions, the list of all packages and the Debian source packages (`-sources-1.tar` ..., about 3.5 GB more to download; `NO_SOURCES=1` leaves them out for a test). All are below the 2 GB limit of GitHub releases.

| Part | Source |
|---|---|
| Debian, kernel, OpenZFS | Debian 13, OpenZFS from backports |
| napp-it cs | https://www.napp-it.org/doc/downloads/napp-it_cs.zip, other file: `NAPPIT_ZIP=/path/napp-it_cs.zip ./build.sh` |
| cs-team and all other cs tools | latest release on GitHub, checked with SHA256 |
| ArtCraft launcher and web apps | latest release on GitHub, checked with SHA256 |

The manual is made with `manual/build_manual.py de out.pdf` (or `en`); it needs Python with reportlab and the DejaVu fonts (Debian package fonts-dejavu) in `manual/fonts`.

`config/` has the package lists, services and scripts, `studio-imager/` and `cs-status/` are Go programs without other libraries. The tag of a release is `v` + the number in `VERSION` (`v0.5.1`), cs-update compares it with the installed version. `ZFS_PREBUILT=1` puts a finished OpenZFS module into the image (license question GPL/CDDL).

## Licenses

This project (scripts, `studio-imager`, `cs-status`, manual): BSD 2-Clause, see `LICENSE`. It does not cover the programs in the image, they keep their own licenses. napp-it cs: conditions in its menu About.

**Source code:** the source packages of the Debian packages in the image are in the same release, `media-studio-<version>-sources-1.tar` and following, in exactly the versions of the image. `media-studio-<version>.packages.txt` lists every package with its source. Unpack one with `dpkg-source -x <package>.dsc`. Only the fonts Noto (license OFL) are left out, their source is on packages.debian.org.

Debian packages: their own licenses. OpenZFS: CDDL. ArtCraft apps: MIT or Apache-2.0, unchanged original packages, names and logos belong to ArtCraft. Ollama: MIT (loaded on request, not part of the image). Goose: Apache-2.0, unchanged original package. Qwen 3.5: Apache-2.0. Add-ons are not part of the image, they are loaded from Debian, repo.jellyfin.org (key checked) and ghcr.io (Immich, AGPL-3.0) and Docker Hub (Portainer CE, zlib). Firmware: non-free, may be passed on unchanged.
