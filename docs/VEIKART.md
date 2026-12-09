# Veikart

## Ferdig
- [x] v0.1 – kart, tidslinje, slagorden 22.06.1941, 59 slag, skjematiske frontlinjer, Docker-oppsett.
- [x] v0.2 – våpen og materiell per divisjon (faktiske stridsvogntall og KStN-oppsett), summert oppover.
- [x] v0.3 – engelsk som standardspråk med norsk som valg, i grensesnitt, API og datainnhold.
- [x] v0.4 – slag i flere nivåer: 35 trefninger, sjefer, styrker og tap med kilde per tall, og forløp dag for dag for 19 store slag.
- [x] v0.8 – sovjetisk side, steg 2: daterte fronttilknytninger dag for dag for alle 77 armélinjer (valka.cz, bygd på Feskov og Kolťukov), 38 stridsvogn- og mekaniserte korpslinjer 1942–45 med gardeomdøping, sjefer og overordnet armé/front, og sovjetiske deltakere i alle slag og trefninger (begge sider markert på kartet når et slag er valgt). Rettet: 63. armé ble 1. og så 3. gardearmé; den nye 1. gardearmé (fra 4. reservearmé) er egen linje.
- [x] v0.7 – sovjetisk side: Stavka, 25 frontstaber med sjefer, 77 armélinjer og 13 luftarmeer 1941–45 med skjematiske spor, full slagorden 22.06.1941 ned til divisjon. Begge sider på kartet med fokusvalg (slagorden, detaljer og statistikk følger valgt side; den andre siden blek).
- [x] v0.6.1 – fly per type for begge sider: Luftwaffe i øst på 5 datoer (Price) og sovjetisk flyvåpen ved fronten på 7 datoer, flybeholdning per luftflåte 21.06.1941, 25 nye flytyper i katalogen og synlig versjonsnummer.
- [x] v0.6 – stridsvogner etter type på tyske rapportdatoer (Panther, Tiger, stormkanoner, panserjagere) og sovjetisk panser per klasse; Luftwaffe med luftflåtene på kartet (fiolett, «LW») og egen statistikk mot sovjetisk flyvåpen; SS-avdelinger merket med svart ramme og «SS»; våpenkatalog med 99 typer for begge sider (124 fra v0.6.1) til 1945 med lenker til Wikipedia.
- [x] v0.5.2 – sikkerhetsgjennomgang før publisering på internett (CSP, rate limiting, import av som standard, herdet Docker-oppsett).
- [x] v0.5.1 – skravering av området Tyskland og de allierte holdt, avledet av frontlinjen, med 40 lommer, brohoder og halvøyer.
- [x] v0.5 – statistikkvisning: personell (26 datoer), stridsvogner, kanoner og fly (7 datoer) og tap per dag for hele fronten, med verdier for valgt dag og våpentypene i databasen.

## Neste – tysk side, bredere dekning
- [ ] **Tessin-parser**: månedlig underlagt-forhold for alle korps og divisjoner 1941–45 fra Tessin og Archivportal-beskrivelsene (RH 20/21).
- [ ] **Slagorden på nøkkeldatoer** ned til divisjon: 28.06.1942 (Blau), 19.11.1942 (Uranus), 05.07.1943 (Zitadelle), 22.06.1944 (Bagration), 12.01.1945 (Weichsel–Oder), 16.04.1945 (Berlin).
- [ ] **Lagekarten-digitalisering**: ukentlige frontlinjer (ca. 200 kart) erstatter de skjematiske. Presisjon `approx`.
- [ ] Regimenter for alle divisjoner 1941 (Niehorster/Tessin) og fullt oppsett for panserdivisjonene.
- [ ] Sidehenvisninger til DRZW og arkivsignaturer per hendelse.
- [ ] Styrkemeldinger (Zustandsberichte): faktisk personell, artilleri, kjøretøy og stridsvogner per divisjon og måned (strength_report).
- [ ] KStN-oppsett for motoriserte divisjoner, bergjeger-, lette, sikrings-, kavaleri- og SS-divisjoner samt divisjoner av senere bølger.
- [ ] Stridsvognstatus per måned 1941–45 (Generalinspekteur der Panzertruppen), inkludert Sturmgeschütz-avdelinger og Tiger-bataljoner.
- [ ] Tap og påfyll per divisjon (materiell).
- [ ] Statistikk: månedlige tyske tap (OKH-meldinger), tysk materiell på østfronten per måned (Generalinspekteur der Panzertruppen; i dag 6 rapportdatoer), Luftwaffe-styrkemeldinger for 1942–43 (Generalquartiermeister) og kontroll av tabell C mot boken.
- [ ] Fliegerkorps og Fliegerdivisionen under luftflåtene, og faktisk baseområde i stedet for skjematisk plassering ved armégruppen.
- [ ] Flere trefninger og detaljer for de resterende slagene (Uman, Demjansk, Rzjev, Blau, Kaukasus, Krim, Kurland m.fl.), og sidehenvisninger til DRZW/Glantz i stedet for Wikipedia der det er mulig.

## v0.9 – sovjetisk side, neste steg
- [ ] Kontroll av tilknytningene mot Boevoj sostav Sovetskoj armii (1. i hver måned) der kilden bare har månedsdatoer, og egne korps-tidfestinger (merket «egen vurdering») erstattet med kilde.
- [ ] Sjefer for alle armeer (i dag bare de godt kjente) og for frontene på datonivå.
- [ ] Geværkorps, gardegeværkorps og kavalerikorps 1942–45; utvalgte divisjoner (gardedivisjonene ved Stalingrad, Kursk og Berlin).
- [ ] Armeer som mangler: 1. gardearmé (1. formasjon 1942), 1. stridsvognarmé (1942), 21. armé (2. formasjon 1943–45), 63. armé (2. formasjon 1943–44), reservearmeene.
- [ ] Posisjoner fra Pamjat naroda / TsAMO-operasjonskart, også for korpsene (i dag avledet fra overordnet).

## v1.0 – verktøy
- [ ] Redigeringsgrensesnitt med innlogging og godkjenningsflyt (forslag → kontroll → publisert).
- [ ] Versjonering og «hvem endret hva» per rad.
- [ ] Engelsk og tysk grensesnitt.
- [ ] Luftwaffe (Luftflotten, Fliegerkorps) og Kriegsmarine i Østersjøen og Svartehavet.
- [ ] Eksport av kartutsnitt og animasjon (video) for en valgt periode.
