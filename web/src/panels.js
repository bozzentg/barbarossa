// Detaljpanel (enhet/hendelse/intro), «Om dataene» og tegnforklaring. Alle tekster går via i18n.
import { iconSVG, markOf } from './symbols.js';
import { APP_VERSION } from './version.js';
import { TANK_IDS, ACTUAL_VALID_DAYS } from './data/equipment.js';
import { diffDays } from './data/temporal.js';
import { h, longDate, period, validPeriod, fmtN } from './format.js';
import { t, tm, L, evName } from './i18n.js';
import { evIconSVG } from './evicons.js';

/** Bare http(s)-lenker fra dataene blir klikkbare (aldri javascript: o.l.). */
const safeUrl = (u) => (/^https?:\/\//i.test(u || '') ? u : '');
/** Våpennavn som lenke til artikkelen om våpenet (når den finnes). */
export const wlink = (ty, text) => (safeUrl(ty?.url) ? `<a class="wlink" href="${h(ty.url)}" target="_blank" rel="noopener noreferrer">${h(text)}</a>` : h(text));
export const srcHTML = (s) => { const title = L(s, 'title'), note = L(s, 'note'), url = safeUrl(s.url);
  return `<p class="src"><span class="role">${h(tm('role', s.role))}</span>${url ? `<a href="${h(url)}" target="_blank" rel="noopener">${h(title)}</a>` : h(title)}` +
  `${s.signature ? ` · <b>${h(s.signature)}</b>` : ''}${s.archive ? ` · ${h(s.archive)}` : ''}${note ? `<br><span style="color:var(--muted)">${h(note)}</span>` : ''}</p>`; };
const lnkUnit = (id, txt) => `<button class="lnk" data-unit="${h(id)}">${h(txt || id)}</button>`;
const lnkEvent = (id, txt) => `<button class="lnk" data-event="${h(id)}">${h(txt)}</button>`;

export function introHTML(day, events, coverage) {
  return `<div class="intro"><h2>${h(longDate(day))}</h2>
  <p>${h(t('introText'))}</p>
  <h3>${h(t('ongoing'))}</h3>
  ${events.length ? `<ul class="evlist">${events.map((e) => `<li>${evIconSVG(e.kind, 13)} ${lnkEvent(e.id, evName(e))} <span style="color:var(--muted)">${h(period(e.start, e.end))}</span></li>`).join('')}</ul>` : `<p class="empty">${h(t('noEvents'))}</p>`}
  <h3>${h(t('covToday'))}</h3>
  <ul>${coverage.map((c) => `<li>${h(c)}</li>`).join('')}</ul>
  <p class="note">${h(t('introNote'))}</p></div>`;
}

// ------------------------------------------------------------------ våpen og materiell
export const CAT_ORDER = ['personell', 'stridsvogn', 'selvdrevet skyts', 'panserbil', 'pansret personellkjøretøy', 'artilleri', 'infanteriskyts',
  'panservern', 'bombekaster', 'maskingevær', 'kjøretøy', 'hester', 'stormkanon', 'panserjager', 'luftvern', 'rakettartilleri', 'håndvåpen', 'fly'];

export function barsHTML(items, T) {
  const rows = [...TANK_IDS, 'sig33sf'].filter((k) => items[k]).map((k) => [k, items[k]]);
  if (!rows.length) return '';
  const max = Math.max(...rows.map((r) => r[1]));
  const total = TANK_IDS.reduce((a, k) => a + (items[k] || 0), 0);
  return `<div class="bars" role="img" aria-label="${h(t('tanksAria'))}">${rows.map(([k, v]) => `<div class="bar-row" title="${h(L(T[k], 'description'))}">
    <span class="bl">${wlink(T[k], L(T[k], 'name') || k)}</span><span class="bt"><span class="bf" style="width:${((v / max) * 100).toFixed(1)}%"></span></span><span class="bv">${fmtN(v)}</span></div>`).join('')}
    <div class="bar-sum">${h(t('tanksTotal'))}<b>${fmtN(total)}</b></div></div>`;
}

export function tableHTML(rows, T, opts = {}) {
  const byCat = new Map();
  for (const r of rows) { const ty = T[r.equipment]; if (!ty || (opts.skipTanks && (ty.category === 'stridsvogn' || ty.category === 'selvdrevet skyts'))) continue;
    if (!byCat.has(ty.category)) byCat.set(ty.category, []); byCat.get(ty.category).push({ ...r, t: ty }); }
  const cats = [...byCat.keys()].sort((a, b) => CAT_ORDER.indexOf(a) - CAT_ORDER.indexOf(b));
  if (!cats.length) return '';
  return `<table class="eq">${cats.map((c) => `<tr class="cat"><td colspan="2">${h(tm('cats', c))}</td></tr>` + byCat.get(c).sort((a, b) => a.t.sort - b.t.sort)
    .map((r) => { const nm = L(r.t, 'name'), note = L(r, 'note');
      return `<tr title="${h(L(r.t, 'description'))}"><td>${wlink(r.t, nm)}${r.t.name_de && r.t.name_de !== nm ? `<small>${h(r.t.name_de)}</small>` : ''}${note ? `<small class="nt">${h(note)}</small>` : ''}</td>
      <td class="num">${fmtN(r.quantity)}${r.base_quantity != null && r.base_quantity !== r.quantity ? `<small>${h(t('standard'))} ${fmtN(r.base_quantity)}</small>` : ''}</td></tr>`; }).join('')).join('')}</table>`;
}

export function equipmentHTML(eq, T, day) {
  if (!eq || (!eq.reports?.length && !eq.establishments?.length)) return '';
  let s = `<h3>${h(t('eqTitle'))}</h3>`;
  const rep = [...(eq.reports || [])].filter((r) => r.date <= day).pop() || eq.reports?.[0];
  if (rep) {
    const age = diffDays(day, rep.date);
    s += `<div class="badges"><span class="badge ok">${h(t('eqActual', longDate(rep.date)))}</span><span class="badge">${h(tm('conf', rep.confidence))}</span></div>`;
    if (age > ACTUAL_VALID_DAYS || age < 0) s += `<p class="note">${h(t('eqStale', longDate(rep.date)))}</p>`;
    s += barsHTML(Object.fromEntries(rep.items.map((i) => [i.equipment, i.quantity])), T);
    s += tableHTML(rep.items, T, { skipTanks: true });
    if (rep.note) s += `<p class="note">${h(L(rep, 'note'))}</p>`;
    const notes = rep.items.filter((i) => i.note && (T[i.equipment]?.category === 'stridsvogn'));
    if (notes.length) s += `<p class="note">${h(t('eqDiff'))}${notes.map((i) => `${h(L(T[i.equipment], 'name'))} – ${h(L(i, 'note'))}`).join('; ')}.</p>`;
  }
  const est = (eq.establishments || []).find((e) => e.from_ <= day && (!e.to || day < e.to)) || eq.establishments?.[0];
  if (est) {
    const typical = est.basis === 'typical';
    s += `<div class="badges"><span class="badge warn">${h(t(typical ? 'eqTypical' : 'eqAuth'))}</span><span class="badge">${h(L(est, 'name'))}</span></div>`;
    s += tableHTML(est.items, T);
    if (est.unit_note) s += `<p class="note">${h(t('eqThisDiv'))}${h(L(est, 'unit_note'))}</p>`;
    s += `<p class="note">${h(L(est, 'note') || '')} ${h(t('eqAuthNote'))}</p>`;
  }
  return s;
}

export function aggregateHTML(sum, T, day) {
  if (!sum.divisions && !sum.withAuthorized && !sum.withActual) return '';
  let s = `<h3>${h(t('aggTitle'))}</h3>
    <p class="note">${h(t('aggNote', sum.divisions, longDate(day), sum.withActual, sum.withAuthorized, sum.typical, sum.without))}</p>`;
  if (Object.keys(sum.actual).length) s += `<div class="badges"><span class="badge ok">${h(t('aggActual'))}</span></div>` + barsHTML(sum.actual, T);
  const rows = Object.entries(sum.best).map(([equipment, quantity]) => ({ equipment, quantity }));
  if (rows.length) s += `<div class="badges"><span class="badge warn">${h(t('aggBest'))}</span></div>` + tableHTML(rows, T, { skipTanks: true });
  return s;
}

export function unitHTML(d, cur, day, extra = '') {
  const u = d.unit;
  const nm = cur ? cur.name : (L(d.names[0], 'name') || u.id);
  const pos = cur?.p;
  const kidsNow = d.subordinates.filter((s) => s.from <= day && (!s.to || day < s.to));
  return `<div class="hd">${iconSVG({ ...u, type: u.type || u.unit_type }, 30)}<div><h2>${h(nm)}</h2>
    <p class="alt">${h((u.type || u.unit_type) === 'air' && u.echelon === 'army' ? t(u.nation === 'SU' ? 'airArmy' : 'airFleet') : u.nation === 'SU' && u.echelon === 'army_group' ? t('frontEch') : tm('ech', u.echelon))} · ${h(tm('type', u.type || u.unit_type))} · ${h(tm('nation', u.nation))}${u.branch ? ' · ' + h(u.branch) : ''}</p></div></div>
  <div class="badges">${markOf(u) ? `<span class="badge br-${markOf(u)}">${{ ss: 'Waffen-SS', lw: 'Luftwaffe', vvs: 'VVS' }[markOf(u)]}</span>` : ''}<span class="badge ${u.confidence === 'high' ? 'ok' : 'warn'}">${h(tm('conf', u.confidence))}</span>
    ${pos ? `<span class="badge">${h(tm('mode', pos.mode))}</span><span class="badge">${h(tm('status', pos.status))}</span>` : ''}
    ${pos && pos.precision === 'schematic' || pos?.mode === 'derived' || pos?.mode === 'centroid' || pos?.mode === 'snapped' ? `<span class="badge warn">${h(t('schematicPlace'))}</span>` : ''}</div>
  ${cur ? `<dl class="kv"><dt>${h(t('date'))}</dt><dd>${h(longDate(day))}</dd>
    <dt>${h(t('subordinated'))}</dt><dd>${cur.parent ? lnkUnit(cur.parent, cur.parentName) : '–'}</dd>
    ${cur.support ? `<dt>${h(t('supports'))}</dt><dd>${lnkUnit(cur.support, cur.supportName || cur.support)}</dd>` : ''}
    <dt>${h(t('commander'))}</dt><dd>${h(cur.commander || '–')}</dd>
    ${pos ? `<dt>${h(t('position'))}</dt><dd>${h(t('posFmt', pos.lat.toFixed(2), pos.lon.toFixed(2)))}</dd>` : ''}</dl>` : `<p class="note">${h(t('notActive', longDate(day)))}</p>`}
  ${u.fate ? `<h3>${h(t('fate'))}</h3><p>${h(L(u, 'fate'))}</p>` : ''}
  ${u.description ? `<p>${h(L(u, 'description'))}</p>` : ''}
  ${kidsNow.length ? `<h3>${h(t('subsNow', kidsNow.length))}</h3><p>${kidsNow.map((s) => lnkUnit(s.unit, L(s, 'unitName'))).join(', ')}</p>` : ''}
  ${extra}
  ${d.names.length > 1 ? `<h3>${h(t('nameHist'))}</h3><table class="hist">${d.names.map((n) => `<tr><td>${h(validPeriod(n.from, n.to))}</td><td>${h(L(n, 'name'))}</td></tr>`).join('')}</table>` : ''}
  ${d.commanders.length ? `<h3>${h(t('commanders'))}</h3><table class="hist">${d.commanders.map((c) => `<tr><td>${h(validPeriod(c.from, c.to))}</td><td>${h(c.name)}</td></tr>`).join('')}</table>` : ''}
  ${d.supports?.length ? `<h3>${h(t('supHistAir'))}</h3><table class="hist">${d.supports.map((s) => `<tr><td>${h(validPeriod(s.from, s.to))}</td><td>${lnkUnit(s.unit, L(s, 'unitName'))}</td></tr>`).join('')}</table>` : ''}
  ${d.superiors.length ? `<h3>${h(t('supHist'))}</h3><table class="hist">${d.superiors.map((s) => `<tr><td>${h(validPeriod(s.from, s.to))}</td><td>${lnkUnit(s.parent, L(s, 'parentName'))}${s.confidence !== 'high' ? ` <span class="badge warn">${h(tm('conf', s.confidence))}</span>` : ''}</td></tr>`).join('')}</table>` : ''}
  ${d.events.length ? `<h3>${h(t('events'))}</h3><ul class="evlist">${d.events.map((e) => `<li>${lnkEvent(e.id, L(e, 'name'))} <span style="color:var(--muted)">${h(period(e.start, e.end))}</span></li>`).join('')}</ul>` : ''}
  <h3>${h(t('knownPos'))}</h3><p>${d.positions.length ? h(t('posText', d.positions.length, period(d.positions[0].date, d.positions[d.positions.length - 1].date))) : h(t('posNone'))}</p>
  <h3>${h(t('archives'))}</h3>${u.archive_ref ? `<p>${h(t('archiveRef'))}: <b>${h(u.archive_ref)}</b></p>` : ''}${d.sources.map(srcHTML).join('') || `<p class="empty">${h(t('noSources'))}</p>`}`;
}

const evStatus = (a, b, day) => (day < a ? 'next' : day > b ? 'done' : 'now');

function sideHTML(e, side, srcBy) {
  const cm = (e.commanders || []).filter((c) => c.side === side);
  const fig = (kind) => (e.figures || []).filter((f) => f.side === side && f.kind === kind).map((f) => {
    const s = srcBy.get(f.source);
    const ref = s ? (safeUrl(s.url) ? `<a class="srcref" href="${h(safeUrl(s.url))}" target="_blank" rel="noopener" title="${h(L(s, 'title'))}">${h(L(s, 'title'))}</a>`
      : `<span class="srcref">${h(L(s, 'title'))}</span>`) : '';
    return `<li>${h(L(f, 'text'))}${ref}</li>`;
  }).join('');
  const str = fig('strength'), los = fig('losses');
  if (!cm.length && !str && !los) return '';
  return `<section class="side ${side === 'axis' ? 'ax' : 'su'}"><h4>${h(t(side === 'axis' ? 'sideAxis' : 'sideSoviet'))}</h4>
    ${cm.length ? `<h5>${h(t('commandersH'))}</h5><ul class="cmd">${cm.map((c) => `<li><b>${h(c.name)}</b>${c.role ? ` – ${h(L(c, 'role'))}` : ''}</li>`).join('')}</ul>` : ''}
    ${str ? `<h5>${h(t('strength'))}</h5><ul class="fig">${str}</ul>` : ''}
    ${los ? `<h5>${h(t('lossesH'))}</h5><ul class="fig">${los}</ul>` : ''}</section>`;
}

export function eventHTML(e, activePhase, day, focus = 'de') {
  const theatre = L(e, 'theatre');
  const srcBy = new Map((e.sources || []).map((s) => [s.id, s]));
  const kids = e.children || [];
  const nEng = kids.filter((c) => c.kind === 'engagement').length;
  const crumbs = e.ancestors?.length ? `<nav class="crumbs" aria-label="${h(t('partOf'))}">${h(t('partOf'))}: ${e.ancestors.map((a) => `${evIconSVG(a.kind, 12)}${lnkEvent(a.id, evName(a))}`).join(' <span aria-hidden="true">›</span> ')}</nav>` : '';
  const st = evStatus(e.start, e.end, day);
  let pin = 0;
  const chron = (e.chronology || []).map((k) => {
    const cls = k.date < day ? 'past' : k.date === day ? 'cur' : '';
    const n = k.lon != null ? ++pin : null;
    return `<li class="${cls}"><button class="lnk dt" data-date="${h(k.date)}">${h(longDate(k.date))}</button>${n ? `<span class="pin" title="${h(t('legendChron'))}">${n}</span>` : ''}<span class="tx">${h(L(k, 'text'))}</span></li>`;
  }).join('');
  const sides = sideHTML(e, 'axis', srcBy) + sideHTML(e, 'soviet', srcBy);
  return `${crumbs}<div class="evhd">${evIconSVG(e.kind, 22)}<div><h2>${h(evName(e))}</h2><p class="alt">${h([e.name_de, e.name_ru].filter(Boolean).join(' · '))}</p></div></div>
  <div class="badges"><span class="badge">${h(tm('kind', e.kind))}</span><span class="badge">${h(period(e.start, e.end))}</span><span class="badge st-${st}">${h(t('st_' + st))}</span>${theatre ? `<span class="badge">${h(theatre)}</span>` : ''}${nEng ? `<span class="badge">${h(t('nEngagements', nEng))}</span>` : ''}</div>
  <p><b>${h(L(e, 'summary'))}</b></p><p>${h(L(e, 'description'))}</p>
  <dl class="kv">${e.outcome ? `<dt>${h(t('outcome'))}</dt><dd>${h(L(e, 'outcome'))}</dd>` : ''}${e.losses ? `<dt>${h(t('losses'))}</dt><dd>${h(L(e, 'losses'))}</dd>` : ''}${e.opponent ? `<dt>${h(t('opponent'))}</dt><dd>${h(L(e, 'opponent'))}</dd>` : ''}</dl>
  ${sides ? `<h3>${h(t('forces'))}</h3><div class="sides">${sides}</div><p class="note">${h(t('figNote'))}</p>` : ''}
  ${kids.length ? `<h3>${h(t('engagements'))}</h3><ul class="evkids">${kids.map((c) => { const cs = evStatus(c.start, c.end, day);
    return `<li class="${cs}">${evIconSVG(c.kind, 14)}<span>${lnkEvent(c.id, evName(c))} <span class="muted">${h(period(c.start, c.end))}</span> <span class="badge st-${cs}">${h(t('st_' + cs))}</span>${c.n_children ? ` <span class="muted">· ${h(t('nSub', c.n_children))}</span>` : ''}</span></li>`; }).join('')}</ul>
    <p class="note">${h(t('showChildren'))}</p>` : ''}
  ${chron ? `<h3>${h(t('chronology'))}</h3><ol class="chron">${chron}</ol><p class="note">${h(t('chronNote'))}</p>` : ''}
  ${e.phases?.length ? `<h3>${h(t('phases'))}</h3><ol class="phases">${e.phases.map((p, i) => `<li data-phase="${i}" class="${i === activePhase ? 'on' : ''}"><b>${h(longDate(p.date))}: ${h(L(p, 'title'))}</b><br>${h(L(p, 'text') || '')}</li>`).join('')}</ol><p class="note">${h(t('phasesNote'))}</p>` : ''}
  ${participantsHTML(e.participants || [], focus)}
  <h3>${h(t('sources'))}</h3>${(e.sources || []).map(srcHTML).join('')}`;
}

/** Deltakere i slaget, gruppert per side; siden med fokus først. */
function participantsHTML(list, focus) {
  const grp = (side, key) => {
    const ps = list.filter((p) => (p.side || (p.nation === 'SU' ? 'soviet' : 'axis')) === side);
    return ps.length ? `<h3>${h(t(key))}</h3><p class="parts">${ps.map((p) => `<span class="pt">${iconSVG({ echelon: p.echelon, type: p.type, nation: p.nation }, 13)}${lnkUnit(p.unit, L(p, 'name'))}</span>`).join(' ')}</p>` : '';
  };
  const de = grp('axis', 'participants'), su = grp('soviet', 'participantsSu');
  return (focus === 'su' ? su + de : de + su) + (list.length ? `<p class="note">${h(t('participantsNote'))}</p>` : '');
}

export function legendHTML(focus = 'de') {
  const de = [['lgArmy', { echelon: 'army', type: 'infantry', nation: 'DE' }], ['lgPzCorps', { echelon: 'corps', type: 'armour', nation: 'DE' }],
    ['lgInfDiv', { echelon: 'division', type: 'infantry', nation: 'DE' }], ['lgRoDiv', { echelon: 'division', type: 'infantry', nation: 'RO' }],
    ['lgLw', { echelon: 'army', type: 'air', nation: 'DE', branch: 'Luftwaffe' }], ['lgSs', { echelon: 'division', type: 'motorized', nation: 'DE', branch: 'Waffen-SS' }]];
  const su = [['lgSuFront', { echelon: 'army_group', type: 'hq', nation: 'SU' }], ['lgSuArmy', { echelon: 'army', type: 'infantry', nation: 'SU' }],
    ['lgSuTank', { echelon: 'army', type: 'armour', nation: 'SU' }],
    ['lgSuTankCorps', { echelon: 'corps', type: 'armour', nation: 'SU' }], ['lgSuDiv', { echelon: 'division', type: 'infantry', nation: 'SU' }],
    ['lgVvs', { echelon: 'army', type: 'air', nation: 'SU', branch: 'VVS' }]];
  const grp = (head, ex) => `<div class="lghead">${h(t(head))}</div>` + ex.map(([k, u]) => `<div class="row">${iconSVG(u, 15)}<span>${h(t(k))}</span></div>`).join('');
  const sides = focus === 'su' ? [grp('lgSuHead', su), grp('lgDeHead', de)] : [grp('lgDeHead', de), grp('lgSuHead', su)];
  return sides.join('') + `<div class="row"><span class="dimmed">${iconSVG({ echelon: 'army', type: 'infantry', nation: focus === 'su' ? 'DE' : 'SU' }, 15)}</span><span>${h(t('lgDim'))}</span></div>` +
    `<div class="row"><svg width="26" height="10"><path d="M1 5H25" stroke="var(--su)" stroke-width="3"/></svg><span>${h(t('lgFront'))}</span></div>
     <div class="row"><svg width="26" height="14"><rect x="1" y="1" width="24" height="12" rx="2" fill="var(--land)"/><defs><pattern id="ctrl-hatch-lg" patternUnits="userSpaceOnUse" width="6" height="6" patternTransform="rotate(45)"><rect width="6" height="6" style="fill:var(--ctrl)"/><line x1="0" y1="0" x2="0" y2="6" style="stroke:var(--ctrl-line)" stroke-width="2"/></pattern></defs><rect x="1" y="1" width="24" height="12" rx="2" fill="url(#ctrl-hatch-lg)" stroke="var(--line)"/></svg><span>${h(t('lgCtrl'))}</span></div>
     <div class="row"><svg width="26" height="12"><path d="M2 6H18" stroke="var(--su)" stroke-width="3"/><path d="M17 1L25 6L17 11z" fill="var(--su)"/></svg><span>${h(t('lgSovAtt'))}<span style="color:var(--de)">${h(t('lgBlue'))}</span></span></div>
     <div class="row"><svg width="26" height="14"><rect x="1" y="1" width="24" height="12" fill="url(#hatch-su)" stroke="var(--su)" stroke-dasharray="3 2"/></svg><span>${h(t('lgPocket'))}</span></div>
     <div class="row">${evIconSVG('battle', 16)}<span>${h(t('legendBattle'))}</span></div>
     <div class="row">${evIconSVG('engagement', 16)}<span>${h(t('legendEngagement'))}</span></div>
     <div class="row"><span class="pin">1</span><span>${h(t('legendChron'))}</span></div>
     <div class="row"><span style="opacity:.75;font-style:italic">${h(t('lgItal'))}</span><span>${h(t('lgDerived'))}</span></div>`;
}

export function aboutHTML(init) {
  const cov = init.meta?.coverage || [];
  const groups = t('srcGroups');
  return `<div class="inner"><button class="btn close" id="aboutClose">${h(t('close'))}</button>
  <h2>${h(t('about'))}</h2>
  <p class="note">${h(t('verAbout', APP_VERSION, init.meta?.version || '–'))}</p>
  <p>${h(t('aboutIntro'))}</p>
  <h3>${h(t('covIn', init.meta?.version || ''))}</h3>
  <table><tr><th>${h(t('thLevel'))}</th><th>${h(t('thPeriod'))}</th><th>${h(t('thContent'))}</th></tr>${cov.map((c) => `<tr><td>${h(tm('ech', c.level))}</td><td>${h(period(c.from_, c.to))}</td><td>${h(L(c, 'note'))}</td></tr>`).join('')}</table>
  <p>${h(t('dataset', init.counts, init.mode === 'api' ? t('srcApi', init.postgis) : t('srcStatic')))}</p>
  <h3>${h(t('honesty'))}</h3>
  <ul>${t('honestyList')}</ul>
  <h3>${h(t('keyboard'))}</h3><p>${h(t('keyboardText'))}</p>
  ${Object.entries(groups).map(([role, title]) => `<h3>${h(title)}</h3>${init.sources.filter((s) => s.role === role).map(srcHTML).join('')}`).join('')}
  <h3>${h(t('basemap'))}</h3><p>${h(t('basemapText'))}</p></div>`;
}
