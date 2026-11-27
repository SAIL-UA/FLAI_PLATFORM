"""Rebuild FLAI's SVI 2022 layers from CDC/ATSDR's official files (run from AI-ASSIST-MAP/).

    python3 svi-data/build_svi_2022.py

CDC publishes the SVI two ways: ranked within each state ("state" file) and ranked across the whole
country ("US" file). FLAI keeps both. Sources, in svi-data/raw/ (Alabama rows of the official files):
    SVI_2022_Alabama_counties_state.csv  https://svi.cdc.gov/Documents/Data/2022/csv/states_counties/Alabama_county.csv
    SVI_2022_US_counties_AL_rows.csv     Alabama rows of the US county file (SVI_2022_US_county.csv)
    SVI_2022_Alabama_tracts_state.csv    https://svi.cdc.gov/Documents/Data/2022/csv/states/Alabama.csv
    SVI_2022_US_tracts_AL_rows.csv       Alabama rows of https://svi.cdc.gov/Documents/Data/2022/csv/states/SVI_2022_US.csv
and census-data/raw/cb_2022_01_tract_500k.zip (Census cartographic tract boundaries, 2022).

Writes:
  svi-data/alabama_svi_tracts_master.geojson (county layer, name kept for compatibility): same fields and
      geometry as before, with RPL_THEMES_national now taken from the US county file. Fix of Nov 11, 2026:
      the old national column matched CDC for only 16 of 67 counties and was uncorrelated with the state
      ranks (rank correlation 0.04; CDC's own state and national ranks correlate at 0.98). The state columns
      were already correct (67 of 67 match). Adds E_TOTPOP (2022 population, ACS 2018-2022), the national
      theme ranks, and for households (HH), no-vehicle households (NOVEH) and people with a disability (DISABL)
      the estimate E_, margin of error M_, percent EP_, percent MOE MP_ and national county rank EPL_*_national. The same file is written to AI_assistance_map/collected_data_db/ for the database loader.
  census-data/alabama_tracts_2022.geojson: 1,436 tract polygons with population and SVI (state and national).
"""
import csv, io, json, os, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "svi-data", "raw")


def rows(name):
    return {r["FIPS"]: r for r in csv.DictReader(open(os.path.join(RAW, name), encoding="utf-8-sig"))}


def num(x):
    v = float(x)
    return None if v == -999 else v


# ------------------------------------------------------------------ county layer (fix the national column)
c_state, c_us = rows("SVI_2022_Alabama_counties_state.csv"), rows("SVI_2022_US_counties_AL_rows.csv")
path = os.path.join(ROOT, "svi-data", "alabama_svi_tracts_master.geojson")
layer = json.load(open(path))
for f in layer["features"]:
    p = f["properties"]
    s, u = c_state[p["FIPS"]], c_us[p["FIPS"]]
    for k in list(p):
        if k.endswith("_state"):
            p[k] = num(s[k[:-6]])
    p["RPL_THEMES_national"] = num(u["RPL_THEMES"])
    for t in (1, 2, 3, 4):
        p[f"RPL_THEME{t}_national"] = num(u[f"RPL_THEME{t}"])
    p["E_TOTPOP"] = int(s["E_TOTPOP"])
    # counts, shares and their ACS margins of error (90%), plus the national county percentile ranks, from the US file
    for v in ("HH", "NOVEH", "DISABL"):
        for pre in ("E_", "M_") + (("EP_", "MP_") if v != "HH" else ()):
            p[pre + v] = num(u[pre + v])
        if v != "HH":
            p[f"EPL_{v}_national"] = num(u["EPL_" + v])
    p["SVI_RELEASE"] = 2022
    p["SVI_SOURCE"] = "CDC/ATSDR SVI 2022, state (Alabama_county.csv) and US (SVI_2022_US_county.csv) county files"
for out in (path, os.path.join(ROOT, "AI_assistance_map", "collected_data_db", "alabama_svi_tracts_master.geojson")):
    if os.path.isdir(os.path.dirname(out)):
        json.dump(layer, open(out, "w"))

# ------------------------------------------------------------------ tract layer (new)
import shapefile  # pyshp

t_state, t_us = rows("SVI_2022_Alabama_tracts_state.csv"), rows("SVI_2022_US_tracts_AL_rows.csv")
z = zipfile.ZipFile(os.path.join(ROOT, "census-data", "raw", "cb_2022_01_tract_500k.zip"))
stem = [n for n in z.namelist() if n.endswith(".shp")][0][:-4]
r = shapefile.Reader(shp=io.BytesIO(z.read(stem + ".shp")), dbf=io.BytesIO(z.read(stem + ".dbf")))
feats = []
for shp, rec in zip(r.shapes(), r.records()):
    geoid = rec["GEOID"]
    s, u = t_state.get(geoid), t_us.get(geoid)
    props = {"GEOID": geoid, "county_fips": geoid[:5], "NAMELSAD": rec["NAMELSAD"], "ALAND_m2": rec["ALAND"],
             "E_TOTPOP": int(s["E_TOTPOP"]) if s else None,
             "RPL_THEMES_state": num(s["RPL_THEMES"]) if s else None,
             "RPL_THEMES_national": num(u["RPL_THEMES"]) if u else None}
    for t in (1, 2, 3, 4):
        props[f"RPL_THEME{t}_state"] = num(s[f"RPL_THEME{t}"]) if s else None
        props[f"RPL_THEME{t}_national"] = num(u[f"RPL_THEME{t}"]) if u else None
    feats.append({"type": "Feature", "geometry": shp.__geo_interface__, "properties": props})
json.dump({"type": "FeatureCollection", "features": feats}, open(os.path.join(ROOT, "census-data", "alabama_tracts_2022.geojson"), "w"))
print(f"county SVI rebuilt for {len(layer['features'])} counties; {len(feats)} tracts, population {sum(f['properties']['E_TOTPOP'] or 0 for f in feats):,}")
