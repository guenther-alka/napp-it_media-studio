'use strict';
const key = location.hash.slice(1), $ = id => document.getElementById(id);
let S = null, J = null, shown = '', menu = 0, seen = true, busy = false;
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
const btn = (text, f, cls, off) => el('button', { type: 'button', class: cls, disabled: off, onclick: f }, text), p = (...s) => el('p', {}, ...s);
function message(s, err) { const m = $('msg'); m.textContent = s || ''; m.hidden = !s; m.className = err ? 'err' : ''; if (s) m.scrollIntoView({ block: 'nearest' }); }
const fail = e => message(e.message, true);
const MODE = () => ({ test: [t('Test', 'Test'), t('Eigenes Netz mit Internet, aus dem LAN nicht erreichbar. Das Original darf laufen.', 'Own network with internet, cannot be reached from the LAN. The original may run.')],
  moved: [t('Verschoben', 'Moved'), t('Gleiche MAC-Adresse und IP wie das Original. Das Original muss aus sein.', 'Same MAC address and IP as the original. The original must be off.')],
  copied: [t('Kopiert', 'Copied'), t('Neue MAC-Adresse, neue IP per DHCP. Eine feste IP bitte innen ändern.', 'New MAC address, new IP by DHCP. Please change a static IP inside.')] });
const gb = mb => (mb / 1024).toLocaleString(t('de', 'en'), { maximumFractionDigits: 1 }) + ' GB';
const when = s => new Date(s * 1000).toLocaleString(t('de', 'en'), { dateStyle: 'medium', timeStyle: 'short' });
function ask(title, body, yes, cls) {
  return new Promise(done => {
    $('askTitle').textContent = title; $('askBody').replaceChildren(...body); $('askNo').textContent = t('Abbrechen', 'Cancel'); $('askYes').textContent = yes || ''; $('askYes').hidden = !yes; $('askYes').className = cls || 'go'; $('askYes').disabled = false;
    const d = $('ask'); let r = false; $('askNo').onclick = () => d.close(); $('askYes').onclick = () => { r = true; d.close(); }; d.onclose = () => done(r); if (!d.open) d.showModal();
  });
}
const picked = n => { const e = document.querySelector('input[name=' + n + ']:checked'); return e && e.value; };
const choice = (n, v, title, text, on, off, f) => el('label', { class: 'choice' }, el('input', { type: 'radio', name: n, value: v, checked: on, disabled: off, onchange: f }), title, el('small', {}, text));

async function run(o) { message(''); menu = 0; try { await api('do', o); seen = false; await poll(); } catch (e) { fail(e); } }
const act = (v, action, more) => run({ action, id: v.id, name: v.name, ...more });
async function start(v, choose) {
  if (v.mode && !choose) return act(v, 'start', { mode: v.mode });
  if (await ask(t('Wie soll ' + v.name + ' starten?', 'How should ' + v.name + ' start?'), Object.entries(MODE()).map(([k, [a, b]]) => choice('mode', k, a, b, k === (v.mode || 'test'))), t('Starten', 'Start'))) act(v, 'start', { mode: picked('mode') });
}
async function sure(v, action) {
  const x = { kill: [t(v.name + ' hart ausschalten?', 'Switch off ' + v.name + ' hard?'), t('Wie Stecker ziehen. Nicht gespeicherte Daten darin gehen verloren.', 'Like pulling the plug. Unsaved data in it are lost.'), t('Ausschalten', 'Switch off')],
    destroy: [t(v.name + ' löschen?', 'Delete ' + v.name + '?'), t('Gelöscht werden die importierten Platten und alle Änderungen darin. Das geht nicht rückgängig. Replikation, Snaps und das Original auf Proxmox bleiben.', 'The imported disks and all changes in them are deleted. This cannot be undone. Replication, snaps and the original on Proxmox stay.'), t('Löschen', 'Delete')],
    promote: [t(v.name + ' von der Replikation lösen?', 'Detach ' + v.name + ' from the replication?'), t('Danach ist alles unabhängig. Ist der importierte Snap der neueste am Ziel, muss der Replikationsjob dafür neu beginnen.', 'After that it is independent. If the imported snap is the newest one on the target, its replication job has to start again in full.'), t('Lösen', 'Detach')] }[action];
  if (await ask(x[0], [p(x[1])], x[2], action === 'promote' ? 'go' : 'danger')) act(v, action);
}
async function auto(v) { menu = 0; try { await api('auto', { id: v.id, on: !v.auto }); } catch (e) { fail(e); } load(true); }
const view = v => api('view', { id: v.id }).catch(fail);
async function importer() {
  message(''); const wait = ask(t('Aus Replikation importieren', 'Import from replication'), [p(t('Die Snaps mit Proxmox-Einstellungen werden gesucht ...', 'Looking for snaps with Proxmox settings ...')), el('div', { class: 'bar' }, el('div', { class: 'wait' }))], ''); let open = true, x; wait.then(() => { open = false; });
  try { x = await api('sources', {}); } catch (e) { $('ask').close(); return fail(e); }
  if (!open) return;
  $('ask').onclose = null;   // stays open, only the content changes
  if (!x.sources.length) return ask(t('Nichts von Proxmox gefunden', 'Nothing from Proxmox found'), [p(t('Es gibt noch keine Replikation mit den Einstellungen der VMs und Container.', 'There is no replication with the settings of the VMs and containers yet.')), p(t('In napp-it cs einen Replikationsjob vom Proxmox-Server auf diesen Rechner anlegen: rekursiv und bei „Include regular folders“ mit ', 'In napp-it cs create a replication job from the Proxmox server to this computer: recursive and with "Include regular folders" set to '), el('code', {}, '/etc/pve'), '.')], '');
  const list = el('div', { class: 'list' }), pool = el('label', {}, t('Ziel-Pool', 'Target pool'), el('select', { id: 'pool' }, ...x.pools.map(q => el('option', { value: q.name }, q.name + '  (' + q.free + t(' frei)', ' free)')))));
  const snap = el('select', {}, ...x.sources.map((q, i) => el('option', { value: i }, when(q.time) + '  \u00b7  ' + q.snap.split('@')[0])));
  const check = () => { $('askYes').disabled = !picked('vm'); pool.hidden = picked('how') !== 'copy'; };
  const fill = () => { const l = x.sources[snap.value].vms, first = l.find(v => !v.have && !v.missing); list.replaceChildren(...l.map(v => choice('vm', v.id, v.name + '  (' + (v.ct ? 'LXC ' : 'VM ') + v.id + ')', v.have ? t('schon importiert', 'already imported') : v.missing ? t('unvollständig, im Snap fehlen Platten: ', 'incomplete, disks missing in the snap: ') + v.missing : gb(v.mem) + ' RAM, ' + v.disks + t(v.disks === 1 ? ' Platte' : ' Platten', v.disks === 1 ? ' disk' : ' disks'), v === first, v.have || v.missing > 0, check))); };
  snap.onchange = () => { fill(); check(); }; fill();
  const q = ask(t('Aus Replikation importieren', 'Import from replication'), [el('label', {}, t('Stand', 'State'), snap), list,
    choice('how', 'clone', t('Klon', 'Clone'), t('Sofort da und ohne Platzbedarf, braucht den Snap der Replikation.', 'At once and without extra space, needs the snap of the replication.'), true, false, check),
    choice('how', 'copy', t('Eigene Kopie', 'Own copy'), t('Dauert und braucht Platz, ist aber unabhängig. Auch auf einen anderen Pool.', 'Takes time and space, but is independent. Also on another pool.'), false, false, check), pool], t('Importieren', 'Import')); check();
  if (!await q) return;
  const s = x.sources[snap.value], v = s.vms.find(v => String(v.id) === picked('vm'));
  run({ action: 'import', id: v.id, name: v.name, snap: s.snap, how: picked('how'), pool: $('pool') ? $('pool').value : '' });
}

function more(v, off) {
  const i = (text, f, red, no) => btn(text, () => { menu = 0; draw(); f(); }, red ? 'red' : '', off || no), m = el('div', { class: 'menu', role: 'menu' });
  if (v.on) m.append(i(t('Neu starten', 'Restart'), () => act(v, 'restart')), i(t('Herunterfahren', 'Shut down'), () => act(v, 'stop')), i(t('Hart ausschalten \u2026', 'Switch off hard \u2026'), () => sure(v, 'kill'), true));
  else m.append(i(t('Starten als \u2026', 'Start as \u2026'), () => start(v, true)));
  m.append(el('hr'), i((v.auto ? '\u2713  ' : '') + t('Mit dem Rechner starten', 'Start with the computer'), () => auto(v), false, !v.mode && !v.auto));
  if (!v.on) { if (v.clone) m.append(i(t('Von der Replikation lösen \u2026', 'Detach from the replication \u2026'), () => sure(v, 'promote'))); m.append(el('hr'), i(t('Löschen \u2026', 'Delete \u2026'), () => sure(v, 'destroy'), true)); }
  return m;
}
const bar = () => el('div', { class: 'job', 'aria-live': 'polite' }, el('div', { class: 'bar' }, el('div', { id: 'fill' })), el('small', { id: 'line' }));
function row(v) {
  const run = J && J.running, mine = run && String(J.id) === String(v.id), no = run || (v.ct ? !S.lxc : !S.qemu || !S.kvm);
  const c = el('article', { id: 'vm-' + v.id }, el('img', { src: (v.ct ? 'ct' : 'vm') + (v.on ? '-on.svg' : '-off.svg'), alt: '' }),
    el('div', { class: 'info' }, el('h3', {}, v.name, el('small', {}, String(v.id))), p(el('span', { class: 'st' + (v.on ? ' on' : '') }, v.on ? t('Läuft', 'Running') : t('Aus', 'Off')), ...[v.mode && MODE()[v.mode][0], v.ip, gb(v.mem) + ' RAM', v.auto && t('startet mit dem Rechner', 'starts with the computer')].filter(Boolean).map(x => '  \u00b7  ' + x)),
      p((v.clone ? t('Klon von ', 'Clone of ') : t('Eigene Kopie von ', 'Own copy of ')) + v.snap.split('@')[0])),
    el('div', { class: 'do' }, v.on ? btn(v.ct ? 'Terminal' : t('Bildschirm', 'Screen'), () => view(v), 'go') : btn(t('Starten', 'Start'), () => start(v), 'go', no), el('button', { type: 'button', class: 'dots', 'aria-label': t('Mehr', 'More'), 'aria-expanded': String(menu === v.id), onclick: e => { e.stopPropagation(); menu = menu === v.id ? 0 : v.id; draw(); } }, '\u22ef'), menu === v.id && more(v, run)));
  if (mine) c.append(bar());
  return c;
}
function portainer() {
  const x = S.portainer, run = J && J.running, mine = run && J.id === 'portainer', u = 'https://' + S.host + ':' + x.port + '/';
  const c = el('article', { id: 'portainer' }, el('img', { src: 'portainer.svg', alt: '' }), el('div', { class: 'info' }, el('h3', {}, 'Portainer', x.version && el('small', {}, x.version)),
    p(el('span', { class: 'st' + (x.installed && x.on ? ' on' : '') }, !x.installed ? t('Nicht installiert', 'Not installed') : x.on ? t('Läuft', 'Running') : t('Aus', 'Off')), x.installed && x.on && '  \u00b7  ' + u), p(t('Eigene Docker-Dienste starten, überwachen und aktualisieren.', 'Start, watch and update your own Docker services.'))),
    el('div', { class: 'do' }, !x.installed ? btn(t('Add-ons öffnen', 'Open Add-ons'), () => api('addons', {}).catch(fail), '', run || S.live) : x.on ? btn(t('Öffnen', 'Open'), () => api('open', { id: 'portainer' }).catch(fail), 'go') : btn(t('Starten', 'Start'), async () => { message(''); try { await api('start', { action: 'start', id: 'portainer' }); seen = false; poll(); } catch (e) { fail(e); } }, 'go', run)));
  if (mine) c.append(bar());
  return c;
}
function draw() {
  document.documentElement.lang = S.de ? 'de' : 'en'; const run = J && J.running, k = [], imp = $('import');
  imp.textContent = t('Importieren \u2026', 'Import \u2026'); imp.hidden = !S.vms.length; imp.disabled = run || S.live; imp.onclick = importer;
  const vm = S.vms.filter(v => !v.ct), ct = S.vms.filter(v => v.ct);
  if (S.locked.length) k.push(el('article', { class: 'empty' }, el('h3', {}, t('VMs aus einer früheren Version', 'VMs from an earlier version')), p(t('Sie liegen in ', 'They are in ') + S.locked.join(', ') + t(' und werden nach der Freigabe hier gezeigt.', ' and are shown here after you allow it.')), btn(t('Anzeigen', 'Show'), () => api('old', {}).then(() => load(true)).catch(fail), 'go')));
  if (!S.vms.length && !S.locked.length) k.push(el('article', { class: 'empty' }, el('h3', {}, t('Noch keine VM und kein Container', 'No VM and no container yet')), p(t('Hier laufen VMs und LXC-Container eines Proxmox-Servers, die mit napp-it cs auf diesen Rechner repliziert wurden. Replikation und Original werden dabei nie verändert.', 'VMs and LXC containers of a Proxmox server run here that were replicated to this computer with napp-it cs. Replication and original are never changed.')), run && J.id === 'import' ? bar() : btn(t('Aus Replikation importieren \u2026', 'Import from replication \u2026'), importer, 'go', run || S.live)));
  else if (run && J.id === 'import') k.push(el('article', { class: 'empty' }, bar()));
  if (vm.length) {
    k.push(el('h2', { class: 'part' }, t('Virtuelle Maschinen', 'Virtual machines')));
    if (!S.kvm) k.push(el('article', { class: 'empty' }, el('h3', {}, t('Virtualisierung ist ausgeschaltet', 'Virtualization is switched off')), p(t('Bitte im BIOS/UEFI dieses Rechners VT-x oder AMD-V einschalten.', 'Please switch on VT-x or AMD-V in the BIOS/UEFI of this computer.'))));
    else if (!S.qemu) k.push(need('QEMU', false, t('Es führt die virtuellen Maschinen aus. Einmal laden, etwa 40 MB.', 'It runs the virtual machines. One download, about 40 MB.')));
    k.push(...vm.map(row));
  }
  if (ct.length) { k.push(el('h2', { class: 'part' }, t('Container (LXC)', 'Containers (LXC)'))); if (!S.lxc) k.push(need('LXC', true, t('Es führt die Container aus. Einmal laden, etwa 3 MB.', 'It runs the containers. One download, about 3 MB.'))); k.push(...ct.map(row)); }
  k.push(el('h2', { class: 'part' }, 'Docker'), portainer());
  $('main').replaceChildren(...k); progress();
}
const need = (name, ct, text) => el('article', { class: 'empty' }, el('h3', {}, name + t(' fehlt noch', ' is still missing')), p(text), J && J.running && J.id === (ct ? 'setup-ct' : 'setup-vm') ? bar() : btn(t('Einrichten', 'Set up'), () => run({ action: 'setup', ct }), 'go', J && J.running || S.live));
function progress() {
  const f = $('fill'); if (!f || !J) return;
  f.className = J.percent < 0 ? 'wait' : ''; f.style.width = J.percent >= 0 ? J.percent + '%' : '';
  $('line').textContent = J.title + (J.percent >= 0 ? '  ' + J.percent + ' %' : '');
}
async function load(force) { const s = await api('list'), n = JSON.stringify(s); if (n === shown && !force) return; S = s; shown = n; draw(); }
let timer = 0;
async function poll() {
  clearTimeout(timer);
  try {
    const was = J && J.running; J = await api('job');
    if (J.running && !was) draw(); else if (J.running) progress();
    else if (!seen) {
      seen = true; await load(true); const l = J.log, k = l.findLastIndex(x => x.startsWith('! '));
      if (!J.done) message((k >= 0 ? l.slice(k).join('\n').slice(2) : J.error) || J.name, true);
      else { const n = l.filter(x => /^(Netz|Network|CPU|machine|EFI|lxc|\w+\d+:)/.test(x)); if (['start', 'import'].includes(J.action) && n.length) message(n.join('\n')); if (J.action === 'start' && S.vms.some(v => !v.ct && String(v.id) === String(J.id))) view({ id: J.id }); }
    }
  } catch (e) { /* asks again */ }
  timer = setTimeout(poll, J && J.running ? 700 : 4000);
}
document.onclick = () => { if (menu) { menu = 0; draw(); } };
document.onkeydown = e => { if (e.key === 'Escape' && menu) { menu = 0; draw(); } };
load().then(poll).catch(fail);
setInterval(() => { if (!(J && J.running) && !menu && !$('ask').open) load().catch(() => {}); }, 3000);
