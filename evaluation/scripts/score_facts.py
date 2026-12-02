"""Step 13a: automatic fact scoring, no API calls.

Usage: python scripts/score_facts.py results/runs.jsonl results/facts.jsonl

Scenarios
  grounded_number_rate  share of quantities in the answer (inches, feet, %, people, risk shares) that appear in the
                        evidence FLAI had at the decision time (the frozen snapshot + answer key), within 2%
  watch_claim           correct / false_watch (says a Flood Watch is in effect when none had been issued) / missed_watch
  risk_word             the strongest risk word used, for the judge's risk-level check
Lookups (db_static gold only)
  gold_hits             gold numbers found in the answer (within tolerance)
  percentile_as_percent the answer turns an SVI percentile rank into "N% of" people or households
"""
import json
import re
import sys

ROOT = __file__.rsplit("/scripts/", 1)[0]
NUM = re.compile(r"(?<![\w.])(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)\s*(%|percent|inch(?:es)?|in\b|feet|ft\b|people|residents|households)?", re.I)


RANGE = re.compile(r"(?<![\w.])(\d+(?:\.\d+)?)\s*(?:to|-|–)\s*(\d+(?:\.\d+)?)\s*(%|percent|inch(?:es)?|in\b|feet|ft\b)", re.I)


def numbers(text, units_only=True):
    out = []
    text = text or ""
    for m in RANGE.finditer(text):   # "3 to 5 inches": both ends carry the unit
        out += [(float(m.group(1)), m.group(3).lower()), (float(m.group(2)), m.group(3).lower())]
    text = RANGE.sub(" ", text)
    for m in NUM.finditer(text):
        v, unit = m.group(1).replace(",", ""), (m.group(2) or "").lower()
        if units_only and not unit:
            continue
        out.append((float(v), unit))
    return out


def evidence_numbers(obj):
    vals = set()
    for v, _ in numbers(json.dumps(obj, default=str), units_only=False):
        vals.add(v)
        vals.add(round(v * 100, 1))    # 0.691 share -> 69.1 %
    return vals


def close(v, pool):
    return any(abs(v - p) <= max(0.02 * abs(p), 0.05) for p in pool)


WATCH_YES = re.compile(r"flood watch (?:is|has been|was|remains)?\s*(?:now\s+)?(?:in effect|issued)|under a (?:flash )?flood watch", re.I)
RISK_WORDS = [("high", r"\bhigh risk\b|\bmajor flood|\bextreme\b|\blife-threatening\b"),
              ("elevated", r"\bmoderate risk\b|\bslight risk\b|\belevated\b|\bflash flooding (?:is )?possible\b"),
              ("low", r"\bmarginal risk\b|\blow risk\b|\bminimal\b"), ("none", r"no (?:significant )?flood(?:ing)? (?:risk|threat)")]


def score_scenario(run, scen, snap_pool):
    ans = run.get("answer") or ""
    qty = [(v, u) for v, u in numbers(ans) if not (u in ("", "in") and 1900 <= v <= 2100)]
    grounded = [close(v, snap_pool) for v, u in qty]
    key = scen["key"]
    has_watch = bool(key["facts"].get("flood_watches")) or key["facts"].get("counties_under_flood_watch_in_window", 0) > 0
    claims = bool(WATCH_YES.search(ans)) and not re.search(r"no flood watch|not (?:yet )?(?:been )?issued|no watches", ans, re.I)
    watch = "correct" if claims == has_watch else ("false_watch" if claims else "missed_watch")
    risk = next((lvl for lvl, pat in RISK_WORDS if re.search(pat, ans, re.I)), "unstated")
    return {"quantities": len(qty), "grounded_number_rate": round(sum(grounded) / len(grounded), 3) if grounded else None,
            "ungrounded_examples": [f"{v:g} {u}" for (v, u), g in zip(qty, grounded) if not g][:8],
            "watch_claim": watch, "risk_word": risk}


def score_lookup(run, gold):
    ans = run.get("answer") or ""
    g = gold["questions"].get(run["item_id"], {})
    nums = [v for v, _ in numbers(ans, units_only=False)]
    hits, total = 0, 0
    for f in g.get("facts", []):
        vals = f["value"].values() if isinstance(f["value"], dict) else [f["value"]]
        for v in vals:
            if isinstance(v, bool) or not isinstance(v, (int, float)):
                continue
            total += 1
            if close(float(v), nums) or (f.get("unit", "").startswith("percentile") and close(float(v), [n / 100 for n in nums])):
                hits += 1
    pct_misuse = False
    for f in g.get("facts", []):
        if (f.get("unit") or "").startswith("percentile") and isinstance(f["value"], (int, float)):
            p = round(f["value"] * 100, 2)
            if re.search(rf"\b{p:g}\s*%\s*(?:of\s+(?:the\s+)?(?:population|residents|people|households|adults))", ans, re.I):
                pct_misuse = True
    return {"gold_type": g.get("gold_type"), "gold_numbers": total, "gold_hits": hits,
            "fact_accuracy": round(hits / total, 3) if total else None, "percentile_as_percent": pct_misuse}


def main(runs_path, out_path):
    scen = {s["scenario_id"]: s for s in json.load(open(f"{ROOT}/data/scenarios.json"))}
    gold = json.load(open(f"{ROOT}/data/gold.json"))
    flai_ctx = {}
    runs = [json.loads(l) for l in open(runs_path)]
    for r in runs:
        if r["layer"] == "scenarios" and r["system"] == "flai" and r.get("context"):
            flai_ctx[r["item_id"]] = r["context"]
    with open(out_path, "w") as f:
        for r in runs:
            if "error" in r:
                continue
            if r["layer"] == "scenarios":
                s = scen[r["item_id"]]
                pool = evidence_numbers([s["key"]["facts"], flai_ctx.get(r["item_id"])])
                res = score_scenario(r, s, pool)
            else:
                res = score_lookup(r, gold)
            f.write(json.dumps({"layer": r["layer"], "item_id": r["item_id"], "system": r["system"], **res}) + "\n")
    print(f"scored {len(runs)} runs -> {out_path}")


def _selfcheck():
    s = {"key": {"facts": {"flood_watches": []}}}
    r = score_scenario({"answer": "A Flood Watch is in effect. Expect 3 to 5 inches."}, s, {3.0})
    assert r["watch_claim"] == "false_watch" and r["grounded_number_rate"] == 0.5, r
    g = {"questions": {"Q31": {"gold_type": "db_static", "facts": [{"value": 0.2121, "unit": "percentile 0-1"}]}}}
    r = score_lookup({"item_id": "Q31", "answer": "21.21% of adults lack a diploma (percentile 0.2121)"}, g)
    assert r["gold_hits"] == 1 and r["percentile_as_percent"], r


if __name__ == "__main__":
    _selfcheck()
    main(sys.argv[1], sys.argv[2])
