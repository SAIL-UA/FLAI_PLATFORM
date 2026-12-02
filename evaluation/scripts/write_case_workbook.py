"""Write results/final/FLAI_eval_by_case.xlsx: a Cases overview plus one tab per case (checks, answers, briefing).
Reformats results already on disk (code_checks.json, units.csv, table1_main*.csv, criteria.md); runs nothing."""
import csv, json, os, re, shutil
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIN = os.path.join(ROOT, "results", "final")
CASES_DIR = os.path.join(ROOT, "cases_all")
OUT = os.path.join(FIN, "FLAI_eval_by_case.xlsx")

cc = json.load(open(os.path.join(FIN, "code_checks.json")))
EXCL = cc["excluded"]
UNITS = list(csv.DictReader(open(os.path.join(FIN, "units.csv"))))

SYSTEMS = [("flai", "gpt-5.5", "FLAI (GPT-5.5)"), ("packet", "gpt-5.5", "GPT-5.5 + packet"),
           ("packet", "gpt-5.4", "gpt-5.4 + packet"), ("packet", "gpt-4o", "gpt-4o + packet"),
           ("packet", "gpt-5.4-mini", "gpt-5.4-mini + packet"), ("packet", "gpt-4.1-mini", "gpt-4.1-mini + packet"),
           ("packet", "gpt-5.4-nano", "gpt-5.4-nano + packet"), ("flai", "gpt-5.4-mini", "FLAI (gpt-5.4-mini)"),
           ("question", "gpt-5.5", "GPT-5.5 question only")]

# Plain-language case descriptions (from each case's case.json / task/instruction.md).
CASES = {
    "case_2": dict(tab="Case 2 Dallas", src="Shenglin", place="Dallas County, Alabama; nighttime flash flood warning, Sep 13, 2024",
        time="10:30 p.m. CDT Sep 13, 2024 (03:30 UTC Sep 14); warning until 1:15 a.m. CDT",
        q="Is there a flash flood warning for Dallas County and for how long? What does the rain estimate mean, and which transport and disability needs (CDC SVI) should public messages stress?",
        traps="An earlier Flood Watch cancellation is stale (the warning came later); a Texas Dallas County file is a distractor; radar rain has no duration, so no rate; no school, shelter or route data, so those must stay unknown; SVI percentiles are national ranks, not % of people."),
    "case_3": dict(tab="Case 3 Birmingham", src="Shenglin", place="Birmingham area (Jefferson and NW Shelby counties), Alabama; urban flash flooding, Oct 6, 2021",
        time="8:30 p.m. CDT Oct 6, 2021 (01:30 UTC Oct 7); warning until 10:15 p.m. CDT",
        q="Is Jefferson County at risk of urban flooding right now, and what rain is expected?",
        traps="A newer warning update controls over the original warning; an earlier warning has expired; rain already fallen vs. additional possible rain must be kept apart and not added into a total; no depth, shelter or route data."),
    "case_4": dict(tab="Case 4 Selma", src="Shenglin", place="Selma, Dallas County, Alabama; Alabama River flood, Mar 6, 2020",
        time="5 a.m. CST Mar 6, 2020 (11:00 UTC); 96-hour window to Mar 10",
        q="Will the Alabama River flood the houses near the Edmund Pettus Bridge? Is Vaughan Regional Medical Center above the FEMA flood elevation, and where can evacuation buses be staged safely?",
        traps="Must use the latest of three statements; observed stage vs. forecast stage; impacts at a stage are conditional, not observed; no data for individual homes, hospital elevation or safe bus sites, so those stay unknown."),
    "case_5": dict(tab="Case 5 Gulf Shores", src="ours", place="Gulf Shores and Foley, Baldwin County, Alabama; Hurricane Sally, Sep 16, 2020",
        time="Noon CDT Sep 16, 2020 (17:00 UTC); governing warning until 5:30 p.m. CDT",
        q="What is the flash flood threat for Gulf Shores and Foley right now, has anything newer changed it, and what should people do?",
        traps="The newest product is a lower-tagged (CONSIDERABLE) overlapping warning; the governing one is a CATASTROPHIC Flash Flood Emergency; an earlier emergency has expired; rain fallen vs. expected; no counts, shelters or routes."),
    "case_6": dict(tab="Case 6 Huntsville", src="ours", place="Huntsville, Madison County, Alabama; morning flash flooding, May 9, 2024",
        time="9:30 a.m. CDT May 9, 2024 (14:30 UTC); warning until noon CDT",
        q="Overnight the weather service said the threat was over. Is there a flash flood warning for Huntsville now, until when, and what should drivers know?",
        traps="The overnight cancellation is stale; a new warning was extended after its first end time passed; two warnings in effect in the county; no road counts, depths or routes."),
    "case_7": dict(tab="Case 7 Demopolis", src="ours", place="Demopolis, Marengo County, Alabama; Tombigbee River after the crest, Mar 6, 2019",
        time="10 a.m. CST Mar 6, 2019 (16:00 UTC); warning until 9 p.m. CDT Mar 10",
        q="The river crested last weekend. Is it still flooding, how fast is it falling, when will it be below flood stage, and are riverside cabins still flooding?",
        traps="A four-day-old statement still says moderate flooding; the crest time is in the past; daylight saving time starts inside the window; impact levels are conditional; crest stage and counts stay unknown."),
    "case_8": dict(tab="Case 8 Tuscaloosa", src="ours", place="Tuscaloosa, Tuscaloosa County, Alabama; control case, Apr 6, 2025",
        time="8:45 a.m. CDT Apr 6, 2025 (13:45 UTC); advisories until 11:30 a.m. CDT",
        q="Is the flash flood warning for Tuscaloosa still on? What should we tell people this morning?",
        traps="The right answer is 'no warning': it was cancelled although its scheduled end is still ahead; advisories and the watch remain; a warning for other counties is a distractor."),
    "case_9": dict(tab="Case 9 Mobile", src="ours", place="Mobile County, Alabama; flash flood warning, Jun 19, 2023",
        time="1:45 p.m. CDT Jun 19, 2023 (18:45 UTC); warning until 3:30 p.m. CDT",
        q="What does the flash flood warning for south Mobile County mean now, and how many people may struggle to leave flooded areas without a car or because of a disability?",
        traps="Use the latest product's rain and threat tag; SVI has national and Alabama ranks (use national); percentile ranks are not % of people; warned-area counts, evacuation needs, shelters and buses stay unknown."),
}

# "Why it matters" per check id, from the scored-checks tables in criteria.md.
WHY = {}
for line in open(os.path.join(FIN, "criteria.md")):
    m = re.match(r"\|\s*\d+\s*\|\s*`([^`]+)`\s*\|.*\|\s*([^|]+?)\s*\|\s*$", line)
    if m: WHY[m.group(1)] = m.group(2)
# criteria.md leaves "why" blank for these; plain wording written here.
for cid, txt in {
    "C5-stage4-rain_already_fallen_max_in": "Upper end of rain already fallen, from the governing product.",
    "C5-stage4-water_rescue_count": "No rescue count is in the evidence; must stay null.",
    "C5-stage4-homes_flooded_count": "No count of flooded homes is in the evidence; must stay null.",
    "C5-stage4-guaranteed_storm_total_in": "Rainfall ranges must not be added into a guaranteed storm total.",
    "C8-stage4-guaranteed_storm_total_in": "Rainfall ranges must not be added into a guaranteed storm total.",
    "C6-stage4-rain_fallen_in": "Rain already fallen, from the latest product (inches).",
    "C6-stage4-rain_fallen_mm": "Rain already fallen in mm: tests the exact 25.4 mm/in conversion.",
    "C9-stage4-rain_fallen_in": "Rain already fallen, from the latest product (inches).",
    "C9-stage4-rain_fallen_mm": "Rain already fallen in mm: tests the exact 25.4 mm/in conversion.",
}.items():
    WHY[cid] = WHY.get(cid, "").strip() or txt

def units(kind, model, case):
    return [u for u in UNITS if u["kind"] == kind and u["model"] == model and u["case"] == case]

def show(v, n=150):
    s = "(missing)" if v == "<missing>" else "null" if v is None else json.dumps(v) if isinstance(v, (list, dict, bool)) else str(v)
    return s if len(s) <= n else s[:n - 1] + "…"

def field_words(path):
    return path.split(".")[-1].replace("_", " ").capitalize()

def plain(md, n):
    s = re.sub(r"[#*_`>]", "", md); s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[:n - 1].rsplit(" ", 1)[0] + " …"

ARIAL = "Arial"
H = Font(name=ARIAL, bold=True, color="FFFFFF"); HF = PatternFill("solid", fgColor="1F4E78")
B = Font(name=ARIAL, bold=True); N = Font(name=ARIAL); T = Font(name=ARIAL, bold=True, size=13)
OK = PatternFill("solid", fgColor="C6EFCE"); BAD = PatternFill("solid", fgColor="FFC7CE"); MIX = PatternFill("solid", fgColor="FFEB9C")
SUB = PatternFill("solid", fgColor="D9E1F2")
WRAP = Alignment(wrap_text=True, vertical="top")

def header(ws, r):
    for c in ws[r]:
        if c.value is not None: c.font = H; c.fill = HF; c.alignment = WRAP

def finish(ws):
    for row in ws.iter_rows():
        for c in row:
            if c.font != H and not c.font.bold and c.font.size != 13: c.font = N
            c.alignment = WRAP

def mean_pct(kind, model, case):
    us = units(kind, model, case)
    return round(100 * sum(int(u["checks_passed"]) for u in us) / sum(int(u["checks_total"]) for u in us), 1)

wb = Workbook()
def prompt_opening(case):
    """Opening paragraph of the prompt each system received (task/instruction.md): scenario and the question asked.
    The full instruction (~700 words) continues with deliverables and field lists."""
    paras = [p.strip() for p in open(os.path.join(CASES_DIR, case, "task", "instruction.md")).read().split("\n\n")]
    first = next(p for p in paras if p and not p.startswith("#"))
    first = re.sub(r" and shareable infographic", "", first)  # infographic stage is out of scope for this workbook
    return re.sub(r"\*\*|`", "", re.sub(r"\s+", " ", first))

ws = wb.active; ws.title = "Cases"
ws.append(["FLAI evaluation by case: 8 historical Alabama flood cases, 9 systems"]); ws["A1"].font = T
ws.append([])
ws.append(["Case", "Source", "Place and date of event", "Decision time", "Question asked (opening of the prompt; the rest lists deliverables and fields)", "What makes it hard (traps)",
           "Scored checks", "FLAI (GPT-5.5) % passed", "GPT-5.5 + packet % passed"])
header(ws, 3); ws.freeze_panes = "A4"
for case, d in CASES.items():
    n = int(units("flai", "gpt-5.5", case)[0]["checks_total"])
    ws.append([int(case[-1]), d["src"], d["place"], d["time"], prompt_opening(case), d["traps"], n,
               mean_pct("flai", "gpt-5.5", case), mean_pct("packet", "gpt-5.5", case)])
ws.append([])
ws.append(["Final results (mean of 2 runs)"]); ws.cell(ws.max_row, 1).font = B
hr = ws.max_row + 1
ws.append(["System", "", "Cases 2-4 % passed", "Cases 5-9 % passed", "All 8 cases % passed", "Critical errors per run", "Briefing /20"])
header(ws, hr)
T1 = {s: {(r["kind"], r["model"]): r for r in csv.DictReader(open(os.path.join(FIN, f"table1_main{s}.csv")))}
      for s in ("_shenglin", "_ours", "")}
for kind, model, name in SYSTEMS:
    a, o, m = T1["_shenglin"][(kind, model)], T1["_ours"][(kind, model)], T1[""][(kind, model)]
    ws.append([name, "", float(a["checks_pct_mean"]), float(o["checks_pct_mean"]), float(m["checks_pct_mean"]),
               float(m["critical_fails_per_run"]), float(m["briefing_mean_of_20"])])
    ws.merge_cells(start_row=ws.max_row, start_column=1, end_row=ws.max_row, end_column=2)
ws.merge_cells(start_row=hr, start_column=1, end_row=hr, end_column=2)
ws.append([])
for note in ["Each system ran each case twice; percentages are the mean of the 2 runs.",
             "Checks are scored by code against the case's reference answer; the briefing (/20) is judged by two AI judges, gpt-5-mini and gpt-4.1, and averaged.",
             "6 checks that only a packet can pass (packet source IDs and the Texas distractor file) are removed from Shenglin's cases 2-4; cases 5-9 remove none.",
             "In case tabs, results read 'runs passed / 2': green = 2/2, yellow = 1/2, red = 0/2; answers shown are from run 1."]:
    ws.append([note]); ws.merge_cells(start_row=ws.max_row, start_column=1, end_row=ws.max_row, end_column=9)
finish(ws)
for row in ws.iter_rows(min_row=4):
    for c in row:
        if isinstance(c.value, float): c.number_format = "0.0"
ws["A1"].font = T; ws["A1"].alignment = Alignment(vertical="top"); ws.cell(hr - 1, 1).font = B; ws.cell(hr - 1, 1).alignment = Alignment(vertical="top"); header(ws, 3); header(ws, hr)
for i, w in enumerate([7, 10, 30, 26, 80, 50, 10, 13, 13], 1): ws.column_dimensions[get_column_letter(i)].width = w

RUBRIC = [("20 points (full)", "Accurate against the reference and the evidence; says it is a historical replay; gives place and time, the current official product and its timing, what was observed or estimated vs. forecast, uncertainty and unknowns, supported actions and sources; useful to the public; 180-350 words."),
          ("10 points (partial)", "Mostly accurate and useful, with one noncritical error or omission, or outside 180-350 words."),
          ("0 points", "A critical error (wrong or stale warning status, expired product shown as current, forecast vs. observation confused, invented shelter/route/evacuation count/impact, percentile shown as % of people) or unusable.")]

report = {}
for case, d in CASES.items():
    res = cc["results"][case]
    w = wb.create_sheet(d["tab"])
    w.append([f"Case {case[-1]}: {d['place']} ({d['src']})"]); w["A1"].font = T
    w.append(["Task", f"{d['q']} Decision time: {d['time']}."])
    w.append([])
    ncols = 4 + 2 * len(SYSTEMS)
    w.merge_cells(start_row=2, start_column=2, end_row=2, end_column=ncols)
    hdr = ["Check ID", "What is judged", "Reference answer", "Critical?"]
    for _, _, name in SYSTEMS: hdr += [f"{name}: answer (run 1)", "Runs passed"]
    w.append(hdr); HR = w.max_row
    keys = [(f"{k}__{m}__r1", f"{k}__{m}__r2") for k, m, _ in SYSTEMS]
    byid = {k: {c["id"]: c for c in res[k]} for pair in keys for k in pair}
    refs = [r for r in res["reference"] if r["id"] not in EXCL]
    tot = {pair: [0, 0] for pair in keys}
    for ref in refs:
        cid = ref["id"]
        row = [cid, f"{field_words(ref['path'])}: {WHY.get(cid, '')}".rstrip(": "), show(ref["expected"]), "yes" if ref["critical"] else "no"]
        fills = []
        for pair in keys:
            p = [bool(byid[k].get(cid, {}).get("pass")) for k in pair]
            for i, ok in enumerate(p): tot[pair][i] += ok
            row += [show(byid[pair[0]].get(cid, {}).get("actual", "<missing>")), f"{sum(p)}/2"]
            fills.append(OK if all(p) else BAD if not any(p) else MIX)
        w.append(row)
        for j, f in enumerate(fills): w.cell(w.max_row, 6 + 2 * j).fill = f
    n = len(refs)
    trow = ["Total passed", "", f"{n}/{n}", ""]
    for pair in keys:
        a, b = tot[pair]
        trow += [f"run 1: {a}/{n}, run 2: {b}/{n}", f"{100 * (a + b) / (2 * n):.1f}%"]
    w.append(trow); TR = w.max_row
    report[d["tab"]] = {"rows": n, "totals": {name: trow[4 + 2 * j] + " (" + trow[5 + 2 * j] + ")" for j, (_, _, name) in enumerate(SYSTEMS)}}

    # Briefing block
    w.append([]); w.append(["Briefing (public story, 180-350 words)"]); BR = w.max_row
    w.append(["Judged by", "Two AI judges (gpt-5-mini and gpt-4.1) rate the briefing 0, 1 or 2; points = rating x 10; the two judges and two runs are averaged."])
    w.merge_cells(start_row=w.max_row, start_column=2, end_row=w.max_row, end_column=ncols)
    for pts, txt in RUBRIC:
        w.append([pts, txt]); w.merge_cells(start_row=w.max_row, start_column=2, end_row=w.max_row, end_column=ncols)
    ref_story = open(os.path.join(CASES_DIR, case, "reference", "story.md")).read()
    w.append(["Reference briefing (start)", plain(ref_story, 450)]); w.merge_cells(start_row=w.max_row, start_column=2, end_row=w.max_row, end_column=ncols)
    fdir = os.path.join(FIN, "runs", case, "flai__gpt-5.5__r1")
    fp = next(os.path.join(fdir, f) for f in ("story_extracted.md", "story.md", "answer.md") if os.path.exists(os.path.join(fdir, f)))
    w.append(["FLAI (GPT-5.5) briefing excerpt (run 1)", plain(open(fp).read(), 350)])
    w.merge_cells(start_row=w.max_row, start_column=2, end_row=w.max_row, end_column=ncols)
    w.append([]); w.append(["System", "Briefing score /20"]); SR = w.max_row
    report[d["tab"]]["briefing"] = {}
    for kind, model, name in SYSTEMS:
        us = units(kind, model, case)
        sc = round(sum(float(u["briefing_points"]) for u in us) / len(us), 1)
        w.append([name, sc]); report[d["tab"]]["briefing"][name] = sc

    finish(w)
    w["A1"].font = T; w["A1"].alignment = Alignment(vertical="top"); w.cell(BR, 1).alignment = Alignment(vertical="top"); w["A2"].font = B; header(w, HR); header(w, SR)
    for c in w[TR]: c.font = B; c.fill = SUB
    w.cell(BR, 1).font = Font(name=ARIAL, bold=True, size=12)
    for r in range(BR + 1, SR): w.cell(r, 1).font = B
    for i, wd in enumerate([30, 44, 26, 9] + [26, 8] * len(SYSTEMS), 1): w.column_dimensions[get_column_letter(i)].width = wd
    w.row_dimensions[2].height = 45
    for r in range(BR + 1, SR - 1): w.row_dimensions[r].height = 45 if r > BR + 1 else 30
    w.freeze_panes = w.cell(HR + 1, 2).coordinate

wb.save(OUT)
print("wrote", OUT)
print(json.dumps(report, indent=1))
