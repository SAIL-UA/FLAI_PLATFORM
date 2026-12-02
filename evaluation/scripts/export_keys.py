"""Write test_cases_and_answer_keys.xlsx: the 12 scenarios and 40 questions with their reference answers.

Usage: python scripts/export_keys.py test_cases_and_answer_keys.xlsx   (needs openpyxl)
"""
import csv
import json
import os
import sys

import openpyxl
from openpyxl.styles import Alignment, Font

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT = {"MRGL": "Marginal", "SLGT": "Slight", "MDT": "Moderate", "HIGH": "High"}


def fmt_value(v):
    if isinstance(v, dict):
        return "; ".join(f"{k}: {fmt_value(x)}" for k, x in v.items())
    if isinstance(v, list):
        return ", ".join(map(str, v))
    return str(v)


def scenario_answer(k):
    f = k["facts"]
    if "highest_risk_counties" in f:
        return (f"Risk: {k['risk_level']}. Highest-risk counties ({len(f['highest_risk_counties'])}): "
                f"{', '.join(f['highest_risk_counties'])}; {f['highest_risk_population_2022']:,} people. "
                f"{f['counties_under_flood_watch_in_window']} of 67 counties under a Flood Watch.")
    best = {}
    for o in f["excessive_rainfall_outlooks"]:
        d = o["day"]
        if o["share_of_county"] >= 0.25 and ["MRGL", "SLGT", "MDT", "HIGH"].index(o["category"]) >= \
                ["MRGL", "SLGT", "MDT", "HIGH"].index(best.get(d, ("MRGL", 0))[0]):
            best[d] = (o["category"], o["share_of_county"])
    ero = "; ".join(f"Day {d}: {CAT[c]} ({s:.0%} of county)" for d, (c, s) in sorted(best.items())) or "none over the county"
    if f["flood_watches"]:
        w = f["flood_watches"][0]
        start = "now" if not w["start_utc"] else w["start_local"]
        rain = w["rain_in"]
        watch = f"Flood Watch from {start} until {w['end_local']}" + (f", {rain[0]:g}-{rain[1]:g} in (locally {rain[2]:g})" if rain[0] else "")
    else:
        watch = "No Flood Watch issued yet"
    rivers = [f"{r['name']} crest {r['crest_ft']} ft ({r['crest_level']} flood stage)" for r in f["river_forecasts"]
              if r["crest_level"] in ("minor", "moderate", "major")]
    svi = ", ".join(f"{x['variable']} {x['state_rank']}" for x in f["svi_high_factors"][:3]) or "none at or above 0.75"
    return (f"Risk: {k['risk_level']}. Rainfall outlook: {ero}. {watch}. "
            f"Rivers: {'; '.join(rivers) if rivers else 'none forecast to reach flood stage'}. "
            f"Population {f['population_2022']:,}; overall SVI rank {f['svi_overall_state_rank']}; high SVI factors: {svi}.")


def main(out):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Scenarios"
    ws.append(["#", "Scenario id", "Decision time (local)", "Place", "Prompt", "Reference answer (from the official products)",
               "A good answer must also", "Advice expected"])
    for i, s in enumerate(json.load(open(f"{ROOT}/data/scenarios.json")), 1):
        k = s["key"]
        adv = k["actions"]["required_if_none" if k["risk_level"] in ("none", "low") else "required_if_risk"]
        ws.append([i, s["scenario_id"], s["decision_time_local"], s["focus"], s["prompt"], scenario_answer(k),
                   "\n".join(k["key_conclusions"]), "\n".join(adv)])

    ws2 = wb.create_sheet("Questions")
    ws2.append(["#", "Question", "Category", "Answerable from FLAI data", "Changes with time", "Key type",
                "Reference answer", "Expected behaviour", "Notes"])
    gold = json.load(open(f"{ROOT}/data/gold.json"))["questions"]
    label = {"db_static": "fixed answer key", "runtime_context": "no fixed key: live data, checked against what was retrieved",
             "judge_only": "no key: judged on reasoning"}
    for q in csv.DictReader(open(f"{ROOT}/data/questions.csv")):
        g = gold[q["qid"]]
        ref = "; ".join(f"{f['description']}: {fmt_value(f['value'])}" + (f" {f['unit']}" if f.get("unit") and not isinstance(f["value"], (dict, list)) else "")
                        for f in g["facts"]) or "no key"
        ws2.append([q["qid"], q["question"], q["category"], q["answerable"], q["time_sensitive"], label[g["gold_type"]],
                    ref, g["expected_behaviour"], g["notes"]])

    ws3 = wb.create_sheet("Read me")
    for line in [
        "Reference answers come from the frozen database (flai_map_eval) and the archived official products at each decision time.",
        "Scenario risk rule: high = Moderate/High rainfall outlook over at least 25% of the county or a river crest at moderate flood stage;",
        "elevated = Slight over 25%, a Flood Watch, or minor river flooding; low = only Marginal; none = nothing.",
        "SVI values are percentile ranks among Alabama's 67 counties (0 to 1), not percentages of residents.",
        "Built by scripts/export_keys.py from data/scenarios.json, data/questions.csv and data/gold.json.",
    ]:
        ws3.append([line])

    for sh, widths in ((ws, [4, 28, 26, 20, 60, 70, 50, 45]), (ws2, [5, 60, 26, 12, 10, 26, 60, 60, 40]), (ws3, [130])):
        for col, w in zip("ABCDEFGHI", widths):
            sh.column_dimensions[col].width = w
        for row in sh.iter_rows():
            for c in row:
                c.alignment = Alignment(wrap_text=True, vertical="top")
        for c in sh[1]:
            c.font = Font(bold=True)
        sh.freeze_panes = "A2"
    wb.save(out)
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1])
