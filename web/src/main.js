// Skrifter ligger hos oss selv (ingen forespørsler til Google Fonts)
import '@fontsource/barlow/latin-400.css';
import '@fontsource/barlow/latin-ext-400.css';
import '@fontsource/barlow/latin-500.css';
import '@fontsource/barlow/latin-ext-500.css';
import '@fontsource/barlow/latin-600.css';
import '@fontsource/barlow/latin-ext-600.css';
import '@fontsource/barlow-semi-condensed/latin-500.css';
import '@fontsource/barlow-semi-condensed/latin-ext-500.css';
import '@fontsource/barlow-semi-condensed/latin-600.css';
import '@fontsource/barlow-semi-condensed/latin-ext-600.css';
import '@fontsource/barlow-semi-condensed/latin-700.css';
import '@fontsource/barlow-semi-condensed/latin-ext-700.css';
import './style.css';
import { createProvider } from './data/provider.js';
import { START, END, addDays, diffDays, clampDay, TOTAL_DAYS, derivePositions, morphFront, echRank } from './data/temporal.js';
import { createMap } from './map.js';
import { createTimeline } from './timeline.js';
import { createTree } from './tree.js';
import { createEventTree } from './eventtree.js';
import { introHTML, unitHTML, eventHTML, aboutHTML, legendHTML, equipmentHTML, aggregateHTML } from './panels.js';
import { aggregate, tankTotal } from './data/equipment.js';
import { createStats } from './stats.js';
import { sideOf } from './symbols.js';
import { snapSoviet } from './data/sides.js';
import { longDate, weekday, h } from './format.js';
import { t, L, setLang, onLang, applyStatic } from './i18n.js';
import { APP_VERSION } from './version.js';

const $ = (id) => document.getElementById(id);
const ui = { date: $('dateLabel'), dayno: $('dayLabel'), cov: $('coverage'), detail: $('detail'), pick: $('datePick'), play: $('btnPlay'),
  speed: $('speed'), ech: $('echelon'), loading: $('loading'), left: $('left') };

const st = { focus: 'de', day: START, unit: null, event: null, phase: null, units: [], byId: new Map(), kids: new Map(), events: [], equip: {}, playing: false, reqId: 0 };
let T = {};
const eqCache = new Map();
const getEquip = (day) => { if (!eqCache.has(day)) { eqCache.set(day, P.equipment(day)); if (eqCache.size > 60) eqCache.delete(eqCache.keys().next().value); } return eqCache.get(day); };
let P, init, map, tl, tree, evTree, stats, tab = 'oob', view = 'map';
const evCache = new Map();
const unitCache = new Map();
const getEvent = (id) => { if (!evCache.has(id)) evCache.set(id, P.event(id)); return evCache.get(id); };
const getUnit = (id) => { if (!unitCache.has(id)) unitCache.set(id, P.unit(id)); return unitCache.get(id); };

async function boot() {
  applyStatic();
  try {
    P = await createProvider();
    const [ini, basemap] = await Promise.all([P.init(), fetch('data/basemap.json').then((r) => r.json())]);
    init = { ...ini, mode: P.mode };
    T = Object.fromEntries((init.eqTypes || []).map((t) => [t.id, t]));
    map = createMap($('map'), $('tip'), { basemap, cities: init.cities });
    map.on('unit', selectUnit);
    map.on('event', selectEvent);
    tl = createTimeline($('tl'), init.events, { onDate: (d) => setDay(d), onEvent: selectEvent });
    tree = createTree($('tree'), { onSelect: (id) => { selectUnit(id); ui.left.classList.remove('open'); }, templates: init.templates });
    evTree = createEventTree($('evtree'), { onSelect: (id) => { selectEvent(id); ui.left.classList.remove('open'); } });
    evTree.setEvents(init.events);
    stats = createStats($('stats'), { onDate: (d) => setDay(d) });
    stats.setTypes(T);
    bindUI();
    const hm = HASH.exec(location.hash);
    let f0 = hm?.[3] ? 'su' : null;
    if (!f0) { try { f0 = localStorage.getItem('focus'); } catch { /* privat modus */ } }
    setFocus(f0 === 'su' ? 'su' : 'de', false);
    if (hm?.[2]) setView('stats');
    await setDay(hm ? clampDay(hm[1]) : START, true);
    ui.loading.hidden = true;
  } catch (err) {
    ui.loading.textContent = t('loadErr') + err.message;
    console.error(err);
  }
}

let lastSlow = 0;
async function setDay(day, force = false) {
  day = clampDay(day);
  if (day === st.day && !force) return;
  st.day = day;
  const id = ++st.reqId;
  ui.date.textContent = longDate(day);
  ui.dayno.textContent = t('dayOf', weekday(day), diffDays(day, START) + 1, TOTAL_DAYS);
  ui.pick.value = day;
  tl.set(day, st.event);
  writeHash();
  if (view === 'stats') stats.setDay(day);
  const [state, pair] = await Promise.all([P.state(day), P.frontline(day)]);
  if (id !== st.reqId) return; // utdatert svar
  // navn på valgt språk; originalnavnet beholdes for søk
  st.units = state.units.map((u) => ({ ...u, name_orig: u.name, name: L(u, 'name') || u.name, short: L(u, 'short') || u.short }));
  snapSoviet(st.units, morphFront(pair), day); // sovjetiske spor på riktig side av den skjematiske fronten
  const { byId, kids } = derivePositions(st.units);
  st.byId = byId; st.kids = kids;
  for (const u of st.units) { const a = st.equip[u.id]?.actual; if (a) { u.tanks = tankTotal(a.items); u.tanksDate = a.date; } }
  st.events = state.events;
  const gfx = await eventGraphics(day);
  if (id !== st.reqId) return;
  map.update({ units: st.units, front: morphFront(pair), events: st.events, eventGfx: gfx, selected: st.unit, selEvent: st.event, threshold: ui.ech.value, day });
  const now = performance.now();
  if (!st.playing || now - lastSlow > 300) { lastSlow = now; slowUpdates(); }
}

async function slowUpdates() {
  const day = st.day;
  st.equip = await getEquip(day).catch(() => ({}));
  if (day !== st.day) return;
  tree.setUnits(focusUnits());
  if (st.unit) tree.select(st.unit, false);
  evTree.setDay(day);
  renderCoverage();
  renderDetail();
  if (view === 'stats') updateWeapons();
}

async function eventGraphics(day) {
  const pick = (e) => {
    if (!e.phases?.length) return null;
    if (st.event === e.id && st.phase != null) return e.phases[st.phase];
    let ph = null;
    for (const p of e.phases) if (p.date <= day) ph = p;
    return ph || (day >= e.start && day <= e.end ? e.phases[0] : null);
  };
  const ids = new Set(st.events.filter((e) => e.importance <= 2).map((e) => e.id));
  if (st.event) ids.add(st.event);
  const arrows = [], areas = [];
  for (const id of ids) {
    const e = await getEvent(id);
    const inPeriod = day >= e.start && day <= e.end;
    if (!inPeriod && st.event !== id) continue;
    const ph = pick(e);
    if (ph) { arrows.push(...(ph.arrows || [])); areas.push(...(ph.areas || [])); }
  }
  return { arrows, areas };
}

function renderCoverage() {
  const lv = t('covLevels');
  ui.cov.innerHTML = Object.entries(lv).map(([e, label]) => {
    const list = focusUnits().filter((u) => u.echelon === e);
    const own = list.filter((u) => u.pos).length;
    const cls = own ? 'on' : list.length ? 'part' : '';
    return `<span class="chip ${cls}" title="${h(t('covChip', list.length, own))}">${h(label)}</span>`;
  }).join('');
}

function coverageLines() {
  return Object.entries(t('covNames')).map(([e, label]) => {
    const list = focusUnits().filter((u) => u.echelon === e);
    if (!list.length) return null;
    const own = list.filter((u) => u.pos).length, tpl = list.filter((u) => u.template).length;
    return t('covLine', label, list.length, own, tpl);
  }).filter(Boolean).concat(focusUnits().some((u) => u.echelon === 'division') ? [] : [t('covNoDiv')]);
}

let detailToken = 0;
async function renderDetail() {
  const tok = ++detailToken;
  if (st.unit) {
    const d = await getUnit(st.unit).catch(() => null);
    if (tok !== detailToken) return;
    if (!d) { st.unit = null; return renderDetail(); }
    const cur = st.byId.get(st.unit);
    if (cur && cur.parent) cur.parentName = st.byId.get(cur.parent)?.name;
    if (cur && cur.support) cur.supportName = st.byId.get(cur.support)?.name;
    const hasOwn = d.equipment && (d.equipment.reports?.length || d.equipment.establishments?.length);
    const extra = hasOwn ? equipmentHTML(d.equipment, T, st.day)
      : cur && echRank(cur.echelon) < echRank('division') ? aggregateHTML(aggregate(st.unit, st.kids, st.equip), T, st.day) : '';
    ui.detail.innerHTML = unitHTML(d, cur, st.day, extra);
  } else if (st.event) {
    const e = await getEvent(st.event);
    if (tok !== detailToken) return;
    ui.detail.innerHTML = eventHTML(e, st.phase, st.day, st.focus);
  } else {
    ui.detail.innerHTML = introHTML(st.day, st.events, coverageLines());
  }
}

const FOCUS_K = { army_group: 1.3, army: 2, corps: 3, division: 5, brigade: 6, regiment: 10, battalion: 25, company: 60, platoon: 150, squad: 300 };
async function selectUnit(id) {
  const u = st.byId.get(id);
  if (u && sideOf(u) !== st.focus) setFocus(sideOf(u)); // klikk på en avdeling på den andre siden bytter fokus
  st.unit = id; st.event = null; st.phase = null;
  if (u?.p) map.focus(u.p.lon, u.p.lat, FOCUS_K[u.echelon]);
  if (u && ui.ech.value !== 'auto' && echRank(u.echelon) > echRank(ui.ech.value) && echRank(u.echelon) <= echRank('division')) ui.ech.value = u.echelon;
  tree.select(id);
  evTree.select(null);
  map.update({ selected: id, selEvent: null, evDetail: null, eventGfx: await eventGraphics(st.day) });
  tl.set(st.day, null);
  renderDetail();
}

async function selectEvent(id) {
  const e = await getEvent(id);
  st.event = id; st.unit = null; st.phase = null;
  tree.select(null, false);
  if (st.day < e.start || st.day > e.end) await setDay(e.phases?.[0]?.date && e.phases[0].date >= e.start ? e.phases[0].date : e.start);
  evTree.select(id);
  const pts = [];
  for (const ph of e.phases || []) { for (const a of ph.arrows || []) pts.push(...a.coords); for (const a of ph.areas || []) pts.push(...a.coords); }
  for (const c of e.children || []) if (c.lon != null) pts.push([c.lon, c.lat]);
  for (const k of e.chronology || []) if (k.lon != null) pts.push([k.lon, k.lat]);
  if (e.lon != null) pts.push([e.lon, e.lat]);
  if (pts.length > 1) map.fitTo(pts); else if (e.lon != null) map.focus(e.lon, e.lat, e.kind === 'engagement' ? 7 : 4);
  map.update({ selected: null, selEvent: id, evDetail: e, eventGfx: await eventGraphics(st.day) });
  tl.set(st.day, id);
  renderDetail();
}

function stepDays(n) { setDay(addDays(st.day, n)); }

// ------------------------------------------------------------------ visning: kart eller statistikk
const HASH = /^#(\d{4}-\d{2}-\d{2})(\/stats)?(\/su)?$/;
function writeHash() { try { history.replaceState(null, '', '#' + st.day + (view === 'stats' ? '/stats' : '') + (st.focus === 'su' ? '/su' : '')); } catch { /* sandbox */ } }
/** Avdelingene på siden med fokus (slagorden, dekning, materiell). */
const focusUnits = () => st.units.filter((u) => sideOf(u) === st.focus);
/** Fokus på én side: slagorden, detaljer, tegnforklaring og statistikk følger den; begge sider står på kartet. */
function setFocus(side, update = true) {
  st.focus = side;
  for (const b of document.querySelectorAll('[data-focus]')) b.setAttribute('aria-pressed', String(b.dataset.focus === side));
  document.body.dataset.focus = side;
  try { localStorage.setItem('focus', side); } catch { /* privat modus */ }
  $('legend').innerHTML = legendHTML(side);
  stats.setFocus(side);
  map.update({ focus: side });
  if (!update) return;
  writeHash();
  const cur = st.unit && st.byId.get(st.unit);
  if (cur && sideOf(cur) !== side) { st.unit = null; map.update({ selected: null }); }
  tree.search($('search').value);
  tree.setUnits(focusUnits());
  renderCoverage();
  renderDetail();
  if (view === 'stats') updateWeapons();
}
function setView(v) {
  view = v;
  const s = v === 'stats';
  $('stage').hidden = s; $('stats').hidden = !s;
  document.body.classList.toggle('view-stats', s);
  for (const b of document.querySelectorAll('[data-view]')) b.setAttribute('aria-pressed', String(b.dataset.view === v));
  writeHash();
  if (!s) return;
  if (!stats.hasData()) {
    stats.refresh();
    P.stats().then((d) => { stats.setData(d); stats.setDay(st.day); updateWeapons(); }).catch((err) => { stats.setError(err.message); console.error(err); });
  } else { stats.setDay(st.day); updateWeapons(); }
}
/** Våpentyper i databasen: sum over alle divisjoner med materielldata på dagen. */
function updateWeapons() {
  if (!stats.hasData()) return;
  if (st.focus === 'su') return stats.setWeapons(null, T, '', t('noWeapSu'));
  const k = new Map(st.kids);
  k.set('__front', focusUnits().filter((u) => !u.parent || !st.byId.has(u.parent)));
  const sum = aggregate('__front', k, st.equip);
  stats.setWeapons(sum, T, t('aggNote', sum.divisions, longDate(st.day), sum.withActual, sum.withAuthorized, sum.typical, sum.without));
}

let raf = 0, last = 0, acc = 0;
function togglePlay(force) {
  st.playing = force ?? !st.playing;
  ui.play.textContent = st.playing ? '❚❚' : '▶';
  ui.play.setAttribute('aria-label', t(st.playing ? 'pause' : 'play'));
  if (st.playing) {
    if (st.day >= END) setDay(START);
    last = performance.now(); acc = 0;
    const loop = (t) => {
      if (!st.playing) return;
      acc += ((t - last) / 1000) * +ui.speed.value; last = t;
      if (acc >= 1) { const n = Math.floor(acc); acc -= n; const nd = addDays(st.day, n); setDay(nd); if (nd >= END) { togglePlay(false); slowUpdates(); return; } }
      raf = requestAnimationFrame(loop);
    };
    raf = requestAnimationFrame(loop);
  } else { cancelAnimationFrame(raf); slowUpdates(); }
}

function bindUI() {
  ui.play.onclick = () => togglePlay();
  $('btnPrev').onclick = () => stepDays(-1);
  $('btnNext').onclick = () => stepDays(1);
  $('btnBack').onclick = () => stepDays(-7);
  $('btnFwd').onclick = () => stepDays(7);
  ui.pick.onchange = () => ui.pick.value && setDay(ui.pick.value);
  ui.ech.onchange = () => map.update({ threshold: ui.ech.value });
  $('optFront').onchange = (e) => map.update({ showFront: e.target.checked });
  $('optEvents').onchange = (e) => map.update({ showEvents: e.target.checked });
  $('optAir').onchange = (e) => map.update({ showAir: e.target.checked });
  $('optBorders').onchange = (e) => map.setBorders(e.target.checked);
  $('btnReset').onclick = () => map.reset();
  $('search').oninput = (e) => (tab === 'battles' ? evTree : tree).search(e.target.value);
  const setTab = (name) => {
    tab = name;
    const b = name === 'battles';
    $('tabOob').setAttribute('aria-selected', String(!b)); $('tabBattles').setAttribute('aria-selected', String(b));
    $('tree').hidden = b; $('evtree').hidden = !b; $('onlyActiveWrap').hidden = !b;
    $('search').dataset.i18nAttr = b ? 'placeholder:searchBattlesPh,aria-label:battlesAria' : 'placeholder:searchPh,aria-label:searchAria';
    applyStatic($('left'));
    $('search').value = ''; tree.search(''); evTree.search('');
    if (b) evTree.select(st.event);
  };
  $('tabOob').onclick = () => setTab('oob');
  $('tabBattles').onclick = () => setTab('battles');
  $('onlyActive').onchange = (e) => evTree.setOnlyActive(e.target.checked);
  $('btnTree').onclick = () => ui.left.classList.toggle('open');
  $('btnTreeClose').onclick = () => ui.left.classList.remove('open');
  const about = $('about');
  const renderAbout = () => { about.innerHTML = aboutHTML(init); $('aboutClose').onclick = () => about.close(); };
  $('btnAbout').onclick = () => { renderAbout(); about.showModal(); };
  // språkvalg: engelsk standard, norsk valgfritt
  for (const b of document.querySelectorAll('[data-lang]')) b.onclick = () => setLang(b.dataset.lang);
  for (const b of document.querySelectorAll('[data-view]')) b.onclick = () => setView(b.dataset.view);
  for (const b of document.querySelectorAll('[data-focus]')) b.onclick = () => setFocus(b.dataset.focus);
  const showVersion = () => { const v = $('appVer'); v.textContent = 'v' + APP_VERSION; v.title = t('verTip', APP_VERSION, init.meta?.version || '–'); };
  showVersion();
  onLang(() => {
    applyStatic();
    showVersion();
    ui.play.setAttribute('aria-label', t(st.playing ? 'pause' : 'play'));
    $('legend').innerHTML = legendHTML(st.focus);
    tl.refresh();
    evTree.refresh();
    if (about.open) renderAbout();
    if (stats.hasData()) stats.refresh();
    setDay(st.day, true).then(() => { if (st.playing) slowUpdates(); });
  });
  ui.detail.addEventListener('click', (ev) => {
    const u = ev.target.closest('[data-unit]'); if (u) return selectUnit(u.dataset.unit);
    const e = ev.target.closest('[data-event]'); if (e) return selectEvent(e.dataset.event);
    const dt = ev.target.closest('[data-date]');
    if (dt && st.event) {
      getEvent(st.event).then((evd) => { const k = (evd.chronology || []).find((x) => x.date === dt.dataset.date); if (k?.lon != null) map.focus(k.lon, k.lat, map.zoomLevel()); });
      st.phase = null;
      return setDay(dt.dataset.date, true);
    }
    const ph = ev.target.closest('[data-phase]');
    if (ph && st.event) { getEvent(st.event).then(async (evd) => { st.phase = +ph.dataset.phase; await setDay(evd.phases[st.phase].date, true); renderDetail(); }); }
  });
  $('map').addEventListener('click', () => { if (st.unit || st.event) { st.unit = null; st.event = null; st.phase = null; map.update({ selected: null, selEvent: null, evDetail: null }); tree.select(null, false); evTree.select(null); tl.set(st.day, null); setDay(st.day, true); } });
  document.addEventListener('keydown', (ev) => {
    if (ev.target.matches('input, select, textarea') || ev.target.id === 'tl') return;
    if (ev.key === ' ' && ev.target.closest('button, summary, a')) return; // mellomrom aktiverer knappen
    if (ev.key === ' ') { togglePlay(); ev.preventDefault(); }
    else if (ev.key === 'ArrowRight') { stepDays(ev.shiftKey ? 7 : 1); ev.preventDefault(); }
    else if (ev.key === 'ArrowLeft') { stepDays(ev.shiftKey ? -7 : -1); ev.preventDefault(); }
    else if (ev.key === 'Escape') { ui.left.classList.remove('open'); }
  });
  window.addEventListener('hashchange', () => {
    const hm = HASH.exec(location.hash); if (!hm) return;
    if ((hm[2] ? 'stats' : 'map') !== view) setView(hm[2] ? 'stats' : 'map');
    if ((hm[3] ? 'su' : 'de') !== st.focus) setFocus(hm[3] ? 'su' : 'de');
    if (hm[1] !== st.day) setDay(hm[1]);
  });
}

boot();
