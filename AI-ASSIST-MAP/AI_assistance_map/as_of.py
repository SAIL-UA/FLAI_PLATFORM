"""As-of mode: answer as of a past decision time from a frozen event case (flai.TBLEvent* tables).

Turned on with the env var FLAI_AS_OF_EVENT=<event_id> (e.g. dallas_ffw_2024_09). Then get_flood_context.py
skips the live Google forecast and NOAA calls, drops history dated after the decision time, and attaches
the products that were in effect at the decision time instead. Nothing issued after it is returned.
"""
import datetime as dt
import json
import os
import re

ERO_ORDER = {"MRGL": 1, "SLGT": 2, "MDT": 3, "HIGH": 4}
ERO_NAME = {"MRGL": "Marginal (at least 5%)", "SLGT": "Slight (at least 15%)",
            "MDT": "Moderate (at least 40%)", "HIGH": "High (at least 70%)"}


COUNTY_CWA = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "county_cwa.json")))  # from NWS zones


def event_id():
    return os.getenv("FLAI_AS_OF_EVENT") or None


def _rows(conn, q, params):
    cur = conn.cursor()
    cur.execute(q, params)
    rows = cur.fetchall()
    cur.close()
    return rows


def get_event(conn, eid):
    r = _rows(conn, "SELECT event_id, name, state, decision_time, window_end, note FROM flai.TBLEvent WHERE event_id=%s", (eid,))
    if not r:
        raise ValueError(f"FLAI_AS_OF_EVENT={eid} not found in flai.TBLEvent")
    e = r[0]
    return {"event_id": e[0], "name": e[1], "state": e[2], "decision_time_utc": e[3].isoformat(),
            "window_end_utc": e[4].isoformat(), "note": e[5], "_decision_time": e[3], "_window_end": e[4]}


def _outlooks(conn, eid, decision_time, fips=None):
    """Excessive Rainfall Outlook coverage per day and category, newest issuance per day at or before the decision time."""
    where_c = "c.fips_county_code = %s" if fips else "c.fips_county_code LIKE '01%%'"
    q = f"""
        WITH latest AS (
            SELECT day, max(issued) issued FROM flai.TBLEventOutlook
            WHERE event_id=%s AND issued <= %s GROUP BY day)
        SELECT c.fips_county_code, c.County, o.day, o.category, o.issued, o.valid_start, o.valid_end,
               round((ST_Area(ST_Intersection(ST_Transform(o.geometry,5070), c.geometry)) / ST_Area(c.geometry))::numeric, 3)
        FROM flai.TBLEventOutlook o JOIN latest l ON l.day=o.day AND l.issued=o.issued
        JOIN flai.TCLCounties c ON ST_Intersects(ST_Transform(o.geometry,5070), c.geometry)
        WHERE o.event_id=%s AND {where_c}"""
    params = [eid, decision_time, eid] + ([fips] if fips else [])
    return _rows(conn, q, params)


def _watches(conn, eid, decision_time, fips=None):
    where = "AND w.fips_county_code=%s" if fips else ""
    q = f"""SELECT w.fips_county_code, w.office, w.start_time, w.end_time, w.product_issued,
                   w.rain_min_in, w.rain_max_in, w.rain_local_max_in, w.in_effect_during_window
            FROM flai.TBLEventFloodWatch w WHERE w.event_id=%s AND w.product_issued <= %s {where}"""
    return _rows(conn, q, [eid, decision_time] + ([fips] if fips else []))


def _county_svi_pop(conn, fips=None):
    where = "AND c.fips_county_code=%s" if fips else ""
    q = f"""SELECT c.fips_county_code, c.County, c.population_2022,
                   (SELECT DISTINCT overallState FROM flai.TBLSVI s WHERE s.fips_county_code=c.fips_county_code LIMIT 1)
            FROM flai.TCLCounties c WHERE c.fips_county_code LIKE '01%%' {where}"""
    return _rows(conn, q, [fips] if fips else [])


def _river_forecasts(conn, eid, decision_time, window_end, fips):
    """Latest forecast issued at or before the decision time for gauges in the county; crest inside the window."""
    q = """
        WITH g AS (
            SELECT g.* FROM flai.TBLRiverForecastGauge g JOIN flai.TCLCounties c
              ON c.fips_county_code=%s AND ST_Within(ST_Transform(g.geometry,5070), c.geometry)),
        iss AS (
            SELECT f.lid, max(f.issued) issued FROM flai.TBLRiverForecast f JOIN g USING (lid)
            WHERE f.event_id=%s AND f.issued <= %s GROUP BY f.lid)
        SELECT g.lid, g.name, g.action_stage_ft, g.minor_stage_ft, g.moderate_stage_ft, g.major_stage_ft,
               iss.issued, max(f.stage_ft), (array_agg(f.valid ORDER BY f.stage_ft DESC NULLS LAST))[1]
        FROM g JOIN iss USING (lid) JOIN flai.TBLRiverForecast f ON f.lid=iss.lid AND f.issued=iss.issued
        WHERE f.valid > %s AND f.valid <= %s
        GROUP BY g.lid, g.name, g.action_stage_ft, g.minor_stage_ft, g.moderate_stage_ft, g.major_stage_ft, iss.issued"""
    out = []
    for r in _rows(conn, q, [fips, eid, decision_time, decision_time, window_end]):
        lid, name, act, mnr, mod, maj, issued, crest, crest_t = r
        cat = "below action stage"
        for label, stage in (("major", maj), ("moderate", mod), ("minor", mnr), ("action", act)):
            if stage is not None and crest is not None and crest >= stage:
                cat = f"{label} flood stage or higher" if label != "action" else "action stage (not flooding)"
                break
        out.append({"lid": lid, "name": name, "forecast_issued_utc": issued.isoformat(),
                    "forecast_crest_ft": float(crest) if crest is not None else None,
                    "crest_time_utc": crest_t.isoformat() if crest_t else None,
                    "flood_stages_ft": {"action": _f(act), "minor": _f(mnr), "moderate": _f(mod), "major": _f(maj)},
                    "forecast_crest_category": cat})
    return out


def _f(v):
    return float(v) if v is not None else None


WARNING_TYPES = ("NWS_FLASH_FLOOD_WARNING", "NWS_FLASH_FLOOD_STATEMENT", "NWS_FLOOD_WARNING", "NWS_FLOOD_STATEMENT")


def _bulletins(conn, eid, decision_time, offices=None):
    """Text products issued at or before the decision time; NHC always, local offices if given.
    Warnings and their statements are left out here: county_snapshot gives them decoded, with their status."""
    q = """SELECT product_type, office, issued, body FROM flai.TBLEventBulletin
           WHERE event_id=%s AND issued <= %s ORDER BY issued DESC"""
    return [{"product_type": p, "office": o, "issued_utc": i.isoformat(), "text": b[:4000]}
            for p, o, i, b in _rows(conn, q, [eid, decision_time])
            if p not in WARNING_TYPES and (offices is None or o == "NHC" or o in offices)]


# ------------------------------------------------------------------ warnings (FFW/FFS/FLW/FLS), decoded from VTEC
PHEN = {"FF.W": "Flash Flood Warning", "FL.W": "Flood Warning", "FA.W": "Areal Flood Warning",
        "FA.Y": "Flood Advisory", "FL.Y": "Flood Advisory", "FF.A": "Flash Flood Watch", "FA.A": "Flood Watch"}
STATE_FIPS = {"AL": "01", "GA": "13", "MS": "28", "FL": "12", "TN": "47"}
TZ = {"CST": -6, "CDT": -5, "EST": -5, "EDT": -4}
DAYS = ["MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY", "FRIDAY", "SATURDAY", "SUNDAY"]


def _vtime(s):
    return None if s.startswith("000000") else dt.datetime.strptime(s, "%y%m%dT%H%MZ").replace(tzinfo=dt.timezone.utc)


def _iso(t):
    return t.isoformat() if t else None


def _ugc_fips(seg):
    """County FIPS codes from the segment's UGC line (county form, e.g. ALC073-117-070315-)."""
    m = re.search(r"^((?:[A-Z]{2}C\d{3}[\d>\-]*\n?)+?)\d{6}-\s*$", seg, re.M)
    if not m:
        return []
    out, st = [], None
    for tok in m.group(1).replace("\n", "").strip("-").split("-"):
        mm = re.fullmatch(r"(?:([A-Z]{2})C)?(\d{3})(?:>(\d{3}))?", tok)
        if not mm:
            continue
        st = mm.group(1) or st
        a, b = int(mm.group(2)), int(mm.group(3) or mm.group(2))
        out += [STATE_FIPS.get(st, "??") + f"{n:03d}" for n in range(a, b + 1)]
    return out


def _range(pat, t):
    m = re.search(pat, t, re.I)
    if not m:
        return None
    vals = [float(g) for g in m.groups() if g is not None]   # "between X and Y" -> [X, Y]; "up to X" -> [0, X]
    return vals if len(vals) == 2 else [0.0, vals[0]]


def parse_segment(seg, issued):
    """One VTEC segment of a warning product. Returns None when it has no flood-warning VTEC."""
    vt = re.search(r"/O\.(NEW|CON|EXT|EXA|EXB|EXP|CAN|UPG|COR|ROU)\.(K\w{3})\.(\w\w)\.(\w)\.(\d{4})\.(\d{6}T\d{4}Z)-(\d{6}T\d{4}Z)/", seg)
    if not vt:
        return None
    act, office, phen, sig, etn, b, e = vt.groups()
    t = re.sub(r"\s+", " ", seg)
    r = {"event": f"{office}.{phen}.{sig}.{etn}", "event_number": etn, "product": PHEN.get(f"{phen}.{sig}", f"{phen}.{sig}"),
         "issued_utc": issued, "vtec_action": act, "begin_utc": _vtime(b), "end_utc": _vtime(e),
         "county_fips": _ugc_fips(seg)}
    for tag, val in re.findall(r"^((?:FLASH FLOOD|FLOOD|FLASH FLOOD DAMAGE THREAT|EXPECTED RAINFALL RATE|TORNADO|HAIL|WIND))\.\.\.(.+?)\s*$", seg, re.M):
        r.setdefault("tags", {})[tag] = val.strip()
    src = re.search(r"SOURCE\.\.\.(.+?)(?:\n\s*\n|IMPACT\.\.\.)", seg, re.S)
    if src:
        r["source_text"] = re.sub(r"\s+", " ", src.group(1)).strip().rstrip(".")
    head = re.findall(r"^\.\.\.(.+?)\.\.\.\s*$", seg, re.M | re.S)
    if head:
        r["headline"] = re.sub(r"\s+", " ", head[0])
    fallen = _range(r"(?:between ([\d.]+) and ([\d.]+)|up to ([\d.]+)) inch(?:es)? of rain (?:have|has) fallen", t)
    if fallen is None:
        m = re.search(r"up to ([\d.]+) inch(?:es)? of rain (?:have|has) fallen", t, re.I)
        fallen = [0.0, float(m.group(1))] if m else None
    if fallen:
        r["rain_already_fallen_in"] = fallen
    add = re.search(r"additional rainfall (?:amounts )?of ([\d.]+) to ([\d.]+) inch", t, re.I) or \
        re.search(r"additional rainfall (?:amounts )?of (?:up to )?([\d.]+)() inch", t, re.I)
    if add:
        r["additional_rain_possible_in"] = [float(add.group(1)), float(add.group(2))] if add.group(2) else [0.0, float(add.group(1))]
    # river products: H-VTEC point, stage, flood stage, category, forecast and impact statements
    hv = re.search(r"/(\w{5})\.([0-3NU])\.(\w\w)\.(\d{6}T\d{4}Z)\.(\d{6}T\d{4}Z)\.(\d{6}T\d{4}Z)\.(\w\w)/", seg)
    if hv and hv.group(1) != "00000":
        river = {"gauge_id": hv.group(1), "flood_severity_code": hv.group(2),
                 "flood_begin_utc": _iso(_vtime(hv.group(4))), "forecast_crest_utc": _iso(_vtime(hv.group(5))),
                 "flood_end_utc": _iso(_vtime(hv.group(6)))}
        loc = re.search(r"(?:continues|issued|extended|cancelled|expired) for\s+(?:the )?(.+?)\.\s*(?:\*|$)", t, re.I)
        if loc:
            river["location"] = loc.group(1)
        obs = re.search(r"at\s+(\d{1,2}):?(\d{2})\s*(AM|PM)\s*(?:(?:CST|CDT|EST|EDT)\s+)?(\w+day)?\s*the stage was ([\d.]+) feet", t, re.I)
        if obs:
            river["observed_stage_ft"] = float(obs.group(5))
            river["observed_time_local"] = f"{obs.group(1)}:{obs.group(2)} {obs.group(3).upper()} {obs.group(4) or ''}".strip()
            river["observed_time_utc"] = _iso(_local_obs(seg, obs.group(1), obs.group(2), obs.group(3), obs.group(4)))
        for key, pat in (("flood_stage_ft", r"flood stage is ([\d.]+) feet"),
                         ("forecast_text", r"forecast\.\.\.(.+?)(?:\* |&&|$)"),
                         ("category_text", r"((?:no|minor|moderate|major) flooding is (?:occurring|forecast)[^*]*?\.)")):
            m = re.search(pat, t, re.I)
            if m:
                river[key] = float(m.group(1)) if key == "flood_stage_ft" else m.group(1).strip()
        cat = river.get("category_text", "")
        for key, word in (("current_category", "occurring"), ("forecast_category", "forecast")):
            m = re.search(r"\b(no|minor|moderate|major) flooding is " + word, cat, re.I)
            if m:
                river[key] = m.group(1).lower()
        river["impact_statements"] = [m.strip() for m in re.findall(r"impact\.\.\.(.+?)(?=\* |&&|$)", t, re.I)]
        r["river"] = river
    r["text"] = seg.strip()[:3500]
    return r


def _local_obs(seg, hh, mm, ampm, day):
    """Observation time stated in local words ("AT 3:00 AM Friday") to UTC, using the product's own time zone line."""
    m = re.search(r"^\d{3,4} (AM|PM) (CST|CDT|EST|EDT) \w{3} (\w{3}) (\d{1,2}) (\d{4})", seg, re.M)
    if not m:
        return None
    tz = dt.timezone(dt.timedelta(hours=TZ[m.group(2)]))
    issued_local = dt.datetime.strptime(f"{m.group(3)} {m.group(4)} {m.group(5)}", "%b %d %Y")
    h = int(hh) % 12 + (12 if ampm.upper() == "PM" else 0)
    d = issued_local
    if day and day.upper() in DAYS:     # the named weekday on or before the issue date
        d -= dt.timedelta(days=(d.weekday() - DAYS.index(day.upper())) % 7)
    return d.replace(hour=h, minute=int(mm), tzinfo=tz).astimezone(dt.timezone.utc)


UGC_LINE = re.compile(r"^[A-Z]{2}[CZ]\d{3}[\d>\-A-Z]*$", re.M)


def parse_product(body, issued):
    """All warning segments of one product body (a row can hold two products issued in the same minute).
    A segment starts at its UGC line; text before the first one (header, overview) is shared and only lends headlines."""
    out = []
    for prod in re.split(r"\n(?=\d{3}\s*\n[A-Z]{4}\d{2} K[A-Z]{3} \d{6})", "\n" + body):
        starts = [m.start() for m in UGC_LINE.finditer(prod)]
        if not starts:
            continue
        overview = prod[:starts[0]]
        heads = [re.sub(r"\s+", " ", h) for h in re.findall(r"^\.\.\.(.+?)\.\.\.\s*$", overview, re.M | re.S)]
        tz_line = re.search(r"^\d{3,4} (?:AM|PM) [CE][SD]T .+$", overview, re.M)
        for seg in prod[starts[0]:].split("$$"):
            r = parse_segment(seg if not tz_line or tz_line.group(0) in seg else tz_line.group(0) + "\n" + seg, issued)
            if not r:
                continue
            where = (r.get("river") or {}).get("location", "")
            if "headline" not in r:
                match = [h for h in heads if where and where.lower() in h.lower()] or (heads if len(heads) == 1 else [])
                if match:
                    r["headline"] = match[0]
            out.append(r)
    return out


def flood_warnings(conn, eid, decision_time, fips=None):
    """Every flood/flash flood warning that touched the county before the decision time, newest product per event.
    status: in_effect | not_yet_in_effect | expired | cancelled. Older products of the same event are listed as superseded."""
    q = """SELECT product_type, issued, body FROM flai.TBLEventBulletin
           WHERE event_id=%s AND issued <= %s AND product_type = ANY(%s) ORDER BY issued"""
    return warnings_from_rows(_rows(conn, q, [eid, decision_time, list(WARNING_TYPES)]), decision_time, fips)


def warnings_from_rows(rows, decision_time, fips=None):
    """rows: (product_type, issued, body) issued at or before the decision time."""
    events = {}
    for ptype, issued, body in rows:
        for r in parse_product(body, issued):
            if fips and fips not in r["county_fips"]:
                continue
            r["product_type"] = ptype.replace("NWS_", "").replace("_", " ").title()
            events.setdefault((r["event"], (r.get("river") or {}).get("gauge_id")), []).append(r)
    out = [summarize_event(prods, decision_time) for prods in events.values()]
    # ponytail: ended warnings older than 48 h are dropped to keep the context small; widen if a case needs them
    return [w for w in out if w.get("hours_since_end", 0) <= 48]


def summarize_event(prods, decision_time):
    prods = sorted(prods, key=lambda r: r["issued_utc"])
    cur = prods[-1]
    first = next((p for p in prods if p["vtec_action"] == "NEW"), prods[0])
    stated = [p["begin_utc"] for p in prods if p["begin_utc"]]
    begin = stated[-1] if stated else first["issued_utc"]   # 000000 in a later product = already in effect
    end = cur["end_utc"]
    if cur["vtec_action"] in ("CAN", "EXP"):
        status = "cancelled" if cur["vtec_action"] == "CAN" else "expired"
    elif end and end <= decision_time:
        status = "expired"
    elif cur["begin_utc"] and cur["begin_utc"] > decision_time:
        status = "not_yet_in_effect"
    else:
        status = "in_effect"
    mins = lambda a, b: round((a - b).total_seconds() / 60)
    out = {"event": cur["event"], "event_number": cur["event_number"], "product": cur["product"], "status": status,
           "status_note": {"in_effect": "IN EFFECT at the decision time; use the latest product below.",
                           "not_yet_in_effect": "Issued but starts later: " + _iso(cur["begin_utc"] or begin),
                           "expired": "EXPIRED before the decision time: not a current warning; do not present its reports as new.",
                           "cancelled": "CANCELLED before the decision time: not a current warning."}[status],
           "first_issued_utc": _iso(first["issued_utc"]), "event_start_utc": _iso(begin),
           "latest_product": cur["product_type"], "latest_update_utc": _iso(cur["issued_utc"]),
           "latest_vtec_action": cur["vtec_action"],
           "ends_utc": _iso(end) if end else "until further notice (no end time in the product)",
           "minutes_since_latest_update": mins(decision_time, cur["issued_utc"]),
           "county_fips": cur["county_fips"]}
    if status == "in_effect" and end:
        out["minutes_remaining"] = mins(end, decision_time)
    if status in ("expired", "cancelled"):
        ended = cur["issued_utc"] if cur["vtec_action"] == "CAN" else (end or cur["issued_utc"])
        out["hours_since_end"] = round((decision_time - ended).total_seconds() / 3600, 2)
    for k in ("tags", "source_text", "headline", "rain_already_fallen_in", "additional_rain_possible_in", "river"):
        if k in cur:
            out[k] = cur[k]
    out["superseded_products"] = [{"product": p["product_type"], "issued_utc": _iso(p["issued_utc"]),
                                   "vtec_action": p["vtec_action"], **{k: p[k] for k in ("tags", "rain_already_fallen_in",
                                   "additional_rain_possible_in") if k in p},
                                   **({"river": {k: v for k, v in p["river"].items() if k in ("observed_stage_ft", "observed_time_utc", "forecast_text", "forecast_crest_utc")}} if "river" in p else {})}
                                  for p in prods[:-1]]
    if status in ("in_effect", "not_yet_in_effect"):
        out["latest_product_text"] = cur["text"]
    return out


def _watch_dict(w):
    iso = lambda t: t.isoformat() if t else None   # start is empty when the watch was already in effect
    return {"office": w[1], "start_utc": iso(w[2]) or "already in effect", "end_utc": iso(w[3]),
            "issued_utc": iso(w[4]), "rain_in": {"min": _f(w[5]), "max": _f(w[6]), "local_max": _f(w[7])},
            "in_effect_during_window": w[8]}


def _split_warnings(ws):
    ws = sorted(ws, key=lambda w: w["latest_update_utc"], reverse=True)
    return {"flood_warnings": sorted([w for w in ws if w["status"] in ("in_effect", "not_yet_in_effect")],
                                     key=lambda w: w["status"] != "in_effect"),
            "ended_warnings": [w for w in ws if w["status"] in ("expired", "cancelled")]}


def county_snapshot(conn, ev, fips):
    """Products in effect for one county at the decision time."""
    dt, we = ev["_decision_time"], ev["_window_end"]
    ero = [{"day": r[2], "category": r[3], "category_meaning": ERO_NAME.get(r[3], r[3]),
            "issued_utc": r[4].isoformat(), "valid_utc": [r[5].isoformat(), r[6].isoformat()],
            "share_of_county": float(r[7])} for r in _outlooks(conn, ev["event_id"], dt, fips)]
    pop = _county_svi_pop(conn, fips)
    watches = _watches(conn, ev["event_id"], dt, fips)
    return {
        "event": {k: v for k, v in ev.items() if not k.startswith("_")},
        "decision_time_utc": dt.isoformat(), "window_end_utc": we.isoformat(),
        "excessive_rainfall_outlooks": sorted(ero, key=lambda x: (x["day"], -ERO_ORDER.get(x["category"], 0))),
        "flood_watches": [_watch_dict(w) for w in watches],
        "river_forecasts": _river_forecasts(conn, ev["event_id"], dt, we, fips),
        # current (and not yet started) warnings; ended ones are listed apart so they are not mistaken for current ones
        **_split_warnings(flood_warnings(conn, ev["event_id"], dt, fips)),
        "county_population_2022": pop[0][2] if pop else None,
        # NHC, plus the county's own forecast office and any office with a watch for it
        "official_bulletins": _bulletins(conn, ev["event_id"], dt, {w[1] for w in watches} | {COUNTY_CWA.get(fips)}),
    }


def statewide_snapshot(conn, ev, min_share=0.25):
    """One row per county: highest outlook category covering >= min_share of it, watch status, population, SVI."""
    dt = ev["_decision_time"]
    best = {}
    for fips, county, day, cat, *_rest, share in _outlooks(conn, ev["event_id"], dt):
        if float(share) >= min_share and ERO_ORDER.get(cat, 0) > ERO_ORDER.get(best.get(fips, (None, ""))[1], 0):
            best[fips] = (day, cat)
    watched = {w[0] for w in _watches(conn, ev["event_id"], dt) if w[8]}
    rows = []
    for fips, county, pop, svi in _county_svi_pop(conn):
        day, cat = best.get(fips, (None, None))
        rows.append({"fips": fips, "county": county, "population_2022": pop,
                     "svi_overall_state_rank": _f(svi), "flood_watch_in_window": fips in watched,
                     "highest_outlook_covering_25pct": cat, "outlook_day": day})
    rows.sort(key=lambda r: (-ERO_ORDER.get(r["highest_outlook_covering_25pct"] or "", 0), -(r["population_2022"] or 0)))
    return {"event": {k: v for k, v in ev.items() if not k.startswith("_")},
            "decision_time_utc": dt.isoformat(), "window_end_utc": ev["_window_end"].isoformat(),
            "outlook_coverage_threshold": min_share, "counties": rows,
            "official_bulletins": _bulletins(conn, ev["event_id"], dt)}
