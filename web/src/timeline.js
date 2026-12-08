// Tidslinje 22.06.1941–08.05.1945 med hendelser i baner og dra-bar markør.
import { START, END, diffDays, addDays, TOTAL_DAYS } from './data/temporal.js';
import { h, period } from './format.js';
import { evName } from './i18n.js';

export function createTimeline(svg, events, { onDate, onEvent }) {
  let W = 0, day = START, sel = null;
  const PAD = 12, LANE = 9, TOP = 4, TRACK_Y = 74;
  // pakk hendelser i baner (viktigste først)
  const lanes = [];
  // trefninger vises som små merker på sporet, ikke som egne baner
  const engagements = events.filter((e) => e.kind === 'engagement');
  const placed = events.filter((e) => e.kind !== 'engagement').sort((a, b) => a.importance - b.importance || (a.start < b.start ? -1 : 1)).map((e) => {
    let li = 0;
    while (lanes[li] && lanes[li].some((o) => !(e.end < o.start || e.start > o.end))) li++;
    (lanes[li] ||= []).push(e);
    return { ...e, lane: li };
  });
  const nLanes = Math.min(lanes.length, 6);
  const x = (d) => PAD + (diffDays(d, START) / (TOTAL_DAYS - 1)) * (W - PAD * 2);
  const dayAt = (px) => addDays(START, Math.round(((px - PAD) / (W - PAD * 2)) * (TOTAL_DAYS - 1)));

  function render() {
    W = svg.clientWidth || 800;
    let s = `<rect class="track" x="${PAD}" y="${TRACK_Y - 3}" width="${W - PAD * 2}" height="6" rx="3"/>`;
    for (const y of [1942, 1943, 1944, 1945]) {
      const xx = x(`${y}-01-01`);
      s += `<line class="tick" x1="${xx}" x2="${xx}" y1="${TOP}" y2="${TRACK_Y + 6}"/><text class="yr" x="${xx + 3}" y="${TRACK_Y + 18}">${y}</text>`;
    }
    s += `<text class="yr" x="${PAD}" y="${TRACK_Y + 18}">1941</text>`;
    for (const e of placed) {
      if (e.lane >= nLanes) continue;
      const x0 = x(e.start), x1 = Math.max(x(e.end), x0 + 3);
      s += `<g class="bar i${e.importance}${sel === e.id ? ' sel' : ''}" data-id="${h(e.id)}"><title>${h(evName(e))} (${h(period(e.start, e.end))})</title>` +
        `<rect x="${x0.toFixed(1)}" y="${TOP + e.lane * LANE}" width="${(x1 - x0).toFixed(1)}" height="${LANE - 2}" rx="2"/></g>`;
    }
    for (const e of engagements) {
      const xm = x(e.start), on = sel === e.id || sel === e.parent;
      s += `<g class="eng${on ? ' sel' : ''}" data-id="${h(e.id)}"><title>${h(evName(e))} (${h(period(e.start, e.end))})</title>` +
        `<path d="M${xm.toFixed(1)},${TRACK_Y - 12}l3.5,3.5l-3.5,3.5l-3.5,-3.5z"/></g>`;
    }
    const cx = x(day);
    s += `<line class="cursor" x1="${cx}" x2="${cx}" y1="${TOP}" y2="${TRACK_Y + 4}"/><circle class="knob" cx="${cx}" cy="${TRACK_Y}" r="7"/>`;
    svg.innerHTML = s;
    svg.setAttribute('aria-valuenow', diffDays(day, START) + 1);
    svg.setAttribute('aria-valuetext', day);
  }

  let drag = false;
  svg.addEventListener('pointerdown', (ev) => {
    const bar = ev.target.closest('.bar, .eng');
    if (bar) { onEvent(bar.dataset.id); return; }
    drag = true; svg.setPointerCapture(ev.pointerId); move(ev);
  });
  const move = (ev) => { if (!drag) return; const r = svg.getBoundingClientRect(); const d = dayAt(ev.clientX - r.left); onDate(d < START ? START : d > END ? END : d); };
  svg.addEventListener('pointermove', move);
  svg.addEventListener('pointerup', () => { drag = false; });
  svg.addEventListener('keydown', (ev) => {
    const step = ev.shiftKey ? 7 : 1;
    if (ev.key === 'ArrowRight') { onDate(addDays(day, step)); ev.preventDefault(); }
    if (ev.key === 'ArrowLeft') { onDate(addDays(day, -step)); ev.preventDefault(); }
  });
  new ResizeObserver(render).observe(svg);
  return {
    set(d, selected = sel) { day = d; sel = selected; render(); },
    refresh: render,
  };
}
