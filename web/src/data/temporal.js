// Tidslogikk – samme regler som api/app/temporal.py (hold dem i takt).
export const START = '1941-06-22';
export const END = '1945-05-08';
const DAY = 86400000;
export const toMs = (s) => Date.parse(s + 'T00:00:00Z');
export const fromMs = (ms) => new Date(ms).toISOString().slice(0, 10);
export const addDays = (s, n) => fromMs(toMs(s) + n * DAY);
export const diffDays = (a, b) => Math.round((toMs(a) - toMs(b)) / DAY);
export const clampDay = (s) => (s < START ? START : s > END ? END : s);
export const TOTAL_DAYS = diffDays(END, START) + 1;

export function interpolate(day, prev, next) {
  if (!prev) return null;
  if (prev.date === day) return { lon: prev.lon, lat: prev.lat, status: prev.status, precision: prev.precision, mode: 'known', anchor: prev.date };
  if (next) {
    const span = diffDays(next.date, prev.date);
    const t = span ? diffDays(day, prev.date) / span : 0;
    return { lon: +(prev.lon + (next.lon - prev.lon) * t).toFixed(4), lat: +(prev.lat + (next.lat - prev.lat) * t).toFixed(4),
      status: prev.status, precision: prev.precision, mode: 'interpolated', anchor: prev.date };
  }
  const hold = prev.hold_days;
  if (hold == null || diffDays(day, prev.date) <= hold)
    return { lon: prev.lon, lat: prev.lat, status: prev.status, precision: prev.precision, mode: 'held', anchor: prev.date };
  return null;
}

// ---------- avledede posisjoner (felles for API- og statisk modus)
export const ECHELONS = ['command', 'army_group', 'army', 'corps', 'division', 'brigade', 'regiment', 'battalion', 'company', 'platoon', 'squad'];
export const echRank = (e) => ECHELONS.indexOf(e);
const SPACING_KM = { army_group: 120, army: 60, corps: 26, division: 13, brigade: 10, regiment: 4.5, battalion: 1.8, company: 0.7, platoon: 0.25, squad: 0.08 };

/** Legger til u.p = {lon,lat,mode,status} for alle enheter. mode: known|interpolated|held|centroid|derived */
export function derivePositions(units) {
  const byId = new Map(units.map((u) => [u.id, u]));
  const kids = new Map();
  for (const u of units) {
    if (u.parent && byId.has(u.parent)) { if (!kids.has(u.parent)) kids.set(u.parent, []); kids.get(u.parent).push(u); }
  }
  for (const list of kids.values()) list.sort((a, b) => echRank(a.echelon) - echRank(b.echelon) || a.id.localeCompare(b.id, 'nb', { numeric: true }));
  for (const u of units) u.p = u.pos ? { ...u.pos } : null;
  // 1) nedenfra og opp: tyngdepunkt av underavdelinger med posisjon
  const visit = (u, seen = new Set()) => {
    if (seen.has(u.id)) return u.p; seen.add(u.id);
    const ch = kids.get(u.id) || [];
    const pts = ch.map((c) => visit(c, seen)).filter(Boolean);
    if (!u.p && pts.length) {
      const lon = pts.reduce((s, p) => s + p.lon, 0) / pts.length, lat = pts.reduce((s, p) => s + p.lat, 0) / pts.length;
      const counts = {};
      for (const p of pts) counts[p.status] = (counts[p.status] || 0) + 1;
      const calm = Object.entries(counts).filter(([k]) => k !== 'encircled' && k !== 'destroyed').sort((a, b) => b[1] - a[1]);
      const status = calm.length ? calm[0][0] : pts[0].status;
      u.p = { lon, lat, mode: 'centroid', status };
    }
    return u.p;
  };
  units.filter((u) => !u.parent || !byId.has(u.parent)).forEach((u) => visit(u));
  // 2) ovenfra og ned: plasser resten i en rekke ved overordnet
  const place = (u) => {
    const ch = kids.get(u.id) || [];
    // enheter i Stavkas reserve uten egen posisjon (f.eks. stridsvognkorps under oppfriskning) tegnes ikke ved Moskva
    const missing = u.id === 'stavka' ? [] : ch.filter((c) => !c.p);
    if (u.p && missing.length) {
      const km = SPACING_KM[missing[0].echelon] || 5;
      const n = missing.length;
      missing.forEach((c, i) => {
        const dy = (i - (n - 1) / 2) * km, dx = km * 0.6;
        c.p = { lon: u.p.lon + dx / (111.32 * Math.cos((u.p.lat * Math.PI) / 180)), lat: u.p.lat + dy / 110.57, mode: 'derived', status: u.p.status };
      });
    }
    ch.forEach(place);
  };
  units.filter((u) => !u.parent || !byId.has(u.parent)).forEach(place);
  // 3) luftflåter uten egen posisjon: skjematisk litt bak (vest for) armégruppen de støttet
  let moved = false;
  for (const u of units) {
    const g = !u.p && u.support ? byId.get(u.support) : null;
    if (!g?.p) continue;
    const k = Math.cos((g.p.lat * Math.PI) / 180);
    u.p = { lon: g.p.lon - 90 / (111.32 * k), lat: g.p.lat + 30 / 110.57, mode: 'support', status: 'reserve' };
    moved = true;
  }
  if (moved) units.filter((u) => !u.parent || !byId.has(u.parent)).forEach((u) => visit(u)); // f.eks. OKL: tyngdepunkt av luftflåtene
  return { byId, kids };
}

// ---------- frontlinjer: resampling + lineær morf
function resample(line, n) {
  const d = [0];
  for (let i = 1; i < line.length; i++) d.push(d[i - 1] + Math.hypot(line[i][0] - line[i - 1][0], line[i][1] - line[i - 1][1]));
  const total = d[d.length - 1] || 1, out = [];
  let j = 0;
  for (let k = 0; k < n; k++) {
    const t = (k / (n - 1)) * total;
    while (j < d.length - 2 && d[j + 1] < t) j++;
    const seg = d[j + 1] - d[j] || 1, f = (t - d[j]) / seg;
    out.push([line[j][0] + (line[j + 1][0] - line[j][0]) * f, line[j][1] + (line[j + 1][1] - line[j][1]) * f]);
  }
  return out;
}
export function morphFront(pair) {
  const { prev, next, t } = pair;
  if (!prev) return null;
  const areas = prev.areas || [];
  if (!next || t <= 0) return { segments: prev.segments, extra: prev.segments.slice(2), areas, date: prev.date, nextDate: next?.date ?? null, t: 0 };
  const segs = [];
  for (let i = 0; i < 2; i++) {
    const a = prev.segments[i], b = next.segments[i];
    if (!a || !b) { if (a) segs.push(a); continue; }
    const N = 160, ra = resample(a, N), rb = resample(b, N);
    segs.push(ra.map((p, k) => [p[0] + (rb[k][0] - p[0]) * t, p[1] + (rb[k][1] - p[1]) * t]));
  }
  return { segments: segs, extra: prev.segments.slice(2), areas, date: prev.date, nextDate: next.date, t };
}

export function frontlinePair(day, lines) {
  let prev = null, next = null;
  for (const ln of lines) { if (ln.date <= day) prev = ln; else if (!next) next = ln; }
  if (!prev) return { prev: null, next: lines[0] || null, t: 0 };
  if (!next) return { prev, next: null, t: 0 };
  const span = diffDays(next.date, prev.date);
  return { prev, next, t: span ? diffDays(day, prev.date) / span : 0 };
}
