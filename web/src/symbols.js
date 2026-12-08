// NATO-/APP-6-symboler (MIL-STD-2525C bokstavkoder) via milsymbol. Egne og allierte = vennlig (blå ramme).
import ms from 'milsymbol';

const FN = { infantry: 'UCI---', motorized: 'UCIM--', armour: 'UCA---', mountain: 'UCIO--', light: 'UCIL--', security: 'UCI---',
  cavalry: 'UCRH--', artillery: 'UCF---', recon: 'UCR---', antitank: 'UCAA--', engineer: 'UCE---', signal: 'UUS---', hq: 'UH----' };
const ECH = { command: 'M', army_group: 'L', army: 'K', corps: 'J', division: 'I', brigade: 'H', regiment: 'G', battalion: 'F',
  company: 'E', platoon: 'D', squad: 'B' };
const FILL = { DE: null, RO: '#f3dd8a', HU: '#a8d8a8', IT: '#f0b8b0', SK: '#c8bde8' };
export const SIZE = { command: 26, army_group: 30, army: 28, corps: 25, division: 22, brigade: 20, regiment: 18, battalion: 17, company: 16, platoon: 15, squad: 14 };

export function sidc(u) {
  const fn = u.echelon === 'command' ? 'UH----' : (FN[u.type] || 'UCI---');
  const status = u.template ? 'A' : 'P';
  const hq = u.echelon === 'army_group' || u.echelon === 'command' ? 'A' : '-';
  return `SFG${status}${fn}${hq}${ECH[u.echelon] || '-'}---`;
}

const cache = new Map();
/** Returnerer {id, w, h, ax, ay}. Symbolet legges én gang i <defs> og gjenbrukes med <use>. */
export function symbolDef(defs, u, scale = 1) {
  const code = sidc(u), nation = u.nation || 'DE';
  const size = Math.round((SIZE[u.echelon] || 18) * scale);
  const key = `${code}-${nation}-${size}`;
  if (cache.has(key)) return cache.get(key);
  const opt = { size, frame: true, fill: true, strokeWidth: 4, outlineWidth: 0 };
  if (FILL[nation]) opt.fillColor = FILL[nation];
  const s = new ms.Symbol(code, opt);
  const svg = new DOMParser().parseFromString(s.asSVG(), 'image/svg+xml').documentElement;
  const id = 'sym-' + key.replace(/[^A-Za-z0-9-]/g, '');
  const sym = document.createElementNS('http://www.w3.org/2000/svg', 'symbol');
  sym.setAttribute('id', id);
  sym.setAttribute('viewBox', svg.getAttribute('viewBox') || `0 0 ${s.getSize().width} ${s.getSize().height}`);
  for (const ch of [...svg.childNodes]) sym.appendChild(document.importNode(ch, true));
  defs.appendChild(sym);
  const { width: w, height: h } = s.getSize();
  const a = s.getAnchor();
  const def = { id, w, h, ax: a.x, ay: a.y };
  cache.set(key, def);
  return def;
}

/** Lite, frittstående SVG-ikon (tre/panel). */
export function iconSVG(u, size = 16) {
  const opt = { size, frame: true, fill: true, strokeWidth: 4 };
  if (FILL[u.nation]) opt.fillColor = FILL[u.nation];
  return new ms.Symbol(sidc(u), opt).asSVG();
}
