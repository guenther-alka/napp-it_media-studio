'use strict';
const key = location.hash.slice(1), $ = id => document.getElementById(id);
let S = null, J = null, seen = true, U = null, tab = 'addons', searching = false;
const t = (d, e) => S && S.de ? d : e;
async function api(p, body) {
  const r = await fetch('/api/' + p, { method: body ? 'POST' : 'GET', headers: { 'X-Key': key }, body: body && JSON.stringify(body) });
  const j = await r.json().catch(() => ({ error: r.statusText }));
  if (!r.ok) throw new Error(j.error || r.statusText);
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
const btn = (text, f, cls, off) => el('button', { type: 'button', class: cls, disabled: off, onclick: f }, text);
function message(s, err) { const m = $('msg'); m.textContent = s || ''; m.hidden = !s; m.className = err ? 'err' : ''; if (s) m.scrollIntoView({ block: 'nearest' }); }

function card(a) {
  const run = J && J.running, mine = run && J.id === a.id, off = run || S.live;
  const web = a.port ? (a.scheme || 'http') + '://' + S.host + ':' + a.port + '/' : '';
  let info = a.load + t(' Download, ', ' download, ') + a.disk + t(' auf der Platte', ' on the disk'), cls = '';
  if (a.installed) [info, cls] = a.running ? [a.id === 'sunshine' ? t('Sunshine ist an', 'Sunshine is on') : a.port ? t('Läuft: ', 'Running: ') + web : t('Installiert', 'Installed'), 'on'] : a.id === 'sunshine' ? [t('Sunshine ist aus', 'Sunshine is off'), ''] : [t('Läuft nicht', 'Not running'), 'off'];
  else if (a.level) info = a.level[0].toUpperCase() + a.level.slice(1) + ' \u00b7 ' + info;
  const foot = el('div', { class: 'foot' }, el('small', { class: cls }, info));
  if (a.installed) {
    foot.append(btn(t('Entfernen', 'Remove'), () => remove(a), 'quiet', off));
    if (a.newer) foot.append(btn(t('Aktualisieren', 'Update'), () => go('update', a), '', off));
    if (a.id === 'sunshine') foot.append(btn('Remote Access', () => open(a)), a.part ? btn(t('Moonlight öffnen', 'Open Moonlight'), () => open({ id: 'moonlight' }), 'go') : btn(t('Moonlight hinzufügen', 'Add Moonlight'), () => start({ action: 'install', id: 'moonlight' }), 'go', off));
    else if (a.running && a.id !== 'nvidia') foot.append(btn(a.id === 'ollama' ? t('Modelle \u2026', 'Models \u2026') : t('Öffnen', 'Open'), () => open(a), a.newer ? '' : 'go'));
    else if (a.id === 'nvidia') foot.append('');
    else foot.append(btn(t('Starten', 'Start'), () => go('start', a), 'go', off));
  } else foot.append(btn(t('Installieren', 'Install'), () => install(a), 'go', off));
  const c = el('article', { id: 'a-' + a.id }, el('img', { src: a.id + '.svg', alt: '' }),
    el('h3', {}, a.name, a.mark && el('span', { class: 'mark' }, t('Nur Test', 'Test only')), a.version && el('small', {}, a.version + (a.newer ? '  \u2192  ' + a.newer : ''))), el('p', {}, el('b', { class: 'use' }, a.use), a.text));
  c.append(mine ? el('div', { class: 'job', 'aria-live': 'polite' }, el('div', { class: 'bar' }, el('div', { id: 'fill' })), el('small', { id: 'line' })) : foot);
  return c;
}
const bar = () => el('div', { class: 'job', 'aria-live': 'polite' }, el('div', { class: 'bar' }, el('div', { id: 'fill' })), el('small', { id: 'line' }));
function row(x) {
  const off = J && J.running || S.live;
  return el('div', { class: 'up' }, el('div', {}, el('b', {}, x.name), el('small', {}, x.text)), el('div', { class: 'v' }, x.update ? (x.id === 'system' ? x.new : x.have + '  \u2192  ' + x.new) : x.have + (x.error ? '  (' + x.error + ')' : '')),
    el('div', { class: 'act' }, x.update && x.url && el('a', { href: '#', onclick: e => { e.preventDefault(); api('open', { url: x.id }).catch(e => message(e.message, true)); } }, t('Änderungen', 'Changes')), x.update && btn(t('Aktualisieren', 'Update'), () => update([x]), '', off)));
}
async function update(l) {
  const has = i => l.some(x => x.id === i), body = [p(t('Vor dem ersten Update einer Sitzung entsteht ein Boot Environment. Damit geht es im Bootmenü zurück auf den Stand davor.', 'A boot environment is made before the first update of a session. With it the boot menu brings you back to the state before.'))];
  if (has('cs-team')) body.push(p(t('cs-team startet dabei neu, SMB-Freigaben sind kurz unterbrochen. ', 'cs-team restarts, SMB shares are interrupted for a moment. ') + (U.links ? t('Offene SMB-Verbindungen: ' + U.links + '. Bitte dort erst speichern.', 'Open SMB connections: ' + U.links + '. Please save there first.') : '')));
  if (has('napp-it')) body.push(p(t('napp-it cs startet dabei neu. Laufende Jobs wie eine Replikation werden abgebrochen und laufen beim nächsten Termin wieder.', 'napp-it cs restarts. Running jobs such as a replication are stopped and run again at the next time.')));
  if (l.length > 1) body.push(p(l.map(x => x.name).join(', ')));
  if (!await ask(l.length > 1 ? t(l.length + ' Updates installieren?', 'Install ' + l.length + ' updates?') : l[0].name + t(' aktualisieren?', ': update?'), body, t('Aktualisieren', 'Update'))) return;
  message(''); try { await api('update', { ids: l.map(x => x.id) }); seen = false; await poll(); } catch (e) { message(e.message, true); }
}
async function search(fresh) {
  if (searching) return; searching = true; if (tab === 'updates') drawUpdates();
  try { U = await api('search', { fresh: !!fresh }); } catch (e) { message(e.message, true); U = U || { items: [], groups: [] }; }
  searching = false; if (tab === 'updates') drawUpdates(); tabs();
}
function drawUpdates() {
  const run = J && J.running, k = [];
  if (searching || !U) k.push(el('div', { class: 'none' }, el('div', { class: 'bar' }, el('div', { class: 'wait' })), el('p', { class: 'hint' }, t('Neue Versionen werden gesucht ...', 'Looking for new versions ...'))));
  else {
    const n = U.items.filter(x => x.update), ok = U.items.filter(x => !x.update);
    k.push(el('div', { class: 'top' }, el('p', {}, n.length ? (n.length === 1 ? '1 Update' : n.length + ' Updates') : t('Alles ist aktuell', 'Everything is up to date')), btn(t('Neu suchen', 'Search again'), () => search(true), 'quiet', run), n.length > 1 && btn(t('Alle aktualisieren', 'Update all'), () => update(n), 'go', run || S.live)));
    if (U.restart) k.push(el('p', { class: 'hint' }, t('Ein Neustart steht noch aus.', 'A restart is still necessary.')));
    if (run) k.push(el('div', { class: 'rows' }, el('div', { class: 'up' }, bar())));
    const list = l => U.groups.map(g => [g, l.filter(x => x.group === g.id)]).filter(g => g[1].length).map(([g, l]) => el('section', {}, el('h2', {}, g.name), el('div', { class: 'rows' }, ...l.map(row))));
    k.push(...list(n)); if (ok.length) k.push(el('details', { open: !n.length }, el('summary', {}, t('Aktuell: ', 'Up to date: ') + ok.length), ...list(ok)));
  }
  $('main').replaceChildren(...k); progress();
}
function tabs() {
  const n = U ? U.items.filter(x => x.update).length : 0; $('tabU').textContent = 'Updates' + (n ? '  (' + n + ')' : '');
  for (const [i, v] of [['tabA', 'addons'], ['tabU', 'updates']]) { $(i).setAttribute('aria-selected', String(tab === v)); $(i).onclick = () => { if (tab === v) return; tab = v; message(''); draw(); if (v === 'updates' && !U) search(); }; }
}
function draw() {
  document.documentElement.lang = S.de ? 'de' : 'en'; tabs();
  if (tab === 'updates') { $('sub').textContent = S.live ? t('Das Live-System speichert nichts. Updates gibt es nach der Installation.', 'The live system saves nothing. Updates come after the installation.') : t('System, napp-it cs, cs-team, Apps und Add-ons an einer Stelle. Nichts wird von selbst installiert.', 'System, napp-it cs, cs-team, apps and add-ons in one place. Nothing is installed by itself.'); drawUpdates(); return; }
  $('sub').textContent = S.live ? t('Das Live-System speichert nichts. Add-ons gibt es nach der Installation.', 'The live system saves nothing. Add-ons come after the installation.')
    : t('Programme und Server zum Nachladen. Vor jeder Änderung entsteht ein Boot Environment, damit geht es immer zurück. Frei: ', 'Optional programs and servers. A boot environment is made before every change, so there is always a way back. Free: ') + S.free;
  $('main').replaceChildren(...S.groups.map(g => el('section', {}, el('h2', {}, g.name), el('div', { class: 'grid' }, ...S.addons.filter(a => a.group === g.id).map(card)))));
  progress();
}
function progress() {
  const f = $('fill'); if (!f || !J) return;
  f.className = J.percent < 0 ? 'wait' : ''; if (J.percent >= 0) f.style.width = J.percent + '%'; else f.style.width = '';
  $('line').textContent = J.title + (J.percent >= 0 ? '  ' + J.percent + ' %' : '') + (J.line ? '  \u00b7  ' + J.line : '');
}
function ask(title, body, yes, cls) {
  return new Promise(done => {
    $('askTitle').textContent = title; $('askBody').replaceChildren(...body); $('askNo').textContent = t('Abbrechen', 'Cancel'); $('askYes').textContent = yes; $('askYes').className = cls || 'go';
    const d = $('ask'); let r = false; $('askNo').onclick = () => d.close(); $('askYes').onclick = () => { r = true; d.close(); }; d.onclose = () => done(r); d.showModal();
  });
}
const p = s => el('p', {}, s);
function select(label, hint, list) {
  const s = el('select', {}, ...list.map(([v, n]) => el('option', { value: v }, n))), h = el('small', {}); const set = () => { h.textContent = typeof hint === 'function' ? hint(s.value) : hint; }; s.onchange = set; set();
  return [s, el('label', {}, label, s, h)];
}
function pools(label) {
  const sys = n => (S.pools.find(x => x.name === n) || {}).system;
  return select(label, n => sys(n) ? t('Systempool: studio-imager sichert diese Daten nicht mit. Besser ist ein eigener Datenpool.', 'System pool: studio-imager does not back up these data. A data pool of its own is better.') : t('Sichern mit Snapshots und Replikation in napp-it cs.', 'Back up with snapshots and replication in napp-it cs.'), S.pools.map(x => [x.name, x.name + '  (' + x.free + t(' frei)', ' free)')]));
}
async function install(a) {
  const o = { action: 'install', id: a.id }, body = []; let sel;
  if (a.id === 'sunshine') body.push(p(t('Beide Programme werden geladen. Sunshine bleibt aus, bis Sie es in „Remote Access“ einschalten. Wer sich dann mit Moonlight verbindet, sieht und bedient diesen Desktop, jedes Gerät muss einmal mit einer PIN zugelassen werden.', 'Both programs are loaded. Sunshine stays off until you switch it on in "Remote Access". Whoever connects with Moonlight then sees and controls this desktop, every device has to be admitted once with a PIN.')));
  else if (a.mark === 'test') body.push(p(t('MailCraft ist eine öffentliche Testversion. Bitte nur mit einem Testkonto benutzen, oder über IMAP, wenn es eine Kopie der Mails gibt. Für die tägliche Arbeit ist Thunderbird die sichere Wahl.', 'MailCraft is a public beta. Please use it only with a test account, or over IMAP if there is a copy of the mails. Thunderbird is the safe choice for daily work.')));
  else if (a.id === 'portainer') {
    body.push(p(t('Anmeldung als admin mit dem Passwort von cs-team. Wird es dort geändert, gilt das neue auch hier.', 'Sign in as admin with the password of cs-team. If it is changed there, the new one is valid here too.')),
      p(t('Achtung: Wer sich an Portainer anmelden kann, kann über Docker alles auf diesem Rechner tun, wie root. Nur im eigenen Netz benutzen.', 'Caution: whoever can sign in to Portainer can do everything on this computer through Docker, like root. Use it only in your own network.')));
    if (S.portainer) body.push(p(t('Vorhandene Einstellungen und Volumes werden übernommen: ', 'Existing settings and volumes are taken over: ') + S.portainer));
    else { const [s, l] = pools(t('Pool für Einstellungen und Volumes', 'Pool for settings and volumes')); body.push(l); sel = s; }
  } else if (a.id === 'ollama') {
    const best = S.models.find(m => m.here) || S.models[0], [m, lm] = select(t('Modell', 'Model'), v => { const x = S.models.find(y => y.id === v); return (x.card ? t('Gedacht für eine NVIDIA-Karte mit ' + x.card + ' GB. ', 'Made for an NVIDIA card with ' + x.card + ' GB. ') : t('Zum Testen, läuft auch ohne extra Grafikkarte. ', 'For tests, runs without an extra graphics card too. ')) + (x.here ? t('Passt zu diesem Rechner.', 'Fits this computer.') : x.card > best.card ? t('Auf diesem Rechner sehr langsam oder nicht möglich.', 'Very slow or not possible on this computer.') : ''); }, S.models.map(x => [x.id, x.name + '  (' + x.gb + ' GB)']));
    m.value = best.id; m.onchange(); const [s, l] = pools(t('Pool für die Modelle', 'Pool for the models')); body.push(p(t('Lokale Modelle antworten oft falsch, auch wenn es überzeugend klingt. Für wichtige Arbeit bleibt eine große Cloud-LLM die bessere Wahl (goose-config).', 'Local models often give wrong answers, even if they sound convincing. For important work a large cloud LLM stays the better choice (goose-config).')), lm, l); sel = s; o.model = () => m.value;
  } else if (a.id === 'nvidia') body.push(p(S.card + '. ' + t('Der Treiber wird für diesen Kernel gebaut, das dauert einige Minuten. Bleibt der Bildschirm nach dem Neustart schwarz, führt das Boot Environment von vorher zurück.', 'The driver is built for this kernel, this takes some minutes. If the screen stays black after the restart, the boot environment made before brings you back.')));
  else if (a.port) body.push(p(t('Der Server ist im ganzen Netz erreichbar. Bitte danach gleich öffnen und das Benutzerkonto anlegen.', 'The server can be reached in the whole network. Please open it right after that and create the user account.')));
  if (a.id === 'immich') {
    let l; const [ai, la] = select(t('Ausstattung', 'Features'), v => v ? t('Zusätzlich Gesichter und Suche nach Bildinhalt. 4 GB mehr, 8 GB RAM empfohlen.', 'Also faces and search by content. 4 GB more, 8 GB RAM recommended.') : t('Handy-Backup, Zeitachse, Alben und Karte.', 'Phone backup, timeline, albums and map.'), [['', t('Light, ohne KI', 'Light, without AI')], ['1', t('Mit KI', 'With AI')]]);
    body.push(la); let pool, media;
    if (S.immich) body.push(p(t('Vorhandene Fotos und Datenbank werden übernommen: ', 'Existing photos and database are taken over: ') + S.immich));
    else {
      [pool, l] = pools(t('Pool für Fotos und Datenbank', 'Pool for photos and database')); body.push(l);
      if (S.folders.length) { [media, l] = select(t('Vorhandener Fotoordner (freiwillig)', 'Existing photo folder (optional)'), t('Wird nur gelesen. In Immich als externe Bibliothek /mnt/media eintragen.', 'Only read. Enter it in Immich as external library /mnt/media.'), [['', t('keiner', 'none')], ...S.folders.map(f => [f, f])]); body.push(l); }
    }
    if (!await ask(t('Immich installieren?', 'Install Immich?'), body, t('Installieren', 'Install'))) return;
    o.ai = !!ai.value; if (pool) o.pool = pool.value; if (media && media.value) o.media = media.value;
  } else if (body.length && !await ask(a.name + t(' installieren?', ': install?'), body, t('Installieren', 'Install'))) return;
  if (sel) o.pool = sel.value;
  if (typeof o.model === 'function') o.model = o.model();
  start(o);
}
async function remove(a) {
  const s = a.id === 'immich' ? t('Fotos, Datenbank und Einstellungen bleiben auf dem Pool: ', 'Photos, database and settings stay on the pool: ') + a.data
    : a.id === 'portainer' ? t('Ihre Docker-Dienste laufen weiter, Einstellungen und Volumes bleiben auf dem Pool.', 'Your Docker services keep running, settings and volumes stay on the pool.')
    : a.id === 'ollama' ? t('Ollama und alle geladenen Modelle werden gelöscht. Goose braucht danach ein anderes Modell.', 'Ollama and all loaded models are deleted. Goose needs another model after that.')
    : a.id === 'jellyfin' ? t('Die Einstellungen von Jellyfin werden gelöscht, Ihre Filme und Ordner bleiben.', 'The settings of Jellyfin are deleted, your films and folders stay.') : t('Ihre Dateien und Projekte bleiben.', 'Your files and projects stay.');
  if (await ask(a.name + t(' entfernen?', ': remove?'), [p(s)], t('Entfernen', 'Remove'), 'danger')) start({ action: 'remove', id: a.id });
}
const go = (action, a) => start({ action, id: a.id });
async function open(a) { try { await api('open', { id: a.id }); } catch (e) { message(e.message, true); } }
async function start(o) { message(''); try { await api('start', o); seen = false; await poll(); } catch (e) { message(e.message, true); } }
async function load() { S = await api('list'); draw(); }
let timer = 0;
async function poll() {
  clearTimeout(timer);
  try {
    const was = J && J.running; J = await api('job');
    if (J.running && !was) draw(); else if (J.running) progress();
    else if (!seen) { seen = true; if (J.id === 'updates') { U = null; await load(); await search(); } else await load(); message(J.done ? J.log.slice(J.id === 'updates' ? -30 : -3).filter(x => J.id !== 'updates' || /: (fertig|done)$|neu starten|restart|aktuell|up to date/.test(x)).join('\n') : J.name + ': ' + J.error, !J.done); }
    if (J.running) timer = setTimeout(poll, 700);
  } catch (e) { timer = setTimeout(poll, 2000); }
}
load().then(poll).catch(e => message(e.message, true));
setTimeout(() => { if (!(J && J.running) && !$('ask').open) load().catch(() => {}); }, 6000);
