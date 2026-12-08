// Området Tyskland og de allierte holdt på en dag, avledet av frontlinjen (like skjematisk som den).
//
// Sovjetisk side = nordfronten (segment 0) + en kobling gjennom Østersjøen + hovedfronten (segment 1) + lukking mot sør og øst.
// Aksens område = AXIS_SPHERE minus nøytrale land minus sovjetisk side. Lommer, brohoder og halvøyer som ikke følger
// av hovedlinjene kommer fra dataene (frontline.areas, side «axis» eller «su», med valgfri from/until).
// Kartet viser bare landdelen, så linjene gjennom sjøen trenger ikke følge kysten nøyaktig.

/** Det tyskkontrollerte og allierte Europa (grovt), uten Spania, Portugal, Storbritannia, Tyrkia og Iran. */
export const AXIS_SPHERE = [
  [3.0, 82], [80, 82], [80, 36], [60, 36], [53.9, 37.3], [48.9, 38.4], [44.8, 39.7], [43.5, 41.1], [41.55, 41.55],
  [40.0, 41.15], [38.0, 41.2], [36.3, 41.85], [35.2, 42.15], [33.0, 42.05], [31.0, 41.35], [29.2, 41.35], [28.1, 42.0],
  [27.0, 42.05], [26.35, 41.72], [26.6, 41.35], [26.3, 40.95], [26.05, 40.73], [25.6, 40.5], [25.6, 35.0], [11.0, 36.3],
  [7.5, 38.7], [3.17, 42.43], [-1.78, 43.37], [-4.5, 44.5], [-5.5, 48.8], [1.55, 51.0], [3.0, 51.6], [3.0, 62],
];
/** Sverige: grensen mot Norge og Finland, deretter gjennom sjøen utenfor kysten. */
export const SWEDEN = [
  [11.15, 59.05], [11.75, 59.25], [12.2, 59.9], [12.5, 60.4], [12.85, 61.1], [12.2, 61.9], [12.3, 62.3], [12.1, 63.3],
  [12.65, 63.95], [14.05, 64.45], [14.25, 65.15], [14.6, 66.1], [15.5, 66.3], [16.3, 67.0], [17.4, 67.85], [18.15, 68.45],
  [19.95, 68.4], [20.55, 69.06], [21.3, 68.85], [22.4, 68.45], [23.1, 68.15], [23.65, 67.95], [23.55, 67.2], [23.8, 66.85],
  [23.65, 66.4], [24.15, 65.82], [23.4, 65.4], [22.4, 64.6], [20.95, 63.5], [20.0, 62.5], [19.4, 61.0], [19.2, 60.15],
  [19.3, 59.6], [19.9, 59.3], [19.7, 58.0], [19.3, 57.0], [18.1, 56.6], [17.4, 56.4], [16.4, 55.95], [15.6, 55.8],
  [14.5, 55.42], [13.5, 55.3], [12.75, 55.3], [12.78, 55.62], [12.66, 56.04], [12.2, 56.35], [11.6, 56.9], [11.45, 57.5],
  [10.95, 58.5], [11.05, 58.95],
];
export const SWITZERLAND = [[6.0, 46.15], [6.8, 47.5], [8.5, 47.8], [9.6, 47.55], [10.5, 46.85], [10.05, 46.25], [9.0, 45.85], [7.0, 45.9]];

// Sjøpunkter som kobler nordfrontens sørende (Karelen eller Lappland) med hovedfrontens nordende.
const BALTIC = [[20.4, 57.8], [19.6, 55.8], [16.5, 55.25], [13.2, 54.85], [10.8, 54.75]];
const GULF = [[27.0, 59.95], [24.3, 59.7], [21.6, 59.25], ...BALTIC];
const BOTHNIA = [[23.0, 64.9], [20.6, 62.8], [19.9, 60.8], [20.4, 59.4], ...BALTIC];
const RIGA = [[27.0, 59.95], [24.3, 59.7], [21.6, 59.25], [21.1, 58.2], [21.75, 57.85], [22.35, 57.83], [23.4, 57.75]];
const AZOV = [[37.0, 46.2], [36.3, 45.7], [36.6, 45.35], [36.58, 45.1], [36.7, 44.8], [36.7, 36]]; // gjennom Kertsjstredet

function segDist(p, a, b) {
  const k = Math.cos((p[1] * Math.PI) / 180);
  const ax = a[0] * k, bx = b[0] * k, px = p[0] * k;
  const dx = bx - ax, dy = b[1] - a[1];
  const t = Math.max(0, Math.min(1, ((px - ax) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy || 1)));
  return Math.hypot(px - (ax + t * dx), p[1] - (a[1] + t * dy));
}

/** Sjøpunktene mellom nordfrontens ende E og hovedfrontens start N. */
export function connector(E, N) {
  if (N[0] > 21.9 && N[0] < 24.8 && N[1] > 57.0 && N[1] < 58.75) return RIGA; // nordenden i Rigabukta (sommeren 1941)
  const L = [E, ...(E[1] > 62 ? BOTHNIA : GULF)];
  let best = 0, bd = Infinity;
  for (let i = 0; i < L.length - 1; i++) { const d = segDist(N, L[i], L[i + 1]); if (d < bd) { bd = d; best = i; } }
  return L.slice(1, best + 1);
}

/** Sørlig lukking fra hovedfrontens sørende S: gjennom Azovhavet og Kertsjstredet, ellers rett sør. */
export const southClosure = (S) => (S[0] > 34.8 && S[1] > 46.3 ? AZOV : [[S[0], 36]]);

/** Ringen for sovjetisk side, eller null uten front. */
export function sovietRing(segments) {
  const [north, main] = segments || [];
  if (!north?.length || !main?.length) return null;
  const E = north[north.length - 1], N = main[0], S = main[main.length - 1];
  return [...north, ...connector(E, N), ...main, ...southClosure(S), [60, 36], [80, 36], [80, 82], [north[0][0], 82]];
}

/** Områdene fra dataene som gjelder på dagen. */
export const activeAreas = (areas, day) => (areas || []).filter((a) => (!a.from || day >= a.from) && (!a.until || day <= a.until));

/** Alt kartet trenger: sovjetisk ring og aksens/sovjetiske ekstraområder for dagen. */
export function controlFor(front, day) {
  if (!front) return null;
  const act = activeAreas(front.areas, day);
  return { su: sovietRing(front.segments), axis: act.filter((a) => a.side === 'axis'), suAreas: act.filter((a) => a.side === 'su') };
}

export function inRing(p, ring) {
  let inside = false;
  for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) {
    const [xi, yi] = ring[i], [xj, yj] = ring[j];
    if ((yi > p[1]) !== (yj > p[1]) && p[0] < ((xj - xi) * (p[1] - yi)) / (yj - yi) + xi) inside = !inside;
  }
  return inside;
}

/** Holdt av aksen? Samme regel som maskeringen på kartet (uten kystlinjer). Brukes i tester. */
export function axisHeld(p, ctl) {
  if (!inRing(p, AXIS_SPHERE) || inRing(p, SWEDEN) || inRing(p, SWITZERLAND)) return false;
  if (ctl.suAreas.some((a) => inRing(p, a.coords))) return false;
  if (ctl.axis.some((a) => inRing(p, a.coords))) return true;
  return !(ctl.su && inRing(p, ctl.su));
}
