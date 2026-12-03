"""Leak check: no answer value from a case's key appears in its question (ids, times, numbers other than the
decision time and place).     python3 scripts/leak_check.py"""
import datetime as dt, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)   # repository root
bad = 0
for case in sorted(os.listdir(os.path.join(ROOT, "data", "case_definitions"))):
    d = os.path.join(ROOT, "data", "case_definitions", case)
    q = open(os.path.join(d, "question.md")).read()
    vals = set()
    for a in json.load(open(os.path.join(d, "assertions.json"))):
        if a["path"].startswith("stage1.") and a["path"] != "stage1.window_end_utc":
            continue
        v = a["expected"]
        for x in (v if isinstance(v, list) else [v]):
            if isinstance(x, str) and re.match(r"\d{4}-\d\d-\d\dT", x):
                t = dt.datetime.fromisoformat(x.replace("Z", "+00:00"))
                vals |= {t.strftime("%H:%M"), t.strftime("%H%M") + "Z"}
            elif isinstance(x, str) and re.search(r"\d{4}$", x):
                vals.add(x[-4:])
            elif isinstance(x, (int, float)) and not isinstance(x, bool) and abs(x) >= 10 and x not in (2022,):
                vals.add(str(x))
            elif isinstance(x, str) and x.isupper() and len(x) > 3:
                vals.add(x)
    template = {"CATASTROPHIC", "CONSIDERABLE", "RADAR INDICATED"}   # tag names listed the same way in every case
    vals -= template
    vals -= {"67", "2022"}            # "all 67 counties" and "SVI 2022" are the given place and dataset, not answers
    hits = sorted(v for v in vals if re.search(rf"(?<![\w.]){re.escape(v)}(?![\w])", q))
    print(case, "possible leaks:", hits or "none")
    bad += bool(hits)
sys.exit(1 if bad else 0)
