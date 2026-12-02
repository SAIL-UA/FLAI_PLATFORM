"""Stages 6-7 for FLAI -> RiskScribe: judge the infographics RiskScribe rendered from FLAI's saved gpt-5.5 answers
(run 1, cases 2-4) with the same two judges, prompt and V6/V7 rubrics as the appendix (final_eval.appendix), then
compare with the reference and the packet models.

    python3 scripts/flai_riskscribe_appendix.py

Artifacts: results/final/riskscribe_bridge/<case>/flai_riskscribe__gpt-5.5__r1/ (made by FLAI_PLATFORM
riskscribe_bridge/flai_answer_mode.py + to_contract.py). Judge calls are logged to results/final/costs.jsonl.
"""
import base64, csv, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import final_eval as fe  # noqa: E402
sc = fe.sc

NAME = "flai_riskscribe__gpt-5.5__r1"
BASE = os.path.join(fe.FIN, "riskscribe_bridge")
OUT = os.path.join(fe.FIN, "appendix_judgments_flai_riskscribe.jsonl")


def judge():
    seen = {(j["case"], j["stage"], j["judge"]) for j in map(json.loads, open(OUT))} if os.path.exists(OUT) else set()
    for case in fe.CASES:
        d = os.path.join(BASE, case, NAME)
        rd = lambda f: open(os.path.join(d, f)).read() if os.path.exists(os.path.join(d, f)) else ""
        for stage in (6, 7):
            items = sc.rubric(case, stage)
            art = (f"visual_plan.json:\n{rd('visual_plan.json')}\n\nclaims.json:\n{rd('claims.json')}" if stage == 6 else
                   f"alt_text.txt:\n{rd('alt_text.txt')}\n\nstory.md:\n{rd('story.md')}")
            for model in fe.JUDGES:
                if (case, stage, model) in seen:
                    continue
                content = [{"type": "text", "text": f"TASK:\n{sc.instruction(case)}\n\nANSWER KEY:\n{sc.answer_key(case)}\n\n"
                            f"RUBRIC (stage {stage}):\n{json.dumps(items, indent=1)}\n\nARTIFACT:\n{art}"}]
                if stage == 7:
                    content.append({"type": "image_url", "image_url": {"url": "data:image/png;base64," + base64.b64encode(open(os.path.join(d, "infographic.png"), "rb").read()).decode()}})
                out, served, usage = fe.call(model, [{"role": "system", "content": sc.JUDGE_SYS}, {"role": "user", "content": content}])
                fe.log("appendix_judge_flai_riskscribe", case, NAME, model, usage["prompt_tokens"], usage["completion_tokens"])
                j = json.loads(out)
                ratings = {i["id"]: min(2, max(0, int(((j.get("ratings") or {}).get(i["id"]) or {}).get("rating") or 0))) for i in items}
                rec = {"case": case, "system": NAME, "stage": stage, "judge": model, "produced": True, "ratings": ratings,
                       "rationales": {k: (v or {}).get("rationale") for k, v in (j.get("ratings") or {}).items()},
                       "critical_errors": j.get("critical_errors") or [],
                       "points": sum(ratings[i["id"]] * i["weight"] / 2 for i in items)}
                with open(OUT, "a") as f:
                    f.write(json.dumps(rec) + "\n")
                print(case, stage, model, rec["points"], rec["critical_errors"][:2], flush=True)


def table():
    J = [json.loads(l) for l in open(OUT)]
    row = {"system": "FLAI (gpt-5.5) answer -> RiskScribe"}
    for st in (6, 7):
        v = [j["points"] for j in J if j["stage"] == st]
        row[f"stage{st}_of_15_mean_over_cases"] = round(sum(v) / len(v), 1) if v else None
        row[f"stage{st}_produced"] = f"{len({j['case'] for j in J if j['stage'] == st})}/3"
    rows = list(csv.DictReader(open(os.path.join(fe.FIN, "table_appendix_infographics.csv"))))
    rows = [r for r in rows if r["system"] != row["system"]] + [row]
    with open(os.path.join(fe.FIN, "table_appendix_infographics.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(r)
    per = {}
    for j in J:
        per.setdefault((j["case"], j["stage"]), []).append(j["points"])
    print({f"{c} s{s}": round(sum(v) / len(v), 1) for (c, s), v in sorted(per.items())})
    print("spend on this step: $%.3f" % sum(json.loads(l)["cost_usd"] for l in open(fe.COSTS) if json.loads(l)["step"] == "appendix_judge_flai_riskscribe"))


if __name__ == "__main__":
    judge()
    table()
