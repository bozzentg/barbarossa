"""Nivåer under divisjon.

VERIFIED: regimentsnumre fra Niehorster (22.06.1941). Infanteriregimenter (IR) og artilleriregiment (AR).
DETAIL_TEMPLATE: standardoppbygging (KStN 1941) brukt som MAL ned til kompani/tropp/lag for
utvalgte avdelinger. Malnivåene er merket template=True i databasen og vises som «typisk struktur».
"""

# div_id: ([IR...], AR or None, source)
VERIFIED = {
    "id-1": ([1, 22, 43], 1, "niehorster-1welle"), "id-5": ([14, 56, 75], 5, "niehorster-1welle"),
    "id-6": ([18, 37, 58], 6, "niehorster-1welle"), "id-7": ([19, 61, 62], 7, "niehorster-1welle"),
    "id-8": ([28, 38, 84], 8, "niehorster-1welle"), "id-9": ([36, 57, 116], 9, "niehorster-1welle"),
    "id-11": ([2, 23, 44], 11, "niehorster-1welle"), "id-12": ([27, 48, 89], 12, "niehorster-1welle"),
    "id-15": ([81, 88, 106], 15, "niehorster-1welle"), "id-17": ([21, 55, 95], 17, "niehorster-1welle"),
    "id-21": ([3, 24, 45], 21, "niehorster-1welle"), "id-22": ([16, 47, 65], 22, "niehorster-1welle"),
    "id-23": ([9, 67, 68], 23, "niehorster-1welle"), "id-24": ([31, 32, 102], 24, "niehorster-1welle"),
    "id-26": ([39, 77, 78], 26, "niehorster-1welle"), "id-28": ([7, 49, 83], 28, "niehorster-1welle"),
    "id-30": ([6, 26, 46], 30, "niehorster-1welle"), "id-31": ([12, 17, 82], 31, "niehorster-1welle"),
    "id-32": ([4, 94, 96], 32, "niehorster-1welle"), "id-34": ([80, 107, 253], 34, "niehorster-1welle"),
    "id-35": ([34, 109, 111], 35, "niehorster-1welle"), "id-44": ([131, 132, 134], 96, "niehorster-1welle"),
    "id-45": ([130, 133, 135], 98, "niehorster-1welle"), "id-46": ([42, 72, 97], None, "niehorster-1welle"),
    "id-50": ([121, 122, 123], 150, "niehorster-1welle"), "id-72": ([105, 124, 266], 172, "niehorster-1welle"),
    "id-52": ([163, 181, 205], 152, "niehorster-other"), "id-56": ([171, 192, 234], 156, "niehorster-other"),
    "id-62": ([164, 183, 190], 162, "niehorster-other"),
    "id-251": ([451, 459, 471], 251, "niehorster-other"), "id-252": ([452, 461, 472], 252, "niehorster-other"),
    "id-253": ([453, 464, 473], 253, "niehorster-other"), "id-254": ([454, 474, 484], 254, "niehorster-other"),
    "id-262": ([462, 482, 486], 262, "niehorster-other"),
    "idmot-3": ([8, 29], 3, "niehorster-other"), "idmot-10": ([20, 41], 10, "niehorster-other"),
    "idmot-14": ([11, 53], 14, "niehorster-other"),
}
# AR-nummer for 50. ID er ikke oppgitt i kilden -> fjernes (None) for å unngå gjetting
VERIFIED["id-50"] = ([121, 122, 123], None, "niehorster-1welle")

# 7. Panzer-Division 1941 (sikkerhet: medium – standardlitteratur, ikke verifisert mot KStN-liste)
PD7 = [
    ("pzrgt-25", "Panzer-Regiment 25", "Pz.Rgt. 25", "regiment", "armour"),
    ("schtzrgt-6", "Schützen-Regiment 6", "Schtz.Rgt. 6", "regiment", "motorized"),
    ("schtzrgt-7", "Schützen-Regiment 7", "Schtz.Rgt. 7", "regiment", "motorized"),
    ("kradschtz-7", "Kradschützen-Bataillon 7", "K.7", "battalion", "recon"),
    ("ar-78", "Artillerie-Regiment 78", "AR 78", "regiment", "artillery"),
    ("pzaa-37", "Panzer-Aufklärungs-Abteilung 37", "Pz.AA 37", "battalion", "recon"),
    ("pzjg-42", "Panzerjäger-Abteilung 42", "Pz.Jg.Abt. 42", "battalion", "antitank"),
    ("pzpi-58", "Panzer-Pionier-Bataillon 58", "Pz.Pi.Btl. 58", "battalion", "engineer"),
    ("nachr-83", "Panzer-Nachrichten-Abteilung 83", "Pz.Nachr.Abt. 83", "battalion", "signal"),
]

ROMAN = ["I", "II", "III", "IV"]

# Divisjoner/regimenter som får full mal ned til lag (squad)
DETAIL_TEMPLATE = {
    # IR 135 (45. ID) – angrep Brest-festningen 22.06.1941
    "ir-135": dict(battalions=3, squads_for=("ir-135-i-btl-1kp",)),
}
