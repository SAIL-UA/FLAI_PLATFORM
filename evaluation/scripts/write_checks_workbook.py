"""Write results/final/checks_comparison.xlsx: every check with the reference value and each system's answer and result
(verifier 1.1), plus the briefings and a summary sheet."""
import csv, json, os, sys
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIN = os.path.join(ROOT, "results", "final")
CASES_DIR = os.path.join(ROOT, "cases_all")   # case_2..4 Shenglin, case_5..9 ours
sys.path.insert(0, os.path.join(ROOT, "shared"))
import evaluate as ev  # noqa: E402

cc = json.load(open(os.path.join(FIN, "code_checks.json")))
res = cc["results"]
T1 = list(csv.DictReader(open(os.path.join(FIN, "table1_main.csv"))))
TITLE = {"case_2": "Dallas County flash-flood warning (2024-09-14 03:30Z)",
         "case_3": "Birmingham flash-flood warning update (2021-10-07 01:30Z)",
         "case_4": "Selma Alabama River flood (2020-03-06 11:00Z)",
         "case_5": "Gulf Shores / Foley Flash Flood Emergency, Hurricane Sally (2020-09-16 17:00Z)",
         "case_6": "Huntsville flash flood warning after an overnight cancellation (2024-05-09 14:30Z)",
         "case_7": "Tombigbee River at Demopolis after the crest (2019-03-06 16:00Z)",
         "case_8": "Control: Tuscaloosa just after a warning was cancelled (2025-04-06 13:45Z)",
         "case_9": "Mobile County flash flood warning + SVI (2023-06-19 18:45Z)"}
CASES = list(TITLE)
SETS = [("Summary (all 8)", ""), ("Summary Shenglin 2-4", "_shenglin"), ("Summary ours 5-9", "_ours")]

def label(k):
    kind, model, run = k.split("__")
    return {"flai": f"FLAI ({model})", "packet": f"{model} + packet", "question": f"{model}, question only"}[kind] + f" {run}"

ORDER = []
for kind in ("flai", "packet", "question"):
    for r in T1:
        if r["kind"] == kind:
            for run in ("r1", "r2"):
                ORDER.append(f"{kind}__{r['model']}__{run}")

def show(v):
    if v == "<missing>": return "(missing)"
    if v is None: return "null"
    if isinstance(v, (list, dict, bool)): return json.dumps(v)
    return str(v)

H = Font(bold=True, color="FFFFFF"); HF = PatternFill("solid", fgColor="1F4E78")
OK = PatternFill("solid", fgColor="E2EFDA"); BAD = PatternFill("solid", fgColor="F8CBAD")
EQ = PatternFill("solid", fgColor="FFF2CC"); EXC = PatternFill("solid", fgColor="D9D9D9")
WRAP = Alignment(wrap_text=True, vertical="top")

wb = Workbook()
ws = wb.active; ws.title = "README"
readme = [
    ["Checks comparison: FLAI vs OpenAI models on 8 cases (Shenglin's case_2-4 and the FLAI team's case_5-9)"],
    ["Verifier", cc.get("verifier", "shared/evaluate.py 1.1")],
    ["Runs", "2 per condition (r1, r2). FLAI gets the question only; '+ packet' gets Shenglin's evidence folder; 'question only' gets no evidence."],
    ["Reference", "Each case's reference/assessment.json (expected value column) and reference/story.md (Briefings sheet): Shenglin's for case_2-4, the FLAI team's for case_5-9."],
    ["Cell colours", "green = pass; red = fail; yellow = accepted equivalent (verifier 1.1); grey row = excluded check (not scored for any system)."],
    ["Scored checks", "294 per run: Shenglin's 109 (43 + 25 + 41; 6 of 115 assertions excluded: packet source IDs and the Texas distractor) and ours 185 (37 + 36 + 41 + 31 + 40, none excluded)."],
    ["Sheets", "Summary for all 8 cases and for each set; one sheet per case (rows = checks, columns = systems); Briefings (reference and every system's public story)."],
]
for row in readme: ws.append(row)
ws["A1"].font = Font(bold=True, size=13); ws.column_dimensions["A"].width = 16; ws.column_dimensions["B"].width = 120
for r in ws.iter_rows(min_row=2): 
    for c in r: c.alignment = WRAP

for title, suf in SETS:
    rows = list(csv.DictReader(open(os.path.join(FIN, f"table1_main{suf}.csv"))))
    s = wb.create_sheet(title)
    n = int(rows[0]["checks_total"])
    s.append(["System", "Tier", f"Checks passed per run (of {n})", "Checks % mean", "SD", "95% CI low", "95% CI high",
              "Critical failures / run", "Briefing (of 20)", "Cost / case (USD)", "Time / case (s)"])
    for r in rows:
        s.append([r["system"], r["tier"], float(r["checks_passed_per_run"]), float(r["checks_pct_mean"]), float(r["checks_pct_sd"]),
                  float(r["ci95_low"]), float(r["ci95_high"]), float(r["critical_fails_per_run"]), float(r["briefing_mean_of_20"]) if r["briefing_mean_of_20"] else None,
                  float(r["cost_per_case_usd"]), float(r["seconds_per_case"])])
    s.append(["Reference", "-", n, 100, None, None, None, 0, None, None, None])
    for c in s[1]: c.font = H; c.fill = HF; c.alignment = WRAP
    for i, w in enumerate([34, 14, 14, 10, 8, 10, 10, 12, 10, 12, 10], 1): s.column_dimensions[get_column_letter(i)].width = w
    s.freeze_panes = "B2"

for case in CASES:
    A = {a["id"]: a for a in json.load(open(os.path.join(CASES_DIR, case, "assertions.json")))}
    w = wb.create_sheet(case)
    w.append([f"{case}: {TITLE[case]}"]); w["A1"].font = Font(bold=True, size=12)
    names = [k for k in ORDER if k in res[case]]
    head = ["Check ID", "Stage", "Field", "Critical", "Operator / tolerance", "Status", "What it tests",
            "Reference (expected)"] + [label(k) for k in names]
    w.append(head)
    for c in w[2]: c.font = H; c.fill = HF; c.alignment = WRAP
    byid = {k: {c["id"]: c for c in res[case][k]} for k in names}
    passes = {k: 0 for k in names}
    for ref in res[case]["reference"]:
        cid = ref["id"]; a = A.get(cid, {})
        status = "excluded: " + ev.EXCLUDED[cid] if cid in ev.EXCLUDED else ("scored; equivalent accepted: " + ev.EQUIVALENT[cid] if cid in ev.EQUIVALENT
                 else ("scored; optional action: " + ", ".join(ev.OPTIONAL_ACTIONS[cid]) if cid in ev.OPTIONAL_ACTIONS else "scored"))
        op = a.get("operator", "exact") + (f", ±{a['tolerance']}" if a.get("tolerance") else "")
        row = [cid, ref["stage"], ref["path"], "yes" if ref["critical"] else "", op, status, a.get("description", ""), show(ref["expected"])]
        for k in names:
            c = byid[k].get(cid); row.append(show(c["actual"]) if c else "")
        w.append(row)
        rr = w.max_row
        for j, k in enumerate(names):
            cell = w.cell(rr, 9 + j); c = byid[k].get(cid)
            if cid in ev.EXCLUDED: cell.fill = EXC
            elif c and c["pass"] and c["note"].startswith("accepted"): cell.fill = EQ
            elif c and c["pass"]: cell.fill = OK
            else: cell.fill = BAD
            if c and c["pass"] and cid not in ev.EXCLUDED: passes[k] += 1
        if cid in ev.EXCLUDED:
            for j in range(1, 9): w.cell(rr, j).fill = EXC
        for cell in w[rr]: cell.alignment = WRAP
    n = len([1 for r in res[case]["reference"] if r["id"] not in ev.EXCLUDED])
    w.append(["Scored checks passed", "", "", "", "", "", "", f"{n}/{n}"] + [f"{passes[k]}/{n}" for k in names])
    for cell in w[w.max_row]: cell.font = Font(bold=True)
    for i, wd in enumerate([26, 6, 30, 8, 14, 30, 40, 28] + [22] * len(names), 1): w.column_dimensions[get_column_letter(i)].width = wd
    w.freeze_panes = "I3"

b = wb.create_sheet("Briefings")
b.append(["Case", "System", "Briefing judged (stage 5)"])
for c in b[1]: c.font = H; c.fill = HF
for case in CASES:
    b.append([case, "REFERENCE (Shenglin)" if case in ("case_2", "case_3", "case_4") else "REFERENCE (FLAI team)", open(os.path.join(CASES_DIR, case, "reference", "story.md")).read()])
    for k in ORDER:
        d = os.path.join(FIN, "runs", case, k)
        for f in ("story.md", "story_extracted.md"):
            p = os.path.join(d, f)
            if os.path.exists(p):
                b.append([case, label(k), open(p).read()[:32000]]); break
for i, wd in enumerate([9, 30, 140], 1): b.column_dimensions[get_column_letter(i)].width = wd
for r in b.iter_rows(min_row=2):
    for c in r: c.alignment = WRAP
b.freeze_panes = "C2"
out = os.path.join(FIN, "checks_comparison.xlsx"); wb.save(out); print("wrote", out)
