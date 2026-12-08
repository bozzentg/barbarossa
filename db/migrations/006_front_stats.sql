-- 006_front_stats.sql – samlet styrke og tap for hele østfronten (statistikkvisningen)
-- Rapporterte tall per dato og kilde. Appen interpolerer mellom datoene og merker det.
CREATE TABLE front_strength (
    id        bigserial PRIMARY KEY,
    day       date NOT NULL,
    side      text NOT NULL CHECK (side IN ('de', 'axis_allies', 'axis', 'su')),
    category  text NOT NULL CHECK (category IN ('personnel', 'tanks', 'guns', 'aircraft')),
    value     integer NOT NULL CHECK (value >= 0),
    approx    boolean NOT NULL DEFAULT false,
    source_id text NOT NULL REFERENCES source(id),
    note      text,
    note_en   text,
    UNIQUE (day, side, category, source_id)
);
CREATE INDEX front_strength_series_idx ON front_strength (category, side, day);

-- Tap per periode (kvartal, år). kind: irrecoverable = falne, savnede og fanget; wounded_sick; dead
CREATE TABLE front_losses (
    id        bigserial PRIMARY KEY,
    period    daterange NOT NULL,
    side      text NOT NULL CHECK (side IN ('de', 'su')),
    kind      text NOT NULL CHECK (kind IN ('irrecoverable', 'wounded_sick', 'dead')),
    value     integer NOT NULL CHECK (value >= 0),
    approx    boolean NOT NULL DEFAULT false,
    source_id text NOT NULL REFERENCES source(id),
    note      text,
    note_en   text,
    EXCLUDE USING gist (side WITH =, kind WITH =, period WITH &&)
);
