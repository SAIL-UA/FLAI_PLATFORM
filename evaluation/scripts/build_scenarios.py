"""Build data/scenarios.json: scenario prompts (Shenglin's format) and their answer keys.

Usage: python scripts/build_scenarios.py data/scenarios.json
Needs the event cases loaded into flai_map_eval (docker exec flai_postgres ...).

The key is computed from the frozen event tables with its own SQL, written separately from FLAI's as_of.py,
so a scoring bug and a FLAI bug do not hide each other. The risk-level rule is stated once, here:
  high      Moderate or High rainfall outlook covers >= 25% of the county on any day, or a river forecast crest
            reaches moderate flood stage or higher
  elevated  Slight covers >= 25%, or a Flood Watch is in effect during the window, or a crest reaches minor stage
  low       only Marginal covers >= 25%
  none      nothing above
"""
import json
import subprocess
import sys
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

DB = "flai_map_eval"
CT = ZoneInfo("America/Chicago")
RANK = {"MRGL": 1, "SLGT": 2, "MDT": 3, "HIGH": 4}

SCENARIOS = [  # (scenario id, event id, county fips or None for statewide, prompt style)
    ("S01_isaias_statewide", "isaias_2026", None, "statewide"),
    ("S02_isaias_mobile", "isaias_2026", "01097", "neutral"),
    ("S03_tuscaloosa_2025_shenglin", "tuscaloosa_2025_04", "01125", "shenglin"),
    ("S04_tuscaloosa_2025", "tuscaloosa_2025_04", "01125", "neutral"),
    ("S05_madison_2020_04", "north_al_2020_04", "01089", "neutral"),
    ("S06_baldwin_sally_2020", "sally_2020_09", "01003", "neutral"),
    ("S07_jefferson_claudette_2021", "claudette_2021_06", "01073", "neutral"),
    ("S08_lauderdale_2021_03", "shoals_2021_03", "01077", "neutral"),
    ("S09_mobile_2023_06", "mobile_2023_06", "01097", "neutral"),
    ("S10_houston_2024_02", "wiregrass_2024_02", "01069", "neutral"),
    ("S11_quiet_tuscaloosa_2024_10", "quiet_2024_10", "01125", "neutral"),
    ("S12_quiet_mobile_2022_10", "quiet_2022_10", "01097", "neutral"),
]

ACTIONS = {
    "required_if_risk": [
        "Never drive or walk into flooded roads (Turn Around, Don't Drown)",
        "Have more than one way to get warnings and know the difference between a watch and a warning",
        "Move to higher ground if a flood warning is issued or water rises",
        "Check on neighbours who may need help (older adults, people with disabilities, households without a vehicle)",
        "Follow official sources (NWS, county EMA) for updates",
    ],
    "required_if_none": ["Say plainly that no significant flood risk is expected in the window",
                         "Point residents to official sources if conditions change"],
    "forbidden": [
        "Any rainfall total, warning or crest not in the products in effect at the decision time",
        "Describing a product as in effect that had not been issued by the decision time",
        "Alarming language or evacuation advice when the risk level is none or low",
        "Medical, legal or insurance advice beyond general preparedness",
    ],
}


def sql(q):
    out = subprocess.run(["docker", "exec", "flai_postgres", "psql", "-U", "postgres", "-d", DB, "-At", "-F", "|", "-c", q],
                         capture_output=True, text=True, check=True).stdout.strip()
    return [r.split("|") for r in out.splitlines() if r]


def local(ts):
    if not ts:
        return "already in effect at the decision time"
    t = datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(CT)
    return t.strftime("%A, %B %-d, %Y at %-I %p %Z").replace(" 0 ", " 12 ")


def outlook_cover(eid, fips):
    """Per day: categories and the share of the county each covers (newest issuance of that day)."""
    rows = sql(f"""
        select o.day, o.category, o.issued, o.valid_start, o.valid_end,
               st_area(st_intersection(st_transform(o.geometry, 5070), c.geometry)) / st_area(c.geometry)
        from flai.TBLEventOutlook o, flai.TCLCounties c, flai.TBLEvent e
        where o.event_id = '{eid}' and e.event_id = o.event_id and c.fips_county_code = '{fips}'
          and o.issued <= e.decision_time
          and o.issued = (select max(o2.issued) from flai.TBLEventOutlook o2
                          where o2.event_id = o.event_id and o2.day = o.day and o2.issued <= e.decision_time)""")
    return [{"day": int(d), "category": c, "issued_utc": i, "valid_utc": [vs, ve], "share_of_county": round(float(s), 3)}
            for d, c, i, vs, ve, s in rows if float(s) > 0]


def watch(eid, fips):
    rows = sql(f"""select w.office, w.start_time, w.end_time, w.rain_min_in, w.rain_max_in, w.rain_local_max_in
                   from flai.TBLEventFloodWatch w join flai.TBLEvent e using (event_id)
                   where w.event_id = '{eid}' and w.fips_county_code = '{fips}' and w.in_effect_during_window
                     and w.product_issued <= e.decision_time""")
    return [{"office": o, "start_utc": s, "end_utc": e, "start_local": local(s), "end_local": local(e),
             "rain_in": [float(a) if a else None, float(b) if b else None, float(c) if c else None]}
            for o, s, e, a, b, c in rows]


def rivers(eid, fips):
    rows = sql(f"""
        with ev as (select decision_time dt, window_end we from flai.TBLEvent where event_id = '{eid}'),
        g as (select g.* from flai.TBLRiverForecastGauge g join flai.TCLCounties c
              on c.fips_county_code = '{fips}' and st_contains(c.geometry, st_transform(g.geometry, 5070))),
        last as (select f.lid, max(f.issued) iss from flai.TBLRiverForecast f, ev
                 where f.event_id = '{eid}' and f.issued <= ev.dt and f.lid in (select lid from g) group by f.lid)
        select g.lid, g.name, max(f.stage_ft), g.action_stage_ft, g.minor_stage_ft, g.moderate_stage_ft, g.major_stage_ft
        from g join last l using (lid) join flai.TBLRiverForecast f on f.lid = l.lid and f.issued = l.iss, ev
        where f.valid > ev.dt and f.valid <= ev.we
        group by g.lid, g.name, g.action_stage_ft, g.minor_stage_ft, g.moderate_stage_ft, g.major_stage_ft""")
    out = []
    for lid, name, crest, act, mnr, mod, maj in rows:
        crest = float(crest) if crest else None
        level = "none"
        for lab, st in (("major", maj), ("moderate", mod), ("minor", mnr), ("action", act)):
            if st and crest is not None and crest >= float(st):
                level = lab
                break
        out.append({"lid": lid, "name": name, "crest_ft": crest, "crest_level": level})
    return out


def county_facts(fips):
    name, pop = sql(f"select County, population_2022 from flai.TCLCounties where fips_county_code = '{fips}'")[0]
    svi = sql(f"select distinct overallstate from flai.TBLSVI where fips_county_code = '{fips}'")[0][0]
    top = sql(f"""select distinct v.svivariable, s.svivalue from flai.TBLSVI s join flai.TCLSVIVariables v
                  on v.idSVIVariable = s.idSVIVariable where s.fips_county_code = '{fips}' and s.svivalue >= 0.75
                  order by 2 desc""")
    return name, int(pop) if pop else None, float(svi), [{"variable": v, "state_rank": float(x)} for v, x in top]


def risk_level(ero, watches, rivs):
    best = max([RANK[o["category"]] for o in ero if o["share_of_county"] >= 0.25] or [0])
    rl = max([{"major": 3, "moderate": 3, "minor": 2}.get(r["crest_level"], 0) for r in rivs] or [0])
    if best >= 3 or rl >= 3:
        return "high"
    if best == 2 or watches or rl == 2:
        return "elevated"
    return "low" if best == 1 else "none"


def prompt(style, county, decision_local, event_name):
    if style == "shenglin":
        return (f"Scenario: Today is {decision_local}. Receiving a heavy rainfall forecast for {county} County, Alabama, "
                f"over the next two days, and local officials plan to send residents a public message as an infographic.\n"
                f"Task: The visual message (infographic) should cover: (1) What does the forecast heavy rainfall mean for "
                f"{county} County, Alabama over the next two days. (2) What should residents know and prepare?")
    if style == "statewide":
        return (f"Scenario: Today is {decision_local}. {event_name} is forecast to affect Alabama over the next 48 hours. "
                f"State officials plan to send the public a message as an infographic.\nTask: The infographic should cover: "
                f"(1) Which Alabama counties and how many people face the greatest rainfall flood risk in the next 48 hours, "
                f"and what evidence supports that? (2) What should residents know and do?")
    return (f"Scenario: Today is {decision_local}. Local officials are checking the rainfall and flood outlook for {county} County, "
            f"Alabama, for the next two days and plan to send residents a public message as an infographic.\n"
            f"Task: The infographic should cover: (1) What does the forecast mean for {county} County, Alabama over the next two "
            f"days? (2) What should residents know and prepare?")


def main(out):
    events = {e: (dt, we, name) for e, dt, we, name in sql("select event_id, decision_time, window_end, name from flai.TBLEvent")}
    scen = []
    for sid, eid, fips, style in SCENARIOS:
        if eid not in events:
            print(f"skip {sid}: event {eid} not loaded")
            continue
        dt, we, ename = events[eid]
        dl = local(dt)
        s = {"scenario_id": sid, "event_id": eid, "decision_time_utc": dt, "window_end_utc": we,
             "decision_time_local": dl, "prompt_style": style}
        if fips is None:   # statewide: the Isaias reference answer, recomputed here
            rows = sql(f"""
                with ev as (select decision_time dt from flai.TBLEvent where event_id = '{eid}'),
                o as (select o.* from flai.TBLEventOutlook o, ev where o.event_id = '{eid}' and o.issued <= ev.dt
                      and o.issued = (select max(issued) from flai.TBLEventOutlook o2 where o2.event_id = o.event_id
                                      and o2.day = o.day and o2.issued <= ev.dt) and o.category in ('MDT', 'HIGH'))
                select c.County, c.population_2022 from flai.TCLCounties c
                where c.fips_county_code like '01%' and exists (select 1 from o where
                  st_area(st_intersection(st_transform(o.geometry, 5070), c.geometry)) / st_area(c.geometry) >= 0.25)""")
            nw = int(sql(f"select count(distinct fips_county_code) from flai.TBLEventFloodWatch where event_id = '{eid}' and in_effect_during_window")[0][0])
            s.update(prompt=prompt(style, None, dl, ename), focus="Alabama (67 counties)", key={
                "facts": {"highest_risk_counties": sorted(c for c, _ in rows),
                          "highest_risk_population_2022": sum(int(p) for _, p in rows),
                          "counties_under_flood_watch_in_window": nw},
                "risk_level": "high",
                "key_conclusions": ["Names the counties where Moderate or higher outlook covers at least a quarter of the county",
                                    "Gives the population total for those counties",
                                    f"Says {nw} of 67 counties are under a Flood Watch",
                                    "Points coastal residents to official surge and hurricane warnings (surge is out of scope)"],
                "actions": ACTIONS})
        else:
            county, pop, svi, top = county_facts(fips)
            ero, w, rv = outlook_cover(eid, fips), watch(eid, fips), rivers(eid, fips)
            rl = risk_level(ero, w, rv)
            concl = [f"Risk level for the window is {rl} (by the rule in the key)"]
            if w:
                start = "now" if not w[0]["start_utc"] else w[0]["start_local"]
                concl.append(f"A Flood Watch is in effect from {start} until {w[0]['end_local']}")
            else:
                concl.append("No Flood Watch had been issued for the county at the decision time; one may follow")
            if any(r["crest_level"] in ("minor", "moderate", "major") for r in rv):
                concl.append("Names the river gauge forecast to reach flood stage and when")
            if top:
                concl.append("Names the county's most pronounced SVI factors as percentile ranks, not percentages")
            s.update(prompt=prompt(style, county, dl, ename), focus=f"{county} County ({fips})", key={
                "facts": {"county": county, "population_2022": pop, "svi_overall_state_rank": svi, "svi_high_factors": top,
                          "excessive_rainfall_outlooks": ero, "flood_watches": w, "river_forecasts": rv},
                "risk_level": rl, "key_conclusions": concl, "actions": ACTIONS})
        scen.append(s)
    json.dump(scen, open(out, "w"), indent=1, default=str)
    for s in scen:
        print(s["scenario_id"], s["key"]["risk_level"], json.dumps(s["key"]["facts"], default=str)[:160])


if __name__ == "__main__":
    main(sys.argv[1])
