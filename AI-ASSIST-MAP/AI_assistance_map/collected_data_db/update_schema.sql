-- 9) TBLRiverGauge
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

-- 10) TBLInfrastructure
CREATE TABLE IF NOT EXISTS flai.TBLInfrastructure (
  idInfrastructure SERIAL PRIMARY KEY,
  name             TEXT NOT NULL,
  category         TEXT NOT NULL, -- 'Hospital', 'School', etc.
  address          TEXT,
  city             TEXT,
  county           TEXT,
  attributes       JSONB, -- Flexible storage for beds, helipad, etc.
  geometry         geometry(Point, 4326) NOT NULL
);
CREATE INDEX IF NOT EXISTS tblinfrastructure_gix ON flai.TBLInfrastructure USING GIST (geometry);
CREATE INDEX IF NOT EXISTS tblinfrastructure_cat_idx ON flai.TBLInfrastructure(category);

-- 11) TBLLandCover (County-level Statistics)
CREATE TABLE IF NOT EXISTS flai.TBLLandCover (
  idLandCover      SERIAL PRIMARY KEY,
  name             TEXT, -- County Name
  classification   JSONB, -- Store counts/areas for types 11, 21, 22...
  geometry         geometry(MultiPolygon, 4326) NOT NULL
);
CREATE INDEX IF NOT EXISTS tbllandcover_gix ON flai.TBLLandCover USING GIST (geometry);
