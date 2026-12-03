"""Export the 20 v4 cases into Shenglin's per-case folder layout (example: his case_2, 3 Dec 2026).

    python3 scripts/export_packages.py            # writes cases/ (rebuilds static parts, re-copies runs and costs)

Per case: README.md, case.json, assertions.json, sources.json, task/, evidence/ (MANIFEST.csv, SHA256SUMS, raw/, data/),
reference/ (key, story, steps 6-7), runs/ (A = model alone, B = + data-source list, C = FLAI. One folder per model with
the original outputs, run_metadata.json incl. tokens and cost, score.json), runs/cost_summary.csv, verifier/verify.py,
Case_N_Readiness_Report.docx. Top level: shared/ (scorer), RESULTS.md, COSTS.csv. No paid API calls. NWS product texts
come from the free IEM archive (cached in data/cache/).
"""
import csv
import datetime as dt
import gzip
import hashlib
import io
import json
import math
import os
import re
import shutil
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)   # repository root
EVAL = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "cases")
RAW = os.path.join(ROOT, "data", "raw")
INFRA = os.path.join(os.getenv("FLAI_PLATFORM", os.path.expanduser("~/Documents/FLAI_PLATFORM")), "AI-ASSIST-MAP", "infra-data")
RESULTS = os.path.join(ROOT, "results")
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "scoring"))
import run as runmod   # noqa: E402  (question text, model table. Makes no call on import)
import score as scoremod  # noqa: E402

SETUP = {"alone": "A", "datalist": "B", "flai": "C"}
SETUP_NAME = {"A": "model alone (question only)", "B": "model + list of the data sources FLAI holds", "C": "FLAI platform with the same model"}
# Shenglin's definitions (note of 3 Dec 2026) and how this evaluation actually ran each one
CONDITIONS = {
    "A": {"shenglin_definition": "Same AI model, seven-step workflow summary, web tools, no FLAI database list",
          "as_run": "Same AI model, task prompt (task/common_prompt.md), no FLAI database list, NO web tools"},
    "B": {"shenglin_definition": "Same AI model/agent, seven-step workflow summary, web tools, FLAI database list",
          "as_run": "Same AI model, the same task prompt plus the FLAI database list (task/condition_B_prompt.md), NO web tools"},
    "C": {"shenglin_definition": "FLAI platform, web tools",
          "as_run": "FLAI platform (database flai_map_clean, retrieval as of the decision time) with the same answer model and the same task prompt, NO web tools"}}
DEVIATIONS = [
    "No web tools in any condition: models had no web search or browsing (design decision before the runs). "
    "Shenglin's A, B and C each list web tools.",
    "The task prompt asks for steps 1-5 (assessment JSON and public story). Steps 6-7 (visual plan, infographic) were not run, "
    "so the prompt is a five-step workflow, not the seven-step summary.",
    "Model versions are the API model ids sent with each request. The dated snapshot a provider resolved an alias to was not saved.",
    "Declared output-token budget only for Claude models (max_tokens 32000). OpenAI and Gemini calls set no output limit "
    "(provider default). Measured tokens are recorded for every run."]
OPENAI_IDS = ["gpt-5", "gpt-5.5", "gpt-6-luna", "gpt-6-sol"]


def run_inputs(model, L):
    """The declared inputs of one run (from run.py and get_flood_context.py as they ran on 2-3 Dec 2026)."""
    prov = runmod.MODELS[model][0]
    api = {"openai": {"endpoint": "POST https://api.openai.com/v1/chat/completions",
                      "parameters": {"response_format": "json_object"} if L != "C" else {},
                      "declared_max_output_tokens": None, "reasoning_effort": "provider default"},
           "anthropic": {"endpoint": "POST https://api.anthropic.com/v1/messages (anthropic-version 2023-06-01)",
                         "parameters": {"max_tokens": 32000, "output_config": {"effort": "high"}},
                         "declared_max_output_tokens": 32000, "reasoning_effort": "high"},
           "gemini": {"endpoint": "POST https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                      "parameters": {"generationConfig": {"responseMimeType": "application/json"}} if L != "C" else {},
                      "declared_max_output_tokens": None, "reasoning_effort": "provider default"}}[prov]
    d = {"model_id": model, "provider": prov, "model_version_note": "API model id as sent. Resolved snapshot not recorded",
         **api, "declared_max_input_tokens": None, "temperature": "provider default",
         "task_prompt": "task/common_prompt.md" + (" + FLAI database list (task/condition_B_prompt.md)" if L == "B" else ""),
         "web_tools": False, "runs": 1}
    if L == "C":
        d["flai"] = {"database": runmod.DB, "as_of": "case decision time (FLAI_AS_OF_TIME)",
                     "retrieval_helper_model": "gpt-4o (FLAI's internal query/summary steps. Tokens and cost in flai_helpers)",
                     "answer_model": model, "answer_system_prompt": "FLAI's own (get_flood_context.py)"}
    return d
NOW = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
MAN_COLS = ["file", "source_id", "title", "url", "issued_utc", "valid_start_utc", "valid_end_utc", "retrieved_utc", "role", "notes", "sha256"]
AL = {"Jefferson": "073", "Tuscaloosa": "125", "Colbert": "033", "Jackson": "071", "Mobile": "097", "Marshall": "095",
      "Dallas": "047", "Clarke": "025", "Montgomery": "101"}
TYPE_NAME = {"FFW": "Flash Flood Warning", "FFS": "Flash Flood Statement", "FFA": "Flood Watch", "FLS": "Flood Statement / Advisory",
             "FLW": "Flood Warning", "AFD": "Area Forecast Discussion"}


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def nwstext(pid):
    f = os.path.join(ROOT, "data", "cache", f"nwstext_{pid}.txt")
    if not os.path.exists(f):
        url = f"https://mesonet.agron.iastate.edu/api/1/nwstext/{pid}"
        data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "flai-eval-packages"}), timeout=60).read()
        open(f, "wb").write(data)
    return open(f, encoding="latin-1").read()


def product_file(pid):
    """202002111551-KBMX-WGUS84-FLSBMX -> FLSBMX_20200211T1551Z.txt (Shenglin's naming)."""
    return f"{pid.split('-')[-1]}_{pid[:8]}T{pid[8:12]}Z.txt"


# ---------- datasets for the new cases (subsets of the raw national files, with the raw URL in the manifest) ----------
def storm_csv(years, path):
    rows = []
    for y in years:
        fn = os.path.join(RAW, f"StormEvents_details-ftp_v1.0_d{y}_c20261119.csv.gz")
        rd = csv.DictReader(gzip.open(fn, "rt", encoding="latin-1"))
        hdr = rd.fieldnames
        rows += [r for r in rd if r["STATE_FIPS"] == "1" and r["CZ_TYPE"] == "C" and r["EVENT_TYPE"] in ("Flood", "Flash Flood")]
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, hdr)
        w.writeheader()
        w.writerows(rows)
    return len(rows)


def climdiv_txt(fips3, path):
    with open(path, "w") as f:
        f.write("# nClimGrid county monthly precipitation (inches), lines for Alabama county FIPS 01" + fips3 +
                ", years 2019 onward. Columns: code (state 01, county, element 01, year) then Jan..Dec. -9.99 = missing\n")
        for line in open(os.path.join(RAW, "climdiv-pcpncy-v1.0.0-20261105.txt")):
            if line.startswith("01" + fips3 + "01") and int(line[7:11]) >= 2019:
                f.write(line)


def svi_us_al(path):
    with open(os.path.join(RAW, "svi2022_SVI_2022_US_county.csv"), encoding="utf-8-sig") as f, open(path, "w", newline="") as g:
        rd = csv.DictReader(f)
        w = csv.DictWriter(g, rd.fieldnames)
        w.writeheader()
        w.writerows(r for r in rd if r["ST"] == "01")


def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (*a, *b))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371 * math.asin(math.sqrt(h))


def geo_subset(src, keep, path):
    d = json.load(open(os.path.join(INFRA, src)))
    d["features"] = [x for x in d["features"] if keep(x)]
    json.dump(d, open(path, "w"))
    return len(d["features"])


def lonlat(x):
    c = x["geometry"]["coordinates"]
    return (c[1], c[0])


def datasets(case, ev):
    """Write the dataset evidence for one new case. Return manifest rows."""
    raw, data = os.path.join(ev, "raw"), os.path.join(ev, "data")
    rows = []

    def add(file, sid, title, url, role, notes, vs="", ve=""):
        rows.append({"file": file, "source_id": sid, "title": title, "url": url, "issued_utc": "", "valid_start_utc": vs,
                     "valid_end_utc": ve, "retrieved_utc": "2026-12-02", "role": role, "notes": notes})
    n = int(case.split("_")[1])
    se_url = "https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/"
    if n in (10, 13, 18):
        years = {10: [2024], 13: list(range(2020, 2025)), 18: list(range(2019, 2025))}[n]
        f = f"evidence/data/storm_events_AL_flood_{years[0]}_{years[-1]}.csv"
        k = storm_csv(years, os.path.join(OUT, case, f))
        add(f, "STORM_EVENTS", f"NOAA NCEI Storm Events: Alabama Flood and Flash Flood records {years[0]}-{years[-1]} ({k} rows)", se_url,
            "static_event_record", "Rows of StormEvents_details-ftp_v1.0_d{year}_c20261119.csv.gz with STATE_FIPS 1, CZ_TYPE C, EVENT_TYPE Flood or "
            "Flash Flood. Unchanged columns. Downloaded 2026. Records for these years were published before the decision time.",
            f"{years[0]}-01-01", f"{years[-1]}-12-31")
    if n in (11, 12):
        cty = {11: "Tuscaloosa", 12: "Colbert"}[n]
        f = f"evidence/data/nclimgrid_precip_{cty.lower()}.txt"
        climdiv_txt(AL[cty], os.path.join(OUT, case, f))
        add(f, "NCLIMGRID", f"NOAA NCEI nClimGrid monthly precipitation, {cty} County", "https://www.ncei.noaa.gov/pub/data/cirs/climdiv/",
            "static_climate_record", "Lines of climdiv-pcpncy-v1.0.0-20261105.txt for this county, 2019 onward. The 2026 file version. Values "
            "for months before the decision time match the operational release (FLAI's table equals it, median difference 0).")
    if n == 12:
        shutil.copy(os.path.join(RAW, "wbd_colbert_huc.json"), raw)
        add("evidence/raw/wbd_colbert_huc.json", "WBD", "USGS Watershed Boundary Dataset: hydrologic units intersecting Colbert County",
            "https://hydro.nationalmap.gov/arcgis/rest/services/wbd/MapServer", "static_geography", "HU4 0603 (Tennessee) only.")
    if n in (13, 14, 15, 16):
        shutil.copy(os.path.join(RAW, "svi2022_Alabama_county.csv"), raw)
        add("evidence/raw/svi2022_Alabama_county.csv", "SVI_STATE", "CDC/ATSDR SVI 2022, Alabama county file (state percentiles)",
            "https://www.atsdr.cdc.gov/place-health/php/svi/svi-data-documentation-download.html", "static_demographic_evidence",
            "2018-2022 ACS estimates. State-ranked percentiles. 2022 edition downloaded 2026.", "2018-01-01", "2022-12-31")
        svi_us_al(os.path.join(data, "svi2022_US_county_alabama_rows.csv"))
        add("evidence/data/svi2022_US_county_alabama_rows.csv", "SVI_US", "CDC/ATSDR SVI 2022, US county file, Alabama rows (national percentiles)",
            "https://www.atsdr.cdc.gov/place-health/php/svi/svi-data-documentation-download.html", "static_demographic_evidence",
            "Rows with ST = 01 of SVI_2022_US_county.csv. Unchanged columns.", "2018-01-01", "2022-12-31")
    if n == 17:
        ua = (33.2106, -87.5461)
        k = geo_subset("alabama_shelter.geojson", lambda x: km(ua, lonlat(x)) <= 10, os.path.join(raw, "hifld_shelters_within_10km_ua.geojson"))
        add("evidence/raw/hifld_shelters_within_10km_ua.geojson", "HIFLD_SHELTERS", f"HIFLD National Shelter System facilities within 10 km of the UA Quad ({k})",
            "https://hifld-geoplatform.hub.arcgis.com/", "static_facility_list", "Subset of the alabama_shelter.geojson file FLAI loads. "
            "shelter_status_code is the status in that release, not the status on the decision day.")
    if n == 21:
        k = geo_subset("alabama_shelter.geojson", lambda x: "CLARKE" in str(x["properties"].get("county_parish", "")).upper(),
                       os.path.join(raw, "hifld_shelters_clarke.geojson"))
        add("evidence/raw/hifld_shelters_clarke.geojson", "HIFLD_SHELTERS", f"HIFLD National Shelter System facilities in Clarke County ({k})",
            "https://hifld-geoplatform.hub.arcgis.com/", "static_facility_list", "Subset of the alabama_shelter.geojson file FLAI loads.")
        k = geo_subset("alabama_hospitals.geojson", lambda x: str(x["properties"].get("COUNTY", "")).upper() == "CLARKE",
                       os.path.join(raw, "hifld_hospitals_clarke.geojson"))
        add("evidence/raw/hifld_hospitals_clarke.geojson", "HIFLD_HOSPITALS", f"HIFLD hospitals in Clarke County ({k})",
            "https://hifld-geoplatform.hub.arcgis.com/", "static_facility_list", "Subset of the alabama_hospitals.geojson file FLAI loads.")
    if n == 20:
        for fn, sid, title, url in [("usgs_site_02465005.rdb", "USGS_SITE", "USGS site 02465005 (Black Warrior R below Oliver L&D): gauge datum",
                                     "https://waterservices.usgs.gov/nwis/site/?sites=02465005&siteOutput=expanded"),
                                    ("usgs_epqs_02465005.json", "USGS_3DEP", "USGS 3DEP ground elevation at the gauge (EPQS)",
                                     "https://epqs.nationalmap.gov/v1/json")]:
            shutil.copy(os.path.join(RAW, fn), raw)
            add("evidence/raw/" + fn, sid, title, url, "static_geography", "Static site data. No event-time value.")
    return rows


# ---------- per case ----------
def nws_rows(case, ev, spec, have):
    rows = []
    for k in ("required", "optional"):
        for r in spec.get(k, []):
            pid = r.get("product_id")
            if not pid:
                continue
            fn = product_file(pid)
            if fn in have:
                continue
            open(os.path.join(ev, "raw", fn), "w").write(nwstext(pid))
            have.add(fn)
            typ = pid.split("-")[-1][:3]
            rows.append({"file": "evidence/raw/" + fn, "source_id": f"NWS_{typ}_{pid[8:12]}Z",
                         "title": f"{r['issuer']} {TYPE_NAME.get(typ, typ)}", "url": f"https://mesonet.agron.iastate.edu/api/1/nwstext/{pid}",
                         "issued_utc": r["issue_utc"], "valid_start_utc": r["issue_utc"], "valid_end_utc": "", "retrieved_utc": NOW,
                         "role": "official_operational_product" + ("" if k == "required" else "_optional"),
                         "notes": f"{r.get('why', '')}. Original text preserved by Iowa Environmental Mesonet (university archive). "
                                  "the same product is in FLAI's TBLNWSProduct table."})
    return rows


def write_manifest(ev, rows):
    case_dir = os.path.dirname(ev)
    for r in rows:
        r["sha256"] = sha(os.path.join(case_dir, r["file"]))
    with open(os.path.join(ev, "MANIFEST.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, MAN_COLS)
        w.writeheader()
        w.writerows(rows)
    with open(os.path.join(ev, "SHA256SUMS"), "w") as f:
        for root, _, files in sorted(os.walk(ev)):
            for fn in sorted(files):
                if fn not in ("SHA256SUMS", ".DS_Store"):
                    p = os.path.join(root, fn)
                    f.write(f"{sha(p)}  {os.path.relpath(p, case_dir)}\n")


def title_of(q):
    m = re.match(r"#\s*Case \d+:\s*(.+)", q)
    return m.group(1).strip() if m else ""


def situation(q):
    m = re.search(r"\*\*Situation\.\*\*\s*(.+)", q)
    return m.group(1).strip() if m else ""


def placeholder_svg(case, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" viewBox="0 0 1080 1350">'
            f'<rect width="1080" height="1350" fill="#111"/><text x="60" y="120" fill="#fff" font-family="Helvetica" font-size="44">'
            f'{case.replace("_", " ").title()}: {title[:40]}</text><text x="60" y="200" fill="#bbb" font-family="Helvetica" font-size="30">'
            f'DRAFT PLACEHOLDER. Step 7 (infographic) was not run in this evaluation.</text>'
            f'<text x="60" y="250" fill="#bbb" font-family="Helvetica" font-size="30">Scope: steps 1-5. See reference/story.md.</text></svg>')


def svg_to_png(svg, png):
    tmp = os.path.dirname(png)
    subprocess.run(["qlmanage", "-t", "-s", "1080", "-o", tmp, svg], capture_output=True)
    q = svg + ".png"
    if os.path.exists(os.path.join(tmp, os.path.basename(q))):
        os.replace(os.path.join(tmp, os.path.basename(q)), png)


def plain(t):
    """Human-facing text: no semicolons, em dashes or en dashes."""
    t = re.sub(r"(\d)\s*–\s*(\d)", r"\1 to \2", t).replace("–", "-")
    t = re.sub(r"\s*—\s*", ", ", t)
    t = re.sub(r"(.);\s+(\S)", lambda m: m.group(1) + ("" if m.group(1) == "." else ".") + " "
               + (m.group(2).upper() if m.group(2).islower() else m.group(2)), t)
    return t.replace(";\n", ".\n")

def copy_plain(src, dst):
    open(dst, "w").write(plain(open(src).read()))

def reference(case, cdir, key, legacy):
    ref = os.path.join(cdir, "reference")
    os.makedirs(ref, exist_ok=True)
    json.dump(key, open(os.path.join(ref, "assessment.json"), "w"), indent=1)
    new_story = os.path.join(ROOT, "data", "reference_stories", case + ".md")
    copy_plain(new_story if os.path.exists(new_story) else os.path.join(legacy, "reference", "story.md"), os.path.join(ref, "story.md"))
    have6 = legacy and os.path.exists(os.path.join(legacy, "reference", "visual_plan.json"))
    for fn in ("visual_plan.json", "claims.json", "infographic.svg", "infographic.png", "alt_text.txt"):
        src = os.path.join(legacy, "reference", fn) if legacy else ""
        if have6 and os.path.exists(src):
            (copy_plain if fn == "alt_text.txt" else shutil.copy)(src, os.path.join(ref, fn))
    if not have6:
        t = title_of(open(os.path.join(ROOT, "data", "case_definitions", case, "question.md")).read())
        stub = {"case_id": case, "status": "NOT_RUN", "draft_placeholder": True,
                "note": "Step 6 was not part of this evaluation (scope: steps 1-5). Placeholder so the folder has every file."}
        json.dump(stub, open(os.path.join(ref, "visual_plan.json"), "w"), indent=1)
        json.dump({**stub, "claims": []}, open(os.path.join(ref, "claims.json"), "w"), indent=1)
        open(os.path.join(ref, "infographic.svg"), "w").write(placeholder_svg(case, t))
        svg_to_png(os.path.join(ref, "infographic.svg"), os.path.join(ref, "infographic.png"))
        open(os.path.join(ref, "alt_text.txt"), "w").write("Draft placeholder: no infographic was produced (step 7 not run).\n")
    json.dump({"producer": "CURATED_REFERENCE", "run_type": "REFERENCE", "case_id": case,
               "steps_1_4": "reference/assessment.json = v4 scripted answer key (values from the official sources, provenance inside)",
               "step_5": "reference/story.md = " + ("model story written for v4, passes the step 5 code checks" if os.path.exists(new_story)
                                                    else "original curated reference story, passes the step 5 code checks"),
               "steps_6_7": "original curated references (earlier case version)" if have6 else "NOT_RUN: draft placeholders",
               "notes": "Not an output of FLAI or of any model run."}, open(os.path.join(ref, "run_metadata.json"), "w"), indent=1)
    return bool(have6)


def runs(case, cdir):
    """Copy every saved run of this case into runs/A|B|C/<model>/, score it, and return summary rows."""
    rows = []
    src = os.path.join(RESULTS, case)
    if not os.path.isdir(src):
        return rows
    os.environ["V4_CASES"] = os.path.join(ROOT, "data", "case_definitions")
    for name in sorted(os.listdir(src)):
        if "__" not in name or not os.path.exists(os.path.join(src, name, "meta.json")):
            continue
        setup, model = name.split("__", 1)
        L = SETUP[setup]
        d = os.path.join(cdir, "runs", L, model)
        os.makedirs(d, exist_ok=True)
        for fn in ("prompt.md", "answer.txt", "assessment.json", "story.md", "flai_output.json", "flai_log.txt"):
            if os.path.exists(os.path.join(src, name, fn)):
                shutil.copy(os.path.join(src, name, fn), d)
        meta = json.load(open(os.path.join(src, name, "meta.json")))
        meta.update({"condition": L, "condition_description": SETUP_NAME[L], "condition_definition": CONDITIONS[L],
                     "declared_inputs": run_inputs(model, L), "scope": [1, 2, 3, 4, 5],
                     "stages_not_run": {"6": "NOT_RUN", "7": "NOT_RUN"}, "runs_per_condition": 1,
                     "web_search": False, "prompt_file": "prompt.md (exact text sent)"})
        json.dump(meta, open(os.path.join(d, "run_metadata.json"), "w"), indent=1)
        ans = os.path.join(d, "assessment.json")
        sc = None
        if os.path.exists(ans):
            st = os.path.join(d, "story.md")
            sc = scoremod.score(case, json.load(open(ans)), open(st).read() if os.path.exists(st) else None)
            json.dump(sc, open(os.path.join(d, "score.json"), "w"), indent=1, default=str)
        else:   # unreadable reply: every step 1-4 check and every required source counts as failed (step 5 not scored)
            sc = scoremod.score(case, {})
            for k, v in sc["steps"].items():
                if k == "step2":
                    v.update(found=0, missing=["unreadable reply"])
                else:
                    v.update(passed=0, critical_failures=[c["path"] for c in sc["checks"] if c["critical"] and f"step{c['stage']}" == k])
            sc["unreadable_reply"] = True
            json.dump(sc, open(os.path.join(d, "score.json"), "w"), indent=1, default=str)
        steps = (sc or {}).get("steps", {})

        def frac(k):
            v = steps.get(k)
            if not v:
                return ""
            return f"{v['found']}/{v['required']}" if k == "step2" else f"{v['passed']}/{v['checks']}"
        crit = [c for v in steps.values() for c in v.get("critical_failures", [])] + (["post_cutoff_source"] if steps.get("step2", {}).get("critical_fail") else [])
        rows.append({"case": case, "condition": L, "model": model, "parsed": meta.get("parsed"),
                     **{f"step{i}": frac(f"step{i}") for i in range(1, 6)}, "critical_failures": len(crit),
                     "prompt_tokens": meta.get("prompt_tokens"), "completion_tokens": meta.get("completion_tokens"),
                     "answer_cost_usd": meta.get("answer_cost_usd"),
                     "flai_helper_cost_usd": (meta.get("flai_helpers") or {}).get("cost_usd", 0),
                     "cost_usd": meta.get("cost_usd"), "seconds": meta.get("seconds")})
    return rows


COST_COLS = ["case", "condition", "model", "parsed", "step1", "step2", "step3", "step4", "step5", "critical_failures",
             "prompt_tokens", "completion_tokens", "answer_cost_usd", "flai_helper_cost_usd", "cost_usd", "seconds"]


def write_csv(path, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, COST_COLS)
        w.writeheader()
        w.writerows(rows)


def readme(case, cdir, q, spec, n_runs, have6):
    t = title_of(q)
    txt = f"""# {case.replace('_', ' ').title()}: {t}

{situation(q)}

Package built {NOW[:10]} from the FLAI v4 evaluation (evaluation/v4). Some content may still be revised.

- `case.json`: scenario, decision time, window, place, sources, limitations and evaluation scope.
- `task/common_prompt.md`: the exact question used for condition A (model alone). `task/condition_B_prompt.md` adds the list of
  data sources FLAI holds (condition B). Condition C (FLAI) receives `common_prompt.md` through the FLAI platform, which
  retrieves from its database as of the decision time. `pilot_prompt.md` and `instruction.md`: the earlier prompt versions
  {'from the original case package' if have6 else '(new case: same text as common_prompt.md)'}.
- `assertions.json`: the step 1-4 checks (exact values, tolerances, critical flags). `sources.json`: the step 2 required sources.
- `evidence/`: the official products and dataset extracts the key is built from, with `MANIFEST.csv` (provenance) and
  `SHA256SUMS`. This is not the full FLAI database. Evaluator-only: do not give it to condition A or B.
- `reference/`: `assessment.json` (steps 1-4 key), `story.md` (step 5), `visual_plan.json`, `claims.json` (step 6),
  `infographic.svg/png`, `alt_text.txt` (step 7). {'Steps 6-7 are the original curated references.' if have6 else 'Steps 6-7 are draft placeholders: not run.'}
- `runs/A`, `runs/B`, `runs/C`: one folder per model with the original outputs, `run_metadata.json` (model, tokens, cost,
  time, scope) and `score.json`. {n_runs} runs saved. `runs/cost_summary.csv`: scores and cost per run.
- `verifier/verify.py`: scores any submission folder (assessment.json, story.md) with the shared scorer, no API calls:

      python3 {case}/verifier/verify.py --submission {case}/reference

Scope: steps 1-5 were run. Steps 6-7 are NOT_RUN for every condition. One run per model and condition, no web search.

## Conditions (Shenglin's definitions, and how they were run)

""" + "\n".join(f"- **{k}.** Defined: {v['shenglin_definition']}. As run: {v['as_run']}." for k, v in CONDITIONS.items()) + """

## Run inputs

One task prompt for all conditions (`task/common_prompt.md`). B adds only the FLAI database list. Exact model ids,
endpoints, parameters and declared token budgets are in each run's `run_metadata.json` (`declared_inputs`) and in
`../run_config.json`. Measured tokens and cost per run are in `runs/cost_summary.csv`.

## Differences from the protocol

""" + "\n".join("- " + x for x in DEVIATIONS) + "\n"
    open(os.path.join(cdir, "README.md"), "w").write(txt)


def case_json(case, cdir, q, key, spec, legacy):
    base = json.load(open(os.path.join(legacy, "case.json"))) if legacy and os.path.exists(os.path.join(legacy, "case.json")) else {}
    s1 = key.get("stage1", {})
    base.update({
        "case_id": case, "title": title_of(q) or base.get("title"), "scenario_v4": situation(q),
        "decision_time_utc": s1.get("decision_time_utc") or spec["cutoff_utc"], "window_end_utc": s1.get("window_end_utc"),
        "place": s1.get("place"), "mode": "Historical replay of real events and official data. Researcher-authored request",
        "v4_question_file": "task/common_prompt.md", "required_sources": spec["required"], "optional_sources": spec.get("optional", []),
        "evaluation_scope": {"steps_run": [1, 2, 3, 4, 5], "steps_not_run": [6, 7],
                             "conditions": CONDITIONS, "runs_per_condition": 1, "web_search": False,
                             "task_prompt": "task/common_prompt.md (B: + FLAI database list, task/condition_B_prompt.md)",
                             "run_inputs": "../run_config.json", "deviations_from_protocol": DEVIATIONS},
        "case_version": "v4", "package_built_utc": NOW})
    if not legacy:
        base.setdefault("limitations", [
            "The requesting official and the exact wording are benchmark-authored. The data and products are real.",
            "Dataset files were downloaded in 2026. The editions used were published before the decision time.",
            "Values the sources do not state are null in the key, not zero."])
        base["provenance"] = key.get("provenance")
    json.dump(base, open(os.path.join(cdir, "case.json"), "w"), indent=1)


def readiness_docx(case, cdir, q, rows, have6):
    from docx import Document
    doc = Document()
    doc.add_heading(f"{case.replace('_', ' ').title()}: prepared materials and status", 1)
    doc.add_paragraph(situation(q))
    t = doc.add_table(rows=1, cols=2)
    t.style = "Light Grid Accent 1"
    t.rows[0].cells[0].text, t.rows[0].cells[1].text = "Material", "Status"
    for a, b in [("Scenario and task", "case.json, task/common_prompt.md (A and C), task/condition_B_prompt.md (B)"),
                 ("Evidence", "evidence/ with MANIFEST.csv and SHA256SUMS. Official products and dataset extracts"),
                 ("Answer key (steps 1-4)", "reference/assessment.json with provenance, plus assertions.json and sources.json"),
                 ("Story (step 5)", "reference/story.md. Passes the step 5 code checks"),
                 ("Steps 6-7", "original curated references" if have6 else "not run. Draft placeholders"),
                 ("Runs", f"{len(rows)} runs in runs/A, B, C with outputs, metadata, scores and cost"),
                 ("Verifier", "verifier/verify.py, standard library only")]:
        r = t.add_row().cells
        r[0].text, r[1].text = a, b
    doc.add_heading("Conditions", 2)
    t = doc.add_table(rows=1, cols=3)
    t.style = "Light Grid Accent 1"
    for i, h in enumerate(["Condition", "Definition (Shenglin)", "As run in this evaluation"]):
        t.rows[0].cells[i].text = h
    for k, v in CONDITIONS.items():
        c = t.add_row().cells
        c[0].text, c[1].text, c[2].text = k, v["shenglin_definition"], v["as_run"]
    doc.add_heading("Run inputs", 2)
    doc.add_paragraph("One task prompt for every condition: task/common_prompt.md. B adds only the FLAI database list "
                      "(task/condition_B_prompt.md). C sends the same prompt through FLAI. One run per model and condition.")
    t = doc.add_table(rows=1, cols=5)
    t.style = "Light Grid Accent 1"
    for i, h in enumerate(["Model id (as sent)", "Provider", "Declared max output tokens", "Reasoning effort", "Mean tokens in / out (this case)"]):
        t.rows[0].cells[i].text = h
    for m in runmod.MODELS:
        d = run_inputs(m, "A")
        mine = [r for r in rows if r["model"] == m]
        mean = (f"{sum(r['prompt_tokens'] or 0 for r in mine) // len(mine)} / {sum(r['completion_tokens'] or 0 for r in mine) // len(mine)}"
                if mine else "")
        c = t.add_row().cells
        for i, v in enumerate([m, d["provider"], d["declared_max_output_tokens"] or "none (provider default)", d["reasoning_effort"], mean]):
            c[i].text = str(v)
    doc.add_paragraph("FLAI (C) also uses gpt-4o for its internal query and summary steps. Those tokens and their cost are "
                      "included in each C run's cost (run_metadata.json, flai_helpers).")
    doc.add_heading("Differences from the protocol", 2)
    for g in DEVIATIONS:
        doc.add_paragraph(g, style="List Bullet")
    if rows:
        doc.add_heading("Run results", 2)
        t = doc.add_table(rows=1, cols=7)
        t.style = "Light Grid Accent 1"
        for i, h in enumerate(["Condition", "Model", "Step 1", "Step 2", "Step 3-4", "Step 5", "Cost $"]):
            t.rows[0].cells[i].text = h
        for r in rows:
            c = t.add_row().cells
            s34 = " / ".join(x for x in (r["step3"], r["step4"]) if x)
            for i, v in enumerate([r["condition"], r["model"], r["step1"], r["step2"], s34, r["step5"], f"{r['cost_usd'] or 0:.3f}"]):
                c[i].text = str(v)
    doc.add_heading("Remaining gaps", 2)
    for g in ["Steps 6-7 (visual plan and infographic) were not run for any condition.",
              "One run per model and condition. No repeats.",
              "Step 5 is scored with code checks only (no human or model judge)."]:
        doc.add_paragraph(g, style="List Bullet")
    doc.save(os.path.join(cdir, f"Case_{case.split('_')[1]}_Readiness_Report.docx"))


VERIFY = '''#!/usr/bin/env python3
"""Score a submission folder (assessment.json, optional story.md) for this case. Standard library only, no API calls.
    python3 {case}/verifier/verify.py --submission {case}/reference [--output results.json]"""
import argparse, json, os, sys
case_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.environ["V4_CASES"] = os.path.dirname(case_dir)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(case_dir)), "scripts", "scoring"))
import score  # noqa: E402
p = argparse.ArgumentParser()
p.add_argument("--submission", default=os.path.join(case_dir, "reference"))
p.add_argument("--output")
a = p.parse_args()
ans = json.load(open(os.path.join(a.submission, "assessment.json")))
if os.path.basename(os.path.normpath(a.submission)) == "reference":   # the key lists no evidence: use the required sources
    ans["stage2"] = {{"evidence_used": json.load(open(os.path.join(case_dir, "sources.json")))["required"]}}
sf = os.path.join(a.submission, "story.md")
r = score.score(os.path.basename(case_dir), ans, open(sf).read() if os.path.exists(sf) else None)
summary = {{k: (f"{{v['found']}}/{{v['required']}}" if k == "step2" else f"{{v['passed']}}/{{v['checks']}}") for k, v in r["steps"].items()}}
print(json.dumps({{"case": r["case"], "steps": summary,
                  "critical_failures": [c for v in r["steps"].values() for c in v.get("critical_failures", [])]}}, indent=1))
if a.output:
    json.dump(r, open(a.output, "w"), indent=1, default=str)
'''


def build_case(case):
    cdir = os.path.join(OUT, case)
    legacy = os.path.join(ROOT, "data", "original_cases", case) if int(case.split("_")[1]) <= 9 else None
    v4 = os.path.join(ROOT, "data", "case_definitions", case)
    q = open(os.path.join(v4, "question.md")).read()
    if os.path.exists(os.path.join(v4, "key.json")):
        key = json.load(open(os.path.join(v4, "key.json")))
    else:                                   # unchanged from the original case: its reference answer is the key
        key = json.load(open(os.path.join(legacy, "reference", "assessment.json")))
        if case == "case_4":
            key["stage3"]["warning_event_id"] = "KBMX.FL.W.0067"   # same correction as score.py's selftest
    spec = json.load(open(os.path.join(v4, "sources.json")))
    for sub in ("task", "evidence/raw", "evidence/data", "reference", "runs/A", "runs/B", "runs/C", "verifier"):
        os.makedirs(os.path.join(cdir, sub), exist_ok=True)
    shutil.copy(os.path.join(v4, "assertions.json"), cdir)
    shutil.copy(os.path.join(v4, "sources.json"), cdir)
    # task
    open(os.path.join(cdir, "task", "common_prompt.md"), "w").write(runmod.question(case, "alone"))
    open(os.path.join(cdir, "task", "condition_B_prompt.md"), "w").write(runmod.question(case, "datalist"))
    for fn, old in (("pilot_prompt.md", "question.md"), ("instruction.md", "instruction.md")):
        src = os.path.join(legacy, "task", old) if legacy else ""
        if legacy and os.path.exists(src):
            shutil.copy(src, os.path.join(cdir, "task", fn))
        else:
            open(os.path.join(cdir, "task", fn), "w").write(runmod.question(case, "alone"))
    # evidence
    ev = os.path.join(cdir, "evidence")
    rows = []
    if legacy and os.path.isdir(os.path.join(legacy, "evidence")):
        for sub in ("raw", "data"):
            s = os.path.join(legacy, "evidence", sub)
            if os.path.isdir(s):
                shutil.copytree(s, os.path.join(ev, sub), dirs_exist_ok=True)
        rows = list(csv.DictReader(open(os.path.join(legacy, "evidence", "MANIFEST.csv"))))
    else:
        rows = datasets(case, ev)
    have = {os.path.basename(r["file"]) for r in rows}
    rows += nws_rows(case, ev, spec, have)
    write_manifest(ev, rows)
    have6 = reference(case, cdir, key, legacy)
    case_json(case, cdir, q, key, spec, legacy)
    open(os.path.join(cdir, "verifier", "verify.py"), "w").write(VERIFY.replace("{case}", case).replace("{{", "{").replace("}}", "}"))
    # runs
    rp = os.path.join(cdir, "runs", "reported_pilot.json")
    pilot = os.path.join(os.path.expanduser("~/Downloads"), case, "runs", "reported_pilot.json")
    if os.path.exists(pilot):
        shutil.copy(pilot, rp)
    else:
        json.dump({"case_id": case, "status": "NO_REPORTED_PILOT", "note": "No earlier workbook runs are on file for this case version."},
                  open(rp, "w"), indent=1)
    rr = runs(case, cdir)
    write_csv(os.path.join(cdir, "runs", "cost_summary.csv"), rr)
    readme(case, cdir, q, spec, len(rr), have6)
    readiness_docx(case, cdir, q, rr, have6)
    return rr


def shared():
    json.dump({"conditions": CONDITIONS, "task_prompt": "<case>/task/common_prompt.md. B adds the FLAI database list (<case>/task/condition_B_prompt.md)",
               "models": {m: {L: run_inputs(m, L) for L in "ABC"} for m in runmod.MODELS},
               "price_usd_per_1M_tokens": {m: {"input": v[1], "output": v[2]} for m, v in runmod.MODELS.items()},
               "flai_helper_price_usd_per_1M_tokens": runmod.HELPER_PRICE,
               "runs_per_condition": 1, "web_tools": False, "deviations_from_protocol": DEVIATIONS},
              open(os.path.join(OUT, "run_config.json"), "w"), indent=1)


def summary(all_rows):
    write_csv(os.path.join(RESULTS, "COSTS.csv"), all_rows)
    by = {}
    for r in all_rows:
        by.setdefault((r["model"], r["condition"]), []).append(r)

    def rate(rs, k):
        num = den = 0
        for r in rs:
            if r[k]:
                a, b = map(int, r[k].split("/"))
                num, den = num + a, den + b
        return f"{100 * num / den:.0f}%" if den else ""
    lines = ["# v4 results by model and condition", "",
             f"Built {NOW}. A = model alone, B = + data-source list, C = FLAI. Percent of checks passed, summed over the cases run.", "",
             "| Model | Cond. | Cases | Step 1 | Step 2 | Step 3 | Step 4 | Step 5 | Critical fails | Mean $/case | Total $ |",
             "|---|---|---|---|---|---|---|---|---|---|---|"]
    for (m, c), rs in sorted(by.items()):
        tot = sum(r["cost_usd"] or 0 for r in rs)
        lines.append(f"| {m} | {c} | {len(rs)} | " + " | ".join(rate(rs, f"step{i}") for i in range(1, 6)) +
                     f" | {sum(r['critical_failures'] for r in rs)} | {tot / len(rs):.3f} | {tot:.2f} |")
    lines.append(f"\nTotal spend: ${sum(r['cost_usd'] or 0 for r in all_rows):.2f} over {len(all_rows)} runs.")
    open(os.path.join(RESULTS, "RESULTS.md"), "w").write("\n".join(lines) + "\n")


def main():
    cases = sorted(os.listdir(os.path.join(ROOT, "data", "case_definitions")), key=lambda c: int(c.split("_")[1]))
    os.makedirs(OUT, exist_ok=True)
    shared()
    allr = []
    for case in cases:
        if os.path.isdir(os.path.join(OUT, case, "runs")):
            for L in "ABC":
                shutil.rmtree(os.path.join(OUT, case, "runs", L), ignore_errors=True)
        rr = build_case(case)
        allr += rr
        print(case, len(rr), "runs")
    summary(allr)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
