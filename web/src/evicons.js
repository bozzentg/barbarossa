// Kartmerker for hendelser: slag/operasjon = stjerneutbrudd, trefning = kryssede sverd. Brukes på kart, i tre, panel og tegnforklaring.
const f = (v) => v.toFixed(1);

export function burstPath(r) {
  const pts = [];
  for (let i = 0; i < 16; i++) { const a = (Math.PI * 2 * i) / 16, rr = i % 2 ? r * 0.5 : r; pts.push(`${f(Math.cos(a) * rr)},${f(Math.sin(a) * rr)}`); }
  return 'M' + pts.join('L') + 'Z';
}

// To kryssede sverd: blad, parerstang og hjalt for hvert
export function swordsPath(r) {
  const h = 0.5 * r, g = 0.36 * r;
  return [
    `M${f(-r)},${f(-r)}L${f(h)},${f(h)}`, `M${f(h - g)},${f(h + g)}L${f(h + g)},${f(h - g)}`, `M${f(h)},${f(h)}L${f(r)},${f(r)}`,
    `M${f(r)},${f(-r)}L${f(-h)},${f(h)}`, `M${f(-h - g)},${f(h - g)}L${f(-h + g)},${f(h + g)}`, `M${f(-h)},${f(h)}L${f(-r)},${f(r)}`,
  ].join('');
}

export const isEngagement = (e) => e?.kind === 'engagement';

/** Lite frittstående ikon (HTML-streng) for lister og tegnforklaring. */
export function evIconSVG(kind, size = 14) {
  const r = size / 2 - 1.5, c = size / 2;
  return kind === 'engagement'
    ? `<svg class="evi eng" width="${size}" height="${size}" viewBox="0 0 ${size} ${size}" aria-hidden="true"><g transform="translate(${c},${c})"><path class="halo" d="${swordsPath(r * 0.85)}"/><path class="sw" d="${swordsPath(r * 0.85)}"/></g></svg>`
    : `<svg class="evi bat" width="${size}" height="${size}" viewBox="0 0 ${size} ${size}" aria-hidden="true"><g transform="translate(${c},${c})"><path d="${burstPath(r)}"/></g></svg>`;
}
