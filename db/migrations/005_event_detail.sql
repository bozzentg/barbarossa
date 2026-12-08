-- 005_event_detail.sql – slaghierarki (operasjon → slag → trefning) og detaljer for drill-down
ALTER TABLE event ADD COLUMN parent_id text REFERENCES event(id) ON DELETE SET NULL;
ALTER TABLE event ADD CONSTRAINT event_parent_not_self CHECK (parent_id IS NULL OR parent_id <> id);
CREATE INDEX event_parent_idx ON event (parent_id);

-- Sjefer per side i et slag
CREATE TABLE event_commander (
    id        bigserial PRIMARY KEY,
    event_id  text NOT NULL REFERENCES event(id) ON DELETE CASCADE,
    side      text NOT NULL CHECK (side IN ('axis', 'soviet')),
    seq       int  NOT NULL,
    name      text NOT NULL,
    role      text,
    role_en   text
);
CREATE INDEX event_commander_event_idx ON event_commander (event_id, side, seq);

-- Styrke og tap, med kilde per tall (tekst fordi kildene oppgir spenn og forbehold)
CREATE TABLE event_figure (
    id        bigserial PRIMARY KEY,
    event_id  text NOT NULL REFERENCES event(id) ON DELETE CASCADE,
    side      text NOT NULL CHECK (side IN ('axis', 'soviet')),
    kind      text NOT NULL CHECK (kind IN ('strength', 'losses')),
    seq       int  NOT NULL,
    body      text NOT NULL,
    body_en   text,
    source_id text REFERENCES source(id)
);
CREATE INDEX event_figure_event_idx ON event_figure (event_id, kind, side, seq);

-- Forløp dag for dag (valgfritt sted)
CREATE TABLE event_chronology (
    id        bigserial PRIMARY KEY,
    event_id  text NOT NULL REFERENCES event(id) ON DELETE CASCADE,
    seq       int  NOT NULL,
    day       date NOT NULL,
    body      text NOT NULL,
    body_en   text,
    lon       double precision CHECK (lon BETWEEN -180 AND 180),
    lat       double precision CHECK (lat BETWEEN -90 AND 90)
);
CREATE INDEX event_chronology_event_idx ON event_chronology (event_id, day);
