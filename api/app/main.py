"""Barbarossa API – FastAPI.

Start lokalt:  uvicorn app.main:app --reload   (fra mappen api/)
Miljø:         DATABASE_URL, AUTO_MIGRATE=1, SEED_ON_EMPTY=/sti/til/seed.json,
               IMPORT_ENABLED=1 + ADMIN_TOKEN (minst 24 tegn) for POST /api/import, CORS_ORIGINS (tom = bare samme opphav)
"""
from __future__ import annotations

import hmac
import logging
import os
from datetime import date
from pathlib import Path

from contextlib import asynccontextmanager

import psycopg
from fastapi import Body, FastAPI, Header, HTTPException, Path as PathParam, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.middleware.gzip import GZipMiddleware

from . import db, loader
from .temporal import frontline_pair, interpolate

logging.basicConfig(level=os.environ.get("LOG_LEVEL", "INFO"))
log = logging.getLogger("barbarossa.api")

START, END = date(1941, 6, 22), date(1945, 5, 8)



@asynccontextmanager
async def lifespan(_app):
    startup()
    yield
    db.close()


app = FastAPI(title="Barbarossa API", version="0.8.0", lifespan=lifespan, docs_url="/api/docs", openapi_url="/api/openapi.json",
              description="Østfronten 1941–45 dag for dag: tidsavhengig slagorden, posisjoner, hendelser og kilder.")
app.add_middleware(GZipMiddleware, minimum_size=1000)
_cors = [o.strip() for o in os.environ.get("CORS_ORIGINS", "").split(",") if o.strip()]
if _cors:  # API-et er offentlig og bare-les; andre nettsteder får lese, men aldri skrive
    app.add_middleware(CORSMiddleware, allow_origins=_cors, allow_methods=["GET"], allow_headers=[])

TEXT_Q = dict(max_length=100)


@app.exception_handler(psycopg.DataError)
def _bad_value(_req: Request, _exc: psycopg.DataError):
    # f.eks. NUL-tegn i en parameter: ugyldig forespørsel, ikke serverfeil
    return JSONResponse({"detail": "Ugyldig verdi i forespørselen"}, status_code=400)


def startup() -> None:
    if os.environ.get("AUTO_MIGRATE", "1") == "1":
        db.migrate()
    seed = os.environ.get("SEED_ON_EMPTY")
    if seed and Path(seed).exists():
        with db.conn() as c, c.cursor() as cur:
            if cur.execute("SELECT count(*) AS n FROM unit").fetchone()["n"] == 0:
                counts = loader.load_file(cur, Path(seed), mode="replace")
                cur.execute("INSERT INTO ingest_run (kind, origin, finished_at, rows, status) VALUES ('seed', %s, now(), %s, 'ok')",
                            (seed, sum(counts.values())))
                log.info("Seed lastet: %s", counts)


def parse_day(s: str) -> date:
    try:
        d = date.fromisoformat(s)
    except ValueError as exc:
        raise HTTPException(400, "Dato må være ÅÅÅÅ-MM-DD") from exc
    return min(max(d, START), END)


# ------------------------------------------------------------------ meta
@app.get("/api/health")
def health():
    with db.conn() as c:
        c.execute("SELECT 1")
    return {"ok": True}


@app.get("/api/meta")
def meta():
    with db.conn() as c:
        m = c.execute("SELECT value FROM dataset_meta WHERE key='meta'").fetchone()
        counts = c.execute("""SELECT (SELECT count(*) FROM unit) units, (SELECT count(*) FROM subordination) subordinations,
                                     (SELECT count(*) FROM position) positions, (SELECT count(*) FROM event) events,
                                     (SELECT count(*) FROM frontline) frontlines, (SELECT count(*) FROM source) sources""").fetchone()
        postgis = c.execute("SELECT count(*) AS n FROM pg_extension WHERE extname='postgis'").fetchone()["n"] > 0
    return {"meta": m["value"] if m else {}, "counts": counts, "postgis": postgis,
            "period": {"start": START.isoformat(), "end": END.isoformat()}}


# ------------------------------------------------------------------ tilstand for én dag
STATE_SQL = """
WITH active AS (
    SELECT u.id, u.nation, u.branch, u.echelon, u.unit_type, u.confidence, u.is_template, n.name, n.short_name, n.name_en, n.short_en
    FROM unit u JOIN unit_name n ON n.unit_id = u.id AND n.valid @> %(day)s::date
),
par AS (SELECT unit_id, parent_id, confidence FROM subordination WHERE valid @> %(day)s::date),
prv AS (SELECT DISTINCT ON (unit_id) unit_id, day, lon, lat, status, precision, hold_days
        FROM position WHERE day <= %(day)s::date ORDER BY unit_id, day DESC),
nxt AS (SELECT DISTINCT ON (unit_id) unit_id, day, lon, lat FROM position WHERE day > %(day)s::date ORDER BY unit_id, day ASC),
cmd AS (SELECT DISTINCT ON (unit_id) unit_id, name FROM unit_commander WHERE valid @> %(day)s::date ORDER BY unit_id, lower(valid) DESC),
sup AS (SELECT unit_id, supported_id FROM air_support WHERE valid @> %(day)s::date)
SELECT a.*, par.parent_id, par.confidence AS sub_confidence, cmd.name AS commander, sup.supported_id AS support,
       prv.day AS p_day, prv.lon AS p_lon, prv.lat AS p_lat, prv.status AS p_status, prv.precision AS p_precision, prv.hold_days AS p_hold,
       nxt.day AS n_day, nxt.lon AS n_lon, nxt.lat AS n_lat
FROM active a
LEFT JOIN par ON par.unit_id = a.id
LEFT JOIN prv ON prv.unit_id = a.id
LEFT JOIN nxt ON nxt.unit_id = a.id
LEFT JOIN cmd ON cmd.unit_id = a.id
LEFT JOIN sup ON sup.unit_id = a.id
"""


@app.get("/api/state")
def state(date_: str = Query(..., alias="date", max_length=10)):
    """Alle aktive enheter på dagen med overordnet, sjef og (interpolert) egen posisjon."""
    day = parse_day(date_)
    with db.conn() as c:
        rows = c.execute(STATE_SQL, {"day": day}).fetchall()
        active_parent = {r["id"] for r in rows}
        events = c.execute("""SELECT id, name_no, name_en, kind, importance, start_day, end_day, lon, lat, parent_id FROM event
                              WHERE start_day <= %s AND end_day >= %s ORDER BY importance, start_day""", (day, day)).fetchall()
    units = []
    for r in rows:
        prev = dict(day=r["p_day"], lon=r["p_lon"], lat=r["p_lat"], status=r["p_status"], precision=r["p_precision"],
                    hold_days=r["p_hold"]) if r["p_day"] else None
        nxt = dict(day=r["n_day"], lon=r["n_lon"], lat=r["n_lat"]) if r["n_day"] else None
        units.append(dict(id=r["id"], name=r["name"], short=r["short_name"], name_en=r["name_en"], short_en=r["short_en"],
                          echelon=r["echelon"], type=r["unit_type"],
                          nation=r["nation"], branch=r["branch"], confidence=r["confidence"], template=r["is_template"],
                          parent=r["parent_id"] if r["parent_id"] in active_parent else None,
                          commander=r["commander"], pos=interpolate(day, prev, nxt),
                          support=r["support"] if r["support"] in active_parent else None))
    return {"date": day.isoformat(), "units": units,
            "events": [dict(e, start=e.pop("start_day").isoformat(), end=e.pop("end_day").isoformat()) for e in events]}


@app.get("/api/frontline")
def frontline(date_: str = Query(..., alias="date", max_length=10)):
    day = parse_day(date_)
    with db.conn() as c:
        lines = c.execute("SELECT day, segments, precision, note, note_en, areas FROM frontline ORDER BY day").fetchall()
    pair = frontline_pair(day, lines)
    out = {"t": pair["t"]}
    for k in ("prev", "next"):
        ln = pair[k]
        out[k] = dict(date=ln["day"].isoformat(), segments=ln["segments"], precision=ln["precision"], note=ln["note"],
                      note_en=ln["note_en"], areas=ln["areas"]) if ln else None
    return out


# ------------------------------------------------------------------ enheter
@app.get("/api/units/{uid}")
def unit_detail(uid: str = PathParam(..., max_length=100)):
    with db.conn() as c:
        u = c.execute("SELECT * FROM unit WHERE id=%s", (uid,)).fetchone()
        if not u:
            raise HTTPException(404, "Ukjent enhet")
        names = c.execute("SELECT lower(valid) f, upper(valid) t, name, short_name, name_en, short_en FROM unit_name WHERE unit_id=%s ORDER BY lower(valid)", (uid,)).fetchall()
        cmds = c.execute("SELECT lower(valid) f, upper(valid) t, name FROM unit_commander WHERE unit_id=%s ORDER BY lower(valid)", (uid,)).fetchall()
        sup = c.execute("""SELECT lower(s.valid) f, upper(s.valid) t, s.parent_id, s.confidence, s.source_id,
                                  (SELECT n.name FROM unit_name n WHERE n.unit_id=s.parent_id AND n.valid @> lower(s.valid) LIMIT 1) parent_name,
                                  (SELECT n.name_en FROM unit_name n WHERE n.unit_id=s.parent_id AND n.valid @> lower(s.valid) LIMIT 1) parent_name_en
                           FROM subordination s WHERE s.unit_id=%s ORDER BY lower(s.valid)""", (uid,)).fetchall()
        sub = c.execute("""SELECT lower(s.valid) f, upper(s.valid) t, s.unit_id,
                                  (SELECT n.name FROM unit_name n WHERE n.unit_id=s.unit_id AND n.valid @> lower(s.valid) LIMIT 1) unit_name,
                                  (SELECT n.name_en FROM unit_name n WHERE n.unit_id=s.unit_id AND n.valid @> lower(s.valid) LIMIT 1) unit_name_en
                           FROM subordination s WHERE s.parent_id=%s ORDER BY lower(s.valid), s.unit_id""", (uid,)).fetchall()
        pos = c.execute("SELECT day, lon, lat, status, precision FROM position WHERE unit_id=%s ORDER BY day", (uid,)).fetchall()
        supports = c.execute("""SELECT lower(a.valid) f, upper(a.valid) t, a.supported_id,
                                  (SELECT n.name FROM unit_name n WHERE n.unit_id=a.supported_id AND n.valid @> lower(a.valid) LIMIT 1) unit_name,
                                  (SELECT n.name_en FROM unit_name n WHERE n.unit_id=a.supported_id AND n.valid @> lower(a.valid) LIMIT 1) unit_name_en
                               FROM air_support a WHERE a.unit_id=%s ORDER BY lower(a.valid)""", (uid,)).fetchall()
        evs = c.execute("""SELECT e.id, e.name_no, e.name_en, e.start_day, e.end_day, e.importance FROM event e
                           JOIN event_participant p ON p.event_id=e.id WHERE p.unit_id=%s ORDER BY e.start_day""", (uid,)).fetchall()
        srcs = c.execute("""SELECT s.* FROM source s WHERE s.id IN (
                                SELECT source_id FROM unit_source WHERE unit_id=%(u)s
                                UNION SELECT source_id FROM strength_report WHERE unit_id=%(u)s
                                UNION SELECT e.source_id FROM unit_establishment ue JOIN establishment e ON e.id=ue.establishment_id WHERE ue.unit_id=%(u)s)""",
                         {"u": uid}).fetchall()
        equip = unit_equipment(c, uid)
    return dict(unit=u, names=names, commanders=cmds, superiors=sup, subordinates=sub, positions=pos, events=evs, sources=srcs, equipment=equip,
                supports=supports)


# ------------------------------------------------------------------ hendelser
@app.get("/api/events")
def events(from_: str | None = Query(None, alias="from", max_length=10), to: str | None = Query(None, max_length=10),
           q: str | None = Query(None, **TEXT_Q)):
    sql = ("SELECT id, kind, importance, theatre, theatre_en, name_no, name_en, name_de, start_day, end_day, lon, lat, summary, summary_en, "
           "parent_id FROM event WHERE true")
    args: list = []
    if from_:
        sql += " AND end_day >= %s"
        args.append(parse_day(from_))
    if to:
        sql += " AND start_day <= %s"
        args.append(parse_day(to))
    if q:
        sql += " AND (name_no ILIKE %s OR name_en ILIKE %s OR name_de ILIKE %s OR summary ILIKE %s OR summary_en ILIKE %s)"
        args += [f"%{q}%"] * 5
    with db.conn() as c:
        return c.execute(sql + " ORDER BY start_day, importance", args).fetchall()


@app.get("/api/events/{eid}")
def event_detail(eid: str = PathParam(..., max_length=100)):
    with db.conn() as c:
        e = c.execute("SELECT * FROM event WHERE id=%s", (eid,)).fetchone()
        if not e:
            raise HTTPException(404, "Ukjent hendelse")
        e["phases"] = c.execute("SELECT seq, day, title, body, title_en, body_en, arrows, areas FROM event_phase WHERE event_id=%s ORDER BY seq", (eid,)).fetchall()
        e["participants"] = c.execute("""SELECT p.unit_id, p.side, p.role, u.echelon, u.unit_type, u.nation,
                    coalesce((SELECT n.name FROM unit_name n WHERE n.unit_id=p.unit_id AND n.valid @> %s::date LIMIT 1),
                             (SELECT n.name FROM unit_name n WHERE n.unit_id=p.unit_id ORDER BY lower(n.valid) LIMIT 1)) AS name,
                    coalesce((SELECT n.name_en FROM unit_name n WHERE n.unit_id=p.unit_id AND n.valid @> %s::date LIMIT 1),
                             (SELECT n.name_en FROM unit_name n WHERE n.unit_id=p.unit_id ORDER BY lower(n.valid) LIMIT 1)) AS name_en
                 FROM event_participant p JOIN unit u ON u.id=p.unit_id WHERE p.event_id=%s
                 ORDER BY p.side, array_position(ARRAY['command','army_group','army','corps','division','brigade','regiment'], u.echelon), p.unit_id""",
                                      (e["start_day"], e["start_day"], eid)).fetchall()
        e["sources"] = c.execute("SELECT s.* FROM source s JOIN event_source es ON es.source_id=s.id WHERE es.event_id=%s", (eid,)).fetchall()
        # drill-down: overordnede (fra toppen), underordnede, sjefer, tall og forløp
        e["ancestors"] = c.execute("""WITH RECURSIVE up AS (
                    SELECT id, parent_id, name_no, name_en, kind, 1 AS depth FROM event WHERE id=(SELECT parent_id FROM event WHERE id=%s)
                    UNION ALL SELECT p.id, p.parent_id, p.name_no, p.name_en, p.kind, up.depth + 1 FROM event p JOIN up ON p.id=up.parent_id
                    WHERE up.depth < 10)
                 SELECT id, name_no, name_en, kind FROM up ORDER BY depth DESC""", (eid,)).fetchall()
        e["children"] = c.execute("""SELECT id, name_no, name_en, kind, importance, start_day, end_day, lon, lat,
                    (SELECT count(*) FROM event g WHERE g.parent_id=e.id) AS n_children
                 FROM event e WHERE parent_id=%s ORDER BY start_day, id""", (eid,)).fetchall()
        e["commanders"] = c.execute("SELECT side, name, role, role_en FROM event_commander WHERE event_id=%s ORDER BY side, seq", (eid,)).fetchall()
        e["figures"] = c.execute("""SELECT side, kind, body, body_en, source_id FROM event_figure WHERE event_id=%s
                                    ORDER BY kind DESC, side, seq""", (eid,)).fetchall()
        e["chronology"] = c.execute("SELECT day, body, body_en, lon, lat FROM event_chronology WHERE event_id=%s ORDER BY day, seq", (eid,)).fetchall()
    return e


# ------------------------------------------------------------------ kilder, søk, byer, eksport
@app.get("/api/sources")
def sources():
    with db.conn() as c:
        return c.execute("SELECT * FROM source ORDER BY role, kind, title").fetchall()


@app.get("/api/cities")
def cities():
    with db.conn() as c:
        return c.execute("SELECT name, name_en, alt, lon, lat, rank FROM city ORDER BY rank").fetchall()


@app.get("/api/search")
def search(q: str = Query(..., min_length=2, **TEXT_Q)):
    like = f"%{q}%"
    with db.conn() as c:
        units = c.execute("""SELECT DISTINCT ON (u.id) u.id, n.name, n.short_name, u.echelon, lower(n.valid) AS valid_from, upper(n.valid) AS valid_to
                             FROM unit u JOIN unit_name n ON n.unit_id=u.id
                             WHERE n.name ILIKE %s OR n.short_name ILIKE %s OR n.name_en ILIKE %s OR u.id ILIKE %s
                             ORDER BY u.id, lower(n.valid) LIMIT 50""", (like, like, like, like)).fetchall()
        evs = c.execute("""SELECT id, name_no, name_en, start_day, end_day FROM event
                           WHERE name_no ILIKE %s OR name_en ILIKE %s OR name_de ILIKE %s LIMIT 20""", (like, like, like)).fetchall()
    return {"units": units, "events": evs}


@app.get("/api/export")
def export():
    """Hele datasettet i kanonisk JSON-format (samme som seed-filen). Brukes for statisk bygg og sikkerhetskopi."""
    with db.conn() as c, c.cursor() as cur:
        return loader.export(cur)


@app.post("/api/import")
def import_data(payload: dict = Body(...), mode: str = "merge", x_admin_token: str | None = Header(None)):
    # Av som standard på en offentlig server; last heller inn med CLI-en (app.cli load) på maskinen.
    if os.environ.get("IMPORT_ENABLED", "0") != "1":
        raise HTTPException(404, "Not Found")
    token = os.environ.get("ADMIN_TOKEN", "")
    if len(token) < 24 or not x_admin_token or not hmac.compare_digest(x_admin_token.encode(), token.encode()):
        raise HTTPException(401, "Krever gyldig X-Admin-Token")
    if mode not in ("merge", "replace"):
        raise HTTPException(400, "mode må være merge eller replace")
    with db.conn() as c, c.cursor() as cur:
        counts = loader.load(cur, payload, mode=mode)
        cur.execute("INSERT INTO ingest_run (kind, origin, finished_at, rows, status) VALUES ('api-import', %s, now(), %s, 'ok')",
                    (mode, sum(counts.values())))
    return {"ok": True, "counts": counts}


# ------------------------------------------------------------------ våpen og materiell
ACTUAL_VALID_DAYS = 30  # en faktisk beholdningsrapport vises som «gjeldende» i 30 dager (samme i web/src/data/equipment.js)


def _est_items(c, est_ids):
    rows = c.execute("SELECT establishment_id, equipment_id, quantity, note, note_en FROM establishment_item WHERE establishment_id = ANY(%s)",
                     (list(est_ids),)).fetchall()
    out: dict = {}
    for r in rows:
        out.setdefault(r["establishment_id"], []).append(r)
    return out


@app.get("/api/equipment/types")
def equipment_types():
    with db.conn() as c:
        return c.execute("""SELECT id, category, name, name_de, name_en, caliber_mm::float AS caliber_mm, description, description_en, sort,
                                   side, service_from, url
                            FROM equipment_type ORDER BY sort""").fetchall()


@app.get("/api/equipment")
def equipment(date_: str = Query(..., alias="date", max_length=10)):
    """Gjeldende materiell for alle avdelinger med data på dagen: faktisk (siste rapport ≤ 30 dager gammel) og autorisert oppsett."""
    day = parse_day(date_)
    out: dict = {}
    with db.conn() as c:
        reps = c.execute("""SELECT DISTINCT ON (unit_id) id, unit_id, day, source_id, confidence FROM strength_report
                            WHERE day <= %s AND day >= %s::date - %s ORDER BY unit_id, day DESC""", (day, day, ACTUAL_VALID_DAYS)).fetchall()
        items = c.execute("SELECT report_id, equipment_id, quantity FROM strength_item WHERE report_id = ANY(%s)",
                          ([r["id"] for r in reps],)).fetchall()
        by_rep: dict = {}
        for it in items:
            by_rep.setdefault(it["report_id"], {})[it["equipment_id"]] = it["quantity"]
        for r in reps:
            out.setdefault(r["unit_id"], {})["actual"] = dict(date=r["day"].isoformat(), source=r["source_id"], confidence=r["confidence"],
                                                              items=by_rep.get(r["id"], {}))
        ues = c.execute("""SELECT ue.unit_id, ue.establishment_id, ue.confidence, ue.overrides, e.name, e.name_en, e.basis, e.source_id
                           FROM unit_establishment ue JOIN establishment e ON e.id = ue.establishment_id
                           WHERE ue.valid @> %s::date""", (day,)).fetchall()
        est_items = _est_items(c, {u["establishment_id"] for u in ues})
        for u in ues:
            its = {i["equipment_id"]: i["quantity"] for i in est_items.get(u["establishment_id"], [])}
            its.update(u["overrides"] or {})
            out.setdefault(u["unit_id"], {})["authorized"] = dict(establishment=u["establishment_id"], name=u["name"], name_en=u["name_en"],
                                                                  basis=u["basis"],
                                                                  source=u["source_id"], confidence=u["confidence"], items=its)
    return {"date": day.isoformat(), "valid_days": ACTUAL_VALID_DAYS, "units": out}


def unit_equipment(c, uid: str) -> dict:
    reps = c.execute("SELECT id, day, source_id, confidence, note, note_en FROM strength_report WHERE unit_id=%s ORDER BY day", (uid,)).fetchall()
    for r in reps:
        r["items"] = c.execute("SELECT equipment_id AS equipment, quantity, operational, note, note_en FROM strength_item WHERE report_id=%s",
                               (r.pop("id"),)).fetchall()
        r["date"] = r.pop("day")
        r["source"] = r.pop("source_id")
    ues = c.execute("""SELECT lower(ue.valid) f, upper(ue.valid) t, ue.establishment_id, ue.confidence, ue.overrides, ue.note AS unit_note,
                              ue.note_en AS unit_note_en, e.name, e.name_en, e.basis, e.source_id, e.note, e.note_en
                       FROM unit_establishment ue JOIN establishment e ON e.id = ue.establishment_id
                       WHERE ue.unit_id=%s ORDER BY lower(ue.valid)""", (uid,)).fetchall()
    est_items = _est_items(c, {u["establishment_id"] for u in ues})
    ests = []
    for u in ues:
        ov = u["overrides"] or {}
        its = [dict(equipment=i["equipment_id"], quantity=ov.get(i["equipment_id"], i["quantity"]), base_quantity=i["quantity"], note=i["note"],
                    note_en=i["note_en"])
               for i in est_items.get(u["establishment_id"], [])]
        ests.append(dict(from_=u["f"], to=u["t"], establishment=u["establishment_id"], name=u["name"], name_en=u["name_en"], basis=u["basis"],
                         source=u["source_id"], confidence=u["confidence"], note=u["note"], note_en=u["note_en"], unit_note=u["unit_note"],
                         unit_note_en=u["unit_note_en"], items=its))
    return {"reports": reps, "establishments": ests}


# KStN-maler (typisk struktur) – brukes av klienten for nivåer uten egne data
TEMPLATES = {
    "infantry_regiment_1941": {
        "note": "Typisk infanteriregiment 1941 (KStN). Ikke verifisert for den enkelte avdeling.",
        "note_en": "Typical infantry regiment 1941 (KStN). Not verified for the individual unit.",
        "children": [
            {"suffix": "I. Bataillon", "echelon": "battalion", "children": [{"suffix": f"{k}. Kompanie", "echelon": "company"} for k in (1, 2, 3, 4)]},
            {"suffix": "II. Bataillon", "echelon": "battalion", "children": [{"suffix": f"{k}. Kompanie", "echelon": "company"} for k in (5, 6, 7, 8)]},
            {"suffix": "III. Bataillon", "echelon": "battalion", "children": [{"suffix": f"{k}. Kompanie", "echelon": "company"} for k in (9, 10, 11, 12)]},
            {"suffix": "13. (IG) Kompanie", "echelon": "company"}, {"suffix": "14. (PzJg) Kompanie", "echelon": "company"}]},
    "artillery_regiment_1941": {
        "note": "Typisk artilleriregiment 1941 (3 lette + 1 tung avdeling). Ikke verifisert for den enkelte avdeling.",
        "note_en": "Typical artillery regiment 1941 (3 light + 1 heavy battalion). Not verified for the individual unit.",
        "children": [{"suffix": f"{r}. Abteilung", "echelon": "battalion",
                      "children": [{"suffix": f"{b}. Batterie", "echelon": "company"} for b in range(i * 3 + 1, i * 3 + 4)]}
                     for i, r in enumerate(("I", "II", "III", "IV"))]},
}


@app.get("/api/stats")
def stats():
    """Samlet styrke (personell og materiell) og tap for hele østfronten, med kilde per tall."""
    from .loader import export_stats
    with db.conn() as c:
        out = export_stats(c)
        ids = sorted({r["source"] for r in out["front_strength"]} | {r["source"] for r in out["front_losses"]})
        out["sources"] = c.execute("SELECT * FROM source WHERE id = ANY(%s) ORDER BY id", (ids,)).fetchall()
    return out


@app.get("/api/templates")
def templates():
    return TEMPLATES
