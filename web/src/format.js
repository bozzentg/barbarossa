const fmtLong = new Intl.DateTimeFormat('nb-NO', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
const fmtShort = new Intl.DateTimeFormat('nb-NO', { day: '2-digit', month: '2-digit', year: 'numeric', timeZone: 'UTC' });
const fmtWd = new Intl.DateTimeFormat('nb-NO', { weekday: 'long', timeZone: 'UTC' });
const D = (s) => new Date(s + 'T00:00:00Z');
export const longDate = (s) => (s ? fmtLong.format(D(s)) : '');
export const shortDate = (s) => (s ? fmtShort.format(D(s)) : '');
export const weekday = (s) => fmtWd.format(D(s));
export const period = (a, b) => {
  if (!a) return '';
  if (!b || b >= '1945-05-09') return `${shortDate(a)} –`;
  return a === b ? shortDate(a) : `${shortDate(a)} – ${shortDate(b)}`;
};
// Periode der til-dato er eksklusiv (gyldighetsintervall [fra, til))
export const validPeriod = (a, b) => {
  if (!b || b >= '1945-05-09') return `${shortDate(a)} –`;
  const end = new Date(D(b).getTime() - 86400000).toISOString().slice(0, 10);
  return `${shortDate(a)} – ${shortDate(end)}`;
};

const esc = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' };
export const h = (v) => (v == null ? '' : String(v).replace(/[&<>"']/g, (c) => esc[c]));

export const ECH_NO = { command: 'Overkommando', army_group: 'Armégruppe', army: 'Armé', corps: 'Korps', division: 'Divisjon', brigade: 'Brigade',
  regiment: 'Regiment', battalion: 'Bataljon / avdeling', company: 'Kompani / batteri', platoon: 'Tropp (Zug)', squad: 'Lag (Gruppe)', equipment: 'Våpen og materiell' };
export const TYPE_NO = { infantry: 'Infanteri', motorized: 'Motorisert', armour: 'Panser', mountain: 'Bergjegere', light: 'Lett infanteri',
  security: 'Sikring', cavalry: 'Kavaleri', artillery: 'Artilleri', recon: 'Oppklaring', antitank: 'Panservern', engineer: 'Ingeniør',
  signal: 'Samband', hq: 'Stab' };
export const STATUS_NO = { attack: 'Angrep', defend: 'Forsvar', retreat: 'Tilbaketrekning', encircled: 'Omringet', destroyed: 'Ødelagt', reserve: 'Reserve' };
export const MODE_NO = { known: 'Kjent posisjon', interpolated: 'Interpolert', held: 'Siste kjente', centroid: 'Avledet (tyngdepunkt)', derived: 'Avledet (overordnet)' };
export const CONF_NO = { high: 'Høy sikkerhet', medium: 'Middels sikkerhet', low: 'Lav sikkerhet', template: 'Mal (typisk struktur)' };
export const NATION_NO = { DE: 'Tyskland', RO: 'Romania', HU: 'Ungarn', IT: 'Italia', SK: 'Slovakia' };
export const KIND_NO = { operation: 'Operasjon', battle: 'Slag', encirclement: 'Omringning', siege: 'Beleiring', offensive: 'Offensiv',
  uprising: 'Oppstand', surrender: 'Kapitulasjon' };
export const ROLE_NO = { used: 'brukt', pointer: 'primærkilde – til verifisering', reference: 'litteratur' };
