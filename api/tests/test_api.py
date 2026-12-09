"""Integrasjonstester mot en ekte PostgreSQL (DATABASE_URL). Kjør: pytest -q (fra api/)."""
import json
import os
from datetime import date
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.temporal import frontline_pair, interpolate

SEED = Path(__file__).resolve().parents[2] / "data" / "seed" / "barbarossa_seed.json"
needs_db = pytest.mark.skipif(not os.environ.get("DATABASE_URL"), reason="DATABASE_URL ikke satt")


def P(d, lon, lat, status="attack", hold=None):
    return dict(day=date.fromisoformat(d), lon=lon, lat=lat, status=status, precision="schematic", hold_days=hold)


def test_interpolate_midpoint():
    r = interpolate(date(1941, 6, 24), P("1941-06-22", 20, 50), P("1941-06-26", 24, 54))
    assert r["mode"] == "interpolated" and r["lon"] == 22 and r["lat"] == 52


def test_interpolate_known_and_hold():
    assert interpolate(date(1941, 6, 22), P("1941-06-22", 20, 50), None)["mode"] == "known"
    assert interpolate(date(1941, 6, 23), P("1941-06-22", 20, 50, hold=2), None)["mode"] == "held"
    assert interpolate(date(1941, 6, 30), P("1941-06-22", 20, 50, hold=2), None) is None
    assert interpolate(date(1941, 6, 20), None, P("1941-06-22", 20, 50)) is None


def test_frontline_pair():
    lines = [dict(day=date(1941, 6, 22)), dict(day=date(1941, 7, 2))]
    assert frontline_pair(date(1941, 6, 27), lines)["t"] == 0.5
    assert frontline_pair(date(1945, 1, 1), lines)["next"] is None


@pytest.fixture(scope="module")
def client():
    from app.main import app
    with TestClient(app) as c:
        yield c


@needs_db
def test_meta(client):
    m = client.get("/api/meta").json()
    assert m["counts"]["units"] > 300 and m["counts"]["events"] > 50


@needs_db
def test_state_day_one(client):
    s = client.get("/api/state", params={"date": "1941-06-22"}).json()
    by = {u["id"]: u for u in s["units"]}
    assert by["hgr-mitte"]["name"] == "Heeresgruppe Mitte"
    assert by["pzgr2"]["parent"] == "hgr-mitte"
    assert by["k-xxxxvii"]["parent"] == "pzgr2"
    assert by["pd-17"]["parent"] == "k-xxxxvii"
    assert by["pzgr2"]["pos"]["mode"] == "known"
    assert by["ir-135"]["parent"] == "id-45"
    assert any(e["id"] == "barbarossa-start" for e in s["events"])


@needs_db
def test_state_renames_and_interpolation(client):
    s = client.get("/api/state", params={"date": "1943-01-10"}).json()
    by = {u["id"]: u for u in s["units"]}
    assert by["hgr-don"]["name"] == "Heeresgruppe Don"
    assert by["hgr-sued"]["name"] == "Heeresgruppe B"
    assert by["aok6"]["pos"]["status"] == "encircled"
    assert "pd-17" not in by  # utenfor verifisert periode
    s2 = client.get("/api/state", params={"date": "1945-02-01"}).json()
    by2 = {u["id"]: u for u in s2["units"]}
    assert by2["hgr-nord"]["name"] == "Heeresgruppe Kurland"
    assert by2["hgr-mitte"]["name"] == "Heeresgruppe Nord"
    assert "aok6" not in by2


@needs_db
def test_frontline_and_events(client):
    f = client.get("/api/frontline", params={"date": "1941-06-25"}).json()
    assert f["prev"]["date"] == "1941-06-22" and 0 < f["t"] < 1
    e = client.get("/api/events/stalingrad").json()
    assert e["phases"] and any(p["unit_id"] == "aok6" for p in e["participants"])
    assert client.get("/api/events", params={"from": "1944-06-01", "to": "1944-07-01"}).json()


@needs_db
def test_unit_detail_and_search(client):
    d = client.get("/api/units/hgr-don").json()
    assert len(d["names"]) == 5 and d["commanders"]
    r = client.get("/api/search", params={"q": "Kurland"}).json()
    assert any(u["id"] == "hgr-nord" for u in r["units"])


@needs_db
def test_export_roundtrip(client):
    exp = client.get("/api/export").json()
    seed = json.loads(SEED.read_text())
    assert len(exp["units"]) == len(seed["units"])
    assert len(exp["subordinations"]) == len(seed["subordinations"])
    assert len(exp["positions"]) == len(seed["positions"])
    assert {e["id"] for e in exp["events"]} == {e["id"] for e in seed["events"]}


@needs_db
def test_import_requires_token(client, monkeypatch):
    monkeypatch.delenv("IMPORT_ENABLED", raising=False)
    assert client.post("/api/import", json={}).status_code == 404  # av som standard
    monkeypatch.setenv("IMPORT_ENABLED", "1")
    monkeypatch.setenv("ADMIN_TOKEN", "for-kort")
    assert client.post("/api/import", json={}, headers={"X-Admin-Token": "for-kort"}).status_code == 401  # for kort token
    monkeypatch.setenv("ADMIN_TOKEN", "x" * 32)
    assert client.post("/api/import", json={}).status_code == 401
    assert client.post("/api/import", json={}, headers={"X-Admin-Token": "y" * 32}).status_code == 401
    assert client.post("/api/import", json={}, headers={"X-Admin-Token": "x" * 32}).status_code == 200


@needs_db
def test_hostile_input(client):
    assert client.get("/api/search", params={"q": "ab\x00cd"}).status_code == 400
    assert client.get("/api/events/a%00b").status_code == 400
    assert client.get("/api/search", params={"q": "a" * 101}).status_code == 422
    assert client.get("/api/units/" + "a" * 101).status_code == 422
    assert client.get("/api/search", params={"q": "' OR 1=1--"}).json() == {"units": [], "events": []}
    assert client.get("/api/state", params={"date": "1941-06-22; DROP TABLE unit"}).status_code in (400, 422)
    assert "access-control-allow-origin" not in client.get("/api/meta", headers={"Origin": "https://evil.example"}).headers


def test_loader_rejects_script_urls():
    from app import loader

    class Cur:
        def execute(self, *a, **k):
            raise AssertionError("skal ikke nå databasen")
    with pytest.raises(ValueError):
        loader.load(Cur(), {"sources": [{"id": "x", "url": "javascript:alert(1)"}]})


@needs_db
def test_equipment(client):
    types = client.get("/api/equipment/types").json()
    assert any(t["id"] == "pz38t" for t in types)
    e = client.get("/api/equipment", params={"date": "1941-06-22"}).json()["units"]
    assert e["pd-7"]["actual"]["items"]["pz38t"] == 167
    assert e["pd-7"]["authorized"]["items"]["lefh18"] == 24
    assert e["id-1"]["authorized"]["items"]["lmg"] == 441          # avvik fra standard
    assert e["id-5"]["authorized"]["items"]["lefh18"] == 36
    assert e["id-253"]["authorized"]["basis"] == "typical"
    later = client.get("/api/equipment", params={"date": "1941-08-15"}).json()["units"]
    assert "actual" not in later.get("pd-3", {})                    # rapporten er eldre enn 30 dager
    d = client.get("/api/units/pd-3").json()["equipment"]
    assert d["reports"][0]["date"] == "1941-06-22"
    assert sum(i["quantity"] for i in d["reports"][0]["items"] if i["equipment"].startswith("pz")) == 215


@needs_db
def test_english_fields(client):
    e = client.get("/api/events/stalingrad").json()
    assert e["name_en"] == "Battle of Stalingrad" and e["phases"][2]["title_en"] == "Uranus"
    s = {u["id"]: u for u in client.get("/api/state", params={"date": "1941-06-22"}).json()["units"]}
    assert s["ro-a3"]["name_en"] == "Romanian 3rd Army" and s["pzgr2"]["name_en"] is None
    assert any(c["name_en"] == "Moscow" for c in client.get("/api/cities").json())
    t = {x["id"]: x for x in client.get("/api/equipment/types").json()}
    assert t["lefh18"]["name_en"].startswith("10.5 cm")


@needs_db
def test_event_drilldown(client):
    e = client.get("/api/events/prokhorovka-1943").json()
    assert e["kind"] == "engagement" and e["parent_id"] == "kursk"
    assert [a["id"] for a in e["ancestors"]] == ["kursk"]
    k = client.get("/api/events/kursk").json()
    assert {"ponyri-1943", "prokhorovka-1943", "roland-1943"} <= {c["id"] for c in k["children"]}
    assert any(c["side"] == "soviet" and "Rokossovsk" in c["name"] for c in k["commanders"])
    assert {f["kind"] for f in k["figures"]} == {"strength", "losses"} and all(f["source_id"] for f in k["figures"])
    assert k["chronology"][0]["day"] == "1943-07-05" and k["chronology"][0]["body_en"]
    v = client.get("/api/events/verkhne-kumsky-1942").json()
    assert [a["id"] for a in v["ancestors"]] == ["stalingrad", "wintergewitter"]
    s = client.get("/api/state", params={"date": "1943-07-12"}).json()
    assert any(x["id"] == "prokhorovka-1943" and x["parent_id"] == "kursk" for x in s["events"])


@needs_db
def test_stats(client):
    s = client.get("/api/stats").json()
    p = [r for r in s["front_strength"] if r["category"] == "personnel" and r["side"] == "de"]
    assert p[0]["date"] == "1941-06-22" and p[0]["value"] == 3_050_000 and len(p) == 26
    assert any(r["category"] == "tanks" and r["side"] == "su" and r["date"] == "1944-06-01" and r["value"] == 7_753 for r in s["front_strength"])
    q = [r for r in s["front_losses"] if r["side"] == "su" and r["kind"] == "irrecoverable"]
    assert q[0]["from"] == "1941-06-22" and q[0]["to"] == "1941-09-30" and q[0]["value"] == 2_129_677 and len(q) == 16
    assert {x["id"] for x in s["sources"]} >= {"glantz-house-table-c", "bse-gpw", "wiki-soviet-casualties"}


@needs_db
def test_frontline_areas(client):
    f = client.get("/api/frontline", params={"date": "1945-03-01"}).json()
    names = {a["name_en"] for a in f["prev"]["areas"]}
    assert {"Courland", "Festung Breslau", "Samland and Königsberg"} <= names
    assert all(a["side"] in ("axis", "su") and a["coords"][0] == a["coords"][-1] for a in f["prev"]["areas"])
    assert client.get("/api/frontline", params={"date": "1941-06-22"}).json()["prev"]["areas"] == []


@needs_db
def test_air_force_and_catalogue(client):
    s = client.get("/api/state", params={"date": "1943-07-05"}).json()
    lw = {u["id"]: u for u in s["units"] if u["branch"] == "Luftwaffe"}
    assert lw["lf6"]["support"] == "hgr-mitte" and lw["lf4"]["support"] == "hgr-don" and lw["lf6"]["parent"] == "okl"
    assert lw["lf6"]["name"] == "Luftflotte 6" and "lf2" not in lw  # Luftflotte 2 forlot østfronten i november 1941
    assert {u["id"] for u in s["units"] if u["branch"] == "Waffen-SS"} == set()  # SS-divisjonene er bare kartlagt i 1941
    d = client.get("/api/units/lf4").json()
    assert [x["supported_id"] for x in d["supports"]] == ["hgr-sued", "hgr-don", "hgr-a"]
    types = {t["id"]: t for t in client.get("/api/equipment/types").json()}
    assert types["tiger2"]["url"].startswith("https://") and types["tiger2"]["service_from"] == 1944 and types["is2"]["side"] == "su"
    st = client.get("/api/stats").json()["front_strength"]
    assert any(r["side"] == "lw" and r["category"] == "aircraft" and r["date"] == "1941-06-24" and r["value"] == 3094 for r in st)
    assert any(r["side"] == "su" and r["category"] == "su_air_all" and r["date"] == "1945-01-01" and r["value"] == 22621 for r in st)
    lw44 = {r["category"]: r["value"] for r in st if r["side"] == "lw" and r["date"] == "1944-05-31"}
    assert lw44["aircraft"] == sum(v for k, v in lw44.items() if k.startswith("lw_")) == 2383
    eq = client.get("/api/equipment", params={"date": "1941-06-24"}).json()  # flybeholdning per luftflåte 21.06.1941
    eq = eq["units"]
    assert eq["lf2"]["actual"]["items"]["bf109"] == 358 and eq["lf4"]["actual"]["items"]["cls_lw_kampf"] == 334
    assert any(r["side"] == "de" and r["category"] == "de_panther" and r["date"] == "1945-04-05" and r["value"] == 544 for r in st)


@needs_db
def test_soviet_side(client):
    s = client.get("/api/state", params={"date": "1942-11-23"}).json()
    su = {u["id"]: u for u in s["units"] if u["nation"] == "SU"}
    assert su["su-62a"]["parent"] == "f-se" and su["f-se"]["name_en"] == "Stalingrad Front" and su["f-sw"]["name_en"] == "Don Front"
    assert su["f-se"]["parent"] == "stavka" and su["stavka"]["commander"] == "J. V. Stalin"
    assert su["su-62a"]["commander"] == "Lt.-Gen./Col.-Gen. V. I. Chuikov"
    assert {u["nation"] for u in s["units"]} >= {"DE", "SU"}
    s = client.get("/api/state", params={"date": "1943-07-05"}).json()
    su = {u["id"]: u for u in s["units"] if u["nation"] == "SU"}
    assert su["su-62a"]["name_en"] == "8th Guards Army" and su["su-16a"]["name_en"] == "11th Guards Army"
    assert su["su-16va"]["branch"] == "VVS" and su["su-16va"]["parent"] == "f-sw"
    s = client.get("/api/state", params={"date": "1941-06-22"}).json()
    su = {u["id"]: u for u in s["units"] if u["nation"] == "SU"}
    assert su["su-mc-6"]["parent"] == "su-10a" and su["su-td-4"]["parent"] == "su-mc-6" and su["su-10a"]["parent"] == "f-west"
    assert sum(1 for u in su.values() if u["echelon"] == "division") > 150
    d = client.get("/api/units/su-21a").json()
    assert [n["name_en"] for n in d["names"]] == ["21st Army", "6th Guards Army"]


def test_soviet_dated_subordination_and_corps(client):
    # daterte fronttilknytninger fra valka.cz/Feskov (v0.8)
    d = client.get("/api/units/su-62a").json()
    sup = [(s["f"], s["parent_id"], s["source_id"]) for s in d["superiors"]]
    assert any(p == "f-se" and f == "1942-08-29" for f, p, _ in sup)
    assert any(src == "valka-armies" for _, _, src in sup)
    # 63. armé -> 1. gardearmé -> 3. gardearmé; ny 1. gardearmé fra 4. reservearmé
    assert [n["name_en"] for n in client.get("/api/units/su-63a").json()["names"]] == ["63rd Army", "1st Guards Army", "3rd Guards Army"]
    assert client.get("/api/units/su-1ga").json()["names"][0]["f"] == "1942-12-08"
    # stridsvognkorps: Prokhorovka og Tatsinskaja-raidet
    s = client.get("/api/state", params={"date": "1943-07-12"}).json()
    su = {u["id"]: u for u in s["units"] if u["nation"] == "SU"}
    assert su["su-tk-29"]["parent"] == "su-5gta" and su["su-tk-29"]["echelon"] == "corps" and su["su-tk-29"]["type"] == "armour"
    s = client.get("/api/state", params={"date": "1943-01-05"}).json()
    su = {u["id"]: u for u in s["units"] if u["nation"] == "SU"}
    assert su["su-tk-24"]["name_en"] == "2nd Guards Tank Corps"
    d = client.get("/api/units/su-tk-8").json()
    assert [n["name_en"] for n in d["names"]] == ["8th Tank Corps", "3rd Mechanised Corps", "8th Guards Mechanised Corps"]


def test_event_participants_both_sides(client):
    e = client.get("/api/events/prokhorovka-1943").json()
    sides = {p["side"] for p in e["participants"]}
    assert sides == {"axis", "soviet"}
    su = {p["unit_id"]: p for p in e["participants"] if p["side"] == "soviet"}
    assert su["su-5gta"]["name_en"] == "5th Guards Tank Army" and "su-tk-29" in su
    e = client.get("/api/events/uranus").json()
    su = {p["unit_id"]: p for p in e["participants"] if p["side"] == "soviet"}
    assert su["su-63a"]["name_en"] == "1st Guards Army"   # navnet på slagets første dag
