// Sovjetiske symboler på riktig side av den skjematiske frontlinjen.
//
// Sporene for de sovjetiske armeene går gjennom navngitte steder og er like skjematiske som frontlinjene. Der et punkt havner
// på aksens side (f.eks. under en rask fremrykning mellom to kjente datoer), flyttes det rett over nærmeste linje: hovedfronten,
// nordfronten eller kanten av en lomme/et brohode. Omringede og knuste avdelinger står der sporet sier.
import { controlFor, axisHeld } from './control.js';

const OFFSET = 0.22; // ca. 25 km
const rad = (d) => (d * Math.PI) / 180;

function nearest(p, lines) {
  let best = null;
  const k = Math.cos(rad(p[1]));
  for (const line of lines) {
    for (let i = 0; i < line.length - 1; i++) {
      const a = line[i], b = line[i + 1];
      const ax = a[0] * k, bx = b[0] * k, px = p[0] * k, dx = bx - ax, dy = b[1] - a[1];
      const t = Math.max(0, Math.min(1, ((px - ax) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy || 1)));
      const q = [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];
      const d = Math.hypot((q[0] - p[0]) * k, q[1] - p[1]);
      if (!best || d < best.d) best = { q, a, b, d };
    }
  }
  return best;
}

/** Flytter u.pos for sovjetiske avdelinger som ligger på aksens side. Returnerer antall flyttede. */
export function snapSoviet(units, front, day) {
  const ctl = front && controlFor(front, day);
  if (!ctl) return 0;
  const lines = [...front.segments, ...ctl.axis.map((a) => [...a.coords, a.coords[0]])];
  let n = 0;
  for (const u of units) {
    if (u.nation !== 'SU' || !u.pos || u.pos.status === 'encircled' || u.pos.status === 'destroyed') continue;
    const p = [u.pos.lon, u.pos.lat];
    if (!axisHeld(p, ctl)) continue;
    const m = nearest(p, lines);
    if (!m) continue;
    const k = Math.cos(rad(m.q[1]));
    let dx = (m.b[0] - m.a[0]) * k, dy = m.b[1] - m.a[1];
    const len = Math.hypot(dx, dy) || 1;
    dx /= len; dy /= len;
    for (const s of [OFFSET, 2 * OFFSET]) {
      const c = [[-dy, dx], [dy, -dx]].map(([nx, ny]) => [m.q[0] + (nx * s) / k, m.q[1] + ny * s]).find((c) => !axisHeld(c, ctl));
      if (c) { u.pos = { ...u.pos, lon: +c[0].toFixed(4), lat: +c[1].toFixed(4), mode: 'snapped' }; n++; break; }
    }
  }
  return n;
}
