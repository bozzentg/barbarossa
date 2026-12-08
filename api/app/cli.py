"""Kommandolinje for drift og datavedlikehold.

  python -m app.cli migrate
  python -m app.cli load   <seed.json> [--replace]
  python -m app.cli export <ut.json>
  python -m app.cli positions-csv <fil.csv>
  python -m app.cli frontline-geojson <fil.geojson> <ÅÅÅÅ-MM-DD> [--source ID] [--precision approx]
  python -m app.cli wikidata <ut.json>      # henter tyske divisjoner fra Wikidata (krever nettilgang)
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

import psycopg
from psycopg.rows import dict_row

from . import db, loader

WIKIDATA_QUERY = """
SELECT ?unit ?unitLabel ?inception ?dissolved ?partOf ?partOfLabel WHERE {
  ?unit wdt:P31/wdt:P279* wd:Q176799 ;      # militær enhet
        wdt:P17 wd:Q7318 .                  # Nazi-Tyskland
  OPTIONAL { ?unit wdt:P571 ?inception }
  OPTIONAL { ?unit wdt:P576 ?dissolved }
  OPTIONAL { ?unit wdt:P361 ?partOf }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "de,en". }
}"""


def cmd_wikidata(out: Path) -> None:
    """Henter kandidatposter fra Wikidata til en STAGING-fil (ikke rett i databasen).
    Postene må kvalitetssikres før de konverteres til kanonisk format og importeres."""
    url = "https://query.wikidata.org/sparql?" + urllib.parse.urlencode({"query": WIKIDATA_QUERY, "format": "json"})
    req = urllib.request.Request(url, headers={"User-Agent": "barbarossa-oob/0.1 (forskningsprosjekt)"})
    with urllib.request.urlopen(req, timeout=120) as r:
        data = json.load(r)
    rows = [{k: v["value"] for k, v in b.items()} for b in data["results"]["bindings"]]
    out.write_text(json.dumps(rows, ensure_ascii=False, indent=1))
    print(f"Skrev {len(rows)} kandidatrader til {out} (staging – må gjennomgås før import)")


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="barbarossa")
    sp = p.add_subparsers(dest="cmd", required=True)
    sp.add_parser("migrate")
    lp = sp.add_parser("load")
    lp.add_argument("file", type=Path)
    lp.add_argument("--replace", action="store_true")
    ep = sp.add_parser("export")
    ep.add_argument("file", type=Path)
    cp = sp.add_parser("positions-csv")
    cp.add_argument("file", type=Path)
    fp = sp.add_parser("frontline-geojson")
    fp.add_argument("file", type=Path)
    fp.add_argument("date")
    fp.add_argument("--source", default=None)
    fp.add_argument("--precision", default="approx", choices=["exact", "approx", "schematic"])
    wp = sp.add_parser("wikidata")
    wp.add_argument("file", type=Path)
    a = p.parse_args(argv)

    if a.cmd == "migrate":
        print("Migrert:", db.migrate() or "ingenting nytt")
        return 0
    if a.cmd == "wikidata":
        cmd_wikidata(a.file)
        return 0
    if a.cmd == "load":  # databasen må ha tabellene til den nye koden før lasting
        applied = db.migrate()
        if applied:
            print("Migrert først:", applied)
    with psycopg.connect(db.DATABASE_URL, row_factory=dict_row) as c, c.cursor() as cur:
        if a.cmd == "load":
            counts = loader.load_file(cur, a.file, mode="replace" if a.replace else "merge")
            cur.execute("INSERT INTO ingest_run (kind, origin, finished_at, rows, status) VALUES ('cli-load', %s, now(), %s, 'ok')",
                        (str(a.file), sum(counts.values())))
            print("Lastet:", counts)
        elif a.cmd == "export":
            a.file.write_text(json.dumps(loader.export(cur), ensure_ascii=False, indent=1, default=str))
            print("Eksportert til", a.file, file=sys.stderr)  # stdout kan være selve eksporten (/dev/stdout)
        elif a.cmd == "frontline-geojson":
            gj = json.loads(a.file.read_text(encoding="utf-8"))
            feats = gj["features"] if gj.get("type") == "FeatureCollection" else [gj]
            segs = []
            for f in feats:
                g = f.get("geometry", f)
                if g["type"] == "LineString":
                    segs.append(g["coordinates"])
                elif g["type"] == "MultiLineString":
                    segs.extend(g["coordinates"])
            segs = [[[round(x, 5), round(y, 5)] for x, y, *_ in seg] for seg in segs]
            loader.load(cur, {"frontlines": [{"date": a.date, "segments": segs, "precision": a.precision,
                                             "note": f"Importert fra {a.file.name}", "source": a.source}]})
            print(f"Frontlinje {a.date}: {len(segs)} segmenter. NB: segment 0 = nordfronten, 1 = hovedfronten (rekkefølge styrer interpolasjonen).")
        elif a.cmd == "positions-csv":
            n = loader.import_positions_csv(cur, a.file)
            cur.execute("INSERT INTO ingest_run (kind, origin, finished_at, rows, status) VALUES ('positions-csv', %s, now(), %s, 'ok')",
                        (str(a.file), n))
            print(f"Importerte {n} posisjoner")
    return 0


if __name__ == "__main__":
    sys.exit(main())
