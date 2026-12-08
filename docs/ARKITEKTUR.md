# Arkitektur

```
 Nettleser ──► nginx (web, :8080) ──► /            statiske filer (Vite-bygg)
                    │
                    └──────────────► /api/*        FastAPI (api, :8000) ──► PostgreSQL 16 + PostGIS 3.4 (db, :5432)
                                                                         ▲
                                     QGIS / psql / BI ───────────────────┘  (GIS-visninger gis_*)
```

## Komponenter

| Del | Teknologi | Ansvar |
|---|---|---|
| `db` | PostgreSQL 16 + PostGIS 3.4 (`postgis/postgis:16-3.4`) | Tidsavhengig modell med `daterange` og eksklusjonsbegrensninger (btree_gist), som hindrer to overordnede samme dag |
| `api` | Python 3.12, FastAPI, psycopg 3 | Dagstilstand, interpolasjon, detaljer, søk, import/eksport, migrasjoner |
| `web` | Vite, d3-geo/d3-zoom, topojson, milsymbol | Kart, tidslinje, slagorden, detaljpaneler. Fungerer mot API eller mot statisk øyeblikksbilde |
| `data/build` | Python | Kildemoduler som bygger det kanoniske datasettet med validering |

## API (utdrag – se /api/docs)

| Endepunkt | Innhold |
|---|---|
| `GET /api/state?date=1941-06-22` | Aktive enheter med navn, overordnet, sjef og posisjon den dagen (kjent, interpolert eller holdt). Inkluderer aktive hendelser |
| `GET /api/frontline?date=…` | Frontlinje før og etter dagen og andelen `t`. Klienten morfer linjen |
| `GET /api/units/{id}` | Navnehistorikk, sjefer, tilknytning over tid, underavdelinger, posisjoner, hendelser, kilder |
| `GET /api/events`, `GET /api/events/{id}` | Hendelser med faser (piler/lommer som GeoJSON-koordinater), deltakere og kilder |
| `GET /api/search?q=` | Søk i enhets- og hendelsesnavn over hele perioden |
| `GET /api/export` | Hele datasettet i kanonisk JSON (sikkerhetskopi, statisk bygg) |
| `POST /api/import?mode=merge\|replace` | Import av kanonisk JSON. Krever headeren `X-Admin-Token` |
| `GET /api/templates` | KStN-maler for nivåer uten egne data |
| `GET /api/equipment?date=…` | Gjeldende materiell per avdeling: faktisk (siste rapport, høyst 30 dager gammel) og autorisert oppsett med avvik |
| `GET /api/equipment/types` | Materielltyper med kategori, kaliber og beskrivelse |
| `GET /api/stats` | Samlet styrke (personell, stridsvogner, kanoner, fly) og tap for hele østfronten, med kildene som brukes |

## Tidslogikk (identisk i `api/app/temporal.py` og `web/src/data/temporal.js`)

1. En enhet er **aktiv** på en dag hvis den har et gyldig navn (`unit_name.valid @> dag`).
2. **Overordnet** er tilknytningen som gjelder den dagen (`subordination.valid @> dag`).
3. **Posisjon**: lineær interpolasjon mellom nærmeste kjente punkt før og etter. Etter siste punkt holdes posisjonen (eventuelt bare i `hold_days` dager).
4. **Avledet posisjon** beregnes i klienten:
   - Uten egen posisjon brukes tyngdepunktet av underavdelingene.
   - Hvis det heller ikke finnes, plasseres enheten i en rekke ved den overordnede.
   - Avledede plasseringer tegnes blekt og i kursiv.
5. **Frontlinjer** samples på nytt til 160 punkter og morfes lineært mellom nøkkeldatoer. Segment 0 er nordfronten og segment 1 hovedfronten. Ekstra segmenter (lommer, brohoder) vises uten morfing.

## Drift

- `make up`, `make logs`, `make backup` / `make restore FILE=…` (pg_dump), `make export` (JSON).
- Migrasjoner kjøres automatisk ved oppstart (`AUTO_MIGRATE=1`). Filer med `-- requires: postgis` hoppes over hvis utvidelsen mangler. Da fungerer også ren PostgreSQL, uten de romlige visningene.
- Sikkerhet: skrivetilgang bare via `POST /api/import` med `ADMIN_TOKEN`. Lesing er åpen. Sett `CORS_ORIGINS` ved offentlig drift, og legg TLS foran (f.eks. Caddy/Traefik).
- Ytelse: `/api/state` bruker indekser på `(unit_id, day)` og GiST på perioder. Med titusener av enheter bør `DISTINCT ON` byttes med `LATERAL`-oppslag per enhet og mellomlagring per dag. Dataene er uforanderlige per dato og egner seg for cache.

## Statisk modus

`npm run build:static` kopierer seed-filen (eller en `/api/export`-fil: `node scripts/make-snapshot.mjs fil.json`) til `data/snapshot.json` og bygger en frittstående side. Den publiserte demoversjonen bruker denne modusen.
