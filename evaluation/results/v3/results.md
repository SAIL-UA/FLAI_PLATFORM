# FLAI vs plain models: 5 OpenAI models, 8 cases, steps 1-5, 1 run each (2 Dec 2026)

Same design as `results/v2`. Every system gets the same question (`task/question.md`), with no evidence packet. FLAI
retrieves from `flai_map_eval_v3`. Scoring:
- Steps 1-4: `shared/evaluate.py`, 294 code checks per run.
- Step 5: `shared/story_checks.py`, 125 deterministic story checks per run.
- Overall: the 419 checks pooled, each weighed the same.

The GPT-5.5 runs are run 1 from `results/v2` (same prompt), reused. New spend: $10.13 (`costs.jsonl`).

| System | Steps 1-4 passed | Step 5 story passed | **Overall 1-5** | Critical fails (1-5) |
|---|---|---|---|---|
| FLAI + GPT-4o | 82.3% | 77.6% | 80.9% | 12 |
| FLAI + GPT-5 | 95.9% | 84.0% | 92.4% | 1 |
| **FLAI + GPT-5.5** | 96.9% | 96.8% | **96.9%** | **0** |
| FLAI + GPT-6.2 Sol | 96.6% | 96.8% | 96.7% | 1 |
| FLAI + GPT-6.2 Astra | 96.6% | 96.0% | 96.4% | 1 |
| GPT-4o alone | 40.8% | 55.2% | 45.1% | 49 |
| GPT-5 alone | 40.8% | 70.4% | 49.6% | 41 |
| GPT-5.5 alone | 48.6% | 80.0% | 58.0% | 30 |
| GPT-6.2 Sol alone | 41.2% | 74.4% | 51.1% | 43 |
| GPT-6.2 Astra alone | 44.2% | 74.4% | 53.2% | 39 |

Findings:
- With FLAI, every model passes 81-97% of the checks. Without FLAI, every model passes 45-58%.
- FLAI with the weakest model (GPT-4o, 80.9%) beats the strongest model alone (GPT-5.5, 58.0%).
- Newer models gain little on their own. GPT-6.2 Astra alone (53.2%) is below GPT-5.5 alone, because the questions need the as-issued NWS products, which no model has memorised.
- Inside FLAI, GPT-5.5, GPT-6.2 Sol and GPT-6.2 Astra are level (96.4-96.9%). GPT-6.2 Sol costs about half as much as GPT-5.5 per run.
- FLAI + GPT-5's step 5 score is lower because its stories run long (356-464 words; the limit is 350) and often lack a "historical replay" label. Its facts are right.
- FLAI + GPT-4o: 9 critical fails in steps 1-4. On case 4 it wrote prose without the requested story section, so the whole answer was scored as the story.

Fixes made while scoring this run (all systems, re-scored):
- FLAI + GPT-5 labels its story with a bare `story.md` line instead of a heading. The story extractor in `scripts/final_eval.py` now accepts both, and those 8 stories were re-judged ($0.10).
- A story-check false positive: "you asked whether the flash flood warning is still on" was flagged as claiming the warning is current. Fixed in `shared/story_checks.py`. The references still pass 100%.

Per case and per check: `FLAI_vs_AI_results.xlsx`. Tables: `table1_main.csv` and `table2_per_case.csv` (steps 1-4 only, from `final_eval.py tables`).
