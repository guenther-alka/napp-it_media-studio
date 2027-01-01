# -*- coding: utf-8 -*-
# Blocks: ('h1',t) ('h2',t) ('p',t) ('ul',[t..]) ('ol',[t..]) ('code',t) ('img',name,caption) ('table',rows,widths_cm) ('note',t) ('pb',) ('part',title,text)
L = 'de'
TITLE = 'napp-it media-studio'
SUBTITLE = 'Handbuch v. 0.5.1'
TAGLINE = 'AI managed Debian on USB with ZFS Web-GUI, SMB Direct with Windows-alike ACL, server-side copy, snaps as previous versions, LDAP Server, Team Cloud, ArtCraft Apps and Proxmox VM Launcher'
VERSION = 'Version @VERSION@ - Stand 1. Januar 2027'
TOC = 'Inhalt'
PAGE = 'Seite'
FOOT = 'napp-it media-studio Handbuch'

B = []
a = B.append

a(('h1', '1. Überblick'))
a(('h2', '1.1 Was ist das media-studio ISO?'))
a(('p', '<b>Eine Baukasten-Distribution für alle:</b> ein kleines Live-System zum Starten von Stick oder DVD, aus dem ein Arbeitsplatz, ein Server oder beides zugleich wird.'))
a(('ul', ['<b>Notfallsystem:</b> Es startet auf jedem PC, ohne etwas zu installieren, und greift auf vorhandene ZFS-Pools zu.',
 '<b>Installer:</b> Es installiert in wenigen Minuten ein komplettes media-studio auf eine USB-Disk oder eine interne Platte, immer auf ZFS und mit Bootmenü. Alle weiteren Platten stehen für Datenpools bereit.',
 '<b>Baukasten:</b> Jeder schaltet nur ein, was er braucht, und holt sich weitere Programme und Server als Add-on dazu (5.12).',
 '<b>Abgesichert:</b> Jedes Update lässt sich im Bootmenü zurücknehmen. Mit studio-imager entsteht aus dem laufenden System ein startfähiges Backup oder ein Master für weitere Rechner.']))
a(('p', '<b>Das wichtigste Ziel war KISS</b> (keep it simple). media-studio lässt sich ohne IT-Abteilung einrichten und betreiben. Es ist aber auch für IT-Abteilungen gedacht, denn gerade dort wird dieses Ziel oft vergessen.'))
a(('h2', '1.2 Einsätze'))
a(('table', [('Einsatz', 'Was media-studio dafür mitbringt'),
 ('<b>Laptop</b> als universeller Arbeitsplatz', 'Desktop, Browser, Medienprogramme, Text und Tabellen im Browser. Mit Moonlight auch Videoschnitt aus der Ferne auf einem stärkeren Rechner (6.6). Moonlight kommt mit dem Add-on Sunshine + Moonlight (5.12). Mit Akku sperrt sich der Bildschirm und der Rechner spart Strom (5.13).'),
 ('<b>Desktop</b> als universeller Arbeitsplatz', 'Wie beim Laptop, dazu Videoschnitt mit FilmCraft direkt am Gerät, Daten auf einem lokalen ZFS-Pool. Mit Sunshine nutzen auch andere Geräte seine Leistung (6.6).'),
 ('<b>Schnittplatz und Videoserver</b> für mehrere Cutter', 'Ein Cutter arbeitet direkt am media-studio, weitere Windows-, macOS- und Linux-Rechner über 10 oder 25 GbE auf seinen Freigaben (1.3).'),
 ('<b>Homeserver</b>', 'ZFS mit Snapshots, eigene Cloud mit Kalender und Dateien, LDAP-Server, virtuelle Maschinen, Container und mehr.'),
 ('<b>Storageserver</b>', 'SMB, mit passender Netzwerkkarte über RDMA (SMB Direct), und NFS. NFS über RDMA ist geplant.'),
 ('<b>Server für Team, Firma oder Schule</b>', 'Praktisch alles, was man braucht, auf einem Rechner: Benutzer und Gruppen, Kalender, Dateien, Text und Tabellen im Browser, Backup, Alarme per Mail und Chat (5.8), Zugang von unterwegs über VPN (6.8). Freigaben mit Windows-artigen ACL: Vererbung, Gruppen in Gruppen und Windows-SID als Referenz.'),
 ('<b>Universalserver für IT-Abteilungen</b>', 'Storage, LDAP, Virtualisierung, Container und Replikation auf einem überschaubaren System statt auf vielen. Verwaltet wird es im Browser, ein Master richtet weitere Rechner gleich ein. <b>Auch als Ad-hoc-System,</b> wenn nach Viren, einem Angriff oder Ransomware alles andere abgeschaltet werden muss: Ein sauberer Rechner ist vom Boot-Stick oder Master in Minuten bereit und stellt Daten aus ZFS-Snapshots oder einer Replikation wieder zur Verfügung oder ermöglicht <b>Ad-hoc-Team-Kommunikation</b> über die eingebaute Cloud-Funktionalität (Chat, Kalender, Dateien).'),
 ('<b>Ersatzsystem</b>', 'Fällt ein Server aus, startet ein anderer PC vom Boot-Stick oder vom Backup und importiert den Pool. VMs eines Proxmox-Servers starten aus der napp-it Replikation (Kapitel 10).'),
 ('<b>Testen</b>', 'Hardware, Netzwerkkarten oder napp-it ausprobieren, ohne etwas zu installieren.')], [5, 12]))
a(('p', 'Was für welchen Einsatz einzurichten ist und was ausgeschaltet bleiben kann, steht in Kapitel 14.'))
a(('h2', '1.3 Empfohlene Hardware'))
a(('p', 'Welche Teile zählen, hängt vom Einsatz ab: beim NAS die <b>Platten</b>, beim Schnitt aus der Ferne die <b>Grafikkarte</b>, bei mehreren Schnittplätzen das <b>Netz und der Pool</b>. Die Mindestwerte stehen in 3.1.'))
a(('table', [('', 'ZFS-Speicher und NAS', 'Ein Cutter aus der Ferne (Sunshine, 6.6)', 'Mehrere Cutter, 4K und 8K (SMB Direct, 5.3)'),
 ('<b>Wichtig</b>', 'Platten', '<b>Grafikkarte</b>', '<b>RDMA-Karte, 25 bis 100 GbE</b>, und schneller Pool'),
 ('CPU', '4 Kerne, Stromsparen erlaubt', '8 Kerne oder mehr', '12 Kerne oder mehr, hoher Takt'),
 ('RAM', '16 GB, besser 32 GB, ECC empfohlen', '32 bis 64 GB', '64 bis 128 GB mit ECC, dient als Lesecache'),
 ('Grafikkarte', 'die eingebaute genügt', 'NVIDIA RTX, Intel Arc oder AMD Radeon mit Videoencoder, 12 GB Speicher oder mehr', '<b>gute Karte</b>, weil das media-studio zugleich Hauptarbeitsplatz ist; ebenso in jedem weiteren Schnittrechner'),
 ('Netzwerk', '1 oder 2,5 GbE, 10 GbE für mehrere Benutzer', '1 GbE genügt', '25 GbE mit RDMA, <b>direkt mit DAC-Kabel verbunden</b>; ab etwa 4 Rechnern ein Switch und 100 GbE im media-studio'),
 ('Systemplatte', 'SSD ab 32 GB', 'NVMe ab 250 GB', 'SSD oder NVMe ab 64 GB, am besten gespiegelt'),
 ('Datenpool', 'Festplatten: 2 als Mirror oder ab 5 als RAID-Z2', 'NVMe oder SSD als Mirror, Festplatten für das Archiv', 'mehrere NVMe-Mirrors, zweiter Pool mit Festplatten für das Archiv'),
 ('Client', 'jeder PC, Mac oder Browser', 'dünner Laptop, Tablet oder Mac mit Moonlight', 'weitere Schnittrechner: ein zweites media-studio, Windows 11 Pro for Workstations oder Enterprise; Mac ohne SMB Direct')], [2.4, 4.2, 5.2, 5.2]))
a(('note', '<b>Empfehlung für mehrere Cutter:</b> Ein media-studio ist Hauptarbeitsplatz und zugleich die gemeinsame Videoablage. Dort wird direkt am lokalen Pool geschnitten, ohne Umweg über das Netz. Die anderen Schnittplätze arbeiten über 25 GbE auf seinen Freigaben. Ein eigener Server ist nicht nötig.'))
a(('ul', ['<b>Ein DAC-Kabel reicht.</b> Das ist ein fertiges Kupferkabel mit SFP28-Steckern, üblich bis etwa 3 m. Es verbindet zwei Rechner direkt, ohne Switch. Für größere Entfernungen gibt es fertige Glasfaserkabel (AOC).', '<b>Eine Karte mit zwei Anschlüssen</b> versorgt zwei weitere Schnittplätze direkt. Jede Verbindung bekommt ihr eigenes kleines Netz mit festen Adressen, zum Beispiel 10.10.10.1 und 10.10.10.2 am ersten Kabel, 10.10.20.1 und 10.10.20.2 am zweiten (mediastudio-config, Punkt 3, Gateway leer lassen).', '<b>Internet und Verwaltung</b> laufen weiter über den normalen Netzanschluss jedes Rechners.', 'Das media-studio muss laufen, solange andere schneiden. Snapshots und eine Replikation auf ein NAS schützen die gemeinsamen Daten.']))
a(('p', '<b>Wie viele Videospuren schafft das Netz?</b> Gerechnet mit ProRes 422 HQ und 25 Bildern/s: 4K braucht etwa 92 MB/s je Spur, 8K etwa 370 MB/s. Komprimiertes Kameramaterial (H.264, H.265) braucht viel weniger.'))
a(('table', [('Netz', 'Nutzbar beim Lesen', '4K-Spuren', '8K-Spuren'), ('10 GbE', 'etwa 1,1 GB/s', '12', '2 bis 3'), ('25 GbE mit SMB Direct', 'etwa 2,2 GB/s, gemessen mit einem Client', '24', '5 bis 6'), ('100 GbE mit SMB Direct', 'meist begrenzt der Pool, nicht gemessen', 'je nach Pool', 'je nach Pool')], [4.6, 6.4, 3, 3]))
a(('ul', ['Das sind Rechenwerte für alle Cutter zusammen. Für ruckelfreies Arbeiten nur etwa die Hälfte einplanen.', '<b>25 GbE</b> reicht für 2 bis 4 Schnittplätze mit 4K. <b>100 GbE</b> im media-studio lohnt sich bei mehreren 8K-Plätzen oder wenn mehrere Clients mit 25 GbE gleichzeitig voll lesen. Der Pool muss diese Leistung auch liefern: Eine NVMe schafft 3 bis 7 GB/s, eine Festplatte etwa 0,2 GB/s.', '<b>RDMA-Karten:</b> Chelsio (iWARP) ist am einfachsten einzurichten, sie läuft mit jedem Switch. NVIDIA/Mellanox und Intel siehe 5.3. Eine 25-GbE-Karte braucht einen Steckplatz mit 8 Lanes, eine 100-GbE-Karte 16 Lanes.', '<b>Grafikkarte für Sunshine:</b> Bei NVIDIA den Treiber aus 5.7 laden, der freie Treiber kann nicht kodieren. Für Kameramaterial in H.265 10 Bit 4:2:2 auf eine Karte achten, die es selbst dekodiert, zum Beispiel NVIDIA RTX 50 oder Intel Arc. Auf echten Grafikkarten ist Sunshine im media-studio noch nicht getestet.', '<b>Alles in einem:</b> Ein Rechner mit guter Grafikkarte, NVMe-Pool und RDMA-Karte kann alle drei Aufgaben gleichzeitig übernehmen.']))
a(('h2', '1.4 Was enthalten ist'))
a(('table', [('Baustein', 'Version', 'Aufgabe'),
 ('Debian 13 mit XFCE', 'Kernel 6.12', 'Grundsystem und einfache grafische Oberfläche'),
 ('OpenZFS', '2.4.5', 'Datenpools, Snapshots, Replikation'),
 ('napp-it cs', 'rc 27.01.01.15', 'Web-Oberfläche für Pools, Dateisysteme, Snapshots und Jobs'),
 ('cs-team', '0.92.0', 'SMB-Server mit SMB Direct, LDAP-Server, Team Cloud'),
 ('cs-Werkzeuge', '', 'cs-sync, cs-stream, cs-send, cs-freeze4snap, cs-sleeper, cs-console, cs-s3gateway, cs-imageindex und cs-aihelp (AI Helpdesk) für napp-it cs'),
 ('ArtCraft-Apps', '', 'WordCraft, GridCraft, PDFCraft, FilmCraft, EffectCraft und PhotoCraft, werden beim ersten Start geladen'),
 ('Add-ons & Updates', '', 'ArtCraft-Apps, lokale KI, Kdenlive, OBS, Thunderbird, darktable, Jellyfin, Immich und andere nachladen, alle Updates an einer Stelle (5.12)'),
 ('ArtCraft Launcher', '', 'alle ArtCraft-Apps für Linux und für den Browser, dazu freie Schriften (5.5)'),
 ('ArtCraft Web-Apps', '', 'WordCraft, GridCraft, DeckCraft, PDFCraft, DesignCraft, PhotoCraft, FilmCraft, EffectCraft und SoundCraft im Browser, über den darauf optimierten Webserver von cs-team'),
 ('Werkzeuge', '', 'Firefox, VLC, ffmpeg, Midnight Commander, smartmontools, SSH-Server, Remotedesktop (xrdp), RDMA-Werkzeuge'),
 ('cs-vm', '', 'startet VMs und LXC-Container aus einer Proxmox-Replikation (QEMU und LXC werden bei Bedarf geladen)'),
 ('Goose', '1.64', 'KI-Desktop-Assistent zur Systemadministration und Medienbearbeitung, mit goose-config eingestellt'),
 ('studio-imager', '', 'Installation, Backup, Master und Images, auch als Programm für Windows und Linux'),
 ('mediastudio-config', '', 'Textmenü für alle Grundeinstellungen, kurz auch cs-config')], [4.2, 3, 9.8]))
a(('p', 'Der KI-Assistent <b>Goose</b> ist dabei. Die lokale KI (Ollama) wird beim ersten Start oder später mit einem Menüpunkt geladen (5.6). Wie ausgereift die einzelnen Teile sind, steht in Kapitel 15.'))
a(('h2', '1.5 Empfohlener Ablauf'))
a(('table', [('Schritt', 'Was', 'Wo'),
 ('1', '<b>Boot-Stick erstellen</b> und davon starten', 'Kapitel 3'),
 ('2', '<b>Installieren</b> auf Platte, SSD oder einen zweiten Stick. Danach den Boot-Stick abziehen und vom neuen Datenträger starten', '4.1'),
 ('3', '<b>Ersteinrichtung</b>: Zeitzone, Passwörter, dann <b>Programme laden</b>, Enter genügt: sechs ArtCraft-Apps für Büro und Medien, die Web-Apps und die lokale KI', '4.2'),
 ('4', '<b>Empfohlen: großes Sprachmodell</b> mit eigenem API-Schlüssel in goose-config eintragen und besondere Einrichtungsschritte der KI überlassen, zum Beispiel Pools, Freigaben, Netzwerk, RDMA, VMs oder Replikation', '5.6'),
 ('5', '<b>Backup</b> des fertigen Systems mit studio-imager auf einen Stick oder in eine Image-Datei', 'Kapitel 7')], [1.6, 12.4, 3]))
a(('p', 'Den Boot-Stick danach aufheben: Er startet im Notfall jeden PC.'))
a(('h2', '1.6 Weitere Handbücher'))
a(('p', 'Dieses Handbuch beschreibt Installation und Betrieb. Die Einzelheiten der beiden Hauptprogramme stehen in ihren eigenen Handbüchern auf www.napp-it.org, jeweils deutsch und englisch:'))
a(('ul', ['<b>napp-it cs</b> (<link href="https://www.napp-it.org/pdf/napp-it-cs_de.pdf" color="#2563eb"><u>deutsch</u></link>, <link href="https://www.napp-it.org/pdf/napp-it-cs_en.pdf" color="#2563eb"><u>englisch</u></link>): Pools, Dateisysteme, Snapshots, Jobs und Replikation.', '<b>cs-team</b> (<link href="https://www.napp-it.org/pdf/cs-team_de.pdf" color="#2563eb"><u>deutsch</u></link>, <link href="https://www.napp-it.org/pdf/cs-team_en.pdf" color="#2563eb"><u>englisch</u></link>): Benutzer, SMB-Server, LDAP und Team Cloud. Kapitel 20.8 enthält die Messungen zu SMB Direct und die Einstellungen für Windows-, macOS- und Linux-Clients.']))

a(('h1', '2. Aufbau'))
a(('h2', '2.1 Die Teile und ihre Adressen'))
a(('table', [('Teil', 'Am Gerät', 'Von anderen Rechnern', 'Anmeldung'),
 ('napp-it cs', 'https://localhost/', 'https://IP-Adresse/', 'admin'),
 ('cs-team', 'https://localhost:9004/', 'https://IP-Adresse:9004/', 'admin, danach eigene Benutzer'),
 ('Statusanzeige', 'http://localhost:9010/', 'nein', 'keine'),
 ('SMB-Freigaben', '', '\\\\media-studio\\Freigabe', 'guest oder cs-team Benutzer'),
 ('Desktop', 'startet von selbst', '', 'admin; im Live-System user, Passwort live'),
 ('mediastudio-config', 'Symbol <b>Settings</b> auf dem Desktop', 'per SSH oder Remotedesktop, wenn eingeschaltet', 'root')], [3.6, 4.2, 4.7, 4.5]))
a(('h2', '2.2 Zwei Arten von Boot-Medien'))
a(('table', [('', 'Boot-Stick (Live)', 'ZFS-Bootmedium'),
 ('Wofür', 'Installieren, Ausprobieren, Notfall', 'täglicher Betrieb'),
 ('Wo', 'Stick ab 4 GB', 'Platte, SSD, Mirror aus zwei Platten oder Stick ab 16 GB'),
 ('Entsteht aus', 'der heruntergeladenen Datei media-studio.iso', 'dem laufenden System mit studio-imager'),
 ('Speichert', '<b>nichts</b>, Änderungen liegen nur im Arbeitsspeicher', '<b>alles</b>, komprimiert auf ZFS'),
 ('Startet mit', 'UEFI und BIOS', 'UEFI und BIOS, immer mit Bootmenü')], [3, 6.5, 7.5]))
a(('p', 'Der Boot-Stick bleibt damit immer in demselben, sauberen Zustand. Ein Stromausfall oder das Abziehen kann ihm nichts anhaben. <b>ZFS-Pools auf eigenen Platten sind in beiden Fällen normal beschreibbar</b>, ihre Daten bleiben erhalten.'))
a(('p', 'Das ZFS-Bootmedium enthält diese Dateisysteme:'))
a(('table', [('Dateisystem', 'Inhalt'), ('rpool/ROOT/media-studio-Datum', 'das System, je Boot Environment eines (6.2)'), ('rpool/home', 'Benutzerdateien'), ('rpool/cs-team-data', 'Daten von cs-team'), ('rpool/ollama', 'Modelle der lokalen KI')], [7, 10]))
a(('p', 'Auf einem USB-Stick heißt der Pool usbpool.'))
a(('h2', '2.3 Was beim Start passiert'))
a(('ol', ['OpenZFS wird eingerichtet. Auf dem installierten System ist das Modul schon da. Der Boot-Stick baut es beim ersten Start aus dem mitgelieferten Quelltext, <b>ohne Internet</b>, in etwa zwei bis fünf Minuten.',
 'Der Boot-Stick merkt sich das fertige Modul in einem kleinen eigenen Bereich (CSPACKAGES, 256 MB). Jeder weitere Start dauert dafür nur noch Sekunden. Sonst wird auf den Stick nie geschrieben.',
 'napp-it cs startet. Beim ersten Mal entstehen dabei eigene Zertifikate, Schlüssel und ein zufälliges Startpasswort.',
 'cs-team startet mit SMB-Server und Web-Oberfläche.',
 'Auf dem Desktop öffnet sich beim Boot-Stick die Auswahl <b>Installieren</b> oder <b>Live / Notfall</b>, auf dem installierten System beim ersten Mal die Ersteinrichtung.']))
a(('note', '<b>Warum wird OpenZFS erst gebaut?</b> Die Lizenzen von Linux (GPL) und OpenZFS (CDDL) unterscheiden sich. Ob ein fertiges Modul zusammen mit dem Kernel verteilt werden darf, ist umstritten. Wie bei Debian liegt deshalb nur der Quelltext bei.'))

a(('h2', '2.4 Empfohlene Struktur für den Datenpool'))
a(('p', 'Eine Vorschrift gibt es nicht: media-studio arbeitet mit jeder Aufteilung, auch mit einem vorhandenen Pool. Wer neu anfängt, legt am besten <b>ein Dateisystem media-studio</b> an und alles Weitere darunter. So bleibt der Pool übersichtlich, und andere Daten auf demselben Pool sind sauber getrennt. Im Beispiel heißt der Pool tank:'))
a(('table', [('Dateisystem', 'Inhalt', 'Snapshots und Sicherung'), ('tank/media-studio', 'nur das Dach, keine eigenen Dateien', ''), ('.../media', 'Videos, Fotos, Ton; darin normale Ordner', 'täglich, Replikation auf ein NAS'), ('.../projects', 'Projektdateien der Schnittprogramme', 'stündlich, Replikation'), ('.../cache', 'Proxys, Vorschau, Zwischendateien', 'keine, lässt sich neu berechnen'), ('.../vms', 'virtuelle Maschinen und Container', 'nach Bedarf'), ('.../cs-team, .../ollama', 'Daten von cs-team, Modelle der lokalen KI', 'cs-team stündlich'), ('.../backup', 'gesicherte Einstellungen (9.2)', ''), ('.../docker', 'Portainer, Immich und die Volumes aller Docker-Dienste', 'täglich, Replikation'), ('.../archive', 'fertige Projekte, gern auf einem zweiten Pool mit Festplatten', 'selten, Replikation')], [4.6, 7, 5.4]))
a(('code', 'zfs create tank/media-studio\nzfs create -o recordsize=1M -o acltype=posix -o xattr=sa tank/media-studio/media\nzfs create -o acltype=posix -o xattr=sa tank/media-studio/projects\nzfs create -o acltype=posix -o xattr=sa tank/media-studio/cache'))
a(('ul', ['<b>Wenige Dateisysteme, viele Ordner:</b> Innerhalb eines Dateisystems ist das Verschieben sofort fertig, zwischen zwei Dateisystemen wird kopiert. Ein neues Dateisystem lohnt sich nur, wenn Snapshots, Rechte oder Freigabe anders sein sollen.', '<b>Replikationen von anderen Servern</b> gehören nicht unter media-studio, sondern daneben, zum Beispiel nach tank/replica.', '<b>Automatisch angelegt</b> werden media-studio/vms (10.2), media-studio/docker (5.12), media-studio/ollama, media-studio/cs-team und media-studio/backup (9.2), immer erst dann, wenn man sie braucht. Dateisysteme aus früheren Versionen direkt auf dem Pool, zum Beispiel tank/vm oder tank/media-studio-backup, werden weiter benutzt.', '<b>Snapshots auf dem Systempool:</b> Die Ersteinrichtung legt in napp-it cs zwei Jobs an, die /home und die Daten von cs-team jede Stunde sichern und mindestens 7 Tage behalten. Ändern oder löschen: Jobs > Snap.']))
a(('h1', '3. Boot-Stick erstellen'))
a(('h2', '3.1 Voraussetzungen'))
a(('p', 'Empfehlungen für NAS, Schnitt aus der Ferne und mehrere Schnittplätze stehen in 1.3.'))
a(('table', [('Teil', 'Minimum', 'Empfehlung'),
 ('Rechner', '64-Bit-PC (Intel/AMD), 4 GB RAM', '16 GB RAM oder mehr, vor allem für Videoschnitt und ZFS'),
 ('Boot-Stick', '4 GB', 'jeder zuverlässige USB-3-Stick'),
 ('Ziel für das System', 'Platte oder Stick mit 16 GB', 'SSD oder NVMe; extern ein M.2-Gehäuse mit SSD (siehe unten)'),
 ('Datenplatten', 'keine', 'SSD oder NVMe für Schnitt, Festplatten für das Archiv'),
 ('Netzwerk', '1 GbE', '10 oder 25 GbE; für SMB Direct eine RDMA-Karte (5.3)'),
 ('Grafik', 'jede', 'Intel oder AMD; für NVIDIA läuft zunächst der freie Treiber')], [3.6, 5.4, 8]))
a(('p', '<b>Externer Datenträger für das installierte System</b>, in dieser Reihenfolge:'))
a(('ol', ['<b>Externes M.2-Gehäuse (NVMe) mit M.2-SSD, erste Wahl:</b> beste Dauer-Schreibraten, echte SSD-Firmware und Kühlung. Ein kurzes USB-C-Kabel entlastet den Anschluss.',
 '<b>USB-SSD-Stick</b> (Stick-Form mit SSD-Technik): kompakt und ohne Kabel, aber bei längeren Updates oder Kopierjobs stärker durch Hitze begrenzt.',
 '<b>Klassischer USB-Stick,</b> nicht empfohlen für tägliches Arbeiten: nur als Live-System für den Notfall oder zum Einrichten.']))
a(('h2', '3.2 Download'))
a(('p', 'Alle Dateien liegen auf GitHub, kostenlos und ohne Anmeldung: <b><link href="https://github.com/guenther-alka/napp-it_media-studio/releases/latest" color="#2563eb"><u>github.com/guenther-alka/napp-it_media-studio/releases/latest</u></link></b>'))
a(('table', [('Datei', 'Wofür'),
 ('media-studio.iso', 'das Live-System für Boot-Stick, virtuelle Maschine oder DVD (1,7 GB)'),
 ('studio-imager-windows-amd64.exe', 'schreibt und prüft Boot-Sticks unter Windows, auch mehrere zugleich'),
 ('studio-imager-linux-amd64', 'dasselbe für jedes 64-Bit-Linux')], [7, 10]))
a(('h2', '3.3 Boot-Stick schreiben'))
a(('p', '<b>Alle Daten auf dem Stick gehen dabei verloren.</b>'))
a(('ul', ['<b>studio-imager</b> (Windows, Linux): starten, <b>Image auf Stick schreiben</b> wählen. Das Programm kann das neueste Image selbst laden. Es zeigt nur USB-Datenträger, schreibt mehrere gleichzeitig und prüft danach jeden.',
 '<b>balenaEtcher</b> (Windows, macOS, Linux): Datei und Stick wählen, schreiben.',
 '<b>Rufus</b> (Windows): Stick und Datei wählen, Start, dann den <b>DD-Modus</b> wählen.',
 '<b>Linux, Kommandozeile</b>: mit dd. Den Namen des Sticks vorher mit lsblk prüfen, ein falscher Name überschreibt eine andere Platte.']))
a(('code', 'lsblk -d -o NAME,SIZE,TRAN,MODEL          # Stick suchen (TRAN = usb)\ndd if=media-studio.iso of=/dev/sdX bs=4M oflag=direct conv=fsync status=progress'))
a(('h2', '3.4 Vom Boot-Stick starten'))
a(('p', 'Im Startmenü des Rechners (meist F8, F11 oder F12) den Stick wählen. UEFI und das alte BIOS werden unterstützt. Im Bootmenü die <b>Sprache</b> wählen, ohne Eingabe startet nach 15 Sekunden die englische Fassung. Ist auf dem Rechner schon ein media-studio installiert, steht <b>Start the installed system</b> oben und startet von selbst. Der Eintrag <b>basic graphics</b> hilft, wenn der Bildschirm schwarz bleibt. Alle Menüs vor dem Desktop sind englisch.'))
a(('note', '<b>Anmeldung im Live-System: Benutzer user, Passwort live.</b> Desktop und Textkonsole öffnen sich ohne Anmeldung, der Bildschirm sperrt sich nicht. Gebraucht wird es nur nach dem Abmelden. Es steht auch im Anmeldefenster oben rechts und an der Textkonsole. <b>admin</b> ist im Live-System nur die Anmeldung der Webseiten von napp-it cs und cs-team. Sein Passwort ist zufällig und bei jedem Start neu, siehe <b>Login data</b> auf dem Desktop.'))
a(('img', 'boot', 'Das Bootmenü des Boot-Sticks'))
a(('note', '<b>Secure Boot</b> muss ausgeschaltet sein. Debian selbst startet zwar damit, das OpenZFS-Modul wird aber erst auf diesem Rechner gebaut und trägt deshalb keine Signatur, die Secure Boot kennt.'))

a(('h1', '4. Installation und erster Start'))
a(('h2', '4.1 Installieren'))
a(('p', 'Nach dem Start vom Boot-Stick erscheint die Auswahl. <b>Installieren</b> öffnet studio-imager, <b>Live / Notfall</b> den Desktop des Live-Systems. studio-imager liegt auch als Symbol auf dem Desktop.'))
a(('p', '<b>Hell oder dunkel:</b> Das Live-System hat einen hellen, türkisfarbenen Desktop mit dem Schriftzug <b>media-studio live</b>, das installierte System einen dunklen. Im Live-System gelten eigene Passwörter (3.4), das bei der Installation gewählte erst nach dem Start vom neuen Datenträger.'))
a(('img', 'welcome', 'Auswahl nach dem Start vom Boot-Stick'))
a(('ol', ['<b>Installation</b> ist schon gewählt.',
 '<b>Ziel wählen:</b> Platte, SSD oder zweiter Stick. Zwei Platten ergeben einen Mirror. Angezeigt werden nur freie Datenträger, nie der Boot-Stick selbst und nie Platten eines importierten Pools.',
 '<b>Benutzer und Passwort</b>: Der Benutzer heißt admin, sein Passwort gilt für alles (4.2). Darüber steht die <b>Tastatur</b>: erst die richtige wählen, dann das Passwort tippen. Zu einfache Passwörter wie 12345678 werden abgelehnt. Er ersetzt den Benutzer des Live-Systems. Ein anderer Name ist möglich, dann ist er nur für Debian zuständig und admin bekommt ein eigenes Passwort für napp-it cs und cs-team.',
 '<b>Alle Daten auf dem Ziel werden gelöscht.</b> Zur Sicherheit muss der Name der Platte eingetippt werden.',
 'Nach ein bis drei Minuten: <b>Jetzt neu starten</b> anklicken und den Boot-Stick abziehen, sobald der Bildschirm schwarz wird. Eine CD wird von selbst ausgeworfen. Bleibt der Stick stecken, startet sein Menü das installierte System.']))
a(('img', 'install', 'studio-imager: Installation auf eine Platte'))
a(('ul', ['<b>Alles doppelt speichern (copies=2):</b> Option für einzelne Platten und Sticks. ZFS speichert jeden Block zweimal und repariert damit einzelne defekte Sektoren. Das braucht etwa doppelt so viel Platz und ersetzt keinen Mirror. KI-Modelle werden nur einmal gespeichert.',
 '<b>Internet:</b> Der Bootmanager ZFSBootMenu (etwa 80 MB) ist nicht im Image, studio-imager lädt ihn. Ohne Internet legt man die Datei zfsbootmenu-release-x86_64-...EFI vorher auf den Bereich CSPACKAGES des Boot-Sticks oder auf einen anderen Stick mit diesem Namen.',
 '<b>Ohne Desktop:</b> studio-imager --text im Terminal oder mediastudio-config, Punkt 9.']))
a(('note', '<b>Gute Datenträger verwenden.</b> Das installierte System schreibt mehr als der Boot-Stick. Extern ist ein M.2-Gehäuse mit SSD die erste Wahl (3.1).'))
a(('h2', '4.2 Die Ersteinrichtung'))
a(('p', 'Beim ersten Start vom neuen Datenträger öffnet sich mediastudio-config und stellt einige Fragen. Die Passwörter lassen sich mit Enter überspringen und später nachholen. SSH, Remotedesktop und Sunshine sind aus, bis man sie mit dem Symbol <b>Remote Access</b> einschaltet (6.4).'))
a(('ol', ['<b>Zeitzone</b>: eine Stadt genügt, zum Beispiel Berlin. Mit dem deutschen Eintrag im Startmenü ist Europe/Berlin schon eingestellt, sonst UTC.', '<b>root-Passwort</b>: für SSH als root und die Notfallkonsole. Für den normalen Betrieb genügt admin.', '<b>admin-Passwort</b>: wird nur gefragt, wenn es noch nicht bei der Installation festgelegt wurde, zum Beispiel nach dem Start von einem Master.', '<b>Programme laden</b>: Enter lädt alles, also WordCraft, GridCraft, PDFCraft, FilmCraft, EffectCraft, PhotoCraft, neun Web-Apps, cs-imageindex und die lokale KI. Mit 2 kommt alles ohne KI (1,2 GB), mit 3 nichts. Bei einer NVIDIA-Karte wird auch ihr Treiber angeboten. Danach folgt die Frage nach dem lokalen Modell, Enter nimmt das passende (5.6). Ab dann läuft alles ohne weitere Fragen. Dafür ist Internet nötig. Nachholen lässt es sich mit dem Symbol <b>Add-ons & Updates</b> (5.12).']))
a(('img', 'setup', 'Die Fragen beim ersten Start'))
a(('p', '<b>Wer ist wer?</b>'))
a(('table', [('Konto', 'Wofür', 'Passwort'), ('<b>admin</b>', 'normaler Betrieb: Desktop, SSH, Remotedesktop, napp-it cs, cs-team, SMB, Portainer', 'ein Passwort für alles, ändern mit mediastudio-config, Punkt 8'), ('<b>root</b>', 'SSH als root, zum Beispiel für WinSCP, und Notfallkonsole', 'mediastudio-config, Punkt 1'), ('<b>alle anderen</b>', 'Benutzer in cs-team, auch über LDAP: Freigaben, Dateien, Web-Apps. Keine Anmeldung am Desktop', 'in cs-team')], [3, 8.6, 5.4]))
a(('p', '<b>admin ist in Debian ein normaler Benutzer</b>, nicht in der Gruppe root. Administrator ist er in napp-it cs, cs-team und Portainer. Einzelne Aufgaben als root erledigt er mit sudo und seinem eigenen Passwort, das nutzen auch mediastudio-config, Add-ons und VM Launcher.'))
a(('table', [('Zugang', 'Konto'), ('Browser: napp-it cs, cs-team, Portainer', 'admin, dort als Administrator'), ('Remotedesktop (6.5)', 'admin, als normaler Benutzer mit eigenem Desktop'), ('Sunshine (6.6)', 'zeigt den Desktop, der am Bildschirm angemeldet ist, also admin als normaler Benutzer; Geräte werden mit einer PIN zugelassen'), ('SSH im Terminal, zum Beispiel PuTTY', 'admin, bei Bedarf mit sudo -i; oder direkt root'), ('WinSCP mit Schreibrechten in Systemordnern', 'root. Dazu root-Passwort setzen und in Remote Access die Anmeldung von root erlauben')], [7, 10]))
a(('note', '<b>Das Passwort von admin nur mit mediastudio-config, Punkt 8, ändern.</b> Dann gilt es überall. Wer es in napp-it cs, in cs-team, in Portainer oder mit passwd ändert, ändert es nur dort. Punkt 8 gleicht danach wieder alles an, das alte Passwort ist dafür nicht nötig.'))
a(('p', 'Wird kein Passwort für admin gesetzt, gilt für napp-it cs und cs-team ein zufälliges Startpasswort. Es steht auf dem Desktop in <b>Login data</b>.'))
a(('h2', '4.3 Desktop und Startseite'))
a(('p', 'Alle wichtigen Teile liegen als Symbol auf dem Desktop, in jeder Sprache englisch beschriftet. <b>Read me</b> öffnet eine kurze Anleitung mit den Grundlagen, <b>Console</b> die Kommandozeile. Die Symbole stehen in festen Gruppen, selbst verschobene bleiben an ihrem Platz.'))
a(('p', 'Einige Namen sind auf dem Desktop kürzer: <b>Settings</b> ist mediastudio-config, <b>Remote</b> ist Remote Access, <b>Add-ons</b> ist Add-ons & Updates und <b>ArtCraft</b> der ArtCraft Launcher. Die Fenster und das Menü Anwendungen behalten die vollen Namen.'))
a(('img', 'desk', 'Der Desktop'))
a(('p', 'Sobald napp-it cs und cs-team laufen, öffnet Firefox die Startseite mit allen Adressen, den Web-Apps und den wichtigsten Hinweisen.'))
a(('img', 'start', 'Die Startseite im Browser'))
a(('h2', '4.4 Das Menü mediastudio-config'))
a(('p', 'mediastudio-config zeigt oben den Zustand des Systems und darunter alle Grundeinstellungen. Aufruf: Symbol <b>Settings</b> auf dem Desktop oder <b>mediastudio-config</b> im Terminal, auch per SSH und ohne Desktop.'))
a(('img', 'menu', 'mediastudio-config: Status und Menü'))
a(('table', [('Punkt', 'Funktion'),
 ('1, 2', 'root-Passwort; Fernzugriff: SSH, Remotedesktop, Sunshine (6.4), Firewall (6.7) und VPN (6.8).'),
 ('3', 'Netzwerk je Karte: DHCP oder feste IP, Gateway, DNS, MTU (9000 für Jumbo Frames).'),
 ('4', 'Rechnername, Sprache, Tastatur, Zeitzone.'),
 ('5', 'Vorhandenen ZFS-Pool importieren.'),
 ('6', 'SMB-Freigabe anlegen: offen für alle oder nur für Benutzer.'),
 ('7', 'RDMA prüfen: aktive Karten und Meldung von cs-team.'),
 ('8', 'Passwort von admin ändern, für alles zusammen; Daten von cs-team auf einen Pool verschieben.'),
 ('9', 'studio-imager öffnen: Installieren, Backup, Master, Images (Kapitel 7 und 8).'),
 ('10', 'Add-ons und Updates: Programme nachladen (5.12), alles aktualisieren (Kapitel 9).'),
 ('11', 'Lokale KI (Ollama): Modell wählen, laden, löschen.'),
 ('12', 'Boot Environments anzeigen, anlegen, wählen, löschen (6.2).'),
 ('13', 'Virtuelle Maschinen und LXC-Container aus einer Proxmox-Replikation starten (Kapitel 10).'),
 ('14', 'Einstellungen sichern und auf einem neuen System übernehmen (9.2).'),
 ('15', 'Autostart von napp-it cs und cs-team ein- und ausschalten. Ohne napp-it cs laufen auch seine Jobs nicht, ohne cs-team gibt es keine SMB-Freigaben.'),
 ('16', 'SMB-Freigaben anderer Server verbinden, mit RDMA-Karte über SMB Direct (5.10).'),
 ('17', 'Drucker einrichten, Testseite, Zusatztreiber (5.11).')], [2, 15]))

a(('h1', '5. Funktionen'))
a(('h2', '5.1 ZFS-Speicher mit napp-it cs'))
a(('p', 'napp-it cs verwaltet den gesamten Speicher im Browser. Für den Anfang genügen wenige Schritte:'))
a(('ol', ['Im Browser <b>https://localhost/</b> öffnen und als admin anmelden.', '<b>Pools > Create Pool</b>: Platten wählen und die Sicherheit festlegen, zum Beispiel Mirror (zwei Platten) oder Raid-Z2 (ab vier Platten).', 'In <b>Jobs > Snap</b> automatische Snapshots einrichten, zum Beispiel alle 15 Minuten.', 'In <b>Jobs > Replicate</b> die Sicherung auf einen zweiten Rechner einrichten.']))
a(('img', 'pools', 'napp-it cs: der Pool tank als Mirror aus zwei Platten'))
a(('h2', '5.2 SMB-Freigabe für Video'))
a(('p', 'mediastudio-config, Punkt 6, legt ein ZFS-Dateisystem an und gibt es frei. cs-team übernimmt neue Freigaben nach wenigen Sekunden von selbst. Zur Wahl stehen zwei Arten, Gast oder Benutzer. ZFS-Snapshots und der Zugriff von macOS sind bei beiden dabei:'))
a(('table', [('Art', 'Zugriff', 'Geeignet für'),
 ('Gast (Vorgabe)', 'alle im Netz mit guest / guest, ohne Signierung und Verschlüsselung', 'ein eigenes, geschütztes Schnittnetz; schnellster Weg'),
 ('Benutzer mit ACL', 'nur cs-team Benutzer mit Passwort und Rechten wie unter Windows', 'gemeinsame Netze und vertrauliche Daten'),
 ('ZFS-Snapshots', 'über den Ordner .zfs oder unter Windows über Vorgängerversionen', 'Versionierung: frühere Stände von Dateien und Ordnern'),
 ('macOS-Clients', 'SMB', 'optimiert auf beste Videoleistung')], [3.6, 7.4, 6]))
a(('img', 'share', 'Eine Freigabe in mediastudio-config anlegen'))
a(('p', 'Jede Freigabe lässt sich später in cs-team unter <b>Einstellungen > Freigaben</b> umstellen.'))
a(('img', 'csshare', 'cs-team: die Freigabe tank_video im Gastmodus'))
a(('note', '<b>Eine Gastfreigabe kann jeder im Netz lesen, ändern und löschen.</b> Solange keine Freigabe angelegt ist, ist auch nichts offen.'))
a(('h2', '5.3 SMB Direct (RDMA)'))
a(('p', 'Mit SMB Direct übernimmt die Netzwerkkarte den Transport. Das entlastet die CPU und bringt beim Lesen großer Dateien deutlich mehr Durchsatz. Die Treiber sind enthalten:'))
a(('table', [('Hersteller', 'Karten', 'Art'), ('Chelsio', 'T4, T5, T6', 'iWARP, läuft mit jedem Switch'), ('Mellanox / NVIDIA', 'ab ConnectX-3', 'RoCE, braucht ein praktisch verlustfreies Netz'), ('Intel', 'E810, E820, X722', 'RoCE oder iWARP')], [4, 5, 8]))
a(('ul', ['cs-team benutzt eine passende Karte von selbst. <b>mediastudio-config, Punkt 7</b> zeigt, ob RDMA aktiv ist.', 'Als Windows-Client ist Windows 11 Pro for Workstations, Enterprise oder ein Windows Server nötig. macOS kann kein SMB Direct.', 'Ein media-studio kann mit einem zweiten auch als Client über SMB Direct arbeiten (5.10).', 'Am Client müssen Signierung und Verschlüsselung ausgeschaltet sein, sonst nimmt cs-team normales SMB. Wie das geht, steht im cs-team Handbuch in Kapitel 20.8, ebenso alle Messwerte.']))
a(('h2', '5.4 Team Cloud und LDAP-Server'))
a(('p', 'cs-team stellt unter <b>https://IP-Adresse:9004/</b> Kalender, Dateien, Text, Tabellen, Aufgaben und Chat bereit. Benutzer und Gruppen gelten zugleich für die SMB-Freigaben. Auf Wunsch arbeitet cs-team als LDAP-Server, an dem sich auch andere Rechner anmelden.'))
a(('img', 'csteam', 'cs-team nach der Anmeldung, links die ArtCraft Web-Apps'))
a(('p', '<b>Darstellung:</b> napp-it cs und cs-team sind hell, auf Wunsch dunkel oder automatisch wie das Betriebssystem. Umschalten in napp-it cs unter About > Settings und in cs-team unter Einstellungen > Grundeinstellungen > Darstellung, dort für alle Benutzer.'))
a(('p', 'cs-team braucht keinen Pool, seine Daten liegen zunächst auf der Systemplatte in /opt/cs-team-data. <b>Größere Datenmengen gehören auf einen Datenpool:</b> mediastudio-config, Punkt 8, verschiebt sie nach pool/cs-team. Fehlt der Pool später beim Start, bleibt cs-team aus, statt mit leeren Daten neu zu beginnen.'))
a(('h2', '5.5 ArtCraft-Apps'))
a(('p', 'Das Symbol <b>ArtCraft</b> auf dem Desktop öffnet den ArtCraft Launcher. Die Ersteinrichtung lädt sechs Programme: <b>WordCraft</b> (Texte), <b>GridCraft</b> (Tabellen), <b>PDFCraft</b>, <b>FilmCraft</b> (Videoschnitt), <b>EffectCraft</b> (Effekte und Animation) und <b>PhotoCraft</b> (Fotos), dazu die Web-Apps.'))
a(('img', 'artcraft', 'ArtCraft Launcher: verfügbare Apps', 0.62))
a(('ul', ['<b>Installiert</b> zeigt, was da ist, <b>Verfügbar</b>, was sich laden lässt. Daneben wählt man Apps, Web-Apps oder Schriften.', '<b>Apps</b> sind Programme für Linux, zurzeit 18. Nach dem Laden öffnet sich das Programm. Entfernen: Knopf mit den drei Punkten.', '<b>Web-Apps</b> laufen im Browser. Es sind dieselben wie in cs-team, geladen werden sie nur einmal.', '<b>Schriften</b>: über 4000 freie Familien mit Suche. Sie gelten für den angemeldeten Benutzer und brauchen kein Passwort. <b>Carlito</b> und <b>Caladea</b> haben dieselben Breiten wie Calibri und Cambria, Texte aus Word behalten damit ihren Umbruch. Offene Programme zeigen neue Schriften erst nach ihrem Neustart.']))
a(('table', [('', 'Linux-Apps', 'Web-Apps'),
 ('Laden', 'Ersteinrichtung oder ArtCraft Launcher', 'Ersteinrichtung oder ArtCraft Launcher'),
 ('Benutzen', 'am Gerät, mit voller Leistung der Grafikkarte', 'im Browser, auch von anderen Rechnern, und in cs-team'),
 ('Wofür', 'Videoschnitt, Effekte und Fotos, große Projekte', 'gemeinsame Dokumente, schnelle Änderungen')], [2.6, 7.2, 7.2]))
a(('p', 'Als Web-Apps lädt die Ersteinrichtung WordCraft, GridCraft, DeckCraft, PDFCraft, DesignCraft, PhotoCraft, FilmCraft, EffectCraft und SoundCraft geladen. Das Symbol <b>Add-ons & Updates</b> aktualisiert alle Apps zusammen mit dem System. Für die Web-Apps geht das auch in napp-it cs unter About > Webcraft Downloads.'))
a(('img', 'filmcraft', 'FilmCraft mit dem Beispielprojekt, hier in einer VM ohne Grafikkarte'))
a(('note', 'FilmCraft ist noch in einem frühen Entwicklungsstand. Vor dem Einsatz in wichtigen Projekten gründlich testen und die Projekte mit ZFS-Snapshots absichern.'))
a(('img', 'wordcraft', 'WordCraft als Web-App in cs-team'))
a(('h2', '5.6 KI-Assistent Goose'))
a(('p', '<b>Goose</b> ist ein Assistent, der nicht nur antwortet, sondern nach Rückfrage auch etwas tut: Befehle ausführen, Dateien schreiben, Programme bedienen. Er ist freie Software unter dem Dach der Linux Foundation und braucht kein Konto. Goose kennt dieses System: mediastudio-config, cs-vm, napp-it cs, cs-team und die Regeln für Pools und Platten. Ein Doppelklick auf <b>Goose</b> startet ihn, <b>goose-config</b> stellt ihn ein.'))
a(('img', 'goose', 'Goose fragt vor jeder Aktion'))
a(('table', [('goose-config', 'Wofür'), ('1', 'Lokales Modell (Ollama) wählen, laden oder löschen, auch jedes andere Modell mit seinem Namen'), ('2', '<b>Große LLM mit API-Schlüssel (empfohlen):</b> Anthropic, DeepSeek, Mistral, OpenAI, Google, OpenRouter oder ein eigener Server. goose-config prüft den Schlüssel, zeigt die Modelle und testet die Verbindung.'), ('3', 'Leitplanken: nachfragen, nur reden, Administratorrechte'), ('4', 'ArtCraft-Apps anbinden'), ('5', 'Eigene MCP-Server'), ('6, 7', 'Verbindung testen, auf Anfang zurücksetzen')], [3, 14]))
a(('p', '<b>Leitplanken</b>'))
a(('ul', ['<b>Goose fragt vor jeder Aktion.</b> Jeden Befehl lesen und mit <b>Einmal erlauben</b> bestätigen, besonders bei Platten und Pools. <b>Immer erlauben</b> besser nicht benutzen: Danach fragt Goose bei solchen Aktionen nicht mehr.', '<b>Keine Administratorrechte:</b> Goose startet so, dass sudo gar nicht funktionieren kann, auch wenn das Modell es versucht. Braucht eine Einrichtung root, kann man den Befehl selbst in der Konsole ausführen oder die Rechte mit goose-config, Punkt 3, für diese Zeit einschalten.', 'Ergebnisse gehören in den Ordner <b>Goose</b> im persönlichen Ordner. Originale bleiben unverändert.', 'Mit einer LLM im Internet gehen Fragen, Dateiinhalte und Ausgaben an deren Anbieter. Passwörter gehören nie in den Chat.']))
a(('p', '<b>ArtCraft-Apps mit Goose bedienen</b>'))
a(('p', 'Die ArtCraft-Apps haben eine Schnittstelle für Assistenten (MCP). Mit goose-config, Punkt 4, bekommt Goose damit Werkzeuge für Video (FilmCraft), Titel und Animation (EffectCraft), Fotos (PhotoCraft), Tabellen im Format XLSX (GridCraft), Texte im Format DOCX (WordCraft), PDF mit Texterkennung (PdfCraft) und Präsentationen (DeckCraft). Fehlende Programme werden dabei geladen.'))
a(('note', 'Dafür muss eine große LLM benutzt werden, zum Beispiel DeepSeek 4, Claude 5 von Anthropic oder Mistral Large 4, entweder direkt beim Anbieter oder über OpenRouter (ein API-Schlüssel für viele Modelle). Lokal geht das am ehesten mit einer Grafikkarte ab 24 GB. Kleine Modelle sind schon mit der Beschreibung der Werkzeuge überfordert.'))
a(('ul', ['Nur die Apps einschalten, die gerade gebraucht werden. Jede kostet bei jeder Frage zusätzlich.', 'PhotoCraft, WordCraft und DeckCraft schreiben nur in den Ordner Goose. Die anderen Apps kennen noch keine Ordnergrenze und dürfen überall schreiben, wo der Benutzer es darf.']))
a(('p', '<b>AI Helpdesk mit einer großen LLM</b>'))
a(('p', 'In napp-it cs unter System > Services > AI Helpdesk bei Provider1 einen Anbieter wählen (zum Beispiel OpenRouter, Anthropic oder DeepSeek), mit <b>change key</b> den API-Schlüssel eintragen, ein Modell wählen und ganz unten mit <b>Save</b> speichern. Danach mit Ask AI eine Frage stellen: Erst die Antwort zeigt, dass Schlüssel und Guthaben stimmen. Ollama wird dafür nicht gebraucht.'))
a(('p', '<b>Lokale KI</b>'))
a(('p', '<b>Ollama</b> führt Sprachmodelle auf dem eigenen Rechner aus. Es ist nicht im Image, sondern wird beim ersten Start oder mit <b>Add-ons & Updates</b> geladen. Goose, der AI Helpdesk in napp-it cs und der KI-Assistent in cs-team werden dabei automatisch auf das Modell gestellt. Ein selbst eingetragener Anbieter bleibt unverändert.'))
a(('note', 'Lokale Modelle antworten oft falsch, auch wenn es überzeugend klingt, je kleiner, desto öfter. Vorgeschlagene Befehle nie ungeprüft ausführen.'))
a(('p', 'Welches Modell passt, hängt vom Speicher der Grafikkarte ab. Die Ersteinrichtung erkennt eine NVIDIA-Karte, bietet den Treiber an und markiert danach das passende Modell, Enter genügt. Später geht das mit goose-config, Punkt 1, oder mediastudio-config, Punkt 11:'))
a(('table', [('Einsatz', 'Grafikkarte', 'Modell', 'Download'), ('Nur zum Testen', 'keine nötig', 'Qwen 3.5 4B (unter 8 GB RAM: 2B)', '3,4 GB'), ('Einfache Aufgaben', '8 GB', 'Qwen 3.5 9B', '6,6 GB'), ('Technik und Büroaufgaben', '16 GB', 'Ministral 3 14B', '9,1 GB'), ('Auch Medien-Apps per KI steuern', 'eher 24 GB', 'Qwen 3.8 27B', '18 GB'), ('<b>Wichtige Projekte</b>', '', '<b>große Cloud-LLM</b> (goose-config, Punkt 2)', '')], [5.6, 2.6, 6.4, 2.4]))
a(('p', 'Alle vier Modelle verstehen auch Bilder und können Werkzeuge bedienen. Die Zuordnung zu den Grafikkarten ist aus der Größe der Modelle berechnet und noch nicht mit echten Karten getestet. <b>Anderes Modell:</b> in goose-config, Punkt 1, den Namen wie auf ollama.com/library eingeben, zum Beispiel <b>gpt-oss:20b</b> (nur Text). Ist ein Pool vorhanden, können die Modelle dort liegen.'))
a(('p', '<b>Neue Modelle:</b> Jede Version von media-studio bringt eine geprüfte Liste mit. Ein anderes Modell wählen oder löschen: Add-ons & Updates, bei Ollama auf <b>Modelle</b>. Neuere Stände von Ollama und der geladenen Modelle stehen dort unter Updates.'))
a(('p', '<b>Ohne Grafikkarte dauert es:</b> Mit Qwen 3.5 4B brauchte Goose auf einem Core i7-6700 für die erste Antwort gut 3 Minuten, weil zuerst seine Anweisungen gelesen werden. Der AI Helpdesk in napp-it cs beginnt nach knapp einer Minute zu antworten, die ganze Antwort dauerte 1 Minute 40 Sekunden.'))
a(('p', '<b>Bilder:</b> Qwen 3.5 4B nimmt auch Bilder an, liest sie aber unzuverlässig: Im Test hat es einen kurzen Text in einem einfachen Bild falsch wiedergegeben. Für Screenshots mit Meldungen oder Plattenlisten ein großes Modell verwenden.'))
a(('p', '<b>Eigene MCP-Server:</b> Für die Verwaltung des Systems und die ArtCraft-Apps ist nichts weiter nötig. Fremde Server starten oft mit npx (Node.js) oder uvx (Python). Beides lädt Goose bei Bedarf selbst in den Benutzerordner, Node.js belegt dort etwa 670 MB. Eintragen mit goose-config, Punkt 5, zum Beispiel <b>uvx mcp-server-fetch</b>. Nur Server verwenden, denen man vertraut.'))

a(('h2', '5.7 Grafikkarten von NVIDIA'))
a(('p', 'Intel- und AMD-Grafik läuft sofort. Für NVIDIA-Karten ist zunächst der freie Treiber aktiv, er nutzt nicht ihre volle Leistung. Findet die Ersteinrichtung eine NVIDIA-Karte, bietet sie den Treiber von NVIDIA aus Debian an (150 MB, Version 550). Später steht er in Add-ons & Updates. Er gilt nach dem nächsten Neustart.'))
a(('ul', ['Kennt der Debian-Treiber die Karte nicht, zum Beispiel weil sie zu neu ist, bleibt der freie Treiber aktiv.', 'Secure Boot muss ausgeschaltet sein.', 'Bleibt der Bildschirm nach dem Neustart schwarz: im Bootmenü das Boot Environment von vor der Installation des Treibers wählen (6.2).', 'Damit auch Ollama die Karte nutzt, müssen beim Laden der KI mindestens 15 GB frei sein. Sonst rechnet es auf der CPU.']))
a(('note', 'Der NVIDIA-Treiber ist auf einer echten NVIDIA-Karte noch nicht getestet. Geprüft sind Installation und Neustart in einer VM ohne NVIDIA-Karte.'))
a(('h2', '5.8 Statusanzeige'))
a(('p', 'Das Symbol <b>Status</b> auf dem Desktop öffnet ein Fenster, das man offen lassen kann. Es zeigt CPU, RAM, Netzwerk und Platten als Tacho, dazu Dienste, Pools und Platten mit Ampeln. Die große Ampel oben links fasst alles zusammen: grün, gelb (bitte ansehen) oder rot (handeln nötig).'))
a(('img', 'status', 'Statusanzeige nach dem Ausfall einer Platte'))
a(('ul', ['<b>Meldungen</b> nennt Fehler von System, Pools und Platten im Klartext, mit Modell und Seriennummer der Platte. Behobene Fehler bleiben bis zum Neustart grau stehen.', '<b>Gelb</b> wird es unter anderem bei einem Pool ab 80 % Belegung, einer zu warmen Platte, ersten SMART-Warnungen, Lesefehlern oder einem Dienst, der nicht läuft.', '<b>Rot</b> bei einer ausgefallenen Platte, beschädigten Dateien, SMART-Ausfallwarnung, vollem Speicher oder einem Pool ab 92 % Belegung.', 'SMART wird alle 10 Minuten gelesen. Schlafende Platten werden dafür nicht geweckt.', '<b>Bildschirm anlassen</b> verhindert, dass der Monitor abschaltet, solange das Fenster sichtbar ist.', 'Die Anzeige ändert nichts am System und ist nur am Gerät selbst erreichbar, nicht aus dem Netz.']))
a(('p', '<b>Alarme an die Administratoren</b>'))
a(('p', 'Status meldet Fehler auch von selbst, wenn niemand vor dem Bildschirm sitzt. Die Meldung geht über cs-team <b>per Mail und Chat an alle globalen Administratoren</b>. Einstellen: im Fenster Status auf <b>Alarme</b>, dort <b>Fehler melden</b> einschalten und mit <b>Testalarm senden</b> prüfen.'))
a(('img', 'alerts', 'Alarme: was gemeldet wird und ab wann', 0.56))
a(('ul', ['<b>Gemeldet werden</b> ausgefallene Platten und Pools, Platten mit SMART-Warnung oder zu hoher Temperatur, wenig Speicherplatz, fehlgeschlagene oder überfällige Snapshots und Replikationen, Dienste, die nicht laufen, und CPU, Speicher und Hardware. Jede Gruppe lässt sich abschalten.', '<b>Ohne Flut:</b> Ein Problem wird einmal gemeldet, sobald es zwei Minuten besteht, und einmal, wenn es behoben ist. Auf Wunsch kommen auch Warnungen (gelb) und montags ein Wochenbericht.', '<b>Andere Rechner überwachen:</b> Ein ausgefallener Rechner kann sich nicht selbst melden. Zwei media-studio tragen sich deshalb am besten gegenseitig ein.', '<b>Mail</b> braucht einen Mailserver in cs-team (Einstellungen > Mail) und eine Mailadresse beim Administrator. Ohne Mail bleibt der Chat der Administratoren in cs-team.', '<b>Läuft cs-team nicht,</b> nutzt Status die Mail-Einstellungen eines Report-Jobs von napp-it cs, wenn es einen gibt. Sonst wird die Meldung nachgeholt, sobald cs-team wieder läuft.']))
a(('h2', '5.9 Weitere Programme'))
a(('p', 'Enthalten sind auch Bluetooth, Farbprofile für Monitore (Einstellungen > Farbprofile), exiftool für Metadaten, 7zip sowie testdisk und ddrescue zur Datenrettung. Häufig gewünschte Programme gibt es als Add-on (5.12). Alles andere aus Debian lässt sich in der Konsole nachladen:'))
a(('code', 'sudo apt update\nsudo apt install cups system-config-printer     # Drucken\nsudo apt install nut                            # USV überwachen'))
a(('h2', '5.10 Arbeitsgruppe: Freigaben anderer Server verbinden'))
a(('p', 'Ein media-studio ist der Server, die anderen arbeiten auf seinen Freigaben, mit RDMA-Karten über SMB Direct. <b>mediastudio-config, Punkt 16</b> verbindet eine Freigabe als Ordner unter /media. Das geht auch mit cs-team auf anderen Systemen, Samba oder Windows.'))
a(('ol', ['<b>Netz:</b> den RDMA-Karten feste Adressen in einem eigenen Netz geben (Punkt 3), zum Beispiel 10.10.10.1 für den Server und 10.10.10.2 für den ersten Arbeitsplatz, MTU überall 9000.', '<b>Server:</b> Pool anlegen und mit Punkt 6 eine Freigabe erstellen.', '<b>Arbeitsplatz:</b> Punkt 16, dann 1. Als Server die Adresse seiner RDMA-Karte eingeben, danach die Freigabe wählen.', '<b>SMB-Direct-Client:</b> beim ersten Mal mit Enter einrichten. Das lädt 150 MB und dauert etwa 2 Minuten.']))
a(('p', 'Die Verbindung kommt nach jedem Neustart von selbst wieder, auch wenn der Server erst später startet. Der Ordner steht im Dateimanager links. Punkt 16 zeigt, ob SMB Direct oder normales SMB benutzt wird. Gemessen zwischen zwei media-studio-Systemen mit Chelsio T6225 (25G), Lesen mit 8 Anfragen zu 1 MB: 2,98 GB/s mit SMB Direct und 1,58 GB/s mit normalem SMB.'))
a(('note', '<b>Nach einem Kernel-Update muss der SMB-Direct-Client neu gebaut werden</b>, weil Debian ihn nicht mitliefert. Das Update in Add-ons & Updates erledigt das. Wurde Debian anders aktualisiert, genügt Punkt 16, dann 3. Bis dahin läuft die Verbindung mit normalem SMB weiter.'))
a(('h2', '5.11 Drucken'))
a(('p', 'Netzwerkdrucker mit AirPrint oder IPP, also fast alle Geräte der letzten zehn Jahre, und die meisten USB-Drucker brauchen keinen Treiber. Sie erscheinen von selbst im Druckdialog der Programme. Fest einrichten und als Standard wählen lassen sie sich so:'))
a(('ul', ['Auf dem Desktop: <b>Anwendungen > Einstellungen > Druckeinstellungen</b>.', 'Im Textmenü, auch über SSH: <b>mediastudio-config, Punkt 17</b>. Es sucht Drucker, nimmt auch eine IP-Adresse und druckt eine Testseite.', 'Ältere Drucker brauchen einen Treiber: Punkt 17, dann 3. Zur Wahl stehen HP sowie Epson, Canon, Brother, Samsung und andere.']))
a(('p', 'Der eigene Drucker wird nicht im Netz freigegeben.'))
a(('h2', '5.12 Add-ons & Updates: Programme und Server nachladen'))
a(('p', 'Das Symbol <b>Add-ons & Updates</b> auf dem Desktop installiert Programme mit einem Klick und entfernt sie wieder. Die Liste ist nach Zweck geordnet. Wo mehr einzurichten ist, steht es dabei. Der Treiber von NVIDIA erscheint nur, wenn eine Karte da ist. Der Reiter <b>Updates</b> aktualisiert alles zusammen (9.1). Ohne Desktop geht dasselbe mit <b>mediastudio-config, Punkt 10</b>, oder cs-addon --text.'))
a(('img', 'addons', 'Add-ons & Updates: Add-ons nach Zweck geordnet'))
a(('table', [('Zweck', 'Add-on', 'Wofür', 'Aufwand'), ('<b>ArtCraft und KI</b>', 'FilmCraft, EffectCraft, PhotoCraft', 'Videoschnitt, Titel und Effekte, Bildbearbeitung', 'einfach'), ('', 'ArtCraft Web Apps', 'Text, Tabellen, PDF und Medien im Browser (5.5)', 'einfach'), ('', 'Ollama', 'lokale KI ohne Cloud (5.6)', 'mittel'), ('<b>Video und Ton</b>', 'Kdenlive', 'Videoschnitt wie Premiere oder Final Cut', 'einfach'), ('', 'OBS Studio', 'Bildschirm aufnehmen und streamen', 'mittel'), ('', 'HandBrake', 'Videos umwandeln und verkleinern', 'einfach'), ('', 'mpv', 'schlanker Player zur Bildkontrolle', 'einfach'), ('', 'Audacity', 'Tonaufnahme und Tonschnitt', 'einfach'), ('<b>Foto</b>', 'darktable', 'RAW-Entwicklung wie Lightroom', 'einfach'), ('', 'digiKam', 'Fotoverwaltung am Arbeitsplatz, mit Gesichtern', 'einfach'), ('', 'DisplayCAL', 'Monitor kalibrieren, braucht ein Messgerät', 'mittel'), ('<b>Büro</b>', 'Thunderbird', 'E-Mail und Kalender wie Outlook, auch mit dem Kalender von cs-team', 'einfach'), ('', 'Simple Scan', 'Dokumente scannen, auch als PDF', 'einfach'), ('', 'KeePassXC', 'Passwörter verschlüsselt in einer Datei', 'einfach'), ('', 'MailCraft', 'E-Mail aus der ArtCraft-Familie, <b>nur zum Testen</b>', 'einfach'), ('<b>Server</b>', 'Jellyfin', 'Filme und fertige Videos auf TV, Handy und Browser', 'mittel'), ('', 'Immich', 'Fotogalerie mit Handy-Backup, ähnlich Google Fotos', 'aufwendig'), ('', 'Portainer', 'eigene Docker-Dienste im Browser verwalten', 'aufwendig'), ('<b>Fernzugriff</b>', 'Sunshine + Moonlight', 'flüssig auf einem anderen Rechner arbeiten, auch schneiden (6.6)', 'mittel'), ('', 'Remmina', 'andere Rechner per Remotedesktop, VNC oder SSH bedienen', 'einfach')], [2.9, 4.3, 7.4, 2.4]))
a(('ul', ['<b>Es geht immer zurück:</b> Vor jeder Änderung entsteht ein Boot Environment (6.2), die letzten drei bleiben erhalten.', '<b>Thunderbird mit cs-team:</b> Kalender hinzufügen, Im Netzwerk, als Adresse https://IP-Adresse:9004/dav/ und den Benutzer von cs-team eintragen.', '<b>MailCraft</b> ist noch in einem frühen Stand. Wichtige Postfächer besser mit Thunderbird lesen.', '<b>KeePassXC:</b> Die Datei mit den Passwörtern liegt am besten in einem Ordner, der gesichert wird. Ohne das Hauptpasswort kann sie niemand öffnen, auch man selbst nicht.', '<b>Jellyfin und Immich sind im ganzen Netz erreichbar.</b> Nach der Installation gleich öffnen und das Benutzerkonto anlegen, bis dahin kann das jeder im Netz tun.', '<b>Jellyfin</b> (Port 8096) liest die Medienordner nur und kann dort nichts ändern oder löschen. Als Bibliothek den Ordner der Freigabe wählen, zum Beispiel /tank/video. Ohne Grafikkarte ist das Umrechnen von 4K langsam.', '<b>Handy-Fotos ohne Server sichern:</b> Eine App wie PhotoSync kann direkt in eine SMB-Freigabe von cs-team kopieren, digiKam verwaltet die Bilder dann.']))
a(('p', '<b>Immich</b> (Port 2283) besteht aus mehreren Diensten in Docker. Fotos, Datenbank und Einstellungen liegen zusammen in einem eigenen ZFS-Dateisystem auf dem Datenpool, tank/media-studio/docker/immich. Die Programme liegen auf dem Systempool und werden bei Bedarf neu geladen.'))
a(('ul', ['<b>Sichern:</b> in napp-it cs Snapshots und Replikation für dieses Dateisystem mit allen Unterdateisystemen einrichten. Fotos und Datenbank gehören zusammen und werden immer gemeinsam zurückgesetzt. studio-imager sichert nur das System, nicht diese Fotos.', '<b>Neues System:</b> den Pool importieren und das Add-on installieren. Es findet die vorhandenen Fotos, Alben und Benutzer wieder.', '<b>Entfernen</b> löscht nur die Programme, die Fotos bleiben auf dem Pool.', '<b>Mit KI</b> gibt es auch Gesichter und die Suche nach Bildinhalt. Das braucht 4 GB mehr Platz und besser 8 GB RAM. Vorgabe ist ohne KI.', '<b>Updates</b> stehen im Reiter Updates. Vorher entsteht ein Snapshot. Gelingt das Update nicht, läuft danach wieder die alte Version.']))
a(('p', '<b>Portainer</b> (https://IP-Adresse:9443) ist ein Fenster für Docker im Browser. Damit laufen eigene Dienste neben media-studio, ohne eine VM: Vorlage wählen oder eine Compose-Datei einfügen, starten, fertig. Portainer Community Edition ist kostenlos.'))
a(('ul', ['<b>Anmelden</b> als admin mit dem gewohnten Passwort. Eine Änderung mit mediastudio-config oder in cs-team gilt nach wenigen Sekunden auch hier.', '<b>Vorlagen:</b> Unter Templates > Custom liegen eine Webseite (nginx), Uptime Kuma, Paperless-ngx und Audiobookshelf bereit. Eigene lassen sich ergänzen.', '<b>Daten:</b> Einstellungen und alle Volumes liegen auf dem Datenpool unter media-studio/docker, die Programme auf dem Systempool. Docker startet erst, wenn dieser Pool da ist. Wer Ordner statt Volumes benutzt, legt sie ebenfalls dorthin.', '<b>Sichern:</b> Snapshots und Replikation für media-studio/docker mit allen Unterdateisystemen. Nach einer Neuinstallation den Pool importieren und das Add-on installieren, dann sind Einstellungen und Volumes wieder da. Eigene Dienste danach in Portainer unter Stacks einmal neu starten.', '<b>Entfernen</b> löscht nur Portainer. Eigene Dienste laufen weiter.', '<b>Immich</b> gehört zu den Add-ons und wird in Portainer nicht angezeigt, damit es nicht versehentlich gelöscht wird.']))
a(('note', '<b>Wer sich an Portainer anmelden kann, kann über Docker alles auf diesem Rechner tun, wie root.</b> Deshalb nur im eigenen Netz benutzen und das Passwort von admin nicht weitergeben.'))
a(('h2', '5.13 Laptop: Bildschirmsperre und Stromsparen'))
a(('p', 'Hat der Rechner einen Akku, richtet media-studio das bei der ersten Anmeldung am Desktop ein. Ein Arbeitsplatz oder Server ohne Akku bleibt wie bisher immer an und ungesperrt.'))
a(('ul', ['<b>Sperre:</b> nach 10 Minuten ohne Eingabe, beim Zuklappen und nach dem Ruhezustand. Entsperrt wird mit dem eigenen Passwort. Sofort sperren: Strg+Alt+L.', '<b>Stromsparen:</b> Im Akkubetrieb läuft der Prozessor sparsam, am Netzteil ausgewogen. Das Symbol mit dem Akku oben rechts zeigt den Stand und schaltet um.', '<b>USB-Geräte werden nie abgeschaltet,</b> denn das System kann selbst auf einem Stick liegen.', '<b>Ändern:</b> Anwendungen > Einstellungen > Bildschirmschoner und Energieverwaltung. Die eigene Wahl bleibt bei Updates erhalten.', 'Auf einem Server den Deckel nicht schließen oder dort einstellen, dass nichts passiert.']))
a(('note', 'Sperre und Einstellungen sind in einer VM geprüft, auf einem echten Laptop noch nicht.'))
a(('h1', '6. Betrieb'))
a(('h2', '6.1 Boot-Stick im Notfall'))
a(('p', 'Fällt ein Rechner aus, startet der Boot-Stick einen beliebigen anderen PC, im Dialog <b>Live / Notfall</b> wählen:'))
a(('ul', ['<b>Pools übernehmen:</b> die Platten umstecken und mit mediastudio-config, Punkt 5, importieren. Danach lassen sich die Daten freigeben (Punkt 6) oder in napp-it cs replizieren.',
 '<b>Daten retten:</b> testdisk, ddrescue und Midnight Commander sind dabei.',
 '<b>System neu aufsetzen:</b> studio-imager schreibt ein vorhandenes Backup-Image auf eine neue Platte oder installiert neu.']))
a(('p', '<b>Passwörter und Dienste:</b> Der Boot-Stick speichert keine Passwörter. napp-it cs und cs-team starten bei jedem Start von selbst, admin bekommt dabei jedes Mal ein neues zufälliges Passwort. Es steht auf dem Desktop in <b>Login data</b>. Der Fernzugriff ist aus und lässt sich mit <b>Remote Access</b> einschalten (6.4). Der Live-Benutzer heißt user, sein Passwort live. Beim Ausschalten geht alles verloren, was nicht auf einem Pool liegt.'))
a(('p', '<b>Boot-Stick als Server im Notfall:</b> So hat er in zwei Schritten die gewohnte Umgebung, gültig bis zum Ausschalten:'))
a(('ol', ['mediastudio-config, Punkt 5: den Datenpool importieren.', 'mediastudio-config, Punkt 14: die gesicherten Einstellungen vom Pool übernehmen, also Passwörter, Benutzer, Freigaben, Netzwerk und SSH. Dafür müssen sie vorher einmal mit Punkt 14 gesichert worden sein (9.2).']))
a(('note', '<b>Tipp:</b> Den Boot-Stick nach dem Schreiben einmal starten und warten, bis OpenZFS bereit ist. Er merkt sich das fertige Modul und ist im Notfall sofort einsatzbereit. Für dauerhaften Betrieb vom Stick das System auf einen zweiten Stick installieren.'))
a(('h2', '6.2 Boot Environments'))
a(('p', 'Ein Boot Environment ist eine vollständige, startbare Kopie des Systems, die kaum Platz braucht. Geht ein Update schief, startet man einfach den Stand davor. mediastudio-config, <b>Punkt 12</b>, zeigt alle Boot Environments und kann sie anlegen, für den Start auswählen und löschen. <b>Vor Updates und vor jedem Add-on entsteht automatisch eines</b>, ebenso vor dem NVIDIA-Treiber.'))
a(('img', 'be', 'Boot Environments in mediastudio-config'))
a(('p', 'Startet das System gar nicht mehr, hilft das Bootmenü (ZFSBootMenu): beim Start eine Taste drücken und das gewünschte Boot Environment wählen.'))
a(('img', 'zbm', 'ZFSBootMenu beim Start'))
a(('p', 'Benutzerdateien (/home), die Daten von cs-team und die KI-Modelle liegen in eigenen Dateisystemen. Ein Zurückrollen des Systems verändert sie nicht.'))
a(('note', '<b>Kein zpool upgrade für rpool und usbpool ausführen.</b> Der Bootmanager muss alle Funktionen des Pools kennen. Datenpools sind davon nicht betroffen.'))
a(('h2', '6.3 System auf einem USB-Stick'))
a(('p', 'Damit ein Stick lange hält, wird er automatisch geschont, ohne Einstellung:'))
a(('ul', ['<b>Lesen:</b> ZFS hält einmal Gelesenes im Arbeitsspeicher. Nach dem Start wird kaum noch vom Stick gelesen, je mehr RAM, desto weniger.', '<b>Schreiben:</b> Protokolle und temporäre Dateien bleiben im Arbeitsspeicher, alles andere wird 30 Sekunden gesammelt und komprimiert geschrieben. Ausgelagert wird in komprimierten Arbeitsspeicher (zram). Systemprotokolle sind deshalb nach einem Neustart weg.', '<b>Vollständig aus dem Arbeitsspeicher</b> läuft das installierte System nicht, sonst gingen bei einem Stromausfall alle Änderungen verloren. Wer das möchte, nimmt den Boot-Stick.']))
a(('p', 'Der Stick startet an jedem PC (7.4).'))

a(('h2', '6.4 Remote Access: diesen Rechner von einem anderen aus nutzen'))
a(('p', 'Das Symbol <b>Remote Access</b> auf dem Desktop schaltet den Fernzugriff ein und aus und zeigt Adresse und Benutzer. Ohne Desktop geht dasselbe mit <b>mediastudio-config, Punkt 2</b>. Ganz unten stehen VPN (6.8) und Firewall (6.7). SSH, Remotedesktop, Sunshine und VPN sind aus, bis man sie einschaltet.'))
a(('img', 'remote', 'Remote Access: Status und Schalter für cs-team, SSH, Remotedesktop, Sunshine, VPN und Firewall', 0.64))
a(('p', '<b>cs-team und SMB:</b> Das Fenster zeigt, ob cs-team und sein SMB-Server laufen und wie viele SMB-Verbindungen offen sind. Der Schalter stoppt und startet beide zusammen, das gilt auch für den nächsten Systemstart. Sind noch Verbindungen offen, fragt das Fenster nach: Dort erst speichern und die Projekte schließen. Nur SMB für eine Weile sperren: mit der Firewall (6.7).'))
a(('table', [('Aufgabe', 'Weg', 'Auf dem Laptop'), ('Verwalten mit Desktop', '<b>Remotedesktop</b> (RDP, Port 3389)', 'Windows: Remotedesktopverbindung, schon dabei. macOS: Windows App. Linux: Remmina, auf einem media-studio als Add-on'), ('Verwalten im Terminal, Dateien kopieren', '<b>SSH</b> (Port 22)', 'PuTTY, WinSCP oder ssh im Terminal'), ('Dateien, Büro-Apps, Speicher und Freigaben', '<b>Browser</b>, immer an', 'https://IP-Adresse:9004 (cs-team mit den ArtCraft-Web-Apps), https://IP-Adresse (napp-it cs)'), ('Bild, Video und Ton bearbeiten', '<b>Sunshine</b>', 'Moonlight, siehe 6.6')], [4.6, 5, 7.4]))
a(('p', '<b>ArtCraft-Web-Apps im Browser:</b> cs-team liefert WordCraft, GridCraft, DeckCraft, PDFCraft und die anderen Web-Apps aus (5.5). Sie stehen in cs-team links in den Menüs oder direkt unter https://IP-Adresse:9004/webcraft/wordcraft/. Die Apps laufen im Browser des Laptops, belasten den Server also kaum, und auf dem Laptop ist nichts zu installieren.'))
a(('h2', '6.5 Remote Administration: Remotedesktop und SSH'))
a(('p', '<b>Vom Windows-Laptop anmelden</b>'))
a(('ol', ['In Windows <b>Remotedesktopverbindung</b> öffnen (Windows-Taste, mstsc eingeben).', 'Bei Computer die Adresse eintragen, die Remote Access zeigt, zum Beispiel 192.168.1.20.', 'Die Warnung zum Zertifikat bestätigen: Jedes System erzeugt sein eigenes.', 'Mit <b>admin</b> anmelden, oder mit dem Namen, der bei der Installation gewählt wurde. Ein weiterer Benutzer ist nicht nötig.']))
a(('p', 'Es öffnet sich ein eigener Desktop. Der Bildschirm am Rechner selbst bleibt davon unberührt, auch wenn dort jemand mit demselben Benutzer arbeitet. Wer das Fenster nur schließt, findet beim nächsten Mal alles noch offen. Mit <b>Abmelden</b> wird der Desktop beendet. Laufwerke des Laptops erscheinen im Ordner <b>Laptop</b>, wenn sie in Windows unter Lokale Ressourcen ausgewählt sind.'))
a(('p', '<b>root werden</b>'))
a(('p', 'Angemeldet wird man als normaler Benutzer. Er darf alles, wenn er sein eigenes Passwort noch einmal eingibt. Das gilt per Remotedesktop und per SSH:'))
a(('code', 'sudo befehl             # ein einzelner Befehl als root\nsudo -i                 # Konsole als root, zurück mit exit\nsudo mediastudio-config # Einstellungen des Systems'))
a(('ul', ['Programme auf dem Desktop, zum Beispiel studio-imager und Add-ons & Updates, fragen von selbst nach dem Passwort.', '<b>Direkt als root anmelden</b> geht nur, wenn root ein Passwort hat (mediastudio-config, Punkt 1) und in Remote Access <b>Auch root darf sich anmelden</b> gewählt ist. Meist ist das nicht nötig, nur WinSCP braucht es zum Schreiben in Systemordner.', '<b>Live-System:</b> Das Passwort live ist allgemein bekannt. Beim Einschalten bekommt der Benutzer user deshalb ein zufälliges Passwort. Remote Access zeigt es an, es gilt bis zum Ausschalten. sudo fragt im Live-System nicht nach einem Passwort.', '<b>Von unterwegs</b> nur über ein VPN (6.8). Die Ports nie direkt ins Internet öffnen.']))
a(('h2', '6.6 Remote Mediaedit: schneiden mit Sunshine und Moonlight'))
a(('p', 'Remotedesktop und VNC sind für Fenster und Text gemacht. Für Schnitt, Farbe und Ton gibt es <b>Sunshine</b>: Es überträgt den Bildschirm als Video mit Ton, ähnlich wie beim Spielen über das Netz. Die Projekte und Medien bleiben auf dem Pool, der Laptop zeigt nur das Bild und schickt Tastatur und Maus.'))
a(('ol', ['In <b>Remote Access</b> bei Sunshine auf <b>Installieren</b> klicken (77 MB, Moonlight ist dabei).', 'Auf dem Laptop, Tablet oder Handy die kostenlose App <b>Moonlight</b> installieren (moonlight-stream.org).', 'In Moonlight diesen Rechner wählen. Er erscheint im eigenen Netz von selbst, sonst mit + die Adresse eintragen.', 'Moonlight zeigt eine PIN. In Remote Access erscheint dazu ein Feld: PIN eintragen, <b>Zulassen</b>. Das ist je Gerät nur einmal nötig.', 'In Moonlight <b>Desktop</b> öffnen. Beenden mit Strg+Alt+Umschalt+Q.']))
a(('p', '<b>Sunshine sendet, Moonlight zeigt:</b> Sunshine läuft auf dem media-studio, nimmt Bildschirm und Ton auf und schickt sie als Video. Moonlight läuft auf dem Laptop, zeigt das Video und schickt Tastatur und Maus zurück. <b>Moonlight</b> gibt es für Windows, macOS, Linux, iPhone, iPad, Apple TV, Android und ChromeOS. <b>Sunshine</b> gibt es auch für Windows (ab 11), macOS (ab 14.2) und andere Linux-Systeme: Auch ein Windows-Schnittrechner oder Mac kann so sein Bild senden. Im media-studio stecken beide in einem Add-on: Jedes media-studio kann so den Desktop eines anderen bedienen, mit dem Symbol Moonlight im Menü der Programme. Sunshine bleibt nach der Installation aus, bis man es in Remote Access einschaltet.'))
a(('ul', ['<b>Einstellungen in Moonlight:</b> Auflösung des Laptops, 60 Bilder/s, 30 Mbit/s oder mehr im eigenen Netz. Am besten per Kabel, bei WLAN 5 oder 6 GHz.', '<b>Grafikkarte:</b> Sunshine nutzt den Videoencoder von NVIDIA, Intel oder AMD. Ohne ihn rechnet die CPU, das kostet ungefähr zwei Kerne.', '<b>Es ist derselbe Bildschirm:</b> Wer vor dem Rechner sitzt, sieht alles mit. Jemand muss dort angemeldet sein und ein Monitor muss angeschlossen sein. Ohne Monitor hilft ein HDMI-Dummy-Stecker.', '<b>Farben:</b> Das Bild ist komprimiert. Die letzte Farbkontrolle gehört an den Monitor am Rechner.', '<b>Sicherheit:</b> Nur zugelassene Geräte sehen das Bild. In Remote Access lassen sie sich wieder entfernen.']))
a(('p', '<b>Was wird belastet: Grafikkarte oder Netz? Sunshine und SMB Direct im Vergleich</b>'))
a(('p', 'Bei Sunshine ist die <b>Grafikkarte im media-studio</b> entscheidend, nicht das Netz. Eine 25G-Karte bringt hier keinen Vorteil. Beim Schnitt über eine SMB-Freigabe ist es umgekehrt: Dort rechnet der Client, und das Netz trägt das Rohmaterial (5.3).'))
a(('table', [('', 'Sunshine', 'SMB Direct mit 25G'), ('Wo läuft der Schnitt?', 'auf dem media-studio', 'auf dem Client'), ('Was geht durchs Netz?', 'nur das fertige Bild, meist 20 bis 150 Mbit/s', 'das Rohmaterial, bis über 2 GByte/s'), ('Netz', '1 GbE reicht, gutes WLAN geht', '10G oder 25G lohnt sich'), ('Grafikkarte im Server', '<b>stark</b>: Material dekodieren, Effekte und Vorschau rechnen, Bild kodieren', 'nur nötig, wenn dort auch geschnitten wird (empfohlen, 1.3)'), ('Client', 'dekodiert nur ein Video, eine eingebaute Grafik genügt', '<b>stark</b>: eigene gute Grafikkarte und CPU'), ('Gleichzeitig arbeiten', 'ein Cutter je media-studio', 'mehrere Cutter')], [4, 6.5, 6.5]))
a(('ul', ['<b>Das Kodieren für Sunshine</b> übernimmt bei NVIDIA, Intel und AMD ein eigener Baustein der Karte. Schnitt und Effekte bremst das kaum.', '<b>Ein Cutter am Laptop oder unterwegs:</b> Sunshine und eine gute Karte im media-studio. Auch 4K- und 8K-Material bleibt lokal am Pool.', '<b>Ein Team am Schnittplatz:</b> ein media-studio als Hauptarbeitsplatz und Videoablage, die anderen Schnittrechner mit 25G und DAC-Kabel daran (1.3). Beides geht auch nebeneinander.']))
a(('p', '<b>Gemessen</b> in einer VM mit 4 Kernen ohne Grafikkarte, 1920x1080 im lokalen Netz. Verzögerung ist die Zeit vom Tastendruck bis zum neuen Bild. In der CPU-Last ist der Videoplayer enthalten.'))
a(('table', [('', 'Remotedesktop', 'Sunshine', 'VNC'), ('Verzögerung', '41 ms', '47 ms', '43 ms'), ('Video mit 30 Bildern/s', '24 kommen an', 'alle 30', '20 kommen an'), ('CPU bei Video', '49 %', '77 %', '37 %'), ('CPU bei ruhigem Bild', '1 %', '52 %', '1 %'), ('RAM', '114 MB', '246 MB', '19 MB'), ('Netz bei Video', '67 Mbit/s', '18 Mbit/s', '89 Mbit/s'), ('Ton', 'nein', 'ja', 'nein')], [5, 4, 4, 4]))
a(('p', 'Ohne Grafikkarte ist Sunshine bei Video flüssig, belastet aber die CPU. Mit Videoencoder sinkt die Last deutlich, das ist noch nicht gemessen. VNC ist nicht enthalten: Es bringt keinen Vorteil und prüft nur die ersten 8 Zeichen des Passworts.'))
a(('h2', '6.7 Firewall: wer darf welchen Dienst benutzen'))
a(('p', 'Unten im Fenster <b>Remote Access</b> steht die Firewall. Sie ist aus, bis man sie einschaltet. Dann zeigt sie alle Dienste, die im Netz erreichbar sind, und für jeden gibt es vier Möglichkeiten. Ohne Desktop: mediastudio-config, Punkt 2, dann 4.'))
a(('img', 'firewall', 'Firewall in Remote Access: SMB nur für ein Netz, napp-it cs Cluster gesperrt'))
a(('table', [('Auswahl', 'Wer den Dienst benutzen kann'), ('<b>An, für alle</b>', 'jeder im Netz (Vorgabe)'), ('<b>Nur Adressen</b>', 'nur die eingetragenen Adressen oder Netze, zum Beispiel 192.168.2.0/24, 10.10.10.5. Eigene Netze und das VPN stehen zum Anklicken darunter.'), ('<b>Nur lokal</b>', 'dieser Rechner und seine internen VMs und Container'), ('<b>Gesperrt</b>', 'nur dieser Rechner')], [4, 13]))
a(('ul', ['Ein eingeschränkter Dienst läuft weiter und ist an diesem Rechner immer erreichbar. Wer gerade verbunden ist und nicht mehr darf, wird getrennt.', '<b>Nicht aussperren:</b> Trifft die neue Regel jemanden, der gerade verbunden ist, zum Beispiel den eigenen Laptop, nennt das Fenster die Adresse und fragt vorher nach.', '<b>Die Regeln gelten auch nach einem Neustart.</b> Status zeigt sie an. Wird die Firewall ausgeschaltet, ist alles wieder offen, die Auswahl bleibt für das nächste Mal gespeichert.', '<b>Typisch:</b> napp-it cs nur für den Rechner des Administrators, SMB nur für das schnelle Netz der Schnittplätze, SSH nur über das VPN.', '<b>SMB und SMB Direct:</b> RDMA verarbeitet die Netzwerkkarte selbst, keine Firewall sieht diese Daten. Mit einer RDMA-Karte ist SMB Direct deshalb aus, solange SMB eingeschränkt ist, und danach wieder an. cs-team startet dafür kurz neu.', '<b>Docker-Dienste</b> wie Immich, Portainer und eigene gehören dazu. <b>VMs und Container mit eigener Adresse im LAN</b> sind nicht betroffen.', '<b>IPv6:</b> Wer nur IPv4-Adressen einträgt, schließt den Dienst für IPv6.', '<b>napp-it cs Cluster</b> (Port 45000) braucht ein anderer napp-it Server, um diesen Rechner zu verwalten und zu replizieren.']))
a(('h2', '6.8 VPN: von unterwegs arbeiten und zwei Studios verbinden'))
a(('p', 'Mit dem eingebauten VPN (WireGuard) erreichen Laptop, Handy oder ein anderes media-studio diesen Rechner verschlüsselt über das Internet, mit allem, was er im eigenen Netz bietet: Freigaben, cs-team, napp-it cs, Remotedesktop und Moonlight. <b>Jedes Gerät bekommt einen eigenen Schlüssel. Mehr als Schlüssel und Adresse braucht es nicht.</b>'))
a(('img', 'vpn', 'Ein Gerät hinzufügen: Schlüssel, QR-Code und .conf-Datei', 0.56))
a(('p', '<b>Auf diesem Rechner</b>'))
a(('ol', ['In <b>Remote Access</b> den Schalter bei <b>VPN</b> einschalten.', '<b>Im Router</b> den Port <b>51820/udp</b> an diesen Rechner weiterleiten. Das ist der einzige Port, der offen sein muss.', 'Der Rechner braucht einen Namen im Internet. Wechselt die Adresse des Anschlusses, hilft ein DynDNS-Name, den fast jeder Router aktuell halten kann (bei der FRITZ!Box: MyFRITZ!).', '<b>Gerät hinzufügen</b>: einen Namen für das Gerät und diese Adresse eintragen, <b>Schlüssel erzeugen</b>.']))
a(('p', '<b>Auf dem anderen Gerät</b>'))
a(('table', [('Gerät', 'Verbinden'), ('Anderes media-studio', 'Remote Access, VPN, <b>Mit anderem media-studio verbinden</b>: Schlüssel und Adresse eintragen. Die Verbindung kommt nach jedem Neustart von selbst.'), ('Handy, Tablet', 'App WireGuard installieren, + und <b>QR-Code scannen</b>'), ('Windows, macOS, Linux', 'WireGuard installieren und die <b>.conf-Datei</b> importieren')], [4.5, 12.5]))
a(('p', 'Danach ist der Rechner unter der <b>Adresse im VPN</b> erreichbar, die das Fenster zeigt, zum Beispiel https://10.86.20.1:9004 für cs-team oder \\\\10.86.20.1 für die Freigaben.'))
a(('ul', ['<b>Der Schlüssel ist nur einmal zu sehen.</b> Wer ihn hat, kommt herein. Nicht per Mail verschicken, für jedes Gerät einen eigenen anlegen.', '<b>Gerät verloren:</b> in Remote Access <b>Sperren</b> oder <b>Entfernen</b>, das gilt sofort. Remote Access zeigt, wann sich ein Gerät zuletzt gemeldet hat.', '<b>Erreichbar ist nur dieser Rechner,</b> nicht das Netz dahinter. Das übrige Internet des Geräts läuft nicht durch das VPN.', '<b>Ganze Netze verbinden:</b> sudo cs-vpn lan on. Danach neu hinzugefügte Geräte erreichen auch die Rechner im Netz hinter diesem. Beide Seiten brauchen dafür verschiedene Adressbereiche, zum Beispiel 192.168.1.x und 192.168.2.x.', '<b>Noch enger:</b> In der Firewall (6.7) lassen sich Dienste auf das Netz des VPN beschränken.', '<b>Ohne Desktop:</b> mediastudio-config, Punkt 2, dann 5, oder der Befehl cs-vpn.']))
a(('p', '<b>Wenn es nicht verbindet:</b> Anschlüsse ohne eigene IPv4-Adresse (DS-Lite, viele Mobilfunk- und Glasfaseranschlüsse) lassen keine Verbindung von außen zu. Abhilfe: beim Anbieter eine eigene IPv4-Adresse bestellen, die Verbindung über IPv6 freigeben oder die Gegenseite zum Server machen. Die Seite, die sich verbindet, braucht weder einen offenen Port noch einen Namen.'))
a(('note', 'Geprüft zwischen zwei media-studio in einem Netz. Wie schnell das VPN ist, bestimmt vor allem der Upload des Anschlusses. Für den Schnitt von unterwegs ist Moonlight (6.6) besser geeignet als eine SMB-Freigabe.'))

a(('h1', '7. Backup und Master'))
a(('p', '<b>studio-imager</b> kopiert das laufende System, während es benutzt wird. Quelle ist ein ZFS-Snapshot aller Dateisysteme zum selben Zeitpunkt. Geöffnete Dateien und Schreibzugriffe während der Kopie sind deshalb kein Problem, nur cs-team wird für einen Moment angehalten. Der Snapshot wird am Ende gelöscht. Am Original ändert sich nichts. Vom Bootstick aus (ohne ZFS) wird das Live-System direkt kopiert.'))
a(('table', [('', 'Backup', 'Master'),
 ('Zweck', 'Ersatz für genau diesen Rechner, Umzug auf eine andere Platte', 'weitere Rechner im eigenen Haus gleich ausstatten'),
 ('Programme, Updates, KI-Modelle', 'ja', 'ja'),
 ('Einstellungen, Passwörter, Schlüssel', 'ja', 'nein, der erste Start fragt neu'),
 ('Benutzer und ihre Dateien, Daten von cs-team', 'ja', 'nein'),
 ('NVIDIA-Treiber', 'ja', 'nein, wird auf dem neuen Rechner bei Bedarf wieder angeboten')], [5, 5.6, 6.4]))
a(('p', '<b>Nicht kopiert</b> werden Datenpools, ältere Boot Environments und Snapshots.'))
a(('h2', '7.1 Ziel wählen'))
a(('table', [('Ziel', 'Hinweise'),
 ('Platte, SSD oder USB-Stick', 'Startet sofort. Darf <b>kleiner</b> sein als das Original, solange die Daten passen. studio-imager prüft das, bevor es etwas löscht.'),
 ('Zwei Platten', 'ergeben einen Mirror, beide sind startfähig'),
 ('Image-Datei (.img.gz)', 'So klein wie möglich. Auf einen Stick oder eine Platte geschrieben (Kapitel 8), wächst das System beim ersten Start auf deren volle Größe. Gut geeignet: ein Ordner auf einem Datenpool.')], [5, 12]))
a(('img', 'backup', 'studio-imager im installierten System'))
a(('h2', '7.2 Backup benutzen'))
a(('p', 'Fällt die Systemplatte aus, den Backup-Stick einstecken und starten: Es geht mit denselben Einstellungen, Benutzern und Freigaben weiter. Von dort lässt sich das System mit studio-imager wieder auf eine neue Platte kopieren. Nach größeren Änderungen das Backup neu erstellen.'))
a(('note', '<b>Ein Backup enthält alle Passwörter, Schlüssel und Daten</b> und ist nicht verschlüsselt. Bitte sicher aufbewahren. Original und Backup nie gleichzeitig im selben Netz betreiben, sie haben denselben Namen und dieselben Schlüssel.'))
a(('h2', '7.3 Master benutzen'))
a(('ol', ['Einen Rechner einrichten: Programme, Updates und KI-Modelle laden.', 'In studio-imager <b>Master</b> wählen und als Image-Datei speichern.', 'Das Image auf beliebig viele Sticks oder USB-Platten schreiben, mehrere gleichzeitig (Kapitel 8).', 'Jeder Rechner beginnt mit der Ersteinrichtung und erzeugt eigene Schlüssel. Bis dahin gilt: Benutzer admin, Passwort live.', 'Soll das System auf die eingebaute Platte: dort noch einmal studio-imager benutzen, Ziel ist die eingebaute Platte.']))
a(('note', '<b>Ein Master ist für die eigenen Rechner gedacht, nicht zur Weitergabe.</b> Er enthält das fertige OpenZFS-Modul, damit gilt die Lizenzfrage aus 2.3.'))
a(('h2', '7.4 Start auf einem anderen Rechner'))
a(('p', 'Das System ist nicht auf einen Rechner zugeschnitten: Es enthält Treiber für alle gängigen Prozessoren, Speicher- und Netzwerkkarten und startet mit UEFI und BIOS. Darauf achten:'))
a(('table', [('Teil', 'Auf dem neuen Rechner'),
 ('Prozessor', 'jeder 64-Bit-Prozessor von Intel oder AMD'),
 ('Netzwerk', 'Eine neue Karte bekommt ihre Adresse per DHCP. Eine feste IP des Backups gilt nur für die alte Karte und muss neu eingetragen werden (Punkt 3).'),
 ('Grafik Intel, AMD', 'läuft sofort'),
 ('Grafik NVIDIA', 'läuft mit dem freien Treiber, der Treiber von NVIDIA kommt mit Add-ons & Updates. Ein Backup mit geladenem NVIDIA-Treiber kann auf einer anderen NVIDIA-Karte schwarz bleiben, ein Master nicht.'),
 ('Datenpools', 'mit Punkt 5 importieren')], [4, 13]))
a(('p', '<b>Empfehlung:</b> Für einen neuen Rechner vom Boot-Stick installieren, für mehrere gleiche einen Master benutzen. Das Backup ist der Ersatz für denselben Rechner.'))

a(('h1', '8. Images und Sticks'))
a(('p', 'studio-imager gibt es auch als einzelnes Programm für Windows und jedes Linux. Dort zeigt es nur USB-Datenträger an, in media-studio auch freie eingebaute Platten. Es fragt vor dem Schreiben nach und prüft danach jeden Datenträger.'))
a(('table', [('Aufgabe', 'Hinweise'),
 ('Image auf Stick schreiben', 'Boot-Stick (.iso) oder eigenes Image (.img.gz), auf mehrere gleichzeitig. Das Ziel muss mindestens so groß sein wie der Inhalt des Images. <b>Wiederherstellen:</b> vom Boot-Stick starten und das Backup-Image auf die neue Platte schreiben.'),
 ('Neuestes media-studio Image laden', 'von GitHub, mit Prüfsumme; ein abgebrochener Download geht weiter'),
 ('Image von einem eingesteckten Stick', '1:1-Kopie. Passt nur auf gleich große oder größere Sticks.')], [6, 11]))
a(('img', 'write', 'Ein Image auf einen oder mehrere Sticks schreiben'))
a(('p', '<b>Von einem großen auf einen kleineren Stick:</b> vom großen Stick starten und dort in studio-imager <b>Dieses System kopieren</b> wählen, Ziel ist der kleine Stick oder eine Image-Datei.'))
a(('p', 'In der Kommandozeile, auch für Skripte:'))
a(('code', 'studio-imager list                                      # USB-Datenträger anzeigen\nstudio-imager write media-studio.iso sdb sdc            # auf zwei Sticks schreiben\nstudio-imager save sdb stick.img.gz                     # Stick sichern, 1:1\n\n# nur im laufenden media-studio\nstudio-imager make --kind=backup --to=/tank/backup/studio.img.gz\nstudio-imager make --kind=master --to=sdb --copies=2'))

a(('h1', '9. Aktualisieren'))
a(('p', 'Neue Versionen erscheinen auf GitHub: <b><link href="https://github.com/guenther-alka/napp-it_media-studio/releases/latest" color="#2563eb"><u>github.com/guenther-alka/napp-it_media-studio/releases/latest</u></link></b>. Am Boot-Stick gibt es nichts zu aktualisieren: einfach das neue Image darauf schreiben.'))
a(('h2', '9.1 Installiertes System'))
a(('p', 'Das Symbol <b>Add-ons & Updates</b>, Reiter <b>Updates</b>, zeigt für alles die installierte und die neueste Version: Debian mit Kernel und OpenZFS, media-studio, napp-it cs, cs-team und die cs-Werkzeuge, ArtCraft-Apps, Goose, Add-ons, Ollama und Modelle. Ohne Desktop: mediastudio-config, Punkt 10, dann u, oder cs-update.'))
a(('img', 'updates', 'Alle Updates an einer Stelle'))
a(('ol', ['Einzeln <b>Aktualisieren</b> oder <b>Alle aktualisieren</b> wählen. Nichts wird von selbst installiert.', 'Vor dem ersten Update entsteht ein <b>Boot Environment</b>. Es gilt für die ganze Sitzung, die letzten drei bleiben erhalten.', 'cs-team und napp-it cs starten dabei kurz neu. Offene SMB-Verbindungen werden vorher angezeigt, dort erst speichern.', 'Nach einem neuen Kernel wird geprüft, ob OpenZFS dazu passt. Wenn nicht, erscheint eine Warnung.', 'Neu starten, wenn es verlangt wird.']))
a(('p', 'Einmal pro Woche sucht media-studio nach neuen Versionen und zeigt ihre Zahl in <b>Status</b>. Abschalten: <b>sudo systemctl disable --now cs-update.timer</b>. napp-it cs, cs-team und die Web-Apps lassen sich auch weiterhin in napp-it cs unter About aktualisieren.'))
a(('note', '<b>Von 0.3.0:</b> Das erste Update macht noch mediastudio-config, Punkt 10. Danach mediastudio-config noch einmal öffnen, das ergänzt neue Dienste, und ab- und wieder anmelden, dann sind die neuen Symbole da.'))
a(('h2', '9.2 Neu installieren und Einstellungen mitnehmen'))
a(('p', 'Das ist nur selten nötig, zum Beispiel für eine neue Hauptversion von Debian oder einen neuen Rechner. Die eigenen Einstellungen kommen über eine Datei auf dem Datenpool auf das neue System.'))
a(('ol', ['<b>Altes System:</b> mediastudio-config, Punkt 14, dann 1: <b>Einstellungen sichern</b>. Die Datei landet auf dem Pool in media-studio/backup.',
 'Neuen Boot-Stick schreiben und installieren (Kapitel 3 und 4), am besten auf eine andere Platte. Die alte bleibt dann als Reserve.',
 'Auf dem neuen System mediastudio-config, Punkt 5: den Datenpool importieren.',
 'mediastudio-config, Punkt 14, dann 2: <b>gesicherte Einstellungen übernehmen</b>, danach neu starten.']))
a(('img', 'save', 'Einstellungen auf dem Pool sichern'))
a(('table', [('Wird mitgenommen', 'Wird nicht mitgenommen'), ('Einstellungen, Jobs und Benutzer von napp-it cs, Firewall, VPN und Alarme', 'KI-Modelle und eigene Programme. Add-ons, die installiert waren, bietet das neue System zum Laden an'), ('cs-team mit Benutzern, Freigaben und Zertifikaten; seine Daten, wenn sie noch auf der Systemplatte liegen', 'Dateien des Benutzers auf dem Desktop und in seinem Ordner'), ('root- und admin-Passwort, SSH-Schlüssel', 'ein Desktop-Benutzer mit anderem Namen'), ('Netzwerk, Rechnername, Sprache, Tastatur, Zeitzone', 'ZFS-Pools: bleiben unverändert auf ihren Platten')], [8.5, 8.5]))
a(('note', '<b>Die Datei enthält Passwörter und Schlüssel.</b> Sie ist nur für root lesbar. Wird der Pool repliziert, liegt sie auch auf dem Ziel. Als napp-it Job (Other Job) lässt sie sich mit dem Befehl mediastudio-config --save Poolname regelmäßig erneuern.'))
a(('h2', '9.3 Wenn ein Update Probleme macht'))
a(('p', 'Beim Start im Bootmenü eine Taste drücken und das Boot Environment <b>update-Datum</b> wählen, das ist der Stand vor dem Update. Läuft das System noch, geht das auch mit mediastudio-config, Punkt 12. Daten in /home, cs-team und auf Pools bleiben auf dem neuen Stand.'))
a(('h2', '9.4 Ein eigenes Image bauen'))
a(('p', 'Ein neues Image entsteht mit einem Skript, ohne weitere Handarbeit. Nötig ist ein Rechner oder eine VM mit Debian 13, 60 GB Platz und Internet:'))
a(('code', 'apt install live-build git curl unzip jq\ngit clone https://github.com/guenther-alka/napp-it_media-studio\ncd napp-it_media-studio\n./build.sh                 # als root, etwa 15 Minuten, Ergebnis in /root/iso-out'))
a(('table', [('Teil', 'Quelle beim Bauen'), ('Debian, Kernel, OpenZFS, Treiber', 'Debian 13, OpenZFS aus den Backports'), ('napp-it cs', 'www.napp-it.org, napp-it_cs.zip'), ('cs-team und alle anderen cs-Werkzeuge', 'neuestes Release auf GitHub'), ('ArtCraft-Apps und Web-Apps, beim Laden', 'neuestes Release auf GitHub')], [7, 10]))
a(('p', 'Das Skript prüft alle Dateien von GitHub mit ihrer Prüfsumme und schreibt die enthaltenen Versionen in media-studio.versions.txt. Vor der Weitergabe das Image in einer VM starten (Kapitel 11) und Ersteinrichtung, Pool und Freigabe prüfen.'))

a(('h1', '10. Proxmox-VMs und LXC-Container auf napp-it media-studio'))
a(('p', 'napp-it media-studio kann virtuelle Maschinen eines Proxmox-Servers starten, direkt aus einer napp-it Replikation. Proxmox und media-studio benutzen dieselbe Technik (KVM/QEMU und LXC), deshalb muss nichts umgewandelt werden. Für LXC-Container gilt dasselbe, Unterschiede stehen in 10.7.'))
a(('table', [('Anwendung', 'Nutzen'), ('Notfall', 'Fällt der Proxmox-Server aus, laufen wichtige VMs auf einem anderen Rechner weiter.'), ('Sicherung prüfen', 'Eine VM aus der Replikation in einem abgetrennten Netz starten, ansehen und wieder löschen. Das Original läuft weiter.'), ('Umzug', 'Eine einzelne VM bei Bedarf auf den Arbeitsplatz holen.')], [4, 13]))
a(('note', 'Proxmox selbst ist nicht enthalten, es bleibt die Plattform, auf der VMs und Container entstehen. Verwaltet wird hier mit dem Symbol <b>VM Launcher</b> auf dem Desktop, im Terminal mit mediastudio-config, Punkt 13, oder mit dem Befehl <b>cs-vm</b>.'))
a(('img', 'vmlauncher', 'VM Launcher: importierte VMs, LXC-Container und Portainer'))
a(('h2', '10.1 Vorbereitung auf dem Proxmox-Server'))
a(('ol', ['In napp-it cs unter <b>Jobs > Replicate</b> einen Job für das ZFS-Dateisystem mit den VM-Platten anlegen, zum Beispiel tank/data. Ziel ist ein Pool auf media-studio.', '<b>enable recursiv = yes</b> einstellen, damit alle Platten dabei sind.', 'Bei <b>Include regular folders</b> den Ordner <b>/etc/pve</b> eintragen. Damit liegen die Einstellungen der VMs im selben Snap wie ihre Platten.', 'Liegen VMs auf mehreren Pools, für jeden Pool einen Job anlegen.']))
a(('p', 'Alternativ den Pool mit solchen Snaps umstecken und mit mediastudio-config, Punkt 5, importieren.'))
a(('h2', '10.2 VM importieren'))
a(('ol', ['<b>VM Launcher</b> öffnen. QEMU (etwa 40 MB) oder LXC (3 MB) lädt der erste Import von selbst.', '<b>Importieren</b>: Stand wählen, der neueste steht oben. Die Liste zeigt alle VMs und Container und ob ihre Platten vollständig sind.', 'VM und Art wählen:']))
a(('table', [('', 'Klon (Vorgabe)', 'Eigene Kopie'), ('Dauer', 'wenige Sekunden', 'je nach Größe'), ('Platz', 'fast keiner, nur Änderungen', 'wie das Original'), ('Pool', 'derselbe wie die Replikation', 'frei wählbar, zum Beispiel NVMe'), ('Abhängigkeit', 'der Snap der Replikation lässt sich nicht löschen, solange es den Klon gibt', 'keine'), ('Geeignet für', 'Sicherung prüfen, schneller Notfall', 'Dauerbetrieb')], [3.4, 6.8, 6.8]))
a(('p', 'Die Replikation läuft in beiden Fällen unverändert weiter. Aus einem Klon kann später ohne Kopieren eine unabhängige VM werden (10.6). Die importierten Platten und die VM-Datei liegen auf dem Pool unter <b>pool/media-studio/vms</b>. Ohne Desktop geht dasselbe mit mediastudio-config, Punkt 13.'))
a(('img', 'vmimport', 'Eine VM aus einem Snap der Replikation importieren'))
a(('h2', '10.3 Starten: Test, verschoben oder kopiert?'))
a(('p', 'Beim ersten Start wird gefragt, wie die VM ins Netz soll. Das verhindert doppelte Adressen:'))
a(('table', [('', 'Test (Vorgabe)', 'Verschoben', 'Kopiert'), ('Netz', 'eigenes NAT, Internet geht, aus dem LAN nicht erreichbar', 'LAN', 'LAN'), ('MAC-Adresse und Kennung', 'gleich', 'gleich', 'neu'), ('IP per DHCP', 'intern', 'gleich wie vorher', 'neu'), ('Feste IP', 'stört nicht', 'gleich', '<b>doppelt</b>, in der VM ändern'), ('Original auf Proxmox', 'darf laufen', '<b>muss aus sein</b>', 'darf laufen')], [3.6, 4.6, 4.2, 4.6]))
a(('p', 'Bei <b>verschoben</b> wird vorher geprüft, ob das Original noch im Netz antwortet. Dann startet die VM nicht. Bei <b>kopiert</b> kann Windows eine neue Aktivierung verlangen, weil sich die Kennung ändert. Manche Linux-Systeme, vor allem Cloud-Images, binden ihre Netzeinstellung an die MAC-Adresse. Bei <b>kopiert</b> haben sie dann kein Netz, bis man das in der VM anpasst.'))
a(('note', '<b>Dieselbe VM nie auf beiden Seiten weiterbenutzen.</b> Änderungen auf media-studio gelangen nicht zurück zum Proxmox-Server. Nach einem Notfall muss klar sein, welcher Stand gilt.'))
a(('h2', '10.4 Bedienen'))
a(('p', 'Im <b>VM Launcher</b> startet eine VM mit einem Klick, ihr Bildschirm öffnet sich von selbst. Im Menü mit den drei Punkten stehen neu starten, herunterfahren, hart ausschalten, starten als Test, verschoben oder kopiert, mit dem Rechner starten, von der Replikation lösen und löschen. Darunter stehen Zustand und Start von <b>Portainer</b> (5.12). Im Terminal:'))
a(('table', [('Befehl', 'Funktion'), ('cs-vm list', 'alle importierten VMs mit Zustand'), ('cs-vm start 105', 'starten, fragt nach Test, verschoben oder kopiert'), ('cs-vm view 105', 'Bildschirm der VM in einem Fenster'), ('cs-vm shell 107', 'Terminal in einem Container'), ('cs-vm stop 105', 'herunterfahren wie mit dem Ausschalter'), ('cs-vm restart 105', 'herunterfahren und in derselben Art neu starten'), ('cs-vm kill 105', 'hart ausschalten, wenn die VM nicht mehr reagiert'), ('cs-vm auto 105', 'mit dem Rechner starten, an oder aus'), ('cs-vm promote 105', 'Klon endgültig übernehmen (10.6)'), ('cs-vm destroy 105', 'importierte VM löschen')], [5, 12]))
a(('p', 'Laufende VMs stehen auch im Statuskopf von mediastudio-config.'))
a(('img', 'vmmenu', 'Das Menü für virtuelle Maschinen'))
a(('p', '<b>destroy</b> löscht nur die importierten Platten und die VM-Datei auf media-studio, nach Eingabe der VM-Nummer. Replikation, Snaps und das Original auf Proxmox bleiben erhalten.'))
a(('h2', '10.5 Was anzupassen ist'))
a(('ul', ['<b>Pool und Speichernamen</b>: nichts. cs-vm findet die Platten selbst.', '<b>Arbeitsspeicher</b>: Reicht er nicht, startet die VM nicht. Zeile memory in der Datei Nummer.conf neben den VM-Platten verkleinern (10.2).', '<b>CDs und ISO-Dateien</b> liegen nicht in der Replikation. Bei Bedarf in den Ordner iso daneben kopieren.', '<b>Durchgereichte Karten</b> und USB-Geräte werden weggelassen.', '<b>Netz</b>: Ohne Brücke erreicht die VM das ganze LAN, nur nicht den eigenen Rechner. Soll sie auch dessen Freigaben benutzen, in Punkt 13 mit Punkt 8 die Brücke vmbr0 anlegen. Über WLAN ist nur die Art Test möglich.', '<b>Virtualisierung</b> (VT-x oder AMD-V) muss im BIOS des Rechners eingeschaltet sein.']))
a(('h2', '10.6 Endgültig umziehen'))
a(('p', 'Soll eine geklonte VM dauerhaft auf media-studio bleiben, macht <b>cs-vm promote</b> (Menü: endgültig übernehmen) sie sofort unabhängig, ohne Platten zu kopieren. Danach darf das Ziel der Replikation gelöscht werden.'))
a(('note', '<b>Damit endet meist die Replikation dieser VM.</b> Der importierte Snap und alle älteren wandern vom Replikationsziel zur VM. War er der neueste, fehlt dem nächsten inkrementellen Lauf die Basis, und der Job muss voll neu beginnen. cs-vm warnt in diesem Fall.'))
a(('h2', '10.7 LXC-Container'))
a(('p', 'Container werden genauso importiert und gestartet. Sie brauchen keine Virtualisierung im BIOS, starten in weniger als einer Sekunde und belegen nur den Speicher, den ihre Programme benutzen. Statt eines Bildschirms gibt es ein <b>Terminal</b>, dort ist man root im Container.'))
a(('ul', ['<b>Voraussetzung:</b> Der Container liegt auf einem ZFS-Storage von Proxmox, und /etc/pve ist in der Replikation dabei (10.1).', '<b>Übernommen werden</b> Einstellungen für Speicher, CPU, Netz, Nesting und alle ZFS-Mountpoints.', '<b>Nicht übernommen werden</b> Ordner des Proxmox-Servers, durchgereichte Geräte und eigene lxc-Zeilen. Der Import nennt sie.', '<b>Feste IP:</b> Antwortet die Adresse schon im Netz, startet der Container nicht. In der Art Test hat er mit einer festen IP keine Verbindung.', '<b>Unprivilegierte Container</b> sind vom System getrennt und zusätzlich mit AppArmor geschützt. Bei privilegierten ist root im Container auch root auf diesem Rechner, der Import weist darauf hin.']))
a(('h2', '10.8 Geprüft mit'))
a(('table', [('VM', 'Ergebnis'), ('Debian 12 (Cloud-Image), BIOS, DHCP', 'startet in allen drei Arten. Verschoben: dieselbe IP wie auf Proxmox. Kopiert: kein Netz, weil das Image an die MAC-Adresse gebunden ist'), ('Debian 13 als LXC-Container, unprivilegiert, zwei Volumes', 'Klon startet in 0,3 s, 68 MB RAM. Test, kopiert und Terminal geprüft'), ('Windows 11, UEFI mit Secure Boot, TPM 2.0', 'startet bis zur Anmeldung, von Proxmox 9.1. Kopiert: neue IP per DHCP')], [7.5, 9.5]))
a(('note', 'Die Lizenz eines Gastsystems kann vorschreiben, auf welcher Hardware oder auf wie vielen Rechnern es laufen darf. Das gilt auch für eine übernommene VM.'))

a(('h1', '11. Test in Proxmox'))
a(('p', 'In einer virtuellen Maschine lässt sich fast alles gefahrlos ausprobieren, ohne Stick und ohne eigenen Rechner. Alle Bilder in diesem Handbuch stammen aus einer solchen VM.'))
a(('table', [('Funktion', 'In einer Proxmox-VM'),
 ('Ersteinrichtung, napp-it cs, cs-team, SMB-Freigaben, Web-Apps', 'ja'),
 ('Installation, Boot Environments, Backup, Master', 'ja, mit weiteren virtuellen Platten'),
 ('Proxmox-VMs importieren und starten (Kapitel 10)', 'ja, aber verschachtelt und deshalb langsamer; braucht den CPU-Typ host'),
 ('SMB Direct', 'nur mit durchgereichter Netzwerkkarte (11.3)'),
 ('FilmCraft', 'startet, ohne Grafikkarte aber nur zum Ansehen'),
 ('Echter USB-Stick', 'ja, durchreichen (11.2)')], [8.5, 8.5]))
a(('note', '<b>Importierte VMs hier nur in der Art Test starten.</b> Läuft media-studio auf demselben Proxmox-Server wie das Original, liegen beide im selben Netz.'))
a(('h2', '11.1 VM anlegen'))
a(('p', 'Die Datei media-studio.iso in Proxmox hochladen (Speicher local, ISO Images) und auf dem Proxmox-Host ausführen. 113 ist die Nummer der VM, local-zfs der Speicher:'))
a(('code', 'qm create 113 --name media-studio --memory 8192 --cores 4 --cpu host --ostype l26 \\\n  --machine q35 --bios ovmf --efidisk0 local-zfs:1,efitype=4m,pre-enrolled-keys=0 \\\n  --scsihw virtio-scsi-single --net0 virtio,bridge=vmbr0 --vga virtio --agent 1\n\nqm set 113 --cdrom local:iso/media-studio.iso          # Boot-Stick der VM\nqm set 113 --scsi0 local-zfs:32,discard=on             # Platte für das System\nqm set 113 --scsi1 local-zfs:8,serial=zdata1 --scsi2 local-zfs:8,serial=zdata2   # Test-Pool\nqm set 113 --boot "order=scsi0;ide2"\nqm start 113'))
a(('p', 'Danach in der Proxmox-Oberfläche die <b>Konsole</b> der VM öffnen und installieren (4.1), Ziel ist die Platte mit 32 GB. Nach der Installation startet die VM von selbst von dieser Platte. Wichtig ist <b>pre-enrolled-keys=0</b>, damit ist Secure Boot aus.'))
a(('h2', '11.2 Echten Stick durchreichen'))
a(('p', 'Steckt der geschriebene Stick im Proxmox-Host, kann die VM direkt von ihm starten. Hersteller- und Gerätenummer zeigt lsusb:'))
a(('code', 'lsusb                                     # z.B. ID 125f:312b A-DATA ... S102 Pro\nqm set 113 --usb0 host=125f:312b,usb3=1\nqm set 113 --boot order=usb0'))
a(('h2', '11.3 RDMA-Karte durchreichen'))
a(('p', 'Für einen Test mit SMB Direct bekommt die VM die ganze Karte. Sie darf ihre IOMMU-Gruppe nicht mit anderen Geräten teilen, sonst verliert der Host auch diese Geräte.'))
a(('code', "lspci -nn | grep -i ethernet\nfind /sys/kernel/iommu_groups/ -name '0000:06:00*'      # Gruppe prüfen\nqm set 113 --hostpci0 0000:06:00,pcie=1"))
a(('h2', '11.4 Testablauf'))
a(('ol', ['Starten, <b>Installieren</b> wählen, auf die 32-GB-Platte installieren und die VM neu starten.', 'Ersteinrichtung durchlaufen. In napp-it cs einen Mirror aus den beiden Testplatten anlegen.', 'In mediastudio-config, Punkt 6, eine Gastfreigabe anlegen und von einem anderen Rechner mit guest / guest öffnen.', 'Neu starten: Passwörter, Pool und Freigabe müssen noch da sein.', 'mediastudio-config, Punkt 12: ein Boot Environment anlegen, für den Start wählen und neu starten.', 'Mit studio-imager einen Master als Image-Datei auf dem Test-Pool erstellen.']))
a(('h2', '11.5 Ergebnisse'))
a(('p', 'Gemessen am 28. Dezember 2026 auf Proxmox VE 9 mit Intel Core i7-6700, VM mit 4 Kernen und 9 GB RAM, ohne Grafikkarte, virtuelle Platten und Sticks auf einer SSD. Echte Sticks sind langsamer:'))
a(('table', [('Test', 'Ergebnis'),
 ('Boot-Stick starten', 'UEFI und BIOS'),
 ('OpenZFS auf dem Boot-Stick einrichten', 'erster Start 153 s, danach 9 s'),
 ('Installation vom Boot-Stick auf Platte', '1 Minute (4,1 GB)'),
 ('Backup auf einen Stick, copies=2', '2 Minuten (4,9 GB)'),
 ('Backup auf einen Mirror', '1 Minute 48 Sekunden; startet mit BIOS, auch wenn eine Platte fehlt'),
 ('Master als Image-Datei', '3 Minuten, Datei 2,7 GB'),
 ('Master-Image auf einen Stick schreiben und prüfen', '47 s; wächst beim ersten Start von 4,7 auf 19,5 GB'),
 ('Zu kleines Ziel', 'wird vor dem Löschen erkannt, die Platte bleibt unverändert')], [8, 9]))
a(('p', 'Schreiben auf einen echten 16-GB-Stick (ADATA S102 Pro): 23 MB/s, Lesen: 67 MB/s. Noch nicht auf echter Hardware getestet: NVIDIA-Karten und RDMA in media-studio.'))

a(('h1', '12. Sicherheit'))
a(('ul', ['<b>Eigene Schlüssel je System</b>: Zertifikate, SSH-Schlüssel und Startpasswort entstehen beim ersten Start. Im Image sind keine enthalten.', '<b>SSH, Remotedesktop, Sunshine und VPN sind aus</b>, bis man sie einschaltet. Im Live-System bekommt der Benutzer dabei ein zufälliges Passwort (6.5).', '<b>Im Live-System hat der Benutzer alle Rechte.</b> Wer vor dem Rechner sitzt, kann alles ändern. Das installierte System fragt nach dem Passwort des eigenen Benutzers.', '<b>Systemplatte und Backup wie einen Schlüssel behandeln</b>: Sie enthalten Passwörter und Zertifikate und sind nicht verschlüsselt. Boot-Stick und Master enthalten keine.', '<b>Dienste vorübergehend sperren:</b> mit der Firewall in Remote Access (6.7).', '<b>Docker-Dienste und Container</b> laufen zusätzlich mit AppArmor. Fenster wie studio-imager und die Bildschirme von VMs sind nur für den angemeldeten Benutzer erreichbar.', '<b>Nur in geschützten Netzen betreiben.</b> napp-it cs und cs-team nicht direkt aus dem Internet erreichbar machen.']))
a(('table', [('Port', 'Dienst'), ('80, 443', 'napp-it cs und Web-Apps'), ('9004', 'cs-team'), ('445, 135, 137, 5357, 3702', 'SMB-Server von cs-team'), ('5445', 'SMB Direct mit iWARP-Karten'), ('45000', 'napp-it Backend, nur mit Schlüssel'), ('22', 'SSH, nur wenn eingeschaltet'), ('3389', 'Remotedesktop, nur wenn eingeschaltet'), ('51820/udp', 'VPN (WireGuard), nur wenn eingeschaltet. Der einzige Port, der im Router offen sein darf'), ('47984 bis 48010', 'Sunshine, nur wenn als Add-on installiert und eingeschaltet'), ('8096, 2283, 9443', 'Jellyfin, Immich, Portainer, nur wenn als Add-on installiert')], [4, 13]))

a(('h1', '13. Fehlersuche'))
a(('table', [('Problem', 'Lösung'),
 ('Der Boot-Stick startet nicht', 'Secure Boot ausschalten, anderen USB-Anschluss probieren, Image neu schreiben, in Rufus im DD-Modus.'),
 ('Einstellungen sind nach dem Neustart weg', 'Der Rechner ist vom Boot-Stick gestartet (heller Desktop mit „media-studio live“), er speichert nichts. Erst installieren (4.1), danach den Boot-Stick abziehen.'),
 ('napp-it cs oder cs-team lehnt das Passwort ab', 'Heller Desktop: Es läuft das Live-System, dort gilt das Passwort aus <b>Login data</b>. Im installierten System die Tastatur prüfen (mediastudio-config, Punkt 4), das Passwort neu setzen mit Punkt 8.'),
 ('Der Bildschirm bleibt schwarz', 'Im Bootmenü den Eintrag <b>basic graphics</b> wählen.'),
 ('Tastatur und Maus gehen am Anmeldefenster nicht (bis 0.5.0)', 'Neu starten und die Maus bis zum Anmeldefenster nicht bewegen, danach aktualisieren. Ab 0.5.1 behoben.'),
 ('OpenZFS wird nicht bereit', 'Protokoll ansehen: /var/log/cs-zfs-setup.log. Bei zu wenig Speicher mindestens 4 GB RAM verwenden.'),
 ('napp-it cs meldet ein falsches Passwort', 'mediastudio-config, Punkt 8, neues Passwort für admin setzen. Es gilt danach überall.'),
 ('Eine Freigabe erscheint nicht', 'Etwa 40 Sekunden warten. In cs-team unter Einstellungen > SMB prüfen, ob der SMB-Server läuft.'),
 ('Gastzugriff wird abgelehnt', 'admin-Passwort mit mediastudio-config setzen (schaltet das Konto guest ein). Windows 11 erlaubt Gastzugriffe nur nach Freigabe, dann mit guest / guest anmelden.'),
 ('SMB Direct wird nicht benutzt', 'mediastudio-config, Punkt 7. Am Client Signierung und Verschlüsselung ausschalten (cs-team Handbuch 20.8).'),
 ('Verbindung nach einem Update nur noch SMB', 'Der neue Kernel braucht einen neuen SMB-Direct-Client: mediastudio-config, Punkt 16, dann 3 (5.10).'),
 ('Der Stick zeigt 0 Byte', 'Der Controller des Sticks ist defekt, anderen Stick verwenden.'),
 ('Das VPN verbindet nicht', 'Port 51820/udp im Router weitergeleitet? Zeigt der öffentliche Name auf den eigenen Anschluss? Jeder Schlüssel gilt nur für ein Gerät zur selben Zeit (6.8).'),
 ('Ein Dienst ist im Netz nicht erreichbar', 'In Remote Access nachsehen, ob die Firewall ihn einschränkt (6.7).')], [5.5, 11.5]))

a(('h1', '14. Use Cases'))
a(('p', 'media-studio ist universell nutzbar. Alle Teile sind dabei oder lassen sich nachladen, eingerichtet wird nur, was gebraucht wird. Ein Rechner kann auch mehrere dieser Aufgaben übernehmen.'))
a(('table', [('Einsatz', 'Was man einrichtet', 'Was aus bleiben kann'),
 ('<b>Arbeitsplatz</b>', 'ArtCraft-Apps für Büro und PDF: WordCraft, GridCraft und PDFCraft für Aufgaben wie mit Word, Excel und Acrobat Pro', 'cs-team, VMs, Remote Access, Add-ons'),
 ('<b>ZFS-Storage</b>', 'Datenpool, SMB-Freigaben, Snapshots; als einzelner Server oder als Mitglied einer napp-it cs Servergruppe mit Replikation. Verwaltung von einem anderen Rechner mit Browser, Remotedesktop oder SSH (6.5)', 'Medien-Apps, Add-ons, VMs'),
 ('<b>Medienarbeitsplatz</b>', 'FilmCraft, PhotoCraft, EffectCraft, Add-ons nach Bedarf (5.12); Schnitt vom Laptop aus mit Sunshine und Moonlight, ein Benutzer (6.6)', 'VMs, Docker'),
 ('<b>Videoschnitt im Team</b>', 'Netzwerkkarten mit 25G, Freigaben auf einem schnellen Pool, SMB Direct (5.3). Ein media-studio ist Hauptarbeitsplatz und zugleich Videoablage der anderen Schnittplätze (1.3)', 'VMs, Docker'),
 ('<b>Startplattform für VMs und LXC</b>', 'Replikation vom Proxmox-Server, dann im VM Launcher importieren und starten (Kapitel 10)', 'Medien-Apps'),
 ('<b>Docker-Dienste</b>', 'Add-on Portainer, eigene Dienste aus Vorlagen (5.12)', 'Medien-Apps, VMs')], [4.3, 8.5, 4.2]))
a(('ul', ['<b>Nichts läuft auf Vorrat:</b> Add-ons, QEMU, LXC und Docker sind nicht installiert, bis man sie lädt. SSH, Remotedesktop und Sunshine sind aus.', '<b>cs-team ausschalten:</b> in Remote Access. Damit sind auch SMB-Freigaben, LDAP-Server und Kalender aus. Die ArtCraft-Apps für den Desktop laufen ohne cs-team.', '<b>LXC-Container</b> eines Proxmox-Servers laufen hier ebenfalls (10.7). Für neue eigene Dienste ist Docker mit Portainer der einfachere Weg.', '<b>Mehrere Aufgaben auf einem Rechner:</b> Für den Schnitt genug Arbeitsspeicher frei lassen, VMs und Docker-Dienste belegen ihn dauerhaft.']))
a(('h1', '15. Lizenzen und Stand'))
a(('p', 'napp-it media-studio ist eine Zusammenstellung freier Software: Debian (verschiedene freie Lizenzen, Firmware unverändert weitergegeben), OpenZFS (CDDL, als Quelltext), cs-team (BSD 2-Clause), Goose (Apache 2.0, unverändertes Original), ZFSBootMenu (MIT) und Ollama (MIT), diese beiden werden nur bei Bedarf geladen, ArtCraft-Apps und Web-Apps (MIT oder Apache 2.0, unveränderte Originale; Name und Logo gehören ArtCraft). Proxmox ist eine eingetragene Marke der Proxmox Server Solutions GmbH, mit der dieses Projekt nicht verbunden ist. Für napp-it cs gelten die Bedingungen in dessen Menü About (kostenlos für einen einzelnen Rechner, privat auch für einen Cluster mit bis zu drei Rechnern).'))
a(('p', '<b>Eigene Teile:</b> Die Skripte, studio-imager, die Statusseite und dieses Handbuch stehen unter der Lizenz BSD 2-Clause. Sie gilt nicht für die mitgelieferten Programme.'))
a(('p', '<b>Quellcode:</b> Die Quellpakete der Debian-Programme im Image liegen im selben GitHub-Release neben dem Image (media-studio-Version-sources-1.tar und folgende), in genau den Versionen des Images. Die Datei media-studio-Version.packages.txt nennt zu jedem Paket die Quelle.'))
a(('p', '<b>Versionen:</b> 0.5.1 release candidate. Die Nummer steht im Dateinamen, im Startmenü und oben in mediastudio-config.'))
a(('p', '<b>Stand der einzelnen Teile:</b>'))
a(('table', [('Baustein', 'Stand'), ('Debian 13, OpenZFS', 'stabil'), ('Web-GUI napp-it cs', 'ausgereift, seit Jahren im Einsatz'), ('cs-team mit SMB-Server', 'Release Candidate'), ('Installation und studio-imager', 'Release Candidate, neu. Getestet in virtuellen Maschinen und auf echter Hardware (Intel, UEFI und BIOS): Installation, Boot Environments und Backup auf eine USB-Platte'), ('ArtCraft Medien-Apps', 'teils Alpha'), ('SMB Direct', 'mit Chelsio T6225 (25G) getestet'), ('Noch nicht getestet', 'andere RDMA-Karten, NVIDIA-Karten')], [6, 11]))
a(('p', 'Wichtige Daten wie immer zusätzlich sichern.'))
