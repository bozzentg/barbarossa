"""Tilkobling og migrasjoner."""
from __future__ import annotations

import logging
import os
from contextlib import contextmanager
from pathlib import Path

import psycopg
from psycopg.rows import dict_row
from psycopg_pool import ConnectionPool

log = logging.getLogger("barbarossa.db")

DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql://barbarossa:barbarossa@localhost:5432/barbarossa")
MIGRATIONS_DIR = Path(os.environ.get("MIGRATIONS_DIR", Path(__file__).resolve().parents[2] / "db" / "migrations"))

_pool: ConnectionPool | None = None


def pool() -> ConnectionPool:
    global _pool
    if _pool is None:
        _pool = ConnectionPool(DATABASE_URL, min_size=1, max_size=int(os.environ.get("DB_POOL_MAX", "10")),
                               # grense per spørring, så en treg forespørsel ikke binder opp API-et
                               kwargs={"row_factory": dict_row, "options": f"-c statement_timeout={os.environ.get('STATEMENT_TIMEOUT_MS', '15000')}"},
                               open=True)
    return _pool


def close() -> None:
    global _pool
    if _pool is not None:
        _pool.close()
        _pool = None


@contextmanager
def conn():
    with pool().connection() as c:
        yield c


def migrate(url: str | None = None) -> list[str]:
    """Kjør SQL-filer i rekkefølge. Filer merket «-- requires: postgis» hoppes over hvis PostGIS mangler."""
    applied: list[str] = []
    with psycopg.connect(url or DATABASE_URL, autocommit=True) as c:
        # én migrering om gangen: API-et starter flere arbeidere, og CLI-en kan kjøre samtidig
        c.execute("SELECT pg_advisory_lock(19410622)")
        c.execute("CREATE TABLE IF NOT EXISTS schema_migrations (name text PRIMARY KEY, applied_at timestamptz DEFAULT now(), skipped boolean DEFAULT false)")
        done = {r[0] for r in c.execute("SELECT name FROM schema_migrations WHERE NOT skipped")}
        has_postgis = c.execute("SELECT count(*) FROM pg_available_extensions WHERE name='postgis'").fetchone()[0] > 0
        for f in sorted(MIGRATIONS_DIR.glob("*.sql")):
            if f.name in done:
                continue
            sql = f.read_text()
            if "-- requires: postgis" in sql.splitlines()[0] and not has_postgis:
                log.warning("Hopper over %s (PostGIS ikke tilgjengelig)", f.name)
                c.execute("INSERT INTO schema_migrations(name, skipped) VALUES (%s, true) ON CONFLICT (name) DO NOTHING", (f.name,))
                continue
            with c.transaction():
                c.execute(sql)
                c.execute("INSERT INTO schema_migrations(name) VALUES (%s) ON CONFLICT (name) DO UPDATE SET skipped=false, applied_at=now()", (f.name,))
            applied.append(f.name)
            log.info("Migrert: %s", f.name)
    return applied
