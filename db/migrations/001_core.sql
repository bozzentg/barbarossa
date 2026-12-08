-- 001_core.sql – kjerneskjema (ren PostgreSQL ≥ 13, ingen PostGIS-krav)
-- Tidsmodell: alle gyldighetsperioder er halvåpne daterange [fra, til).

CREATE EXTENSION IF NOT EXISTS btree_gist;

CREATE TABLE source (
    id          text PRIMARY KEY,
    kind        text NOT NULL CHECK (kind IN ('archive', 'book', 'web', 'dataset', 'reference')),
    role        text NOT NULL CHECK (role IN ('used', 'pointer', 'reference')),
    title       text NOT NULL,
    archive     text,
    signature   text,
    url         text,
    note        text
);

-- En enhet = én stab/avdeling med kontinuitet (navn kan skifte over tid).
CREATE TABLE unit (
    id           text PRIMARY KEY,
    nation       text NOT NULL DEFAULT 'DE',
    branch       text,
    echelon      text NOT NULL CHECK (echelon IN ('command', 'army_group', 'army', 'corps', 'division', 'brigade',
                                                  'regiment', 'battalion', 'company', 'platoon', 'squad')),
    unit_type    text NOT NULL,
    archive_ref  text,
    description  text,
    fate         text,
    confidence   text NOT NULL DEFAULT 'high' CHECK (confidence IN ('high', 'medium', 'low', 'template')),
    is_template  boolean NOT NULL DEFAULT false,
    sidc         text,
    updated_at   timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX unit_echelon_idx ON unit (echelon);

-- Navn og aktive perioder. Enheten vises bare på datoer der den har et gyldig navn.
CREATE TABLE unit_name (
    id          bigserial PRIMARY KEY,
    unit_id     text NOT NULL REFERENCES unit (id) ON DELETE CASCADE,
    valid       daterange NOT NULL,
    name        text NOT NULL,
    short_name  text,
    EXCLUDE USING gist (unit_id WITH =, valid WITH &&)
);
CREATE INDEX unit_name_valid_idx ON unit_name USING gist (valid);
CREATE INDEX unit_name_lower_idx ON unit_name (lower(name));

CREATE TABLE unit_commander (
    id         bigserial PRIMARY KEY,
    unit_id    text NOT NULL REFERENCES unit (id) ON DELETE CASCADE,
    valid      daterange NOT NULL,
    name       text NOT NULL,
    source_id  text REFERENCES source (id)
);
CREATE INDEX unit_commander_unit_idx ON unit_commander (unit_id);

-- Tidsavhengig kommandostruktur: én overordnet per enhet per dag.
CREATE TABLE subordination (
    id          bigserial PRIMARY KEY,
    unit_id     text NOT NULL REFERENCES unit (id) ON DELETE CASCADE,
    parent_id   text NOT NULL REFERENCES unit (id) ON DELETE CASCADE,
    valid       daterange NOT NULL,
    kind        text NOT NULL DEFAULT 'organic',
    confidence  text NOT NULL DEFAULT 'high',
    source_id   text REFERENCES source (id),
    note        text,
    CHECK (unit_id <> parent_id),
    EXCLUDE USING gist (unit_id WITH =, valid WITH &&)
);
CREATE INDEX subordination_parent_idx ON subordination (parent_id);
CREATE INDEX subordination_valid_idx ON subordination USING gist (valid);

CREATE TABLE unit_source (
    unit_id    text NOT NULL REFERENCES unit (id) ON DELETE CASCADE,
    source_id  text NOT NULL REFERENCES source (id) ON DELETE CASCADE,
    PRIMARY KEY (unit_id, source_id)
);

-- Kjente posisjoner (glisne). API-et interpolerer dag for dag mellom dem.
CREATE TABLE position (
    id         bigserial PRIMARY KEY,
    unit_id    text NOT NULL REFERENCES unit (id) ON DELETE CASCADE,
    day        date NOT NULL,
    lon        double precision NOT NULL CHECK (lon BETWEEN -180 AND 180),
    lat        double precision NOT NULL CHECK (lat BETWEEN -90 AND 90),
    status     text NOT NULL DEFAULT 'defend'
               CHECK (status IN ('attack', 'defend', 'retreat', 'encircled', 'destroyed', 'reserve')),
    precision  text NOT NULL DEFAULT 'schematic' CHECK (precision IN ('exact', 'approx', 'schematic')),
    hold_days  integer,
    source_id  text REFERENCES source (id),
    note       text,
    UNIQUE (unit_id, day)
);
CREATE INDEX position_unit_day_idx ON position (unit_id, day);

CREATE TABLE event (
    id           text PRIMARY KEY,
    kind         text NOT NULL,
    importance   smallint NOT NULL DEFAULT 2 CHECK (importance BETWEEN 1 AND 3),
    theatre      text,
    name_no      text NOT NULL,
    name_de      text,
    name_ru      text,
    start_day    date NOT NULL,
    end_day      date NOT NULL,
    lon          double precision,
    lat          double precision,
    summary      text,
    description  text,
    outcome      text,
    losses       text,
    opponent     text,
    CHECK (start_day <= end_day)
);
CREATE INDEX event_period_idx ON event USING gist (daterange(start_day, end_day, '[]'));

CREATE TABLE event_participant (
    event_id  text NOT NULL REFERENCES event (id) ON DELETE CASCADE,
    unit_id   text NOT NULL REFERENCES unit (id) ON DELETE CASCADE,
    side      text NOT NULL DEFAULT 'axis',
    role      text,
    PRIMARY KEY (event_id, unit_id)
);
CREATE INDEX event_participant_unit_idx ON event_participant (unit_id);

-- Faser med skjematiske piler (LineString-koordinater) og områder (Polygon-koordinater) som GeoJSON-lister.
CREATE TABLE event_phase (
    id        bigserial PRIMARY KEY,
    event_id  text NOT NULL REFERENCES event (id) ON DELETE CASCADE,
    seq       integer NOT NULL,
    day       date NOT NULL,
    title     text NOT NULL,
    body      text,
    arrows    jsonb NOT NULL DEFAULT '[]',
    areas     jsonb NOT NULL DEFAULT '[]',
    UNIQUE (event_id, seq)
);

CREATE TABLE event_source (
    event_id   text NOT NULL REFERENCES event (id) ON DELETE CASCADE,
    source_id  text NOT NULL REFERENCES source (id) ON DELETE CASCADE,
    PRIMARY KEY (event_id, source_id)
);

CREATE TABLE frontline (
    id         bigserial PRIMARY KEY,
    day        date NOT NULL UNIQUE,
    segments   jsonb NOT NULL,           -- [[ [lon,lat], ... ], ...]
    precision  text NOT NULL DEFAULT 'schematic',
    note       text,
    source_id  text REFERENCES source (id)
);

CREATE TABLE city (
    id    bigserial PRIMARY KEY,
    name  text NOT NULL,
    alt   text,
    lon   double precision NOT NULL,
    lat   double precision NOT NULL,
    rank  smallint NOT NULL DEFAULT 3
);

CREATE TABLE dataset_meta (
    key    text PRIMARY KEY,
    value  jsonb NOT NULL
);

-- Logg over importkjøringer (sporbarhet)
CREATE TABLE ingest_run (
    id           bigserial PRIMARY KEY,
    kind         text NOT NULL,
    origin       text,
    started_at   timestamptz NOT NULL DEFAULT now(),
    finished_at  timestamptz,
    rows         integer,
    status       text NOT NULL DEFAULT 'running',
    log          text
);
