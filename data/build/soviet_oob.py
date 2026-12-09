"""Sovjetisk slagorden 22.06.1941: armé/front -> korps -> divisjon (vestlige militærdistrikter og Stavkas reservearmeer).

Kilder: wiki-rifle-corps (skytterkorpsene med divisjoner), wiki-mech-corps og standardlitteraturen (de mekaniserte
korpsene), ww2weapons-red-army-1941 (armé- og korpsfordeling). Korpsenes posisjoner er SKJEMATISKE (±25 km):
korpsets område eller forlegning ved krigsutbruddet. Divisjonene plasseres ved korpset.
Sjefer for de mekaniserte korpsene er satt fra standardoversikter og har middels sikkerhet.
"""

D0 = "1941-06-22"

DIV = {  # art: (enhetstype, navn no, navn en, kort no, kort en)
    "rd": ("infantry", "{n}. skytterdivisjon", "{o} Rifle Division", "{n}. SD", "{o} RD"),
    "mrd": ("mountain", "{n}. fjellskytterdivisjon", "{o} Mountain Rifle Division", "{n}. FSD", "{o} MRD"),
    "td": ("armour", "{n}. stridsvogndivisjon", "{o} Tank Division", "{n}. SvD", "{o} TD"),
    "md": ("motorized", "{n}. motoriserte divisjon", "{o} Motorised Division", "{n}. MD", "{o} MD"),
    "cd": ("cavalry", "{n}. kavaleridivisjon", "{o} Cavalry Division", "{n}. KD", "{o} CD"),
    "abb": ("airborne", "{n}. luftbårne brigade", "{o} Airborne Brigade", "{n}. LBr", "{o} AB Bde"),
}
CORPS = {
    "rc": ("infantry", "{n}. skytterkorps", "{o} Rifle Corps", "{n}. SK", "{o} RC"),
    "mc": ("armour", "{n}. mekaniserte korps", "{o} Mechanised Corps", "{n}. MK", "{o} MC"),
    "cc": ("cavalry", "{n}. kavalerikorps", "{o} Cavalry Corps", "{n}. KK", "{o} CC"),
    "abc": ("airborne", "{n}. luftbårne korps", "{o} Airborne Corps", "{n}. LK", "{o} AB Corps"),
}


def d(kind, *nums):
    return [dict(kind=kind, n=n) for n in nums]


def rc(n, pos, divs, st="d", cmd=None, conf="high"):
    return dict(kind="rc", n=n, pos=pos, status=st, divs=divs, cmd=cmd, conf=conf, src="wiki-rifle-corps")


def mc(n, pos, tds, mdn, st="R", cmd=None):
    return dict(kind="mc", n=n, pos=pos, status=st, divs=d("td", *tds) + d("md", mdn), cmd=cmd, conf="medium", src="wiki-mech-corps")


def cc(n, pos, cds, st="R"):
    return dict(kind="cc", n=n, pos=pos, status=st, divs=d("cd", *cds), cmd=None, conf="medium", src="ww2weapons-red-army-1941")


# parent -> korps og selvstendige divisjoner. Periodene: korps til 15.07., divisjoner til 10.07.1941 (som på tysk side).
OOB = {
    # ---------------- Det leningradske militærdistriktet / Nordfronten
    "su-14a": [rc(42, (30.6, 66.9), d("rd", 104, 122))] + d("rd", 14, 52),
    "su-7a": d("rd", 54, 71, 168, 237),
    "su-23a": [rc(19, (28.9, 60.85), d("rd", 115, 142)), rc(50, (29.3, 60.6), d("rd", 43, 70, 123)),
               mc(10, (29.6, 60.4), (21, 24), 198, cmd="Gen.major I. G. Lazarev")],
    "f-len": [mc(1, (28.3, 57.8), (1, 3), 163, cmd="Gen.major M. L. Tsjernjavskij")] + d("rd", 177, 191),
    # ---------------- Nordvestfronten (Det baltiske spesielle militærdistriktet)
    "su-8a": [rc(10, (21.8, 55.7), d("rd", 10, 48, 90)), rc(11, (22.6, 55.3), d("rd", 11, 125)),
              mc(12, (23.3, 55.9), (23, 28), 202, cmd="Gen.major N. M. Sjestopalov")],
    "su-11a": [rc(16, (23.4, 54.6), d("rd", 5, 33, 188)), rc(29, (25.0, 54.7), d("rd", 179, 184), conf="medium"),
               mc(3, (24.5, 54.6), (2, 5), 84, cmd="Gen.major A. V. Kurkin")] + d("rd", 23, 126, 128),
    "su-27a": [rc(22, (26.7, 58.0), d("rd", 180, 182), st="R"), rc(24, (26.8, 57.2), d("rd", 181, 183), st="R")] + d("rd", 16, 67),
    # ---------------- Vestfronten (Det vestlige spesielle militærdistriktet)
    "su-3a": [rc(4, (23.7, 53.65), d("rd", 27, 56, 85)), mc(11, (24.3, 53.3), (29, 33), 204, cmd="Gen.major D. K. Mostovenko")],
    "su-10a": [rc(1, (22.6, 53.4), d("rd", 2, 8), cmd="Gen.major F. D. Rubtsov"), rc(5, (22.4, 52.95), d("rd", 13, 86, 113)),
               mc(6, (23.2, 53.1), (4, 7), 29, cmd="Gen.major M. G. Khatskilevitsj"), mc(13, (23.2, 52.75), (25, 31), 208, cmd="Gen.major P. N. Akhljustin"),
               cc(6, (22.1, 53.2), (6, 36))] + d("rd", 155),
    "su-4a": [rc(28, (23.8, 52.15), d("rd", 6, 42, 49, 75)), mc(14, (24.4, 52.2), (22, 30), 205, cmd="Gen.major S. I. Oborin")],
    "f-west": [rc(2, (27.6, 53.8), d("rd", 100, 161), st="R"), rc(21, (25.3, 53.9), d("rd", 17, 24, 37), st="R"),
               rc(44, (27.4, 54.0), d("rd", 64, 108), st="R", cmd="Gen.major V. A. Jusjkevitsj"), rc(47, (29.2, 53.1), d("rd", 55, 121, 143), st="R"),
               mc(17, (26.0, 53.1), (27, 36), 209, cmd="Gen.major M. P. Petrov"), mc(20, (28.5, 54.2), (26, 38), 210, cmd="Gen.major A. G. Nikitin"),
               dict(kind="abc", n=4, pos=(28.2, 53.5), status="R", divs=d("abb", 7, 8, 214), cmd=None, conf="high", src="wiki-rifle-corps")],
    # ---------------- Sørvestfronten (Det kievske spesielle militærdistriktet)
    "su-5a": [rc(15, (24.5, 51.2), d("rd", 45, 62)), rc(27, (24.3, 50.8), d("rd", 87, 124, 135)),
              mc(22, (26.2, 50.6), (19, 41), 215, cmd="Gen.major S. M. Kondrusev")],
    "su-6a": [rc(6, (23.4, 49.95), d("rd", 41, 97, 159)), rc(37, (25.2, 50.1), d("rd", 80, 139, 141), st="R"),
              mc(4, (24.0, 49.8), (8, 32), 81, cmd="Gen.major A. A. Vlasov"), mc(15, (25.15, 50.08), (10, 37), 212, cmd="Gen.major I. I. Karpezo"),
              cc(5, (24.3, 50.1), (3, 14))],
    "su-26a": [rc(8, (22.9, 49.7), d("rd", 99, 173) + d("mrd", 72), cmd="Gen.major M. G. Snegov"),
               mc(8, (23.5, 49.35), (12, 34), 7, cmd="Gen.ltn. D. I. Rjabysjev")],
    "su-12a": [rc(13, (23.6, 49.0), d("mrd", 44, 58, 192), cmd="Gen.major N. K. Kirillov", conf="medium"),
               rc(17, (25.3, 48.5), d("mrd", 60, 96) + d("rd", 164), cmd="Gen.major I. V. Galanin", conf="medium"),
               mc(16, (26.6, 48.7), (15, 39), 240, cmd="Gen.major A. D. Sokolov")],
    "f-sw": [rc(31, (28.6, 51.0), d("rd", 193, 195, 200), st="R"), rc(36, (25.7, 50.4), d("rd", 140, 146, 228), st="R"),
             rc(49, (29.0, 49.5), d("rd", 190, 197, 199), st="R", conf="medium"), rc(55, (26.3, 49.0), d("rd", 130, 169, 189), st="R", conf="medium"),
             mc(9, (27.6, 50.6), (20, 35), 131, cmd="Gen.major K. K. Rokossovskij"), mc(19, (28.6, 49.9), (40, 43), 213, cmd="Gen.major N. V. Feklenko"),
             mc(24, (27.0, 49.4), (45, 49), 216, cmd="Gen.major V. I. Tsjistjakov")],
    # ---------------- Det odessiske militærdistriktet: 9. selvstendige armé
    "su-9a": [rc(14, (28.6, 45.6), d("rd", 25, 51), cmd="Gen.major D. G. Jegorov"), rc(35, (28.8, 47.0), d("rd", 95, 176)),
              rc(48, (27.9, 47.8), d("mrd", 30) + d("rd", 74, 150)), cc(2, (28.6, 46.3), (5, 9)),
              mc(2, (29.6, 46.85), (11, 16), 15, cmd="Gen.ltn. J. V. Novoselskij"), mc(18, (30.3, 46.2), (44, 47), 218, cmd="Gen.major P. V. Volokh")],
    # ---------------- Stavkas reservearmeer (på vei vestover)
    "su-16a": [rc(32, (27.0, 50.2), d("rd", 46, 152), st="R"), mc(5, (27.1, 50.35), (13, 17), 109, cmd="Gen.major I. P. Aleksejenko")],
    "su-19a": [rc(25, (32.0, 49.4), d("rd", 127, 134, 162), st="R"), rc(34, (31.5, 49.3), d("rd", 129, 158, 171), st="R"),
               mc(26, (32.3, 48.6), (52, 56), 103, cmd="Gen.major N. J. Kiritsjenko")],
    "su-20a": [rc(61, (36.1, 53.0), d("rd", 110, 144, 172), st="R"), rc(69, (35.0, 53.5), d("rd", 73, 229, 233), st="R", conf="medium"),
               mc(7, (36.7, 55.4), (14, 18), 1, cmd="Gen.major V. I. Vinogradov")] + d("rd", 18),
    "su-21a": [rc(63, (31.3, 51.5), d("rd", 53, 148, 167), st="R"), rc(66, (31.6, 51.8), d("rd", 61, 117, 154), st="R"),
               mc(25, (36.2, 50.0), (50, 55), 219, cmd="Gen.major S. M. Krivosjein")],
    "su-22a": [rc(51, (30.5, 56.3), d("rd", 98, 112, 153), st="R"), rc(62, (29.8, 56.0), d("rd", 170, 174, 186), st="R")],
    "su-24a": [rc(52, (34.0, 55.0), d("rd", 133, 166, 178), st="R"), rc(53, (34.6, 55.3), d("rd", 91, 107, 119), st="R")],
    "su-28a": [rc(30, (36.0, 52.9), d("rd", 19, 149, 217), st="R"), rc(33, (34.3, 54.1), d("rd", 89, 120, 145), st="R")],
}

# korps som byttet overordnet de første dagene: (fra, til, overordnet)
PERIODS = {
    "su-rc-7": [(D0, "1941-06-25", "stavka"), ("1941-06-25", "1941-07-15", "f-south")],
    "su-rc-9": [(D0, "1941-06-25", "stavka"), ("1941-06-25", "1941-07-15", "f-south")],
}
EXTRA = [  # selvstendige korps i Odessa-distriktet (Dnepropetrovsk og Krim)
    ("su-rc-7", rc(7, (35.0, 48.5), d("rd", 116, 196, 206), st="R", cmd="Gen.major K. L. Dobroserdov")),
    ("su-rc-9", rc(9, (34.1, 44.95), d("rd", 106, 156) + d("cd", 32), st="R", cmd="Gen.ltn. P. I. Batov")),
]
