# Gridded layers

Rain forecast grids, flash flood guidance, elevation and USGS gauge records for forecast events. These are large
public files, so only the fetch script and checksums are in git; the data folders are ignored (`.gitignore`).

| Event | Folder | Rebuild |
|---|---|---|
| Hurricane Isaias, Alabama (`isaias_2026`, decision time 2026-10-09 00:00 UTC) | `isaias_2026/` | `python3 raster-data/fetch_isaias_2026.py` (from `AI-ASSIST-MAP/`) |

## isaias_2026

| Folder | What it is | Units |
|---|---|---|
| `wpc_qpf/` | WPC 6-hour rain forecast (QPF), cycles 18Z Oct 8 and 00Z Oct 9 (the 00Z cycle was posted before 00Z) | mm (kg m-2) |
| `ffg/` | RFC 5 km flash flood guidance mosaic, 12Z and 18Z Oct 8; one band per duration (1, 3, 6, 12, 24 h) | mm |
| `dem/` | USGS 3DEP 1/3 arc-second elevation, 0.1 degree around gauges STXA1 and SARA1 | m NAVD88 |
| `usgs/usgs_site_info.rdb` | USGS site records: gauge datum `alt_va` (feet) and `alt_datum_cd` (NAVD88 or NGVD29) | ft |

Used with `bfe-data/alabama_bfe.geojson` (FEMA cross sections, 100-year water surface in feet NAVD88) and the
event layers in `event-data/isaias_2026/`. The same files, frozen, are the gridded evidence of the lab's
Terminal-Bench-Science task.
