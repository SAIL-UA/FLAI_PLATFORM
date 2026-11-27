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

-- ---------------------------------------------------------------- forecast events (added Nov 2026)
-- One row per storm case. Event layers are keyed by event_id, so more cases can be added the same way.
-- Source files and builder: AI-ASSIST-MAP/event-data/<event_id>/ and event-data/build_event_<event_id>.py
CREATE TABLE IF NOT EXISTS flai.TBLEvent (
  event_id       TEXT PRIMARY KEY,
  name           TEXT NOT NULL,
  state          TEXT,
  decision_time  TIMESTAMPTZ NOT NULL,
  window_end     TIMESTAMPTZ NOT NULL,
  note           TEXT
);

-- Official text products (NHC advisories, NWS Flood Watches, hurricane local statements) as issued
CREATE TABLE IF NOT EXISTS flai.TBLEventBulletin (
  idBulletin    BIGSERIAL PRIMARY KEY,
  event_id      TEXT NOT NULL REFERENCES flai.TBLEvent(event_id) ON DELETE CASCADE,
  product_type  TEXT NOT NULL,
  office        TEXT,
  issued        TIMESTAMPTZ NOT NULL,
  source_file   TEXT,
  body          TEXT NOT NULL,
  UNIQUE (event_id, product_type, office, issued)
);
CREATE INDEX IF NOT EXISTS tbleventbulletin_issued_idx ON flai.TBLEventBulletin(event_id, issued);

-- WPC Excessive Rainfall Outlook polygons in effect at the decision time
CREATE TABLE IF NOT EXISTS flai.TBLEventOutlook (
  idOutlook     BIGSERIAL PRIMARY KEY,
  event_id      TEXT NOT NULL REFERENCES flai.TBLEvent(event_id) ON DELETE CASCADE,
  day           SMALLINT NOT NULL,
  category      TEXT NOT NULL,           -- MRGL, SLGT, MDT, HIGH
  issued        TIMESTAMPTZ NOT NULL,    -- when WPC issued it (PRODISS)
  valid_start   TIMESTAMPTZ NOT NULL,    -- period it covers (ISSUE to EXPIRE)
  valid_end     TIMESTAMPTZ NOT NULL,
  geometry      geometry(MultiPolygon, 4326) NOT NULL,
  UNIQUE (event_id, day, category, issued)
);
CREATE INDEX IF NOT EXISTS tbleventoutlook_gix ON flai.TBLEventOutlook USING GIST (geometry);

-- NWS Flood Watches decoded to counties (VTEC event + UGC zones), with the rainfall wording
CREATE TABLE IF NOT EXISTS flai.TBLEventFloodWatch (
  idFloodWatch            BIGSERIAL PRIMARY KEY,
  event_id                TEXT NOT NULL REFERENCES flai.TBLEvent(event_id) ON DELETE CASCADE,
  fips_county_code        CHAR(5) NOT NULL,
  office                  TEXT NOT NULL,
  event_number            INTEGER NOT NULL,
  vtec_action             TEXT,
  start_time              TIMESTAMPTZ,
  end_time                TIMESTAMPTZ,
  product_issued          TIMESTAMPTZ NOT NULL,
  rain_min_in             NUMERIC,
  rain_max_in             NUMERIC,
  rain_local_max_in       NUMERIC,
  in_effect_during_window BOOLEAN NOT NULL,
  UNIQUE (event_id, fips_county_code, office, event_number)
);

-- River forecast points (NWPS) with flood stages and the USGS gauge datum (gauge zero, ft NAVD88)
CREATE TABLE IF NOT EXISTS flai.TBLRiverForecastGauge (
  lid                     TEXT PRIMARY KEY,
  usgs_id                 TEXT,
  nwm_reach_id            TEXT,
  name                    TEXT NOT NULL,
  county                  TEXT,
  wfo                     TEXT,
  action_stage_ft         NUMERIC,
  minor_stage_ft          NUMERIC,
  moderate_stage_ft       NUMERIC,
  major_stage_ft          NUMERIC,
  gauge_datum_ft          NUMERIC,
  gauge_datum_vertical    TEXT,
  gauge_datum_accuracy_ft NUMERIC,
  geometry                geometry(Point, 4326) NOT NULL
);
CREATE INDEX IF NOT EXISTS tblriverforecastgauge_gix ON flai.TBLRiverForecastGauge USING GIST (geometry);

-- Every forecast point of every issuance (event_id is NULL for routine forecasts saved by the map server)
CREATE TABLE IF NOT EXISTS flai.TBLRiverForecast (
  idRiverForecast  BIGSERIAL PRIMARY KEY,
  event_id         TEXT REFERENCES flai.TBLEvent(event_id) ON DELETE CASCADE,
  lid              TEXT NOT NULL REFERENCES flai.TBLRiverForecastGauge(lid) ON UPDATE CASCADE,
  issued           TIMESTAMPTZ NOT NULL,
  valid            TIMESTAMPTZ NOT NULL,
  stage_ft         NUMERIC,
  flow_kcfs        NUMERIC,
  UNIQUE (lid, issued, valid)
);
CREATE INDEX IF NOT EXISTS tblriverforecast_lid_issued_idx ON flai.TBLRiverForecast(lid, issued);

-- ---------------------------------------------------------------- census tracts (added Nov 2026)
-- 2022 tracts with population (ACS 2018-2022) and CDC SVI 2022 ranked within Alabama and nationally
CREATE TABLE IF NOT EXISTS flai.TBLTract (
  geoid             CHAR(11) PRIMARY KEY,
  fips_county_code  CHAR(5) NOT NULL,
  name              TEXT,
  aland_m2          NUMERIC,
  population        INTEGER,
  svi_state         NUMERIC,
  svi_national      NUMERIC,
  svi_themes        JSONB,
  release_year      INTEGER NOT NULL,
  geometry          geometry(MultiPolygon, 4326) NOT NULL
);
CREATE INDEX IF NOT EXISTS tbltract_gix ON flai.TBLTract USING GIST (geometry);
CREATE INDEX IF NOT EXISTS tbltract_county_idx ON flai.TBLTract(fips_county_code);

-- County SVI estimates behind selected indicators (added Nov 2026): ACS 2018-2022 count, 90% margin of error,
-- percent of the indicator's own denominator, its MOE in percentage points, and the national county percentile rank
CREATE TABLE IF NOT EXISTS flai.TBLSVICountyEstimate (
  fips_county_code    CHAR(5) NOT NULL,
  release_year        INTEGER NOT NULL,
  variable            TEXT NOT NULL,      -- HH, NOVEH, DISABL (CDC SVI variable stems)
  estimate            NUMERIC,
  moe                 NUMERIC,
  percent             NUMERIC,
  percent_moe         NUMERIC,
  national_percentile NUMERIC,
  state_percentile    NUMERIC,
  PRIMARY KEY (fips_county_code, release_year, variable)
);

-- County population (2022), from the CDC SVI county file
ALTER TABLE flai.TCLCounties ADD COLUMN IF NOT EXISTS population_2022 INTEGER;

-- ---------------------------------------------------------------- FEMA layers already in the map, now in the database (Nov 2026)
-- 100-year flood hazard zones (floodplain-data/alabama_floodplain_100yr.geojson)
CREATE TABLE IF NOT EXISTS flai.TBLFloodHazardZone (
  idFloodHazardZone BIGSERIAL PRIMARY KEY,
  fld_zone          TEXT NOT NULL,      -- A, AE, AH, AO, VE
  zone_subtype      TEXT,
  sfha              BOOLEAN,
  static_bfe_ft     NUMERIC,
  depth_ft          NUMERIC,
  dfirm_id          TEXT,
  source_citation   TEXT,
  geometry          geometry(MultiPolygon, 4326) NOT NULL
);
CREATE INDEX IF NOT EXISTS tblfloodhazardzone_gix ON flai.TBLFloodHazardZone USING GIST (geometry);

-- FEMA cross sections with the 1%-annual-chance water-surface elevation (bfe-data/alabama_bfe.geojson)
CREATE TABLE IF NOT EXISTS flai.TBLFloodCrossSection (
  idFloodCrossSection BIGSERIAL PRIMARY KEY,
  stream_name         TEXT,
  wsel_ft             NUMERIC,          -- water-surface elevation of the regulatory flood
  streambed_ft        NUMERIC,
  vertical_datum      TEXT,             -- as recorded; mostly NAVD88
  xs_letter           TEXT,
  dfirm_id            TEXT,
  geometry            geometry(MultiLineString, 4326) NOT NULL
);
CREATE INDEX IF NOT EXISTS tblfloodcrosssection_gix ON flai.TBLFloodCrossSection USING GIST (geometry);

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
