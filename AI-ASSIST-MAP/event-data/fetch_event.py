"""Fetch the official products for a new forecast event from public archives, as they stood at a decision time.

Usage (from AI-ASSIST-MAP/):
    python3 event-data/fetch_event.py event-data/cases.json <event_id>
    python3 event-data/build_event.py --event <event_id>

cases.json lists each event: id, name, decision_time_utc, window_hours, offices, optional nhc_pil, note.
Writes event-data/<id>/case.json and raw/ in the layout build_event.py reads, plus catalog_raw.csv.
Only products issued at or before the decision time are kept, so the folder cannot leak later information.
Sources: Iowa Environmental Mesonet archives of NWS text products (Flood Watches FFA, flash flood warnings FFW and
statements FFS, flood warnings FLW and statements FLS, latest AFD), WPC outlooks and NWS river forecasts.
Gauge metadata (flood stages) and forecast zones are copied from event-data/reference (static reference data).
Needs `pip install pyshp` for the WPC shapefile; everything else is the standard library.
"""
import csv, datetime as dt, io, json, os, re, shutil, sys, urllib.request, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
IEM = "https://mesonet.agron.iastate.edu"
AL_BBOX = (-88.6, 30.0, -84.8, 35.1)
NOW = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "flai-event-fetch"})
    return urllib.request.urlopen(req, timeout=180).read()


def wmo_time(part, decision):
    m = re.search(r"^[A-Z]{4}\d{2} K[A-Z]{3} (\d{2})(\d{2})(\d{2})", part, re.M)
    if not m:
        return None
    y, mo = decision.year, decision.month
    if int(m.group(1)) > decision.day + 7:
        y, mo = (y, mo - 1) if mo > 1 else (y - 1, 12)
    return dt.datetime(y, mo, int(m.group(1)), int(m.group(2)), int(m.group(3)), tzinfo=dt.timezone.utc)


def afos(pil, decision, latest_only):
    """Text products for one AFOS id issued at or before the decision time."""
    s = (decision - dt.timedelta(days=4)).strftime("%Y-%m-%d")
    e = (decision + dt.timedelta(days=1)).strftime("%Y-%m-%d")
    url = f"{IEM}/cgi-bin/afos/retrieve.py?pil={pil}&sdate={s}&edate={e}&fmt=text&limit=500&order=asc"
    txt = get(url).decode(errors="replace")
    parts = [p for p in re.split(r"\n(?=\d{3}\s*\n[A-Z]{4}\d{2} K[A-Z]{3} \d{6})", "\n" + txt) if p.strip()]
    kept = [(wmo_time(p, decision), p.strip()) for p in parts]
    kept = [(t, p) for t, p in kept if t and t <= decision]
    if latest_only and kept:
        kept = [max(kept)]
    return url, kept


def ero_geojson(decision):
    s = (decision - dt.timedelta(days=3)).strftime("%Y-%m-%dT%H:%MZ")
    e = (decision + dt.timedelta(days=1)).strftime("%Y-%m-%dT%H:%MZ")
    url = f"{IEM}/cgi-bin/request/gis/outlooks.py?type=E&d=1,2,3&sts={s}&ets={e}&geom=geom_layers"
    import shapefile  # pyshp
    z = zipfile.ZipFile(io.BytesIO(get(url)))
    stem = [n[:-4] for n in z.namelist() if n.endswith(".shp")][0]
    r = shapefile.Reader(shp=io.BytesIO(z.read(stem + ".shp")), dbf=io.BytesIO(z.read(stem + ".dbf")),
                         shx=io.BytesIO(z.read(stem + ".shx")))
    feats = []
    for sr in r.shapeRecords():
        p = sr.record.as_dict()
        if not getattr(sr.shape, "points", None):   # empty outlook (no area that day)
            continue
        x0, y0, x1, y1 = sr.shape.bbox
        issued = dt.datetime.strptime(p["PRODISS"], "%Y%m%d%H%M").replace(tzinfo=dt.timezone.utc)
        if issued > decision or x1 < AL_BBOX[0] or x0 > AL_BBOX[2] or y1 < AL_BBOX[1] or y0 > AL_BBOX[3]:
            continue
        feats.append({"type": "Feature", "geometry": sr.shape.__geo_interface__, "properties": p})
    return url, {"type": "FeatureCollection", "features": feats}


def hml(lid, decision):
    s = (decision - dt.timedelta(days=2)).strftime("%Y-%m-%dT%H:%MZ")
    e = (decision + dt.timedelta(days=1)).strftime("%Y-%m-%dT%H:%MZ")
    url = f"{IEM}/cgi-bin/request/hml.py?station={lid}&sts={s}&ets={e}&kind=forecasts&fmt=csv"
    rows = list(csv.DictReader(io.StringIO(get(url).decode())))
    keep = [r for r in rows if r.get("issued[UTC]") and
            dt.datetime.strptime(r["issued[UTC]"], "%Y-%m-%d %H:%M").replace(tzinfo=dt.timezone.utc) <= decision]
    return url, keep


def main(cases_path, eid):
    case = next(c for c in json.load(open(cases_path)) if c["id"] == eid)
    decision = dt.datetime.strptime(case["decision_time_utc"], "%Y-%m-%dT%H:%MZ").replace(tzinfo=dt.timezone.utc)
    ev = os.path.join(HERE, eid)
    raw = os.path.join(ev, "raw")
    for d in ("nws", "nhc", "wpc", "rivers/forecasts"):
        os.makedirs(os.path.join(raw, d), exist_ok=True)
    catalog = []

    def log(rel, org, product, url, issued=""):
        catalog.append({"file": rel, "source_org": org, "product": product, "url": url, "issued_utc": issued,
                        "retrieved_utc": NOW})

    for office in case["offices"]:
        # watches, warnings and statements: every issuance (the as-of layer picks the latest per event); AFD: latest only
        for prefix, latest in (("FFA", False), ("FFW", False), ("FFS", False), ("FLW", False), ("FLS", False), ("AFD", True)):
            url, prods = afos(prefix + office, decision, latest)
            if prods:
                rel = f"nws/{prefix}{office}.txt"
                open(os.path.join(raw, rel), "w").write("\n\n".join(p for _, p in prods) + "\n")
                log(rel, f"NWS WFO {office}", f"{prefix} {office}, {len(prods)} product(s) at or before the decision time",
                    url, max(t for t, _ in prods).strftime("%Y-%m-%dT%H:%MZ"))
        if case.get("nhc_pil"):
            url, prods = afos("HLS" + office, decision, True)
            if prods:
                rel = f"nws/HLS{office}.txt"
                open(os.path.join(raw, rel), "w").write(prods[0][1] + "\n")
                log(rel, f"NWS WFO {office}", "Hurricane Local Statement, latest", url, prods[0][0].strftime("%Y-%m-%dT%H:%MZ"))
    if case.get("nhc_pil"):
        url, prods = afos(case["nhc_pil"], decision, True)
        if prods:
            rel = f"nhc/{case['nhc_pil']}_latest.txt"
            open(os.path.join(raw, rel), "w").write(prods[0][1] + "\n")
            log(rel, "NOAA/NWS National Hurricane Center", "Public advisory, latest", url, prods[0][0].strftime("%Y-%m-%dT%H:%MZ"))

    url, gj = ero_geojson(decision)
    json.dump(gj, open(os.path.join(raw, "wpc", "WPC_ERO_polygons_IEM.geojson"), "w"))
    log("wpc/WPC_ERO_polygons_IEM.geojson", "NOAA/NWS WPC (via IEM)", f"ERO polygons Day 1-3 over Alabama, {len(gj['features'])} issued at or before the decision time", url)

    ref = os.path.join(HERE, "reference")
    for src, dst in (("zones", "nws/zones"), ("gauges", "rivers/gauges")):
        shutil.copytree(os.path.join(ref, src), os.path.join(raw, dst), dirs_exist_ok=True)
    shutil.copy(os.path.join(ref, "usgs_gauge_datums.json"), ev)
    log("rivers/gauges/", "NOAA/NWS NWPS", "Gauge metadata and flood stages, copied from event-data/reference", "event-data/reference/gauges")
    for f in sorted(os.listdir(os.path.join(raw, "rivers", "gauges"))):
        lid = f.split("_")[0]
        url, rows = hml(lid, decision)
        if rows:
            rel = f"rivers/forecasts/{lid}_hml_forecasts.csv"
            with open(os.path.join(raw, rel), "w", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=list(rows[0]))
                w.writeheader()
                w.writerows(rows)
            log(rel, "NOAA/NWS (via IEM HML archive)", f"River forecasts {lid}, {len({r['issued[UTC]'] for r in rows})} issuance(s)", url)

    with open(os.path.join(ev, "catalog_raw.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(catalog[0]))
        w.writeheader()
        w.writerows(catalog)
    json.dump({k: case[k] for k in ("name", "decision_time_utc", "window_hours", "note") if k in case} |
              {"tailwater_as_stage": True}, open(os.path.join(ev, "case.json"), "w"), indent=1)
    print(f"{eid}: {len(catalog)} files")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
