// Statistikkvisning: samlet personell, materiell og tap for hele østfronten, med verdier for valgt dag.
// Rapporterte tall vises som punkter; mellom dem interpoleres lineært og det står alltid hvilken av delene et tall er.
import { START, END, addDays, diffDays, toMs } from './data/temporal.js';
import { valueAt, periodAt, perDay, buildSeries } from './data/series.js';
import { longDate, medDate as shortDate, fmtN, fmtC, h } from './format.js';
import { t, L } from './i18n.js';
import { srcHTML, barsHTML, tableHTML } from './panels.js';

const COL = { de: 'var(--c-de)', axis_allies: 'var(--c-al)', axis: 'var(--c-de)', su: 'var(--c-su)' };
const PERS = [['de', 'sDe'], ['axis_allies', 'sAl'], ['su', 'sSu']];
const EQ_SIDES = [['axis', 'sAxis'], ['su', 'sSuEq']];
const EQ_CATS = [['tanks', 'cTanks'], ['guns', 'cGuns'], ['aircraft', 'cAir']];
const LOSS = [['su:irrecoverable', 'lSuIrr', 'su', false], ['su:wounded_sick', 'lSuWs', 'su', true], ['de:dead', 'lDeDead', 'de', false]];
const SHORT_SRC = { 'glantz-house-table-c': 'Glantz & House', 'bse-gpw': 'GSE / БСЭ', 'meltyukhov-2000': 'Meltyukhov 2000',
  'wiki-soviet-casualties': 'Krivosheev 1997', 'wiki-german-casualties': 'Overmans' };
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
  let data = null, S = null, day = START, charts = [], weapons = '';

  function tables() {
    const byDate = new Map();
    for (const [side] of PERS) for (const p of S.strength.personnel?.[side] || []) (byDate.get(p.date) || byDate.set(p.date, {}).get(p.date))[side] = p;
    const v = (p) => (p ? (p.approx ? '≈ ' : '') + fmtN(p.value) : '–');
    const notes = (o) => PERS.map(([s]) => L(o[s], 'note')).filter(Boolean).join(' ');
    const pers = `<table class="st"><thead><tr><th>${h(t('thDate'))}</th>${PERS.map(([, k]) => `<th class="num">${h(t(k))}</th>`).join('')}<th>${h(t('thNote'))}</th></tr></thead><tbody>
      ${[...byDate].sort((a, b) => (a[0] < b[0] ? -1 : 1)).map(([d, o]) => `<tr><td>${h(shortDate(d))}</td>${PERS.map(([s]) => `<td class="num">${v(o[s])}</td>`).join('')}<td class="nt">${h(notes(o))}</td></tr>`).join('')}</tbody></table>`;
    const eqRows = [];
    for (const [side, k] of EQ_SIDES) {
      const dates = [...new Set(EQ_CATS.flatMap(([c]) => (S.strength[c]?.[side] || []).map((p) => p.date)))].sort();
      for (const d of dates) { const ps = EQ_CATS.map(([c]) => (S.strength[c]?.[side] || []).find((p) => p.date === d)); eqRows.push({ d, k, ps, p: ps.find(Boolean) }); }
    }
    eqRows.sort((a, b) => (a.d < b.d ? -1 : a.d > b.d ? 1 : 0));
    const eq = `<table class="st"><thead><tr><th>${h(t('thDate'))}</th><th>${h(t('thSide'))}</th>${EQ_CATS.map(([, k]) => `<th class="num">${h(t(k))}</th>`).join('')}<th>${h(t('thSource'))}</th><th>${h(t('thNote'))}</th></tr></thead><tbody>
      ${eqRows.map((r) => `<tr><td>${h(shortDate(r.d))}</td><td>${h(t(r.k))}</td>${r.ps.map((p) => `<td class="num">${v(p)}</td>`).join('')}<td>${h(SHORT_SRC[r.p.source] || r.p.source)}</td><td class="nt">${h(L(r.p, 'note'))}</td></tr>`).join('')}</tbody></table>`;
    const loss = `<table class="st"><thead><tr><th>${h(t('thSeries'))}</th><th>${h(t('thPeriod'))}</th><th class="num">${h(t('thTotal'))}</th><th class="num">${h(t('thPerDay'))}</th><th>${h(t('thSource'))}</th></tr></thead><tbody>
      ${LOSS.flatMap(([key, k]) => (S.losses[key] || []).map((p) => `<tr><td>${h(t(k))}</td><td>${h(shortDate(p.from))} – ${h(shortDate(p.to))}</td><td class="num">${p.approx ? '≈ ' : ''}${fmtN(p.value)}</td><td class="num">${fmtN(Math.round(perDay(p)))}</td><td>${h(SHORT_SRC[p.source] || p.source)}</td></tr>`)).join('')}</tbody></table>`;
    return { pers, eq, loss };
  }

  function render() {
    charts = [];
    if (!data) { root.innerHTML = `<div class="st-inner"><p class="note">${h(t('stLoading'))}</p></div>`; return; }
    const tb = tables();
    const tbl = (html) => `<details class="tbl"><summary>${h(t('showTable'))}</summary><div class="tblwrap">${html}</div></details>`;
    root.innerHTML = `<div class="st-inner">
      <header class="st-head"><h2 id="statsTitle">${h(t('stTitle'))}</h2><p class="st-date" id="stDate"></p><p class="cap">${h(t('stIntro'))}</p></header>
      <div class="kpis" id="stKpis"></div>
      <section class="card"><h3>${h(t('cPers'))}</h3><p class="cap">${h(t('cPersCap'))}</p>
        ${legendHTML(PERS.map(([s, k]) => ({ color: COL[s], label: t(k) })))}${markLegend()}
        <div id="chPers"></div>${tbl(tb.pers)}</section>
      <section class="card"><h3>${h(t('cEq'))}</h3><p class="cap">${h(t('cEqCap'))}</p>
        ${legendHTML(EQ_SIDES.map(([s, k]) => ({ color: COL[s], label: t(k) })))}
        <div class="eqgrid">${EQ_CATS.map(([c, k]) => `<div class="eqc"><h4>${h(t(k))}</h4><p class="now" id="now-${c}"></p><div id="ch-${c}"></div></div>`).join('')}</div>
        ${tbl(tb.eq)}</section>
      <section class="card"><h3>${h(t('cLoss'))}</h3><p class="cap">${h(t('cLossCap'))}</p>
        <div class="now lg" id="now-loss"></div><div id="chLoss"></div><p class="note">${h(t('lossDef'))}</p>${tbl(tb.loss)}</section>
      <section class="card" id="stWeap"></section>
      <section class="card"><h3>${h(t('stSources'))}</h3>${(data.sources || []).map(srcHTML).join('')}</section></div>`;
    const $ = (id) => root.querySelector('#' + id);
    charts.push(createChart($('chPers'), { kind: 'line', cat: 'personnel', height: 280, onDate, title: () => t('cPers'),
      series: PERS.map(([s, k]) => ({ color: COL[s], label: t(k), points: S.strength.personnel?.[s] || [] })) }));
    for (const [c, k] of EQ_CATS) charts.push(createChart($('ch-' + c), { kind: 'line', cat: c, height: 190, onDate, title: () => t(k),
      series: EQ_SIDES.map(([s, kk]) => ({ color: COL[s], label: t(kk), points: S.strength[c]?.[s] || [] })) }));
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
    $('stKpis').innerHTML = PERS.map(([s, k]) => tile(COL[s], t(k), rv[s], P[s], 'personnel')).join('') +
      `<div class="kpi"><div class="kl">${h(t('kRatio'))}</div><div class="kpv">${h(ratio)}</div><div class="ks">${h(t('kRatioSub'))}</div></div>`;
    for (const [c] of EQ_CATS) {
      $('now-' + c).innerHTML = EQ_SIDES.map(([s, k]) => { const pts = S.strength[c]?.[s] || [], r = valueAt(pts, day);
        return `<span title="${h(modeText(r, pts))}">${sw(COL[s])}<b>${h(fmtVal(r, c))}</b> <small>${h(r ? (r.mode === 'reported' ? t('lgRep') : t('lgInt')) : '–')}</small></span>`; }).join('');
    }
    $('now-loss').innerHTML = LOSS.map(([key, k, s, dash]) => { const p = periodAt(S.losses[key], day);
      return `<span>${sw(COL[s], dash)}${h(t(k))}: <b>${p ? h(t('perDay', fmtN(Math.round(perDay(p))))) : '–'}</b>${p ? ` <small>(${h(shortDate(p.from))} – ${h(shortDate(p.to))})</small>` : ''}</span>`; }).join('');
    $('stWeap').innerHTML = weapons;
    for (const ch of charts) ch.setDay(day);
  }

  return {
    setData(d) { data = d; S = buildSeries(d); render(); },
    setError(msg) { root.innerHTML = `<div class="st-inner"><p class="note">${h(t('stErr') + msg)}</p></div>`; },
    hasData: () => !!data,
    setDay(d) { day = d; update(); },
    /** Våpentyper fra databasen for dagen (sum over divisjonene som har materielldata). */
    setWeapons(sum, T, aggNote) {
      const has = sum && (Object.keys(sum.actual).length || Object.keys(sum.best).length);
      const rows = has ? Object.entries(sum.best).map(([equipment, quantity]) => ({ equipment, quantity })) : [];
      weapons = `<h3>${h(t('cWeap'))}</h3><p class="cap">${h(t('cWeapCap'))}</p>` + (has
        ? `<p class="note">${h(aggNote)}</p>${Object.keys(sum.actual).length ? `<div class="badges"><span class="badge ok">${h(t('aggActual'))}</span></div>${barsHTML(sum.actual, T)}` : ''}
           <div class="badges"><span class="badge warn">${h(t('aggBest'))}</span></div><div class="tblwrap">${tableHTML(rows, T, { skipTanks: true })}</div>`
        : `<p class="empty">${h(t('noWeap'))}</p>`);
      const el = root.querySelector('#stWeap'); if (el) el.innerHTML = weapons;
    },
    refresh: render,
  };
}
