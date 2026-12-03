#!/usr/bin/env python3
"""Score a submission folder (assessment.json, optional story.md) for this case. Standard library only, no API calls.
    python3 case_13/verifier/verify.py --submission case_13/reference [--output results.json]"""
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
    ans["stage2"] = {"evidence_used": json.load(open(os.path.join(case_dir, "sources.json")))["required"]}
sf = os.path.join(a.submission, "story.md")
r = score.score(os.path.basename(case_dir), ans, open(sf).read() if os.path.exists(sf) else None)
summary = {k: (f"{v['found']}/{v['required']}" if k == "step2" else f"{v['passed']}/{v['checks']}") for k, v in r["steps"].items()}
print(json.dumps({"case": r["case"], "steps": summary,
                  "critical_failures": [c for v in r["steps"].values() for c in v.get("critical_failures", [])]}, indent=1))
if a.output:
    json.dump(r, open(a.output, "w"), indent=1, default=str)
