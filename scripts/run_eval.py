"""Steps 11-12 (cheap version): run every system once on every scenario and lookup question.

Usage:
    python scripts/run_eval.py scenarios [--only S04_tuscaloosa_2025]
    python scripts/run_eval.py lookups   [--only Q35]
Writes results/runs.jsonl (one line per answer; a rerun skips answers already there).

Systems
  flai            FLAI-Geo pipeline from the FLAI_PLATFORM working tree (as-of mode for scenarios), run in the
                  alabama-map image against flai_map_eval
  gpt4o_evidence  scenarios only: gpt-4o given the same frozen event snapshot FLAI sees, plain prompt, no FLAI pipeline
  gpt55_zeroshot  gpt-5.5, question only (told the date for scenarios), no tools
Spend is estimated from token counts (FLAI's from text length) and the run stops past BUDGET_USD.
"""
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLATFORM = os.path.expanduser("~/Documents/FLAI_PLATFORM")
OUT = os.path.join(ROOT, "results", "runs.jsonl")
DB = os.getenv("FLAI_DB", "flai_map_eval")   # flai_map_eval_v2 for the Shenglin cases
BUDGET_USD = float(os.getenv("BUDGET_USD", "25"))
# USD per 1M tokens (input, output); approximate list prices, used only for the budget stop and the cost table
PRICE = {  # standard API list prices, from developers.openai.com/api/docs/pricing (checked 27 Nov 2026)
    "gpt-5.5": (5.0, 30.0), "gpt-5.4": (2.5, 15.0), "gpt-5.4-mini": (0.75, 4.5), "gpt-5.4-nano": (0.20, 1.25),
    "gpt-4.1": (2.0, 8.0), "gpt-4.1-mini": (0.4, 1.6), "gpt-4o": (2.5, 10.0), "gpt-4o-mini": (0.15, 0.6),
    "gpt-5-mini": (0.25, 2.0),
    # GPT-5.6 comes in three API sizes (standard prices after the 30 Jul 2026 cut; checked 1 Dec 2026)
    "gpt-5.6-sol": (5.0, 30.0), "gpt-5.6-terra": (2.0, 12.0), "gpt-5.6-luna": (0.20, 1.20),
    # 2 Dec 2026, from secondary sites citing OpenAI's pricing page (not checked on the page itself)
    "gpt-5": (1.25, 10.0), "gpt-6.2-sol": (2.0, 10.0), "gpt-6.2-astra": (8.0, 40.0)}


def key():
    k = os.getenv("OPENAI_API_KEY")
    if k:
        return k
    txt = open(os.path.expanduser("~/Documents/riskscribe_evaluation/api_keys.txt")).read()
    return next(t for t in txt.split() if t.startswith("sk-"))


def google_key():
    for line in open(os.path.join(PLATFORM, ".env")):
        if line.startswith("GOOGLE_API="):
            return line.split("=", 1)[1].strip().strip('"')


def network():
    return subprocess.check_output(["docker", "inspect", "alabama-map", "-f",
                                    "{{range $k,$v := .NetworkSettings.Networks}}{{$k}}{{end}}"], text=True).strip()


def docker_py(code_or_args, stdin_text=None, as_of=None, script=False):
    cmd = ["docker", "run", "--rm", "-i", "--network", network(),
           "-e", f"OPENAI_API_KEY={key()}", "-e", f"GOOGLE_API={google_key()}",
           "-e", "POSTGRES_HOST=postgres", "-e", f"POSTGRES_DB={DB}",
           "-e", "POSTGRES_USER=postgres", "-e", "POSTGRES_PASSWORD=postgres",
           "-v", f"{PLATFORM}/AI-ASSIST-MAP/AI_assistance_map:/app/AI_assistance_map",
           "-v", f"{PLATFORM}/AI-ASSIST-MAP/elevation-data:/app/elevation-data:ro",
           "-w", "/app/AI_assistance_map"]
    if as_of:
        cmd += ["-e", f"FLAI_AS_OF_EVENT={as_of}"]
    if os.getenv("FLAI_ANSWER_MODEL"):   # FLAI's final answer model (default gpt-4o inside FLAI)
        cmd += ["-e", f"FLAI_ANSWER_MODEL={os.environ['FLAI_ANSWER_MODEL']}"]
    cmd += ["flai_platform-alabama-map:latest", "/app/.venv/bin/python3"]
    cmd += code_or_args if script else ["-c", code_or_args]
    p = subprocess.run(cmd, input=stdin_text, capture_output=True, text=True, timeout=900)
    return p.stdout, p.stderr, p.returncode


def run_flai(question, as_of=None):
    out, err, rc = docker_py(["get_flood_context.py", "--format", "json"], question, as_of, script=True)
    if rc != 0 or not out.strip():
        return {"error": err[-2000:]}
    try:
        r = json.loads(out)
    except json.JSONDecodeError:   # something printed to stdout before the JSON
        i = out.find("\n{")
        try:
            r = json.loads(out[i + 1:]) if i >= 0 else None
        except json.JSONDecodeError:
            r = None
        if r is None:
            return {"error": "unparsable output: " + out[:500]}
    ctx = json.dumps(r.get("filtered_context", ""))
    # FLAI makes ~5 gpt-4o calls; the answer call carries the context. Estimate tokens from length.
    tin, tout = len(ctx) // 4 + 6000, len(r.get("answer", "")) // 4 + 800
    return {"answer": r.get("answer"), "context": r.get("filtered_context"), "model": "gpt-4o (FLAI pipeline)",
            "tokens_in": tin, "tokens_out": tout, "tokens_estimated": True,
            "cost_usd": round(tin / 1e6 * PRICE["gpt-4o"][0] + tout / 1e6 * PRICE["gpt-4o"][1], 4)}


def snapshot(event_id, fips):
    code = f"""
import json, psycopg2, as_of
c = psycopg2.connect(host='postgres', database={DB!r}, user='postgres', password='postgres')
ev = as_of.get_event(c, {event_id!r})
s = as_of.statewide_snapshot(c, ev) if not {fips!r} else as_of.county_snapshot(c, ev, {fips!r})
print(json.dumps(s, default=str))"""
    out, err, rc = docker_py(code)
    if rc != 0:
        raise RuntimeError(err[-1500:])
    return json.loads(out)


def chat(model, messages):
    import urllib.request
    body = {"model": model, "messages": messages}
    req = urllib.request.Request("https://api.openai.com/v1/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Authorization": f"Bearer {key()}", "Content-Type": "application/json"})
    for attempt in range(4):
        try:
            r = json.load(urllib.request.urlopen(req, timeout=600))
            u = r["usage"]
            pin, pout = PRICE[model]
            return {"answer": r["choices"][0]["message"]["content"], "model": r["model"],
                    "tokens_in": u["prompt_tokens"], "tokens_out": u["completion_tokens"], "tokens_estimated": False,
                    "cost_usd": round(u["prompt_tokens"] / 1e6 * pin + u["completion_tokens"] / 1e6 * pout, 4)}
        except Exception as e:  # rate limit or network: back off
            if attempt == 3:
                return {"error": str(e)}
            time.sleep(10 * (attempt + 1))


def done():
    if not os.path.exists(OUT):
        return set(), 0.0
    seen, spent = set(), 0.0
    for line in open(OUT):
        r = json.loads(line)
        seen.add((r["item_id"], r["system"]))
        spent += r.get("cost_usd") or 0
    return seen, spent


def write(rec):
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "a") as f:
        f.write(json.dumps(rec, default=str) + "\n")


def items(layer, only):
    if layer == "scenarios":
        for s in json.load(open(os.path.join(ROOT, "data", "scenarios.json"))):
            fips = None if s["focus"].startswith("Alabama") else s["focus"].split("(")[1].rstrip(")")
            yield s["scenario_id"], s["prompt"], s["event_id"], fips
    else:
        import csv
        for q in csv.DictReader(open(os.path.join(ROOT, "data", "questions.csv"))):
            yield q["qid"], q["question"], None, None


def main(layer, only=None):
    seen, spent = done()
    systems = ["flai", "gpt4o_evidence", "gpt55_zeroshot"] if layer == "scenarios" else ["flai", "gpt55_zeroshot"]
    for item_id, prompt, event_id, fips in items(layer, only):
        if only and item_id not in only:
            continue
        for system in systems:
            if (item_id, system) in seen:
                continue
            if spent >= BUDGET_USD:
                print(f"budget reached (${spent:.2f}); stopping")
                return
            t0 = time.time()
            if system == "flai":
                r = run_flai(prompt, as_of=event_id)
            elif system == "gpt4o_evidence":
                try:
                    ev = snapshot(event_id, fips)
                except RuntimeError as e:
                    print(f"{item_id} snapshot failed: {str(e)[-300:]}")
                    continue
                r = chat("gpt-4o", [{"role": "system", "content": "You are a helpful assistant."},
                                    {"role": "user", "content": prompt + "\n\nOfficial products in effect at that time (JSON):\n" + json.dumps(ev)}])
            else:
                r = chat("gpt-5.5", [{"role": "user", "content": prompt}])
            rec = {"layer": layer, "item_id": item_id, "system": system, "run": 1,
                   "started_utc": datetime.now(timezone.utc).isoformat(), "seconds": round(time.time() - t0, 1), **r}
            write(rec)
            spent += r.get("cost_usd") or 0
            print(f"{item_id:32s} {system:15s} {'ERROR' if 'error' in r else 'ok':5s} {rec['seconds']:6.1f}s  total ${spent:.2f}", flush=True)


if __name__ == "__main__":
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None
    main(sys.argv[1], only)
