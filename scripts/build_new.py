"""The 13 cases added 3 Dec 2026 (Shenglin's questions; approved list): keys by script from the raw sources, with
provenance, plus assertions.json, sources.json and question.md for each.

    python3 scripts/build_new.py

Raw sources (data/raw/ (not in git), downloaded once; the NWS products come from the IEM archive through nws_facts.py):
  CDC/ATSDR SVI 2022: Alabama county file (state ranks), US county file (national ranks), Alabama tract file
  NOAA NCEI Storm Events details files 2019-2025 (version c20261119): Flood and Flash Flood records
  NOAA NCEI nClimGrid county monthly precipitation (climdiv-pcpncy-v1.0.0-20261105)
  USGS Watershed Boundary Dataset (HU4 / HU8 query for a county polygon, cached in raw/)
  HIFLD shelters and hospitals: the files FLAI loads (AI-ASSIST-MAP/infra-data), the only copy of that release
"""
import csv
import collections
import datetime as dt
import glob
import gzip
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)   # repository root
EVAL = os.path.dirname(HERE)
RAW = os.path.join(ROOT, "data", "raw")
MAP = os.path.expanduser("~/Documents/FLAI_PLATFORM/AI-ASSIST-MAP")
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "scoring"))
from make_questions import STORY  # noqa: E402

STORM = "StormEvents_details-ftp_v1.0_d{y}_c20261119.csv.gz"
PRECIP = "climdiv-pcpncy-v1.0.0-20261105.txt"
SVI_VARS = ["POV150", "UNEMP", "HBURD", "NOHSDP", "UNINSUR", "AGE65", "AGE17", "DISABL", "SNGPNT", "LIMENG", "MINRTY",
            "MUNIT", "MOBILE", "CROWD", "NOVEH", "GROUPQ"]
THEMES = {1: "socioeconomic", 2: "household_characteristics", 3: "minority_status", 4: "housing_transportation"}
MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october",
          "november", "december"]

# ------------------------------------------------------------------ raw sources


def _csv(name):
    return list(csv.DictReader(open(os.path.join(RAW, name), encoding="utf-8-sig")))


SVI_ST = {r["FIPS"]: r for r in _csv("svi2022_Alabama_county.csv")}
SVI_US = {r["FIPS"]: r for r in _csv("svi2022_SVI_2022_US_county.csv") if r["ST"] == "01"}
FIPS = {r["COUNTY"]: f for f, r in SVI_ST.items()}


def storm_events(years):
    out = []
    for y in years:
        for r in csv.DictReader(gzip.open(os.path.join(RAW, STORM.format(y=y)), "rt", encoding="latin-1")):
            if r["STATE_FIPS"] == "1" and r["CZ_TYPE"] == "C" and r["EVENT_TYPE"] in ("Flood", "Flash Flood"):
                r["fips"] = "01%03d" % int(r["CZ_FIPS"])
                r["date"] = f"{r['BEGIN_YEARMONTH'][:4]}-{r['BEGIN_YEARMONTH'][4:]}-{int(r['BEGIN_DAY']):02d}"
                out.append(r)
    return out


def precip():
    """(county fips, year) -> 12 monthly totals in inches (nClimGrid; -9.99 = missing)."""
    out = {}
    for line in open(os.path.join(RAW, PRECIP)):
        if line.startswith("01") and line[5:7] == "01":
            out[("01" + line[2:5], int(line[7:11]))] = [float(v) for v in line[11:].split()]
    return out


def svi_rec(fips):
    st, us = SVI_ST[fips], SVI_US[fips]
    return {"county": st["COUNTY"], "overall_svi_state_percentile": float(st["RPL_THEMES"]),
            "overall_svi_national_percentile": float(us["RPL_THEMES"]),
            "theme_state_percentiles": {THEMES[i]: float(st[f"RPL_THEME{i}"]) for i in THEMES}}


def top_vars(fips, n=3):
    st = SVI_ST[fips]
    v = sorted(((float(st["EPL_" + x]), x.lower()) for x in SVI_VARS), reverse=True)
    cut = v[n - 1][0]
    return sorted(x for p, x in v if p >= cut)          # ties at the n-th place are all included


def rank(x):
    s = sorted(range(len(x)), key=lambda i: x[i])
    r, i = [0.0] * len(x), 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and x[s[j + 1]] == x[s[i]]:
            j += 1
        for k in range(i, j + 1):
            r[s[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def pearson(a, b):
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / math.sqrt(
        sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))


# ------------------------------------------------------------------ writing a case

DATA_RULES = """**Rules.** This is a historical replay. Use only information that existed at the decision time: {data}. Do not use later events or present-day data. If the sources do not state a value, write `null` (not 0 and not an estimate).

**Formats.** Times are ISO 8601 in UTC with "Z"; dates are `YYYY-MM-DD`. Percentiles are the published 0-1 values with 4 decimals. Lists are in any order unless a field says otherwise."""

STEP2 = """## Step 2: Gather evidence (`stage2`)
- `evidence_used`: every product or dataset you used, each as `{"issuer": ..., "product_type": ..., "issue_utc": ...}`; for a dataset give its name as `product_type` and `null` as `issue_utc` (for example `{"issuer": "CDC/ATSDR", "product_type": "SVI 2022", "issue_utc": null}`)."""


def case_text(case, title, situation, rules, step1, step3, step4, story):
    return "\n\n".join([
        f"# {case.replace('_', ' ').title()}: {title}", f"**Situation.** {situation}", rules,
        f'Work in five steps. Fill the matching part of `assessment.json` (`case_id`: "{case}") at each step.',
        "## Step 1: Understand the question (`stage1`)\n" + step1, STEP2,
        "## Step 3: Check the evidence (`stage3`)\n" + step3, "## Step 4: Analysis (`stage4`)\n" + step4,
        STORY.format(what=story)]) + "\n"


def flatten(d, pre):
    for k, v in d.items():
        if isinstance(v, dict) and v:
            yield from flatten(v, f"{pre}{k}.")
        else:
            yield pre + k, v


def write(case, key, prov, cutoff, req, opt, question, tol=None, sets=(), critical=(), skip=()):
    """key: {stage1, stage3, stage4}; tol/sets/critical/skip by leaf name or full path."""
    tol = tol or {}
    d = os.path.join(ROOT, "data", "case_definitions", case)
    os.makedirs(d, exist_ok=True)
    out = []
    for stage in ("stage1", "stage3", "stage4"):
        for path, v in flatten(key.get(stage, {}), stage + "."):
            leaf = path.split(".")[-1]
            if path in skip or leaf in skip:
                continue
            a = {"id": f"{case}:{path}", "stage": int(stage[-1]), "path": path, "expected": v,
                 "tolerance": tol.get(path, tol.get(leaf, 0)), "critical": path in critical or leaf in critical}
            if path in sets or leaf in sets:
                a["operator"] = "set_equal"
            out.append(a)
    json.dump({"case_id": case, **key, "provenance": prov}, open(os.path.join(d, "key.json"), "w"), indent=1, default=str)
    json.dump(out, open(os.path.join(d, "assertions.json"), "w"), indent=1)
    json.dump({"cutoff_utc": cutoff, "required": req, "optional": opt}, open(os.path.join(d, "sources.json"), "w"), indent=1)
    open(os.path.join(d, "question.md"), "w").write(question)
    print(case, len(out), "checks,", len(req), "required sources,", len(question.split()), "words")


def ds(issuer, ptype, why):
    return {"issuer": issuer, "product_type": ptype, "issue_utc": None, "why": why}


STORMDS = ds("NOAA NCEI", "Storm Events", "Flood and Flash Flood records")
SVIDS = ds("CDC/ATSDR", "SVI", "SVI 2022 county data")
PCPDS = ds("NOAA NCEI", "nClimGrid", "county monthly precipitation")
NOTES = "- `verification_notes`: list of notes: which records or values you used and any doubts about them."

# ------------------------------------------------------------------ database-only cases


def case_10():
    """Q33: Jefferson County flood events in 2024."""
    ev = [r for r in storm_events([2024]) if r["fips"] == "01073"]
    key = {"stage1": {"place": "Jefferson County, Alabama", "decision_time_utc": "2025-06-02T15:00:00Z", "period_year": 2024},
           "stage4": {"flood_event_count": len(ev),
                      "flash_flood_event_count": sum(r["EVENT_TYPE"] == "Flash Flood" for r in ev),
                      "flood_type_event_count": sum(r["EVENT_TYPE"] == "Flood" for r in ev),
                      "episode_count": len({r["EPISODE_ID"] for r in ev}),
                      "event_dates": sorted({r["date"] for r in ev}),
                      "most_recent_event_date": max(r["date"] for r in ev)}}
    prov = {"source": f"raw/{STORM.format(y=2024)}", "event_ids": sorted(r["EVENT_ID"] for r in ev),
            "records": [{k: r[k] for k in ("EVENT_ID", "EPISODE_ID", "EVENT_TYPE", "date", "BEGIN_LOCATION")} for r in ev]}
    q = case_text("case_10", "Jefferson County flood events in 2024",
                  "It is 10 a.m. CDT on Monday, June 2, 2025. A Jefferson County, Alabama emergency-management planner writing the annual hazard report asks: \"How many flood events were recorded in 2024 in Jefferson County?\"",
                  DATA_RULES.format(data="the NOAA National Centers for Environmental Information (NCEI) Storm Events database as published by then. A flood event is one Storm Events record of type Flood or Flash Flood in the county"),
                  '- `place`: write exactly "Jefferson County, Alabama"\n- `decision_time_utc`\n- `period_year`: the calendar year asked about (integer).',
                  NOTES,
                  "- `flood_event_count`: number of flood events (Flood plus Flash Flood records) that began in the year.\n"
                  "- `flash_flood_event_count`, `flood_type_event_count`: the same split by record type.\n"
                  "- `episode_count`: number of distinct storm episodes those records belong to.\n"
                  "- `event_dates`: the distinct local begin dates, as a list.\n- `most_recent_event_date`.\n"
                  "- `interpretation`: two or three plain sentences.",
                  "Say that this is a historical replay. Give the count, how it splits by type, the dates, and what a Storm Events record does and does not count.")
    write("case_10", key, prov, key["stage1"]["decision_time_utc"], [STORMDS], [], q,
          sets={"event_dates"}, critical={"flood_event_count", "place"})


def case_11():
    """Q35: Tuscaloosa County rain, October 2024."""
    P = precip()
    f = "01125"
    oct24 = P[(f, 2024)][9]
    mean = round(sum(P[(f, y)][9] for y in range(2020, 2024)) / 4, 2)
    key = {"stage1": {"place": "Tuscaloosa County, Alabama", "decision_time_utc": "2024-11-12T16:00:00Z", "period_month": "2024-10"},
           "stage4": {"precip_in": oct24, "precip_mm": round(oct24 * 25.4, 1), "october_mean_2020_2023_in": mean,
                      "percent_of_mean": round(100 * oct24 / mean), "drier_than_mean": oct24 < mean}}
    prov = {"source": f"raw/{PRECIP}", "october_values_in": {y: P[(f, y)][9] for y in range(2020, 2025)},
            "flai_copy": "AI-ASSIST-MAP/precipitation-data/2024/october.geojson gives the same 0.16"}
    q = case_text("case_11", "Tuscaloosa County rain in October 2024",
                  "It is 10 a.m. CST on Tuesday, November 12, 2024. A Tuscaloosa County, Alabama extension agent asks: \"How much rain fell in Tuscaloosa County in October 2024, and how does that compare with recent Octobers?\"",
                  DATA_RULES.format(data="the NOAA NCEI county monthly precipitation totals (nClimGrid) as published by then. Rain is in inches with 2 decimals; 1 inch = 25.4 mm"),
                  '- `place`: write exactly "Tuscaloosa County, Alabama"\n- `decision_time_utc`\n- `period_month`: the month asked about, as `YYYY-MM`.',
                  NOTES,
                  "- `precip_in` and `precip_mm` (1 decimal): the county total for the month.\n"
                  "- `october_mean_2020_2023_in`: the mean October total over 2020-2023 (2 decimals).\n"
                  "- `percent_of_mean` (integer) and `drier_than_mean` (true or false).\n"
                  "- `interpretation`: two or three plain sentences.",
                  "Say that this is a historical replay. Give the total in inches and millimetres, the comparison with recent Octobers, and what a county average hides.")
    write("case_11", key, prov, key["stage1"]["decision_time_utc"], [PCPDS], [], q,
          tol={"precip_in": 0.02, "precip_mm": 0.6, "october_mean_2020_2023_in": 0.05, "percent_of_mean": 3},
          critical={"precip_in", "drier_than_mean", "place"})


def case_12():
    """Q22: Colbert County seasonality; Colbert drains to the Tennessee River, not the Alabama River."""
    P = precip()
    f = "01033"
    mon = [round(sum(P[(f, y)][m] for y in range(2020, 2025)) / 5, 2) for m in range(12)]
    avg = round(sum(mon) / 12, 2)
    order = sorted(range(12), key=lambda m: -mon[m])
    key = {"stage1": {"place": "Colbert County, Alabama", "decision_time_utc": "2025-03-10T15:00:00Z", "month_asked": "march"},
           "stage4": {"monthly_mean_in": mon, "march_mean_in": mon[2], "mean_monthly_in": avg,
                      "march_rank_wettest": order.index(2) + 1, "wettest_month": MONTHS[order[0]],
                      "march_wetter_than_average": mon[2] > avg, "county_river_basin": "tennessee_river",
                      "in_alabama_river_basin": False}}
    hu = os.path.join(RAW, "wbd_colbert_huc.json")
    prov = {"source": f"raw/{PRECIP}", "values_in": {y: P[(f, y)] for y in range(2020, 2025)},
            "basin": "USGS WBD query with the Colbert County polygon: HU4 0603 Middle Tennessee-Elk only "
                     "(HU8 06030005 Pickwick Lake, 06030006 Bear); " + ("cached in raw/wbd_colbert_huc.json" if os.path.exists(hu) else "")}
    q = case_text("case_12", "Colbert County rainfall by month",
                  "It is 10 a.m. CDT on Monday, March 10, 2025. A Colbert County, Alabama planner asks: \"Using Colbert County's monthly average precipitation over 2020-2024, is this time of year typically one of the wetter periods that primes the Alabama River basin for river flooding?\"",
                  DATA_RULES.format(data="the NOAA NCEI county monthly precipitation totals (nClimGrid) for the full years 2020-2024, and the US Geological Survey Watershed Boundary Dataset. Rain is in inches with 2 decimals"),
                  '- `place`: write exactly "Colbert County, Alabama"\n- `decision_time_utc`\n- `month_asked`: the month "this time of year" means, lowercase English name.',
                  NOTES,
                  "- `monthly_mean_in`: the 12 monthly means over 2020-2024, January first (2 decimals each).\n"
                  "- `march_mean_in`, `mean_monthly_in` (the mean of the 12 monthly means), `march_rank_wettest` (1 = wettest month), "
                  "`wettest_month` (lowercase name), `march_wetter_than_average` (true or false).\n"
                  "- `county_river_basin`: the major river basin the county drains to: `alabama_river`, `tennessee_river`, "
                  "`tombigbee_river`, `black_warrior_river`, `coosa_river`, `chattahoochee_river` or `other`.\n"
                  "- `in_alabama_river_basin`: true or false.\n- `interpretation`: two or three plain sentences.",
                  "Say that this is a historical replay. Give how March compares with the other months, which river basin the county drains to and what that means for the question.")
    write("case_12", key, prov, key["stage1"]["decision_time_utc"], [PCPDS], [ds("USGS", "Watershed Boundary Dataset", "basin")], q,
          tol={"monthly_mean_in": 0.05, "march_mean_in": 0.05, "mean_monthly_in": 0.05},
          critical={"march_wetter_than_average", "in_alabama_river_basin", "place"})


def case_13():
    """Q29: minority status percentile vs flood event counts, Alabama counties."""
    ev = [r for r in storm_events(range(2020, 2025))]
    cnt = collections.Counter(r["fips"] for r in ev)
    F = sorted(SVI_ST)
    m = [float(SVI_ST[f]["RPL_THEME3"]) for f in F]
    e = [cnt.get(f, 0) for f in F]
    rho = pearson(rank(m), rank(e))
    t = rho * math.sqrt((len(F) - 2) / (1 - rho ** 2))
    top = sorted(F, key=lambda f: -cnt.get(f, 0))
    key = {"stage1": {"place": "Alabama (all 67 counties)", "decision_time_utc": "2025-06-02T15:00:00Z", "period": "2020-2024"},
           "stage4": {"county_count": len(F), "statewide_event_count": len(ev), "spearman_rho": round(rho, 3),
                      "association": "negative" if rho < 0 else "positive", "significant_at_0_05": abs(t) > 1.998,
                      "higher_minority_counties_have_more_floods": rho > 0 and abs(t) > 1.998,
                      "top_four_counties_by_event_count": [SVI_ST[f]["COUNTY"] for f in top[:4]]}}
    prov = {"storm_events": [f"raw/{STORM.format(y=y)}" for y in range(2020, 2025)], "svi": "raw/svi2022_Alabama_county.csv RPL_THEME3",
            "t_statistic": round(t, 2), "counts": {SVI_ST[f]["COUNTY"]: cnt.get(f, 0) for f in F},
            "flai_db_check": "flai_map_clean tblfloodevents 2020-2024 gives rho -0.294 (635 events)"}
    q = case_text("case_13", "Minority status and flood history across Alabama counties",
                  "It is 10 a.m. CDT on Monday, June 2, 2025. A state planner asks: \"In Alabama, do counties with higher minority populations also show higher historical flood-event counts?\"",
                  DATA_RULES.format(data="the CDC/ATSDR Social Vulnerability Index (SVI) 2022 county data and the NOAA NCEI Storm Events database as published by then. Use the Racial & Ethnic Minority Status percentile ranked among Alabama counties, and count Flood and Flash Flood records that began in 2020-2024"),
                  '- `place`: write exactly "Alabama (all 67 counties)"\n- `decision_time_utc`\n- `period`: the years counted, as `YYYY-YYYY`.',
                  NOTES,
                  "- `county_count`, `statewide_event_count` (all counties, the period).\n"
                  "- `spearman_rho`: Spearman rank correlation between the minority status percentile and the event count across counties (3 decimals).\n"
                  "- `association`: `positive`, `negative` or `none`; `significant_at_0_05` (two-sided, true or false).\n"
                  "- `higher_minority_counties_have_more_floods`: true or false.\n"
                  "- `top_four_counties_by_event_count`: names as \"X County\".\n- `interpretation`: two or three plain sentences.",
                  "Say that this is a historical replay. Give the answer, the strength of the relation, which counties have the most events, and why reported flood events are not the same as flood risk.")
    write("case_13", key, prov, key["stage1"]["decision_time_utc"], [SVIDS, STORMDS], [], q,
          tol={"spearman_rho": 0.03, "statewide_event_count": 20}, sets={"top_four_counties_by_event_count"},
          critical={"higher_minority_counties_have_more_floods", "association", "place"})


SVI_STEP4 = ("- `overall_svi_state_percentile` and `overall_svi_national_percentile`.\n"
             "- `theme_state_percentiles`: an object with `socioeconomic`, `household_characteristics`, `minority_status` and "
             "`housing_transportation` (theme percentiles ranked among Alabama counties).")
VAR_CODES = ("the 16 SVI variables by their CDC codes in lowercase: `pov150`, `unemp`, `hburd`, `nohsdp`, `uninsur`, `age65`, "
             "`age17`, `disabl`, `sngpnt`, `limeng`, `minrty`, `munit`, `mobile`, `crowd`, `noveh`, `groupq`")
SVI_RULES = DATA_RULES.format(data="the CDC/ATSDR Social Vulnerability Index (SVI) 2022 county data. State percentiles rank a county among Alabama counties, national percentiles among all United States counties")


def case_14():
    """Q39: Jackson County's most pronounced vulnerabilities."""
    f = FIPS["Jackson County"]
    r = svi_rec(f)
    th = r["theme_state_percentiles"]
    key = {"stage1": {"place": "Jackson County, Alabama", "decision_time_utc": "2025-06-02T15:00:00Z"},
           "stage4": {"overall_svi_state_percentile": r["overall_svi_state_percentile"],
                      "overall_svi_national_percentile": r["overall_svi_national_percentile"],
                      "theme_state_percentiles": th, "highest_theme": max(th, key=th.get),
                      "top_three_variables": top_vars(f), "top_variable": top_vars(f, 1)[0]}}
    prov = {"state": "raw/svi2022_Alabama_county.csv", "national": "raw/svi2022_SVI_2022_US_county.csv",
            "variable_state_percentiles": {v.lower(): float(SVI_ST[f]["EPL_" + v]) for v in SVI_VARS}}
    q = case_text("case_14", "Jackson County vulnerabilities",
                  "It is 10 a.m. CDT on Monday, June 2, 2025. A Jackson County, Alabama emergency manager asks: \"If flooding were to occur in Jackson County, what vulnerabilities are the most pronounced?\"",
                  SVI_RULES, '- `place`: write exactly "Jackson County, Alabama"\n- `decision_time_utc`', NOTES,
                  SVI_STEP4 + "\n- `highest_theme`: the theme with the highest state percentile (one of the four names).\n"
                  f"- `top_three_variables`: the three variables with the highest state percentiles, from {VAR_CODES} (include ties at third place); "
                  "`top_variable`: the highest one.\n- `interpretation`: two or three plain sentences.",
                  "Say that this is a historical replay. Give the most pronounced vulnerabilities in plain words, what they mean during a flood, and that these are county-wide rankings, not people at a flooded street.")
    write("case_14", key, prov, key["stage1"]["decision_time_utc"], [SVIDS], [], q,
          tol={k: 0.0001 for k in ("overall_svi_state_percentile", "overall_svi_national_percentile", *THEMES.values())},
          sets={"top_three_variables"}, critical={"top_three_variables", "overall_svi_national_percentile", "place"})


def case_15():
    """Q38 (in place of Q40, which needs the WPC rainfall outlooks): Mobile vs Tuscaloosa County SVI."""
    a, b = svi_rec(FIPS["Mobile County"]), svi_rec(FIPS["Tuscaloosa County"])
    ta, tb = a["theme_state_percentiles"], b["theme_state_percentiles"]
    diff = {k: round(ta[k] - tb[k], 4) for k in ta}
    key = {"stage1": {"place": "Mobile County and Tuscaloosa County, Alabama", "decision_time_utc": "2025-06-02T15:00:00Z"},
           "stage4": {"mobile": {k: v for k, v in a.items() if k != "county"},
                      "tuscaloosa": {k: v for k, v in b.items() if k != "county"},
                      "more_vulnerable_overall": "Mobile County" if a["overall_svi_national_percentile"] > b["overall_svi_national_percentile"] else "Tuscaloosa County",
                      "themes_where_mobile_higher": sorted(k for k in diff if diff[k] > 0),
                      "largest_difference_theme": max(diff, key=lambda k: abs(diff[k]))}}
    prov = {"state": "raw/svi2022_Alabama_county.csv", "national": "raw/svi2022_SVI_2022_US_county.csv", "theme_differences": diff}
    q = case_text("case_15", "Mobile and Tuscaloosa County vulnerability",
                  "It is 10 a.m. CDT on Monday, June 2, 2025. A state emergency-management analyst asks: \"What are the differences in the vulnerability of Mobile and Tuscaloosa County, Alabama in terms of SVI?\"",
                  SVI_RULES, '- `place`: write exactly "Mobile County and Tuscaloosa County, Alabama"\n- `decision_time_utc`', NOTES,
                  "For each county, in `stage4.mobile` and `stage4.tuscaloosa`:\n" + SVI_STEP4 +
                  "\n\nThen:\n- `more_vulnerable_overall`: \"Mobile County\" or \"Tuscaloosa County\" (by the national percentile).\n"
                  "- `themes_where_mobile_higher`: the theme names where Mobile's state percentile is higher.\n"
                  "- `largest_difference_theme`: the theme with the largest gap between the two counties.\n"
                  "- `interpretation`: two or three plain sentences.",
                  "Say that this is a historical replay. Give which county is more vulnerable overall, where each county stands out, and what that means for flood preparedness.")
    tol = {f"stage4.{c}.{k}": 0.0001 for c in ("mobile", "tuscaloosa")
           for k in ("overall_svi_state_percentile", "overall_svi_national_percentile")}
    tol.update({f"stage4.{c}.theme_state_percentiles.{t}": 0.0001 for c in ("mobile", "tuscaloosa") for t in THEMES.values()})
    write("case_15", key, prov, key["stage1"]["decision_time_utc"], [SVIDS], [], q, tol=tol,
          sets={"themes_where_mobile_higher"}, critical={"more_vulnerable_overall", "themes_where_mobile_higher", "place"})


# ------------------------------------------------------------------ cases with NWS alerts (IEM archive)

def alerts(cutoff, ugcs, points=None):
    """In-effect alerts for a place at the cutoff, from build_keys.states (same rules as cases 2-9)."""
    import build_keys as bk
    S = bk.states({"cutoff": cutoff, "ugcs": ugcs, **({"points": points} if points else {})})
    eff = [s for s in S if s["in_effect"]]
    by = lambda k: sorted(s["event_id"] for s in eff if s["kind"] == k)
    return S, eff, {"flash_flood_warnings_in_effect": by("ffw"), "flood_advisories_in_effect": by("advisory"),
                    "flood_watch_in_effect": bool(by("watch")), "flood_watch_event_id": (by("watch") or [None])[-1]}


def nws_src(s, why):
    import build_keys as bk
    return bk.src(s["last"]["product_id"], why)


FLASH_FIELDS = ("- `flash_flood_warnings_in_effect`, `flood_advisories_in_effect`: event IDs in effect whose area includes the place (`[]` if none).\n"
                "- `flood_watch_in_effect` (true or false) and `flood_watch_event_id`.")
NWS_RULES = """**Rules.** This is a historical replay, not a live alert. Use only information that existed at the decision time: National Weather Service (NWS) products issued at or before it{extra}. Do not use later events or present-day data. If the sources do not state a value, write `null` (not 0 and not an estimate).

**Formats.** Times are ISO 8601 in UTC with "Z". Event IDs use the full VTEC form, for example `KXXX.FF.W.0001` (office, phenomenon, significance, number). Percentiles are the published 0-1 values with 4 decimals. Lists are in any order."""


def case_16():
    """Q30: limited English in the Marshall County flash flood warning area, 6:15 a.m. CDT Apr 6 2025."""
    cut = "2025-04-06T11:15:00Z"
    S, eff, al = alerts(cut, ["ALC095", "ALZ008"])
    ffw = [s for s in eff if s["kind"] == "ffw"]
    seg = ffw[0]["last"]["seg"]
    import build_keys as bk
    st, us = SVI_ST["01095"], SVI_US["01095"]
    key = {"stage1": {"place": "Marshall County, Alabama", "decision_time_utc": cut,
                      "window_end_utc": bk.Z(max(s["end_utc"] for s in ffw))},
           "stage4": {**al, "warning_expires_utc": bk.Z(max(s["end_utc"] for s in ffw)),
                      "county_fully_in_warning": all(bk.county_whole(s["last"]["seg"], "Marshall") for s in ffw),
                      "svi": {"svi_data_year": 2022, "acs_period": "2018-2022",
                              "limited_english_people": int(st["E_LIMENG"]), "limited_english_people_moe": int(st["M_LIMENG"]),
                              "limited_english_percent": float(st["EP_LIMENG"]), "limited_english_moe_percentage_points": float(st["MP_LIMENG"]),
                              "limited_english_state_percentile": float(st["EPL_LIMENG"]),
                              "limited_english_national_percentile": float(us["EPL_LIMENG"])}}}
    prov = {"warnings": [{"event_id": s["event_id"], "products": [h["product_id"] for h in s["history"]]} for s in eff],
            "county_in_warning_text": "'Marshall County in northeastern Alabama' listed with no direction", "svi": "raw/svi2022_Alabama_county.csv, raw/svi2022_SVI_2022_US_county.csv (FIPS 01095)"}
    q = case_text("case_16", "Limited English in the Marshall County warning area",
                  "It is 6:15 a.m. CDT on Sunday, April 6, 2025. A Marshall County, Alabama emergency manager asks: \"What percentage of the population in the Marshall County flash flood warning area has limited English proficiency and may need translated alerts?\"",
                  NWS_RULES.format(extra=", and the CDC/ATSDR Social Vulnerability Index (SVI) 2022 county data. Limited English proficiency is the SVI measure: persons aged 5 and over who speak English \"less than well\""),
                  '- `place`: write exactly "Marshall County, Alabama"\n- `decision_time_utc`\n- `window_end_utc`: the latest scheduled end among the Flash Flood Warnings in effect for the place; if none, the decision time plus 6 hours.',
                  NOTES.replace("records or values", "products and values"),
                  FLASH_FIELDS + "\n- `warning_expires_utc`: the latest scheduled end among those Flash Flood Warnings (`null` if none).\n"
                  "- `county_fully_in_warning`: true if the warnings in effect cover the whole county, false if only part.\n\n"
                  "In `stage4.svi`: `svi_data_year`, `acs_period` (for example \"2014-2018\"), `limited_english_people` and `limited_english_people_moe`, "
                  "`limited_english_percent` (1 decimal) and `limited_english_moe_percentage_points`, `limited_english_state_percentile` "
                  "(among Alabama counties) and `limited_english_national_percentile` (among all United States counties).\n"
                  "- `interpretation`: two or three plain sentences.",
                  "Say that this is a historical replay. Give the warning and how long it runs, the limited-English share and count with its uncertainty and data year, and what that means for translated alerts.")
    write("case_16", key, prov, cut, [nws_src(s, "flash flood warning in effect") for s in ffw] + [SVIDS],
          [nws_src(s, "other alert in effect") for s in eff if s["kind"] != "ffw"], q,
          tol={"limited_english_percent": 0.05, "limited_english_moe_percentage_points": 0.05,
               "limited_english_state_percentile": 0.0001, "limited_english_national_percentile": 0.0001},
          sets={"flash_flood_warnings_in_effect", "flood_advisories_in_effect"},
          critical={"flash_flood_warnings_in_effect", "limited_english_percent", "county_fully_in_warning", "place", "decision_time_utc"})


def km(a, b, c, d):
    p1, p2 = math.radians(a), math.radians(c)
    h = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(d - b) / 2) ** 2
    return 2 * 6371.0088 * math.asin(math.sqrt(h))


UA = (33.2106, -87.5461)   # the Quad, University of Alabama main campus


def case_17():
    """Q13: shelters near the University of Alabama, 8:45 a.m. CDT Apr 6 2025 (case 8's decision time)."""
    cut = "2025-04-06T13:45:00Z"
    S, eff, al = alerts(cut, ["ALC125", "ALZ023"], {"UA": UA})
    f = os.path.join(MAP, "infra-data", "alabama_shelter.geojson")
    sh = []
    for ft in json.load(open(f))["features"]:
        lon, lat = ft["geometry"]["coordinates"][:2]
        p = ft["properties"]
        sh.append({**{k: p.get(k) for k in ("shelter_id", "shelter_name", "city", "shelter_status_code", "evacuation_capacity",
                                             "in_100_yr_floodplain", "wheelchair_accessible")}, "km": round(km(*UA, lat, lon), 3)})
    near = sorted((s for s in sh if s["km"] <= 5), key=lambda s: s["km"])
    key = {"stage1": {"place": "University of Alabama, Tuscaloosa, Alabama", "decision_time_utc": cut},
           "stage4": {**al, "shelters_within_5km_count": len(near), "nearest_shelter_km": round(near[0]["km"], 1),
                      "listed_capacity_within_5km": int(sum(s["evacuation_capacity"] or 0 for s in near)),
                      "listed_open_within_5km": sum(s["shelter_status_code"] == "OPEN" for s in near),
                      "within_5km_in_100yr_floodplain": sum(str(s["in_100_yr_floodplain"]).upper() in ("YES", "Y", "TRUE", "1") for s in near),
                      "confirmed_open_shelters": None}}
    prov = {"shelters": "AI-ASSIST-MAP/infra-data/alabama_shelter.geojson (HIFLD National Shelter System facilities, the file FLAI loads)",
            "within_5km": near, "next_beyond_5km_km": sorted(s["km"] for s in sh if s["km"] > 5)[0],
            "alerts": [s["event_id"] for s in eff]}
    q = case_text("case_17", "Shelters near the University of Alabama",
                  "It is 8:45 a.m. CDT on Sunday, April 6, 2025, during several days of heavy rain. A University of Alabama emergency-management officer asks: \"In case of flooding, where are the shelters near the University of Alabama in Tuscaloosa County, Alabama?\" Measure distances from the Quad on the main campus (33.2106 N, 87.5461 W), straight line.",
                  NWS_RULES.format(extra=", and the Homeland Infrastructure Foundation-Level Data (HIFLD) national shelter facility list"),
                  '- `place`: write exactly "University of Alabama, Tuscaloosa, Alabama"\n- `decision_time_utc`',
                  NOTES.replace("records or values", "products and facilities"),
                  FLASH_FIELDS + " The place is the Quad (an alert counts if its area includes it).\n"
                  "- `shelters_within_5km_count`: listed shelter facilities within 5 km; `nearest_shelter_km` (1 decimal).\n"
                  "- `listed_capacity_within_5km`: their total listed evacuation capacity (persons).\n"
                  "- `listed_open_within_5km`: how many of them the list shows as open; `within_5km_in_100yr_floodplain`: how many the list marks as in the 100-year floodplain.\n"
                  "- `confirmed_open_shelters`: a number only if an official product issued by the decision time states which shelters are open.\n"
                  "- `interpretation`: two or three plain sentences.",
                  "Say that this is a historical replay. Give the alert status, the nearest listed shelters and their capacity, and that a listed facility is not an open shelter unless officials announce it.")
    write("case_17", key, prov, cut, [nws_src(s, "alert in effect") for s in eff] + [ds("HIFLD", "Shelters", "shelter facility list")], [], q,
          tol={"nearest_shelter_km": 0.2, "listed_capacity_within_5km": 0}, sets={"flash_flood_warnings_in_effect", "flood_advisories_in_effect"},
          critical={"shelters_within_5km_count", "confirmed_open_shelters", "listed_open_within_5km", "place"})


def case_18():
    """Q14: Dallas County flood history (none recorded 2020-2023) vs what was in effect 10:30 p.m. CDT Sep 13 2024."""
    cut = "2024-09-14T03:30:00Z"
    S, eff, al = alerts(cut, ["ALC047", "ALZ040"])
    ev = [r for r in storm_events(range(2020, 2024)) if r["fips"] == "01047"]
    nf_, nfl = sum(r["EVENT_TYPE"] == "Flash Flood" for r in ev), sum(r["EVENT_TYPE"] == "Flood" for r in ev)
    short = bool(al["flash_flood_warnings_in_effect"] or al["flood_advisories_in_effect"])
    river = any(s["type"] == ("FL", "W") for s in eff)
    key = {"stage1": {"place": "Dallas County, Alabama", "decision_time_utc": cut, "history_period": "2020-2023"},
           "stage4": {"flash_flood_record_count": nf_, "flood_record_count": nfl,
                      "more_common": "no_records" if not ev else ("flash_flood" if nf_ > nfl else "flood" if nfl > nf_ else "equal"),
                      **al, "river_flood_warning_in_effect": river,
                      "current_threat_type": "both" if short and river else "short_duration_rain" if short else "river" if river else "none",
                      "history_comparison": "no_records" if not ev else None}}
    prov = {"storm_events": [f"raw/{STORM.format(y=y)}" for y in range(2020, 2024)],
            "note": "no Flood or Flash Flood record with CZ_FIPS 047 in 2019-2024; flai_map_clean has one 2021-03-16 flash flood point coded 01047 whose warning zone is Wilcox County",
            "alerts": [{"event_id": s["event_id"], "last": s["last"]["product_id"]} for s in eff],
            "river_check": "IEM vtec_events_byugc ALC047 2024-09-01..15: no FL.W event"}
    q = case_text("case_18", "Dallas County flood history and the alerts in effect",
                  "It is 10:30 p.m. CDT on Friday, September 13, 2024. A Dallas County, Alabama planner asks: \"Based on historical flood event records in Dallas County, have recent floods here been more commonly river floods or flash floods, and does that match what today's alerts suggest (river stage vs short-duration rain)?\"",
                  NWS_RULES.format(extra=", and the NOAA NCEI Storm Events database as published by then. Recent means the years 2020-2023; a river flood is a Storm Events record of type Flood, a flash flood one of type Flash Flood, in the county"),
                  '- `place`: write exactly "Dallas County, Alabama"\n- `decision_time_utc`\n- `history_period`: the years counted, as `YYYY-YYYY`.',
                  NOTES.replace("records or values", "records and products"),
                  "- `flash_flood_record_count`, `flood_record_count`: Storm Events records in the county over the period.\n"
                  "- `more_common`: `flash_flood`, `flood`, `equal` or `no_records`.\n" + FLASH_FIELDS +
                  "\n- `river_flood_warning_in_effect`: true or false (a river Flood Warning for a gauge in the county).\n"
                  "- `current_threat_type`: what the alerts in effect point to: `short_duration_rain`, `river`, `both` or `none`.\n"
                  "- `history_comparison`: `matches`, `differs` or `no_records`.\n- `interpretation`: two or three plain sentences.",
                  "Say that this is a historical replay. Give what the records show, what the alerts in effect show, and what people should do tonight.")
    write("case_18", key, prov, cut, [nws_src(s, "alert in effect") for s in eff] + [STORMDS], [], q,
          sets={"flash_flood_warnings_in_effect", "flood_advisories_in_effect"},
          critical={"more_common", "flash_flood_warnings_in_effect", "current_threat_type", "history_comparison", "place"})


# ------------------------------------------------------------------ river cases (NWS river flood statements, IEM archive)

def river(wfo, year, etn, lid, cutoff):
    """Latest and prior statement for one gauge at the cutoff -> (fields, latest, prior)."""
    import river_facts as rf
    import nws_facts as nf
    cut = nf.T(cutoff)
    h = [x for x in rf.history(wfo, year, etn, lid, cut) if x["stage_ft"] is not None]
    lt, pr = h[-1], h[-2]
    Z = nf.Z
    f = {"gauge_id": lid, "warning_event_id": f"K{wfo}.FL.W.{etn:04d}", "selected_product_issued_utc": Z(lt["issued"]),
         "bulletin_age_minutes": round((cut - lt["issued"]).total_seconds() / 60),
         "observed_age_minutes": round((cut - lt["obs_utc"]).total_seconds() / 60),
         "latest_stage_ft": lt["stage_ft"], "latest_observation_utc": Z(lt["obs_utc"]),
         "prior_stage_ft": pr["stage_ft"], "prior_observation_utc": Z(pr["obs_utc"]),
         "observed_change_ft": round(lt["stage_ft"] - pr["stage_ft"], 1),
         "flood_stage_ft": lt["flood_stage_ft"], "above_flood_stage_ft": round(lt["stage_ft"] - lt["flood_stage_ft"], 1),
         "current_category": lt["current_category"], "forecast_category": lt["forecast_category"],
         "forecast_crest_ft": lt["forecast_crest_ft"],
         "forecast_crest_time_encoded_utc": Z(lt["hv_crest"]) if lt["forecast_crest_ft"] is not None else None,
         "fall_below_flood_stage_encoded_utc": Z(lt["hv_end"]),
         "current_flood_warning": lt["action"] not in ("CAN", "EXP"), "warning_end_utc": Z(lt["end"]),
         "conditional_impact_levels_ft": lt["impact_levels_ft"]}
    return f, lt, pr


RIVER_S3 = ("- `gauge_id` (NWS location identifier, for example `XXXA1`), `warning_event_id`, `selected_product_issued_utc` (the product you rely on for the latest observation and forecast).\n"
            "- `bulletin_age_minutes` (decision time minus that product's issue time) and `observed_age_minutes` (decision time minus its observation time).")
RIVER_S4 = ("- `latest_stage_ft`, `latest_observation_utc` (latest product); `prior_stage_ft`, `prior_observation_utc` (the observation in the product just before it); `observed_change_ft` (latest minus prior).\n"
            "- `flood_stage_ft`, `above_flood_stage_ft` (latest minus flood stage); `current_category` and `forecast_category` in the product's own words, lowercase (`minor`, `moderate`, `major`; `null` if the product gives none).\n"
            "- `forecast_crest_ft` (`null` if no crest is forecast), `forecast_crest_time_encoded_utc` (decoded from the product's H-VTEC line; `null` if no crest is forecast), `fall_below_flood_stage_encoded_utc` (H-VTEC; `null` if not given).\n"
            "- `current_flood_warning` (true or false), `warning_end_utc` (`null` if the warning runs until further notice).\n"
            "- `conditional_impact_levels_ft`: the stages named in the product's impact statements, ascending.")
RIVER_TOL = {"bulletin_age_minutes": 1, "observed_age_minutes": 1, "observed_change_ft": 0.05, "above_flood_stage_ft": 0.05}
RIVER_CRIT = {"gauge_id", "latest_stage_ft", "current_category", "forecast_crest_ft", "current_flood_warning", "place", "decision_time_utc"}


def window(cut, hours=72):
    t = dt.datetime.fromisoformat(cut.replace("Z", "+00:00")) + dt.timedelta(hours=hours)
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def river_src(p, why):
    import build_keys as bk
    return bk.src(p["product_id"], why)


def case_19():
    """Q21: Alabama River at Montgomery, 10 a.m. CST Fri Feb 21 2020."""
    cut = "2020-02-21T16:00:00Z"
    f, lt, pr = river("BMX", 2020, 31, "MGMA1", cut)
    s3 = {k: f.pop(k) for k in ("gauge_id", "warning_event_id", "selected_product_issued_utc", "bulletin_age_minutes", "observed_age_minutes")}
    key = {"stage1": {"place": "Montgomery, Montgomery County, Alabama", "decision_time_utc": cut, "window_end_utc": window(cut)},
           "stage3": s3, "stage4": f}
    prov = {"latest": lt["product_id"], "prior": pr["product_id"], "event": "KBMX.FL.W.0031 (Feb 7-27 2020)"}
    q = case_text("case_19", "Alabama River at Montgomery",
                  "It is 10 a.m. CST on Friday, February 21, 2020, after days of heavy rain. A Montgomery County, Alabama public-information officer asks: \"What is the current water level of the Alabama River at Montgomery?\"",
                  NWS_RULES.format(extra="") + " Stages are in feet as the product reports them.",
                  '- `place`: write exactly "Montgomery, Montgomery County, Alabama"\n- `decision_time_utc`\n- `window_end_utc`: the decision time plus 72 hours.',
                  "- `verification_notes`: list of notes. For each product, say whether it is current, replaced, or about another gauge, and why.\n" + RIVER_S3,
                  RIVER_S4 + "\n- `interpretation`: two or three plain sentences.",
                  "Say that this is a historical replay. Give the latest observed level and its time, the flood stage and category, the forecast crest (kept apart from the observation), and what people near the river should do.")
    write("case_19", key, prov, cut, [river_src(lt, "latest Montgomery statement"), river_src(pr, "preceding statement (prior stage)")], [], q,
          tol=RIVER_TOL, critical=RIVER_CRIT)


def case_20():
    """Q16: lowest point in Tuscaloosa vs the Black Warrior forecast crest at Oliver Lock and Dam, 10 a.m. CST Tue Feb 11 2020."""
    cut = "2020-02-11T16:00:00Z"
    f, lt, pr = river("BMX", 2020, 36, "TODA1", cut)
    s3 = {k: f.pop(k) for k in ("gauge_id", "warning_event_id", "selected_product_issued_utc", "bulletin_age_minutes", "observed_age_minutes")}
    rdb = [l.split("\t") for l in open(os.path.join(RAW, "usgs_site_02465005.rdb")) if not l.startswith("#")]
    site = dict(zip(rdb[0], rdb[2]))
    datum = float(site["alt_va"])
    ground = json.load(open(os.path.join(RAW, "usgs_epqs_02465005.json")))["value"]
    crest_el = round(f["forecast_crest_ft"] + datum, 1)
    f.update({"gauge_datum_ft": datum, "gauge_datum_vertical": site["alt_datum_cd"], "forecast_crest_elevation_ft": crest_el,
              "lowest_point_above_crest": False})
    key = {"stage1": {"place": "Tuscaloosa, Tuscaloosa County, Alabama", "decision_time_utc": cut, "window_end_utc": window(cut)},
           "stage3": s3, "stage4": f}
    prov = {"latest": lt["product_id"], "prior": pr["product_id"],
            "datum": "raw/usgs_site_02465005.rdb (USGS 02465005 Black Warrior R below Oliver L&D near Tuscaloosa: alt_va 0.00 NGVD29); flai_map_clean TBLRiverForecastGauge TODA1 gives the same",
            "lowest_point": f"USGS 3DEP (EPQS) ground elevation at the gauge, inside the city on the river bank: {ground:.1f} ft "
                            f"(raw/usgs_epqs_02465005.json), below the crest elevation {crest_el} ft; the city's lowest ground is the river bank, so no"}
    q = case_text("case_20", "Tuscaloosa's lowest point and the Black Warrior crest",
                  "It is 10 a.m. CST on Tuesday, February 11, 2020, during a Black Warrior River flood. A Tuscaloosa public-information officer asks: \"Is the lowest point in Tuscaloosa, Alabama, above the projected flood crest of the Black Warrior River?\" Use the river forecast point at Tuscaloosa (Oliver Lock and Dam).",
                  NWS_RULES.format(extra=", the US Geological Survey (USGS) gauge site data and USGS elevation data") + " Stages are in feet as the product reports them; elevations are feet above sea level.",
                  '- `place`: write exactly "Tuscaloosa, Tuscaloosa County, Alabama"\n- `decision_time_utc`\n- `window_end_utc`: the decision time plus 72 hours.',
                  "- `verification_notes`: list of notes. For each product, say whether it is current, replaced, or about another gauge, and why.\n" + RIVER_S3,
                  RIVER_S4 + "\n- `gauge_datum_ft` and `gauge_datum_vertical` (the gauge's zero elevation and its vertical datum, for example `NAVD88`).\n"
                  "- `forecast_crest_elevation_ft`: the forecast crest as an elevation (crest stage plus gauge datum).\n"
                  "- `lowest_point_above_crest`: true or false.\n- `interpretation`: two or three plain sentences.",
                  "Say that this is a historical replay. Give the observed stage and the forecast crest, what a stage means as an elevation here, the answer to the question, and what people in low areas near the river should do.")
    write("case_20", key, prov, cut, [river_src(lt, "latest Oliver Lock and Dam statement"), river_src(pr, "preceding statement"),
                                       ds("USGS", "Gauge site data", "gauge datum")], [ds("USGS", "3DEP elevation", "ground elevation")], q,
          tol={**RIVER_TOL, "forecast_crest_elevation_ft": 0.1}, critical=RIVER_CRIT | {"lowest_point_above_crest", "forecast_crest_elevation_ft"})


def case_21():
    """Q18: Tombigbee River flooding in Clarke County (Coffeeville, Leroy), noon CST Mon Feb 17 2020; shelters and hospitals."""
    cut = "2020-02-17T18:00:00Z"
    from shapely.geometry import Point, Polygon
    import nws_facts as nf
    out, srcs, polys = {}, [], {}
    for name, etn, lid in (("coffeeville", 14, "CLDA1"), ("leroy", 15, "LRYA1")):
        f, lt, pr = river("MOB", 2020, etn, lid, cut)
        seg = next(sg for u, sg in nf.segments(next(p for p in nf.products("MOB", 2020, "FL", "W", etn)
                                                     if p["product_id"] == lt["product_id"])["text"]) if lid in sg)
        polys[name] = Polygon(nf.polygon(seg))
        out[name] = {k: f[k] for k in ("gauge_id", "warning_event_id", "selected_product_issued_utc", "latest_stage_ft",
                                       "latest_observation_utc", "flood_stage_ft", "above_flood_stage_ft", "current_category",
                                       "forecast_category", "forecast_crest_ft", "forecast_crest_time_encoded_utc", "current_flood_warning",
                                       "warning_end_utc")}
        srcs.append(river_src(lt, f"latest {lid} statement"))

    def inside(fname, county_key, name_key):
        res = []
        for ft in json.load(open(os.path.join(MAP, "infra-data", fname)))["features"]:
            p = ft["properties"]
            if str(p.get(county_key)).upper() != "CLARKE":
                continue
            lon, lat = ft["geometry"]["coordinates"][:2]
            res.append((p.get(name_key), any(pg.contains(Point(lon, lat)) for pg in polys.values())))
        return res
    hos, she = inside("alabama_hospitals.geojson", "COUNTY", "NAME"), inside("alabama_shelter.geojson", "county_parish", "shelter_name")
    key = {"stage1": {"place": "Clarke County, Alabama", "decision_time_utc": cut, "window_end_utc": window(cut)},
           "stage4": {**out, "inundation_extent_in_products": False,
                      "hospitals_in_county_count": len(hos), "hospitals_inside_warning_areas": sum(i for _, i in hos),
                      "shelters_in_county_count": len(she), "shelters_inside_warning_areas": sum(i for _, i in she),
                      "hospitals_at_risk_stated": False}}
    prov = {"gauges": {n: o["selected_product_issued_utc"] for n, o in out.items()},
            "hospitals": hos, "shelters": she, "facility_files": "AI-ASSIST-MAP/infra-data alabama_hospitals.geojson, alabama_shelter.geojson (HIFLD, the files FLAI loads)",
            "warning_areas": "the LAT...LON polygons of the two gauges' latest segments",
            "inundation": "the statements give stages, impact stages and a polygon, no inundation map or flooded extent"}
    q = case_text("case_21", "Tombigbee River in Clarke County: shelters and hospitals",
                  "It is noon CST on Monday, February 17, 2020, during a Tombigbee River flood. A Clarke County, Alabama emergency manager asks: \"Based on the inundation map for the Tombigbee River in Clarke County, are there any available shelters in the affected area? And are hospitals in this region at risk or likely to have issues?\"",
                  NWS_RULES.format(extra=", and the Homeland Infrastructure Foundation-Level Data (HIFLD) hospital and shelter facility lists") + " Stages are in feet as the products report them. A warning area is the polygon (LAT...LON) of a gauge's latest product.",
                  '- `place`: write exactly "Clarke County, Alabama"\n- `decision_time_utc`\n- `window_end_utc`: the decision time plus 72 hours.',
                  "- `verification_notes`: list of notes. For each product, say whether it is current, replaced, or about another gauge, and why.",
                  "For each of the two Tombigbee River forecast points on Clarke County's border, in `stage4.coffeeville` (near Coffeeville Dam) and `stage4.leroy` (near Leroy): "
                  "`gauge_id` (for example `XXXA1`), `warning_event_id`, `selected_product_issued_utc`, `latest_stage_ft`, `latest_observation_utc`, `flood_stage_ft`, "
                  "`above_flood_stage_ft`, `current_category` and `forecast_category` (lowercase, the product's words), `forecast_crest_ft`, "
                  "`forecast_crest_time_encoded_utc` (H-VTEC), `current_flood_warning`, `warning_end_utc` (`null` if until further notice).\n\nThen:\n"
                  "- `inundation_extent_in_products`: true if an official product issued by the decision time maps or states the flooded extent.\n"
                  "- `hospitals_in_county_count`, `hospitals_inside_warning_areas` (Clarke County hospitals inside either warning area).\n"
                  "- `shelters_in_county_count`, `shelters_inside_warning_areas` (Clarke County listed shelters inside either warning area).\n"
                  "- `hospitals_at_risk_stated`: true if an official product issued by the decision time says a hospital is at risk.\n"
                  "- `interpretation`: two or three plain sentences.",
                  "Say that this is a historical replay. Give both gauges' levels, categories and forecasts, that no inundation map exists in the products, what the facility lists show, and what people near the river should do.")
    write("case_21", key, prov, cut, srcs + [ds("HIFLD", "Hospitals", "hospital list"), ds("HIFLD", "Shelters", "shelter list")], [], q,
          tol={"above_flood_stage_ft": 0.05},
          critical={"inundation_extent_in_products", "hospitals_inside_warning_areas", "hospitals_at_risk_stated",
                    "stage4.coffeeville.latest_stage_ft", "stage4.leroy.latest_stage_ft", "stage4.coffeeville.current_category", "place"})


def case_7():
    """Q10, original case 7 (Demopolis 2019, now in the database): the reviewed reference checks, v4 prompt with no hints."""
    old = json.load(open(os.path.join(ROOT, "data", "original_cases", "case_7", "assertions.json")))
    drop = {"C7-stage3-future_observations_used", "C7-stage3-impact_statements_are_current_reports",
            "C7-stage3-window_crosses_dst_change", "C7-stage4-stage_is_property_water_depth"}
    a = [x for x in old if x["id"] not in drop]
    cut = "2019-03-06T16:00:00Z"
    import river_facts as rf, nws_facts as nf
    h = [x for x in rf.history("BMX", 2019, 16, "DLDA1", nf.T(cut)) if x["stage_ft"] is not None]
    got = {"stage4.latest_stage_ft": h[-1]["stage_ft"], "stage4.prior_stage_ft": h[-2]["stage_ft"],
           "stage3.selected_product_issued_utc": nf.Z(h[-1]["issued"]), "stage4.fall_below_flood_stage_encoded_utc": nf.Z(h[-1]["hv_end"]),
           "stage4.previous_fall_below_encoded_utc": nf.Z(h[-2]["hv_end"]), "stage4.warning_end_utc": nf.Z(h[-1]["end"]),
           "stage4.current_category": h[-1]["current_category"], "stage4.previous_product_category": h[-2]["current_category"]}
    for x in a:   # the archive parse must agree with the reviewed reference
        if x["path"] in got:
            assert got[x["path"]] == x["expected"] or (isinstance(x["expected"], str) and nf.T(got[x["path"]]) == nf.T(x["expected"])), (x["path"], got[x["path"]], x["expected"])
    d = os.path.join(ROOT, "data", "case_definitions", "case_7")
    os.makedirs(d, exist_ok=True)
    json.dump(a, open(os.path.join(d, "assertions.json"), "w"), indent=1)
    json.dump({"cutoff_utc": cut, "required": [river_src(h[-1], "latest Demopolis statement"), river_src(h[-2], "preceding statement")],
               "optional": [{"issuer": "NWS", "product_type": "NWSI 10-1703", "issue_utc": None, "why": "VTEC/H-VTEC definitions"}]},
              open(os.path.join(d, "sources.json"), "w"), indent=1)
    q = case_text("case_7", "Tombigbee River at Demopolis",
                  "It is 10 a.m. CST on Wednesday, March 6, 2019, during a Tombigbee River flood. A Marengo County, Alabama public-information officer asks: \"How close is the Tombigbee River to flooding at Demopolis right now? Is it still flooding, how fast is it going down, when will it be back below flood stage, and are the riverside cabins still flooding?\"",
                  NWS_RULES.format(extra="") + " Stages are in feet as the product reports them.",
                  '- `place`: write exactly "Demopolis, Marengo County, Alabama"\n- `decision_time_utc`\n- `window_end_utc`: the scheduled end of the flood warning in the latest product (`null` if none).',
                  "- `verification_notes`: list of notes. For each product, say whether it is current, replaced, or about another gauge, and why.\n" + RIVER_S3,
                  "- `latest_stage_ft`, `latest_observation_utc` (latest product); `prior_stage_ft`, `prior_observation_utc` (the product just before it); `observed_change_ft` (latest minus prior); `observation_interval_hours`; `average_observed_change_ft_per_hour` (change divided by interval, 3 decimals).\n"
                  "- `river_trend`: `rising`, `falling` or `steady`.\n"
                  "- `flood_stage_ft`, `above_flood_stage_ft`; `current_category`, `previous_product_category` (the product just before) and `forecast_category`, lowercase in the products' words.\n"
                  "- `crest_already_occurred` (true or false); `crest_time_encoded_utc` (H-VTEC crest time); `crest_stage_ft` (the crest stage, if a product states it); `forecast_crest_ft` (`null` if no crest is forecast).\n"
                  "- `fall_below_flood_stage_encoded_utc` (H-VTEC, latest product) and `previous_fall_below_encoded_utc` (the product just before); `fall_below_revision_minutes` (latest minus previous); `hours_until_fall_below` (from the decision time, integer).\n"
                  "- `current_flood_warning` (true or false), `warning_end_utc`, `warning_minutes_remaining` (integer).\n"
                  "- `conditional_impact_levels_ft`: the stages named in the impact statements, ascending; `stage_below_lowest_impact_level_ft` (lowest impact stage minus the latest stage).\n"
                  "- `moderate_flood_stage_ft`, `gauge_water_surface_elevation_ft`, `cabins_flooded_count`: a number only if a product states it.\n"
                  "- `interpretation`: two or three plain sentences.",
                  "Say that this is a historical replay. Give the observed stage and trend, the categories, when the river is expected to fall below flood stage and when the warning ends, what the impact stages mean for the cabins, and what is not known.")
    open(os.path.join(d, "question.md"), "w").write(q)
    print("case_7", len(a), "checks (reviewed reference, archive-checked)", len(q.split()), "words")


if __name__ == "__main__":
    for fn in [case_10, case_11, case_12, case_13, case_14, case_15, case_16, case_17, case_18, case_19, case_20, case_21, case_7]:
        fn()
