# FLAI on eight frozen flood-warning cases: comparison with frontier, mid-tier and low-cost language models

**FLAI evaluation, 27 November 2026 (verifier 1.2).** Cases 2-4 by Shenglin; cases 5-9 by the FLAI team
(`cases_new/`). Scoring kit: `shared/` (evaluate.py, rubric.json, PROTOCOL.md). Criteria and reference answers:
`criteria.md`. Every number is produced by `scripts/final_eval.py` from the files in `runs/`; per-set tables carry the
suffix `_shenglin` (cases 2-4) or `_ours` (cases 5-9), the unsuffixed tables cover all eight cases. The earlier
3-case report is kept as `results_cases2-4_only.md` and as Part A below.

## Summary

- **Across all eight cases, FLAI with gpt-5.5 passes 96.4% of the scored checks (283.5 of 294 per run) with no
  critical failure in any run.** GPT-5.5 given the curated evidence packet passes 99.8%. The same model with the
  question only passes 38.1% with 35.5 critical failures per run.
- **On Shenglin's cases FLAI is level with the packet (100% vs 100%); on our five new cases it is behind
  (94.3% vs 99.7%, McNemar p = 1.1e-5).** The gap is 10.5 checks per run, all non-critical. Most need a detail
  from an *earlier* product of a warning (the original end time, the first issuance's rain or report source, the
  preceding statement's fall-below time), which FLAI's as-of layer does not carry: it keeps only each warning's
  latest product. The rest: SVI age-65 values FLAI's layer lacks, a warning for another county that county-scoped
  retrieval never fetches, and a moderate-flood threshold taken from present-day gauge metadata.
- **The traps the new cases were built for did not catch FLAI**: no downgrade of the Sally Flash Flood Emergency, no
  stale overnight all-clear in Huntsville, no rise or forecast crest on the falling Tombigbee, "no warning in
  effect" in the Tuscaloosa control, national (not Alabama) SVI ranks in Mobile. FLAI's briefings score 20 / 20 on
  all five new cases, level with gpt-5.5 + packet.
- **FLAI with gpt-5.5 still beats or matches the cheap and mid models given the packet over all eight cases**
  (gpt-5.4-nano p < 0.001; gpt-5.4-mini p = 0.048; gpt-4.1-mini p = 0.040; gpt-4o p = 0.39), and is behind gpt-5.4 +
  packet (99.0%, p = 0.006).
- **FLAI still needs a strong answer model**: with gpt-5.4-mini it passes 77.4% with 10.5 critical failures per run.
- **Cost of the new run (cases 5-9, stages 1-5): $19.29** from logged tokens (runs $15.39, adapter $2.11,
  judges $1.79), under the $23 cap. Stages 6-7 and RiskScribe were not run for cases 5-9.

### Table 0. Per-set breakdown (2 runs per condition; checks %, 95% bootstrap CI; critical failures per run; briefing of 20)

| System | Shenglin cases 2-4 (109 checks) | Our cases 5-9 (185 checks) | All 8 cases (294 checks) |
|---|---|---|---|
| **FLAI (answer: gpt-5.5)** | **100.0** (100.0-100.0) · 0.0 · 15.8 | **94.3** (91.9-96.8) · 0.0 · 20.0 | **96.4** (94.2-98.4) · 0.0 · 18.4 |
| FLAI (answer: gpt-5.4-mini) | 79.4 (69.4-90.2) · 4.5 · 12.5 | 76.2 (72.1-81.3) · 6.0 · 14.0 | 77.4 (72.8-82.4) · 10.5 · 13.4 |
| gpt-5.5 + packet | 100.0 (100.0-100.0) · 0.0 · 20.0 | 99.7 (99.2-100.0) · 0.0 · 20.0 | 99.8 (99.5-100.0) · 0.0 · 20.0 |
| gpt-5.4 + packet | 99.5 (98.4-100.0) · 0.0 · 19.2 | 98.6 (97.9-99.4) · 0.5 · 19.0 | 99.0 (98.3-99.6) · 0.5 · 19.1 |
| gpt-5.4-mini + packet | 95.9 (92.9-98.3) · 0.5 · 17.5 | 92.4 (90.2-94.8) · 2.0 · 17.0 | 93.7 (91.7-95.7) · 2.5 · 17.2 |
| gpt-5.4-nano + packet | 85.8 (78.4-90.6) · 2.5 · 13.3 | 89.7 (87.4-91.9) · 3.0 · 16.0 | 88.3 (84.8-90.8) · 5.5 · 15.0 |
| gpt-4.1-mini + packet | 95.0 (90.2-98.0) · 1.5 · 16.7 | 93.0 (89.6-96.2) · 2.0 · 15.0 | 93.7 (91.0-96.2) · 3.5 · 15.6 |
| gpt-4o + packet | 92.7 (87.0-96.6) · 0.5 · 15.8 | 96.8 (95.0-98.4) · 0.5 · 15.0 | 95.2 (92.8-97.2) · 1.0 · 15.3 |
| gpt-5.5, question only | 43.6 (38.6-51.1) · 15.0 · 2.5 | 34.9 (28.4-42.2) · 20.5 · 3.5 | 38.1 (33.0-43.5) · 35.5 · 3.1 |
| gpt-4.1-mini, question only (best cheap QO) | 32.1 (26.2-38.7) · 18.5 · 0.8 | 35.4 (29.5-42.4) · 18.5 · 2.5 | 34.2 (29.8-39.4) · 37.0 · 1.9 |
| *References* | 109/109 · 0 · 20.0 | 185/185 · 0 · 20.0 | 294/294 |

Full tables: `table1_main.csv` (all 8), `table1_main_shenglin.csv`, `table1_main_ours.csv`; per case
`table2_per_case*.csv`; McNemar `table3_tests*.csv`; LaTeX `results_tables*.tex`. Critical failures per run add
across the sets.

## Part B. Our five cases (case_5-9)

### B1. Cases and setup

| Case | Place | Decision time (UTC) | What it tests |
|---|---|---|---|
| case_5 | Gulf Shores and Foley, SE Baldwin County | 2020-09-16 17:00 | Hurricane Sally Flash Flood Emergency (CATASTROPHIC); a newer CONSIDERABLE product for an overlapping warning; an expired emergency; a warning for another part of the county |
| case_6 | Huntsville, Madison County | 2024-05-09 14:30 | Overnight warning cancelled ("no longer a threat"); morning warning extended past its first end time; latest-product values |
| case_7 | Demopolis, Marengo County (Tombigbee, DLDA1) | 2019-03-06 16:00 | River falling after the crest; category change; past H-VTEC crest vs fall-below target; DST in the window |
| case_8 (control) | Tuscaloosa | 2025-04-06 13:45 | Warning cancelled 18 minutes earlier and replaced by an advisory; watch continues; warning in effect for other counties |
| case_9 | Mobile County | 2023-06-19 18:45 | Warning with superseded initial rainfall; SVI 2022 counts, MOEs, 90% intervals, national (not Alabama) percentiles |

Same conditions, models, adapter, verifier and judges as Part A (2 runs each). Differences:
- **FLAI database `flai_map_eval_v3`** = v2 plus the five new as-of events, fetched from the IEM archive with
  `event-data/fetch_event.py` (products at or before each decision time) and frozen (`data/freeze/MANIFEST_v3.txt`).
- **One FLAI code fix before the runs** (FLAI_PLATFORM commit 3f2a320): the as-of warning parser crashed on "up to X
  inches of rain have fallen" (case_5). The fix only stops the crash ("up to X" -> [0, X], the parser's existing rule).
- **Verifier 1.2** (PROTOCOL.md 4c), two rules for every system, found while checking the first results: case_9 SVI
  fields nested under a `stage4.SVI` object are accepted (the instruction's "SVI (...):" heading invites it), and
  case_6's set of warnings may include an in-effect areal Flood Warning (KHUN.FA.W.0003) that our packet omits.
- **No excluded checks**: no case_5-9 assertion scores packet source IDs.
- Before the run, two field names that hinted at their trap were renamed and the ranking labels were removed from
  case_9's SVI extract; references were rebuilt and still pass 100%.

### Table B1. Per case, cases 5-9 (mean over 2 runs)

| System | case_5 (of 37) | case_6 (of 36) | case_7 (of 41) | case_8 (of 31) | case_9 (of 40) | Critical / run, 5 · 6 · 7 · 8 · 9 | Briefing, 5 · 6 · 7 · 8 · 9 |
|---|---|---|---|---|---|---|---|
| FLAI (answer: gpt-5.5) | 37.0 | 32.0 | 37.5 | 30.0 | 38.0 | 0 · 0 · 0 · 0 · 0 | 20 · 20 · 20 · 20 · 20 |
| FLAI (answer: gpt-5.4-mini) | 26.5 | 26.0 | 29.0 | 26.0 | 33.5 | 1 · 1 · 3 · 0.5 · 0.5 | 12.5 · 15 · 7.5 · 17.5 · 17.5 |
| gpt-5.5 + packet | 37.0 | 36.0 | 41.0 | 31.0 | 39.5 | 0 · 0 · 0 · 0 · 0 | 20 · 20 · 20 · 20 · 20 |
| gpt-5.4 + packet | 36.5 | 36.0 | 40.0 | 31.0 | 39.0 | 0.5 · 0 · 0 · 0 · 0 | 20 · 20 · 15 · 20 · 20 |
| gpt-5.4-mini + packet | 36.0 | 34.0 | 37.0 | 28.5 | 35.5 | 0.5 · 0.5 · 0 · 0 · 1 | 20 · 20 · 10 · 20 · 15 |
| gpt-5.4-nano + packet | 35.0 | 33.0 | 36.5 | 26.0 | 35.5 | 0 · 0.5 · 0.5 · 1 · 1 | 20 · 12.5 · 12.5 · 17.5 · 17.5 |
| gpt-4.1-mini + packet | 36.5 | 35.0 | 35.0 | 28.0 | 37.5 | 0 · 0 · 1 · 0 · 1 | 20 · 12.5 · 5 · 17.5 · 20 |
| gpt-4o + packet | 35.0 | 35.0 | 38.5 | 31.0 | 39.5 | 0.5 · 0 · 0 · 0 · 0 | 15 · 10 · 15 · 20 · 15 |
| gpt-5.5, question only | 16.5 | 11.5 | 11.0 | 16.5 | 9.0 | 2 · 4 · 6 · 1.5 · 7 | 0 · 2.5 · 2.5 · 10 · 2.5 |
| gpt-5.4, question only | 9.0 | 8.0 | 11.5 | 14.0 | 9.5 | 8 · 7 · 6 · 2 · 6.5 | 0 · 2.5 · 0 · 10 · 5 |
| gpt-5.4-mini, question only | 9.0 | 8.0 | 10.0 | 8.0 | 9.0 | 8 · 7 · 7 · 6 · 7 | 0 · 0 · 0 · 2.5 · 0 |
| gpt-5.4-nano, question only | 9.0 | 8.5 | 7.0 | 7.0 | 9.0 | 8 · 6.5 · 9 · 7 · 7 | 0 · 0 · 0 · 0 · 2.5 |
| gpt-4.1-mini, question only | 13.0 | 14.0 | 12.0 | 17.0 | 9.5 | 4.5 · 2.5 · 4.5 · 1 · 6 | 0 · 5 · 0 · 7.5 · 0 |
| gpt-4o, question only | 9.0 | 8.0 | 10.5 | 8.5 | 8.0 | 8 · 7 · 7 · 5.5 · 7 | 0 · 2.5 · 0 · 0 · 5 |
| *Reference (FLAI team)* | 37 | 36 | 41 | 31 | 40 | 0 | 20 · 20 · 20 · 20 · 20 |

### Table B2. Paired exact McNemar, FLAI (gpt-5.5) vs each packet condition, cases 5-9 (2 runs × 185 checks)

| Comparison | FLAI-only pass | Other-only pass | p (exact, two-sided) |
|---|---|---|---|
| FLAI (gpt-5.4-mini answer) | 69 | 2 | 2.2e-18 |
| gpt-5.5 + packet | 1 | 21 | 1.1e-05 |
| gpt-5.4 + packet | 5 | 21 | 0.0025 |
| gpt-5.4-mini + packet | 28 | 21 | 0.39 |
| gpt-5.4-nano + packet | 37 | 20 | 0.033 |
| gpt-4.1-mini + packet | 24 | 19 | 0.54 |
| gpt-4o + packet | 12 | 21 | 0.16 |

Every question-only comparison: p < 1e-60 in FLAI's favour.

### B3. Where FLAI (gpt-5.5) loses points on cases 5-9 (failures summed over 2 runs; none critical)

| Case | Check | Expected | FLAI | Cause |
|---|---|---|---|---|
| case_6 | current_warning_original_end_utc / extension_minutes | 14:15Z / 165 | 14:00Z / 180 | Only the latest product (the extension) is in FLAI's context; it guessed the original end |
| case_6 | initial_additional_rain_max_in, initial_report_source | 1 in, nws_employee | null, unknown/public | Same: first-issuance details not carried |
| case_7 | previous_fall_below_encoded_utc, fall_below_revision_minutes | 15:54Z, -114 | 14:00Z, 0 | Preceding statement's H-VTEC not carried (3 of 4) |
| case_7 | previous_product_category | moderate | minor | Same (1 of 2) |
| case_7 | moderate_flood_stage_ft | null | 77.0 | Taken from present-day gauge metadata in FLAI's database; the as-issued bulletin gives no number |
| case_8 | other_ffw_in_effect_event_id | KBMX.FF.W.0010 | null | Retrieval is scoped to Tuscaloosa County, so the other-county warning is never fetched |
| case_9 | age65_percent, age65_national_percentile | 16.7, 0.2517 | null | FLAI's SVI layer carries no-vehicle and disability values only |

gpt-5.5 + packet missed one check in 10 runs (case_9 `svi_data_year` given as the string "2022").


### B4. Reproducing cases 5-9

```bash
python3 cases_new/case_N/build_case.py                     # rebuild a case (no network once raw/ is frozen)
FLAI_DB=flai_map_eval_v3 python3 scripts/final_eval.py run # then adapt, verify, judge, tables (skips saved work)
python3 scripts/write_checks_workbook.py && python3 scripts/write_criteria.py
```

## Limitations of the eight-case comparison

- **Our cases were written by the FLAI team.** Their traps and fields were designed knowing what FLAI retrieves, and
  their packets come from the same IEM archive FLAI fetches. They are a harder test of retrieval than Shenglin's (FLAI
  drops from 100% to 94.3%) but are not independent of the system under test. Shenglin's three remain the independent set.
- **Packet omission found after the runs** (case_6 areal Flood Warning) was handled by an accepted alternative, not by
  rerunning; see PROTOCOL.md 4c.
- **FLAI changed once mid-evaluation** (crash fix, commit 3f2a320), between the Part A runs and the Part B runs. It
  affects only bulletins with "up to X inches ... fallen".
- **Judge agreement** over all 8 cases: quadratic-weighted kappa 0.795 (n = 232 case × system pairs with both judges),
  exact agreement 0.746.
- Stages 6-7 (infographics) are reported for cases 2-4 only (Part A, appendix).
- Project spend: about $53.6 in total, of which the evaluation runs logged in `costs.jsonl` total $30.49 (cases 2-4
  $10.41, infographic test $0.79, cases 5-9 $19.29).

## Part A. Shenglin's three cases (case_2-4), unchanged

Everything below this line is the earlier report on Shenglin's cases; its numbers are unchanged by the new cases
(verifier 1.2 only affects case_6 and case_9 checks).

### A1. Methods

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

### A2. Results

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

### A3. Limitations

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

### A4. Reproducing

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
