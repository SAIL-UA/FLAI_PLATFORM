"""results/<dir>/FLAI_vs_AI_results.xlsx: tab 1 overall results, then one tab per case (every check vs the reference).

    python3 scripts/write_results_v2_workbook.py                       # results/v2 (GPT-5.5, GPT-5.6 Luna, 2 runs)
    WB_DIR=v3 WB_MODELS=gpt-4o,gpt-5,gpt-5.5,gpt-6.2-sol,gpt-6.2-astra python3 scripts/write_results_v2_workbook.py
"""
import csv
import json
import os
import sys

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V2 = os.path.join(ROOT, "results", os.getenv("WB_DIR", "v2"))
sys.path.insert(0, os.path.join(ROOT, "shared"))
from evaluate import EXCLUDED  # noqa: E402
import story_checks  # noqa: E402

MODELS = os.getenv("WB_MODELS", "gpt-5.5,gpt-5.6-luna").split(",")
NICE = lambda m: m.upper().replace("GPT-4O", "GPT-4o").replace("-SOL", " Sol").replace("-LUNA", " Luna").replace("-ASTRA", " Astra").replace("-TERRA", " Terra")
SYSTEMS = [(f"flai__{m}", f"FLAI + {NICE(m)}") for m in MODELS] + [(f"question__{m}", f"{NICE(m)} alone") for m in MODELS]
LABEL = {**{f"FLAI (answer: {m})": f"FLAI + {NICE(m)}" for m in MODELS}, **{f"{m}, question only": f"{NICE(m)} alone" for m in MODELS}}
BOLD, HEAD = Font(bold=True), PatternFill("solid", fgColor="DDEBF7")
OK, BAD = PatternFill("solid", fgColor="E2EFDA"), PatternFill("solid", fgColor="F8CBAD")
WRAP = Alignment(wrap_text=True, vertical="top")


def rows(name):
    return list(csv.DictReader(open(os.path.join(V2, name))))


def header(ws, r, cols):
    for c, v in enumerate(cols, 1):
        cell = ws.cell(r, c, v)
        cell.font, cell.fill, cell.alignment = BOLD, HEAD, WRAP


def short(v):
    s = v if isinstance(v, str) else json.dumps(v)
    return s if len(s) <= 200 else s[:197] + "..."


cc = json.load(open(os.path.join(V2, "code_checks.json")))["results"]
judg = [json.loads(l) for l in open(os.path.join(V2, "judgments.jsonl"))]


def story_text(case, sysrun):
    o = os.path.join(V2, "runs", case, sysrun)
    # FLAI: the extracted story section, or the whole answer when it has no story section (e.g. gpt-4o on case_4)
    f = next((os.path.join(o, n) for n in ("story_extracted.md", "story.md", "answer.md") if os.path.exists(os.path.join(o, n))), None)
    return open(f).read().strip() if f else ""


# step 5 deterministic story checks (shared/story_checks.py), saved beside code_checks.json
SC = {case: {sr: story_checks.score(case, story_text(case, sr)) for sr in cc[case] if sr != "reference"} for case in cc}
for case in SC:
    SC[case]["reference"] = story_checks.score(case, open(os.path.join(ROOT, "cases_all", case, "reference", "story.md")).read())
json.dump(SC, open(os.path.join(V2, "story_checks.json"), "w"), indent=1)
SYSKEY = {**{f"FLAI (answer: {m})": f"flai__{m}" for m in MODELS}, **{f"{m}, question only": f"question__{m}" for m in MODELS}}
NR = len({sr.rsplit("__", 1)[1] for case in cc for sr in cc[case] if sr != "reference"})   # runs per system
COST = sum(json.loads(l)["cost_usd"] for l in open(os.path.join(V2, "costs.jsonl")))


def sc_sum(prefix, cases):
    L = [r for c in cases for sr, res in SC[c].items() if sr.rsplit("__", 1)[0] == prefix for r in res]
    return sum(r["pass"] for r in L), len(L), sum(r["critical"] and not r["pass"] for r in L)
wb = Workbook()

# ---------------------------------------------------------------- overall
ws = wb.active
ws.title = "Overall"
ws["A1"] = f"FLAI vs plain AI models, same question, no evidence packet (8 cases, steps 1-5, {NR} run(s) each)"
ws["A1"].font = Font(bold=True, size=13)
ws["A2"] = ("Steps 1-4: shared/evaluate.py code checks against the reference answer (294 per run). Step 5: "
            "shared/story_checks.py, deterministic checks of the public story against the reference (125 per run). "
            f"Critical: failed checks flagged critical. {NR} run(s) per system. Cost of this run ${COST:.2f}.")
r = 4
for title, f in (("All 8 cases", "table1_main.csv"),):
    ws.cell(r, 1, title).font = BOLD
    r += 1
    header(ws, r, ["System", "Steps 1-4 checks passed %", "Steps 1-4 checks passed / run", "Steps 1-4 checks total",
                   "Steps 1-4 critical fails / run", "Step 5 story checks passed %", "Step 5 story checks passed / run",
                   "Step 5 story checks total", "Step 5 critical fails / run", "Steps 1-5 overall checks passed %",
                   "Steps 1-5 overall critical fails / run"])
    for x in rows(f):
        r += 1
        for c, v in enumerate([LABEL[x["system"]], float(x["checks_pct_mean"]), float(x["checks_passed_per_run"]),
                               int(x["checks_total"]), float(x["critical_fails_per_run"])], 1):
            ws.cell(r, c, v)
        p, n, crit = sc_sum(SYSKEY[x["system"]], sorted(cc))
        tot = float(x["checks_passed_per_run"]) + p / NR, int(x["checks_total"]) + n // NR   # pooled, every check weighs the same
        for c, v in enumerate([round(100 * p / n, 1), p / NR, n // NR, crit / NR, round(100 * tot[0] / tot[1], 1),
                               float(x["critical_fails_per_run"]) + crit / NR], 6):
            ws.cell(r, c, v)
        ws.cell(r, 10).font = ws.cell(r, 11).font = BOLD
    r += 2

ws.cell(r, 1, "Per case (mean over runs): steps 1-5 overall checks passed / total (code checks + story checks)").font = BOLD
r += 1
per = rows("table2_per_case.csv")
cases = sorted({x["case"] for x in per})
header(ws, r, ["System"] + [f"{c} overall" for c in cases])
for sysname in LABEL:
    r += 1
    d = {x["case"]: x for x in per if x["system"] == sysname}
    ws.cell(r, 1, LABEL[sysname])
    for i, c in enumerate(cases):
        p5, n5, _ = sc_sum(SYSKEY[sysname], [c])
        ws.cell(r, 2 + i, f'{float(d[c]["checks_passed_mean"]) + p5 / NR:g} / {int(d[c]["checks_total"]) + n5 // NR}')
r += 2
ws.cell(r, 1, "Per case (mean over runs): step 5 story checks passed / total").font = BOLD
r += 1
header(ws, r, ["System"] + [f"{c} story" for c in cases])
for sysname in LABEL:
    r += 1
    ws.cell(r, 1, LABEL[sysname])
    for i, c in enumerate(cases):
        p, n, _ = sc_sum(SYSKEY[sysname], [c])
        ws.cell(r, 2 + i, f"{p / NR:g} / {n // NR}")
ws.column_dimensions["A"].width = 46
for col in "BCDEFGHIJKLMNOPQRSTUVWXY":
    ws.column_dimensions[col].width = 14

# ---------------------------------------------------------------- one tab per case
for case in sorted(cc):
    ws = wb.create_sheet(case)
    res = cc[case]
    runs = [(s, lab, run) for s, lab in SYSTEMS for run in range(1, NR + 1) if f"{s}__r{run}" in res]
    ref = {x["id"]: x for x in res["reference"]}
    q = open(os.path.join(ROOT, "cases_all", case, "task", "question.md")).read().splitlines()[0].lstrip("# ")
    ws["A1"] = q
    ws["A1"].font = Font(bold=True, size=13)
    ws["A2"] = "Green = matches the reference answer, red = does not. Excluded checks (packet source IDs) are not scored."
    # summary rows
    header(ws, 4, ["", ""] + [(f"{lab} run {run}" if NR > 1 else lab) for _, lab, run in runs])
    summ = [("Checks passed", lambda L: sum(x["pass"] for x in L)),
            ("Checks scored", lambda L: len(L)),
            ("Critical fails", lambda L: sum(x["critical"] and not x["pass"] for x in L))]
    for i, (name, fn) in enumerate(summ):
        ws.cell(5 + i, 1, name).font = BOLD
        for j, (s, _, run) in enumerate(runs):
            ws.cell(5 + i, 3 + j, fn([x for x in res[f"{s}__r{run}"] if x["id"] not in EXCLUDED]))
    ws.cell(8, 1, "Briefing (of 20)").font = BOLD
    for j, (s, _, run) in enumerate(runs):
        js = [x["rating"] * 10 for x in judg if x["case"] == case and x["system"] == f"{s}__r{run}"]
        ws.cell(8, 3 + j, sum(js) / len(js) if js else None)
    # checks
    r = 10
    header(ws, r, ["Check", "Step", "Critical", "Reference answer"] + [(f"{lab} run {run}" if NR > 1 else lab) for _, lab, run in runs])
    for cid, a in ref.items():
        if cid in EXCLUDED:
            continue
        r += 1
        for c, v in enumerate([cid, a["stage"], "yes" if a["critical"] else "", short(a["expected"])], 1):
            ws.cell(r, c, v).alignment = WRAP
        for j, (s, _, run) in enumerate(runs):
            x = next(y for y in res[f"{s}__r{run}"] if y["id"] == cid)
            cell = ws.cell(r, 5 + j, short(x["actual"]))
            cell.fill, cell.alignment = (OK if x["pass"] else BAD), WRAP
    # step 5: the public story itself, and each judge's rating and reason (reference story = the case's reference/story.md)
    r += 2
    ws.cell(r, 1, "Step 5: public story").font = Font(bold=True, size=12)
    r += 1
    header(ws, r, ["Story check", "Kind", "Critical", "Reference story"] + [(f"{lab} run {run}" if NR > 1 else lab) for _, lab, run in runs])
    ref5 = {x["id"]: x for x in SC[case]["reference"]}
    for i, (cid, a) in enumerate(ref5.items()):
        r += 1
        ws.cell(r, 1, f'{cid}: {a["desc"]}').alignment = WRAP
        ws.cell(r, 2, {"must": "must state", "mustnot": "must not state", "words": "length"}[a["kind"]])
        ws.cell(r, 3, "yes" if a["critical"] else "")
        ws.cell(r, 4, "pass" + (f' ({a["match"]})' if a["match"] else "")).alignment = WRAP
        for j, (s, _, run) in enumerate(runs):
            x = SC[case][f"{s}__r{run}"][i]
            txt = ("pass" if x["pass"] else "FAIL") + (f' ({short(x["match"])})' if x["match"] else "")
            cell = ws.cell(r, 5 + j, txt)
            cell.fill, cell.alignment = (OK if x["pass"] else BAD), WRAP
    r += 1
    ws.cell(r, 1, "Story checks passed").font = BOLD
    for j, (s, _, run) in enumerate(runs):
        L = SC[case][f"{s}__r{run}"]
        ws.cell(r, 5 + j, f'{sum(x["pass"] for x in L)} / {len(L)}').font = BOLD
    r += 1
    ws.cell(r, 1, "Story critical fails").font = BOLD
    for j, (s, _, run) in enumerate(runs):
        ws.cell(r, 5 + j, sum(x["critical"] and not x["pass"] for x in SC[case][f"{s}__r{run}"]))
    r += 2
    header(ws, r, ["", "", "", "Reference story"] + [(f"{lab} run {run}" if NR > 1 else lab) for _, lab, run in runs])
    r += 1
    ws.cell(r, 1, "Story").font = BOLD
    ws.cell(r, 4, open(os.path.join(ROOT, "cases_all", case, "reference", "story.md")).read().strip()).alignment = WRAP
    for j, (s, _, run) in enumerate(runs):
        o = os.path.join(V2, "runs", case, f"{s}__r{run}")
        f = next((os.path.join(o, n) for n in ("story_extracted.md", "story.md") if os.path.exists(os.path.join(o, n))), None)
        ws.cell(r, 5 + j, open(f).read().strip() if f else "(no story)").alignment = WRAP
    ws.row_dimensions[r].height = 409
    r += 1
    ws.cell(r, 1, "Briefing (of 20)").font = BOLD
    for j, (s, _, run) in enumerate(runs):
        js = [x["rating"] * 10 for x in judg if x["case"] == case and x["system"] == f"{s}__r{run}"]
        ws.cell(r, 5 + j, sum(js) / len(js) if js else None).font = BOLD
    for jname in ("gpt-5-mini", "gpt-4.1"):
        r += 1
        ws.cell(r, 1, f"Judge {jname}: rating (0-2) and reason").font = BOLD
        for j, (s, _, run) in enumerate(runs):
            x = next((y for y in judg if y["case"] == case and y["system"] == f"{s}__r{run}" and y["judge"] == jname), None)
            if x:
                ws.cell(r, 5 + j, f'{x["rating"]}: {x["rationale"]}').alignment = WRAP
        ws.row_dimensions[r].height = 200
    # summary values sit under the run columns (shift: summary uses col 3+, checks use col 6+) -> align them
    for i in range(4, 9):
        vals = [ws.cell(i, 3 + j).value for j in range(len(runs))]
        for j in range(len(runs)):
            ws.cell(i, 3 + j).value = None
        for j, v in enumerate(vals):
            ws.cell(i, 5 + j, v)
            if i == 4:
                ws.cell(i, 5 + j).font, ws.cell(i, 5 + j).fill = BOLD, HEAD
    # full prompt (task/question.md, identical for FLAI and the plain models) in row 3
    qtext = open(os.path.join(ROOT, "cases_all", case, "task", "question.md")).read().strip()
    ws.cell(3, 1, "Question / prompt given to every system (task/question.md):\n\n" + qtext).alignment = WRAP
    ws.merge_cells(start_row=3, start_column=1, end_row=3, end_column=4 + len(runs))
    ws.row_dimensions[3].height = 409   # Excel's max row height; the cell scrolls if the text is longer
    ws.freeze_panes = "E11"
    for col, w in zip("ABCD", (34, 6, 8, 24)):
        ws.column_dimensions[col].width = w
    for j in range(len(runs)):
        ws.column_dimensions[chr(ord("E") + j)].width = 20

out = os.path.join(V2, "FLAI_vs_AI_results.xlsx")
wb.save(out)
print(out)
