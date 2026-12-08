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

// ---- kontrollerte områder: byer på kjente datoer (skjematisk, men siden må stemme)
import { readFileSync } from 'node:fs';
import { controlFor, axisHeld } from '../src/data/control.js';
{
  const seed = JSON.parse(readFileSync(new URL('../../data/seed/barbarossa_seed.json', import.meta.url)));
  const C = { Warsaw: [21.0, 52.23], Minsk: [27.56, 53.9], Riga: [24.1, 56.95], Tallinn: [24.75, 59.44], Helsinki: [24.94, 60.17],
    Stockholm: [18.07, 59.33], Istanbul: [28.98, 41.01], Bucharest: [26.1, 44.43], Chisinau: [28.86, 47.0], Lviv: [24.03, 49.84],
    Konigsberg: [20.5, 54.7], Vilnius: [25.28, 54.69], Leningrad: [30.3, 59.95], Kronstadt: [29.77, 60.0], Bern: [7.45, 46.95], Oslo: [10.75, 59.91],
    Copenhagen: [12.57, 55.68], London: [-0.1, 51.5], Madrid: [-3.7, 40.4], Ankara: [32.85, 39.93], Murmansk: [33.08, 68.97],
    Kirkenes: [30.05, 69.73], Tromso: [18.96, 69.65], Kuressaare: [22.48, 58.25], Simferopol: [34.1, 44.95], Odessa: [30.73, 46.48],
    Vyazma: [34.3, 55.2], Kiev: [30.52, 50.45], Sevastopol: [33.52, 44.6], Kerch: [36.47, 45.36], Moscow: [37.62, 55.75],
    Krasnodar: [38.98, 45.04], Stalingrad: [44.5, 48.7], Maikop: [40.1, 44.6], Taman: [36.72, 45.21], Budapest: [19.05, 47.5],
    Liepaja: [21.01, 56.51], Sofia: [23.32, 42.7], Belgrade: [20.46, 44.82], Berlin: [13.4, 52.52], Breslau: [17.03, 51.11],
    Poznan: [16.93, 52.41], Heiligenbeil: [20.1, 54.35], Danzig: [18.65, 54.35], Stettin: [14.55, 53.43], Vienna: [16.37, 48.21],
    Hel: [18.8, 54.6], Rostov: [39.7, 47.23] };
  const cases = {
    '1941-06-22': { y: ['Warsaw', 'Helsinki', 'Bucharest', 'Konigsberg', 'Oslo', 'Copenhagen', 'Kirkenes'],
                    n: ['Minsk', 'Riga', 'Tallinn', 'Stockholm', 'Istanbul', 'Chisinau', 'Lviv', 'Vilnius', 'Leningrad', 'Bern', 'London', 'Madrid', 'Ankara', 'Murmansk'] },
    '1941-07-20': { y: ['Riga', 'Minsk', 'Chisinau'], n: ['Tallinn', 'Kuressaare', 'Leningrad'] },
    '1941-10-12': { y: ['Kiev'], n: ['Simferopol', 'Odessa', 'Vyazma', 'Moscow'] },
    '1941-10-20': { y: ['Odessa'] },
    '1941-12-15': { y: ['Simferopol', 'Kerch', 'Kiev'], n: ['Sevastopol', 'Moscow', 'Leningrad', 'Kronstadt', 'Krasnodar'] },
    '1942-01-15': { n: ['Kerch', 'Sevastopol'] },
    '1942-06-01': { y: ['Kerch'], n: ['Sevastopol'] },
    '1942-07-10': { y: ['Sevastopol'] },
    '1942-12-15': { y: ['Stalingrad', 'Rostov', 'Krasnodar', 'Maikop'], n: ['Moscow'] },
    '1943-03-01': { y: ['Taman'], n: ['Krasnodar', 'Stalingrad'] },
    '1943-11-01': { y: ['Simferopol'], n: ['Taman', 'Kiev'] },
    '1944-02-01': { y: ['Simferopol', 'Odessa', 'Helsinki'], n: ['Kiev'] },
    '1944-04-20': { y: ['Sevastopol'], n: ['Simferopol'] },
    '1944-05-20': { n: ['Sevastopol'] },
    '1945-01-10': { y: ['Budapest', 'Liepaja', 'Berlin', 'Oslo', 'Tromso'], n: ['Helsinki', 'Riga', 'Bucharest', 'Sofia', 'Belgrade', 'Kirkenes'] },
    '1945-03-01': { y: ['Breslau', 'Konigsberg', 'Heiligenbeil', 'Danzig', 'Stettin', 'Vienna', 'Liepaja'], n: ['Poznan', 'Budapest'] },
    '1945-04-20': { y: ['Hel', 'Breslau', 'Berlin', 'Liepaja'], n: ['Danzig', 'Vienna', 'Konigsberg'] },
    '1945-05-08': { y: ['Liepaja', 'Hel', 'Oslo'], n: ['Berlin', 'Breslau', 'Riga'] },
  };
  const bad = [];
  for (const [day, c] of Object.entries(cases)) {
    const ctl = controlFor(morphFront(frontlinePair(day, seed.frontlines)), day);
    for (const n of c.y || []) if (!axisHeld(C[n], ctl)) bad.push(`${day} ${n} skulle vært holdt av aksen`);
    for (const n of c.n || []) if (axisHeld(C[n], ctl)) bad.push(`${day} ${n} skulle IKKE vært holdt av aksen`);
  }
  assert.deepEqual(bad, []);
}
console.log('control.js: alle tester OK');
