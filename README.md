# Østfronten 1941–1945 – dag for dag

Webapplikasjon og database som viser østfronten fra Operasjon Barbarossa (22.06.1941) til Tysklands kapitulasjon (08.05.1945), med både den tyske og den sovjetiske siden.

- **Kart med tidslinje dag for dag.** Frontlinjer, armeer og korps vises som NATO-symboler (APP-6/MIL-STD-2525). Området Tyskland og de allierte holdt er lett skravert i blått og følger fronten dag for dag, med lommer og brohoder som Stalingrad, Kuban og Kurland. Slag har faseskisser med piler og lommer.
- **Begge sider, fokus på én.** Tyske og allierte styrker vises som blå rektangler, sovjetiske som røde ruter. Valget Tyskland / Sovjetunionen øverst bestemmer hvilken side slagorden, detaljer, tegnforklaring og statistikk følger; den andre siden står blekt på kartet, og et klikk på et blekt symbol bytter fokus. Valget huskes og står i adressen (`#1943-07-05/su`).
- **Sovjetisk side.** Stavka, 25 frontstaber med navnehistorikk og sjefer hele krigen (f.eks. Sørvestfronten → Stalingrad → Don → Sentral → 1. hviterussiske), 77 armélinjer med omdøping til garde, sjokk- og stridsvognarmeer, 13 luftarmeer og full slagorden 22.06.1941 ned til divisjon (vestlige distrikter og Stavkas reservearmeer).
- **Drill-down i slagordenen.** Treet går fra OKH/OKW via armégruppe, armé, korps og divisjon til regiment, bataljon, kompani, tropp og lag.
- **Tidsavhengig datamodell.** Navn, sjefer, underlagt-forhold og posisjoner har gyldighetsperioder. API-et beregner tilstanden for hver dag og interpolerer mellom kjente punkter.
- **Våpen og materiell.** Faktisk beholdning (f.eks. stridsvogner per type) holdes adskilt fra autorisert oppsett (KStN). Alt summeres oppover i kommandokjeden.
- **Kildesporing.** Alle data har sikkerhetsgrad, presisjon og kildehenvisning, med et register over arkivbestander i Tyskland, Østerrike, Romania, USA og Russland.
- **Slag i flere nivåer.** Under fanen «Slag» går man fra operasjon via slag til enkelttrefninger (for eksempel Kursk → Prokhorovka). Hvert stort slag har sjefer og styrker på begge sider, tap med kilde for hvert tall og et klikkbart forløp dag for dag. Trefninger har eget kartmerke (kryssede sverd).
- **Statistikk.** Knappen «Statistikk» øverst viser samlet personell for tyske styrker, Tysklands allierte og Den røde armé, stridsvogner, kanoner og fly på begge sider og tap per dag. Tall for valgt dag står øverst; hver graf kan vises som tabell. Mellom rapporterte datoer interpoleres det lineært, og det står alltid om et tall er rapportert, interpolert eller et anslag.
- **Panser og flyvåpen.** Stridsvogner etter type på tyske rapportdatoer 1941–45 (lette, Panzer III og IV, Panther, Tiger, stormkanoner, panserjagere) og sovjetisk panser per klasse vises som stablede søyler. Flyvåpenet har egen fiolett merket seksjon: fly i øst for begge sider over tid, og stablede søyler per type for Luftwaffe (jagere, slagfly, bombefly, oppklaring, transport …) og sovjetisk flyvåpen på hver rapportdato. Luftflåtene har flybeholdning per klasse 21.06.1941 i detaljpanelet. Luftflåtene vises på kartet med fiolett ramme og «LW»-merke ved armégruppen de støttet, og SS-avdelinger med svart ramme og «SS»-merke.
- **Våpenkatalog.** 124 våpentyper for begge sider, også de siste fra 1944–45 (Tiger II, Jagdpanther, Hetzer, Me 262, Fw 190 F, IS-2, T-34-85, SU-100, Il-10 …), med 46 flytyper. Hvert navn lenker til en side der man kan lese om våpenet. Katalogen viser hva som var i tjeneste på valgt dag.
- **Versjonsnummer.** Appversjonen står ved tittelen øverst (dataversjonen vises når man holder over), og i «Om dataene».
- **Engelsk og norsk.** Engelsk er standardspråk; norsk velges med EN/NO-knappen øverst til høyre (huskes i nettleseren, eller `?lang=nb` i adressen). Tyske avdelingsnavn er originalnavn og vises likt på begge språk.

> **English:** A web app and database showing the Eastern Front day by day from Operation Barbarossa (22 June 1941) to Germany's surrender (8 May 1945), with both the German and the Soviet side and a choice of which side to focus on. Timeline map with NATO symbols, battles with phase sketches, a drill-down order of battle from army group to squad, each division's weapons and tanks (actual holdings kept separate from authorized KStN establishments), and a statistics view of personnel, equipment and losses for the whole front over time. The interface and all data texts are in English by default, with Norwegian as an option. The documentation in this repository is in Norwegian.

## Hurtigstart (Docker)

```bash
./scripts/init-env.sh         # lager .env med tilfeldig passord og ADMIN_TOKEN, og velger PostGIS-image for maskinen
docker compose up -d --build
```

`.env` er ikke med i git, så den må lages på hver maskin. Skriptet velger `postgis/postgis` på x86_64 og `imresamu/postgis` på ARM64 (Raspberry Pi o.l.), fordi det offisielle PostGIS-imaget bare finnes for amd64. 32-bit ARM støttes ikke. Er port 8080 eller 5432 opptatt, endrer du `WEB_PORT` eller `DB_PORT` i `.env`.

| Tjeneste | Adresse |
|---|---|
| Webapp | http://localhost:8080 |
| API-dokumentasjon (OpenAPI) | http://localhost:8080/api/docs |
| PostGIS (QGIS, psql) | localhost:5432 på selve maskinen (bruker/passord fra `.env`; se `DB_BIND`) |

**Publisering på internett:** følg sjekklisten i [docs/SIKKERHET.md](docs/SIKKERHET.md). Den beskriver HTTPS med Caddy eller Cloudflare Tunnel og hva som er sikret i koden.

Ved første oppstart kjører API-et databasemigreringene og laster `data/seed/barbarossa_seed.json` hvis databasen er tom.

## Lokal utvikling uten Docker

```bash
# Database (PostgreSQL ≥ 13; PostGIS valgfritt lokalt)
createdb barbarossa && psql -d barbarossa -c "CREATE EXTENSION btree_gist"
export DATABASE_URL=postgresql://localhost/barbarossa

# API
cd api && pip install -r requirements.txt
python -m app.cli migrate && python -m app.cli load ../data/seed/barbarossa_seed.json --replace
uvicorn app.main:app --reload            # http://localhost:8000/api/docs
pytest -q

# Web
cd web && npm install && npm run dev     # http://localhost:5173 (proxy til API)
npm test                                 # tester tidslogikken
npm run build:static                     # frittstående versjon uten server (dist-static/)
```

Webappen finner selv ut om API-et er tilgjengelig. Hvis ikke, bruker den `data/snapshot.json` (et øyeblikksbilde av databasen) med nøyaktig samme logikk. Slik kan den statiske versjonen publiseres hvor som helst.

## Struktur

```
api/            FastAPI, loader (JSON/CSV/GeoJSON), CLI, tester
db/migrations/  001_core.sql (PostgreSQL), 002_postgis.sql (romlige kolonner + GIS-visninger), 003_equipment.sql (materiell), 004_i18n.sql (engelske tekstfelt), 005_event_detail.sql (slaghierarki, sjefer, tall, forløp)
data/build/     Kildemoduler: slagorden, armeer, hendelser, trefninger og slagdetaljer, frontlinjer, kilder, materiell, engelske oversettelser
data/seed/      Kanonisk datasett (bygges med data/build/build_seed.py)
web/            Vite-app: kart (d3-geo), symboler (milsymbol), tidslinje, slagorden, paneler, språk (src/i18n.js)
infra/nginx/    Reverse proxy for web + /api
docs/           Arkitektur, datamodell, kilder, import, sikkerhet, veikart
```

## Datastatus (v0.8.0)

| Nivå | Dekning |
|---|---|
| Armégrupper og armeer | Hele perioden 1941–45: navnehistorikk, sjefer, tilknytning og skjematiske spor |
| Korps | Slagorden 22.06.1941; panserkorpsene er sporet gjennom 1941 |
| Divisjoner | Full slagorden 22.06.1941 (139 divisjoner, også rumenske; 144 med senere allierte kontingenter); utvalgte panserdivisjoner til høsten 1941 |
| Regimenter | Regimentsnumre for 36 divisjoner + 7. Panzer-Division |
| Kompani → lag | Demonstrert for IR 135 (45. ID, Brest) som KStN-mal |
| Hendelser | 59 slag og operasjoner 1941–45 med beskrivelse, utfall og deltakere på begge sider; 42 faseskisser fordelt på 28 av dem. 35 trefninger lagt under sine slag. 19 store slag har sjefer, styrker og tap per side (med kilde per tall) og forløp dag for dag |
| Frontlinjer | 32 nøkkeldatoer, skjematiske og interpolert dag for dag |
| Våpen og materiell | **Faktisk:** stridsvogner etter type, panserbiler og selvdrevet skyts for 17 panserdivisjoner 22.06.1941. **Autorisert (KStN):** personell, artilleri, infanteriskyts, panservern, bombekastere, MG, kjøretøy og hestespann for infanteri- og panserdivisjoner, med avvik per divisjon. Summeres automatisk for korps, armeer og armégrupper |
| Samlet statistikk | Personell per side på 26 datoer 1941–45 (Glantz & House, tabell C). Stridsvogner/stormkanoner, kanoner/bombekastere og kampfly for aksemaktene og Sovjetunionen på 7 datoer (Meltjukhov; Store sovjetiske encyclopedi). Sovjetiske tap per kvartal (Krivosjejev) og tyske døde per år (Overmans) |
| Panser og fly | Tysk panser i øst per type på 6 datoer (Jentz; Generalinspekteur der Panzertruppen RH 10/62; Panzerlage 1944–45) og sovjetisk panser per klasse på 7 datoer. Luftwaffe i øst per type på 5 datoer (Price, Luftwaffe Data Book) og sovjetisk flyvåpen ved fronten per type på 7 datoer (Dejstvujusjtsjaja armija). Flybeholdning per luftflåte 21.06.1941 (Price, Generalquartiermeister). Luftflåtene 1, 2, 4 og 6 og Luftwaffenkommando Ost med navn, sjefer og hvilken armégruppe de støttet |
| Sovjetiske fronter | Alle 25 frontstaber 1941–45 med navnehistorikk og sjefer (Wikipedia; russisk frontliste) |
| Sovjetiske armeer | 77 armélinjer (armeer, sjokk-, garde- og stridsvognarmeer, Kystarmeen) og 13 luftarmeer: levetid, omdøping, skjematiske spor og utvalgte sjefer. Fronttilknytningen er datert dag for dag fra valka.cz (Feskov; Kolťukov), med rådata i `data/build/soviet_subs_valka.txt` |
| Sovjetiske stridsvognkorps | 38 korpslinjer 1942–45 (stridsvogn-, mekaniserte og gardekorps) med opprettelse, gardeomdøping, sjefer og overordnet armé/front over tid (valka.cz; Feskov; Drogovoz). Plasseringen avledes fra overordnet; perioder uten kjent overordnet vises ikke |
| Deltakere i slag | Begge sider for alle 59 slag og 35 trefninger: tyske/allierte og sovjetiske fronter, armeer og korps, markert på kartet når slaget er valgt |
| Sovjetisk slagorden 1941 | 22.06.1941: 74 korps og 222 divisjoner/brigader i de vestlige militærdistriktene og Stavkas reservearmeer |
| Våpenkatalog | 124 typer (81 tyske, 43 sovjetiske; 46 fly) med kaliber, første år i tjeneste og lenke |
| Språk | Alle tekster i grensesnittet og datainnholdet (slag, faser, skjebner, materiell, kilder, bynavn) finnes på engelsk og norsk |

Neste trinn er beskrevet i [docs/VEIKART.md](docs/VEIKART.md). Arbeidsflyten for å fylle databasen fra arkivene står i [docs/IMPORT.md](docs/IMPORT.md) og [docs/KILDER.md](docs/KILDER.md).

## Viktig om presisjon

Posisjoner og frontlinjer i v0.1 er **skjematiske** (±25–60 km). De er tegnet gjennom kjente byer og elver og ikke digitalisert fra OKH-ens Lagekarten ennå. Appen markerer hva som er kjent, interpolert, avledet eller mal. Tapstall er bare tatt med der de er mye sitert, og alltid med kildeforbehold.

## Lisenser for tredjepartsdata

Grunnkartet er fra Natural Earth (public domain). Symbolene lages med milsymbol (MIT). Sekundærkildene er listet i kilderegisteret med URL.
