"""Våpen og materiell.

To slags tall – holdes strengt adskilt i database og visning:
  * ACTUAL (faktisk beholdning): dokumentert for den enkelte avdeling på en dato.
    v0.2: stridsvogner og panserbiler for alle panserdivisjoner 22.06.1941.
  * AUTHORIZED (autorisert oppsett, KStN): standardoppsett for en divisjonstype.
    Koblet til hver divisjon via unit_establishment, med avdelingsvise avvik (overrides).

Kilder:
  panzerworld-1941  – stridsvogner per Panzer-Regiment 22.06.1941 (kilden oppgir Jentz 1996 som grunnlag)
  ww2weapons-oob    – stridsvogner, panserbiler og 15 cm sIG 33 (Sfl.) per divisjon
  askey-toe         – Nigel Askey / operationbarbarossa.net: TOE for infanteridivisjon (1. Welle) og panserdivisjon, juni 1941
  wiki-divisions    – Wikipedia «List of German divisions in WWII»: 17 734 mann i infanteridivisjon juni 1941
"""

SOURCES = [
    dict(id="panzerworld-1941", kind="web", role="used", title="Panzerworld: Barbarossa, 1941 – Armored Order of Battle (bygger på Jentz 1996)",
         archive=None, signature=None, url="https://panzerworld.com/barbarossa-1941",
         note="Stridsvogner per Panzer-Regiment 22.06.1941. Hovedkilde for stridsvogntall."),
    dict(id="askey-toe", kind="web", role="used",
         title="N. Askey, operationbarbarossa.net: TOE for 1st Wave Infantry Divisions og Panzer Divisions (juni 1941)",
         archive=None, signature=None, url="https://operationbarbarossa.net/wp-content/uploads/2014/07/1st-Wave-Inf-Div-Variations.pdf",
         note="Autoriserte divisjonstotaler og avvik for enkeltdivisjoner. Panserdivisjonens tabell: TOE-Pz-Divs-Gen-Structure-2.pdf."),
    dict(id="wiki-divisions", kind="web", role="used", title="Wikipedia: List of German divisions in World War II",
         archive=None, signature=None, url="https://en.wikipedia.org/wiki/List_of_German_divisions_in_World_War_II",
         note="Personellstyrke 17 734 for infanteridivisjon juni 1941."),
    dict(id="barch-zustandsberichte", kind="archive", role="pointer",
         title="Zustandsberichte / Stärkemeldungen (divisjonenes tilstandsrapporter) i RH 26/27/28 og armeenes Ia/IIa-akter",
         archive="Bundesarchiv-Militärarchiv", signature="RH 26-<nr>, RH 27-<nr>, RH 20-<nr>", url=None,
         note="Primærkilde for FAKTISK beholdning av artilleri, kjøretøy og personell per divisjon og måned. Neste importtrinn."),
]

# (id, kategori, navn, tysk betegnelse, kaliber mm, beskrivelse, sortering)
TYPES = [
    ("personnel", "personell", "Personell", "Kopfstärke", None, "Autorisert styrke (offiserer, underoffiserer, mannskaper og tjenestemenn).", 1),
    # stridsvogner
    ("pz1", "stridsvogn", "Panzer I", "Pz.Kpfw. I", 7.92, "Lett stridsvogn, to MG 13. Opprinnelig skolevogn; foreldet i 1941.", 10),
    ("pz2", "stridsvogn", "Panzer II", "Pz.Kpfw. II", 20, "Lett stridsvogn med 2 cm KwK 30/38. Brukt til oppklaring.", 11),
    ("pz3_37", "stridsvogn", "Panzer III (3,7 cm)", "Pz.Kpfw. III (3,7 cm KwK)", 37, "Middels stridsvogn med 3,7 cm KwK 36 L/45.", 12),
    ("pz3_50", "stridsvogn", "Panzer III (5 cm)", "Pz.Kpfw. III (5 cm KwK)", 50, "Middels stridsvogn med 5 cm KwK 38 L/42. Hovedstridsvogn i 1941.", 13),
    ("pz4", "stridsvogn", "Panzer IV", "Pz.Kpfw. IV (7,5 cm KwK L/24)", 75, "Støttestridsvogn med kort 7,5 cm kanon, først og fremst for sprenggranat.", 14),
    ("pz35t", "stridsvogn", "Panzer 35(t)", "Pz.Kpfw. 35(t)", 37, "Tsjekkoslovakisk LT vz. 35 med 3,7 cm kanon. Bare i 6. Panzer-Division.", 15),
    ("pz38t", "stridsvogn", "Panzer 38(t)", "Pz.Kpfw. 38(t)", 37, "Tsjekkoslovakisk LT vz. 38 med 3,7 cm kanon. Pålitelig, men lett pansret.", 16),
    ("pzbef", "stridsvogn", "Befalsstridsvogner", "Pz.Bef.Wg. (I, III, 35(t), 38(t))", None, "Kommandovogner med ekstra radio. De fleste uten hovedkanon.", 17),
    ("sig33sf", "selvdrevet skyts", "15 cm sIG 33 på Panzer I-understell", "15 cm sIG 33 (Sfl.) auf Pz.Kpfw. I", 150, "Tungt infanteriskyts på beltevogn (s.I.G.-Kp. 701–706).", 20),
    # panserbiler og pansrede personellkjøretøy
    ("panzerspaeh", "panserbil", "Panserbiler (alle typer)", "Panzerspähwagen", None, "Oppklarings- og sambandsvogner (Sd.Kfz. 221/222/223/231/232/247/260/261/263).", 30),
    ("sdkfz221_223", "panserbil", "Lette panserbiler Sd.Kfz. 221/222/223", "le. Panzerspähwagen", None, "Firehjuls oppklaringsvogner med MG eller 2 cm kanon.", 31),
    ("sdkfz231_232", "panserbil", "Tunge panserbiler Sd.Kfz. 231/232", "s. Panzerspähwagen (8-Rad)", 20, "Åttehjuls oppklaringsvogner med 2 cm KwK.", 32),
    ("sdkfz247", "panserbil", "Sd.Kfz. 247", "s. gep. Personenkraftwagen", None, "Pansret stabsvogn.", 33),
    ("sdkfz260_261", "panserbil", "Radiopanserbiler Sd.Kfz. 260/261", "Panzerfunkwagen", None, "Sambandsvogner.", 34),
    ("sdkfz263", "panserbil", "Sd.Kfz. 263", "Panzerfunkwagen (8-Rad)", None, "Tung sambandsvogn.", 35),
    ("sdkfz250", "pansret personellkjøretøy", "Sd.Kfz. 250", "le. Schützenpanzerwagen", None, "Lett halvbelte-personellkjøretøy. Autorisert; i 1941 bare delvis utlevert.", 40),
    ("sdkfz251", "pansret personellkjøretøy", "Sd.Kfz. 251", "m. Schützenpanzerwagen", None, "Middels halvbelte-personellkjøretøy for en infanterigruppe. Autorisert; i 1941 som regel bare én bataljon per divisjon.", 41),
    # artilleri
    ("lefh18", "artilleri", "10,5 cm lett felthaubits 18", "10,5 cm leFH 18", 105, "Standard felthaubits i divisjonsartilleriet. Rekkevidde ca. 10,7 km.", 50),
    ("sfh18", "artilleri", "15 cm tung felthaubits 18", "15 cm sFH 18", 150, "Tung felthaubits. Rekkevidde ca. 13,3 km.", 51),
    ("sfh18_k18", "artilleri", "15 cm sFH 18 / 10 cm K 18 (tung avdeling)", "s.Abt.: sFH 18 und 10 cm K 18", None, "Den tunge artilleriavdelingen i panserdivisjonen. Kilden skiller ikke typene.", 52),
    ("leig18", "infanteriskyts", "7,5 cm lett infanteriskyts 18", "7,5 cm leIG 18", 75, "Lett støtteskyts i regimentenes 13. kompani.", 55),
    ("sig33", "infanteriskyts", "15 cm tungt infanteriskyts 33", "15 cm sIG 33", 150, "Tungt støtteskyts i regimentenes 13. kompani.", 56),
    # panservern
    ("pak36", "panservern", "3,7 cm panservernkanon 36", "3,7 cm PaK 36", 37, "Standard panservernkanon. Virkningsløs mot T-34 og KV.", 60),
    ("pak38", "panservern", "5 cm panservernkanon 38", "5 cm PaK 38", 50, "Ny og kraftigere panservernkanon, i små antall i 1941.", 61),
    ("pzb39", "panservern", "Panserrifle (Pz.B. 38/39)", "Panzerbüchse 38/39", 7.92, "Lett panservernvåpen for infanteriet.", 62),
    # bombekastere og MG
    ("grw36", "bombekaster", "5 cm lett bombekaster 36", "5 cm leGrW 36", 50, "Tropps-bombekaster.", 70),
    ("grw34", "bombekaster", "8 cm bombekaster 34", "8 cm sGrW 34", 81, "Bataljonens tunge bombekaster.", 71),
    ("lmg", "maskingevær", "Lette maskingevær (MG 34)", "le.MG 34", 7.92, "MG 34 på tofot.", 75),
    ("hmg", "maskingevær", "Tunge maskingevær (MG 34 på lavett)", "s.MG 34", 7.92, "MG 34 på lavett 34.", 76),
    # kjøretøy og trekk
    ("lkw", "kjøretøy", "Lastebiler", "Lastkraftwagen", None, "Alle størrelser.", 80),
    ("pkw", "kjøretøy", "Lette kjøretøy / personbiler", "Personenkraftwagen", None, "", 81),
    ("zgkw_le", "kjøretøy", "Lette halvbelte-traktorer (Sd.Kfz. 10/11)", "le. Zugkraftwagen", None, "Trekkvogn for panservern og lett artilleri.", 82),
    ("zgkw_m", "kjøretøy", "Middels halvbelte-traktorer (Sd.Kfz. 7)", "m. Zugkraftwagen", None, "Trekkvogn for tungt artilleri.", 83),
    ("zgkw_s", "kjøretøy", "Tunge halvbelte-traktorer (Sd.Kfz. 9)", "s. Zugkraftwagen", None, "Bergingsvogn.", 84),
    ("krad", "kjøretøy", "Motorsykler", "Krafträder", None, "", 85),
    ("gespanne", "hester", "Hestespann", "Gespanne", None, "Antall spann (ikke antall hester). Infanteridivisjonen var i hovedsak hestetrukket.", 90),
]

# Autoriserte oppsett (KStN). Tall fra askey-toe hvis ikke annet er oppgitt.
ESTABLISHMENTS = [
    dict(id="kstn-id-1w-1941", name="Infanteridivisjon, 1. Welle (juni 1941)", unit_kind="division:infantry",
         valid_from="1941-06-01", valid_to="1942-01-01", basis="authorized", source="askey-toe",
         note="Standardoppsett for 1. Welle. Divisjonene 5, 6, 15, 23, 24, 26 og 31 fulgte det i hovedsak (avvik per divisjon er lagt inn). Personell fra wiki-divisions.",
         items=[("personnel", 17734, "Kilde: wiki-divisions"), ("lmg", 435, None), ("hmg", 112, None), ("pzb39", 90, None),
                ("grw36", 84, None), ("grw34", 54, None), ("pak36", 66, None), ("pak38", 6, None), ("leig18", 20, None),
                ("sig33", 6, None), ("lefh18", 36, None), ("sfh18", 12, None), ("zgkw_le", 12, None), ("zgkw_m", 2, None),
                ("gespanne", 1189, None), ("lkw", 516, None), ("pkw", 237, None)]),
    dict(id="typ-id-other-1941", name="Infanteridivisjon, senere bølger (typisk oppsett, juni 1941)", unit_kind="division:infantry",
         valid_from="1941-06-01", valid_to="1942-01-01", basis="typical", source="askey-toe",
         note="TYPISK – samme tall som 1. Welle-oppsettet, brukt som tilnærming. Divisjoner fra senere bølger avvek ofte, med erobret materiell, færre motorkjøretøy og andre panservernkanoner. Må verifiseres mot Zustandsberichte.",
         items=None),  # kopierer 1. Welle under bygging
    dict(id="kstn-pd-1941", name="Panserdivisjon (juni 1941, uten stridsvogner)", unit_kind="division:armour",
         valid_from="1941-06-01", valid_to="1942-01-01", basis="authorized", source="askey-toe",
         note="Autorisert oppsett for resten av divisjonen. Stridsvognene står som faktisk beholdning per divisjon. I 1941 hadde de fleste divisjoner langt færre SPW (Sd.Kfz. 250/251) enn autorisert. Kilden oppgir «over 1350 motorsykler».",
         items=[("lmg", 250, None), ("hmg", 74, None), ("grw36", 48, None), ("grw34", 30, None), ("pak36", 42, None), ("pak38", 9, None),
                ("leig18", 20, None), ("lefh18", 24, None), ("sfh18_k18", 12, "Kilden oppgir 12 «150mm How»; omfatter trolig også 10 cm K 18"),
                ("sdkfz221_223", 20, "221: 8, 222: 8, 223: 4"), ("sdkfz231_232", 6, None), ("sdkfz247", 3, None),
                ("sdkfz260_261", 29, None), ("sdkfz263", 12, None), ("sdkfz250", 52, None), ("sdkfz251", 150, None),
                ("zgkw_le", 59, None), ("zgkw_m", 37, None), ("zgkw_s", 2, None), ("lkw", 1522, None), ("pkw", 782, None)]),
]

FIRST_WAVE = {1, 5, 6, 7, 8, 9, 11, 12, 15, 17, 21, 22, 23, 24, 26, 28, 30, 31, 32, 34, 35, 44, 45, 46, 50, 72}  # niehorster-1welle

# Avvik fra 1. Welle-oppsettet per divisjon (askey-toe)
ID_OVERRIDES = {
    "id-1": {"lmg": 441}, "id-11": {"lmg": 441}, "id-9": {"lmg": 439}, "id-12": {"lmg": 434, "grw36": 51},
    "id-17": {"lmg": 453, "pzb39": 95}, "id-23": {"lmg": 485, "hmg": 114, "pzb39": 96}, "id-31": {"lmg": 442, "pzb39": 96},
    "id-32": {"pak36": 75, "pak38": 0}, "id-30": {"pak36": 75, "pak38": 0}, "id-50": {"pak36": 75, "pak38": 0},
}
ID_OVERRIDE_NOTES = {
    "id-12": "To bataljoner i IR 48.", "id-23": "Inkl. forsyningstropper.",
    "id-32": "Bare PaK 36; 12 per regimentets panservernkompani.",
    "id-30": "12 PaK 36 per regimentets panservernkompani i stedet for 9 PaK 36 + 2 PaK 38.",
    "id-50": "12 PaK 36 per regimentets panservernkompani; enkelte kompanier hadde PaK 38 i stedet for PaK 36.",
    "id-72": "Enkelte panservernkompanier hadde PaK 38 i stedet for PaK 36 (antall ikke oppgitt).",
}

# Faktisk beholdning 22.06.1941 per panserdivisjon.
# (pz1, pz2, pz3_37, pz3_50, pz4, pz35t, pz38t, pzbef, panserbiler, sig33sf)
TANKS_1941 = {
    "pd-1": (0, 43, 0, 71, 20, 0, 0, 11, 58, 6),
    "pd-3": (0, 58, 29, 81, 32, 0, 0, 15, 75, 0),
    "pd-4": (0, 44, 31, 74, 20, 0, 0, 8, 70, 0),
    "pd-6": (0, 47, 0, 0, 30, 155, 0, 13, 60, 0),
    "pd-7": (0, 53, 0, 0, 30, 0, 167, 15, None, 6),
    "pd-8": (0, 49, 0, 0, 30, 0, 118, 15, 59, 0),
    "pd-9": (8, 32, 11, 60, 20, 0, 0, 12, 47, 6),
    "pd-10": (0, 45, 0, 105, 20, 0, 0, 12, 80, 6),
    "pd-11": (0, 44, 24, 47, 20, 0, 0, 8, 45, 0),
    "pd-12": (40, 33, 0, 0, 30, 0, 109, 8, 67, 0),
    "pd-13": (0, 45, 27, 44, 20, 0, 0, 13, 43, 0),
    "pd-14": (0, 45, 15, 56, 20, 0, 0, 11, 49, 0),
    "pd-16": (0, 45, 23, 48, 20, 0, 0, 10, 53, 0),
    "pd-17": (12, 44, 0, 106, 30, 0, 0, 10, 61, 0),
    "pd-18": (6, 50, 99, 15, 36, 0, 0, 12, 61, 0),
    "pd-19": (42, 35, 0, 0, 30, 0, 110, 11, 69, 0),
    "pd-20": (44, 31, 0, 0, 31, 0, 121, 2, None, 0),
}
# Der kildene spriker: hvilken verdi som er brukt, og hva den andre kilden oppgir
TANK_NOTES = {
    "pd-3": {"pz4": "Brukt ww2weapons (32); panzerworld oppgir 20", "pzbef": "Brukt ww2weapons (15); panzerworld oppgir 8",
             "pz2": "Brukt panzerworld (58); ww2weapons oppgir 59"},
    "pd-4": {"pz3_37": "Brukt ww2weapons (31); panzerworld oppgir 37", "pz2": "Brukt panzerworld (44); ww2weapons oppgir 51"},
    "pd-6": {"pz4": "Brukt ww2weapons (30); panzerworld oppgir 20"},
    "pd-7": {"pz2": "Brukt panzerworld (53); ww2weapons oppgir 55"},
    "pd-10": {"pz2": "Brukt panzerworld (45); ww2weapons oppgir 47"},
    "pd-12": {"pz2": "Brukt panzerworld (33); ww2weapons oppgir 34"},
    "pd-17": {"pz2": "Brukt panzerworld (44); ww2weapons oppgir 45"},
}
TANK_COLS = ["pz1", "pz2", "pz3_37", "pz3_50", "pz4", "pz35t", "pz38t", "pzbef"]
TANK_GENERAL_NOTE = ("Stridsvogner i Panzer-Regimentet ifølge panzerworld, som oppgir Jentz (1996) blant kildene. ww2weapons oppgir i tillegg "
                     "om lag 10–11 Pz I per divisjon, trolig utenfor regimentet. Panserbiler og 15 cm sIG 33 (Sfl.) er hentet fra ww2weapons. "
                     "For 7. og 20. PD er panserbiltallet uklart i kilden og derfor utelatt.")
