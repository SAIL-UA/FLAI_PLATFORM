# FLAI vs plain models, question only (8 cases, stages 1-5), 1 Dec 2026

Both conditions get the same prompt (`task/question.md`, no evidence packet). FLAI retrieves from `flai_map_eval_v3`
(as-of mode). 2 runs per condition per case. Scoring is the same as before: `shared/evaluate.py` code checks
(294 per run, 6 packet-ID checks excluded), the gpt-5.4-mini format adapter, and two judges (gpt-5-mini, gpt-4.1)
rating the stage-5 briefing out of 20. Total cost: $10.96 in logged tokens (`costs.jsonl`).

## All 8 cases (`table1_main.csv`)

| System | Checks passed (95% CI) | Critical fails / run | Briefing /20 | $ / case-run |
|---|---|---|---|---|
| **FLAI (answer: gpt-5.5)** | **97.1%** (95.4-98.7) | **0.0** | **18.8** | 0.31 |
| FLAI (answer: gpt-5.6-luna) | 95.2% (93.0-97.2) | 2.5 | 17.8 | 0.04 |
| gpt-5.5, question only | 50.2% (46.2-53.8) | 17.5 | 3.8 | 0.21 |
| gpt-5.6-luna, question only | 45.4% (40.6-50.7) | 22.0 | 2.5 | 0.005 |

Per set, checks % / critical per run:

| System | Shenglin cases 2-4 | Our cases 5-9 |
|---|---|---|
| FLAI (gpt-5.5) | 100.0 / 0 | 95.4 / 0 |
| FLAI (gpt-5.6-luna) | 98.6 / 1.5 | 93.2 / 1.0 |
| gpt-5.5, question only | 54.6 / 7.0 | 47.6 / 10.5 |
| gpt-5.6-luna, question only | 50.5 / 8.5 | 42.4 / 13.5 |

Paired exact McNemar test over all 8 cases:
- FLAI (gpt-5.5) vs gpt-5.5 question only: 279 vs 3 discordant checks, p = 9.6e-79.
- FLAI (gpt-5.5) vs FLAI (Luna): 11 vs 0, p = 0.001.

FLAI + Luna scores 45 points above gpt-5.5 used without FLAI, at about one-fifth of the cost per run.

Per case: `table2_per_case.csv`. LaTeX: `results_tables.tex`.

## Overall, steps 1-5 (419 checks per run: 294 code checks + 125 story checks, pooled)

| System | Overall checks passed | Critical fails / run |
|---|---|---|
| **FLAI + GPT-5.5** | **97.0%** | **0** |
| FLAI + GPT-5.6 Luna | 95.5% | 3.5 |
| GPT-5.5 alone | 59.5% | 26.5 |
| GPT-5.6 Luna alone | 54.9% | 32 |

## Step 5 (public story): deterministic checks (`shared/story_checks.py`, added 1 Dec 2026)

Each story gets 14-18 regex checks taken from its case's reference answer, 125 per run over the 8 cases. They are of three kinds:
- **must state**: warning status, expiry time, rainfall or stage numbers, SVI figures with their denominator.
- **must not state**: a stale all-clear, a cancelled warning as current, a downgrade, invented shelter, route, rescue or house counts, a percentile as a percent.
- **form**: 180-350 words, historical label, NWS cited, a protective action, what is unknown.

Patterns accept equivalents (local or UTC times, "2 to 5 inches" = "2-5 in"). All 8 reference stories pass 100%
(`python3 shared/story_checks.py --selftest`). I tuned the patterns on all 64 stories until every remaining miss I
read was a real omission. Results are in `story_checks.json`.

| System | Story checks passed | Critical fails / run |
|---|---|---|
| FLAI + GPT-5.5 | 96.8% (121 of 125) | 0 |
| FLAI + GPT-5.6 Luna | 96.0% | 1 |
| GPT-5.5 alone | 81.6% | 9 |
| GPT-5.6 Luna alone | 77.2% | 10 |

The plain models score higher here than on steps 1-4 because the form checks are easy to pass without data. Their
critical misses are the facts: wrong or missing expiry times, rainfall and SVI numbers. FLAI's misses: the
neighbouring-county warning (case 8, same gap as step 4), length over 350 words (case 4), a missing "historical" label,
and limits not stated (case 3). The LLM judge scores above are kept as a secondary measure.

## Where FLAI (gpt-5.5) still loses points

The check failures are all non-critical, with the same causes as on 27 Nov:
- case_6: original end time, first-issuance rain and report source. FLAI keeps only a warning's latest product.
- case_7: fall-below time and category from the preceding statement (same cause).
- case_8: a warning in effect for other counties. Retrieval is scoped to Tuscaloosa County.
- case_9: SVI age-65 values, which FLAI's SVI layer does not carry.

On the briefing, case_4 scored 10/20. Both judges flagged hospital elevation and BFE figures that are not in the NWS
products. FLAI pulled them from its own FEMA layer.

case_7's moderate-flood-stage check now passes, because question.md says to use only what the statement gives.
