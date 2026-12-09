// Kartet: grunnkart i en zoomet gruppe; front, piler, lommer, byer, hendelser og avdelinger i skjermkoordinater.
import { geoConicConformal, geoPath } from 'd3-geo';
import { select } from 'd3-selection';
import { zoom as d3zoom, zoomIdentity } from 'd3-zoom';
import { feature, mesh } from 'topojson-client';
import { symbolDef, markOf, sideOf, TAG } from './symbols.js';
import { burstPath, swordsPath } from './evicons.js';
import { echRank } from './data/temporal.js';
import { AXIS_SPHERE, SWEDEN, SWITZERLAND, controlFor } from './data/control.js';
import { h, longDate, period } from './format.js';
import { t, tm, L, evName } from './i18n.js';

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
    <pattern id="ctrl-hatch" patternUnits="userSpaceOnUse" width="6" height="6" patternTransform="rotate(45)"><rect width="6" height="6" style="fill:var(--ctrl)"/><line x1="0" y1="0" x2="0" y2="6" style="stroke:var(--ctrl-line)" stroke-width="2"/></pattern>
    <mask id="ctrlmask" maskUnits="userSpaceOnUse" x="-100000" y="-100000" width="200000" height="200000">
      <path class="m-sphere" fill="#fff"/><path class="m-neutral" fill="#000"/><path class="m-su" fill="#000"/><path class="m-ax" fill="#fff"/><path class="m-sua" fill="#000"/>
    </mask>
    <marker id="ah-de" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="var(--de)"/></marker>
    <marker id="ah-su" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="var(--su)"/></marker>
  </defs><g class="zoomg"><g class="base"></g></g><g class="fg"></g><g class="evg"></g><g class="cityg"></g><g class="unitg"></g><g class="eventsg"></g><text class="frontlabel" x="12" y="0"></text>`);
  const defs = svg.select('defs').node();
  const hatch = svg.select('#ctrl-hatch').node(); // skravering i fast skjermstørrelse uansett zoom
  const zoomG = svg.select('.zoomg'), base = svg.select('.base');
  const fg = svg.select('.fg').node(), evg = svg.select('.evg').node(), cityg = svg.select('.cityg').node(),
    eventsg = svg.select('.eventsg').node(), unitg = svg.select('.unitg').node(), frontLabel = svg.select('.frontlabel').node();

  const proj = geoConicConformal().parallels([47, 62]).rotate([-28, 0]);
  const path = geoPath(proj);
  const land = feature(basemap, basemap.objects.land), lakes = feature(basemap, basemap.objects.lakes),
    rivers = feature(basemap, basemap.objects.rivers), borders = mesh(basemap, basemap.objects.borders);
  let T = zoomIdentity, W = 0, H = 0;
  let state = { units: [], threshold: 'auto', selected: null, front: null, events: [], eventGfx: null, selEvent: null, evDetail: null, day: null, showFront: true, showEvents: true, showAir: true, focus: 'de' };
  const handlers = { unit: () => {}, event: () => {} };

  function fit() {
    W = svgEl.clientWidth; H = svgEl.clientHeight;
    proj.fitExtent([[20, 70], [W - 20, H - 20]], BOUNDS);
    base.html('');
    const landD = path(land);
    base.append('path').attr('class', 'land').attr('d', landD);
    // området aksen holdt: en kopi av landet, maskert med sovjetisk side, nøytrale land, lommer og brohoder
    base.append('path').attr('class', 'ctrl').attr('d', landD).attr('mask', 'url(#ctrlmask)');
    mask.select('.m-sphere').attr('d', ringD(AXIS_SPHERE));
    mask.select('.m-neutral').attr('d', ringD(SWEDEN) + ringD(SWITZERLAND));
    updateControl();
    base.append('path').attr('class', 'lake').attr('d', path(lakes));
    base.append('path').attr('class', 'river').attr('d', path(rivers));
    base.append('path').attr('class', 'border').attr('d', path(borders)).attr('display', showBorders ? null : 'none');
  }
  let showBorders = false;
  const mask = svg.select('#ctrlmask');
  const ringD = (r) => 'M' + r.map((c) => proj(c).map((v) => v.toFixed(1)).join(',')).join('L') + 'Z';
  let ctrlKey = '';
  function updateControl() {
    const ctl = state.showFront ? controlFor(state.front, state.day || '') : null;
    base.select('.ctrl').attr('display', ctl?.su ? null : 'none');
    if (!ctl?.su) return;
    const suD = ringD(ctl.su), axD = ctl.axis.map((a) => ringD(a.coords)).join(''), suaD = ctl.suAreas.map((a) => ringD(a.coords)).join('');
    const key = suD + '|' + axD + '|' + suaD;
    if (key === ctrlKey) return;
    ctrlKey = key;
    mask.select('.m-su').attr('d', suD); mask.select('.m-ax').attr('d', axD); mask.select('.m-sua').attr('d', suaD);
  }
  const z = d3zoom().scaleExtent([0.6, 600]).on('zoom', (ev) => { T = ev.transform; tipEl.hidden = true; zoomG.attr('transform', T); hatch.setAttribute('patternTransform', `scale(${1 / T.k}) rotate(45)`); schedule(); });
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
    frontLabel.textContent = f.t > 0 ? t('frontInterp', longDate(f.date), longDate(f.nextDate)) : t('frontAt', longDate(f.date));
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
      s += `<g class="city r${c.rank}" transform="translate(${x.toFixed(1)},${y.toFixed(1)})"><circle r="${c.rank === 1 ? 3.2 : 2.4}"/><text x="5" y="-4">${h(L(c, 'name'))}</text></g>`;
    }
    cityg.innerHTML = s;
  }

  function drawEvents() {
    eventsg.innerHTML = '';
    if (!state.showEvents) return;
    const det = state.evDetail && state.evDetail.id === state.selEvent ? state.evDetail : null;
    const kidIds = new Set((det?.children || []).map((c) => c.id));
    // aktive hendelser + trefningene i valgt slag (uansett dato)
    const list = [...state.events];
    const have = new Set(list.map((e) => e.id));
    for (const c of det?.children || []) if (!have.has(c.id)) { list.push({ ...c, inactive: true }); have.add(c.id); }
    if (det && !have.has(det.id)) list.push({ ...det, inactive: true });
    // store slag under, trefninger over
    list.sort((a, b) => (a.kind === 'engagement') - (b.kind === 'engagement') || b.importance - a.importance);
    const frag = document.createDocumentFragment();
    // nummererte punkter fra forløpet til valgt slag
    if (det?.chronology?.length) {
      let n = 0;
      for (const k of det.chronology) {
        if (k.lon == null) continue;
        n++;
        const [x, y] = P(k.lon, k.lat);
        const g = document.createElementNS(NS, 'g');
        g.setAttribute('class', 'chpin' + (state.day && k.date < state.day ? ' past' : '') + (state.day === k.date ? ' cur' : ''));
        g.setAttribute('transform', `translate(${x.toFixed(1)},${y.toFixed(1)})`);
        g.innerHTML = `<circle r="8"/><text y="3.5">${n}</text><title>${h(longDate(k.date))}: ${h(L(k, 'text'))}</title>`;
        frag.appendChild(g);
      }
    }
    for (const e of list) {
      if (e.lon == null) continue;
      const [x, y] = P(e.lon, e.lat);
      if (x < -60 || y < -30 || x > W + 60 || y > H + 30) continue;
      const eng = e.kind === 'engagement';
      const sel = state.selEvent === e.id, kid = kidIds.has(e.id);
      const g = document.createElementNS(NS, 'g');
      g.setAttribute('class', 'ev' + (eng ? ' eng' : '') + (sel ? ' sel' : '') + (kid ? ' kid' : '') + (e.inactive ? ' off' : ''));
      g.setAttribute('transform', `translate(${x.toFixed(1)},${y.toFixed(1)})`);
      const r = eng ? 6.5 : e.importance === 1 ? 9 : 7;
      const showLabel = sel || kid || (eng ? T.k > 3 : e.importance === 1 || T.k > 2);
      g.innerHTML = (sel ? `<circle class="selring" r="${r + 6}"/>` : '') +
        (eng ? `<path class="halo" d="${swordsPath(r)}"/><path class="sw" d="${swordsPath(r)}"/>` : `<path d="${burstPath(r)}"/>`) +
        (showLabel ? `<text x="${r + 4}" y="4">${h(evName(e))}</text>` : '') +
        `<title>${h(evName(e))} (${h(period(e.start, e.end))})</title>`;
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
    // Den røde armé har omtrent fire ganger så mange armeer som tyskerne: i automodus trengs litt mer zoom før de vises
    const maxSu = state.threshold !== 'auto' ? maxR : T.k < 1.6 ? echRank('army_group') : echRank(autoEchelon(T.k / 1.5));
    const scale = T.k < 1.5 ? 0.72 : T.k < 3 ? 0.85 : 1;
    const frag = document.createDocumentFragment();
    const tags = []; // SS/LW/VVS-merkelapper tegnes øverst, så de ikke skjules av andre symboler
    const air = (u) => markOf(u) === 'lw' || markOf(u) === 'vvs';
    const fo = (u) => (sideOf(u) === state.focus ? 1 : 0); // siden med fokus tegnes øverst
    // valgt slag: deltakerne på begge sider vises uavhengig av zoomnivå og tones ikke ned
    const det = state.evDetail && state.evDetail.id === state.selEvent ? state.evDetail : null;
    const part = new Set((det?.participants || []).map((p) => p.unit));
    const list = state.units.filter((u) => u.p && (echRank(u.echelon) <= (u.nation === 'SU' ? maxSu : maxR) || u.id === state.selected || part.has(u.id)) && (state.showAir || !air(u)))
      .sort((a, b) => fo(a) - fo(b) || echRank(b.echelon) - echRank(a.echelon));
    for (const u of list) {
      const [x, y] = P(u.p.lon, u.p.lat);
      if (x < -40 || y < -40 || x > W + 40 || y > H + 40) continue;
      const d = symbolDef(defs, u, u.nation === 'SU' ? scale * 0.86 : scale); // ruter er større enn rektangel ved samme størrelse
      const g = document.createElementNS(NS, 'g');
      const derived = u.p.mode === 'derived' || u.p.mode === 'centroid' || u.p.mode === 'support';
      const mk = markOf(u);
      const inEv = part.has(u.id);
      const dim = !fo(u) && !inEv;
      g.setAttribute('class', 'u' + (derived ? ' derived' : '') + (mk ? ' mk-' + mk : '') + (dim ? ' dim' : '') + (inEv ? ' part' : '') + (state.selected === u.id ? ' sel' : ''));
      g.setAttribute('transform', `translate(${x.toFixed(1)},${y.toFixed(1)})`);
      let s = `<circle class="ring" r="${Math.max(d.w, d.h) / 2 + 4}"/>`;
      s += `<use href="#${d.id}" x="${-d.ax}" y="${-d.ay}" width="${d.w}" height="${d.h}"/>`;
      if (u.p.status === 'encircled') s += `<circle class="enc" r="${Math.max(d.w, d.h) / 2 + 6}"/>`;
      if (u.p.status === 'destroyed') s += `<path class="x" d="M${-d.w / 2},${-d.h / 2 + 4}L${d.w / 2},${d.h / 2}M${d.w / 2},${-d.h / 2 + 4}L${-d.w / 2},${d.h / 2}"/>`;
      // merkelapp for Waffen-SS og Luftwaffe til venstre for symbolet
      const tw = mk === 'ss' ? 17 : mk === 'lw' ? 19 : 25;
      if (mk) tags.push(`<g class="tag tag-${mk}${dim ? ' dim' : ''}" transform="translate(${x.toFixed(1)},${y.toFixed(1)})"><g transform="translate(${(-d.ax - tw - 2).toFixed(1)},-5.5)"><rect width="${tw}" height="11" rx="2"/><text x="${tw / 2}" y="8.6">${TAG[mk]}</text></g></g>`);
      if (labelVisible(u) || inEv) s += `<text x="${d.w - d.ax + 3}" y="4">${h(u.short || u.name)}</text>`;
      g.innerHTML = s;
      g.addEventListener('click', (ev) => { ev.stopPropagation(); handlers.unit(u.id); });
      g.addEventListener('mouseenter', (ev) => showTip(ev, u));
      g.addEventListener('mousemove', moveTip);
      g.addEventListener('mouseleave', hideTip);
      frag.appendChild(g);
    }
    unitg.appendChild(frag);
    if (tags.length) unitg.insertAdjacentHTML('beforeend', `<g class="tags">${tags.join('')}</g>`);
  }

  function showTip(ev, u) {
    const supName = u.support ? state.units.find((x) => x.id === u.support)?.name : null;
    tipEl.innerHTML = `<b>${h(u.name)}</b>${u.commander ? h(u.commander) + '<br>' : ''}${supName ? h(t('tipSupport', supName)) : `${h(tm('status', u.p.status))} · ${h(tm('mode', u.p.mode))}`}` +
      (u.tanks ? `<br>${h(t('tipTanks', u.tanks, longDate(u.tanksDate)))}` : '');
    tipEl.hidden = false; moveTip(ev);
  }
  function moveTip(ev) {
    const r = svgEl.getBoundingClientRect();
    const x = ev.clientX - r.left + 14, y = ev.clientY - r.top + 12;
    tipEl.style.left = Math.min(x, r.width - 290) + 'px'; tipEl.style.top = y + 'px';
  }
  function hideTip() { tipEl.hidden = true; }

  const ro = new ResizeObserver(() => { if (!svgEl.clientWidth) return; fit(); schedule(); }); // skjult i statistikkvisningen
  ro.observe(svgEl);
  fit();

  return {
    on(name, fn) { handlers[name] = fn; },
    update(patch) {
      Object.assign(state, patch);
      if ('front' in patch || 'day' in patch || 'showFront' in patch) updateControl();
      schedule();
    },
    redraw: schedule,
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
