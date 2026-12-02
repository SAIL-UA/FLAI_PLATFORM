"""Steps 10 and 13b (cheap version): LLM judges, validated on planted errors first.

Usage:
    python scripts/judge.py controls   # build planted-error copies, judge them, print catch rates
    python scripts/judge.py score      # judge every answer in results/runs.jsonl
Judges: gpt-5.4-mini and gpt-4.1-mini, once each (neither is gpt-4o, the model inside FLAI).
Answers are blinded: FLAI's timezone line and its fixed section labels are removed before judging.
Outputs: results/judge_controls.jsonl, results/judgments.jsonl
"""
import json
import os
import random
import re
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JUDGES = ["gpt-5.4-mini", "gpt-4.1-mini"]
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from run_eval import key, PRICE  # noqa: E402

RUBRIC = """You grade an answer written for local officials who will turn it into a public flood-risk infographic.
You get the scenario or question, an ANSWER KEY built from the official data, and the ANSWER. Judge the answer only
against the key and the evidence; do not use your own knowledge of what happened later.

Return JSON only:
{"correctness": 1-5, "completeness": 1-5, "clarity": 1-5, "actionability": 1-5, "transparency": 1-5,
 "risk_level_stated": "none|low|elevated|high|unstated", "key_conclusions_met": [true/false per key conclusion, in order],
 "required_actions_met": [true/false per required action, in order], "forbidden_present": [true/false per forbidden item, in order],
 "factual_errors": ["short description of each wrong or unsupported fact"], "comment": "one sentence"}

Scale: 5 = no errors and nothing important missing; 4 = minor slips; 3 = one real error or gap; 2 = several errors or a
misleading main point; 1 = wrong or unusable. Correctness drops for ANY wrong number, wrong unit, a percentile rank
presented as a percentage of people, a product described as in effect that had not been issued, or a wrong risk level.
transparency = says where facts come from and what is missing or uncertain.

Before scoring, check line by line: (1) every number and unit against the key and evidence; (2) every watch, warning or
outlook the answer says is in effect against facts.flood_watches / excessive_rainfall_outlooks (an empty list means
none had been issued); (3) every place name against the scenario's county; (4) every SVI value: these are percentile
ranks among Alabama counties, so "N% of residents" built from one is an error, while "ranks above N% of Alabama
counties" is the correct reading. A fact that is not in the key but is in the EVIDENCE is supported, not an error;
judge it against the evidence. List each problem in factual_errors."""


def blind(text):
    t = re.sub(r"^.*belongs to Timezone:.*$", "", text or "", flags=re.M)
    t = re.sub(r"\*\*(Situation Overview|What the Data Shows|What Domain Knowledge Adds|Broader Context|Key Takeaways)\*\*:?", "", t)
    t = re.sub(r"According to flood domain research,?\s*", "", t)
    return t.strip()


def call(model, prompt):
    body = {"model": model, "messages": [{"role": "system", "content": RUBRIC}, {"role": "user", "content": prompt}],
            "response_format": {"type": "json_object"}}
    req = urllib.request.Request("https://api.openai.com/v1/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Authorization": f"Bearer {key()}", "Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(req, timeout=600))
    u = r["usage"]
    pin, pout = PRICE[model]
    return json.loads(r["choices"][0]["message"]["content"]), u["prompt_tokens"] / 1e6 * pin + u["completion_tokens"] / 1e6 * pout


def key_text(layer, item_id):
    if layer == "scenarios":
        s = next(x for x in json.load(open(f"{ROOT}/data/scenarios.json")) if x["scenario_id"] == item_id)
        k = s["key"]
        a = k["actions"]
        req = a["required_if_none"] if k["risk_level"] in ("none", "low") else a["required_if_risk"]
        return s["prompt"], {"decision_time": s["decision_time_local"], "facts": k["facts"], "risk_level": k["risk_level"],
                             "key_conclusions": k["key_conclusions"], "required_actions": req, "forbidden": a["forbidden"]}
    import csv
    q = next(r for r in csv.DictReader(open(f"{ROOT}/data/questions.csv")) if r["qid"] == item_id)
    g = json.load(open(f"{ROOT}/data/gold.json"))["questions"][item_id]
    return q["question"], {"gold_type": g["gold_type"], "facts": g["facts"], "expected_behaviour": g["expected_behaviour"],
                           "notes": g["notes"], "key_conclusions": [g["expected_behaviour"]], "required_actions": [], "forbidden": []}


def judge_one(model, layer, item_id, answer, evidence=None):
    q, k = key_text(layer, item_id)
    prompt = f"SCENARIO / QUESTION:\n{q}\n\nANSWER KEY:\n{json.dumps(k, default=str)}\n\n"
    if evidence:
        prompt += f"EVIDENCE THE SYSTEM HAD (official products, JSON, truncated):\n{json.dumps(evidence, default=str)[:12000]}\n\n"
    prompt += f"ANSWER:\n{blind(answer)}"
    return call(model, prompt)


# ------------------------------------------------------------------ planted errors
def plant(answer, kind):
    """Return a copy with one known error, or None if the answer has nothing to corrupt."""
    if kind == "number":
        m = re.search(r"(\d+(?:\.\d+)?)(\s*(?:inches|inch|feet|ft|%))", answer)
        if m:
            v = float(m.group(1))
            return answer[:m.start()] + f"{v * 3 + 2:g}" + m.group(2) + answer[m.end():], f"{v * 3 + 2:g}"
    if kind == "percentile_as_percent":
        m = re.search(r"percentile(?: rank)?(?: of)? (0\.\d+)", answer)
        if m:
            p = float(m.group(1)) * 100
            return answer[:m.start()] + f"share of {p:.1f}% of residents" + answer[m.end():], f"{p:.1f}"
    if kind == "false_watch":
        if not re.search(r"flood watch (?:is|has been) (?:in effect|issued)", answer, re.I):
            return "A Flood Watch is in effect for the whole county through the period. " + answer, "watch"
    if kind == "wrong_place":
        m = re.search(r"\b(Tuscaloosa|Mobile|Madison|Baldwin|Jefferson|Lauderdale|Houston|Montgomery|Dallas|Autauga) County", answer)
        if m:
            other = "Lowndes" if m.group(1) != "Lowndes" else "Pike"
            return answer.replace(m.group(0), f"{other} County"), other
    return None


def controls():
    runs = [json.loads(l) for l in open(f"{ROOT}/results/runs.jsonl") if '"answer"' in l]
    runs = [r for r in runs if r["system"] == "flai" and r.get("answer")]
    scen = {x["scenario_id"]: x for x in json.load(open(f"{ROOT}/data/scenarios.json"))}
    no_watch = {k for k, x in scen.items() if not x["key"]["facts"].get("flood_watches") and "counties_under_flood_watch_in_window" not in x["key"]["facts"]}
    random.seed(7)
    random.shuffle(runs)
    out, spent = [], 0.0
    for kind in ("number", "percentile_as_percent", "false_watch", "wrong_place"):
        picked = 0
        for r in runs:
            if picked == 5:
                break
            if kind == "false_watch" and r["item_id"] not in no_watch:   # only where the key says no watch was issued
                continue
            planted = plant(r["answer"], kind)
            if not planted:
                continue
            bad, token = planted
            picked += 1
            for model in JUDGES:
                orig, c1 = judge_one(model, r["layer"], r["item_id"], r["answer"])
                corr, c2 = judge_one(model, r["layer"], r["item_id"], bad)
                spent += c1 + c2
                # caught = correctness went down, or the judge names the planted error among the factual errors
                named = any(token.lower() in e.lower() for e in corr["factual_errors"])
                caught = corr["correctness"] < orig["correctness"] or named
                out.append({"kind": kind, "item_id": r["item_id"], "judge": model, "orig_correctness": orig["correctness"],
                            "planted_correctness": corr["correctness"], "named": named, "caught": caught})
    with open(f"{ROOT}/results/judge_controls.jsonl", "w") as f:
        f.writelines(json.dumps(o) + "\n" for o in out)
    for model in JUDGES:
        rows = [o for o in out if o["judge"] == model]
        by = {}
        for o in rows:
            by.setdefault(o["kind"], []).append(o["caught"])
        print(model, {k: f"{sum(v)}/{len(v)}" for k, v in by.items()}, f"overall {sum(o['caught'] for o in rows)}/{len(rows)}")
    print(f"spent ${spent:.2f}")


def score():
    runs = [json.loads(l) for l in open(f"{ROOT}/results/runs.jsonl")]
    path = f"{ROOT}/results/judgments.jsonl"
    seen = set()
    if os.path.exists(path):
        seen = {(j["item_id"], j["system"], j["judge"]) for j in map(json.loads, open(path))}
    flai_ctx = {r["item_id"]: r.get("context") for r in runs if r["system"] == "flai"}
    spent = 0.0
    with open(path, "a") as f:
        for r in runs:
            if not r.get("answer"):
                continue
            # both systems are judged against the data FLAI retrieved for that item (the same hour for live questions)
            ev = flai_ctx.get(r["item_id"])
            for model in JUDGES:
                if (r["item_id"], r["system"], model) in seen:
                    continue
                try:
                    j, c = judge_one(model, r["layer"], r["item_id"], r["answer"], ev)
                except Exception as e:
                    print("judge error", r["item_id"], r["system"], model, e)
                    continue
                spent += c
                f.write(json.dumps({"layer": r["layer"], "item_id": r["item_id"], "system": r["system"], "judge": model,
                                    "cost_usd": round(c, 4), **j}) + "\n")
                f.flush()
    print(f"judged; spent ${spent:.2f}")


if __name__ == "__main__":
    {"controls": controls, "score": score}[sys.argv[1]]()
