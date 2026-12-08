-- Kontrollerte områder per nøkkeldato for frontlinjen: lommer, brohoder og halvøyer
-- [{"side": "axis"|"su", "coords": [[lon,lat], ...], "name": "...", "name_en": "...", "from"?: "YYYY-MM-DD", "until"?: "YYYY-MM-DD"}]
ALTER TABLE frontline ADD COLUMN IF NOT EXISTS areas jsonb NOT NULL DEFAULT '[]'::jsonb;
