# Fylle databasen

Alle veier fører til det kanoniske JSON-formatet (se DATAMODELL.md) eller til spesialimportene nedenfor. Alt importeres med `merge`, slik at eksisterende data oppdateres per enhet og per hendelse. Hver kjøring logges i `ingest_run`.

## 1. Kildemodulene (anbefalt for kuraterte data)

Rediger filene i `data/build/` (slagorden, armeer, hendelser, frontlinjer) og bygg på nytt:

```bash
python3 data/build/build_seed.py          # validerer: kilder, perioder, sykluser, koordinater
docker compose exec api python -m app.cli load /srv/data/seed/barbarossa_seed.json   # eller POST /api/import
```

**Engelske tekster.** Oversettelsene ligger i `data/build/i18n_en.py`, med nøkler etter id. `build_seed.py` stopper med feil hvis et slag, en fase, en skjebne eller en kildemerknad mangler engelsk tekst. Nye data må derfor få en engelsk versjon samtidig. I JSON-formatet ligger de engelske tekstene som `<felt>_en` ved siden av de norske.

**Slag, trefninger og detaljer.** `data/build/engagements.py` inneholder trefningene (med overordnet slag) og koblingene `PARENTS` for eksisterende hendelser. `data/build/battle_details.py` har sjefer, styrker og tap og forløp dag for dag. Alle tekster er par av (norsk, engelsk). Hvert tall må ha en kilde fra kilderegisteret. `build_seed.py` stopper ved manglende oversettelse, ukjent kilde, sykler i hierarkiet eller koordinater utenfor kartet. Den advarer når en trefning eller et forløpspunkt ligger langt utenfor slagets periode.

**Kontrollerte områder.** `FRONT_AREAS` i `data/build/geo.py` sier hvem som holdt lommer, brohoder og halvøyer på hver nøkkeldato for frontlinjen. Ringene lukkes gjennom sjøen; bare landdelen vises. `build_seed.py` kontrollerer side, koordinater og at `from`/`until` ligger innenfor perioden til neste nøkkeldato. `web/scripts/test-temporal.mjs` sjekker et sett byer på kjente datoer (for eksempel at Kurland er tysk og Riga sovjetisk i januar 1945).

**Samlet statistikk.** `data/build/front_stats.py` har personell per side (Glantz & House, tabell C), materiell (Meltjukhov for 22.06.1941, deretter Store sovjetiske encyclopedi) og tap (Krivosjejev per kvartal, Overmans per år). Hver rad har dato, side, kategori, verdi, kilde og om tallet er et anslag. `build_seed.py` stopper ved ukjent kilde, side eller kategori, datoer utenfor 1941–45, dubletter og overlappende tapsperioder. Ved `merge` erstattes alle radene fra kildene som finnes i filen.

**Sovjetisk side.** `data/build/soviet.py` har Stavka, frontene (`FRONTS`, med navn og sjefer over tid), stedsregisteret (`PLACES`) og kildene. `data/build/soviet_armies.py` har armeene og luftarmeene som korte tekstfelt: `life` (perioder armeen fantes), `rename` (dato, art og nummer, f.eks. `1943-04-16 ga 8`), `fronts` (dato og front; `stavka` for reserve), `track` (dato, sted eller lon,lat og status a/d/r/e/x/R) og `cmds`. `data/build/soviet_oob.py` har slagordenen 22.06.1941 (armé/front → korps → divisjon) med korpsenes posisjoner. Byggeskriptet varsler når en armé knyttes til en front på en dato fronten ikke fantes.

**Daterte tilknytninger og korps (v0.8).** `data/build/soviet_subs_valka.txt` og `soviet_corps_valka.txt` er rådata avskrevet fra valka.cz («Nadřízené velitelství»): én blokk per kildeside (`@ id tNNNN`), deretter linjer `DD.MM.ÅÅÅÅ-DD.MM.ÅÅÅÅ kommando`. Dager kilden bare oppgir med måned står som 15. Korpsfilen har i tillegg sjefer (`!`), opprettet/oppløst (`=`), omdannet til (`> gtc 2`) og egne tidfestinger (`~`, lav sikkerhet). Kommentarlinjer (`#`) forklarer hvor vi har rettet trykkfeil eller valgt bort en periode. `soviet_subs.py` oversetter kommandonavnene til frontlinjene etter dato (Stavka, militærdistrikter og reservefronter → `stavka`; grupper under en front → fronten) og fletter kildens perioder med armeens egne; `soviet_corps.py` gjør det samme for korpsene og slår opp armeene etter art, nummer og dato. Nye armeer eller korps legges til ved å skrive av kildesiden i samme format. `soviet_battles.py` har de sovjetiske deltakerne per slag og trefning; byggeskriptet varsler om ukjente enheter og enheter som ikke fantes i slagets periode.

**Panser, flyvåpen og våpenkatalog.** `data/build/arsenal.py` har luftflåtene (`LW_UNITS`, med navn og sjefer over tid), hvilken armégruppe de støttet (`SUPPORT`), flybeholdningen per luftflåte 21.06.1941 (`LF_1941`), Luftwaffe i øst per type (`LW_PRICE`) og sovjetisk flyvåpen per type (`SU_AIR`), tysk panser per type på rapportdatoer (Jentz 1941, RH 10/62 1943, Panzerlage 1944–45), sovjetisk panser per klasse og våpenkatalogen (`CATALOG`: id, side, kategori, år, navn, originalnavn, kaliber, lenke og beskrivelse på begge språk). `EXISTING` legger år og lenke til de eldre typene. `build_seed.py` stopper ved manglende lenke eller oversettelse, ukjent kategori og negative tall.

## 2. Posisjoner fra regneark (CSV)

```csv
unit,date,lon,lat,status,precision,hold_days,source,note
pd-7,1941-07-09,30.20,55.19,attack,approx,,barch-rh2-lagekarten,Lagekarte 09.07.1941
```

```bash
python -m app.cli positions-csv posisjoner.csv
```

## 3. Frontlinjer fra QGIS (digitalisering av Lagekarten)

1. Last ned Lagekarte-skannet (BArch Kart RH 2 / germandocsinrussia).
2. Georeferer i QGIS (Georeferencer, minst 6 kontrollpunkter på byer og elveløp, polynomisk 2. grad, EPSG:4326).
3. Tegn frontlinjen som LineString i et nytt lag. Rekkefølge: nordfronten først, deretter hovedfronten fra nord mot sør, til slutt lommer.
4. Eksporter som GeoJSON og importer:

```bash
python -m app.cli frontline-geojson front_1941-07-17.geojson 1941-07-17 --source barch-rh2-lagekarten --precision approx
```

Med PostGIS kan QGIS også koble seg direkte til databasen og vise visningene `gis_*` for kontroll.

## 4. Slagorden fra Tessin / Archivportal

Bestandsbeskrivelsene for RH 20-<nr> inneholder linjer av typen:

```
Juni 1: LVII: 17. Pz., 198, 15 - XXIV: SSW, 3. Pz., 19. Pz. - XXXX: 257, 46
```

En parser for dette formatet hører til i neste versjon (se VEIKART.md). Resultatet blir `subordination`-rader per måned med `confidence=medium` og kilde `tessin` eller `barch-rh20`.

## 5. Wikidata (kandidater, ikke ferdige data)

```bash
python -m app.cli wikidata kandidater.json
```

Kommandoen henter tyske militære enheter med «del av», opprettet og oppløst til en staging-fil. Gå gjennom filen før du konverterer den til kanonisk format, siden Wikidata har varierende kvalitet.

## 6. API

Importen over HTTP er av som standard, fordi serveren kan ligge åpent på internett. Slå den på midlertidig med `IMPORT_ENABLED=1` i `.env` (og `ADMIN_TOKEN` på minst 24 tegn), og av igjen etterpå. Ellers: bruk CLI-en på maskinen, `docker compose exec -T api python -m app.cli load /dev/stdin < endringer.json`.

```bash
curl -X POST "http://localhost:8080/api/import?mode=merge" \
     -H "X-Admin-Token: $ADMIN_TOKEN" -H "Content-Type: application/json" --data @endringer.json
```

## Sikkerhetskopi

```bash
make backup                    # pg_dump til backups/
make export                    # kanonisk JSON (lesbar, versjonerbar i git)
```
