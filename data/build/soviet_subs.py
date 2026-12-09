"""Daterte fronttilknytninger for sovjetiske armeer (v0.8).

Kilde: valka.cz / armedconflicts.com, feltet «Nadřízené velitelství / Higher Command» for hver armé, som bygger på
Feskov m.fl. (2003) og Kolťukov (red.), «Fronty, flota, armii, flotilii» (2003). Rådata står uendret i
soviet_subs_valka.txt (med kommentarer der vi har rettet åpenbare trykkfeil eller valgt bort en periode).

Navnene i kilden oversettes til våre frontlinjer (soviet.FRONTS) etter dato. Stavka-reserve, militærdistrikter og
operative grupper direkte under Stavka blir «stavka». Grupper som hørte inn under en front (f.eks. Volkhov-gruppen
i Leningradfronten, Svartehavsgruppen i Transkaukasusfronten, Kurland- og Samland-gruppene i 1945) blir den fronten.
Dager som kilden bare oppgir med måned (DD), settes til den 15.

fronts_for(army) gir en ny «fronts»-streng: kildens perioder der kilden har dekning, ellers armeens egne (avrundede)
tilknytninger fra soviet_armies.py.
"""
from datetime import date, timedelta
from pathlib import Path

import soviet as SV

RAW = Path(__file__).with_name("soviet_subs_valka.txt")
START, END = date(1941, 6, 22), date(1945, 5, 9)

SOURCE = dict(id="valka-armies", kind="web", role="used", title="valka.cz – sovjetiske armeer 1941–45, feltet «Nadřízené velitelství»",
              title_en="valka.cz – Soviet armies 1941–45, field “Higher Command”", archive=None, signature=None,
              url="https://www.valka.cz/Armady-c522335",
              note="Daterte overordnede kommandoer for hver armé (dag for dag), bygd på Feskov m.fl. «Krasnaja Armija v pobedach i "
                   "poraženijach» (2003) og Kolťukov (red.) «Fronty, floty, armii, flotilii» (2003). Rådata i data/build/soviet_subs_valka.txt.",
              note_en="Dated higher commands for each army (day by day), based on Feskov et al. (2003) and Kolťukov (ed.) (2003). "
                      "Raw data in data/build/soviet_subs_valka.txt.")


def _d(s):
    dd, mm, yy = s.split(".")
    if not mm.isdigit() or not yy.isdigit():
        return None
    return date(int(yy), int(mm), 15 if not dd.isdigit() else int(dd))


def parse_raw(path=RAW):
    """{army_id: [(start, end, name, topic), …]} i kildens rekkefølge."""
    out, cur, topic = {}, None, None
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("@"):
            _, cur, topic = line.split()
            out.setdefault(cur, [])
            continue
        span, name = line.split(" ", 1)
        a, b = span.split("-", 1)
        da, db = _d(a), _d(b)
        if da is None:
            continue
        out[cur].append((da, db or END, name.strip(), topic))
    return out


def _lineage_span(fid):
    f = next(x for x in SV.FRONTS if x["id"] == fid)
    return date.fromisoformat(f["names"][0][0]), date.fromisoformat(f["names"][-1][1])


SPANS = {f["id"]: _lineage_span(f["id"]) for f in SV.FRONTS}


def front_of(name, d):
    """Kildens kommandonavn -> vår front-id (eller 'stavka') på datoen d."""
    n = name.lower().replace("byelorussian", "belorussian").replace("north caucasus", "north-caucasian")
    y = d.isoformat()
    if "group of forces under" in n or "stalingrad group" in n or "trubnikov" in n:
        return "stavka"
    if "khozin" in n:
        return "f-nw"
    if "courland" in n:
        return "f-len"
    if "samland" in n or "sambian" in n:
        return "f-west"
    if "volkhov group" in n or "leningrad group" in n:
        return "f-len"
    if "black sea group" in n or ("northern group" in n and y < "1943-03-01"):
        return "f-tc"
    if "don group" in n or "primorsky group" in n:
        return "f-nc1"
    if "theatre" in n or "command" in n or "commissariat" in n or "military district" in n or "defence zone" in n \
            or "crimean troops" in n or "reserve armies" in n or "mozhaisk" in n or "moscow reserve" in n:
        return "stavka"
    if n.startswith("reserve front"):
        return "f-res" if y < "1942-01-01" else "stavka"
    if "1st baltic" in n or n.startswith("kalinin"):
        return "f-kal"
    if "2nd baltic" in n or n.startswith("baltic front"):
        return "f-bry"
    if "3rd baltic" in n:
        return "f-3baltic"
    if "3rd belorussian" in n or n.startswith("western front"):
        return "f-west"
    if "2nd belorussian" in n:
        return "f-2bf1" if y < "1944-04-10" else "f-2bf"
    if "1st belorussian" in n or n.startswith("belorussian front"):
        return "f-sw"
    if n.startswith("central front"):
        return "f-cen1" if y < "1942-01-01" else "f-sw"
    if n.startswith("don front"):
        return "f-sw"
    if n.startswith("stalingrad front"):
        return "f-sw" if y < "1942-09-28" else "f-se"
    if "south-eastern" in n:
        return "f-se"
    if "south-western" in n:
        return "f-sw" if y < "1942-10-01" else "f-sw2"
    if n.startswith("southern front"):
        return "f-south" if y < "1942-09-01" else "f-se"
    if "4th ukrainian" in n:
        return "f-se" if y < "1944-06-01" else "f-4uf"
    if "3rd ukrainian" in n:
        return "f-sw2"
    if "2nd ukrainian" in n or n.startswith("steppe front"):
        return "f-steppe"
    if "1st ukrainian" in n or n.startswith("voronezh"):
        return "f-vor"
    if n.startswith(("bryansk", "orel", "kursk")):
        return "f-bry1" if y < "1941-12-01" else "f-bry"
    if n.startswith("north-western"):
        return "f-nw"
    if n.startswith(("northern front", "leningrad")):
        return "f-len"
    if n.startswith("karelian"):
        return "f-kar"
    if n.startswith("volkhov"):
        return "f-vol1" if y < "1942-05-01" else "f-vol2"
    if n.startswith(("caucasian", "crimean")):
        return "f-crimea"
    if n.startswith("transcaucasian"):
        return "f-tc" if y >= "1942-05-01" else "stavka"
    if n.startswith("north-caucasian"):
        return "f-nc1" if y < "1942-12-01" else "f-nc2"
    raise ValueError(f"ukjent kommando: {name} ({y})")


def _parse_fronts(s):
    return [(date.fromisoformat(x.split()[0]), x.split()[1]) for x in (p.strip() for p in s.split(";")) if x]


def _life(a):
    out = []
    for part in a["life"].split(","):
        x, y = part.strip().split(":")
        out.append((date.fromisoformat(x), date.fromisoformat(y)))
    return out


RAWDATA = parse_raw()


def fronts_for(a):
    """[(dato, front, fra_kilden)] for armeen a; fra_kilden er True når perioden starter på en dag kilden dekker."""
    old = _parse_fronts(a["fronts"])
    lo = min(x for x, _ in _life(a))
    hi = max(y for _, y in _life(a))
    day = {}
    d, i = lo, 0
    while d <= hi:                                   # egne data først
        while i + 1 < len(old) and old[i + 1][0] <= d:
            i += 1
        if old[0][0] <= d:
            day[d] = old[i][1]
        d += timedelta(days=1)
    sourced = {}
    for s, e, name, _ in RAWDATA.get(a["id"], []):   # kilden overstyrer der den har dekning
        f0 = front_of(name, s)                       # hele perioden tolkes etter startdatoen
        d = max(s, lo)
        while d <= min(e, hi):                       # sluttdatoen tas med; neste periode overskriver skiftedagen
            sourced[d] = f0
            d += timedelta(days=1)
    if sourced:                                      # korte hull mellom to kildeperioder: forrige kommando gjelder videre
        d, last = min(sourced), None
        while d <= max(sourced):
            if d in sourced:
                last = sourced[d]
            else:
                sourced[d] = last
            d += timedelta(days=1)
    for d in sorted(sourced):
        f = sourced[d]
        if f != "stavka":
            fs, fe = SPANS[f]
            if not (fs <= d < fe):                   # fronten finnes ikke (ennå/lenger) i vår modell: behold forrige
                f = day.get(d - timedelta(days=1), "stavka")
                if f != "stavka" and not (SPANS[f][0] <= d < SPANS[f][1]):
                    f = "stavka"
        day[d] = f
    seq, prev = [], None
    for d in sorted(day):
        if day[d] != prev:
            seq.append((d.isoformat(), day[d], d in sourced))
            prev = day[d]
    return seq
