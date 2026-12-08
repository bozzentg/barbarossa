// Kartet: grunnkart i en zoomet gruppe; front, piler, lommer, byer, hendelser og avdelinger i skjermkoordinater.
import { geoConicConformal, geoPath } from 'd3-geo';
import { select } from 'd3-selection';
import { zoom as d3zoom, zoomIdentity } from 'd3-zoom';
import { feature, mesh } from 'topojson-client';
import { symbolDef } from './symbols.js';
import { echRank } from './data/temporal.js';
import { h, longDate, STATUS_NO, MODE_NO } from './format.js';

const NS = 'http://www.w3.org/2000/svg';
const BOUNDS = { type: 'MultiPoint', coordinates: [[15, 44.2], [45, 44.2], [36, 60.5], [17, 58]] };
// Automatisk detaljnivå etter zoom (når «Auto» er valgt)
const AUTO = [[1.8, 'army'], [4, 'corps'], [9, 'division'], [25, 'regiment'], [60, 'battalion'], [Infinity, 'squad']];
export const autoEchelon = (k) => AUTO.find(([lim]) => k < lim)[1];

export function createMap(svgEl, tipEl, { basemap, cities }) {
  const svg = select(svgEl);
  svg.html(`<defs>
    <pattern id="hatch-su" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="none"/><line x1="0" y1="0" x2="0" y2="7" stroke="var(--su)" stroke-width="2" stroke-opacity=".45"/></pattern>
    <pattern id="hatch-de" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)"><line x1="0" y1="0" x2="0" y2="7" stroke="var(--de)" stroke-width="2" stroke-opacity=".4"/></pattern>
    <marker id="ah-de" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="var(--de)"/></marker>
    <marker id="ah-su" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="var(--su)"/></marker>
  </defs><g class="zoomg"><g class="base"></g></g><g class="fg"></g><g class="evg"></g><g class="cityg"></g><g class="eventsg"></g><g class="unitg"></g><text class="frontlabel" x="12" y="0"></text>`);
  const defs = svg.select('defs').node();
  const zoomG = svg.select('.zoomg'), base = svg.select('.base');
  const fg = svg.select('.fg').node(), evg = svg.select('.evg').node(), cityg = svg.select('.cityg').node(),
    eventsg = svg.select('.eventsg').node(), unitg = svg.select('.unitg').node(), frontLabel = svg.select('.frontlabel').node();

  const proj = geoConicConformal().parallels([47, 62]).rotate([-28, 0]);
  const path = geoPath(proj);
  const land = feature(basemap, basemap.objects.land), lakes = feature(basemap, basemap.objects.lakes),
    rivers = feature(basemap, basemap.objects.rivers), borders = mesh(basemap, basemap.objects.borders);
  let T = zoomIdentity, W = 0, H = 0;
  let state = { units: [], threshold: 'auto', selected: null, front: null, events: [], eventGfx: null, selEvent: null, showFront: true, showEvents: true };
  const handlers = { unit: () => {}, event: () => {} };

  function fit() {
    W = svgEl.clientWidth; H = svgEl.clientHeight;
    proj.fitExtent([[20, 70], [W - 20, H - 20]], BOUNDS);
    base.html('');
    base.append('path').attr('class', 'land').attr('d', path(land));
    base.append('path').attr('class', 'lake').attr('d', path(lakes));
    base.append('path').attr('class', 'river').attr('d', path(rivers));
    base.append('path').attr('class', 'border').attr('d', path(borders)).attr('display', showBorders ? null : 'none');
  }
  let showBorders = false;
  const z = d3zoom().scaleExtent([0.6, 600]).on('zoom', (ev) => { T = ev.transform; zoomG.attr('transform', T); schedule(); });
  svg.call(z).on('dblclick.zoom', null);
  const P = (lon, lat) => { const p = proj([lon, lat]); return [T.applyX(p[0]), T.applyY(p[1])]; };
  const line = (coords) => 'M' + coords.map((c) => P(c[0], c[1]).map((v) => v.toFixed(1)).join(',')).join('L');

  let raf = 0;
  const schedule = () => { if (!raf) raf = requestAnimationFrame(() => { raf = 0; draw(); }); };

  function draw() {
    drawFront(); drawEventGfx(); drawCities(); drawEvents(); drawUnits();
  }

  function drawFront() {
    fg.innerHTML = '';
    const f = state.front;
    frontLabel.textContent = '';
    if (!f || !state.showFront) return;
    let s = '';
    f.segments.forEach((seg) => { const d = line(seg); s += `<path class="front-halo" d="${d}"/><path class="front" d="${d}"/>`; });
    (f.extra || []).forEach((seg) => { s += `<path class="front-extra" d="${line(seg)}"/>`; });
    fg.innerHTML = s;
    frontLabel.setAttribute('y', H - 10);
    frontLabel.setAttribute('x', W - 12); frontLabel.setAttribute('text-anchor', 'end');
    frontLabel.textContent = f.t > 0 ? `Frontlinje (skjematisk), interpolert mellom ${longDate(f.date)} og ${longDate(f.nextDate)}` : `Frontlinje (skjematisk) per ${longDate(f.date)}`;
  }

  function drawEventGfx() {
    evg.innerHTML = '';
    const g = state.eventGfx;
    if (!g || !state.showEvents) return;
    let s = '';
    for (const a of g.areas || []) s += `<path class="area ${a.kind === 'siege' ? 'siege' : ''}" d="${line(a.coords)}Z"/>`;
    for (const a of g.arrows || []) s += `<path class="arrow ${a.side === 'su' ? 'su' : 'de'}" marker-end="url(#ah-${a.side === 'su' ? 'su' : 'de'})" d="${line(a.coords)}"/>`;
    evg.innerHTML = s;
  }

  function drawCities() {
    const k = T.k;
    let s = '';
    for (const c of cities) {
      if ((c.rank === 2 && k < 1.5) || (c.rank === 3 && k < 2.6)) continue;
      const [x, y] = P(c.lon, c.lat);
      if (x < -50 || y < -20 || x > W + 50 || y > H + 20) continue;
      s += `<g class="city r${c.rank}" transform="translate(${x.toFixed(1)},${y.toFixed(1)})"><circle r="${c.rank === 1 ? 3.2 : 2.4}"/><text x="5" y="-4">${h(c.name)}</text></g>`;
    }
    cityg.innerHTML = s;
  }

  function drawEvents() {
    eventsg.innerHTML = '';
    if (!state.showEvents) return;
    const frag = document.createDocumentFragment();
    for (const e of state.events) {
      if (e.lon == null) continue;
      const [x, y] = P(e.lon, e.lat);
      const g = document.createElementNS(NS, 'g');
      g.setAttribute('class', 'ev' + (state.selEvent === e.id ? ' sel' : ''));
      g.setAttribute('transform', `translate(${x.toFixed(1)},${y.toFixed(1)})`);
      const r = e.importance === 1 ? 9 : 7;
      g.innerHTML = `<path d="${burst(r)}"/>` + (e.importance === 1 || T.k > 2 || state.selEvent === e.id ? `<text x="${r + 4}" y="4">${h(e.name_no)}</text>` : '');
      g.addEventListener('click', (ev) => { ev.stopPropagation(); handlers.event(e.id); });
      frag.appendChild(g);
    }
    eventsg.appendChild(frag);
  }

  function labelVisible(u) {
    const r = echRank(u.echelon), k = T.k;
    return (r <= 2 && k > 1.15) || (r === 3 && k > 2.2) || (r === 4 && k > 5) || (r === 5 && k > 6) || (r >= 6 && k > 12) || u.id === state.selected;
  }

  function drawUnits() {
    unitg.innerHTML = '';
    const maxR = echRank(state.threshold === 'auto' ? autoEchelon(T.k) : state.threshold);
    const scale = T.k < 1.5 ? 0.72 : T.k < 3 ? 0.85 : 1;
    const frag = document.createDocumentFragment();
    const list = state.units.filter((u) => u.p && (echRank(u.echelon) <= maxR || u.id === state.selected))
      .sort((a, b) => echRank(b.echelon) - echRank(a.echelon));
    for (const u of list) {
      const [x, y] = P(u.p.lon, u.p.lat);
      if (x < -40 || y < -40 || x > W + 40 || y > H + 40) continue;
      const d = symbolDef(defs, u, scale);
      const g = document.createElementNS(NS, 'g');
      const derived = u.p.mode === 'derived' || u.p.mode === 'centroid';
      g.setAttribute('class', 'u' + (derived ? ' derived' : '') + (state.selected === u.id ? ' sel' : ''));
      g.setAttribute('transform', `translate(${x.toFixed(1)},${y.toFixed(1)})`);
      let s = `<circle class="ring" r="${Math.max(d.w, d.h) / 2 + 4}"/>`;
      s += `<use href="#${d.id}" x="${-d.ax}" y="${-d.ay}" width="${d.w}" height="${d.h}"/>`;
      if (u.p.status === 'encircled') s += `<circle class="enc" r="${Math.max(d.w, d.h) / 2 + 6}"/>`;
      if (u.p.status === 'destroyed') s += `<path class="x" d="M${-d.w / 2},${-d.h / 2 + 4}L${d.w / 2},${d.h / 2}M${d.w / 2},${-d.h / 2 + 4}L${-d.w / 2},${d.h / 2}"/>`;
      if (labelVisible(u)) s += `<text x="${d.w - d.ax + 3}" y="4">${h(u.short || u.name)}</text>`;
      g.innerHTML = s;
      g.addEventListener('click', (ev) => { ev.stopPropagation(); handlers.unit(u.id); });
      g.addEventListener('mouseenter', (ev) => showTip(ev, u));
      g.addEventListener('mousemove', moveTip);
      g.addEventListener('mouseleave', hideTip);
      frag.appendChild(g);
    }
    unitg.appendChild(frag);
  }

  function showTip(ev, u) {
    tipEl.innerHTML = `<b>${h(u.name)}</b>${u.commander ? h(u.commander) + '<br>' : ''}${h(STATUS_NO[u.p.status] || '')} · ${h(MODE_NO[u.p.mode] || '')}` +
      (u.tanks ? `<br>Stridsvogner: ${h(u.tanks)} (per ${h(longDate(u.tanksDate))})` : '');
    tipEl.hidden = false; moveTip(ev);
  }
  function moveTip(ev) {
    const r = svgEl.getBoundingClientRect();
    const x = ev.clientX - r.left + 14, y = ev.clientY - r.top + 12;
    tipEl.style.left = Math.min(x, r.width - 290) + 'px'; tipEl.style.top = y + 'px';
  }
  function hideTip() { tipEl.hidden = true; }

  const ro = new ResizeObserver(() => { fit(); schedule(); });
  ro.observe(svgEl);
  fit();

  return {
    on(name, fn) { handlers[name] = fn; },
    update(patch) { Object.assign(state, patch); schedule(); },
    zoomLevel: () => T.k,
    setBorders(v) { showBorders = v; base.select('.border').attr('display', v ? null : 'none'); },
    reset() { svg.call(z.transform, zoomIdentity); },
    focus(lon, lat, k) {
      const p = proj([lon, lat]);
      const kk = Math.max(T.k, k || 2.5);
      svg.call(z.transform, zoomIdentity.translate(W / 2 - p[0] * kk, H / 2 - p[1] * kk).scale(kk));
    },
    fitTo(points) {
      if (!points.length) return;
      const ps = points.map((c) => proj(c));
      const xs = ps.map((p) => p[0]), ys = ps.map((p) => p[1]);
      const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
      const k = Math.min(12, 0.75 / Math.max((x1 - x0) / W, (y1 - y0) / H, 0.02));
      svg.call(z.transform, zoomIdentity.translate(W / 2 - ((x0 + x1) / 2) * k, H / 2 - ((y0 + y1) / 2) * k).scale(k));
    },
  };
}

function burst(r) {
  const pts = [];
  for (let i = 0; i < 16; i++) { const a = (Math.PI * 2 * i) / 16, rr = i % 2 ? r * 0.5 : r; pts.push(`${(Math.cos(a) * rr).toFixed(1)},${(Math.sin(a) * rr).toFixed(1)}`); }
  return 'M' + pts.join('L') + 'Z';
}
