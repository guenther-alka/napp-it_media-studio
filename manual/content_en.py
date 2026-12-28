# -*- coding: utf-8 -*-
# English version of content_de.py: same blocks in the same order, change both together (see content_de.py for the block types)
L = 'en'
TITLE = 'napp-it media-studio'
SUBTITLE = 'Manual v. 0.1'
TAGLINE = 'AI managed Debian on USB with ZFS Web-GUI, SMB Direct with Windows-alike ACL, server-side copy, snaps as previous versions, LDAP Server, Team Cloud, ArtCraft Apps and Proxmox VM Launcher'
VERSION = 'Version @VERSION@ - as of 28 December 2026'
TOC = 'Contents'
PAGE = 'Page'
FOOT = 'napp-it media-studio manual'

B = []
a = B.append

a(('h1', '1. Overview'))
a(('h2', '1.1 Purpose'))
a(('p', 'napp-it media-studio turns an ordinary PC into a <b>Linux media workstation</b> that is also a <b>video server and NAS</b>. The system starts from a USB stick, a USB disk or a built-in disk (M.2/SATA). When started from the stick, nothing has to be installed on the built-in disks, they are fully available for ZFS pools with videos, photos and projects.'))
a(('ul', ['<b>Plug in and start</b>: no setup program, the system is ready after a few short questions.',
 '<b>Workstation</b>: desktop, browser, video editing with FilmCraft and further ArtCraft apps.',
 '<b>Video server</b>: SMB shares for Windows, macOS and Linux, with a suitable network card over SMB Direct (RDMA).',
 '<b>Can be cloned</b>: a finished stick can be copied as often as you like, for example as a spare or for more workstations.']))
a(('h2', '1.2 What it is good for'))
a(('table', [('Use', 'Description'),
 ('Editing workstation with its own storage', 'One computer for everything: editing on the machine, data on a local ZFS pool with snapshots.'),
 ('Video server for several workstations', 'Windows, macOS and Linux clients work on common shares over 10 or 25 GbE.'),
 ('NAS with team functions', 'Users and groups, LDAP server, calendar, files, text and calc in the browser. Windows-alike ACL with inheritance, groups in groups and Windows SIDs as the reference of the ACL.'),
 ('Take over Proxmox VMs', 'Start single VMs of a Proxmox server from the napp-it replication.'),
 ('Spare system', 'If the server fails, another PC starts from the stick and imports the pool.'),
 ('Testing', 'Try out hardware, network cards or napp-it without installing anything.')], [5, 12]))
a(('h2', '1.3 What is included'))
a(('table', [('Part', 'Version', 'Purpose'),
 ('Debian 13 with XFCE', 'Kernel 6.12', 'base system and simple graphical desktop'),
 ('OpenZFS', '2.4.5', 'data pools, snapshots, replication'),
 ('napp-it cs', 'rc 26.12.16', 'web GUI for pools, filesystems, snapshots and jobs'),
 ('cs-team', '0.89.1', 'SMB server with SMB Direct, LDAP server, team cloud'),
 ('cs tools', '', 'cs-sync, cs-stream, cs-send, cs-freeze4snap, cs-sleeper, cs-console, cs-s3gateway, cs-imageindex and cs-aihelp (AI Helpdesk) for napp-it cs'),
 ('Media apps', '', 'FilmCraft, EffectCraft and PhotoCraft as icons on the desktop, loaded at the first start'),
 ('ArtCraft Launcher', '0.21.3', 'loads all other ArtCraft apps from the internet'),
 ('ArtCraft web apps', '', 'WordCraft, GridCraft, DeckCraft, PDFCraft, DesignCraft, PhotoCraft, FilmCraft, EffectCraft and SoundCraft in the browser, served by the cs-team web server that is optimized for them'),
 ('Tools', '', 'Firefox, VLC, ffmpeg, Midnight Commander, smartmontools, SSH server, RDMA tools'),
 ('cs-vm', '', 'starts VMs from a Proxmox replication (QEMU is loaded when needed)'),
 ('Goose', '1.64', 'AI desktop assistant for system administration and media editing, set up with goose-config'),
 ('mediastudio-config', '', 'text menu for all basic settings, short name cs-config')], [4.2, 3, 9.8]))
a(('p', 'The AI assistant <b>Goose</b> is included. The local AI (Ollama) is loaded at the first start or later with a menu item (5.6).'))
a(('h2', '1.4 Recommended way'))
a(('table', [('Step', 'What', 'Where'),
 ('1', '<b>Start from the USB stick</b>, answer the questions about passwords and SSH', 'chapters 3 and 4'),
 ('2', '<b>Load the programs</b>, Enter is enough: FilmCraft, EffectCraft, PhotoCraft, the web apps and the AI assistant with Ollama and a small language model. They are not in the image to keep it small', '5.5 and 5.6'),
 ('3', '<b>Install</b> to a hard disk, SSD or another USB stick: mediastudio-config, item 10, 11 or 12. Programs, language models and settings are taken along', 'chapter 8'),
 ('4', '<b>Clone the boot stick</b> as a spare: mediastudio-config, item 13', 'chapter 7'),
 ('5', '<b>Recommended: large language model</b>: enter it with your own API key in goose-config and leave special setup steps to the AI, for example pools, shares, network, RDMA, VMs or replication', '5.6')], [1.6, 12.4, 3]))
a(('p', 'Step 3 is optional: the stick can be used permanently without an installation. Without AI just skip steps 2 and 5.'))
a(('h2', '1.5 Other manuals'))
a(('p', 'This manual describes the stick and how to run it. The details of the two main programs are in their own manuals at www.napp-it.org, both in English and German:'))
a(('ul', ['<b>napp-it cs</b> (<link href="https://www.napp-it.org/pdf/napp-it-cs_en.pdf" color="#2563eb"><u>English</u></link>, <link href="https://www.napp-it.org/pdf/napp-it-cs_de.pdf" color="#2563eb"><u>German</u></link>): pools, filesystems, snapshots, jobs and replication.', '<b>cs-team</b> (<link href="https://www.napp-it.org/pdf/cs-team_en.pdf" color="#2563eb"><u>English</u></link>, <link href="https://www.napp-it.org/pdf/cs-team_de.pdf" color="#2563eb"><u>German</u></link>): users, SMB server, LDAP and team cloud. Chapter 20.8 has the measurements for SMB Direct and the settings for Windows, macOS and Linux clients.']))

a(('h1', '2. Structure'))
a(('h2', '2.1 The parts and their addresses'))
a(('table', [('Part', 'On the machine', 'From other computers', 'Sign in'),
 ('napp-it cs', 'https://localhost/', 'https://IP-address/', 'admin'),
 ('cs-team', 'https://localhost:9004/', 'https://IP-address:9004/', 'admin, then own users'),
 ('Status page', 'http://localhost:9010/', 'no', 'none'),
 ('SMB shares', '', '\\\\media-studio\\share', 'guest or cs-team users'),
 ('Desktop', 'starts by itself', '', 'live user user, password live'),
 ('mediastudio-config', 'icon on the desktop', 'over SSH, if switched on', 'root')], [3.6, 4.2, 4.7, 4.5]))
a(('h2', '2.2 Structure of the stick'))
a(('p', 'The operating system itself is never changed. Everything new goes to a storage area of its own:'))
a(('table', [('Area', 'Filesystem', 'Content'),
 ('Partition 1, MEDIASTUDIO, 1.6 GB', 'FAT32', 'boot files and the folder packages, also readable under Windows'),
 ('in it the system image', 'SquashFS, read-only', 'the complete Debian with all programs, compressed'),
 ('Partition 2, persistence, rest of the stick', 'ext4', 'settings, installed programs, updates and the OpenZFS module that was built')], [5.6, 4, 7.4]))
a(('p', 'A power failure cannot damage the system image, because it is never written to. On the live stick ZFS is only used for the data pools. If you want the system itself on ZFS, for example for boot environments, install it with mediastudio-config to a hard disk or a second stick (chapter 8).'))
a(('h2', '2.3 What happens at the start'))
a(('ol', ['The storage area is extended to the full size of the stick if there is free space.',
 'OpenZFS is set up: if the module is there already, nothing happens. If there is a matching package in the folder packages, it is installed. Otherwise the module is built from the included source, <b>without internet</b>, in about two to five minutes.',
 'napp-it cs starts. At the first time it creates its own certificates, keys and a random start password.',
 'cs-team starts with SMB server and web GUI.',
 'mediastudio-config opens on the desktop and, as soon as everything is running, the start page in the browser.']))
a(('note', '<b>Why is OpenZFS built first?</b> The licenses of Linux (GPL) and OpenZFS (CDDL) are different. It is disputed whether a finished module may be distributed together with the kernel. Therefore, as in Debian, only the source is included. With the storage area this is necessary only once.'))

a(('h1', '3. Create the stick'))
a(('h2', '3.1 Requirements'))
a(('table', [('Part', 'Minimum', 'Recommended'),
 ('Computer', '64-bit PC (Intel/AMD), 4 GB RAM', '16 GB RAM or more, above all for video editing and ZFS'),
 ('Stick', '8 GB, USB 3', '16 to 32 GB or a USB SSD'),
 ('Data disks', 'none', 'SSD or NVMe for editing, hard disks for the archive'),
 ('Network', '1 GbE', '10 or 25 GbE; an RDMA card for SMB Direct (5.3)'),
 ('Graphics', 'any', 'Intel or AMD; for NVIDIA the free driver is used at first')], [3, 5.5, 8.5]))
a(('h2', '3.2 Which file?'))
a(('table', [('File', 'Size', 'What for'),
 ('media-studio.usb', '1.7 GB', '<b>USB stick or USB disk.</b> Settings are kept from the beginning.'),
 ('media-studio.iso', '1.5 GB', 'Virtual machine, DVD or only to install. Settings are lost at power off until you save them on the stick with mediastudio-config.')], [5.2, 2, 9.8]))
a(('h2', '3.3 Create a USB boot stick/disk'))
a(('p', '<b>All data on the stick are lost.</b>'))
a(('ul', ['<b>Windows</b>: start Rufus, select the stick, open the file media-studio.usb with Select (if it is not shown, set the file type to All files), Start. With the .iso select <b>DD mode</b>.',
 '<b>Windows, macOS, Linux</b>: balenaEtcher, select file and stick, write.', '<b>Linux</b>: with dd. Check the name of the stick with lsblk before, a wrong name overwrites another disk.']))
a(('code', 'lsblk -d -o NAME,SIZE,TRAN,MODEL          # find the stick (TRAN = usb)\ndd if=media-studio.usb of=/dev/sdX bs=4M oflag=direct conv=fsync status=progress'))
a(('h2', '3.4 Start from the stick'))
a(('p', 'Select the stick in the boot menu of the computer (mostly F8, F11 or F12). UEFI and the old BIOS are supported.'))
a(('note', '<b>Secure Boot</b> has to be off. Debian itself does start with it, but the OpenZFS module is built on this computer and therefore has no signature that Secure Boot knows. As an alternative you can enrol the key of the stick once: sudo mokutil --import /var/lib/dkms/mok.pub, then restart and confirm.'))

a(('h1', '4. First start'))
a(('p', 'Select the <b>language</b> in the boot menu. Without input the English version starts after 15 seconds. The entry <b>basic graphics</b> helps if the screen stays black with the graphics card. In the submenu <b>Read-only start / Nur lesen</b> the stick starts without being written to (6.2).'))
a(('img', 'boot', 'The boot menu'))
a(('h2', '4.1 The first setup'))
a(('p', 'mediastudio-config opens on the desktop and asks some questions. The passwords and SSH can be skipped with Enter and set later.'))
a(('ol', ['<b>root password</b>: for administration and SSH.', '<b>SSH server</b>: off by default. If you want, root may also sign in over SSH with a password.', '<b>admin password</b>: used by napp-it cs and cs-team. Guest shares are only possible after that.', '<b>Load programs</b>: Enter loads everything, that is FilmCraft, EffectCraft, PhotoCraft, nine web apps, cs-imageindex and the AI assistant (about 6.5 GB together). 2 loads everything without AI (0.8 GB), 3 nothing. Then comes the question about the local model, Enter takes the right one (5.6). From then on everything runs without further questions. Internet is necessary for it, and 9 GB of free space on the stick for everything. You can do it later with mediastudio-config, item 20.']))
a(('img', 'setup', 'The questions at the first start'))
a(('p', 'If no admin password is set, a random start password is used. You find it on the desktop in <b>Login data</b>.'))
a(('h2', '4.2 Desktop and start page'))
a(('p', 'All important parts are icons on the desktop, with English names in every language. <b>Read me</b> opens a short guide with the basics, <b>Console</b> the command line.'))
a(('img', 'desk', 'The desktop'))
a(('p', 'As soon as napp-it cs and cs-team are running, Firefox opens the start page with all addresses, the web apps and the most important hints.'))
a(('img', 'start', 'The start page in the browser'))
a(('h2', '4.3 The menu mediastudio-config'))
a(('p', 'mediastudio-config shows the state of the system at the top and all basic settings below. Open it with the icon on the desktop or <b>mediastudio-config</b> in a terminal, also over SSH and without a desktop.'))
a(('img', 'menu', 'mediastudio-config: status and menu'))
a(('table', [('Item', 'Function'),
 ('1, 2', 'root password; SSH on and off, allow root (the live user always stays blocked).'),
 ('3', 'Network per card: DHCP or fixed IP, gateway, DNS, MTU (9000 for jumbo frames).'),
 ('4', 'Computer name, language, keyboard, time zone.'),
 ('5', 'Import an existing ZFS pool.'),
 ('6', 'Create an SMB share: open for everybody or only for users.'),
 ('7', 'Check RDMA: active cards and the message of cs-team.'),
 ('8', 'Change the admin password; move the data of cs-team to a pool.'),
 ('9', 'Create the storage area on the stick (only necessary with the .iso). After a read-only start: write the changes from RAM to the stick (6.2).'),
 ('10', 'Install to a hard disk with ext4, for UEFI and BIOS (chapter 8).'),
 ('11', 'Install to a hard disk or mirror with ZFS and boot environments, UEFI only (chapter 8).'),
 ('12', 'Install to another USB stick with ZFS and boot environments, UEFI only (chapter 8).'),
 ('13', 'Clone this boot stick: spare stick with the same settings (chapter 7).'),
 ('14', 'Update the system: Debian and the tools of media-studio (chapter 9).'),
 ('15', 'Reset for cloning: master for other workstations (chapter 7).'),
 ('16', 'Local AI (Ollama): choose, load, delete a model.'),
 ('17', 'Boot environments, only if the system is installed on ZFS.'),
 ('18', 'Start virtual machines from a Proxmox replication (chapter 10).'),
 ('19', 'Save the settings and take them over on a new stick (chapter 9).'),
 ('20', 'Load programs: media apps, web apps, AI assistant.'),
 ('21', 'Switch the autostart of napp-it cs and cs-team on and off. Without napp-it cs its jobs do not run either, without cs-team there are no SMB shares.')], [2, 15]))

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
a(('ul', ['cs-team uses a suitable card by itself. <b>mediastudio-config, item 7</b> shows whether RDMA is active.', 'A Windows client needs Windows 11 Pro for Workstations, Enterprise or a Windows Server. macOS does not support SMB Direct.', 'Signing and encryption have to be off on the client, otherwise cs-team uses normal SMB. How to do that is described in chapter 20.8 of the cs-team manual, together with all measurements.']))
a(('h2', '5.4 Team cloud and LDAP server'))
a(('p', 'cs-team offers calendar, files, text, calc, tasks and chat at <b>https://IP-address:9004/</b>. Users and groups are used for the SMB shares too. If you want, cs-team works as an LDAP server where other computers can sign in as well.'))
a(('img', 'csteam', 'cs-team after the sign in, with the ArtCraft web apps on the left'))
a(('p', 'cs-team does not need a pool, its data are on the stick in /opt/cs-team-data at first. <b>For permanent use they belong on a pool:</b> mediastudio-config, item 8, moves them to pool/cs-team. If the pool is missing later at the start, cs-team stays off instead of beginning again with empty data.'))
a(('h2', '5.5 ArtCraft apps'))
a(('p', 'Three media apps are icons on the desktop from the beginning: <b>FilmCraft</b> (video editing), <b>EffectCraft</b> (effects and animation) and <b>PhotoCraft</b> (photos). The first setup loads them together with the web apps. If an app is not there yet, the first click on its icon loads and starts it.'))
a(('table', [('', 'Linux apps', 'Web apps'),
 ('Load', 'icons on the desktop; all other apps with the ArtCraft Launcher', 'first setup or mediastudio-config, item 20'),
 ('Use', 'on the machine, with the full power of the graphics card', 'in the browser, also from other computers, and in cs-team'),
 ('What for', 'video editing, effects and photos, large projects', 'common documents, quick changes')], [2.6, 7.2, 7.2]))
a(('p', 'WordCraft, GridCraft, DeckCraft, PDFCraft, DesignCraft, PhotoCraft, FilmCraft, EffectCraft and SoundCraft are loaded as web apps. mediastudio-config, item 14, updates all apps together with the system. On an installed system the web apps can also be updated in napp-it cs under About > Webcraft Downloads.'))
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
a(('p', '<b>Local AI</b>'))
a(('p', '<b>Ollama</b> runs language models on your own computer. It is not in the image but loaded at the first start or with mediastudio-config, item 16. Goose, the AI Helpdesk in napp-it cs and the AI assistant in cs-team are then set to this model automatically. A provider you have entered yourself stays unchanged.'))
a(('note', 'Local models often give wrong answers, even if they sound convincing, the smaller the more often. Never run suggested commands without checking them.'))
a(('p', 'Which model is right depends on the memory of the graphics card. The first setup detects an NVIDIA card, offers the driver and then marks the right model, Enter is enough. Later you can do this with goose-config, item 1, or mediastudio-config, item 16:'))
a(('table', [('Use', 'Graphics card', 'Model', 'Download'), ('Only for tests', 'none necessary', 'Qwen 3.5 4B (less than 8 GB RAM: 2B)', '3.4 GB'), ('Simple tasks', '8 GB', 'Qwen 3.5 9B', '6.6 GB'), ('Technical and office tasks', '16 GB', 'Ministral 3 14B', '9.1 GB'), ('Media apps by AI too', 'rather 24 GB', 'Qwen 3.8 27B', '18 GB'), ('<b>Important projects</b>', '', '<b>large cloud LLM</b> (goose-config, item 2)', '')], [5.6, 2.6, 6.4, 2.4]))
a(('p', 'All four models understand pictures too and can use tools. The assignment to the graphics cards is calculated from the size of the models and not yet tested with real cards. <b>Other model:</b> enter the name as on ollama.com/library in goose-config, item 1, for example <b>gpt-oss:20b</b> (text only). If there is a pool, the models can be stored there.'))
a(('p', '<b>New models:</b> every version of media-studio brings a checked list. mediastudio-config, item 14, then offers the new model for the class you have chosen, and also a newer version of Ollama. The old model is only deleted after a question.'))
a(('p', '<b>Without a graphics card it takes time:</b> with Qwen 3.5 4B on a Core i7-6700 Goose needed a good 3 minutes for the first answer, because its instructions are read first. The AI Helpdesk in napp-it cs begins to answer after almost one minute, the complete answer took 1 minute 40 seconds.'))
a(('p', '<b>Pictures:</b> Qwen 3.5 4B accepts pictures but reads them unreliably: in the test it read a short text in a simple picture wrongly. Use a large model for screenshots with messages or lists of disks.'))
a(('p', '<b>Own MCP servers:</b> nothing else is necessary to manage the system and for the ArtCraft apps. Servers of others often start with npx (Node.js) or uvx (Python). Goose loads both by itself into the user folder when needed, Node.js takes about 670 MB there. Enter them with goose-config, item 5, for example <b>uvx mcp-server-fetch</b>. Only use servers you trust.'))

a(('h2', '5.7 Graphics cards of NVIDIA'))
a(('p', 'Intel and AMD graphics work at once. For NVIDIA cards the free driver is active at first, it does not use their full power. If mediastudio-config finds an NVIDIA card while loading the programs (first setup or item 20), it offers the driver of NVIDIA from Debian (150 MB, version 550). It is used after the next restart.'))
a(('ul', ['If the Debian driver does not know the card, for example because it is too new, the free driver stays active.', 'Secure Boot has to be off.', 'If the screen stays black after the restart: select the entry <b>basic graphics</b> in the boot menu.', 'To let Ollama use the card too, at least 15 GB have to be free when the AI is loaded. Otherwise it uses the CPU.']))
a(('note', 'The NVIDIA driver is not yet tested with a real NVIDIA card. Tested are the installation and the restart in a VM without an NVIDIA card.'))
a(('h2', '5.8 Status page'))
a(('p', 'The icon <b>Status</b> on the desktop opens a window that you can leave open. It shows CPU, RAM, network and disks as gauges, and services, pools and disks with lamps. The large lamp at the top left sums up everything: green, yellow (please check) or red (action needed).'))
a(('img', 'status', 'Status page after the failure of a disk'))
a(('ul', ['<b>Messages</b> names errors of system, pools and disks in plain words, with model and serial number of the disk. Solved errors stay visible in grey until the restart.', '<b>Yellow</b> is used, among others, for a pool from 80 % usage, a disk that is too warm, first SMART warnings, read errors or a service that is not running.', '<b>Red</b> for a failed disk, damaged files, a SMART failure warning, full storage or a pool from 92 % usage.', 'SMART is read every 10 minutes. Sleeping disks are not woken up for it.', '<b>Keep screen on</b> prevents the monitor from switching off as long as the window is visible.', 'The page changes nothing in the system and can only be opened on the machine itself, not from the network.']))
a(('h2', '5.9 Other programs'))
a(('p', 'Also included are Bluetooth, color profiles for monitors (Settings > Color Profiles), exiftool for metadata, 7zip, and testdisk and ddrescue for data recovery. Everything else of Debian can be loaded in the console:'))
a(('code', 'sudo apt update\nsudo apt install cups system-config-printer     # printing\nsudo apt install obs-studio                     # record the screen, streaming\nsudo apt install nut                            # monitor a UPS'))
a(('h1', '6. Working from the stick'))
a(('h2', '6.1 What is kept'))
a(('table', [('', 'media-studio.usb', 'media-studio.iso'), ('Settings, passwords', 'are kept', 'lost at power off until item 9 was used'), ('Programs, updates, AI', 'are kept', 'as above'), ('OpenZFS module', 'built once', 'again at every start'), ('ZFS pools on own disks', 'always kept', 'always kept')], [5, 5, 7]))
a(('h2', '6.2 Read-only start'))
a(('p', 'Debian itself is write-protected on the stick. The submenu <b>Read-only start / Nur lesen</b> in the boot menu goes one step further: the stick starts with all programs and settings that are on it already, but nothing is written to it any more. All changes are in RAM and are lost at power off.'))
a(('ul', ['Good for permanent use as a video server, for public workplaces and demonstrations: after every start the system is in the same state.', 'A power failure or unplugging the stick does not damage the system.', '<b>ZFS pools stay writable as usual.</b> So videos and projects belong on a pool, not on the desktop.', 'Move the data of cs-team to a pool before, with mediastudio-config, item 8. Otherwise new users, passwords and documents are lost at power off.', '<b>Keep changes:</b> mediastudio-config, item 9, writes everything that was changed since the start from RAM to the stick and restarts. For larger changes and updates better start normally.']))
a(('h2', '6.3 Few writes'))
a(('p', 'To make the stick last long, logs, temporary files and the browser cache are in RAM. Swap is compressed RAM (zram) instead of the stick. System logs are therefore gone after a restart.'))
a(('h2', '6.4 Updates'))
a(('p', 'mediastudio-config, item 14, updates Debian on the live stick too. The kernel stays at the version of the image. A new version of media-studio comes with a new stick, the settings can be taken along (chapter 9).'))

a(('h1', '7. Spare stick and clones'))
a(('p', 'There are two kinds of clones. Both have everything on board and need no internet:'))
a(('table', [('', 'Spare stick', 'Stick for another workstation'),
 ('Purpose', 'replacement if the boot stick fails', 'many equal workstations, passing on'),
 ('Passwords, keys, users', 'same as on the original', 'new, every stick begins with the first setup'),
 ('Way', 'mediastudio-config, item 13', 'mediastudio-config, item 15, then copy'),
 ('Works with', 'live stick and ZFS stick', 'live stick')], [4, 6, 7]))
a(('h2', '7.1 Spare stick'))
a(('p', 'Plug in a second stick and select <b>item 13</b> in mediastudio-config. The running stick is copied completely, a ZFS stick with all boot environments. cs-team stops for a short time. The new stick may be larger or smaller, as long as the data fit.'))
a(('p', 'If the boot stick fails, plug in the spare stick and start: it goes on with the same settings, users and shares. Create the spare stick again after larger changes.'))
a(('note', '<b>Never start with both sticks at the same time.</b> They are identical, even the pool ID. As long as only one is plugged in, this does not matter.'))
a(('h2', '7.2 Master stick for other workstations'))
a(('p', 'This is how to make your own master:'))
a(('ol', ['Write <b>media-studio.usb</b> to a stick and start it. OpenZFS is built once.', 'Load the programs (Enter in the first setup), further apps with the ArtCraft Launcher.', 'Install updates if necessary (item 14).', '<b>Item 15: reset for cloning.</b> For safety you have to type RESET. Then the computer switches off.', 'Copy the stick 1:1.']))
a(('table', [('Is deleted', 'Is kept'), ('root and admin password, SSH keys, certificates', 'OpenZFS module'), ('all settings of napp-it cs', 'installed programs and updates'), ('cs-team with users and data on the stick', 'Ollama and models'), ('network, computer name, machine ID', 'ZFS pools (are only exported)'), ('live user with all files', '')], [9, 8]))
a(('h2', '7.3 Copy the master'))
a(('code', '# Linux: save the master as a file, then write it to as many sticks as you like\ndd if=/dev/sdX of=master.img bs=4M status=progress\ndd if=master.img of=/dev/sdY bs=4M oflag=direct conv=fsync status=progress'))
a(('ul', ['<b>The new stick must not be smaller</b>, not even by a few MB. A stick with 8 or 16 GB is therefore the best master.', '<b>A larger stick is fully used</b>: the storage area grows by itself at the first start.', 'Every clone begins with the first setup and creates its own keys.']))
a(('note', '<b>Passing on clones:</b> deleted data may be recoverable. Item 15 therefore offers to overwrite the free space. A clone you pass on also contains the finished OpenZFS module, so the license question of 2.3 applies.'))
a(('h2', '7.4 OpenZFS without waiting'))
a(('p', 'After the first build the module is also available as a package in /var/lib/cs-iso/zfs-modules-kernel.deb. Copied into the folder <b>packages</b> on the partition MEDIASTUDIO of another stick, it is installed there within seconds. It only fits sticks with the same image.'))

a(('h1', '8. Permanent installation'))
a(('p', 'mediastudio-config copies the <b>running system</b> to another disk or another stick: with all programs, updates, settings, passwords and the finished OpenZFS module. Only the live user is replaced by your own one. There are three ways:'))
a(('table', [('Item', 'Target', 'Filesystem', 'Start'),
 ('10', 'hard disk or SSD', 'ext4', 'UEFI and BIOS (GRUB)'),
 ('11', 'hard disk, SSD or mirror of two disks', 'ZFS with boot environments', 'UEFI only (ZFSBootMenu)'),
 ('12', 'another USB stick or USB disk', 'ZFS with boot environments', 'UEFI only, on every PC')], [1.6, 6, 4.8, 4.6]))
a(('note', '<b>Use good disks and sticks.</b> An installed system writes more than the live stick. For USB a USB SSD or a fast brand stick from 16 GB is recommended, for the built-in disk an SSD or NVMe.'))
a(('h2', '8.1 Steps'))
a(('ol', ['Start from the stick, go through the first setup and wait until OpenZFS is ready.', 'Install the programs you want and updates, they are taken along.', 'Select item 10, 11 or 12 in mediastudio-config. For items 11 and 12 the boot manager ZFSBootMenu is loaded from the internet. Without internet put the file into the folder packages of the stick before.', 'Select the target disk, set your own user and password.', '<b>All data on the target are deleted.</b> For safety you have to type the name of the disk. Disks of an imported pool are not offered at all.', 'Switch the computer off, unplug the boot stick, start from the new disk.']))
a(('img', 'install', 'Installation to a hard disk with ZFS'))
a(('h2', '8.2 Boot environments'))
a(('p', 'A boot environment is a complete, bootable copy of the system that needs almost no space. If an update goes wrong, just start the state before. mediastudio-config, <b>item 17</b>, shows all boot environments and can create them, select one for the start and delete them. <b>Item 14 creates one automatically before every update.</b>'))
a(('img', 'be', 'Boot environments in mediastudio-config'))
a(('p', 'If the system does not start at all, ZFSBootMenu helps: press a key at the start and select the boot environment.'))
a(('img', 'zbm', 'ZFSBootMenu at the start'))
a(('p', 'User files (/home), the data of cs-team and the AI models are in filesystems of their own. Going back to an older system does not change them.'))
a(('table', [('Filesystem', 'Content'), ('rpool/ROOT/media-studio-date', 'the system, one per boot environment'), ('rpool/home', 'user files'), ('rpool/cs-team-data', 'data of cs-team'), ('rpool/ollama', 'models of the local AI')], [7, 10]))
a(('p', 'On a USB stick the pool is called usbpool. There the logs stay in RAM, and writes are collected for a longer time.'))
a(('note', '<b>Do not run zpool upgrade for rpool and usbpool.</b> The boot manager has to know all features of the pool. Data pools are not affected.'))

a(('h1', '9. Updates'))
a(('p', 'New versions are published as a release on GitHub in the project <b>napp-it_media-studio</b>. What to do depends on how the system runs:'))
a(('table', [('System', 'Install a new version', 'In between'),
 ('Live stick', 'write a new stick, take the settings along (9.1)', 'mediastudio-config, item 14, without kernel'),
 ('Installed, ext4', 'mediastudio-config, item 14 (9.2)', 'same'),
 ('Installed, ZFS or ZFS stick', 'mediastudio-config, item 14, with automatic boot environment (9.2)', 'same')], [4.6, 7.4, 5]))
a(('h2', '9.1 New live stick with a new version'))
a(('p', 'The new image contains the current state of Debian, OpenZFS, napp-it cs, cs-team and the web apps. Your own settings come to the new stick with a file on the data pool.'))
a(('ol', ['<b>Old stick:</b> mediastudio-config, item 19, then 1: <b>save settings</b>. The file is stored on the pool in media-studio-backup.',
 'Shut down the computer and unplug the old stick. It stays unchanged and is the spare.',
 'Download the newest media-studio.usb and the file media-studio.sha256 on GitHub under <b>Releases</b>. Check the checksum: under Linux with sha256sum -c media-studio.sha256, under Windows with certutil -hashfile media-studio.usb SHA256.',
 'Write the image to a <b>second</b> stick (3.3) and start from it. Skip the questions of the first setup with Enter and wait until OpenZFS is ready.',
 'mediastudio-config, item 5: import the data pool.',
 'mediastudio-config, item 19, then 2: <b>take over saved settings</b>, then restart.',
 'Load the apps of the ArtCraft Launcher and local AI models that were on the old stick again.']))
a(('img', 'save', 'Save the settings on the pool'))
a(('table', [('Is taken along', 'Is not taken along'), ('settings, jobs and users of napp-it cs', 'installed programs and Debian updates (are in the new image)'), ('cs-team with users, shares and certificates; its data if they are still on the stick', 'files of the live user on the desktop and in its folder'), ('root and admin password, SSH keys', 'AI models on the stick'), ('network, computer name, language, keyboard, time zone', 'ZFS pools: stay unchanged on their disks')], [8.5, 8.5]))
a(('note', '<b>The file contains passwords and keys.</b> It is only readable for root. If the pool is replicated, the file is on the target too. As a napp-it job (Other Job) it can be renewed regularly with the command mediastudio-config --save poolname.'))
a(('h2', '9.2 Installed system'))
a(('p', 'mediastudio-config, <b>item 14</b>, works in this order:'))
a(('ol', ['<b>media-studio itself</b>: if there is a newer release on GitHub, mediastudio-config, cs-install and cs-vm are renewed after a question.', '<b>Local AI</b> (if loaded): newer version of Ollama and newly suggested model, each after a question.', '<b>Debian, kernel and OpenZFS</b>: list of the available updates, question, installation.', 'On a system with ZFS a <b>boot environment</b> with the old state is created before. After the update it is checked whether OpenZFS fits the new kernel. If not, a warning is shown.', 'Restart if asked for.']))
a(('p', 'napp-it cs, cs-team and the web apps have their own versions and are updated in napp-it cs in the browser:'))
a(('table', [('Part', 'Menu in napp-it cs'), ('napp-it cs', 'About > Frontend Update and Backend Update'), ('cs-team and other cs tools', 'About > CS Tools Download, then restart System > Services > cs-team'), ('WordCraft, GridCraft and other web apps', 'About > Webcraft Downloads'), ('FilmCraft and other Linux apps', 'ArtCraft Launcher on the desktop')], [7, 10]))
a(('h2', '9.3 If an update causes problems'))
a(('ul', ['<b>System on ZFS:</b> mediastudio-config, item 17, select the boot environment update-date for the start and restart. If the system does not start any more, press a key in ZFSBootMenu and select it there. Data in /home, cs-team and on pools stay at the new state.', '<b>System on ext4:</b> there is no way back. Before large updates write a copy to a second disk with mediastudio-config, item 10.', '<b>Live stick:</b> just use the old stick again.']))
a(('note', '<b>New main version of Debian</b> (for example from 13 to 14): use a new image and install again. Save the settings before with item 19 and take them over afterwards.'))
a(('h2', '9.4 Build your own image'))
a(('p', 'A new image is made by a script, without further manual work. You need a computer or a VM with Debian 13, 60 GB of space and internet:'))
a(('code', 'apt install live-build git curl unzip jq\ngit clone https://github.com/guenther-alka/napp-it_media-studio\ncd napp-it_media-studio\n./build.sh                 # as root, about 15 minutes, result in /root/iso-out'))
a(('table', [('Part', 'Source during the build'), ('Debian, kernel, OpenZFS, drivers', 'Debian 13, OpenZFS from the backports'), ('napp-it cs', 'www.napp-it.org, napp-it_cs.zip'), ('cs-team and all other cs tools', 'newest release on GitHub'), ('ArtCraft Launcher and web apps', 'newest release on GitHub')], [7, 10]))
a(('p', 'The script checks all files from GitHub with their checksum and writes the included versions to media-studio.versions.txt. Before you pass the image on, start it in a VM (chapter 11) and check first setup, pool and share.'))

a(('h1', '10. Move a Proxmox VM to napp-it media-studio'))
a(('p', 'napp-it media-studio can start virtual machines of a Proxmox server, directly from a napp-it replication. Proxmox and media-studio use the same technology (KVM/QEMU), so nothing has to be converted.'))
a(('table', [('Use', 'Benefit'), ('Emergency', 'If the Proxmox server fails, important VMs go on running on another computer.'), ('Check a backup', 'Start a VM from the replication in a separate network, look at it and delete it again. The original goes on running.'), ('Move', 'Bring a single VM to the workstation when needed.')], [4, 13]))
a(('note', 'Complete virtual machines can be taken over, not containers (LXC). There is no Proxmox GUI: they are managed with mediastudio-config, item 18, or with the command <b>cs-vm</b>.'))
a(('h2', '10.1 Preparation on the Proxmox server'))
a(('ol', ['In napp-it cs create a job under <b>Jobs > Replicate</b> for the ZFS filesystem with the VM disks, for example tank/data. The target is a pool on media-studio.', 'Set <b>enable recursiv = yes</b>, so that all disks are included.', 'Enter the folder <b>/etc/pve</b> at <b>Include regular folders</b>. This way the settings of the VMs are in the same snap as their disks.', 'If there are VMs on several pools, create one job per pool.']))
a(('p', 'As an alternative move a pool with such snaps to this computer and import it with mediastudio-config, item 5.'))
a(('h2', '10.2 Import a VM'))
a(('ol', ['mediastudio-config, <b>item 18</b>. At the first time install QEMU with item 7 (about 40 MB from the internet).', 'Item 1: select the snap, the newest is at the top. Then the list shows all VMs and whether their disks are complete.', 'Enter the VM number and select the kind:']))
a(('table', [('', 'Clone (default)', 'Own copy'), ('Time', 'a few seconds', 'depends on the size'), ('Space', 'almost none, only changes', 'like the original'), ('Pool', 'the same as the replication', 'free choice, for example NVMe'), ('Dependency', 'the snap of the replication cannot be deleted as long as the clone exists', 'none'), ('Good for', 'checking a backup, quick emergency', 'permanent use')], [3.4, 6.8, 6.8]))
a(('p', 'In both cases the replication goes on unchanged. A clone can become an independent VM later without copying (10.6). The imported disks and the VM file are on the pool under <b>pool/vm</b>.'))
a(('img', 'vmimport', 'Import a VM from a snap of the replication'))
a(('h2', '10.3 Start: test, moved or copied?'))
a(('p', 'Before the start you are asked how the VM shall be connected to the network. This prevents double addresses:'))
a(('table', [('', 'Test (default)', 'Moved', 'Copied'), ('Network', 'own NAT, internet works, no contact to the LAN', 'LAN', 'LAN'), ('MAC address and ID', 'same', 'same', 'new'), ('IP by DHCP', 'internal', 'same as before', 'new'), ('Fixed IP', 'does not matter', 'same', '<b>double</b>, change it in the VM'), ('Original on Proxmox', 'may run', '<b>must be off</b>', 'may run')], [3.6, 4.6, 4.2, 4.6]))
a(('p', 'With <b>moved</b> it is checked before whether the original still answers in the network. Then the VM does not start. With <b>copied</b> Windows may ask for a new activation, because the ID changes. Some Linux systems, above all cloud images, bind their network settings to the MAC address. With <b>copied</b> they have no network until you change that in the VM.'))
a(('note', '<b>Never go on using the same VM on both sides.</b> Changes on media-studio do not get back to the Proxmox server. After an emergency it has to be clear which state counts.'))
a(('h2', '10.4 Commands'))
a(('table', [('Command', 'Function'), ('cs-vm list', 'all imported VMs with their state'), ('cs-vm start 105', 'start, asks for test, moved or copied'), ('cs-vm view 105', 'screen of the VM in a window'), ('cs-vm stop 105', 'shut down as with the power button'), ('cs-vm kill 105', 'switch off hard if the VM does not react any more'), ('cs-vm auto 105', 'start with the computer, on or off'), ('cs-vm promote 105', 'take over the clone for good (10.6)'), ('cs-vm destroy 105', 'delete the imported VM')], [5, 12]))
a(('p', 'Running VMs are also shown in the status of mediastudio-config.'))
a(('img', 'vmmenu', 'The menu for virtual machines'))
a(('p', '<b>destroy</b> only deletes the imported disks and the VM file on media-studio, after you have typed the VM number. Replication, snaps and the original on Proxmox are kept.'))
a(('h2', '10.5 What has to be adapted'))
a(('ul', ['<b>Pool and storage names</b>: nothing. cs-vm finds the disks by itself.', '<b>RAM</b>: if there is not enough, the VM does not start. Reduce the line memory in /pool/vm/number.conf.', '<b>CDs and ISO files</b> are not in the replication. Copy them to /pool/vm/iso if necessary.', '<b>Passed-through cards</b> and USB devices are left out.', '<b>Network</b>: without a bridge the VM reaches the complete LAN, but not its own computer. If it shall use the shares of that computer too, create the bridge vmbr0 in item 18 with item 8. Over WLAN only the kind test is possible.', '<b>Virtualization</b> (VT-x or AMD-V) has to be on in the BIOS of the computer.']))
a(('h2', '10.6 Move for good'))
a(('p', 'If a cloned VM shall stay on media-studio permanently, <b>cs-vm promote</b> (menu: take over for good) makes it independent at once, without copying disks. Then the target of the replication may be deleted.'))
a(('note', '<b>This usually ends the replication of this VM.</b> The imported snap and all older ones move from the replication target to the VM. If it was the newest one, the next incremental run has no base, and the job has to begin again in full. cs-vm shows a warning in this case.'))
a(('h2', '10.7 Tested with'))
a(('table', [('VM', 'Result'), ('Debian 12 (cloud image), BIOS, DHCP', 'starts in all three kinds. Moved: same IP as on Proxmox. Copied: no network, because the image is bound to the MAC address'), ('Windows 11, UEFI with Secure Boot, TPM 2.0', 'starts up to the sign in, from Proxmox 9.1. Copied: new IP by DHCP')], [7.5, 9.5]))
a(('note', 'The license of a guest system may define on which hardware or on how many computers it may run. This also applies to a VM that was taken over.'))

a(('h1', '11. Test in Proxmox'))
a(('p', 'Almost everything can be tried without risk in a virtual machine, without a stick and without a computer of its own. All pictures in this manual were made in such a VM.'))
a(('table', [('Function', 'In a Proxmox VM'),
 ('First setup, napp-it cs, cs-team, SMB shares, web apps', 'yes'),
 ('Installation to a disk, boot environments, cloning', 'yes, with more virtual disks'),
 ('Import and start Proxmox VMs (chapter 10)', 'yes, but nested and therefore slower; needs the CPU type host'),
 ('SMB Direct', 'only with a passed-through network card (11.3)'),
 ('FilmCraft', 'starts, but without a graphics card only to have a look'),
 ('Real USB stick', 'yes, pass it through (11.2)')], [8.5, 8.5]))
a(('note', '<b>Start imported VMs here only as test.</b> If media-studio runs on the same Proxmox server as the original, both are in the same network.'))
a(('h2', '11.1 Create a VM with the USB image'))
a(('p', 'Copy the image to /var/lib/vz/template/iso and run this on the Proxmox host. 113 is the number of the VM, local-zfs the storage:'))
a(('code', 'qm create 113 --name media-studio --memory 8192 --cores 4 --cpu host --ostype l26 \\\n  --machine q35 --bios ovmf --efidisk0 local-zfs:1,efitype=4m,pre-enrolled-keys=0 \\\n  --scsihw virtio-scsi-single --net0 virtio,bridge=vmbr0 --vga virtio --agent 1\n\n# the USB image as a disk, enlarged like a 16 GB stick\nqm set 113 --sata0 local-zfs:0,import-from=/var/lib/vz/template/iso/media-studio.usb\nqm resize 113 sata0 16G\nqm set 113 --boot order=sata0\n\n# two disks for a test pool\nqm set 113 --scsi1 local-zfs:8,serial=zdata1 --scsi2 local-zfs:8,serial=zdata2\nqm start 113'))
a(('p', 'Then open the <b>console</b> of the VM in the Proxmox GUI. Important is <b>pre-enrolled-keys=0</b>, this switches Secure Boot off.'))
a(('h2', '11.2 Pass through a real stick'))
a(('p', 'If the written stick is plugged into the Proxmox host, the VM can start directly from it. lsusb shows the numbers of vendor and device:'))
a(('code', 'lsusb                                     # e.g. ID 125f:312b A-DATA ... S102 Pro\nqm set 113 --usb0 host=125f:312b,usb3=1\nqm set 113 --boot order=usb0'))
a(('h2', '11.3 Pass through an RDMA card'))
a(('p', 'For a test with SMB Direct the VM gets the complete card. The card must not share its IOMMU group with other devices, otherwise the host loses these devices too.'))
a(('code', "lspci -nn | grep -i ethernet\nfind /sys/kernel/iommu_groups/ -name '0000:06:00*'      # check the group\nqm set 113 --hostpci0 0000:06:00,pcie=1"))
a(('h2', '11.4 Test steps'))
a(('ol', ['Start, go through the first setup, wait until mediastudio-config shows OpenZFS as ready.', 'Create a mirror of the two test disks in napp-it cs.', 'Create a guest share with mediastudio-config, item 6, and open it from another computer with guest / guest.', 'Restart: passwords, pool and share must still be there.', 'Try mediastudio-config, item 11, on a third empty disk and start from it.', 'Run mediastudio-config, item 15, and start again: the first setup appears again, OpenZFS is ready at once.']))
a(('h2', '11.5 Results'))
a(('p', 'Measured on 27 and 28 December 2026 on Proxmox VE 9 with an Intel Core i7-6700, VM with 4 cores and 8 GB RAM, without a graphics card:'))
a(('table', [('Test', 'Result'),
 ('Start from the USB image', 'UEFI and BIOS'),
 ('Write a 16 GB stick (ADATA S102 Pro)', '83 s at 23 MB/s, read at 67 MB/s, checksum correct'),
 ('Start from the real stick', 'storage area grows to 13 GB at the first start'),
 ('Set up OpenZFS, first start', '2.5 minutes from the virtual stick, 5 minutes from the real stick on a busy server'),
 ('OpenZFS at every further start', '1 s at most'),
 ('Installation ext4', '69 s, starts with UEFI and BIOS'),
 ('Installation ZFS', '77 s, change of the boot environment tested'),
 ('Installation to USB with ZFS', '63 s to a virtual stick with 12 GB'),
 ('Clone the stick', 'live stick 38 s, ZFS stick 52 s, each to a smaller virtual stick with 8 GB'),
 ('Start up to the desktop, installed', '21 s')], [8, 9]))

a(('h1', '12. Security'))
a(('ul', ['<b>Own keys per stick</b>: certificates, SSH keys and the start password are created at the first start. The image contains none.', '<b>SSH is off</b> until you switch it on. The live user can never sign in over SSH.', '<b>On the machine the live user has all rights.</b> Whoever sits in front of the computer can change everything. For a place that is open to others the installation to a hard disk with an own user is better.', '<b>Treat the stick like a key</b>: it contains passwords and certificates and is not encrypted.', '<b>Only use it in protected networks.</b> Do not make napp-it cs and cs-team directly reachable from the internet.']))
a(('table', [('Port', 'Service'), ('80, 443', 'napp-it cs and web apps'), ('9004', 'cs-team'), ('445, 135, 137', 'SMB server of cs-team'), ('5445', 'SMB Direct with iWARP cards'), ('45000', 'napp-it backend, only with key'), ('22', 'SSH, only if switched on')], [4, 13]))

a(('h1', '13. Troubleshooting'))
a(('table', [('Problem', 'Solution'),
 ('The stick does not start', 'Switch Secure Boot off, try another USB port, write the image again. With the .iso select DD mode in Rufus.'),
 ('The screen stays black', 'Select the entry <b>basic graphics</b> in the boot menu.'),
 ('OpenZFS does not get ready', 'Look at the log: /var/log/cs-zfs-setup.log. If there is not enough memory, use at least 4 GB RAM.'),
 ('napp-it cs reports a wrong password', 'mediastudio-config, item 8, set a new admin password.'),
 ('A share does not appear', 'Wait about 40 seconds. Check in cs-team under Settings > SMB whether the SMB server is running.'),
 ('Guest access is refused', 'Set the admin password with mediastudio-config (this switches the account guest on). Windows 11 allows guest access only after you have enabled it, then sign in with guest / guest.'),
 ('SMB Direct is not used', 'mediastudio-config, item 7. Switch signing and encryption off on the client (cs-team manual 20.8).'),
 ('The stick shows 0 bytes', 'The controller of the stick is broken, use another stick.')], [5.5, 11.5]))

a(('h1', '14. Licenses and status'))
a(('p', 'napp-it media-studio is a compilation of free software: Debian (different free licenses, firmware passed on unchanged), OpenZFS (CDDL, as source), cs-team (BSD 2-Clause), Goose (Apache 2.0, unchanged original), ZFSBootMenu (MIT) and Ollama (MIT), these two are only loaded when needed, ArtCraft Launcher and web apps (MIT or Apache 2.0, unchanged originals; name and logo belong to ArtCraft). Proxmox is a registered trademark of Proxmox Server Solutions GmbH, this project is not connected with them. For napp-it cs the conditions in its menu About apply (free of charge for a single computer, for private use also for a cluster with up to three computers).'))
a(('p', '<b>Own parts:</b> The scripts, the status page and this manual are under the license BSD 2-Clause. It does not cover the included programs.'))
a(('p', '<b>Source code:</b> The source packages of the Debian programs in the image are in the same GitHub release next to the image (media-studio-version-sources-1.tar and following), in exactly the versions of the image. The file media-studio-version.packages.txt names the source of every package.'))
a(('p', '<b>Versions:</b> 0.1 release candidate. The number is in the file name, in the boot menu and at the top of mediastudio-config.'))
a(('p', '<b>Status:</b> first release candidate.'))
