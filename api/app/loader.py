"""Import/eksport mellom kanonisk JSON-format (data/seed/*.json) og databasen.

Formatet er dokumentert i docs/DATAMODELL.md. Import er idempotent:
  * mode="replace": tømmer alle tabeller og laster alt på nytt (brukes ved første oppstart)
  * mode="merge":   upsert per enhet/hendelse; underliggende rader for berørte objekter erstattes
"""
from __future__ import annotations

import csv
import json
from datetime import date, timedelta
from pathlib import Path

import psycopg
from psycopg.types.json import Jsonb
from psycopg.types.range import Range

TABLES = ["air_support", "front_losses", "front_strength", "strength_item", "strength_report", "unit_establishment", "establishment_item", "establishment", "equipment_type",
          "event_chronology", "event_figure", "event_commander", "event_source", "event_phase", "event_participant", "event", "position", "unit_source", "subordination",
          "unit_commander", "unit_name", "unit", "frontline", "city", "source", "dataset_meta"]


def _rng(a: str, b: str | None) -> Range:
    return Range(date.fromisoformat(a), date.fromisoformat(b) if b else None, "[)")


def load(cur: psycopg.Cursor, data: dict, mode: str = "merge") -> dict:
    counts = {}
    if mode == "replace":
        cur.execute("TRUNCATE " + ", ".join(TABLES) + " RESTART IDENTITY CASCADE")

    for s in data.get("sources", []):
        if s.get("url") and not str(s["url"]).lower().startswith(("https://", "http://")):
            raise ValueError(f"Kilde {s.get('id')}: url må begynne med http:// eller https://")
        cur.execute("""INSERT INTO source (id, kind, role, title, archive, signature, url, note, title_en, note_en)
                       VALUES (%(id)s, %(kind)s, %(role)s, %(title)s, %(archive)s, %(signature)s, %(url)s, %(note)s, %(title_en)s, %(note_en)s)
                       ON CONFLICT (id) DO UPDATE SET kind=EXCLUDED.kind, role=EXCLUDED.role, title=EXCLUDED.title,
                       archive=EXCLUDED.archive, signature=EXCLUDED.signature, url=EXCLUDED.url, note=EXCLUDED.note,
                       title_en=EXCLUDED.title_en, note_en=EXCLUDED.note_en""",
                    {k: s.get(k) for k in ("id", "kind", "role", "title", "archive", "signature", "url", "note", "title_en", "note_en")})
    counts["sources"] = len(data.get("sources", []))

    units = data.get("units", [])
    for u in units:
        cur.execute("""INSERT INTO unit (id, nation, branch, echelon, unit_type, archive_ref, description, fate, confidence, is_template, sidc,
                       fate_en, description_en)
                       VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                       ON CONFLICT (id) DO UPDATE SET nation=EXCLUDED.nation, branch=EXCLUDED.branch, echelon=EXCLUDED.echelon,
                       unit_type=EXCLUDED.unit_type, archive_ref=EXCLUDED.archive_ref, description=EXCLUDED.description,
                       fate=EXCLUDED.fate, confidence=EXCLUDED.confidence, is_template=EXCLUDED.is_template, sidc=EXCLUDED.sidc,
                       fate_en=EXCLUDED.fate_en, description_en=EXCLUDED.description_en, updated_at=now()""",
                    (u["id"], u.get("nation", "DE"), u.get("branch"), u["echelon"], u.get("type", "infantry"),
                     u.get("archive_ref"), u.get("description"), u.get("fate"), u.get("confidence", "high"),
                     bool(u.get("template")), u.get("sidc"), u.get("fate_en"), u.get("description_en")))
    ids = [u["id"] for u in units]
    if ids and mode == "merge":
        for t in ("unit_name", "unit_commander", "unit_source"):
            cur.execute(f"DELETE FROM {t} WHERE unit_id = ANY(%s)", (ids,))
    for u in units:
        for n in u.get("names", []):
            cur.execute("INSERT INTO unit_name (unit_id, valid, name, short_name, name_en, short_en) VALUES (%s,%s,%s,%s,%s,%s)",
                        (u["id"], _rng(n["valid_from"], n.get("valid_to")), n["name"], n.get("short"), n.get("name_en"), n.get("short_en")))
        for c in u.get("commanders", []):
            cur.execute("INSERT INTO unit_commander (unit_id, valid, name) VALUES (%s,%s,%s)",
                        (u["id"], _rng(c["valid_from"], c.get("valid_to")), c["name"]))
        for s in u.get("sources", []):
            cur.execute("INSERT INTO unit_source (unit_id, source_id) VALUES (%s,%s) ON CONFLICT DO NOTHING", (u["id"], s))
    counts["units"] = len(units)

    subs = data.get("subordinations", [])
    if subs and mode == "merge":
        cur.execute("DELETE FROM subordination WHERE unit_id = ANY(%s)", (list({s["unit"] for s in subs}),))
    for s in subs:
        cur.execute("""INSERT INTO subordination (unit_id, parent_id, valid, kind, confidence, source_id, note)
                       VALUES (%s,%s,%s,%s,%s,%s,%s)""",
                    (s["unit"], s["parent"], _rng(s["valid_from"], s.get("valid_to")), s.get("kind", "organic"),
                     s.get("confidence", "high"), s.get("source"), s.get("note")))
    counts["subordinations"] = len(subs)

    for p in data.get("positions", []):
        upsert_position(cur, p)
    counts["positions"] = len(data.get("positions", []))

    for e in data.get("events", []):
        cur.execute("""INSERT INTO event (id, kind, importance, theatre, name_no, name_de, name_ru, start_day, end_day, lon, lat,
                       summary, description, outcome, losses, opponent, name_en, summary_en, description_en, outcome_en, losses_en, opponent_en, theatre_en)
                       VALUES (%(id)s,%(kind)s,%(importance)s,%(theatre)s,%(name_no)s,%(name_de)s,%(name_ru)s,%(start)s,%(end)s,
                       %(lon)s,%(lat)s,%(summary)s,%(description)s,%(outcome)s,%(losses)s,%(opponent)s,
                       %(name_en)s,%(summary_en)s,%(description_en)s,%(outcome_en)s,%(losses_en)s,%(opponent_en)s,%(theatre_en)s)
                       ON CONFLICT (id) DO UPDATE SET kind=EXCLUDED.kind, importance=EXCLUDED.importance, theatre=EXCLUDED.theatre,
                       name_no=EXCLUDED.name_no, name_de=EXCLUDED.name_de, name_ru=EXCLUDED.name_ru, start_day=EXCLUDED.start_day,
                       end_day=EXCLUDED.end_day, lon=EXCLUDED.lon, lat=EXCLUDED.lat, summary=EXCLUDED.summary,
                       description=EXCLUDED.description, outcome=EXCLUDED.outcome, losses=EXCLUDED.losses, opponent=EXCLUDED.opponent,
                       name_en=EXCLUDED.name_en, summary_en=EXCLUDED.summary_en, description_en=EXCLUDED.description_en,
                       outcome_en=EXCLUDED.outcome_en, losses_en=EXCLUDED.losses_en, opponent_en=EXCLUDED.opponent_en, theatre_en=EXCLUDED.theatre_en""",
                    {**{k: e.get(k) for k in ("id", "kind", "theatre", "name_no", "name_de", "name_ru", "start", "end", "lon", "lat",
                                              "summary", "description", "outcome", "losses", "opponent", "name_en", "summary_en",
                                              "description_en", "outcome_en", "losses_en", "opponent_en", "theatre_en")},
                     "importance": e.get("importance", 2)})
        for t in ("event_phase", "event_participant", "event_source", "event_commander", "event_figure", "event_chronology"):
            cur.execute(f"DELETE FROM {t} WHERE event_id=%s", (e["id"],))
        for i, ph in enumerate(e.get("phases", [])):
            cur.execute("""INSERT INTO event_phase (event_id, seq, day, title, body, arrows, areas, title_en, body_en)
                           VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                        (e["id"], i, ph["date"], ph["title"], ph.get("text"), Jsonb(ph.get("arrows", [])), Jsonb(ph.get("areas", [])),
                         ph.get("title_en"), ph.get("text_en")))
        for p in e.get("participants", []):
            cur.execute("INSERT INTO event_participant (event_id, unit_id, side, role) VALUES (%s,%s,%s,%s) ON CONFLICT DO NOTHING",
                        (e["id"], p["unit"], p.get("side", "axis"), p.get("role")))
        for s in e.get("sources", []):
            cur.execute("INSERT INTO event_source (event_id, source_id) VALUES (%s,%s) ON CONFLICT DO NOTHING", (e["id"], s))
        for i, c in enumerate(e.get("commanders", [])):
            cur.execute("INSERT INTO event_commander (event_id, side, seq, name, role, role_en) VALUES (%s,%s,%s,%s,%s,%s)",
                        (e["id"], c["side"], i, c["name"], c.get("role"), c.get("role_en")))
        for i, f in enumerate(e.get("figures", [])):
            cur.execute("""INSERT INTO event_figure (event_id, side, kind, seq, body, body_en, source_id)
                           VALUES (%s,%s,%s,%s,%s,%s,%s)""",
                        (e["id"], f["side"], f["kind"], i, f["text"], f.get("text_en"), f.get("source")))
        for i, k in enumerate(e.get("chronology", [])):
            cur.execute("INSERT INTO event_chronology (event_id, seq, day, body, body_en, lon, lat) VALUES (%s,%s,%s,%s,%s,%s,%s)",
                        (e["id"], i, k["date"], k["text"], k.get("text_en"), k.get("lon"), k.get("lat")))
    # overordnet hendelse settes etter at alle hendelser finnes (fremmednøkkel)
    for e in data.get("events", []):
        cur.execute("UPDATE event SET parent_id=%s WHERE id=%s", (e.get("parent"), e["id"]))
    counts["events"] = len(data.get("events", []))

    for f in data.get("frontlines", []):
        cur.execute("""INSERT INTO frontline (day, segments, precision, note, source_id, note_en, areas) VALUES (%s,%s,%s,%s,%s,%s,%s)
                       ON CONFLICT (day) DO UPDATE SET segments=EXCLUDED.segments, precision=EXCLUDED.precision,
                       note=EXCLUDED.note, source_id=EXCLUDED.source_id, note_en=EXCLUDED.note_en, areas=EXCLUDED.areas""",
                    (f["date"], Jsonb(f["segments"]), f.get("precision", "schematic"), f.get("note"), f.get("source"), f.get("note_en"),
                     Jsonb(f.get("areas", []))))
    counts["frontlines"] = len(data.get("frontlines", []))

    if "air_support" in data:  # luftflåte → armégruppen den støttet
        if mode == "merge":
            cur.execute("DELETE FROM air_support WHERE unit_id = ANY(%s)", (list({a["unit"] for a in data["air_support"]}),))
        for a in data["air_support"]:
            cur.execute("INSERT INTO air_support (unit_id, supported_id, valid, source_id) VALUES (%s,%s,%s,%s)",
                        (a["unit"], a["supported"], _rng(a["valid_from"], a.get("valid_to")), a.get("source")))
        counts["air_support"] = len(data["air_support"])

    if data.get("cities"):
        cur.execute("DELETE FROM city")
        for c in data["cities"]:
            cur.execute("INSERT INTO city (name, alt, lon, lat, rank, name_en) VALUES (%s,%s,%s,%s,%s,%s)",
                        (c["name"], c.get("alt"), c["lon"], c["lat"], c.get("rank", 3), c.get("name_en")))
    counts["cities"] = len(data.get("cities", []))

    counts.update(load_equipment(cur, data, mode))
    counts.update(load_stats(cur, data, mode))

    if data.get("meta"):
        cur.execute("INSERT INTO dataset_meta (key, value) VALUES ('meta', %s) ON CONFLICT (key) DO UPDATE SET value=EXCLUDED.value",
                    (Jsonb(data["meta"]),))
    return counts


def load_equipment(cur, data: dict, mode: str) -> dict:
    for t in data.get("equipment_types", []):
        cur.execute("""INSERT INTO equipment_type (id, category, name, name_de, caliber_mm, description, sort, name_en, description_en,
                                                   side, service_from, url)
                       VALUES (%(id)s,%(category)s,%(name)s,%(name_de)s,%(caliber_mm)s,%(description)s,%(sort)s,%(name_en)s,%(description_en)s,
                               %(side)s,%(service_from)s,%(url)s)
                       ON CONFLICT (id) DO UPDATE SET category=EXCLUDED.category, name=EXCLUDED.name, name_de=EXCLUDED.name_de,
                       caliber_mm=EXCLUDED.caliber_mm, description=EXCLUDED.description, sort=EXCLUDED.sort,
                       name_en=EXCLUDED.name_en, description_en=EXCLUDED.description_en, side=EXCLUDED.side,
                       service_from=EXCLUDED.service_from, url=EXCLUDED.url""",
                    {k: t.get(k) for k in ("id", "category", "name", "name_de", "caliber_mm", "description", "sort", "name_en", "description_en",
                                           "service_from", "url")}
                    | {"sort": t.get("sort", 100), "side": t.get("side") or "de"})
        if t.get("url") and not str(t["url"]).lower().startswith(("https://", "http://")):
            raise ValueError(f"Materielltype {t['id']}: url må begynne med http:// eller https://")
    for e in data.get("establishments", []):
        cur.execute("""INSERT INTO establishment (id, name, unit_kind, valid, basis, source_id, note, name_en, note_en)
                       VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
                       ON CONFLICT (id) DO UPDATE SET name=EXCLUDED.name, unit_kind=EXCLUDED.unit_kind, valid=EXCLUDED.valid,
                       basis=EXCLUDED.basis, source_id=EXCLUDED.source_id, note=EXCLUDED.note, name_en=EXCLUDED.name_en, note_en=EXCLUDED.note_en""",
                    (e["id"], e["name"], e.get("unit_kind"), _rng(e["valid_from"], e.get("valid_to")), e["basis"], e.get("source"), e.get("note"),
                     e.get("name_en"), e.get("note_en")))
        cur.execute("DELETE FROM establishment_item WHERE establishment_id=%s", (e["id"],))
        for it in e.get("items", []):
            cur.execute("INSERT INTO establishment_item (establishment_id, equipment_id, quantity, note, note_en) VALUES (%s,%s,%s,%s,%s)",
                        (e["id"], it["equipment"], it["quantity"], it.get("note"), it.get("note_en")))
    ues = data.get("unit_establishments", [])
    if ues and mode == "merge":
        cur.execute("DELETE FROM unit_establishment WHERE unit_id = ANY(%s)", (list({u["unit"] for u in ues}),))
    for ue in ues:
        cur.execute("""INSERT INTO unit_establishment (unit_id, establishment_id, valid, confidence, overrides, note, note_en)
                       VALUES (%s,%s,%s,%s,%s,%s,%s)""",
                    (ue["unit"], ue["establishment"], _rng(ue["valid_from"], ue.get("valid_to")), ue.get("confidence", "medium"),
                     Jsonb(ue.get("overrides") or {}), ue.get("note"), ue.get("note_en")))
    for r in data.get("strength_reports", []):
        rid = cur.execute("""INSERT INTO strength_report (unit_id, day, basis, source_id, confidence, note, note_en) VALUES (%s,%s,%s,%s,%s,%s,%s)
                             ON CONFLICT (unit_id, day, source_id) DO UPDATE SET confidence=EXCLUDED.confidence, note=EXCLUDED.note,
                             note_en=EXCLUDED.note_en RETURNING id""",
                          (r["unit"], r["date"], r.get("basis", "actual"), r.get("source"), r.get("confidence", "medium"), r.get("note"),
                           r.get("note_en"))).fetchone()
        rid = rid["id"] if isinstance(rid, dict) else rid[0]
        cur.execute("DELETE FROM strength_item WHERE report_id=%s", (rid,))
        for it in r.get("items", []):
            cur.execute("INSERT INTO strength_item (report_id, equipment_id, quantity, operational, note, note_en) VALUES (%s,%s,%s,%s,%s,%s)",
                        (rid, it["equipment"], it["quantity"], it.get("operational"), it.get("note"), it.get("note_en")))
    return {"equipment_types": len(data.get("equipment_types", [])), "establishments": len(data.get("establishments", [])),
            "unit_establishments": len(ues), "strength_reports": len(data.get("strength_reports", []))}


def load_stats(cur, data: dict, mode: str) -> dict:
    """Samlet styrke og tap. Ved merge erstattes radene for kildene som finnes i filen."""
    fs, fl = data.get("front_strength", []), data.get("front_losses", [])
    if mode == "merge":
        srcs = list({r["source"] for r in fs})
        if srcs:
            cur.execute("DELETE FROM front_strength WHERE source_id = ANY(%s)", (srcs,))
        srcs = list({r["source"] for r in fl})
        if srcs:
            cur.execute("DELETE FROM front_losses WHERE source_id = ANY(%s)", (srcs,))
    for r in fs:
        cur.execute("""INSERT INTO front_strength (day, side, category, value, approx, source_id, note, note_en)
                       VALUES (%s,%s,%s,%s,%s,%s,%s,%s)""",
                    (r["date"], r["side"], r["category"], r["value"], bool(r.get("approx")), r["source"], r.get("note"), r.get("note_en")))
    for r in fl:
        cur.execute("""INSERT INTO front_losses (period, side, kind, value, approx, source_id, note, note_en)
                       VALUES (daterange(%s::date, %s::date + 1),%s,%s,%s,%s,%s,%s,%s)""",
                    (r["from"], r["to"], r["side"], r["kind"], r["value"], bool(r.get("approx")), r["source"], r.get("note"), r.get("note_en")))
    return {"front_strength": len(fs), "front_losses": len(fl)}


def export_stats(cur) -> dict:
    fs = [dict(date=r["day"].isoformat(), side=r["side"], category=r["category"], value=r["value"], approx=r["approx"],
               source=r["source_id"], note=r["note"], note_en=r["note_en"])
          for r in cur.execute("SELECT * FROM front_strength ORDER BY category, side, day").fetchall()]
    fl = [{"from": r["period"].lower.isoformat(), "to": (r["period"].upper - timedelta(days=1)).isoformat(), "side": r["side"], "kind": r["kind"],
           "value": r["value"], "approx": r["approx"], "source": r["source_id"], "note": r["note"], "note_en": r["note_en"]}
          for r in cur.execute("SELECT * FROM front_losses ORDER BY side, kind, lower(period)").fetchall()]
    return dict(front_strength=fs, front_losses=fl)


def export_equipment(cur) -> dict:
    def iso(d):
        return d.isoformat() if d else None
    types = [dict(id=r["id"], category=r["category"], name=r["name"], name_de=r["name_de"], name_en=r["name_en"], description_en=r["description_en"],
                  caliber_mm=float(r["caliber_mm"]) if r["caliber_mm"] is not None else None, description=r["description"], sort=r["sort"],
                  side=r["side"], service_from=r["service_from"], url=r["url"])
             for r in cur.execute("SELECT * FROM equipment_type ORDER BY sort, id")]
    ests = []
    for e in cur.execute("SELECT * FROM establishment ORDER BY id").fetchall():
        items = cur.execute("SELECT equipment_id, quantity, note, note_en FROM establishment_item WHERE establishment_id=%s ORDER BY equipment_id",
                            (e["id"],)).fetchall()
        ests.append(dict(id=e["id"], name=e["name"], unit_kind=e["unit_kind"], valid_from=iso(e["valid"].lower), valid_to=iso(e["valid"].upper),
                         basis=e["basis"], source=e["source_id"], note=e["note"], name_en=e["name_en"], note_en=e["note_en"],
                         items=[dict(equipment=i["equipment_id"], quantity=i["quantity"], note=i["note"], note_en=i["note_en"]) for i in items]))
    ues = [dict(unit=r["unit_id"], establishment=r["establishment_id"], valid_from=iso(r["valid"].lower), valid_to=iso(r["valid"].upper),
                confidence=r["confidence"], overrides=r["overrides"], note=r["note"], note_en=r["note_en"])
           for r in cur.execute("SELECT * FROM unit_establishment ORDER BY unit_id, lower(valid)")]
    reps = []
    for r in cur.execute("SELECT * FROM strength_report ORDER BY unit_id, day").fetchall():
        items = cur.execute("SELECT equipment_id, quantity, operational, note, note_en FROM strength_item WHERE report_id=%s ORDER BY equipment_id",
                            (r["id"],)).fetchall()
        reps.append(dict(unit=r["unit_id"], date=iso(r["day"]), basis=r["basis"], source=r["source_id"], confidence=r["confidence"],
                         note=r["note"], note_en=r["note_en"], items=[dict(equipment=i["equipment_id"], quantity=i["quantity"],
                                                     operational=i["operational"], note=i["note"], note_en=i["note_en"]) for i in items]))
    return dict(equipment_types=types, establishments=ests, unit_establishments=ues, strength_reports=reps)


def upsert_position(cur, p: dict) -> None:
    cur.execute("""INSERT INTO position (unit_id, day, lon, lat, status, precision, hold_days, source_id, note)
                   VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
                   ON CONFLICT (unit_id, day) DO UPDATE SET lon=EXCLUDED.lon, lat=EXCLUDED.lat, status=EXCLUDED.status,
                   precision=EXCLUDED.precision, hold_days=EXCLUDED.hold_days, source_id=EXCLUDED.source_id, note=EXCLUDED.note""",
                (p["unit"], p["date"], float(p["lon"]), float(p["lat"]), p.get("status") or "defend",
                 p.get("precision") or "schematic", p.get("hold_days"), p.get("source") or None, p.get("note")))


def import_positions_csv(cur, path: Path) -> int:
    """CSV med kolonnene: unit,date,lon,lat[,status,precision,hold_days,source,note]"""
    n = 0
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            row["hold_days"] = int(row["hold_days"]) if row.get("hold_days") else None
            upsert_position(cur, row)
            n += 1
    return n


def export(cur) -> dict:
    def iso(d):
        return d.isoformat() if d else None

    def rng(r):
        return iso(r.lower), iso(r.upper)

    meta = cur.execute("SELECT value FROM dataset_meta WHERE key='meta'").fetchone()
    sources = cur.execute("SELECT id, kind, role, title, archive, signature, url, note, title_en, note_en FROM source ORDER BY id").fetchall()
    units = {}
    for r in cur.execute("SELECT * FROM unit ORDER BY id").fetchall():
        units[r["id"]] = dict(id=r["id"], nation=r["nation"], branch=r["branch"], echelon=r["echelon"], type=r["unit_type"],
                              archive_ref=r["archive_ref"], description=r["description"], fate=r["fate"],
                              confidence=r["confidence"], template=r["is_template"], sidc=r["sidc"],
                              fate_en=r["fate_en"], description_en=r["description_en"],
                              names=[], commanders=[], sources=[])
    for r in cur.execute("SELECT unit_id, valid, name, short_name, name_en, short_en FROM unit_name ORDER BY unit_id, lower(valid)"):
        a, b = rng(r["valid"])
        n = dict(valid_from=a, valid_to=b, name=r["name"], short=r["short_name"])
        if r["name_en"]:
            n.update(name_en=r["name_en"], short_en=r["short_en"])
        units[r["unit_id"]]["names"].append(n)
    for r in cur.execute("SELECT unit_id, valid, name FROM unit_commander ORDER BY unit_id, lower(valid)"):
        a, b = rng(r["valid"])
        units[r["unit_id"]]["commanders"].append(dict(valid_from=a, valid_to=b, name=r["name"]))
    for r in cur.execute("SELECT unit_id, source_id FROM unit_source ORDER BY unit_id, source_id"):
        units[r["unit_id"]]["sources"].append(r["source_id"])
    subs = []
    for r in cur.execute("SELECT * FROM subordination ORDER BY unit_id, lower(valid)"):
        a, b = rng(r["valid"])
        subs.append(dict(unit=r["unit_id"], parent=r["parent_id"], valid_from=a, valid_to=b, kind=r["kind"],
                         confidence=r["confidence"], source=r["source_id"], note=r["note"]))
    positions = [dict(unit=r["unit_id"], date=iso(r["day"]), lon=r["lon"], lat=r["lat"], status=r["status"],
                      precision=r["precision"], hold_days=r["hold_days"], source=r["source_id"], note=r["note"])
                 for r in cur.execute("SELECT * FROM position ORDER BY unit_id, day")]
    events = []
    for e in cur.execute("SELECT * FROM event ORDER BY start_day, id").fetchall():
        ph = cur.execute("SELECT * FROM event_phase WHERE event_id=%s ORDER BY seq", (e["id"],)).fetchall()
        pa = cur.execute("SELECT unit_id, side, role FROM event_participant WHERE event_id=%s ORDER BY unit_id", (e["id"],)).fetchall()
        so = cur.execute("SELECT source_id FROM event_source WHERE event_id=%s ORDER BY source_id", (e["id"],)).fetchall()
        cm = cur.execute("SELECT side, name, role, role_en FROM event_commander WHERE event_id=%s ORDER BY seq", (e["id"],)).fetchall()
        fg = cur.execute("SELECT side, kind, body, body_en, source_id FROM event_figure WHERE event_id=%s ORDER BY seq", (e["id"],)).fetchall()
        ch = cur.execute("SELECT day, body, body_en, lon, lat FROM event_chronology WHERE event_id=%s ORDER BY seq", (e["id"],)).fetchall()
        events.append(dict(id=e["id"], kind=e["kind"], importance=e["importance"], theatre=e["theatre"], name_no=e["name_no"],
                           name_de=e["name_de"], name_ru=e["name_ru"], start=iso(e["start_day"]), end=iso(e["end_day"]),
                           lon=e["lon"], lat=e["lat"], summary=e["summary"], description=e["description"], outcome=e["outcome"],
                           losses=e["losses"], opponent=e["opponent"], name_en=e["name_en"], summary_en=e["summary_en"],
                           description_en=e["description_en"], outcome_en=e["outcome_en"], losses_en=e["losses_en"],
                           opponent_en=e["opponent_en"], theatre_en=e["theatre_en"],
                           participants=[dict(unit=p["unit_id"], side=p["side"], role=p["role"]) for p in pa],
                           phases=[dict(date=iso(p["day"]), title=p["title"], text=p["body"], arrows=p["arrows"], areas=p["areas"],
                                        title_en=p["title_en"], text_en=p["body_en"]) for p in ph],
                           sources=[s["source_id"] for s in so], parent=e["parent_id"],
                           commanders=[dict(side=c["side"], name=c["name"], role=c["role"], role_en=c["role_en"]) for c in cm],
                           figures=[dict(side=f["side"], kind=f["kind"], text=f["body"], text_en=f["body_en"], source=f["source_id"]) for f in fg],
                           chronology=[dict(date=iso(k["day"]), text=k["body"], text_en=k["body_en"], lon=k["lon"], lat=k["lat"]) for k in ch]))
    frontlines = [dict(date=iso(r["day"]), segments=r["segments"], precision=r["precision"], note=r["note"], note_en=r["note_en"], source=r["source_id"],
                       areas=r["areas"])
                  for r in cur.execute("SELECT * FROM frontline ORDER BY day")]
    cities = [dict(name=r["name"], name_en=r["name_en"], alt=r["alt"], lon=r["lon"], lat=r["lat"], rank=r["rank"])
              for r in cur.execute("SELECT * FROM city ORDER BY rank, name")]
    return dict(meta=meta["value"] if meta else {}, sources=sources, units=list(units.values()), subordinations=subs,
                positions=positions, events=events, frontlines=frontlines, cities=cities, **export_equipment(cur), **export_stats(cur),
                air_support=[dict(unit=r["unit_id"], supported=r["supported_id"], valid_from=iso(r["valid"].lower), valid_to=iso(r["valid"].upper),
                                  source=r["source_id"]) for r in cur.execute("SELECT * FROM air_support ORDER BY unit_id, lower(valid)")])


def load_file(cur, path: Path, mode: str = "merge") -> dict:
    return load(cur, json.loads(Path(path).read_text(encoding="utf-8")), mode=mode)
