-- 003_equipment.sql – våpen og materiell
-- Skiller strengt mellom FAKTISK beholdning (strength_report, basis='actual')
-- og AUTORISERT/TYPISK oppsett (establishment + unit_establishment).

CREATE TABLE equipment_type (
    id           text PRIMARY KEY,
    category     text NOT NULL,          -- stridsvogn, artilleri, panservern, kjøretøy, hester, personell …
    name         text NOT NULL,
    name_de      text,
    caliber_mm   numeric,
    description  text,
    sort         integer NOT NULL DEFAULT 100
);

-- Krigsorganisasjon (KStN) eller typisk oppsett for en divisjonstype
CREATE TABLE establishment (
    id         text PRIMARY KEY,
    name       text NOT NULL,
    unit_kind  text,
    valid      daterange NOT NULL,
    basis      text NOT NULL CHECK (basis IN ('authorized', 'typical')),
    source_id  text REFERENCES source (id),
    note       text
);

CREATE TABLE establishment_item (
    establishment_id  text NOT NULL REFERENCES establishment (id) ON DELETE CASCADE,
    equipment_id      text NOT NULL REFERENCES equipment_type (id),
    quantity          integer NOT NULL CHECK (quantity >= 0),
    note              text,
    PRIMARY KEY (establishment_id, equipment_id)
);

-- Hvilket oppsett en avdeling fulgte, med avdelingsvise avvik
CREATE TABLE unit_establishment (
    id                bigserial PRIMARY KEY,
    unit_id           text NOT NULL REFERENCES unit (id) ON DELETE CASCADE,
    establishment_id  text NOT NULL REFERENCES establishment (id),
    valid             daterange NOT NULL,
    confidence        text NOT NULL DEFAULT 'medium',
    overrides         jsonb NOT NULL DEFAULT '{}',   -- {"lmg": 441, "pak38": 0}
    note              text,
    EXCLUDE USING gist (unit_id WITH =, valid WITH &&)
);

-- Faktisk beholdning på en dato (f.eks. fra Zustandsberichte)
CREATE TABLE strength_report (
    id          bigserial PRIMARY KEY,
    unit_id     text NOT NULL REFERENCES unit (id) ON DELETE CASCADE,
    day         date NOT NULL,
    basis       text NOT NULL DEFAULT 'actual' CHECK (basis IN ('actual')),
    source_id   text REFERENCES source (id),
    confidence  text NOT NULL DEFAULT 'medium',
    note        text,
    UNIQUE (unit_id, day, source_id)
);
CREATE INDEX strength_report_unit_day_idx ON strength_report (unit_id, day);

CREATE TABLE strength_item (
    report_id     bigint NOT NULL REFERENCES strength_report (id) ON DELETE CASCADE,
    equipment_id  text NOT NULL REFERENCES equipment_type (id),
    quantity      integer NOT NULL CHECK (quantity >= 0),
    operational   integer,
    note          text,
    PRIMARY KEY (report_id, equipment_id)
);
