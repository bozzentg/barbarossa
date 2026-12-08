"""Samlet styrke og tap på østfronten over tid (statistikkvisningen).

Personell: Glantz & House, tabell C (utvidet utgave), gjengitt på Matrix Games-forumet. 26 datoer.
Materiell (stridsvogner/stormkanoner, kanoner/bombekastere, kampfly): sovjetiske offisielle tall fra
Store sovjetiske encyclopedi (БСЭ, 3. utg.) og, for 22.06.1941, Meltjukhov (2000).
Tap: Krivosheev 1997 (sovjetiske, per kvartal) og Overmans (tyske døde på østfronten, per år).

Sider: de = tyske styrker på østfronten, axis_allies = Tysklands allierte, axis = Tyskland og allierte samlet,
su = Den røde armé (styrker ved fronten / operativ armé).
Appen interpolerer lineært mellom rapporterte datoer og merker alltid om et tall er rapportert eller interpolert.
"""

SOURCES = [
    dict(id="glantz-house-table-c", kind="web", role="used",
         title="Glantz & House: When Titans Clashed (utvidet utg.), tabell C «Comparative Strengths of Combat Forces, Eastern Front, 1941–1945», gjengitt på Matrix Games-forumet",
         title_en="Glantz & House: When Titans Clashed (rev. ed.), Table C 'Comparative Strengths of Combat Forces, Eastern Front, 1941–1945', reproduced on the Matrix Games forum",
         archive=None, signature=None, url="https://forums.matrixgames.com/viewtopic.php?p=2849534",
         note="Forumsinnlegget gjengir tabellen. Grunnlaget som oppgis er blant annet Ziemke (1968), Fremde Heere Ost og Krivosheev (1993). Bør kontrolleres mot boken.",
         note_en="The forum post reproduces the table. The basis it lists includes Ziemke (1968), Fremde Heere Ost and Krivosheev (1993). Should be checked against the book."),
    dict(id="bse-gpw", kind="reference", role="used",
         title="Store sovjetiske encyclopedi (3. utg.): «Великая Отечественная война Советского Союза 1941–45»",
         title_en="Great Soviet Encyclopedia (3rd ed.): 'Великая Отечественная война Советского Союза 1941–45'",
         archive=None, signature=None, url="https://www.booksite.ru/fulltext/1/001/008/003/823.htm",
         note="Sovjetiske offisielle tall. De regner Tysklands allierte med og oppgir høyere tall for aksemaktene enn tyske kilder.",
         note_en="Official Soviet figures. They include Germany's allies and give higher figures for the Axis than German sources."),
    dict(id="meltyukhov-2000", kind="book", role="used",
         title="M. Meltjukhov: Upusjtsjennyj sjans Stalina (2000), tabell 47 – gjengitt i russisk Wikipedia (eldre versjon)",
         title_en="M. Meltyukhov: Upushchenny shans Stalina (2000), table 47 – reproduced in Russian Wikipedia (older version)",
         archive=None, signature=None, url="https://dic.academic.ru/dic.nsf/ruwiki/828645",
         note="Gjelder 22.06.1941 og de vestlige militærdistriktene. Nyere versjoner av artikkelen gir 4364 tyske stridsvogner og 4 329 500 mann.",
         note_en="Applies to 22 June 1941 and the western military districts. Newer versions of the article give 4,364 German tanks and 4,329,500 men."),
    dict(id="wiki-soviet-casualties", kind="web", role="used", title="Wikipedia: World War II casualties of the Soviet Union", archive=None, signature=None,
         url="https://en.wikipedia.org/wiki/World_War_II_casualties_of_the_Soviet_Union",
         note="Tabellen «Casualties 1941–1945 According to Field Reports» etter Krivosheev (1997).",
         note_en="The table 'Casualties 1941–1945 According to Field Reports' after Krivosheev (1997)."),
    dict(id="wiki-german-casualties", kind="web", role="used", title="Wikipedia: German casualties in World War II", archive=None, signature=None,
         url="https://en.wikipedia.org/wiki/German_casualties_in_World_War_II",
         note="Rüdiger Overmans' tall for tyske militære døde på østfronten per år.",
         note_en="Rüdiger Overmans' figures for German military dead on the Eastern Front by year."),
]

GH = "glantz-house-table-c"
# dato, Den røde armé ved fronten, tyske styrker på østfronten, allierte (None = ikke oppgitt), sovjetisk tall anslått?
PERSONNEL = [
    ("1941-06-22", 2_680_000, 3_050_000, 650_000, False),
    ("1941-09-11", 3_463_000, 3_315_000, 650_000, False),
    ("1941-11-01", 2_200_000, 2_800_000, 650_000, False),
    ("1941-12-01", 4_197_000, 2_700_000, 640_000, False),
    ("1942-03-07", 4_663_697, 2_500_000, 890_000, False),
    ("1942-05-05", 5_449_898, 2_550_000, 950_000, False),
    ("1942-06-07", 5_313_000, 2_600_000, 1_030_000, False),
    ("1942-07-05", 5_647_000, 2_600_000, 1_050_000, False),
    ("1942-08-06", 5_772_000, 2_500_000, 1_050_000, False),
    ("1942-10-07", 5_912_000, 2_490_000, 1_048_000, False),
    ("1942-11-01", 6_124_000, 2_400_000, 1_000_000, False),
    ("1943-02-02", 6_101_000, 2_200_000, 700_000, False),
    ("1943-04-03", 5_792_000, 2_732_000, 600_000, False),
    ("1943-07-09", 6_724_000, 3_403_000, 550_000, False),
    ("1943-07-27", 6_903_000, 3_064_000, 550_000, False),
    ("1943-10-14", 6_600_000, 2_498_000, 500_000, True),
    ("1944-03-12", 6_394_000, 2_336_000, 498_000, False),
    ("1944-05-01", 6_425_000, 2_460_000, 850_000, False),
    ("1944-07-01", 6_800_000, 1_996_000, 974_000, True),
    ("1944-09-01", 6_600_000, 2_042_000, 451_000, True),
    ("1944-10-01", 6_600_000, 1_790_138, 320_000, True),
    ("1944-11-01", 6_500_000, 2_030_000, 190_000, True),
    ("1945-01-01", 6_532_000, 2_230_000, 100_000, False),
    ("1945-03-01", 6_332_000, 2_000_000, 100_000, False),
    ("1945-04-01", 6_410_000, 1_960_000, None, False),
    ("1945-05-08", 5_700_000, 1_510_000, None, False),
]
PERSONNEL_NOTES = {
    ("1941-06-22", "su"): ("Bare de vestlige militærdistriktene. Hele Den røde armé: ca. 5,5 millioner.",
                           "Western military districts only. The whole Red Army: about 5.5 million."),
    ("1941-06-22", "axis_allies"): ("500 000 finner og 150 000 rumenere.", "500,000 Finns and 150,000 Romanians."),
    ("1942-06-07", "axis_allies"): ("430 000 finner og 600 000 rumenere, ungarere og italienere.", "430,000 Finns and 600,000 Romanians, Hungarians and Italians."),
    ("1943-07-09", "de"): ("Tyske tall per 20.07.1943, trolig styrken før Kursk.", "German figures as of 20 July 1943, probably the pre-Kursk strength."),
    ("1944-03-12", "de"): ("Tyske tall per 01.04.1944.", "German figures as of 1 April 1944."),
}
DE_NOTE = ("Tyske styrker på østfronten, uten Nord-Norge (67 000–90 000).", "German forces on the Eastern Front, excluding northern Norway (67,000–90,000).")
SU_EST = ("Anslag i tabellen.", "Estimate in the table.")

BSE, MEL = "bse-gpw", "meltyukhov-2000"
# dato, side, stridsvogner og stormkanoner/SPG, kanoner og bombekastere, kampfly, kilde, anslått?, merknad
EQUIPMENT = [
    ("1941-06-22", "axis", 4_171, 42_601, 4_846, MEL, False,
     ("Tyskland og allierte mot de vestlige militærdistriktene.", "Germany and allies facing the western military districts.")),
    ("1941-06-22", "su", 15_687, 59_787, 10_743, MEL, False,
     ("De vestlige militærdistriktene. Mange stridsvogner og fly var utdaterte eller ikke operative.",
      "The western military districts. Many tanks and aircraft were obsolete or not operational.")),
    ("1942-05-01", "axis", 3_230, 43_000, 3_400, BSE, True, ("Mai 1942; tallene er oppgitt som «omkring».", "May 1942; the figures are given as 'about'.")),
    ("1942-05-01", "su", 4_065, 43_642, 3_164, BSE, False, ("Mai 1942, fronter og flåter.", "May 1942, fronts and fleets.")),
    ("1942-11-01", "axis", 6_600, 71_000, 3_500, BSE, True, ("November 1942, det høyeste i krigen ifølge kilden.", "November 1942, the highest of the war according to the source.")),
    ("1942-11-01", "su", 6_014, 72_500, 3_088, BSE, False, ("Begynnelsen av november 1942.", "Early November 1942.")),
    ("1943-07-01", "axis", 5_850, 54_330, 3_000, BSE, True, ("Starten på sommerfelttoget 1943.", "Start of the 1943 summer campaign.")),
    ("1943-07-01", "su", 9_580, 98_790, 8_293, BSE, False, ("Sommeren 1943.", "Summer 1943.")),
    ("1944-01-01", "axis", 5_400, 54_570, 3_073, BSE, False, ("Begynnelsen av 1944.", "Start of 1944.")),
    ("1944-06-01", "axis", 5_250, 48_635, 2_796, BSE, False, None),
    ("1944-06-01", "su", 7_753, 83_200, 11_800, BSE, False, None),
    ("1945-01-01", "axis", 4_000, 28_500, 2_000, BSE, True, ("Begynnelsen av 1945; stridsvogner og fly oppgitt som «omkring».", "Start of 1945; tanks and aircraft given as 'about'.")),
    ("1945-01-01", "su", 11_000, 91_400, 14_500, BSE, True, ("Begynnelsen av 1945, uten Leningradfronten og 37. armé.", "Start of 1945, excluding the Leningrad Front and the 37th Army.")),
]

KRIV = "wiki-soviet-casualties"
# Krivosheev 1997: uopprettelige tap (falne, savnede, fanget) og sårede/syke per kvartal
SOVIET_QUARTERS = [
    ("1941-06-22", "1941-09-30", 2_129_677, 687_626), ("1941-10-01", "1941-12-31", 1_007_996, 648_521),
    ("1942-01-01", "1942-03-31", 675_315, 1_179_457), ("1942-04-01", "1942-06-30", 842_898, 706_647),
    ("1942-07-01", "1942-09-30", 1_224_495, 1_283_062), ("1942-10-01", "1942-12-31", 515_508, 941_896),
    ("1943-01-01", "1943-03-31", 726_714, 1_425_692), ("1943-04-01", "1943-06-30", 191_904, 490_637),
    ("1943-07-01", "1943-09-30", 803_856, 2_060_805), ("1943-10-01", "1943-12-31", 589_955, 1_567_940),
    ("1944-01-01", "1944-03-31", 570_761, 1_572_742), ("1944-04-01", "1944-06-30", 344_258, 965_208),
    ("1944-07-01", "1944-09-30", 510_790, 1_545_442), ("1944-10-01", "1944-12-31", 338_082, 1_031_358),
    ("1945-01-01", "1945-03-31", 557_521, 1_594_635), ("1945-04-01", "1945-05-09", 243_296, 618_055),
]
OVM = "wiki-german-casualties"
# Overmans: tyske militære døde på østfronten (avrundet slik artikkelen gir dem)
GERMAN_YEARS = [
    ("1941-06-22", "1941-12-31", 302_000, False, None),
    ("1942-01-01", "1942-12-31", 507_000, False, None),
    ("1943-01-01", "1943-12-31", 701_000, False, None),
    ("1944-01-01", "1944-12-31", 1_233_000, False, None),
    ("1945-01-01", "1945-05-08", 820_000, True,
     ("Anslag: Overmans gir 1 230 045 døde i sluttkampene i Tyskland på begge fronter og regner omtrent to tredjedeler til østfronten.",
      "Estimate: Overmans gives 1,230,045 dead in the final battles in Germany on both fronts and attributes about two thirds to the Eastern Front.")),
]


def build():
    strength = []
    for date, su, de, al, su_est in PERSONNEL:
        for side, val, approx in (("su", su, su_est), ("de", de, False), ("axis_allies", al, False)):
            if val is None:
                continue
            note = PERSONNEL_NOTES.get((date, side)) or (SU_EST if (side == "su" and approx) else DE_NOTE if side == "de" and date == "1941-06-22" else None)
            strength.append(dict(date=date, side=side, category="personnel", value=val, approx=approx, source=GH,
                                 note=note[0] if note else None, note_en=note[1] if note else None))
    for date, side, tanks, guns, air, src, approx, note in EQUIPMENT:
        for cat, val in (("tanks", tanks), ("guns", guns), ("aircraft", air)):
            strength.append(dict(date=date, side=side, category=cat, value=val, approx=approx, source=src,
                                 note=note[0] if note else None, note_en=note[1] if note else None))
    losses = []
    for a, b, irr, ws in SOVIET_QUARTERS:
        losses.append(dict(**{"from": a}, to=b, side="su", kind="irrecoverable", value=irr, approx=False, source=KRIV,
                           note="Falne, døde av sår og sykdom, savnede og fanget (Krivosheev 1997).",
                           note_en="Killed, died of wounds and disease, missing and captured (Krivosheev 1997)."))
        losses.append(dict(**{"from": a}, to=b, side="su", kind="wounded_sick", value=ws, approx=False, source=KRIV, note=None, note_en=None))
    for a, b, v, approx, note in GERMAN_YEARS:
        losses.append(dict(**{"from": a}, to=b, side="de", kind="dead", value=v, approx=approx, source=OVM,
                           note=note[0] if note else "Militære døde på østfronten (Overmans).",
                           note_en=note[1] if note else "Military dead on the Eastern Front (Overmans)."))
    return strength, losses
