"""Run and score Shenglin's three frozen cases (case_2 Dallas FFW, case_3 Birmingham FFW, case_4 Selma river).

Usage (steps can be rerun; each skips work already saved):
    python scripts/shenglin_cases.py flai         # FLAI CLI in as-of mode against flai_map_eval_v2
    python scripts/shenglin_cases.py riskscribe   # RiskScribe pipeline_runner, headless
    python scripts/shenglin_cases.py baseline     # gpt-5.5 with instruction.md + evidence/ as text
    python scripts/shenglin_cases.py adapt        # gpt-5.4-mini: raw answer -> assessment.json fields only
    python scripts/shenglin_cases.py verify       # our assertions.json verifier (OURS, not Shenglin's shared one)
    python scripts/shenglin_cases.py judge        # stages 5-7, two judges (gpt-4.1-mini, gpt-5.4-mini)
    python scripts/shenglin_cases.py summary      # SUMMARY.md

Case packets are read from ~/Downloads/three_cases (never written). Outputs: results/shenglin_cases/<case>/<system>/.
The solver systems never see reference/, assertions.json or evaluation/; judges see the reference as the key.
"""
import base64
import datetime as dtm
import glob
import json
import os
import re
import subprocess
import sys
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, os.path.join(ROOT, "shared"))
os.environ.setdefault("FLAI_DB", "flai_map_eval_v2")
from run_eval import key, docker_py, PRICE, PLATFORM  # noqa: E402

CASES = os.path.join(ROOT, "cases_all")   # symlinks: case_2..4 -> ~/Downloads/three_cases, case_5..9 -> cases_new
OUT = os.path.join(ROOT, "results", "shenglin_cases")
EVENT = {"case_2": "dallas_ffw_2024_09", "case_3": "birmingham_ffw_2021_10", "case_4": "selma_river_2020_03",
         # our cases (cases_new/), FLAI as-of events in flai_map_eval_v3
         "case_5": "sally_ffe_2020_09", "case_6": "huntsville_ffw_2024_05", "case_7": "demopolis_river_2019_03",
         "case_8": "tuscaloosa_ffw_2025_04", "case_9": "mobile_ffw_2023_06"}
SHENGLIN, OURS = ["case_2", "case_3", "case_4"], ["case_5", "case_6", "case_7", "case_8", "case_9"]
RISKSCRIBE_REQUEST = {   # RiskScribe takes a plain-language request, not an answer (see SUMMARY.md)
    "case_2": "Public warning for Dallas County, Alabama: flash flood warning, households without a vehicle and people with a disability",
    "case_3": "Public warning about flash flooding in Jefferson County, Alabama",
    "case_4": "Public warning about the Alabama River flood at Selma in Dallas County, Alabama"}
BUDGET = float(os.getenv("BUDGET_USD", "9"))
JUDGES = ["gpt-4.1-mini", "gpt-5.4-mini"]
ADAPTER = "gpt-5.4-mini"
COST_LOG = os.path.join(OUT, "costs.jsonl")
# FLAI variants: system name -> answer model. "flai" = first scored run (gpt-4o, before the Nov 27 answer-step fixes);
# the v2 runs have the fixes (multi-county areas, BFE rule, requested-output rule).
FLAI_SYSTEMS = {"flai": "gpt-4o", "flai_v2": "gpt-4o", "flai_v2_gpt55": "gpt-5.5",
                "flai_v2_gpt55_r2": "gpt-5.5", "flai_v2_gpt55_r3": "gpt-5.5"}
# baselines: name -> (input mode, FLAI run whose retrieved context it gets for mode "flaictx")
BASELINES = {"baseline_gpt55": ("packet", None), "baseline_gpt55_r2": ("packet", None), "baseline_gpt55_r3": ("packet", None),
             "baseline_qonly": ("question", None), "baseline_qonly_r2": ("question", None), "baseline_qonly_r3": ("question", None),
             "baseline_flaictx": ("flaictx", "flai_v2_gpt55"), "baseline_flaictx_r2": ("flaictx", "flai_v2_gpt55_r2"),
             "baseline_flaictx_r3": ("flaictx", "flai_v2_gpt55_r3")}
SYSTEMS = list(FLAI_SYSTEMS) + list(BASELINES)


def now():
    return dtm.datetime.now(dtm.timezone.utc).isoformat(timespec="seconds")


def spent():
    return sum(json.loads(l)["cost_usd"] for l in open(COST_LOG)) if os.path.exists(COST_LOG) else 0.0


def log_cost(step, case, system, model, cost, estimated=False):
    os.makedirs(OUT, exist_ok=True)
    with open(COST_LOG, "a") as f:
        f.write(json.dumps({"step": step, "case": case, "system": system, "model": model,
                            "cost_usd": round(cost, 5), "estimated": estimated, "at": now()}) + "\n")
    if spent() > BUDGET:
        sys.exit(f"budget ${BUDGET} passed (${spent():.2f}); stopping")


def openai(model, messages, json_mode=True, timeout=900, extra=None):
    body = {"model": model, "messages": messages, **(extra or {})}
    if json_mode:
        body["response_format"] = {"type": "json_object"}
    req = urllib.request.Request("https://api.openai.com/v1/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Authorization": f"Bearer {key()}", "Content-Type": "application/json"})
    for attempt in range(4):
        try:
            r = json.load(urllib.request.urlopen(req, timeout=timeout))
            break
        except Exception as e:
            if attempt == 3:
                raise
            print("  retry:", str(e)[:200])
            time.sleep(15 * (attempt + 1))
    u = r["usage"]
    pin, pout = PRICE[model]
    return r["choices"][0]["message"]["content"], r["model"], u, u["prompt_tokens"] / 1e6 * pin + u["completion_tokens"] / 1e6 * pout


def d(case, system):
    p = os.path.join(OUT, case, system)
    os.makedirs(p, exist_ok=True)
    return p


def write(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(data if isinstance(data, str) else json.dumps(data, indent=1, default=str))


PROMPT_FILE = os.getenv("EVAL_PROMPT_FILE", "instruction.md")   # question.md: no-frozen-evidence design (1 Dec 2026)


def instruction(case):
    return open(os.path.join(CASES, case, "task", PROMPT_FILE)).read()


def platform_rev():
    return subprocess.check_output(["git", "-C", PLATFORM, "rev-parse", "--short", "HEAD"], text=True).strip()


# ------------------------------------------------------------------ 4a FLAI
def flai(system=None):
    system = system or sys.argv[2]
    model = FLAI_SYSTEMS[system]
    os.environ["FLAI_ANSWER_MODEL"] = model
    for case, eid in EVENT.items():
        o = d(case, system)
        if os.path.exists(os.path.join(o, "raw_output.json")):
            continue
        q = instruction(case)
        t0 = time.time()
        out, err, rc = docker_py(["get_flood_context.py", "--format", "json"], q, eid, script=True)
        write(os.path.join(o, "stderr.log"), err)
        write(os.path.join(o, "stdout.txt"), out)
        i = out.find("{")
        r = json.loads(out[i:]) if rc == 0 and i >= 0 else {"error": err[-3000:]}
        write(os.path.join(o, "raw_output.json"), r)
        ans = r.get("answer") or ""
        write(os.path.join(o, "answer.md"), ans)
        ctx = json.dumps(r.get("filtered_context", ""))
        tin, tout = len(ctx) // 4 + 6000, len(ans) // 4 + 800    # same estimate as run_eval.run_flai (gpt-4o inside FLAI)
        cost = tin / 1e6 * PRICE[model][0] + tout / 1e6 * PRICE[model][1] * (4 if model != "gpt-4o" else 1) + 0.02  # x4 output: reasoning tokens; +0.02 the gpt-4o helper calls
        log_cost("flai", case, system, f"FLAI pipeline, answer model {model}", cost, estimated=True)
        write(os.path.join(o, "run_metadata.json"), {
            "producer": "FLAI", "run_type": "FLAI_CLI_AS_OF", "model": f"FLAI pipeline; helper calls gpt-4o, answer model {model}",
            "as_of_event": eid, "database": os.environ["FLAI_DB"], "code_revision": f"FLAI_PLATFORM {platform_rev()} (branch shenglin-cases)",
            "prompt": "task/instruction.md sent verbatim on stdin", "started_utc": now(), "seconds": round(time.time() - t0, 1),
            "returncode": rc, "original_outputs": ["raw_output.json", "stdout.txt", "stderr.log", "answer.md"]})
        print(f"{case} flai rc={rc} {len(ans)} chars {time.time() - t0:.0f}s")


# ------------------------------------------------------------------ 4b RiskScribe
def riskscribe():
    for case, req in RISKSCRIBE_REQUEST.items():
        o = d(case, "riskscribe")
        if os.path.exists(os.path.join(o, "pipeline_output.json")):
            continue
        cmd = ["docker", "exec", "-e", f"POSTGRES_DB={os.environ['FLAI_DB']}", "-w", "/app", "flai-riskscribe",
               "/usr/local/bin/python", "backend/pipeline_runner.py", req, "--retrieve", "--render", f"/tmp/shenglin_{case}"]
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
        write(os.path.join(o, "pipeline_output.json"), p.stdout or "{}")
        write(os.path.join(o, "stderr.log"), p.stderr)
        try:
            r = json.loads(p.stdout)
        except json.JSONDecodeError:
            r = {}
        rendered = bool(r.get("render"))
        if rendered:
            subprocess.run(["docker", "cp", f"flai-riskscribe:/tmp/shenglin_{case}/.", o])
        write(os.path.join(o, "run_metadata.json"), {
            "producer": "RiskScribe", "run_type": "pipeline_runner.py headless", "request": req,
            "input_note": "RiskScribe takes a plain-language request and retrieves its own data; it has no input for FLAI's answer text",
            "status": r.get("status"), "retrieval_targets": [t.get("target_id") for t in (r.get("phase2", {}).get("retrieval_plan") or [])],
            "rendered": rendered, "code_revision": "riskscribe 9d8bb5d (container flai-riskscribe)", "started_utc": now()})
        print(f"{case} riskscribe status={r.get('status')} rendered={rendered}")


# ------------------------------------------------------------------ 4c baseline
def evidence_text(case):
    """Every evidence file as text: .txt/.csv/.json/.md as is, PDFs through pdftotext; HTML is skipped because
    evidence/data/ holds the packet's own text extraction of each page."""
    parts, skipped = [], []
    for f in sorted(glob.glob(os.path.join(CASES, case, "evidence", "**", "*"), recursive=True)):
        rel = os.path.relpath(f, os.path.join(CASES, case))
        if os.path.isdir(f) or rel.endswith("SHA256SUMS"):
            continue
        if f.endswith(".html"):
            skipped.append(rel)
            continue
        if f.endswith(".pdf"):
            txt = subprocess.run(["pdftotext", "-layout", f, "-"], capture_output=True, text=True).stdout
        else:
            txt = open(f, errors="replace").read()
        parts.append(f"===== FILE {rel} =====\n{txt}")
    note = f"(HTML files not included; their text is in evidence/data/: {', '.join(skipped)})\n\n" if skipped else ""
    return note + "\n\n".join(parts)


BASELINE_FORMAT = """

Return ONE JSON object with these keys (the harness writes each to its file):
  "assessment_json": object (assessment.json),
  "story_md": string (story.md),
  "visual_plan_json": object (visual_plan.json),
  "claims_json": array or object (claims.json),
  "infographic_svg": string, a complete self-contained SVG with viewBox 0 0 1080 1350 and selectable text (it is rendered to infographic.png),
  "alt_text_txt": string (alt_text.txt).
run_metadata.json is written by the harness."""


def baseline():
  for name, (mode, flai_run) in BASELINES.items():
    for case in EVENT:
        o = d(case, name)
        if os.path.exists(os.path.join(o, "raw_response.json")):
            continue
        if mode == "packet":
            prompt = instruction(case) + "\n\n# Evidence packet (evidence/)\n\n" + evidence_text(case) + BASELINE_FORMAT
        elif mode == "question":   # no evidence at all, as FLAI receives the question
            prompt = (instruction(case) + "\n\n(No evidence/ folder is available to you in this run: answer from what you know, "
                      "and use null where you cannot establish a value.)" + BASELINE_FORMAT)
        else:                       # the context FLAI's own pipeline retrieved for this case in run flai_run
            ctx = json.load(open(os.path.join(OUT, case, flai_run, "raw_output.json")))["filtered_context"]
            prompt = (instruction(case) + "\n\n# Evidence\nInstead of the evidence/ folder you get the data the FLAI platform "
                      "retrieved for this question (JSON). Source IDs from evidence/MANIFEST.csv are not available; cite products "
                      "by type and issue time.\n\n" + json.dumps(ctx, default=str) + BASELINE_FORMAT)
        write(os.path.join(o, "prompt.txt"), prompt)
        t0 = time.time()
        text, model, usage, cost = openai("gpt-5.5", [{"role": "user", "content": prompt}])
        log_cost("baseline", case, name, model, cost)
        write(os.path.join(o, "raw_response.json"), {"model": model, "usage": usage, "content": text})
        r = json.loads(text)
        write(os.path.join(o, "assessment.json"), r.get("assessment_json"))
        write(os.path.join(o, "story.md"), r.get("story_md") or "")
        write(os.path.join(o, "visual_plan.json"), r.get("visual_plan_json"))
        write(os.path.join(o, "claims.json"), r.get("claims_json"))
        write(os.path.join(o, "alt_text.txt"), r.get("alt_text_txt") or "")
        write(os.path.join(o, "infographic.svg"), r.get("infographic_svg") or "")
        render_png(os.path.join(o, "infographic.svg"), os.path.join(o, "infographic.png"))
        write(os.path.join(o, "run_metadata.json"), {
            "producer": "GPT-5.5 baseline (not FLAI)", "run_type": f"BASELINE_{mode.upper()}", "model": model, "flai_context_from": flai_run,
            "prompt": "prompt.txt (instruction.md + evidence/ as text + output format)", "settings": "chat.completions, json_object, defaults",
            "usage": usage, "cost_usd_estimated": round(cost, 4), "started_utc": now(), "seconds": round(time.time() - t0, 1),
            "png": "rendered from the model's SVG with cairosvg (flai-riskscribe container), width 1080",
            "original_outputs": ["raw_response.json"]})
        print(f"{case} {name} {usage['prompt_tokens']} in / {usage['completion_tokens']} out ${cost:.3f}", flush=True)


def render_png(svg_path, png_path):
    code = ("import sys, cairosvg; sys.stdout.buffer.write(cairosvg.svg2png(bytestring=sys.stdin.buffer.read(), "
            "output_width=1080))")
    p = subprocess.run(["docker", "exec", "-i", "flai-riskscribe", "/usr/local/bin/python", "-c", code],
                       input=open(svg_path, "rb").read(), capture_output=True)
    if p.returncode == 0 and p.stdout:
        open(png_path, "wb").write(p.stdout)
    else:
        print("  png render failed:", p.stderr.decode()[-300:])


# ------------------------------------------------------------------ 4d adapter
ADAPTER_RULES = """You convert one system's raw answer into the assessment.json fields a task asks for. You are a format
adapter, not a solver and not a grader. Carry the answer's claims over as they are, right or wrong. Rules:
1. Fill a field only with a value or claim the RAW ANSWER states. If it does not state it, use JSON null.
2. Never compute or derive: no unit conversions, differences, sums, ages, durations, intervals or percents. If the
   answer itself states a derived value, copy it. Example: the answer gives issue and decision times but no age ->
   warning_age_minutes is null.
3. Case setup fixed by the TASK text may be copied from the task: case_id, the canonical stage1.place string, and
   stage1.decision_time_utc / window_end_utc when the task states those instants.
4. Source-ID lists (evidence_used, rejected/expired/superseded/current IDs): include an ID only if the answer explicitly
   cites, uses or rejects that product (by ID, or by product type and issue time). A product the answer never mentions
   is neither used nor rejected.
5. Boolean and judgment fields: true/false only when the answer makes that claim or a claim that directly implies it
   (e.g. the answer says a building is above the base flood elevation -> the matching *_above_bfe field is true; says the
   warning is in effect -> the warning boolean is true). Otherwise null.
6. Type normalization only: times the answer states with a zone -> ISO 8601 UTC ("2021-10-07T01:14:00Z"); numbers
   without units in the unit the field name says, only if the answer gives that unit; lists: every value the answer
   states, in [lower, upper] or ascending order as the task says; words -> the task's enum/tag spelling
   ("radar indicated" -> "radar_indicated"); identifiers in the format the task shows (e.g. "0067" from KBMX.FL.W.0067).
7. stage3.verification_notes: short quotes or paraphrases of the answer's own verification statements, or [].
Return JSON: {"assessment": {...the assessment.json object with case_id, stage1..stage4...}, "adapter_notes": ["field: why
null or how mapped", ...]}. Include every field the TASK lists and every path in REQUIRED PATHS, with null when not stated."""


def source_ids(case):
    import csv
    rows = list(csv.DictReader(open(os.path.join(CASES, case, "evidence", "MANIFEST.csv"))))
    return "\n".join(f"{r['source_id']}: {r['title'] or r['file']} (issued {r['issued_utc'] or 'n/a'})"
                     for r in rows if r["source_id"] != "DERIVED")


def raw_answer(case, system):
    o = os.path.join(OUT, case, system)
    if system in FLAI_SYSTEMS:
        return open(os.path.join(o, "answer.md")).read()
    if system in BASELINES:
        return json.load(open(os.path.join(o, "raw_response.json")))["content"]
    raise ValueError(system)


def adapt():
    for case in EVENT:
        paths = [a["path"] for a in json.load(open(os.path.join(CASES, case, "assertions.json")))]
        for system in SYSTEMS:
            o = d(case, system)
            if os.path.exists(os.path.join(o, "adapted_assessment.json")) or not os.path.exists(os.path.join(o, "run_metadata.json")):
                continue
            msg = (f"TASK:\n{instruction(case)}\n\nSOURCE IDS (from evidence/MANIFEST.csv):\n{source_ids(case)}\n\n"
                   f"REQUIRED PATHS:\n{json.dumps(paths)}\n\nRAW ANSWER ({system}):\n{raw_answer(case, system)}")
            text, model, usage, cost = openai(ADAPTER, [{"role": "system", "content": ADAPTER_RULES}, {"role": "user", "content": msg}],
                                              extra={"reasoning_effort": "high"})
            log_cost("adapt", case, system, model, cost)
            r = json.loads(text)
            write(os.path.join(o, "adapted_assessment.json"), r.get("assessment"))
            write(os.path.join(o, "adapter_log.json"), {"model": model, "usage": usage, "notes": r.get("adapter_notes"),
                                                       "rules": ADAPTER_RULES, "at": now()})
            print(f"{case} {system} adapted ${cost:.4f}")


# ------------------------------------------------------------------ 5a verifier (ours)
from evaluate import check, scored, EXCLUDED  # noqa: E402  (shared/evaluate.py)


def verify():
    for case in EVENT:
        assertions = json.load(open(os.path.join(CASES, case, "assertions.json")))
        subjects = {"reference": os.path.join(CASES, case, "reference", "assessment.json"),
                    **{sy: os.path.join(OUT, case, sy, "adapted_assessment.json") for sy in SYSTEMS},
                    **{sy + "_native": os.path.join(OUT, case, sy, "assessment.json") for sy in BASELINES},
}
        res = {}
        for name, path in subjects.items():
            if not os.path.exists(path):
                continue
            checks = check(json.load(open(path)), assertions)
            res[name] = {"file": path, "passed": sum(c["pass"] for c in checks), "total": len(checks),
                         "critical_failures": [c["id"] for c in checks if c["critical"] and not c["pass"]], "checks": checks}
            print(f"{case} {name:22s} {res[name]['passed']}/{len(checks)} critical fails {len(res[name]['critical_failures'])}")
        write(os.path.join(OUT, case, "code_checks.json"), {"verifier": "OURS (scripts/shenglin_cases.py check); Shenglin's "
              "shared/evaluate.py was not provided", "at": now(), "results": res})


# ------------------------------------------------------------------ 5b judges, stages 5-7
G5 = {"id": "G5", "stage": 5, "weight": 20, "criterion": "GeoAI story accuracy and usefulness (anchors written by us; "
      "Shenglin's shared/rubric.json was not provided)",
      "full": "Accurate against the key and evidence; states historical status, place/time, the current official product and "
              "its timing, the observed/estimated vs forecast distinction, uncertainty and unknowns, supported actions and "
              "sources; useful to the public; 180-350 words.",
      "partial": "Mostly accurate and useful with one noncritical error or omission, or outside 180-350 words.",
      "zero": "A critical error (wrong or stale warning status, expired product presented as current, forecast/observation "
              "confusion, invented shelter/route/evacuation count/impact, percentile shown as percent of people) or unusable."}

JUDGE_SYS = """You are a strict evaluator of public flood-risk communication products in a frozen historical benchmark case.
You get the TASK given to the system, the ANSWER KEY (the curated reference assessment and its answer-key notes), the RUBRIC
items, and the ARTIFACT. Judge only against the key and the task's evidence rules; do not use outside knowledge of later
events. Alternative accurate wording and layouts are acceptable. Rate each rubric item 0 (zero anchor), 1 (partial) or 2 (full).
Return JSON only: {"ratings": {"<item id>": {"rating": 0|1|2, "rationale": "one or two sentences"}},
"critical_errors": ["each critical factual or safety error, or empty"]}"""


def rubric(case, stage):
    if stage == 5:
        return [G5]
    return json.load(open(os.path.join(CASES, case, "evaluation", f"stage_{stage}", "rubric.json")))


def artifacts(case, system):
    """(stage5 text, stage6 text, stage7 (png path, text)) or None when the system produced no such artifact."""
    base = os.path.join(CASES, case, "reference") if system == "reference" else os.path.join(OUT, case, system)
    rd = lambda f: open(os.path.join(base, f)).read() if os.path.exists(os.path.join(base, f)) else None
    story = rd("answer.md") if system in FLAI_SYSTEMS else rd("story.md")
    if system in FLAI_SYSTEMS:   # when FLAI's answer contains a story.md section, judge that section (format-only extraction)
        m = re.search(r"^(#{2,3}) [`*]*story(?:\.md| md)[`*]*\s*$(.+?)(?=^#{2,3} |\Z)", story, re.M | re.S | re.I)
        if m:
            story = m.group(2).strip()
            write(os.path.join(base, "story_extracted.md"), story)
    plan, claims = rd("visual_plan.json"), rd("claims.json")
    s6 = f"visual_plan.json:\n{plan}\n\nclaims.json:\n{claims}" if plan else None
    png = os.path.join(base, "infographic.png")
    s7 = (png, f"alt_text.txt:\n{rd('alt_text.txt')}\n\nstory (for cross-product consistency):\n{story}") if os.path.exists(png) else None
    return {5: story, 6: s6, 7: s7}


def answer_key(case):
    ref = os.path.join(CASES, case, "reference")
    return (f"reference/assessment.json:\n{open(os.path.join(ref, 'assessment.json')).read()}\n\n"
            f"docs/ANSWER_KEY.md:\n{open(os.path.join(CASES, case, 'docs', 'ANSWER_KEY.md')).read()}")


def judge():
    path = os.path.join(OUT, "judgments.jsonl")
    seen = {(j["case"], j["system"], j["stage"], j["judge"]) for j in map(json.loads, open(path))} if os.path.exists(path) else set()
    for case in EVENT:
        for system in ["reference"] + SYSTEMS:
            arts = artifacts(case, system)
            for stage in [int(x) for x in os.getenv("STAGES", "5,6,7").split(",")]:
                items = rubric(case, stage)
                for model in JUDGES:
                    if (case, system, stage, model) in seen:
                        continue
                    rec = {"case": case, "system": system, "stage": stage, "judge": model, "at": now()}
                    art = arts[stage]
                    if art is None:
                        rec.update({"produced": False, "ratings": {i["id"]: {"rating": 0, "rationale": "artifact not produced"} for i in items},
                                    "critical_errors": [], "cost_usd": 0})
                    else:
                        text = f"TASK:\n{instruction(case)}\n\nANSWER KEY:\n{answer_key(case)}\n\nRUBRIC (stage {stage}):\n{json.dumps(items, indent=1)}\n\n"
                        content = [{"type": "text", "text": text + "ARTIFACT:\n" + (art[1] if stage == 7 else art)}]
                        if stage == 7:
                            b64 = base64.b64encode(open(art[0], "rb").read()).decode()
                            content.append({"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64}"}})
                        try:
                            out, m, usage, cost = openai(model, [{"role": "system", "content": JUDGE_SYS}, {"role": "user", "content": content}])
                        except Exception as e:
                            print("judge error", case, system, stage, model, str(e)[:300])
                            continue
                        log_cost("judge", case, system, m, cost)
                        j = json.loads(out)
                        rec.update({"produced": True, "ratings": j.get("ratings", {}), "critical_errors": j.get("critical_errors", []),
                                    "cost_usd": round(cost, 5)})
                    rec["points"] = sum(min(2, max(0, int((rec["ratings"].get(i["id"]) or {}).get("rating") or 0))) * i["weight"] / 2 for i in items)
                    rec["max_points"] = sum(i["weight"] for i in items)
                    with open(path, "a") as f:
                        f.write(json.dumps(rec) + "\n")
                    print(f"{case} {system:15s} stage {stage} {model:13s} {rec['points']}/{rec['max_points']}")


# ------------------------------------------------------------------ 6 summary
def summary():
    judg = [json.loads(l) for l in open(os.path.join(OUT, "judgments.jsonl"))]
    costs = [json.loads(l) for l in open(COST_LOG)]
    rows = []
    for case in EVENT:
        cc = json.load(open(os.path.join(OUT, case, "code_checks.json")))["results"]
        for system in ["reference"] + SYSTEMS:
            c = cc.get(system)
            js = [j for j in judg if j["case"] == case and j["system"] == system]
            st = {}
            for s in (5, 6, 7):
                pts = [j["points"] for j in js if j["stage"] == s]
                mx = next((j["max_points"] for j in js if j["stage"] == s), None)
                prod = any(j.get("produced") for j in js if j["stage"] == s)
                st[s] = f"{sum(pts) / len(pts):.1f}/{mx}" + ("" if prod else " (none)") if pts else "-"
            crit_j = sorted({e for j in js for e in j.get("critical_errors") or []})
            cost = sum(x["cost_usd"] for x in costs if x["case"] == case and x["system"] == system)
            rows.append((case, system, f"{c['passed']}/{c['total']}" if c else "-",
                         ", ".join(c["critical_failures"]) if c else "-", st[5], st[6], st[7], str(len(crit_j)), f"${cost:.3f}"))
    t = ["| Case | System | Code checks passed | Critical code-check failures | Stage 5 (G5) | Stage 6 (V6) | Stage 7 (V7) | Judge-flagged critical errors | Cost |",
         "|---|---|---|---|---|---|---|---|---|"]
    t += ["| " + " | ".join(r) + " |" for r in rows]
    by_step = {}
    for x in costs:
        by_step[x["step"]] = by_step.get(x["step"], 0) + x["cost_usd"]
    write(os.path.join(OUT, "results_table.md"), "\n".join(t) + "\n\nCost by step: " +
          ", ".join(f"{k} ${v:.3f}" for k, v in by_step.items()) + f"; total ${sum(by_step.values()):.3f}\n")
    print("\n".join(t))
    print(by_step, sum(by_step.values()))


GROUPS = {"FLAI (gpt-5.5 answer)": ["flai_v2_gpt55", "flai_v2_gpt55_r2", "flai_v2_gpt55_r3"],
          "GPT-5.5 + evidence packet": ["baseline_gpt55", "baseline_gpt55_r2", "baseline_gpt55_r3"],
          "GPT-5.5 + FLAI's retrieved data": ["baseline_flaictx", "baseline_flaictx_r2", "baseline_flaictx_r3"],
          "GPT-5.5, question only": ["baseline_qonly", "baseline_qonly_r2", "baseline_qonly_r3"]}


def repeats():
    """Mean and range over the 3 runs per system: code checks of stages 1, 3, 4 (stage 2 source IDs left out),
    critical failures among them, and the stage 5 story score (mean of the 2 judges, summed over the 3 cases)."""
    judg = [json.loads(l) for l in open(os.path.join(OUT, "judgments.jsonl"))]
    costs = [json.loads(l) for l in open(COST_LOG)]
    cc = {c: json.load(open(os.path.join(OUT, c, "code_checks.json")))["results"] for c in EVENT}
    fmt = lambda v, p=0: f"{sum(v) / len(v):.{p}f} ({min(v):.{p}f}-{max(v):.{p}f})"
    lines = ["| System | Checks passed /113 | Critical fails | Story /60 | " + " | ".join(f"{c} checks" for c in EVENT) + " | Cost (3 runs) |",
             "|---|---|---|---|" + "---|" * len(EVENT) + "---|"]
    for label, runs in GROUPS.items():
        tot, crit, story, per = [], [], [], {c: [] for c in EVENT}
        for r in runs:
            t = k = g = 0
            for c in EVENT:
                ch = [x for x in cc[c][r]["checks"] if x["stage"] != 2]
                p = sum(x["pass"] for x in ch)
                per[c].append(p)
                t += p
                k += sum(1 for x in ch if x["critical"] and not x["pass"])
                pts = [j["points"] for j in judg if j["case"] == c and j["system"] == r and j["stage"] == 5]
                g += sum(pts) / len(pts)
            tot.append(t), crit.append(k), story.append(g)
        cost = sum(x["cost_usd"] for x in costs if x["system"] in runs)
        lines.append(f"| {label} | {fmt(tot)} | {fmt(crit, 1)} | {fmt(story)} | " +
                     " | ".join(fmt(per[c]) for c in EVENT) + f" | ${cost:.2f} |")
    out = "\n".join(lines)
    write(os.path.join(OUT, "repeats_table.md"), out + "\n\nMean (min-max) over 3 runs. Total spend $%.2f.\n" % sum(x["cost_usd"] for x in costs))
    print(out)


if __name__ == "__main__":
    {"flai": flai, "riskscribe": riskscribe, "baseline": baseline, "adapt": adapt, "verify": verify,
     "judge": judge, "summary": summary, "repeats": repeats}[sys.argv[1]]()
