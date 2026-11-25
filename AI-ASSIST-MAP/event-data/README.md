# Forecast events

Each folder holds one storm case: the official products as they stood at a fixed decision time, and the FLAI layers built from them. The same raw files are the evidence archive of the lab's Terminal-Bench-Science task, so the task and FLAI answer from the same data.

| Event | Decision time | Folder |
|---|---|---|
| Hurricane Isaias rainfall flooding, Alabama | 2026-10-09 00:00 UTC (7 p.m. CDT Thursday, October 8), 48-hour window | `isaias_2026/` |

## Contents of an event folder

| File | What it is | Database table |
|---|---|---|
| `raw/` | Products as issued: NHC advisory, NWS Flood Watches and hurricane local statements, WPC outlook polygons, NWS river forecasts and gauge records, NWS forecast zones | (source files) |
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
python3 event-data/build_event_isaias_2026.py --fetch-datums   # --fetch-datums refreshes gauge datums from USGS
```

`populate_db.py` loads every event folder that has an `event.json`. To add a new case, add `raw/` files and a builder for it in the same way.

Related layers added at the same time: `census-data/alabama_tracts_2022.geojson` (tract population and SVI, `flai.TBLTract`), the rebuilt county SVI in `svi-data/` (see `svi-data/build_svi_2022.py`), and database tables for the existing FEMA floodplain and cross-section layers (`flai.TBLFloodHazardZone`, `flai.TBLFloodCrossSection`). The map server now also keeps every river forecast issuance in `AI_assistance_map/results/river-forecast-history/`.
