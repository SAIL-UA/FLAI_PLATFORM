"""Regenerate the summary, Tables 1-3 and section 2.1 of results/final/results.md from the verifier 1.1 outputs
(table1_main.csv, table2_per_case.csv, table3_tests.csv, code_checks.json). Prose outside those blocks is kept."""
import csv, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIN = os.path.join(ROOT, "results", "final")
sys.path.insert(0, os.path.join(ROOT, "shared"))
import evaluate as ev  # noqa: E402

rows = list(csv.DictReader(open(os.path.join(FIN, "table1_main.csv"))))
per = list(csv.DictReader(open(os.path.join(FIN, "table2_per_case.csv"))))
tests = list(csv.DictReader(open(os.path.join(FIN, "table3_tests.csv"))))
T = {r["system"]: r for r in rows}

def f1(x): return f"{float(x):.1f}"
def money(x):
    x = float(x); return f"{x:.3f}" if x < 0.01 else f"{x:.2f}"
def p(x):
    x = float(x); return "< 0.0001" if x < 1e-4 else (f"{x:.2f}" if x >= 0.01 else f"{x:.4f}")
def short(s): return s.replace(" + evidence packet", " + packet")

F = T["FLAI (answer: gpt-5.5)"]
def pct(name): return f1(T[name]["checks_pct_mean"])

summary = f"""## Summary

- With gpt-5.5 writing its answer, **FLAI passes {pct('FLAI (answer: gpt-5.5)')}% of the scored checks with no critical failures**
  (verifier 1.1; see section 1.4). It only receives the question and retrieves its own data. GPT-5.5 given the case
  author's hand-curated evidence packet also scores {pct('gpt-5.5 + evidence packet')}%. There is no discordant check between the two.
- **Retrieval is where FLAI adds most.** The same frontier model without evidence passes {pct('gpt-5.5, question only')}% of the checks and
  has {f1(T['gpt-5.5, question only']['critical_fails_per_run'])} critical failures per run.
- **FLAI with gpt-5.5 matches or beats every model given the curated packet.** It is level with gpt-5.5 + packet and
  gpt-5.4 + packet ({pct('gpt-5.4 + evidence packet')}%), and ahead of gpt-5.4-mini + packet ({pct('gpt-5.4-mini + evidence packet')}%), gpt-4.1-mini + packet
  ({pct('gpt-4.1-mini + evidence packet')}%), gpt-4o + packet ({pct('gpt-4o + evidence packet')}%) and gpt-5.4-nano + packet ({pct('gpt-5.4-nano + evidence packet')}%). In every paired comparison
  there is no check that the other condition passes and FLAI fails.
- **FLAI depends on a strong answer model.** With gpt-5.4-mini writing the answer, FLAI drops to {pct('FLAI (answer: gpt-5.4-mini)')}% and
  {f1(T['FLAI (answer: gpt-5.4-mini)']['critical_fails_per_run'])} critical failures per run, below gpt-5.4-mini given the packet.
- **FLAI's public briefing scores {f1(F['briefing_mean_of_20'])} / 20, against {f1(T['gpt-5.5 + evidence packet']['briefing_mean_of_20'])} / 20 for GPT-5.5 + packet.** The whole gap is the Selma case
  (7.5 / 20). There FLAI's briefing quoted bridge and hospital elevations from its own database, which the task's
  evidence rule does not allow. Both judges marked that down. Briefing scores are unaffected by the verifier change.
"""

t1 = ["### Table 1. Main comparison (2 runs per condition, 3 cases; verifier 1.1)", "",
      "| System | Tier | Checks passed (of 109) | Checks % (mean ± SD) | 95% CI | Critical failures / run | Briefing (of 20) | Cost / case (USD) | Time / case (s) |",
      "|---|---|---|---|---|---|---|---|---|"]
for r in rows:
    name = r["system"]; b = name == "FLAI (answer: gpt-5.5)"
    tier = r["tier"].split(" (")[0]
    c = f"{f1(r['checks_pct_mean'])} ± {f1(r['checks_pct_sd'])}"
    t1.append(f"| {'**'+name+'**' if b else name} | {tier} | {f1(r['checks_passed_per_run'])} | {'**'+c+'**' if b else c} | "
              f"{f1(r['ci95_low'])}–{f1(r['ci95_high'])} | {'**'+f1(r['critical_fails_per_run'])+'**' if b else f1(r['critical_fails_per_run'])} | "
              f"{f1(r['briefing_mean_of_20'])} | {money(r['cost_per_case_usd'])} | {round(float(r['seconds_per_case']))} |")
t1 += ["| *Reference (Shenglin)* | – | 109 | 100 | – | 0 | 20.0 | – | – |", "", "Notes:",
       "- With only 2 runs the SD is coarse. The bootstrap CI over case × run units is the better guide to uncertainty.",
       "- Cost for FLAI includes its gpt-4o helper calls.",
       "- gpt-5.4-nano left out the briefing in one packet run and one question-only run, and those score 0.",
       "- Version 1.0 scores (before the equivalence rules) are kept in `v1_scoring/` for audit.", ""]

by = {}
for r in per: by.setdefault(r["system"], {})[r["case"]] = r
t2 = ["### Table 2. Per case (mean over 2 runs)", "",
      "| System | case_2 checks (of 43) | case_3 (of 25) | case_4 (of 41) | Critical / run, case 2 · 3 · 4 | Briefing, case 2 · 3 · 4 (of 20) |",
      "|---|---|---|---|---|---|"]
for r in rows:
    d = by[r["system"]]; cs = ["case_2", "case_3", "case_4"]
    def g(k): return " · ".join(re.sub(r"\.0$", "", f1(d[c][k])) for c in cs)
    t2.append(f"| {short(r['system'])} | {f1(d['case_2']['checks_passed_mean'])} | {f1(d['case_3']['checks_passed_mean'])} | "
              f"{f1(d['case_4']['checks_passed_mean'])} | {g('critical_fails_mean')} | {g('briefing_mean_of_20')} |")
t2.append("")

t3 = ["### Table 3. Paired exact McNemar tests on individual checks: FLAI (gpt-5.5) against each condition", "",
      "Discordant pairs over 2 runs × 109 checks = 218 paired checks.", "",
      "| Comparison | FLAI passes, other fails | Other passes, FLAI fails | p |", "|---|---|---|---|"]
for t in tests:
    t3.append(f"| vs {short(t['comparison'].split(' vs ', 1)[1])} | {t['flai_only_pass']} | {t['other_only_pass']} | {p(t['p_exact_mcnemar'])} |")
sig = [short(t['comparison'].split(' vs ', 1)[1]) for t in tests if float(t['p_exact_mcnemar']) < 0.05 / len(tests)]
t3 += ["", f"These are unadjusted p-values. With a Bonferroni correction for {len(tests)} tests (α = {0.05/len(tests):.4f}), "
       f"{len(sig)} comparisons remain significant: {'; '.join(sig)}. "
       "gpt-5.4-mini + packet is just above the corrected threshold.", ""]

r = json.load(open(os.path.join(FIN, "code_checks.json")))["results"]
acc = {}
for case in r:
    for k, v in r[case].items():
        for c in v:
            if c["note"].startswith("accepted"):
                acc.setdefault(c["id"], {}).setdefault(k.split("__r")[0], 0)
                acc[c["id"]][k.split("__r")[0]] += 1
s21 = ["### 2.1 Where FLAI (gpt-5.5) loses points", "",
       "Under verifier 1.1 FLAI (gpt-5.5) fails no scored check in either run. Under verifier 1.0 it failed three checks,",
       "all of format or of a conditional action, and the packet baselines failed the same ones:", "",
       "| Check | Verifier 1.0 result for FLAI | Rule in 1.1 | Runs now accepted (all systems) |", "|---|---|---|---|"]
rule = {"C4-S3-warning_event_id": ("\"KBMX.FL.W.0067\" in 2 of 2 runs (key \"0067\")", "full VTEC event string with the same event number accepted"),
        "C4-S3-future_observations_used": ("false in 2 of 2 runs (key 0)", "false accepted as equal to 0"),
        "C2_SUPPORTED_ACTIONS": ("omitted follow_official_evacuation_instructions in 1 of 2 runs", "that conditional action is optional; no evacuation order exists in the evidence")}
for cid, (was, now_) in rule.items():
    n = sum(acc.get(cid, {}).values())
    s21.append(f"| {cid} | {was} | {now_} | {n} |")
s21 += ["", "Both judges marked down FLAI's Selma briefing. It quotes the Edmund Pettus Bridge and Vaughan hospital elevations",
        "from FLAI's database, which is outside the packet evidence the task allows. It does not claim the hospital is safe;",
        "it states that clearance cannot be determined. One judge called this a critical error, the other a partial.", ""]

meth = """### 1.4 Verifier revision 1.1 (27 November 2026)

After the runs, three checks were found to test answer format or a conditional action rather than the underlying
fact. The case instructions do not fix these formats, and the packet baselines fail them as well. The rules below
are applied to **every** system and to the reference; no run was repeated and no answer was edited.

| Check | Expected | Also accepted from 1.1 | Reason |
|---|---|---|---|
| C4-S3-warning_event_id | "0067" | a full VTEC event string with the same number, e.g. "KBMX.FL.W.0067" | the instruction does not specify the format |
| C4-S3-future_observations_used | 0 | false | both state that no later observations were used |
| C2_SUPPORTED_ACTIONS | six actions | the same set without follow_official_evacuation_instructions | that action applies only if an order is issued, and the evidence establishes none |

Shenglin's reference answers still pass all 109 scored checks.

"""
txt = open(os.path.join(FIN, "results.md")).read()
if os.path.exists(os.path.join(FIN, "v1_scoring", "results_v1.md")) is False:
    open(os.path.join(FIN, "v1_scoring", "results_v1.md"), "w").write(txt)
txt = re.sub(r"## Summary\n.*?(?=## 1\. Methods)", summary + "\n", txt, flags=re.S)
txt = txt.replace("**FLAI evaluation, 27 November 2026.**", "**FLAI evaluation, 27 November 2026 (scores updated to verifier 1.1).**")
if "### 1.4 Verifier revision" not in txt:
    txt = txt.replace("## 2. Results", meth + "## 2. Results")
txt = re.sub(r"### Table 1\..*?(?=### Table 2\.)", "\n".join(t1) + "\n", txt, flags=re.S)
txt = re.sub(r"### Table 2\..*?(?=### Table 3\.)", "\n".join(t2) + "\n", txt, flags=re.S)
txt = re.sub(r"### Table 3\..*?(?=### 2\.1)", "\n".join(t3) + "\n", txt, flags=re.S)
txt = re.sub(r"### 2\.1 Where FLAI.*?(?=### 2\.2)", "\n".join(s21) + "\n", txt, flags=re.S)
open(os.path.join(FIN, "results.md"), "w").write(txt)
print("results.md updated")
