// Enkle tester av tidslogikken (samme tilfeller som api/tests/test_api.py)
import assert from 'node:assert/strict';
import { interpolate, frontlinePair, morphFront, derivePositions, addDays, diffDays } from '../src/data/temporal.js';
const P = (date, lon, lat, hold = null) => ({ date, lon, lat, status: 'attack', precision: 'schematic', hold_days: hold });
let r = interpolate('1941-06-24', P('1941-06-22', 20, 50), P('1941-06-26', 24, 54));
assert.equal(r.mode, 'interpolated'); assert.equal(r.lon, 22); assert.equal(r.lat, 52);
assert.equal(interpolate('1941-06-22', P('1941-06-22', 20, 50), null).mode, 'known');
assert.equal(interpolate('1941-06-23', P('1941-06-22', 20, 50, 2), null).mode, 'held');
assert.equal(interpolate('1941-06-30', P('1941-06-22', 20, 50, 2), null), null);
assert.equal(interpolate('1941-06-20', null, P('1941-06-22', 20, 50)), null);
const lines = [{ date: '1941-06-22', segments: [[[0, 0], [0, 10]], [[1, 0], [1, 10]]] }, { date: '1941-07-02', segments: [[[0, 0], [0, 10]], [[3, 0], [3, 10]]] }];
const pr = frontlinePair('1941-06-27', lines); assert.equal(pr.t, 0.5);
const m = morphFront(pr); assert.ok(Math.abs(m.segments[1][0][0] - 2) < 1e-9);
assert.equal(addDays('1941-06-22', 10), '1941-07-02'); assert.equal(diffDays('1945-05-08', '1941-06-22'), 1416);
const units = [{ id: 'a', echelon: 'army', parent: null, pos: { lon: 30, lat: 50, status: 'attack', mode: 'known' } },
  { id: 'k', echelon: 'corps', parent: 'a', pos: null }, { id: 'd', echelon: 'division', parent: 'k', pos: null }];
derivePositions(units);
assert.equal(units[1].p.mode, 'derived'); assert.equal(units[2].p.mode, 'derived');
// materiell: summering uten dobbelttelling av panserbiler
const { aggregate } = await import('../src/data/equipment.js');
const kids = new Map([['k', [{ id: 'd1', echelon: 'division' }, { id: 'd2', echelon: 'division' }, { id: 'd3', echelon: 'division' }]]]);
const eq = { d1: { actual: { items: { pz4: 20, panzerspaeh: 50 } }, authorized: { basis: 'authorized', items: { lefh18: 24, sdkfz263: 12 } } },
  d2: { authorized: { basis: 'typical', items: { lefh18: 36 } } } };
const sum = aggregate('k', kids, eq);
assert.equal(sum.best.lefh18, 60); assert.equal(sum.best.sdkfz263, undefined); assert.equal(sum.actual.pz4, 20);
assert.equal(sum.divisions, 3); assert.equal(sum.without, 1); assert.equal(sum.typical, 1);
console.log('temporal.js og equipment.js: alle tester OK');

// ---- statistikk: interpolasjon og perioder
import { valueAt, periodAt, perDay, buildSeries } from '../src/data/series.js';
{
  const pts = [{ date: '1941-06-22', value: 100 }, { date: '1941-07-02', value: 200 }, { date: '1941-08-01', value: 50 }];
  assert.equal(valueAt(pts, '1941-06-21'), null);
  assert.deepEqual([valueAt(pts, '1941-06-22').value, valueAt(pts, '1941-06-22').mode], [100, 'reported']);
  assert.equal(valueAt(pts, '1941-06-27').value, 150);
  assert.equal(valueAt(pts, '1941-06-27').mode, 'interpolated');
  assert.equal(valueAt(pts, '1941-07-02').value, 200);
  assert.equal(valueAt(pts, '1941-08-01').mode, 'reported');
  assert.equal(valueAt(pts, '1941-08-02'), null);
  const q = [{ from: '1941-06-22', to: '1941-09-30', value: 101 }, { from: '1941-10-01', to: '1941-12-31', value: 92 }];
  assert.equal(periodAt(q, '1941-10-01').value, 92);
  assert.equal(perDay(q[0]), 1);
  const s = buildSeries({ front_strength: [{ date: '1942-01-01', side: 'su', category: 'tanks', value: 2 }, { date: '1941-07-01', side: 'su', category: 'tanks', value: 1 }],
    front_losses: [{ side: 'de', kind: 'dead', from: '1942-01-01', to: '1942-12-31', value: 3 }] });
  assert.equal(s.strength.tanks.su[0].value, 1);
  assert.equal(s.losses['de:dead'].length, 1);
}
console.log('series.js: alle tester OK');
