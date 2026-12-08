-- requires: postgis
-- 002_postgis.sql – romlige kolonner, indekser og GIS-visninger (for QGIS m.fl.)

CREATE EXTENSION IF NOT EXISTS postgis;

ALTER TABLE position
    ADD COLUMN geom geometry(Point, 4326)
    GENERATED ALWAYS AS (ST_SetSRID(ST_MakePoint(lon, lat), 4326)) STORED;
CREATE INDEX position_geom_idx ON position USING gist (geom);

ALTER TABLE event
    ADD COLUMN geom geometry(Point, 4326)
    GENERATED ALWAYS AS (CASE WHEN lon IS NULL OR lat IS NULL THEN NULL
                              ELSE ST_SetSRID(ST_MakePoint(lon, lat), 4326) END) STORED;
CREATE INDEX event_geom_idx ON event USING gist (geom);

ALTER TABLE city
    ADD COLUMN geom geometry(Point, 4326)
    GENERATED ALWAYS AS (ST_SetSRID(ST_MakePoint(lon, lat), 4326)) STORED;

-- Frontlinjer som MultiLineString
CREATE VIEW gis_frontline AS
SELECT f.id, f.day, f.precision, f.note,
       ST_SetSRID(ST_GeomFromGeoJSON(json_build_object('type', 'MultiLineString', 'coordinates', f.segments)::text), 4326) AS geom
FROM frontline f;

-- Piler fra hendelsesfaser (én rad per pil)
CREATE VIEW gis_event_arrow AS
SELECT p.event_id, p.seq, p.day, p.title, a ->> 'side' AS side,
       ST_SetSRID(ST_GeomFromGeoJSON(json_build_object('type', 'LineString', 'coordinates', a -> 'coords')::text), 4326) AS geom
FROM event_phase p, jsonb_array_elements(p.arrows) a;

-- Områder (lommer/beleiringer) fra hendelsesfaser
CREATE VIEW gis_event_area AS
SELECT p.event_id, p.seq, p.day, p.title, a ->> 'kind' AS kind,
       ST_SetSRID(ST_GeomFromGeoJSON(json_build_object('type', 'Polygon', 'coordinates', json_build_array(a -> 'coords'))::text), 4326) AS geom
FROM event_phase p, jsonb_array_elements(p.areas) a;

-- Kjente posisjoner med enhetsnavn gyldig på dagen
CREATE VIEW gis_unit_position AS
SELECT p.id, p.unit_id, p.day, p.status, p.precision, u.echelon, u.unit_type, u.nation,
       n.name, n.short_name, p.geom
FROM position p
JOIN unit u ON u.id = p.unit_id
LEFT JOIN unit_name n ON n.unit_id = p.unit_id AND n.valid @> p.day;
