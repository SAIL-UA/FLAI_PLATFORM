# v4 full run: completion note (2026-12-03)

**Scope:** 20 cases × 3 setups (alone, datalist, flai) × 9 models × 1 run, which is 540 runs. All 540 are saved.
Total spend is $38.34, of which Gemini is $7.10. Every run is listed in `costs.jsonl`.
The FLAI retrieval backfill (below) cost another $0.21.

- **Models:** gpt-5, gpt-5.5, gpt-6-luna, gpt-6-sol, claude-opus-5-5, claude-sonnet-5-5, claude-haiku-5-5,
  gemini-3.1-pro-preview, gemini-3.5-flash-lite. All IDs were checked against the provider model-list APIs.
- **FLAI:** database `flai_map_clean`, with `FLAI_AS_OF_TIME` set to each case's `cutoff_utc`. FLAI's own helper calls
  (gpt-4o) are logged per run in `meta.json` under `flai_helpers`. That covers every FLAI run except the 7 original cases'
  first FLAI runs, which used a flat $0.03 estimate.
- **Scoring:** code checks only (`scripts/scoring/score.py`). There is no web search and no LLM judge.

## Files per run: `<case>/<setup>__<model>/`
| file | what |
|---|---|
| prompt.md | exact text sent (runs from 2026-12-03 ~05:00Z on; for earlier runs it is regenerated identically by `run.question()`) |
| answer.txt | raw model reply |
| assessment.json, story.md | parsed steps 1-4 and step 5 (missing when the reply was not valid JSON) |
| score.json | per-step checks |
| meta.json | model, setup, case, tokens, `answer_cost_usd`, `flai_helpers`, `cost_usd`, seconds, `started`/`at` UTC, database, `as_of`, `parsed` |
| flai_output.json, flai_log.txt | FLAI setup only: answer + `filtered_context` + `full_retrieval_data` + pipeline log |

The 48 FLAI runs on the 7 original cases (case_2, 3, 4, 5, 6, 8, 9) have no `flai_output.json`.
For each of those cases, `<case>/flai_retrieval_backfill/` holds a re-run of FLAI with the same prompt, database and as-of time.
Its answer model is gpt-6-luna, and that answer is not scored. The retrieval is a re-run, not the original trace: say so if it is used.

## Summary files
- `costs_table.txt`: mean $ / tokens / seconds per answer by model × setup (`python3 scripts/run.py costs`).
- `score_all.log`: per-run step scores.
- `full_run.log`: run log with start and end markers.

## Headline
See `RESULTS.md` for the share of checks passed by model, condition and step.

FLAI costs more per answer than the model alone, because the model reads about 20-30k tokens of FLAI's retrieved
context. For example, gpt-5.5 costs $0.24 through FLAI and $0.18 alone. The cost argument has to be cost per correct
answer, not cost per answer.

## Known issues
- 5 replies have no readable JSON: 2 claude-haiku-5-5 (case_10 A, case_14 C) and 3 gemini-3.5-flash-lite
  (case_3 A, case_9 B, case_19 C). They count as failing every check.
- Small JSON slips (raw newlines in strings, trailing commas, a missing final brace, or the story inside the
  assessment) are repaired before scoring since 3 Dec 2026; the content is never changed. This recovered 11 replies
  that were unreadable before, and the step 5 story of 2 more (13 in all).
- Claude and Gemini calls were not schema-constrained.

## Relaunch
`results/run_all.sh` runs detached under caffeinate. `run.py go` skips saved runs.
The caps are `CAP_USD` (97) and `GEMINI_CAP_USD` (9.5).
