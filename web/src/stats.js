// Statistikkvisning: samlet personell, materiell og tap for hele østfronten, med verdier for valgt dag.
// Rapporterte tall vises som punkter; mellom dem interpoleres lineært og det står alltid hvilken av delene et tall er.
import { START, END, addDays, diffDays, toMs } from './data/temporal.js';
import { valueAt, periodAt, perDay, buildSeries } from './data/series.js';
import { longDate, medDate as shortDate, fmtN, fmtC, h } from './format.js';
import { t, tm, L } from './i18n.js';
import { srcHTML, barsHTML, tableHTML, wlink, CAT_ORDER } from './panels.js';

const COL = { de: 'var(--c-de)', axis_allies: 'var(--c-al)', axis: 'var(--c-de)', su: 'var(--c-su)', lw: 'var(--c-lw)' };
const PERS = [['de', 'sDe'], ['axis_allies', 'sAl'], ['su', 'sSu']];
// materiell: tyske rapporter heltrukket, sovjetisk offisielt anslag over aksen stiplet
const EQ_CHARTS = [
  ['tanks', 'cTanks', [['de', 'sDeDoc', false], ['axis', 'sAxisSov', true], ['su', 'sSuEq', false]]],
  ['guns', 'cGuns', [['axis', 'sAxisSov', true], ['su', 'sSuEq', false]]],
];
const EQ_TABLE = [['de', 'sDeDoc'], ['axis', 'sAxisSov'], ['su', 'sSuEq'], ['lw', 'sLw']];
const EQ_TCATS = [['tanks', 'cTanks'], ['guns', 'cGuns'], ['aircraft', 'cAir']];
// flyvåpen: [side, etikett, stiplet, farge]
// flyvåpen: [side, kategori, etikett, stiplet, farge]. Heltrukket = summen av typene; stiplet = sovjetiske offisielle tall
const AIR = [['lw', 'aircraft', 'sLw', false, COL.lw], ['axis', 'aircraft', 'sAxisSov', true, COL.lw],
  ['su', 'su_air_all', 'sVvs', false, COL.su], ['su', 'aircraft', 'sSuOff', true, COL.su]];
const TCOL = Array.from({ length: 8 }, (_, i) => `var(--t${i + 1})`);
const DE_TYPES = ['de_light', 'de_pz3', 'de_pz4', 'de_panther', 'de_tiger', 'de_ag', 'de_td', 'de_other'];
const SU_TYPES = ['su_light', 'su_medium', 'su_heavy', 'su_spg'];
const LW_TYPES = ['lw_fighter', 'lw_heavy', 'lw_ground', 'lw_night', 'lw_bomber', 'lw_recon', 'lw_transport', 'lw_other'];
const SU_AIR_TYPES = ['su_air_fighter', 'su_air_ground', 'su_air_bomber', 'su_air_recon', 'su_air_other'];
// lenke fra en kategori til et typisk våpen i katalogen
const TYPE_LINK = { de_light: 'pz38t', de_pz3: 'pz3_50', de_pz4: 'pz4_long', de_panther: 'panther', de_tiger: 'tiger1', de_ag: 'stug3', de_td: 'hetzer',
  de_other: 'pzbef', su_light: 't70', su_medium: 't34', su_heavy: 'is2', su_spg: 'su76', lw_fighter: 'bf109', lw_heavy: 'bf110', lw_ground: 'ju87', lw_night: 'go145',
  lw_bomber: 'he111', lw_recon: 'fw189', lw_transport: 'ju52', su_air_fighter: 'yak9', su_air_ground: 'il2', su_air_bomber: 'pe2' };
const LOSS = [['su:irrecoverable', 'lSuIrr', 'su', false], ['su:wounded_sick', 'lSuWs', 'su', true], ['de:dead', 'lDeDead', 'de', false]];
const SHORT_SRC = { 'glantz-house-table-c': 'Glantz & House', 'bse-gpw': 'GSE / БСЭ', 'meltyukhov-2000': 'Meltyukhov 2000',
  'wiki-soviet-casualties': 'Krivosheev 1997', 'wiki-german-casualties': 'Overmans', 'murray-1983': 'Murray 1983',
  'ww2weapons-lw-1945': 'WW2 Weapons (OOB)', 'panzerworld-panzerlage': 'Panzerlage (BArch RH 3/368)', 'ahf-rh10-62': 'RH 10/62; Müller-Hillebrand',
  'chris-intel-afv': 'Dejstvujusjtsjaja armija', 'panzerworld-1941': 'Jentz (Panzerworld)' };
const SPAN = diffDays(END, START);

const roundFor = (cat, v) => (cat === 'personnel' ? Math.round(v / 1000) * 1000 : Math.round(v / 10) * 10);
/** Tall med «≈» når det er interpolert eller et anslag i kilden. */
function fmtVal(r, cat) {
  if (!r) return '–';
  if (r.mode === 'reported') return (r.a.approx ? '≈ ' : '') + fmtN(r.value);
  return '≈ ' + fmtN(roundFor(cat, r.value));
}
function modeText(r, pts) {
  if (!r) return pts?.length ? t('lastFig', longDate(pts[pts.length - 1].date)) : t('outside');
  if (r.mode === 'reported') return t('rep', shortDate(r.a.date)) + (r.a.approx ? ` · ${t('est')}` : '');
  return t('interp', shortDate(r.a.date), shortDate(r.b.date));
}
const signed = (n) => (n > 0 ? '+' : n < 0 ? '−' : '±') + fmtN(Math.abs(n));
const swatch = (color) => `<svg class="sw" width="12" height="12" aria-hidden="true"><rect x="1" y="1" width="10" height="10" rx="2" fill="${color}"/></svg>`;
const sw = (color, dash) => `<svg class="sw" width="18" height="8" aria-hidden="true"><line x1="1" y1="4" x2="17" y2="4" stroke="${color}" stroke-width="2.5"${dash ? ' stroke-dasharray="4 3"' : ''} stroke-linecap="round"/></svg>`;

function niceMax(max, n = 4) {
  if (!(max > 0)) return { top: 1, step: 1 };
  const raw = max / n, p = 10 ** Math.floor(Math.log10(raw)), f = raw / p;
  const step = (f <= 1 ? 1 : f <= 2 ? 2 : f <= 2.5 ? 2.5 : f <= 5 ? 5 : 10) * p;
  return { top: Math.ceil(max / step) * step, step };
}

/**
 * Enkel tidsgraf for hele krigen (én y-akse). kind 'line' = punkter med lineær interpolasjon, 'step' = gjennomsnitt per dag i perioder.
 * series: [{ key, label, color, dash, points | periods }]
 */
function createChart(host, cfg) {
  let day = START, W = 0, geo = null;
  host.classList.add('chart');
  const ro = new ResizeObserver(() => { if (host.clientWidth && host.clientWidth !== W) render(); });
  ro.observe(host);

  function render() {
    W = host.clientWidth; if (!W) return;
    const H = cfg.height, m = { l: 48, r: 14, t: 20, b: 24 }, iw = W - m.l - m.r, ih = H - m.t - m.b;
    const x0 = toMs(START), x1 = toMs(END);
    const X = (d) => m.l + ((Math.min(Math.max(toMs(d), x0), x1) - x0) / (x1 - x0)) * iw;
    const vals = cfg.series.flatMap((s) => (cfg.kind === 'step' ? s.periods.map(perDay) : s.points.map((p) => p.value)));
    const { top, step } = niceMax(Math.max(...vals));
    const Y = (v) => m.t + ih - (v / top) * ih;
    geo = { m, iw, ih, X, Y };
    let g = '';
    for (let v = 0; v <= top + 1e-9; v += step) g += `<line x1="${m.l}" x2="${m.l + iw}" y1="${Y(v)}" y2="${Y(v)}"/><text x="${m.l - 6}" y="${Y(v) + 4}" text-anchor="end">${h(v ? fmtC(v) : '0')}</text>`;
    for (const y of [1942, 1943, 1944, 1945]) { const x = X(`${y}-01-01`); g += `<line x1="${x}" x2="${x}" y1="${m.t}" y2="${m.t + ih + 4}" class="v"/><text x="${x}" y="${H - 6}" text-anchor="middle">${y}</text>`; }
    let ser = '', pts = '';
    for (const s of cfg.series) {
      let d = '';
      if (cfg.kind === 'step') {
        let prevEnd = null;
        for (const p of s.periods) {
          const a = X(p.from), b = X(addDays(p.to, 1) > END ? END : addDays(p.to, 1)), y = Y(perDay(p));
          d += prevEnd === p.from ? `V${y.toFixed(1)}H${b.toFixed(1)}` : `M${a.toFixed(1)},${y.toFixed(1)}H${b.toFixed(1)}`;
          prevEnd = addDays(p.to, 1);
        }
      } else {
        d = s.points.map((p, i) => `${i ? 'L' : 'M'}${X(p.date).toFixed(1)},${Y(p.value).toFixed(1)}`).join('');
        for (const p of s.points) pts += `<circle class="pt${p.approx ? ' est' : ''}" cx="${X(p.date).toFixed(1)}" cy="${Y(p.value).toFixed(1)}" r="${p.approx ? 3.5 : 4}" style="--c:${s.color}"/>`;
      }
      ser += `<path d="${d}" stroke="${s.color}"${s.dash ? ' stroke-dasharray="6 4"' : ''}/>`;
    }
    host.innerHTML = `<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" role="img" aria-label="${h(t('chartAria', cfg.title()))}">
      <g class="grid ax">${g}</g><g class="series">${ser}</g><g class="pts">${pts}</g>
      <g class="cur"><line y1="${m.t - 4}" y2="${m.t + ih}"/><text y="${m.t - 8}"></text></g>
      <line class="xh" y1="${m.t}" y2="${m.t + ih}" visibility="hidden"/>
      <rect class="hit" x="${m.l}" y="0" width="${iw}" height="${H}" fill="transparent"/></svg><div class="ctip" hidden></div>`;
    const svg = host.firstElementChild, tip = host.lastElementChild, xh = svg.querySelector('.xh');
    const dayAtPx = (px) => {
      let d = addDays(START, Math.round(((px - m.l) / iw) * SPAN));
      if (cfg.kind !== 'step') { // fest til et rapportert punkt når pekeren er nær
        let best = null, bd = 7;
        for (const s of cfg.series) for (const p of s.points) { const dx = Math.abs(X(p.date) - px); if (dx < bd) { bd = dx; best = p.date; } }
        if (best) d = best;
      }
      return d < START ? START : d > END ? END : d;
    };
    const at = (ev) => dayAtPx(ev.clientX - svg.getBoundingClientRect().left);
    svg.addEventListener('pointermove', (ev) => {
      const d = at(ev), x = X(d);
      xh.setAttribute('x1', x); xh.setAttribute('x2', x); xh.setAttribute('visibility', 'visible');
      tip.innerHTML = `<b>${h(longDate(d))}</b>` + cfg.series.map((s) => {
        if (cfg.kind === 'step') {
          const p = periodAt(s.periods, d);
          return `<div class="tr">${sw(s.color, s.dash)}<span>${h(s.label)}</span><b>${p ? h(fmtN(Math.round(perDay(p)))) : '–'}</b>${p ? `<small>${h(t('periodTot', shortDate(p.from), shortDate(p.to), fmtN(p.value)))}${p.approx ? ` · ${h(t('est'))}` : ''}</small>` : ''}</div>`;
        }
        const r = valueAt(s.points, d), note = r?.mode === 'reported' ? L(r.a, 'note') : '';
        return `<div class="tr">${sw(s.color)}<span>${h(s.label)}</span><b>${h(fmtVal(r, cfg.cat))}</b><small>${h(modeText(r, s.points))}${note ? ` – ${h(note)}` : ''}</small></div>`;
      }).join('') + `<div class="go">${h(t('clickGo'))}</div>`;
      tip.hidden = false;
      const tw = tip.offsetWidth, left = x + 14 + tw > W ? x - 14 - tw : x + 14;
      tip.style.left = Math.max(0, left) + 'px'; tip.style.top = m.t + 'px';
    });
    svg.addEventListener('pointerleave', () => { tip.hidden = true; xh.setAttribute('visibility', 'hidden'); });
    svg.addEventListener('click', (ev) => cfg.onDate(at(ev)));
    setDay(day);
  }

  function setDay(d) {
    day = d;
    if (!geo) return;
    const c = host.querySelector('.cur'); if (!c) return;
    const x = geo.X(d), ln = c.firstElementChild, tx = c.lastElementChild;
    ln.setAttribute('x1', x); ln.setAttribute('x2', x);
    tx.textContent = shortDate(d);
    const right = x > geo.m.l + geo.iw - 60;
    tx.setAttribute('x', right ? x - 4 : x + 4); tx.setAttribute('text-anchor', right ? 'end' : 'start');
  }
  return { render, setDay };
}

const legendHTML = (items) => `<div class="lg">${items.map((i) => `<span>${sw(i.color, i.dash)}${h(i.label)}</span>`).join('')}</div>`;
const markLegend = () => `<div class="lg lg2"><span><svg class="sw" width="12" height="12" aria-hidden="true"><circle cx="6" cy="6" r="4" fill="var(--muted)"/></svg>${h(t('lgRep'))}</span>
  <span><svg class="sw" width="12" height="12" aria-hidden="true"><circle cx="6" cy="6" r="3.5" fill="none" stroke="var(--muted)" stroke-width="2"/></svg>${h(t('lgEst'))}</span>
  <span><svg class="sw" width="18" height="12" aria-hidden="true"><line x1="9" y1="0" x2="9" y2="12" stroke="var(--ink)" stroke-width="1.5"/></svg>${h(t('selDay'))}</span></div>`;

export function createStats(root, { onDate }) {
  let data = null, S = null, day = START, charts = [], weapons = '', T = {}, catSide = 'all', catKind = 'all', focus = 'de';
  const rev = () => (focus === 'su' ? ' rev' : ''); // siden med fokus først

  /** Rader per dato for en side og en liste kategorier: [{date, vals, total, rows}] */
  function groups(side, keys) {
    const by = new Map();
    for (const r of data.front_strength) {
      if (r.side !== side || !keys.includes(r.category)) continue;
      const g = by.get(r.date) || by.set(r.date, { date: r.date, vals: {}, rows: [] }).get(r.date);
      g.vals[r.category] = r.value; g.rows.push(r);
    }
    return [...by.values()].sort((a, b) => (a.date < b.date ? -1 : 1)).map((g) => ({ ...g, total: keys.reduce((a, k) => a + (g.vals[k] || 0), 0) }));
  }
  const typeLabel = (k) => wlink(T[TYPE_LINK[k]], tm('stc', k));
  function stackHTML(id, rows, keys) {
    const max = Math.max(...rows.map((r) => r.total), 1);
    return `<div class="stack" id="${id}"><div class="lg">${keys.map((k, i) => `<span>${swatch(TCOL[i])}${typeLabel(k)}</span>`).join('')}</div>
      ${rows.map((r) => `<div class="srow" data-date="${h(r.date)}"><button class="lnk sdate" data-go="${h(r.date)}">${h(shortDate(r.date))}</button>
        <div class="sbar"><div class="sfill" style="width:${((r.total / max) * 100).toFixed(1)}%">${keys.map((k, i) => (r.vals[k]
          ? `<span class="seg" style="width:${((r.vals[k] / r.total) * 100).toFixed(2)}%;background:${TCOL[i]}" data-k="${k}" data-v="${r.vals[k]}"></span>` : '')).join('')}</div></div>
        <span class="stot">${h(fmtN(r.total))}</span></div>`).join('')}<div class="ctip" hidden></div></div>`;
  }
  function stackTable(rows, keys) {
    return `<table class="st"><thead><tr><th>${h(t('thDate'))}</th>${keys.map((k) => `<th class="num">${h(tm('stc', k))}</th>`).join('')}<th class="num">${h(t('thTotal'))}</th><th>${h(t('thSource'))}</th><th>${h(t('thNote'))}</th></tr></thead><tbody>
      ${rows.map((r) => { const srcs = [...new Set(r.rows.map((x) => SHORT_SRC[x.source] || x.source))].join('; '), n = r.rows.map((x) => L(x, 'note')).filter(Boolean).join(' ');
        return `<tr><td>${h(shortDate(r.date))}</td>${keys.map((k) => `<td class="num">${r.vals[k] != null ? fmtN(r.vals[k]) : '–'}</td>`).join('')}<td class="num">${fmtN(r.total)}</td><td>${h(srcs)}</td><td class="nt">${h(n)}</td></tr>`; }).join('')}</tbody></table>`;
  }

  function tables() {
    const byDate = new Map();
    for (const [side] of PERS) for (const p of S.strength.personnel?.[side] || []) (byDate.get(p.date) || byDate.set(p.date, {}).get(p.date))[side] = p;
    const v = (p) => (p ? (p.approx ? '≈ ' : '') + fmtN(p.value) : '–');
    const notes = (o) => PERS.map(([s]) => L(o[s], 'note')).filter(Boolean).join(' ');
    const pers = `<table class="st"><thead><tr><th>${h(t('thDate'))}</th>${PERS.map(([, k]) => `<th class="num">${h(t(k))}</th>`).join('')}<th>${h(t('thNote'))}</th></tr></thead><tbody>
      ${[...byDate].sort((a, b) => (a[0] < b[0] ? -1 : 1)).map(([d, o]) => `<tr><td>${h(shortDate(d))}</td>${PERS.map(([s]) => `<td class="num">${v(o[s])}</td>`).join('')}<td class="nt">${h(notes(o))}</td></tr>`).join('')}</tbody></table>`;
    const eqRows = [];
    for (const [side, k] of EQ_TABLE) {
      const dates = [...new Set(EQ_TCATS.flatMap(([c]) => (S.strength[c]?.[side] || []).map((p) => p.date)))].sort();
      for (const d of dates) { const ps = EQ_TCATS.map(([c]) => (S.strength[c]?.[side] || []).find((p) => p.date === d)); eqRows.push({ d, k, ps, p: ps.find(Boolean) }); }
    }
    eqRows.sort((a, b) => (a.d < b.d ? -1 : a.d > b.d ? 1 : 0));
    const eq = `<table class="st"><thead><tr><th>${h(t('thDate'))}</th><th>${h(t('thSide'))}</th>${EQ_TCATS.map(([, k]) => `<th class="num">${h(t(k))}</th>`).join('')}<th>${h(t('thSource'))}</th><th>${h(t('thNote'))}</th></tr></thead><tbody>
      ${eqRows.map((r) => `<tr><td>${h(shortDate(r.d))}</td><td>${h(t(r.k))}</td>${r.ps.map((p) => `<td class="num">${v(p)}</td>`).join('')}<td>${h(SHORT_SRC[r.p.source] || r.p.source)}</td><td class="nt">${h(L(r.p, 'note'))}</td></tr>`).join('')}</tbody></table>`;
    const loss = `<table class="st"><thead><tr><th>${h(t('thSeries'))}</th><th>${h(t('thPeriod'))}</th><th class="num">${h(t('thTotal'))}</th><th class="num">${h(t('thPerDay'))}</th><th>${h(t('thSource'))}</th></tr></thead><tbody>
      ${LOSS.flatMap(([key, k]) => (S.losses[key] || []).map((p) => `<tr><td>${h(t(k))}</td><td>${h(shortDate(p.from))} – ${h(shortDate(p.to))}</td><td class="num">${p.approx ? '≈ ' : ''}${fmtN(p.value)}</td><td class="num">${fmtN(Math.round(perDay(p)))}</td><td>${h(SHORT_SRC[p.source] || p.source)}</td></tr>`)).join('')}</tbody></table>`;
    return { pers, eq, loss };
  }

  function render() {
    charts = [];
    if (!data) { root.innerHTML = `<div class="st-inner"><p class="note">${h(t('stLoading'))}</p></div>`; return; }
    const tb = tables();
    const deRows = groups('de', DE_TYPES), suRows = groups('su', SU_TYPES), lwRows = groups('lw', LW_TYPES), vvsRows = groups('su', SU_AIR_TYPES);
    const tbl = (html) => `<details class="tbl"><summary>${h(t('showTable'))}</summary><div class="tblwrap">${html}</div></details>`;
    root.innerHTML = `<div class="st-inner">
      <header class="st-head"><h2 id="statsTitle">${h(t('stTitle'))}</h2><p class="st-date" id="stDate"></p><p class="cap">${h(t('stIntro'))}</p></header>
      <div class="kpis" id="stKpis"></div>
      <section class="card"><h3>${h(t('cPers'))}</h3><p class="cap">${h(t('cPersCap'))}</p>
        ${legendHTML(PERS.map(([s, k]) => ({ color: COL[s], label: t(k) })))}${markLegend()}
        <div id="chPers"></div>${tbl(tb.pers)}</section>
      <section class="card"><h3>${h(t('cEq'))}</h3><p class="cap">${h(t('cEqCap'))}</p>
        <div class="eqgrid eq2">${EQ_CHARTS.map(([c, k, ser]) => `<div class="eqc"><h4>${h(t(k))}</h4>${legendHTML(ser.map(([s, kk, dash]) => ({ color: COL[s], dash, label: t(kk) })))}<p class="now" id="now-${c}"></p><div id="ch-${c}"></div></div>`).join('')}</div>
        ${tbl(tb.eq)}</section>
      <section class="card"><h3>${h(t('cArmour'))}</h3><p class="cap">${h(t('cArmourCap'))}</p>
        <div class="eqgrid eq2${rev()}"><div class="eqc"><h4>${h(t('cArmDe'))}</h4>${stackHTML('stkDe', deRows, DE_TYPES)}${tbl(stackTable(deRows, DE_TYPES))}</div>
          <div class="eqc"><h4>${h(t('cArmSu'))}</h4>${stackHTML('stkSu', suRows, SU_TYPES)}${tbl(stackTable(suRows, SU_TYPES))}</div></div></section>
      <section class="card air"><h3><svg class="airic" width="20" height="16" viewBox="0 0 20 16" aria-hidden="true"><path d="M10 1l1.6 5.2L19 8.6v1.6l-7.4-1.3-.6 4 2.2 1.6V16L10 15l-3.2 1v-1.5L9 12.9l-.6-4L1 10.2V8.6l7.4-2.4z" fill="currentColor"/></svg>${h(t('cAirTitle'))}</h3>
        <p class="cap">${h(t('cAirCap'))}</p>
        <div class="now lg" id="now-air"></div><div id="chAir"></div>
        <h4 class="sub">${h(t('cAirTypes'))}</h4><p class="cap">${h(t('cAirTypesCap'))}</p>
        <div class="eqgrid eq2${rev()}"><div class="eqc"><h4>${h(t('cAirLw'))}</h4>${stackHTML('stkLw', lwRows, LW_TYPES)}${tbl(stackTable(lwRows, LW_TYPES))}</div>
          <div class="eqc"><h4>${h(t('cAirSu'))}</h4>${stackHTML('stkVvs', vvsRows, SU_AIR_TYPES)}${tbl(stackTable(vvsRows, SU_AIR_TYPES))}</div></div></section>
      <section class="card"><h3>${h(t('cLoss'))}</h3><p class="cap">${h(t('cLossCap'))}</p>
        <div class="now lg" id="now-loss"></div><div id="chLoss"></div><p class="note">${h(t('lossDef'))}</p>${tbl(tb.loss)}</section>
      <section class="card" id="stWeap"></section>
      <section class="card" id="stCat"></section>
      <section class="card"><h3>${h(t('stSources'))}</h3>${(data.sources || []).map(srcHTML).join('')}</section></div>`;
    const $ = (id) => root.querySelector('#' + id);
    charts.push(createChart($('chPers'), { kind: 'line', cat: 'personnel', height: 280, onDate, title: () => t('cPers'),
      series: PERS.map(([s, k]) => ({ color: COL[s], label: t(k), points: S.strength.personnel?.[s] || [] })) }));
    for (const [c, k, ser] of EQ_CHARTS) charts.push(createChart($('ch-' + c), { kind: 'line', cat: c, height: 200, onDate, title: () => t(k),
      series: ser.map(([s, kk, dash]) => ({ color: COL[s], dash, label: t(kk), points: S.strength[c]?.[s] || [] })) }));
    charts.push(createChart($('chAir'), { kind: 'line', cat: 'aircraft', height: 220, onDate, title: () => t('cAirTitle'),
      series: AIR.map(([s, cat, k, dash, c]) => ({ color: c, dash, label: t(k), points: S.strength[cat]?.[s] || [] })) }));
    for (const el of root.querySelectorAll('.stack')) wireStack(el);
    renderCatalog();
    charts.push(createChart($('chLoss'), { kind: 'step', cat: 'loss', height: 230, onDate, title: () => t('cLoss'),
      series: LOSS.map(([key, k, s, dash]) => ({ color: COL[s], dash, label: t(k), periods: S.losses[key] || [] })) }));
    for (const ch of charts) ch.render();
    update();
  }

  function update() {
    if (!data) return;
    const $ = (id) => root.querySelector('#' + id);
    $('stDate').textContent = longDate(day);
    const P = S.strength.personnel || {};
    const tile = (color, label, r, pts, cat) => {
      const prev = valueAt(pts, addDays(day, -30));
      const d = r && prev ? roundFor(cat, r.value - prev.value) : null;
      return `<div class="kpi"><div class="kl">${color ? sw(color) : ''}${h(label)}</div><div class="kpv">${h(fmtVal(r, cat))}</div>
        <div class="ks">${h(modeText(r, pts))}</div>${d != null ? `<div class="ks">${h(t('d30', signed(d)))}</div>` : ''}</div>`;
    };
    const rv = Object.fromEntries(PERS.map(([s]) => [s, valueAt(P[s], day)]));
    let ratio = '–';
    if (rv.su && rv.de) ratio = `${fmtN(Math.round((rv.su.value / (rv.de.value + (rv.axis_allies?.value || 0))) * 10) / 10)} : 1`;
    const order = focus === 'su' ? [...PERS.filter(([s]) => s === 'su'), ...PERS.filter(([s]) => s !== 'su')] : PERS;
    $('stKpis').innerHTML = order.map(([s, k]) => tile(COL[s], t(k), rv[s], P[s], 'personnel')).join('') +
      `<div class="kpi"><div class="kl">${h(t('kRatio'))}</div><div class="kpv">${h(ratio)}</div><div class="ks">${h(t('kRatioSub'))}</div></div>`;
    const nowSpan = (pts, color, dash, cat) => { const r = valueAt(pts, day);
      return `<span title="${h(modeText(r, pts))}">${sw(color, dash)}<b>${h(fmtVal(r, cat))}</b> <small>${h(r ? (r.mode === 'reported' ? t('lgRep') : t('lgInt')) : '–')}</small></span>`; };
    for (const [c, , ser] of EQ_CHARTS) $('now-' + c).innerHTML = ser.map(([s, , dash]) => nowSpan(S.strength[c]?.[s] || [], COL[s], dash, c)).join('');
    const A = S.strength.aircraft || {}, lw = valueAt(A.lw, day), vvs = valueAt(S.strength.su_air_all?.su, day) || valueAt(A.su, day);
    $('now-air').innerHTML = AIR.map(([s, cat, k, dash, c]) => nowSpan(S.strength[cat]?.[s] || [], c, dash, 'aircraft').replace('<b>', `${h(t(k))}: <b>`)).join('') +
      (lw && vvs ? `<span><small>${h(t('airRatio', fmtN(Math.round((vvs.value / lw.value) * 10) / 10)))}</small></span>` : '');
    for (const el of root.querySelectorAll('.stack')) {  // nærmeste rapport på eller før valgt dag
      let cur = null;
      for (const r of el.querySelectorAll('.srow')) { r.classList.remove('cur'); if (r.dataset.date <= day) cur = r; }
      if (cur) { cur.classList.add('cur'); cur.title = t('armCurrent'); }
    }
    updateCatalog();
    $('now-loss').innerHTML = LOSS.map(([key, k, s, dash]) => { const p = periodAt(S.losses[key], day);
      return `<span>${sw(COL[s], dash)}${h(t(k))}: <b>${p ? h(t('perDay', fmtN(Math.round(perDay(p))))) : '–'}</b>${p ? ` <small>(${h(shortDate(p.from))} – ${h(shortDate(p.to))})</small>` : ''}</span>`; }).join('');
    $('stWeap').innerHTML = weapons;
    for (const ch of charts) ch.setDay(day);
  }

  function wireStack(el) {
    const tip = el.querySelector('.ctip');
    el.addEventListener('mousemove', (ev) => {
      const seg = ev.target.closest('.seg');
      if (!seg) { tip.hidden = true; return; }
      const row = seg.closest('.srow');
      tip.textContent = t('tipSeg', tm('stc', seg.dataset.k), fmtN(+seg.dataset.v), shortDate(row.dataset.date));
      tip.hidden = false;
      const b = el.getBoundingClientRect();
      tip.style.left = Math.min(ev.clientX - b.left + 12, b.width - tip.offsetWidth) + 'px';
      tip.style.top = (ev.clientY - b.top + 14) + 'px';
    });
    el.addEventListener('mouseleave', () => { tip.hidden = true; });
    el.addEventListener('click', (ev) => {
      if (ev.target.closest('a')) return;
      const row = ev.target.closest('.srow');
      if (row) onDate(row.dataset.date);
    });
  }

  // ---------- våpenkatalog
  // klassetyper (cls_…) brukes bare i styrkeoppgaver som ikke skiller på flytype
  const catTypes = () => Object.values(T).filter((ty) => ty.id !== 'personnel' && !ty.id.startsWith('cls_') && ty.category);
  function renderCatalog() {
    const el = root.querySelector('#stCat'); if (!el) return;
    const kinds = [...new Set(catTypes().map((ty) => ty.category))].sort((a, b) => CAT_ORDER.indexOf(a) - CAT_ORDER.indexOf(b));
    el.innerHTML = `<h3>${h(t('cCat'))}</h3><p class="cap">${h(t('cCatCap'))}</p>
      <div class="catctl"><div class="langsw" role="group" aria-label="${h(t('thSide'))}">${[['all', 'catAll'], ['de', 'catDe'], ['su', 'catSu']].map(([v, k]) =>
        `<button class="btn ghost small" data-cs="${v}" aria-pressed="${catSide === v}">${h(t(k))}</button>`).join('')}</div>
        <label class="chk">${h(t('catKind'))} <select id="catKind"><option value="all">${h(t('catAllKinds'))}</option>${kinds.map((k) =>
          `<option value="${h(k)}"${catKind === k ? ' selected' : ''}>${h(tm('cats', k))}</option>`).join('')}</select></label></div>
      <p class="note" id="catSum"></p><div id="catList"></div>`;
    for (const b of el.querySelectorAll('[data-cs]')) b.onclick = () => { catSide = b.dataset.cs; renderCatalog(); };
    el.querySelector('#catKind').onchange = (e) => { catKind = e.target.value; renderCatalog(); };
    updateCatalog();
  }
  function updateCatalog() {
    const el = root.querySelector('#catList'); if (!el) return;
    const yr = +day.slice(0, 4);
    const all = catTypes();
    const live = (ty) => !ty.service_from || ty.service_from <= yr;
    root.querySelector('#catSum').textContent = t('catInService', shortDate(day), all.filter((ty) => ty.side === 'de' && live(ty)).length, all.filter((ty) => ty.side === 'su' && live(ty)).length);
    const list = all.filter((ty) => (catSide === 'all' || ty.side === catSide) && (catKind === 'all' || ty.category === catKind));
    const byCat = new Map();
    for (const ty of list) (byCat.get(ty.category) || byCat.set(ty.category, []).get(ty.category)).push(ty);
    const cats = [...byCat.keys()].sort((a, b) => CAT_ORDER.indexOf(a) - CAT_ORDER.indexOf(b));
    el.innerHTML = cats.map((c) => `<h4>${h(tm('cats', c))}</h4><ul class="wcat">${byCat.get(c)
      .sort((a, b) => (a.side === b.side ? 0 : a.side === 'de' ? -1 : 1) || (a.service_from || 0) - (b.service_from || 0) || a.sort - b.sort)
      .map((ty) => { const nm = L(ty, 'name'), st = !live(ty) ? 'notyet' : ty.service_from === yr ? 'new' : '';
        return `<li class="wi ${st} side-${ty.side}" title="${h(L(ty, 'description'))}"><span class="flag">${ty.side === 'de' ? 'DE' : 'SU'}</span>${wlink(ty, nm)}
          <small>${[ty.name_de && ty.name_de !== nm ? ty.name_de : '', ty.caliber_mm ? t('catCal', fmtN(ty.caliber_mm)) : '', ty.service_from ? (st === 'notyet' ? t('catNotYet', ty.service_from) : t('catYear', ty.service_from)) : '']
            .filter(Boolean).map(h).join(' · ')}</small>${st === 'new' ? `<span class="badge ok">${h(t('catNew'))}</span>` : ''}</li>`; }).join('')}</ul>`).join('');
  }

  return {
    setTypes(types) { T = types || {}; if (data) renderCatalog(); },
    setData(d) { data = d; S = buildSeries(d); render(); },
    setError(msg) { root.innerHTML = `<div class="st-inner"><p class="note">${h(t('stErr') + msg)}</p></div>`; },
    hasData: () => !!data,
    setDay(d) { day = d; update(); },
    /** Våpentyper fra databasen for dagen (sum over divisjonene som har materielldata). */
    setFocus(f) { if (f === focus) return; focus = f; catSide = f; if (data) render(); },
    setWeapons(sum, T, aggNote, emptyText) {
      const has = sum && (Object.keys(sum.actual).length || Object.keys(sum.best).length);
      const rows = has ? Object.entries(sum.best).map(([equipment, quantity]) => ({ equipment, quantity })) : [];
      weapons = `<h3>${h(t('cWeap'))}</h3><p class="cap">${h(t('cWeapCap'))}</p>` + (has
        ? `<p class="note">${h(aggNote)}</p>${Object.keys(sum.actual).length ? `<div class="badges"><span class="badge ok">${h(t('aggActual'))}</span></div>${barsHTML(sum.actual, T)}` : ''}
           <div class="badges"><span class="badge warn">${h(t('aggBest'))}</span></div><div class="tblwrap">${tableHTML(rows, T, { skipTanks: true })}</div>`
        : `<p class="empty">${h(emptyText || t('noWeap'))}</p>`);
      const el = root.querySelector('#stWeap'); if (el) el.innerHTML = weapons;
    },
    refresh: render,
  };
}
