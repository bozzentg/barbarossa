# Datamodell

Alle gyldighetsperioder er halvåpne: `[fra, til)`. `til` er første dag det **ikke** lenger gjelder.

## Tabeller

| Tabell | Nøkkelfelt | Merknad |
|---|---|---|
| `unit` | `id`, `nation`, `branch`, `echelon`, `unit_type`, `confidence`, `is_template`, `archive_ref`, `fate` | Én stab/avdeling med kontinuitet. `echelon` ∈ command, army_group, army, corps, division, brigade, regiment, battalion, company, platoon, squad |
| `unit_name` | `unit_id`, `valid`, `name`, `short_name` | Navn og **aktive perioder**. Ingen overlapp (eksklusjonsbegrensning). Eksempel: `hgr-don` heter Don → Süd → Nordukraine → A → Mitte |
| `unit_commander` | `unit_id`, `valid`, `name` | Sjefer over tid |
| `subordination` | `unit_id`, `parent_id`, `valid`, `kind`, `confidence`, `source_id` | Én overordnet per dag (eksklusjonsbegrensning) |
| `position` | `unit_id`, `day`, `lon`, `lat`, `status`, `precision`, `hold_days`, `source_id` | Glisne kjente punkter. `status` ∈ attack, defend, retreat, encircled, destroyed, reserve. `precision` ∈ exact, approx, schematic |
| `event` | `id`, `kind`, `importance`, `start_day`, `end_day`, `lon`, `lat`, `parent_id`, tekstfelt | Slag, operasjoner og trefninger (`kind` = engagement). `parent_id` gir hierarkiet operasjon → slag → trefning (migrering 005). Navn på norsk, engelsk, tysk og russisk |
| `event_phase` | `event_id`, `seq`, `day`, `title`, `body`, `arrows` (jsonb), `areas` (jsonb) | Skisser: piler `{side:'de'\|'su', coords:[[lon,lat],…]}`, områder `{kind:'pocket'\|'siege', coords:[…]}` |
| `event_commander` | `event_id`, `side` ∈ axis, soviet, `name`, `role`, `role_en` | Sjefer per side i slaget |
| `event_figure` | `event_id`, `side`, `kind` ∈ strength, losses, `body`, `body_en`, `source_id` | Styrke og tap som tekst, med kilde **per tall**. Tekst fordi kildene ofte oppgir spenn og forbehold |
| `event_chronology` | `event_id`, `day`, `body`, `body_en`, `lon`, `lat` | Forløp dag for dag. Punkter med sted nummereres på kartet |
| `event_participant` | `event_id`, `unit_id`, `side`, `role` | Deltakende avdelinger |
| `frontline` | `day`, `segments` (jsonb), `precision` | Nøkkeldatoer for frontlinjen. `areas` (migrering 007) angir hvem som holdt lommer, brohoder og halvøyer: `[{"side": "axis"|"su", "coords": ring, "name", "name_en", "from"?, "until"?}]` |
| `source`, `unit_source`, `event_source` | | Kilderegister. `role` ∈ used (brukt), pointer (arkivbestand til verifisering), reference (litteratur) |
| `city`, `dataset_meta`, `ingest_run` | | Byer, metadata (inkl. dekning) og importlogg |

| `equipment_type` | `id`, `category`, `name`, `name_de`, `caliber_mm`, `description`, `side` ∈ de, su, `service_from`, `url` | Materielltyper for begge sider (Pz 38(t), Panther, Tiger II, Hetzer, T-34-85, IS-2, Bf 109 …). Id-er som begynner med `cls_` er flyklasser fra styrkeoppgaver som ikke skiller på type (for eksempel tomotors bombefly); de vises ikke i våpenkatalogen. `service_from` er første år i tjeneste; `url` lenker til en side om våpenet (bare http/https, migrering 008) |
| `establishment`, `establishment_item` | `basis` ∈ authorized, typical | Krigsorganisasjon (KStN) per divisjonstype med antall per type |
| `unit_establishment` | `unit_id`, `establishment_id`, `valid`, `confidence`, `overrides` (jsonb) | Hvilket oppsett en avdeling fulgte, med avvik, f.eks. `{"lmg": 441}` |
| `strength_report`, `strength_item` | `unit_id`, `day`, `source_id`; `quantity`, `operational` | **Faktisk** beholdning på en dato (f.eks. fra Zustandsberichte). Vises som gjeldende i 30 dager |
| `front_strength` | `day`, `side` ∈ de, axis_allies, axis, su, lw; `category`; `value`, `approx`, `source_id`, `note`/`note_en` | Samlet styrke for hele østfronten på rapporterte datoer (migrering 006). Unik per dato, side, kategori og kilde. Kategoriene er personnel, tanks, guns, aircraft og fra migrering 008 også oppdelinger: `de_light`, `de_pz3`, `de_pz4`, `de_panther`, `de_tiger`, `de_ag`, `de_td`, `de_other` (tysk panser), `su_light`, `su_medium`, `su_heavy`, `su_spg` (sovjetisk panser) `lw_fighter`, `lw_heavy`, `lw_ground`, `lw_night`, `lw_bomber`, `lw_recon`, `lw_transport`, `lw_other` (Luftwaffe per type) og `su_air_fighter`, `su_air_ground`, `su_air_bomber`, `su_air_recon`, `su_air_other`, `su_air_all` (sovjetisk flyvåpen ved fronten per type og totalt). `lw` er Luftwaffe i øst |
| `air_support` | `unit_id`, `supported_id`, `valid`, `source_id` | Hvilken armégruppe en luftflåte støttet i en periode (migrering 008). Én per dag (eksklusjonsbegrensning). Brukes til å plassere luftflåten skjematisk bak armégruppen på kartet |
| `front_losses` | `period` (daterange), `side` ∈ de, su; `kind` ∈ irrecoverable, wounded_sick, dead; `value`, `approx`, `source_id` | Tap per periode (kvartal eller år). Periodene for samme side og type kan ikke overlappe |

**Sovjetisk side.** Sovjetiske avdelinger har `nation` = SU og `branch` = RKKA (luftarmeene VVS). Stavka er rot (`command`), frontene har nivå `army_group`, armeene `army`. En front eller armé som skiftet navn (Kalininfronten → 1. baltiske front, 62. armé → 8. gardearmé) er én avdeling med navnehistorikk; en ny formasjon med samme nummer etter at den første gikk under, er samme avdeling med et hull i navnehistorikken, eller en egen avdeling når staben var en annen (27. armé ble 4. sjokkarmé; ny 27. armé er `su-27a2`). Sjefene står med engelsk translitterasjon og grad på begge språk, slik de tyske står med tyske grader. Stridsvogn- og mekaniserte korps 1942–45 er én avdeling per linje (24. stridsvognkorps → 2. gardestridsvognkorps har id `su-tk-24`; 8. stridsvognkorps → 3. mekaniserte korps → 8. gardemekaniserte korps har `su-tk-8`; korps som begynte som mekaniserte eller gardemekaniserte heter `su-mk-N` og `su-gmk-N`). De har ingen egne posisjoner: klienten plasserer dem ved overordnet armé eller front, og ikke ved Moskva når de står i Stavkas reserve. Deltakere i slag har `side` = `axis` eller `soviet` i `event_participant`. Klienten flytter sovjetiske posisjoner som ligger på aksens side av den skjematiske frontlinjen rett over linjen (posisjonsmodus `snapped`); omringede og knuste avdelinger flyttes ikke.

**Luftwaffe og SS.** Luftflåtene er avdelinger med `branch` = Luftwaffe og `unit_type` = air, underlagt OKL. Waffen-SS-avdelinger har `branch` = Waffen-SS. Kartet, treet og detaljpanelet merker begge (fiolett ramme og «LW», svart ramme og «SS»). Tysk «tanks» i `front_strength` er stridsvogner pluss stormkanoner, uten panserjagere og befalsvogner, slik tyske rapporter teller.

**Området aksen holdt.** Kartet skraverer landet Tyskland og de allierte holdt på hver dag. Det avledes i `web/src/data/control.js`: sovjetisk side er nordfronten (segment 0) og hovedfronten (segment 1), koblet gjennom Østersjøen og lukket mot sør og øst. Aksens område er det tyskkontrollerte og allierte Europa minus Sverige, Sveits og sovjetisk side. `areas` legger til lommer og brohoder (Stalingrad, Kuban, Kurland, Breslau …) og trekker fra sovjetiske lommer og halvøyer (Kyiv-lommen, Krim 1941, Sevastopol, Odessa). `from`/`until` begrenser et område innenfor perioden til neste nøkkeldato. Like skjematisk som frontlinjene; Finland, Romania, Ungarn og de andre allierte er med i samme skravering.

**Samlet statistikk.** `front_strength` og `front_losses` er tall for hele fronten, ikke summer av avdelingene i databasen. Sidene er `de` (tyske styrker i øst), `axis_allies` (Tysklands allierte), `axis` (Tyskland og allierte samlet, brukt for materiell der kildene ikke skiller) og `su` (Den røde armé ved fronten). Appen interpolerer lineært mellom rapporterte datoer og merker alltid om et tall er rapportert, interpolert eller et anslag i kilden (`approx`). Tap vises som gjennomsnitt per dag i perioden. Kildene bruker ulike definisjoner; merknaden per rad forklarer avvik (for eksempel at sovjetiske tall for juni 1941 bare gjelder de vestlige militærdistriktene).

**Faktisk og autorisert holdes adskilt.** Appen viser begge med hvert sitt merke. Summene for korps, armeer og armégrupper bruker «beste anslag»: faktiske tall der de finnes, ellers autorisert oppsett. Antall divisjoner i hver gruppe oppgis.

**Språk.** De opprinnelige tekstfeltene er på norsk. Migrering `004_i18n.sql` legger til engelske søsterfelt med endelsen `_en` (for eksempel `event.summary_en`, `event_phase.title_en`/`body_en`, `unit.fate_en`, `unit_name.name_en`/`short_en`, `source.title_en`/`note_en`, `city.name_en`, `equipment_type.name_en`/`description_en`, `establishment.name_en`/`note_en` og `note_en` på materiellrader). Appen bruker `_en`-feltet når engelsk er valgt og faller tilbake til det norske feltet når det mangler. Tyske avdelingsnavn er originalnavn og har ikke `name_en`; bare allierte avdelinger med norsk navn har engelsk navn.

PostGIS-migreringen legger til `geom`-kolonner (Point 4326) og visningene `gis_frontline`, `gis_event_arrow`, `gis_event_area` og `gis_unit_position`. Disse kan åpnes direkte i QGIS.

## Kanonisk JSON-format (seed, eksport, import)

```json
{
  "meta": {"version": "0.1.0", "coverage": [...]},
  "sources": [{"id": "barch-rh19-ii", "kind": "archive", "role": "pointer", "title": "...", "signature": "RH 19-II", "url": "..."}],
  "units": [{"id": "pd-7", "nation": "DE", "branch": "Heer", "echelon": "division", "type": "armour",
             "names": [{"valid_from": "1941-06-22", "valid_to": "1941-08-25", "name": "7. Panzer-Division", "short": "7. PD"}],
             "commanders": [{"valid_from": "1941-06-22", "valid_to": "1941-08-25", "name": "Hans Frhr. von Funck"}],
             "confidence": "high", "template": false, "sources": ["wiki-oob-barbarossa"]}],
  "subordinations": [{"unit": "pd-7", "parent": "k-xxxix", "valid_from": "1941-06-22", "valid_to": "1941-08-25", "confidence": "high", "source": "..."}],
  "positions": [{"unit": "k-xxxix", "date": "1941-06-24", "lon": 25.28, "lat": 54.69, "status": "attack", "precision": "schematic", "hold_days": null, "source": "..."}],
  "events": [{"id": "kursk", "kind": "battle", "importance": 1, "start": "1943-07-05", "end": "1943-07-16", "lon": 36.2, "lat": 51.7,
              "name_no": "...", "summary": "...", "description": "...", "participants": [{"unit": "aok9", "side": "axis"}],
              "phases": [{"date": "1943-07-05", "title": "...", "text": "...", "arrows": [...], "areas": [...]}], "sources": ["drzw"],
              "parent": null,
              "commanders": [{"side": "soviet", "name": "Konstantin Rokossovskij", "role": "Sentralfronten", "role_en": "Central Front"}],
              "figures": [{"side": "axis", "kind": "strength", "text": "780 900 mann ...", "text_en": "780,900 men ...", "source": "wiki-citadel"}],
              "chronology": [{"date": "1943-07-12", "text": "...", "text_en": "...", "lon": 36.73, "lat": 51.04}]},
             {"id": "prokhorovka-1943", "kind": "engagement", "importance": 3, "parent": "kursk", "...": "..."}],
  "frontlines": [{"date": "1941-06-22", "segments": [[[lon, lat], ...], ...], "precision": "schematic",
                  "areas": [{"side": "axis", "coords": [[lon, lat], ...], "name": "Kurland", "name_en": "Courland", "until": "1945-05-08"}]}],
  "cities": [{"name": "Kyiv", "alt": "Kiev", "lon": 30.52, "lat": 50.45, "rank": 1}],
  "equipment_types": [{"id": "pz38t", "category": "stridsvogn", "name": "Panzer 38(t)", "caliber_mm": 37}],
  "establishments": [{"id": "kstn-id-1w-1941", "basis": "authorized", "valid_from": "1941-06-01", "valid_to": "1942-01-01",
                      "items": [{"equipment": "lefh18", "quantity": 36}]}],
  "unit_establishments": [{"unit": "id-1", "establishment": "kstn-id-1w-1941", "valid_from": "1941-06-22", "valid_to": "1941-07-10",
                           "overrides": {"lmg": 441}, "confidence": "medium"}],
  "strength_reports": [{"unit": "pd-7", "date": "1941-06-22", "basis": "actual", "source": "panzerworld-1941",
                        "items": [{"equipment": "pz38t", "quantity": 167}, {"equipment": "pz4", "quantity": 30}]}],
  "front_strength": [{"date": "1943-07-09", "side": "de", "category": "personnel", "value": 3403000, "approx": false,
                      "source": "glantz-house-table-c", "note": "...", "note_en": "..."}],
  "front_losses": [{"from": "1941-06-22", "to": "1941-09-30", "side": "su", "kind": "irrecoverable", "value": 2129677,
                    "approx": false, "source": "wiki-soviet-casualties", "note": "...", "note_en": "..."}]
}
```

## Konvensjoner for id-er

`hgr-*` armégrupper (stabslinje), `aok*` / `pzgr*` armeer og panserarmeer, `k-<romertall>` korps, `id-N`, `idmot-N`, `pd-N`, `gd-N`, `led-N`, `sd-N`, `kd-N` divisjoner, `ir-N` og `ar-N` regimenter, `ss-*` Waffen-SS. Allierte har prefiks for nasjon: `ro-`, `hu-`, `it-`, `sk-`.

## Sikkerhet og presisjon

- `confidence`: high (to samstemte kilder eller én autoritativ), medium (én sekundærkilde / standardlitteratur), low (motstridende kilder), template (KStN-mal).
- `precision`: exact (koordinat fra kart eller dokument), approx (±5–10 km), schematic (±25–60 km, illustrativ).
