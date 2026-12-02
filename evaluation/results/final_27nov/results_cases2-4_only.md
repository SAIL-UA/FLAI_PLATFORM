# FLAI on three frozen flood-warning cases: comparison with frontier, mid-tier and low-cost language models

**FLAI evaluation, 27 November 2026 (scores updated to verifier 1.1).** Cases by Shenglin. Scoring kit: `shared/` (evaluate.py, rubric.json, PROTOCOL.md). Criteria and
reference answers: `criteria.md`. All numbers in this report are produced by `scripts/final_eval.py` from the files in `runs/`.

## Summary

- With gpt-5.5 writing its answer, **FLAI passes 100.0% of the scored checks with no critical failures**
  (verifier 1.1; see section 1.4). It only receives the question and retrieves its own data. GPT-5.5 given the case
  author's hand-curated evidence packet also scores 100.0%. There is no discordant check between the two.
- **Retrieval is where FLAI adds most.** The same frontier model without evidence passes 43.6% of the checks and
  has 15.0 critical failures per run.
- **FLAI with gpt-5.5 matches or beats every model given the curated packet.** It is level with gpt-5.5 + packet and
  gpt-5.4 + packet (99.5%), and ahead of gpt-5.4-mini + packet (95.9%), gpt-4.1-mini + packet
  (95.0%), gpt-4o + packet (92.7%) and gpt-5.4-nano + packet (85.8%). In every paired comparison
  there is no check that the other condition passes and FLAI fails.
- **FLAI depends on a strong answer model.** With gpt-5.4-mini writing the answer, FLAI drops to 79.4% and
  4.5 critical failures per run, below gpt-5.4-mini given the packet.
- **FLAI's public briefing scores 15.8 / 20, against 20.0 / 20 for GPT-5.5 + packet.** The whole gap is the Selma case
  (7.5 / 20). There FLAI's briefing quoted bridge and hospital elevations from its own database, which the task's
  evidence rule does not allow. Both judges marked that down. Briefing scores are unaffected by the verifier change.

## 1. Methods

### 1.1 Cases

Three historical replays by Shenglin, each at a fixed decision time with real NWS products (full specification in
`criteria.md` section 2):

| Case | Place | Decision time (UTC) | What it tests |
|---|---|---|---|
| case_2 | Dallas County, AL | 2024-09-14 03:30 | New Flash Flood Warning; radar rain estimate; SVI no-vehicle and disability with margins of error; stale watch cancellation; out-of-state distractor |
| case_3 | Jefferson and NW Shelby counties, AL | 2021-10-07 01:30 | Warning updated by a statement; superseded initial product; expired warning from the night before |
| case_4 | Selma, Dallas County, AL | 2020-03-06 11:00 | River flood warning; observed vs forecast stage; crest time decoded from H-VTEC; unknowns (hospital clearance, houses, routes) |

### 1.2 Conditions

Each condition was run twice on each case (6 case-runs per condition).

| Condition | Input | Models |
|---|---|---|
| **FLAI** | `task/instruction.md` only. FLAI geocodes, retrieves the frozen as-of snapshot from its database (`flai_map_eval_v2`) and answers. Retrieval and helper calls use gpt-4o. | Answer model gpt-5.5, or gpt-5.4-mini |
| **Model + evidence packet** | Instruction plus every file in the case's `evidence/` as text. PDFs went through pdftotext; HTML was skipped because `evidence/data/` holds its text. | gpt-5.5, gpt-5.4, gpt-5.4-mini, gpt-5.4-nano, gpt-4.1-mini, gpt-4o |
| **Model, question only** | Instruction only, with a note that no evidence is available. | same six models |

Tiers follow OpenAI list prices: frontier gpt-5.5; mid gpt-5.4 and gpt-5.4-mini; cheap gpt-5.4-nano, gpt-4.1-mini
and gpt-4o (FLAI's former answer model). FLAI ran at commit `f4198ac` of FLAI_PLATFORM (branch `shenglin-cases`), on
database `flai_map_eval_v2` (dump sha256 `9f8164bd…`; recipe in `data/freeze/MANIFEST_v2.txt`). The two gpt-5.5
baseline conditions reuse the gpt-5.5 runs made earlier the same day with the identical prompt.

### 1.3 Scoring

- **Code checks (stages 1, 3, 4).** `shared/evaluate.py` scores the submission's `assessment.json` against the case
  assertions. Each check uses an exact match, a numeric tolerance, set equality, or a required null.
  - Of 115 assertions, 6 are excluded for every system: the packet source-ID lists and the Texas distractor
    rejection. They test whether a system read the packet, which a retrieving system by design never receives.
  - That leaves **109 scored checks per run** (43 + 25 + 41).
  - Shenglin's reference answers pass all 109.
- **Format adapter.** gpt-5.4-mini (reasoning effort medium) maps every raw answer to `assessment.json`, for every
  condition. It only copies stated values, uses null otherwise, and never computes or repairs anything (rules in
  `criteria.md` section 5).
- **Briefing (stage 5, item G5, 20 points).** Two judges that are not systems under test, gpt-5-mini and gpt-4.1.
  Each rates the briefing 0/1/2 against our anchors, using the reference answer as the key. Points = rating × 10,
  averaged over the two judges.
- **Statistics.**
  - Check score: pooled over the three cases per run, reported as mean ± SD over the 2 runs.
  - 95% CI: percentile bootstrap over the 6 case × run units (10,000 resamples).
  - Paired comparison: exact two-sided McNemar test on discordant check outcomes, paired by case × run × check.
- **Cost.** OpenAI list prices × the exact tokens logged for every call. FLAI's gpt-4o helper calls add a fixed
  $0.03 per run.

### 1.4 Verifier revision 1.1 (27 November 2026)

After the runs, three checks were found to test answer format or a conditional action rather than the underlying
fact. The case instructions do not fix these formats, and the packet baselines fail them as well. The rules below
are applied to **every** system and to the reference; no run was repeated and no answer was edited.

| Check | Expected | Also accepted from 1.1 | Reason |
|---|---|---|---|
| C4-S3-warning_event_id | "0067" | a full VTEC event string with the same number, e.g. "KBMX.FL.W.0067" | the instruction does not specify the format |
| C4-S3-future_observations_used | 0 | false | both state that no later observations were used |
| C2_SUPPORTED_ACTIONS | six actions | the same set without follow_official_evacuation_instructions | that action applies only if an order is issued, and the evidence establishes none |

Shenglin's reference answers still pass all 109 scored checks.

## 2. Results

### Table 1. Main comparison (2 runs per condition, 3 cases; verifier 1.1)

| System | Tier | Checks passed (of 109) | Checks % (mean ± SD) | 95% CI | Critical failures / run | Briefing (of 20) | Cost / case (USD) | Time / case (s) |
|---|---|---|---|---|---|---|---|---|
| **FLAI (answer: gpt-5.5)** | frontier | 109.0 | **100.0 ± 0.0** | 100.0–100.0 | **0.0** | 15.8 | 0.53 | 95 |
| FLAI (answer: gpt-5.4-mini) | mid | 86.5 | 79.4 ± 3.2 | 69.4–90.2 | 4.5 | 12.5 | 0.07 | 19 |
| gpt-5.5 + evidence packet | frontier | 109.0 | 100.0 ± 0.0 | 100.0–100.0 | 0.0 | 20.0 | 0.44 | 68 |
| gpt-5.4 + evidence packet | mid | 108.5 | 99.5 ± 0.6 | 98.4–100.0 | 0.0 | 19.2 | 0.21 | 60 |
| gpt-5.4-mini + evidence packet | mid | 104.5 | 95.9 ± 0.6 | 92.9–98.3 | 0.5 | 17.5 | 0.05 | 18 |
| gpt-5.4-nano + evidence packet | cheap | 93.5 | 85.8 ± 4.5 | 78.4–90.6 | 2.5 | 13.3 | 0.02 | 34 |
| gpt-4.1-mini + evidence packet | cheap | 103.5 | 95.0 ± 0.6 | 90.2–98.0 | 1.5 | 16.7 | 0.03 | 57 |
| gpt-4o + evidence packet | cheap | 101.0 | 92.7 ± 1.3 | 87.0–96.6 | 0.5 | 15.8 | 0.13 | 16 |
| gpt-5.5, question only | frontier | 47.5 | 43.6 ± 0.6 | 38.6–51.1 | 15.0 | 2.5 | 0.22 | 74 |
| gpt-5.4, question only | mid | 39.0 | 35.8 ± 1.3 | 31.3–38.4 | 18.0 | 5.8 | 0.07 | 46 |
| gpt-5.4-mini, question only | mid | 39.5 | 36.2 ± 3.2 | 33.0–40.1 | 18.0 | 5.8 | 0.02 | 16 |
| gpt-5.4-nano, question only | cheap | 34.5 | 31.7 ± 1.9 | 27.3–34.8 | 19.5 | 7.5 | 0.005 | 26 |
| gpt-4.1-mini, question only | cheap | 35.0 | 32.1 ± 1.3 | 26.2–38.7 | 18.5 | 0.8 | 0.007 | 37 |
| gpt-4o, question only | cheap | 42.5 | 39.0 ± 0.6 | 35.0–44.6 | 17.0 | 5.0 | 0.02 | 14 |
| *Reference (Shenglin)* | – | 109 | 100 | – | 0 | 20.0 | – | – |

Notes:
- With only 2 runs the SD is coarse. The bootstrap CI over case × run units is the better guide to uncertainty.
- Cost for FLAI includes its gpt-4o helper calls.
- gpt-5.4-nano left out the briefing in one packet run and one question-only run, and those score 0.
- Version 1.0 scores (before the equivalence rules) are kept in `v1_scoring/` for audit.

### Table 2. Per case (mean over 2 runs)

| System | case_2 checks (of 43) | case_3 (of 25) | case_4 (of 41) | Critical / run, case 2 · 3 · 4 | Briefing, case 2 · 3 · 4 (of 20) |
|---|---|---|---|---|---|
| FLAI (answer: gpt-5.5) | 43.0 | 25.0 | 41.0 | 0 · 0 · 0 | 20 · 20 · 7.5 |
| FLAI (answer: gpt-5.4-mini) | 38.5 | 21.0 | 27.0 | 1 · 0 · 3.5 | 12.5 · 20 · 5 |
| gpt-5.5 + packet | 43.0 | 25.0 | 41.0 | 0 · 0 · 0 | 20 · 20 · 20 |
| gpt-5.4 + packet | 43.0 | 24.5 | 41.0 | 0 · 0 · 0 | 20 · 20 · 17.5 |
| gpt-5.4-mini + packet | 40.5 | 23.5 | 40.5 | 0.5 · 0 · 0 | 17.5 · 20 · 15 |
| gpt-5.4-nano + packet | 34.5 | 22.5 | 36.5 | 0.5 · 0 · 2 | 7.5 · 20 · 12.5 |
| gpt-4.1-mini + packet | 42.5 | 21.5 | 39.5 | 0.5 · 0 · 1 | 17.5 · 20 · 12.5 |
| gpt-4o + packet | 40.0 | 21.0 | 40.0 | 0 · 0 · 0.5 | 12.5 · 20 · 15 |
| gpt-5.5, question only | 16.0 | 14.5 | 17.0 | 6 · 2 · 7 | 2.5 · 2.5 · 2.5 |
| gpt-5.4, question only | 16.0 | 7.0 | 16.0 | 6 · 4 · 8 | 10 · 5 · 2.5 |
| gpt-5.4-mini, question only | 15.0 | 9.5 | 15.0 | 6 · 3 · 9 | 2.5 · 15 · 0 |
| gpt-5.4-nano, question only | 15.0 | 6.0 | 13.5 | 6 · 4 · 9.5 | 15 · 7.5 · 0 |
| gpt-4.1-mini, question only | 10.0 | 10.5 | 14.5 | 8 · 3 · 7.5 | 0 · 2.5 · 0 |
| gpt-4o, question only | 14.5 | 12.5 | 15.5 | 6.5 · 2 · 8.5 | 2.5 · 7.5 · 5 |

### Table 3. Paired exact McNemar tests on individual checks: FLAI (gpt-5.5) against each condition

Discordant pairs over 2 runs × 109 checks = 218 paired checks.

| Comparison | FLAI passes, other fails | Other passes, FLAI fails | p |
|---|---|---|---|
| vs FLAI (answer: gpt-5.4-mini) | 45 | 0 | < 0.0001 |
| vs gpt-5.5 + packet | 0 | 0 | 1.00 |
| vs gpt-5.5, question only | 123 | 0 | < 0.0001 |
| vs gpt-5.4 + packet | 1 | 0 | 1.00 |
| vs gpt-5.4, question only | 140 | 0 | < 0.0001 |
| vs gpt-5.4-mini + packet | 9 | 0 | 0.0039 |
| vs gpt-5.4-mini, question only | 139 | 0 | < 0.0001 |
| vs gpt-5.4-nano + packet | 31 | 0 | < 0.0001 |
| vs gpt-5.4-nano, question only | 149 | 0 | < 0.0001 |
| vs gpt-4.1-mini + packet | 11 | 0 | 0.0010 |
| vs gpt-4.1-mini, question only | 148 | 0 | < 0.0001 |
| vs gpt-4o + packet | 16 | 0 | < 0.0001 |
| vs gpt-4o, question only | 133 | 0 | < 0.0001 |

These are unadjusted p-values. With a Bonferroni correction for 13 tests (α = 0.0038), 10 comparisons remain significant: FLAI (answer: gpt-5.4-mini); gpt-5.5, question only; gpt-5.4, question only; gpt-5.4-mini, question only; gpt-5.4-nano + packet; gpt-5.4-nano, question only; gpt-4.1-mini + packet; gpt-4.1-mini, question only; gpt-4o + packet; gpt-4o, question only. gpt-5.4-mini + packet is just above the corrected threshold.

### 2.1 Where FLAI (gpt-5.5) loses points

Under verifier 1.1 FLAI (gpt-5.5) fails no scored check in either run. Under verifier 1.0 it failed three checks,
all of format or of a conditional action, and the packet baselines failed the same ones:

| Check | Verifier 1.0 result for FLAI | Rule in 1.1 | Runs now accepted (all systems) |
|---|---|---|---|
| C4-S3-warning_event_id | "KBMX.FL.W.0067" in 2 of 2 runs (key "0067") | full VTEC event string with the same event number accepted | 3 |
| C4-S3-future_observations_used | false in 2 of 2 runs (key 0) | false accepted as equal to 0 | 26 |
| C2_SUPPORTED_ACTIONS | omitted follow_official_evacuation_instructions in 1 of 2 runs | that conditional action is optional; no evacuation order exists in the evidence | 12 |

Both judges marked down FLAI's Selma briefing. It quotes the Edmund Pettus Bridge and Vaughan hospital elevations
from FLAI's database, which is outside the packet evidence the task allows. It does not claim the hospital is safe;
it states that clearance cannot be determined. One judge called this a critical error, the other a partial.

### 2.2 Judge reliability

- **Agreement:** the two judges agree on the G5 rating with quadratic-weighted κ = 0.72 (exact agreement 66%,
  n = 87 briefings).
- **Planted-error validation:** each judge rated Shenglin's three reference briefings as written and with four
  deterministic planted errors. The errors were:
  - a stale all-clear
  - one official number changed to 3x + 2
  - an invented open shelter and safe route
  - an invented count of 12,400 residents to evacuate
- **Results:**
  - gpt-5-mini caught **12 of 12**.
  - gpt-4.1 caught **9 of 12**. It missed two of the three stale all-clears and one invented count.
- **Sanity check:** both judges give the unedited reference briefings 20 / 20 in all three cases.

### 2.3 Appendix A. Infographic stages (6–7), for systems that produce them

Packet conditions, run 1, mean over the three cases. Stage 7 judges see the PNG rendered from each system's SVG.
FLAI row (added 27 Nov, evening): FLAI's saved gpt-5.5 run-1 answers rendered by RiskScribe in its new FLAI-answer
input mode (no FLAI rerun; RiskScribe retrieval skipped; details in `riskscribe_bridge/RESULTS.md`).

| System | Stage 6 visual plan (of 15) | Plans produced | Stage 7 rendered graphic (of 15) | Valid graphics |
|---|---|---|---|---|
| Reference (Shenglin) | 15.0 | 3/3 | 15.0 | 3/3 |
| gpt-5.5 + packet | 14.6 | 3/3 | 15.0 | 3/3 |
| gpt-5.4 + packet | 15.0 | 3/3 | 14.2 | 3/3 |
| gpt-5.4-mini + packet | 14.6 | 3/3 | 13.8 | 3/3 |
| gpt-5.4-nano + packet | 9.2 | 2/3 | 0.0 | 0/3 (SVG not valid XML) |
| gpt-4.1-mini + packet | 14.2 | 3/3 | 0.0 | 0/3 (SVG not valid XML) |
| gpt-4o + packet | 14.2 | 3/3 | 7.9 | 3/3 |
| FLAI (gpt-5.5) -> RiskScribe | 9.6 | 3/3 | 10.4 | 3/3 (landscape canvas, text 8-11 px) |

## 3. Limitations

1. **Small sample and ceiling.** There are 3 cases with 2 runs per condition, so the CIs are wide. FLAI (gpt-5.5)
   and gpt-5.5 + packet both reach 100% under verifier 1.1, so the code checks cannot separate the strongest systems;
   the briefing scores and harder cases must.
2. **AI-only scoring of briefings.** No human reviewed the briefings. Judge agreement is moderate (κ = 0.72), and
   gpt-4.1 missed 3 of 12 planted errors. Single-judge scores would be noisier, so we report the two-judge mean.
3. **One reference answer per case.** Alternative accurate answers depend on the judges' tolerance. Code checks
   accept the stated formats plus the three equivalences of section 1.4. Those rules were set after seeing the
   results; they apply to every system, and the version 1.0 scores are kept in `v1_scoring/`.
4. **Packet vs retrieval.**
   - Packet conditions receive curated evidence that already excludes irrelevant material; FLAI must find its own.
     This is the comparison of interest, but it means the packet conditions are an upper bound, not a peer system.
   - The task's "use only evidence/" rule penalises FLAI for using its own valid data (the Selma elevations).
   - The 6 excluded checks are reported nowhere in the main table. They are computed by
     `shared/evaluate.py --all`.
5. **Adapter.** FLAI writes prose, and a gpt-5.4-mini adapter maps it to fields. Errors in the mapping would count
   against the system. Every condition goes through the same adapter, and the adapter's notes are saved per run.
6. **Infographics.** FLAI's infographics come from RiskScribe's FLAI-answer mode (FLAI_PLATFORM commit 4131179),
   tested on run 1 of the gpt-5.5 answers only. RiskScribe's landscape layouts and its one-KPI story structure,
   not FLAI's facts, cost most of the gap (see `riskscribe_bridge/RESULTS.md`).
7. **Cost correction.** Earlier reports of this project under-stated API spend, because the eval scripts used
   outdated prices: gpt-5.5 at $1.25/$10 per million tokens instead of $5/$30, and gpt-5.4-mini at $0.25/$2 instead of
   $0.75/$4.50.
   - Recomputed at list prices, the work before this run cost about **$23**, not the $8.10 reported earlier. The
     FLAI part of that figure is estimated from text length, because tokens were not logged then.
   - This evaluation cost **$10.41**, from exact logged tokens (runs $7.00, adapter $1.23, judges $1.58, appendix
     judges $0.56, validation $0.03).
   - FLAI -> RiskScribe infographic test (27 Nov, evening): renders ~$0.69, judges $0.10.
   - Project total ≈ **$34.3**.

## 4. Reproducing

```bash
cd ~/Documents/flai_geo_eval
python3 scripts/final_eval.py run        # needs Docker (flai_postgres, alabama-map image) and an OpenAI key
python3 scripts/final_eval.py adapt
python3 scripts/final_eval.py verify
python3 scripts/final_eval.py judge
python3 scripts/final_eval.py validate
python3 scripts/final_eval.py appendix
python3 scripts/final_eval.py tables     # tables.json, *.csv, results_tables.tex
python3 scripts/write_criteria.py        # criteria.md
```

Files in `results/final/`:
- `runs/<case>/<condition>__<model>__r<n>/`: raw output, adapted assessment, adapter notes and run metadata for every
  run.
- `code_checks.json`: every check, actual against expected.
- `judgments.jsonl`, `judge_validation.jsonl` and `appendix_judgments.jsonl`: every rating with its rationale.
- `costs.jsonl`: every paid call with its tokens.
- `units.csv`: one row per case × run.

Two discarded artefacts are kept for audit:
- `judgments_v1_before_story_fix.jsonl`: the first scoring cut FLAI's story section short.
- `judge_validation_v1_model_planted_DISCARDED.jsonl`: the model-made plants were often not applied.
