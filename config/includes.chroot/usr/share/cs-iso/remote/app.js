'use strict';
const key = location.hash.slice(1), $ = id => document.getElementById(id);
let S = null, J = null, busy = '', shown = '', seen = true, edit = null;   // edit: service whose addresses are being entered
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
  else if (x.on) c.append(...closed(id), el('div', { class: 'more' }, ...more()));
  return c;
}
function web() {
  const w = S.web, u = 'https://' + S.host, on = w.team || w.napp, c = el('article', { id: 'a-web' }, el('img', { src: 'web.svg', alt: '' }), el('h3', {}, 'Browser'),
    el('div', {}, el('p', {}, el('b', { class: 'use' }, t('Dateien, Büro-Apps und Speicher, von jedem Gerät', 'Files, office apps and storage, from every device')), t('Auf dem Laptop ist nichts zu installieren. Die ArtCraft-Web-Apps liefert cs-team, sie laufen im Browser des Laptops.', 'Nothing to install on the laptop. cs-team delivers the ArtCraft web apps, they run in the browser of the laptop.'))),
    el('span', { class: 'state' + (on ? ' on' : '') }, on ? t('An', 'On') : t('Aus', 'Off')));
  if (!on) return c;
  c.append(el('div', { class: 'more' }, ...[
    ...(w.team ? line('cs-team', el('code', {}, u + ':9004/')) : []),
    ...(w.team ? line(t('ArtCraft-Web-Apps', 'ArtCraft web apps'), w.apps.length ? w.apps.map(a => a.name).join(', ') : t('noch nicht geladen: Add-ons & Updates', 'not loaded yet: Add-ons & Updates')) : []),
    ...(w.team && w.apps.length ? line(t('Direkt öffnen, Beispiel', 'Open directly, example'), el('code', {}, u + w.port + '/webcraft/' + (w.apps.find(a => a.id === 'wordcraft') || w.apps[0]).id + '/')) : []),
    ...(w.napp ? line('napp-it cs', el('code', {}, u + '/')) : [])]));
  return c;
}
const closed = id => S.firewall.on ? S.firewall.services.filter(s => s.mode !== 'on' && (s.id === id || id === 'team' && s.id === 'smb')).map(s => el('small', { class: 'shut' }, s.name + t(' ist in der Firewall eingeschränkt: ', ' is restricted in the firewall: ') + (s.mode === 'addr' ? s.addr.join(', ') : s.mode === 'local' ? t('nur lokal', 'local only') : t('gesperrt', 'blocked')))) : [];
async function rule(s, mode, addr) {   // on, addr, local, off
  const x = s.id === 'smb' ? (S.firewall.rdma && s.mode === 'on' ? t('SMB Direct (RDMA) geht an jeder Firewall vorbei und wird deshalb in cs-team ausgeschaltet, solange SMB eingeschränkt ist. cs-team startet dafür kurz neu, auch die Web-Apps sind einige Sekunden weg. ', 'SMB Direct (RDMA) passes by every firewall, so it is off in cs-team as long as SMB is restricted. cs-team restarts for that, the web apps are gone for some seconds too. ') : '')
    : s.id === 'cluster' && mode !== 'addr' ? t('Andere napp-it Server erreichen diesen Rechner dann nicht mehr: keine Verwaltung und keine Replikation von dort aus. ', 'Other napp-it servers cannot reach this computer any more: no management and no replication from there. ') : '';
  if (mode !== 'on' && x && !await ask(s.name + t(' einschränken?', ': restrict?'), x, t('Weiter', 'Continue'))) { draw(); return; }
  busy = 'firewall'; message(''); draw(); let r = {};
  try {
    r = await api('firewall', { do: 'set', id: s.id, mode, addr });
    if (r.cut) {
      busy = ''; const save = s.id === 'smb' ? t(' Laufende Schreibvorgänge brechen ab, bitte dort erst speichern.', ' Writing is interrupted, please save there first.') : '';
      if (!await ask(r.here ? t('Sie sind gerade darüber verbunden', 'You are connected over it now') : t('Verbindungen werden getrennt', 'Connections are cut off'), s.name + ': ' + r.cut.join(', ') + '.' + save + (['ssh', 'rdp', 'sunshine'].includes(s.id) ? t(' Ändern geht danach nur an diesem Rechner oder über einen anderen Zugang.', ' After that you can change it only on this computer or over another access.') : ''), t('Trotzdem', 'Do it anyway'))) { draw(); return; }
      busy = 'firewall'; draw(); await api('firewall', { do: 'set', id: s.id, mode, addr, sure: true });
    }
    edit = null;
  } catch (e) { message(e.message, true); }
  busy = ''; await load(true);
}
function service(s) {
  const open = edit && edit.id === s.id, m = open ? 'addr' : s.mode, r = el('div', { class: 'row wide' }, el('b', {}, s.name, ' ', el('small', {}, 'Port ' + s.ports.join(', ') + (s.on ? '' : t(', läuft nicht', ', not running')))));
  const c = el('select', { 'aria-label': s.name, disabled: !!busy, class: m === 'on' ? '' : 'limited', onchange: e => { if (e.target.value === 'addr') { edit = { id: s.id, text: s.addr.join(', ') }; draw(); const i = $('addr'); i && i.focus(); } else { edit = null; rule(s, e.target.value, []); } } },
    ...[['on', t('An, für alle', 'On, for everybody')], ['addr', t('Nur Adressen \u2026', 'Addresses only \u2026')], ['local', t('Nur lokal', 'Local only')], ['off', t('Gesperrt', 'Blocked')]].map(([v, n]) => el('option', { value: v, selected: v === m }, n)));
  r.append(c);
  if (!open) { if (s.mode === 'addr') r.append(el('small', { class: 'full' }, s.addr.join(', '), ' ', el('a', { href: '#', onclick: e => { e.preventDefault(); edit = { id: s.id, text: s.addr.join(', ') }; draw(); } }, t('ändern', 'change')))); return r; }
  const i = el('input', { id: 'addr', class: 'text', value: edit.text, placeholder: '192.168.2.0/24, 10.10.10.5', 'aria-label': t('Adressen', 'Addresses'), oninput: e => { edit.text = e.target.value; } }), go = () => rule(s, 'addr', i.value.split(/[\s,;]+/).filter(Boolean));
  i.onkeydown = e => { if (e.key === 'Enter') go(); else if (e.key === 'Escape') { edit = null; draw(); } };
  r.append(el('div', { class: 'full entry' }, i, btn(t('Übernehmen', 'Apply'), go, 'go', !!busy), btn(t('Abbrechen', 'Cancel'), () => { edit = null; draw(); }, 'quiet')),
    el('small', { class: 'full' }, t('Adressen oder Netze, mit Komma getrennt. Eigene Netze: ', 'Addresses or subnets, separated by commas. Own subnets: '), ...S.firewall.own.flatMap(n => [el('a', { href: '#', onclick: e => { e.preventDefault(); const l = i.value.split(/[\s,;]+/).filter(Boolean); if (!l.includes(n.net)) l.push(n.net); i.value = edit.text = l.join(', '); i.focus(); } }, n.net), ' (' + n.name + ')  '])));
  return r;
}
function firewall() {
  const f = S.firewall, c = el('article', { id: 'a-firewall' }, el('img', { src: 'firewall.svg', alt: '' }), el('h3', {}, 'Firewall'),
    el('div', {}, el('p', {}, el('b', { class: 'use' }, t('Wer darf welchen Dienst benutzen?', 'Who may use which service?')), t('Für alle, nur für bestimmte Adressen oder Netze, oder gar nicht. An diesem Rechner geht alles weiter, die Einstellung bleibt auch nach einem Neustart.', 'Everybody, only some addresses or subnets, or nobody. Everything keeps working on this computer, and the setting stays after a restart.'))),
    el('button', { type: 'button', role: 'switch', class: 'sw' + (busy === 'firewall' ? ' busy' : ''), 'aria-checked': String(f.on), 'aria-label': 'Firewall', disabled: !!busy, onclick: () => act('firewall', 'firewall', { do: f.on ? 'off' : 'on' }) }));
  if (f.on) c.append(el('div', { class: 'more' }, ...f.services.map(service)));
  return c;
}
// --- VPN
const ago = s => { if (!s) return t('noch nie verbunden', 'never connected'); const m = Math.floor((Date.now() / 1000 - s) / 60); return m < 4 ? t('verbunden', 'connected') : t('zuletzt ', 'last ') + new Date(s * 1000).toLocaleString(S.de ? 'de' : 'en', { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' }); };
const field = (id, label, hint, more) => el('label', { class: 'field' }, label, el(more && more.area ? 'textarea' : 'input', { id, class: 'text', value: more && more.value, rows: more && more.area ? 4 : null, placeholder: more && more.ph, spellcheck: 'false', autocomplete: 'off' }), hint && el('small', {}, hint));
function qr(q) {   // rows of '#' and ' '
  const N = 'http://www.w3.org/2000/svg', s = document.createElementNS(N, 'svg'), n = q.length + 8, p = document.createElementNS(N, 'path'); s.setAttribute('viewBox', `0 0 ${n} ${n}`); s.setAttribute('class', 'qr'); s.setAttribute('role', 'img'); s.setAttribute('aria-label', 'QR');
  p.setAttribute('d', q.map((r, y) => [...r].map((c, x) => c === '#' ? `M${x + 4} ${y + 4}h1v1h-1z` : '').join('')).join('')); s.append(p); return s;
}
async function vpn(body) { busy = 'vpn'; message(''); draw(); let r = null; try { r = await api('vpn', body); } catch (e) { message(e.message, true); } busy = ''; await load(true); return r; }
const HOST = () => t('Öffentlicher Name oder Adresse dieses Rechners, zum Beispiel studio.example.org. Nur für Handys und .conf-Dateien nötig.', 'Public name or address of this computer, for example studio.example.org. Only needed for phones and .conf files.');
async function vpnDevice() {
  const v = S.vpn, i = field('vname', t('Name des Geräts', 'Name of the device'), '', { ph: t('Laptop Anna', 'Laptop Anna') }), h = field('vhost', t('Adresse dieses Rechners im Internet (freiwillig)', 'Address of this computer on the internet (optional)'), HOST(), { value: v.host });
  if (!await ask(t('Gerät hinzufügen', 'Add a device'), [i, h], t('Schlüssel erzeugen', 'Make the key'))) return;
  const name = $('vname').value.trim(), host = $('vhost').value.trim();
  if (host !== (v.host || '') && !await vpn({ do: 'host', host })) return;
  const r = await vpn({ do: 'add', name }); if (!r || !r.key) return;
  const copied = el('small', {}), area = el('textarea', { class: 'text', rows: 4, readonly: true, onclick: e => e.target.select() }); area.value = r.key;
  await ask(r.name, [el('p', {}, el('b', {}, t('Nur jetzt zu sehen. ', 'Shown only now. ')), t('Wer diesen Schlüssel hat, kommt herein. Für jedes Gerät einen eigenen anlegen.', 'Whoever has this key is let in. Make one of its own for every device.')),
    el('label', { class: 'field' }, t('Für ein anderes media-studio: Schlüssel', 'For another media-studio: key'), area, el('small', {}, t('Dort in Remote Access, VPN, „Verbinden“ eintragen, zusammen mit der Adresse dieses Rechners.', 'Enter it there in Remote Access, VPN, "Connect", together with the address of this computer.'))),
    el('div', { class: 'entry' }, btn(t('Kopieren', 'Copy'), async () => { area.select(); document.execCommand('copy'); copied.textContent = t('Kopiert.', 'Copied.'); }), btn(r.conf ? t('Als .conf speichern', 'Save as .conf') : t('Als Datei speichern', 'Save as file'), async () => { try { copied.textContent = (await api('vpn', { do: 'save' })).file; } catch (e) { copied.textContent = e.message; } }), copied),
    r.qr.length ? el('div', { class: 'phone' }, qr(r.qr), el('p', {}, t('Handy oder Tablet: App WireGuard, „QR-Code scannen“. Windows, macOS und Linux: .conf-Datei in WireGuard importieren. Dieser Rechner hat dann die Adresse ', 'Phone or tablet: app WireGuard, "Scan from QR code". Windows, macOS and Linux: import the .conf file in WireGuard. This computer then has the address ') + r.ip)) : el('p', {}, t('QR-Code und .conf-Datei gibt es, wenn die Adresse dieses Rechners im Internet eingetragen ist.', 'QR code and .conf file are made if the address of this computer on the internet is entered.'))], t('Fertig', 'Done'), true);
  api('vpn', { do: 'forget' }).catch(() => {});
}
async function vpnJoin() {
  if (!await ask(t('Mit einem anderen media-studio verbinden', 'Connect with another media-studio'), [el('p', {}, t('Auf dem anderen Rechner in Remote Access VPN einschalten, „Gerät hinzufügen“ wählen und den Schlüssel hierher kopieren.', 'On the other computer switch on VPN in Remote Access, choose "Add a device" and copy the key to here.')), field('vkey', t('Schlüssel', 'Key'), '', { area: true, ph: 'csvpn1-\u2026' }), field('vhost', t('Adresse des anderen Rechners im Internet', 'Address of the other computer on the internet'), t('Name oder IP. Ein anderer Port im Router: Name:Port', 'Name or IP. Another port in the router: name:port'), { ph: 'studio.example.org' })], t('Verbinden', 'Connect'))) return;
  const r = await vpn({ do: 'join', key: $('vkey').value, host: $('vhost').value.trim() }); if (r && r.text) message(r.text.trim());
}
function vpnCard() {
  const v = S.vpn, c = el('article', { id: 'a-vpn' }, el('img', { src: 'vpn.svg', alt: '' }), el('h3', {}, 'VPN'), el('div', {}, el('p', {}, el('b', { class: 'use' }, t('Sicher von unterwegs, oder zwei Studios verbinden', 'Safe access from outside, or connect two studios')), t('Mit WireGuard. Laptop, Handy oder ein anderes media-studio erreichen diesen Rechner verschlüsselt über das Internet.', 'With WireGuard. A laptop, a phone or another media-studio reaches this computer encrypted over the internet.'))),
    el('button', { type: 'button', role: 'switch', class: 'sw' + (busy === 'vpn' ? ' busy' : ''), 'aria-checked': String(v.on), 'aria-label': 'VPN', disabled: !!busy, onclick: () => vpn({ do: v.on ? 'off' : 'on' }) }));
  const k = [];
  if (v.on) {
    k.push(...line(t('Adresse im VPN', 'Address in the VPN'), el('code', {}, v.ip)), el('small', { class: 'wide' }, t('Im Router Port 51820/udp an ' + S.host + ' weiterleiten.', 'Forward port 51820/udp to ' + S.host + ' in the router.')));
    for (const d of v.devices) k.push(el('div', { class: 'row wide' }, el('b', {}, d.name, ' ', el('small', {}, d.ip + ', ' + (d.blocked ? t('gesperrt', 'blocked') : ago(d.seen)))), btn(d.blocked ? t('Zulassen', 'Allow') : t('Sperren', 'Block'), () => vpn({ do: d.blocked ? 'allow' : 'block', name: d.name }), '', !!busy), btn(t('Entfernen', 'Remove'), async () => { if (await ask(d.name + t(' entfernen?', ': remove?'), t('Sein Schlüssel gilt dann nicht mehr.', 'Its key is not valid any more then.'), t('Entfernen', 'Remove'))) vpn({ do: 'remove', name: d.name }); }, 'quiet', !!busy)));
  }
  for (const l of v.links) k.push(el('div', { class: 'row wide' }, el('b', {}, '\u2192 ' + l.name, ' ', el('small', {}, l.ip + ' (' + l.host + '), ' + (l.on ? ago(l.seen) : t('aus', 'off')))), btn(l.on ? t('Trennen', 'Disconnect') : t('Verbinden', 'Connect'), () => vpn({ do: l.on ? 'down' : 'up', name: l.name }), '', !!busy), btn(t('Entfernen', 'Remove'), async () => { if (await ask(l.name + t(' entfernen?', ': remove?'), t('Für eine neue Verbindung ist dann ein neuer Schlüssel nötig.', 'A new key is needed then for a new connection.'), t('Entfernen', 'Remove'))) vpn({ do: 'leave', name: l.name }); }, 'quiet', !!busy)));
  k.push(el('div', { class: 'row wide' }, v.on && btn(t('Gerät hinzufügen', 'Add a device'), vpnDevice, 'go', !!busy), btn(t('Mit anderem media-studio verbinden', 'Connect with another media-studio'), vpnJoin, '', !!busy)));
  c.append(el('div', { class: 'more' }, ...k)); return c;
}
const links = n => n === 1 ? t('1 offene Verbindung', '1 open connection') : n + t(' offene Verbindungen', ' open connections');
function ask(title, text, yes, only) {
  return new Promise(done => {
    $('askTitle').textContent = title; $('askText').replaceChildren(...[].concat(text)); $('askNo').hidden = !!only; $('askNo').textContent = t('Abbrechen', 'Cancel'); $('askYes').textContent = yes; $('askYes').className = Array.isArray(text) ? 'go' : 'danger';
    const d = $('ask'); let r = false; $('askNo').onclick = () => d.close(); $('askYes').onclick = () => { r = true; d.close(); }; d.onkeydown = e => { if (e.key === 'Enter' && e.target.matches('input:not([type=checkbox])')) { e.preventDefault(); $('askYes').click(); } }; d.onclose = () => done(r); d.showModal();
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
  $('sub').textContent = t('Diesen Rechner von einem anderen aus bedienen. Nur im eigenen Netz oder über VPN benutzen, nie direkt ins Internet öffnen.', 'Use this computer from another one. Use it only in your own network or over VPN, never open it directly to the internet.');
  const ip = S.host;
  $('main').replaceChildren(...[
    S.password && el('div', { class: 'pw' }, el('span', {}, t('Passwort für ', 'Password for ') + S.user, el('br'), el('small', {}, t('Live-System, gilt bis zum Ausschalten', 'Live system, valid until power off'))), el('code', { id: 'pw' }, S.password)),
    web(),
    card('team', 'cs-team', t('SMB-Freigaben, Dateien, Kalender und Web-Apps', 'SMB shares, files, calendar and web apps'), t('Der Schalter gilt auch für den SMB-Server. SMB allein: cs-team > Einstellungen > SMB.', 'The switch includes the SMB server. SMB alone: cs-team > Settings > SMB.'),
      () => [...line(t('SMB-Server', 'SMB server'), S.team.smb ? t('An, ', 'On, ') + links(S.team.links) : t('Aus', 'Off')), ...(S.team.smb ? line(t('Im Explorer', 'In the Explorer'), el('code', {}, '\\\\' + ip)) : [])]),
    card('ssh', 'SSH', t('Verwalten im Terminal, Dateien kopieren', 'Administration in the terminal, copying files'), t('Für PuTTY, WinSCP oder das Terminal.', 'For PuTTY, WinSCP or the terminal.'), () => [...line(t('Befehl', 'Command'), el('code', {}, 'ssh ' + S.user + '@' + ip)), ...line(t('Passwort', 'Password'), pass()), root('ssh')]),
    card('rdp', t('Remotedesktop', 'Remote desktop'), t('Verwalten mit Desktop, vom Windows-Laptop', 'Administration with a desktop, from a Windows laptop'), t('Öffnet einen eigenen Desktop, der Bildschirm hier bleibt frei. In Windows ist die App schon dabei.', 'Opens a desktop of its own, the screen here stays free. Windows has the app already.'), () => [...line('Computer', el('code', {}, ip)), ...line(t('Benutzer', 'User'), el('code', {}, S.user)), ...line(t('Passwort', 'Password'), pass()), root('rdp')]),
    card('sunshine', 'Sunshine', t('Bild, Video und Ton bearbeiten', 'Editing pictures, video and sound'), t('Überträgt diesen Bildschirm flüssig mit Ton. Auf dem Laptop läuft dazu die kostenlose App Moonlight.', 'Sends this screen smoothly with sound. The free app Moonlight runs on the laptop.'), sunshine), vpnCard(), firewall()].filter(Boolean));
  progress();
}
function progress() {
  const f = $('fill'); if (!f || !J) return;
  f.className = J.percent < 0 ? 'wait' : ''; f.style.width = J.percent >= 0 ? J.percent + '%' : '';
  $('line').textContent = J.title + (J.line ? '  \u00b7  ' + J.line : '');
}
async function load(now) { if (busy) return; const s = await api('list'); if (busy || !now && (edit || $('ask').open)) return; S = s; const n = JSON.stringify(s); if (n !== shown || !busy) { const p = document.activeElement, id = p && p.id, v = p && p.value; if (n === shown && id && id.startsWith('pin-')) return; shown = n; draw(); if (id && id.startsWith('pin-') && $(id)) { $(id).value = v; $(id).focus(); } } }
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
