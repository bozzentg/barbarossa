// Språk: engelsk er standard, norsk (bokmål) kan velges. Valget huskes i nettleseren og kan settes med ?lang=nb|en.
const KEY = 'barbarossa-lang';
export const LANGS = ['en', 'nb'];

function initial() {
  try {
    const q = new URLSearchParams(location.search).get('lang');
    if (LANGS.includes(q)) return q;
  } catch { /* ignore */ }
  try {
    const s = localStorage.getItem(KEY);
    if (LANGS.includes(s)) return s;
  } catch { /* storage blocked */ }
  return 'en';
}

let lang = initial();
const listeners = new Set();
export const getLang = () => lang;
export const locale = () => (lang === 'en' ? 'en-GB' : 'nb-NO');
export function setLang(l) {
  if (!LANGS.includes(l) || l === lang) return;
  lang = l;
  try { localStorage.setItem(KEY, l); } catch { /* storage blocked */ }
  listeners.forEach((fn) => fn(l));
}
export const onLang = (fn) => listeners.add(fn);

/** Lokalisert felt: engelsk bruker <felt>_en og faller tilbake til det norske/originale feltet. */
export const L = (o, f) => (o == null ? '' : lang === 'en' ? (o[f + '_en'] ?? o[f]) : o[f]);
/** Hendelsesnavn (norsk felt heter name_no). */
export const evName = (e) => (e ? (lang === 'en' ? e.name_en || e.name_no : e.name_no) : '');

const DICT = {
  en: {
    title: 'Eastern Front 1941–45',
    brand: 'Eastern Front 1941–1945',
    brandSub: 'German side · day by day · from Barbarossa to the surrender',
    coverageAria: 'Data coverage for the selected date',
    btnTree: 'Order of battle', btnAbout: 'About the data', close: 'Close', open: 'Open',
    treeTitle: 'Order of battle', treeCloseAria: 'Close the order of battle',
    searchPh: 'Search unit, commander …', searchAria: 'Search the order of battle',
    mapAria: 'Map', mapSvgAria: 'Situation map', detailsAria: 'Details',
    showTo: 'Show down to', echAuto: 'Auto (by zoom)', optFront: 'Front line', optEvents: 'Battles', optBorders: 'Modern borders',
    reset: 'Whole front', resetTitle: 'Show the whole front', legend: 'Legend', loading: 'Loading map and data …',
    back: 'One week back', backKey: 'One week back (Shift+←)', prev: 'One day back', prevKey: 'One day back (←)',
    play: 'Play', playKey: 'Play (space)', pause: 'Pause', next: 'One day forward', nextKey: 'One day forward (→)',
    fwd: 'One week forward', fwdKey: 'One week forward (Shift+→)', speed: 'Playback speed', perSec: (n) => `${n} days/s`,
    pickDate: 'Choose date', timeline: 'Timeline', langLabel: 'Language',
    loadErr: 'Could not load data: ',
    dayOf: (wd, n, tot) => `${wd} · day ${n} of ${tot}`,
    covChip: (n, own) => `${n} active, ${own} with own position`,
    covLevels: { army: 'Army', corps: 'Corps', division: 'Division', regiment: 'Regiment', company: 'Company' },
    covNames: { army_group: 'Army groups', army: 'Armies', corps: 'Corps', division: 'Divisions', brigade: 'Brigades', regiment: 'Regiments',
      battalion: 'Battalions', company: 'Companies', platoon: 'Platoons', squad: 'Squads' },
    covLine: (t, n, own, tpl) => `${t}: ${n} recorded` + (own ? `, ${own} with own position` : ', placement derived') + (tpl ? ` (${tpl} template)` : ''),
    covNoDiv: 'The division level has not yet been mapped for this date (see “About the data”).',
    // intro
    introText: 'The map shows the Eastern Front from the German side. Play the timeline or drag it to watch the front and the armies move day by day. Click a symbol or an entry in the order of battle for details, and a red battle marker to see its course and phase sketches. The Battles tab on the left lets you drill down from operation to battle to single engagements.',
    ongoing: 'Ongoing battles and operations', noEvents: 'No major battles recorded on this day.', covToday: 'Data coverage on this day',
    introNote: 'Positions and front lines are schematic and interpolated between known dates. Every object is marked with its confidence and source. See “About the data”.',
    // unit
    date: 'Date', subordinated: 'Subordinated to', commander: 'Commander', position: 'Position', posFmt: (lat, lon) => `${lat}° N, ${lon}° E`,
    notActive: (d) => `The unit is not recorded as active on ${d}.`, schematicPlace: 'Schematic placement',
    fate: 'Fate', subsNow: (n) => `Subordinate units now (${n})`, nameHist: 'Name history', commanders: 'Commanders',
    supHist: 'Subordinated to (history)', events: 'Events', knownPos: 'Known positions',
    posText: (n, p) => `${n} recorded points (${p}). Between the points the position is interpolated day by day.`,
    posNone: 'No positions of its own. The placement is derived from superior or subordinate units.',
    archives: 'Archives and sources', archiveRef: 'Archive holding', noSources: 'No sources recorded.',
    // event
    outcome: 'Outcome', losses: 'Losses', opponent: 'Opponent', phases: 'Phases and sketches',
    phasesNote: 'The arrows and pockets are schematic illustrations of the main features, not map reproductions. Click a phase to go to its date.',
    participants: 'German and allied units', sources: 'Sources',
    // equipment
    eqTitle: 'Weapons and equipment', eqActual: (d) => `Actual holdings ${d}`,
    eqStale: (d) => `The figures apply to ${d}. They say nothing about losses and replacements after that date.`,
    eqDiff: 'Differences between the sources: ', eqTypical: 'Typical establishment (approximation)', eqAuth: 'Authorized establishment (KStN)',
    eqThisDiv: 'This division: ', eqAuthNote: 'Authorized figures show what the division was supposed to have. Actual holdings are found in the divisions’ status reports (Zustandsberichte), which have not been imported yet.',
    tanksAria: 'Tanks by type', tanksTotal: 'Tanks in total: ', standard: 'standard',
    aggTitle: 'Weapons and equipment – total for subordinate divisions',
    aggNote: (n, d, a, au, ty, w) => `${n} divisions recorded on ${d}: ${a} with actual tank figures, ${au} with an establishment${ty ? ` (${ty} of them typical/approximate)` : ''}, ${w} without equipment data.`,
    aggActual: 'Actual tanks', aggBest: 'Best estimate: actual where available, otherwise authorized',
    cats: { personell: 'Personnel', stridsvogn: 'Tanks', 'selvdrevet skyts': 'Self-propelled guns', panserbil: 'Armoured cars',
      'pansret personellkjøretøy': 'Armoured personnel carriers', artilleri: 'Artillery', infanteriskyts: 'Infantry guns', panservern: 'Anti-tank',
      bombekaster: 'Mortars', maskingevær: 'Machine guns', kjøretøy: 'Vehicles', hester: 'Horses and draught' },
    tipTanks: (n, d) => `Tanks: ${n} (as of ${d})`,
    // map
    frontInterp: (a, b) => `Front line (schematic), interpolated between ${a} and ${b}`, frontAt: (a) => `Front line (schematic) as of ${a}`,
    // tree
    tplBtn: 'Show typical structure (KStN template)', tplMark: 'template', lowMark: 'uncertain',
    noHits: 'No matches on this date.', noUnits: 'No units recorded on this date.',
    // legend
    lgArmy: 'Army', lgPzCorps: 'Panzer corps', lgInfDiv: 'Inf. division', lgRoDiv: 'Romanian division', lgFront: 'Front line (schematic)', lgCtrl: 'Held by Germany and its allies (schematic)',
    lgSovAtt: 'Soviet attack · ', lgBlue: 'blue = German', lgPocket: 'Pocket / siege', lgItal: 'Italic/pale', lgDerived: '= derived placement',
    // about
    about: 'About the data',
    aboutIntro: 'The map is a time-dependent database of the Eastern Front from 22 June 1941 to 8 May 1945, seen from the German side. Everything is stored with validity periods: names, commanders, which formation a unit was subordinated to, and positions. The app computes the state for each day. Between known points, positions and front lines are interpolated linearly.',
    covIn: (v) => `Coverage in version ${v}`, thLevel: 'Level', thPeriod: 'Period', thContent: 'Content',
    dataset: (c, src) => `The dataset: ${c.units} units, ${c.subordinations} subordinations, ${c.positions} positions, ${c.events} events and ${c.frontlines} front lines. Data source: ${src}.`,
    srcApi: (pg) => `live database via API (PostgreSQL${pg ? ' + PostGIS' : ''})`, srcStatic: 'static snapshot of the database',
    honesty: 'Precision and honesty',
    honestyList: '<li><b>Schematic</b>: front lines and army tracks are drawn through known cities and rivers (±25–60 km), not yet digitised from the Lagekarten.</li><li><b>Derived</b>: units without a position of their own are placed at their superior formation (pale and italic on the map).</li><li><b>Template</b>: the levels below regiment for IR 135 and “typical structure” are based on the standard war establishment (KStN), not on documentation of the individual unit.</li><li>Loss figures are only included where they are widely cited, and always with a source caveat.</li><li><b>Weapons and equipment</b>: <i>actual holdings</i> (tanks per panzer division on 22 June 1941) are shown separately from the <i>authorized establishment</i> (KStN), which is what the division was supposed to have. Divisions of later waves only have a typical establishment, which is an approximation.</li><li><b>Battles and engagements</b>: engagements are placed under their battle or operation. Strengths and losses are given per side with the source of each figure. Where the sources differ, several figures are shown, and infobox figures without a named author are marked as such.</li>',
    keyboard: 'Keyboard', keyboardText: 'Space: play/pause · ← →: one day · Shift + ← →: one week · Esc: close.',
    srcGroups: { used: 'Used directly in this version', reference: 'Standard literature (events)', pointer: 'Archive holdings and primary sources – basis for further verification' },
    basemap: 'Base map', basemapText: 'Natural Earth (public domain). Modern borders can be switched on for reference. Military symbols: milsymbol (MIL-STD-2525/APP-6).',
    // battles drill-down
    tabOob: 'Order of battle', tabBattles: 'Battles', searchBattlesPh: 'Search battle, place …', battlesAria: 'Battles and engagements',
    onlyActive: 'Only ongoing', noBattleHits: 'No matching battles.', partOf: 'Part of',
    forces: 'Forces and commanders', sideAxis: 'Germany and allies', sideSoviet: 'Soviet Union', commandersH: 'Commanders',
    strength: 'Strength', lossesH: 'Losses', figNote: 'Each figure is shown with its source. Where the sources differ, several figures are given.',
    chronology: 'Day by day', chronNote: 'Click a date to move the map and timeline there. Points with a place are numbered on the map.',
    engagements: 'Engagements and sub-operations', nEngagements: (n) => (n === 1 ? '1 engagement' : `${n} engagements`), nSub: (n) => (n === 1 ? '1 sub-event' : `${n} sub-events`),
    st_now: 'ongoing', st_done: 'ended', st_next: 'upcoming', today: 'Selected date',
    evTipDates: (p) => p, legendEngagement: 'Engagement', legendBattle: 'Battle / operation', legendChron: 'Event in the course of a battle',
    showChildren: 'Engagements in the selected battle are shown on the map regardless of date.',
    // maps of codes
    ech: { command: 'High command', army_group: 'Army group', army: 'Army', corps: 'Corps', division: 'Division', brigade: 'Brigade',
      regiment: 'Regiment', battalion: 'Battalion / Abteilung', company: 'Company / battery', platoon: 'Platoon (Zug)', squad: 'Squad (Gruppe)', equipment: 'Weapons and equipment', battle: 'Battles', stats: 'Overall statistics' },
    echSel: { army_group: 'Army group', army: 'Army', corps: 'Corps', division: 'Division', regiment: 'Regiment', battalion: 'Battalion', company: 'Company', squad: 'Squad' },
    type: { infantry: 'Infantry', motorized: 'Motorized', armour: 'Armour', mountain: 'Mountain', light: 'Light infantry', security: 'Security',
      cavalry: 'Cavalry', artillery: 'Artillery', recon: 'Reconnaissance', antitank: 'Anti-tank', engineer: 'Engineers', signal: 'Signals', hq: 'Staff' },
    status: { attack: 'Attack', defend: 'Defence', retreat: 'Withdrawal', encircled: 'Encircled', destroyed: 'Destroyed', reserve: 'Reserve' },
    mode: { known: 'Known position', interpolated: 'Interpolated', held: 'Last known', centroid: 'Derived (centroid)', derived: 'Derived (superior)' },
    conf: { high: 'High confidence', medium: 'Medium confidence', low: 'Low confidence', template: 'Template (typical structure)' },
    nation: { DE: 'Germany', RO: 'Romania', HU: 'Hungary', IT: 'Italy', SK: 'Slovakia' },
    kind: { operation: 'Operation', battle: 'Battle', encirclement: 'Encirclement', siege: 'Siege', offensive: 'Offensive', uprising: 'Uprising', surrender: 'Surrender', engagement: 'Engagement' },
    // statistikk
    viewLabel: 'View', viewMap: 'Map', viewStats: 'Statistics',
    stTitle: 'Forces on the Eastern Front',
    stIntro: 'Personnel, equipment and losses for the whole front. The figures come from different sources with different definitions. Between reported dates the app interpolates linearly – these are not daily reports. Click a chart or use the timeline to change the day.',
    stLoading: 'Loading statistics …', stErr: 'Could not load the statistics: ',
    sDe: 'German forces in the East', sAl: "Germany's allies", sSu: 'Red Army at the front', sAxis: 'Germany and allies', sSuEq: 'Soviet Union',
    kRatio: 'Force ratio, Soviet : Axis', kRatioSub: 'Personnel at the front, Germany and allies together',
    rep: (d) => `Reported ${d}`, interp: (a, b) => `Interpolated between ${a} and ${b}`, outside: 'No figure for this date',
    lastFig: (d) => `No figure for this date (last: ${d})`, est: 'estimate',
    d30: (s) => `${s} over 30 days`,
    cPers: 'Personnel', cPersCap: 'Number of soldiers. Points are reported figures, lines are linear interpolation. Source: Glantz & House, table C.',
    cEq: 'Equipment', cEqCap: 'Tanks, guns and aircraft on the Eastern Front. June 1941: Meltyukhov (western military districts). From 1942: official Soviet figures (Great Soviet Encyclopedia), which put the Axis higher than German sources do.',
    cTanks: 'Tanks and assault guns', cGuns: 'Guns and mortars', cAir: 'Combat aircraft',
    cLoss: 'Losses per day', cLossCap: 'Average per day in each period: Soviet figures per quarter (Krivosheev), German per year (Overmans).',
    lSuIrr: 'Soviet irrecoverable losses', lSuWs: 'Soviet wounded and sick', lDeDead: 'German military dead',
    lossDef: 'Not directly comparable: Soviet irrecoverable losses include killed, died of wounds and disease, missing and captured. The German figures are military dead only – prisoners and wounded are not included. German losses for 1945 are an estimate.',
    perDay: (n) => `${n} per day`, periodTot: (a, b, n) => `${a} – ${b}: ${n} in total`,
    cWeap: 'Weapon types in the database', cWeapCap: 'Sum for German divisions that have a recorded establishment or strength report on this day – mainly the summer of 1941. This is not a total for the front; see the overall figures above.',
    noWeap: 'No division-level equipment data in the database for this day. Only the overall figures above are available.',
    showTable: 'Show as table', thDate: 'Date', thSide: 'Side', thSource: 'Source', thPeriod: 'Period', thSeries: 'Series', thTotal: 'Total', thPerDay: 'Per day', thNote: 'Note',
    stSources: 'Sources for the statistics', selDay: 'selected day', lgRep: 'reported', lgEst: 'estimate', lgInt: 'interpolated',
    clickGo: 'Click to go to this day', chartAria: (x) => `Chart: ${x}. The same figures are in the table below.`,
    role: { used: 'used', pointer: 'primary source – for verification', reference: 'literature' },
  },
  nb: {
    title: 'Østfronten 1941–45',
    brand: 'Østfronten 1941–1945',
    brandSub: 'Tysk side · dag for dag · fra Barbarossa til kapitulasjonen',
    coverageAria: 'Datadekning for valgt dato',
    btnTree: 'Slagorden', btnAbout: 'Om dataene', close: 'Lukk', open: 'Åpne',
    treeTitle: 'Slagorden', treeCloseAria: 'Lukk slagorden',
    searchPh: 'Søk avdeling, sjef …', searchAria: 'Søk i slagordenen',
    mapAria: 'Kart', mapSvgAria: 'Situasjonskart', detailsAria: 'Detaljer',
    showTo: 'Vis ned til', echAuto: 'Auto (etter zoom)', optFront: 'Frontlinje', optEvents: 'Slag', optBorders: 'Moderne grenser',
    reset: 'Hele fronten', resetTitle: 'Vis hele fronten', legend: 'Tegnforklaring', loading: 'Laster kart og data …',
    back: 'Én uke tilbake', backKey: 'Én uke tilbake (Shift+←)', prev: 'Én dag tilbake', prevKey: 'Én dag tilbake (←)',
    play: 'Spill av', playKey: 'Spill av (mellomrom)', pause: 'Pause', next: 'Én dag fram', nextKey: 'Én dag fram (→)',
    fwd: 'Én uke fram', fwdKey: 'Én uke fram (Shift+→)', speed: 'Avspillingsfart', perSec: (n) => `${n} dager/s`,
    pickDate: 'Velg dato', timeline: 'Tidslinje', langLabel: 'Språk',
    loadErr: 'Kunne ikke laste data: ',
    dayOf: (wd, n, tot) => `${wd} · dag ${n} av ${tot}`,
    covChip: (n, own) => `${n} aktive, ${own} med egen posisjon`,
    covLevels: { army: 'Armé', corps: 'Korps', division: 'Divisjon', regiment: 'Regiment', company: 'Kompani' },
    covNames: { army_group: 'Armégrupper', army: 'Armeer', corps: 'Korps', division: 'Divisjoner', brigade: 'Brigader', regiment: 'Regimenter',
      battalion: 'Bataljoner', company: 'Kompanier', platoon: 'Tropper', squad: 'Lag' },
    covLine: (t, n, own, tpl) => `${t}: ${n} registrert` + (own ? `, ${own} med egen posisjon` : ', plassering avledet') + (tpl ? ` (${tpl} mal)` : ''),
    covNoDiv: 'Divisjonsnivået er ikke kartlagt for denne datoen ennå (se «Om dataene»).',
    introText: 'Kartet viser østfronten sett fra tysk side. Spill av tidslinjen eller dra i den for å se fronten og armeene flytte seg dag for dag. Klikk på et symbol eller i slagordenen for detaljer, og på et rødt slagmerke for å se forløp og faseskisser. Under fanen «Slag» til venstre kan du gå fra operasjon via slag ned til enkelttrefninger.',
    ongoing: 'Pågående slag og operasjoner', noEvents: 'Ingen registrerte storslag denne dagen.', covToday: 'Datadekning denne dagen',
    introNote: 'Posisjoner og frontlinjer er skjematiske og interpolert mellom kjente datoer. Hvert objekt er merket med sikkerhet og kilde. Se «Om dataene».',
    date: 'Dato', subordinated: 'Underlagt', commander: 'Sjef', position: 'Posisjon', posFmt: (lat, lon) => `${lat}° N, ${lon}° Ø`,
    notActive: (d) => `Enheten er ikke registrert som aktiv ${d}.`, schematicPlace: 'Skjematisk plassering',
    fate: 'Skjebne', subsNow: (n) => `Underavdelinger nå (${n})`, nameHist: 'Navnehistorikk', commanders: 'Sjefer',
    supHist: 'Underlagt (historikk)', events: 'Hendelser', knownPos: 'Kjente posisjoner',
    posText: (n, p) => `${n} registrerte punkter (${p}). Mellom punktene interpoleres posisjonen dag for dag.`,
    posNone: 'Ingen egne posisjoner. Plasseringen avledes fra over- eller underordnede avdelinger.',
    archives: 'Arkiv og kilder', archiveRef: 'Arkivbestand', noSources: 'Ingen kilder registrert.',
    outcome: 'Utfall', losses: 'Tap', opponent: 'Motstander', phases: 'Faser og skisser',
    phasesNote: 'Pilene og lommene er skjematiske illustrasjoner av hovedtrekkene, ikke kartgjengivelser. Klikk på en fase for å gå til datoen.',
    participants: 'Tyske og allierte avdelinger', sources: 'Kilder',
    eqTitle: 'Våpen og materiell', eqActual: (d) => `Faktisk beholdning ${d}`,
    eqStale: (d) => `Tallene gjelder ${d}. De sier ingenting om tap og påfyll etter denne datoen.`,
    eqDiff: 'Avvik mellom kildene: ', eqTypical: 'Typisk oppsett (tilnærming)', eqAuth: 'Autorisert oppsett (KStN)',
    eqThisDiv: 'Denne divisjonen: ', eqAuthNote: 'Autoriserte tall viser hva divisjonen skulle ha. Faktisk beholdning finnes i divisjonenes tilstandsrapporter (Zustandsberichte), som ennå ikke er importert.',
    tanksAria: 'Stridsvogner etter type', tanksTotal: 'Stridsvogner totalt: ', standard: 'standard',
    aggTitle: 'Våpen og materiell – sum for underlagte divisjoner',
    aggNote: (n, d, a, au, ty, w) => `${n} divisjoner registrert ${d}: ${a} med faktiske stridsvogntall, ${au} med oppsett${ty ? ` (${ty} av dem typisk/tilnærmet)` : ''}, ${w} uten materielldata.`,
    aggActual: 'Faktiske stridsvogner', aggBest: 'Beste anslag: faktisk der det finnes, ellers autorisert',
    cats: { personell: 'Personell', stridsvogn: 'Stridsvogner', 'selvdrevet skyts': 'Selvdrevet skyts', panserbil: 'Panserbiler',
      'pansret personellkjøretøy': 'Pansrede personellkjøretøy', artilleri: 'Artilleri', infanteriskyts: 'Infanteriskyts', panservern: 'Panservern',
      bombekaster: 'Bombekastere', maskingevær: 'Maskingevær', kjøretøy: 'Kjøretøy', hester: 'Hester og trekk' },
    tipTanks: (n, d) => `Stridsvogner: ${n} (per ${d})`,
    frontInterp: (a, b) => `Frontlinje (skjematisk), interpolert mellom ${a} og ${b}`, frontAt: (a) => `Frontlinje (skjematisk) per ${a}`,
    tplBtn: 'Vis typisk struktur (KStN-mal)', tplMark: 'mal', lowMark: 'usikker',
    noHits: 'Ingen treff denne datoen.', noUnits: 'Ingen registrerte avdelinger denne datoen.',
    lgArmy: 'Armé', lgPzCorps: 'Panserkorps', lgInfDiv: 'Inf.-divisjon', lgRoDiv: 'Rumensk divisjon', lgFront: 'Frontlinje (skjematisk)', lgCtrl: 'Holdt av Tyskland og de allierte (skjematisk)',
    lgSovAtt: 'Sovjetisk angrep · ', lgBlue: 'blå = tysk', lgPocket: 'Lomme / beleiring', lgItal: 'Kursiv/blek', lgDerived: '= avledet plassering',
    about: 'Om dataene',
    aboutIntro: 'Kartet er en tidsavhengig database over østfronten 22.06.1941–08.05.1945, sett fra tysk side. Alt er lagret med gyldighetsperioder: navn, sjefer, hvem en avdeling var underlagt, og posisjoner. Appen beregner tilstanden for hver dag. Mellom kjente punkter interpoleres posisjoner og frontlinjer lineært.',
    covIn: (v) => `Dekning i versjon ${v}`, thLevel: 'Nivå', thPeriod: 'Periode', thContent: 'Innhold',
    dataset: (c, src) => `Datasettet: ${c.units} enheter, ${c.subordinations} tilknytninger, ${c.positions} posisjoner, ${c.events} hendelser og ${c.frontlines} frontlinjer. Datakilde: ${src}.`,
    srcApi: (pg) => `live database via API (PostgreSQL${pg ? ' + PostGIS' : ''})`, srcStatic: 'statisk øyeblikksbilde av databasen',
    honesty: 'Presisjon og ærlighet',
    honestyList: '<li><b>Skjematisk</b>: frontlinjer og armé-spor er tegnet gjennom kjente byer og elver (±25–60 km), ikke digitalisert fra Lagekarten ennå.</li><li><b>Avledet</b>: avdelinger uten egen posisjon plasseres ved den overordnede (blek og kursiv på kartet).</li><li><b>Mal</b>: nivåene under regiment for IR 135 og «typisk struktur» bygger på standard krigsorganisasjon (KStN), ikke på dokumentasjon av den enkelte avdeling.</li><li>Tapstall er bare tatt med der de er mye sitert, og alltid med kildeforbehold.</li><li><b>Våpen og materiell</b>: <i>faktisk beholdning</i> (stridsvogner per panserdivisjon 22.06.1941) vises adskilt fra <i>autorisert oppsett</i> (KStN), som er det divisjonen skulle ha. Divisjoner fra senere bølger har bare et typisk oppsett, som er en tilnærming.</li><li><b>Slag og trefninger</b>: trefningene er plassert under sitt slag eller sin operasjon. Styrke og tap står per side med kilde for hvert tall. Der kildene spriker, vises flere tall, og tall fra infobokser uten navngitt forfatter er merket slik.</li>',
    keyboard: 'Tastatur', keyboardText: 'Mellomrom: spill/pause · ← →: én dag · Shift + ← →: én uke · Esc: lukk.',
    srcGroups: { used: 'Brukt direkte i denne versjonen', reference: 'Standardlitteratur (hendelser)', pointer: 'Arkivbestander og primærkilder – grunnlag for videre verifisering' },
    basemap: 'Kartgrunnlag', basemapText: 'Natural Earth (public domain). Moderne grenser kan slås på som referanse. Militære symboler: milsymbol (MIL-STD-2525/APP-6).',
    tabOob: 'Slagorden', tabBattles: 'Slag', searchBattlesPh: 'Søk slag, sted …', battlesAria: 'Slag og trefninger',
    onlyActive: 'Bare pågående', noBattleHits: 'Ingen slag passer søket.', partOf: 'Del av',
    forces: 'Styrker og sjefer', sideAxis: 'Tyskland og allierte', sideSoviet: 'Sovjetunionen', commandersH: 'Sjefer',
    strength: 'Styrke', lossesH: 'Tap', figNote: 'Hvert tall står med kilde. Der kildene spriker, er flere tall oppgitt.',
    chronology: 'Forløp dag for dag', chronNote: 'Klikk på en dato for å flytte kart og tidslinje dit. Punkter med sted er nummerert på kartet.',
    engagements: 'Trefninger og deloperasjoner', nEngagements: (n) => (n === 1 ? '1 trefning' : `${n} trefninger`), nSub: (n) => (n === 1 ? '1 underhendelse' : `${n} underhendelser`),
    st_now: 'pågår', st_done: 'avsluttet', st_next: 'kommer', today: 'Valgt dato',
    evTipDates: (p) => p, legendEngagement: 'Trefning', legendBattle: 'Slag / operasjon', legendChron: 'Hendelse i forløpet til et slag',
    showChildren: 'Trefningene i valgt slag vises på kartet uavhengig av dato.',
    ech: { command: 'Overkommando', army_group: 'Armégruppe', army: 'Armé', corps: 'Korps', division: 'Divisjon', brigade: 'Brigade',
      regiment: 'Regiment', battalion: 'Bataljon / avdeling', company: 'Kompani / batteri', platoon: 'Tropp (Zug)', squad: 'Lag (Gruppe)', equipment: 'Våpen og materiell', battle: 'Slag', stats: 'Samlet statistikk' },
    echSel: { army_group: 'Armégruppe', army: 'Armé', corps: 'Korps', division: 'Divisjon', regiment: 'Regiment', battalion: 'Bataljon', company: 'Kompani', squad: 'Lag' },
    type: { infantry: 'Infanteri', motorized: 'Motorisert', armour: 'Panser', mountain: 'Bergjegere', light: 'Lett infanteri', security: 'Sikring',
      cavalry: 'Kavaleri', artillery: 'Artilleri', recon: 'Oppklaring', antitank: 'Panservern', engineer: 'Ingeniør', signal: 'Samband', hq: 'Stab' },
    status: { attack: 'Angrep', defend: 'Forsvar', retreat: 'Tilbaketrekning', encircled: 'Omringet', destroyed: 'Ødelagt', reserve: 'Reserve' },
    mode: { known: 'Kjent posisjon', interpolated: 'Interpolert', held: 'Siste kjente', centroid: 'Avledet (tyngdepunkt)', derived: 'Avledet (overordnet)' },
    conf: { high: 'Høy sikkerhet', medium: 'Middels sikkerhet', low: 'Lav sikkerhet', template: 'Mal (typisk struktur)' },
    nation: { DE: 'Tyskland', RO: 'Romania', HU: 'Ungarn', IT: 'Italia', SK: 'Slovakia' },
    kind: { operation: 'Operasjon', battle: 'Slag', encirclement: 'Omringning', siege: 'Beleiring', offensive: 'Offensiv', uprising: 'Oppstand', surrender: 'Kapitulasjon', engagement: 'Trefning' },
    // statistikk
    viewLabel: 'Visning', viewMap: 'Kart', viewStats: 'Statistikk',
    stTitle: 'Styrker på østfronten',
    stIntro: 'Personell, materiell og tap for hele fronten. Tallene kommer fra ulike kilder med ulike definisjoner. Mellom rapporterte datoer interpolerer appen lineært – dette er ikke daglige rapporter. Klikk i en graf eller bruk tidslinjen for å bytte dag.',
    stLoading: 'Laster statistikk …', stErr: 'Kunne ikke laste statistikken: ',
    sDe: 'Tyske styrker i øst', sAl: 'Tysklands allierte', sSu: 'Den røde armé ved fronten', sAxis: 'Tyskland og allierte', sSuEq: 'Sovjetunionen',
    kRatio: 'Styrkeforhold, sovjetisk : akse', kRatioSub: 'Personell ved fronten, Tyskland og allierte samlet',
    rep: (d) => `Rapportert ${d}`, interp: (a, b) => `Interpolert mellom ${a} og ${b}`, outside: 'Ingen tall for denne datoen',
    lastFig: (d) => `Ingen tall for denne datoen (siste: ${d})`, est: 'anslag',
    d30: (s) => `${s} på 30 dager`,
    cPers: 'Personell', cPersCap: 'Antall soldater. Punktene er rapporterte tall, linjene er lineær interpolasjon. Kilde: Glantz & House, tabell C.',
    cEq: 'Materiell', cEqCap: 'Stridsvogner, kanoner og fly på østfronten. Juni 1941: Meltjukhov (de vestlige militærdistriktene). Fra 1942: sovjetiske offisielle tall (Store sovjetiske encyclopedi), som setter aksemaktene høyere enn tyske kilder gjør.',
    cTanks: 'Stridsvogner og stormkanoner', cGuns: 'Kanoner og bombekastere', cAir: 'Kampfly',
    cLoss: 'Tap per dag', cLossCap: 'Gjennomsnitt per dag i hver periode: sovjetiske tall per kvartal (Krivosjejev), tyske per år (Overmans).',
    lSuIrr: 'Sovjetiske uerstattelige tap', lSuWs: 'Sovjetiske sårede og syke', lDeDead: 'Tyske militære døde',
    lossDef: 'Ikke direkte sammenlignbart: Sovjetiske uerstattelige tap omfatter falne, døde av sår og sykdom, savnede og fanget. De tyske tallene er bare militære døde – fanger og sårede er ikke med. Tyske tap for 1945 er et anslag.',
    perDay: (n) => `${n} per dag`, periodTot: (a, b, n) => `${a} – ${b}: ${n} totalt`,
    cWeap: 'Våpentyper i databasen', cWeapCap: 'Sum for tyske divisjoner som har registrert oppsett eller styrkerapport denne dagen – hovedsakelig sommeren 1941. Dette er ikke en total for fronten; se de samlede tallene over.',
    noWeap: 'Ingen materielldata på divisjonsnivå i databasen for denne dagen. Bare de samlede tallene over finnes.',
    showTable: 'Vis som tabell', thDate: 'Dato', thSide: 'Side', thSource: 'Kilde', thPeriod: 'Periode', thSeries: 'Serie', thTotal: 'Totalt', thPerDay: 'Per dag', thNote: 'Merknad',
    stSources: 'Kilder for statistikken', selDay: 'valgt dag', lgRep: 'rapportert', lgEst: 'anslag', lgInt: 'interpolert',
    clickGo: 'Klikk for å gå til denne dagen', chartAria: (x) => `Graf: ${x}. De samme tallene står i tabellen under.`,
    role: { used: 'brukt', pointer: 'primærkilde – til verifisering', reference: 'litteratur' },
  },
};

/** Oversettelse: t('key') eller t('key', ...args) for funksjonsoppføringer. */
export function t(key, ...args) {
  const v = DICT[lang][key] ?? DICT.en[key];
  return typeof v === 'function' ? v(...args) : v ?? key;
}
/** Oppslag i kodetabeller (ech, type, status …). */
export const tm = (map, code) => (code == null ? '' : DICT[lang][map]?.[code] ?? code);

/** Statiske tekster i index.html: data-i18n (tekst), data-i18n-attr="attr:key,attr:key". */
export function applyStatic(root = document) {
  document.documentElement.lang = lang === 'en' ? 'en' : 'nb';
  document.title = t('title');
  for (const el of root.querySelectorAll('[data-i18n]')) el.textContent = t(el.dataset.i18n);
  for (const el of root.querySelectorAll('[data-i18n-attr]')) {
    for (const pair of el.dataset.i18nAttr.split(',')) { const [a, k] = pair.split(':'); el.setAttribute(a, t(k)); }
  }
  for (const el of root.querySelectorAll('[data-ech]')) el.textContent = tm('echSel', el.dataset.ech);
  for (const el of root.querySelectorAll('[data-speed]')) el.textContent = t('perSec', el.dataset.speed);
  for (const b of root.querySelectorAll('[data-lang]')) b.setAttribute('aria-pressed', String(b.dataset.lang === lang));
}
