// Tidsserier for statistikken: rapporterte punkter med lineær interpolasjon mellom dem.
import { diffDays } from './temporal.js';

/** Verdi på en dag. null utenfor seriens første og siste punkt. mode: 'reported' | 'interpolated'. */
export function valueAt(points, day) {
  if (!points?.length || day < points[0].date || day > points[points.length - 1].date) return null;
  let lo = 0, hi = points.length - 1;
  while (hi - lo > 1) { const m = (lo + hi) >> 1; if (points[m].date <= day) lo = m; else hi = m; }
  const a = points[lo], b = points[hi];
  if (a.date === day) return { value: a.value, mode: 'reported', a, b: a };
  if (b.date === day) return { value: b.value, mode: 'reported', a: b, b };
  const t = diffDays(day, a.date) / diffDays(b.date, a.date);
  return { value: a.value + (b.value - a.value) * t, mode: 'interpolated', a, b };
}

/** Perioden (f.eks. kvartal) som inneholder dagen. */
export const periodAt = (rows, day) => rows?.find((r) => r.from <= day && day <= r.to) || null;
/** Gjennomsnitt per dag i en periode (begge ender inkludert). */
export const perDay = (r) => r.value / (diffDays(r.to, r.from) + 1);

/** Grupperer råradene fra databasen/øyeblikksbildet til serier: strength[category][side] = [punkter], losses[side:kind] = [perioder]. */
export function buildSeries(data) {
  const strength = {}, losses = {};
  for (const r of data.front_strength || []) ((strength[r.category] ||= {})[r.side] ||= []).push(r);
  for (const c of Object.values(strength)) for (const l of Object.values(c)) l.sort((a, b) => (a.date < b.date ? -1 : 1));
  for (const r of data.front_losses || []) (losses[`${r.side}:${r.kind}`] ||= []).push(r);
  for (const l of Object.values(losses)) l.sort((a, b) => (a.from < b.from ? -1 : 1));
  return { strength, losses };
}
