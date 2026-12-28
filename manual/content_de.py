# -*- coding: utf-8 -*-
# Blocks: ('h1',t) ('h2',t) ('p',t) ('ul',[t..]) ('ol',[t..]) ('code',t) ('img',name,caption) ('table',rows,widths_cm) ('note',t) ('pb',) ('part',title,text)
L = 'de'
TITLE = 'napp-it media-studio'
SUBTITLE = 'Handbuch v. 0.1'
TAGLINE = 'AI managed Debian on USB with ZFS Web-GUI, SMB Direct with Windows-alike ACL, server-side copy, snaps as previous versions, LDAP Server, Team Cloud, ArtCraft Apps and Proxmox VM Launcher'
VERSION = 'Version @VERSION@ - Stand 28. Dezember 2026'
TOC = 'Inhalt'
PAGE = 'Seite'
FOOT = 'napp-it media-studio Handbuch'

B = []
a = B.append

a(('h1', '1. Überblick'))
a(('h2', '1.1 Ziel'))
a(('p', 'napp-it media-studio macht aus einem normalen PC einen <b>Linux-Medienarbeitsplatz</b>, der gleichzeitig als <b>Videoserver und NAS</b> arbeitet. Das System startet von einem USB-Stick, einer USB-Platte oder einer eingebauten Festplatte (M.2/SATA). Beim Start vom Stick muss auf den eingebauten Platten nichts installiert werden, sie stehen ganz für ZFS-Pools mit Videos, Fotos und Projekten bereit.'))
a(('ul', ['<b>Einstecken und starten</b>: kein Setup, nach wenigen kurzen Fragen ist das System betriebsbereit.',
 '<b>Arbeitsplatz</b>: Desktop, Browser, Videoschnitt mit FilmCraft und weitere ArtCraft-Apps.',
 '<b>Videoserver</b>: SMB-Freigaben für Windows, macOS und Linux, mit passender Netzwerkkarte über SMB Direct (RDMA).',
 '<b>Klonbar</b>: ein fertig eingerichteter Stick lässt sich beliebig oft kopieren, zum Beispiel als Ersatz oder für weitere Arbeitsplätze.']))
a(('h2', '1.2 Wofür es sich eignet'))
a(('table', [('Einsatz', 'Beschreibung'),
 ('Schnittplatz mit eigenem Speicher', 'Ein Rechner für alles: Schnitt am Gerät, Daten auf einem lokalen ZFS-Pool mit Snapshots.'),
 ('Videoserver für mehrere Schnittplätze', 'Windows-, macOS- und Linux-Clients arbeiten über 10 oder 25 GbE auf gemeinsamen Freigaben.'),
 ('NAS mit Team-Funktionen', 'Benutzer und Gruppen, LDAP-Server, Kalender, Dateien, Text und Tabellen im Browser. Windows-artige ACL mit Vererbung, Gruppen in Gruppen und Windows-SID als Referenz der ACL.'),
 ('Proxmox-VMs übernehmen', 'Einzelne VMs eines Proxmox-Servers aus der napp-it Replikation starten.'),
 ('Ersatzsystem', 'Fällt der Server aus, startet ein anderer PC vom Stick und importiert den Pool.'),
 ('Testen', 'Hardware, Netzwerkkarten oder napp-it ausprobieren, ohne etwas zu installieren.')], [5, 12]))
a(('h2', '1.3 Was enthalten ist'))
a(('table', [('Baustein', 'Version', 'Aufgabe'),
 ('Debian 13 mit XFCE', 'Kernel 6.12', 'Grundsystem und einfache grafische Oberfläche'),
 ('OpenZFS', '2.4.5', 'Datenpools, Snapshots, Replikation'),
 ('napp-it cs', 'rc 26.12.16', 'Web-Oberfläche für Pools, Dateisysteme, Snapshots und Jobs'),
 ('cs-team', '0.89.1', 'SMB-Server mit SMB Direct, LDAP-Server, Team Cloud'),
 ('cs-Werkzeuge', '', 'cs-sync, cs-stream, cs-send, cs-freeze4snap, cs-sleeper, cs-console, cs-s3gateway, cs-imageindex und cs-aihelp (AI Helpdesk) für napp-it cs'),
 ('Medien-Apps', '', 'FilmCraft, EffectCraft und PhotoCraft als Symbole auf dem Desktop, werden beim ersten Start geladen'),
 ('ArtCraft Launcher', '0.21.3', 'lädt alle weiteren ArtCraft-Apps aus dem Internet'),
 ('ArtCraft Web-Apps', '', 'WordCraft, GridCraft, DeckCraft, PDFCraft, DesignCraft, PhotoCraft, FilmCraft, EffectCraft und SoundCraft im Browser, über den darauf optimierten Webserver von cs-team'),
 ('Werkzeuge', '', 'Firefox, VLC, ffmpeg, Midnight Commander, smartmontools, SSH-Server, RDMA-Werkzeuge'),
 ('cs-vm', '', 'startet VMs aus einer Proxmox-Replikation (QEMU wird bei Bedarf geladen)'),
 ('Goose', '1.64', 'KI-Desktop-Assistent zur Systemadministration und Medienbearbeitung, mit goose-config eingestellt'),
 ('mediastudio-config', '', 'Textmenü für alle Grundeinstellungen, kurz auch cs-config')], [4.2, 3, 9.8]))
a(('p', 'Der KI-Assistent <b>Goose</b> ist dabei. Die lokale KI (Ollama) wird beim ersten Start oder später mit einem Menüpunkt geladen (5.6).'))
a(('h2', '1.4 Empfohlener Ablauf'))
a(('table', [('Schritt', 'Was', 'Wo'),
 ('1', '<b>Vom USB-Stick starten</b>, Fragen zu Passwörtern und SSH beantworten', 'Kapitel 3 und 4'),
 ('2', '<b>Programme laden</b>, Enter genügt: FilmCraft, EffectCraft, PhotoCraft, die Web-Apps und der KI-Assistent mit Ollama und einem kleinen Sprachmodell. Sie sind nicht im Image, damit es klein bleibt', '5.5 und 5.6'),
 ('3', '<b>Installieren</b> auf Festplatte, SSD oder einen anderen USB-Stick: mediastudio-config, Punkt 10, 11 oder 12. Programme, Sprachmodelle und Einstellungen werden mitgenommen', 'Kapitel 8'),
 ('4', '<b>Boot-Stick klonen</b> als Reserve: mediastudio-config, Punkt 13', 'Kapitel 7'),
 ('5', '<b>Empfohlen: großes Sprachmodell</b> mit eigenem API-Schlüssel in goose-config eintragen und besondere Einrichtungsschritte der KI überlassen, zum Beispiel Pools, Freigaben, Netzwerk, RDMA, VMs oder Replikation', '5.6')], [1.6, 12.4, 3]))
a(('p', 'Schritt 3 ist freiwillig: Der Stick lässt sich auch auf Dauer ohne Installation benutzen. Wer keine KI möchte, überspringt die Schritte 2 und 5.'))
a(('h2', '1.5 Weitere Handbücher'))
a(('p', 'Dieses Handbuch beschreibt den Stick und seinen Betrieb. Die Einzelheiten der beiden Hauptprogramme stehen in ihren eigenen Handbüchern auf www.napp-it.org, jeweils deutsch und englisch:'))
a(('ul', ['<b>napp-it cs</b> (<link href="https://www.napp-it.org/pdf/napp-it-cs_de.pdf" color="#2563eb"><u>deutsch</u></link>, <link href="https://www.napp-it.org/pdf/napp-it-cs_en.pdf" color="#2563eb"><u>englisch</u></link>): Pools, Dateisysteme, Snapshots, Jobs und Replikation.', '<b>cs-team</b> (<link href="https://www.napp-it.org/pdf/cs-team_de.pdf" color="#2563eb"><u>deutsch</u></link>, <link href="https://www.napp-it.org/pdf/cs-team_en.pdf" color="#2563eb"><u>englisch</u></link>): Benutzer, SMB-Server, LDAP und Team Cloud. Kapitel 20.8 enthält die Messungen zu SMB Direct und die Einstellungen für Windows-, macOS- und Linux-Clients.']))

a(('h1', '2. Aufbau'))
a(('h2', '2.1 Die Teile und ihre Adressen'))
a(('table', [('Teil', 'Am Gerät', 'Von anderen Rechnern', 'Anmeldung'),
 ('napp-it cs', 'https://localhost/', 'https://IP-Adresse/', 'admin'),
 ('cs-team', 'https://localhost:9004/', 'https://IP-Adresse:9004/', 'admin, danach eigene Benutzer'),
 ('Statusanzeige', 'http://localhost:9010/', 'nein', 'keine'),
 ('SMB-Freigaben', '', '\\\\media-studio\\Freigabe', 'guest oder cs-team Benutzer'),
 ('Desktop', 'startet von selbst', '', 'Live-Benutzer user, Passwort live'),
 ('mediastudio-config', 'Symbol auf dem Desktop', 'per SSH, wenn eingeschaltet', 'root')], [3.6, 4.2, 4.7, 4.5]))
a(('h2', '2.2 Aufbau des Sticks'))
a(('p', 'Das Betriebssystem selbst wird nie verändert. Alles Neue landet in einem eigenen Speicherbereich:'))
a(('table', [('Bereich', 'Dateisystem', 'Inhalt'),
 ('Partition 1, MEDIASTUDIO, 1,6 GB', 'FAT32', 'Startdateien und der Ordner packages, auch unter Windows lesbar'),
 ('darin das Systemabbild', 'SquashFS, schreibgeschützt', 'das komplette Debian mit allen Programmen, komprimiert'),
 ('Partition 2, persistence, Rest des Sticks', 'ext4', 'Einstellungen, installierte Programme, Updates und das gebaute OpenZFS-Modul')], [5.6, 4, 7.4]))
a(('p', 'Ein Stromausfall kann das Systemabbild nicht beschädigen, weil es nie beschrieben wird. ZFS wird beim Live-Stick nur für die Datenpools benutzt. Wer auch das System auf ZFS haben möchte, zum Beispiel für Boot Environments, installiert es mit mediastudio-config auf eine Festplatte oder einen zweiten Stick (Kapitel 8).'))
a(('h2', '2.3 Was beim Start passiert'))
a(('ol', ['Der Speicherbereich wird auf die volle Größe des Sticks erweitert, wenn noch Platz frei ist.',
 'OpenZFS wird eingerichtet: Ist das Modul schon da, passiert nichts. Liegt ein passendes Paket im Ordner packages, wird es installiert. Sonst wird das Modul aus dem mitgelieferten Quelltext gebaut, <b>ohne Internet</b>, in etwa zwei bis fünf Minuten.',
 'napp-it cs startet. Beim ersten Mal entstehen dabei eigene Zertifikate, Schlüssel und ein zufälliges Startpasswort.',
 'cs-team startet mit SMB-Server und Web-Oberfläche.',
 'Auf dem Desktop öffnen sich mediastudio-config und, sobald alles läuft, die Startseite im Browser.']))
a(('note', '<b>Warum wird OpenZFS erst gebaut?</b> Die Lizenzen von Linux (GPL) und OpenZFS (CDDL) unterscheiden sich. Ob ein fertiges Modul zusammen mit dem Kernel verteilt werden darf, ist umstritten. Wie bei Debian liegt deshalb nur der Quelltext bei. Mit dem Speicherbereich ist das nur einmal nötig.'))

a(('h1', '3. Stick erstellen'))
a(('h2', '3.1 Voraussetzungen'))
a(('table', [('Teil', 'Minimum', 'Empfehlung'),
 ('Rechner', '64-Bit-PC (Intel/AMD), 4 GB RAM', '16 GB RAM oder mehr, vor allem für Videoschnitt und ZFS'),
 ('Stick', '8 GB, USB 3', '16 bis 32 GB oder eine USB-SSD'),
 ('Datenplatten', 'keine', 'SSD oder NVMe für Schnitt, Festplatten für das Archiv'),
 ('Netzwerk', '1 GbE', '10 oder 25 GbE; für SMB Direct eine RDMA-Karte (5.3)'),
 ('Grafik', 'jede', 'Intel oder AMD; für NVIDIA läuft zunächst der freie Treiber')], [3, 5.5, 8.5]))
a(('h2', '3.2 Welche Datei?'))
a(('table', [('Datei', 'Größe', 'Wofür'),
 ('media-studio.usb', '1,7 GB', '<b>USB-Stick oder USB-Platte.</b> Einstellungen bleiben von Anfang an erhalten.'),
 ('media-studio.iso', '1,5 GB', 'Virtuelle Maschine, DVD oder nur zum Installieren. Einstellungen gehen beim Ausschalten verloren, bis man sie mit mediastudio-config auf dem Stick speichert.')], [5.2, 2, 9.8]))
a(('h2', '3.3 USB-Boot-Stick/Disk erstellen'))
a(('p', '<b>Alle Daten auf dem Stick gehen dabei verloren.</b>'))
a(('ul', ['<b>Windows</b>: Rufus starten, Stick wählen, unter Auswahl die Datei media-studio.usb öffnen (falls sie nicht erscheint, den Dateityp auf Alle Dateien stellen), Start. Beim .iso den <b>DD-Modus</b> wählen.',
 '<b>Windows, macOS, Linux</b>: balenaEtcher, Datei und Stick wählen, schreiben.', '<b>Linux</b>: mit dd. Den Namen des Sticks vorher mit lsblk prüfen, ein falscher Name überschreibt eine andere Platte.']))
a(('code', 'lsblk -d -o NAME,SIZE,TRAN,MODEL          # Stick suchen (TRAN = usb)\ndd if=media-studio.usb of=/dev/sdX bs=4M oflag=direct conv=fsync status=progress'))
a(('h2', '3.4 Vom Stick starten'))
a(('p', 'Im Startmenü des Rechners (meist F8, F11 oder F12) den Stick wählen. UEFI und das alte BIOS werden unterstützt.'))
a(('note', '<b>Secure Boot</b> muss ausgeschaltet sein. Debian selbst startet zwar damit, das OpenZFS-Modul wird aber erst auf diesem Rechner gebaut und trägt deshalb keine Signatur, die Secure Boot kennt. Alternativ trägt man den Schlüssel des Sticks einmalig ein: sudo mokutil --import /var/lib/dkms/mok.pub, danach neu starten und bestätigen.'))

a(('h1', '4. Erster Start'))
a(('p', 'Im Bootmenü die <b>Sprache</b> wählen. Ohne Eingabe startet nach 15 Sekunden die englische Fassung. Der Eintrag <b>basic graphics</b> hilft, wenn der Bildschirm mit der Grafikkarte schwarz bleibt. Im Untermenü <b>Read-only start / Nur lesen</b> startet der Stick, ohne beschrieben zu werden (6.2).'))
a(('img', 'boot', 'Das Bootmenü'))
a(('h2', '4.1 Die Ersteinrichtung'))
a(('p', 'Auf dem Desktop öffnet sich mediastudio-config und stellt einige Fragen. Die Passwörter und SSH lassen sich mit Enter überspringen und später nachholen.'))
a(('ol', ['<b>root-Passwort</b>: für Administration und SSH.', '<b>SSH-Server</b>: Vorgabe aus. Auf Wunsch darf sich auch root per SSH mit Passwort anmelden.', '<b>admin-Passwort</b>: gilt für napp-it cs und cs-team. Erst danach sind Gastfreigaben möglich.', '<b>Programme laden</b>: Enter lädt alles, also FilmCraft, EffectCraft, PhotoCraft, neun Web-Apps, cs-imageindex und den KI-Assistenten (zusammen etwa 6,5 GB). Mit 2 kommt alles ohne KI (0,8 GB), mit 3 nichts. Danach folgt die Frage nach dem lokalen Modell, Enter nimmt das passende (5.6). Ab dann läuft alles ohne weitere Fragen. Dafür ist Internet nötig; für alles müssen 9 GB auf dem Stick frei sein. Nachholen lässt es sich mit mediastudio-config, Punkt 20.']))
a(('img', 'setup', 'Die Fragen beim ersten Start'))
a(('p', 'Wird kein admin-Passwort gesetzt, gilt ein zufälliges Startpasswort. Es steht auf dem Desktop in <b>Login data</b>.'))
a(('h2', '4.2 Desktop und Startseite'))
a(('p', 'Alle wichtigen Teile liegen als Symbol auf dem Desktop, in jeder Sprache englisch beschriftet. <b>Read me</b> öffnet eine kurze Anleitung mit den Grundlagen, <b>Console</b> die Kommandozeile.'))
a(('img', 'desk', 'Der Desktop'))
a(('p', 'Sobald napp-it cs und cs-team laufen, öffnet Firefox die Startseite mit allen Adressen, den Web-Apps und den wichtigsten Hinweisen.'))
a(('img', 'start', 'Die Startseite im Browser'))
a(('h2', '4.3 Das Menü mediastudio-config'))
a(('p', 'mediastudio-config zeigt oben den Zustand des Systems und darunter alle Grundeinstellungen. Aufruf: Symbol auf dem Desktop oder <b>mediastudio-config</b> im Terminal, auch per SSH und ohne Desktop.'))
a(('img', 'menu', 'mediastudio-config: Status und Menü'))
a(('table', [('Punkt', 'Funktion'),
 ('1, 2', 'root-Passwort; SSH ein und aus, root erlauben (der Live-Benutzer bleibt immer gesperrt).'),
 ('3', 'Netzwerk je Karte: DHCP oder feste IP, Gateway, DNS, MTU (9000 für Jumbo Frames).'),
 ('4', 'Rechnername, Sprache, Tastatur, Zeitzone.'),
 ('5', 'Vorhandenen ZFS-Pool importieren.'),
 ('6', 'SMB-Freigabe anlegen: offen für alle oder nur für Benutzer.'),
 ('7', 'RDMA prüfen: aktive Karten und Meldung von cs-team.'),
 ('8', 'admin-Passwort ändern; Daten von cs-team auf einen Pool verschieben.'),
 ('9', 'Speicherbereich auf dem Stick anlegen (nur beim .iso nötig). Beim Nur-Lesen-Start: Änderungen aus dem RAM auf den Stick schreiben (6.2).'),
 ('10', 'Installation auf Festplatte mit ext4, für UEFI und BIOS (Kapitel 8).'),
 ('11', 'Installation auf Festplatte oder Mirror mit ZFS und Boot Environments, nur UEFI (Kapitel 8).'),
 ('12', 'Installation auf einen anderen USB-Stick mit ZFS und Boot Environments, nur UEFI (Kapitel 8).'),
 ('13', 'Diesen Boot-Stick klonen: Reservestick mit gleichen Einstellungen (Kapitel 7).'),
 ('14', 'System aktualisieren: Debian und die Werkzeuge von media-studio (Kapitel 9).'),
 ('15', 'Für Klon zurücksetzen: Master für andere Arbeitsplätze (Kapitel 7).'),
 ('16', 'Lokale KI (Ollama): Modell wählen, laden, löschen.'),
 ('17', 'Boot Environments, nur wenn das System auf ZFS installiert ist.'),
 ('18', 'Virtuelle Maschinen aus einer Proxmox-Replikation starten (Kapitel 10).'),
 ('19', 'Einstellungen sichern und auf einem neuen Stick übernehmen (Kapitel 9).'),
 ('20', 'Programme laden: Medien-Apps, Web-Apps, KI-Assistent.'),
 ('21', 'Autostart von napp-it cs und cs-team ein- und ausschalten. Ohne napp-it cs laufen auch seine Jobs nicht, ohne cs-team gibt es keine SMB-Freigaben.')], [2, 15]))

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
a(('ul', ['cs-team benutzt eine passende Karte von selbst. <b>mediastudio-config, Punkt 7</b> zeigt, ob RDMA aktiv ist.', 'Als Windows-Client ist Windows 11 Pro for Workstations, Enterprise oder ein Windows Server nötig. macOS kann kein SMB Direct.', 'Am Client müssen Signierung und Verschlüsselung ausgeschaltet sein, sonst nimmt cs-team normales SMB. Wie das geht, steht im cs-team Handbuch in Kapitel 20.8, ebenso alle Messwerte.']))
a(('h2', '5.4 Team Cloud und LDAP-Server'))
a(('p', 'cs-team stellt unter <b>https://IP-Adresse:9004/</b> Kalender, Dateien, Text, Tabellen, Aufgaben und Chat bereit. Benutzer und Gruppen gelten zugleich für die SMB-Freigaben. Auf Wunsch arbeitet cs-team als LDAP-Server, an dem sich auch andere Rechner anmelden.'))
a(('img', 'csteam', 'cs-team nach der Anmeldung, links die ArtCraft Web-Apps'))
a(('p', 'cs-team braucht keinen Pool, seine Daten liegen zunächst auf dem Stick in /opt/cs-team-data. <b>Für dauerhaften Betrieb gehören sie auf einen Pool:</b> mediastudio-config, Punkt 8, verschiebt sie nach pool/cs-team. Fehlt der Pool später beim Start, bleibt cs-team aus, statt mit leeren Daten neu zu beginnen.'))
a(('h2', '5.5 ArtCraft-Apps'))
a(('p', 'Drei Medien-Apps liegen von Anfang an als Symbol auf dem Desktop: <b>FilmCraft</b> (Videoschnitt), <b>EffectCraft</b> (Effekte und Animation) und <b>PhotoCraft</b> (Fotos). Die Ersteinrichtung lädt sie zusammen mit den Web-Apps. Fehlt eine App noch, lädt sie der erste Klick auf ihr Symbol und startet sie danach.'))
a(('table', [('', 'Linux-Apps', 'Web-Apps'),
 ('Laden', 'Symbole auf dem Desktop; alle weiteren Apps mit dem ArtCraft Launcher', 'Ersteinrichtung oder mediastudio-config, Punkt 20'),
 ('Benutzen', 'am Gerät, mit voller Leistung der Grafikkarte', 'im Browser, auch von anderen Rechnern, und in cs-team'),
 ('Wofür', 'Videoschnitt, Effekte und Fotos, große Projekte', 'gemeinsame Dokumente, schnelle Änderungen')], [2.6, 7.2, 7.2]))
a(('p', 'Als Web-Apps werden WordCraft, GridCraft, DeckCraft, PDFCraft, DesignCraft, PhotoCraft, FilmCraft, EffectCraft und SoundCraft geladen. mediastudio-config, Punkt 14, aktualisiert alle Apps zusammen mit dem System. Auf einem installierten System geht das für die Web-Apps auch in napp-it cs unter About > Webcraft Downloads.'))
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
a(('p', '<b>Lokale KI</b>'))
a(('p', '<b>Ollama</b> führt Sprachmodelle auf dem eigenen Rechner aus. Es ist nicht im Image, sondern wird beim ersten Start oder mit mediastudio-config, Punkt 16, geladen. Goose, der AI Helpdesk in napp-it cs und der KI-Assistent in cs-team werden dabei automatisch auf das Modell gestellt. Ein selbst eingetragener Anbieter bleibt unverändert.'))
a(('note', 'Lokale Modelle antworten oft falsch, auch wenn es überzeugend klingt, je kleiner, desto öfter. Vorgeschlagene Befehle nie ungeprüft ausführen.'))
a(('p', 'Welches Modell passt, hängt vom Speicher der Grafikkarte ab. Die Ersteinrichtung erkennt eine NVIDIA-Karte, bietet den Treiber an und markiert danach das passende Modell, Enter genügt. Später geht das mit goose-config, Punkt 1, oder mediastudio-config, Punkt 16:'))
a(('table', [('Einsatz', 'Grafikkarte', 'Modell', 'Download'), ('Nur zum Testen', 'keine nötig', 'Qwen 3.5 4B (unter 8 GB RAM: 2B)', '3,4 GB'), ('Einfache Aufgaben', '8 GB', 'Qwen 3.5 9B', '6,6 GB'), ('Technik und Büroaufgaben', '16 GB', 'Ministral 3 14B', '9,1 GB'), ('Auch Medien-Apps per KI steuern', 'eher 24 GB', 'Qwen 3.8 27B', '18 GB'), ('<b>Wichtige Projekte</b>', '', '<b>große Cloud-LLM</b> (goose-config, Punkt 2)', '')], [5.6, 2.6, 6.4, 2.4]))
a(('p', 'Alle vier Modelle verstehen auch Bilder und können Werkzeuge bedienen. Die Zuordnung zu den Grafikkarten ist aus der Größe der Modelle berechnet und noch nicht mit echten Karten getestet. <b>Anderes Modell:</b> in goose-config, Punkt 1, den Namen wie auf ollama.com/library eingeben, zum Beispiel <b>gpt-oss:20b</b> (nur Text). Ist ein Pool vorhanden, können die Modelle dort liegen.'))
a(('p', '<b>Neue Modelle:</b> Jede Version von media-studio bringt eine geprüfte Liste mit. mediastudio-config, Punkt 14, bietet dann das neue Modell für die gewählte Stufe an, ebenso eine neuere Version von Ollama. Das alte Modell wird nur nach einer Rückfrage gelöscht.'))
a(('p', '<b>Ohne Grafikkarte dauert es:</b> Mit Qwen 3.5 4B brauchte Goose auf einem Core i7-6700 für die erste Antwort gut 3 Minuten, weil zuerst seine Anweisungen gelesen werden. Der AI Helpdesk in napp-it cs beginnt nach knapp einer Minute zu antworten, die ganze Antwort dauerte 1 Minute 40 Sekunden.'))
a(('p', '<b>Bilder:</b> Qwen 3.5 4B nimmt auch Bilder an, liest sie aber unzuverlässig: Im Test hat es einen kurzen Text in einem einfachen Bild falsch wiedergegeben. Für Screenshots mit Meldungen oder Plattenlisten ein großes Modell verwenden.'))
a(('p', '<b>Eigene MCP-Server:</b> Für die Verwaltung des Systems und die ArtCraft-Apps ist nichts weiter nötig. Fremde Server starten oft mit npx (Node.js) oder uvx (Python). Beides lädt Goose bei Bedarf selbst in den Benutzerordner, Node.js belegt dort etwa 670 MB. Eintragen mit goose-config, Punkt 5, zum Beispiel <b>uvx mcp-server-fetch</b>. Nur Server verwenden, denen man vertraut.'))

a(('h2', '5.7 Grafikkarten von NVIDIA'))
a(('p', 'Intel- und AMD-Grafik läuft sofort. Für NVIDIA-Karten ist zunächst der freie Treiber aktiv, er nutzt nicht ihre volle Leistung. Findet mediastudio-config beim Laden der Programme (Ersteinrichtung oder Punkt 20) eine NVIDIA-Karte, bietet es den Treiber von NVIDIA aus Debian an (150 MB, Version 550). Er gilt nach dem nächsten Neustart.'))
a(('ul', ['Kennt der Debian-Treiber die Karte nicht, zum Beispiel weil sie zu neu ist, bleibt der freie Treiber aktiv.', 'Secure Boot muss ausgeschaltet sein.', 'Bleibt der Bildschirm nach dem Neustart schwarz: im Startmenü den Eintrag <b>basic graphics</b> wählen.', 'Damit auch Ollama die Karte nutzt, müssen beim Laden der KI mindestens 15 GB frei sein. Sonst rechnet es auf der CPU.']))
a(('note', 'Der NVIDIA-Treiber ist auf einer echten NVIDIA-Karte noch nicht getestet. Geprüft sind Installation und Neustart in einer VM ohne NVIDIA-Karte.'))
a(('h2', '5.8 Statusanzeige'))
a(('p', 'Das Symbol <b>Status</b> auf dem Desktop öffnet ein Fenster, das man offen lassen kann. Es zeigt CPU, RAM, Netzwerk und Platten als Tacho, dazu Dienste, Pools und Platten mit Ampeln. Die große Ampel oben links fasst alles zusammen: grün, gelb (bitte ansehen) oder rot (handeln nötig).'))
a(('img', 'status', 'Statusanzeige nach dem Ausfall einer Platte'))
a(('ul', ['<b>Meldungen</b> nennt Fehler von System, Pools und Platten im Klartext, mit Modell und Seriennummer der Platte. Behobene Fehler bleiben bis zum Neustart grau stehen.', '<b>Gelb</b> wird es unter anderem bei einem Pool ab 80 % Belegung, einer zu warmen Platte, ersten SMART-Warnungen, Lesefehlern oder einem Dienst, der nicht läuft.', '<b>Rot</b> bei einer ausgefallenen Platte, beschädigten Dateien, SMART-Ausfallwarnung, vollem Speicher oder einem Pool ab 92 % Belegung.', 'SMART wird alle 10 Minuten gelesen. Schlafende Platten werden dafür nicht geweckt.', '<b>Bildschirm anlassen</b> verhindert, dass der Monitor abschaltet, solange das Fenster sichtbar ist.', 'Die Anzeige ändert nichts am System und ist nur am Gerät selbst erreichbar, nicht aus dem Netz.']))
a(('h2', '5.9 Weitere Programme'))
a(('p', 'Enthalten sind auch Bluetooth, Farbprofile für Monitore (Einstellungen > Farbprofile), exiftool für Metadaten, 7zip sowie testdisk und ddrescue zur Datenrettung. Alles andere aus Debian lässt sich in der Konsole nachladen:'))
a(('code', 'sudo apt update\nsudo apt install cups system-config-printer     # Drucken\nsudo apt install obs-studio                     # Bildschirm aufnehmen, streamen\nsudo apt install nut                            # USV überwachen'))
a(('h1', '6. Betrieb vom Stick'))
a(('h2', '6.1 Was erhalten bleibt'))
a(('table', [('', 'media-studio.usb', 'media-studio.iso'), ('Einstellungen, Passwörter', 'bleiben erhalten', 'weg nach dem Ausschalten, bis Punkt 9 ausgeführt wurde'), ('Programme, Updates, KI', 'bleiben erhalten', 'wie oben'), ('OpenZFS-Modul', 'einmal bauen', 'bei jedem Start neu'), ('ZFS-Pools auf eigenen Platten', 'immer erhalten', 'immer erhalten')], [5, 5, 7]))
a(('h2', '6.2 Nur-Lesen-Start'))
a(('p', 'Debian selbst liegt schreibgeschützt auf dem Stick. Das Untermenü <b>Read-only start / Nur lesen</b> im Startmenü geht einen Schritt weiter: Der Stick startet mit allen Programmen und Einstellungen, die schon darauf sind, wird aber nicht mehr beschrieben. Alle Änderungen liegen im RAM und sind nach dem Ausschalten weg.'))
a(('ul', ['Gut für den Dauerbetrieb als Videoserver, für öffentliche Arbeitsplätze und Vorführungen: Nach jedem Start ist das System im selben Zustand.', 'Ein Stromausfall oder das Abziehen des Sticks beschädigt das System nicht.', '<b>ZFS-Pools bleiben normal beschreibbar.</b> Videos und Projekte gehören deshalb auf einen Pool, nicht auf den Desktop.', 'Die Daten von cs-team vorher mit mediastudio-config, Punkt 8, auf einen Pool verschieben. Sonst gehen neue Benutzer, Passwörter und Dokumente beim Ausschalten verloren.', '<b>Änderungen behalten:</b> mediastudio-config, Punkt 9, schreibt alles, was seit dem Start geändert wurde, aus dem RAM auf den Stick und startet neu. Für größere Änderungen und Updates besser normal starten.']))
a(('h2', '6.3 Wenig Schreibzugriffe'))
a(('p', 'Damit der Stick lange hält, liegen Protokolle, temporäre Dateien und der Browser-Cache im Arbeitsspeicher. Ausgelagert wird in komprimierten Arbeitsspeicher (zram) statt auf den Stick. Systemprotokolle sind deshalb nach einem Neustart weg.'))
a(('h2', '6.4 Updates'))
a(('p', 'mediastudio-config, Punkt 14, aktualisiert Debian auch auf dem Live-Stick. Der Kernel bleibt dabei auf dem Stand des Images. Eine neue Version von media-studio kommt mit einem neuen Stick, die Einstellungen lassen sich mitnehmen (Kapitel 9).'))

a(('h1', '7. Reservestick und Klone'))
a(('p', 'Es gibt zwei Arten von Klonen. Beide haben alles an Bord und brauchen kein Internet:'))
a(('table', [('', 'Reservestick', 'Stick für einen anderen Arbeitsplatz'),
 ('Zweck', 'Ersatz, falls der Boot-Stick ausfällt', 'viele gleiche Arbeitsplätze, Weitergabe'),
 ('Passwörter, Schlüssel, Benutzer', 'gleich wie auf dem Original', 'neu, jeder Stick beginnt mit der Ersteinrichtung'),
 ('Weg', 'mediastudio-config, Punkt 13', 'mediastudio-config, Punkt 15, danach kopieren'),
 ('Gilt für', 'Live-Stick und ZFS-Stick', 'Live-Stick')], [4, 6, 7]))
a(('h2', '7.1 Reservestick'))
a(('p', 'Einen zweiten Stick einstecken und in mediastudio-config <b>Punkt 13</b> wählen. Der laufende Stick wird vollständig kopiert, beim ZFS-Stick mit allen Boot Environments. cs-team steht dabei kurz still. Der neue Stick darf größer oder kleiner sein, solange die Daten passen.'))
a(('p', 'Fällt der Boot-Stick aus, den Reservestick einstecken und starten: Es geht mit denselben Einstellungen, Benutzern und Freigaben weiter. Nach größeren Änderungen den Reservestick neu erstellen.'))
a(('note', '<b>Nie mit beiden Sticks gleichzeitig starten.</b> Sie sind identisch, auch in der Pool-Kennung. Solange nur einer eingesteckt ist, spielt das keine Rolle.'))
a(('h2', '7.2 Master-Stick für andere Arbeitsplätze'))
a(('p', 'So entsteht ein eigener Master:'))
a(('ol', ['<b>media-studio.usb</b> auf einen Stick schreiben und starten. OpenZFS wird einmal gebaut.', 'Programme laden (Enter bei der Ersteinrichtung), weitere Apps mit dem ArtCraft Launcher.', 'Bei Bedarf Updates einspielen (Punkt 14).', '<b>Punkt 15: Für Klon zurücksetzen.</b> Zur Sicherheit muss RESET eingegeben werden. Danach schaltet sich der Rechner aus.', 'Den Stick 1:1 kopieren.']))
a(('table', [('Wird gelöscht', 'Bleibt erhalten'), ('root- und admin-Passwort, SSH-Schlüssel, Zertifikate', 'OpenZFS-Modul'), ('alle Einstellungen von napp-it cs', 'installierte Programme und Updates'), ('cs-team mit Benutzern und Daten auf dem Stick', 'Ollama und Modelle'), ('Netzwerk, Rechnername, Rechner-Kennung', 'ZFS-Pools (werden nur exportiert)'), ('Live-Benutzer mit allen Dateien', '')], [9, 8]))
a(('h2', '7.3 Master kopieren'))
a(('code', '# Linux: Master als Datei sichern, dann auf beliebig viele Sticks schreiben\ndd if=/dev/sdX of=master.img bs=4M status=progress\ndd if=master.img of=/dev/sdY bs=4M oflag=direct conv=fsync status=progress'))
a(('ul', ['<b>Der neue Stick darf nicht kleiner sein</b>, auch nicht um wenige MB. Ein 8- oder 16-GB-Stick ist deshalb der beste Master.', '<b>Ein größerer Stick wird voll genutzt</b>: Der Speicherbereich wächst beim ersten Start von selbst.', 'Jeder Klon beginnt mit der Ersteinrichtung und erzeugt eigene Schlüssel.']))
a(('note', '<b>Klone weitergeben:</b> Gelöschte Daten lassen sich unter Umständen wiederherstellen. Punkt 15 bietet deshalb an, den freien Platz zu überschreiben. Ein weitergegebener Klon enthält außerdem das fertige OpenZFS-Modul, damit gilt die Lizenzfrage aus 2.3.'))
a(('h2', '7.4 OpenZFS ohne Wartezeit'))
a(('p', 'Nach dem ersten Bau liegt das Modul auch als Paket in /var/lib/cs-iso/zfs-modules-Kernel.deb. In den Ordner <b>packages</b> auf der Partition MEDIASTUDIO eines anderen Sticks kopiert, wird es dort in Sekunden installiert. Es passt nur zu Sticks mit demselben Image.'))

a(('h1', '8. Fest installieren'))
a(('p', 'mediastudio-config kopiert das <b>laufende System</b> auf eine andere Platte oder einen anderen Stick: mit allen Programmen, Updates, Einstellungen, Passwörtern und dem fertigen OpenZFS-Modul. Nur der Live-Benutzer wird durch einen eigenen ersetzt. Zur Wahl stehen drei Arten:'))
a(('table', [('Punkt', 'Ziel', 'Dateisystem', 'Start'),
 ('10', 'Festplatte oder SSD', 'ext4', 'UEFI und BIOS (GRUB)'),
 ('11', 'Festplatte, SSD oder Mirror aus zwei Platten', 'ZFS mit Boot Environments', 'nur UEFI (ZFSBootMenu)'),
 ('12', 'anderer USB-Stick oder USB-Platte', 'ZFS mit Boot Environments', 'nur UEFI, an jedem PC')], [1.6, 6, 4.8, 4.6]))
a(('note', '<b>Gute Datenträger verwenden.</b> Ein fest installiertes System schreibt mehr als der Live-Stick. Für USB empfiehlt sich eine USB-SSD oder ein schneller Markenstick ab 16 GB, für die Festplatte eine SSD oder NVMe.'))
a(('h2', '8.1 Ablauf'))
a(('ol', ['Vom Stick starten, Ersteinrichtung durchlaufen und warten, bis OpenZFS bereit ist.', 'Gewünschte Programme installieren und Updates einspielen, sie werden mitgenommen.', 'In mediastudio-config Punkt 10, 11 oder 12 wählen. Für Punkt 11 und 12 wird der Bootmanager ZFSBootMenu aus dem Internet geladen. Ohne Internet legt man die Datei vorher in den Ordner packages des Sticks.', 'Zielplatte wählen, eigenen Benutzer und Passwort festlegen.', '<b>Alle Daten auf dem Ziel werden gelöscht.</b> Zur Sicherheit muss der Name der Platte eingetippt werden. Platten eines importierten Pools werden gar nicht erst angeboten.', 'Rechner ausschalten, Boot-Stick abziehen, von der neuen Platte starten.']))
a(('img', 'install', 'Installation auf eine Festplatte mit ZFS'))
a(('h2', '8.2 Boot Environments'))
a(('p', 'Ein Boot Environment ist eine vollständige, startbare Kopie des Systems, die kaum Platz braucht. Geht ein Update schief, startet man einfach den Stand davor. mediastudio-config, <b>Punkt 17</b>, zeigt alle Boot Environments und kann sie anlegen, für den Start auswählen und löschen. <b>Punkt 14 legt vor jedem Update automatisch eines an.</b>'))
a(('img', 'be', 'Boot Environments in mediastudio-config'))
a(('p', 'Startet das System gar nicht mehr, hilft das ZFSBootMenu: beim Start eine Taste drücken und das gewünschte Boot Environment wählen.'))
a(('img', 'zbm', 'ZFSBootMenu beim Start'))
a(('p', 'Benutzerdateien (/home), die Daten von cs-team und die KI-Modelle liegen in eigenen Dateisystemen. Ein Zurückrollen des Systems verändert sie nicht.'))
a(('table', [('Dateisystem', 'Inhalt'), ('rpool/ROOT/media-studio-Datum', 'das System, je Boot Environment eines'), ('rpool/home', 'Benutzerdateien'), ('rpool/cs-team-data', 'Daten von cs-team'), ('rpool/ollama', 'Modelle der lokalen KI')], [7, 10]))
a(('p', 'Auf einem USB-Stick heißt der Pool usbpool. Protokolle bleiben dort im Arbeitsspeicher, und Schreibzugriffe werden länger gesammelt.'))
a(('note', '<b>Kein zpool upgrade für rpool und usbpool ausführen.</b> Der Bootmanager muss alle Funktionen des Pools kennen. Datenpools sind davon nicht betroffen.'))

a(('h1', '9. Aktualisieren'))
a(('p', 'Neue Versionen erscheinen als Release auf GitHub im Projekt <b>napp-it_media-studio</b>. Was zu tun ist, hängt davon ab, wie das System läuft:'))
a(('table', [('System', 'Neue Version einspielen', 'Zwischendurch'),
 ('Live-Stick', 'neuen Stick schreiben, Einstellungen mitnehmen (9.1)', 'mediastudio-config, Punkt 14, ohne Kernel'),
 ('Installiert, ext4', 'mediastudio-config, Punkt 14 (9.2)', 'ebenso'),
 ('Installiert, ZFS oder ZFS-Stick', 'mediastudio-config, Punkt 14, mit automatischem Boot Environment (9.2)', 'ebenso')], [4.6, 7.4, 5]))
a(('h2', '9.1 Neuer Live-Stick mit neuer Version'))
a(('p', 'Das neue Image enthält den aktuellen Stand von Debian, OpenZFS, napp-it cs, cs-team und den Web-Apps. Die eigenen Einstellungen kommen über eine Datei auf dem Datenpool auf den neuen Stick.'))
a(('ol', ['<b>Alter Stick:</b> mediastudio-config, Punkt 19, dann 1: <b>Einstellungen sichern</b>. Die Datei landet auf dem Pool in media-studio-backup.',
 'Rechner herunterfahren und den alten Stick abziehen. Er bleibt unverändert und ist die Reserve.',
 'Auf GitHub unter <b>Releases</b> die neueste media-studio.usb und die Datei media-studio.sha256 herunterladen. Die Prüfsumme kontrollieren: unter Linux mit sha256sum -c media-studio.sha256, unter Windows mit certutil -hashfile media-studio.usb SHA256.',
 'Das Image auf einen <b>zweiten</b> Stick schreiben (3.3) und davon starten. Die Fragen der Ersteinrichtung mit Enter überspringen und warten, bis OpenZFS bereit ist.',
 'mediastudio-config, Punkt 5: den Datenpool importieren.',
 'mediastudio-config, Punkt 19, dann 2: <b>gesicherte Einstellungen übernehmen</b>, danach neu starten.',
 'Apps aus dem ArtCraft Launcher und lokale KI-Modelle, die auf dem alten Stick lagen, neu laden.']))
a(('img', 'save', 'Einstellungen auf dem Pool sichern'))
a(('table', [('Wird mitgenommen', 'Wird nicht mitgenommen'), ('Einstellungen, Jobs und Benutzer von napp-it cs', 'installierte Programme und Debian-Updates (sind im neuen Image)'), ('cs-team mit Benutzern, Freigaben und Zertifikaten; seine Daten, wenn sie noch auf dem Stick liegen', 'Dateien des Live-Benutzers auf dem Desktop und in seinem Ordner'), ('root- und admin-Passwort, SSH-Schlüssel', 'KI-Modelle auf dem Stick'), ('Netzwerk, Rechnername, Sprache, Tastatur, Zeitzone', 'ZFS-Pools: bleiben unverändert auf ihren Platten')], [8.5, 8.5]))
a(('note', '<b>Die Datei enthält Passwörter und Schlüssel.</b> Sie ist nur für root lesbar. Wird der Pool repliziert, liegt sie auch auf dem Ziel. Als napp-it Job (Other Job) lässt sie sich mit dem Befehl mediastudio-config --save Poolname regelmäßig erneuern.'))
a(('h2', '9.2 Installiertes System'))
a(('p', 'mediastudio-config, <b>Punkt 14</b>, arbeitet in dieser Reihenfolge:'))
a(('ol', ['<b>media-studio selbst</b>: Gibt es auf GitHub ein neueres Release, werden mediastudio-config, cs-install und cs-vm nach Rückfrage erneuert.', '<b>Lokale KI</b> (falls geladen): neuere Version von Ollama und neu empfohlenes Modell, jeweils mit Rückfrage.', '<b>Debian, Kernel und OpenZFS</b>: Anzeige der verfügbaren Updates, Rückfrage, Installation.', 'Bei einem System auf ZFS entsteht vorher ein <b>Boot Environment</b> mit dem alten Stand. Danach wird geprüft, ob OpenZFS zum neuen Kernel passt. Wenn nicht, erscheint eine Warnung.', 'Neu starten, wenn es verlangt wird.']))
a(('p', 'napp-it cs, cs-team und die Web-Apps haben eigene Versionen und werden in napp-it cs im Browser aktualisiert:'))
a(('table', [('Teil', 'Menü in napp-it cs'), ('napp-it cs', 'About > Frontend Update und Backend Update'), ('cs-team und andere cs-Werkzeuge', 'About > CS Tools Download, danach System > Services > cs-team neu starten'), ('WordCraft, GridCraft und andere Web-Apps', 'About > Webcraft Downloads'), ('FilmCraft und andere Linux-Apps', 'ArtCraft Launcher auf dem Desktop')], [7, 10]))
a(('h2', '9.3 Wenn ein Update Probleme macht'))
a(('ul', ['<b>System auf ZFS:</b> mediastudio-config, Punkt 17, das Boot Environment update-Datum für den Start wählen und neu starten. Startet das System nicht mehr, im ZFSBootMenu eine Taste drücken und es dort wählen. Daten in /home, cs-team und auf Pools bleiben auf dem neuen Stand.', '<b>System auf ext4:</b> Es gibt keinen Weg zurück. Vor großen Updates mit mediastudio-config, Punkt 10, eine Kopie auf eine zweite Platte schreiben.', '<b>Live-Stick:</b> einfach wieder den alten Stick benutzen.']))
a(('note', '<b>Neue Hauptversion von Debian</b> (zum Beispiel von 13 auf 14): Dafür ein neues Image verwenden und neu installieren. Einstellungen vorher mit Punkt 19 sichern und danach übernehmen.'))
a(('h2', '9.4 Ein eigenes Image bauen'))
a(('p', 'Ein neues Image entsteht mit einem Skript, ohne weitere Handarbeit. Nötig ist ein Rechner oder eine VM mit Debian 13, 60 GB Platz und Internet:'))
a(('code', 'apt install live-build git curl unzip jq\ngit clone https://github.com/guenther-alka/napp-it_media-studio\ncd napp-it_media-studio\n./build.sh                 # als root, etwa 15 Minuten, Ergebnis in /root/iso-out'))
a(('table', [('Teil', 'Quelle beim Bauen'), ('Debian, Kernel, OpenZFS, Treiber', 'Debian 13, OpenZFS aus den Backports'), ('napp-it cs', 'www.napp-it.org, napp-it_cs.zip'), ('cs-team und alle anderen cs-Werkzeuge', 'neuestes Release auf GitHub'), ('ArtCraft Launcher und Web-Apps', 'neuestes Release auf GitHub')], [7, 10]))
a(('p', 'Das Skript prüft alle Dateien von GitHub mit ihrer Prüfsumme und schreibt die enthaltenen Versionen in media-studio.versions.txt. Vor der Weitergabe das Image in einer VM starten (Kapitel 11) und Ersteinrichtung, Pool und Freigabe prüfen.'))

a(('h1', '10. Übertragen einer Proxmox-VM auf napp-it media-studio'))
a(('p', 'napp-it media-studio kann virtuelle Maschinen eines Proxmox-Servers starten, direkt aus einer napp-it Replikation. Proxmox und media-studio benutzen dieselbe Technik (KVM/QEMU), deshalb muss nichts umgewandelt werden.'))
a(('table', [('Anwendung', 'Nutzen'), ('Notfall', 'Fällt der Proxmox-Server aus, laufen wichtige VMs auf einem anderen Rechner weiter.'), ('Sicherung prüfen', 'Eine VM aus der Replikation in einem abgetrennten Netz starten, ansehen und wieder löschen. Das Original läuft weiter.'), ('Umzug', 'Eine einzelne VM bei Bedarf auf den Arbeitsplatz holen.')], [4, 13]))
a(('note', 'Übernommen werden vollständige virtuelle Maschinen, keine Container (LXC). Es gibt keine Proxmox-Oberfläche: Verwaltet wird mit mediastudio-config, Punkt 18, oder mit dem Befehl <b>cs-vm</b>.'))
a(('h2', '10.1 Vorbereitung auf dem Proxmox-Server'))
a(('ol', ['In napp-it cs unter <b>Jobs > Replicate</b> einen Job für das ZFS-Dateisystem mit den VM-Platten anlegen, zum Beispiel tank/data. Ziel ist ein Pool auf media-studio.', '<b>enable recursiv = yes</b> einstellen, damit alle Platten dabei sind.', 'Bei <b>Include regular folders</b> den Ordner <b>/etc/pve</b> eintragen. Damit liegen die Einstellungen der VMs im selben Snap wie ihre Platten.', 'Liegen VMs auf mehreren Pools, für jeden Pool einen Job anlegen.']))
a(('p', 'Alternativ den Pool mit solchen Snaps umstecken und mit mediastudio-config, Punkt 5, importieren.'))
a(('h2', '10.2 VM importieren'))
a(('ol', ['mediastudio-config, <b>Punkt 18</b>. Beim ersten Mal mit Punkt 7 QEMU installieren (etwa 40 MB aus dem Internet).', 'Punkt 1: Snap wählen, der neueste steht oben. Danach zeigt die Liste alle VMs und ob ihre Platten vollständig sind.', 'VM-Nummer eingeben und die Art wählen:']))
a(('table', [('', 'Klon (Vorgabe)', 'Eigene Kopie'), ('Dauer', 'wenige Sekunden', 'je nach Größe'), ('Platz', 'fast keiner, nur Änderungen', 'wie das Original'), ('Pool', 'derselbe wie die Replikation', 'frei wählbar, zum Beispiel NVMe'), ('Abhängigkeit', 'der Snap der Replikation lässt sich nicht löschen, solange es den Klon gibt', 'keine'), ('Geeignet für', 'Sicherung prüfen, schneller Notfall', 'Dauerbetrieb')], [3.4, 6.8, 6.8]))
a(('p', 'Die Replikation läuft in beiden Fällen unverändert weiter. Aus einem Klon kann später ohne Kopieren eine unabhängige VM werden (10.6). Die importierten Platten und die VM-Datei liegen auf dem Pool unter <b>pool/vm</b>.'))
a(('img', 'vmimport', 'Eine VM aus einem Snap der Replikation importieren'))
a(('h2', '10.3 Starten: Test, verschoben oder kopiert?'))
a(('p', 'Vor dem Start wird gefragt, wie die VM ins Netz soll. Das verhindert doppelte Adressen:'))
a(('table', [('', 'Test (Vorgabe)', 'Verschoben', 'Kopiert'), ('Netz', 'eigenes NAT, Internet geht, kein Kontakt zum LAN', 'LAN', 'LAN'), ('MAC-Adresse und Kennung', 'gleich', 'gleich', 'neu'), ('IP per DHCP', 'intern', 'gleich wie vorher', 'neu'), ('Feste IP', 'stört nicht', 'gleich', '<b>doppelt</b>, in der VM ändern'), ('Original auf Proxmox', 'darf laufen', '<b>muss aus sein</b>', 'darf laufen')], [3.6, 4.6, 4.2, 4.6]))
a(('p', 'Bei <b>verschoben</b> wird vorher geprüft, ob das Original noch im Netz antwortet. Dann startet die VM nicht. Bei <b>kopiert</b> kann Windows eine neue Aktivierung verlangen, weil sich die Kennung ändert. Manche Linux-Systeme, vor allem Cloud-Images, binden ihre Netzeinstellung an die MAC-Adresse. Bei <b>kopiert</b> haben sie dann kein Netz, bis man das in der VM anpasst.'))
a(('note', '<b>Dieselbe VM nie auf beiden Seiten weiterbenutzen.</b> Änderungen auf media-studio gelangen nicht zurück zum Proxmox-Server. Nach einem Notfall muss klar sein, welcher Stand gilt.'))
a(('h2', '10.4 Bedienen'))
a(('table', [('Befehl', 'Funktion'), ('cs-vm list', 'alle importierten VMs mit Zustand'), ('cs-vm start 105', 'starten, fragt nach Test, verschoben oder kopiert'), ('cs-vm view 105', 'Bildschirm der VM in einem Fenster'), ('cs-vm stop 105', 'herunterfahren wie mit dem Ausschalter'), ('cs-vm kill 105', 'hart ausschalten, wenn die VM nicht mehr reagiert'), ('cs-vm auto 105', 'mit dem Rechner starten, an oder aus'), ('cs-vm promote 105', 'Klon endgültig übernehmen (10.6)'), ('cs-vm destroy 105', 'importierte VM löschen')], [5, 12]))
a(('p', 'Laufende VMs stehen auch im Statuskopf von mediastudio-config.'))
a(('img', 'vmmenu', 'Das Menü für virtuelle Maschinen'))
a(('p', '<b>destroy</b> löscht nur die importierten Platten und die VM-Datei auf media-studio, nach Eingabe der VM-Nummer. Replikation, Snaps und das Original auf Proxmox bleiben erhalten.'))
a(('h2', '10.5 Was anzupassen ist'))
a(('ul', ['<b>Pool und Speichernamen</b>: nichts. cs-vm findet die Platten selbst.', '<b>Arbeitsspeicher</b>: Reicht er nicht, startet die VM nicht. Zeile memory in /pool/vm/Nummer.conf verkleinern.', '<b>CDs und ISO-Dateien</b> liegen nicht in der Replikation. Bei Bedarf nach /pool/vm/iso kopieren.', '<b>Durchgereichte Karten</b> und USB-Geräte werden weggelassen.', '<b>Netz</b>: Ohne Brücke erreicht die VM das ganze LAN, nur nicht den eigenen Rechner. Soll sie auch dessen Freigaben benutzen, in Punkt 18 mit Punkt 8 die Brücke vmbr0 anlegen. Über WLAN ist nur die Art Test möglich.', '<b>Virtualisierung</b> (VT-x oder AMD-V) muss im BIOS des Rechners eingeschaltet sein.']))
a(('h2', '10.6 Endgültig umziehen'))
a(('p', 'Soll eine geklonte VM dauerhaft auf media-studio bleiben, macht <b>cs-vm promote</b> (Menü: endgültig übernehmen) sie sofort unabhängig, ohne Platten zu kopieren. Danach darf das Ziel der Replikation gelöscht werden.'))
a(('note', '<b>Damit endet meist die Replikation dieser VM.</b> Der importierte Snap und alle älteren wandern vom Replikationsziel zur VM. War er der neueste, fehlt dem nächsten inkrementellen Lauf die Basis, und der Job muss voll neu beginnen. cs-vm warnt in diesem Fall.'))
a(('h2', '10.7 Geprüft mit'))
a(('table', [('VM', 'Ergebnis'), ('Debian 12 (Cloud-Image), BIOS, DHCP', 'startet in allen drei Arten. Verschoben: dieselbe IP wie auf Proxmox. Kopiert: kein Netz, weil das Image an die MAC-Adresse gebunden ist'), ('Windows 11, UEFI mit Secure Boot, TPM 2.0', 'startet bis zur Anmeldung, von Proxmox 9.1. Kopiert: neue IP per DHCP')], [7.5, 9.5]))
a(('note', 'Die Lizenz eines Gastsystems kann vorschreiben, auf welcher Hardware oder auf wie vielen Rechnern es laufen darf. Das gilt auch für eine übernommene VM.'))

a(('h1', '11. Test in Proxmox'))
a(('p', 'In einer virtuellen Maschine lässt sich fast alles gefahrlos ausprobieren, ohne Stick und ohne eigenen Rechner. Alle Bilder in diesem Handbuch stammen aus einer solchen VM.'))
a(('table', [('Funktion', 'In einer Proxmox-VM'),
 ('Ersteinrichtung, napp-it cs, cs-team, SMB-Freigaben, Web-Apps', 'ja'),
 ('Installation auf Platte, Boot Environments, Klonen', 'ja, mit weiteren virtuellen Platten'),
 ('Proxmox-VMs importieren und starten (Kapitel 10)', 'ja, aber verschachtelt und deshalb langsamer; braucht den CPU-Typ host'),
 ('SMB Direct', 'nur mit durchgereichter Netzwerkkarte (11.3)'),
 ('FilmCraft', 'startet, ohne Grafikkarte aber nur zum Ansehen'),
 ('Echter USB-Stick', 'ja, durchreichen (11.2)')], [8.5, 8.5]))
a(('note', '<b>Importierte VMs hier nur in der Art Test starten.</b> Läuft media-studio auf demselben Proxmox-Server wie das Original, liegen beide im selben Netz.'))
a(('h2', '11.1 VM mit dem USB-Image anlegen'))
a(('p', 'Das Image nach /var/lib/vz/template/iso kopieren und auf dem Proxmox-Host ausführen. 113 ist die Nummer der VM, local-zfs der Speicher:'))
a(('code', 'qm create 113 --name media-studio --memory 8192 --cores 4 --cpu host --ostype l26 \\\n  --machine q35 --bios ovmf --efidisk0 local-zfs:1,efitype=4m,pre-enrolled-keys=0 \\\n  --scsihw virtio-scsi-single --net0 virtio,bridge=vmbr0 --vga virtio --agent 1\n\n# das USB-Image als Platte, vergrößert wie ein 16-GB-Stick\nqm set 113 --sata0 local-zfs:0,import-from=/var/lib/vz/template/iso/media-studio.usb\nqm resize 113 sata0 16G\nqm set 113 --boot order=sata0\n\n# zwei Platten für einen Test-Pool\nqm set 113 --scsi1 local-zfs:8,serial=zdata1 --scsi2 local-zfs:8,serial=zdata2\nqm start 113'))
a(('p', 'Danach in der Proxmox-Oberfläche die <b>Konsole</b> der VM öffnen. Wichtig ist <b>pre-enrolled-keys=0</b>, damit ist Secure Boot aus.'))
a(('h2', '11.2 Echten Stick durchreichen'))
a(('p', 'Steckt der geschriebene Stick im Proxmox-Host, kann die VM direkt von ihm starten. Hersteller- und Gerätenummer zeigt lsusb:'))
a(('code', 'lsusb                                     # z.B. ID 125f:312b A-DATA ... S102 Pro\nqm set 113 --usb0 host=125f:312b,usb3=1\nqm set 113 --boot order=usb0'))
a(('h2', '11.3 RDMA-Karte durchreichen'))
a(('p', 'Für einen Test mit SMB Direct bekommt die VM die ganze Karte. Sie darf ihre IOMMU-Gruppe nicht mit anderen Geräten teilen, sonst verliert der Host auch diese Geräte.'))
a(('code', "lspci -nn | grep -i ethernet\nfind /sys/kernel/iommu_groups/ -name '0000:06:00*'      # Gruppe prüfen\nqm set 113 --hostpci0 0000:06:00,pcie=1"))
a(('h2', '11.4 Testablauf'))
a(('ol', ['Starten, Ersteinrichtung durchlaufen, warten, bis mediastudio-config OpenZFS als bereit anzeigt.', 'In napp-it cs einen Mirror aus den beiden Testplatten anlegen.', 'In mediastudio-config, Punkt 6, eine Gastfreigabe anlegen und von einem anderen Rechner mit guest / guest öffnen.', 'Neu starten: Passwörter, Pool und Freigabe müssen noch da sein.', 'mediastudio-config, Punkt 11, auf einer dritten leeren Platte ausprobieren und davon starten.', 'mediastudio-config, Punkt 15, ausführen und erneut starten: Die Ersteinrichtung erscheint wieder, OpenZFS ist sofort bereit.']))
a(('h2', '11.5 Ergebnisse'))
a(('p', 'Gemessen am 27. und 28. Dezember 2026 auf Proxmox VE 9 mit Intel Core i7-6700, VM mit 4 Kernen und 8 GB RAM, ohne Grafikkarte:'))
a(('table', [('Test', 'Ergebnis'),
 ('Start vom USB-Image', 'UEFI und BIOS'),
 ('16-GB-Stick (ADATA S102 Pro) schreiben', '83 s mit 23 MB/s, Lesen mit 67 MB/s, Prüfsumme stimmt'),
 ('Vom echten Stick starten', 'Speicherbereich wächst beim ersten Start auf 13 GB'),
 ('OpenZFS einrichten, erster Start', '2,5 Minuten vom virtuellen Stick, 5 Minuten vom echten Stick bei ausgelastetem Server'),
 ('OpenZFS bei jedem weiteren Start', 'höchstens 1 s'),
 ('Installation ext4', '69 s, startet mit UEFI und BIOS'),
 ('Installation ZFS', '77 s, Wechsel des Boot Environments geprüft'),
 ('Installation auf USB mit ZFS', '63 s auf einen virtuellen Stick mit 12 GB'),
 ('Stick klonen', 'Live-Stick 38 s, ZFS-Stick 52 s, jeweils auf einen kleineren virtuellen Stick mit 8 GB'),
 ('Start bis zum Desktop, installiert', '21 s')], [8, 9]))

a(('h1', '12. Sicherheit'))
a(('ul', ['<b>Eigene Schlüssel je Stick</b>: Zertifikate, SSH-Schlüssel und Startpasswort entstehen beim ersten Start. Im Image sind keine enthalten.', '<b>SSH ist aus</b>, bis man es einschaltet. Der Live-Benutzer kann sich nie per SSH anmelden.', '<b>Am Gerät hat der Live-Benutzer alle Rechte.</b> Wer vor dem Rechner sitzt, kann alles ändern. Für einen frei zugänglichen Ort ist die Installation auf Festplatte mit eigenem Benutzer besser.', '<b>Den Stick wie einen Schlüssel behandeln</b>: Er enthält Passwörter und Zertifikate und ist nicht verschlüsselt.', '<b>Nur in geschützten Netzen betreiben.</b> napp-it cs und cs-team nicht direkt aus dem Internet erreichbar machen.']))
a(('table', [('Port', 'Dienst'), ('80, 443', 'napp-it cs und Web-Apps'), ('9004', 'cs-team'), ('445, 135, 137', 'SMB-Server von cs-team'), ('5445', 'SMB Direct mit iWARP-Karten'), ('45000', 'napp-it Backend, nur mit Schlüssel'), ('22', 'SSH, nur wenn eingeschaltet')], [4, 13]))

a(('h1', '13. Fehlersuche'))
a(('table', [('Problem', 'Lösung'),
 ('Der Stick startet nicht', 'Secure Boot ausschalten, anderen USB-Anschluss probieren, Image neu schreiben. Beim .iso in Rufus den DD-Modus wählen.'),
 ('Der Bildschirm bleibt schwarz', 'Im Bootmenü den Eintrag <b>basic graphics</b> wählen.'),
 ('OpenZFS wird nicht bereit', 'Protokoll ansehen: /var/log/cs-zfs-setup.log. Bei zu wenig Speicher mindestens 4 GB RAM verwenden.'),
 ('napp-it cs meldet ein falsches Passwort', 'mediastudio-config, Punkt 8, neues admin-Passwort setzen.'),
 ('Eine Freigabe erscheint nicht', 'Etwa 40 Sekunden warten. In cs-team unter Einstellungen > SMB prüfen, ob der SMB-Server läuft.'),
 ('Gastzugriff wird abgelehnt', 'admin-Passwort mit mediastudio-config setzen (schaltet das Konto guest ein). Windows 11 erlaubt Gastzugriffe nur nach Freigabe, dann mit guest / guest anmelden.'),
 ('SMB Direct wird nicht benutzt', 'mediastudio-config, Punkt 7. Am Client Signierung und Verschlüsselung ausschalten (cs-team Handbuch 20.8).'),
 ('Der Stick zeigt 0 Byte', 'Der Controller des Sticks ist defekt, anderen Stick verwenden.')], [5.5, 11.5]))

a(('h1', '14. Lizenzen und Stand'))
a(('p', 'napp-it media-studio ist eine Zusammenstellung freier Software: Debian (verschiedene freie Lizenzen, Firmware unverändert weitergegeben), OpenZFS (CDDL, als Quelltext), cs-team (BSD 2-Clause), Goose (Apache 2.0, unverändertes Original), ZFSBootMenu (MIT) und Ollama (MIT), diese beiden werden nur bei Bedarf geladen, ArtCraft Launcher und Web-Apps (MIT oder Apache 2.0, unveränderte Originale; Name und Logo gehören ArtCraft). Proxmox ist eine eingetragene Marke der Proxmox Server Solutions GmbH, mit der dieses Projekt nicht verbunden ist. Für napp-it cs gelten die Bedingungen in dessen Menü About (kostenlos für einen einzelnen Rechner, privat auch für einen Cluster mit bis zu drei Rechnern).'))
a(('p', '<b>Eigene Teile:</b> Die Skripte, die Statusseite und dieses Handbuch stehen unter der Lizenz BSD 2-Clause. Sie gilt nicht für die mitgelieferten Programme.'))
a(('p', '<b>Quellcode:</b> Die Quellpakete der Debian-Programme im Image liegen im selben GitHub-Release neben dem Image (media-studio-Version-sources-1.tar und folgende), in genau den Versionen des Images. Die Datei media-studio-Version.packages.txt nennt zu jedem Paket die Quelle.'))
a(('p', '<b>Versionen:</b> 0.1 release candidate. Die Nummer steht im Dateinamen, im Startmenü und oben in mediastudio-config.'))
a(('p', '<b>Stand:</b> erster release candidate.'))
