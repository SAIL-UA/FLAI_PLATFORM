#!/bin/sh
set -e

# Create the flai_map database
createdb -U "$POSTGRES_USER" flai_map 2>/dev/null || true

# Apply schema (PostGIS extension + flai schema + tables)
psql -U "$POSTGRES_USER" -d flai_map <<'EOSQL'
CREATE EXTENSION IF NOT EXISTS postgis;
CREATE EXTENSION IF NOT EXISTS postgis_raster;
CREATE SCHEMA IF NOT EXISTS flai AUTHORIZATION postgres;
SET search_path = flai, public;

CREATE TYPE unit_precip AS ENUM ('mm', 'in');

CREATE TABLE IF NOT EXISTS flai.TCLStates (
  idState    CHAR(2) PRIMARY KEY,
  State      TEXT NOT NULL,
  geometry   geometry(MultiPolygon, 5070)
);
CREATE INDEX IF NOT EXISTS tclstates_gix ON flai.TCLStates USING GIST (geometry);

CREATE TABLE IF NOT EXISTS flai.TCLCounties (
  fips_county_code CHAR(5) PRIMARY KEY,
  County           TEXT NOT NULL,
  idState          CHAR(2) NOT NULL REFERENCES flai.TCLStates(idState) ON UPDATE CASCADE,
  areaSQMI         NUMERIC,
  geometry         geometry(MultiPolygon, 5070) NOT NULL
);
CREATE INDEX IF NOT EXISTS tclcounties_gix       ON flai.TCLCounties USING GIST (geometry);
CREATE INDEX IF NOT EXISTS tclcounties_state_idx ON flai.TCLCounties(idState);

CREATE TABLE IF NOT EXISTS flai.TCLEventTypes (
  idEventType SMALLSERIAL PRIMARY KEY,
  EventType   TEXT UNIQUE NOT NULL
);
INSERT INTO flai.TCLEventTypes(EventType)
VALUES ('Flash Flood'), ('Flood')
ON CONFLICT (EventType) DO NOTHING;

CREATE TABLE IF NOT EXISTS flai.TBLFloodEvents (
  idFloodEvent      BIGSERIAL PRIMARY KEY,
  idEventType       SMALLINT NOT NULL REFERENCES flai.TCLEventTypes(idEventType) ON UPDATE CASCADE,
  beginDate         DATE NOT NULL,
  fips_county_code  CHAR(5) REFERENCES flai.TCLCounties(fips_county_code) ON UPDATE CASCADE,
  warning_zone      TEXT NOT NULL,
  geometry          geometry(Point, 4326) NOT NULL,
  CHECK (fips_county_code IS NULL OR char_length(fips_county_code) = 5)
);
CREATE INDEX IF NOT EXISTS tblfloodevents_gix       ON flai.TBLFloodEvents USING GIST (geometry);
CREATE INDEX IF NOT EXISTS tblfloodevents_date_idx  ON flai.TBLFloodEvents(beginDate);
CREATE INDEX IF NOT EXISTS tblfloodevents_type_idx  ON flai.TBLFloodEvents(idEventType);

CREATE OR REPLACE FUNCTION flai._set_event_county_from_point()
RETURNS trigger AS $$
BEGIN
  IF NEW.fips_county_code IS NULL THEN
    SELECT c.fips_county_code INTO NEW.fips_county_code
    FROM flai.TCLCounties c
    WHERE ST_Intersects(c.geometry, ST_Transform(NEW.geometry, 5070))
    LIMIT 1;
  END IF;
  RETURN NEW;
END; $$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS trg_set_event_county ON flai.TBLFloodEvents;
CREATE TRIGGER trg_set_event_county
BEFORE INSERT OR UPDATE OF geometry
ON flai.TBLFloodEvents
FOR EACH ROW EXECUTE FUNCTION flai._set_event_county_from_point();

CREATE TABLE IF NOT EXISTS flai.TBLMonthlyPrecipitation (
  fips_county_code       CHAR(5)  NOT NULL REFERENCES flai.TCLCounties(fips_county_code) ON UPDATE CASCADE,
  year                   INTEGER  NOT NULL,
  month                  INTEGER  NOT NULL CHECK (month BETWEEN 1 AND 12),
  totalPrecipitation_mm  NUMERIC  NOT NULL CHECK (totalPrecipitation_mm >= 0),
  totalPrecipitation_in  NUMERIC  GENERATED ALWAYS AS (totalPrecipitation_mm / 25.4) STORED,
  PRIMARY KEY (fips_county_code, year, month)
);

CREATE TABLE IF NOT EXISTS flai.TCLSVIThemes (
  idSVITheme SMALLSERIAL PRIMARY KEY,
  Theme      TEXT UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS flai.TCLSVIVariables (
  idSVIVariable SMALLSERIAL PRIMARY KEY,
  idSVITheme    SMALLINT NOT NULL REFERENCES flai.TCLSVIThemes(idSVITheme) ON UPDATE CASCADE,
  Code          TEXT UNIQUE NOT NULL,
  SVIVariable   TEXT NOT NULL,
  IsCore        BOOLEAN NOT NULL DEFAULT TRUE
);
CREATE UNIQUE INDEX IF NOT EXISTS tclsvivars_code_uidx  ON flai.TCLSVIVariables(Code);
CREATE INDEX        IF NOT EXISTS tclsvivars_theme_idx  ON flai.TCLSVIVariables(idSVITheme);

INSERT INTO flai.TCLSVIThemes(Theme) VALUES
  ('Socioeconomic Status'),
  ('Household Characteristics'),
  ('Racial & Ethnic Minority Status'),
  ('Housing Type & Transportation')
ON CONFLICT (Theme) DO NOTHING;

WITH themes AS (
  SELECT idSVITheme,Theme FROM flai.TCLSVIThemes
)
INSERT INTO flai.TCLSVIVariables(idSVITheme,Code,SVIVariable,IsCore)
SELECT t.idSVITheme, v.code, v.label, TRUE
FROM themes t
JOIN (VALUES
  ('Socioeconomic Status','EPL_POV150_state','Below 150% Poverty'),
  ('Socioeconomic Status','EPL_UNEMP_state','Unemployed'),
  ('Socioeconomic Status','EPL_HBURD_state','Housing Cost Burden'),
  ('Socioeconomic Status','EPL_NOHSDP_state','No High School Diploma'),
  ('Socioeconomic Status','EPL_UNINSUR_state','No Health Insurance'),
  ('Household Characteristics','EPL_AGE65_state','Aged 65 & Older'),
  ('Household Characteristics','EPL_AGE17_state','Aged 17 & Younger'),
  ('Household Characteristics','EPL_DISABL_state','Civilian with a Disability'),
  ('Household Characteristics','EPL_SNGPNT_state','Single-Parent Households'),
  ('Household Characteristics','EPL_LIMENG_state','English Language Proficiency (limited)'),
  ('Racial & Ethnic Minority Status','EPL_MINRTY_state','Minority (all except white, non-Hispanic)'),
  ('Housing Type & Transportation','EPL_MUNIT_state','Multi-Unit Structures (10+)'),
  ('Housing Type & Transportation','EPL_MOBILE_state','Mobile Homes'),
  ('Housing Type & Transportation','EPL_CROWD_state','Crowding (>1 person/room)'),
  ('Housing Type & Transportation','EPL_NOVEH_state','No Vehicle'),
  ('Housing Type & Transportation','EPL_GROUPQ_state','Group Quarters')
) AS v(theme_name, code, label)
  ON t.Theme = v.theme_name
ON CONFLICT (Code) DO NOTHING;

CREATE TABLE IF NOT EXISTS flai.TBLSVI (
  idSVIRecord      BIGSERIAL PRIMARY KEY,
  fips_county_code CHAR(5)  NOT NULL
      REFERENCES flai.TCLCounties(fips_county_code) ON UPDATE CASCADE,
  release_year     INTEGER  NOT NULL,
  idSVITheme       SMALLINT NOT NULL
      REFERENCES flai.TCLSVIThemes(idSVITheme) ON UPDATE CASCADE,
  idSVIVariable    SMALLINT NULL
      REFERENCES flai.TCLSVIVariables(idSVIVariable) ON UPDATE CASCADE,
  overallNational  NUMERIC,
  overallState     NUMERIC,
  SVIValue         NUMERIC
);

CREATE INDEX IF NOT EXISTS tb_svi_fips_year_idx ON flai.TBLSVI (fips_county_code,release_year);
CREATE INDEX IF NOT EXISTS tb_svi_theme_idx     ON flai.TBLSVI (idSVITheme);
CREATE INDEX IF NOT EXISTS tb_svi_var_idx       ON flai.TBLSVI (idSVIVariable);

-- Update schema tables
CREATE TABLE IF NOT EXISTS flai.TBLRiverGauge (
  idRiverGauge     SERIAL PRIMARY KEY,
  siteName         TEXT NOT NULL,
  year             INTEGER NOT NULL,
  gageHeight       NUMERIC,
  gageHeightMax    NUMERIC,
  discharge        NUMERIC,
  geometry         geometry(Point, 4326) NOT NULL
);
CREATE INDEX IF NOT EXISTS tblrivergauge_gix ON flai.TBLRiverGauge USING GIST (geometry);
CREATE INDEX IF NOT EXISTS tblrivergauge_year_idx ON flai.TBLRiverGauge(year);

CREATE TABLE IF NOT EXISTS flai.TBLInfrastructure (
  idInfrastructure SERIAL PRIMARY KEY,
  name             TEXT NOT NULL,
  category         TEXT NOT NULL,
  address          TEXT,
  city             TEXT,
  county           TEXT,
  attributes       JSONB,
  geometry         geometry(Point, 4326) NOT NULL
);
CREATE INDEX IF NOT EXISTS tblinfrastructure_gix ON flai.TBLInfrastructure USING GIST (geometry);
CREATE INDEX IF NOT EXISTS tblinfrastructure_cat_idx ON flai.TBLInfrastructure(category);

CREATE TABLE IF NOT EXISTS flai.TBLLandCover (
  idLandCover      SERIAL PRIMARY KEY,
  name             TEXT,
  classification   JSONB,
  geometry         geometry(MultiPolygon, 4326) NOT NULL
);
CREATE INDEX IF NOT EXISTS tbllandcover_gix ON flai.TBLLandCover USING GIST (geometry);

-- Ontology tables
CREATE TABLE IF NOT EXISTS classes (
    id SERIAL PRIMARY KEY,
    uri TEXT UNIQUE NOT NULL,
    label TEXT,
    comment TEXT
);

CREATE TABLE IF NOT EXISTS properties (
    id SERIAL PRIMARY KEY,
    uri TEXT UNIQUE NOT NULL,
    label TEXT,
    comment TEXT,
    type TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS class_hierarchy (
    subclass_id INT REFERENCES classes(id) ON DELETE CASCADE,
    superclass_id INT REFERENCES classes(id) ON DELETE CASCADE,
    PRIMARY KEY (subclass_id, superclass_id)
);

CREATE TABLE IF NOT EXISTS property_domains (
    property_id INT REFERENCES properties(id) ON DELETE CASCADE,
    domain_class_id INT REFERENCES classes(id) ON DELETE CASCADE,
    PRIMARY KEY (property_id, domain_class_id)
);

CREATE TABLE IF NOT EXISTS property_ranges (
    property_id INT REFERENCES properties(id) ON DELETE CASCADE,
    range_class_id INT REFERENCES classes(id) ON DELETE CASCADE,
    PRIMARY KEY (property_id, range_class_id)
);
EOSQL

echo "flai_map database and schema created successfully."
