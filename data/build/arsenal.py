"""Flyvåpen, pansertall per type og våpenkatalog (v0.6).

* LUFTWAFFE: Oberkommando der Luftwaffe og luftflåtene i øst med navn, sjefer og hvilken armégruppe de støttet.
  Luftflåtene har ikke egne posisjoner; kartet plasserer dem skjematisk ved armégruppen de støttet (SUPPORT).
* STATISTIKK: Luftwaffe i øst (antall fly og fordeling på roller), tyske stridsvogner og stormkanoner per type
  og sovjetiske stridsvogner/selvdrevet skyts per klasse – alle med kilde per tall.
* KATALOG: våpen og materiell 1941–45 på begge sider, med år i tjeneste og lenke til en artikkel om våpenet.
Alle tekster er par (norsk, engelsk).
"""

SOURCES = [
    dict(id="murray-1983", kind="book", role="used",
         title="Williamson Murray: Strategy for Defeat. The Luftwaffe 1933–1945 (Air University Press 1983)",
         title_en="Williamson Murray: Strategy for Defeat. The Luftwaffe 1933–1945 (Air University Press, 1983)",
         archive=None, signature=None, url="https://www.ibiblio.org/hyperwar/AAF/AAF-Luftwaffe/AAF-Luftwaffe-3.html",
         note="Fly i øst 22.06.1941 (2770), sommeren 1942 (ca. 2750), juni og juli 1944 (2085 og 1760); tabell XIII: snittlig styrke per type juni–november 1941.",
         note_en="Aircraft in the East on 22 June 1941 (2,770), summer 1942 (about 2,750), June and July 1944 (2,085 and 1,760); table XIII: average strength by type June–November 1941."),
    dict(id="ww2weapons-lw-1945", kind="web", role="used",
         title="WW2 Weapons: Luftwaffe Orders of Battle 10. januar 1945",
         title_en="WW2 Weapons: Luftwaffe Orders of Battle, 10 January 1945",
         archive=None, signature=None, url="https://ww2-weapons.com/luftwaffe-orders-of-battle-january-1945/",
         note="Luftflotte 1, 4 og 6 per gruppe. Summene er regnet ut her (2030 fly, 1604 operative). Siden oppgir Price, Parsons og Piekalkiewicz som litteratur.",
         note_en="Luftflotten 1, 4 and 6 by group. The totals are summed here (2,030 aircraft, 1,604 serviceable). The page lists Price, Parsons and Piekalkiewicz as literature."),
    dict(id="panzerworld-panzerlage", kind="web", role="used",
         title="Panzerworld: Panzerlage (beholdning per armégruppe) 30.11.1944–5.4.1945",
         title_en="Panzerworld: Panzerlage (inventory by army group), 30 Nov 1944 – 5 Apr 1945",
         archive=None, signature=None, url="https://panzerworld.com/german-armor-inventory-army-groups",
         note="Transkripsjon av «Bestandsmeldungen über gepanzerte Kraftfahrzeuge» (BArch RH 3/368) og «Panzerlage Stand 5.4.45» (TsAMO 500-12450-183). Østfronten = armégruppene i øst, summert her; total beholdning (operative + verksted + underveis).",
         note_en="Transcription of «Bestandsmeldungen über gepanzerte Kraftfahrzeuge» (BArch RH 3/368) and «Panzerlage Stand 5.4.45» (TsAMO 500-12450-183). Eastern Front = the eastern army groups, summed here; total on hand (ready + repair + in transit)."),
    dict(id="ahf-rh10-62", kind="web", role="used",
         title="Axis History Forum: German tanks combat strength. Eastern front vs. total (BA-MA RH 10/62; Müller-Hillebrand)",
         title_en="Axis History Forum: German tanks combat strength. Eastern front vs. total (BA-MA RH 10/62; Müller-Hillebrand)",
         archive=None, signature="BA-MA RH 10/62", url="https://forum.axishistory.com/viewtopic.php?t=227538",
         note="Østfronten 30.06.1943 per type fra Generalinspekteur der Panzertruppen (RH 10/62); totalen 2825 stridsvogner og 997 stormkanoner fra Müller-Hillebrand, Das Heer III. Forumsgjengivelse – bør kontrolleres mot arkivet.",
         note_en="Eastern Front on 30 June 1943 by type from the Generalinspekteur der Panzertruppen (RH 10/62); the total of 2,825 tanks and 997 assault guns from Müller-Hillebrand, Das Heer III. Forum reproduction – should be checked against the archive."),
    dict(id="chris-intel-afv", kind="web", role="used",
         title="Christos Military and Intelligence Corner: Tank strength and losses – Eastern Front (2013)",
         title_en="Christos Military and Intelligence Corner: Tank strength and losses – Eastern Front (2013)",
         archive=None, signature=None, url="https://chris-intel-corner.blogspot.com/2013/01/tank-strength-and-losses-eastern-front.html",
         note="Sovjetiske stridsvogner og selvdrevet skyts ved fronten per klasse på sju datoer, fra «Velikaja Otetsjestvennaja vojna 1941–45. Dejstvujusjtsjaja armija» via Axis History Forum (uten Stavka-reserven). Tyske stormkanoner juni 1941 (272) er forfatterens tall etter Spielberger.",
         note_en="Soviet tanks and self-propelled guns at the front by class on seven dates, from «Velikaya Otechestvennaya Voina 1941–45. Deistvuyushchaya armiya» via the Axis History Forum (excluding the Stavka reserve). German assault guns in June 1941 (272) are the author's figure after Spielberger."),
    dict(id="wiki-luftflotten", kind="web", role="used",
         title="Wikipedia (en/de): Luftflotte 1, 2, 4 og 6; Oberkommando der Luftwaffe",
         title_en="Wikipedia (en/de): Luftflotte 1, 2, 4 and 6; Oberkommando der Luftwaffe",
         archive=None, signature=None, url="https://en.wikipedia.org/wiki/Luftflotte_4",
         note="Sjefer med datoer, oppstilling og nedleggelse. Hvilken armégruppe hver luftflåte støttet er satt ut fra artiklene og er skjematisk.",
         note_en="Commanders with dates, formation and disbandment. Which army group each air fleet supported is set from the articles and is schematic."),
    dict(id="wiki-weapons", kind="web", role="reference",
         title="Wikipedia: artikkel om hvert våpen (lenket i våpenkatalogen)",
         title_en="Wikipedia: an article for each weapon (linked in the weapons catalogue)",
         archive=None, signature=None, url="https://en.wikipedia.org/wiki/List_of_World_War_II_military_vehicles_of_Germany",
         note="År i tjeneste i katalogen er året våpenet ble tatt i bruk ved troppene, ikke første bruk på østfronten.",
         note_en="The year in service in the catalogue is the year the weapon entered service with the troops, not its first use on the Eastern Front."),
]

# ---------------------------------------------------------------- Luftwaffe
# (id, echelon, navn [(fra, til, navn, kort)], sjefer [(fra, til, navn)], beskrivelse (no, en))
LW_UNITS = [
    ("okl", "command", [("1941-06-22", "1945-05-09", "Oberkommando der Luftwaffe (OKL)", "OKL")],
     [("1941-06-22", "1945-04-24", "Reichsmarschall Hermann Göring"), ("1945-04-26", "1945-05-09", "GFM Robert Ritter von Greim")],
     ("Luftwaffens overkommando. Luftflåtene på østfronten sto under OKL, ikke under Hærens kommando, og samarbeidet med armégruppene.",
      "Supreme command of the Luftwaffe. The air fleets on the Eastern Front came under OKL, not the Army command, and cooperated with the army groups.")),
    ("lf1", "army", [("1941-06-22", "1945-04-16", "Luftflotte 1", "Lfl 1"), ("1945-04-16", "1945-05-09", "Luftwaffenkommando Kurland", "LwKdo Kurland")],
     [("1941-06-22", "1943-06-12", "GenOberst Alfred Keller"), ("1943-06-12", "1943-08-24", "GenOberst Günther Korten"),
      ("1943-08-24", "1945-04-16", "Gen. Kurt Pflugbeil")],
     ("Luftflåten i nord. Støttet Heeresgruppe Nord fra Øst-Preussen mot Leningrad, og til slutt i Kurland.",
      "The northern air fleet. Supported Army Group North from East Prussia towards Leningrad, and finally in Courland.")),
    ("lf2", "army", [("1941-06-22", "1941-11-15", "Luftflotte 2", "Lfl 2")],
     [("1941-06-22", "1941-11-15", "GFM Albert Kesselring")],
     ("Støttet Heeresgruppe Mitte i 1941, med II. og VIII. Fliegerkorps. Flyttet til Middelhavet 15. november 1941.",
      "Supported Army Group Centre in 1941 with II and VIII Fliegerkorps. Moved to the Mediterranean on 15 November 1941.")),
    ("lf4", "army", [("1941-06-22", "1945-04-21", "Luftflotte 4", "Lfl 4"), ("1945-04-21", "1945-05-09", "Luftwaffenkommando 4", "LwKdo 4")],
     [("1941-06-22", "1942-07-20", "GenOberst Alexander Löhr"), ("1942-07-20", "1943-09-04", "GFM Wolfram von Richthofen"),
      ("1943-09-04", "1944-08-18", "GenOberst Otto Deßloch"), ("1944-08-25", "1944-09-28", "Gen. Alexander Holle"),
      ("1944-09-28", "1945-04-21", "GenOberst Otto Deßloch")],
     ("Luftflåten i sør: Ukraina, Krim, Kaukasus og Stalingrad, senere Romania og Ungarn.",
      "The southern air fleet: Ukraine, the Crimea, the Caucasus and Stalingrad, later Romania and Hungary.")),
    ("lf6", "army", [("1942-04-01", "1943-05-05", "Luftwaffenkommando Ost", "LwKdo Ost"), ("1943-05-05", "1945-05-09", "Luftflotte 6", "Lfl 6")],
     [("1942-04-01", "1945-04-25", "GFM Robert Ritter von Greim"), ("1945-04-27", "1945-05-09", "GenOberst Otto Deßloch")],
     ("Luftwaffenkommando Ost ble dannet i Smolensk i april 1942 og ble Luftflotte 6 i mai 1943. Støttet midtavsnittet (Kursk, Bagration) og til slutt Schlesien og Böhmen.",
      "Luftwaffenkommando Ost was formed at Smolensk in April 1942 and became Luftflotte 6 in May 1943. Supported the central sector (Kursk, Bagration) and finally Silesia and Bohemia.")),
]
# hvilken armégruppe luftflåten støttet (skjematisk plassering på kartet): (enhet, fra, til, armégruppe)
SUPPORT = [
    ("lf1", "1941-06-22", "1945-05-09", "hgr-nord"),
    ("lf2", "1941-06-22", "1941-11-15", "hgr-mitte"),
    ("lf6", "1942-04-01", "1945-01-25", "hgr-mitte"),
    ("lf6", "1945-01-25", "1945-05-09", "hgr-don"),
    ("lf4", "1941-06-22", "1943-02-09", "hgr-sued"),
    ("lf4", "1943-02-09", "1944-03-31", "hgr-don"),
    ("lf4", "1944-03-31", "1945-05-09", "hgr-a"),
]

# ---------------------------------------------------------------- statistikk
# Luftwaffe i øst, antall fly: (dato, verdi, kilde, anslag, merknad no, merknad en)
LW_TOTAL = [
    ("1941-06-22", 2770, "murray-1983", False, "65 % av Luftwaffes frontstyrke.", "65% of the Luftwaffe's frontline strength."),
    ("1942-06-28", 2750, "murray-1983", True, "«Omtrent 2750» før sommeroffensiven 1942.", "«Approximately 2,750» before the 1942 summer offensive."),
    ("1944-06-15", 2085, "murray-1983", True, "Juni 1944 (dato i måneden ikke oppgitt).", "June 1944 (day of month not given)."),
    ("1944-07-31", 1760, "murray-1983", False, "Slutten av juli 1944, etter tapene under Bagration.", "End of July 1944, after the losses during Bagration."),
    ("1945-01-10", 2030, "ww2weapons-lw-1945", False, "Luftflotte 1, 4 og 6 (1604 operative).", "Luftflotten 1, 4 and 6 (1,604 serviceable)."),
]
# fordeling på roller: (dato, {kategori: antall}, kilde, merknad no, merknad en)
LW_ROLES = [
    ("1941-06-22", dict(lw_fighter=738, lw_ground=293, lw_bomber=836, lw_recon=561, lw_other=34), "murray-1983",
     "Snitt juni–november 1941 (tabell XIII): jagere 661 + tunge jagere 77, stuka 293, bombefly 836, oppklaring 561, kystfly 34.",
     "Average June–November 1941 (table XIII): fighters 661 + twin-engine fighters 77, Stukas 293, bombers 836, reconnaissance 561, coastal 34."),
    ("1945-01-10", dict(lw_fighter=478, lw_ground=826, lw_bomber=87, lw_recon=488, lw_other=151), "ww2weapons-lw-1945",
     "Jagere 478, slagfly 601 + nattslagfly 225, bombefly 87, oppklaring 488 (inkl. 30 sjøfly), transport 151.",
     "Fighters 478, ground attack 601 + night ground attack 225, bombers 87, reconnaissance 488 (incl. 30 maritime), transport 151."),
]
# tyske stridsvogner og stormkanoner i øst per type: (dato, {kategori: antall}, kilde, anslag, merknad no, merknad en)
DE_ARMOUR = [
    ("1941-06-22", dict(de_light=1675, de_pz3=966, de_pz4=439, de_other=210, de_ag=(272, "chris-intel-afv")), "panzerworld-1941", False,
     "17 panserdivisjoner (Jentz via Panzerworld): Panzer I 152, II 743, 35(t) 155, 38(t) 625; Panzer III 966; Panzer IV 439; befalsvogner 186 og 24 sIG 33 (Sfl.). Stormkanoner: ca. 272 (Spielberger).",
     "17 panzer divisions (Jentz via Panzerworld): Panzer I 152, II 743, 35(t) 155, 38(t) 625; Panzer III 966; Panzer IV 439; 186 command tanks and 24 sIG 33 (Sf). Assault guns: about 272 (Spielberger)."),
    ("1943-06-30", dict(de_light=129, de_pz3=894, de_pz4=908, de_panther=204, de_tiger=147, de_ag=916), "ahf-rh10-62", False,
     "RH 10/62 for juni 1943: Panzer II 116, 38(t) 13, Panzer III 894, Panzer IV kort 46 og lang 862, Panther 204, Tiger 147, StuG 916. Müller-Hillebrand gir 2825 stridsvogner og 997 stormkanoner (andre typer og telling).",
     "RH 10/62 for June 1943: Panzer II 116, 38(t) 13, Panzer III 894, Panzer IV short 46 and long 862, Panther 204, Tiger 147, StuG 916. Müller-Hillebrand gives 2,825 tanks and 997 assault guns (other types and counting)."),
    ("1944-11-30", dict(de_light=26, de_pz3=139, de_pz4=783, de_panther=727, de_tiger=259, de_ag=2248, de_td=1020), "panzerworld-panzerlage", False,
     "HGr A, Nord, Mitte og Süd. Panserjagere = selvdrevne panservernkanoner; i tillegg 580 selvdrevne artilleripjeser.",
     "Army Groups A, North, Centre and South. Tank destroyers = self-propelled anti-tank guns; in addition 580 self-propelled artillery pieces."),
    ("1944-12-30", dict(de_light=25, de_pz3=118, de_pz4=1031, de_panther=863, de_tiger=309, de_ag=2384), "panzerworld-panzerlage", False,
     "HGr A, Nord, Mitte og Süd. Selvdrevne panservernkanoner er ikke oppgitt for denne datoen.",
     "Army Groups A, North, Centre and South. Self-propelled anti-tank guns are not given for this date."),
    ("1945-01-15", dict(de_light=25, de_pz3=98, de_pz4=1046, de_panther=816, de_tiger=245, de_ag=2631), "panzerworld-panzerlage", False,
     "HGr Kurland, Weichsel, Nord, Mitte og Süd, like etter starten på Weichsel–Oder-offensiven.",
     "Army Groups Courland, Vistula, North, Centre and South, just after the start of the Vistula–Oder offensive."),
    ("1945-04-05", dict(de_pz3=18, de_pz4=369, de_panther=544, de_tiger=52, de_ag=1058, de_td=814, de_other=207), "panzerworld-panzerlage", True,
     "HGr Süd, Mitte, Weichsel, Nord og Kurland. Stormkanoner: StuG III 817, StuG IV ca. 155 (trykkfeil i kilden), StuH 86. Panserjagere: Hetzer 519, Panzer IV/70 270, Jagdpanther 25. Annet: Sturmpanzer/Nashorn 66, luftvernvogner 59, erobrede 82.",
     "Army Groups South, Centre, Vistula, North and Courland. Assault guns: StuG III 817, StuG IV about 155 (misprint in the source), StuH 86. Tank destroyers: Hetzer 519, Panzer IV/70 270, Jagdpanther 25. Other: Sturmpanzer/Nashorn 66, anti-aircraft tanks 59, captured 82."),
]
# Tyske stridsvogner + stormkanoner (+ panserjagere 1945) i øst, til grafen over panser: utledes av DE_ARMOUR, pluss Müller-Hillebrand 1943
DE_TANKS_TOTAL_OVERRIDE = {"1943-06-30": (3822, "ahf-rh10-62", "Müller-Hillebrand: 2825 stridsvogner + 997 stormkanoner.", "Müller-Hillebrand: 2,825 tanks + 997 assault guns.")}
# sovjetiske stridsvogner og selvdrevet skyts ved fronten per klasse (uten Stavka-reserven)
SU_ARMOUR = [  # dato, tunge, middels, lette, SU tunge, SU middels, SU lette
    ("1941-12-01", 212, 322, 1393, 0, 0, 0),
    ("1942-05-01", 660, 1291, 2025, 0, 0, 0),
    ("1942-11-01", 922, 2714, 3542, 0, 0, 0),
    ("1943-07-01", 893, 5492, 3447, 104, 174, 86),
    ("1944-01-01", 349, 2609, 1438, 139, 244, 523),
    ("1944-06-01", 467, 3766, 1147, 314, 152, 1565),
    ("1945-01-01", 976, 6059, 564, 504, 758, 3399),
]
# Datoer der GSE ikke har sovjetiske tall: total fra SU_ARMOUR legges inn i hovedserien for stridsvogner
SU_TANKS_FILL = ("1941-12-01", "1944-01-01")

# ---------------------------------------------------------------- våpenkatalog
W = "https://en.wikipedia.org/wiki/"
# (id, side, kategori, år i tjeneste, navn no, originalnavn, kaliber, lenke, beskrivelse no, navn en, beskrivelse en)
CATALOG = [
    # tyske stridsvogner (nye)
    ("pz4_long", "de", "stridsvogn", 1942, "Panzer IV (lang 7,5 cm)", "Pz.Kpfw. IV Ausf. F2–J", 75, W + "Panzer_IV",
     "Panzer IV med lang 7,5 cm KwK 40 fra 1942. Ryggraden i panserdivisjonene til krigens slutt.",
     "Panzer IV (long 7.5 cm)", "Panzer IV with the long 7.5 cm KwK 40 from 1942. The backbone of the panzer divisions until the end of the war."),
    ("panther", "de", "stridsvogn", 1943, "Panther (Panzer V)", "Pz.Kpfw. V Panther", 75, W + "Panther_tank",
     "Middels stridsvogn utviklet som svar på T-34. Første innsats ved Kursk i juli 1943.",
     "Panther (Panzer V)", "Medium tank developed in response to the T-34. First used at Kursk in July 1943."),
    ("tiger1", "de", "stridsvogn", 1942, "Tiger I", "Pz.Kpfw. VI Tiger Ausf. E", 88, W + "Tiger_I",
     "Tung stridsvogn med 8,8 cm KwK 36. Først brukt ved Leningrad i august 1942, i egne tunge panserbataljoner.",
     "Tiger I", "Heavy tank with the 8.8 cm KwK 36. First used near Leningrad in August 1942, in separate heavy tank battalions."),
    ("tiger2", "de", "stridsvogn", 1944, "Tiger II (Königstiger)", "Pz.Kpfw. Tiger Ausf. B", 88, W + "Tiger_II",
     "Krigens tyngste tyske stridsvogn i serieproduksjon, med 8,8 cm KwK 43. På østfronten fra august 1944 (Sandomierz).",
     "Tiger II (King Tiger)", "The heaviest German production tank of the war, with the 8.8 cm KwK 43. On the Eastern Front from August 1944 (Sandomierz)."),
    # stormkanoner og panserjagere
    ("stug3", "de", "stormkanon", 1940, "Sturmgeschütz III", "StuG III", 75, W + "Sturmgesch%C3%BCtz_III",
     "Stormkanon uten tårn på Panzer III-understell. Tysklands mest produserte pansrede kjøretøy; fra 1942 med lang kanon og viktig i panserverntjenesten.",
     "Sturmgeschütz III", "Turretless assault gun on the Panzer III chassis. Germany's most produced armoured vehicle; from 1942 with a long gun and important as a tank killer."),
    ("stug4", "de", "stormkanon", 1944, "Sturmgeschütz IV", "StuG IV", 75, W + "Sturmgesch%C3%BCtz_IV",
     "StuG III-overbygg på Panzer IV-understell, laget etter bombingen av Alkett-fabrikken i 1943.",
     "Sturmgeschütz IV", "StuG III superstructure on the Panzer IV chassis, built after the bombing of the Alkett factory in 1943."),
    ("marder3", "de", "panserjager", 1942, "Marder III", "Panzerjäger 38(t)", 75, W + "Marder_III",
     "Åpen panserjager med 7,5 cm Pak 40 (eller erobret sovjetisk 7,62 cm) på 38(t)-understell.",
     "Marder III", "Open-topped tank destroyer with the 7.5 cm Pak 40 (or a captured Soviet 7.62 cm gun) on the 38(t) chassis."),
    ("nashorn", "de", "panserjager", 1943, "Nashorn", "8,8 cm Pak 43/1 (Sd.Kfz. 164)", 88, W + "Nashorn",
     "Tung panserjager med 8,8 cm Pak 43 på åpent understell. Svært lang rekkevidde, tynt pansret.",
     "Nashorn", "Heavy tank destroyer with the 8.8 cm Pak 43 on an open chassis. Very long range, thin armour."),
    ("elefant", "de", "panserjager", 1943, "Elefant (Ferdinand)", "Panzerjäger Tiger (P)", 88, W + "Elefant",
     "90 tunge panserjagere bygd på Porsches Tiger-understell. Første innsats ved Kursk i juli 1943.",
     "Elefant (Ferdinand)", "90 heavy tank destroyers built on Porsche's Tiger chassis. First used at Kursk in July 1943."),
    ("jgpz4", "de", "panserjager", 1944, "Jagdpanzer IV / Panzer IV/70", "Jagdpanzer IV", 75, W + "Jagdpanzer_IV",
     "Lavt, godt skrånende pansret panserjager på Panzer IV-understell; fra august 1944 med lang 7,5 cm L/70 (Panzer IV/70).",
     "Jagdpanzer IV / Panzer IV/70", "Low, well-sloped tank destroyer on the Panzer IV chassis; from August 1944 with the long 7.5 cm L/70 (Panzer IV/70)."),
    ("hetzer", "de", "panserjager", 1944, "Hetzer", "Jagdpanzer 38", 75, W + "Jagdpanzer_38(t)",
     "Liten og billig panserjager på 38(t)-understell. Gikk fra 1944 til infanteridivisjonenes panserjagerkompanier; den vanligste i 1945.",
     "Hetzer", "Small and cheap tank destroyer on the 38(t) chassis. From 1944 issued to the infantry divisions' tank destroyer companies; the most common in 1945."),
    ("jagdpanther", "de", "panserjager", 1944, "Jagdpanther", "Jagdpanther (Sd.Kfz. 173)", 88, W + "Jagdpanther",
     "Panserjager med 8,8 cm Pak 43 på Panther-understell. Få eksemplarer; i øst særlig i 1945.",
     "Jagdpanther", "Tank destroyer with the 8.8 cm Pak 43 on the Panther chassis. Few built; in the East mainly in 1945."),
    ("sturmtiger", "de", "selvdrevet skyts", 1944, "Sturmtiger", "38 cm RW 61 auf Sturmmörser Tiger", 380, W + "Sturmtiger",
     "Tiger-understell med 38 cm rakettkaster for gatekamp. Første innsats under Warszawa-oppstanden i august 1944.",
     "Sturmtiger", "Tiger chassis with a 38 cm rocket launcher for street fighting. First used during the Warsaw Uprising in August 1944."),
    ("wespe", "de", "selvdrevet skyts", 1943, "Wespe", "10,5 cm leFH 18/2 (Sf.) auf Pz.Kpfw. II", 105, W + "Wespe",
     "Selvdrevet 10,5 cm felthaubits på Panzer II-understell i panserdivisjonenes artilleri. Første innsats ved Kursk.",
     "Wespe", "Self-propelled 10.5 cm field howitzer on the Panzer II chassis in the panzer divisions' artillery. First used at Kursk."),
    ("hummel", "de", "selvdrevet skyts", 1943, "Hummel", "15 cm sFH 18/1 (Sf.)", 150, W + "Hummel_(vehicle)",
     "Selvdrevet 15 cm tung felthaubits. Første innsats ved Kursk.",
     "Hummel", "Self-propelled 15 cm heavy field howitzer. First used at Kursk."),
    # artilleri og panservern
    ("pak40", "de", "panservern", 1942, "7,5 cm panservernkanon 40", "7,5 cm Pak 40", 75, W + "7.5_cm_Pak_40",
     "Standard tysk panservernkanon fra 1942; kunne ødelegge T-34 og KV på normale avstander.",
     "7.5 cm Pak 40 anti-tank gun", "The standard German anti-tank gun from 1942; could knock out the T-34 and KV at normal ranges."),
    ("pak43", "de", "panservern", 1943, "8,8 cm panservernkanon 43", "8,8 cm Pak 43", 88, W + "8.8_cm_Pak_43",
     "Krigens kraftigste tyske panservernkanon, også i Nashorn, Elefant, Jagdpanther og Tiger II.",
     "8.8 cm Pak 43 anti-tank gun", "The most powerful German anti-tank gun of the war, also in the Nashorn, Elefant, Jagdpanther and Tiger II."),
    ("flak88", "de", "luftvern", 1936, "8,8 cm luftvernkanon", "8,8 cm Flak 18/36/37", 88, W + "8.8_cm_Flak_18/36/37/41",
     "Luftvernkanon som også ble brukt mot stridsvogner, særlig i 1941 mot KV og T-34.",
     "8.8 cm anti-aircraft gun", "Anti-aircraft gun also used against tanks, especially in 1941 against the KV and T-34."),
    ("nebelwerfer", "de", "rakettartilleri", 1941, "15 cm Nebelwerfer 41", "15 cm Nb.W. 41", 150, W + "15_cm_Nebelwerfer_41",
     "Seksløpet rakettkaster. Tysklands svar på Katjusja.",
     "15 cm Nebelwerfer 41", "Six-barrelled rocket launcher. Germany's answer to the Katyusha."),
    # håndvåpen
    ("kar98k", "de", "håndvåpen", 1935, "Karabiner 98k", "Kar 98k", 7.92, W + "Karabiner_98k",
     "Standard repetergevær for den tyske infanteristen gjennom hele krigen.",
     "Karabiner 98k", "The German infantryman's standard bolt-action rifle throughout the war."),
    ("mp40", "de", "håndvåpen", 1940, "MP 40", "Maschinenpistole 40", 9, W + "MP_40",
     "Maskinpistol for gruppeførere og kjøretøymannskaper.",
     "MP 40", "Submachine gun for squad leaders and vehicle crews."),
    ("mg42", "de", "håndvåpen", 1942, "MG 42", "Maschinengewehr 42", 7.92, W + "MG_42",
     "Etterfølgeren til MG 34, med svært høy skuddtakt. Fra 1942.",
     "MG 42", "The successor to the MG 34, with a very high rate of fire. From 1942."),
    ("stg44", "de", "håndvåpen", 1943, "Sturmgewehr 44", "MP 43 / StG 44", 7.92, W + "StG_44",
     "Verdens første automatgevær i masseproduksjon, prøvd på østfronten fra 1943 som MP 43.",
     "Sturmgewehr 44", "The world's first mass-produced assault rifle, tried on the Eastern Front from 1943 as the MP 43."),
    ("panzerfaust", "de", "håndvåpen", 1943, "Panzerfaust", "Panzerfaust 30/60/100", 149, W + "Panzerfaust",
     "Billig engangs panservernvåpen. Hundretusener ble brukt mot sovjetiske stridsvogner i 1944–45.",
     "Panzerfaust", "Cheap single-shot anti-tank weapon. Hundreds of thousands were used against Soviet tanks in 1944–45."),
    ("panzerschreck", "de", "håndvåpen", 1943, "Panzerschreck", "8,8 cm RPzB 54", 88, W + "Panzerschreck",
     "Gjenbrukbar rakettkaster mot stridsvogner, utviklet etter den amerikanske bazookaen.",
     "Panzerschreck", "Reusable anti-tank rocket launcher, developed from the American bazooka."),
    # Luftwaffe
    ("bf109", "de", "fly", 1937, "Messerschmitt Bf 109", "Bf 109", None, W + "Messerschmitt_Bf_109",
     "Luftwaffes viktigste jagerfly; versjonene F og G dominerte på østfronten.",
     "Messerschmitt Bf 109", "The Luftwaffe's main fighter; the F and G versions dominated on the Eastern Front."),
    ("fw190", "de", "fly", 1941, "Focke-Wulf Fw 190", "Fw 190", None, W + "Focke-Wulf_Fw_190",
     "Jager og slagfly; i øst fra 1942, og fra 1943 hovedflyet i slagfly-enhetene.",
     "Focke-Wulf Fw 190", "Fighter and ground-attack aircraft; in the East from 1942, and from 1943 the main type in the ground-attack units."),
    ("bf110", "de", "fly", 1937, "Messerschmitt Bf 110", "Bf 110", None, W + "Messerschmitt_Bf_110",
     "Tomotors tung jager, brukt som jagerbomber og nattjager.",
     "Messerschmitt Bf 110", "Twin-engine heavy fighter, used as a fighter-bomber and night fighter."),
    ("ju87", "de", "fly", 1937, "Junkers Ju 87 «Stuka»", "Ju 87", None, W + "Junkers_Ju_87",
     "Stupbomber som var avgjørende i 1941–42. Ju 87 G med to 3,7 cm kanoner jaktet stridsvogner fra 1943.",
     "Junkers Ju 87 «Stuka»", "Dive bomber that was decisive in 1941–42. The Ju 87 G with two 3.7 cm guns hunted tanks from 1943."),
    ("ju88", "de", "fly", 1939, "Junkers Ju 88", "Ju 88", None, W + "Junkers_Ju_88",
     "Allsidig tomotors bombefly, også brukt til oppklaring og som nattjager.",
     "Junkers Ju 88", "Versatile twin-engine bomber, also used for reconnaissance and as a night fighter."),
    ("he111", "de", "fly", 1937, "Heinkel He 111", "He 111", None, W + "Heinkel_He_111",
     "Middels bombefly; brukt i luftbroen til Stalingrad.",
     "Heinkel He 111", "Medium bomber; used in the Stalingrad airlift."),
    ("hs129", "de", "fly", 1942, "Henschel Hs 129", "Hs 129", None, W + "Henschel_Hs_129",
     "Pansret slagfly bygd for å bekjempe stridsvogner, brukt nesten bare på østfronten.",
     "Henschel Hs 129", "Armoured ground-attack aircraft built to destroy tanks, used almost only on the Eastern Front."),
    ("ju52", "de", "fly", 1932, "Junkers Ju 52", "Ju 52/3m", None, W + "Junkers_Ju_52",
     "Transportfly; luftbroene til Demjansk og Stalingrad.",
     "Junkers Ju 52", "Transport aircraft; the airlifts to Demyansk and Stalingrad."),
    ("me262", "de", "fly", 1944, "Messerschmitt Me 262", "Me 262", None, W + "Messerschmitt_Me_262",
     "Verdens første operative jetjager. Fra 1944, nesten bare i vest og over Tyskland; noen få mot den røde armé i 1945.",
     "Messerschmitt Me 262", "The world's first operational jet fighter. From 1944, almost only in the West and over Germany; a few against the Red Army in 1945."),
    # sovjetiske stridsvogner og selvdrevet skyts
    ("t26", "su", "stridsvogn", 1932, "T-26", "Т-26", 45, W + "T-26",
     "Lett stridsvogn; den vanligste sovjetiske i juni 1941.", "T-26", "Light tank; the most common Soviet tank in June 1941."),
    ("bt7", "su", "stridsvogn", 1935, "BT-7", "БТ-7", 45, W + "BT-7",
     "Rask lett stridsvogn med Christie-understell.", "BT-7", "Fast light tank with Christie suspension."),
    ("t34", "su", "stridsvogn", 1940, "T-34 (76 mm)", "Т-34", 76, W + "T-34",
     "Middels stridsvogn med skrånende pansring og 76 mm kanon. En stor overraskelse for tyskerne i 1941.",
     "T-34 (76 mm)", "Medium tank with sloped armour and a 76 mm gun. A great surprise to the Germans in 1941."),
    ("t34_85", "su", "stridsvogn", 1944, "T-34-85", "Т-34-85", 85, W + "T-34#T-34-85",
     "T-34 med nytt tårn og 85 mm kanon fra 1944; den vanligste sovjetiske stridsvognen i 1945.",
     "T-34-85", "T-34 with a new turret and 85 mm gun from 1944; the most common Soviet tank in 1945."),
    ("kv1", "su", "stridsvogn", 1939, "KV-1", "КВ-1", 76, W + "KV-1",
     "Tung stridsvogn som tyske panservernkanoner ikke kunne trenge gjennom i 1941.",
     "KV-1", "Heavy tank that German anti-tank guns could not penetrate in 1941."),
    ("t60", "su", "stridsvogn", 1941, "T-60", "Т-60", 20, W + "T-60", "Lett stridsvogn bygd i stort antall i 1941–42.",
     "T-60", "Light tank built in large numbers in 1941–42."),
    ("t70", "su", "stridsvogn", 1942, "T-70", "Т-70", 45, W + "T-70", "Lett stridsvogn, etterfølgeren til T-60.",
     "T-70", "Light tank, the successor to the T-60."),
    ("is2", "su", "stridsvogn", 1944, "IS-2", "ИС-2", 122, W + "IS-2",
     "Tung gjennombruddsstridsvogn med 122 mm kanon, fra 1944. Brukt i stormen på Berlin.",
     "IS-2", "Heavy breakthrough tank with a 122 mm gun, from 1944. Used in the storming of Berlin."),
    ("su76", "su", "selvdrevet skyts", 1942, "SU-76", "СУ-76", 76, W + "SU-76",
     "Lett selvdrevet kanon; etter T-34 det mest produserte sovjetiske pansrede kjøretøyet.",
     "SU-76", "Light self-propelled gun; after the T-34 the most produced Soviet armoured vehicle."),
    ("su152", "su", "selvdrevet skyts", 1943, "SU-152", "СУ-152", 152, W + "SU-152",
     "Tung selvdrevet haubits på KV-understell; kalt «dyredreperen» etter Kursk.",
     "SU-152", "Heavy self-propelled howitzer on the KV chassis; nicknamed the «animal killer» after Kursk."),
    ("isu152", "su", "selvdrevet skyts", 1944, "ISU-152", "ИСУ-152", 152, W + "ISU-152",
     "Tung selvdrevet kanon på IS-understell, brukt mot befestninger og stridsvogner i 1944–45.",
     "ISU-152", "Heavy self-propelled gun on the IS chassis, used against fortifications and tanks in 1944–45."),
    ("su100", "su", "selvdrevet skyts", 1944, "SU-100", "СУ-100", 100, W + "SU-100",
     "Panserjager med 100 mm kanon på T-34-understell, i strid fra januar 1945 (bl.a. ved Balaton).",
     "SU-100", "Tank destroyer with a 100 mm gun on the T-34 chassis, in combat from January 1945 (including at Lake Balaton)."),
    # sovjetisk artilleri og håndvåpen
    ("zis3", "su", "artilleri", 1942, "76 mm divisjonskanon ZiS-3", "ЗиС-3", 76, W + "76_mm_divisional_gun_M1942_(ZiS-3)",
     "Den vanligste sovjetiske feltkanonen, også brukt mot stridsvogner.",
     "76 mm divisional gun ZiS-3", "The most common Soviet field gun, also used against tanks."),
    ("katyusha", "su", "rakettartilleri", 1941, "Katjusja (BM-13)", "БМ-13", 132, W + "Katyusha_rocket_launcher",
     "Rakettkaster på lastebil, første innsats ved Orsja i juli 1941.",
     "Katyusha (BM-13)", "Truck-mounted rocket launcher, first used at Orsha in July 1941."),
    ("ppsh41", "su", "håndvåpen", 1941, "PPSj-41", "ППШ-41", 7.62, W + "PPSh-41",
     "Maskinpistol med trommelmagasin, produsert i millioner.", "PPSh-41", "Submachine gun with a drum magazine, produced in millions."),
    ("mosin", "su", "håndvåpen", 1891, "Mosin–Nagant", "Винтовка Мосина", 7.62, W + "Mosin%E2%80%93Nagant",
     "Standard repetergevær i den røde armé.", "Mosin–Nagant", "The Red Army's standard bolt-action rifle."),
    ("ptrd41", "su", "håndvåpen", 1941, "PTRD-41", "ПТРД-41", 14.5, W + "PTRD-41",
     "Panserrifle fra 1941.", "PTRD-41", "Anti-tank rifle from 1941."),
    # sovjetiske fly
    ("i16", "su", "fly", 1934, "Polikarpov I-16", "И-16", None, W + "Polikarpov_I-16",
     "Den vanligste sovjetiske jageren i juni 1941, utdatert.", "Polikarpov I-16", "The most common Soviet fighter in June 1941, obsolete."),
    ("mig3", "su", "fly", 1941, "MiG-3", "МиГ-3", None, W + "Mikoyan-Gurevich_MiG-3",
     "Høyhøydejager fra 1941.", "MiG-3", "High-altitude fighter from 1941."),
    ("yak1", "su", "fly", 1940, "Jakovlev Jak-1", "Як-1", None, W + "Yakovlev_Yak-1",
     "Første i Jak-familien av jagere.", "Yakovlev Yak-1", "The first of the Yak family of fighters."),
    ("yak9", "su", "fly", 1942, "Jakovlev Jak-9", "Як-9", None, W + "Yakovlev_Yak-9",
     "Den mest produserte sovjetiske jageren.", "Yakovlev Yak-9", "The most produced Soviet fighter."),
    ("yak3", "su", "fly", 1944, "Jakovlev Jak-3", "Як-3", None, W + "Yakovlev_Yak-3",
     "Lett og manøvrerbar jager fra 1944, regnet blant krigens beste i lav høyde.",
     "Yakovlev Yak-3", "Light, agile fighter from 1944, counted among the best of the war at low altitude."),
    ("la5", "su", "fly", 1942, "Lavotsjkin La-5", "Ла-5", None, W + "Lavochkin_La-5",
     "Jager med stjernemotor; i strid fra Stalingrad.", "Lavochkin La-5", "Radial-engined fighter; in combat from Stalingrad."),
    ("la7", "su", "fly", 1944, "Lavotsjkin La-7", "Ла-7", None, W + "Lavochkin_La-7",
     "Videreutviklet La-5; skjøt ned en Me 262 i 1945.", "Lavochkin La-7", "Developed La-5; shot down an Me 262 in 1945."),
    ("il2", "su", "fly", 1941, "Iljusjin Il-2 «Sjturmovik»", "Ил-2", None, W + "Ilyushin_Il-2",
     "Pansret slagfly, krigens mest produserte militærfly.", "Ilyushin Il-2 «Shturmovik»", "Armoured ground-attack aircraft, the most produced military aircraft of the war."),
    ("pe2", "su", "fly", 1941, "Petljakov Pe-2", "Пе-2", None, W + "Petlyakov_Pe-2",
     "Den viktigste sovjetiske lette bombeflyet.", "Petlyakov Pe-2", "The most important Soviet light bomber."),
    ("tu2", "su", "fly", 1942, "Tupolev Tu-2", "Ту-2", None, W + "Tupolev_Tu-2",
     "Middels bombefly, i større antall fra 1944.", "Tupolev Tu-2", "Medium bomber, in larger numbers from 1944."),
    ("po2", "su", "fly", 1929, "Polikarpov Po-2", "По-2", None, W + "Polikarpov_Po-2",
     "Toplans skolefly brukt til nattbombing, bl.a. av «nattheksene».", "Polikarpov Po-2", "Biplane trainer used for night bombing, including by the «Night Witches»."),
    ("p39", "su", "fly", 1942, "Bell P-39 Airacobra", "P-39 (lend-lease)", None, W + "Bell_P-39_Airacobra",
     "Amerikansk jager levert gjennom låne- og leieavtalen; populær i sovjetiske jagerregimenter.",
     "Bell P-39 Airacobra", "American fighter supplied through Lend-Lease; popular in Soviet fighter regiments."),
]

# lenker og år for typene som allerede finnes (equipment.py)
EXISTING = {
    "pz1": (1934, W + "Panzer_I"), "pz2": (1936, W + "Panzer_II"), "pz3_37": (1937, W + "Panzer_III"), "pz3_50": (1940, W + "Panzer_III"),
    "pz4": (1937, W + "Panzer_IV"), "pz35t": (1939, W + "Panzer_35(t)"), "pz38t": (1939, W + "Panzer_38(t)"),
    "pzbef": (1938, W + "Panzerbefehlswagen"), "sig33sf": (1940, W + "15_cm_sIG_33"),
    "panzerspaeh": (1935, W + "Leichter_Panzersp%C3%A4hwagen"), "sdkfz221_223": (1936, W + "Leichter_Panzersp%C3%A4hwagen"),
    "sdkfz231_232": (1936, W + "Schwerer_Panzersp%C3%A4hwagen"), "sdkfz247": (1937, None), "sdkfz260_261": (1940, None), "sdkfz263": (1938, None),
    "sdkfz250": (1941, W + "Sd.Kfz._250"), "sdkfz251": (1939, W + "Sd.Kfz._251"),
    "lefh18": (1935, W + "10.5_cm_leFH_18"), "sfh18": (1934, W + "15_cm_sFH_18"), "sfh18_k18": (1934, W + "15_cm_sFH_18"),
    "leig18": (1932, W + "7.5_cm_leichtes_Infanteriegesch%C3%BCtz_18"), "sig33": (1933, W + "15_cm_sIG_33"),
    "pak36": (1936, W + "3.7_cm_Pak_36"), "pak38": (1940, W + "5_cm_Pak_38"), "pzb39": (1939, W + "Panzerb%C3%BCchse_39"),
    "grw36": (1936, W + "5_cm_leGrW_36"), "grw34": (1934, W + "8_cm_GrW_34"), "lmg": (1936, W + "MG_34"), "hmg": (1936, W + "MG_34"),
    "lkw": (1930, W + "Opel_Blitz"), "pkw": (1940, W + "Volkswagen_K%C3%BCbelwagen"), "zgkw_le": (1934, W + "Sd.Kfz._10"),
    "zgkw_m": (1934, W + "Sd.Kfz._7"), "zgkw_s": (1936, W + "Sd.Kfz._9"), "krad": (1941, W + "BMW_R75"),
    "gespanne": (None, W + "Horses_in_World_War_II"), "personnel": (None, None),
}

STAT_CATEGORIES = {  # kategori: (no, en) – brukes til validering og forklaring
    "lw_fighter": ("Jagere", "Fighters"), "lw_ground": ("Stuka og slagfly", "Dive bombers and ground attack"),
    "lw_bomber": ("Bombefly", "Bombers"), "lw_recon": ("Oppklaring", "Reconnaissance"), "lw_other": ("Transport og annet", "Transport and other"),
    "de_light": ("Lette (Pz I, II, 35(t), 38(t))", "Light (Pz I, II, 35(t), 38(t))"), "de_pz3": ("Panzer III", "Panzer III"),
    "de_pz4": ("Panzer IV", "Panzer IV"), "de_panther": ("Panther", "Panther"), "de_tiger": ("Tiger I/II", "Tiger I/II"),
    "de_ag": ("Stormkanoner (StuG, StuH)", "Assault guns (StuG, StuH)"), "de_td": ("Panserjagere", "Tank destroyers"),
    "de_other": ("Befalsvogner og annet", "Command and other"),
    "su_heavy": ("Tunge stridsvogner", "Heavy tanks"), "su_medium": ("Middels stridsvogner", "Medium tanks"),
    "su_light": ("Lette stridsvogner", "Light tanks"), "su_spg": ("Selvdrevet skyts", "Self-propelled guns"),
}


def build():
    """Rader til front_strength (samme format som front_stats.build) og enheter/støtteforhold for Luftwaffe."""
    rows = []

    def R(date, side, cat, value, src, approx=False, note=None, note_en=None):
        rows.append(dict(date=date, side=side, category=cat, value=value, approx=approx, source=src, note=note, note_en=note_en))

    for d, v, s, ap, n, ne in LW_TOTAL:
        R(d, "lw", "aircraft", v, s, ap, n, ne)
    for d, cats, s, n, ne in LW_ROLES:
        for i, (c, v) in enumerate(cats.items()):
            R(d, "lw", c, v, s, False, n if i == 0 else None, ne if i == 0 else None)
    for d, cats, s, ap, n, ne in DE_ARMOUR:
        vals = {}
        for i, (c, v) in enumerate(cats.items()):
            v, src = v if isinstance(v, tuple) else (v, s)
            vals[c] = v
            R(d, "de", c, v, src, ap, n if i == 0 else None, ne if i == 0 else None)
        if d in DE_TANKS_TOTAL_OVERRIDE:
            v, s2, n2, ne2 = DE_TANKS_TOTAL_OVERRIDE[d]
            R(d, "de", "tanks", v, s2, False, n2, ne2)
        else:  # samme definisjon som GSE-serien: stridsvogner + stormkanoner
            R(d, "de", "tanks", sum(v for c, v in vals.items() if c not in ("de_other", "de_td")), s, ap,
              "Stridsvogner + stormkanoner (uten panserjagere, befalsvogner og annet).",
              "Tanks + assault guns (excluding tank destroyers, command vehicles and other).")
    for d, h, m, li, sh, sm, sl in SU_ARMOUR:
        note = "Ved fronten, uten Stavka-reserven." if d == SU_ARMOUR[0][0] else None
        note_en = "At the front, excluding the Stavka reserve." if note else None
        R(d, "su", "su_heavy", h, "chris-intel-afv", False, note, note_en)
        R(d, "su", "su_medium", m, "chris-intel-afv")
        R(d, "su", "su_light", li, "chris-intel-afv")
        R(d, "su", "su_spg", sh + sm + sl, "chris-intel-afv")
        if d in SU_TANKS_FILL:
            R(d, "su", "tanks", h + m + li + sh + sm + sl, "chris-intel-afv", False,
              "Stridsvogner og selvdrevet skyts ved fronten (Dejstvujusjtsjaja armija); GSE har ikke tall for denne datoen.",
              "Tanks and self-propelled guns at the front (Deistvuyushchaya armiya); the GSE has no figure for this date.")
    return rows
