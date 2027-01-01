'use strict';
const T = {
  de: {pools: 'Pools', disks: 'Platten', msgs: 'Meldungen', cpu: 'CPU', ram: 'RAM', net: 'Netzwerk', io: 'Platten', ok: 'Alles in Ordnung', warn: 'Bitte ansehen', bad: 'Handeln nötig', lost: 'Keine Verbindung zu cs-status',
    up: 'läuft seit', cores: 'Kerne', cache: 'ZFS-Cache', of: 'von', used: 'belegt', free: 'frei', sys: 'Systemlaufwerk', none: 'Kein Pool importiert', wait: 'OpenZFS wird eingerichtet', noMsg: 'Keine Fehler gemeldet', solved: 'behoben', since: 'seit',
    disk: 'Platte', kind: 'Art', temp: 'Temp.', smart: 'SMART', rw: 'Lesen / Schreiben', err: 'Fehler', pool: 'Pool', SCRUB: 'Prüfung (Scrub)', RESILVER: 'Wiederherstellung (Resilver)', left: 'noch', d: 'T', nolink: 'kein Netz', times: '-mal',
    sm: {ok: 'gut', warn: 'Warnung', failed: 'Ausfall droht', standby: 'schläft'}, lv: ['unbekannt', 'gut', 'Warnung', 'Fehler'], hours: 'Betriebsstunden', awake: 'Bildschirm anlassen', upd1: 'Update vorhanden', upd: 'Updates vorhanden', fw: 'Eingeschränkt:', alerts: 'Alarme', aOff: 'Alarme aus', aBad: 'Alarme: nicht gesendet',
    aTitle: 'Alarme an die Administratoren', aOn: 'Fehler melden', aHow: 'cs-team schickt sie per Mail und Chat an alle globalen Administratoren. Jedes Problem wird einmal gemeldet, sobald es zwei Minuten besteht, und einmal, wenn es behoben ist.', aWhat: 'Was gemeldet wird', aYellow: 'Auch Warnungen (gelb), nicht nur Fehler', aWeek: 'Wochenbericht, montags um 8 Uhr',
    aSpace: 'Speicherplatz: melden ab', aTemp: 'Platten: melden ab', aAuto: 'automatisch, je nach Art der Platte', aWatch: 'Andere Rechner überwachen', aWatchH: 'Name oder Adresse, mit Komma getrennt. Zwei media-studio überwachen sich am besten gegenseitig, denn ein ausgefallener Rechner kann sich nicht selbst melden.',
    aTest: 'Testalarm senden', aSent: 'Gesendet. Bitte Mail und Chat prüfen.', aSave: 'Speichern', aCancel: 'Abbrechen', aLast: 'Zuletzt nicht gesendet: ', gr: {pool: 'Pools', disk: 'Platten (SMART, Temperatur)', space: 'Speicherplatz', backup: 'Snapshots und Replikation: fehlgeschlagen oder überfällig', service: 'Dienste (cs-team, napp-it cs ...)', system: 'CPU, Speicher, Hardware', watch: 'Andere Rechner'}},
  en: {pools: 'Pools', disks: 'Disks', msgs: 'Messages', cpu: 'CPU', ram: 'RAM', net: 'Network', io: 'Disks', ok: 'Everything is fine', warn: 'Please have a look', bad: 'Action needed', lost: 'No connection to cs-status',
    up: 'up for', cores: 'cores', cache: 'ZFS cache', of: 'of', used: 'used', free: 'free', sys: 'System drive', none: 'No pool imported', wait: 'OpenZFS is being set up', noMsg: 'No errors reported', solved: 'solved', since: 'since',
    disk: 'Disk', kind: 'Type', temp: 'Temp.', smart: 'SMART', rw: 'Read / write', err: 'Errors', pool: 'Pool', SCRUB: 'Scrub', RESILVER: 'Resilver', left: 'left:', d: 'd', nolink: 'no link', times: ' times',
    sm: {ok: 'good', warn: 'warning', failed: 'failing', standby: 'sleeping'}, lv: ['unknown', 'good', 'warning', 'error'], hours: 'power-on hours', awake: 'Keep screen on', upd1: 'update available', upd: 'updates available', fw: 'Restricted:', alerts: 'Alerts', aOff: 'Alerts off', aBad: 'Alerts: not sent',
    aTitle: 'Alerts to the administrators', aOn: 'Report errors', aHow: 'cs-team sends them by mail and chat to all global administrators. Every problem is reported once as soon as it has lasted two minutes, and once when it is solved.', aWhat: 'What is reported', aYellow: 'Warnings (yellow) too, not only errors', aWeek: 'Weekly report, on Mondays at 8',
    aSpace: 'Space: report from', aTemp: 'Disks: report from', aAuto: 'automatic, depending on the type of disk', aWatch: 'Watch other computers', aWatchH: 'Name or address, separated by commas. Two media-studio should watch each other, because a computer that is down cannot report itself.',
    aTest: 'Send a test alert', aSent: 'Sent. Please check mail and chat.', aSave: 'Save', aCancel: 'Cancel', aLast: 'Last one not sent: ', gr: {pool: 'Pools', disk: 'Disks (SMART, temperature)', space: 'Space', backup: 'Snapshots and replication: failed or overdue', service: 'Services (cs-team, napp-it cs ...)', system: 'CPU, memory, hardware', watch: 'Other computers'}}
};
let lang = navigator.language.startsWith('de') ? 'de' : 'en', last = null, bad = 0, peak = 200e6;
try { lang = localStorage.getItem('lang') || lang; } catch (e) { /* private window */ }
const q = new URLSearchParams(location.search).get('lang');
if (q === 'de' || q === 'en') lang = q;
const $ = id => document.getElementById(id);
const KEY = location.hash.slice(1); // only the window Status has one, see cs-status-window
const api = (p, body, signal) => fetch('/api/' + p, {method: body ? 'POST' : 'GET', headers: {'X-Key': KEY}, body: body && JSON.stringify(body), signal, cache: 'no-store'});
const esc = s => String(s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const t = k => T[lang][k];
const nf = (n, d) => n.toLocaleString(lang, {minimumFractionDigits: d, maximumFractionDigits: d});
function size(b, unit = 1024) {
  const u = unit === 1024 ? ['B', 'KiB', 'MiB', 'GiB', 'TiB', 'PiB'] : ['B', 'kB', 'MB', 'GB', 'TB', 'PB'];
  let i = 0;
  while (b >= unit && i < 5) { b /= unit; i++; }
  return nf(b, i && b < 10 ? 1 : 0) + ' ' + u[i];
}
const speed = b => b < 5e4 ? '0 MB/s' : b < 1e6 ? nf(b / 1e6, 1) + ' MB/s' : size(b, 1000) + '/s';
function span(s) {
  const d = Math.floor(s / 86400), h = Math.floor(s % 86400 / 3600), m = Math.floor(s % 3600 / 60);
  return (d ? d + ' ' + t('d') + ' ' : '') + (d || h ? h + ' h ' : '') + (d ? '' : m + ' min');
}
const clock = s => { const d = new Date(s * 1000), today = d.toDateString() === new Date().toDateString(); return d.toLocaleString(lang, today ? {hour: '2-digit', minute: '2-digit'} : {day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit'}); };
const lamp = l => `<span class="lamp l${l}" role="img" aria-label="${t('lv')[l]}"></span>`;

// --- gauges: 270 degrees, colored zones, needle
const pt = (r, a) => { const w = (a - 225) * Math.PI / 180; return (100 + r * Math.cos(w)).toFixed(1) + ' ' + (100 + r * Math.sin(w)).toFixed(1); };
const arc = (r, a, b) => `M${pt(r, a)}A${r} ${r} 0 ${b - a > 180 ? 1 : 0} 1 ${pt(r, b)}`;
function gauge(id, zones) {
  let s = '';
  for (let i = 0; i <= 10; i++) s += `<path class="tick" d="M${pt(66, i * 27)}L${pt(i % 5 ? 71 : 74, i * 27)}"/>`;
  const z = zones ? `<path class="z1" d="${arc(84, 0, zones[0] * 2.7 - 1)}"/><path class="z2" d="${arc(84, zones[0] * 2.7 + 1, zones[1] * 2.7 - 1)}"/><path class="z3" d="${arc(84, zones[1] * 2.7 + 1, 270)}"/>` : `<path class="z0" d="${arc(84, 0, 270)}"/>`;
  return `<figure id="${id}"><figcaption></figcaption><svg viewBox="0 0 200 176" aria-hidden="true">${z}${s}<g class="needle"><path d="M96 100L100 40L104 100Z"/></g><circle class="hub" cx="100" cy="100" r="8"/><text class="val" x="100" y="170"></text></svg><p class="sub"></p></figure>`;
}
function set(id, title, pct, val, sub) {
  const f = $(id);
  f.querySelector('figcaption').textContent = title;
  f.querySelector('.needle').style.transform = `rotate(${Math.max(0, Math.min(100, pct)) * 2.7 - 135}deg)`;
  f.querySelector('.val').textContent = val;
  f.querySelector('.sub').textContent = sub;
}

function draw(s) {
  document.documentElement.lang = lang;
  document.querySelectorAll('[data-t]').forEach(e => { e.textContent = t(e.dataset.t); });
  $('lang').textContent = lang === 'de' ? 'EN' : 'DE';
  $('awake').textContent = t('awake');
  const al = s.alert || {}; $('alerts').hidden = !KEY; $('alerts').textContent = !al.on ? t('aOff') : al.last && al.last !== 'ok' ? t('aBad') : t('alerts'); $('alerts').className = al.on && al.last && al.last !== 'ok' ? 'warn' : '';
  const word = ['', 'ok', 'warn', 'bad'][s.level];
  $('lamp').className = 'lamp big l' + s.level;
  $('lamp').setAttribute('aria-label', t('lv')[s.level]);
  $('host').textContent = s.host;
  $('verdict').textContent = t(word);
  document.title = ['', '🟢', '🟡', '🔴'][s.level] + ' ' + s.host + ' - Status';
  $('model').textContent = s.model + ', ' + s.cores + ' ' + t('cores');
  $('uptime').textContent = t('up') + ' ' + span(s.uptime);

  set('g-cpu', t('cpu'), s.cpu, nf(s.cpu, 0) + ' %', (s.cputemp ? s.cputemp + ' °C, ' : '') + 'Load ' + s.load);
  const mp = s.memtotal ? 100 * s.memused / s.memtotal : 0;
  set('g-ram', t('ram'), mp, nf(mp, 0) + ' %', size(s.memused) + ' ' + t('of') + ' ' + size(s.memtotal) + (s.arc > 0 ? ', ' + t('cache') + ' ' + size(s.arc) : ''));
  const n = [...s.nets].sort((a, b) => b.rx + b.tx - a.rx - a.tx || b.up - a.up || b.speed - a.speed)[0];
  if (n) {
    const top = n.speed || 125e6, now = Math.max(n.rx, n.tx);
    set('g-net', t('net'), 100 * now / top, speed(n.rx + n.tx), n.up ? n.name + (n.speed ? ' ' + nf(n.speed * 8 / 1e9, n.speed < 125e6 ? 1 : 0) + ' Gbit/s' : '') + ', ↓ ' + speed(n.rx) + ' ↑ ' + speed(n.tx) : t('nolink'));
  } else set('g-net', t('net'), 0, '-', t('nolink'));
  peak = Math.max(peak, s.read + s.write);
  set('g-io', t('io'), 100 * (s.read + s.write) / peak, speed(s.read + s.write), 'R ' + speed(s.read) + ', W ' + speed(s.write) + ', max. ' + speed(peak));

  const rp = s.rootsize ? Math.round(100 * s.rootused / s.rootsize) : 0;
  $('services').innerHTML = s.services.map(x => `<span>${lamp(x.level)}${esc(x.name)}</span>`).join('') + `<span>${lamp(rp >= 95 ? 3 : rp >= 88 ? 2 : 1)}${t('sys')} ${rp} %</span>` + (s.updates ? `<span>${lamp(0)}${s.updates} ${t(s.updates === 1 ? 'upd1' : 'upd')}</span>` : '') + ((s.blocked || []).length ? `<span>${lamp(0)}${t('fw')} ${esc(s.blocked.join(', '))}</span>` : '');

  $('pools').innerHTML = s.pools.length ? s.pools.map(p => `<article><div class="row">${lamp(p.level)}<b>${esc(p.name)}</b><span class="state s${p.level}">${esc(p.state)}</span><span class="end">${size(p.alloc)} ${t('of')} ${size(p.size)}</span></div>
    <div class="bar"><i data-w="${p.pct}" class="b${p.pct >= 92 ? 3 : p.pct >= 80 ? 2 : 1}"></i></div><p class="sub">${p.pct} % ${t('used')}, ${size(p.size - p.alloc)} ${t('free')}</p>
    ${p.scan ? `<div class="bar thin"><i data-w="${p.done}" class="b4"></i></div><p class="sub">${esc(t(p.scan) || p.scan)} ${nf(p.done, 1)} %${p.eta ? ', ' + t('left') + ' ' + span(p.eta + 59) : ''}</p>` : ''}</article>`).join('') : `<p class="empty">${s.zfs === 'wait' ? t('wait') : t('none')}</p>`;

  $('disks').innerHTML = `<thead><tr><th></th><th>${t('disk')}</th><th>${t('pool')}</th><th>${t('temp')}</th><th>${t('smart')}</th><th>${t('rw')}</th><th>${t('err')}</th></tr></thead><tbody>` + s.disks.map(d => {
    const e = d.errors[0] + d.errors[1] + d.errors[2];
    return `<tr title="${esc(d.serial)}${d.hours ? ', ' + nf(d.hours, 0) + ' ' + t('hours') : ''}"><td>${lamp(d.level)}</td><td><b>${esc(d.name)}</b> <small>${d.kind} ${size(d.size, 1000)}</small><br><small>${esc(d.model)}</small></td><td>${esc(d.pool) || '-'}${d.state && d.state !== 'ONLINE' ? `<br><span class="state s3">${esc(d.state)}</span>` : ''}</td><td>${d.temp ? d.temp + ' °C' : '-'}</td><td>${T[lang].sm[d.smart] || '-'}</td><td class="nw">${speed(d.read)}<br>${speed(d.write)}</td><td class="${e ? 's2' : ''}">${e}</td></tr>`;
  }).join('') + '</tbody>';

  $('msgs').innerHTML = s.msgs.length ? s.msgs.map(m => {
    const open = m.end === 0;
    return `<li class="${open ? '' : 'old'}">${lamp(open ? m.level : 1)}<time>${clock(m.time)}</time><span>${esc(m[lang])}${m.count > 1 ? ` <small>(${m.count}${t('times')})</small>` : ''}${open ? '' : ` <small>${t('solved')} ${clock(m.end)}</small>`}</span></li>`;
  }).join('') : `<li>${lamp(1)}<span>${t('noMsg')}</span></li>`;
  document.querySelectorAll('[data-w]').forEach(e => { e.style.width = Math.min(100, e.dataset.w) + '%'; });
  $('foot').textContent = s.version + ' · Linux ' + s.kernel + ' · ' + new Date(s.time * 1000).toLocaleTimeString(lang);
}

async function tick() {
  try {
    const c = new AbortController(), k = setTimeout(() => c.abort(), 8000);
    const r = await (KEY ? api('status', undefined, c.signal) : fetch('status.json', {signal: c.signal, cache: 'no-store'}));
    clearTimeout(k);
    if (!r.ok) throw r.status;
    last = await r.json();
    bad = 0;
    document.body.classList.remove('lost');
    draw(last);
  } catch (e) {
    if (++bad === 3) { // old values must not look like current ones
      document.body.classList.add('lost');
      $('lamp').className = 'lamp big l0';
      $('verdict').textContent = t('lost');
      document.title = '⚪ Status';
    }
  }
  setTimeout(tick, 2000);
}
// --- settings of the alerts, only in the window Status (it may ask for administrator rights), not in a browser
function el(tag, attr, ...kids) {   // text is never read as HTML
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attr || {})) if (k.startsWith('on')) e[k] = v; else if (v === true) e.setAttribute(k, ''); else if (v !== false && v != null) e.setAttribute(k, v);
  e.append(...kids.filter(x => x != null && x !== false)); return e;
}
async function settings() {
  const d = $('dlg'), f = d.querySelector('form'), note = el('p', {class: 'note', role: 'status'});
  let c; try { c = await (await api('alerts')).json(); } catch (e) { return; }
  const check = (on, text, id) => el('label', {class: 'check'}, el('input', {type: 'checkbox', checked: on, id}), text), box = Object.keys(T[lang].gr).map(g => [g, check(!c.off.includes(g), t('gr')[g])]);
  const num = (id, v, lo, hi, ph) => el('input', {id, type: 'number', min: lo, max: hi, value: v || '', placeholder: ph || '', class: 'num'});
  const say = (s, bad) => { note.textContent = s; note.className = bad ? 'note s3' : 'note s1'; }, lock = b => f.querySelectorAll('button').forEach(x => { x.disabled = b; });
  const post = async (p, body) => { lock(true); say('\u2026'); try { const r = await api(p, body), j = await r.json(); if (!r.ok) throw new Error(j.error); return true; } catch (e) { say(e.message, true); return false; } finally { lock(false); } };
  const values = () => ({on: $('aon').checked, off: box.filter(b => !b[1].firstChild.checked).map(b => b[0]), yellow: $('ayel').checked, weekly: $('aweek').checked, space: +$('aspace').value || 92, temp: +$('atemp').value || 0, watch: $('awatch').value.split(/[\s,;]+/).filter(Boolean), lang});
  d.querySelector('h2').textContent = t('aTitle');
  f.replaceChildren(check(c.on, t('aOn'), 'aon'), el('p', {class: 'sub'}, t('aHow')), last && last.alert.last && last.alert.last !== 'ok' && el('p', {class: 's3'}, t('aLast') + last.alert.last) || '', el('h3', {}, t('aWhat')), ...box.map(b => b[1]), el('hr'), check(c.yellow, t('aYellow'), 'ayel'), check(c.weekly, t('aWeek'), 'aweek'), el('hr'),
    el('label', {class: 'line'}, t('aSpace') + ' ', num('aspace', c.space, 50, 99), ' %'), el('label', {class: 'line'}, t('aTemp') + ' ', num('atemp', c.temp, 40, 95, 'auto'), ' \u00b0C ', el('small', {}, t('aAuto'))),
    el('label', {class: 'field'}, t('aWatch'), el('input', {id: 'awatch', type: 'text', value: c.watch.join(', '), placeholder: '192.168.2.20, nas.local', spellcheck: 'false'}), el('small', {}, t('aWatchH'))), note,
    el('div', {class: 'end'}, el('button', {type: 'button', onclick: async () => { if (await post('alerttest', {})) say(t('aSent')); }}, t('aTest')), el('span', {class: 'gap'}), el('button', {type: 'button', onclick: () => d.close()}, t('aCancel')), el('button', {type: 'submit', class: 'go', onclick: async e => { e.preventDefault(); if (await post('alerts', values())) d.close(); }}, t('aSave'))));
  d.showModal();
}
$('alerts').onclick = settings;
// --- keep the screen on, as long as the page is visible
let awake = false, lock = null;
try { awake = localStorage.getItem('awake') === '1'; } catch (e) { /* private window */ }
async function wake() {
  if (!navigator.wakeLock) { $('awake').hidden = true; return; }
  $('awake').setAttribute('aria-pressed', awake);
  if (!awake && lock) { await lock.release(); lock = null; }
  if (awake && document.visibilityState === 'visible') try { lock = await navigator.wakeLock.request('screen'); } catch (e) { /* not allowed now, next time when visible */ }
}
document.addEventListener('visibilitychange', wake);
$('awake').onclick = () => { awake = !awake; try { localStorage.setItem('awake', awake ? '1' : '0'); } catch (e) { /* private window */ } wake(); };
wake();
$('gauges').innerHTML = gauge('g-cpu', [70, 90]) + gauge('g-ram', [75, 90]) + gauge('g-net') + gauge('g-io');
$('lang').onclick = () => { lang = lang === 'de' ? 'en' : 'de'; try { localStorage.setItem('lang', lang); } catch (e) { /* private window */ } if (last) draw(last); };
tick();
