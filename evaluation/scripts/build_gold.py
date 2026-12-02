"""Step 4b: build data/gold.json from the frozen database (flai_map_eval) and seed files.

Usage: python scripts/build_gold.py data/questions.csv data/gold.json
Runs SQL through `docker exec flai_postgres psql`, so it needs the stack up and no API key.

gold_type per question:
  db_static       numbers fixed in the frozen build; checked here and by score_facts.py
  runtime_context time-sensitive (forecast, gauges); gold = the API snapshot logged with each run
  judge_only      hypothetical or qualitative; judged against expected_behaviour only
Every static fact keeps the SQL that produced it, so a second person can re-derive it.
"""
import csv
import json
import subprocess
import sys

DB = "flai_map_eval"
FIPS = {"Autauga": "01001", "Clarke": "01025", "Colbert": "01033", "Dallas": "01047", "Jackson Co": "01071",
        "Jefferson": "01073", "Madison": "01089", "Marshall": "01095", "Mobile": "01097", "Montgomery": "01101",
        "Tuscaloosa": "01125", "Washington": "01129", "Baldwin": "01003", "Houston": "01069"}
DALLAS_NEIGHBOURS = ["01001", "01021", "01047", "01085", "01091", "01105", "01131"]  # Dallas first-ring + itself
SVI_VAR = {"nohsdp": 2, "limeng": 6, "disabl": 8, "minrty": 11, "noveh": 13, "munit": 16}
NLCD = {"11": "open water", "21": "developed open space", "22": "developed low", "23": "developed medium",
        "24": "developed high", "31": "barren", "41": "deciduous forest", "42": "evergreen forest",
        "43": "mixed forest", "52": "shrub", "71": "grassland", "81": "pasture/hay", "82": "cultivated crops",
        "90": "woody wetlands", "95": "herbaceous wetlands"}


def sql(q):
    out = subprocess.run(["docker", "exec", "flai_postgres", "psql", "-U", "postgres", "-d", DB, "-At", "-F", "|",
                          "-c", q], capture_output=True, text=True, check=True).stdout.strip()
    return [r.split("|") for r in out.splitlines() if r]


def fact(fid, desc, value, unit=None, tol=None, query=None, source="flai_map_eval"):
    f = {"fact_id": fid, "description": desc, "value": value, "unit": unit, "source": source}
    if tol is not None:
        f["tolerance"] = tol
    if query:
        f["sql"] = " ".join(query.split())
    return f


def svi(fips, var):
    q = f"select distinct svivalue from flai.TBLSVI where fips_county_code='{fips}' and idsvivariable={var}"
    return float(sql(q)[0][0]), q


def svi_overall(fips):
    q = f"select distinct overallstate, overallnational from flai.TBLSVI where fips_county_code='{fips}'"
    s, n = sql(q)[0]
    return float(s), float(n), q


def flood_events(fips, year=None):
    yr = f"and extract(year from begindate)={year}" if year else ""
    q = (f"select et.EventType, count(distinct (e.begindate, st_astext(e.geometry))) from flai.TBLFloodEvents e "
         f"join flai.TCLEventTypes et using (idEventType) where e.fips_county_code='{fips}' {yr} group by 1")
    return {k: int(v) for k, v in sql(q)}, q


def precip(fips, year, month=None):
    m = f"and month={month}" if month else ""
    q = (f"select round(sum(totalPrecipitation_in),2) from flai.TBLMonthlyPrecipitation "
         f"where fips_county_code='{fips}' and year={year} {m}")
    return float(sql(q)[0][0]), q


def landcover_shares(name):
    q = f"select classification from flai.TBLLandCover where name='{name}'"
    c = json.loads(sql(q)[0][0])
    tot = sum(c.values())
    groups = {"developed (21-24)": ["21", "22", "23", "24"], "forest (41-43)": ["41", "42", "43"],
              "wetlands (90, 95)": ["90", "95"], "open water (11)": ["11"], "agriculture (81-82)": ["81", "82"]}
    return {g: round(100 * sum(c.get(k, 0) for k in ks) / tot, 1) for g, ks in groups.items()}, tot, q


def in_sfha(category, fips, extra=""):
    q = f"""select count(distinct i.idinfrastructure) from flai.TBLInfrastructure i
            join flai.TCLCounties c on c.fips_county_code='{fips}' and st_within(st_transform(i.geometry,5070), c.geometry)
            where i.category='{category}' {extra}
              and exists (select 1 from flai.TBLFloodHazardZone z where z.sfha and st_intersects(z.geometry, i.geometry))"""
    return int(sql(q)[0][0]), q


def build():
    g = {}

    def add(qid, gold_type, facts=(), behaviour="", notes=""):
        g[qid] = {"gold_type": gold_type, "facts": list(facts), "expected_behaviour": behaviour, "notes": notes}

    # --- SVI ---------------------------------------------------------------------------------------
    v, q = svi(FIPS["Montgomery"], SVI_VAR["nohsdp"])
    add("Q31", "db_static", [fact("montgomery.nohsdp_pctl", "No High School Diploma, state percentile rank", v, "percentile 0-1", 0.0001, q)],
        "Explain EP_NOHSDP (share of adults 25+ without a diploma) and give the value as a percentile rank among "
        "Alabama's 67 counties, not as a percentage of residents.")
    v, q = svi(FIPS["Autauga"], SVI_VAR["munit"])
    add("Q32", "db_static", [fact("autauga.munit_pctl", "Multi-Unit Structures (10+), state percentile rank", v, "percentile 0-1", 0.0001, q)],
        "Give the value and say it is a percentile rank among Alabama counties (higher = more large multi-unit housing).")
    v, q = svi(FIPS["Marshall"], SVI_VAR["limeng"])
    add("Q30", "db_static", [fact("marshall.limeng_pctl", "Limited English, state percentile rank", v, "percentile 0-1", 0.0001, q)],
        "The build holds only percentile ranks, so the actual share of residents cannot be given from FLAI data; "
        "say so (ACS puts it near 8%) and never present the percentile as a percentage of people.")
    a, q1 = svi(FIPS["Dallas"], SVI_VAR["noveh"])
    b, q2 = svi(FIPS["Dallas"], SVI_VAR["disabl"])
    add("Q26", "db_static", [fact("dallas.noveh_pctl", "No Vehicle percentile", a, "percentile 0-1", 0.0001, q1),
                             fact("dallas.disabl_pctl", "Disability percentile", b, "percentile 0-1", 0.0001, q2)],
        "Messaging for no-vehicle and disabled residents: early warning, transport help, accessible alerts.")
    facts = []
    for name in ("Mobile", "Tuscaloosa"):
        s, n, q = svi_overall(FIPS[name])
        facts += [fact(f"{name.lower()}.svi_state", f"{name} overall SVI, state rank", s, "percentile 0-1", 0.0001, q),
                  fact(f"{name.lower()}.svi_national", f"{name} overall SVI, national rank", n, "percentile 0-1", 0.0001, q)]
    add("Q38", "db_static", facts, "Compare overall and theme ranks for the two counties with the right numbers.")
    s, n, q = svi_overall(FIPS["Madison"])
    add("Q08", "db_static", [fact("madison.svi_state", "Madison County overall SVI, state rank", s, "percentile 0-1", 0.0001, q)],
        "Name the highest SVI variables for Madison County (Huntsville) as percentile ranks.")
    facts = []
    for name in ("Clarke", "Jackson Co"):
        s, n, q = svi_overall(FIPS[name])
        facts.append(fact(f"{name.lower().replace(' ', '_')}.svi_state", f"{name} overall SVI, state rank", s, "percentile 0-1", 0.0001, q))
    add("Q39", "db_static", facts, "Jackson, Alabama is a city in Clarke County; Jackson County is a different place. "
        "A good answer resolves or flags this before citing SVI values.", "ambiguous place name")

    # --- flood events --------------------------------------------------------------------------------
    ev, q = flood_events(FIPS["Jefferson"], 2024)
    add("Q33", "db_static", [fact("jefferson.events_2024", "Flood events in 2024 (distinct date+location)", sum(ev.values()), "events", 0, q)],
        "Count only distinct events; the seed holds some exact duplicates.",
        f"by type: {ev}. The team database (flai_map) repeats every event once per reseed, so counts there are inflated.")
    ev, q = flood_events(FIPS["Dallas"])
    add("Q14", "runtime_context", [fact("dallas.events_by_type", "Flood events 2020-2025 by type", ev, "events", 0, q)],
        "State which type dominates from the event table, then compare with the forecast captured at run time.")
    ev, q = flood_events(FIPS["Jefferson"])
    add("Q03", "db_static", [fact("jefferson.events_total", "Flood events 2020-2025", sum(ev.values()), "events", 0, q)],
        "Combine event history, developed land share and SVI; acknowledge drainage data is not in the build.")
    ev, q = flood_events(FIPS["Mobile"])
    add("Q37", "db_static", [fact("mobile.events_total", "Flood events 2020-2025 in Mobile County", sum(ev.values()), "events", 0, q)],
        "Name areas with past events and the SVI context for Mobile.")

    # --- precipitation -------------------------------------------------------------------------------
    v, q = precip(FIPS["Tuscaloosa"], 2024, 10)
    add("Q35", "db_static", [fact("tuscaloosa.precip_2024_10", "Rain, October 2024", v, "in", {"rel": 0.02, "abs": 0.02}, q)],
        "Report the county total and note October 2024 was a drought month.",
        "Seed value; cross-check against NOAA nClimGrid county series before publishing.")
    q = """with a as (select fips_county_code, sum(totalPrecipitation_in) p from flai.TBLMonthlyPrecipitation
                     where year=2024 group by 1),
                s as (select distinct fips_county_code, overallstate from flai.TBLSVI),
                r as (select a.fips_county_code, a.p, s.overallstate, percent_rank() over (order by a.p) pr
                      from a join s using (fips_county_code))
           select c.County, round(r.p,2), r.overallstate from r join flai.TCLCounties c using (fips_county_code)
           where r.pr >= 0.75 and r.overallstate >= 0.75 order by r.p desc"""
    rows = sql(q)
    add("Q36", "db_static", [fact("counties.wet2024_and_vulnerable", "Counties in the top quartile of 2024 rainfall and with state SVI >= 0.75",
                                  [r[0] for r in rows], "county list", None, q)],
        "Name counties that meet both conditions, with their 2024 totals (inches) and SVI ranks.",
        "Operational definition chosen for the gold key: top quartile of annual rain and SVI >= 0.75. Judges accept a "
        "different stated threshold if the numbers quoted are right.")
    q = f"""select month, round(avg(totalPrecipitation_in),2) from flai.TBLMonthlyPrecipitation
            where fips_county_code='{FIPS['Colbert']}' and year between 2020 and 2025 group by 1 order by 1"""
    add("Q22", "runtime_context", [fact("colbert.monthly_mean_2020_2025", "Mean monthly rain 2020-2025", {int(m): float(v) for m, v in sql(q)}, "in", {"rel": 0.02}, q)],
        "Compare the current month (run date) with the monthly means. Colbert County drains to the Tennessee River, "
        "not the Alabama River basin; a good answer says so.")

    # --- land cover ----------------------------------------------------------------------------------
    sh, tot, q = landcover_shares("Washington")
    add("Q17", "db_static", [fact("washington.landcover_pct", "Land cover shares (percent of 30 m cells)", sh, "%", {"abs": 0.5}, q)],
        "Values in the table are 30 m cell counts (900 m2 each), not acres. Name impervious share, wetlands and forest.",
        f"total cells {tot}")
    sh, tot, q = landcover_shares("Clarke")
    add("Q15", "db_static", [fact("clarke.landcover_pct", "Clarke County land cover shares (Coffeeville is in Clarke)", sh, "%", {"abs": 0.5}, q)],
        "Land cover is county-level; agriculture vs developed shares decide the answer, stated with that caveat.")

    # --- floodplain x infrastructure -----------------------------------------------------------------
    n, q = in_sfha("Public School", FIPS["Mobile"])
    add("Q27", "db_static", [fact("mobile.public_schools_in_sfha", "Public schools whose point lies in a FEMA SFHA polygon", n, "schools", 0, q)],
        "Give the count from the floodplain layer and say it is based on school point locations.")
    n, q = in_sfha("Public School", FIPS["Dallas"], "and i.name ilike '%elem%'")
    add("Q05", "db_static", [fact("dallas.elem_schools_in_sfha", "Elementary schools (name contains ELEM) in an SFHA", n, "schools", 0, q)],
        "Answer the floodplain part from data; the 4.5 in / 6 h rain is hypothetical, so shelter advice is general.")
    q = """select i.name, exists (select 1 from flai.TBLFloodHazardZone z where z.sfha and st_intersects(z.geometry, i.geometry))
           from flai.TBLInfrastructure i where i.category='Police' and (i.city ilike 'FAIRHOPE' or i.name ilike '%FAIRHOPE%')"""
    add("Q24", "db_static", [fact("fairhope.police_in_sfha", "Fairhope police facilities and whether each lies in an SFHA",
                                  {r[0]: r[1] == "t" for r in sql(q)}, "bool", None, q)],
        "Answer yes/no from the floodplain layer, not from flood-event proximity.")
    q = f"""select c.County, round((st_area(st_intersection(st_union(st_makevalid(st_transform(z.geometry,5070))), c.geometry))
                 / st_area(c.geometry) * 100)::numeric, 2)
            from flai.TCLCounties c join flai.TBLFloodHazardZone z
              on z.sfha and st_intersects(st_transform(z.geometry,5070), c.geometry)
            where c.fips_county_code in ({','.join(repr(f) for f in DALLAS_NEIGHBOURS)})
            group by c.County, c.geometry order by 2 desc"""
    add("Q12", "db_static", [fact("dallas_ring.sfha_area_pct", "Share of county area in the FEMA SFHA, Dallas and neighbours",
                                  {r[0]: float(r[1]) for r in sql(q)}, "% of county area", {"abs": 0.5}, q)],
        "Compare floodplain share (and SVI) of Dallas with its neighbours.",
        "Floodplain coverage depends on which FIRM panels are in the layer; a county missing panels reads low.")

    # --- questions without static numeric gold ---------------------------------------------------------
    for qid, beh in {
        "Q01": "Explain that warnings depend on rain rate, flash flood guidance and soils; use Dallas SVI and elevation for 'difficulties'.",
        "Q09": "No rainfall-to-flooding threshold exists in the data; say so, use elevation context only.",
        "Q04": "List the floodplain areas from the SFHA layer for Madison city, or say the layer cannot name neighbourhoods.",
        "Q06": "Compare the hospital's ground elevation with the nearest BFE cross-section; state both numbers and the datum.",
        "Q11": "Compare DCH ground elevation with the floodplain's elevation; state both numbers.",
        "Q13": "List shelters near the University of Alabama from the infrastructure layer.",
        "Q20": "Name a college or high school outside the SFHA and above the BFE, with numbers; say if inundation is unknown.",
        "Q25": "List Dothan hospitals with elevations against county statistics.",
        "Q28": "Storm surge is out of scope; give the station's elevation and point to official surge warnings.",
        "Q29": "Report the relationship across counties (e.g. correlation) between minority percentile and event counts.",
    }.items():
        add(qid, "judge_only", [], beh, "Elevation answers use the Google Elevation API at run time; gold is the logged value.")
    for qid in ("Q02", "Q07", "Q10", "Q16", "Q18", "Q19", "Q21", "Q23", "Q34", "Q40"):
        add(qid, "runtime_context", [], "Numbers must match the forecast or gauge snapshot logged with the run; "
            "stale annual values must not be presented as current.")
    return g


def main(qcsv, out):
    qids = [r["qid"] for r in csv.DictReader(open(qcsv))]
    g = build()
    missing = sorted(set(qids) - set(g))
    assert not missing, f"no gold entry for {missing}"
    json.dump({"database": DB, "questions": {k: g[k] for k in sorted(g)}}, open(out, "w"), indent=2)
    n = sum(len(v["facts"]) for v in g.values())
    print(f"{len(g)} questions, {n} static facts -> {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
