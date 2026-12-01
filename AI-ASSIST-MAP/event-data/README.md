# Forecast events

Each folder holds one storm case: the official products as they stood at a fixed decision time, and the FLAI layers built from them. `reference/` holds static data copied into every case: NWS forecast zones, NWPS gauge records with flood stages, and USGS gauge datums. (The Hurricane Isaias 2026 case was removed on 1 Dec 2026: it falls outside the database's 2020-2025 coverage.)

| Event | Decision time | Folder |
|---|---|---|
| Dallas County flash flood warning (Shenglin case 2) | 2024-09-14 03:30 UTC (10:30 p.m. CDT), to warning end 06:15 UTC | `dallas_ffw_2024_09/` |
| Birmingham-area flash flood warning (Shenglin case 3) | 2021-10-07 01:30 UTC (8:30 p.m. CDT), to warning end 03:15 UTC | `birmingham_ffw_2021_10/` |
| Alabama River flood at Selma (Shenglin case 4) | 2020-03-06 11:00 UTC (5 a.m. CST), 96-hour window | `selma_river_2020_03/` |

The nine other cases in `cases.json` and the three above are fetched with `fetch_event.py` and built with
`build_event.py --event <id>`. Since Nov 27, 2026 the fetch also keeps NWS flash flood warnings and
statements (FFW, FFS) and flood warnings and statements (FLW, FLS); the as-of layer (`AI_assistance_map/as_of.py`)
decodes their VTEC and reports each warning's status at the decision time. The 12 bulletins in Shenglin's three
evidence packets are identical to our fetch (ignoring the sequence line); our fetch also has products his packets
leave out, e.g. Flood Advisories in effect at the decision time (FA.Y.0120 Dallas, FA.Y.0191 Jefferson).

## Contents of an event folder

| File | What it is | Database table |
|---|---|---|
| `raw/` | Products as issued: NHC advisory (if any), NWS Flood Watches and hurricane local statements, WPC outlook polygons, NWS river forecasts and gauge records, NWS forecast zones | (source files) |
| `catalog_raw.csv` | Source, URL and issue time of every raw file | |
| `event.json` | Event id, name, decision time, window | `flai.TBLEvent` |
| `ero_outlooks.geojson` | Excessive Rainfall Outlook polygons in effect at the decision time (Days 1 to 3), with issue time and valid period | `flai.TBLEventOutlook` |
| `flood_watches.geojson` | Flood Watches decoded to counties, with times and the rainfall wording | `flai.TBLEventFloodWatch` |
| `bulletins.json` | The text products with issue times | `flai.TBLEventBulletin` |
| `river_gauges.geojson` | Forecast gauges with flood stages and the USGS gauge datum (gauge zero, ft NAVD88) | `flai.TBLRiverForecastGauge` |
| `river_forecasts.csv` | Every forecast point of every issuance | `flai.TBLRiverForecast` |

## Rebuilding

```bash
cd AI-ASSIST-MAP
python3 event-data/fetch_event.py --event <id>
python3 event-data/build_event.py --event <id> --fetch-datums   # --fetch-datums refreshes gauge datums from USGS
```

`populate_db.py` loads every event folder that has an `event.json`. To add a new case, add `raw/` files and a builder for it in the same way.

Related layers added at the same time: `census-data/alabama_tracts_2022.geojson` (tract population and SVI, `flai.TBLTract`), the rebuilt county SVI in `svi-data/` (see `svi-data/build_svi_2022.py`), and database tables for the existing FEMA floodplain and cross-section layers (`flai.TBLFloodHazardZone`, `flai.TBLFloodCrossSection`). The map server now also keeps every river forecast issuance in `AI_assistance_map/results/river-forecast-history/`.
