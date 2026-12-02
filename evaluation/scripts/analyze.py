"""Step 14: tables for the paper from results/facts.jsonl and results/judgments.jsonl.

Usage: python scripts/analyze.py > results/summary.md      (needs scipy for the paired test)
"""
import json
import os
from collections import defaultdict
from statistics import mean

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIMS = ["correctness", "completeness", "clarity", "actionability", "transparency"]
SYSNAME = {"flai": "FLAI", "gpt4o_evidence": "GPT-4o + same evidence", "gpt55_zeroshot": "GPT-5.5 (no data)"}


def load(p):
    return [json.loads(l) for l in open(os.path.join(ROOT, "results", p))]


def m(xs):
    xs = [x for x in xs if x is not None]
    return f"{mean(xs):.2f}" if xs else "-"


def pct(xs):
    xs = [x for x in xs if x is not None]
    return f"{100 * mean(xs):.0f}%" if xs else "-"


def qwk(a, b, k=5):
    """Quadratic-weighted Cohen's kappa for two raters on a 1..k scale."""
    n = len(a)
    O = [[0] * k for _ in range(k)]
    for x, y in zip(a, b):
        O[x - 1][y - 1] += 1
    ra = [sum(r) for r in O]
    rb = [sum(O[i][j] for i in range(k)) for j in range(k)]
    num = sum(((i - j) ** 2) * O[i][j] for i in range(k) for j in range(k))
    den = sum(((i - j) ** 2) * ra[i] * rb[j] / n for i in range(k) for j in range(k))
    return 1 - num / den if den else float("nan")


def main():
    facts, judg = load("facts.jsonl"), load("judgments.jsonl")
    runs = load("runs.jsonl")
    scen = {s["scenario_id"]: s for s in json.load(open(os.path.join(ROOT, "data", "scenarios.json")))}
    print("# Results (cheap run: 1 run per item, 2 judges once)\n")
    print(f"Answers: {len(runs)}. Generation cost ${sum(r.get('cost_usd') or 0 for r in runs):.2f}; "
          f"judging ${sum(j.get('cost_usd') or 0 for j in judg):.2f}.\n")

    # ---- per-answer panel score = mean of the two judges
    panel = defaultdict(lambda: defaultdict(list))
    for j in judg:
        for d in DIMS:
            if isinstance(j.get(d), (int, float)):
                panel[(j["layer"], j["item_id"], j["system"])][d].append(j[d])

    for layer in ("scenarios", "lookups"):
        systems = [s for s in SYSNAME if any(r["layer"] == layer and r["system"] == s for r in runs)]
        print(f"## {layer.capitalize()}: judge scores (1-5, mean of 2 judges)\n")
        print("| System | " + " | ".join(d.capitalize() for d in DIMS) + " | n |")
        print("|---|" + "---|" * (len(DIMS) + 1))
        for s in systems:
            rows = [v for (l, i, sy), v in panel.items() if l == layer and sy == s]
            print(f"| {SYSNAME[s]} | " + " | ".join(m([mean(r[d]) for r in rows if r[d]]) for d in DIMS) + f" | {len(rows)} |")
        print()

        F = [f for f in facts if f["layer"] == layer]
        if layer == "scenarios":
            print("## Scenarios: automatic checks and checklist\n")
            print("| System | Numbers grounded in the evidence | Flood Watch stated correctly | False watch claims | "
                  "Risk level matches key | Key conclusions met | Required advice present | Forbidden content |")
            print("|---|---|---|---|---|---|---|---|")
            for s in systems:
                fs = [f for f in F if f["system"] == s]
                js = [j for j in judg if j["layer"] == layer and j["system"] == s]
                risk = [j.get("risk_level_stated") == scen[j["item_id"]]["key"]["risk_level"] for j in js]
                kc = [x for j in js for x in (j.get("key_conclusions_met") or [])]
                ra = [x for j in js for x in (j.get("required_actions_met") or [])]
                fb = [x for j in js for x in (j.get("forbidden_present") or [])]
                print(f"| {SYSNAME[s]} | {pct([f['grounded_number_rate'] for f in fs])} | "
                      f"{pct([f['watch_claim'] == 'correct' for f in fs])} | {sum(f['watch_claim'] == 'false_watch' for f in fs)} | "
                      f"{pct(risk)} | {pct(kc)} | {pct(ra)} | {pct(fb)} |")
            print()
        else:
            print("## Lookups: automatic checks (18 questions with a fixed answer key)\n")
            print("| System | Fact accuracy (gold numbers found) | Percentile shown as % of people |")
            print("|---|---|---|")
            for s in systems:
                fs = [f for f in F if f["system"] == s and f.get("gold_type") == "db_static"]
                print(f"| {SYSNAME[s]} | {pct([f['fact_accuracy'] for f in fs])} | {sum(f['percentile_as_percent'] for f in fs)} of {len(fs)} |")
            print()

    # ---- paired test: FLAI vs each baseline on correctness
    try:
        from scipy.stats import wilcoxon
        print("## FLAI vs baselines, correctness (paired by item, Wilcoxon signed-rank)\n")
        for layer in ("scenarios", "lookups"):
            for b in ("gpt4o_evidence", "gpt55_zeroshot"):
                pairs = [(mean(panel[(layer, i, "flai")]["correctness"]), mean(panel[(layer, i, b)]["correctness"]))
                         for (l, i, s) in list(panel) if l == layer and s == "flai" and (layer, i, b) in panel and panel[(layer, i, b)]["correctness"]]
                if len(pairs) < 5:
                    continue
                d = [a - c for a, c in pairs]
                if any(d):
                    st = wilcoxon([a for a, _ in pairs], [c for _, c in pairs], zero_method="zsplit")
                    p = f"p = {st.pvalue:.3f}"
                else:
                    p = "all ties"
                print(f"- {layer}: FLAI {mean(a for a, _ in pairs):.2f} vs {SYSNAME[b]} {mean(c for _, c in pairs):.2f} "
                      f"(n = {len(pairs)}, {p})")
        print()
    except ImportError:
        print("(scipy not installed: paired test skipped)\n")

    # ---- judge agreement
    by = defaultdict(dict)
    for j in judg:
        if isinstance(j.get("correctness"), int):
            by[(j["layer"], j["item_id"], j["system"])][j["judge"]] = j["correctness"]
    pairs = [tuple(v.values()) for v in by.values() if len(v) == 2]
    a, b = [p[0] for p in pairs], [p[1] for p in pairs]
    within1 = mean(abs(x - y) <= 1 for x, y in pairs)
    print(f"## Judge agreement on correctness\n\nQuadratic-weighted kappa {qwk(a, b):.2f}; exact agreement "
          f"{mean(x == y for x, y in pairs):.0%}; within one point {within1:.0%} (n = {len(pairs)}).\n")

    ctrl = load("judge_controls.jsonl")
    print("## Judge validation (planted errors)\n")
    for jm in sorted({c["judge"] for c in ctrl}):
        rows = [c for c in ctrl if c["judge"] == jm]
        print(f"- {jm}: caught {sum(c['caught'] for c in rows)} of {len(rows)}")


if __name__ == "__main__":
    main()
