// Våpen og materiell – felles logikk for API- og statisk modus.
import { diffDays } from './temporal.js';

export const ACTUAL_VALID_DAYS = 30; // samme som api/app/main.py

/** Statisk modus: gjeldende materiell per avdeling på dagen (samme form som GET /api/equipment). */
export function equipmentAt(data, day) {
  const out = {};
  const estBy = new Map(data.establishments.map((e) => [e.id, e]));
  const last = new Map();
  for (const r of data.strength_reports) {
    if (r.date > day || diffDays(day, r.date) > ACTUAL_VALID_DAYS) continue;
    const prev = last.get(r.unit);
    if (!prev || r.date > prev.date) last.set(r.unit, r);
  }
  for (const [uid, r] of last) {
    (out[uid] ||= {}).actual = { date: r.date, source: r.source, confidence: r.confidence,
      items: Object.fromEntries(r.items.map((i) => [i.equipment, i.quantity])) };
  }
  for (const ue of data.unit_establishments) {
    if (!(ue.valid_from <= day && (!ue.valid_to || day < ue.valid_to))) continue;
    const e = estBy.get(ue.establishment);
    const items = Object.fromEntries(e.items.map((i) => [i.equipment, i.quantity]));
    Object.assign(items, ue.overrides || {});
    (out[ue.unit] ||= {}).authorized = { establishment: e.id, name: e.name, name_en: e.name_en, basis: e.basis, source: e.source, confidence: ue.confidence, items };
  }
  return out;
}

/** Statisk modus: materielldetaljer for én avdeling (samme form som equipment i GET /api/units/{id}). */
export function unitEquipment(data, uid) {
  const estBy = new Map(data.establishments.map((e) => [e.id, e]));
  return {
    reports: data.strength_reports.filter((r) => r.unit === uid).map((r) => ({ date: r.date, source: r.source, confidence: r.confidence,
      note: r.note, note_en: r.note_en, items: r.items })),
    establishments: data.unit_establishments.filter((u) => u.unit === uid).map((ue) => {
      const e = estBy.get(ue.establishment);
      const ov = ue.overrides || {};
      return { from_: ue.valid_from, to: ue.valid_to, establishment: e.id, name: e.name, name_en: e.name_en, basis: e.basis, source: e.source,
        confidence: ue.confidence, note: e.note, note_en: e.note_en, unit_note: ue.note, unit_note_en: ue.note_en,
        items: e.items.map((i) => ({ equipment: i.equipment, quantity: ov[i.equipment] ?? i.quantity, base_quantity: i.quantity, note: i.note,
          note_en: i.note_en })) };
    }),
  };
}

/**
 * Summerer materiell for alle underavdelinger (på dagen) under rootId.
 * «Beste anslag» per avdeling: faktiske tall der de finnes (typisk stridsvogner), ellers autorisert oppsett.
 */
export function aggregate(rootId, kids, equip) {
  const sum = { actual: {}, authorized: {}, best: {}, withActual: 0, withAuthorized: 0, typical: 0, divisions: 0, without: 0 };
  const add = (t, items) => { for (const [k, v] of Object.entries(items)) t[k] = (t[k] || 0) + v; };
  const walk = (id) => {
    for (const c of kids.get(id) || []) {
      const e = equip[c.id];
      if (c.echelon === 'division') { sum.divisions++; if (!e) sum.without++; }
      if (e) {
        if (e.actual) { sum.withActual++; add(sum.actual, e.actual.items); }
        if (e.authorized) { sum.withAuthorized++; if (e.authorized.basis === 'typical') sum.typical++; add(sum.authorized, e.authorized.items); }
        const best = { ...(e.authorized?.items || {}), ...(e.actual?.items || {}) };
        // faktisk totaltall for panserbiler erstatter den autoriserte typefordelingen (unngå dobbelttelling)
        if (e.actual?.items?.panzerspaeh != null) for (const k of AC_DETAIL) delete best[k];
        add(sum.best, best);
      } else walk(c.id);
    }
  };
  walk(rootId);
  return sum;
}

const AC_DETAIL = ['sdkfz221_223', 'sdkfz231_232', 'sdkfz247', 'sdkfz260_261', 'sdkfz263'];
export const TANK_IDS = ['pz1', 'pz2', 'pz3_37', 'pz3_50', 'pz4', 'pz35t', 'pz38t', 'pzbef'];
export const tankTotal = (items) => TANK_IDS.reduce((s, k) => s + (items?.[k] || 0), 0);
