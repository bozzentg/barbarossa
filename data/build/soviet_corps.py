"""Sovjetiske stridsvogn- og mekaniserte korps 1942–45 (v0.8).

Kilde: valka.cz / armedconflicts.com («Nadřízené velitelství» og «Velitelé» for hvert korps), som bygger på Feskov m.fl.
(2003) og Drogovoz (2001). Rådata står i soviet_corps_valka.txt. Én linje per korpslinje: stridsvognkorpset og det
gardekorpset (eller mekaniserte korpset) det ble omdannet til, har samme id, slik at historikken henger sammen.

Kildeformat:
  @ id tNNNN                  ny blokk (en kildeside) for korpslinjen id
  DD.MM.YYYY-DD.MM.YYYY navn  overordnet kommando (armé, front, militærdistrikt, Stavka)
  ~ DD.MM.YYYY-…              samme, men datoene er vår egen tidfesting (lav sikkerhet)
  ! DD.MM.YYYY-DD.MM.YYYY navn sjef
  = DD.MM.YYYY DD.MM.YYYY     opprettet / oppløst eller omdannet
  > art nr                    omdannet til (art: gtc, mc, gmc) på blokkens sluttdato

Korpsene får ingen egne spor: plasseringen avledes fra overordnet armé eller front (skjematisk). Perioder der kilden
ikke sier hvem korpset hørte under, får korpset ikke navn i appen (det vises ikke) i stedet for å gjette.
"""
import re
from datetime import date, timedelta
from pathlib import Path

import soviet as SV
import soviet_armies as SA
import soviet_subs as SS

RAW = Path(__file__).with_name("soviet_corps_valka.txt")
MAX_GAP = 45  # dager uten kilde vi lar forrige overordnede gjelde videre

KIND = {  # art: (enhetstype, navn no, navn en, kort no, kort en)
    "tc": ("armour", "{n}. stridsvognkorps", "{o} Tank Corps", "{n}. SvK", "{o} TC"),
    "gtc": ("armour", "{n}. gardestridsvognkorps", "{o} Guards Tank Corps", "{n}. GSvK", "{o} Gds TC"),
    "mc": ("armour", "{n}. mekaniserte korps", "{o} Mechanised Corps", "{n}. MK", "{o} MC"),
    "gmc": ("armour", "{n}. gardemekaniserte korps", "{o} Guards Mechanised Corps", "{n}. GMK", "{o} Gds MC"),
}
FIRST_KIND = {"su-tk": "tc", "su-mk": "mc", "su-gmk": "gmc"}

SOURCE = dict(id="valka-corps", kind="web", role="used", title="valka.cz – sovjetiske stridsvogn- og mekaniserte korps 1942–45",
              title_en="valka.cz – Soviet tank and mechanised corps 1942–45", archive=None, signature=None,
              url="https://www.valka.cz/Tankove-sbory-c512069",
              note="Overordnede kommandoer, sjefer, opprettelse og gardeomdøping for hvert korps, bygd på Feskov m.fl. (2003) og "
                   "Drogovoz «Tankovyj metsj strany sovetov» (2001). Mange perioder er bare oppgitt med måned (satt til den 15.). "
                   "Rådata i data/build/soviet_corps_valka.txt.",
              note_en="Higher commands, commanders, formation and Guards redesignation for each corps, based on Feskov et al. (2003) "
                      "and Drogovoz (2001). Many periods are given by month only (set to the 15th). Raw data in data/build/soviet_corps_valka.txt.")


def _d(s):
    dd, mm, yy = s.split(".")
    return date(int(yy), int(mm), int(dd) if dd.isdigit() else 15)


def parse(path=RAW):
    out = {}
    cur = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("@"):
            _, uid, topic = line.split()
            cur = out.setdefault(uid, dict(subs=[], cmds=[], life=[], renames=[], topics=[]))
            cur["topics"].append(topic)
            block_end = None
            continue
        if line.startswith("!"):
            span, name = line[1:].strip().split(" ", 1)
            a, b = span.split("-")
            cur["cmds"].append((_d(a), _d(b), name.strip()))
        elif line.startswith("="):
            a, b = line[1:].split()
            cur["life"].append((_d(a), _d(b)))
            block_end = _d(b)
        elif line.startswith(">"):
            k, n = line[1:].split()
            cur["renames"].append((block_end, k, int(n)))
        else:
            own = line.startswith("~")
            span, name = line.lstrip("~ ").split(" ", 1)
            a, b = span.split("-")
            cur["subs"].append((_d(a), _d(b), name.strip(), not own))
    return out


# ---------------------------------------------------------------- armé-oppslag: (art, nr) på en dato -> armé-id
_ARMY_RE = re.compile(r"^(\d+)(?:st|nd|rd|th) (Guards )?(Tank |Shock )?Army$")


def _army_index():
    idx = []
    for a in SA.ARMIES:
        life = [(date.fromisoformat(x.strip()), date.fromisoformat(y.strip()))
                for x, y in (p.split(":") for p in a["life"].split(","))]
        renames = sorted((date.fromisoformat(x.split()[0]), x.split()[1], int(x.split()[2]))
                         for x in a.get("rename", "").split(";") if x.strip())
        for lo, hi in life:
            cuts = [lo] + [r[0] for r in renames if lo < r[0] < hi] + [hi]
            for x, y in zip(cuts, cuts[1:]):
                kind, n = a["kind"], a["n"]
                for r in renames:
                    if r[0] <= x:
                        kind, n = r[1], r[2]
                idx.append((kind, n, x, y, a["id"]))
    return idx


ARMY_IDX = _army_index()


def army_of(name, d):
    m = _ARMY_RE.match(name)
    if not m:
        return None
    n, gds, sub = int(m.group(1)), bool(m.group(2)), (m.group(3) or "").strip()
    kind = {("", False): "a", ("", True): "ga", ("Tank", False): "ta", ("Tank", True): "gta", ("Shock", False): "sh"}[(sub, gds)]
    for k, nn, x, y, aid in ARMY_IDX:
        if k == kind and nn == n and x <= d < y:
            return aid
    return False   # en armé vi ikke har (f.eks. 1. stridsvognarmé 1942): ukjent


def parent_of(name, d):
    """Kildens kommando -> (enhets-id | None). None betyr ukjent i vår modell."""
    a = army_of(name, d)
    if a:
        return a
    if a is False:
        return None
    try:
        f = SS.front_of(name, d)
    except ValueError:
        return None
    if f != "stavka":
        fs, fe = SS.SPANS[f]
        if not (fs <= d < fe):
            return None
    return f


def lineage(uid, rec):
    """-> dict(periods=[(fra, til, forelder, fra_kilden)], names=[…], cmds=[…])"""
    day, src = {}, {}
    for s, e, name, sourced in rec["subs"]:
        p = parent_of(name, s)
        d = s
        while d <= e:
            pd = p if p is not None else None
            if p is not None and p.startswith("su-") and p != "stavka":
                # armeen må finnes på dagen (livsløp med hull)
                if not any(x <= d < y and aid == p for _, _, x, y, aid in ARMY_IDX):
                    pd = None
            if pd is not None:
                day[d], src[d] = pd, sourced
            d += timedelta(days=1)
    if not day:
        return None
    lo = min(x for x, _ in rec["life"])
    hi = min(max(y for _, y in rec["life"]), date(1945, 5, 9))
    # korte hull: forrige overordnede gjelder videre
    seq, last, gap = [], None, 0
    d = lo
    while d < hi:
        if d in day:
            last, gap = (day[d], src[d]), 0
        elif last is not None:
            gap += 1
            if gap <= MAX_GAP:
                day[d], src[d] = last
            else:
                last = None
        d += timedelta(days=1)
    periods = []
    d = lo
    while d < hi:
        if d in day:
            if periods and periods[-1][2] == day[d] and periods[-1][1] == d and periods[-1][3] == src[d]:
                periods[-1][1] = d + timedelta(days=1)
            else:
                periods.append([d, d + timedelta(days=1), day[d], src[d]])
        d += timedelta(days=1)
    # navn: art og nummer etter omdøpingene, bare der korpset har en kjent overordnet
    kind0 = FIRST_KIND[uid.rsplit("-", 1)[0]]
    n0 = int(uid.rsplit("-", 1)[1])
    renames = sorted(r for r in rec["renames"] if r[0])
    blocks = []
    for x, y, _, _ in periods:
        if blocks and blocks[-1][1] == x:
            blocks[-1][1] = y
        else:
            blocks.append([x, y])
    names = []
    for x, y in blocks:
        cuts = [x] + [r[0] for r in renames if x < r[0] < y] + [y]
        for a, b in zip(cuts, cuts[1:]):
            kind, n = kind0, n0
            for r in renames:
                if r[0] <= a:
                    kind, n = r[1], r[2]
            typ, nb, en, snb, sen = KIND[kind]
            o = SV.ORD_EN(n)
            names.append(dict(valid_from=a.isoformat(), valid_to=b.isoformat(), name=nb.format(n=n), short=snb.format(n=n),
                              name_en=en.format(o=o), short_en=sen.format(o=o)))
    cmds = [dict(valid_from=a.isoformat(), valid_to=min(b, hi).isoformat(), name=nm) for a, b, nm in rec["cmds"] if a < hi]
    return dict(periods=[(a.isoformat(), b.isoformat(), p, s) for a, b, p, s in periods], names=names, cmds=cmds,
                topics=rec["topics"])


CORPS = {uid: lg for uid, rec in parse().items() if (lg := lineage(uid, rec))}
