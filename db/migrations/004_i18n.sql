-- 004_i18n.sql – engelske tekstfelt (engelsk er standardspråk i appen; norsk ligger i de opprinnelige feltene)
ALTER TABLE unit              ADD COLUMN fate_en text, ADD COLUMN description_en text;
ALTER TABLE unit_name         ADD COLUMN name_en text, ADD COLUMN short_en text;
ALTER TABLE event             ADD COLUMN name_en text, ADD COLUMN summary_en text, ADD COLUMN description_en text,
                              ADD COLUMN outcome_en text, ADD COLUMN losses_en text, ADD COLUMN opponent_en text, ADD COLUMN theatre_en text;
ALTER TABLE event_phase       ADD COLUMN title_en text, ADD COLUMN body_en text;
ALTER TABLE source            ADD COLUMN title_en text, ADD COLUMN note_en text;
ALTER TABLE city              ADD COLUMN name_en text;
ALTER TABLE frontline         ADD COLUMN note_en text;
ALTER TABLE equipment_type    ADD COLUMN name_en text, ADD COLUMN description_en text;
ALTER TABLE establishment     ADD COLUMN name_en text, ADD COLUMN note_en text;
ALTER TABLE establishment_item ADD COLUMN note_en text;
ALTER TABLE unit_establishment ADD COLUMN note_en text;
ALTER TABLE strength_report   ADD COLUMN note_en text;
ALTER TABLE strength_item     ADD COLUMN note_en text;
