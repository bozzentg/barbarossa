"""Sovjetisk side: Stavka, fronter og armeer 1941–1945, og slagorden 22.06.1941 ned til divisjon.

Fronter og armeer er «stabslinjer» som i armies.py: samme stab med skiftende navn (f.eks. Kalininfronten →
1. baltiske front, 62. armé → 8. gardearmé). Tilknytning til front er avrundet til nærmeste kjente operasjon
(±2–4 uker) og har middels sikkerhet. Sporene (TRACKS i soviet_armies.py) er SKJEMATISKE: et punkt i armeens
avsnitt ved navngitt sted, ikke stabskvarteret. Klienten flytter punkter som havner på aksens side av den
(skjematiske) frontlinjen rett over linjen, så symbolene står på riktig side.

Primærkilder for verifisering: TsAMO (Podolsk) – frontenes og armeenes krigsdagbøker, digitalisert på
pamyat-naroda.ru – og «Boevoj sostav Sovetskoj armii» (Generalstabens månedlige slagorden 1941–45).
"""

D0 = "1941-06-22"
END = "1945-05-09"
W = "https://en.wikipedia.org/wiki/"

SOURCES = [
    dict(id="wiki-soviet-fronts", kind="web", role="used", title="Wikipedia: Front (military formation) – sovjetiske fronter 1941–45",
         title_en="Wikipedia: Front (military formation) – Soviet fronts 1941–45", archive=None, signature=None,
         url=W + "Front_(military_formation)",
         note="Frontene med perioder, sjefer og hva de ble omdannet til. Sjefenes datoer er supplert fra standardoversikter over frontsjefer.",
         note_en="The fronts with periods, commanders and what they were reformed into. Commanders' dates supplemented from standard lists of front commanders."),
    dict(id="ru-fronts-list", kind="web", role="used", title="Spisok frontov vooruzjonnykh sil RKKA (1941–1945) (russisk Wikipedia-speil)",
         title_en="Spisok frontov vooruzhyonnykh sil RKKA (1941–1945) (Russian Wikipedia mirror)", archive=None, signature=None,
         url="https://znanierussia.ru/articles/Список_фронтов_вооружённых_сил_РККА_(1941—1945)",
         note="Alle 24 frontstaber med datoer for opprettelse og oppløsning og sjefene i rekkefølge.",
         note_en="All 24 front headquarters with dates of formation and disbandment and the commanders in order."),
    dict(id="wiki-soviet-armies", kind="web", role="used", title="Wikipedia: List of Soviet armies", title_en="Wikipedia: List of Soviet armies",
         archive=None, signature=None, url=W + "List_of_Soviet_armies",
         note="Armeenes opprettelse, oppløsning, nyoppsetting og omdøping til gardearmeer. Tilknytning til fronter og spor er satt etter de kjente operasjonene og er skjematisk.",
         note_en="The armies' formation, disbandment, re-formation and redesignation as Guards armies. Front assignments and tracks are set from the known operations and are schematic."),
    dict(id="wiki-rifle-corps", kind="web", role="used", title="Wikipedia: Rifle corps (Soviet Union)", title_en="Wikipedia: Rifle corps (Soviet Union)",
         archive=None, signature=None, url=W + "Rifle_corps_(Soviet_Union)",
         note="Skytterkorpsene 22.06.1941 med armé, militærdistrikt, sjef og divisjoner.",
         note_en="The rifle corps on 22 June 1941 with army, military district, commander and divisions."),
    dict(id="wiki-mech-corps", kind="web", role="used", title="Wikipedia: Mechanised corps (Soviet Union)", title_en="Wikipedia: Mechanised corps (Soviet Union)",
         archive=None, signature=None, url=W + "Mechanised_corps_(Soviet_Union)",
         note="De mekaniserte korpsene i 1941 med divisjoner og skjebne. Hull i oversikten er fylt fra standardlitteraturen (Drig, Glantz).",
         note_en="The mechanised corps in 1941 with divisions and fate. Gaps in the list are filled from the standard literature (Drig, Glantz)."),
    dict(id="ww2weapons-red-army-1941", kind="web", role="used", title="WW2 Weapons: Red Army 1941 – slagorden 22.06.1941",
         title_en="WW2 Weapons: Red Army 1941 – order of battle 22 June 1941", archive=None, signature=None,
         url="https://ww2-weapons.com/red-army-1941",
         note="Fronter, armeer og korps 22.06.1941. Har enkelte feil i nummereringen; brukt sammen med korpsoversiktene på Wikipedia.",
         note_en="Fronts, armies and corps on 22 June 1941. Has some numbering errors; used together with the corps lists on Wikipedia."),
    dict(id="tsamo", kind="archive", role="pointer", title="TsAMO – Det russiske forsvarsdepartementets sentralarkiv (Podolsk), via Pamjat naroda",
         title_en="TsAMO – Central Archive of the Russian Ministry of Defence (Podolsk), via Pamyat naroda", archive="TsAMO",
         signature=None, url="https://pamyat-naroda.ru/",
         note="Frontenes og armeenes krigsdagbøker og operasjonskart. Grunnlag for å verifisere tilknytning og posisjoner.",
         note_en="The fronts' and armies' war diaries and operations maps. Basis for verifying assignments and positions."),
]

# ------------------------------------------------------------------ steder (lon, lat) brukt i sporene
PLACES = {
    "Murmansk": (32.9, 69.0), "Titovka": (31.5, 69.45), "Petsamo": (31.1, 69.5), "Kirkenes": (30.1, 69.7), "Alakurtti": (30.4, 66.95),
    "Kandalaksha": (32.4, 67.1), "Kestenga": (31.9, 65.9), "Medvezhyegorsk": (34.5, 62.9), "Suojarvi": (32.4, 62.1),
    "Petrozavodsk": (34.4, 61.8), "Olonets": (33.0, 60.98), "Svir": (33.5, 60.75), "Pitkyaranta": (31.5, 61.6), "Sortavala": (30.7, 61.7),
    "Vyborg": (28.75, 60.71), "Sestroretsk": (30.0, 60.25), "Leningrad": (30.3, 59.94), "Oranienbaum": (29.65, 59.88),
    "Pulkovo": (30.33, 59.78), "Kolpino": (30.6, 59.73), "Neva": (31.0, 59.86), "Sinyavino": (31.25, 59.84), "Mga": (31.07, 59.75),
    "Tikhvin": (33.6, 59.64), "Volkhov": (32.34, 59.92), "Kirishi": (32.1, 59.45), "Chudovo": (31.7, 59.1), "Lyuban": (31.25, 59.35),
    "Myasnoy Bor": (31.55, 58.88), "Novgorod": (31.3, 58.5), "Staraya Russa": (31.4, 57.98), "Demyansk": (32.5, 57.64),
    "Lovat": (32.0, 57.6), "Kholm": (31.15, 57.15), "Velikiye Luki": (30.55, 56.35), "Toropets": (31.65, 56.5), "Ostashkov": (33.1, 57.15),
    "Rzhev": (34.33, 56.26), "Bely": (32.6, 55.85), "Kalinin": (35.92, 56.86), "Klin": (36.73, 56.33), "Moscow": (37.62, 55.75),
    "Mozhaysk": (36.03, 55.51), "Volokolamsk": (35.96, 56.04), "Gzhatsk": (35.0, 55.55), "Vyazma": (34.3, 55.21), "Smolensk": (32.05, 54.78),
    "Yartsevo": (32.7, 55.07), "Yelnya": (33.2, 54.57), "Roslavl": (32.85, 53.95), "Kirov": (34.31, 54.08), "Sukhinichi": (35.33, 54.1),
    "Kaluga": (36.27, 54.53), "Tula": (37.62, 54.19), "Orel": (36.07, 52.97), "Mtsensk": (36.55, 53.28), "Novosil": (37.05, 52.97),
    "Bryansk": (34.37, 53.25), "Zhizdra": (34.73, 53.75), "Kozelsk": (35.77, 54.03), "Kursk": (36.19, 51.73), "Ponyri": (36.3, 52.3),
    "Fatezh": (35.85, 52.09), "Oboyan": (36.27, 51.21), "Prokhorovka": (36.73, 51.04), "Belgorod": (36.59, 50.6), "Kharkov": (36.25, 50.0),
    "Voronezh": (39.2, 51.67), "Yelets": (38.5, 52.62), "Livny": (37.6, 52.42), "Izyum": (37.26, 49.21), "Kupyansk": (37.61, 49.71),
    "Barvenkovo": (37.0, 48.9), "Lozovaya": (36.32, 48.89), "Krasnograd": (35.45, 49.37), "Voroshilovgrad": (39.31, 48.57),
    "Rostov": (39.72, 47.23), "Taganrog": (38.9, 47.22), "Mius": (38.9, 47.6), "Kalach": (43.53, 48.69), "Stalingrad": (44.5, 48.7),
    "Kotelnikovo": (43.14, 47.63), "Serafimovich": (42.98, 49.58), "Kletskaya": (43.06, 49.32), "Boguchar": (41.0, 49.94),
    "Pavlovsk": (40.1, 50.45), "Millerovo": (40.4, 48.92), "Krasnodar": (38.97, 45.04), "Novorossiysk": (37.77, 44.72),
    "Tuapse": (39.07, 44.1), "Mozdok": (44.65, 43.74), "Nalchik": (43.6, 43.49), "Ordzhonikidze": (44.68, 43.02), "Elista": (44.27, 46.31),
    "Kerch": (36.47, 45.36), "Feodosia": (35.38, 45.03), "Sevastopol": (33.6, 44.6), "Simferopol": (34.1, 44.95), "Perekop": (33.7, 46.15),
    "Sivash": (34.6, 45.9), "Melitopol": (35.37, 46.85), "Zaporozhye": (35.14, 47.84), "Dnepropetrovsk": (35.04, 48.46),
    "Nikopol": (34.38, 47.57), "Krivoy Rog": (33.39, 47.91), "Kirovograd": (32.26, 48.51), "Uman": (30.22, 48.75), "Vinnitsa": (28.47, 49.23),
    "Zhitomir": (28.66, 50.25), "Kiev": (30.52, 50.45), "Korosten": (28.64, 50.95), "Chernigov": (31.29, 51.49), "Gomel": (30.98, 52.44),
    "Mogilev": (30.33, 53.9), "Bobruysk": (29.22, 53.14), "Rogachev": (30.05, 53.09), "Minsk": (27.56, 53.9), "Vitebsk": (30.2, 55.19),
    "Polotsk": (28.78, 55.49), "Nevel": (29.92, 56.02), "Gorodok": (29.99, 55.46), "Orsha": (30.42, 54.51), "Borisov": (28.5, 54.23),
    "Baranovichi": (26.0, 53.13), "Bialystok": (23.16, 53.13), "Grodno": (23.83, 53.68), "Brest": (23.69, 52.09), "Kobrin": (24.36, 52.21),
    "Pinsk": (26.1, 52.11), "Lutsk": (25.33, 50.75), "Rovno": (26.25, 50.62), "Dubno": (25.73, 50.42), "Lvov": (24.03, 49.84),
    "Brody": (25.15, 50.08), "Stanislav": (24.71, 48.92), "Kamenets": (26.58, 48.68), "Proskurov": (26.99, 49.42), "Kishinev": (28.86, 47.01),
    "Tiraspol": (29.6, 46.84), "Odessa": (30.73, 46.48), "Nikolayev": (31.99, 46.97), "Kherson": (32.62, 46.64), "Kaunas": (23.9, 54.9),
    "Vilnius": (25.28, 54.69), "Siauliai": (23.32, 55.93), "Riga": (24.1, 56.95), "Daugavpils": (26.53, 55.87), "Pskov": (28.33, 57.82),
    "Ostrov": (28.35, 57.34), "Luga": (29.85, 58.74), "Tallinn": (24.75, 59.44), "Narva": (28.19, 59.38), "Tartu": (26.72, 58.38),
    "Porkhov": (29.55, 57.77), "Opochka": (28.65, 56.71), "Idritsa": (28.89, 56.33), "Kovel": (24.71, 51.21), "Sarny": (26.6, 51.34),
    "Mozyr": (29.25, 52.05), "Lublin": (22.57, 51.25), "Warsaw": (21.01, 52.23), "Magnuszew": (21.38, 51.76), "Pulawy": (21.97, 51.41),
    "Sandomierz": (21.75, 50.68), "Krakow": (19.94, 50.06), "Lodz": (19.46, 51.76), "Poznan": (16.93, 52.41), "Bydgoszcz": (18.0, 53.12),
    "Danzig": (18.65, 54.35), "Stettin": (14.55, 53.43), "Kustrin": (14.65, 52.59), "Seelow": (14.38, 52.53), "Berlin": (13.4, 52.52),
    "Breslau": (17.04, 51.11), "Glogau": (16.08, 51.66), "Oppeln": (17.93, 50.67), "Ratibor": (18.22, 50.09), "Dresden": (13.74, 51.05),
    "Torgau": (13.0, 51.56), "Prague": (14.42, 50.08), "Brno": (16.61, 49.2), "Ostrava": (18.29, 49.82), "Vienna": (16.37, 48.21),
    "Budapest": (19.04, 47.5), "Debrecen": (21.63, 47.53), "Balaton": (18.0, 46.85), "Bucharest": (26.1, 44.43), "Iasi": (27.6, 47.16),
    "Cluj": (23.6, 46.77), "Uzhgorod": (22.29, 48.62), "Kosice": (21.26, 48.72), "Konigsberg": (20.51, 54.71), "Gumbinnen": (22.19, 54.6),
    "Tilsit": (21.88, 55.08), "Memel": (21.13, 55.71), "Libau": (21.01, 56.51), "Tukums": (23.15, 56.97), "Jelgava": (23.72, 56.65),
    "Pillau": (19.95, 54.64), "Heiligenbeil": (20.12, 54.39), "Elbing": (19.4, 54.16), "Allenstein": (20.49, 53.78), "Rozan": (21.4, 52.88),
    "Lomza": (22.07, 53.18), "Kolberg": (15.58, 54.18), "Koslin": (16.18, 54.19), "Stralsund": (13.09, 54.31), "Rostock": (12.1, 54.09),
    "Wittenberge": (11.75, 53.0), "Cherkassy": (32.06, 49.44), "Korsun": (31.26, 49.42), "Kanev": (31.46, 49.75), "Bukrin": (31.25, 49.9),
    "Lyutezh": (30.4, 50.68), "Fastov": (29.92, 50.07), "Shepetovka": (27.06, 50.18), "Kremenchug": (33.42, 49.07), "Poltava": (34.55, 49.59),
    "Sumy": (34.8, 50.91), "Akhtyrka": (34.91, 50.31), "Stalino": (37.8, 48.0), "Artemovsk": (38.0, 48.6), "Slavyansk": (37.6, 48.85),
    "Pervomaysk": (30.85, 48.04), "Balta": (29.62, 47.94), "Kolomyya": (25.04, 48.53), "Stryi": (23.85, 49.26), "Dukla": (21.69, 49.56),
    "Sanok": (22.2, 49.56), "Jaslo": (21.47, 49.75), "Rava-Ruska": (23.61, 50.23), "Vladimir-Volynsky": (24.32, 50.85), "Slutsk": (27.55, 53.02),
    "Lida": (25.3, 53.89), "Volkovysk": (24.47, 53.16), "Molodechno": (26.85, 54.31), "Novogrudok": (25.82, 53.6), "Krichev": (31.7, 53.7),
    "Trubchevsk": (33.0, 52.58), "Lgov": (35.26, 51.66), "Sevsk": (34.48, 52.15), "Rylsk": (34.68, 51.57), "Valuyki": (38.1, 50.2),
    "Ostrogozhsk": (39.07, 50.87), "Rossosh": (39.56, 50.2), "Kantemirovka": (39.85, 49.7), "Chir": (42.5, 48.6), "Zimovniki": (42.5, 47.15),
    "Salsk": (41.55, 46.48), "Armavir": (41.12, 45.0), "Maykop": (40.1, 44.6), "Taman": (36.72, 45.22), "Tikhoretsk": (40.12, 45.85),
    "Kingisepp": (28.61, 59.37), "Gatchina": (30.12, 59.57), "Pushkin": (30.4, 59.72), "Shlisselburg": (31.04, 59.94), "Lodeynoye Pole": (33.55, 60.73),
    "Saaremaa": (22.5, 58.35), "Parnu": (24.5, 58.38), "Valga": (26.05, 57.78), "Madona": (26.22, 56.85), "Rezekne": (27.33, 56.5),
    "Panevezys": (24.36, 55.73), "Raseiniai": (23.12, 55.38), "Alytus": (24.05, 54.4), "Augustow": (22.98, 53.84), "Ostroleka": (21.57, 53.08),
    "Narew": (21.2, 52.6), "Serock": (21.07, 52.51), "Graudenz": (18.76, 53.48), "Czersk": (17.97, 53.8), "Gdynia": (18.53, 54.52),
    "Frankfurt": (14.55, 52.35), "Cottbus": (14.33, 51.76), "Forst": (14.64, 51.74), "Gorlitz": (14.99, 51.15), "Bautzen": (14.42, 51.18),
    "Olomouc": (17.25, 49.59), "Bratislava": (17.11, 48.15), "Szekesfehervar": (18.42, 47.19), "Kecskemet": (19.69, 46.91),
    "Szeged": (20.15, 46.25), "Arad": (21.31, 46.18), "Belgrade": (20.46, 44.82), "Nagykanizsa": (16.99, 46.46), "Graz": (15.44, 47.07),
    "Mukachevo": (22.72, 48.44), "Chernovtsy": (25.94, 48.29), "Botosani": (26.67, 47.75), "Yampol": (28.29, 48.24), "Zvenigorodka": (30.97, 49.08),
    "Berdichev": (28.58, 49.9), "Kazatin": (28.84, 49.72), "Belaya Tserkov": (30.12, 49.8), "Kalinkovichi": (29.33, 52.13),
    "Rechitsa": (30.39, 52.36), "Zhlobin": (30.03, 52.89), "Ryazan": (39.74, 54.63), "Mikhailov": (39.0, 54.23), "Kashira": (38.15, 54.85),
    "Yakhroma": (37.48, 56.29), "Krasnaya Polyana": (37.38, 56.0), "Istra": (36.86, 55.91), "Naro-Fominsk": (36.73, 55.39),
    "Serpukhov": (37.41, 54.92), "Malоyaroslavets": (36.47, 55.01), "Medyn": (35.86, 54.97), "Yukhnov": (35.24, 54.74),
    "Spas-Demensk": (34.02, 54.41), "Dukhovshchina": (32.43, 55.2), "Velizh": (31.2, 55.6), "Usvyaty": (30.75, 55.75), "Pustoshka": (29.37, 56.34),
    "Sebezh": (28.49, 56.29), "Novorzhev": (29.33, 57.03), "Dno": (29.97, 57.83), "Soltsy": (30.32, 58.12), "Shimsk": (31.18, 58.21),
    "Ilmen": (31.4, 58.3), "Pogoreloye": (34.95, 56.12), "Nelidovo": (32.78, 56.22), "Olenino": (33.5, 56.21), "Sychevka": (34.28, 55.83),
    "Kalach-Voronezh": (40.53, 50.43), "Liski": (39.5, 50.98), "Starobelsk": (38.91, 49.28), "Lisichansk": (38.43, 48.9),
}

ORD_EN = lambda n: f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"  # noqa: E731


def place(spec):
    if spec in PLACES:
        return PLACES[spec]
    lon, lat = (float(x) for x in spec.split(","))
    return (lon, lat)


STATUS = {"a": "attack", "d": "defend", "r": "retreat", "e": "encircled", "x": "destroyed", "R": "reserve"}


def track(spec):
    """'1941-06-22 Grodno d; 1941-06-30 25.8,53.6 e' -> [(date, lon, lat, status)]"""
    out = []
    for part in (p.strip() for p in spec.split(";")):
        if not part:
            continue
        dt, rest = part.split(" ", 1)
        where, st = rest.rsplit(" ", 1)
        lon, lat = place(where.strip())
        out.append((dt, lon, lat, STATUS[st]))
    return out


# ------------------------------------------------------------------ Stavka og fronter
STAVKA = dict(
    id="stavka", names=[(D0, END, "Stavka (Det sovjetiske overkommandoet)", "Stavka", "Stavka of the Supreme High Command", "Stavka")],
    cmds=[("1941-06-23", "1941-07-10", "Marsjalk S. K. Timosjenko"), ("1941-07-10", END, "J. V. Stalin")],
    desc=("Det sovjetiske overkommandoet (Stavka Verkhovnogo Glavnokomandovanija). Ledet frontene direkte; Stalin var øverstkommanderende fra august 1941. "
          "Vist i Moskva.",
          "The Soviet high command (Stavka of the Supreme High Command). Directed the fronts directly; Stalin was Supreme Commander from August 1941. "
          "Shown in Moscow."))

# hver front: id, [(fra, til, navn no, kort no, navn en, kort en)], [(fra, til, sjef)], beskrivelse (no, en), skjebne (no, en)
FRONTS = [
    dict(id="f-nw", names=[(D0, "1943-11-20", "Nordvestfronten", "NVF", "Northwestern Front", "NWF")],
         cmds=[(D0, "1941-07-03", "Gen.oberst F. I. Kuznetsov"), ("1941-07-04", "1941-08-23", "Gen.major P. P. Sobennikov"),
               ("1941-08-23", "1942-10-05", "Gen.ltn. P. A. Kurotsjkin"), ("1942-10-05", "1943-03-14", "Marsjalk S. K. Timosjenko"),
               ("1943-03-14", "1943-06-22", "Gen.oberst I. S. Konev"), ("1943-06-23", "1943-11-20", "Gen.oberst P. A. Kurotsjkin")],
         desc=("Opprettet av Det baltiske spesielle militærdistriktet. Trakk seg gjennom Baltikum i 1941 og sto deretter ved Staraja Russa og Demjansk til 1943.",
               "Formed from the Baltic Special Military District. Fell back through the Baltic states in 1941 and then held at Staraya Russa and Demyansk until 1943."),
         fate=("Oppløst 20.11.1943; staben ble 2. hviterussiske front (1. formasjon) i februar 1944.",
               "Disbanded 20 November 1943; the headquarters became 2nd Belorussian Front (1st formation) in February 1944.")),
    dict(id="f-west", names=[(D0, "1944-04-24", "Vestfronten", "VF", "Western Front", "WF"),
                             ("1944-04-24", END, "3. hviterussiske front", "3. HRF", "3rd Belorussian Front", "3rd BF")],
         cmds=[(D0, "1941-06-30", "Armégeneral D. G. Pavlov"), ("1941-06-30", "1941-07-02", "Gen.ltn. A. I. Jerjomenko"),
               ("1941-07-02", "1941-09-12", "Marsjalk S. K. Timosjenko"), ("1941-09-12", "1941-10-10", "Gen.oberst I. S. Konev"),
               ("1941-10-10", "1942-08-26", "Armégeneral G. K. Zjukov"), ("1942-08-26", "1943-02-27", "Gen.oberst I. S. Konev"),
               ("1943-02-28", "1944-04-15", "Gen.oberst/armégeneral V. D. Sokolovskij"), ("1944-04-15", "1945-02-18", "Gen.oberst/armégeneral I. D. Tsjernjakhovskij"),
               ("1945-02-20", "1945-04-26", "Marsjalk A. M. Vasilevskij"), ("1945-04-27", END, "Armégeneral I. Kh. Bagramjan")],
         desc=("Opprettet av Det vestlige spesielle militærdistriktet. Knust i Hviterussland i juni–juli 1941, forsvarte Moskva og ledet motoffensiven i desember 1941. "
               "Som 3. hviterussiske front i operasjon Bagration, Litauen og Øst-Preussen.",
               "Formed from the Western Special Military District. Shattered in Belorussia in June–July 1941, defended Moscow and led the December 1941 counteroffensive. "
               "As 3rd Belorussian Front in Operation Bagration, Lithuania and East Prussia."),
         fate=("Tok Königsberg i april 1945.", "Took Königsberg in April 1945.")),
    dict(id="f-sw", names=[(D0, "1942-07-12", "Sørvestfronten", "SVF", "Southwestern Front", "SWF"),
                           ("1942-07-12", "1942-09-30", "Stalingradfronten", "StalF", "Stalingrad Front", "StalF"),
                           ("1942-09-30", "1943-02-15", "Donfronten", "DonF", "Don Front", "Don F"),
                           ("1943-02-15", "1943-10-20", "Sentralfronten", "SF", "Central Front", "CF"),
                           ("1943-10-20", "1944-02-24", "Den hviterussiske front", "HRF", "Belorussian Front", "BF"),
                           ("1944-02-24", "1944-04-05", "1. hviterussiske front", "1. HRF", "1st Belorussian Front", "1st BF"),
                           ("1944-04-05", "1944-04-16", "Den hviterussiske front", "HRF", "Belorussian Front", "BF"),
                           ("1944-04-16", END, "1. hviterussiske front", "1. HRF", "1st Belorussian Front", "1st BF")],
         cmds=[(D0, "1941-09-20", "Gen.oberst M. P. Kirponos"), ("1941-09-30", "1941-12-18", "Marsjalk S. K. Timosjenko"),
               ("1941-12-18", "1942-04-08", "Gen.ltn. F. J. Kostenko"), ("1942-04-08", "1942-07-23", "Marsjalk S. K. Timosjenko"),
               ("1942-07-23", "1942-08-12", "Gen.ltn. V. N. Gordov"), ("1942-08-13", "1942-09-30", "Gen.oberst A. I. Jerjomenko"),
               ("1942-09-30", "1944-11-16", "Gen.ltn./marsjalk K. K. Rokossovskij"), ("1944-11-16", END, "Marsjalk G. K. Zjukov")],
         desc=("Én stab under skiftende navn: Sørvestfronten (Kiev 1941, Kharkov 1942), Stalingradfronten, Donfronten (omringet og knuste 6. armé), "
               "Sentralfronten (Kursk), Den hviterussiske front og 1. hviterussiske front (Bagration, Weichsel–Oder, Berlin).",
               "One headquarters under changing names: Southwestern Front (Kiev 1941, Kharkov 1942), Stalingrad Front, Don Front (encircled and destroyed the 6th Army), "
               "Central Front (Kursk), Belorussian Front and 1st Belorussian Front (Bagration, Vistula–Oder, Berlin)."),
         fate=("Tok Berlin i mai 1945.", "Took Berlin in May 1945.")),
    dict(id="f-len", names=[(D0, "1941-06-24", "Det leningradske militærdistriktet", "LMD", "Leningrad Military District", "LMD"),
                            ("1941-06-24", "1941-08-27", "Nordfronten", "NF", "Northern Front", "NF"),
                            ("1941-08-27", END, "Leningradfronten", "LF", "Leningrad Front", "LF")],
         cmds=[(D0, "1941-09-05", "Gen.ltn. M. M. Popov"), ("1941-09-05", "1941-09-12", "Marsjalk K. J. Vorosjilov"),
               ("1941-09-13", "1941-10-07", "Armégeneral G. K. Zjukov"), ("1941-10-08", "1941-10-26", "Gen.major I. I. Fedjuninskij"),
               ("1941-10-27", "1942-06-09", "Gen.ltn. M. S. Khozin"), ("1942-06-09", END, "Gen.ltn./marsjalk L. A. Govorov")],
         desc=("Nordfronten forsvarte grensen mot Finland og Leningrad; delt i Leningradfronten og Den karelske front i august 1941. "
               "Leningradfronten forsvarte byen under beleiringen, brøt blokaden i januar 1943 og hevet den i januar 1944.",
               "The Northern Front defended the Finnish border and Leningrad; split into the Leningrad and Karelian Fronts in August 1941. "
               "The Leningrad Front held the city during the siege, broke the blockade in January 1943 and lifted it in January 1944."),
         fate=("Sto mot Kurland-lommen i mai 1945.", "Faced the Courland pocket in May 1945.")),
    dict(id="f-kar", names=[("1941-09-01", "1944-11-15", "Den karelske front", "KF", "Karelian Front", "KarF")],
         cmds=[("1941-09-01", "1944-02-21", "Gen.ltn. V. A. Frolov"), ("1944-02-22", "1944-11-15", "Armégeneral K. A. Meretskov")],
         desc=("Fra Murmansk til Svir mot finske og tyske styrker. Tok Petsamo og Kirkenes i oktober 1944.",
               "From Murmansk to the Svir against Finnish and German forces. Took Petsamo and Kirkenes in October 1944."),
         fate=("Oppløst 15.11.1944; staben sendt til Fjernøsten.", "Disbanded 15 November 1944; the headquarters sent to the Far East.")),
    dict(id="f-south", names=[("1941-06-25", "1942-07-28", "Sørfronten", "SøF", "Southern Front", "SF")],
         cmds=[("1941-06-25", "1941-08-30", "Armégeneral I. V. Tjulenev"), ("1941-08-30", "1941-10-05", "Gen.ltn. D. I. Rjabysjev"),
               ("1941-10-05", "1941-12-24", "Gen.oberst J. T. Tsjerevitsjenko"), ("1941-12-24", "1942-07-28", "Gen.ltn. R. J. Malinovskij")],
         desc=("Forsvarte Moldova og Sør-Ukraina i 1941 og tok Rostov tilbake i november 1941.",
               "Defended Moldavia and southern Ukraine in 1941 and retook Rostov in November 1941."),
         fate=("Slått sammen med Den nordkaukasiske front 28.07.1942.", "Merged into the North Caucasian Front on 28 July 1942.")),
    dict(id="f-cen1", names=[("1941-07-26", "1941-08-25", "Sentralfronten", "SF", "Central Front", "CF")],
         cmds=[("1941-07-26", "1941-08-07", "Gen.oberst F. I. Kuznetsov"), ("1941-08-07", "1941-08-25", "Gen.ltn. M. G. Jefremov")],
         desc=("Dannet av staben til 4. armé mellom Vestfronten og Sørvestfronten ved Gomel.",
               "Formed from 4th Army headquarters between the Western and Southwestern Fronts at Gomel."),
         fate=("Oppløst 25.08.1941; armeene gikk til Brjanskfronten.", "Disbanded 25 August 1941; the armies went to the Bryansk Front.")),
    dict(id="f-res", names=[("1941-07-30", "1941-10-12", "Reservefronten", "RF", "Reserve Front", "ResF")],
         cmds=[("1941-07-30", "1941-09-12", "Armégeneral G. K. Zjukov"), ("1941-09-13", "1941-10-08", "Marsjalk S. M. Budjonnyj"),
               ("1941-10-08", "1941-10-12", "Armégeneral G. K. Zjukov")],
         desc=("Reserven bak Vestfronten; tok Jelnja tilbake i september 1941. Store deler ble omringet ved Vjazma i oktober.",
               "The reserve behind the Western Front; retook Yelnya in September 1941. Large parts were encircled at Vyazma in October."),
         fate=("Slått sammen med Vestfronten 12.10.1941.", "Merged into the Western Front on 12 October 1941.")),
    dict(id="f-bry1", names=[("1941-08-16", "1941-11-10", "Brjanskfronten", "BrF", "Bryansk Front", "BrF")],
         cmds=[("1941-08-16", "1941-10-13", "Gen.ltn. A. I. Jerjomenko"), ("1941-10-14", "1941-11-10", "Gen.major G. F. Zakharov")],
         desc=("Skulle stanse Guderians panserstyrker mot sør; omringet ved Brjansk i oktober 1941.",
               "Meant to stop Guderian's panzers turning south; encircled at Bryansk in October 1941."),
         fate=("Oppløst 10.11.1941.", "Disbanded 10 November 1941.")),
    dict(id="f-kal", names=[("1941-10-19", "1943-10-20", "Kalininfronten", "KalF", "Kalinin Front", "KalF"),
                            ("1943-10-20", "1945-02-24", "1. baltiske front", "1. BF", "1st Baltic Front", "1st BaF")],
         cmds=[("1941-10-19", "1942-08-26", "Gen.oberst I. S. Konev"), ("1942-08-26", "1943-04-25", "Gen.ltn. M. A. Purkajev"),
               ("1943-04-25", "1943-11-19", "Gen.oberst A. I. Jerjomenko"), ("1943-11-19", "1945-02-24", "Armégeneral I. Kh. Bagramjan")],
         desc=("Nordflanken foran Moskva og ved Rzjev 1941–43; som 1. baltiske front ved Vitebsk, Polotsk, Siauliai og Memel.",
               "The northern flank before Moscow and at Rzhev 1941–43; as 1st Baltic Front at Vitebsk, Polotsk, Šiauliai and Memel."),
         fate=("Gjort om til Samland-gruppen under 3. hviterussiske front 24.02.1945.", "Became the Samland Group under 3rd Belorussian Front on 24 February 1945.")),
    dict(id="f-vol1", names=[("1941-12-17", "1942-04-23", "Volkhovfronten", "VolF", "Volkhov Front", "VolF")],
         cmds=[("1941-12-17", "1942-04-23", "Armégeneral K. A. Meretskov")],
         desc=("Langs Volkhov øst for Leningrad; Ljuban-operasjonen med 2. sjokkarmé i 1942.", "Along the Volkhov east of Leningrad; the Lyuban operation with 2nd Shock Army in 1942."),
         fate=("Slått sammen med Leningradfronten 23.04.1942.", "Merged into the Leningrad Front on 23 April 1942.")),
    dict(id="f-vol2", names=[("1942-06-09", "1944-02-15", "Volkhovfronten", "VolF", "Volkhov Front", "VolF")],
         cmds=[("1942-06-09", "1944-02-15", "Armégeneral K. A. Meretskov")],
         desc=("Gjenopprettet i juni 1942. Brøt blokaden av Leningrad fra øst i januar 1943 og tok Novgorod i januar 1944.",
               "Re-formed in June 1942. Broke the blockade of Leningrad from the east in January 1943 and took Novgorod in January 1944."),
         fate=("Oppløst 15.02.1944.", "Disbanded 15 February 1944.")),
    dict(id="f-bry", names=[("1941-12-24", "1943-03-12", "Brjanskfronten", "BrF", "Bryansk Front", "BrF"),
                            ("1943-03-12", "1943-03-23", "Reservefronten", "RF", "Reserve Front", "ResF"),
                            ("1943-03-23", "1943-03-27", "Kurskfronten", "KuF", "Kursk Front", "KuF"),
                            ("1943-03-27", "1943-03-28", "Orjolfronten", "OF", "Orel Front", "OF"),
                            ("1943-03-28", "1943-10-10", "Brjanskfronten", "BrF", "Bryansk Front", "BrF"),
                            ("1943-10-10", "1943-10-20", "Den baltiske front", "BaF", "Baltic Front", "BaF"),
                            ("1943-10-20", "1945-04-01", "2. baltiske front", "2. BF", "2nd Baltic Front", "2nd BaF")],
         cmds=[("1941-12-24", "1942-04-02", "Gen.oberst J. T. Tsjerevitsjenko"), ("1942-04-03", "1942-07-07", "Gen.ltn. F. I. Golikov"),
               ("1942-07-07", "1942-07-13", "Gen.ltn. N. J. Tsjibisov"), ("1942-07-13", "1942-09-27", "Gen.ltn. K. K. Rokossovskij"),
               ("1942-09-28", "1943-06-05", "Gen.ltn. M. A. Rejter"), ("1943-06-06", "1944-04-23", "Gen.oberst M. M. Popov"),
               ("1944-04-23", "1945-02-04", "Armégeneral A. I. Jerjomenko"), ("1945-02-04", "1945-02-09", "Armégeneral M. M. Popov"),
               ("1945-02-09", "1945-04-01", "Marsjalk L. A. Govorov")],
         desc=("Én stab under skiftende navn: Brjanskfronten (Orjol 1942–43), kort Reserve-, Kursk- og Orjolfronten i mars 1943, "
               "Den baltiske front og 2. baltiske front (Nevel, Latvia, Kurland).",
               "One headquarters under changing names: Bryansk Front (Orel 1942–43), briefly the Reserve, Kursk and Orel Fronts in March 1943, "
               "the Baltic Front and 2nd Baltic Front (Nevel, Latvia, Courland)."),
         fate=("Slått sammen med Leningradfronten 01.04.1945.", "Merged into the Leningrad Front on 1 April 1945.")),
    dict(id="f-crimea", names=[("1941-12-30", "1942-01-28", "Den kaukasiske front", "KauF", "Caucasian Front", "CauF"),
                               ("1942-01-28", "1942-05-19", "Krimfronten", "KrF", "Crimean Front", "CrF")],
         cmds=[("1941-12-30", "1942-05-19", "Gen.ltn. D. T. Kozlov")],
         desc=("Landsatte styrker på Kertsj-halvøya i desember 1941 (fra Den transkaukasiske front).",
               "Landed forces on the Kerch peninsula in December 1941 (from the Transcaucasian Front)."),
         fate=("Knust ved Kertsj i mai 1942 (operasjon Trappenjagd); oppløst 19.05.1942.", "Destroyed at Kerch in May 1942 (Operation Trappenjagd); disbanded 19 May 1942.")),
    dict(id="f-nc1", names=[("1942-05-20", "1942-09-03", "Den nordkaukasiske front", "NKF", "North Caucasian Front", "NCF")],
         cmds=[("1942-05-20", "1942-09-03", "Marsjalk S. M. Budjonnyj")],
         desc=("Forsvarte Kuban og Nord-Kaukasus sommeren 1942.", "Defended the Kuban and the North Caucasus in summer 1942."),
         fate=("Gjort om til Svartehavsgruppen under Den transkaukasiske front 03.09.1942.", "Became the Black Sea Group under the Transcaucasian Front on 3 September 1942.")),
    dict(id="f-tc", names=[("1942-05-15", "1943-02-24", "Den transkaukasiske front", "TKF", "Transcaucasian Front", "TCF")],
         cmds=[("1942-05-15", "1943-02-24", "Armégeneral I. V. Tjulenev")],
         desc=("Forsvarte fjellovergangene og Terek høsten 1942 og drev tyskerne ut av Nord-Kaukasus i januar 1943. Fortsatte i Transkaukasia til 1945, utenfor østfronten.",
               "Defended the mountain passes and the Terek in autumn 1942 and drove the Germans out of the North Caucasus in January 1943. Continued in Transcaucasia until 1945, away from the Eastern Front."),
         fate=("Ute av østfronten fra februar 1943.", "Away from the Eastern Front from February 1943.")),
    dict(id="f-vor", names=[("1942-07-09", "1943-10-20", "Voronesjfronten", "VoF", "Voronezh Front", "VoF"),
                            ("1943-10-20", END, "1. ukrainske front", "1. UF", "1st Ukrainian Front", "1st UF")],
         cmds=[("1942-07-09", "1942-07-14", "Gen.ltn. F. I. Golikov"), ("1942-07-14", "1942-10-22", "Gen.ltn. N. F. Vatutin"),
               ("1942-10-22", "1943-03-28", "Gen.oberst F. I. Golikov"), ("1943-03-28", "1944-03-01", "Armégeneral N. F. Vatutin"),
               ("1944-03-01", "1944-05-24", "Marsjalk G. K. Zjukov"), ("1944-05-24", END, "Marsjalk I. S. Konev")],
         desc=("Voronesj 1942, Ostrogosjsk–Rossosj og Kharkov 1943, sørflanken ved Kursk; som 1. ukrainske front Kiev, Lvov, Sandomierz, Schlesien, Berlin og Praha.",
               "Voronezh 1942, Ostrogozhsk–Rossosh and Kharkov 1943, the southern face at Kursk; as 1st Ukrainian Front Kiev, Lvov, Sandomierz, Silesia, Berlin and Prague."),
         fate=("Tok Praha 9. mai 1945.", "Took Prague on 9 May 1945.")),
    dict(id="f-se", names=[("1942-08-07", "1942-09-30", "Den sørøstlige front", "SØF", "Southeastern Front", "SEF"),
                           ("1942-09-30", "1943-01-01", "Stalingradfronten", "StalF", "Stalingrad Front", "StalF"),
                           ("1943-01-01", "1943-10-20", "Sørfronten", "SøF", "Southern Front", "SF"),
                           ("1943-10-20", "1944-05-15", "4. ukrainske front", "4. UF", "4th Ukrainian Front", "4th UF")],
         cmds=[("1942-08-07", "1943-02-02", "Gen.oberst A. I. Jerjomenko"), ("1943-02-02", "1943-03-22", "Gen.ltn. R. J. Malinovskij"),
               ("1943-03-22", "1944-05-15", "Gen.oberst/armégeneral F. I. Tolbukhin")],
         desc=("Én stab under skiftende navn: forsvarte selve Stalingrad høsten 1942 (62. og 64. armé), deretter Rostov, Mius, Melitopol og Krim.",
               "One headquarters under changing names: defended Stalingrad itself in autumn 1942 (62nd and 64th Armies), then Rostov, the Mius, Melitopol and the Crimea."),
         fate=("Oppløst 15.05.1944 etter at Krim var tatt.", "Disbanded 15 May 1944 after the Crimea was taken.")),
    dict(id="f-sw2", names=[("1942-10-25", "1943-10-20", "Sørvestfronten", "SVF", "Southwestern Front", "SWF"),
                            ("1943-10-20", END, "3. ukrainske front", "3. UF", "3rd Ukrainian Front", "3rd UF")],
         cmds=[("1942-10-25", "1943-03-27", "Gen.ltn. N. F. Vatutin"), ("1943-03-27", "1944-05-15", "Armégeneral R. J. Malinovskij"),
               ("1944-05-15", END, "Armégeneral/marsjalk F. I. Tolbukhin")],
         desc=("Nordlig tang i operasjon Uranus, Lille Saturn og Donbas; som 3. ukrainske front Dnepr-bøyen, Odessa, Iasi–Kisjinjov, Beograd, Budapest og Wien.",
               "Northern pincer in Operation Uranus, Little Saturn and the Donbas; as 3rd Ukrainian Front the Dnieper bend, Odessa, Iași–Kishinev, Belgrade, Budapest and Vienna."),
         fate=("I Østerrike ved krigsslutt.", "In Austria at the end of the war.")),
    dict(id="f-nc2", names=[("1943-01-24", "1943-11-20", "Den nordkaukasiske front", "NKF", "North Caucasian Front", "NCF")],
         cmds=[("1943-01-24", "1943-05-13", "Gen.oberst I. I. Maslennikov"), ("1943-05-13", "1943-11-20", "Gen.oberst I. J. Petrov")],
         desc=("Kuban, Novorossijsk og Taman i 1943.", "The Kuban, Novorossiysk and Taman in 1943."),
         fate=("Gjort om til Den selvstendige kystarmeen 20.11.1943.", "Became the Separate Coastal Army on 20 November 1943.")),
    dict(id="f-steppe", names=[("1943-07-09", "1943-10-20", "Steppefronten", "StF", "Steppe Front", "StpF"),
                               ("1943-10-20", END, "2. ukrainske front", "2. UF", "2nd Ukrainian Front", "2nd UF")],
         cmds=[("1943-07-09", "1944-05-21", "Gen.oberst/marsjalk I. S. Konev"), ("1944-05-22", END, "Armégeneral/marsjalk R. J. Malinovskij")],
         desc=("Strategisk reserve ved Kursk, tok Belgorod og Kharkov i august 1943; som 2. ukrainske front Korsun, Uman, Iasi–Kisjinjov, Debrecen, Budapest og Brno.",
               "Strategic reserve at Kursk, took Belgorod and Kharkov in August 1943; as 2nd Ukrainian Front Korsun, Uman, Iași–Kishinev, Debrecen, Budapest and Brno."),
         fate=("I Tsjekkoslovakia ved krigsslutt.", "In Czechoslovakia at the end of the war.")),
    dict(id="f-2bf1", names=[("1944-02-24", "1944-04-05", "2. hviterussiske front", "2. HRF", "2nd Belorussian Front", "2nd BF")],
         cmds=[("1944-02-24", "1944-04-05", "Gen.oberst P. A. Kurotsjkin")],
         desc=("Kortvarig front i Polesje (Kovel) våren 1944.", "Short-lived front in Polesie (Kovel) in spring 1944."),
         fate=("Slått sammen med Den hviterussiske front 05.04.1944.", "Merged into the Belorussian Front on 5 April 1944.")),
    dict(id="f-3baltic", names=[("1944-04-21", "1944-10-16", "3. baltiske front", "3. BF", "3rd Baltic Front", "3rd BaF")],
         cmds=[("1944-04-21", "1944-10-16", "Gen.oberst I. I. Maslennikov")],
         desc=("Pskov, Tartu og Riga i 1944.", "Pskov, Tartu and Riga in 1944."), fate=("Oppløst 16.10.1944.", "Disbanded 16 October 1944.")),
    dict(id="f-2bf", names=[("1944-04-24", END, "2. hviterussiske front", "2. HRF", "2nd Belorussian Front", "2nd BF")],
         cmds=[("1944-04-24", "1944-06-06", "Gen.oberst I. J. Petrov"), ("1944-06-07", "1944-11-17", "Gen.oberst G. F. Zakharov"),
               ("1944-11-17", END, "Marsjalk K. K. Rokossovskij")],
         desc=("Mogiljov i Bagration, Narew, Øst-Preussen, Pommern og Mecklenburg.", "Mogilev in Bagration, the Narew, East Prussia, Pomerania and Mecklenburg."),
         fate=("Møtte britiske styrker ved Wismar i mai 1945.", "Met British forces at Wismar in May 1945.")),
    dict(id="f-4uf", names=[("1944-08-05", END, "4. ukrainske front", "4. UF", "4th Ukrainian Front", "4th UF")],
         cmds=[("1944-08-05", "1945-03-26", "Armégeneral I. J. Petrov"), ("1945-03-26", END, "Armégeneral A. I. Jerjomenko")],
         desc=("Karpatene, Slovakia og Mähren 1944–45.", "The Carpathians, Slovakia and Moravia 1944–45."),
         fate=("I Tsjekkoslovakia ved krigsslutt.", "In Czechoslovakia at the end of the war.")),
]
FRONT_IDS = {f["id"] for f in FRONTS}


# ------------------------------------------------------------------ sjefer: én språknøytral form (engelsk translitterasjon og grad),
# slik de tyske sjefene alltid står med tyske grader
_INIT = {"I. J. Petrov": "I. Ye. Petrov", "R. J. Malinovskij": "R. Ya. Malinovskij", "F. J. Kostenko": "F. Ya. Kostenko",
         "J. V. Novoselskij": "Yu. V. Novoselskij", "N. J. Tsjibisov": "N. Ye. Tsjibisov", "V. J. Katsjalov": "V. Ya. Katsjalov",
         "M. J. Katukov": "M. Ye. Katukov", "N. J. Berzarin": "N. E. Berzarin", "N. J. Kiritsjenko": "N. Ya. Kiritsjenko",
         "J. T. Tsjerevitsjenko": "Ya. T. Tsjerevitsjenko", "K. J. Vorosjilov": "K. Ye. Vorosjilov"}
_NAMES = {"Jerjomenko": "Yeryomenko", "Zjukov": "Zhukov", "Bagramjan": "Bagramyan", "Tjulenev": "Tyulenev", "Malinovskij": "Malinovsky",
          "Gorodnjanskij": "Gorodnyansky", "Rjabysjev": "Ryabyshev", "Tsjistjakov": "Chistyakov", "Muzytsjenko": "Muzychenko",
          "Novoselskij": "Novoselsky", "Rokossovskij": "Rokossovsky", "Purkajev": "Purkayev", "Rejter": "Reiter", "Jefremov": "Yefremov",
          "Tsjibisov": "Chibisov", "Kurotsjkin": "Kurochkin", "Katsjalov": "Kachalov", "Kravtsjenko": "Kravchenko", "Zjadov": "Zhadov",
          "Galitskij": "Galitsky", "Tsjujkov": "Chuikov", "Jegorov": "Yegorov", "Fedjuninskij": "Fedyuninsky", "Aleksejenko": "Alekseyenko",
          "Khatskilevitsj": "Khatskilevich", "Tsjernjavskij": "Chernyavsky", "Kiritsjenko": "Kirichenko", "Sjestopalov": "Shestopalov",
          "Akhljustin": "Akhlyustin", "Krivosjein": "Krivoshein", "Jusjkevitsj": "Yushkevich", "Sjumilov": "Shumilov",
          "Tsjerevitsjenko": "Cherevichenko", "Tsjernjakhovskij": "Chernyakhovsky", "Sokolovskij": "Sokolovsky", "Vasilevskij": "Vasilevsky",
          "Vorosjilov": "Voroshilov", "Timosjenko": "Timoshenko", "Budjonnyj": "Budyonny", "Leljusjenko": "Lelyushenko"}
_RANKS = [("marsjalk av panservåpenet", "Marshal of Armoured Troops"), ("Armégeneral", "Army Gen."), ("armégeneral", "Army Gen."),
          ("Marsjalk", "Marshal"), ("marsjalk", "Marshal"), ("Gen.ltn.", "Lt.-Gen."), ("gen.ltn.", "Lt.-Gen."),
          ("Gen.oberst", "Col.-Gen."), ("gen.oberst", "Col.-Gen."), ("Gen.major", "Maj.-Gen.")]


def cmd_en(s):
    for a, b in _INIT.items():
        s = s.replace(a, b)
    for a, b in _NAMES.items():
        s = s.replace(a, b)
    for a, b in _RANKS:
        s = s.replace(a, b)
    return s
