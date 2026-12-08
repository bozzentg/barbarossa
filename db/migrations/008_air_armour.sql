-- 008_air_armour.sql – flyvåpen, pansertall per type og våpenkatalog (v0.6)

-- Statistikken får flere serier: Luftwaffe i øst («lw») og fordeling per type/klasse/rolle.
-- Kategoriene kontrolleres i byggeskriptet (data/build/arsenal.py: STAT_CATEGORIES).
ALTER TABLE front_strength DROP CONSTRAINT IF EXISTS front_strength_side_check;
ALTER TABLE front_strength DROP CONSTRAINT IF EXISTS front_strength_category_check;
ALTER TABLE front_strength ADD CONSTRAINT front_strength_side_check CHECK (side IN ('de', 'axis_allies', 'axis', 'su', 'lw'));

-- Våpenkatalog: side, år i tjeneste og lenke til en artikkel om våpenet
ALTER TABLE equipment_type ADD COLUMN IF NOT EXISTS side text NOT NULL DEFAULT 'de' CHECK (side IN ('de', 'su'));
ALTER TABLE equipment_type ADD COLUMN IF NOT EXISTS service_from smallint CHECK (service_from BETWEEN 1880 AND 1945);
ALTER TABLE equipment_type ADD COLUMN IF NOT EXISTS url text CHECK (url IS NULL OR url ~ '^https?://');

-- Hvilken armégruppe en luftflåte støttet (brukes til skjematisk plassering på kartet)
CREATE TABLE IF NOT EXISTS air_support (
    id           bigserial PRIMARY KEY,
    unit_id      text NOT NULL REFERENCES unit (id) ON DELETE CASCADE,
    supported_id text NOT NULL REFERENCES unit (id) ON DELETE CASCADE,
    valid        daterange NOT NULL,
    source_id    text REFERENCES source (id),
    EXCLUDE USING gist (unit_id WITH =, valid WITH &&)
);
