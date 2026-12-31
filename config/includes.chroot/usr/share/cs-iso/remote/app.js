'use strict';
const key = location.hash.slice(1), $ = id => document.getElementById(id);
let S = null, J = null, busy = '', shown = '', seen = true;
const t = (d, e) => S && S.de ? d : e;
async function api(p, body) {
  const r = await fetch('/api/' + p, { method: body ? 'POST' : 'GET', headers: { 'X-Key': key }, body: body && JSON.stringify(body) });
  const j = await r.json().catch(() => ({ error: r.statusText }));
  if (!r.ok) throw new Error(j.error || r.statusText);
  return j;
}
function el(tag, attr, ...kids) {   // text is never read as HTML
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attr || {})) {
    if (k.startsWith('on')) e[k] = v;
    else if (v === true) e.setAttribute(k, '');
    else if (v !== false && v != null) e.setAttribute(k, v);
  }
  e.append(...kids.filter(x => x != null && x !== false));
  return e;
}
const btn = (text, f, cls, off) => el('button', { type: 'button', class: cls, disabled: off, onclick: f }, text);
function message(s, err) { const m = $('msg'); m.textContent = s || ''; m.hidden = !s; m.className = err ? 'err' : ''; }
async function act(id, p, body) {
  busy = id; message(''); draw();
  try { await api(p, body); } catch (e) { message(e.message, true); }
  busy = ''; await load();
}
const line = (a, b) => [el('span', {}, a), el('span', {}, b)];
function card(id, name, use, text, more) {
  const x = S[id], c = el('article', { id: 'a-' + id }, el('img', { src: id + '.svg', alt: '' }), el('h3', {}, name), el('div', {}, el('p', {}, el('b', { class: 'use' }, use), text)));
  if (id === 'sunshine' && !x.installed) c.append(btn(t('Installieren', 'Install'), () => { message(''); api('start', { action: 'install', id }).then(() => { seen = false; job(); }).catch(e => message(e.message, true)); }, 'go', !!busy || !!(J && J.running)));
  else c.append(el('button', { type: 'button', role: 'switch', class: 'sw' + (busy === id ? ' busy' : ''), 'aria-checked': String(x.on), 'aria-label': name, disabled: !!busy, onclick: () => toggle(id) }));
  if (J && J.running && id === 'sunshine') c.append(el('div', { class: 'job', 'aria-live': 'polite' }, el('div', { class: 'bar' }, el('div', { id: 'fill' })), el('small', { id: 'line' })));
  else if (x.on) c.append(el('div', { class: 'more' }, ...more()));
  return c;
}
function web() {
  const w = S.web, u = 'https://' + S.host, on = w.team || w.napp, c = el('article', { id: 'a-web' }, el('img', { src: 'web.svg', alt: '' }), el('h3', {}, 'Browser'),
    el('div', {}, el('p', {}, el('b', { class: 'use' }, t('Dateien, Büro-Apps und Speicher, von jedem Gerät', 'Files, office apps and storage, from every device')), t('Auf dem Laptop ist nichts zu installieren. Die ArtCraft-Web-Apps liefert cs-team, sie laufen im Browser des Laptops.', 'Nothing to install on the laptop. cs-team delivers the ArtCraft web apps, they run in the browser of the laptop.'))),
    el('span', { class: 'state' + (on ? ' on' : '') }, on ? t('An', 'On') : t('Aus', 'Off')));
  if (!on) return c;
  c.append(el('div', { class: 'more' }, ...[
    ...(w.team ? line('cs-team', el('code', {}, u + ':9004/')) : []),
    ...(w.team ? line(t('ArtCraft-Web-Apps', 'ArtCraft web apps'), w.apps.length ? w.apps.map(a => a.name).join(', ') : t('noch nicht geladen: mediastudio-config, Punkt 15', 'not loaded yet: mediastudio-config, item 15')) : []),
    ...(w.team && w.apps.length ? line(t('Direkt öffnen, Beispiel', 'Open directly, example'), el('code', {}, u + w.port + '/webcraft/' + (w.apps.find(a => a.id === 'wordcraft') || w.apps[0]).id + '/')) : []),
    ...(w.napp ? line('napp-it cs', el('code', {}, u + '/')) : [])]));
  return c;
}
const links = n => n === 1 ? t('1 offene Verbindung', '1 open connection') : n + t(' offene Verbindungen', ' open connections');
function ask(title, text, yes) {
  return new Promise(done => {
    $('askTitle').textContent = title; $('askText').textContent = text; $('askNo').textContent = t('Abbrechen', 'Cancel'); $('askYes').textContent = yes;
    const d = $('ask'); let r = false; $('askNo').onclick = () => d.close(); $('askYes').onclick = () => { r = true; d.close(); }; d.onclose = () => done(r); d.showModal();
  });
}
async function toggle(id) {
  const x = S[id];
  if (id === 'team' && x.on && !await ask(t('cs-team ausschalten?', 'Switch off cs-team?'), (x.links ? t('SMB: ', 'SMB: ') + links(x.links) + t('. Bitte dort erst speichern und die Projekte schließen. ', '. Please save there first and close the projects. ') : '') + t('Bis zum Einschalten gibt es keine SMB-Freigaben, keine Web-Apps und keinen LDAP-Server, auch nach einem Neustart.', 'Until you switch it on again there are no SMB shares, no web apps and no LDAP server, also after a restart.'), t('Ausschalten', 'Switch off'))) return;
  act(id, 'switch', { id, on: !x.on, root: x.root });
}
const root = id => el('label', { class: 'check wide' }, el('input', { type: 'checkbox', checked: S[id].root, disabled: !!busy, onchange: e => act(id, 'switch', { id, on: true, root: e.target.checked }) }), t('Auch root darf sich anmelden', 'root may sign in too'));
const pass = () => S.password ? t('siehe oben', 'see above') : t('das Passwort dieses Benutzers', 'the password of this user');
function sunshine() {
  const s = S.sunshine, r = [...line(t('In Moonlight wählen', 'Choose in Moonlight'), el('code', {}, S.name)), ...line(t('oder Adresse', 'or address'), el('code', {}, S.host))];
  if (!s.own) return [...r, el('div', { class: 'row wide' }, el('b', {}, t('Geräte werden auf der Seite von Sunshine zugelassen.', 'Devices are admitted on the page of Sunshine.')), btn(t('Öffnen', 'Open'), () => api('page', {})))];
  for (const q of s.pending) {
    const i = el('input', { class: 'pin', inputmode: 'numeric', maxlength: 4, placeholder: 'PIN', 'aria-label': 'PIN', id: 'pin-' + q.id }), go = () => act('', 'pair', { id: q.id, pin: i.value.trim(), name: q.name });
    i.onkeydown = e => { if (e.key === 'Enter') go(); };
    r.push(el('div', { class: 'row wide' }, el('b', {}, t('Zulassen: ', 'Admit: ') + (q.name || q.address), ' ', el('small', {}, q.address)), i, btn(t('Zulassen', 'Admit'), go, 'go')));
  }
  if (!s.pending.length) r.push(el('small', { class: 'wide' }, t('Neues Gerät: in Moonlight diesen Rechner wählen. Danach erscheint hier das Feld für die PIN.', 'New device: choose this computer in Moonlight. Then the field for the PIN appears here.')));
  for (const c of s.clients) r.push(el('div', { class: 'row wide' }, el('b', {}, c.name), btn(t('Entfernen', 'Remove'), () => act('', 'unpair', { id: c.id }), 'quiet')));
  return r;
}
function draw() {
  document.documentElement.lang = S.de ? 'de' : 'en';
  $('sub').textContent = t('Diesen Rechner von einem anderen aus bedienen. Nur im eigenen Netz oder über VPN einschalten, nie direkt ins Internet.', 'Use this computer from another one. Switch it on only in your own network or over VPN, never directly to the internet.');
  const ip = S.host;
  $('main').replaceChildren(...[
    S.password && el('div', { class: 'pw' }, el('span', {}, t('Passwort für ', 'Password for ') + S.user, el('br'), el('small', {}, t('Live-System, gilt bis zum Ausschalten', 'Live system, valid until power off'))), el('code', { id: 'pw' }, S.password)),
    web(),
    card('team', 'cs-team', t('SMB-Freigaben, Dateien, Kalender und Web-Apps', 'SMB shares, files, calendar and web apps'), t('Der Schalter gilt auch für den SMB-Server. SMB allein: cs-team > Einstellungen > SMB.', 'The switch includes the SMB server. SMB alone: cs-team > Settings > SMB.'),
      () => [...line(t('SMB-Server', 'SMB server'), S.team.smb ? t('An, ', 'On, ') + links(S.team.links) : t('Aus', 'Off')), ...(S.team.smb ? line(t('Im Explorer', 'In the Explorer'), el('code', {}, '\\\\' + ip)) : [])]),
    card('ssh', 'SSH', t('Verwalten im Terminal, Dateien kopieren', 'Administration in the terminal, copying files'), t('Für PuTTY, WinSCP oder das Terminal.', 'For PuTTY, WinSCP or the terminal.'), () => [...line(t('Befehl', 'Command'), el('code', {}, 'ssh ' + S.user + '@' + ip)), ...line(t('Passwort', 'Password'), pass()), root('ssh')]),
    card('rdp', t('Remotedesktop', 'Remote desktop'), t('Verwalten mit Desktop, vom Windows-Laptop', 'Administration with a desktop, from a Windows laptop'), t('Öffnet einen eigenen Desktop, der Bildschirm hier bleibt frei. In Windows ist die App schon dabei.', 'Opens a desktop of its own, the screen here stays free. Windows has the app already.'), () => [...line('Computer', el('code', {}, ip)), ...line(t('Benutzer', 'User'), el('code', {}, S.user)), ...line(t('Passwort', 'Password'), pass()), root('rdp')]),
    card('sunshine', 'Sunshine', t('Bild, Video und Ton bearbeiten', 'Editing pictures, video and sound'), t('Überträgt diesen Bildschirm flüssig mit Ton. Auf dem Laptop läuft dazu die kostenlose App Moonlight.', 'Sends this screen smoothly with sound. The free app Moonlight runs on the laptop.'), sunshine)].filter(Boolean));
  progress();
}
function progress() {
  const f = $('fill'); if (!f || !J) return;
  f.className = J.percent < 0 ? 'wait' : ''; f.style.width = J.percent >= 0 ? J.percent + '%' : '';
  $('line').textContent = J.title + (J.line ? '  \u00b7  ' + J.line : '');
}
async function load() { if (busy) return; const s = await api('list'); if (busy) return; S = s; const n = JSON.stringify(s); if (n !== shown || !busy) { const p = document.activeElement, id = p && p.id, v = p && p.value; if (n === shown && id && id.startsWith('pin-')) return; shown = n; draw(); if (id && id.startsWith('pin-') && $(id)) { $(id).value = v; $(id).focus(); } } }
async function job() {
  try {
    const was = J && J.running; J = await api('job');
    if (J.running && !was) draw(); else if (J.running) progress();
    else if (!seen) { seen = true; await load(); draw(); if (!J.done) message(J.error, true); }
  } catch (e) { /* asks again */ }
  if (J && J.running) setTimeout(job, 700);
}
load().then(job).catch(e => message(e.message, true));
setInterval(() => { if (!(J && J.running)) { const o = shown; api('list').then(s => { if (!busy && JSON.stringify(s) !== o) load(); }).catch(() => {}); } }, 2500);
