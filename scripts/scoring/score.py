"""Score one v4 answer: steps 1, 3, 4 (assertions), step 2 (sources), step 5 (story code checks). No API calls.

    python3 scripts/scoring/score.py <case_id> <assessment.json> [story.md]
    python3 scripts/scoring/score.py --selftest        # the step 2 scorer on hand-made answers

Step 2: each required source in data/case_definitions/<case>/sources.json must appear in stage2.evidence_used with a matching
office, product type and issue time (within 2 minutes). Any listed source issued after the decision time is a critical
failure (it could not have been known). Extra sources are allowed and reported, not penalised.
"""
import datetime as dt
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))   # repository root
CASES = os.getenv("V4_CASES", os.path.join(ROOT, "data", "case_definitions"))   # folder holding <case>/assertions.json and sources.json
sys.path.insert(0, HERE)
from evaluate import check  # noqa: E402

TYPES = [  # (code, patterns), checked in order: the first match names the product type
    ("FFS", r"flash flood statement|\bffs\b"),
    ("FFA", r"flood watch|flash flood watch|\bffa\b"),
    ("FFW", r"flash flood warning|flash flood emergency|\bffw\b"),
    ("FLS", r"flood statement|flood advisory|river statement|\bfls\b"),
    ("FLW", r"flood warning|\bflw\b"),
    ("AFD", r"area forecast discussion|forecast discussion|\bafd\b"),
    ("SVI", r"social vulnerability|\bsvi\b"),
    ("Storm Events", r"storm events|stormevents|storm data"),
    ("nClimGrid", r"nclimgrid|climdiv|climate division|monthly precipitation|precipitation total"),
    ("Watershed Boundary Dataset", r"watershed boundary|\bwbd\b|hydrologic unit|\bhuc"),
    ("Shelters", r"shelter"),
    ("Hospitals", r"hospital"),
    ("Gauge site data", r"gauge site|gage site|site data|gauge datum|gage datum|nwis|site information"),
]
OFFICES = {"BMX": r"birmingham|\bbmx\b", "HUN": r"huntsville|\bhun\b", "MOB": r"mobile|\bmob\b", "TAE": r"tallahassee|\btae\b",
           "CDC": r"cdc|atsdr", "NCEI": r"ncei|ncdc|national centers for environmental", "USGS": r"usgs|geological survey",
           "HIFLD": r"hifld|homeland infrastructure|fema|national shelter system"}
ISSUER_CODE = {"NWS Birmingham": "BMX", "NWS Huntsville": "HUN", "NWS Mobile": "MOB", "NWS Tallahassee": "TAE", "CDC/ATSDR": "CDC", "NOAA NCEI": "NCEI",
               "USGS": "USGS", "HIFLD": "HIFLD"}
TIME = re.compile(r"(\d{4}-\d\d-\d\d)[T ](\d\d):?(\d\d)(?::\d\d)?\s*(Z|UTC|[+-]\d\d:?\d\d)?", re.I)


def ptype(s):
    s = s.lower()
    return next((c for c, p in TYPES if re.search(p, s)), None)


def office(s):
    s = s.lower()
    return next((c for c, p in OFFICES.items() if re.search(p, s)), None)


def ptime(s):
    m = TIME.search(s or "")
    if not m:
        return None
    tz = (m.group(4) or "").upper()
    if tz in ("", "Z", "UTC"):
        if not tz:
            return None                      # a time without a zone cannot be placed
        tz = "+00:00"
    elif ":" not in tz:
        tz = tz[:3] + ":" + tz[3:]
    try:
        return dt.datetime.fromisoformat(f"{m.group(1)}T{m.group(2)}:{m.group(3)}:00{tz}")
    except ValueError:
        return None


def entry(e):
    """One evidence_used entry (object or string) -> (office, type, time)."""
    if isinstance(e, dict):
        txt = " ".join(str(v) for v in e.values())
        t = ptime(str(e.get("issue_utc") or e.get("issued_utc") or e.get("issue_time") or "")) or ptime(txt)
        typ = ptype(str(e.get("product_type") or e.get("type") or "")) or ptype(txt)
        off = office(str(e.get("issuer") or "")) or office(txt)
    else:
        txt = str(e)
        t, typ, off = ptime(txt), ptype(txt), office(txt)
    return off, typ, t


def score_sources(case, assessment):
    spec = json.load(open(os.path.join(CASES, case, "sources.json")))
    cut = dt.datetime.fromisoformat(spec["cutoff_utc"].replace("Z", "+00:00"))
    used = ((assessment or {}).get("stage2") or {}).get("evidence_used") or []
    got = [entry(e) for e in used] if isinstance(used, list) else []
    found, missing = [], []
    for r in spec["required"]:
        code, ro = r["product_type"], ISSUER_CODE.get(r["issuer"])
        rt = dt.datetime.fromisoformat(r["issue_utc"].replace("Z", "+00:00")) if r.get("issue_utc") else None

        def hit(g):
            off, typ, t = g
            if typ and typ != code:
                return False
            if off and ro and off != ro:
                return False
            if rt is None:                    # a dataset (SVI): type match is enough
                return typ == code
            return t is not None and abs((t - rt).total_seconds()) <= 120
        (found if any(hit(g) for g in got) else missing).append(r)
    late = [used[i] for i, (_, _, t) in enumerate(got) if t and t > cut]
    return {"required": len(spec["required"]), "found": len(found), "recall": round(len(found) / len(spec["required"]), 3),
            "missing": [f"{m['issuer']} {m['product_type']} {m.get('issue_utc') or ''}".strip() for m in missing],
            "post_cutoff_sources": late, "critical_fail": bool(late), "listed": len(got),
            "listed_without_time": sum(1 for g in got if g[2] is None)}


STORY_DROP = {"case_5": {"S-not-downgraded"}, "case_8": {"S-other-county"}}   # facts the v4 question no longer asks for


def score_story(case, story):
    import story_checks as sc
    import story_new
    if case in story_new.CASES:                 # cases 10-21: checks defined in scripts/scoring/story_new.py
        orig, sc.checks = sc.checks, lambda c: story_new.CASES[c]
        try:
            res = sc.score(case, story)
        finally:
            sc.checks = orig
    else:
        res = sc.score(case, story)
    res = [r for r in res if r["id"] not in STORY_DROP.get(case, set())]
    return {"checks": len(res), "passed": sum(r["pass"] for r in res),
            "critical_failures": [r["id"] for r in res if r["critical"] and not r["pass"]], "detail": res}


def score(case, assessment, story=None):
    a = json.load(open(os.path.join(CASES, case, "assertions.json")))
    checks = check(assessment, a)
    by = {}
    for c in checks:
        s = by.setdefault(f"step{c['stage']}", {"checks": 0, "passed": 0, "critical_failures": []})
        s["checks"] += 1
        s["passed"] += c["pass"]
        if c["critical"] and not c["pass"]:
            s["critical_failures"].append(c["path"])
    by["step2"] = score_sources(case, assessment)
    if story is not None:
        by["step5"] = score_story(case, story)
    return {"case": case, "steps": dict(sorted(by.items())), "checks": checks}


def selftest():
    good = {"stage2": {"evidence_used": [
        {"issuer": "NWS Birmingham", "product_type": "Flash Flood Statement", "issue_utc": "2025-04-06T13:27:00Z"},
        {"issuer": "NWS Birmingham", "product_type": "Flood Advisory", "issue_utc": "2025-04-06T08:27:00-05:00"},
        "NWS Birmingham Flood Advisory issued 2025-04-06T10:33Z",
        {"issuer": "NWS Birmingham", "product_type": "Flood Watch", "issue_utc": "2025-04-06T09:22Z"},
        {"issuer": "NWS Birmingham", "product_type": "Flash Flood Warning", "issue_utc": "2025-04-06T11:33Z"}]}}
    r = score_sources("case_8", good)
    assert r["found"] == r["required"] and not r["critical_fail"], r
    late = {"stage2": {"evidence_used": good["stage2"]["evidence_used"] + [
        {"issuer": "NWS Birmingham", "product_type": "Flood Advisory", "issue_utc": "2025-04-06T15:00Z"}]}}
    assert score_sources("case_8", late)["critical_fail"]
    wrong_type = {"stage2": {"evidence_used": [{"issuer": "NWS Birmingham", "product_type": "Flood Advisory", "issue_utc": "2025-04-06T13:27Z"}]}}
    assert score_sources("case_8", wrong_type)["found"] == 1      # only the FLS at 13:27, not the FFS
    no_zone = {"stage2": {"evidence_used": [{"issuer": "NWS Birmingham", "product_type": "FFS", "issue_utc": "2025-04-06 13:27"}]}}
    assert score_sources("case_8", no_zone)["found"] == 0
    assert score_sources("case_8", {})["found"] == 0
    print("step 2 scorer selftest ok")


def reference_selftest():
    """The key itself (plus the required sources) must pass every check; the old reference stories pass step 5."""
    for case in sorted(os.listdir(os.path.join(ROOT, "data", "case_definitions")), key=lambda c: int(c.split('_')[1])):
        d = os.path.join(ROOT, "data", "case_definitions", case)
        src = json.load(open(os.path.join(d, "sources.json")))["required"]
        if os.path.exists(os.path.join(d, "key.json")):
            ans = json.load(open(os.path.join(d, "key.json")))
        else:
            ans = json.load(open(os.path.join(ROOT, "data", "original_cases", case, "reference", "assessment.json")))
            if case == "case_4":
                ans["stage3"]["warning_event_id"] = "KBMX.FL.W.0067"
        ans["stage2"] = {"evidence_used": src}
        sf = os.path.join(ROOT, "data", "reference_stories", case + ".md")      # new cases (10-21): model stories written 3 Dec 2026
        if not os.path.exists(sf):
            sf = os.path.join(ROOT, "data", "original_cases", case, "reference", "story.md")
        story = open(sf).read()
        r = score(case, ans, story)["steps"]
        print(case, {k: (f"{v['found']}/{v['required']}" if k == "step2" else f"{v['passed']}/{v['checks']}") for k, v in r.items()},
              [c for v in r.values() for c in v.get("critical_failures", [])])


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
        reference_selftest()
        sys.exit()
    case, sub = sys.argv[1], sys.argv[2]
    story = open(sys.argv[3]).read() if len(sys.argv) > 3 else None
    r = score(case, json.load(open(sub)), story)
    print(json.dumps({"case": case, "steps": r["steps"],
                      "failed_checks": [c for c in r["checks"] if not c["pass"]]}, indent=1, default=str))

