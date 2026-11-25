"""Fetch FLAI's gridded layers for the Hurricane Isaias event (isaias_2026) and check them against checksums.
Run from AI-ASSIST-MAP/:   python3 raster-data/fetch_isaias_2026.py

The files are large and come from public archives, so they are kept out of git (raster-data/.gitignore);
this script and checksums_isaias_2026.sha256 rebuild exactly the same files. The Terminal-Bench-Science task
ships a frozen copy of the same files.

Layers (all as issued at or before the decision time, 2026-10-09 00:00 UTC):
  wpc_qpf/  WPC 6-hour rain forecast (QPF), GRIB1, 2.5 km grid. Cycle 2026100900 (posted 21:56 to 22:34 UTC on
            Oct 8, so in effect at the decision time) and cycle 2026100818. Source: Iowa Environmental Mesonet.
  ffg/      RFC 5 km flash flood guidance mosaic, GRIB2 (bands: 1, 3, 6, 12, 24 hours), 12Z and 18Z Oct 8.
  dem/      USGS 3DEP 1/3 arc-second elevation (metres NAVD88), a 0.1 degree window around each moderate-flood
            gauge (STXA1 Styx River near Elsanor, SARA1 Bayou Sara at Saraland), values unchanged.
  usgs/     USGS site records of the forecast gauges: gauge datum (alt_va, feet) and its vertical datum.
The FEMA cross sections used with these are the existing layer bfe-data/alabama_bfe.geojson.

Needs: rasterio (for the DEM windows).
"""
import hashlib, json, os, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "isaias_2026")
IEM = "https://mesonet.agron.iastate.edu/archive/data"
TNM = "https://prd-tnm.s3.amazonaws.com/StagedProducts/Elevation/13/TIFF/current"
GAUGES = {"STXA1": ("n31w088", 30.605555555556, -87.547222222222), "SARA1": ("n31w089", 30.824999, -88.0699)}
USGS_SITES = ("02361000,02362000,02363000,02364000,02375000,02377570,02378500,02419988,02421000,02421350,02423425,"
              "02424000,02424590,02425000,02427506,02428401,02444161,02447026,02456500,02465005,02466030,02467000,"
              "02467500,02469761,02470050,02470630,02470805,03574500,03575100,03575500,03577150,03586500")


def get(url, rel):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path):
        with urllib.request.urlopen(url, timeout=120) as r:
            open(path, "wb").write(r.read())


for cyc, hours in (("2026100818", range(6, 55, 6)), ("2026100900", range(6, 49, 6))):
    for h in hours:
        get(f"{IEM}/{cyc[:4]}/{cyc[4:6]}/{cyc[6:8]}/model/wpc/p06m_{cyc}f{h:03d}.grb", f"wpc_qpf/p06m_{cyc}f{h:03d}.grb")
for cyc in ("2026100812", "2026100818"):
    get(f"{IEM}/{cyc[:4]}/{cyc[4:6]}/{cyc[6:8]}/model/ffg/5kmffg_{cyc}.grib2", f"ffg/5kmffg_{cyc}.grib2")
get("https://waterservices.usgs.gov/nwis/site/?format=rdb&siteOutput=expanded&sites=" + USGS_SITES, "usgs/usgs_site_info.rdb")

import rasterio
from rasterio.windows import from_bounds
for lid, (tile, lat, lon) in GAUGES.items():
    rel = f"dem/USGS_13_{lid}_clip.tif"
    path = os.path.join(OUT, rel)
    if os.path.exists(path):
        continue
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with rasterio.open(f"/vsicurl/{TNM}/{tile}/USGS_13_{tile}.tif") as r:
        w = from_bounds(lon - 0.05, lat - 0.05, lon + 0.05, lat + 0.05, r.transform).round_offsets().round_lengths()
        a = r.read(1, window=w)
        prof = r.profile
        prof.update(width=a.shape[1], height=a.shape[0], transform=r.window_transform(w), compress="deflate", tiled=False)
        for k in ("blockxsize", "blockysize"):
            prof.pop(k, None)
    with rasterio.open(path, "w", **prof) as o:
        o.write(a, 1)

# Check every file. The USGS site file is a live service, so a mismatch there means USGS updated a record.
# Elevation windows are checked by their pixel values and grid ("pixels:" lines), because GDAL versions and file
# copies can change a GeoTIFF's header bytes without changing a single value.
import numpy as np


def pixel_digest(path):
    with rasterio.open(path) as r:
        a = r.read(1)
        h = hashlib.sha256(np.ascontiguousarray(a).tobytes())
        h.update(repr((str(a.dtype), a.shape, tuple(r.transform)[:6], r.crs.to_epsg())).encode())
        return h.hexdigest()


bad = []
for line in open(os.path.join(HERE, "checksums_isaias_2026.sha256")):
    digest, rel = line.split()
    if rel.startswith("pixels:"):
        rel = rel[len("pixels:"):]
        got = pixel_digest(os.path.join(OUT, rel))
    else:
        got = hashlib.sha256(open(os.path.join(OUT, rel), "rb").read()).hexdigest()
    if got != digest:
        bad.append(rel)
print("all files match their checksums" if not bad else f"checksum mismatch: {bad}")
sys.exit(1 if [b for b in bad if not b.startswith("usgs/")] else 0)
