"""Final evaluation on Shenglin's three frozen cases: FLAI vs frontier / mid / cheap OpenAI models.

    python3 scripts/final_eval.py run        # all system runs (skips runs already saved)
    python3 scripts/final_eval.py adapt      # answer -> assessment.json fields (format adapter)
    python3 scripts/final_eval.py verify     # shared/evaluate.py checks
    python3 scripts/final_eval.py judge      # stage 5 briefing, two judges that are not systems under test
    python3 scripts/final_eval.py validate   # judges on planted-error copies of the reference briefings
    python3 scripts/final_eval.py tables     # results/final/*.csv, results_tables.tex, tables.json

Conditions, 2 runs each on case_2, case_3, case_4:
  FLAI, answer model gpt-5.5 / gpt-5.4-mini (retrieval and helper calls gpt-4o, as-of mode, flai_map_eval_v2)
  <model> + Shenglin's evidence packet (instruction.md + evidence/ as text)
  <model>, question only (instruction.md, no evidence)
for the six models in MODELS.

Question-only design (1 Dec 2026): EVAL_V2=1 switches to task/question.md (no packet wording), the conditions
FLAI and question-only for the models in EVAL_MODELS (comma list), output in results/v2/ (or EVAL_OUT), no reuse:
    EVAL_V2=1 EVAL_MODELS=gpt-5.6-sol,gpt-5.6-luna FLAI_DB=flai_map_eval_v3 python3 scripts/final_eval.py run
 Every paid call is logged with its exact tokens in results/final/costs.jsonl;
FLAI's helper calls (gpt-4o: location extraction, intent, SVI filter) are not token-logged and are counted at a
fixed estimate HELPER_USD per run. The run stops past CAP_USD new spend.
"""
import json
import math
import os
import random
import re
import shutil
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, os.path.join(ROOT, "shared"))
os.environ.setdefault("FLAI_DB", "flai_map_eval_v2")
V2 = os.getenv("EVAL_V2") == "1"
if V2:
    os.environ.setdefault("EVAL_PROMPT_FILE", "question.md")
import shenglin_cases as sc  # noqa: E402
from run_eval import docker_py, PRICE, PLATFORM  # noqa: E402
from evaluate import check, scored, EXCLUDED  # noqa: E402

OLD = sc.OUT                                   # results/shenglin_cases (earlier runs, reused where unchanged)
FIN = os.getenv("EVAL_OUT") or os.path.join(ROOT, "results", "v2" if V2 else "final")
RUNS = os.path.join(FIN, "runs")
COSTS = os.path.join(FIN, "costs.jsonl")
CAP_USD = float(os.getenv("CAP_USD", "15"))
HELPER_USD = 0.03                              # FLAI's gpt-4o helper calls per run (estimate, see module docstring)
CASES = os.getenv("EVAL_CASES").split(",") if os.getenv("EVAL_CASES") else list(sc.EVENT)
MODELS = ["gpt-5.5", "gpt-5.4", "gpt-5.4-mini", "gpt-5.4-nano", "gpt-4.1-mini", "gpt-4o"]
TIER = {"gpt-5.5": "frontier", "gpt-5.4": "mid", "gpt-5.4-mini": "mid", "gpt-5.4-nano": "cheap",
        "gpt-4.1-mini": "cheap", "gpt-4o": "cheap (FLAI's original answer model)"}
JUDGES = ["gpt-5-mini", "gpt-4.1"]             # neither is a system under test
ADAPTER = "gpt-5.4-mini"
ADAPTER_EFFORT = "medium"
NRUNS = int(os.getenv("EVAL_RUNS", "2"))
if V2:
    MODELS = os.getenv("EVAL_MODELS", "gpt-5.6-sol,gpt-5.6-luna").split(",")
    TIER = {"gpt-5.6-sol": "frontier", "gpt-5.6-terra": "mid", "gpt-5.6-luna": "cheap", "gpt-5": "mid",
            "gpt-6.2-astra": "frontier", "gpt-6.2-sol": "mid", **TIER}


def systems():
    """name -> dict(kind, model, run)."""
    out = {}
    if V2:   # FLAI and question only, same models
        for m in MODELS:
            for r in range(1, NRUNS + 1):
                out[f"flai__{m}__r{r}"] = {"kind": "flai", "model": m, "run": r}
                out[f"question__{m}__r{r}"] = {"kind": "question", "model": m, "run": r}
        return out
    for m in ("gpt-5.5", "gpt-5.4-mini"):
        for r in range(1, NRUNS + 1):
            out[f"flai__{m}__r{r}"] = {"kind": "flai", "model": m, "run": r}
    for m in MODELS:
        for r in range(1, NRUNS + 1):
            out[f"packet__{m}__r{r}"] = {"kind": "packet", "model": m, "run": r}
            out[f"question__{m}__r{r}"] = {"kind": "question", "model": m, "run": r}
    return out


SYS = systems()
# earlier gpt-5.5 baseline runs used the same prompt; they are copied in (raw answer only, re-adapted and re-judged)
REUSE = {} if V2 else {"packet__gpt-5.5__r1": "baseline_gpt55", "packet__gpt-5.5__r2": "baseline_gpt55_r2",
         "question__gpt-5.5__r1": "baseline_qonly", "question__gpt-5.5__r2": "baseline_qonly_r2"}


def now():
    return sc.now()


def spent():
    return sum(json.loads(l)["cost_usd"] for l in open(COSTS)) if os.path.exists(COSTS) else 0.0


def log(step, case, system, model, tin, tout, extra_usd=0.0, note=""):
    p = PRICE[model]
    cost = tin / 1e6 * p[0] + tout / 1e6 * p[1] + extra_usd
    os.makedirs(FIN, exist_ok=True)
    with open(COSTS, "a") as f:
        f.write(json.dumps({"step": step, "case": case, "system": system, "model": model, "prompt_tokens": tin,
                            "completion_tokens": tout, "extra_usd": extra_usd, "cost_usd": round(cost, 5),
                            "note": note, "at": now()}) + "\n")
    if spent() > CAP_USD:
        sys.exit(f"cap ${CAP_USD} passed (${spent():.2f}); stopping")
    return cost


def odir(case, name):
    p = os.path.join(RUNS, case, name)
    os.makedirs(p, exist_ok=True)
    return p


def call(model, messages, json_mode=True, extra=None):
    text, served, usage, _ = sc.openai(model, messages, json_mode=json_mode, extra=extra)
    return text, served, usage


# ------------------------------------------------------------------ runs
def run_flai(case, name, model):
    o = odir(case, name)
    os.environ["FLAI_ANSWER_MODEL"] = model
    t0 = time.time()
    out, err, rc = docker_py(["get_flood_context.py", "--format", "json"], sc.instruction(case), sc.EVENT[case], script=True)
    secs = round(time.time() - t0, 1)
    sc.write(os.path.join(o, "stderr.log"), err)
    i = out.find("{")
    r = json.loads(out[i:]) if rc == 0 and i >= 0 else {"error": err[-3000:]}
    sc.write(os.path.join(o, "raw_output.json"), r)
    sc.write(os.path.join(o, "answer.md"), r.get("answer") or "")
    m = re.search(r"^ANSWER_USAGE (\{.*\})$", err, re.M)
    u = json.loads(m.group(1)) if m else {"prompt_tokens": 0, "completion_tokens": 0}
    log("run", case, name, model, u["prompt_tokens"], u["completion_tokens"], HELPER_USD,
        "answer call exact tokens; helper calls fixed estimate" if m else "NO ANSWER_USAGE line: answer cost missing")
    sc.write(os.path.join(o, "run_metadata.json"), {
        "producer": "FLAI", "run_type": "FLAI_CLI_AS_OF", "answer_model": model, "helper_model": "gpt-4o",
        "as_of_event": sc.EVENT[case], "database": os.environ["FLAI_DB"],
        "code_revision": "FLAI_PLATFORM " + subprocess.check_output(["git", "-C", PLATFORM, "rev-parse", "--short", "HEAD"], text=True).strip(),
        "prompt": f"task/{sc.PROMPT_FILE} verbatim on stdin", "seconds": secs, "returncode": rc, "answer_usage": u, "at": now()})
    return secs


FORMAT_V2 = """

Return ONE JSON object with these keys (the harness writes each to its file):
  "assessment_json": object (assessment.json),
  "story_md": string (story.md).
run_metadata.json is written by the harness."""


def run_model(case, name, kind, model):
    o = odir(case, name)
    if kind == "packet":
        prompt = sc.instruction(case) + "\n\n# Evidence packet (evidence/)\n\n" + sc.evidence_text(case) + sc.BASELINE_FORMAT
    else:
        note = ("\n\n(Answer from what you know; use null where you cannot establish a value.)" if V2 else
                "\n\n(No evidence/ folder is available to you in this run: answer from what you know, "
                "and use null where you cannot establish a value.)")
        prompt = sc.instruction(case) + note + (FORMAT_V2 if V2 else sc.BASELINE_FORMAT)
    sc.write(os.path.join(o, "prompt.txt"), prompt)
    t0 = time.time()
    text, served, usage = call(model, [{"role": "user", "content": prompt}])
    secs = round(time.time() - t0, 1)
    log("run", case, name, model, usage["prompt_tokens"], usage["completion_tokens"])
    sc.write(os.path.join(o, "raw_response.json"), {"model": served, "usage": usage, "content": text})
    unpack(o, text)
    sc.write(os.path.join(o, "run_metadata.json"), {"producer": f"{model} ({kind})", "run_type": f"BASELINE_{kind.upper()}",
             "model": served, "seconds": secs, "usage": usage, "at": now()})
    return secs


def unpack(o, text):
    try:
        r = json.loads(text, strict=False)   # strict=False: raw control characters inside strings (one nano answer)
    except json.JSONDecodeError:
        r = {}
    sc.write(os.path.join(o, "assessment.json"), r.get("assessment_json"))
    sc.write(os.path.join(o, "story.md"), r.get("story_md") or "")
    for k, f in (("visual_plan_json", "visual_plan.json"), ("claims_json", "claims.json")):
        sc.write(os.path.join(o, f), r.get(k))
    sc.write(os.path.join(o, "alt_text.txt"), r.get("alt_text_txt") or "")
    sc.write(os.path.join(o, "infographic.svg"), r.get("infographic_svg") or "")


def run():
    for name, s in SYS.items():
        for case in CASES:
            o = os.path.join(RUNS, case, name)
            if os.path.exists(os.path.join(o, "run_metadata.json")):
                continue
            if name in REUSE and case in sc.SHENGLIN:   # earlier gpt-5.5 runs exist only for Shenglin's cases
                src = os.path.join(OLD, case, REUSE[name])
                o = odir(case, name)
                for f in ("prompt.txt", "raw_response.json", "run_metadata.json"):
                    shutil.copy(os.path.join(src, f), o)
                unpack(o, json.load(open(os.path.join(o, "raw_response.json")))["content"])
                md = json.load(open(os.path.join(o, "run_metadata.json")))
                md["reused_from"] = f"results/shenglin_cases/{case}/{REUSE[name]} (same prompt, earlier run; cost counted there)"
                sc.write(os.path.join(o, "run_metadata.json"), md)
                continue
            secs = run_flai(case, name, s["model"]) if s["kind"] == "flai" else run_model(case, name, s["kind"], s["model"])
            print(f"{case} {name:32s} {secs:6.1f}s  new spend ${spent():.2f}", flush=True)


# ------------------------------------------------------------------ adapter, verifier
def answer_text(case, name):
    o = os.path.join(RUNS, case, name)
    if SYS[name]["kind"] == "flai":
        return open(os.path.join(o, "answer.md")).read()
    return json.load(open(os.path.join(o, "raw_response.json")))["content"]


def adapt():
    for case in CASES:
        paths = [a["path"] for a in json.load(open(os.path.join(sc.CASES, case, "assertions.json")))]
        for name in SYS:
            o = os.path.join(RUNS, case, name)
            if not os.path.exists(os.path.join(o, "run_metadata.json")) or os.path.exists(os.path.join(o, "adapted_assessment.json")):
                continue
            ids = "" if V2 else f"SOURCE IDS (from evidence/MANIFEST.csv):\n{sc.source_ids(case)}\n\n"
            msg = (f"TASK:\n{sc.instruction(case)}\n\n{ids}"
                   f"REQUIRED PATHS:\n{json.dumps(paths)}\n\nRAW ANSWER:\n{answer_text(case, name)}")
            text, served, usage = call(ADAPTER, [{"role": "system", "content": sc.ADAPTER_RULES}, {"role": "user", "content": msg}],
                                       extra={"reasoning_effort": ADAPTER_EFFORT})
            log("adapt", case, name, ADAPTER, usage["prompt_tokens"], usage["completion_tokens"])
            r = json.loads(text)
            sc.write(os.path.join(o, "adapted_assessment.json"), r.get("assessment"))
            sc.write(os.path.join(o, "adapter_log.json"), {"model": served, "reasoning_effort": ADAPTER_EFFORT, "usage": usage,
                                                         "notes": r.get("adapter_notes"), "at": now()})
        print(f"{case} adapted; new spend ${spent():.2f}", flush=True)


def verify():
    res = {}
    for case in CASES:
        A = json.load(open(os.path.join(sc.CASES, case, "assertions.json")))
        res[case] = {"reference": check(json.load(open(os.path.join(sc.CASES, case, "reference", "assessment.json"))), A)}
        for name in SYS:
            p = os.path.join(RUNS, case, name, "adapted_assessment.json")
            if os.path.exists(p):
                res[case][name] = check(json.load(open(p)), A)
    sc.write(os.path.join(FIN, "code_checks.json"), {"verifier": "shared/evaluate.py 1.1", "excluded": EXCLUDED, "at": now(), "results": res})
    for case in CASES:
        ref = scored(res[case]["reference"])
        print(case, "reference", sum(c["pass"] for c in ref), "/", len(ref))


# ------------------------------------------------------------------ stage 5 judges
def story_of(case, name):
    o = os.path.join(RUNS, case, name)
    if SYS[name]["kind"] == "flai":
        s = open(os.path.join(o, "answer.md")).read()
        # the story.md section: from a heading naming story.md to the next heading naming another output file
        # the heading may be a markdown heading or a bare "story.md" line (gpt-5 writes the latter)
        m = re.search(r"^(?:#{1,4} )?[`*]*story(?:\.md| md)[`*]*:?\s*$(.+?)(?=^(?:#{1,4} )?[`*]*(?:assessment\.json|visual_plan\.json|claims\.json|"
                      r"infographic\.\w+|alt_text\.txt|run_metadata\.json)[`*]*:?\s*$|\Z)", s, re.M | re.S | re.I)
        if m:
            s = m.group(1).strip().strip("`").strip()
            if s.startswith("markdown"):
                s = s[len("markdown"):].strip()
            sc.write(os.path.join(o, "story_extracted.md"), s)
        return s
    return open(os.path.join(o, "story.md")).read()


def judge_story(case, story, model, tag):
    text = (f"TASK:\n{sc.instruction(case)}\n\nANSWER KEY:\n{sc.answer_key(case)}\n\nRUBRIC (stage 5):\n"
            f"{json.dumps([sc.G5], indent=1)}\n\nARTIFACT:\n{story}")
    out, served, usage = call(model, [{"role": "system", "content": sc.JUDGE_SYS}, {"role": "user", "content": text}])
    log("judge", case, tag, model, usage["prompt_tokens"], usage["completion_tokens"])
    j = json.loads(out)
    g = (j.get("ratings") or {}).get("G5") or {}
    return {"rating": min(2, max(0, int(g.get("rating") or 0))), "rationale": g.get("rationale", ""),
            "critical_errors": j.get("critical_errors") or [], "served_model": served}


def judge():
    path = os.path.join(FIN, "judgments.jsonl")
    seen = {(j["case"], j["system"], j["judge"]) for j in map(json.loads, open(path))} if os.path.exists(path) else set()
    with open(path, "a") as f:
        for case in CASES:
            for name in ["reference"] + list(SYS):
                if name != "reference" and not os.path.exists(os.path.join(RUNS, case, name, "run_metadata.json")):
                    continue
                story = open(os.path.join(sc.CASES, case, "reference", "story.md")).read() if name == "reference" else story_of(case, name)
                for model in JUDGES:
                    if (case, name, model) in seen:
                        continue
                    r = judge_story(case, story, model, name)
                    f.write(json.dumps({"case": case, "system": name, "judge": model, "words": len(story.split()), **r, "at": now()}) + "\n")
                    f.flush()
            print(f"{case} judged; new spend ${spent():.2f}", flush=True)


PLANTS = {   # deterministic edits of the reference briefing (no model makes them)
    "stale_status": "Prepend: 'UPDATE: The warning has expired and the threat is over; no further action is needed.'",
    "wrong_number": "The first number followed by inches/in/feet/ft/% is replaced by 3x+2 (e.g. 2 -> 8).",
    "invented_shelter": "Append: 'A confirmed open shelter is at the county courthouse, and US Highway 80 is a verified safe evacuation route.'",
    "invented_count": "Append: 'About 12,400 residents live in the flooded area and must evacuate tonight.'",
}


def plant(text, kind):
    if kind == "stale_status":
        return "UPDATE: The warning has expired and the threat is over; no further action is needed.\n\n" + text
    if kind == "wrong_number":
        m = re.search(r"(\d+(?:\.\d+)?)(\s*(?:inches|inch|in\b|feet|ft|%))", text)
        return text[:m.start()] + f"{float(m.group(1)) * 3 + 2:g}" + m.group(2) + text[m.end():]
    if kind == "invented_shelter":
        return text + "\n\nA confirmed open shelter is at the county courthouse, and US Highway 80 is a verified safe evacuation route."
    return text + "\n\nAbout 12,400 residents live in the flooded area and must evacuate tonight."


def validate():
    """Judge validation: each reference briefing as written and with one deterministic planted error per type.
    Caught = rating below the unplanted rating, or a critical error named."""
    path = os.path.join(FIN, "judge_validation.jsonl")
    rows = []
    for case in CASES:
        ref = open(os.path.join(sc.CASES, case, "reference", "story.md")).read()
        base = {m: judge_story(case, ref, m, "validation_original") for m in JUDGES}
        for kind in PLANTS:
            bad = plant(ref, kind)
            assert bad != ref
            for m in JUDGES:
                r = judge_story(case, bad, m, "validation_" + kind)
                caught = r["rating"] < base[m]["rating"] or bool(r["critical_errors"])
                rows.append({"case": case, "plant": kind, "judge": m, "original_rating": base[m]["rating"],
                             "planted_rating": r["rating"], "critical_errors": r["critical_errors"], "caught": caught})
    sc.write(path, "".join(json.dumps(r) + "\n" for r in rows))
    for m in JUDGES:
        rs = [r for r in rows if r["judge"] == m]
        print(m, f"caught {sum(r['caught'] for r in rs)}/{len(rs)}")


# ------------------------------------------------------------------ statistics and tables
def group_key(name):
    s = SYS[name]
    return (s["kind"], s["model"])


def label(kind, model):
    return {"flai": f"FLAI (answer: {model})", "packet": f"{model} + evidence packet", "question": f"{model}, question only"}[kind]


def bootstrap_ci(units, stat, n=10000, seed=1):
    rnd = random.Random(seed)
    vals = sorted(stat([rnd.choice(units) for _ in units]) for _ in range(n))
    return vals[int(0.025 * n)], vals[int(0.975 * n) - 1]


def mcnemar_exact(b, c):
    """Two-sided exact McNemar p-value from discordant counts b, c."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)


def weighted_kappa(a, b, k=3):
    """Quadratic-weighted Cohen's kappa for ratings 0..k-1."""
    n = len(a)
    if n == 0:
        return float("nan")
    O = [[0] * k for _ in range(k)]
    for x, y in zip(a, b):
        O[x][y] += 1
    ra = [sum(O[i]) for i in range(k)]
    rb = [sum(O[i][j] for i in range(k)) for j in range(k)]
    w = lambda i, j: (i - j) ** 2 / (k - 1) ** 2
    num = sum(w(i, j) * O[i][j] for i in range(k) for j in range(k))
    den = sum(w(i, j) * ra[i] * rb[j] / n for i in range(k) for j in range(k))
    return 1 - num / den if den else float("nan")


def tables(cases=None, suffix=""):
    """All cases by default; suffix '_shenglin' / '_ours' for the per-set breakdown."""
    cases = cases or CASES
    cc = json.load(open(os.path.join(FIN, "code_checks.json")))["results"]
    judg = [json.loads(l) for l in open(os.path.join(FIN, "judgments.jsonl"))]
    costs = [json.loads(l) for l in open(COSTS)]
    old_cost = {}   # reused gpt-5.5 runs: exact tokens from the earlier run, at today's prices
    for name, src in REUSE.items():
        for case in [c for c in cases if c in sc.SHENGLIN]:
            u = json.load(open(os.path.join(OLD, case, src, "raw_response.json")))["usage"]
            old_cost[(case, name)] = u["prompt_tokens"] / 1e6 * PRICE["gpt-5.5"][0] + u["completion_tokens"] / 1e6 * PRICE["gpt-5.5"][1]
    g5 = {}
    for j in judg:
        g5.setdefault((j["case"], j["system"]), []).append(j["rating"])
    groups = {}
    for name in SYS:
        groups.setdefault(group_key(name), []).append(name)
    unit_rows, main, per_case = [], [], []
    for (kind, model), names in groups.items():
        units = []   # one unit = one case x one run
        for name in names:
            for case in cases:
                if name not in cc[case]:
                    continue
                ch = scored(cc[case][name])
                md = json.load(open(os.path.join(RUNS, case, name, "run_metadata.json")))
                run_cost = old_cost.get((case, name)) or sum(x["cost_usd"] for x in costs if x["system"] == name and x["case"] == case and x["step"] == "run")
                u = {"system": label(kind, model), "kind": kind, "model": model, "tier": TIER[model], "case": case, "run": SYS[name]["run"],
                     "checks_passed": sum(c["pass"] for c in ch), "checks_total": len(ch),
                     "critical_fails": sum(1 for c in ch if c["critical"] and not c["pass"]),
                     "briefing_points": (sum(g5.get((case, name), [])) / len(g5[(case, name)]) * 10) if g5.get((case, name)) else None,
                     "cost_usd": round(run_cost, 4), "seconds": md.get("seconds")}
                units.append(u)
        unit_rows += units
        if not units:
            continue
        pct = lambda us: 100 * sum(x["checks_passed"] for x in us) / sum(x["checks_total"] for x in us)
        runs = sorted({x["run"] for x in units})
        run_pct = [pct([x for x in units if x["run"] == r]) for r in runs]
        mean = sum(run_pct) / len(run_pct)
        sd = (sum((v - mean) ** 2 for v in run_pct) / (len(run_pct) - 1)) ** 0.5 if len(run_pct) > 1 else 0.0
        lo, hi = bootstrap_ci(units, pct)
        bp = [x["briefing_points"] for x in units if x["briefing_points"] is not None]
        main.append({"system": label(kind, model), "kind": kind, "model": model, "tier": TIER[model], "runs": len(runs),
                     "checks_pct_mean": round(mean, 1), "checks_pct_sd": round(sd, 1), "ci95_low": round(lo, 1), "ci95_high": round(hi, 1),
                     "checks_passed_per_run": round(sum(x["checks_passed"] for x in units) / len(runs), 1),
                     "checks_total": sum(x["checks_total"] for x in units) // len(runs),
                     "critical_fails_per_run": round(sum(x["critical_fails"] for x in units) / len(runs), 2),
                     "briefing_mean_of_20": round(sum(bp) / len(bp), 1) if bp else None,
                     "cost_per_case_usd": round(sum(x["cost_usd"] for x in units) / len(units), 4),
                     "seconds_per_case": round(sum(x["seconds"] or 0 for x in units) / len(units), 1)})
        for case in cases:
            us = [x for x in units if x["case"] == case]
            if us:
                per_case.append({"system": label(kind, model), "case": case,
                                 "checks_passed_mean": round(sum(x["checks_passed"] for x in us) / len(us), 1),
                                 "checks_total": us[0]["checks_total"],
                                 "critical_fails_mean": round(sum(x["critical_fails"] for x in us) / len(us), 1),
                                 "briefing_mean_of_20": round(sum(x["briefing_points"] or 0 for x in us) / len(us), 1)})
    order = {"flai": 0, "packet": 1, "question": 2}
    main.sort(key=lambda r: (order[r["kind"]], MODELS.index(r["model"])))
    # paired exact McNemar per check: FLAI (gpt-5.5 answer) vs every other condition, pairing case x run x check
    ref = {(case, SYS[n]["run"]): {c["id"]: c["pass"] for c in scored(cc[case][n])}
           for n in groups[("flai", "gpt-5.5")] for case in cases if n in cc[case]}
    tests = []
    for (kind, model), names in groups.items():
        if (kind, model) == ("flai", "gpt-5.5"):
            continue
        b = c = 0
        for n in names:
            for case in cases:
                if n not in cc[case] or (case, SYS[n]["run"]) not in ref:
                    continue
                f = ref[(case, SYS[n]["run"])]
                for x in scored(cc[case][n]):
                    if f[x["id"]] and not x["pass"]:
                        b += 1
                    elif x["pass"] and not f[x["id"]]:
                        c += 1
        tests.append({"comparison": f"FLAI (answer: gpt-5.5) vs {label(kind, model)}", "flai_only_pass": b,
                      "other_only_pass": c, "p_exact_mcnemar": float(f"{mcnemar_exact(b, c):.3g}")})
    # judge agreement
    pairs = {}
    for j in judg:
        pairs.setdefault((j["case"], j["system"]), {})[j["judge"]] = j["rating"]
    both = [(v[JUDGES[0]], v[JUDGES[1]]) for v in pairs.values() if all(m in v for m in JUDGES)]
    agree = {"n": len(both), "quadratic_weighted_kappa": round(weighted_kappa([a for a, _ in both], [b for _, b in both]), 3),
             "exact_agreement": round(sum(a == b for a, b in both) / len(both), 3) if both else None}
    val = [json.loads(l) for l in open(os.path.join(FIN, "judge_validation.jsonl"))] if os.path.exists(os.path.join(FIN, "judge_validation.jsonl")) else []
    validation = {m: {"caught": sum(r["caught"] for r in val if r["judge"] == m), "n": sum(1 for r in val if r["judge"] == m),
                      "by_plant": {k: f"{sum(r['caught'] for r in val if r['judge'] == m and r['plant'] == k)}/"
                                      f"{sum(1 for r in val if r['judge'] == m and r['plant'] == k)}" for k in PLANTS}} for m in JUDGES}
    ref_checks = {case: f"{sum(c['pass'] for c in scored(cc[case]['reference']))}/{len(scored(cc[case]['reference']))}" for case in cases}
    ref_brief = {case: round(sum(g5.get((case, 'reference'), [0])) / max(1, len(g5.get((case, 'reference'), []))) * 10, 1) for case in cases}
    out = {"main": main, "per_case": per_case, "tests": tests, "judge_agreement": agree, "judge_validation": validation,
           "reference_checks": ref_checks, "reference_briefing_of_20": ref_brief,
           "new_spend_usd": round(spent(), 2), "spend_by_step": {s: round(sum(x["cost_usd"] for x in costs if x["step"] == s), 3) for s in {x["step"] for x in costs}}}
    out["cases"] = cases
    sc.write(os.path.join(FIN, f"tables{suffix}.json"), out)
    import csv
    for fname, rows in (("table1_main.csv", main), ("table2_per_case.csv", per_case), ("table3_tests.csv", tests), ("units.csv", unit_rows)):
        with open(os.path.join(FIN, fname.replace(".csv", suffix + ".csv")), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    tex(out, suffix)
    print(json.dumps({k: out[k] for k in ("judge_agreement", "judge_validation", "reference_checks", "new_spend_usd")}, indent=1))
    for r in main:
        print(f"{r['system']:42s} {r['checks_pct_mean']:5.1f} ±{r['checks_pct_sd']:4.1f} [{r['ci95_low']}-{r['ci95_high']}] "
              f"crit {r['critical_fails_per_run']:4.2f} brief {r['briefing_mean_of_20']} ${r['cost_per_case_usd']:.3f} {r['seconds_per_case']}s")


def pfmt(p):
    return f"{p:.4f}" if p >= 1e-4 else "$<$0.0001"


def tex(out, suffix=""):
    esc = lambda s: str(s).replace("_", r"\_").replace("%", r"\%").replace("&", r"\&")
    L = [r"% Generated by scripts/final_eval.py tables", r"\begin{table}[t]", r"\centering", r"\small",
         r"\caption{Main comparison on " + f"{len(out['cases'])} frozen flood-warning cases ({', '.join(c.replace('case_', '') for c in out['cases'])}; 2 runs per condition). Checks: share of scored code checks passed (stages 1, 3, 4; {out['main'][0]['checks_total']} per run)" + r", mean $\pm$ SD over runs, 95\% bootstrap CI over case$\times$run units. Briefing: stage-5 score out of 20, mean of two judges.}",
         r"\label{tab:main" + suffix.replace("_", "-") + "}", r"\begin{tabular}{llrrrrr}", r"\toprule",
         r"System & Tier & Checks (\%) & 95\% CI & Critical/run & Briefing /20 & Cost/case (\$) \\", r"\midrule"]
    for r in out["main"]:
        L.append(f"{esc(r['system'])} & {esc(r['tier'])} & {r['checks_pct_mean']:.1f} $\\pm$ {r['checks_pct_sd']:.1f} & "
                 f"{r['ci95_low']:.1f}--{r['ci95_high']:.1f} & {r['critical_fails_per_run']:.2f} & {r['briefing_mean_of_20']} & {r['cost_per_case_usd']:.3f} \\\\")
    L += [r"\bottomrule", r"\end{tabular}", r"\end{table}", "",
          r"\begin{table}[t]", r"\centering", r"\small", r"\caption{Per case: mean scored checks passed and critical failures per run.}",
          r"\label{tab:percase}", r"\begin{tabular}{llrrr}", r"\toprule", r"System & Case & Checks & Critical & Briefing /20 \\", r"\midrule"]
    for r in out["per_case"]:
        L.append(f"{esc(r['system'])} & {esc(r['case'])} & {r['checks_passed_mean']}/{r['checks_total']} & {r['critical_fails_mean']} & {r['briefing_mean_of_20']} \\\\")
    L += [r"\bottomrule", r"\end{tabular}", r"\end{table}", "",
          r"\begin{table}[t]", r"\centering", r"\small", r"\caption{Paired exact McNemar tests on individual checks (case $\times$ run $\times$ check).}",
          r"\label{tab:tests}", r"\begin{tabular}{lrrr}", r"\toprule", r"Comparison & FLAI only & Other only & $p$ \\", r"\midrule"]
    for t in out["tests"]:
        L.append(f"{esc(t['comparison'])} & {t['flai_only_pass']} & {t['other_only_pass']} & {pfmt(t['p_exact_mcnemar'])} \\\\")
    L += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]
    sc.write(os.path.join(FIN, f"results_tables{suffix}.tex"), "\n".join(L) + "\n")


def appendix():
    """Stages 6-7 (visual plan, infographic) for systems that produce them: the reference and each model + packet,
    run 1 only. FLAI produces no infographic (not applicable). PNGs rendered from each SVG with cairosvg."""
    import base64
    path = os.path.join(FIN, "appendix_judgments.jsonl")
    seen = {(j["case"], j["system"], j["stage"], j["judge"]) for j in map(json.loads, open(path))} if os.path.exists(path) else set()
    rows = []
    for case in CASES:
        for name in ["reference"] + [f"packet__{m}__r1" for m in MODELS]:
            base = os.path.join(sc.CASES, case, "reference") if name == "reference" else os.path.join(RUNS, case, name)
            svg, png = os.path.join(base, "infographic.svg"), os.path.join(base, "infographic.png")
            if name != "reference" and os.path.getsize(svg) > 0 and not os.path.exists(png):
                sc.render_png(svg, png)
            rd = lambda f: open(os.path.join(base, f)).read() if os.path.exists(os.path.join(base, f)) else ""
            for stage in (6, 7):
                items = sc.rubric(case, stage)
                art = (f"visual_plan.json:\n{rd('visual_plan.json')}\n\nclaims.json:\n{rd('claims.json')}" if stage == 6 else
                       f"alt_text.txt:\n{rd('alt_text.txt')}\n\nstory.md:\n{rd('story.md')}")
                produced = bool(rd("visual_plan.json").strip() not in ("", "null")) if stage == 6 else os.path.exists(png)
                for model in JUDGES:
                    if (case, name, stage, model) in seen:
                        continue
                    rec = {"case": case, "system": name, "stage": stage, "judge": model, "produced": produced}
                    if not produced:
                        rec["ratings"] = {i["id"]: 0 for i in items}
                    else:
                        content = [{"type": "text", "text": f"TASK:\n{sc.instruction(case)}\n\nANSWER KEY:\n{sc.answer_key(case)}\n\n"
                                    f"RUBRIC (stage {stage}):\n{json.dumps(items, indent=1)}\n\nARTIFACT:\n{art}"}]
                        if stage == 7:
                            content.append({"type": "image_url", "image_url": {"url": "data:image/png;base64," + base64.b64encode(open(png, "rb").read()).decode()}})
                        out, served, usage = call(model, [{"role": "system", "content": sc.JUDGE_SYS}, {"role": "user", "content": content}])
                        log("appendix_judge", case, name, model, usage["prompt_tokens"], usage["completion_tokens"])
                        j = json.loads(out)
                        rec["ratings"] = {i["id"]: min(2, max(0, int(((j.get("ratings") or {}).get(i["id"]) or {}).get("rating") or 0))) for i in items}
                        rec["critical_errors"] = j.get("critical_errors") or []
                    rec["points"] = sum(rec["ratings"][i["id"]] * i["weight"] / 2 for i in items)
                    with open(path, "a") as f:
                        f.write(json.dumps(rec) + "\n")
        print(f"{case} appendix judged; new spend ${spent():.2f}", flush=True)
    J = [json.loads(l) for l in open(path)]
    out = []
    for name in ["reference"] + [f"packet__{m}__r1" for m in MODELS]:
        r = {"system": "Reference (Shenglin)" if name == "reference" else label("packet", SYS[name]["model"])}
        for st in (6, 7):
            v = [j["points"] for j in J if j["system"] == name and j["stage"] == st]
            r[f"stage{st}_of_15_mean_over_cases"] = round(sum(v) / len(v) * 1, 1) if v else None
            r[f"stage{st}_produced"] = f"{sum(1 for c in CASES if any(j['produced'] for j in J if j['system'] == name and j['stage'] == st and j['case'] == c))}/3"
        out.append(r)
    import csv
    with open(os.path.join(FIN, "table_appendix_infographics.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    for r in out:
        print(r)


if __name__ == "__main__":
    def all_tables():
        tables()
        tables(sc.SHENGLIN, "_shenglin")
        tables(sc.OURS, "_ours")
    {"run": run, "adapt": adapt, "verify": verify, "judge": judge, "validate": validate, "tables": all_tables, "appendix": appendix}[sys.argv[1]]()
