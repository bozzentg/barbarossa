# Kilder og arbeidsflyt mot arkivene

Det komplette kilderegisteret ligger i databasen (`source`) og i `data/build/sources.py`. Webappen viser det under «Om dataene». Her er en praktisk oversikt over hvordan de åpne kildene brukes.

## Tyskland – Bundesarchiv, Abteilung Militärarchiv (Freiburg)

| Bestand | Innhold | Bruk i prosjektet |
|---|---|---|
| **Kart RH 2** (OKH, Lagekarten Ost 1:1 000 000) | Daglige situasjonskart for hele østfronten | Hovedkilde for frontlinjer og avdelingers posisjon dag for dag. Kartene georefereres i QGIS og digitaliseres til GeoJSON (se IMPORT.md) |
| RH 19-I / II / III / V / VI / XV | Armégruppene: KTB, Lagemeldungen, Lagekarten | Underlagt-forhold, operasjonsforløp, hendelser |
| RH 20-<nr>, RH 21-<nr> | Armeer og panserarmeer | Bestandsbeskrivelsene i invenio gjengir Tessins månedlige gliederung (korps → divisjoner). Godt egnet for halvautomatisk innhenting |
| RH 24-<nr> | Armékorps | Korpsenes KTB og kart |
| RH 26 / RH 27 / RH 28 / RS | Infanteri-, panser- og bergjegerdivisjoner / Waffen-SS | Ned til regiment og bataljon |
| RW 39 | AOK Norwegen | Finland/Lappland, inkludert Petsamo–Kirkenes |

Søk: <https://invenio.bundesarchiv.de/> og Deutsche Digitale Bibliothek / Archivportal-D. Bundesarchiv har en egen rechercheleitfaden for Barbarossa og for «Lagekarten verstehen».

**Tessin, *Verbände und Truppen*** (17 bind) er digitalisert av Bundesarchiv som OCR-PDF. Verket gir for hver avdeling hvem den var underlagt måned for måned, og er derfor den viktigste kilden for å utvide tilknytningsdataene fra 1941 til 1945. Planlagt importtrinn: tolkning av OCR-teksten til `subordination`-rader med `confidence=medium` og kildehenvisning til bind og side.

## Østerrike – Österreichisches Staatsarchiv

- Kriegsarchiv og Archiv der Republik, serien «Militärakten NS-Zeit (1938–1955)». Søk i <https://www.archivinformationssystem.at/>.
- Relevant for avdelinger reist i Wehrkreis XVII og XVIII (bl.a. 44. og 45. ID, 2. og 3. Gebirgs-Division) og for personellhistorikk.

## Romania – Arhivele Militare Naționale Române

- Hovedarkiv i Piteşti, lesesal i Bucureşti. Fondene for 3. og 4. armé 1941–44.
- Kopier og mikrofilm finnes hos USHMM (f.eks. RG-25.003M; «Armata a 3-a Română, Fond 493»). Søk via EHRI-portalen.
- I v0.1 brukes rumenske data bare på armé-, korps- og divisjonsnivå for 1941 og 1942–43.

## USA – National Archives (NARA), RG 242

Records of German Field Commands er mikrofilmede tyske originaler: **T-311** (armégrupper), **T-312** (armeer), **T-313** (panserarmeer), **T-314** (korps), **T-315** (divisjoner). Guides to German Records Microfilmed at Alexandria fungerer som rull-for-rull-register. Registrer kildene i formatet `NARA T-312, Roll 1234, Frame 567`.

## Russland – erobrede tyske dokumenter

- Deutsch-Russisches Projekt zur Digitalisierung deutscher Dokumente (germandocsinrussia.org), TsAMO Fond 500. Her finnes blant annet KTB og kart fra armégrupper og armeer.

## Våpen og materiell

- **Faktisk beholdning** finnes primært i divisjonenes tilstandsrapporter (*Zustandsberichte*, månedlig fra 1942, også *Stärkemeldungen*) i RH 26/27/28 og i armeenes Ia/IIa-akter, og på mikrofilm i NARA T-315/T-312. Generalinspekteur der Panzertruppen har samlet stridsvognstatus.
- v0.2 bruker for stridsvogner 22.06.1941 panzerworld.com (som oppgir Jentz, *Panzertruppen*, 1996, blant kildene) og ww2-weapons.com. Summen per panserkorps stemmer med tallene i Wikipedia-artikkelen om Białystok–Minsk (f.eks. 1936 stridsvogner i Heeresgruppe Mitte).
- **Autorisert oppsett (KStN)** for infanteri- og panserdivisjoner er hentet fra N. Askey, operationbarbarossa.net (TOE-tabeller juni 1941, med avvik for enkeltdivisjoner).

## Sekundærkilder brukt i v0.1

- Eldre Wikipedia-versjon av «Order of Battle for Operation Barbarossa» (basert på Niehorster). Korps- og divisjonstilknytning og sjefer 22.06.1941.
- Niehorster, organisasjonstabeller 22.06.1941. Regimentsnumre.
- ww2-weapons.com. Reserver og AOK Norwegen (avviker noen steder; markert med lavere sikkerhet).
- Standardlitteratur for hendelser: *Das Deutsche Reich und der Zweite Weltkrieg* (bd. 4, 6, 8, 10) og Glantz/House: *When Titans Clashed*. Sidehenvisninger er ikke lagt inn ennå.

## Regler

1. Hver rad skal ha en kilde (`source_id`), en sikkerhetsgrad og (for posisjoner) en presisjon.
2. Primærkilde går foran sekundærkilde. Når kildene spriker, legges begge inn i notatfeltet og sikkerheten settes til `low`.
3. Arkivsignaturer skrives eksakt (f.eks. `BArch RH 19-II/361K`, `NARA T-312/1234`).
4. Bilder og kartutsnitt fra arkivene publiseres bare innenfor arkivets bruksvilkår. Selve dataene (koordinater, tilknytning, datoer) er fakta som fritt kan registreres.
