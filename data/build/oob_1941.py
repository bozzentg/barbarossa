"""Tysk (og alliert) slagorden 22.06.1941 – armégruppe → armé/panzergruppe → korps → divisjon.

Kilder: wiki-oob-barbarossa (hoved), ww2weapons-oob (reserver, AOK Norwegen).
Posisjoner gjelder korps og armeer ved angrepsstart og er SKJEMATISKE (±25 km):
korpsets angrepsavsnitt ved grensen, ikke stabskvarter.
"""

D0 = "1941-06-22"

# Divisjonstyper -> (echelon, unit_type, prefiks for navn)
DIV_TYPES = {
    "ID":   ("division", "infantry",   "{n}. Infanterie-Division"),
    "IDmot": ("division", "motorized", "{n}. Infanterie-Division (mot.)"),
    "PD":   ("division", "armour",     "{n}. Panzer-Division"),
    "GD":   ("division", "mountain",   "{n}. Gebirgs-Division"),
    "leD":  ("division", "light",      "{n}. leichte Infanterie-Division"),
    "SD":   ("division", "security",   "{n}. Sicherungs-Division"),
    "KD":   ("division", "cavalry",    "{n}. Kavallerie-Division"),
}
SHORT = {"ID": "{n}. ID", "IDmot": "{n}. ID (mot)", "PD": "{n}. PD", "GD": "{n}. Geb.Div.",
         "leD": "{n}. le.ID", "SD": "{n}. Sich.Div.", "KD": "{n}. KD"}


def div(kind, n, cmd=None, conf="high", src="wiki-oob-barbarossa"):
    ech, typ, fmt = DIV_TYPES[kind]
    uid = f"{kind.lower()}-{n}"
    return dict(id=uid, name=fmt.format(n=n), short=SHORT[kind].format(n=n), echelon=ech,
                type=typ, cmd=cmd, conf=conf, src=src, children=[])


def special(uid, name, short, typ, cmd=None, echelon="division", branch="Waffen-SS", conf="high",
            src="wiki-oob-barbarossa", nation="DE"):
    return dict(id=uid, name=name, short=short, echelon=echelon, type=typ, cmd=cmd, conf=conf,
                src=src, children=[], branch=branch, nation=nation)


def corps(uid, name, short, cmd, pos, children, typ="infantry", conf="high", src="wiki-oob-barbarossa",
          nation="DE", echelon="corps"):
    return dict(id=uid, name=name, short=short, echelon=echelon, type=typ, cmd=cmd, pos=pos,
                children=children, conf=conf, src=src, nation=nation)


def army(uid, name, short, cmd, pos, children, typ="infantry", nation="DE", archive=None, echelon="army"):
    return dict(id=uid, name=name, short=short, echelon=echelon, type=typ, cmd=cmd, pos=pos,
                children=children, conf="high", src="wiki-oob-barbarossa", nation=nation, archive=archive)


# ---------------------------------------------------------------------------
HGR_NORD = dict(
    id="hgr-nord", name="Heeresgruppe Nord", short="HGr Nord", echelon="army_group", type="hq",
    cmd="GFM Wilhelm Ritter von Leeb", conf="high", src="wiki-oob-barbarossa", archive="BArch RH 19-III",
    children=[
        army("aok18", "18. Armee", "18. Armee", "GenOberst Georg von Küchler", (21.55, 55.40), archive="BArch RH 20-18", children=[
            corps("k-xxvi", "XXVI. Armeekorps", "XXVI. AK", "Gen.d.Art. Albert Wodrig", (21.25, 55.72), [
                div("ID", 61, "GenLt Siegfried Haenicke"), div("ID", 217, "GenLt Richard Baltzer"),
                div("ID", 291, "GenLt Kurt Herzog")]),
            corps("k-xxxviii", "XXXVIII. Armeekorps", "XXXVIII. AK", "Gen.d.Inf. Friedrich-Wilhelm von Chappuis", (21.45, 55.15), [
                div("ID", 58, "GenLt Karl von Graffen"), div("ID", 254, "GenLt Walter Behschnitt", conf="medium")]),
            corps("k-i", "I. Armeekorps", "I. AK", "Gen.d.Inf. Kuno-Hans von Both", (21.80, 55.45), [
                div("ID", 1, "GenLt Philipp Kleffel"), div("ID", 11, "GenLt Herbert von Böckmann"),
                div("ID", 21, "GenLt Otto Sponheimer")]),
        ]),
        army("pzgr4", "Panzergruppe 4", "Pz.Gr. 4", "GenOberst Erich Hoepner", (22.20, 55.05), typ="armour",
             archive="BArch RH 21-4", children=[
            corps("k-xxxxi", "XXXXI. Armeekorps (mot.)", "XXXXI. AK (mot)", "Gen.d.Pz.Tr. Georg-Hans Reinhardt", (21.90, 55.10), typ="armour", children=[
                div("PD", 1, "GenLt Friedrich Kirchner"), div("PD", 6, "Wilhelm Ritter von Thoma", conf="medium"),
                div("IDmot", 36, "GenLt Otto-Ernst Ottenbacher"), div("ID", 269, "GenLt Ernst von Leyser")]),
            corps("k-lvi", "LVI. Armeekorps (mot.)", "LVI. AK (mot)", "Gen.d.Inf. Erich von Manstein", (22.50, 55.02), typ="armour", children=[
                div("PD", 8, "GenLt Erich Brandenberger"), div("IDmot", 3, "GenLt Curt Jahn"),
                div("ID", 290, "GenLt Theodor Frhr. von Wrede")]),
            special("ss-totenkopf", "SS-Division (mot.) Totenkopf", "SS-T", "motorized",
                    "SS-Ogruf. Theodor Eicke"),
        ]),
        army("aok16", "16. Armee", "16. Armee", "GenOberst Ernst Busch", (22.70, 54.70), archive="BArch RH 20-16", children=[
            corps("k-x", "X. Armeekorps", "X. AK", "Gen.d.Art. Christian Hansen", (22.60, 54.88), [
                div("ID", 30, "GenLt Kurt von Tippelskirch"), div("ID", 126, "GenLt Paul Laux")]),
            corps("k-xxviii", "XXVIII. Armeekorps", "XXVIII. AK", "Gen.d.Inf. Mauritz von Wiktorin", (22.80, 54.66), [
                div("ID", 122, "GenLt Siegfried Macholz"), div("ID", 123, "GenLt Walter Lichel")]),
            corps("k-ii", "II. Armeekorps", "II. AK", "Gen.d.Inf. Walter Graf von Brockdorff-Ahlefeldt", (22.76, 54.45), [
                div("ID", 12, "GenLt Walther von Seydlitz-Kurzbach"), div("ID", 32, "GenLt Wilhelm Bohnstedt"),
                div("ID", 121, "GenLt Otto Lancelle")]),
            div("ID", 253, None, conf="medium", src="ww2weapons-oob"),
        ]),
        corps("k-xxiii", "XXIII. Armeekorps", "XXIII. AK", "Gen.d.Inf. Albrecht Schubert", (21.70, 54.65), [
            div("ID", 206), div("ID", 251, "GenLt Hans Kratzert")], conf="medium"),
        dict(id="kdr-rueck-101", name="Befehlshaber rückwärtiges Heeresgebiet 101", short="Berück 101",
             echelon="corps", type="security", cmd="Gen.d.Inf. Franz von Roques", pos=(21.0, 54.6),
             conf="medium", src="ww2weapons-oob", children=[div("SD", 207), div("SD", 281), div("SD", 285)]),
    ])

HGR_MITTE = dict(
    id="hgr-mitte", name="Heeresgruppe Mitte", short="HGr Mitte", echelon="army_group", type="hq",
    cmd="GFM Fedor von Bock", conf="high", src="wiki-oob-barbarossa", archive="BArch RH 19-II",
    children=[
        army("pzgr3", "Panzergruppe 3", "Pz.Gr. 3", "GenOberst Hermann Hoth", (23.05, 54.15), typ="armour",
             archive="BArch RH 21-3", children=[
            corps("k-xxxix", "XXXIX. Armeekorps (mot.)", "XXXIX. AK (mot)", "Gen.d.Pz.Tr. Rudolf Schmidt", (23.00, 54.27), typ="armour", children=[
                div("PD", 7, "GenMaj Hans Frhr. von Funck"), div("PD", 20, "GenLt Horst Stumpff"),
                div("IDmot", 14, "GenLt Friedrich Fürst"), div("IDmot", 20, "GenLt Hans Zorn")]),
            corps("k-lvii", "LVII. Armeekorps (mot.)", "LVII. AK (mot)", "Gen.d.Pz.Tr. Adolf-Friedrich Kuntzen", (23.18, 54.05), typ="armour", children=[
                div("PD", 12, "GenMaj Josef Harpe"), div("PD", 19, "GenLt Otto von Knobelsdorff"),
                div("IDmot", 18, "GenLt Friedrich Herrlein")]),
        ]),
        army("aok9", "9. Armee", "9. Armee", "GenOberst Adolf Strauß", (22.70, 53.60), archive="BArch RH 20-9", children=[
            corps("k-v", "V. Armeekorps", "V. AK", "Gen.d.Inf. Richard Ruoff", (22.75, 54.22), [
                div("ID", 5, "GenLt Karl Allmendinger"), div("ID", 35, "GenLt Walther Fischer von Weikersthal")]),
            corps("k-vi", "VI. Armeekorps", "VI. AK", "Gen.d.Pi. Otto-Wilhelm Förster", (22.92, 54.00), [
                div("ID", 6, "GenLt Helge Auleb"), div("ID", 26, "GenLt Walter Weiß")]),
            corps("k-viii", "VIII. Armeekorps", "VIII. AK", "Gen.d.Art. Walter Heitz", (23.10, 53.78), [
                div("ID", 8, "GenLt Gustav Höhne"), div("ID", 28, "GenLt Johann Sinnhuber"),
                div("ID", 161, "GenLt Hermann Wilck")]),
            corps("k-xx", "XX. Armeekorps", "XX. AK", "Gen.d.Inf. Friedrich Materna", (22.00, 53.08), [
                div("ID", 162, "GenLt Hermann Franke"), div("ID", 256, "GenLt Gerhard Kauffmann")]),
            corps("k-xxxxii", "XXXXII. Armeekorps", "XXXXII. AK", "Gen.d.Pi. Walter Kuntze", (21.90, 53.55), [
                div("ID", 87), div("ID", 102), div("ID", 129)], conf="medium", src="ww2weapons-oob"),
            div("SD", 403, None, conf="medium", src="ww2weapons-oob"),
        ]),
        army("aok4", "4. Armee", "4. Armee", "GFM Günther von Kluge", (22.80, 52.60), archive="BArch RH 20-4", children=[
            corps("k-vii", "VII. Armeekorps", "VII. AK", "Gen.d.Art. Wilhelm Fahrmbacher", (22.40, 52.95), [
                div("ID", 7, "GenLt Eccard Frhr. von Gablenz"), div("ID", 23, "GenLt Heinz Hellmich"),
                div("ID", 258, "GenLt Waldemar Henrici"), div("ID", 268, "GenLt Erich Straube")]),
            corps("k-ix", "IX. Armeekorps", "IX. AK", "Gen.d.Inf. Hermann Geyer", (22.75, 52.58), [
                div("ID", 137, "GenLt Friedrich Bergmann"), div("ID", 263, "GenLt Ernst Haeckel"),
                div("ID", 292, "GenLt Martin Dehmel")]),
            corps("k-xiii", "XIII. Armeekorps", "XIII. AK", "Gen.d.Inf. Hans Felber", (23.00, 52.38), [
                div("ID", 17, "GenLt Herbert Loch"), div("ID", 78, "GenLt Curt Gallenkamp")]),
            corps("k-xxxxiii", "XXXXIII. Armeekorps", "XXXXIII. AK", "Gen.d.Inf. Gotthard Heinrici", (23.35, 52.22), [
                div("ID", 131, "GenLt Heinrich Meyer-Bürdorf"), div("ID", 134, "GenLt Conrad von Cochenhausen"),
                div("ID", 252, "GenLt Diether von Boehm-Bezing")]),
            div("SD", 221, None, conf="medium", src="ww2weapons-oob"),
            div("SD", 286, None, conf="medium", src="ww2weapons-oob"),
            div("ID", 293, None, conf="medium", src="ww2weapons-oob"),
        ]),
        army("pzgr2", "Panzergruppe 2", "Pz.Gr. 2", "GenOberst Heinz Guderian", (23.50, 52.05), typ="armour",
             archive="BArch RH 21-2", children=[
            corps("k-xxxxvii", "XXXXVII. Armeekorps (mot.)", "XXXXVII. AK (mot)", "Gen.d.Pz.Tr. Joachim Lemelsen", (23.45, 52.27), typ="armour", children=[
                div("PD", 17, "GenLt Hans-Jürgen von Arnim"), div("PD", 18, "GenMaj Walther Nehring"),
                div("IDmot", 29, "GenMaj Walter von Boltenstern"), div("ID", 167, "GenLt Hans Schönhärl")]),
            corps("k-xii", "XII. Armeekorps", "XII. AK", "Gen.d.Inf. Walther Schroth", (23.62, 52.10), [
                div("ID", 31, "GenMaj Kurt Kalmukoff"), div("ID", 34, "GenLt Hans Behlendorff"),
                div("ID", 45, "GenMaj Fritz Schlieper")]),
            corps("k-xxiv", "XXIV. Armeekorps (mot.)", "XXIV. AK (mot)", "Gen.d.Pz.Tr. Leo Frhr. Geyr von Schweppenburg", (23.72, 51.78), typ="armour", children=[
                div("PD", 3, "GenLt Walter Model"), div("PD", 4, "GenMaj Willibald Frhr. von Langermann und Erlencamp"),
                div("IDmot", 10, "GenLt Friedrich-Wilhelm von Loeper"), div("KD", 1, "GenMaj Kurt Feldt"),
                div("ID", 255, "GenLt Wilhelm Wetzel"), div("ID", 267, "GenLt Robert Martinek")]),
            corps("k-xxxxvi", "XXXXVI. Armeekorps (mot.)", "XXXXVI. AK (mot)", "Gen.d.Pz.Tr. Heinrich von Vietinghoff", (23.05, 52.05), typ="armour", children=[
                div("PD", 10, "GenLt Ferdinand Schaal"),
                special("ss-reich", "SS-Division (mot.) Reich", "SS-R", "motorized", "SS-Gruf. Paul Hausser"),
                special("ir-gd", "Infanterie-Regiment (mot.) Großdeutschland", "IR GD", "motorized",
                        "Oberst Wilhelm-Hunold von Stockhausen", echelon="regiment", branch="Heer")]),
        ]),
    ])

HGR_SUED = dict(
    id="hgr-sued", name="Heeresgruppe Süd", short="HGr Süd", echelon="army_group", type="hq",
    cmd="GFM Gerd von Rundstedt", conf="high", src="wiki-oob-barbarossa", archive="BArch RH 19-I",
    children=[
        army("aok6", "6. Armee", "6. Armee", "GFM Walter von Reichenau", (23.95, 51.00), archive="BArch RH 20-6", children=[
            corps("k-xvii", "XVII. Armeekorps", "XVII. AK", "Gen.d.Inf. Werner Kienitz", (23.85, 51.30), [
                div("ID", 56, "GenMaj Karl von Oven"), div("ID", 62, "GenLt Walter Keiner")]),
            corps("k-xxxxiv", "XXXXIV. Armeekorps", "XXXXIV. AK", "Gen.d.Inf. Friedrich Koch", (23.95, 51.05), [
                div("ID", 9, "GenMaj Siegmund Frhr. von Schleinitz"), div("ID", 297, "GenLt Max Pfeffer")]),
            corps("k-lv", "LV. Armeekorps", "LV. AK", "Gen.d.Inf. Erwin Vierow", (23.80, 50.78), [
                div("ID", 57, "GenLt Oskar Blümm"), div("ID", 75, "GenLt Ernst Hammer"),
                div("ID", 168, "GenLt Hans Mundt"), div("ID", 298, "GenMaj Walther Graeßner")]),
            corps("k-xxix", "XXIX. Armeekorps", "XXIX. AK", "Gen.d.Inf. Hans von Obstfelder", (24.05, 50.40), [
                div("ID", 44, "GenLt Friedrich Siebert"), div("ID", 111, "GenLt Otto Stapf"),
                div("ID", 299, "GenMaj Willi Moser")]),
        ]),
        army("pzgr1", "Panzergruppe 1", "Pz.Gr. 1", "GenOberst Ewald von Kleist", (24.00, 50.70), typ="armour",
             archive="BArch RH 21-1", children=[
            corps("k-iii", "III. Armeekorps (mot.)", "III. AK (mot)", "Gen.d.Kav. Eberhard von Mackensen", (24.02, 50.85), typ="armour", children=[
                div("PD", 13, "Friedrich-Wilhelm von Rothkirch und Panthen", conf="medium"), div("PD", 14, "GenMaj Friedrich Kühn"),
                div("IDmot", 25, "GenLt Heinrich Clößner")]),
            corps("k-xxxxviii", "XXXXVIII. Armeekorps (mot.)", "XXXXVIII. AK (mot)", "Gen.d.Pz.Tr. Werner Kempf", (24.22, 50.52), typ="armour", children=[
                div("PD", 11, "GenMaj Ludwig Crüwell"), div("PD", 16, "GenMaj Hans-Valentin Hube"),
                div("IDmot", 16, "GenMaj Sigfrid Henrici")]),
            corps("k-xiv", "XIV. Armeekorps (mot.)", "XIV. AK (mot)", "Gen.d.Inf. Gustav von Wietersheim", (23.55, 50.70), typ="armour", children=[
                div("PD", 9, "GenLt Alfred Ritter von Hubicki"),
                special("ss-lah", "SS-Division (mot.) Leibstandarte SS Adolf Hitler", "LSSAH", "motorized",
                        "SS-Ogruf. Josef Dietrich", echelon="brigade"),
                special("ss-wiking", "SS-Division (mot.) Wiking", "SS-W", "motorized", "SS-Brigf. Felix Steiner")]),
        ]),
        army("aok17", "17. Armee", "17. Armee", "Gen.d.Inf. Carl-Heinrich von Stülpnagel", (23.00, 50.00),
             archive="BArch RH 20-17", children=[
            corps("k-iv", "IV. Armeekorps", "IV. AK", "Gen.d.Inf. Viktor von Schwedler", (23.30, 50.18), [
                div("ID", 24, "GenMaj Hans von Tettau"), div("ID", 71, "GenLt Alexander von Hartmann"),
                div("ID", 262, "GenLt Edgar Theißen"), div("ID", 295, "GenMaj Herbert Geitner"),
                div("ID", 296, "GenMaj Wilhelm Stemmermann")]),
            corps("k-xxxxix", "XXXXIX. Gebirgskorps", "XXXXIX. Geb.K.", "Gen.d.Inf. Ludwig Kübler", (23.02, 49.92), typ="mountain", children=[
                div("ID", 68, "GenLt Georg Braun"), div("ID", 257, "GenLt Karl Sachs"),
                div("GD", 1, "GenMaj Hubert Lanz"), div("GD", 4, "GenMaj Karl Eglseer", conf="medium", src="ww2weapons-oob")]),
            corps("k-lii", "LII. Armeekorps", "LII. AK", "Gen.d.Inf. Kurt von Briesen", (22.80, 49.76), [
                div("leD", 101, "GenLt Erich Marcks"), div("leD", 97, "GenMaj Maximilian Fretter-Pico"),
                div("leD", 100, "GenMaj Werner Sanne")]),
            div("ID", 125, None, conf="medium", src="ww2weapons-oob"),
        ]),
        army("aok11", "11. Armee", "11. Armee", "GenOberst Eugen Ritter von Schobert", (27.00, 47.40),
             archive="BArch RH 20-11", children=[
            corps("k-xi", "XI. Armeekorps", "XI. AK", "Gen.d.Inf. Joachim von Kortzfleisch", (26.70, 47.75), [
                div("ID", 76, "GenLt Maximilian de Angelis"), div("ID", 239, "GenLt Ferdinand Neuling"),
                special("ro-1pz", "1. rumenske panserdivisjon", "1. rum. PD", "armour", "Gen. Ioan Sion",
                        branch="Armata Română", nation="RO"),
                special("ro-6kavbr", "6. rumenske kavaleribrigade", "6. rum. Kav.Br.", "cavalry", None,
                        echelon="brigade", branch="Armata Română", nation="RO")]),
            corps("k-xxx", "XXX. Armeekorps", "XXX. AK", "Gen.d.Inf. Hans von Salmuth", (27.25, 47.30), [
                div("ID", 198, "GenMaj Otto Röttig"),
                special("ro-8id", "8. rumenske infanteridivisjon", "8. rum. ID", "infantry", None, branch="Armata Română", nation="RO"),
                special("ro-13id", "13. rumenske infanteridivisjon", "13. rum. ID", "infantry", None, branch="Armata Română", nation="RO"),
                special("ro-14id", "14. rumenske infanteridivisjon", "14. rum. ID", "infantry", None, branch="Armata Română", nation="RO")]),
            corps("k-liv", "LIV. Armeekorps", "LIV. AK", "Gen.d.Kav. Erik-Oskar Hansen", (27.60, 46.95), [
                div("ID", 50, "GenLt Karl-Adolf Hollidt"), div("ID", 170, "GenMaj Walter Wittke"),
                special("ro-5id", "5. rumenske infanteridivisjon", "5. rum. ID", "infantry", None, branch="Armata Română", nation="RO")]),
            div("ID", 22, "GenLt Hans Graf von Sponeck"),
        ]),
        corps("k-xxxiv", "Höheres Kommando z.b.V. XXXIV", "Höh.Kdo. XXXIV", "Gen.d.Inf. Hermann Metz", (22.50, 50.55), [
            div("ID", 132)], conf="low", src="ww2weapons-oob"),
        corps("k-li", "LI. Armeekorps", "LI. AK", "Gen.d.Inf. Hans-Wolfgang Reinhard", (22.00, 51.00), [
            div("ID", 79), div("ID", 95), div("ID", 113)], conf="medium", src="ww2weapons-oob"),
    ])

AOK_NORWEGEN = dict(
    id="aok-norwegen", name="Armeeoberkommando Norwegen", short="AOK Norwegen", echelon="army", type="mountain",
    cmd="GenOberst Nikolaus von Falkenhorst", conf="high", src="ww2weapons-oob", archive="BArch RW 39",
    pos=(28.40, 67.60),
    children=[
        corps("k-geb-norwegen", "Gebirgskorps Norwegen", "Geb.Korps Norwegen", "Gen.d.Geb.Tr. Eduard Dietl", (30.60, 69.55), typ="mountain", children=[
            div("GD", 2, "GenMaj Ernst Schlemmer", src="ww2weapons-oob"), div("GD", 3, "GenMaj Hans Kreysing", src="ww2weapons-oob")],
            src="ww2weapons-oob"),
        corps("k-xxxvi", "XXXVI. Armeekorps", "XXXVI. AK", "Gen.d.Kav. Hans Feige", (28.85, 66.95), [
            div("ID", 169, "GenMaj Kurt Dittmar", src="ww2weapons-oob"),
            special("ss-nord", "SS-Kampfgruppe Nord", "SS-Nord", "motorized", None, echelon="brigade", src="ww2weapons-oob")],
            src="ww2weapons-oob"),
    ])

# Romanian armies (allied), formally under Antonescu, operating with HGr Süd
RO_ARMIES = [
    army("ro-a3", "3. rumenske armé", "3. rum. Armee", "GenLt Petre Dumitrescu", (26.20, 47.70), nation="RO", children=[
        corps("ro-k4", "4. rumenske korps", "4. rum. K.", "GenMaj Constantin Sănătescu", (26.40, 47.85), nation="RO", children=[
            special("ro-6id", "6. rumenske infanteridivisjon", "6. rum. ID", "infantry", None, branch="Armata Română", nation="RO"),
            special("ro-7id", "7. rumenske infanteridivisjon", "7. rum. ID", "infantry", None, branch="Armata Română", nation="RO")]),
        corps("ro-kav", "Rumenske kavalerikorps", "rum. Kav.K.", "GenMaj Mihail Racoviță", (26.00, 47.80), typ="cavalry", nation="RO", children=[
            special("ro-5kavbr", "5. rumenske kavaleribrigade", "5. rum. Kav.Br.", "cavalry", None, echelon="brigade", branch="Armata Română", nation="RO"),
            special("ro-8kavbr", "8. rumenske kavaleribrigade", "8. rum. Kav.Br.", "cavalry", None, echelon="brigade", branch="Armata Română", nation="RO")]),
        corps("ro-geb", "Rumenske bergkorps", "rum. Geb.K.", "GenMaj Gheorghe Avramescu", (25.70, 47.75), typ="mountain", nation="RO", children=[
            special("ro-1gebbr", "1. rumenske bergbrigade", "1. rum. Geb.Br.", "mountain", None, echelon="brigade", branch="Armata Română", nation="RO"),
            special("ro-2gebbr", "2. rumenske bergbrigade", "2. rum. Geb.Br.", "mountain", None, echelon="brigade", branch="Armata Română", nation="RO"),
            special("ro-4gebbr", "4. rumenske bergbrigade", "4. rum. Geb.Br.", "mountain", None, echelon="brigade", branch="Armata Română", nation="RO")]),
    ]),
    army("ro-a4", "4. rumenske armé", "4. rum. Armee", "GenLt Nicolae Ciupercă", (27.90, 46.40), nation="RO", children=[
        corps("ro-k3", "3. rumenske korps", "3. rum. K.", "GenMaj Vasile Atanasiu", (28.00, 46.70), nation="RO", children=[
            special("ro-gardediv", "Rumenske gardedivisjon", "rum. Garde-Div.", "infantry", None, branch="Armata Română", nation="RO"),
            special("ro-15id", "15. rumenske infanteridivisjon", "15. rum. ID", "infantry", None, branch="Armata Română", nation="RO"),
            special("ro-35id", "35. rumenske reservedivisjon", "35. rum. ID", "infantry", None, branch="Armata Română", nation="RO")]),
        corps("ro-k5", "5. rumenske korps", "5. rum. K.", "GenLt Gheorghe Leventi", (28.10, 46.15), nation="RO", children=[
            special("ro-grenzdiv", "Rumenske grensedivisjon", "rum. Grenz-Div.", "infantry", None, branch="Armata Română", nation="RO"),
            special("ro-21id", "21. rumenske infanteridivisjon", "21. rum. ID", "infantry", None, branch="Armata Română", nation="RO")]),
        corps("ro-k2", "2. rumenske korps", "2. rum. K.", "GenMaj Nicolae Macici", (28.20, 45.55), nation="RO", children=[
            special("ro-9id", "9. rumenske infanteridivisjon", "9. rum. ID", "infantry", None, branch="Armata Română", nation="RO"),
            special("ro-10id", "10. rumenske infanteridivisjon", "10. rum. ID", "infantry", None, branch="Armata Română", nation="RO"),
            special("ro-11id", "11. rumenske infanteridivisjon", "11. rum. ID", "infantry", None, branch="Armata Română", nation="RO")]),
    ]),
]

# Allierte kontingenter som kom inn etter 22.06 (valid_from styrer når de vises)
LATE_ALLIES = [
    dict(parent="aok17", valid_from="1941-07-01", node=corps(
        "hu-gyorshadtest", "Ungarsk hurtigkorps (Gyorshadtest)", "ung. Schnelles K.", "Gen. Béla Miklós",
        None, typ="motorized", nation="HU", children=[
            special("hu-1motbr", "1. ungarske motoriserte brigade", "1. ung. mot.Br.", "motorized", None, echelon="brigade", branch="Magyar Királyi Honvédség", nation="HU"),
            special("hu-2motbr", "2. ungarske motoriserte brigade", "2. ung. mot.Br.", "motorized", None, echelon="brigade", branch="Magyar Királyi Honvédség", nation="HU"),
            special("hu-1kavbr", "1. ungarske kavaleribrigade", "1. ung. Kav.Br.", "cavalry", None, echelon="brigade", branch="Magyar Királyi Honvédség", nation="HU")])),
    dict(parent="aok17", valid_from="1941-06-26", node=corps(
        "sk-armee", "Slovakisk ekspedisjonsarmé", "slow. Armee", "Gen. Ferdinand Čatloš",
        None, nation="SK", children=[
            special("sk-1id", "1. slovakiske infanteridivisjon", "1. slow. ID", "infantry", None, branch="Slovenská armáda", nation="SK"),
            special("sk-2id", "2. slovakiske infanteridivisjon", "2. slow. ID", "infantry", None, branch="Slovenská armáda", nation="SK"),
            special("sk-motbr", "Slovakisk mobil brigade (Pilfousek)", "slow. mob.Br.", "motorized", None, echelon="brigade", branch="Slovenská armáda", nation="SK")])),
    dict(parent="aok11", valid_from="1941-08-10", node=corps(
        "it-csir", "Corpo di Spedizione Italiano in Russia (CSIR)", "CSIR", "GenLt Giovanni Messe",
        None, nation="IT", children=[
            special("it-pasubio", "9. motoriserte divisjon «Pasubio»", "Div. Pasubio", "motorized", None, branch="Regio Esercito", nation="IT"),
            special("it-torino", "52. motoriserte divisjon «Torino»", "Div. Torino", "motorized", None, branch="Regio Esercito", nation="IT"),
            special("it-celere", "3. kavaleridivisjon «Principe Amedeo Duca d'Aosta»", "Div. Celere", "cavalry", None, branch="Regio Esercito", nation="IT")])),
]

TOP = [HGR_NORD, HGR_MITTE, HGR_SUED, AOK_NORWEGEN] + RO_ARMIES
