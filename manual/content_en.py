# -*- coding: utf-8 -*-
# English version of content_de.py: same blocks in the same order, change both together (see content_de.py for the block types)
L = 'en'
TITLE = 'napp-it media-studio'
SUBTITLE = 'Manual v. 0.5.1'
TAGLINE = 'AI managed Debian on USB with ZFS Web-GUI, SMB Direct with Windows-alike ACL, server-side copy, snaps as previous versions, LDAP Server, Team Cloud, ArtCraft Apps and Proxmox VM Launcher'
VERSION = 'Version @VERSION@ - as of 1 January 2027'
TOC = 'Contents'
PAGE = 'Page'
FOOT = 'napp-it media-studio manual'

B = []
a = B.append

a(('h1', '1. Overview'))
a(('h2', '1.1 What is the media-studio ISO?'))
a(('p', '<b>A modular distribution for everyone:</b> a small live system that starts from a stick or DVD and becomes a workstation, a server or both at once.'))
a(('ul', ['<b>Rescue system:</b> it starts on any PC without installing anything and gives access to existing ZFS pools.',
 '<b>Installer:</b> within a few minutes it puts a complete media-studio on a USB disk or an internal disk, always on ZFS and with a boot menu. All other disks are available for data pools.',
 '<b>Modular:</b> everyone turns on only what they need and adds more programs and servers as add-ons (5.12).',
 '<b>Safe:</b> every update can be undone in the boot menu. studio-imager makes a bootable backup of the running system or a master for more computers.']))
a(('p', '<b>The most important goal was KISS</b> (keep it simple). media-studio can be set up and run without an IT department. It is meant for IT departments too, because that is where this goal is often forgotten.'))
a(('h2', '1.2 Uses'))
a(('table', [('Use', 'What media-studio brings for it'),
 ('<b>Laptop</b> as an all-round workstation', 'Desktop, browser, media programs, text and calc in the browser. With Moonlight also video editing from a distance on a more powerful computer (6.6). Moonlight comes with the add-on Sunshine + Moonlight (5.12). With a battery the screen locks itself and the computer saves power (5.13).'),
 ('<b>Desktop</b> as an all-round workstation', 'Like the laptop, plus video editing with FilmCraft directly at the machine, data on a local ZFS pool. With Sunshine other devices can use its power too (6.6).'),
 ('<b>Editing desk and video server</b> for several editors', 'One editor works directly at the media-studio, more Windows, macOS and Linux computers work on its shares over 10 or 25 GbE (1.3).'),
 ('<b>Home server</b>', 'ZFS with snapshots, your own cloud with calendar and files, LDAP server, virtual machines, containers and more.'),
 ('<b>Storage server</b>', 'SMB, with a suitable network card over RDMA (SMB Direct), and NFS. NFS over RDMA is planned.'),
 ('<b>Server for a team, company or school</b>', 'Practically everything you need on one computer: users and groups, calendar, files, text and calc in the browser, backup. Shares with Windows-alike ACL: inheritance, groups in groups and Windows SIDs as the reference.'),
 ('<b>All-round server for IT departments</b>', 'Storage, LDAP, virtualization, containers and replication on one manageable system instead of many. It is managed in the browser, and a master sets up more computers the same way. <b>Also as an ad hoc system</b> when everything else has to be shut down after viruses, an attack or ransomware: a clean computer is ready within minutes from the boot stick or a master and makes data from ZFS snapshots or a replication available again, or provides <b>ad hoc team communication</b> through the built-in cloud functions (chat, calendar, files).'),
 ('<b>Spare system</b>', 'If a server fails, another PC starts from the boot stick or from the backup and imports the pool. VMs of a Proxmox server start from the napp-it replication (chapter 10).'),
 ('<b>Testing</b>', 'Try out hardware, network cards or napp-it without installing anything.')], [5, 12]))
a(('p', 'What to set up for which use, and what can stay off, is in chapter 14.'))
a(('h2', '1.3 Recommended hardware'))
a(('p', 'Which parts matter depends on the use: with a NAS the <b>disks</b>, with editing from a distance the <b>graphics card</b>, with several editing desks the <b>network and the pool</b>. The minimum is in 3.1.'))
a(('table', [('', 'ZFS storage and NAS', 'One editor from a distance (Sunshine, 6.6)', 'Several editors, 4K and 8K (SMB Direct, 5.3)'),
 ('<b>Key part</b>', 'disks', '<b>graphics card</b>', '<b>RDMA card, 25 to 100 GbE</b>, and a fast pool'),
 ('CPU', '4 cores, may be a low-power one', '8 cores or more', '12 cores or more, high clock'),
 ('RAM', '16 GB, better 32 GB, ECC recommended', '32 to 64 GB', '64 to 128 GB with ECC, used as read cache'),
 ('Graphics card', 'the built-in one is enough', 'NVIDIA RTX, Intel Arc or AMD Radeon with a video encoder, 12 GB of memory or more', '<b>good card</b>, because the media-studio is the main workstation too; the same in every other editing computer'),
 ('Network', '1 or 2.5 GbE, 10 GbE for several users', '1 GbE is enough', '25 GbE with RDMA, <b>connected directly with a DAC cable</b>; from about 4 computers a switch and 100 GbE in the media-studio'),
 ('System disk', 'SSD from 32 GB', 'NVMe from 250 GB', 'SSD or NVMe from 64 GB, best mirrored'),
 ('Data pool', 'hard disks: 2 as mirror or 5 and more as RAID-Z2', 'NVMe or SSD as mirror, hard disks for the archive', 'several NVMe mirrors, a second pool with hard disks for the archive'),
 ('Client', 'any PC, Mac or browser', 'thin laptop, tablet or Mac with Moonlight', 'more editing computers: a second media-studio, Windows 11 Pro for Workstations or Enterprise; Mac without SMB Direct')], [2.4, 4.2, 5.2, 5.2]))
a(('note', '<b>Recommendation for several editors:</b> one media-studio is the main workstation and the common video storage at the same time. Editing there works directly on the local pool, without a detour over the network. The other editing desks work on its shares over 25 GbE. A separate server is not necessary.'))
a(('ul', ['<b>A DAC cable is enough.</b> This is a ready-made copper cable with SFP28 plugs, usually up to about 3 m. It connects two computers directly, without a switch. For longer distances there are ready-made fiber cables (AOC).', '<b>A card with two ports</b> serves two more editing desks directly. Every connection gets a small network of its own with fixed addresses, for example 10.10.10.1 and 10.10.10.2 on the first cable, 10.10.20.1 and 10.10.20.2 on the second (mediastudio-config, item 3, leave the gateway empty).', '<b>Internet and administration</b> still use the normal network port of every computer.', 'The media-studio has to run as long as others are editing. Snapshots and a replication to a NAS protect the common data.']))
a(('p', '<b>How many video tracks can the network carry?</b> Calculated with ProRes 422 HQ and 25 pictures/s: 4K needs about 92 MB/s for each track, 8K about 370 MB/s. Compressed camera material (H.264, H.265) needs much less.'))
a(('table', [('Network', 'Usable for reading', '4K tracks', '8K tracks'), ('10 GbE', 'about 1.1 GB/s', '12', '2 to 3'), ('25 GbE with SMB Direct', 'about 2.2 GB/s, measured with one client', '24', '5 to 6'), ('100 GbE with SMB Direct', 'mostly the pool is the limit, not measured', 'depends on the pool', 'depends on the pool')], [4.6, 6.4, 3, 3]))
a(('ul', ['These are calculated values for all editors together. Plan with about half of them for smooth work.', '<b>25 GbE</b> is enough for 2 to 4 editing desks with 4K. <b>100 GbE</b> in the media-studio pays off with several 8K desks or if several clients with 25 GbE read at full speed at the same time. The pool has to deliver this speed too: one NVMe reaches 3 to 7 GB/s, one hard disk about 0.2 GB/s.', '<b>RDMA cards:</b> Chelsio (iWARP) is the easiest to set up, it works with every switch. For NVIDIA/Mellanox and Intel see 5.3. A 25 GbE card needs a slot with 8 lanes, a 100 GbE card 16 lanes.', '<b>Graphics card for Sunshine:</b> with NVIDIA load the driver of 5.7, the free driver cannot encode. For camera material in H.265 10 bit 4:2:2 choose a card that decodes it by itself, for example NVIDIA RTX 50 or Intel Arc. Sunshine in the media-studio is not tested on real graphics cards yet.', '<b>All in one:</b> a computer with a good graphics card, NVMe pool and RDMA card can do all three jobs at the same time.']))
a(('h2', '1.4 What is included'))
a(('table', [('Part', 'Version', 'Purpose'),
 ('Debian 13 with XFCE', 'Kernel 6.12', 'base system and simple graphical desktop'),
 ('OpenZFS', '2.4.5', 'data pools, snapshots, replication'),
 ('napp-it cs', 'rc 27.01.01.15', 'web GUI for pools, filesystems, snapshots and jobs'),
 ('cs-team', '0.92.0', 'SMB server with SMB Direct, LDAP server, team cloud'),
 ('cs tools', '', 'cs-sync, cs-stream, cs-send, cs-freeze4snap, cs-sleeper, cs-console, cs-s3gateway, cs-imageindex and cs-aihelp (AI Helpdesk) for napp-it cs'),
 ('ArtCraft apps', '', 'WordCraft, GridCraft, PDFCraft, FilmCraft, EffectCraft and PhotoCraft, loaded at the first start'),
 ('Add-ons & Updates', '', 'loads the ArtCraft apps, local AI, Kdenlive, OBS, Thunderbird, darktable, Jellyfin, Immich and others, all updates in one place (5.12)'),
 ('ArtCraft Launcher', '', 'all ArtCraft apps for Linux and for the browser, and free fonts (5.5)'),
 ('ArtCraft web apps', '', 'WordCraft, GridCraft, DeckCraft, PDFCraft, DesignCraft, PhotoCraft, FilmCraft, EffectCraft and SoundCraft in the browser, served by the cs-team web server that is optimized for them'),
 ('Tools', '', 'Firefox, VLC, ffmpeg, Midnight Commander, smartmontools, SSH server, remote desktop (xrdp), RDMA tools'),
 ('cs-vm', '', 'starts VMs and LXC containers from a Proxmox replication (QEMU and LXC are loaded when needed)'),
 ('Goose', '1.64', 'AI desktop assistant for system administration and media editing, set up with goose-config'),
 ('studio-imager', '', 'installation, backup, master and images, also as a program for Windows and Linux'),
 ('mediastudio-config', '', 'text menu for all basic settings, short name cs-config')], [4.2, 3, 9.8]))
a(('p', 'The AI assistant <b>Goose</b> is included. The local AI (Ollama) is loaded at the first start or later with a menu item (5.6). Chapter 15 says how mature the single parts are.'))
a(('h2', '1.5 Recommended way'))
a(('table', [('Step', 'What', 'Where'),
 ('1', '<b>Create the boot stick</b> and start from it', 'chapter 3'),
 ('2', '<b>Install</b> to a disk, an SSD or a second stick. Then remove the boot stick and start from the new disk', '4.1'),
 ('3', '<b>First setup</b>: time zone, passwords, then <b>load the programs</b>, Enter is enough: six ArtCraft apps for office and media, the web apps and the local AI', '4.2'),
 ('4', '<b>Recommended: large language model</b>: enter it with your own API key in goose-config and leave special setup steps to the AI, for example pools, shares, network, RDMA, VMs or replication', '5.6'),
 ('5', '<b>Backup</b> of the finished system with studio-imager to a stick or into an image file', 'chapter 7')], [1.6, 12.4, 3]))
a(('p', 'Keep the boot stick afterwards: it starts every PC in an emergency.'))
a(('h2', '1.6 Other manuals'))
a(('p', 'This manual describes the installation and how to run the system. The details of the two main programs are in their own manuals at www.napp-it.org, both in English and German:'))
a(('ul', ['<b>napp-it cs</b> (<link href="https://www.napp-it.org/pdf/napp-it-cs_en.pdf" color="#2563eb"><u>English</u></link>, <link href="https://www.napp-it.org/pdf/napp-it-cs_de.pdf" color="#2563eb"><u>German</u></link>): pools, filesystems, snapshots, jobs and replication.', '<b>cs-team</b> (<link href="https://www.napp-it.org/pdf/cs-team_en.pdf" color="#2563eb"><u>English</u></link>, <link href="https://www.napp-it.org/pdf/cs-team_de.pdf" color="#2563eb"><u>German</u></link>): users, SMB server, LDAP and team cloud. Chapter 20.8 has the measurements for SMB Direct and the settings for Windows, macOS and Linux clients.']))

a(('h1', '2. Structure'))
a(('h2', '2.1 The parts and their addresses'))
a(('table', [('Part', 'On the machine', 'From other computers', 'Sign in'),
 ('napp-it cs', 'https://localhost/', 'https://IP-address/', 'admin'),
 ('cs-team', 'https://localhost:9004/', 'https://IP-address:9004/', 'admin, then own users'),
 ('Status page', 'http://localhost:9010/', 'no', 'none'),
 ('SMB shares', '', '\\\\media-studio\\share', 'guest or cs-team users'),
 ('Desktop', 'starts by itself', '', 'admin; in the live system user, password live'),
 ('mediastudio-config', 'icon <b>Settings</b> on the desktop', 'over SSH or remote desktop, if switched on', 'root')], [3.6, 4.2, 4.7, 4.5]))
a(('h2', '2.2 Two kinds of boot media'))
a(('table', [('', 'Boot stick (live)', 'ZFS boot disk or stick'),
 ('For', 'installation, trying out, emergency', 'every day'),
 ('Where', 'stick from 4 GB', 'disk, SSD, mirror of two disks or stick from 16 GB'),
 ('Made from', 'the downloaded file media-studio.iso', 'the running system with studio-imager'),
 ('Saves', '<b>nothing</b>, changes are only in memory', '<b>everything</b>, compressed on ZFS'),
 ('Starts with', 'UEFI and BIOS', 'UEFI and BIOS, always with a boot menu')], [3, 6.5, 7.5]))
a(('p', 'So the boot stick always stays in the same clean state. A power failure or unplugging it does no harm. <b>ZFS pools on their own disks can be written normally in both cases</b>, their data are kept.'))
a(('p', 'The ZFS boot disk has these filesystems:'))
a(('table', [('Filesystem', 'Content'), ('rpool/ROOT/media-studio-date', 'the system, one per boot environment (6.2)'), ('rpool/home', 'files of the users'), ('rpool/cs-team-data', 'data of cs-team'), ('rpool/ollama', 'models of the local AI')], [7, 10]))
a(('p', 'On a USB stick the pool is called usbpool.'))
a(('h2', '2.3 What happens at the start'))
a(('ol', ['OpenZFS is set up. On the installed system the module is there already. The boot stick builds it at the first start from the included source, <b>without internet</b>, in about two to five minutes.',
 'The boot stick keeps the finished module in a small area of its own (CSPACKAGES, 256 MB). Every further start needs only seconds for it. Nothing else is ever written to the stick.',
 'napp-it cs starts. At the first time it creates its own certificates, keys and a random start password.',
 'cs-team starts with its SMB server and web interface.',
 'On the desktop the boot stick asks <b>Install</b> or <b>Live / emergency</b>, the installed system opens the first setup at the first time.']))
a(('note', '<b>Why is OpenZFS built first?</b> The licenses of Linux (GPL) and OpenZFS (CDDL) are different. It is disputed whether a finished module may be distributed together with the kernel. As in Debian, only the source is included.'))

a(('h2', '2.4 Recommended structure of the data pool'))
a(('p', 'There is no rule: media-studio works with every layout, also with an existing pool. If you start new, it is best to create <b>one file system media-studio</b> with everything else below it. So the pool stays clear and other data on the same pool are kept apart. In the example the pool is called tank:'))
a(('table', [('File system', 'Content', 'Snapshots and backup'), ('tank/media-studio', 'only the roof, no files of its own', ''), ('.../media', 'videos, photos, sound; normal folders inside', 'daily, replication to a NAS'), ('.../projects', 'project files of the editing programs', 'hourly, replication'), ('.../cache', 'proxies, previews, temporary files', 'none, can be calculated again'), ('.../vms', 'virtual machines and containers', 'as needed'), ('.../cs-team, .../ollama', 'data of cs-team, models of the local AI', 'cs-team hourly'), ('.../backup', 'saved settings (9.2)', ''), ('.../docker', 'Portainer, Immich and the volumes of all Docker services', 'daily, replication'), ('.../archive', 'finished projects, best on a second pool with hard disks', 'rarely, replication')], [4.6, 7, 5.4]))
a(('code', 'zfs create tank/media-studio\nzfs create -o recordsize=1M -o acltype=posix -o xattr=sa tank/media-studio/media\nzfs create -o acltype=posix -o xattr=sa tank/media-studio/projects\nzfs create -o acltype=posix -o xattr=sa tank/media-studio/cache'))
a(('ul', ['<b>Few file systems, many folders:</b> within one file system moving is done at once, between two file systems the data are copied. A new file system only makes sense if snapshots, rights or the share have to be different.', '<b>Replications of other servers</b> do not belong below media-studio but beside it, for example in tank/replica.', '<b>Created automatically</b> are media-studio/vms (10.2), media-studio/docker (5.12), media-studio/ollama, media-studio/cs-team and media-studio/backup (9.2), each only when it is needed. File systems of earlier versions directly on the pool, for example tank/vm or tank/media-studio-backup, are used further on.', '<b>Snapshots on the system pool:</b> the first setup creates two jobs in napp-it cs that save /home and the data of cs-team every hour and keep them for at least 7 days. Change or delete them under Jobs > Snap.']))
a(('h1', '3. Create the boot stick'))
a(('h2', '3.1 Requirements'))
a(('p', 'Recommendations for a NAS, editing from a distance and several editing desks are in 1.3.'))
a(('table', [('Part', 'Minimum', 'Recommended'),
 ('Computer', '64-bit PC (Intel/AMD), 4 GB RAM', '16 GB RAM or more, above all for video editing and ZFS'),
 ('Boot stick', '4 GB', 'any reliable USB 3 stick'),
 ('Target for the system', 'disk or stick with 16 GB', 'SSD or NVMe; external: an M.2 enclosure with SSD (see below)'),
 ('Data disks', 'none', 'SSD or NVMe for editing, hard disks for the archive'),
 ('Network', '1 GbE', '10 or 25 GbE; for SMB Direct an RDMA card (5.3)'),
 ('Graphics', 'any', 'Intel or AMD; for NVIDIA the free driver is used at first')], [3.6, 5.4, 8]))
a(('p', '<b>External drive for the installed system</b>, in this order:'))
a(('ol', ['<b>External M.2 enclosure (NVMe) with M.2 SSD, first choice:</b> best sustained write rates, real SSD firmware and cooling. A short USB-C cable takes the strain off the port.',
 '<b>USB SSD stick</b> (shape of a stick, technology of an SSD): compact and without a cable, but slowed down more by heat during longer updates or copy jobs.',
 '<b>Classic USB stick,</b> not recommended for daily work: only as a live system for emergencies or for the setup.']))
a(('h2', '3.2 Download'))
a(('p', 'All files are on GitHub, free of charge and without an account: <b><link href="https://github.com/guenther-alka/napp-it_media-studio/releases/latest" color="#2563eb"><u>github.com/guenther-alka/napp-it_media-studio/releases/latest</u></link></b>'))
a(('table', [('File', 'For'),
 ('media-studio.iso', 'the live system for the boot stick, a virtual machine or a DVD (1.7 GB)'),
 ('studio-imager-windows-amd64.exe', 'writes and checks boot sticks under Windows, also several at once'),
 ('studio-imager-linux-amd64', 'the same for every 64-bit Linux')], [7, 10]))
a(('h2', '3.3 Write the boot stick'))
a(('p', '<b>All data on the stick are lost.</b>'))
a(('ul', ['<b>studio-imager</b> (Windows, Linux): start it and choose <b>Write an image to a stick</b>. The program can load the newest image itself. It shows only USB disks, writes several at the same time and checks each of them afterwards.',
 '<b>balenaEtcher</b> (Windows, macOS, Linux): choose file and stick, write.',
 '<b>Rufus</b> (Windows): choose stick and file, start, then select the <b>DD mode</b>.',
 '<b>Linux, command line</b>: with dd. Check the name of the stick with lsblk before, a wrong name overwrites another disk.']))
a(('code', 'lsblk -d -o NAME,SIZE,TRAN,MODEL          # find the stick (TRAN = usb)\ndd if=media-studio.iso of=/dev/sdX bs=4M oflag=direct conv=fsync status=progress'))
a(('h2', '3.4 Start from the boot stick'))
a(('p', 'Choose the stick in the start menu of the computer (usually F8, F11 or F12). UEFI and the old BIOS are supported. Select the <b>language</b> in the boot menu, without a choice the English version starts after 15 seconds. If a media-studio is already installed on the computer, <b>Start the installed system</b> is the first entry and starts by itself. The entry <b>basic graphics</b> helps if the screen stays black. All menus before the desktop are in English.'))
a(('note', '<b>Login of the live system: user user, password live.</b> Desktop and text console open without a login, and the screen never locks. You need it only after logging out. It is also shown at the top right of the login window and at the text console. In the live system <b>admin</b> is only the login of the web pages of napp-it cs and cs-team. Its password is random and new at every start, see <b>Login data</b> on the desktop.'))
a(('img', 'boot', 'The boot menu of the boot stick'))
a(('note', '<b>Secure Boot</b> has to be off. Debian itself starts with it, but the OpenZFS module is built on this computer and therefore has no signature that Secure Boot knows.'))

a(('h1', '4. Installation and first start'))
a(('h2', '4.1 Install'))
a(('p', 'After the start from the boot stick you can choose. <b>Install</b> opens studio-imager, <b>Live / emergency</b> the desktop of the live system. studio-imager is also an icon on the desktop.'))
a(('p', '<b>Light or dark:</b> the live system has a light turquoise desktop with the words <b>media-studio live</b>, the installed system a dark one. The live system has passwords of its own (3.4), the one chosen for the installation is valid after the start from the new disk.'))
a(('img', 'welcome', 'The choice after the start from the boot stick'))
a(('ol', ['<b>Installation</b> is already selected.',
 '<b>Choose the target:</b> disk, SSD or second stick. Two disks make a mirror. Only free disks are shown, never the boot stick itself and never disks of an imported pool.',
 '<b>User and password</b>: the user is called admin, its password is valid for everything (4.2). Above it is the <b>keyboard</b>: choose the right one first, then type the password. Passwords that are too common like 12345678 are refused. It replaces the user of the live system. Another name is possible, then it is only for Debian and admin gets a password of its own for napp-it cs and cs-team.',
 '<b>All data on the target are deleted.</b> For safety you have to type the name of the disk.',
 'After one to three minutes: click <b>Restart now</b> and remove the boot stick as soon as the screen turns black. A CD is ejected by itself. If the stick stays plugged in, its menu starts the installed system.']))
a(('img', 'install', 'studio-imager: installation to a disk'))
a(('ul', ['<b>Store everything twice (copies=2):</b> option for single disks and sticks. ZFS writes every block two times and repairs single bad sectors with it. This needs about twice the space and does not replace a mirror. AI models are stored only once.',
 '<b>Internet:</b> the boot manager ZFSBootMenu (about 80 MB) is not in the image, studio-imager loads it. Without internet put the file zfsbootmenu-release-x86_64-...EFI on the area CSPACKAGES of the boot stick or on another stick with this name before.',
 '<b>Without a desktop:</b> studio-imager --text in a terminal or mediastudio-config, item 9.']))
a(('note', '<b>Use good disks and sticks.</b> The installed system writes more than the boot stick. For an external drive, an M.2 enclosure with SSD is the first choice (3.1).'))
a(('h2', '4.2 The first setup'))
a(('p', 'At the first start from the new disk mediastudio-config opens and asks some questions. The passwords can be skipped with Enter and set later. SSH, remote desktop and Sunshine are off until you switch them on with the icon <b>Remote Access</b> (6.4).'))
a(('ol', ['<b>Time zone</b>: a city is enough, for example London. With the German entry of the boot menu Europe/Berlin is already set, otherwise UTC.', '<b>root password</b>: for SSH as root and the emergency console. For normal use admin is enough.', '<b>admin password</b>: only asked if it was not set at the installation, for example after the start from a master.', '<b>Load programs</b>: Enter loads everything, that is WordCraft, GridCraft, PDFCraft, FilmCraft, EffectCraft, PhotoCraft, nine web apps, cs-imageindex and the local AI. With 2 you get everything without AI (1.2 GB), with 3 nothing. With an NVIDIA card its driver is offered too. Then follows the question about the local model, Enter takes the right one (5.6). From then on everything runs without further questions. It needs internet. You can do it later with the icon <b>Add-ons & Updates</b> (5.12).']))
a(('img', 'setup', 'The questions at the first start'))
a(('p', '<b>Who is who?</b>'))
a(('table', [('Account', 'What for', 'Password'), ('<b>admin</b>', 'normal use: desktop, SSH, remote desktop, napp-it cs, cs-team, SMB, Portainer', 'one password for everything, change it with mediastudio-config, item 8'), ('<b>root</b>', 'SSH as root, for example for WinSCP, and the emergency console', 'mediastudio-config, item 1'), ('<b>all others</b>', 'users in cs-team, also over LDAP: shares, files, web apps. No sign-in at the desktop', 'in cs-team')], [3, 8.6, 5.4]))
a(('p', '<b>In Debian admin is an ordinary user</b>, not in the group root. It is administrator in napp-it cs, cs-team and Portainer. Single tasks as root are done with sudo and its own password, mediastudio-config, Add-ons and the VM Launcher use this too.'))
a(('table', [('Access', 'Account'), ('Browser: napp-it cs, cs-team, Portainer', 'admin, as administrator there'), ('Remote desktop (6.5)', 'admin, as an ordinary user with a desktop of its own'), ('Sunshine (6.6)', 'shows the desktop that is signed in at the screen, so admin as an ordinary user; devices are admitted with a PIN'), ('SSH in the terminal, for example PuTTY', 'admin, with sudo -i if needed; or root directly'), ('WinSCP with write access to system folders', 'root. Set a root password for it and allow root to sign in in Remote Access')], [7, 10]))
a(('note', '<b>Change the password of admin only with mediastudio-config, item 8.</b> Then it is valid everywhere. If you change it in napp-it cs, in cs-team, in Portainer or with passwd, you change it only there. Item 8 makes everything the same again, the old password is not needed for it.'))
a(('p', 'If no password is set for admin, napp-it cs and cs-team use a random start password. It is on the desktop in <b>Login data</b>.'))
a(('h2', '4.3 Desktop and start page'))
a(('p', 'All important parts are icons on the desktop, with English names in every language. <b>Read me</b> opens a short guide with the basics, <b>Console</b> the command line. The icons are in fixed groups, icons you move yourself stay where you put them.'))
a(('p', 'Some names are shorter on the desktop: <b>Settings</b> is mediastudio-config, <b>Remote</b> is Remote Access, <b>Add-ons</b> is Add-ons & Updates and <b>ArtCraft</b> is the ArtCraft Launcher. The windows and the applications menu keep the full names.'))
a(('img', 'desk', 'The desktop'))
a(('p', 'As soon as napp-it cs and cs-team are running, Firefox opens the start page with all addresses, the web apps and the most important hints.'))
a(('img', 'start', 'The start page in the browser'))
a(('h2', '4.4 The menu mediastudio-config'))
a(('p', 'mediastudio-config shows the state of the system at the top and all basic settings below. Open it with the icon <b>Settings</b> on the desktop or <b>mediastudio-config</b> in a terminal, also over SSH and without a desktop.'))
a(('img', 'menu', 'mediastudio-config: status and menu'))
a(('table', [('Item', 'Function'),
 ('1, 2', 'root password; remote access: SSH, remote desktop, Sunshine (6.4), firewall (6.7) and VPN (6.8).'),
 ('3', 'Network per card: DHCP or fixed IP, gateway, DNS, MTU (9000 for jumbo frames).'),
 ('4', 'Computer name, language, keyboard, time zone.'),
 ('5', 'Import an existing ZFS pool.'),
 ('6', 'Create an SMB share: open for everybody or only for users.'),
 ('7', 'Check RDMA: active cards and the message of cs-team.'),
 ('8', 'Change the password of admin, for everything together; move the data of cs-team to a pool.'),
 ('9', 'Open studio-imager: install, backup, master, images (chapters 7 and 8).'),
 ('10', 'Add-ons and updates: load programs (5.12), update everything (chapter 9).'),
 ('11', 'Local AI (Ollama): choose, load, delete a model.'),
 ('12', 'Boot environments: show, create, choose, delete (6.2).'),
 ('13', 'Start virtual machines and LXC containers from a Proxmox replication (chapter 10).'),
 ('14', 'Save settings and take them over on a new system (9.2).'),
 ('15', 'Switch the autostart of napp-it cs and cs-team on and off. Without napp-it cs its jobs do not run either, without cs-team there are no SMB shares.'),
 ('16', 'Connect SMB shares of other servers, with an RDMA card over SMB Direct (5.10).'),
 ('17', 'Set up printers, test page, additional drivers (5.11).')], [2, 15]))

a(('h1', '5. Functions'))
a(('h2', '5.1 ZFS storage with napp-it cs'))
a(('p', 'napp-it cs manages the complete storage in the browser. A few steps are enough for the beginning:'))
a(('ol', ['Open <b>https://localhost/</b> in the browser and sign in as admin.', '<b>Pools > Create Pool</b>: select the disks and the redundancy, for example mirror (two disks) or Raid-Z2 (from four disks).', 'Set up automatic snapshots in <b>Jobs > Snap</b>, for example every 15 minutes.', 'Set up the backup to a second computer in <b>Jobs > Replicate</b>.']))
a(('img', 'pools', 'napp-it cs: the pool tank as a mirror of two disks'))
a(('h2', '5.2 SMB share for video'))
a(('p', 'mediastudio-config, item 6, creates a ZFS filesystem and shares it. cs-team takes over new shares by itself after a few seconds. There are two kinds, guest or user. ZFS snapshots and the access from macOS are included in both:'))
a(('table', [('Kind', 'Access', 'Good for'),
 ('Guest (default)', 'everybody in the network with guest / guest, without signing and encryption', 'a protected editing network of its own; fastest way'),
 ('User with ACL', 'only cs-team users with password and rights as under Windows', 'common networks and confidential data'),
 ('ZFS snapshots', 'with the folder .zfs or under Windows with Previous Versions', 'versioning: earlier states of files and folders'),
 ('macOS clients', 'SMB', 'optimized for best video performance')], [3.6, 7.4, 6]))
a(('img', 'share', 'Create a share in mediastudio-config'))
a(('p', 'Every share can be changed later in cs-team under <b>Settings > Shares</b>.'))
a(('img', 'csshare', 'cs-team: the share tank_video in guest mode'))
a(('note', '<b>Everybody in the network can read, change and delete files in a guest share.</b> As long as no share is created, nothing is open.'))
a(('h2', '5.3 SMB Direct (RDMA)'))
a(('p', 'With SMB Direct the network card does the transport. This relieves the CPU and gives a much higher throughput when large files are read. The drivers are included:'))
a(('table', [('Manufacturer', 'Cards', 'Kind'), ('Chelsio', 'T4, T5, T6', 'iWARP, works with every switch'), ('Mellanox / NVIDIA', 'from ConnectX-3', 'RoCE, needs a practically lossless network'), ('Intel', 'E810, E820, X722', 'RoCE or iWARP')], [4, 5, 8]))
a(('ul', ['cs-team uses a suitable card by itself. <b>mediastudio-config, item 7</b> shows whether RDMA is active.', 'A Windows client needs Windows 11 Pro for Workstations, Enterprise or a Windows Server. macOS does not support SMB Direct.', 'One media-studio can also work as an SMB Direct client of another one (5.10).', 'Signing and encryption have to be off on the client, otherwise cs-team uses normal SMB. How to do that is described in chapter 20.8 of the cs-team manual, together with all measurements.']))
a(('h2', '5.4 Team cloud and LDAP server'))
a(('p', 'cs-team offers calendar, files, text, calc, tasks and chat at <b>https://IP-address:9004/</b>. Users and groups are used for the SMB shares too. If you want, cs-team works as an LDAP server where other computers can sign in as well.'))
a(('img', 'csteam', 'cs-team after the sign in, with the ArtCraft web apps on the left'))
a(('p', '<b>Appearance:</b> napp-it cs and cs-team are light, on request dark or automatic as the operating system. Switch it in napp-it cs under About > Settings and in cs-team under Settings > Basics > Appearance, there for all users.'))
a(('p', 'cs-team does not need a pool, its data are on the system disk in /opt/cs-team-data at first. <b>Larger amounts of data belong on a data pool:</b> mediastudio-config, item 8, moves them to pool/cs-team. If the pool is missing later at the start, cs-team stays off instead of beginning again with empty data.'))
a(('h2', '5.5 ArtCraft apps'))
a(('p', 'The icon <b>ArtCraft</b> on the desktop opens the ArtCraft Launcher. The first setup loads six programs: <b>WordCraft</b> (texts), <b>GridCraft</b> (spreadsheets), <b>PDFCraft</b>, <b>FilmCraft</b> (video editing), <b>EffectCraft</b> (effects and animation) and <b>PhotoCraft</b> (photos), and the web apps.'))
a(('img', 'artcraft', 'ArtCraft Launcher: available apps', 0.62))
a(('ul', ['<b>Installed</b> shows what is there, <b>Available</b> what can be loaded. Next to it choose apps, web apps or fonts.', '<b>Apps</b> are programs for Linux, 18 at present. After loading, the program opens. Remove: button with the three dots.', '<b>Web apps</b> run in the browser. They are the same ones as in cs-team and are only loaded once.', '<b>Fonts</b>: more than 4000 free families with a search. They are for the user who is signed in and need no password. <b>Carlito</b> and <b>Caladea</b> have the same widths as Calibri and Cambria, so texts from Word keep their line breaks. Open programs show new fonts after they are restarted.']))
a(('table', [('', 'Linux apps', 'Web apps'),
 ('Load', 'first setup or ArtCraft Launcher', 'first setup or ArtCraft Launcher'),
 ('Use', 'on the machine, with the full power of the graphics card', 'in the browser, also from other computers, and in cs-team'),
 ('What for', 'video editing, effects and photos, large projects', 'common documents, quick changes')], [2.6, 7.2, 7.2]))
a(('p', 'The first setup loads WordCraft, GridCraft, DeckCraft, PDFCraft, DesignCraft, PhotoCraft, FilmCraft, EffectCraft and SoundCraft as web apps. The icon <b>Add-ons & Updates</b> updates all apps together with the system. The web apps can also be updated in napp-it cs under About > Webcraft Downloads.'))
a(('img', 'filmcraft', 'FilmCraft with the example project, here in a VM without a graphics card'))
a(('note', 'FilmCraft is still in an early stage of development. Test it thoroughly before you use it in important projects, and protect the projects with ZFS snapshots.'))
a(('img', 'wordcraft', 'WordCraft as a web app in cs-team'))
a(('h2', '5.6 AI assistant Goose'))
a(('p', '<b>Goose</b> is an assistant that does not only answer but, after asking you, also does something: run commands, write files, operate programs. It is free software under the roof of the Linux Foundation and needs no account. Goose knows this system: mediastudio-config, cs-vm, napp-it cs, cs-team and the rules for pools and disks. A double click on <b>Goose</b> starts it, <b>goose-config</b> sets it up.'))
a(('img', 'goose', 'Goose asks before every action'))
a(('table', [('goose-config', 'What for'), ('1', 'Choose, load or delete a local model (Ollama), also any other model by its name'), ('2', '<b>Large LLM with API key (recommended):</b> Anthropic, DeepSeek, Mistral, OpenAI, Google, OpenRouter or an own server. goose-config checks the key, shows the models and tests the connection.'), ('3', 'Safety rules: ask, only talk, administrator rights'), ('4', 'Connect ArtCraft apps'), ('5', 'Own MCP servers'), ('6, 7', 'Test the connection, reset')], [3, 14]))
a(('p', '<b>Safety rules</b>'))
a(('ul', ['<b>Goose asks before every action.</b> Read every command and confirm it with <b>Allow Once</b>, especially with disks and pools. Better do not use <b>Always Allow</b>: after that Goose does not ask any more for such actions.', '<b>No administrator rights:</b> Goose is started in a way that sudo cannot work at all, even if the model tries it. If a setup needs root, run the command yourself in the console, or switch the rights on for this time with goose-config, item 3.', 'Results belong into the folder <b>Goose</b> in the home folder. Originals stay unchanged.', 'With an LLM on the internet, questions, file contents and outputs go to its provider. Passwords never belong into the chat.']))
a(('p', '<b>Work with the ArtCraft apps by Goose</b>'))
a(('p', 'The ArtCraft apps have an interface for assistants (MCP). With goose-config, item 4, Goose gets tools for video (FilmCraft), titles and animation (EffectCraft), photos (PhotoCraft), tables as XLSX (GridCraft), texts as DOCX (WordCraft), PDF with text recognition (PdfCraft) and presentations (DeckCraft). Missing programs are loaded at the same time.'))
a(('note', 'This needs a large LLM, for example DeepSeek 4, Claude 5 of Anthropic or Mistral Large 4, either directly at the provider or over OpenRouter (one API key for many models). If it shall be local, a graphics card with 24 GB or more is the best chance. For small models even the description of the tools is too much.'))
a(('ul', ['Switch on only the apps you need now. Each one costs extra with every question.', 'PhotoCraft, WordCraft and DeckCraft write only into the folder Goose. The other apps know no folder limit yet and may write wherever the user may.']))
a(('p', '<b>AI Helpdesk with a large LLM</b>'))
a(('p', 'In napp-it cs under System > Services > AI Helpdesk choose a provider at Provider1 (for example OpenRouter, Anthropic or DeepSeek), enter the API key with <b>change key</b>, choose a model and save with <b>Save</b> at the bottom. Then ask a question with Ask AI: only the answer shows that key and credit are fine. Ollama is not needed for this.'))
a(('p', '<b>Local AI</b>'))
a(('p', '<b>Ollama</b> runs language models on your own computer. It is not in the image but loaded at the first start or with <b>Add-ons & Updates</b>. Goose, the AI Helpdesk in napp-it cs and the AI assistant in cs-team are then set to this model automatically. A provider you have entered yourself stays unchanged.'))
a(('note', 'Local models often give wrong answers, even if they sound convincing, the smaller the more often. Never run suggested commands without checking them.'))
a(('p', 'Which model is right depends on the memory of the graphics card. The first setup detects an NVIDIA card, offers the driver and then marks the right model, Enter is enough. Later you can do this with goose-config, item 1, or mediastudio-config, item 11:'))
a(('table', [('Use', 'Graphics card', 'Model', 'Download'), ('Only for tests', 'none necessary', 'Qwen 3.5 4B (less than 8 GB RAM: 2B)', '3.4 GB'), ('Simple tasks', '8 GB', 'Qwen 3.5 9B', '6.6 GB'), ('Technical and office tasks', '16 GB', 'Ministral 3 14B', '9.1 GB'), ('Media apps by AI too', 'rather 24 GB', 'Qwen 3.8 27B', '18 GB'), ('<b>Important projects</b>', '', '<b>large cloud LLM</b> (goose-config, item 2)', '')], [5.6, 2.6, 6.4, 2.4]))
a(('p', 'All four models understand pictures too and can use tools. The assignment to the graphics cards is calculated from the size of the models and not yet tested with real cards. <b>Other model:</b> enter the name as on ollama.com/library in goose-config, item 1, for example <b>gpt-oss:20b</b> (text only). If there is a pool, the models can be stored there.'))
a(('p', '<b>New models:</b> every version of media-studio brings a checked list. To choose another model or delete one: Add-ons & Updates, <b>Models</b> at Ollama. Newer versions of Ollama and of the loaded models are listed there under Updates.'))
a(('p', '<b>Without a graphics card it takes time:</b> with Qwen 3.5 4B on a Core i7-6700 Goose needed a good 3 minutes for the first answer, because its instructions are read first. The AI Helpdesk in napp-it cs begins to answer after almost one minute, the complete answer took 1 minute 40 seconds.'))
a(('p', '<b>Pictures:</b> Qwen 3.5 4B accepts pictures but reads them unreliably: in the test it read a short text in a simple picture wrongly. Use a large model for screenshots with messages or lists of disks.'))
a(('p', '<b>Own MCP servers:</b> nothing else is necessary to manage the system and for the ArtCraft apps. Servers of others often start with npx (Node.js) or uvx (Python). Goose loads both by itself into the user folder when needed, Node.js takes about 670 MB there. Enter them with goose-config, item 5, for example <b>uvx mcp-server-fetch</b>. Only use servers you trust.'))

a(('h2', '5.7 Graphics cards of NVIDIA'))
a(('p', 'Intel and AMD graphics work at once. For NVIDIA cards the free driver is active at first, it does not use their full power. If the first setup finds an NVIDIA card, it offers the driver of NVIDIA from Debian (150 MB, version 550). Later it is in Add-ons & Updates. It is used after the next restart.'))
a(('ul', ['If the Debian driver does not know the card, for example because it is too new, the free driver stays active.', 'Secure Boot has to be off.', 'If the screen stays black after the restart: select the boot environment made before the installation of the driver in the boot menu (6.2).', 'To let Ollama use the card too, at least 15 GB have to be free when the AI is loaded. Otherwise it uses the CPU.']))
a(('note', 'The NVIDIA driver is not yet tested with a real NVIDIA card. Tested are the installation and the restart in a VM without an NVIDIA card.'))
a(('h2', '5.8 Status page'))
a(('p', 'The icon <b>Status</b> on the desktop opens a window that you can leave open. It shows CPU, RAM, network and disks as gauges, and services, pools and disks with lamps. The large lamp at the top left sums up everything: green, yellow (please check) or red (action needed).'))
a(('img', 'status', 'Status page after the failure of a disk'))
a(('ul', ['<b>Messages</b> names errors of system, pools and disks in plain words, with model and serial number of the disk. Solved errors stay visible in grey until the restart.', '<b>Yellow</b> is used, among others, for a pool from 80 % usage, a disk that is too warm, first SMART warnings, read errors or a service that is not running.', '<b>Red</b> for a failed disk, damaged files, a SMART failure warning, full storage or a pool from 92 % usage.', 'SMART is read every 10 minutes. Sleeping disks are not woken up for it.', '<b>Keep screen on</b> prevents the monitor from switching off as long as the window is visible.', 'The page changes nothing in the system and can only be opened on the machine itself, not from the network.']))
a(('p', '<b>Alerts to the administrators</b>'))
a(('p', 'Status also reports errors by itself when nobody sits in front of the screen. The message goes through cs-team <b>by mail and chat to all global administrators</b>. To set it up, click <b>Alerts</b> in the window Status, switch on <b>Report errors</b> and check it with <b>Send a test alert</b>.'))
a(('img', 'alerts', 'Alerts: what is reported and from which limit', 0.56))
a(('ul', ['<b>Reported are</b> failed disks and pools, disks with a SMART warning or a high temperature, little free space, failed or overdue snapshots and replications, services that do not run, and CPU, memory and hardware. Every group can be switched off.', '<b>No flood:</b> a problem is reported once when it has lasted for two minutes, and once when it is solved. If you like, warnings (yellow) and a weekly report on Mondays are sent too.', '<b>Watch other computers:</b> a computer that has failed cannot report itself. Two media-studio systems therefore best watch each other.', '<b>Mail</b> needs a mail server in cs-team (Settings > Mail) and a mail address of the administrator. Without mail there is still the chat of the administrators in cs-team.', '<b>If cs-team does not run,</b> Status uses the mail settings of a report job of napp-it cs, if there is one. Otherwise the message is sent as soon as cs-team runs again.']))
a(('h2', '5.9 Other programs'))
a(('p', 'Also included are Bluetooth, color profiles for monitors (Settings > Color Profiles), exiftool for metadata, 7zip, and testdisk and ddrescue for data recovery. Programs that are often wanted are add-ons (5.12). Everything else of Debian can be loaded in the console:'))
a(('code', 'sudo apt update\nsudo apt install cups system-config-printer     # printing\nsudo apt install nut                            # monitor a UPS'))
a(('h2', '5.10 Workgroup: connect shares of other servers'))
a(('p', 'One media-studio is the server, the others work on its shares, with RDMA cards over SMB Direct. <b>mediastudio-config, item 16</b> connects a share as a folder in /media. This also works with cs-team on other systems, Samba or Windows.'))
a(('ol', ['<b>Network:</b> give the RDMA cards static addresses in a network of their own (item 3), for example 10.10.10.1 for the server and 10.10.10.2 for the first workstation, MTU 9000 everywhere.', '<b>Server:</b> create a pool and a share with item 6.', '<b>Workstation:</b> item 16, then 1. Enter the address of the RDMA card of the server, then choose the share.', '<b>SMB Direct client:</b> set it up with Enter at the first time. This loads 150 MB and takes about 2 minutes.']))
a(('p', 'The connection comes back by itself after every restart, also if the server starts later. The folder is on the left in the file manager. Item 16 shows whether SMB Direct or normal SMB is used. Measured between two media-studio systems with Chelsio T6225 (25G), reading with 8 requests of 1 MB: 2.98 GB/s with SMB Direct and 1.58 GB/s with normal SMB.'))
a(('note', '<b>After a kernel update the SMB Direct client has to be built again</b>, because Debian does not include it. The update in Add-ons & Updates does this. If Debian was updated in another way, use item 16, then 3. Until then the connection goes on with normal SMB.'))
a(('h2', '5.11 Printing'))
a(('p', 'Network printers with AirPrint or IPP, that is nearly every device of the last ten years, and most USB printers need no driver. They appear by themselves in the print dialog of the programs. To set them up permanently and choose a default:'))
a(('ul', ['On the desktop: <b>Applications > Settings > Print Settings</b>.', 'In the text menu, also over SSH: <b>mediastudio-config, item 17</b>. It looks for printers, takes an IP address too and prints a test page.', 'Older printers need a driver: item 17, then 3. You can choose HP or Epson, Canon, Brother, Samsung and others.']))
a(('p', 'Your own printer is not shared in the network.'))
a(('h2', '5.12 Add-ons & Updates: load programs and servers'))
a(('p', 'The icon <b>Add-ons & Updates</b> on the desktop installs programs with one click and removes them again. The list is sorted by purpose. Where more has to be set up, the entry says so. The driver of NVIDIA only appears if there is a card. The tab <b>Updates</b> updates everything together (9.1). Without a desktop use <b>mediastudio-config, item 10</b>, or cs-addon --text.'))
a(('img', 'addons', 'Add-ons & Updates: add-ons sorted by purpose'))
a(('table', [('Purpose', 'Add-on', 'What for', 'Setup'), ('<b>ArtCraft and AI</b>', 'FilmCraft, EffectCraft, PhotoCraft', 'video editing, titles and effects, picture editing', 'simple'), ('', 'ArtCraft Web Apps', 'text, calc, PDF and media in the browser (5.5)', 'simple'), ('', 'Ollama', 'local AI without a cloud (5.6)', 'medium'), ('<b>Video and sound</b>', 'Kdenlive', 'video editing like Premiere or Final Cut', 'simple'), ('', 'OBS Studio', 'record the screen and stream', 'medium'), ('', 'HandBrake', 'convert videos and make them smaller', 'simple'), ('', 'mpv', 'lean player for picture checks', 'simple'), ('', 'Audacity', 'sound recording and editing', 'simple'), ('<b>Photo</b>', 'darktable', 'RAW development like Lightroom', 'simple'), ('', 'digiKam', 'photo management at the desk, with faces', 'simple'), ('', 'DisplayCAL', 'display calibration, needs a measuring device', 'medium'), ('<b>Office</b>', 'Thunderbird', 'mail and calendar like Outlook, also with the calendar of cs-team', 'simple'), ('', 'Simple Scan', 'scan documents, also as PDF', 'simple'), ('', 'KeePassXC', 'passwords encrypted in one file', 'simple'), ('', 'MailCraft', 'mail of the ArtCraft family, <b>only for testing</b>', 'simple'), ('<b>Server</b>', 'Jellyfin', 'films and finished videos on TV, phone and browser', 'medium'), ('', 'Immich', 'photo gallery with phone backup, similar to Google Photos', 'complex'), ('', 'Portainer', 'manage your own Docker services in the browser', 'complex'), ('<b>Remote access</b>', 'Sunshine + Moonlight', 'work smoothly on another computer, also editing (6.6)', 'medium'), ('', 'Remmina', 'use other computers over remote desktop, VNC or SSH', 'simple')], [2.9, 4.3, 7.4, 2.4]))
a(('ul', ['<b>There is always a way back:</b> a boot environment (6.2) is made before every change, the last three are kept.', '<b>Thunderbird with cs-team:</b> add a calendar, On the Network, enter the address https://IP address:9004/dav/ and the user of cs-team.', '<b>MailCraft</b> is still at an early stage. Better read important mailboxes with Thunderbird.', '<b>KeePassXC:</b> keep the file with the passwords in a folder that is backed up. Without the main password nobody can open it, not even you.', '<b>Jellyfin and Immich can be reached in the whole network.</b> Open them right after the installation and create the user account, until then everybody in the network can do that.', '<b>Jellyfin</b> (port 8096) only reads the media folders and cannot change or delete anything there. Choose the folder of the share as library, for example /tank/video. Without a graphics card the conversion of 4K is slow.', '<b>Phone photos without a server:</b> an app like PhotoSync can copy directly to an SMB share of cs-team, digiKam then manages the pictures.']))
a(('p', '<b>Immich</b> (port 2283) consists of several services in Docker. Photos, database and settings are together in a ZFS file system of their own on the data pool, tank/media-studio/docker/immich. The programs are on the system pool and are loaded again when needed.'))
a(('ul', ['<b>Backup:</b> set up snapshots and replication in napp-it cs for this file system with all file systems below it. Photos and database belong together and are always rolled back together. studio-imager backs up only the system, not these photos.', '<b>New system:</b> import the pool and install the add-on. It finds the existing photos, albums and users again.', '<b>Remove</b> deletes only the programs, the photos stay on the pool.', '<b>With AI</b> there are also faces and the search by content. This needs 4 GB more space and rather 8 GB RAM. The default is without AI.', '<b>Updates</b> are in the tab Updates. A snapshot is made before. If the update does not work, the old version runs again afterwards.']))
a(('p', '<b>Portainer</b> (https://IP address:9443) is a window for Docker in the browser. It runs your own services beside media-studio, without a VM: choose a template or paste a compose file, start, done. Portainer Community Edition is free.'))
a(('ul', ['<b>Sign in</b> as admin with the usual password. A change with mediastudio-config or in cs-team is valid here too after a few seconds.', '<b>Templates:</b> a web page (nginx), Uptime Kuma, Paperless-ngx and Audiobookshelf are ready under Templates > Custom. You can add your own.', '<b>Data:</b> settings and all volumes are on the data pool below media-studio/docker, the programs on the system pool. Docker starts only when this pool is there. If you use folders instead of volumes, put them there too.', '<b>Backup:</b> snapshots and replication for media-studio/docker with all file systems below it. After a new installation import the pool and install the add-on, then settings and volumes are back. After that start your own services once in Portainer under Stacks.', '<b>Remove</b> deletes only Portainer. Your own services keep running.', '<b>Immich</b> belongs to the add-ons and is not shown in Portainer, so nobody deletes it by accident.']))
a(('note', '<b>Whoever can sign in to Portainer can do everything on this computer through Docker, like root.</b> So use it only in your own network and do not pass on the password of admin.'))
a(('h2', '5.13 Laptop: screen lock and power saving'))
a(('p', 'If the computer has a battery, media-studio sets this up at the first sign-in to the desktop. A workstation or server without a battery stays on and unlocked as before.'))
a(('ul', ['<b>Lock:</b> after 10 minutes without input, when you close the lid and after suspend. Unlock with your own password. Lock at once: Ctrl+Alt+L.', '<b>Power saving:</b> on battery the processor runs in power saver mode, on mains balanced. The battery icon at the top right shows the state and switches.', '<b>USB devices are never switched off,</b> because the system itself can be on a stick.', '<b>Change it:</b> Applications > Settings > Screensaver and Power Manager. Your own choice is kept when you update.', 'On a server do not close the lid, or set there that nothing happens.']))
a(('note', 'Lock and settings are checked in a VM, not yet on a real laptop.'))
a(('h1', '6. Operation'))
a(('h2', '6.1 Boot stick in an emergency'))
a(('p', 'If a computer fails, the boot stick starts any other PC, choose <b>Live / emergency</b> in the dialog:'))
a(('ul', ['<b>Take over pools:</b> move the disks and import them with mediastudio-config, item 5. Then share the data (item 6) or replicate them in napp-it cs.',
 '<b>Rescue data:</b> testdisk, ddrescue and Midnight Commander are included.',
 '<b>Set up the system again:</b> studio-imager writes an existing backup image to a new disk or makes a new installation.']))
a(('p', '<b>Passwords and services:</b> the boot stick saves no passwords. napp-it cs and cs-team start by themselves at every start, admin gets a new random password each time. It is on the desktop in <b>Login data</b>. Remote access is off and can be switched on with <b>Remote Access</b> (6.4). The live user is user, the password live. At power off everything is lost that is not on a pool.'))
a(('p', '<b>Boot stick as a server in an emergency:</b> two steps bring back the usual environment, valid until power off:'))
a(('ol', ['mediastudio-config, item 5: import the data pool.', 'mediastudio-config, item 14: take over the saved settings from the pool, that is passwords, users, shares, network and SSH. For this they have to be saved once before with item 14 (9.2).']))
a(('note', '<b>Tip:</b> start the boot stick once after writing it and wait until OpenZFS is ready. It keeps the finished module and is ready at once in an emergency. For permanent use from a stick install the system to a second stick.'))
a(('h2', '6.2 Boot environments'))
a(('p', 'A boot environment is a complete, bootable copy of the system that needs hardly any space. If an update goes wrong, just start the state before. mediastudio-config, <b>item 12</b>, shows all boot environments and can create them, choose one for the start and delete them. <b>Before updates and before every add-on one is made automatically</b>, also before the NVIDIA driver.'))
a(('img', 'be', 'Boot environments in mediastudio-config'))
a(('p', 'If the system does not start at all, the boot menu (ZFSBootMenu) helps: press a key at the start and select the boot environment you want.'))
a(('img', 'zbm', 'ZFSBootMenu at the start'))
a(('p', 'The files of the users (/home), the data of cs-team and the AI models are in filesystems of their own. Rolling back the system does not change them.'))
a(('note', '<b>Do not run zpool upgrade on rpool and usbpool.</b> The boot manager has to know all features of the pool. Data pools are not concerned.'))
a(('h2', '6.3 System on a USB stick'))
a(('p', 'So that a stick lasts long, it is spared automatically, without any setting:'))
a(('ul', ['<b>Reading:</b> ZFS keeps in memory what has been read once. After the start there is hardly any reading from the stick, the more RAM the less.', '<b>Writing:</b> logs and temporary files stay in memory, everything else is collected for 30 seconds and written compressed. Swap goes to compressed memory (zram). Therefore system logs are gone after a restart.', '<b>The installed system does not run completely from memory</b>, otherwise all changes would be lost at a power failure. If you want that, use the boot stick.']))
a(('p', 'The stick starts on every PC (7.4).'))

a(('h2', '6.4 Remote Access: use this computer from another one'))
a(('p', 'The icon <b>Remote Access</b> on the desktop switches remote access on and off and shows address and user. Without a desktop use <b>mediastudio-config, item 2</b>. At the bottom are VPN (6.8) and firewall (6.7). SSH, remote desktop, Sunshine and VPN are off until you switch them on.'))
a(('img', 'remote', 'Remote Access: state and switches of cs-team, SSH, remote desktop, Sunshine, VPN and firewall', 0.7))
a(('p', '<b>cs-team and SMB:</b> the window shows if cs-team and its SMB server are running and how many SMB connections are open. The switch stops and starts both together, this is also valid for the next start of the system. If connections are still open, the window asks first: save there and close the projects before. To block SMB alone for a while use the firewall (6.7).'))
a(('table', [('Task', 'Way', 'On the laptop'), ('Administration with a desktop', '<b>Remote desktop</b> (RDP, port 3389)', 'Windows: Remote Desktop Connection, already there. macOS: Windows App. Linux: Remmina, on a media-studio as an add-on'), ('Administration in the terminal, copying files', '<b>SSH</b> (port 22)', 'PuTTY, WinSCP or ssh in the terminal'), ('Files, office apps, storage and shares', '<b>Browser</b>, always on', 'https://IP address:9004 (cs-team with the ArtCraft web apps), https://IP address (napp-it cs)'), ('Edit pictures, video and sound', '<b>Sunshine</b>', 'Moonlight, see 6.6')], [4.6, 5, 7.4]))
a(('p', '<b>ArtCraft web apps in the browser:</b> cs-team delivers WordCraft, GridCraft, DeckCraft, PDFCraft and the other web apps (5.5). In cs-team they are in the menus on the left, or directly at https://IP address:9004/webcraft/wordcraft/. The apps run in the browser of the laptop, so they hardly load the server, and nothing has to be installed on the laptop.'))
a(('h2', '6.5 Remote administration: remote desktop and SSH'))
a(('p', '<b>Sign in from a Windows laptop</b>'))
a(('ol', ['Open <b>Remote Desktop Connection</b> in Windows (Windows key, type mstsc).', 'For the computer enter the address that Remote Access shows, for example 192.168.1.20.', 'Confirm the warning about the certificate: every system creates its own.', 'Sign in as <b>admin</b>, or with the name that was chosen at the installation. No other user is necessary.']))
a(('p', 'A desktop of its own opens. The screen at the computer itself is not affected, even if somebody works there with the same user. If you only close the window, everything is still open the next time. <b>Log Out</b> ends the desktop. Drives of the laptop appear in the folder <b>Laptop</b> if they are selected in Windows under Local Resources.'))
a(('p', '<b>Become root</b>'))
a(('p', 'You sign in as a normal user. This user may do everything after entering its own password once more. This is the same over remote desktop and SSH:'))
a(('code', 'sudo command            # one command as root\nsudo -i                 # console as root, back with exit\nsudo mediastudio-config # settings of the system'))
a(('ul', ['Programs on the desktop, for example studio-imager and Add-ons & Updates, ask for the password by themselves.', '<b>To sign in directly as root</b>, root needs a password (mediastudio-config, item 1) and <b>root may sign in too</b> has to be selected in Remote Access. Mostly this is not necessary, only WinSCP needs it to write to system folders.', '<b>Live system:</b> the password live is known to everybody. When you switch remote access on, the user called user therefore gets a random password. Remote Access shows it, it is valid until power off. In the live system sudo does not ask for a password.', '<b>From outside</b> only over a VPN (6.8). Never open the ports directly to the internet.']))
a(('h2', '6.6 Remote media editing: Sunshine and Moonlight'))
a(('p', 'Remote desktop and VNC are made for windows and text. For video, color and sound there is <b>Sunshine</b>: it sends the screen as a video with sound, similar to playing games over the network. Projects and media stay on the pool, the laptop only shows the picture and sends keyboard and mouse.'))
a(('ol', ['Click <b>Install</b> for Sunshine in <b>Remote Access</b> (77 MB, Moonlight is included).', 'Install the free app <b>Moonlight</b> on the laptop, tablet or phone (moonlight-stream.org).', 'Choose this computer in Moonlight. In your own network it appears by itself, otherwise enter the address with +.', 'Moonlight shows a PIN. A field for it appears in Remote Access: enter the PIN, <b>Admit</b>. This is necessary only once for each device.', 'Open <b>Desktop</b> in Moonlight. Quit with Ctrl+Alt+Shift+Q.']))
a(('p', '<b>Sunshine sends, Moonlight shows:</b> Sunshine runs on the media-studio, records screen and sound and sends them as a video. Moonlight runs on the laptop, shows the video and sends keyboard and mouse back. <b>Moonlight</b> exists for Windows, macOS, Linux, iPhone, iPad, Apple TV, Android and ChromeOS. <b>Sunshine</b> also exists for Windows (11 or newer), macOS (14.2 or newer) and other Linux systems: a Windows editing computer or a Mac can send its picture in the same way. In the media-studio both are in one add-on: every media-studio can use the desktop of another one this way, with the icon Moonlight in the menu of the programs. Sunshine stays off after the installation until you switch it on in Remote Access.'))
a(('ul', ['<b>Settings in Moonlight:</b> resolution of the laptop, 60 pictures/s, 30 Mbit/s or more in your own network. Best with a cable, with Wi-Fi 5 or 6 GHz.', '<b>Graphics card:</b> Sunshine uses the video encoder of NVIDIA, Intel or AMD. Without one the CPU does the work, this costs about two cores.', '<b>It is the same screen:</b> whoever sits in front of the computer sees everything. Somebody has to be signed in there and a monitor has to be connected. Without a monitor an HDMI dummy plug helps.', '<b>Colors:</b> the picture is compressed. The final check of the colors belongs to the monitor at the computer.', '<b>Security:</b> only admitted devices see the picture. They can be removed again in Remote Access.']))
a(('p', '<b>What is loaded: graphics card or network? Sunshine and SMB Direct compared</b>'))
a(('p', 'With Sunshine the <b>graphics card in the media-studio</b> matters, not the network. A 25G card is no advantage here. Editing over an SMB share is the other way round: there the client does the work and the network carries the source material (5.3).'))
a(('table', [('', 'Sunshine', 'SMB Direct with 25G'), ('Where does the editing run?', 'on the media-studio', 'on the client'), ('What goes over the network?', 'only the finished picture, mostly 20 to 150 Mbit/s', 'the source material, up to more than 2 GByte/s'), ('Network', '1 GbE is enough, good Wi-Fi works', '10G or 25G pays off'), ('Graphics card in the server', '<b>strong</b>: decode the material, render effects and preview, encode the picture', 'only necessary if somebody edits there too (recommended, 1.3)'), ('Client', 'only decodes a video, built-in graphics are enough', '<b>strong</b>: its own good graphics card and CPU'), ('Working at the same time', 'one editor per media-studio', 'several editors')], [4, 6.5, 6.5]))
a(('ul', ['<b>The encoding for Sunshine</b> is done by a unit of its own in cards of NVIDIA, Intel and AMD. It hardly slows down editing and effects.', '<b>One editor at the laptop or away:</b> Sunshine and a good card in the media-studio. 4K and 8K material stays local on the pool too.', '<b>A team at the editing desks:</b> one media-studio as main workstation and video storage, the other editing computers connected with 25G and a DAC cable (1.3). Both work side by side.']))
a(('p', '<b>Measured</b> in a VM with 4 cores without a graphics card, 1920x1080 in the local network. Latency is the time from the key press to the new picture. The CPU load includes the video player.'))
a(('table', [('', 'Remote desktop', 'Sunshine', 'VNC'), ('Latency', '41 ms', '47 ms', '43 ms'), ('Video with 30 pictures/s', '24 arrive', 'all 30', '20 arrive'), ('CPU with video', '49 %', '77 %', '37 %'), ('CPU with a still picture', '1 %', '52 %', '1 %'), ('RAM', '114 MB', '246 MB', '19 MB'), ('Network with video', '67 Mbit/s', '18 Mbit/s', '89 Mbit/s'), ('Sound', 'no', 'yes', 'no')], [5, 4, 4, 4]))
a(('p', 'Without a graphics card video is smooth with Sunshine, but it loads the CPU. With a video encoder the load is much lower, this is not measured yet. VNC is not included: it has no advantage and checks only the first 8 characters of the password.'))
a(('h2', '6.7 Firewall: who may use which service'))
a(('p', 'The firewall is at the bottom of the window <b>Remote Access</b>. It is off until you switch it on. Then it shows all services that can be reached in the network, with four choices for each of them. Without a desktop: mediastudio-config, item 2, then 4.'))
a(('img', 'firewall', 'Firewall in Remote Access: SMB only for one subnet, napp-it cs Cluster blocked'))
a(('table', [('Choice', 'Who can use the service'), ('<b>On, for everybody</b>', 'everybody in the network (default)'), ('<b>Addresses only</b>', 'only the addresses or subnets that you enter, for example 192.168.2.0/24, 10.10.10.5. Your own subnets and the VPN are listed below, click to add them.'), ('<b>Local only</b>', 'this computer and its internal VMs and containers'), ('<b>Blocked</b>', 'only this computer')], [4, 13]))
a(('ul', ['A restricted service keeps running and can always be used on this computer. Whoever is connected and no longer allowed is cut off.', '<b>Do not lock yourself out:</b> if the new rule hits somebody who is connected now, for example your own laptop, the window names the address and asks before.', '<b>The rules also hold after a restart.</b> Status shows them. If you switch the firewall off, everything is open again, the choice is kept for the next time.', '<b>Typical:</b> napp-it cs only for the computer of the administrator, SMB only for the fast network of the editing desks, SSH only over the VPN.', '<b>SMB and SMB Direct:</b> RDMA is handled by the network card itself, no firewall sees these data. With an RDMA card SMB Direct is therefore off as long as SMB is restricted, and on again afterwards. cs-team restarts shortly for that.', '<b>Docker services</b> like Immich, Portainer and your own are included. <b>VMs and containers with an own address in the LAN</b> are not affected.', '<b>IPv6:</b> if you enter only IPv4 addresses, the service is closed for IPv6.', '<b>napp-it cs Cluster</b> (port 45000) is needed by other napp-it servers to manage this computer and to replicate.']))
a(('h2', '6.8 VPN: work from outside and connect two studios'))
a(('p', 'With the built-in VPN (WireGuard) a laptop, a phone or another media-studio reaches this computer encrypted over the internet, with everything it offers in its own network: shares, cs-team, napp-it cs, remote desktop and Moonlight. <b>Every device gets a key of its own. Nothing but the key and the address is needed.</b>'))
a(('img', 'vpn', 'Add a device: key, QR code and .conf file', 0.56))
a(('p', '<b>On this computer</b>'))
a(('ol', ['Switch on <b>VPN</b> in <b>Remote Access</b>.', '<b>In the router</b> forward port <b>51820/udp</b> to this computer. This is the only port that has to be open.', 'The computer needs a name on the internet. If the address of your line changes, a DynDNS name helps, almost every router can keep it up to date.', '<b>Add a device</b>: enter a name for the device and this address, then <b>Make the key</b>.']))
a(('p', '<b>On the other device</b>'))
a(('table', [('Device', 'Connect'), ('Another media-studio', 'Remote Access, VPN, <b>Connect with another media-studio</b>: enter key and address. The connection comes back by itself after every restart.'), ('Phone, tablet', 'install the app WireGuard, + and <b>Scan from QR code</b>'), ('Windows, macOS, Linux', 'install WireGuard and import the <b>.conf file</b>')], [4.5, 12.5]))
a(('p', 'After that the computer can be reached at the <b>address in the VPN</b> that the window shows, for example https://10.86.20.1:9004 for cs-team or \\\\10.86.20.1 for the shares.'))
a(('ul', ['<b>The key is shown only once.</b> Whoever has it is let in. Do not send it by mail, and make a key of its own for every device.', '<b>Device lost:</b> <b>Block</b> or <b>Remove</b> in Remote Access, this takes effect at once. Remote Access shows when a device was last seen.', '<b>Only this computer can be reached,</b> not the network behind it. The other internet traffic of the device does not go through the VPN.', '<b>Connect whole networks:</b> sudo cs-vpn lan on. Devices that are added after that also reach the computers in the network behind this one. Both sides need different address ranges, for example 192.168.1.x and 192.168.2.x.', '<b>Even tighter:</b> in the firewall (6.7) you can restrict services to the subnet of the VPN.', '<b>Without a desktop:</b> mediastudio-config, item 2, then 5, or the command cs-vpn.']))
a(('p', '<b>If it does not connect:</b> lines without an own IPv4 address (DS-Lite or CGNAT, many mobile and fiber lines) do not let connections in. What helps: order an own IPv4 address from the provider, allow the connection over IPv6, or make the other side the server. The side that connects needs neither an open port nor a name.'))
a(('note', 'Checked between two media-studio systems in one network. The speed of a VPN is mostly limited by the upload of your line: for editing from outside Moonlight (6.6) is a better choice than an SMB share.'))

a(('h1', '7. Backup and master'))
a(('p', '<b>studio-imager</b> copies the running system while it is in use. The source is a ZFS snapshot of all file systems at the same moment. Open files and writes during the copy are therefore no problem, only cs-team is stopped for a moment. The snapshot is deleted at the end. The original is not changed. From the boot stick (no ZFS) the live system is copied directly.'))
a(('table', [('', 'Backup', 'Master'),
 ('Purpose', 'spare for exactly this computer, moving to another disk', 'set up more computers in your own house in the same way'),
 ('Programs, updates, AI models', 'yes', 'yes'),
 ('Settings, passwords, keys', 'yes', 'no, the first start asks again'),
 ('Users and their files, data of cs-team', 'yes', 'no'),
 ('NVIDIA driver', 'yes', 'no, offered again on the new computer if necessary')], [5, 5.6, 6.4]))
a(('p', '<b>Not copied</b> are data pools, older boot environments and snapshots.'))
a(('h2', '7.1 Choose the target'))
a(('table', [('Target', 'Notes'),
 ('Disk, SSD or USB stick', 'Can be started at once. May be <b>smaller</b> than the original if the data fit. studio-imager checks this before it deletes anything.'),
 ('Two disks', 'make a mirror, both of them can start the system'),
 ('Image file (.img.gz)', 'As small as possible. Written to a stick or a disk (chapter 8), the system grows to its full size at the first start. A good place is a folder on a data pool.')], [5, 12]))
a(('img', 'backup', 'studio-imager in the installed system'))
a(('h2', '7.2 Use a backup'))
a(('p', 'If the system disk fails, plug in the backup stick and start: it goes on with the same settings, users and shares. From there studio-imager copies the system to a new disk again. Make a new backup after larger changes.'))
a(('note', '<b>A backup contains all passwords, keys and data</b> and is not encrypted. Please keep it safe. Never run the original and the backup in the same network at the same time, they have the same name and the same keys.'))
a(('h2', '7.3 Use a master'))
a(('ol', ['Set up one computer: load programs, updates and AI models.', 'Choose <b>Master</b> in studio-imager and save it as an image file.', 'Write the image to as many sticks or USB disks as you like, several at the same time (chapter 8).', 'Every computer begins with the first setup and creates its own keys. Until then: user admin, password live.', 'If the system shall go to the built-in disk: use studio-imager there once more, the target is the built-in disk.']))
a(('note', '<b>A master is for your own computers, not for passing on.</b> It contains the finished OpenZFS module, so the license question of 2.3 applies.'))
a(('h2', '7.4 Start on another computer'))
a(('p', 'The system is not tailored to one computer: it has drivers for all common processors, storage and network cards and starts with UEFI and BIOS. Please note:'))
a(('table', [('Part', 'On the new computer'),
 ('Processor', 'every 64-bit processor of Intel or AMD'),
 ('Network', 'A new card gets its address by DHCP. A static IP of the backup belongs to the old card only and has to be entered again (item 3).'),
 ('Graphics Intel, AMD', 'work at once'),
 ('Graphics NVIDIA', 'works with the free driver, Add-ons & Updates loads the one of NVIDIA. A backup with the NVIDIA driver may stay black on another NVIDIA card, a master does not.'),
 ('Data pools', 'import them with item 5')], [4, 13]))
a(('p', '<b>Recommendation:</b> install a new computer from the boot stick, use a master for several equal ones. The backup is the spare for the same computer.'))

a(('h1', '8. Images and sticks'))
a(('p', 'studio-imager is also a single program for Windows and every Linux. There it shows only USB disks, in media-studio also free built-in disks. It asks before it writes and checks every disk afterwards.'))
a(('table', [('Job', 'Notes'),
 ('Write an image to a stick', 'boot stick (.iso) or your own image (.img.gz), to several at the same time. The target has to be at least as large as the content of the image. <b>Restore:</b> start from the boot stick and write the backup image to the new disk.'),
 ('Load the newest media-studio image', 'from GitHub, with checksum; an interrupted download goes on'),
 ('Image of a plugged in stick', '1:1 copy. Fits only on sticks of the same size or larger.')], [6, 11]))
a(('img', 'write', 'Write an image to one or more sticks'))
a(('p', '<b>From a large to a smaller stick:</b> start from the large stick and choose <b>Copy this system</b> in studio-imager there, the target is the small stick or an image file.'))
a(('p', 'On the command line, also for scripts:'))
a(('code', 'studio-imager list                                      # show USB disks\nstudio-imager write media-studio.iso sdb sdc            # write to two sticks\nstudio-imager save sdb stick.img.gz                     # save a stick, 1:1\n\n# only in a running media-studio\nstudio-imager make --kind=backup --to=/tank/backup/studio.img.gz\nstudio-imager make --kind=master --to=sdb --copies=2'))

a(('h1', '9. Updates'))
a(('p', 'New versions are released on GitHub: <b><link href="https://github.com/guenther-alka/napp-it_media-studio/releases/latest" color="#2563eb"><u>github.com/guenther-alka/napp-it_media-studio/releases/latest</u></link></b>. There is nothing to update on the boot stick: just write the new image to it.'))
a(('h2', '9.1 Installed system'))
a(('p', 'The icon <b>Add-ons & Updates</b>, tab <b>Updates</b>, shows the installed and the newest version of everything: Debian with kernel and OpenZFS, media-studio, napp-it cs, cs-team and the cs tools, ArtCraft apps, Goose, add-ons, Ollama and models. Without a desktop: mediastudio-config, item 10, then u, or cs-update.'))
a(('img', 'updates', 'All updates in one place'))
a(('ol', ['Choose <b>Update</b> for a single one or <b>Update all</b>. Nothing is installed by itself.', 'Before the first update a <b>boot environment</b> is made. It is valid for the whole session, the last three are kept.', 'cs-team and napp-it cs restart shortly. Open SMB connections are shown before, save there first.', 'After a new kernel it is checked whether OpenZFS fits. If not, there is a warning.', 'Restart if it is requested.']))
a(('p', 'Once a week media-studio looks for new versions and shows their number in <b>Status</b>. To switch this off: <b>sudo systemctl disable --now cs-update.timer</b>. napp-it cs, cs-team and the web apps can still be updated in napp-it cs under About too.'))
a(('note', '<b>From 0.3.0:</b> the first update is still done with mediastudio-config, item 10. Then open mediastudio-config once more, this adds new services, and log out and in, and the new icons are there.'))
a(('h2', '9.2 New installation with the old settings'))
a(('p', 'This is rarely necessary, for example for a new main version of Debian or a new computer. Your settings come to the new system in a file on the data pool.'))
a(('ol', ['<b>Old system:</b> mediastudio-config, item 14, then 1: <b>save settings</b>. The file goes to the pool into media-studio/backup.',
 'Write a new boot stick and install (chapters 3 and 4), best to another disk. The old one then stays as a spare.',
 'On the new system mediastudio-config, item 5: import the data pool.',
 'mediastudio-config, item 14, then 2: <b>take over saved settings</b>, then restart.']))
a(('img', 'save', 'Save settings on the pool'))
a(('table', [('Is taken along', 'Is not taken along'), ('settings, jobs and users of napp-it cs, firewall, VPN and alerts', 'AI models and your own programs. The new system offers to load the add-ons that were installed'), ('cs-team with users, shares and certificates; its data if they are still on the system disk', 'files of the user on the desktop and in the home folder'), ('root and admin password, SSH keys', 'a user of the desktop with another name'), ('network, host name, language, keyboard, time zone', 'ZFS pools: they stay unchanged on their disks')], [8.5, 8.5]))
a(('note', '<b>The file contains passwords and keys.</b> Only root can read it. If the pool is replicated, it is on the target too. As a napp-it job (Other Job) it can be renewed regularly with the command mediastudio-config --save poolname.'))
a(('h2', '9.3 If an update causes problems'))
a(('p', 'Press a key in the boot menu at the start and select the boot environment <b>update-date</b>, this is the state before the update. If the system is still running, mediastudio-config, item 12, does it too. Data in /home, cs-team and on pools stay at the new state.'))
a(('h2', '9.4 Build your own image'))
a(('p', 'A new image is made by a script, without further manual work. You need a computer or a VM with Debian 13, 60 GB of space and internet:'))
a(('code', 'apt install live-build git curl unzip jq\ngit clone https://github.com/guenther-alka/napp-it_media-studio\ncd napp-it_media-studio\n./build.sh                 # as root, about 15 minutes, result in /root/iso-out'))
a(('table', [('Part', 'Source during the build'), ('Debian, kernel, OpenZFS, drivers', 'Debian 13, OpenZFS from the backports'), ('napp-it cs', 'www.napp-it.org, napp-it_cs.zip'), ('cs-team and all other cs tools', 'newest release on GitHub'), ('ArtCraft apps and web apps, when they are loaded', 'newest release on GitHub')], [7, 10]))
a(('p', 'The script checks all files from GitHub with their checksum and writes the included versions to media-studio.versions.txt. Before you pass the image on, start it in a VM (chapter 11) and check first setup, pool and share.'))

a(('h1', '10. Proxmox VMs and LXC containers on napp-it media-studio'))
a(('p', 'napp-it media-studio can start virtual machines of a Proxmox server, directly from a napp-it replication. Proxmox and media-studio use the same technology (KVM/QEMU and LXC), so nothing has to be converted. The same applies to LXC containers, the differences are in 10.7.'))
a(('table', [('Use', 'Benefit'), ('Emergency', 'If the Proxmox server fails, important VMs go on running on another computer.'), ('Check a backup', 'Start a VM from the replication in a separate network, look at it and delete it again. The original goes on running.'), ('Move', 'Bring a single VM to the workstation when needed.')], [4, 13]))
a(('note', 'Proxmox itself is not included, it stays the platform on which VMs and containers are made. Here they are managed with the icon <b>VM Launcher</b> on the desktop, in the terminal with mediastudio-config, item 13, or with the command <b>cs-vm</b>.'))
a(('img', 'vmlauncher', 'VM Launcher: imported VMs, LXC containers and Portainer'))
a(('h2', '10.1 Preparation on the Proxmox server'))
a(('ol', ['In napp-it cs create a job under <b>Jobs > Replicate</b> for the ZFS filesystem with the VM disks, for example tank/data. The target is a pool on media-studio.', 'Set <b>enable recursiv = yes</b>, so that all disks are included.', 'Enter the folder <b>/etc/pve</b> at <b>Include regular folders</b>. This way the settings of the VMs are in the same snap as their disks.', 'If there are VMs on several pools, create one job per pool.']))
a(('p', 'As an alternative move a pool with such snaps to this computer and import it with mediastudio-config, item 5.'))
a(('h2', '10.2 Import a VM'))
a(('ol', ['Open the <b>VM Launcher</b>. The first import loads QEMU (about 40 MB) or LXC (3 MB) by itself.', '<b>Import</b>: select the state, the newest is at the top. The list shows all VMs and containers and whether their disks are complete.', 'Select the VM and the kind:']))
a(('table', [('', 'Clone (default)', 'Own copy'), ('Time', 'a few seconds', 'depends on the size'), ('Space', 'almost none, only changes', 'like the original'), ('Pool', 'the same as the replication', 'free choice, for example NVMe'), ('Dependency', 'the snap of the replication cannot be deleted as long as the clone exists', 'none'), ('Good for', 'checking a backup, quick emergency', 'permanent use')], [3.4, 6.8, 6.8]))
a(('p', 'In both cases the replication goes on unchanged. A clone can become an independent VM later without copying (10.6). The imported disks and the VM file are on the pool under <b>pool/media-studio/vms</b>. Without a desktop use mediastudio-config, item 13.'))
a(('img', 'vmimport', 'Import a VM from a snap of the replication'))
a(('h2', '10.3 Start: test, moved or copied?'))
a(('p', 'At the first start you are asked how the VM shall be connected to the network. This prevents double addresses:'))
a(('table', [('', 'Test (default)', 'Moved', 'Copied'), ('Network', 'own NAT, internet works, cannot be reached from the LAN', 'LAN', 'LAN'), ('MAC address and ID', 'same', 'same', 'new'), ('IP by DHCP', 'internal', 'same as before', 'new'), ('Fixed IP', 'does not matter', 'same', '<b>double</b>, change it in the VM'), ('Original on Proxmox', 'may run', '<b>must be off</b>', 'may run')], [3.6, 4.6, 4.2, 4.6]))
a(('p', 'With <b>moved</b> it is checked before whether the original still answers in the network. Then the VM does not start. With <b>copied</b> Windows may ask for a new activation, because the ID changes. Some Linux systems, above all cloud images, bind their network settings to the MAC address. With <b>copied</b> they have no network until you change that in the VM.'))
a(('note', '<b>Never go on using the same VM on both sides.</b> Changes on media-studio do not get back to the Proxmox server. After an emergency it has to be clear which state counts.'))
a(('h2', '10.4 Use'))
a(('p', 'In the <b>VM Launcher</b> a VM starts with one click, its screen opens by itself. The menu with the three dots has restart, shut down, switch off hard, start as test, moved or copied, start with the computer, detach from the replication and delete. Below are state and start of <b>Portainer</b> (5.12). In the terminal:'))
a(('table', [('Command', 'Function'), ('cs-vm list', 'all imported VMs with their state'), ('cs-vm start 105', 'start, asks for test, moved or copied'), ('cs-vm view 105', 'screen of the VM in a window'), ('cs-vm shell 107', 'terminal in a container'), ('cs-vm stop 105', 'shut down as with the power button'), ('cs-vm restart 105', 'shut down and start again in the same kind'), ('cs-vm kill 105', 'switch off hard if the VM does not react any more'), ('cs-vm auto 105', 'start with the computer, on or off'), ('cs-vm promote 105', 'take over the clone for good (10.6)'), ('cs-vm destroy 105', 'delete the imported VM')], [5, 12]))
a(('p', 'Running VMs are also shown in the status of mediastudio-config.'))
a(('img', 'vmmenu', 'The menu for virtual machines'))
a(('p', '<b>destroy</b> only deletes the imported disks and the VM file on media-studio, after you have typed the VM number. Replication, snaps and the original on Proxmox are kept.'))
a(('h2', '10.5 What has to be adapted'))
a(('ul', ['<b>Pool and storage names</b>: nothing. cs-vm finds the disks by itself.', '<b>RAM</b>: if there is not enough, the VM does not start. Reduce the line memory in the file number.conf beside the VM disks (10.2).', '<b>CDs and ISO files</b> are not in the replication. Copy them to the folder iso beside it if necessary.', '<b>Passed-through cards</b> and USB devices are left out.', '<b>Network</b>: without a bridge the VM reaches the complete LAN, but not its own computer. If it shall use the shares of that computer too, create the bridge vmbr0 in item 13 with item 8. Over WLAN only the kind test is possible.', '<b>Virtualization</b> (VT-x or AMD-V) has to be on in the BIOS of the computer.']))
a(('h2', '10.6 Move for good'))
a(('p', 'If a cloned VM shall stay on media-studio permanently, <b>cs-vm promote</b> (menu: take over for good) makes it independent at once, without copying disks. Then the target of the replication may be deleted.'))
a(('note', '<b>This usually ends the replication of this VM.</b> The imported snap and all older ones move from the replication target to the VM. If it was the newest one, the next incremental run has no base, and the job has to begin again in full. cs-vm shows a warning in this case.'))
a(('h2', '10.7 LXC containers'))
a(('p', 'Containers are imported and started in the same way. They need no virtualization in the BIOS, start in less than a second and occupy only the memory their programs use. Instead of a screen there is a <b>terminal</b>, where you are root in the container.'))
a(('ul', ['<b>Requirement:</b> the container is on a ZFS storage of Proxmox, and /etc/pve is in the replication (10.1).', '<b>Taken over are</b> the settings for memory, CPU, network, nesting and all ZFS mount points.', '<b>Not taken over are</b> folders of the Proxmox server, passed-through devices and own lxc lines. The import names them.', '<b>Fixed IP:</b> if the address answers in the network already, the container does not start. In the kind test it has no connection with a fixed IP.', '<b>Unprivileged containers</b> are separated from the system and also protected with AppArmor. In a privileged one root in the container is also root on this computer, the import points this out.']))
a(('h2', '10.8 Tested with'))
a(('table', [('VM', 'Result'), ('Debian 12 (cloud image), BIOS, DHCP', 'starts in all three kinds. Moved: same IP as on Proxmox. Copied: no network, because the image is bound to the MAC address'), ('Debian 13 as LXC container, unprivileged, two volumes', 'clone starts in 0.3 s, 68 MB RAM. Test, copied and terminal checked'), ('Windows 11, UEFI with Secure Boot, TPM 2.0', 'starts up to the sign in, from Proxmox 9.1. Copied: new IP by DHCP')], [7.5, 9.5]))
a(('note', 'The license of a guest system may define on which hardware or on how many computers it may run. This also applies to a VM that was taken over.'))

a(('h1', '11. Test in Proxmox'))
a(('p', 'Almost everything can be tried without risk in a virtual machine, without a stick and without a computer of its own. All pictures in this manual were made in such a VM.'))
a(('table', [('Function', 'In a Proxmox VM'),
 ('First setup, napp-it cs, cs-team, SMB shares, web apps', 'yes'),
 ('Installation, boot environments, backup, master', 'yes, with more virtual disks'),
 ('Import and start Proxmox VMs (chapter 10)', 'yes, but nested and therefore slower; needs the CPU type host'),
 ('SMB Direct', 'only with a passed-through network card (11.3)'),
 ('FilmCraft', 'starts, but without a graphics card only to have a look'),
 ('Real USB stick', 'yes, pass it through (11.2)')], [8.5, 8.5]))
a(('note', '<b>Start imported VMs here only as test.</b> If media-studio runs on the same Proxmox server as the original, both are in the same network.'))
a(('h2', '11.1 Create a VM'))
a(('p', 'Upload the file media-studio.iso in Proxmox (storage local, ISO Images) and run this on the Proxmox host. 113 is the number of the VM, local-zfs the storage:'))
a(('code', 'qm create 113 --name media-studio --memory 8192 --cores 4 --cpu host --ostype l26 \\\n  --machine q35 --bios ovmf --efidisk0 local-zfs:1,efitype=4m,pre-enrolled-keys=0 \\\n  --scsihw virtio-scsi-single --net0 virtio,bridge=vmbr0 --vga virtio --agent 1\n\nqm set 113 --cdrom local:iso/media-studio.iso          # boot stick of the VM\nqm set 113 --scsi0 local-zfs:32,discard=on             # disk for the system\nqm set 113 --scsi1 local-zfs:8,serial=zdata1 --scsi2 local-zfs:8,serial=zdata2   # test pool\nqm set 113 --boot "order=scsi0;ide2"\nqm start 113'))
a(('p', 'Then open the <b>console</b> of the VM in the Proxmox GUI and install (4.1), the target is the disk with 32 GB. After the installation the VM starts from this disk by itself. Important is <b>pre-enrolled-keys=0</b>, this switches Secure Boot off.'))
a(('h2', '11.2 Pass through a real stick'))
a(('p', 'If the written stick is plugged into the Proxmox host, the VM can start directly from it. lsusb shows the numbers of vendor and device:'))
a(('code', 'lsusb                                     # e.g. ID 125f:312b A-DATA ... S102 Pro\nqm set 113 --usb0 host=125f:312b,usb3=1\nqm set 113 --boot order=usb0'))
a(('h2', '11.3 Pass through an RDMA card'))
a(('p', 'For a test with SMB Direct the VM gets the complete card. The card must not share its IOMMU group with other devices, otherwise the host loses these devices too.'))
a(('code', "lspci -nn | grep -i ethernet\nfind /sys/kernel/iommu_groups/ -name '0000:06:00*'      # check the group\nqm set 113 --hostpci0 0000:06:00,pcie=1"))
a(('h2', '11.4 Test steps'))
a(('ol', ['Start, choose <b>Install</b>, install to the 32 GB disk and restart the VM.', 'Go through the first setup. Create a mirror of the two test disks in napp-it cs.', 'Create a guest share with mediastudio-config, item 6, and open it from another computer with guest / guest.', 'Restart: passwords, pool and share must still be there.', 'mediastudio-config, item 12: create a boot environment, choose it for the start and restart.', 'Make a master as an image file on the test pool with studio-imager.']))
a(('h2', '11.5 Results'))
a(('p', 'Measured on 28 December 2026 on Proxmox VE 9 with an Intel Core i7-6700, VM with 4 cores and 9 GB RAM, without a graphics card, virtual disks and sticks on an SSD. Real sticks are slower:'))
a(('table', [('Test', 'Result'),
 ('Start the boot stick', 'UEFI and BIOS'),
 ('Set up OpenZFS on the boot stick', 'first start 153 s, then 9 s'),
 ('Installation from the boot stick to a disk', '1 minute (4.1 GB)'),
 ('Backup to a stick, copies=2', '2 minutes (4.9 GB)'),
 ('Backup to a mirror', '1 minute 48 seconds; starts with BIOS, even if one disk is missing'),
 ('Master as an image file', '3 minutes, file 2.7 GB'),
 ('Write the master image to a stick and check it', '47 s; grows from 4.7 to 19.5 GB at the first start'),
 ('Target too small', 'is detected before anything is deleted, the disk stays unchanged')], [8, 9]))
a(('p', 'Writing to a real 16 GB stick (ADATA S102 Pro): 23 MB/s, reading: 67 MB/s. Not yet tested on real hardware: NVIDIA cards and RDMA in media-studio.'))

a(('h1', '12. Security'))
a(('ul', ['<b>Own keys per system</b>: certificates, SSH keys and the start password are created at the first start. The image contains none.', '<b>SSH, remote desktop, Sunshine and VPN are off</b> until you switch them on. In the live system the user gets a random password for it (6.5).', '<b>In the live system the user has all rights.</b> Whoever sits in front of the computer can change everything. The installed system asks for the password of your own user.', '<b>Treat the system disk and a backup like a key</b>: they contain passwords and certificates and are not encrypted. Boot stick and master contain none.', '<b>Block services for a while:</b> with the firewall in Remote Access (6.7).', '<b>Docker services and containers</b> also run with AppArmor. Windows like studio-imager and the screens of VMs can only be reached by the user who is signed in.', '<b>Only use it in protected networks.</b> Do not make napp-it cs and cs-team directly reachable from the internet.']))
a(('table', [('Port', 'Service'), ('80, 443', 'napp-it cs and web apps'), ('9004', 'cs-team'), ('445, 135, 137, 5357, 3702', 'SMB server of cs-team'), ('5445', 'SMB Direct with iWARP cards'), ('45000', 'napp-it backend, only with key'), ('22', 'SSH, only if switched on'), ('3389', 'remote desktop, only if switched on'), ('51820/udp', 'VPN (WireGuard), only if switched on. The only port that may be open in the router'), ('47984 to 48010', 'Sunshine, only if installed as add-on and switched on'), ('8096, 2283, 9443', 'Jellyfin, Immich, Portainer, only if installed as add-on')], [4, 13]))

a(('h1', '13. Troubleshooting'))
a(('table', [('Problem', 'Solution'),
 ('The boot stick does not start', 'Switch Secure Boot off, try another USB port, write the image again, in Rufus in DD mode.'),
 ('Settings are gone after a restart', 'The computer was started from the boot stick (light desktop with “media-studio live”), it saves nothing. Install first (4.1), then remove the boot stick.'),
 ('napp-it cs or cs-team refuses the password', 'Light desktop: the live system is running, there the password in <b>Login data</b> is valid. In the installed system check the keyboard (mediastudio-config, item 4), set the password again with item 8.'),
 ('The screen stays black', 'Select the entry <b>basic graphics</b> in the boot menu.'),
 ('Keyboard and mouse do not work at the login window (up to 0.5.0)', 'Restart and do not move the mouse until the login window is there, then update. Fixed from 0.5.1.'),
 ('OpenZFS does not get ready', 'Look at the log: /var/log/cs-zfs-setup.log. If there is not enough memory, use at least 4 GB RAM.'),
 ('napp-it cs reports a wrong password', 'mediastudio-config, item 8, set a new password for admin. It is valid everywhere after that.'),
 ('A share does not appear', 'Wait about 40 seconds. Check in cs-team under Settings > SMB whether the SMB server is running.'),
 ('Guest access is refused', 'Set the admin password with mediastudio-config (this switches the account guest on). Windows 11 allows guest access only after you have enabled it, then sign in with guest / guest.'),
 ('SMB Direct is not used', 'mediastudio-config, item 7. Switch signing and encryption off on the client (cs-team manual 20.8).'),
 ('Connection is only SMB after an update', 'The new kernel needs a new SMB Direct client: mediastudio-config, item 16, then 3 (5.10).'),
 ('The stick shows 0 bytes', 'The controller of the stick is broken, use another stick.'),
 ('The VPN does not connect', 'Is port 51820/udp forwarded in the router? Does the public name point to your own line? Every key is valid for one device at a time (6.8).'),
 ('A service cannot be reached in the network', 'Look in Remote Access whether the firewall restricts it (6.7).')], [5.5, 11.5]))

a(('h1', '14. Use cases'))
a(('p', 'media-studio is universal. All parts are included or can be loaded, and you set up only what you need. One computer can also do several of these jobs.'))
a(('table', [('Use', 'What to set up', 'What can stay off'),
 ('<b>Workstation</b>', 'ArtCraft apps for office and PDF: WordCraft, GridCraft and PDFCraft for tasks as with Word, Excel and Acrobat Pro', 'cs-team, VMs, Remote Access, add-ons'),
 ('<b>ZFS storage</b>', 'data pool, SMB shares, snapshots; as a single server or as a member of a napp-it cs server group with replication. Administration from another computer with browser, remote desktop or SSH (6.5)', 'media apps, add-ons, VMs'),
 ('<b>Media workstation</b>', 'FilmCraft, PhotoCraft, EffectCraft, add-ons as needed (5.12); editing from the laptop with Sunshine and Moonlight, one user (6.6)', 'VMs, Docker'),
 ('<b>Video editing in a team</b>', '25G network cards, shares on a fast pool, SMB Direct (5.3). One media-studio is main workstation and also the video storage of the other editing desks (1.3)', 'VMs, Docker'),
 ('<b>Start platform for VMs and LXC</b>', 'replication from the Proxmox server, then import and start in the VM Launcher (chapter 10)', 'media apps'),
 ('<b>Docker services</b>', 'add-on Portainer, your own services from templates (5.12)', 'media apps, VMs')], [4.3, 8.5, 4.2]))
a(('ul', ['<b>Nothing runs in reserve:</b> add-ons, QEMU, LXC and Docker are not installed until you load them. SSH, remote desktop and Sunshine are off.', '<b>Switch off cs-team:</b> in Remote Access. This also switches off SMB shares, LDAP server and calendar. The ArtCraft apps for the desktop run without cs-team.', '<b>LXC containers</b> of a Proxmox server run here too (10.7). For new services of your own Docker with Portainer is the easier way.', '<b>Several jobs on one computer:</b> leave enough memory free for editing, VMs and Docker services occupy it all the time.']))
a(('h1', '15. Licenses and status'))
a(('p', 'napp-it media-studio is a compilation of free software: Debian (different free licenses, firmware passed on unchanged), OpenZFS (CDDL, as source), cs-team (BSD 2-Clause), Goose (Apache 2.0, unchanged original), ZFSBootMenu (MIT) and Ollama (MIT), these two are only loaded when needed, ArtCraft apps and web apps (MIT or Apache 2.0, unchanged originals; name and logo belong to ArtCraft). Proxmox is a registered trademark of Proxmox Server Solutions GmbH, this project is not connected with them. For napp-it cs the conditions in its menu About apply (free of charge for a single computer, for private use also for a cluster with up to three computers).'))
a(('p', '<b>Own parts:</b> The scripts, studio-imager, the status page and this manual are under the license BSD 2-Clause. It does not cover the included programs.'))
a(('p', '<b>Source code:</b> The source packages of the Debian programs in the image are in the same GitHub release next to the image (media-studio-version-sources-1.tar and following), in exactly the versions of the image. The file media-studio-version.packages.txt names the source of every package.'))
a(('p', '<b>Versions:</b> 0.5.1 release candidate. The number is in the file name, in the boot menu and at the top of mediastudio-config.'))
a(('p', '<b>Status of the parts:</b>'))
a(('table', [('Part', 'Status'), ('Debian 13, OpenZFS', 'stable'), ('Web GUI napp-it cs', 'mature, in use for years'), ('cs-team with its SMB server', 'release candidate'), ('Installation and studio-imager', 'release candidate, new. Tested in virtual machines and on real hardware (Intel, UEFI and BIOS): installation, boot environments and backup to a USB disk'), ('ArtCraft media apps', 'partly alpha'), ('SMB Direct', 'tested with Chelsio T6225 (25G)'), ('Not yet tested', 'other RDMA cards, NVIDIA cards')], [6, 11]))
a(('p', 'As always, keep a separate backup of important data.'))
