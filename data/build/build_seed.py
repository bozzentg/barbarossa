#!/usr/bin/env python3
"""Bygger kanonisk seed-fil (data/seed/barbarossa_seed.json) fra kildemodulene i denne mappen.

Kjør:  python3 data/build/build_seed.py
Formatet er det samme som API-ets /api/export og loaderen leser.
"""
import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import armies as AR  # noqa: E402
import equipment as EQ  # noqa: E402
import events as EV  # noqa: E402
import geo  # noqa: E402
import i18n_en as EN  # noqa: E402
import engagements as EG  # noqa: E402
import battle_details as BD  # noqa: E402
import front_stats as FS  # noqa: E402
import arsenal as AS  # noqa: E402
import oob_1941 as OOB  # noqa: E402
import soviet as SV  # noqa: E402
import soviet_armies as SA  # noqa: E402
import soviet_oob as SO  # noqa: E402
import soviet_subs as SS  # noqa: E402
import soviet_corps as SC  # noqa: E402
import soviet_battles as SB  # noqa: E402
import regiments as RG  # noqa: E402
from sources import SOURCES as BASE_SOURCES  # noqa: E402

SOURCES = BASE_SOURCES + EQ.SOURCES + EG.SOURCES + FS.SOURCES + AS.SOURCES + SV.SOURCES + [SS.SOURCE, SC.SOURCE]

D0 = "1941-06-22"
END = "1945-05-09"
OUT = HERE.parent / "seed" / "barbarossa_seed.json"

units: dict = {}
subs: list = []
positions: list = []
warnings: list = []


def d(s):
    return date.fromisoformat(s)


def add_unit(uid, **kw):
    if uid in units:
        warnings.append(f"duplikat enhet ignorert: {uid}")
        return False
    base = dict(id=uid, nation="DE", branch="Heer", echelon=None, type="infantry", names=[], commanders=[],
                archive_ref=None, description=None, fate=None, confidence="high", sources=[], template=False)
    base.update(kw)
    units[uid] = base
    return True


def add_sub(unit, parent, f, t, conf="high", src=None, kind="organic"):
    subs.append(dict(unit=unit, parent=parent, valid_from=f, valid_to=t, kind=kind, confidence=conf, source=src))


def add_track(uid, pts, src="barch-rh2-lagekarten", precision="schematic", hold_days=None):
    for (dt, lon, lat, status) in pts:
        positions.append(dict(unit=uid, date=dt, lon=lon, lat=lat, status=status, precision=precision,
                              source=src, hold_days=hold_days))


RANK = re.compile(r"^(GenLt|GenMaj|GenOberst|GFM|Oberst|Gen\.d\.[A-Za-z]+\.|Gen\.|SS-[A-Za-z]+\.)\s+")

# ---------------------------------------------------------------- rot og armégrupper
for r in AR.ROOTS:
    add_unit(r["id"], echelon=r["echelon"], type=r["type"], branch="Wehrmacht",
             names=[dict(valid_from=a, valid_to=b, name=n, short=s) for a, b, n, s in r["names"]],
             archive_ref=r["archive"], description=r["description"], sources=["barch-ma"])
for g in AR.ARMY_GROUPS:
    add_unit(g["id"], echelon="army_group", type="hq", archive_ref=g["archive"], fate=g["fate"],
             confidence=g.get("conf", "high"),
             names=[dict(valid_from=a, valid_to=b, name=n, short=s) for a, b, n, s in g["names"]],
             commanders=[dict(valid_from=a, valid_to=b, name=n) for a, b, n in g["cmds"]],
             sources=["barch-ma", g["archive"].replace("BArch ", "barch-").replace(" ", "").lower().replace("rh19-", "rh19-")])
    for a, b, p in AR.AG_PARENT[g["id"]]:
        add_sub(g["id"], p, a, b, src="barch-ma")

# ---------------------------------------------------------------- armeer
for a in AR.ARMIES:
    add_unit(a["id"], echelon="army", type=a["type"], nation=a.get("nation", "DE"),
             branch={"DE": "Heer", "RO": "Armata Română", "IT": "Regio Esercito", "HU": "Magyar Királyi Honvédség"}[a.get("nation", "DE")],
             archive_ref=a["archive"], fate=a["fate"], confidence=a.get("conf", "high"),
             names=[dict(valid_from=x, valid_to=y, name=n, short=s) for x, y, n, s in a["names"]],
             commanders=[dict(valid_from=x, valid_to=y, name=n) for x, y, n in a["cmds"]],
             sources=["barch-rh20", "drzw"])
    if a["id"].startswith("ss-pzaok"):
        units[a["id"]]["branch"] = "Waffen-SS"
    for x, y, p in a["parents"]:
        add_sub(a["id"], p, x, y, conf=a.get("conf", "high"), src="barch-rh20")
    if a["id"] in AR.TRACKS:
        add_track(a["id"], AR.TRACKS[a["id"]])

# ---------------------------------------------------------------- Luftwaffe (luftflåtene i øst)
for uid, ech, names, cmds, (desc, desc_en) in AS.LW_UNITS:
    add_unit(uid, echelon=ech, type="hq" if ech == "command" else "air", branch="Luftwaffe", description=desc,
             names=[dict(valid_from=a, valid_to=b, name=n, short=s) for a, b, n, s in names],
             commanders=[dict(valid_from=a, valid_to=b, name=n) for a, b, n in cmds],
             archive_ref="BArch RL 2" if uid == "okl" else "BArch RL 7", sources=["wiki-luftflotten"])
    units[uid]["_desc_en"] = desc_en
    if uid != "okl":
        add_sub(uid, "okl", names[0][0], names[-1][1], src="wiki-luftflotten")
air_support = [dict(unit=u, supported=g, valid_from=a, valid_to=b, source="wiki-luftflotten") for u, a, b, g in AS.SUPPORT]

# ---------------------------------------------------------------- sovjetisk side: Stavka, fronter, armeer, luftarmeer
SU = dict(nation="SU", branch="RKKA")
su_names = lambda lst: [dict(valid_from=a, valid_to=b, name=n, short=s, name_en=ne, short_en=se) for a, b, n, s, ne, se in lst]  # noqa: E731
st = SV.STAVKA
add_unit("stavka", echelon="command", type="hq", **SU, names=su_names(st["names"]), archive_ref="TsAMO", description=st["desc"][0],
         commanders=[dict(valid_from=a, valid_to=b, name=n) for a, b, n in st["cmds"]], sources=["wiki-soviet-fronts", "tsamo"])
units["stavka"]["_desc_en"] = st["desc"][1]
add_track("stavka", [(D0, 37.62, 55.75, "reserve")], src="tsamo", precision="approx")
for f in SV.FRONTS:
    add_unit(f["id"], echelon="army_group", type="hq", **SU, names=su_names(f["names"]), archive_ref="TsAMO", confidence="high",
             description=f["desc"][0], fate=f["fate"][0], commanders=[dict(valid_from=a, valid_to=b, name=n) for a, b, n in f["cmds"]],
             sources=["wiki-soviet-fronts", "ru-fronts-list", "tsamo"])
    units[f["id"]].update(_desc_en=f["desc"][1], _fate_en=f["fate"][1])
    add_sub(f["id"], "stavka", f["names"][0][0], f["names"][-1][1], src="wiki-soviet-fronts")

SU_KIND = {"a": ("infantry", "{n}. armé", "{o} Army", "{n}. A", "{o} A"), "sh": ("infantry", "{n}. sjokkarmé", "{o} Shock Army", "{n}. SjA", "{o} Shock A"),
           "ga": ("infantry", "{n}. gardearmé", "{o} Guards Army", "{n}. GA", "{o} Gds A"), "ta": ("armour", "{n}. stridsvognarmé", "{o} Tank Army", "{n}. SvA", "{o} TA"),
           "gta": ("armour", "{n}. gardestridsvognarmé", "{o} Guards Tank Army", "{n}. GSvA", "{o} Gds TA"),
           "coast": ("infantry", "Kystarmeen", "Coastal Army", "KystA", "Coastal A"),
           "scoast": ("infantry", "Den selvstendige kystarmeen", "Separate Coastal Army", "S. KystA", "Sep. Coastal A"),
           "va": ("air", "{n}. luftarmé", "{o} Air Army", "{n}. LA", "{o} AA")}


def su_periods(spec):
    return [tuple(x.strip() for x in p.split(":")) for p in spec.split(",")]


def su_army(a, branch="RKKA"):
    life = su_periods(a["life"])
    renames = sorted((x.split()[0], x.split()[1], int(x.split()[2])) for x in a.get("rename", "").split(";") if x.strip())
    names, dur = [], {}
    for lo, hi in life:
        cuts = [lo] + [r[0] for r in renames if lo < r[0] < hi] + [hi]
        for x, y in zip(cuts, cuts[1:]):
            kind, n = a["kind"], a["n"]
            for r in renames:
                if r[0] <= x:
                    kind, n = r[1], r[2]
            typ, nb, en, snb, sen = SU_KIND[kind]
            o = SV.ORD_EN(n)
            names.append(dict(valid_from=x, valid_to=y, name=nb.format(n=n), short=snb.format(n=n), name_en=en.format(o=o), short_en=sen.format(o=o)))
            dur[typ] = dur.get(typ, 0) + (d(y) - d(x)).days
    cmds = [dict(valid_from=c.split(":", 1)[0], valid_to=c.split(":", 1)[1].split(" ", 1)[0], name=c.split(":", 1)[1].split(" ", 1)[1])
            for c in (x.strip() for x in a.get("cmds", "").split(";")) if c]
    fate = a.get("fate")
    add_unit(a["id"], echelon="army", type=max(dur, key=dur.get), nation="SU", branch=branch, names=names, commanders=cmds,
             archive_ref="TsAMO", fate=fate[0] if fate else None, confidence="medium",
             sources=["wiki-soviet-armies", "tsamo"] + (["valka-armies"] if a["id"] in SS.RAWDATA else []))
    if fate:
        units[a["id"]]["_fate_en"] = fate[1]
    if branch == "VVS":
        fr = sorted((x.split()[0], x.split()[1], False) for x in a["fronts"].split(";") if x.strip())
    else:
        fr = SS.fronts_for(a)                      # daterte tilknytninger (valka.cz) der kilden dekker, ellers egne
    for lo, hi in life:
        for i, (fd, fid, sourced) in enumerate(fr):
            nxt = fr[i + 1][0] if i + 1 < len(fr) else "9999-12-31"
            x, y = max(fd, lo), min(nxt, hi)
            if x < y:
                add_sub(a["id"], fid, x, y, conf="high" if sourced else "medium", src="valka-armies" if sourced else "wiki-soviet-armies")
    if a.get("track"):
        add_track(a["id"], SV.track(a["track"]), src="wiki-soviet-armies")


for a in SA.ARMIES:
    su_army(a)
for a in SA.AIR_ARMIES:
    su_army(a, branch="VVS")


def su_node(node, parent, periods=None):
    kind, n = node["kind"], node["n"]
    is_corps = kind in SO.CORPS
    typ, nb, en, snb, sen = (SO.CORPS if is_corps else SO.DIV)[kind]
    ech = "corps" if is_corps else "brigade" if kind == "abb" else "division"
    uid = f"su-{kind}-{n}"
    until = "1941-07-15" if is_corps else "1941-07-10"
    periods = periods or [(D0, until, parent)]
    src = node.get("src", "wiki-rifle-corps")
    conf = node.get("conf", "medium") if is_corps else "medium"
    o = SV.ORD_EN(n)
    ok = add_unit(uid, echelon=ech, type=typ, nation="SU", branch="RKKA", confidence=conf, sources=[src],
                  names=[dict(valid_from=periods[0][0], valid_to=periods[-1][1], name=nb.format(n=n), short=snb.format(n=n),
                              name_en=en.format(o=o), short_en=sen.format(o=o))],
                  commanders=[dict(valid_from=D0, valid_to=until, name=node["cmd"])] if node.get("cmd") else [])
    if not ok:
        return
    for a, b, p in periods:
        add_sub(uid, p, a, b, conf=conf, src=src)
    if node.get("pos"):
        positions.append(dict(unit=uid, date=D0, lon=node["pos"][0], lat=node["pos"][1], status=SV.STATUS[node["status"]],
                              precision="schematic", source=src, hold_days=2))
    for c in node.get("divs", []):
        su_node(c, uid)


for parent, nodes in SO.OOB.items():
    for node in nodes:
        su_node(node, parent)
for uid, node in SO.EXTRA:
    su_node(node, None, SO.PERIODS[uid])
# stridsvogn- og mekaniserte korps 1942–45 (plassering avledes fra overordnet armé/front)
for uid, c in SC.CORPS.items():
    add_unit(uid, echelon="corps", type="armour", nation="SU", branch="RKKA", names=c["names"], commanders=c["cmds"],
             archive_ref="TsAMO", confidence="medium", sources=["valka-corps", "tsamo"])
    for a, b, p, sourced in c["periods"]:
        add_sub(uid, p, a, b, conf="medium" if sourced else "low", src="valka-corps")
for u in units.values():
    if u["nation"] == "SU":
        for c in u["commanders"]:
            c["name"] = SV.cmd_en(c["name"])

# ---------------------------------------------------------------- slagorden 22.06.1941
DEFAULT_UNTIL = {"corps": "1941-07-15", "division": "1941-07-10", "brigade": "1941-07-31", "regiment": "1941-07-31"}
FAST = {"armour", "motorized"}
ARMY_LEVEL = {a["id"] for a in AR.ARMIES}


def node_until(node, parent_id):
    uid = node["id"]
    if uid in AR.DIV_SUBORD_UNTIL:
        return AR.DIV_SUBORD_UNTIL[uid]
    ech = node["echelon"]
    if node.get("nation", "DE") != "DE":
        return "1941-08-31"
    if ech == "division" and node["type"] in FAST:
        return "1941-07-31"
    if ech == "division" and node["type"] == "security":
        return "1941-08-31"
    return DEFAULT_UNTIL.get(ech, "1941-07-15")


def walk(node, parent_id, valid_from=D0):
    uid = node["id"]
    ech = node["echelon"]
    if uid in ARMY_LEVEL or ech == "army_group":
        for c in node.get("children", []):
            walk(c, uid, valid_from)
        return
    # perioder
    if uid in AR.CORPS_PARENTS:
        periods = AR.CORPS_PARENTS[uid]
    else:
        periods = [(valid_from, node_until(node, parent_id), parent_id)]
    last = max(p[1] for p in periods)
    names = [dict(valid_from=periods[0][0], valid_to=last, name=node["name"], short=node["short"])]
    if uid in AR.CORPS_RENAMES:
        names = [dict(valid_from=a, valid_to=b, name=n, short=s) for a, b, n, s in AR.CORPS_RENAMES[uid]]
    cmd = node.get("cmd")
    if cmd and ech in ("division", "brigade", "regiment"):
        cmd = RANK.sub("", cmd)
    ok = add_unit(uid, echelon=ech, type=node["type"], nation=node.get("nation", "DE"),
                  branch=node.get("branch", "Heer" if node.get("nation", "DE") == "DE" else {"RO": "Armata Română", "HU": "Magyar Királyi Honvédség", "SK": "Slovenská armáda", "IT": "Regio Esercito"}[node.get("nation")]),
                  names=names, confidence=node.get("conf", "high"), sources=[node.get("src", "wiki-oob-barbarossa")],
                  commanders=[dict(valid_from=periods[0][0], valid_to=min(last, "1941-12-31") if ech != "corps" else periods[0][1], name=cmd)] if cmd else [],
                  description=None)
    if not ok:
        return
    for a, b, p in periods:
        add_sub(uid, p, a, b, conf=node.get("conf", "high"), src=node.get("src", "wiki-oob-barbarossa"))
    if uid in AR.CORPS_TRACKS:
        add_track(uid, AR.CORPS_TRACKS[uid])
    elif uid in AR.EXTRA_CORPS_TRACKS:
        add_track(uid, AR.EXTRA_CORPS_TRACKS[uid])
    elif node.get("pos"):
        positions.append(dict(unit=uid, date=valid_from, lon=node["pos"][0], lat=node["pos"][1], status="attack",
                              precision="schematic", source=node.get("src", "wiki-oob-barbarossa"), hold_days=2))
    for c in node.get("children", []):
        walk(c, uid, valid_from)


for top in OOB.TOP:
    walk(top, None)
for la in OOB.LATE_ALLIES:
    node = la["node"]
    end = {"hu-gyorshadtest": "1941-11-24", "sk-armee": "1941-10-31", "it-csir": "1942-07-09"}[node["id"]]
    AR.CORPS_PARENTS[node["id"]] = [(la["valid_from"], end, la["parent"])]
    for c in node["children"]:
        AR.DIV_SUBORD_UNTIL[c["id"]] = end
    walk(node, la["parent"], la["valid_from"])

# ---------------------------------------------------------------- regimenter
def unit_window(uid):
    us = [s for s in subs if s["unit"] == uid]
    return min(s["valid_from"] for s in us), max(s["valid_to"] for s in us)


used_ids = set(units)
for div_id, (irs, ar, src) in RG.VERIFIED.items():
    if div_id not in units:
        warnings.append(f"regimenter: ukjent divisjon {div_id}")
        continue
    f, t = unit_window(div_id)
    mot = div_id.startswith("idmot")
    for n in irs:
        rid = f"ir-{n}"
        if rid in used_ids:
            rid = f"ir-{n}-{div_id}"
        used_ids.add(rid)
        nm = f"Infanterie-Regiment {n}" + (" (mot.)" if mot else "")
        add_unit(rid, echelon="regiment", type="motorized" if mot else "infantry", names=[dict(valid_from=f, valid_to=t, name=nm, short=f"IR {n}")],
                 sources=[src], confidence="high")
        add_sub(rid, div_id, f, t, src=src)
    if ar:
        aid = f"ar-{ar}"
        if aid in used_ids:
            aid = f"ar-{ar}-{div_id}"
        used_ids.add(aid)
        add_unit(aid, echelon="regiment", type="artillery", names=[dict(valid_from=f, valid_to=t, name=f"Artillerie-Regiment {ar}", short=f"AR {ar}")],
                 sources=[src], confidence="high" if div_id in ("id-44", "id-45", "id-72") else "medium")
        add_sub(aid, div_id, f, t, src=src)

f, t = unit_window("pd-7")
for uid, nm, short, ech, typ in RG.PD7:
    add_unit(uid, echelon=ech, type=typ, names=[dict(valid_from=f, valid_to=t, name=nm, short=short)],
             sources=["drzw"], confidence="medium")
    add_sub(uid, "pd-7", f, t, conf="medium", src="drzw")

# Detaljmal: IR 135 ned til lag
f, t = unit_window("ir-135")
TPL = dict(sources=["kstn-1941"], confidence="template", template=True)
for bi, b in enumerate(RG.ROMAN[:3]):
    bid = f"ir-135-{b.lower()}-btl"
    add_unit(bid, echelon="battalion", type="infantry", names=[dict(valid_from=f, valid_to=t, name=f"{b}. Bataillon / IR 135", short=f"{b}./IR 135")], **TPL)
    add_sub(bid, "ir-135", f, t, conf="template", src="kstn-1941")
    for k in range(1, 5):
        kn = bi * 4 + k
        kid = f"{bid}-{kn}kp"
        heavy = (k == 4)
        add_unit(kid, echelon="company", type="infantry", names=[dict(valid_from=f, valid_to=t, name=f"{kn}. Kompanie{' (MG)' if heavy else ''} / IR 135", short=f"{kn}./IR 135")], **TPL)
        add_sub(kid, bid, f, t, conf="template", src="kstn-1941")
        if kid == "ir-135-i-btl-1kp":
            for z in range(1, 4):
                zid = f"{kid}-zug{z}"
                add_unit(zid, echelon="platoon", type="infantry", names=[dict(valid_from=f, valid_to=t, name=f"{z}. Zug / 1./IR 135", short=f"{z}. Zug")], **TPL)
                add_sub(zid, kid, f, t, conf="template", src="kstn-1941")
                for g in range(1, 5):
                    gid = f"{zid}-gr{g}"
                    add_unit(gid, echelon="squad", type="infantry", names=[dict(valid_from=f, valid_to=t, name=f"{g}. Gruppe / {z}. Zug", short=f"{g}. Gr.")], **TPL)
                    add_sub(gid, zid, f, t, conf="template", src="kstn-1941")
for kn, nm in ((13, "13. (Infanteriegeschütz-)Kompanie"), (14, "14. (Panzerabwehr-)Kompanie")):
    kid = f"ir-135-{kn}kp"
    add_unit(kid, echelon="company", type="artillery" if kn == 13 else "antitank",
             names=[dict(valid_from=f, valid_to=t, name=f"{nm} / IR 135", short=f"{kn}./IR 135")], **TPL)
    add_sub(kid, "ir-135", f, t, conf="template", src="kstn-1941")

# ---------------------------------------------------------------- hendelser
events = []


def su_participants(e):
    """Sovjetiske deltakere (soviet_battles.py); advarer om ukjente enheter og enheter uten navn i slagets periode."""
    out = []
    for u in SB.SOVIET.get(e["id"], []):
        if u not in units:
            warnings.append(f"hendelse {e['id']}: ukjent sovjetisk enhet {u}")
            continue
        end = e.get("end") or e["start"]
        if not any(n["valid_from"] <= end and e["start"] < n["valid_to"] for n in units[u]["names"]):
            warnings.append(f"hendelse {e['id']}: {u} finnes ikke i perioden {e['start']}–{end}")
        out.append(dict(unit=u, side="soviet", role="deltaker"))
    return out


for e in EV.EVENTS:
    bad = [u for u in e["german"] if u not in units]
    if bad:
        warnings.append(f"hendelse {e['id']}: ukjente enheter {bad}")
    ev = {k: v for k, v in e.items() if k != "german"}
    ev["participants"] = [dict(unit=u, side="axis", role="deltaker") for u in e["german"] if u in units] + su_participants(e)
    ev.setdefault("losses", None)
    ev.setdefault("phases", [])
    for ph in ev["phases"]:
        ph.setdefault("arrows", [])
        ph.setdefault("areas", [])
    events.append(ev)

# ---------------------------------------------------------------- våpen og materiell
equipment_types = [dict(id=i, category=c, name=n, name_de=de, caliber_mm=cal, description=desc, sort=so, side="de",
                        service_from=AS.EXISTING[i][0], url=AS.EXISTING[i][1])
                   for i, c, n, de, cal, desc, so in EQ.TYPES]
for k, (i, side, c, yr, n, de, cal, url, desc, n_en, desc_en) in enumerate(AS.CATALOG):
    equipment_types.append(dict(id=i, category=c, name=n, name_de=de, caliber_mm=cal, description=desc, sort=200 + k, side=side,
                                service_from=yr, url=url, _en=(n_en, desc_en)))
for t in equipment_types:
    assert t["side"] in ("de", "su") and (t["url"] is None or t["url"].startswith("https://")), t["id"]
    assert t["service_from"] is None or 1890 <= t["service_from"] <= 1945, t["id"]
eq_ids = {e["id"] for e in equipment_types}
est_by = {}
establishments = []
for e in EQ.ESTABLISHMENTS:
    items = ([dict(equipment=i, quantity=q, note=n) for i, q, n in e["items"]] if e["items"] is not None
             else [dict(x) for x in est_by["kstn-id-1w-1941"]["items"]])
    est = dict(id=e["id"], name=e["name"], unit_kind=e["unit_kind"], valid_from=e["valid_from"], valid_to=e["valid_to"],
               basis=e["basis"], source=e["source"], note=e["note"], items=items)
    for it in est["items"]:
        assert it["equipment"] in eq_ids, it
    est_by[e["id"]] = est
    establishments.append(est)

unit_establishments = []
for u in units.values():
    if u["echelon"] != "division" or u["nation"] != "DE":
        continue
    f = u["names"][0]["valid_from"]
    t = u["names"][-1]["valid_to"]
    if u["type"] == "infantry" and u["id"].startswith("id-"):
        n = int(u["id"].split("-")[1])
        first = n in EQ.FIRST_WAVE
        unit_establishments.append(dict(unit=u["id"], establishment="kstn-id-1w-1941" if first else "typ-id-other-1941",
                                        valid_from=f, valid_to=t, confidence="medium" if first else "low",
                                        overrides=EQ.ID_OVERRIDES.get(u["id"], {}), note=EQ.ID_OVERRIDE_NOTES.get(u["id"])))
    elif u["type"] == "armour":
        unit_establishments.append(dict(unit=u["id"], establishment="kstn-pd-1941", valid_from=f, valid_to=t,
                                        confidence="medium", overrides={}, note=None))
for ue in unit_establishments:
    for k in ue["overrides"]:
        assert k in eq_ids, ue

strength_reports = []
for uid, row in EQ.TANKS_1941.items():
    assert uid in units, uid
    items = []
    notes = EQ.TANK_NOTES.get(uid, {})
    for col, q in zip(EQ.TANK_COLS, row[:8]):
        if q:
            items.append(dict(equipment=col, quantity=q, note=notes.get(col)))
    if row[8]:
        items.append(dict(equipment="panzerspaeh", quantity=row[8], note="Kilde: ww2weapons"))
    if row[9]:
        items.append(dict(equipment="sig33sf", quantity=row[9], note="Kilde: ww2weapons"))
    strength_reports.append(dict(unit=uid, date="1941-06-22", basis="actual", source="panzerworld-1941", confidence="medium",
                                 note=EQ.TANK_GENERAL_NOTE, items=items))
strength_reports += AS.strength_reports()  # flybeholdning per luftflåte 21.06.1941

# ---------------------------------------------------------------- validering
src_ids = {s["id"] for s in SOURCES}
for u in units.values():
    for s in u["sources"]:
        if s not in src_ids:
            warnings.append(f"enhet {u['id']}: ukjent kilde {s}")
    u["sources"] = [s for s in u["sources"] if s in src_ids]
    for n in u["names"]:
        assert d(n["valid_from"]) <= d(n["valid_to"]), (u["id"], n)
for s in subs:
    assert s["parent"] in units, s
    assert d(s["valid_from"]) <= d(s["valid_to"]), s
    if s["source"] not in src_ids:
        s["source"] = None
def _named(uid, day):
    return any(n["valid_from"] <= day < n["valid_to"] for n in units[uid]["names"])


for s_ in subs:
    if s_["unit"].startswith("su-") and not _named(s_["parent"], s_["valid_from"]):
        warnings.append(f"sovjetisk tilknytning: {s_['parent']} finnes ikke {s_['valid_from']} ({s_['unit']})")
for p in positions:
    assert 10 <= p["lon"] <= 50 and 41 <= p["lat"] <= 71, p
    assert p["unit"] in units, p
for e in events:
    for s in e["sources"]:
        assert s in src_ids, (e["id"], s)
    assert d(e["start"]) <= d(e["end"]), e["id"]

# syklussjekk på utvalgte datoer
def parent_at(uid, day):
    for s in subs:
        if s["unit"] == uid and s["valid_from"] <= day < s["valid_to"]:
            return s["parent"]
    return None


day = date(1941, 6, 22)
while day <= date(1945, 5, 8):
    ds = day.isoformat()
    for uid in units:
        seen, cur = set(), uid
        while cur:
            assert cur not in seen, f"syklus ved {ds}: {uid}"
            seen.add(cur)
            cur = parent_at(cur, ds)
    day += timedelta(days=97)

frontlines = [dict(date=dt, segments=[[list(p) for p in seg] for seg in segs], precision="schematic",
                   note="Skjematisk – må verifiseres mot OKH Lagekarten", note_en=EN.FRONTLINE_NOTE, source="barch-rh2-lagekarten")
              for dt, segs in geo.FRONTLINES]
# kontrollerte områder (lommer, brohoder, halvøyer) per nøkkeldato
_fdates = [f["date"] for f in frontlines]
assert set(geo.FRONT_AREAS) <= set(_fdates), f"områder for ukjent nøkkeldato: {set(geo.FRONT_AREAS) - set(_fdates)}"
for i, f in enumerate(frontlines):
    nxt = _fdates[i + 1] if i + 1 < len(_fdates) else "1945-05-09"
    areas = []
    for a in geo.FRONT_AREAS.get(f["date"], []):
        assert a["side"] in ("axis", "su"), a
        ring = [list(p) for p in a["coords"]]
        if ring[0] != ring[-1]:
            ring.append(list(ring[0]))
        assert len(ring) >= 4, a["name"]
        for lon, lat in ring:
            assert 10 <= lon <= 50 and 40 <= lat <= 71, (a["name"], lon, lat)
        for k in ("from", "until"):
            if k in a:
                assert f["date"] <= a[k] < nxt, f"{a['name']}: {k}={a[k]} utenfor {f['date']}–{nxt}"
        areas.append({k: v for k, v in dict(a, coords=ring).items()})
    f["areas"] = areas
cities = [dict(name=n, name_en=EN.CITIES.get(n, n), alt=a, lon=lo, lat=la, rank=r) for n, a, lo, la, r in geo.CITIES]

# ---------------------------------------------------------------- engelsk (standardspråk i appen)
import re as _re  # noqa: E402
for e in events:
    t = EN.EVENTS[e["id"]]
    e.update(name_en=t["name"], summary_en=t["summary"], description_en=t["description"], outcome_en=t["outcome"],
             losses_en=t.get("losses"), opponent_en=t["opponent"], theatre_en=EN.THEATRE.get(e.get("theatre"), e.get("theatre")))
    assert bool(e["losses"]) == bool(t.get("losses")), e["id"]
    assert len(t["phases"]) == len(e["phases"]), (e["id"], len(t["phases"]), len(e["phases"]))
    for ph, (ti, tx) in zip(e["phases"], t["phases"]):
        ph.update(title_en=ti, text_en=tx)
assert set(EN.EVENTS) == {e["id"] for e in events}

# ---------------------------------------------------------------- slaghierarki, trefninger og detaljer (drill-down)
ev_by = {e["id"]: e for e in events}
for e in events:
    e["parent"] = EG.PARENTS.get(e["id"])
for g in EG.ENGAGEMENTS:
    assert g["id"] not in ev_by, g["id"]
    bad = [u for u in g["german"] if u not in units]
    if bad:
        warnings.append(f"trefning {g['id']}: ukjente enheter {bad}")
    two = lambda k: (g[k][0], g[k][1]) if g[k] else (None, None)  # noqa: E731
    ev = dict(id=g["id"], parent=g["parent"], kind=g["kind"], importance=g["importance"], theatre=g["theatre"],
              theatre_en=EN.THEATRE.get(g["theatre"], g["theatre"]), name_no=g["name"][0], name_en=g["name"][1],
              name_de=g["name_de"], name_ru=g["name_ru"], start=g["start"], end=g["end"], lon=g["lon"], lat=g["lat"],
              opponent=two("opponent")[0], opponent_en=two("opponent")[1], summary=two("summary")[0], summary_en=two("summary")[1],
              description=two("description")[0], description_en=two("description")[1], outcome=two("outcome")[0], outcome_en=two("outcome")[1],
              losses=two("losses")[0], losses_en=two("losses")[1], sources=list(g["sources"]), phases=[],
              participants=[dict(unit=u, side="axis", role="deltaker") for u in g["german"] if u in units] + su_participants(g))
    events.append(ev)
    ev_by[ev["id"]] = ev
for eid, det in BD.DETAILS.items():
    e = ev_by[eid]
    e["commanders"], e["figures"], e["chronology"] = det.get("commanders", []), det.get("figures", []), det.get("chronology", [])
    for f in e["figures"]:
        if f["source"] not in e["sources"]:
            e["sources"].append(f["source"])
for e in events:
    for k in ("commanders", "figures", "chronology"):
        e.setdefault(k, [])
    e["chronology"].sort(key=lambda k: k["date"])

_src = {s["id"] for s in SOURCES}

# ---------------------------------------------------------------- samlet styrke og tap (statistikk)
front_strength, front_losses = FS.build()
front_strength += AS.build()
_seen = set()
for r in front_strength:
    assert r["source"] in _src and r["side"] in ("de", "axis_allies", "axis", "su", "lw"), r
    assert (r["category"] in ("personnel", "tanks", "guns", "aircraft") and r["value"] > 0) or (r["category"] in AS.STAT_CATEGORIES and r["value"] >= 0), r
    assert d("1941-06-22") <= d(r["date"]) <= d("1945-05-09"), r
    assert bool(r["note"]) == bool(r["note_en"]), r
    k = (r["date"], r["side"], r["category"], r["source"])
    assert k not in _seen, k
    _seen.add(k)
for r in front_losses:
    assert r["source"] in _src and r["side"] in ("de", "su") and r["kind"] in ("irrecoverable", "wounded_sick", "dead"), r
    assert d(r["from"]) <= d(r["to"]) and r["value"] > 0 and bool(r["note"]) == bool(r["note_en"]), r
for side, kind in {(r["side"], r["kind"]) for r in front_losses}:  # periodene i hver serie skal ikke overlappe
    ps = sorted((r["from"], r["to"]) for r in front_losses if (r["side"], r["kind"]) == (side, kind))
    assert all(d(a[1]) < d(b[0]) for a, b in zip(ps, ps[1:])), (side, kind)
for e in events:
    for s in e["sources"]:
        assert s in _src, (e["id"], s)
    assert d(e["start"]) <= d(e["end"]), e["id"]
    assert 10 <= e["lon"] <= 46 and 43 <= e["lat"] <= 71, e["id"]
    for k in ("name_no", "name_en", "summary", "summary_en", "description", "description_en", "outcome", "outcome_en"):
        assert e.get(k), (e["id"], k)
    seen, cur = set(), e
    while cur.get("parent"):
        assert cur["id"] not in seen, f"syklus i slaghierarkiet: {e['id']}"
        seen.add(cur["id"])
        assert cur["parent"] in ev_by, (cur["id"], cur["parent"])
        cur = ev_by[cur["parent"]]
    if e["parent"]:
        p = ev_by[e["parent"]]
        if (d(p["start"]) - d(e["start"])).days > 60 or (d(e["end"]) - d(p["end"])).days > 60:
            warnings.append(f"trefning {e['id']} ligger utenfor perioden til {p['id']}")
    for c in e["commanders"]:
        assert c["side"] in ("axis", "soviet") and c["name"] and c["role"] and c["role_en"], (e["id"], c)
    for f in e["figures"]:
        assert f["side"] in ("axis", "soviet") and f["kind"] in ("strength", "losses") and f["text"] and f["text_en"], (e["id"], f)
        assert f["source"] in _src, (e["id"], f["source"])
    for k in e["chronology"]:
        d(k["date"])
        assert k["text"] and k["text_en"], (e["id"], k)
        if k["lon"] is not None:
            assert 10 <= k["lon"] <= 46 and 43 <= k["lat"] <= 71, (e["id"], k)
        if (d(e["start"]) - d(k["date"])).days > 75 or (d(k["date"]) - d(e["end"])).days > 30:
            warnings.append(f"forløp {e['id']} {k['date']} ligger langt utenfor slagets periode")
for uid, (nm, sh) in EN.UNIT_NAMES.items():
    for n in units[uid]["names"]:
        if n["name"] != "Armee-Abteilung Hollidt":
            n.update(name_en=nm, short_en=sh)
for u in units.values():
    u["fate_en"] = (u.pop("_fate_en", None) or EN.FATES.get(u["id"])) if u.get("fate") else None
    u["description_en"] = (u.pop("_desc_en", None) or EN.DESCRIPTIONS.get(u["id"])) if u.get("description") else None
    assert bool(u.get("fate")) == bool(u["fate_en"]), ("fate", u["id"])
    assert bool(u.get("description")) == bool(u["description_en"]), ("desc", u["id"])
for t in equipment_types:
    t["name_en"], t["description_en"] = t.pop("_en", None) or EN.EQUIPMENT[t["id"]]
def _en_note(n):
    if not n:
        return None
    m = _re.match(r"Brukt (\S+) \((\d+)\); (\S+) oppgir (\d+)", n)
    if m:
        return f"Used {m.group(1)} ({m.group(2)}); {m.group(3)} gives {m.group(4)}"
    return EN.ITEM_NOTES.get(n, n)
for est in establishments:
    est["name_en"], est["note_en"] = EN.ESTABLISHMENTS[est["id"]]
    for it in est["items"]:
        it["note_en"] = _en_note(it["note"])
for ue in unit_establishments:
    ue["note_en"] = EN.UNIT_EST_NOTES[ue["note"]] if ue["note"] else None
for r in strength_reports:
    r.setdefault("note_en", EN.TANK_GENERAL_NOTE)
    for it in r["items"]:
        if "note_en" not in it:
            it["note_en"] = _en_note(it["note"])
for s_ in SOURCES:
    ti, no = EN.SOURCES.get(s_["id"], (s_.get("title_en"), s_.get("note_en")))
    s_["title_en"] = ti
    s_["note_en"] = no if s_.get("note") else None
    assert not s_.get("note") or s_["note_en"], ("source note", s_["id"])

seed = dict(
    meta=dict(name="Barbarossa – østfronten dag for dag", name_en="Barbarossa – the Eastern Front day by day", version="0.8.0", period=dict(start=D0, end="1945-05-08"),
              perspective="Begge sider: tysk side (inkl. aksemaktenes armeer) og sovjetisk side (fronter og armeer med daterte tilknytninger 1941–45, stridsvogn- og mekaniserte korps 1942–45, slagorden 22.06.1941)",
              coverage=[
                  dict(level="army_group", from_="1941-06-22", to="1945-05-08", note="Navnehistorikk og sjefer"),
                  dict(level="army", from_="1941-06-22", to="1945-05-08", note="Tilknytning, sjefer og skjematiske spor"),
                  dict(level="corps", from_="1941-06-22", to="1941-12-31", note="Slagorden 22.06.1941; panserkorps sporet ut 1941"),
                  dict(level="division", from_="1941-06-22", to="1941-07-31", note="Full slagorden 22.06.1941; utvalgte panserdivisjoner til høsten 1941"),
                  dict(level="regiment", from_="1941-06-22", to="1941-07-31", note="Regimentsnumre for 36 divisjoner + 7. PD"),
                  dict(level="company", from_="1941-06-22", to="1941-07-31", note="Demonstrasjon: IR 135 ned til lag (KStN-mal)"),
                  dict(level="equipment", from_="1941-06-22", to="1941-12-31", note="Faktiske stridsvogntall for 17 panserdivisjoner (22.06.1941); autorisert KStN-oppsett for infanteri- og panserdivisjoner"),
                  dict(level="battle", from_="1941-06-22", to="1945-05-08", note="Slag med trefninger under; sjefer, styrker, tap og forløp dag for dag for de store slagene; deltakende avdelinger på begge sider"),
                  dict(level="stats", from_="1941-06-22", to="1945-05-08", note="Samlet personell på 26 datoer, materiell på 7 datoer og tap per kvartal/år for hele østfronten"),
                  dict(level="air", from_="1941-06-22", to="1945-05-08", note="Luftflåtene i øst med sjefer (skjematisk plassert ved armégruppen de støttet) og flybeholdning 21.06.1941; Luftwaffe i øst per type på 5 datoer og sovjetisk flyvåpen per type på 7 datoer"),
                  dict(level="su_front", from_="1941-06-22", to="1945-05-08", note="Sovjetiske fronter: navnehistorikk og sjefer for 25 frontstaber"),
                  dict(level="su_army", from_="1941-06-22", to="1945-05-08", note="Sovjetiske armeer, sjokk-, garde-, stridsvogn- og luftarmeer: daterte fronttilknytninger (valka.cz/Feskov) og skjematiske spor"),
                  dict(level="su_corps", from_="1942-04-01", to="1945-05-08", note="38 sovjetiske stridsvogn- og mekaniserte korpslinjer 1942–45 med gardeomdøping, sjefer og overordnet armé/front (plassering avledet)"),
                  dict(level="su_oob", from_="1941-06-22", to="1941-07-15", note="Sovjetisk slagorden 22.06.1941 ned til divisjon i de vestlige militærdistriktene og Stavkas reservearmeer"),
                  dict(level="armour", from_="1941-06-22", to="1945-05-08", note="Tyske stridsvogner og stormkanoner per type på 6 datoer; sovjetiske per klasse på 7 datoer; våpenkatalog med 124 typer og lenker"),
              ]),
    sources=SOURCES,
    units=list(units.values()),
    subordinations=subs,
    positions=positions,
    events=events,
    frontlines=frontlines,
    cities=cities,
    equipment_types=equipment_types,
    air_support=air_support,
    establishments=establishments,
    unit_establishments=unit_establishments,
    strength_reports=strength_reports, front_strength=front_strength, front_losses=front_losses,
)
for c in seed["meta"]["coverage"]:
    c["note_en"] = EN.COVERAGE[c["note"]]
seed["meta"]["languages"] = ["en", "nb"]
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(seed, ensure_ascii=False, indent=1))
print(f"skrev {OUT} – enheter={len(units)} tilknytninger={len(subs)} posisjoner={len(positions)} "
      f"hendelser={len(events)} frontlinjer={len(frontlines)} byer={len(cities)} materielltyper={len(equipment_types)} "
      f"oppsett={len(establishments)} oppsett-koblinger={len(unit_establishments)} beholdningsrapporter={len(strength_reports)}")
for w in warnings:
    print("ADVARSEL:", w)
