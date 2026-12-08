// Detaljpanel (enhet/hendelse/intro), «Om dataene» og tegnforklaring.
import { iconSVG } from './symbols.js';
import { h, longDate, period, validPeriod, ECH_NO, TYPE_NO, STATUS_NO, MODE_NO, CONF_NO, NATION_NO, KIND_NO, ROLE_NO } from './format.js';

const srcHTML = (s) => `<p class="src"><span class="role">${h(ROLE_NO[s.role] || s.role)}</span>${s.url ? `<a href="${h(s.url)}" target="_blank" rel="noopener">${h(s.title)}</a>` : h(s.title)}` +
  `${s.signature ? ` · <b>${h(s.signature)}</b>` : ''}${s.archive ? ` · ${h(s.archive)}` : ''}${s.note ? `<br><span style="color:var(--muted)">${h(s.note)}</span>` : ''}</p>`;
const lnkUnit = (id, txt) => `<button class="lnk" data-unit="${h(id)}">${h(txt || id)}</button>`;
const lnkEvent = (id, txt) => `<button class="lnk" data-event="${h(id)}">${h(txt)}</button>`;

export function introHTML(day, events, coverage) {
  return `<div class="intro"><h2>${h(longDate(day))}</h2>
  <p>Kartet viser østfronten sett fra tysk side. Spill av tidslinjen eller dra i den for å se fronten og armeene flytte seg dag for dag. Klikk på et symbol eller i slagordenen for detaljer, og på et rødt slagmerke for å se forløp og faseskisser.</p>
  <h3>Pågående slag og operasjoner</h3>
  ${events.length ? `<ul class="evlist">${events.map((e) => `<li>${lnkEvent(e.id, e.name_no)} <span style="color:var(--muted)">${h(period(e.start, e.end))}</span></li>`).join('')}</ul>` : '<p class="empty">Ingen registrerte storslag denne dagen.</p>'}
  <h3>Datadekning denne dagen</h3>
  <ul>${coverage.map((c) => `<li>${h(c)}</li>`).join('')}</ul>
  <p class="note">Posisjoner og frontlinjer er skjematiske og interpolert mellom kjente datoer. Hvert objekt er merket med sikkerhet og kilde. Se «Om dataene».</p></div>`;
}

export function unitHTML(d, cur, day) {
  const u = d.unit;
  const nm = cur ? cur.name : (d.names[0]?.name || u.id);
  const pos = cur?.p;
  const parentName = cur?.parentName;
  const kidsNow = d.subordinates.filter((s) => s.from <= day && (!s.to || day < s.to));
  return `<div class="hd">${iconSVG({ ...u, type: u.type || u.unit_type }, 30)}<div><h2>${h(nm)}</h2>
    <p class="alt">${h(ECH_NO[u.echelon] || u.echelon)} · ${h(TYPE_NO[u.type || u.unit_type] || '')} · ${h(NATION_NO[u.nation] || u.nation)}${u.branch ? ' · ' + h(u.branch) : ''}</p></div></div>
  <div class="badges"><span class="badge ${u.confidence === 'high' ? 'ok' : 'warn'}">${h(CONF_NO[u.confidence] || u.confidence)}</span>
    ${pos ? `<span class="badge">${h(MODE_NO[pos.mode])}</span><span class="badge">${h(STATUS_NO[pos.status] || '')}</span>` : ''}
    ${pos && pos.precision === 'schematic' || pos?.mode === 'derived' || pos?.mode === 'centroid' ? '<span class="badge warn">Skjematisk plassering</span>' : ''}</div>
  ${cur ? `<dl class="kv"><dt>Dato</dt><dd>${h(longDate(day))}</dd>
    <dt>Underlagt</dt><dd>${cur.parent ? lnkUnit(cur.parent, parentName) : '–'}</dd>
    <dt>Sjef</dt><dd>${h(cur.commander || '–')}</dd>
    ${pos ? `<dt>Posisjon</dt><dd>${pos.lat.toFixed(2)}° N, ${pos.lon.toFixed(2)}° Ø</dd>` : ''}</dl>` : `<p class="note">Enheten er ikke registrert som aktiv ${h(longDate(day))}.</p>`}
  ${u.fate ? `<h3>Skjebne</h3><p>${h(u.fate)}</p>` : ''}
  ${u.description ? `<p>${h(u.description)}</p>` : ''}
  ${kidsNow.length ? `<h3>Underavdelinger nå (${kidsNow.length})</h3><p>${kidsNow.map((s) => lnkUnit(s.unit, s.unitName)).join(', ')}</p>` : ''}
  ${d.names.length > 1 ? `<h3>Navnehistorikk</h3><table class="hist">${d.names.map((n) => `<tr><td>${h(validPeriod(n.from, n.to))}</td><td>${h(n.name)}</td></tr>`).join('')}</table>` : ''}
  ${d.commanders.length ? `<h3>Sjefer</h3><table class="hist">${d.commanders.map((c) => `<tr><td>${h(validPeriod(c.from, c.to))}</td><td>${h(c.name)}</td></tr>`).join('')}</table>` : ''}
  ${d.superiors.length ? `<h3>Underlagt (historikk)</h3><table class="hist">${d.superiors.map((s) => `<tr><td>${h(validPeriod(s.from, s.to))}</td><td>${lnkUnit(s.parent, s.parentName)}${s.confidence !== 'high' ? ` <span class="badge warn">${h(CONF_NO[s.confidence] || s.confidence)}</span>` : ''}</td></tr>`).join('')}</table>` : ''}
  ${d.events.length ? `<h3>Hendelser</h3><ul class="evlist">${d.events.map((e) => `<li>${lnkEvent(e.id, e.name)} <span style="color:var(--muted)">${h(period(e.start, e.end))}</span></li>`).join('')}</ul>` : ''}
  <h3>Kjente posisjoner</h3><p>${d.positions.length ? `${d.positions.length} registrerte punkter (${h(period(d.positions[0].date, d.positions[d.positions.length - 1].date))}). Mellom punktene interpoleres posisjonen dag for dag.` : 'Ingen egne posisjoner. Plasseringen avledes fra over- eller underordnede avdelinger.'}</p>
  <h3>Arkiv og kilder</h3>${u.archive_ref ? `<p>Arkivbestand: <b>${h(u.archive_ref)}</b></p>` : ''}${d.sources.map(srcHTML).join('') || '<p class="empty">Ingen kilder registrert.</p>'}`;
}

export function eventHTML(e, activePhase) {
  return `<h2>${h(e.name_no)}</h2><p class="alt">${h([e.name_de, e.name_ru].filter(Boolean).join(' · '))}</p>
  <div class="badges"><span class="badge">${h(KIND_NO[e.kind] || e.kind)}</span><span class="badge">${h(period(e.start, e.end))}</span>${e.theatre ? `<span class="badge">${h(e.theatre)}</span>` : ''}</div>
  <p><b>${h(e.summary)}</b></p><p>${h(e.description)}</p>
  <dl class="kv">${e.outcome ? `<dt>Utfall</dt><dd>${h(e.outcome)}</dd>` : ''}${e.losses ? `<dt>Tap</dt><dd>${h(e.losses)}</dd>` : ''}${e.opponent ? `<dt>Motstander</dt><dd>${h(e.opponent)}</dd>` : ''}</dl>
  ${e.phases?.length ? `<h3>Faser og skisser</h3><ol class="phases">${e.phases.map((p, i) => `<li data-phase="${i}" class="${i === activePhase ? 'on' : ''}"><b>${h(longDate(p.date))}: ${h(p.title)}</b><br>${h(p.text || '')}</li>`).join('')}</ol><p class="note">Pilene og lommene er skjematiske illustrasjoner av hovedtrekkene, ikke kartgjengivelser. Klikk på en fase for å gå til datoen.</p>` : ''}
  ${e.participants?.length ? `<h3>Tyske og allierte avdelinger</h3><p>${e.participants.map((p) => lnkUnit(p.unit, p.name)).join(', ')}</p>` : ''}
  <h3>Kilder</h3>${(e.sources || []).map(srcHTML).join('')}`;
}

export function legendHTML() {
  const ex = [['Armé', { echelon: 'army', type: 'infantry', nation: 'DE' }], ['Panserkorps', { echelon: 'corps', type: 'armour', nation: 'DE' }],
    ['Inf.-divisjon', { echelon: 'division', type: 'infantry', nation: 'DE' }], ['Rumensk divisjon', { echelon: 'division', type: 'infantry', nation: 'RO' }]];
  return ex.map(([t, u]) => `<div class="row">${iconSVG(u, 15)}<span>${h(t)}</span></div>`).join('') +
    `<div class="row"><svg width="26" height="10"><path d="M1 5H25" stroke="var(--su)" stroke-width="3"/></svg><span>Frontlinje (skjematisk)</span></div>
     <div class="row"><svg width="26" height="12"><path d="M2 6H18" stroke="var(--su)" stroke-width="3"/><path d="M17 1L25 6L17 11z" fill="var(--su)"/></svg><span>Sovjetisk angrep · <span style="color:var(--de)">blå = tysk</span></span></div>
     <div class="row"><svg width="26" height="14"><rect x="1" y="1" width="24" height="12" fill="url(#hatch-su)" stroke="var(--su)" stroke-dasharray="3 2"/></svg><span>Lomme / beleiring</span></div>
     <div class="row"><span style="opacity:.75;font-style:italic">Kursiv/blek</span><span>= avledet plassering</span></div>`;
}

export function aboutHTML(init) {
  const cov = init.meta?.coverage || [];
  const groups = { used: 'Brukt direkte i denne versjonen', reference: 'Standardlitteratur (hendelser)', pointer: 'Arkivbestander og primærkilder – grunnlag for videre verifisering' };
  return `<div class="inner"><button class="btn close" id="aboutClose">Lukk</button>
  <h2>Om dataene</h2>
  <p>Kartet er en tidsavhengig database over østfronten 22.06.1941–08.05.1945, sett fra tysk side. Alt er lagret med gyldighetsperioder: navn, sjefer, hvem en avdeling var underlagt, og posisjoner. Appen beregner tilstanden for hver dag. Mellom kjente punkter interpoleres posisjoner og frontlinjer lineært.</p>
  <h3>Dekning i versjon ${h(init.meta?.version || '')}</h3>
  <table><tr><th>Nivå</th><th>Periode</th><th>Innhold</th></tr>${cov.map((c) => `<tr><td>${h(ECH_NO[c.level] || c.level)}</td><td>${h(period(c.from_, c.to))}</td><td>${h(c.note)}</td></tr>`).join('')}</table>
  <p>Datasettet: ${init.counts.units} enheter, ${init.counts.subordinations} tilknytninger, ${init.counts.positions} posisjoner, ${init.counts.events} hendelser og ${init.counts.frontlines} frontlinjer. Datakilde: ${init.mode === 'api' ? `live database via API (PostgreSQL${init.postgis ? ' + PostGIS' : ''})` : 'statisk øyeblikksbilde av databasen'}.</p>
  <h3>Presisjon og ærlighet</h3>
  <ul><li><b>Skjematisk</b>: frontlinjer og armé-spor er tegnet gjennom kjente byer og elver (±25–60 km), ikke digitalisert fra Lagekarten ennå.</li>
  <li><b>Avledet</b>: avdelinger uten egen posisjon plasseres ved den overordnede (blek og kursiv på kartet).</li>
  <li><b>Mal</b>: nivåene under regiment for IR 135 og «typisk struktur» bygger på standard krigsorganisasjon (KStN), ikke på dokumentasjon av den enkelte avdeling.</li>
  <li>Tapstall er bare tatt med der de er mye sitert, og alltid med kildeforbehold.</li></ul>
  <h3>Tastatur</h3><p>Mellomrom: spill/pause · ← →: én dag · Shift + ← →: én uke · Esc: lukk.</p>
  ${Object.entries(groups).map(([role, title]) => `<h3>${h(title)}</h3>${init.sources.filter((s) => s.role === role).map(srcHTML).join('')}`).join('')}
  <h3>Kartgrunnlag</h3><p>Natural Earth (public domain). Moderne grenser kan slås på som referanse. Militære symboler: milsymbol (MIL-STD-2525/APP-6).</p></div>`;
}
