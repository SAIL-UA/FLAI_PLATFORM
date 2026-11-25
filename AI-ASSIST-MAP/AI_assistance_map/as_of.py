"""As-of mode: answer as of a past decision time from a frozen event case (flai.TBLEvent* tables).

Turned on with the env var FLAI_AS_OF_EVENT=<event_id> (e.g. isaias_2026). Then get_flood_context.py
skips the live Google forecast and NOAA calls, drops history dated after the decision time, and attaches
the products that were in effect at the decision time instead. Nothing issued after it is returned.
"""
import json
import os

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


def _bulletins(conn, eid, decision_time, offices=None):
    """Text products issued at or before the decision time; NHC always, local offices if given."""
    q = """SELECT product_type, office, issued, body FROM flai.TBLEventBulletin
           WHERE event_id=%s AND issued <= %s ORDER BY issued DESC"""
    return [{"product_type": p, "office": o, "issued_utc": i.isoformat(), "text": b[:4000]}
            for p, o, i, b in _rows(conn, q, [eid, decision_time])
            if offices is None or o == "NHC" or o in offices]


def _watch_dict(w):
    iso = lambda t: t.isoformat() if t else None   # start is empty when the watch was already in effect
    return {"office": w[1], "start_utc": iso(w[2]) or "already in effect", "end_utc": iso(w[3]),
            "issued_utc": iso(w[4]), "rain_in": {"min": _f(w[5]), "max": _f(w[6]), "local_max": _f(w[7])},
            "in_effect_during_window": w[8]}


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
