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
console.log('temporal.js: alle tester OK');
