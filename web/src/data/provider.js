// Datakilde: API (Docker-oppsettet) eller statisk øyeblikksbilde (data/snapshot.json) med samme grensesnitt.
import { interpolate, frontlinePair, START, END } from './temporal.js';
import { equipmentAt, unitEquipment } from './equipment.js';

const inRange = (day, from, to) => from <= day && (to == null || day < to);
const norm = (s) => (s ?? '').toString();

export async function createProvider() {
  const want = document.querySelector('meta[name="barbarossa-mode"]')?.content || 'auto';
  if (want !== 'static') {
    try {
      const r = await fetch('api/meta', { headers: { Accept: 'application/json' } });
      if (r.ok && (r.headers.get('content-type') || '').includes('json')) return apiProvider(await r.json());
    } catch { /* faller tilbake til statisk */ }
  }
  return staticProvider();
}

// ------------------------------------------------------------------ API
function apiProvider(meta) {
  const get = async (p) => { const r = await fetch('api/' + p); if (!r.ok) throw new Error(r.status + ' ' + p); return r.json(); };
  const stateCache = new Map(), frontCache = new Map();
  return {
    mode: 'api',
    async init() {
      const [events, sources, cities, templates, eqTypes] = await Promise.all([get('events'), get('sources'), get('cities'), get('templates'),
        get('equipment/types')]);
      return { meta: meta.meta, counts: meta.counts, postgis: meta.postgis, sources, cities, templates, eqTypes,
        events: events.map((e) => ({ ...e, start: e.start_day, end: e.end_day, parent: e.parent_id })) };
    },
    async state(day) {
      if (!stateCache.has(day)) {
        stateCache.set(day, get('state?date=' + day).then((s) => ({ ...s, events: s.events.map((e) => ({ ...e, start: e.start_day, end: e.end_day, parent: e.parent_id })) })));
        if (stateCache.size > 400) stateCache.delete(stateCache.keys().next().value);
      }
      return stateCache.get(day);
    },
    async frontline(day) {
      if (!frontCache.has(day)) frontCache.set(day, get('frontline?date=' + day));
      return frontCache.get(day);
    },
    async equipment(day) { return (await get('equipment?date=' + day)).units; },
    async unit(id) {
      const d = await get('units/' + encodeURIComponent(id));
      return {
        unit: { ...d.unit, type: d.unit.unit_type, template: d.unit.is_template },
        names: d.names.map((n) => ({ from: n.f, to: n.t, name: n.name, short: n.short_name, name_en: n.name_en, short_en: n.short_en })),
        commanders: d.commanders.map((c) => ({ from: c.f, to: c.t, name: c.name })),
        superiors: d.superiors.map((s) => ({ from: s.f, to: s.t, parent: s.parent_id, parentName: s.parent_name, parentName_en: s.parent_name_en, confidence: s.confidence, source: s.source_id })),
        subordinates: d.subordinates.map((s) => ({ from: s.f, to: s.t, unit: s.unit_id, unitName: s.unit_name, unitName_en: s.unit_name_en })),
        supports: (d.supports || []).map((s) => ({ from: s.f, to: s.t, unit: s.supported_id, unitName: s.unit_name, unitName_en: s.unit_name_en })),
        positions: d.positions.map((p) => ({ date: p.day, lon: p.lon, lat: p.lat, status: p.status, precision: p.precision })),
        events: d.events.map((e) => ({ id: e.id, name: e.name_no, name_en: e.name_en, start: e.start_day, end: e.end_day })),
        sources: d.sources,
        equipment: d.equipment,
      };
    },
    async event(id) {
      const e = await get('events/' + encodeURIComponent(id));
      return { ...e, start: e.start_day, end: e.end_day, parent: e.parent_id,
        ancestors: e.ancestors || [],
        children: (e.children || []).map((c) => ({ ...c, start: c.start_day, end: c.end_day })),
        commanders: e.commanders || [],
        figures: (e.figures || []).map((f) => ({ side: f.side, kind: f.kind, text: f.body, text_en: f.body_en, source: f.source_id })),
        chronology: (e.chronology || []).map((k) => ({ date: k.day, text: k.body, text_en: k.body_en, lon: k.lon, lat: k.lat })),
        phases: e.phases.map((p) => ({ date: p.day, title: p.title, text: p.body, title_en: p.title_en, text_en: p.body_en, arrows: p.arrows, areas: p.areas })),
        participants: e.participants.map((p) => ({ unit: p.unit_id, side: p.side, name: p.name, name_en: p.name_en, echelon: p.echelon, type: p.unit_type, nation: p.nation })) };
    },
    async stats() { return get('stats'); },
  };
}

// ------------------------------------------------------------------ statisk
async function staticProvider() {
  const res = await fetch('data/snapshot.json');
  if (!res.ok) throw new Error('data/snapshot.json not found');
  const data = await res.json();
  const units = new Map(data.units.map((u) => [u.id, u]));
  const group = (arr, key) => { const m = new Map(); for (const x of arr) { const k = x[key]; if (!m.has(k)) m.set(k, []); m.get(k).push(x); } return m; };
  const subsBy = group(data.subordinations, 'unit');
  const subsByParent = group(data.subordinations, 'parent');
  const supBy = group(data.air_support || [], 'unit');
  const posBy = group([...data.positions].sort((a, b) => (a.date < b.date ? -1 : 1)), 'unit');
  const srcBy = new Map(data.sources.map((s) => [s.id, s]));
  const evBy = new Map(data.events.map((e) => [e.id, e]));
  const evKids = group([...data.events].filter((e) => e.parent).sort((a, b) => (a.start < b.start ? -1 : a.start > b.start ? 1 : 0)), 'parent');
  const evByUnit = new Map();
  for (const e of data.events) for (const p of e.participants) { if (!evByUnit.has(p.unit)) evByUnit.set(p.unit, []); evByUnit.get(p.unit).push(e); }
  const nameAt = (u, day) => u.names.find((n) => inRange(day, n.valid_from, n.valid_to));
  const firstName = (u) => u.names[0];
  const frontlines = data.frontlines;

  return {
    mode: 'static',
    async init() {
      return { meta: data.meta, counts: { units: data.units.length, events: data.events.length, positions: data.positions.length,
          subordinations: data.subordinations.length, frontlines: frontlines.length, sources: data.sources.length },
        postgis: false, sources: data.sources, cities: data.cities, templates: STATIC_TEMPLATES, eqTypes: data.equipment_types || [],
        events: data.events.map(({ id, kind, importance, theatre, theatre_en, name_no, name_en, name_de, start, end, lon, lat, summary, summary_en, parent }) =>
          ({ id, kind, importance, theatre, theatre_en, name_no, name_en, name_de, start, end, lon, lat, summary, summary_en, parent: parent || null })) };
    },
    async state(day) {
      const out = [];
      for (const u of data.units) {
        const n = nameAt(u, day);
        if (!n) continue;
        const sub = (subsBy.get(u.id) || []).find((s) => inRange(day, s.valid_from, s.valid_to));
        const ps = posBy.get(u.id) || [];
        let prev = null, next = null;
        for (const p of ps) { if (p.date <= day) prev = p; else { next = p; break; } }
        const cmd = u.commanders.filter((c) => inRange(day, c.valid_from, c.valid_to)).pop();
        out.push({ id: u.id, name: n.name, short: n.short, name_en: n.name_en || null, short_en: n.short_en || null, echelon: u.echelon, type: u.type, nation: u.nation, branch: u.branch,
          confidence: u.confidence, template: u.template, parent: sub ? sub.parent : null, commander: cmd ? cmd.name : null,
          pos: interpolate(day, prev, next), support: (supBy.get(u.id) || []).find((s) => inRange(day, s.valid_from, s.valid_to))?.supported || null });
      }
      const active = new Set(out.map((u) => u.id));
      for (const u of out) { if (u.parent && !active.has(u.parent)) u.parent = null; if (u.support && !active.has(u.support)) u.support = null; }
      const events = data.events.filter((e) => e.start <= day && e.end >= day)
        .map(({ id, name_no, name_en, kind, importance, start, end, lon, lat, parent }) => ({ id, name_no, name_en, kind, importance, start, end, lon, lat, parent: parent || null }))
        .sort((a, b) => a.importance - b.importance);
      return { date: day, units: out, events };
    },
    async frontline(day) { return frontlinePair(day, frontlines); },
    async equipment(day) { return data.equipment_types ? equipmentAt(data, day) : {}; },
    async unit(id) {
      const u = units.get(id);
      if (!u) throw new Error('Unknown unit');
      const nmo = (uid, day) => { const x = units.get(uid); return x ? (nameAt(x, day) || firstName(x)) : null; };
      const nm = (uid, day) => nmo(uid, day)?.name || uid;
      const nmEn = (uid, day) => nmo(uid, day)?.name_en || null;
      return {
        unit: u,
        names: u.names.map((n) => ({ from: n.valid_from, to: n.valid_to, name: n.name, short: n.short, name_en: n.name_en, short_en: n.short_en })),
        commanders: u.commanders.map((c) => ({ from: c.valid_from, to: c.valid_to, name: c.name })),
        superiors: (subsBy.get(id) || []).map((s) => ({ from: s.valid_from, to: s.valid_to, parent: s.parent, parentName: nm(s.parent, s.valid_from), parentName_en: nmEn(s.parent, s.valid_from), confidence: s.confidence, source: s.source })),
        subordinates: (subsByParent.get(id) || []).map((s) => ({ from: s.valid_from, to: s.valid_to, unit: s.unit, unitName: nm(s.unit, s.valid_from), unitName_en: nmEn(s.unit, s.valid_from) })),
        supports: (supBy.get(id) || []).map((s) => ({ from: s.valid_from, to: s.valid_to, unit: s.supported, unitName: nm(s.supported, s.valid_from), unitName_en: nmEn(s.supported, s.valid_from) })),
        positions: posBy.get(id) || [],
        events: (evByUnit.get(id) || []).map((e) => ({ id: e.id, name: e.name_no, name_en: e.name_en, start: e.start, end: e.end })),
        sources: [...new Set([...u.sources, ...(data.strength_reports || []).filter((r) => r.unit === id).map((r) => r.source),
          ...(data.unit_establishments || []).filter((x) => x.unit === id).map((x) => data.establishments.find((e) => e.id === x.establishment)?.source)])]
          .map((s) => srcBy.get(s)).filter(Boolean),
        equipment: data.equipment_types ? unitEquipment(data, id) : { reports: [], establishments: [] },
      };
    },
    async event(id) {
      const e = evBy.get(id);
      if (!e) throw new Error('Unknown event');
      const ancestors = [];
      for (let p = evBy.get(e.parent), n = 0; p && n < 10; p = evBy.get(p.parent), n++) ancestors.unshift({ id: p.id, name_no: p.name_no, name_en: p.name_en, kind: p.kind });
      const children = (evKids.get(id) || []).map((c) => ({ id: c.id, name_no: c.name_no, name_en: c.name_en, kind: c.kind, importance: c.importance,
        start: c.start, end: c.end, lon: c.lon, lat: c.lat, n_children: (evKids.get(c.id) || []).length }));
      const sideOrder = (x) => (x.side === 'axis' ? 0 : 1);
      return { ...e, ancestors, children, parent: e.parent || null,
        commanders: [...(e.commanders || [])].sort((a, b) => sideOrder(a) - sideOrder(b)),
        figures: [...(e.figures || [])].sort((a, b) => (a.kind === b.kind ? sideOrder(a) - sideOrder(b) : a.kind === 'strength' ? -1 : 1)),
        chronology: e.chronology || [],
        sources: e.sources.map((s) => srcBy.get(s)).filter(Boolean),
        participants: e.participants.map((p) => { const u = units.get(p.unit); const n = u && (nameAt(u, e.start) || firstName(u));
          return { unit: p.unit, side: p.side, name: n ? n.name : p.unit, name_en: n?.name_en || null, echelon: u?.echelon, type: u?.type, nation: u?.nation }; }) };
    },
    async stats() {
      const used = new Set([...(data.front_strength || []), ...(data.front_losses || [])].map((r) => r.source));
      return { front_strength: data.front_strength || [], front_losses: data.front_losses || [], sources: [...used].map((id) => srcBy.get(id)).filter(Boolean) };
    },
    period: { start: START, end: END },
    _norm: norm,
  };
}

// Samme innhold som API-ets /api/templates
const STATIC_TEMPLATES = {
  infantry_regiment_1941: { note: 'Typisk infanteriregiment 1941 (KStN). Ikke verifisert for den enkelte avdeling.',
    note_en: 'Typical infantry regiment 1941 (KStN). Not verified for the individual unit.',
    children: [
      { suffix: 'I. Bataillon', echelon: 'battalion', children: [1, 2, 3, 4].map((k) => ({ suffix: `${k}. Kompanie`, echelon: 'company' })) },
      { suffix: 'II. Bataillon', echelon: 'battalion', children: [5, 6, 7, 8].map((k) => ({ suffix: `${k}. Kompanie`, echelon: 'company' })) },
      { suffix: 'III. Bataillon', echelon: 'battalion', children: [9, 10, 11, 12].map((k) => ({ suffix: `${k}. Kompanie`, echelon: 'company' })) },
      { suffix: '13. (IG) Kompanie', echelon: 'company' }, { suffix: '14. (PzJg) Kompanie', echelon: 'company' }] },
  artillery_regiment_1941: { note: 'Typisk artilleriregiment 1941 (3 lette + 1 tung avdeling). Ikke verifisert for den enkelte avdeling.',
    note_en: 'Typical artillery regiment 1941 (3 light + 1 heavy battalion). Not verified for the individual unit.',
    children: ['I', 'II', 'III', 'IV'].map((r, i) => ({ suffix: `${r}. Abteilung`, echelon: 'battalion',
      children: [1, 2, 3].map((b) => ({ suffix: `${i * 3 + b}. Batterie`, echelon: 'company' })) })) },
};
