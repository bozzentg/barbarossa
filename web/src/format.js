import { getLang, locale } from './i18n.js';

// Datoformat per språk (en-GB: «22 June 1941», nb-NO: «22. juni 1941»)
const F = {};
const fm = () => {
  const l = getLang();
  if (!F[l]) {
    const loc = locale();
    F[l] = {
      long: new Intl.DateTimeFormat(loc, { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' }),
      short: new Intl.DateTimeFormat(loc, { day: '2-digit', month: '2-digit', year: 'numeric', timeZone: 'UTC' }),
      wd: new Intl.DateTimeFormat(loc, { weekday: 'long', timeZone: 'UTC' }),
      num: new Intl.NumberFormat(loc),
      compact: new Intl.NumberFormat(loc, { notation: 'compact', maximumFractionDigits: 2 }),
      month: new Intl.DateTimeFormat(loc, { month: 'short', year: 'numeric', timeZone: 'UTC' }),
      med: new Intl.DateTimeFormat(loc, { day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' }),
    };
  }
  return F[l];
};
const D = (s) => new Date(s + 'T00:00:00Z');
export const longDate = (s) => (s ? fm().long.format(D(s)) : '');
export const shortDate = (s) => (s ? fm().short.format(D(s)) : '');
export const weekday = (s) => { const w = fm().wd.format(D(s)); return w.charAt(0).toUpperCase() + w.slice(1); };
export const fmtN = (n) => fm().num.format(Number(n));
export const fmtC = (n) => fm().compact.format(Number(n));
export const monthYear = (s) => (s ? fm().month.format(D(s)) : '');
export const medDate = (s) => (s ? fm().med.format(D(s)) : '');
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
