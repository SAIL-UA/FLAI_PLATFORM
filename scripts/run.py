"""v4 runs: three setups per model, one run each. No API call happens without --go.

    python3 scripts/run.py plan  [--cases case_8] [--models gpt-5.5,claude-haiku-5-5] [--setups alone,datalist,flai]
    python3 scripts/run.py go    [same filters]       # paid calls; stops past CAP_USD (default 5) new spend
    python3 scripts/run.py score [same filters]       # scripts/scoring/score.py on every saved answer

Setups (the question text is the same in all three):
  alone     the model and the step-by-step question (data/case_definitions/<case>/question.md)
  datalist  the same plus DATA_SOURCES: the names of the data FLAI holds, no data
  flai      the question on stdin to FLAI (get_flood_context.py, FLAI_AS_OF_TIME = decision time, flai_map_clean),
            FLAI_ANSWER_MODEL = the model
Output: results/<case>/<setup>__<model>/{answer.txt, assessment.json, story.md, meta.json, score.json};
spend: results/costs.jsonl (exact tokens from each reply).
"""
import argparse
import json
import os
import re
import subprocess
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)   # repository root
EVAL = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "scoring"))
from run_eval import key as openai_key, google_key, network, PLATFORM  # noqa: E402

OUT = os.path.join(ROOT, "results")
COSTS = os.path.join(OUT, "costs.jsonl")
CAP_USD = float(os.getenv("CAP_USD", "5"))
DB = os.getenv("FLAI_DB", "flai_map_clean")


def list_models(_):
    """Model ids each provider offers (free list calls, keys from the environment): to pick exact names."""
    srcs = {"openai": ("https://api.openai.com/v1/models", {"Authorization": f"Bearer {os.environ.get('OPENAI_API_KEY', '')}"}),
            "anthropic": ("https://api.anthropic.com/v1/models?limit=100",
                          {"x-api-key": os.environ.get("ANTHROPIC_API_KEY", ""), "anthropic-version": "2023-06-01"}),
            "gemini": ("https://generativelanguage.googleapis.com/v1beta/models?pageSize=1000",
                       {"x-goog-api-key": os.environ.get("GEMINI_API_KEY", "")})}
    for prov, (url, h) in srcs.items():
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=60))
            ids = sorted(m.get("id") or m["name"].split("/")[-1] for m in (r.get("data") or r.get("models") or []))
            pick = [i for i in ids if re.search(r"gpt-6|gpt-5\.5$|^gpt-5$|claude-(opus|sonnet|haiku)-5-5|gemini-[3-9]", i)]
            print(prov, len(ids), "models; relevant:", pick)
        except Exception as e:
            print(prov, "failed:", str(e)[:200])

# name -> (provider, USD per 1M input, per 1M output). None = price not confirmed: plan shows it, go refuses it.
MODELS = {
    "gpt-5": ("openai", 1.25, 10.0), "gpt-5.5": ("openai", 5.0, 30.0),
    "gpt-6-luna": ("openai", 0.10, 0.50), "gpt-6-sol": ("openai", 2.0, 10.0),      # OpenAI pricing page, 2026-12-03
    "claude-opus-5-5": ("anthropic", 4.0, 20.0), "claude-sonnet-5-5": ("anthropic", 2.0, 10.0),
    "claude-haiku-5-5": ("anthropic", 0.10, 0.50),
    "gemini-3.1-pro-preview": ("gemini", 2.0, 12.0), "gemini-3.5-flash-lite": ("gemini", 0.30, 2.50),  # AI Studio pricing, 2026-12-03; ids to confirm with the key
}
HELPER_PRICE = {"gpt-4o": (2.5, 10.0)}   # FLAI's internal helper model, $/1M in/out
PROVIDER_CAP = {"gemini": float(os.getenv("GEMINI_CAP_USD", "9.5"))}   # prepaid Gemini credit is $10
OUT_GUESS = 12000          # output tokens per answer for the plan (reasoning included); replaced by measured values

DATA_SOURCES = """

**Data sources.** FLAI, the flood platform this question comes from, holds these datasets for Alabama. They are listed
so you know what exists; their contents are not given here.
- NWS text products from the Birmingham, Huntsville, Mobile and Tallahassee offices, 2019-2025: Flash Flood Warnings and
  Flash Flood Statements, Flood Watches, Flood Warnings, Flood Statements and Flood Advisories, Hydrologic Statements,
  Area Forecast Discussions.
- NWS river forecasts (every HML issuance, 2019-2025) and the forecast points' flood stages.
- River gauge yearly mean and maximum levels, 2020-2025.
- NOAA NCEI Storm Events flood and flash flood reports, 2020 to May 2025.
- Monthly precipitation totals by county, 2020-2025.
- CDC/ATSDR Social Vulnerability Index 2022, by county and census tract.
- NLCD land cover by county; elevation by county.
- HIFLD infrastructure: hospitals, shelters, public and private schools, colleges, fire/EMS and police stations."""

FORMAT = """

Return ONE JSON object and nothing else, with two keys: "assessment_json" (the assessment.json object) and
"story_md" (the story.md text as a string)."""


def question(case, setup):
    q = open(os.path.join(ROOT, "data", "case_definitions", case, "question.md")).read()
    return q + (DATA_SOURCES if setup == "datalist" else "") + FORMAT


def cutoff(case):
    return json.load(open(os.path.join(ROOT, "data", "case_definitions", case, "sources.json")))["cutoff_utc"]


def post(url, body, headers, timeout=1800):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json", **headers})
    for attempt in range(4):
        try:
            return json.load(urllib.request.urlopen(req, timeout=timeout))
        except urllib.error.HTTPError as e:
            if e.code < 500 and e.code != 429:
                raise RuntimeError(f"{e.code} {e.read()[:500]}")
            err = e
        except Exception as e:  # network
            err = e
        print("  retry:", str(err)[:200])
        time.sleep(20 * (attempt + 1))
    raise err


def call(model, prompt):
    """-> (text, prompt_tokens, completion_tokens). Raw HTTP: no provider SDK is installed on this machine."""
    prov = MODELS[model][0]
    if prov == "openai":
        r = post("https://api.openai.com/v1/chat/completions",
                 {"model": model, "messages": [{"role": "user", "content": prompt}], "response_format": {"type": "json_object"}},
                 {"Authorization": f"Bearer {openai_key()}"})
        return r["choices"][0]["message"]["content"], r["usage"]["prompt_tokens"], r["usage"]["completion_tokens"]
    if prov == "anthropic":
        # non-streaming with 32k max_tokens; effort high (Opus 5.5 / Haiku 5.5 default to medium)
        r = post("https://api.anthropic.com/v1/messages",
                 {"model": model, "max_tokens": 32000, "output_config": {"effort": "high"},
                  "messages": [{"role": "user", "content": prompt}]},
                 {"x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01"})
        if r.get("stop_reason") in ("refusal", "max_tokens"):
            print("  stop_reason:", r["stop_reason"])
        text = "".join(b.get("text", "") for b in r["content"] if b["type"] == "text")
        return text, r["usage"]["input_tokens"], r["usage"]["output_tokens"]
    if prov == "gemini":
        r = post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                 {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
                  "generationConfig": {"responseMimeType": "application/json"}},
                 {"x-goog-api-key": os.environ["GEMINI_API_KEY"]})
        u = r["usageMetadata"]
        text = "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"])
        return text, u["promptTokenCount"], u.get("candidatesTokenCount", 0) + u.get("thoughtsTokenCount", 0)
    raise ValueError(prov)


def call_flai(model, prompt, case):
    cmd = ["docker", "run", "--rm", "-i", "--network", network(),
           "-e", f"OPENAI_API_KEY={openai_key()}", "-e", f"GOOGLE_API={google_key()}",
           "-e", "POSTGRES_HOST=postgres", "-e", f"POSTGRES_DB={DB}", "-e", "POSTGRES_USER=postgres",
           "-e", "POSTGRES_PASSWORD=postgres", "-e", f"FLAI_AS_OF_TIME={cutoff(case)}", "-e", f"FLAI_ANSWER_MODEL={model}",
           "-e", "ANTHROPIC_API_KEY", "-e", "GEMINI_API_KEY",     # passed through from this environment, not on the command line
           "-v", f"{PLATFORM}/AI-ASSIST-MAP/AI_assistance_map:/app/AI_assistance_map",
           "-v", f"{PLATFORM}/AI-ASSIST-MAP/elevation-data:/app/elevation-data:ro",
           "-w", "/app/AI_assistance_map", "flai_platform-alabama-map:latest", "/app/.venv/bin/python3",
           "get_flood_context.py", "--format", "json"]
    p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=1800)
    call_flai.raw = (p.stdout, p.stderr)          # saved by go(): FLAI's full output (retrieved context) and its log
    i = p.stdout.find("{")
    if p.returncode or i < 0:
        raise RuntimeError(p.stderr[-2000:])
    m = re.search(r"^ANSWER_USAGE (\{.*\})$", p.stderr, re.M)
    u = json.loads(m.group(1)) if m else {"prompt_tokens": 0, "completion_tokens": 0}
    # FLAI's own helper calls (location, intent, context selection): every OpenAI call except the answer itself
    calls = [json.loads(x) for x in re.findall(r"^CALL_USAGE (\{.*\})$", p.stderr, re.M)]
    helpers = [c for c in calls if c["model"] != model]
    hin, hout = sum(c["prompt_tokens"] for c in helpers), sum(c["completion_tokens"] for c in helpers)
    hcost = sum(c["prompt_tokens"] / 1e6 * HELPER_PRICE.get(c["model"], (2.5, 10))[0]
                + c["completion_tokens"] / 1e6 * HELPER_PRICE.get(c["model"], (2.5, 10))[1] for c in helpers)
    return (json.loads(p.stdout[i:]).get("answer") or "", u["prompt_tokens"], u["completion_tokens"],
            {"calls": len(helpers), "prompt_tokens": hin, "completion_tokens": hout, "cost_usd": round(hcost, 5)})


def parse(text):
    """Model reply -> (assessment dict or None, story str or None).
    Lenient on JSON form only (3 Dec 2026): raw newlines inside strings, trailing commas, a missing final brace, and
    story_md placed inside assessment_json. Content is never changed; a reply with no JSON object stays unparsed."""
    t = re.sub(r"^```(?:json)?\s*|\s*```$", "", text.strip())
    tail = t[t.find("{"):]
    cands = [t, t[t.find("{"):t.rfind("}") + 1]]
    for b in (tail, re.sub(r",(\s*[}\]])", r"\1", tail)):
        cands += [b, b + "}", b + "}}"]
    for cand in cands:
        try:
            o, end = json.JSONDecoder(strict=False).raw_decode(cand.strip())
        except ValueError:
            continue
        rest = cand.strip()[end:].strip()
        if isinstance(o, dict) and "story_md" not in o and rest.startswith(","):   # object closed one brace early
            try:
                o = {**o, **json.JSONDecoder(strict=False).raw_decode("{" + rest[1:].strip())[0]}
            except ValueError:
                pass
        if isinstance(o, dict) and "assessment_json" in o:
            a = o["assessment_json"]
            a = json.loads(a, strict=False) if isinstance(a, str) else a
            story = o.get("story_md")
            if story is None and isinstance(a, dict):
                story = a.pop("story_md", None)
            return a, story
        if isinstance(o, dict) and "stage1" in o:
            return o, o.pop("story_md", None)
    return None, None


def spent(provider=None):
    if not os.path.exists(COSTS):
        return 0.0
    rows = [json.loads(l) for l in open(COSTS)]
    return sum(r["cost_usd"] - ((r.get("flai_helpers") or {}).get("cost_usd", 0) if provider else 0)
               for r in rows if provider is None or MODELS.get(r["model"], ("",))[0] == provider)


def runs(a):
    for case in a.cases:
        for setup in a.setups:
            for model in a.models:
                yield case, setup, model, os.path.join(OUT, case, f"{setup}__{model}")


def plan(a):
    total, rows = 0.0, []
    for case, setup, model, d in runs(a):
        tin = len(question(case, setup)) // 4 + (25000 if setup == "flai" else 0)   # FLAI adds its retrieved context
        _, pin, pout = MODELS[model]
        cost = None if pin is None else tin / 1e6 * pin + OUT_GUESS / 1e6 * pout
        total += cost or 0
        rows.append(f"{case:8} {setup:9} {model:18} in~{tin:6} {'$%.3f' % cost if cost is not None else 'price ?'}"
                    f"{'  (saved)' if os.path.exists(d + '/meta.json') else ''}")
    print("\n".join(rows))
    print(f"{len(rows)} runs, estimated ${total:.2f} for the priced ones (output guess {OUT_GUESS} tokens each)")


def go(a):
    for case, setup, model, d in runs(a):
        if os.path.exists(os.path.join(d, "meta.json")):
            continue
        prov = MODELS[model][0]
        if prov in PROVIDER_CAP and spent(prov) > PROVIDER_CAP[prov]:
            print(f"skip: {prov} cap ${PROVIDER_CAP[prov]} reached (${spent(prov):.2f})")
            continue
        if MODELS[model][1] is None:
            print("skip (no confirmed price):", model)
            continue
        print(case, setup, model, flush=True)
        prompt = question(case, setup)
        t0 = time.time()
        try:
            if setup == "flai":
                text, tin, tout, helper = call_flai(model, prompt, case)
            else:
                (text, tin, tout), helper = call(model, prompt), None
        except Exception as e:
            print("  failed:", str(e)[:300])
            continue
        secs = round(time.time() - t0, 1)
        _, pin, pout = MODELS[model]
        answer_cost = tin / 1e6 * pin + tout / 1e6 * pout
        cost = answer_cost + (helper["cost_usd"] if helper else 0)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "answer.txt"), "w").write(text)
        open(os.path.join(d, "prompt.md"), "w").write(prompt)            # exact text sent
        if setup == "flai":
            open(os.path.join(d, "flai_output.json"), "w").write(call_flai.raw[0])   # incl. retrieved evidence
            open(os.path.join(d, "flai_log.txt"), "w").write(call_flai.raw[1])
        ans, story = parse(text)
        if ans is not None:
            json.dump(ans, open(os.path.join(d, "assessment.json"), "w"), indent=1)
        if story:
            open(os.path.join(d, "story.md"), "w").write(story)
        meta = {"case": case, "setup": setup, "model": model, "seconds": secs, "prompt_tokens": tin,
                "completion_tokens": tout, "answer_cost_usd": round(answer_cost, 5), "flai_helpers": helper,
                "provider": MODELS[model][0], "cost_usd": round(cost, 5), "parsed": ans is not None,
                "database": DB if setup == "flai" else None, "as_of": cutoff(case) if setup == "flai" else None,
                "started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t0)),
                "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        json.dump(meta, open(os.path.join(d, "meta.json"), "w"), indent=1)
        with open(COSTS, "a") as f:
            f.write(json.dumps(meta) + "\n")
        print(f"  {secs}s ${cost:.3f} parsed={ans is not None}")
        if spent() > CAP_USD:
            sys.exit(f"cap ${CAP_USD} passed (${spent():.2f}); stopping")


def score_all(a):
    from score import score
    for case, setup, model, d in runs(a):
        f = os.path.join(d, "assessment.json")
        if not os.path.exists(f):
            continue
        sf = os.path.join(d, "story.md")
        r = score(case, json.load(open(f)), open(sf).read() if os.path.exists(sf) else None)
        json.dump(r, open(os.path.join(d, "score.json"), "w"), indent=1, default=str)
        s = r["steps"]
        print(case, setup, model, {k: (f"{v['found']}/{v['required']}" if k == "step2" else f"{v['passed']}/{v['checks']}")
                                   for k, v in s.items()})


def costs(a):
    """Budget table: mean $ and tokens per answer by model and setup, from costs.jsonl."""
    rows = [json.loads(l) for l in open(COSTS)]
    by = {}
    for r in rows:
        if r["case"] in a.cases and r["model"] in a.models and r["setup"] in a.setups:
            by.setdefault((r["model"], r["setup"]), []).append(r)
    print(f"{'model':18} {'setup':9} {'n':>3} {'$/answer':>9} {'in tok':>7} {'out tok':>7} {'sec':>5}")
    for (m, st), rs in sorted(by.items()):
        n = len(rs)
        print(f"{m:18} {st:9} {n:3} {sum(r['cost_usd'] for r in rs) / n:9.4f} {sum(r['prompt_tokens'] for r in rs) // n:7}"
              f" {sum(r['completion_tokens'] for r in rs) // n:7} {sum(r['seconds'] for r in rs) / n:5.0f}")
    print(f"total ${sum(r['cost_usd'] for rs in by.values() for r in rs):.2f}")


def selftest():
    a, s = parse('```json\n{"assessment_json": {"stage1": {}}, "story_md": "hi"}\n```')
    assert a == {"stage1": {}} and s == "hi"
    assert parse('Here: {"assessment_json": "{\\"stage1\\": 1}", "story_md": null}')[0] == {"stage1": 1}
    assert parse("no json") == (None, None)
    assert parse('{"assessment_json": {"stage1": {"a": "x\ny"},}, "story_md": "s"') == ({"stage1": {"a": "x\ny"}}, "s")
    assert parse('{"assessment_json": {"stage1": {}, "story_md": "s"}}') == ({"stage1": {}}, "s")
    assert parse('{"assessment_json": {"stage1": {}}}, "story_md": "s"}') == ({"stage1": {}}, "s")
    for case in os.listdir(os.path.join(ROOT, "data", "case_definitions")):
        assert "Data sources" in question(case, "datalist") and "Data sources" not in question(case, "alone")
    print("run.py selftest ok")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("cmd", choices=["plan", "go", "score", "selftest", "models", "costs"])
    p.add_argument("--cases", default=",".join(sorted(os.listdir(os.path.join(ROOT, "data", "case_definitions")))))
    p.add_argument("--models", default=",".join(MODELS))
    p.add_argument("--setups", default="alone,datalist,flai")
    a = p.parse_args()
    a.cases, a.models, a.setups = a.cases.split(","), a.models.split(","), a.setups.split(",")
    sys.path.insert(0, HERE)
    {"plan": plan, "go": go, "models": list_models, "score": score_all, "costs": costs, "selftest": lambda _: selftest()}[a.cmd](a)
