"""Build the FLAI event layers for Hurricane Isaias (event id: isaias_2026) from the official products as issued.

Usage (from AI-ASSIST-MAP/):
    python3 event-data/build_event_isaias_2026.py [--fetch-datums]

Inputs (all in event-data/isaias_2026/raw/, copied unchanged from the public archives listed in
event-data/isaias_2026/catalog.csv):
    nhc/   NHC public advisory 9A
    nws/   NWS Flood Watches (FFA) and hurricane local statements (HLS) for Mobile, Tallahassee,
           Birmingham and Huntsville; nws/zones/forecast_zones_AL.json to decode watch zones
    wpc/   WPC Excessive Rainfall Outlook polygons (Days 1 to 3)
    rivers/forecasts/  NWS river forecasts (HML), every issuance up to the decision time
    rivers/gauges/     NWPS gauge records with flood stages

Outputs (event-data/isaias_2026/):
    event.json                 event id, name, decision time, forecast window, layer list
    ero_outlooks.geojson       outlook polygons in effect at the decision time, with issue and valid times
    flood_watches.geojson      one county polygon per watch (office, event number, start, end, issue time,
                               rainfall wording and amounts from the product)
    bulletins.json             NHC and NWS text products with issue times (for retrieval and citation)
    river_gauges.geojson       forecast gauges with flood stages and, with --fetch-datums, the USGS gauge
                               datum (gauge zero in feet NAVD88), needed to turn stage into water elevation
    river_forecasts.csv        every forecast point of every issuance, duplicates removed

Times are UTC. Everything is computed from the raw files; nothing is typed in by hand.
The same raw files are the evidence archive of the Terminal-Bench-Science task built on FLAI.
"""
import csv, datetime as dt, glob, json, os, re, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
MAP_ROOT = os.path.dirname(HERE)
# --event <id> builds event-data/<id>/ from its case.json (written by fetch_event.py); default is Isaias.
EVENT_ID = sys.argv[sys.argv.index("--event") + 1] if "--event" in sys.argv else "isaias_2026"
EV = os.path.join(HERE, EVENT_ID)
RAW = os.path.join(EV, "raw")
CASE = json.load(open(os.path.join(EV, "case.json"))) if os.path.exists(os.path.join(EV, "case.json")) else {
    "name": "Hurricane Isaias rainfall flooding, Alabama", "decision_time_utc": "2026-10-09T00:00Z", "window_hours": 48,
    "note": "Products issued at or before the decision time: the forecast picture at 7 p.m. CDT Thursday, October 8, 2026."}
DECISION = dt.datetime.strptime(CASE["decision_time_utc"], "%Y-%m-%dT%H:%MZ").replace(tzinfo=dt.timezone.utc)
WINDOW_END = DECISION + dt.timedelta(hours=CASE["window_hours"])
# lock-and-dam gauges report "Tailwater"; flood stages there refer to it. Isaias (Terminal-Bench evidence) keeps Stage only.
STAGE_NAMES = ("Stage", "Tailwater") if CASE.get("tailwater_as_stage") else ("Stage",)
CATS = ["NONE", "MRGL", "SLGT", "MDT", "HIGH"]


def iso(t):
    return t.strftime("%Y-%m-%dT%H:%MZ") if t else None


def utc(s, fmt):
    return dt.datetime.strptime(s, fmt).replace(tzinfo=dt.timezone.utc)


def write_geojson(path, feats):
    json.dump({"type": "FeatureCollection", "features": feats}, open(path, "w"))


# ------------------------------------------------------------------ counties (FLAI's own county layer)
counties = {f["properties"]["FIPS"]: f for f in json.load(open(os.path.join(MAP_ROOT, "alabama_county_boundaries.geojson")))["features"]}
county_by_name = {f["properties"]["COUNTY"].replace(" County", ""): fips for fips, f in counties.items()}

# ------------------------------------------------------------------ outlooks in effect at the decision time
ero = json.load(open(os.path.join(RAW, "wpc", "WPC_ERO_polygons_IEM.geojson")))["features"]
outlooks = []
for day in (1, 2, 3):
    fs = [f for f in ero if f["properties"]["DAY"] == day and utc(f["properties"]["PRODISS"], "%Y%m%d%H%M") <= DECISION]
    if not fs:                  # no outlook area for that day (a quiet case)
        continue
    latest = max(f["properties"]["PRODISS"] for f in fs)
    for f in fs:
        p = f["properties"]
        if p["PRODISS"] != latest:
            continue
        outlooks.append({"type": "Feature", "geometry": f["geometry"], "properties": {
            "event_id": EVENT_ID, "day": day, "category": p["THRESHOLD"],
            "issued_utc": iso(utc(p["PRODISS"], "%Y%m%d%H%M")), "valid_start_utc": iso(utc(p["ISSUE"], "%Y%m%d%H%M")),
            "valid_end_utc": iso(utc(p["EXPIRE"], "%Y%m%d%H%M")), "source": "WPC Excessive Rainfall Outlook"}})

# a Day 3 issued yesterday and today's Day 2 can cover the same valid period; the newer one replaces it
newest = {}
for o in outlooks:
    v = o["properties"]["valid_start_utc"]
    newest[v] = max(newest.get(v, ""), o["properties"]["issued_utc"])
outlooks = [o for o in outlooks if o["properties"]["issued_utc"] == newest[o["properties"]["valid_start_utc"]]]

# ------------------------------------------------------------------ NWS text products
def products(path):
    """Split a concatenated AFOS file into (issue time from the WMO heading, text)."""
    txt = open(path, errors="replace").read()
    out = []
    for part in re.split(r"\n(?=\d{3}\s*\n[A-Z]{4}\d{2} K[A-Z]{3} \d{6})", "\n" + txt):
        m = re.search(r"^[A-Z]{4}\d{2} K[A-Z]{3} (\d{2})(\d{2})(\d{2})", part, re.M)
        if m:   # the WMO heading has day-of-month only; products are fetched within days of the decision time
            y, mo = DECISION.year, DECISION.month
            if int(m.group(1)) > DECISION.day + 7:
                y, mo = (y, mo - 1) if mo > 1 else (y - 1, 12)
            out.append((dt.datetime(y, mo, int(m.group(1)), int(m.group(2)), int(m.group(3)), tzinfo=dt.timezone.utc), part.strip()))
    return out


def expand_ugc(line):
    zones, prefix = [], None
    for tok in line.strip().rstrip("-").split("-"):
        if re.fullmatch(r"\d{6}", tok):
            continue
        m = re.fullmatch(r"([A-Z]{2}[CZ])?(\d{3})(?:>(\d{3}))?", tok)
        if not m:
            continue
        prefix = m.group(1) or prefix
        a, b = int(m.group(2)), int(m.group(3) or m.group(2))
        zones += [f"{prefix}{n:03d}" for n in range(a, b + 1)]
    return zones


def vtec_time(s):
    return None if s.startswith("000000") else utc(s, "%y%m%dT%H%MZ")


def amounts(text):
    """Widespread range and local maximum, in inches, as the Flood Watch words them."""
    t = re.sub(r"\s+", " ", text)
    rng = [(float(a), float(b)) for a, b in re.findall(r"(\d+)\s*(?:to|-)\s*(\d+)\s*inch", t)]
    upto = [float(x) for x in re.findall(r"up to (\d+) inch", t)]
    single = [float(x) for x in re.findall(r"localized amounts of (\d+) inch", t)]
    if not rng:
        return None, None, None
    lo, hi = rng[0]
    return lo, hi, max([b for _, b in rng[1:]] + upto + single + [hi])


zone_names = {f["properties"]["id"]: f["properties"]["name"] for f in json.load(open(os.path.join(RAW, "nws", "zones", "forecast_zones_AL.json")))["features"]}


def zone_county(z):
    """A forecast zone named after a county (or "<county> Inland/Coastal") belongs to that county."""
    n = zone_names.get(z)
    if not n:
        return None
    for c in sorted(county_by_name, key=len, reverse=True):
        if n == c or n.startswith(c + " "):
            return county_by_name[c]
    return None


bulletins, state, wording = [], {}, {}
for path in sorted(glob.glob(os.path.join(RAW, "nhc", "*.txt")) + glob.glob(os.path.join(RAW, "nws", "*.txt"))):
    rel = os.path.relpath(path, RAW)
    kind = "NHC_PUBLIC_ADVISORY" if rel.startswith("nhc/") else {"FFA": "NWS_FLOOD_WATCH", "HLS": "NWS_HURRICANE_LOCAL_STATEMENT",
           "AFD": "NWS_AREA_FORECAST_DISCUSSION", "HWO": "NWS_HAZARDOUS_WEATHER_OUTLOOK",
           "FFW": "NWS_FLASH_FLOOD_WARNING", "FFS": "NWS_FLASH_FLOOD_STATEMENT", "FLW": "NWS_FLOOD_WARNING",
           "FLS": "NWS_FLOOD_STATEMENT"}[os.path.basename(path)[:3]]
    office = "NHC" if rel.startswith("nhc/") else os.path.basename(path)[3:6]
    for t, prod in sorted(products(path)):
        same = [b for b in bulletins if (b["product_type"], b["office"], b["issued_utc"]) == (kind, office, iso(t))]
        if same:   # two products in the same minute (e.g. two FFS): one row, both texts (the table key is per minute)
            same[0]["text"] += "\n\n" + prod
        else:
            bulletins.append({"event_id": EVENT_ID, "product_type": kind, "office": office, "issued_utc": iso(t),
                              "source_file": "raw/" + rel, "text": prod})
        if kind != "NWS_FLOOD_WATCH" or t > DECISION:
            continue
        for seg in prod.split("$$"):
            ugc = re.search(r"^([A-Z]{2}[CZ]\d{3}[0-9A-Z>\-\n]*?\d{6}-)$", seg, re.M)
            vt = re.findall(r"/O\.(\w{3})\.K(\w{3})\.F[AF]\.A\.(\d{4})\.(\d{6}T\d{4}Z)-(\d{6}T\d{4}Z)/", seg)   # FF.A = Flash Flood Watch (before 2022)
            if not ugc or not vt:
                continue
            for act, _, etn, s, e in vt:
                for z in expand_ugc(ugc.group(1).replace("\n", "")):
                    state[(office, etn, z)] = (act, vtec_time(s), vtec_time(e), t)
            wording[office] = (t, re.sub(r"\s+", " ", seg).strip())

watches = {}
for (office, etn, z), (act, s, e, issued) in sorted(state.items()):
    if not z.startswith("AL") or act in ("CAN", "EXP"):
        continue
    fips = zone_county(z)
    if not fips:
        continue
    key = (fips, office, etn)
    if key in watches:          # a county split into several zones: keep the widest valid period
        w = watches[key]
        w["start_utc"] = min(filter(None, [w["start_utc"], iso(s)]), default=None)
        w["end_utc"] = max(filter(None, [w["end_utc"], iso(e)]), default=None)
        continue
    lo, hi, local = amounts(wording[office][1])
    watches[key] = {"event_id": EVENT_ID, "fips": fips, "county": counties[fips]["properties"]["COUNTY"], "office": office,
                    "event_number": int(etn), "vtec_action": act, "start_utc": iso(s), "end_utc": iso(e),
                    "product_issued_utc": iso(issued), "rain_min_in": lo, "rain_max_in": hi, "rain_local_max_in": local}
watch_feats = []
for w in watches.values():
    in_window = (w["end_utc"] is None or w["end_utc"] > iso(DECISION)) and (w["start_utc"] is None or w["start_utc"] < iso(WINDOW_END))
    w["in_effect_during_window"] = in_window
    watch_feats.append({"type": "Feature", "geometry": counties[w["fips"]]["geometry"], "properties": w})

# ------------------------------------------------------------------ rivers
datums = {}
if "--fetch-datums" in sys.argv:
    ids = sorted({json.load(open(f))["usgsId"] for f in glob.glob(os.path.join(RAW, "rivers", "gauges", "*.json")) if re.fullmatch(r"\d{8,15}", json.load(open(f)).get("usgsId") or "")})   # skip non-USGS ids (TVA "2440E77C", blank)
    url = "https://waterservices.usgs.gov/nwis/site/?format=rdb&siteOutput=expanded&sites=" + ",".join(ids)
    lines = [l for l in urllib.request.urlopen(url, timeout=120).read().decode().splitlines() if not l.startswith("#")]
    head = lines[0].split("\t")
    for l in lines[2:]:
        r = dict(zip(head, l.split("\t")))
        datums[r["site_no"]] = {"gauge_datum_ft": float(r["alt_va"]) if r["alt_va"] else None,
                                "gauge_datum_vertical": r["alt_datum_cd"] or None,
                                "gauge_datum_accuracy_ft": float(r["alt_acy_va"]) if r["alt_acy_va"] else None}
    json.dump(datums, open(os.path.join(EV, "usgs_gauge_datums.json"), "w"), indent=1)
elif os.path.exists(os.path.join(EV, "usgs_gauge_datums.json")):
    datums = json.load(open(os.path.join(EV, "usgs_gauge_datums.json")))

gauge_feats, fc_rows = [], {}
for path in sorted(glob.glob(os.path.join(RAW, "rivers", "gauges", "*.json"))):
    g = json.load(open(path))
    cats = (g.get("flood") or {}).get("categories") or {}
    stage = lambda k: (cats.get(k) or {}).get("stage") if (cats.get(k) or {}).get("stage", -9999) > 0 else None
    props = {"event_id": EVENT_ID, "lid": g["lid"], "usgs_id": g.get("usgsId"), "nwm_reach_id": g.get("reachId"),
             "name": g["name"], "county": g.get("county"), "wfo": (g.get("wfo") or {}).get("abbreviation"),
             "action_stage_ft": stage("action"), "minor_stage_ft": stage("minor"),
             "moderate_stage_ft": stage("moderate"), "major_stage_ft": stage("major")}
    props.update(datums.get(g.get("usgsId"), {"gauge_datum_ft": None, "gauge_datum_vertical": None, "gauge_datum_accuracy_ft": None}))
    gauge_feats.append({"type": "Feature", "geometry": {"type": "Point", "coordinates": [g["longitude"], g["latitude"]]}, "properties": props})
for path in sorted(glob.glob(os.path.join(RAW, "rivers", "forecasts", "*.csv"))):
    for r in csv.DictReader(open(path)):
        key = (r["station"], r["issued[UTC]"], r["forecast_valid[UTC]"])
        fc_rows[key] = {"event_id": EVENT_ID, "lid": r["station"],
                        "issued_utc": iso(utc(r["issued[UTC]"], "%Y-%m-%d %H:%M")),
                        "valid_utc": iso(utc(r["forecast_valid[UTC]"], "%Y-%m-%d %H:%M")),
                        "stage_ft": float(r["primary_value"]) if r["primaryname"] in STAGE_NAMES and r["primary_value"] not in ("", "-999") else None,
                        "flow_kcfs": float(r["secondary_value"]) if r["secondaryname"] == "Flow" and r["secondary_value"] not in ("", "-999") else None}

# ------------------------------------------------------------------ write
write_geojson(os.path.join(EV, "ero_outlooks.geojson"), outlooks)
write_geojson(os.path.join(EV, "flood_watches.geojson"), watch_feats)
write_geojson(os.path.join(EV, "river_gauges.geojson"), gauge_feats)
json.dump(bulletins, open(os.path.join(EV, "bulletins.json"), "w"), indent=1)
with open(os.path.join(EV, "river_forecasts.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["event_id", "lid", "issued_utc", "valid_utc", "stage_ft", "flow_kcfs"])
    w.writeheader()
    w.writerows(sorted(fc_rows.values(), key=lambda r: (r["lid"], r["issued_utc"], r["valid_utc"])))
event = {"event_id": EVENT_ID, "name": CASE["name"], "state": "Alabama",
         "decision_time_utc": iso(DECISION), "window_end_utc": iso(WINDOW_END),
         "note": CASE["note"],
         "layers": ["ero_outlooks.geojson", "flood_watches.geojson", "bulletins.json", "river_gauges.geojson", "river_forecasts.csv"],
         "provenance": "catalog_raw.csv"}
json.dump(event, open(os.path.join(EV, "event.json"), "w"), indent=1)
in_window = sorted({w["county"] for w in watches.values() if w["in_effect_during_window"]})
print(f"outlook polygons {len(outlooks)}; watch rows {len(watch_feats)}, counties under a watch in the window {len(in_window)}; "
      f"bulletins {len(bulletins)}; gauges {len(gauge_feats)} (datums {sum(1 for g in gauge_feats if g['properties']['gauge_datum_ft'] is not None)}); "
      f"forecast points {len(fc_rows)}")
