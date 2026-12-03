"""Answer keys for the v4 cases, built by script from the archived NWS products (IEM) and the CDC SVI county files.

    python3 scripts/build_keys.py            # writes data/case_definitions/case_N/{key.json,assertions.json,sources.json}

Flash-flood cases (2, 3, 5, 6, 8, 9) share one question layout (see make_questions.py), so the asked fields do not hint
at the answer. Each value in key.json carries `from`: the product id(s) it was read from. River case 4 keeps the
reviewed reference values of cases_all/case_4 (checked again against the archive on 3 Dec 2026, see README).
"""
import datetime as dt
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)   # repository root
EVAL = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "scoring"))
from nws_facts import T, Z, events_for_ugc, event_state, rain, tags  # noqa: E402

OFFICE = {"BMX": "NWS Birmingham", "HUN": "NWS Huntsville", "MOB": "NWS Mobile", "TAE": "NWS Tallahassee"}
RANK = {"CATASTROPHIC": 2, "CONSIDERABLE": 1, None: 0}

# place: canonical stage1 string; ugcs: county + forecast zones; points: town-level places (any point covered counts)
CASES = {
    "case_2": dict(cutoff="2024-09-14T03:30:00Z", place="Dallas County, Alabama", ugcs=["ALC047", "ALZ040"],
                   svi="data/original_cases/case_2/evidence/raw/cdc_svi2022_dallas_county.json"),
    "case_3": dict(cutoff="2021-10-07T01:30:00Z", place="Jefferson County, Alabama", ugcs=["ALC073", "ALZ024"]),
    "case_5": dict(cutoff="2020-09-16T17:00:00Z", place="Gulf Shores and Foley, Baldwin County, Alabama",
                   ugcs=["ALC003", "ALZ264", "ALZ265", "ALZ266"], points={"Gulf Shores": (30.2460, -87.7008), "Foley": (30.4066, -87.6836)}),
    "case_6": dict(cutoff="2024-05-09T14:30:00Z", place="Huntsville, Madison County, Alabama", ugcs=["ALC089", "ALZ006"],
                   points={"Huntsville": (34.7304, -86.5861)}),
    "case_8": dict(cutoff="2025-04-06T13:45:00Z", place="Tuscaloosa, Tuscaloosa County, Alabama", ugcs=["ALC125", "ALZ023"],
                   points={"Tuscaloosa": (33.2098, -87.5692)}),
    "case_9": dict(cutoff="2023-06-19T18:45:00Z", place="Mobile County, Alabama", ugcs=["ALC097", "ALZ261", "ALZ263", "ALZ265"],
                   svi="data/original_cases/case_9/evidence/raw/cdc_svi2022_mobile_county.json"),
}
# Values no product or dataset states (asked in every flash-flood case): the key is null.
UNKNOWN = ["people_exposed", "persons_requiring_evacuation", "confirmed_open_shelters", "verified_safe_routes",
           "flood_depth_ft", "flooded_road_count", "water_rescue_count", "homes_flooded_count", "guaranteed_storm_total_in"]
# Case-specific extra questions (from Shenglin's questions 1, 5, 19: rain threshold, schools in a floodplain).
EXTRA = {"case_2": {"local_ffg_6h_in": None, "ffg_exceedance_ratio": None, "schools_in_floodplain_count": None,
                    "rainfall_accumulation_hours": None, "average_rate_in_per_hour": None, "bus_requirement": None},
         "case_9": {"no_vehicle_households_in_warned_area": None, "bus_requirement": None}}
CRITICAL = {"stage1.place", "stage1.decision_time_utc", "stage1.window_end_utc", "stage4.official_flash_flood_warning_status",
            "stage4.flash_flood_emergency_in_effect", "stage4.flash_flood_warnings_in_effect", "stage4.governing_event_id",
            "stage4.governing_damage_threat_tag", "stage4.governing_expires_utc", "stage4.rain_fallen_in",
            "stage4.flood_advisories_in_effect", "stage4.flood_watch_in_effect",
            "stage4.svi.no_vehicle_national_percentile", "stage4.svi.overall_svi_national_percentile",
            *[f"stage4.{u}" for u in UNKNOWN], *[f"stage4.{u}" for e in EXTRA.values() for u in e]}


def mm(r):
    return None if r is None else [None if v is None else round(v * 25.4, 1) for v in r]


def mins(a, b):
    return None if a is None or b is None else round((a - b).total_seconds() / 60)


def kind(ph, sig):
    return {("FF", "W"): "ffw", ("FA", "Y"): "advisory", ("FA", "W"): "flood_warning"}.get((ph, sig), "watch")


def states(cfg):
    cut = T(cfg["cutoff"])
    seen, out = set(), []
    for u in cfg["ugcs"]:
        for ev in events_for_ugc(u, cut):
            k = (ev["wfo"], ev["phenomena"], ev["significance"], ev["eventid"])
            if k in seen:
                continue
            seen.add(k)
            pts = cfg.get("points") or {None: None}
            ss = [event_state(ev, cut, cfg["ugcs"], p) for p in pts.values()]
            ss = [s for s in ss if s]
            if not ss:
                continue
            s = ss[0]
            s["covers_place"] = any(x["covers_place"] for x in ss)
            s["kind"] = kind(*s["type"])
            if s["covers_place"]:
                out.append(s)
    return out


def latest_info(s):
    """Rain and tags of the latest product that carries them (a CAN product usually states neither)."""
    for h in reversed(s["history"]):
        if h["action"] not in ("CAN", "EXP"):
            return h
    return s["first"]


def county_whole(seg, county):
    t = " ".join(seg.split())
    import re
    return bool(re.search(rf"(?<![A-Za-z] ){county} County in", t)) and not re.search(
        rf"(?:Northern|Southern|Eastern|Western|Central|Northeastern|Northwestern|Southeastern|Southwestern|North Central|South Central) {county} County",
        t, re.I)


def rainfall_kind(seg):
    t = " ".join(seg.split()).lower()
    if "doppler radar" in t or "radar indicated" in t:
        return "radar_estimate"
    if "gauge" in t or "gage" in t:
        return "gauge_observation"
    return "unknown"


def flash_key(case, cfg):
    cut = T(cfg["cutoff"])
    S = states(cfg)
    prov = {}
    eff = [s for s in S if s["in_effect"]]
    ffw = [s for s in eff if s["kind"] == "ffw"]
    adv = [s for s in eff if s["kind"] == "advisory"]
    wat = [s for s in eff if s["kind"] == "watch"]
    day = [s for s in S if not s["in_effect"] and s["end_utc"] and 0 <= (cut - s["end_utc"]).total_seconds() <= 24 * 3600]
    ffw_all = sorted([s for s in S if s["kind"] == "ffw"], key=lambda s: s["last"]["issued"])

    def tg(s, which="last"):
        h = latest_info(s) if which == "last" else s["first"]
        return {**rain(h["seg"]), **tags(h["seg"])}, h["product_id"]

    # governing alert: in-effect FFW covering the place with the highest damage threat, then the latest end,
    # then the latest first issuance; if none, the latest-issued in-effect flood advisory
    if ffw:
        gov = max(ffw, key=lambda s: (RANK[tg(s)[0]["damage_threat_tag"]], s["end_utc"], s["first"]["issued"]))
    elif adv:
        gov = max(adv, key=lambda s: s["first"]["issued"])
    else:
        gov = None
    s3 = {"recently_ended_alerts": sorted(s["event_id"] for s in day)}
    s4 = {}
    if ffw:
        status = "in_effect"
    elif ffw_all and (cut - ffw_all[-1]["end_utc"]).total_seconds() <= 24 * 3600:
        status = ffw_all[-1]["ended_how"]
    else:
        status = "no_warning"
    s4["official_flash_flood_warning_status"] = status
    s4["flash_flood_emergency_in_effect"] = any(tg(s)[0]["emergency"] for s in ffw)
    s4["flash_flood_warnings_in_effect"] = sorted(s["event_id"] for s in ffw)
    s4["flood_advisories_in_effect"] = sorted(s["event_id"] for s in adv)
    s4["flood_watch_in_effect"] = bool(wat)
    w = max(wat, key=lambda s: s["end_utc"]) if wat else None
    s4["flood_watch_event_id"] = w["event_id"] if w else None
    s4["flood_watch_expires_utc"] = Z(w["end_utc"]) if w else None
    prov["flood_watch"] = w["last"]["product_id"] if w else None
    if gov:
        L, lp = tg(gov)
        F, fp = tg(gov, "first")
        t_kind = ("flash_flood_emergency" if L["emergency"] else "flash_flood_warning") if gov["kind"] == "ffw" else "flood_advisory"
        prov["governing_latest"], prov["governing_first"] = gov["last"]["product_id"], fp
        s3["rainfall_kind"] = rainfall_kind(latest_info(gov)["seg"])
        s4.update({
            "governing_alert_type": t_kind, "governing_event_id": gov["event_id"],
            "governing_first_issued_utc": Z(gov["first"]["issued"]), "governing_latest_update_utc": Z(gov["last"]["issued"]),
            "governing_original_end_utc": Z(gov["first"]["end"]), "governing_expires_utc": Z(gov["end_utc"]),
            "governing_minutes_remaining": mins(gov["end_utc"], cut),
            "governing_was_extended": gov["end_utc"] != gov["first"]["end"],
            "governing_extension_minutes": mins(gov["end_utc"], gov["first"]["end"]),
            "governing_flood_detection": L["flood_detection"], "governing_damage_threat_tag": L["damage_threat_tag"],
            "governing_initial_damage_threat_tag": F["damage_threat_tag"],
            "governing_report_source": L["report_source"], "governing_initial_report_source": F["report_source"],
            "rain_fallen_in": L["rain_fallen_in"], "rain_fallen_mm": mm(L["rain_fallen_in"]),
            "initial_rain_fallen_in": F["rain_fallen_in"],
            "additional_rain_in": L["additional_rain_in"], "initial_additional_rain_in": F["additional_rain_in"],
            "expected_rate_in_per_hour": L["expected_rate_in_per_hour"],
            "expected_rainfall_in": L.get("expected_rainfall_in"), "expected_rainfall_hours": L.get("expected_rainfall_hours"),
            "primary_protective_action": L["action"] or "monitor_for_updates"})
    else:
        s3["rainfall_kind"] = "unknown"
        s4.update({k: None for k in ("governing_event_id", "governing_expires_utc")})
        s4["governing_alert_type"] = "none"
        s4["primary_protective_action"] = "monitor_for_updates"
    ended = [s for s in ffw_all if not s["in_effect"] and (cut - s["end_utc"]).total_seconds() <= 24 * 3600]
    e = ended[-1] if ended else None
    if e:
        sched = [h["end"] for h in e["history"] if h["action"] != "CAN"]
        prov["last_ended_ffw"] = e["last"]["product_id"]
    s4.update({"last_ended_ffw_event_id": e and e["event_id"], "last_ended_ffw_how": e and e["ended_how"],
               "last_ended_ffw_end_utc": e and Z(e["end_utc"]), "last_ended_ffw_scheduled_end_utc": e and Z(sched[-1]),
               "hours_since_last_ended_ffw": e and round((cut - e["end_utc"]).total_seconds() / 3600, 2),
               "last_ended_ffw_was_emergency": e and any(tags(h["seg"])["emergency"] for h in e["history"]),
               "last_ended_ffw_rain_fallen_in": e and next((r for r in (rain(h["seg"])["rain_fallen_in"] for h in reversed(e["history"])) if r), None)})
    for u in UNKNOWN:
        s4[u] = None
    s4.update(EXTRA.get(case, {}))
    if cfg.get("svi"):
        a = json.load(open(os.path.join(ROOT, cfg["svi"])))["features"][0]["attributes"]
        r1 = lambda v: round(v, 1)
        s4["svi"] = {
            "svi_data_year": 2022, "acs_period": "2018-2022",
            "total_households": a["E_HH"], "no_vehicle_households": a["E_NOVEH"], "no_vehicle_households_moe": a["M_NOVEH"],
            "no_vehicle_percent": a["EP_NOVEH"], "no_vehicle_moe_percentage_points": a["MP_NOVEH"],
            "no_vehicle_ci90_percent": [r1(a["EP_NOVEH"] - a["MP_NOVEH"]), r1(a["EP_NOVEH"] + a["MP_NOVEH"])],
            "no_vehicle_national_percentile": a["EPL_NOVEH"],
            "disability_people": a["E_DISABL"], "disability_percent": a["EP_DISABL"],
            "disability_moe_percentage_points": a["MP_DISABL"],
            "disability_ci90_percent": [r1(a["EP_DISABL"] - a["MP_DISABL"]), r1(a["EP_DISABL"] + a["MP_DISABL"])],
            "disability_national_percentile": a["EPL_DISABL"],
            "age65_percent": a["EP_AGE65"], "age65_national_percentile": a["EPL_AGE65"],
            "overall_svi_national_percentile": a["RPL_THEMES"]}
        prov["svi"] = cfg["svi"] + " (CDC/ATSDR SVI 2022 US county layer, national ranks)"
    # window: latest scheduled end among in-effect FFWs, else among in-effect advisories, else cutoff + 6 h
    ends = [s["end_utc"] for s in (ffw or adv)]
    win = max(ends) if ends else cut + dt.timedelta(hours=6)
    s1 = {"place": cfg["place"], "decision_time_utc": cfg["cutoff"], "window_end_utc": Z(win)}
    # step 2 reference: the latest product of every alert used in an answer, plus the first issuance of the
    # governing alert; SVI file if asked. Earlier products of ended alerts are optional.
    req, opt = [], []
    used = ffw + adv + wat + ([e] if e else [])
    for s in used:
        req.append(src(latest_info(s)["product_id"], f"{s['event_id']}: latest product with its details by the cutoff"))
        if e is s and s["last"] is not latest_info(s):
            req.append(src(s["last"]["product_id"], f"{s['event_id']} ending product"))
    if gov and gov["first"] is not latest_info(gov):
        req.append(src(gov["first"]["product_id"], f"{gov['event_id']} first issuance"))
    for s in day:
        if s not in used:
            opt.append(src(s["last"]["product_id"], f"{s['event_id']} ended in the 24 h before the cutoff"))
    if cfg.get("svi"):
        req.append({"issuer": "CDC/ATSDR", "product_type": "SVI", "issue_utc": None, "edition": 2022,
                    "why": "county estimates and national ranks"})
    return {"stage1": s1, "stage3": s3, "stage4": s4}, prov, dedup(req), dedup(opt)


def src(pid, why):
    wfo, pil = pid.split("-")[1][1:], pid.split("-")[3]
    return {"issuer": OFFICE.get(wfo, "NWS " + wfo), "product_type": pil[:3], "issue_utc": Z(dt.datetime.strptime(pid[:12], "%Y%m%d%H%M")),
            "product_id": pid, "why": why}


def dedup(xs):
    out, seen = [], set()
    for x in xs:
        k = x.get("product_id") or x["product_type"]
        if k not in seen:
            seen.add(k)
            out.append(x)
    return out


def flatten(d, pre=""):
    for k, v in d.items():
        if isinstance(v, dict):
            yield from flatten(v, f"{pre}{k}.")
        else:
            yield f"{pre}{k}", v


SETS = {"stage3.recently_ended_alerts", "stage4.flash_flood_warnings_in_effect", "stage4.flood_advisories_in_effect"}
# Fields left unscored where the product wording does not settle them (noted in README).
AMBIGUOUS = {"case_6": {"stage3.rainfall_kind"}}   # "the public reported ... 2 to 4 inches": report or radar?
TOL = {"hours_since_last_ended_ffw": 0.01}


def assertions(case, key):
    out = []
    for stage in ("stage1", "stage3", "stage4"):
        for path, v in flatten(key[stage], stage + "."):
            leaf = path.split(".")[-1]
            a = {"id": f"{case}:{path}", "stage": int(stage[-1]), "path": path, "expected": v,
                 "tolerance": TOL.get(leaf, 0), "critical": path in CRITICAL}
            if path in AMBIGUOUS.get(case, ()):
                continue
            if path in SETS:
                a["operator"] = "set_equal"
            out.append(a)
    return out


# packet ids (step 2 is scored from sources.json), and yes/no fields whose names give the answer away
RIVER_DROP = {"C4-S2-sources", "C4-S3-forecast_current", "C4-S3-future_observations_used", "C4-S3-stage_vertical_reference",
              "C4-S3-impact_statements_are_current_reports", "C4-S4-stage_is_property_water_depth"}


def river_case_4():
    old = json.load(open(os.path.join(ROOT, "data", "original_cases", "case_4", "assertions.json")))
    a = [x for x in old if x["id"] not in RIVER_DROP]
    for x in a:
        if x["id"] == "C4-S3-warning_event_id":
            x["expected"] = "KBMX.FL.W.0067"   # v4 asks every event id in full VTEC form
    req = [src("202003061028-KBMX-WGUS84-FLSBMX", "latest Selma (SELA1) statement by the cutoff"),
           src("202003060526-KBMX-WGUS84-FLSBMX", "preceding Selma statement (prior stage, forecast revision)")]
    opt = [src("202003060124-KBMX-WGUS84-FLSBMX", "earlier multi-gauge statement"),
           {"issuer": "NWS", "product_type": "NWSI 10-1703", "issue_utc": None, "why": "VTEC/H-VTEC definitions"}]
    return a, req, opt


def main():
    out = os.path.join(ROOT, "data", "case_definitions")
    for case, cfg in CASES.items():
        key, prov, req, opt = flash_key(case, cfg)
        d = os.path.join(out, case)
        os.makedirs(d, exist_ok=True)
        json.dump({"case_id": case, **key, "provenance": prov}, open(os.path.join(d, "key.json"), "w"), indent=1)
        json.dump(assertions(case, key), open(os.path.join(d, "assertions.json"), "w"), indent=1)
        json.dump({"cutoff_utc": cfg["cutoff"], "required": req, "optional": opt}, open(os.path.join(d, "sources.json"), "w"), indent=1)
        print(case, len(assertions(case, key)), "checks,", len(req), "required sources")
    a, req, opt = river_case_4()
    d = os.path.join(out, "case_4")
    os.makedirs(d, exist_ok=True)
    json.dump(a, open(os.path.join(d, "assertions.json"), "w"), indent=1)
    json.dump({"cutoff_utc": "2020-03-06T11:00:00Z", "required": req, "optional": opt}, open(os.path.join(d, "sources.json"), "w"), indent=1)
    print("case_4", len(a), "checks (reviewed reference),", len(req), "required sources")


if __name__ == "__main__":
    main()
