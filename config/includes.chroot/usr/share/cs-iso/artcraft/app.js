'use strict';
const key = location.hash.slice(1), $ = id => document.getElementById(id);
let S = null, J = null, F = null, shown = '', menu = '', seen = true, tab = 'have', kind = 'app';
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
  e.append(...kids.filter(x => x != null && x !== false && x !== ''));
  return e;
}
const btn = (text, f, cls, off) => el('button', { type: 'button', class: cls, disabled: off, onclick: f }, text), p = (...s) => el('p', {}, ...s);
function message(s, err) { const m = $('msg'); m.textContent = s || ''; m.hidden = !s; m.className = err ? 'err' : ''; if (s) m.scrollIntoView({ block: 'nearest' }); }
const fail = e => message(e.message, true);
function ask(title, text, yes) {
  return new Promise(done => {
    $('askTitle').textContent = title; $('askBody').replaceChildren(p(text)); $('askNo').textContent = t('Abbrechen', 'Cancel'); $('askYes').textContent = yes; $('askYes').className = 'danger';
    const d = $('ask'); let r = false; $('askNo').onclick = () => d.close(); $('askYes').onclick = () => { r = true; d.close(); }; d.onclose = () => done(r); d.showModal();
  });
}
const show = (id, kind) => { message(''); api('show', { id, kind }).catch(fail); };
async function run(id, action, kind) { message(''); menu = ''; try { await api('do', { id, action, kind }); seen = false; await poll(); } catch (e) { fail(e); } }
async function remove(id, name, kind) {
  menu = ''; draw();
  const x = { app: t('Das Programm wird entfernt. Eigene Dateien bleiben.', 'The program is removed. Your files stay.'), web: t('Die Web-App wird von diesem Rechner entfernt, auch für andere Geräte im Netz.', 'The web app is removed from this computer, also for other devices in the network.'), font: t('Texte mit dieser Schrift sehen danach anders aus.', 'Texts with this font look different afterwards.') }[kind];
  if (await ask(t(name + ' entfernen?', 'Remove ' + name + '?'), x, t('Entfernen', 'Remove'))) run(id, 'remove', kind);
}
const bar = () => el('div', { class: 'job', 'aria-live': 'polite' }, el('div', { class: 'bar' }, el('div', { id: 'fill' })), el('small', { id: 'line' }));
const running = () => !!(J && J.running), mine = (id, kind) => running() && J.id === id && J.action.endsWith('-' + kind);
function more(id, name, kind) {
  const k = kind + ':' + id;
  return [el('button', { type: 'button', class: 'dots', 'aria-label': t('Mehr', 'More'), 'aria-expanded': String(menu === k), onclick: e => { e.stopPropagation(); menu = menu === k ? '' : k; draw(); } }, '\u22ef'),
    menu === k && el('div', { class: 'menu', role: 'menu' }, btn(t('Entfernen \u2026', 'Remove \u2026'), () => remove(id, name, kind), '', running()))];
}
function row(a, kind) {
  const have = kind === 'app' ? a.app : a.web, c = el('article', {}, el('img', { src: a.id + '.svg', alt: '' }), el('div', { class: 'info' }, el('h3', {}, a.name, have && el('small', {}, have)), p(a.use)),
    el('div', { class: 'do' }, ...(have ? [btn(kind === 'app' ? t('Öffnen', 'Open') : t('Im Browser', 'In browser'), () => show(a.id, kind), 'go wide'), ...more(a.id, a.name, kind)] : [el('small', {}, kind === 'app' ? a.loadApp : a.loadWeb), btn(t('Laden', 'Get'), () => run(a.id, 'install', kind), 'wide', running())])));
  if (mine(a.id, kind)) c.append(bar());
  return c;
}
function font(name, use, size, have) {
  const h = el('h3', {}, name); if (have) h.style.fontFamily = '"' + name.replace(/["\\]/g, '') + '", sans-serif';   // an installed font shows itself
  const c = el('article', { class: 'font' }, el('div', { class: 'info' }, h, use && p(use)), el('div', { class: 'do' }, ...(have ? more(name, name, 'font') : [el('small', {}, size), btn(t('Laden', 'Get'), () => run(name, 'install', 'font'), 'wide', running())])));
  if (mine(name, 'font')) c.append(bar());
  return c;
}
const part = s => el('h2', { class: 'part' }, s), empty = (title, text, button) => el('article', { class: 'empty' }, title && el('h3', {}, title), p(text), button);
function available(k) {   // fonts that can be loaded
  if (!F) { k.push(el('article', { class: 'empty' }, p(t('Die Schriftenliste wird geladen \u2026', 'Loading the font list \u2026')), el('div', { class: 'bar' }, el('div', { class: 'wait' })))); return; }
  const l = F.list.filter(x => !S.fonts.includes(x.name));
  k.push(part(F.count ? F.count + t(' gefunden', ' found') + (F.count > F.list.length ? t(', die ersten ', ', the first ') + F.list.length : '') : $('q').value.trim() || $('style').value ? t('Nichts gefunden', 'Nothing found') : t('Empfohlen', 'Recommended')), ...l.map(x => font(x.name, x.use, x.size, false)));
}
const SUB = () => ({ app: t('Programme für Linux auf diesem Rechner.', 'Programs for Linux on this computer.'),
  web: t('Laufen im Browser, auch von anderen Geräten im Netz. Dort ist nichts zu installieren.', 'Run in the browser, also from other devices in the network. Nothing to install there.'),
  font: t('Freie Schriften für alle Programme deines Benutzers. Offene Programme zeigen sie nach einem Neustart.', 'Free fonts for all programs of your user. Open programs show them after a restart.') });
function go(a, b) { tab = a; kind = b; menu = ''; message(''); draw(); if (tab === 'add' && kind === 'font' && !F) search(); }
function draw() {   // tab: installed or available, kind: app, web app or font
  document.documentElement.lang = S.de ? 'de' : 'en'; const k = [], l = S.apps.filter(a => (kind !== 'web' || a.loadWeb) && !(kind === 'web' ? a.web : a.app) === (tab === 'add')).sort((a, b) => a.name.localeCompare(b.name));
  $('tabs').replaceChildren(...[['have', t('Installiert', 'Installed')], ['add', t('Verfügbar', 'Available')]].map(([v, n]) => el('button', { type: 'button', role: 'tab', 'aria-selected': String(tab === v), onclick: () => go(v, kind) }, n)));
  $('kinds').replaceChildren(...[['app', 'Apps'], ['web', 'Web-Apps'], ['font', t('Schriften', 'Fonts')]].map(([v, n]) => el('button', { type: 'button', 'aria-pressed': String(kind === v), onclick: () => go(tab, v) }, n)));
  $('sub').textContent = SUB()[kind] + (S.live ? ' ' + t('Im Live-System bleibt alles nur bis zum Ausschalten.', 'In the live system everything stays only until power off.') : '');
  $('search').hidden = tab !== 'add' || kind !== 'font'; $('q').placeholder = t('Schrift suchen' + (F ? ', ' + F.total + ' Familien' : ''), 'Search fonts' + (F ? ', ' + F.total + ' families' : ''));
  const more_ = () => btn(t('Verfügbare ansehen', 'Show available'), () => go('add', kind), 'go');
  if (kind === 'font') { if (tab === 'add') available(k); else k.push(...(S.fonts.length ? S.fonts.map(n => font(n, '', '', true)) : [empty(t('Noch keine Schrift geladen', 'No font loaded yet'), t('Die Schriften von Debian sind immer da. Hier kommen weitere dazu.', 'The fonts of Debian are always there. More can be added here.'), more_())])); }
  else if (l.length) k.push(...l.map(a => row(a, kind)));
  else k.push(tab === 'add' ? empty('', t('Alles ist installiert.', 'Everything is installed.')) : empty(t('Noch nichts geladen', 'Nothing loaded yet'), t('Büro und Medien von ArtCraft, kostenlos und ohne Konto.', 'Office and media apps of ArtCraft, free and without an account.'), more_()));
  $('main').replaceChildren(...k); progress();
}
let wait = 0, last = 0;
async function search() {
  const n = ++last;
  try {
    const r = await api('fonts', { q: $('q').value.trim(), kind: $('style').value }); if (n !== last) return;
    F = r; if (!$('style').options.length) $('style').append(el('option', { value: '' }, t('Alle Arten', 'All kinds')), ...r.kinds.map(([a, b]) => el('option', { value: a }, b)));
    if (tab === 'add' && kind === 'font') draw();
  } catch (e) { if (n === last) fail(e); }
}
$('q').oninput = () => { clearTimeout(wait); wait = setTimeout(search, 250); };
$('style').onchange = search;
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
    const was = running(); J = await api('job');
    if (J.running && !was) draw(); else if (J.running) progress();
    else if (!seen) {
      seen = true; await load(true);
      if (!J.done) message(J.error || J.name, true);
      else if (J.action === 'install-app' || J.action === 'install-web') show(J.id, J.action.split('-')[1]);   // loaded with a click: open it
    }
  } catch (e) { /* asks again */ }
  timer = setTimeout(poll, running() ? 700 : 4000);
}
document.onclick = () => { if (menu) { menu = ''; draw(); } };
document.onkeydown = e => { if (e.key === 'Escape' && menu) { menu = ''; draw(); } };
load().then(poll).catch(fail);
setInterval(() => { if (!running() && !menu && !$('ask').open) load().catch(() => {}); }, 4000);
