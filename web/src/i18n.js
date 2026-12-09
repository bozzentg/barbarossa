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
    brandSub: 'Both sides · day by day · from Barbarossa to the surrender',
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
    introText: 'The map shows the Eastern Front with both sides: German forces as blue rectangles and Soviet forces as red diamonds. Use Germany / Soviet Union at the top to choose which side the order of battle, details and statistics follow; the other side stays pale on the map. Play the timeline or drag it to watch the front and the armies move day by day. Click a symbol or an entry in the order of battle for details, and a red battle marker to see its course and phase sketches. The Battles tab on the left lets you drill down from operation to battle to single engagements.',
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
    participants: 'German and allied units', participantsSu: 'Soviet units', sources: 'Sources',
    participantsNote: 'Selected units on both sides that carried the main weight according to the literature – not a complete order of battle. Names as on the first day. They are highlighted on the map (dashed ring).',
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
      bombekaster: 'Mortars', maskingevær: 'Machine guns', kjøretøy: 'Vehicles', hester: 'Horses and draught', stormkanon: 'Assault guns',
      panserjager: 'Tank destroyers', luftvern: 'Anti-aircraft', rakettartilleri: 'Rocket artillery', 'håndvåpen': 'Small arms and infantry anti-tank', fly: 'Aircraft' },
    tipTanks: (n, d) => `Tanks: ${n} (as of ${d})`,
    // map
    frontInterp: (a, b) => `Front line (schematic), interpolated between ${a} and ${b}`, frontAt: (a) => `Front line (schematic) as of ${a}`,
    // tree
    tplBtn: 'Show typical structure (KStN template)', tplMark: 'template', lowMark: 'uncertain',
    noHits: 'No matches on this date.', noUnits: 'No units recorded on this date.',
    // legend
    lgArmy: 'Army', lgPzCorps: 'Panzer corps', lgInfDiv: 'Inf. division', lgRoDiv: 'Romanian division', lgFront: 'Front line (schematic)', lgCtrl: 'Held by Germany and its allies (schematic)', lgLw: 'Luftwaffe (air fleet, violet frame)', lgSs: 'Waffen-SS (heavy black frame)', optAir: 'Air forces', airFleet: 'Air fleet', airArmy: 'Air army', frontEch: 'Front',
    focusLabel: 'Focus', focusDe: 'Germany', focusSu: 'Soviet Union', focusDeS: 'DE', focusSuS: 'SU', focusTip: 'Choose which side the order of battle, details and statistics follow. Both sides stay on the map.',
    lgDeHead: 'German side (blue rectangle)', lgSuHead: 'Soviet side (red diamond)', lgSuFront: 'Front (army group level)', lgSuArmy: 'Army', lgSuTank: 'Tank army', lgSuTankCorps: 'Tank or mechanised corps', lgSuDiv: 'Rifle division', lgVvs: 'Air army (VVS, violet frame)', lgDim: 'Pale = the side without focus',
    noWeapSu: 'No equipment data for Soviet formations in the database yet. The overall Soviet figures are in the sections above.', supports: 'Supports', supHistAir: 'Army groups supported', tipSupport: (n) => `Luftwaffe – supports ${n} (schematic placement)`,
    lgSovAtt: 'Soviet attack · ', lgBlue: 'blue = German', lgPocket: 'Pocket / siege', lgItal: 'Italic/pale', lgDerived: '= derived placement',
    // about
    about: 'About the data',
    aboutIntro: 'The map is a time-dependent database of the Eastern Front from 22 June 1941 to 8 May 1945, with both sides: Germany and its allies, and the Soviet Union. Everything is stored with validity periods: names, commanders, which formation a unit was subordinated to, and positions. The app computes the state for each day. Between known points, positions and front lines are interpolated linearly.',
    covIn: (v) => `Coverage in version ${v}`, thLevel: 'Level', thPeriod: 'Period', thContent: 'Content',
    dataset: (c, src) => `The dataset: ${c.units} units, ${c.subordinations} subordinations, ${c.positions} positions, ${c.events} events and ${c.frontlines} front lines. Data source: ${src}.`,
    srcApi: (pg) => `live database via API (PostgreSQL${pg ? ' + PostGIS' : ''})`, srcStatic: 'static snapshot of the database',
    honesty: 'Precision and honesty',
    honestyList: '<li><b>Schematic</b>: front lines and army tracks are drawn through known cities and rivers (±25–60 km), not yet digitised from the Lagekarten.</li><li><b>Soviet side</b>: the fronts with commanders through the whole war; the armies with front assignments dated day by day (valka.cz, based on Feskov and Kolťukov; where the source only gives the month, the 15th is used) and schematic tracks through named places; tank and mechanised corps 1942–45 placed at their parent army or front (not shown where the source does not say whom they served under); other corps and divisions only for 22 June 1941. Participants in battles are a selection of the main forces on each side, not a full order of battle. A Soviet symbol that would land on the axis side of the schematic front line is moved just across it.</li><li><b>Derived</b>: units without a position of their own are placed at their superior formation (pale and italic on the map).</li><li><b>Template</b>: the levels below regiment for IR 135 and “typical structure” are based on the standard war establishment (KStN), not on documentation of the individual unit.</li><li>Loss figures are only included where they are widely cited, and always with a source caveat.</li><li><b>Weapons and equipment</b>: <i>actual holdings</i> (tanks per panzer division on 22 June 1941) are shown separately from the <i>authorized establishment</i> (KStN), which is what the division was supposed to have. Divisions of later waves only have a typical establishment, which is an approximation.</li><li><b>Battles and engagements</b>: engagements are placed under their battle or operation. Strengths and losses are given per side with the source of each figure. Where the sources differ, several figures are shown, and infobox figures without a named author are marked as such.</li>',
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
      regiment: 'Regiment', battalion: 'Battalion / Abteilung', company: 'Company / battery', platoon: 'Platoon (Zug)', squad: 'Squad (Gruppe)', equipment: 'Weapons and equipment', battle: 'Battles', stats: 'Overall statistics', air: 'Air force', armour: 'Armour and weapons', su_front: 'Soviet fronts', su_army: 'Soviet armies', su_corps: 'Soviet tank corps', su_oob: 'Soviet order of battle 1941' },
    echSel: { army_group: 'Army group', army: 'Army', corps: 'Corps', division: 'Division', regiment: 'Regiment', battalion: 'Battalion', company: 'Company', squad: 'Squad' },
    type: { infantry: 'Infantry', motorized: 'Motorized', armour: 'Armour', mountain: 'Mountain', light: 'Light infantry', security: 'Security',
      cavalry: 'Cavalry', artillery: 'Artillery', recon: 'Reconnaissance', antitank: 'Anti-tank', engineer: 'Engineers', signal: 'Signals', hq: 'Staff', air: 'Air force', airborne: 'Airborne' },
    status: { attack: 'Attack', defend: 'Defence', retreat: 'Withdrawal', encircled: 'Encircled', destroyed: 'Destroyed', reserve: 'Reserve' },
    mode: { known: 'Known position', interpolated: 'Interpolated', held: 'Last known', centroid: 'Derived (centroid)', derived: 'Derived (superior)', support: 'At the army group it supported (schematic)', snapped: 'Moved across the front line (schematic)' },
    conf: { high: 'High confidence', medium: 'Medium confidence', low: 'Low confidence', template: 'Template (typical structure)' },
    nation: { DE: 'Germany', RO: 'Romania', HU: 'Hungary', IT: 'Italy', SK: 'Slovakia', SU: 'Soviet Union' },
    kind: { operation: 'Operation', battle: 'Battle', encirclement: 'Encirclement', siege: 'Siege', offensive: 'Offensive', uprising: 'Uprising', surrender: 'Surrender', engagement: 'Engagement' },

    // v0.6: panser per type, flyvåpen, våpenkatalog
    stc: { lw_fighter: 'Fighters (Bf 109, Fw 190)', lw_ground: 'Dive bombers and ground attack (Ju 87, Hs 129, Fw 190 F)', lw_bomber: 'Bombers (He 111, Ju 88, Do 17)', lw_recon: 'Reconnaissance (Fw 189, Hs 126, Ju 88 D)', lw_other: 'Coastal',
      de_light: 'Light (Pz I, II, 35(t), 38(t))', de_pz3: 'Panzer III', de_pz4: 'Panzer IV', de_panther: 'Panther', de_tiger: 'Tiger I/II',
      de_ag: 'Assault guns (StuG, StuH)', de_td: 'Tank destroyers', de_other: 'Command and other',
      su_light: 'Light tanks', su_medium: 'Medium tanks (T-34)', su_heavy: 'Heavy tanks (KV, IS)', su_spg: 'Self-propelled guns',
      lw_heavy: 'Heavy and night fighters (Bf 110, Ju 88 C)', lw_night: 'Night harassment (Go 145, Ar 66, Ju 87)', lw_transport: 'Transport (Ju 52)',
      su_air_fighter: 'Fighters (Yak, La, MiG, Airacobra)', su_air_ground: 'Ground attack (Il-2)', su_air_bomber: 'Bombers (Pe-2, Tu-2, Il-4, Boston)',
      su_air_recon: 'Reconnaissance', su_air_other: 'Other (not specified in the source)', su_air_all: 'All aircraft at the front' },
    sDeDoc: 'Germany – German reports', sAxisSov: 'Axis – Soviet official estimate', sLw: 'Luftwaffe in the East', sVvs: 'Soviet air force at the front (all types)', sSuOff: 'Soviet official figures',
    cArmour: 'Armour by type', cArmourCap: 'German tanks and assault guns in the East on six report dates, and Soviet tanks and self-propelled guns at the front by class. The figures are holdings on the report date; the newest types appear towards the end of the war. Click a row to go to that date, or a name to read about the weapon.',
    cArmDe: 'Germany (East)', cArmSu: 'Soviet Union (at the front)',
    cAirTitle: 'Air forces', cAirCap: 'Aircraft in the East, kept apart from the ground forces and marked in violet, as on the map. Solid lines are the sum of the types below: the Luftwaffe from German strength returns (Price, Luftwaffe Data Book), the Soviet air force from Deistvuyushchaya armiya, both including reconnaissance, transport and other aircraft. Dashed lines are the Soviet official figures (Meltyukhov for June 1941, then the Great Soviet Encyclopedia), which count far fewer Soviet aircraft.',
    cAirTypes: 'Aircraft by type', cAirTypesCap: 'Holdings on each report date. The Luftwaffe went from bombers in 1941 to ground-attack aircraft in 1944–45; the Soviet air force grew fivefold. Each panel has its own scale. Click a row to go to that date, or a name to read about a typical aircraft.', cAirLw: 'Luftwaffe in the East', cAirSu: 'Soviet air force at the front',
    airRatio: (r) => `Ratio Soviet : Luftwaffe ${r} : 1`,
    verTip: (a, d) => `App version ${a} · data version ${d}`, verAbout: (a, d) => `Version ${a} (data ${d}).`,
    cCat: 'Weapons and equipment', cCatCap: 'Tanks, guns, small arms and aircraft on both sides, with the year each entered service. Names link to an article about the weapon. Types not yet in service on the selected date are dimmed.',
    catAll: 'Both sides', catDe: 'German', catSu: 'Soviet', catKind: 'Category', catAllKinds: 'All categories',
    catInService: (d, de, su) => `In service on ${d}: ${de} German and ${su} Soviet types in the catalogue.`,
    catNew: 'new this year', catNotYet: (y) => `from ${y}`, catYear: (y) => `in service from ${y}`, catCal: (c) => `${c} mm`,
    rowTotal: (n) => `${n} in total`, tipSeg: (k, n, d) => `${k}: ${n} (${d})`, armCurrent: 'nearest report on or before the selected day',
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
    cEq: 'Equipment', cEqCap: 'Tanks and guns on the Eastern Front. Solid line: German reports (Jentz; Generalinspekteur der Panzertruppen; Panzerlage 1944–45). Dashed: the official Soviet estimate of the Axis (Great Soviet Encyclopedia), which is higher than German sources. June 1941: Meltyukhov (western military districts). Aircraft are under Air forces below.',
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
    brandSub: 'Begge sider · dag for dag · fra Barbarossa til kapitulasjonen',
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
    introText: 'Kartet viser østfronten med begge sider: tyske styrker som blå rektangler og sovjetiske som røde ruter. Velg Tyskland / Sovjetunionen øverst for å bestemme hvilken side slagorden, detaljer og statistikk følger; den andre siden står blekt på kartet. Spill av tidslinjen eller dra i den for å se fronten og armeene flytte seg dag for dag. Klikk på et symbol eller i slagordenen for detaljer, og på et rødt slagmerke for å se forløp og faseskisser. Under fanen «Slag» til venstre kan du gå fra operasjon via slag ned til enkelttrefninger.',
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
    participants: 'Tyske og allierte avdelinger', participantsSu: 'Sovjetiske avdelinger', sources: 'Kilder',
    participantsNote: 'Utvalgte avdelinger på begge sider som bar hovedtyngden etter litteraturen – ikke en fullstendig slagorden. Navn som på første dag. De er markert på kartet (stiplet ring).',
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
      bombekaster: 'Bombekastere', maskingevær: 'Maskingevær', kjøretøy: 'Kjøretøy', hester: 'Hester og trekk', stormkanon: 'Stormkanoner',
      panserjager: 'Panserjagere', luftvern: 'Luftvern', rakettartilleri: 'Rakettartilleri', 'håndvåpen': 'Håndvåpen og infanteriets panservern', fly: 'Fly' },
    tipTanks: (n, d) => `Stridsvogner: ${n} (per ${d})`,
    frontInterp: (a, b) => `Frontlinje (skjematisk), interpolert mellom ${a} og ${b}`, frontAt: (a) => `Frontlinje (skjematisk) per ${a}`,
    tplBtn: 'Vis typisk struktur (KStN-mal)', tplMark: 'mal', lowMark: 'usikker',
    noHits: 'Ingen treff denne datoen.', noUnits: 'Ingen registrerte avdelinger denne datoen.',
    lgArmy: 'Armé', lgPzCorps: 'Panserkorps', lgInfDiv: 'Inf.-divisjon', lgRoDiv: 'Rumensk divisjon', lgFront: 'Frontlinje (skjematisk)', lgCtrl: 'Holdt av Tyskland og de allierte (skjematisk)', lgLw: 'Luftwaffe (luftflåte, fiolett ramme)', lgSs: 'Waffen-SS (tykk svart ramme)', optAir: 'Flyvåpen', airFleet: 'Luftflåte', airArmy: 'Luftarmé', frontEch: 'Front',
    focusLabel: 'Fokus', focusDe: 'Tyskland', focusSu: 'Sovjetunionen', focusDeS: 'DE', focusSuS: 'SU', focusTip: 'Velg hvilken side slagorden, detaljer og statistikk følger. Begge sider står på kartet.',
    lgDeHead: 'Tysk side (blått rektangel)', lgSuHead: 'Sovjetisk side (rød ruter)', lgSuFront: 'Front (armégruppenivå)', lgSuArmy: 'Armé', lgSuTank: 'Stridsvognarmé', lgSuTankCorps: 'Stridsvogn- eller mekanisert korps', lgSuDiv: 'Skytterdivisjon', lgVvs: 'Luftarmé (VVS, fiolett ramme)', lgDim: 'Blek = siden uten fokus',
    noWeapSu: 'Ingen materielldata for sovjetiske avdelinger i databasen ennå. De samlede sovjetiske tallene står i seksjonene over.', supports: 'Støtter', supHistAir: 'Armégrupper som ble støttet', tipSupport: (n) => `Luftwaffe – støtter ${n} (skjematisk plassering)`,
    lgSovAtt: 'Sovjetisk angrep · ', lgBlue: 'blå = tysk', lgPocket: 'Lomme / beleiring', lgItal: 'Kursiv/blek', lgDerived: '= avledet plassering',
    about: 'Om dataene',
    aboutIntro: 'Kartet er en tidsavhengig database over østfronten 22.06.1941–08.05.1945, med begge sider: Tyskland og de allierte og Sovjetunionen. Alt er lagret med gyldighetsperioder: navn, sjefer, hvem en avdeling var underlagt, og posisjoner. Appen beregner tilstanden for hver dag. Mellom kjente punkter interpoleres posisjoner og frontlinjer lineært.',
    covIn: (v) => `Dekning i versjon ${v}`, thLevel: 'Nivå', thPeriod: 'Periode', thContent: 'Innhold',
    dataset: (c, src) => `Datasettet: ${c.units} enheter, ${c.subordinations} tilknytninger, ${c.positions} posisjoner, ${c.events} hendelser og ${c.frontlines} frontlinjer. Datakilde: ${src}.`,
    srcApi: (pg) => `live database via API (PostgreSQL${pg ? ' + PostGIS' : ''})`, srcStatic: 'statisk øyeblikksbilde av databasen',
    honesty: 'Presisjon og ærlighet',
    honestyList: '<li><b>Skjematisk</b>: frontlinjer og armé-spor er tegnet gjennom kjente byer og elver (±25–60 km), ikke digitalisert fra Lagekarten ennå.</li><li><b>Sovjetisk side</b>: frontene med sjefer gjennom hele krigen; armeene med tilknytning til front datert dag for dag (valka.cz, bygd på Feskov og Kolťukov; der kilden bare har måned, brukes den 15.) og skjematiske spor gjennom navngitte steder; stridsvogn- og mekaniserte korps 1942–45 plassert ved overordnet armé eller front (vises ikke der kilden ikke sier hvem de hørte under); andre korps og divisjoner bare for 22.06.1941. Deltakerne i slagene er et utvalg av hovedstyrkene på hver side, ikke en full slagorden. Et sovjetisk symbol som ville havnet på aksens side av den skjematiske frontlinjen, flyttes rett over den.</li><li><b>Avledet</b>: avdelinger uten egen posisjon plasseres ved den overordnede (blek og kursiv på kartet).</li><li><b>Mal</b>: nivåene under regiment for IR 135 og «typisk struktur» bygger på standard krigsorganisasjon (KStN), ikke på dokumentasjon av den enkelte avdeling.</li><li>Tapstall er bare tatt med der de er mye sitert, og alltid med kildeforbehold.</li><li><b>Våpen og materiell</b>: <i>faktisk beholdning</i> (stridsvogner per panserdivisjon 22.06.1941) vises adskilt fra <i>autorisert oppsett</i> (KStN), som er det divisjonen skulle ha. Divisjoner fra senere bølger har bare et typisk oppsett, som er en tilnærming.</li><li><b>Slag og trefninger</b>: trefningene er plassert under sitt slag eller sin operasjon. Styrke og tap står per side med kilde for hvert tall. Der kildene spriker, vises flere tall, og tall fra infobokser uten navngitt forfatter er merket slik.</li>',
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
      regiment: 'Regiment', battalion: 'Bataljon / avdeling', company: 'Kompani / batteri', platoon: 'Tropp (Zug)', squad: 'Lag (Gruppe)', equipment: 'Våpen og materiell', battle: 'Slag', stats: 'Samlet statistikk', air: 'Flyvåpen', armour: 'Panser og våpen', su_front: 'Sovjetiske fronter', su_army: 'Sovjetiske armeer', su_corps: 'Sovjetiske stridsvognkorps', su_oob: 'Sovjetisk slagorden 1941' },
    echSel: { army_group: 'Armégruppe', army: 'Armé', corps: 'Korps', division: 'Divisjon', regiment: 'Regiment', battalion: 'Bataljon', company: 'Kompani', squad: 'Lag' },
    type: { infantry: 'Infanteri', motorized: 'Motorisert', armour: 'Panser', mountain: 'Bergjegere', light: 'Lett infanteri', security: 'Sikring',
      cavalry: 'Kavaleri', artillery: 'Artilleri', recon: 'Oppklaring', antitank: 'Panservern', engineer: 'Ingeniør', signal: 'Samband', hq: 'Stab', air: 'Flyvåpen', airborne: 'Luftbåren' },
    status: { attack: 'Angrep', defend: 'Forsvar', retreat: 'Tilbaketrekning', encircled: 'Omringet', destroyed: 'Ødelagt', reserve: 'Reserve' },
    mode: { known: 'Kjent posisjon', interpolated: 'Interpolert', held: 'Siste kjente', centroid: 'Avledet (tyngdepunkt)', derived: 'Avledet (overordnet)', support: 'Ved armégruppen den støttet (skjematisk)', snapped: 'Flyttet over frontlinjen (skjematisk)' },
    conf: { high: 'Høy sikkerhet', medium: 'Middels sikkerhet', low: 'Lav sikkerhet', template: 'Mal (typisk struktur)' },
    nation: { DE: 'Tyskland', RO: 'Romania', HU: 'Ungarn', IT: 'Italia', SK: 'Slovakia', SU: 'Sovjetunionen' },
    kind: { operation: 'Operasjon', battle: 'Slag', encirclement: 'Omringning', siege: 'Beleiring', offensive: 'Offensiv', uprising: 'Oppstand', surrender: 'Kapitulasjon', engagement: 'Trefning' },

    // v0.6: panser per type, flyvåpen, våpenkatalog
    stc: { lw_fighter: 'Jagere (Bf 109, Fw 190)', lw_ground: 'Stuka og slagfly (Ju 87, Hs 129, Fw 190 F)', lw_bomber: 'Bombefly (He 111, Ju 88, Do 17)', lw_recon: 'Oppklaring (Fw 189, Hs 126, Ju 88 D)', lw_other: 'Kystfly',
      de_light: 'Lette (Pz I, II, 35(t), 38(t))', de_pz3: 'Panzer III', de_pz4: 'Panzer IV', de_panther: 'Panther', de_tiger: 'Tiger I/II',
      de_ag: 'Stormkanoner (StuG, StuH)', de_td: 'Panserjagere', de_other: 'Befalsvogner og annet',
      su_light: 'Lette stridsvogner', su_medium: 'Middels stridsvogner (T-34)', su_heavy: 'Tunge stridsvogner (KV, IS)', su_spg: 'Selvdrevet skyts',
      lw_heavy: 'Tunge jagere og nattjagere (Bf 110, Ju 88 C)', lw_night: 'Nattslagfly (Go 145, Ar 66, Ju 87)', lw_transport: 'Transport (Ju 52)',
      su_air_fighter: 'Jagere (Jak, La, MiG, Airacobra)', su_air_ground: 'Slagfly (Il-2)', su_air_bomber: 'Bombefly (Pe-2, Tu-2, Il-4, Boston)',
      su_air_recon: 'Oppklaring', su_air_other: 'Andre (ikke spesifisert i kilden)', su_air_all: 'Alle fly ved fronten' },
    sDeDoc: 'Tyskland – tyske rapporter', sAxisSov: 'Aksen – sovjetisk offisielt anslag', sLw: 'Luftwaffe i øst', sVvs: 'Sovjetisk flyvåpen ved fronten (alle typer)', sSuOff: 'Sovjetiske offisielle tall',
    cArmour: 'Panser per type', cArmourCap: 'Tyske stridsvogner og stormkanoner i øst på seks rapportdatoer, og sovjetiske stridsvogner og selvdrevet skyts ved fronten per klasse. Tallene er beholdningen på rapportdatoen; de nyeste typene kommer mot slutten av krigen. Klikk en rad for å gå til datoen, eller et navn for å lese om våpenet.',
    cArmDe: 'Tyskland (øst)', cArmSu: 'Sovjetunionen (ved fronten)',
    cAirTitle: 'Flyvåpen', cAirCap: 'Fly i øst, holdt adskilt fra landstyrkene og merket fiolett, som på kartet. Heltrukne linjer er summen av typene nedenfor: Luftwaffe fra tyske styrkeoppgaver (Price, Luftwaffe Data Book), sovjetisk flyvåpen fra Dejstvujusjtsjaja armija, begge med oppklarings-, transport- og andre fly. Stiplede linjer er sovjetiske offisielle tall (Meltjukhov for juni 1941, deretter Store sovjetiske encyclopedi), som teller langt færre sovjetiske fly.',
    cAirTypes: 'Fly per type', cAirTypesCap: 'Beholdning på hver rapportdato. Luftwaffe gikk fra bombefly i 1941 til slagfly i 1944–45; det sovjetiske flyvåpenet ble fem ganger større. Hvert panel har egen skala. Klikk på en rad for å gå til datoen, eller på et navn for å lese om et typisk fly.', cAirLw: 'Luftwaffe i øst', cAirSu: 'Sovjetisk flyvåpen ved fronten',
    airRatio: (r) => `Forhold sovjetisk : Luftwaffe ${r} : 1`,
    verTip: (a, d) => `Appversjon ${a} · dataversjon ${d}`, verAbout: (a, d) => `Versjon ${a} (data ${d}).`,
    cCat: 'Våpen og materiell', cCatCap: 'Stridsvogner, kanoner, håndvåpen og fly på begge sider, med året de ble tatt i bruk. Navnene lenker til en artikkel om våpenet. Typer som ikke var i tjeneste på valgt dato er nedtonet.',
    catAll: 'Begge sider', catDe: 'Tyske', catSu: 'Sovjetiske', catKind: 'Kategori', catAllKinds: 'Alle kategorier',
    catInService: (d, de, su) => `I tjeneste ${d}: ${de} tyske og ${su} sovjetiske typer i katalogen.`,
    catNew: 'nytt dette året', catNotYet: (y) => `fra ${y}`, catYear: (y) => `i tjeneste fra ${y}`, catCal: (c) => `${c} mm`,
    rowTotal: (n) => `${n} totalt`, tipSeg: (k, n, d) => `${k}: ${n} (${d})`, armCurrent: 'nærmeste rapport på eller før valgt dag',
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
    cEq: 'Materiell', cEqCap: 'Stridsvogner og kanoner på østfronten. Heltrukket linje: tyske rapporter (Jentz; Generalinspekteur der Panzertruppen; Panzerlage 1944–45). Stiplet: det sovjetiske offisielle anslaget over aksemaktene (Store sovjetiske encyclopedi), som er høyere enn tyske kilder. Juni 1941: Meltjukhov (de vestlige militærdistriktene). Fly står under Flyvåpen lenger ned.',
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
