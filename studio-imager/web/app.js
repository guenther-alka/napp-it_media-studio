'use strict';
const key = location.hash.slice(1);
const $ = id => document.getElementById(id);
let info = {}, tab = '', disks = [], timer = 0, zfsTimer = 0;
const st = { kind: 'backup', target: 'disk', sel: new Set(), file: '', image: '', user: 'admin', p1: '', p2: '', auto: false };
const t = (d, e) => info.de ? d : e;

async function api(path, body) {
  const r = await fetch('/api/' + path, { method: body ? 'POST' : 'GET', headers: { 'X-Key': key }, body: body && JSON.stringify(body) });
  const j = await r.json().catch(() => ({ error: r.statusText }));
  if (!r.ok) throw new Error(j.error);
  return j;
}

// el('div', {class: 'x', onclick: f}, child, 'text'): text is never read as HTML
function el(tag, attr, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attr || {})) {
    if (k.startsWith('on')) e[k] = v;
    else if (v === true) e.setAttribute(k, '');
    else if (v !== false && v != null) e.setAttribute(k, v);
  }
  e.append(...kids.filter(x => x != null && x !== false));
  return e;
}
const card = (title, ...kids) => el('section', {}, el('h2', {}, title), ...kids);
const hint = s => el('p', { class: 'hint' }, s);

function options(name, value, list, set) {
  return el('div', { class: 'opts', role: 'radiogroup' }, ...list.filter(Boolean).map(([v, title, text, off]) =>
    el('label', { class: 'opt' }, el('input', { type: 'radio', name, value: v, checked: v === value, disabled: off, onchange: () => { set(v); draw(); } }), el('span', {}, el('b', {}, title), el('small', {}, text)))));
}

function diskList(max) {
  const box = el('div', { class: 'disks' });
  for (const d of disks) {
    box.append(el('label', { class: 'opt' },
      el('input', { type: max > 1 ? 'checkbox' : 'radio', name: 'disk', checked: st.sel.has(d.id), onchange: e => {
        if (max === 1) st.sel.clear();
        if (e.target.checked) st.sel.add(d.id); else st.sel.delete(d.id);
        draw();
      } }),
      el('span', {}, el('b', {}, d.name + '  ' + (d.model || '')), el('small', {}, [d.usb ? 'USB' : t('eingebaut', 'internal'), d.serial, d.used && t('enthält: ', 'contains: ') + d.used].filter(Boolean).join(' · '))),
      el('span', { class: 'cap' }, d.size)));
  }
  if (!disks.length) box.append(hint(t('Kein zulässiger Datenträger gefunden. Stick einstecken oder Pool der Platte vorher exportieren.', 'No allowed disk found. Plug in a stick, or export the pool of the disk first.')));
  box.append(el('div', { class: 'row' }, el('button', { type: 'button', onclick: load }, t('Neu suchen', 'Search again'))));
  return box;
}

const KEYBOARDS = [['de', 'Deutsch', 'German'], ['at', 'Österreich', 'Austrian'], ['ch', 'Schweiz', 'Swiss'], ['us', 'US-Englisch', 'US English'], ['gb', 'Britisch', 'British'], ['fr', 'Französisch', 'French'], ['it', 'Italienisch', 'Italian'], ['es', 'Spanisch', 'Spanish'], ['nl', 'Niederländisch', 'Dutch'], ['pl', 'Polnisch', 'Polish'], ['cz', 'Tschechisch', 'Czech'], ['dk', 'Dänisch', 'Danish'], ['se', 'Schwedisch', 'Swedish'], ['no', 'Norwegisch', 'Norwegian'], ['fi', 'Finnisch', 'Finnish'], ['pt', 'Portugiesisch', 'Portuguese']];
// keyboard of the live system and of the installation; a password typed before belongs to the old one
function keyboardSelect() {
  const l = KEYBOARDS.some(k => k[0] === info.kbd) || !info.kbd ? KEYBOARDS : [[info.kbd, info.kbd, info.kbd], ...KEYBOARDS];
  return el('label', { class: 'kbd' }, t('Tastatur', 'Keyboard'), el('select', { onchange: async e => {
    const v = e.target.value; try { await api('keyboard', { layout: v }); info.kbd = v; st.p1 = st.p2 = ''; } catch (x) { tell(x.message); } draw();
  } }, ...l.map(([v, d, n]) => el('option', { value: v, selected: v === info.kbd }, t(d, n)))));
}

function fileRow(value, set, save, name) {
  const i = el('input', { type: 'text', value, spellcheck: 'false', 'aria-label': t('Datei', 'File'), oninput: e => set(e.target.value.trim()) });
  return el('div', { class: 'row' }, i, el('button', { type: 'button', onclick: () => pick(save, name, f => { set(f); draw(); }) }, t('Auswählen ...', 'Choose ...')));
}

const stamp = () => new Date(Date.now() - new Date().getTimezoneOffset() * 6e4).toISOString().slice(0, 10);

// progress of the OpenZFS module, its time depends on the computer
function zfsText() {
  const m = Math.ceil(info.zfsLeft / 60), p = info.zfsPct || 0;
  return info.zfs !== 'build' || !p ? '' : p + ' %' + (info.zfsLeft < 0 ? '' : ', ' + (m <= 1 ? t('noch etwa eine Minute', 'about one minute left') : t('noch etwa ' + m + ' Minuten', 'about ' + m + ' minutes left')));
}
function zfsShow() { if ($('zfsPct')) { $('zfsPct').textContent = zfsText(); $('zfsBar').style.width = (info.zfs === 'build' ? info.zfsPct || 0 : 100) + '%'; } }
// waits for OpenZFS without drawing the page again, so that typing is not disturbed
function waitZfs() {
  clearTimeout(zfsTimer);
  zfsTimer = setTimeout(async () => {
    let x = info.zfs; try { const n = await api('info'); x = n.zfs; info.zfsPct = n.zfsPct; info.zfsLeft = n.zfsLeft; } catch { }
    if (x === info.zfs) { zfsShow(); waitZfs(); return; }
    info.zfs = x; if (tab === 'make' && !$('main').hidden) draw();
  }, 3000);
}

function drawMake() {
  const live = info.live, img = st.target === 'file', user = live && st.kind !== 'master', max = 2;
  const r = [
    card(t('1. Was soll entstehen?', '1. What do you want to make?'), options('kind', st.kind, [
      live ? ['backup', t('Installation', 'Installation'), t('Dieses System mit allem, was jetzt eingerichtet ist, und einem eigenen Benutzer.', 'This system with everything that is set up now, and with your own user.')]
        : ['backup', 'Backup', t('Alles bleibt: Programme, Einstellungen, Benutzer, Passwörter, Daten. Auch zum Umzug auf eine andere Platte.', 'Everything stays: programs, settings, users, passwords, data. Also for moving to another disk.')],
      ['master', 'Master', t('Programme und Updates bleiben. Passwörter, Schlüssel, Benutzer und Daten sind weg, der erste Start fragt neu. Für mehrere Rechner im eigenen Haus.', 'Programs and updates stay. Passwords, keys, users and data are gone, the first start asks again. For several computers in your own house.')],
    ], v => st.kind = v)),
    card(t('2. Wohin?', '2. Where to?'), hint(t('Immer ZFS mit Bootmenü: komprimiert, mit Boot Environments, startet auf jedem PC (UEFI und BIOS).', 'Always ZFS with a boot menu: compressed, with boot environments, starts on every PC (UEFI and BIOS).')), options('target', st.target, [
      ['disk', t('Platte, SSD oder USB-Stick', 'Disk, SSD or USB stick'), t('Angezeigt werden nur freie Datenträger. Zwei ergeben einen Mirror.', 'Only free disks are shown. Two make a mirror.')],
      ['file', t('Image-Datei', 'Image file'), t('So klein wie möglich, wächst beim ersten Start auf die Größe des Datenträgers.', 'As small as possible, grows to the size of the disk at the first start.')],
    ], v => st.target = v), el('div', { class: 'row' }), img
      ? fileRow(st.file, v => st.file = v, true, 'media-studio-' + st.kind + '-' + stamp() + '.img.gz')
      : diskList(max),
    (img || st.sel.size < 2) && el('label', { class: 'check' }, el('input', { type: 'checkbox', checked: st.copies, onchange: e => st.copies = e.target.checked }), t('Alles doppelt speichern (copies=2): repariert einzelne defekte Sektoren, braucht doppelt Platz', 'Store everything twice (copies=2): repairs single bad sectors, needs twice the space'))),
  ];
  let name, p1, p2, auto;
  if (user) r.push(card(t('3. Benutzer und Passwort', '3. User and password'), hint(t('Ein Passwort für alles: Desktop, SSH, napp-it cs und cs-team. Mit einem anderen Namen gilt es nur für Debian.', 'One password for everything: desktop, SSH, napp-it cs and cs-team. With another name it is only valid for Debian.')), hint(t('In Debian ist admin ein normaler Benutzer, kein root. Für direkten root-Zugriff per SSH (PuTTY, WinSCP) gibt es root; sein Passwort fragt der erste Start.', 'In Debian admin is an ordinary user, not root. For direct root access over SSH (PuTTY, WinSCP) there is root; the first start asks for its password.')), info.kbd ? keyboardSelect() : '', el('div', { class: 'fields' },
    el('label', {}, t('Name (kleine Buchstaben)', 'Name (small letters)'), name = el('input', { type: 'text', autocomplete: 'off', spellcheck: 'false', value: st.user, oninput: e => st.user = e.target.value })),
    el('label', {}, t('Passwort (ab 8 Zeichen)', 'Password (8 characters or more)'), p1 = el('input', { type: 'password', autocomplete: 'new-password', oninput: e => st.p1 = e.target.value })),
    el('label', {}, t('Wiederholen', 'Repeat'), p2 = el('input', { type: 'password', autocomplete: 'new-password', oninput: e => st.p2 = e.target.value }))),
    el('label', { class: 'check' }, auto = el('input', { type: 'checkbox', checked: st.auto, onchange: e => st.auto = e.target.checked }), t('Beim Start automatisch anmelden', 'Sign in automatically at the start'))));
  if (user) { p1.value = st.p1; p2.value = st.p2; }
  const wait = info.zfs !== 'ok';
  if (wait) {
    const stop = info.zfs === 'error' || info.zfs === 'secureboot';
    r.push(card('OpenZFS', el('p', { class: 'warn' }, stop ? t('OpenZFS ist nicht bereit. Bitte im BIOS/UEFI Secure Boot ausschalten und neu starten.', 'OpenZFS is not ready. Please switch off Secure Boot in the BIOS/UEFI and restart.') : t('OpenZFS wird gerade für diesen Kernel eingerichtet, das dauert beim ersten Start einige Minuten, mit 2 Kernen auch länger. Alles kann schon ausgefüllt werden, danach geht es mit „Weiter“ los.', 'OpenZFS is being set up for this kernel, this takes some minutes at the first start, with 2 cores also longer. You can fill in everything now, then go on with “Continue”.')),
      stop ? '' : el('div', { class: 'bar' }, el('div', { id: 'zfsBar', class: 'fill' })), stop ? '' : el('p', { id: 'zfsPct', class: 'hint' })));
    if (!stop) { waitZfs(); setTimeout(zfsShow); }
  }
  const ok = !wait && (img ? st.file : st.sel.size > 0 && st.sel.size <= max);
  r.push(el('div', { class: 'row end' }, el('button', { type: 'button', class: 'go', disabled: !ok, onclick: () => {
    const q = { action: 'make', kind: st.kind, copies: !!st.copies && (img || st.sel.size < 2) };
    if (user) {
      if (!/^[a-z][a-z0-9_-]{0,30}$/.test(name.value)) return tell(t('Benutzername: kleine Buchstaben und Ziffern, bitte ohne Leerzeichen.', 'User name: small letters and digits, no spaces please.'), name);
      if (p1.value.length < 8) return tell(t('Passwort: bitte mindestens 8 Zeichen.', 'Password: please use at least 8 characters.'), p1);
      if (p1.value !== p2.value) return tell(t('Die beiden Passwörter sind verschieden.', 'The two passwords differ.'), p2);
      Object.assign(q, { user: name.value, password: p1.value, autologin: auto.checked });
    }
    if (img) start(Object.assign(q, { file: st.file })); else confirmDisks(q);
  } }, t('Weiter', 'Continue'))));
  return r;
}

function drawWrite() {
  return [
    card(t('1. Image', '1. Image'), fileRow(st.image, v => st.image = v, false), el('div', { class: 'row' }, el('button', { type: 'button', onclick: () => pick('dir', '', d => start({ action: 'download', dir: d })) }, t('Neuestes media-studio Image laden ...', 'Load the newest media-studio image ...')), hint('.iso  .img  .img.gz'))),
    card(info.studio ? t('2. USB-Stick oder freie Platte', '2. USB stick or free disk') : t('2. USB-Sticks oder USB-Platten', '2. USB sticks or USB disks'), hint(t('Mehrere werden gleichzeitig beschrieben und danach geprüft.', 'Several are written at the same time and checked afterwards.') + (info.studio ? t(' So kommt auch ein Backup-Image auf eine neue eingebaute Platte.', ' This also restores a backup image to a new built-in disk.') : '')), diskList(99)),
    el('div', { class: 'row end' }, el('button', { type: 'button', class: 'go', disabled: !st.sel.size, onclick: () => st.image ? confirmDisks({ action: 'write', file: st.image }) : tell(t('Bitte zuerst ein Image auswählen.', 'Please choose an image first.')) }, t('Weiter', 'Continue'))),
  ];
}

function drawSave() {
  return [
    card(t('1. Eingesteckter Stick', '1. Plugged in stick'), diskList(1)),
    card(t('2. Image-Datei', '2. Image file'), fileRow(st.file, v => st.file = v, true, 'stick-' + stamp() + '.img.gz'), hint(t('1:1 mit allen Passwörtern und Daten. Der Stick, auf den es geschrieben wird, muss mindestens gleich groß sein. Für einen kleineren: davon starten und dort „Dieses System kopieren“.', '1:1 with all passwords and data. The stick it is written to has to be at least as large. For a smaller one: start from the stick and use “Copy this system” there.'))),
    el('div', { class: 'row end' }, el('button', { type: 'button', class: 'go', disabled: !st.sel.size, onclick: () => st.file ? start({ action: 'save', file: st.file, disks: [...st.sel] }) : tell(t('Bitte eine Datei angeben.', 'Please enter a file.')) }, t('Image erstellen', 'Make the image'))),
  ];
}

const tabs = () => [
  info.studio && ['make', info.live ? t('Installieren', 'Install') : t('Dieses System kopieren', 'Copy this system'), drawMake],
  ['write', t('Image auf Stick schreiben', 'Write an image to a stick'), drawWrite],
  ['save', t('Image von einem Stick', 'Image of a stick'), drawSave],
].filter(Boolean);

function draw() {
  $('tabs').replaceChildren(...tabs().map(([id, name]) => el('button', { type: 'button', role: 'tab', 'aria-selected': String(id === tab), onclick: () => { tab = id; st.sel.clear(); st.file = ''; load(); } }, name)));
  const keep = document.scrollingElement.scrollTop;
  $('main').replaceChildren(...tabs().find(x => x[0] === tab)[2]());
  document.scrollingElement.scrollTop = keep;
}

async function load() {
  try { disks = await api('disks' + (tab === 'save' ? '' : '?' + tab + '=1')); }
  catch (e) { disks = []; tell(e.message); }
  for (const id of st.sel) if (!disks.some(d => d.id === id)) st.sel.delete(id);
  draw();
}

// --- dialogs
function dialog(title, body, yes, act, danger) {
  $('askTitle').textContent = title; $('askBody').replaceChildren(...body); $('askErr').textContent = '';
  const b = $('askYes'); b.hidden = !yes; b.textContent = yes || ''; b.className = 'go' + (danger ? ' danger' : ''); b.disabled = false;
  b.onclick = async () => { b.disabled = true; try { if (await act() !== false) $('ask').close(); } catch (e) { $('askErr').textContent = e.message; } b.disabled = false; };
  $('askNo').textContent = yes ? t('Abbrechen', 'Cancel') : 'OK'; $('askNo').onclick = () => $('ask').close();
  if (!$('ask').open) $('ask').showModal();
}
const tell = (s, focus) => { dialog(t('Hinweis', 'Note'), [el('p', {}, s)]); $('ask').onclose = () => { focus?.focus(); $('ask').onclose = null; }; };

function confirmDisks(q) {
  const l = disks.filter(d => st.sel.has(d.id)), names = l.map(d => d.name).join(' ');
  const i = el('input', { type: 'text', autocomplete: 'off', spellcheck: 'false', 'aria-label': names });
  dialog(t('Alle Daten auf diesen Datenträgern werden gelöscht', 'All data on these disks will be deleted'), [
    ...l.map(d => el('p', {}, el('b', {}, d.name), ' ' + [d.size, d.model, d.serial, d.used].filter(Boolean).join(' · '))),
    el('p', {}, t('Zum Bestätigen eingeben: ', 'Type to confirm: '), el('b', {}, names)), i,
  ], t('Löschen und starten', 'Delete and start'), () => start(Object.assign(q, { disks: l.map(d => d.id), confirm: i.value })), true);
  i.focus();
}

async function pick(mode, name, done) {
  let dir = '';
  const n = mode === true && el('input', { type: 'text', value: name, spellcheck: 'false', 'aria-label': t('Dateiname', 'File name') });
  const show = async d => {
    const r = await api('files?dir=' + encodeURIComponent(d)); dir = r.dir;
    const full = x => (r.dir.endsWith(r.sep) ? r.dir : r.dir + r.sep) + x;
    const list = el('div', { class: 'list' }, r.parent !== r.dir && el('button', { type: 'button', onclick: () => go(r.parent) }, '..'),
      ...r.entries.map(e => el('button', { type: 'button', onclick: () => e.dir ? go(full(e.name)) : mode ? (n && (n.value = e.name)) : (done(full(e.name)), $('ask').close()) }, (e.dir ? '📁 ' : '') + e.name, el('small', {}, e.size))),
      !r.entries.length && el('p', { class: 'hint' }, t('Keine Ordner oder Images hier.', 'No folders or images here.')));
    $('askBody').replaceChildren(el('div', { class: 'row' }, ...r.roots.map(x => el('button', { type: 'button', onclick: () => go(x) }, x))), el('p', {}, r.dir), list, ...(n ? [n] : []));
    $('askErr').textContent = '';
  };
  const go = d => show(d).catch(e => { $('askErr').textContent = e.message; });
  dialog(mode ? t('Ordner wählen', 'Choose a folder') : t('Image wählen', 'Choose an image'), [], mode ? t('Übernehmen', 'Use it') : '', () => {
    if (mode === 'dir') { $('ask').close(); done(dir); return; }
    let f = n.value.trim(); if (!f) return false;
    if (!/\.img\.gz$/i.test(f)) f = f.replace(/\.(img|gz)$/i, '') + '.img.gz';
    done(dir.replace(/[\\/]$/, '') + (info.dir.includes('\\') ? '\\' : '/') + f);
  });
  go(((mode ? st.file : st.image).match(/^(.*)[\\/]/) || [])[1] || '');
}

// --- job
async function start(q) {
  try { await api('start', q); } catch (e) { if ($('ask').open) throw e; tell(e.message); return; }
  poll();
}
async function poll() {
  clearTimeout(timer);
  let j; try { j = await api('job'); } catch { $('jobLine').textContent = t('Das Programm antwortet nicht mehr.', 'The program does not answer any more.'); return; }
  if (!j.title) return;
  $('main').hidden = $('tabs').hidden = true; $('job').hidden = false;
  $('jobTitle').textContent = j.title + (j.done ? ' – ' + t('fertig', 'done') : '');
  const f = $('fill'); f.className = j.error ? 'bad' : j.done ? 'ok' : j.percent < 0 ? 'wait' : ''; f.style.width = j.error || j.done ? '100%' : j.percent < 0 ? '' : j.percent + '%';
  $('jobLine').textContent = j.error || j.line; $('jobLine').className = j.error ? 'err' : '';
  const p = $('log'), end = p.scrollTop + p.clientHeight >= p.scrollHeight - 8; p.textContent = (j.log || []).join('\n'); if (end) p.scrollTop = p.scrollHeight;
  const last = j.done && !!j.restart;   // installed from the live system: the only way on is the restart
  $('stop').hidden = !j.running; $('back').hidden = j.running || last; $('restart').hidden = !last; $('log').hidden = last;
  if (last) {
    $('jobTitle').textContent = t('Installation fertig', 'Installation finished');
    $('jobLine').textContent = [st.kind !== 'master' && t('Nach dem Neustart mit „' + st.user + '“ und dem eben gewählten Passwort anmelden.', 'After the restart sign in with “' + st.user + '” and the password you have just chosen.'),
      j.restart === 'cd' ? t('Die CD wird dabei ausgeworfen.', 'The CD is ejected by this.') : t('Den USB-Stick abziehen, sobald der Bildschirm schwarz wird.', 'Remove the USB stick as soon as the screen turns black.')].filter(Boolean).join(' ');
    $('restart').focus();
  }
  if (j.running) timer = setTimeout(poll, 700);
}

(async () => {
  try { info = await api('info'); } catch { document.body.textContent = 'studio-imager: open it with its icon'; return; }
  document.documentElement.lang = info.de ? 'de' : 'en'; $('ver').textContent = info.version;
  $('stop').textContent = t('Abbrechen', 'Stop'); $('back').textContent = t('Zurück', 'Back'); $('restart').textContent = t('Jetzt neu starten', 'Restart now');
  $('restart').onclick = async () => { $('restart').disabled = true; $('jobLine').textContent = t('Der Rechner startet neu ...', 'The computer restarts ...'); try { await api('restart', {}); } catch (e) { $('restart').disabled = false; tell(e.message); } };
  $('stop').onclick = () => dialog(t('Wirklich abbrechen?', 'Really stop?'), [el('p', {}, t('Ein angefangener Datenträger startet dann nicht und muss neu beschrieben werden.', 'A disk that is not finished does not start and has to be written again.'))], t('Aufgabe abbrechen', 'Stop the job'), () => api('stop', {}), true);
  $('back').onclick = () => { $('job').hidden = true; $('main').hidden = $('tabs').hidden = false; st.sel.clear(); load(); };
  tab = tabs()[0][0]; await load(); poll();
})();
