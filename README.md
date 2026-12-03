# FLAI platform evaluation

Does a flood-information platform (FLAI) help general-purpose AI models answer real emergency-management questions?
This repository holds the cases, scoring code, model outputs and results of that evaluation.

## Design

- **20 cases**: real Alabama flood situations from 2019 to 2025, each frozen at a decision time. Each asks a local
  official's question about a place and time (table below).
- **3 conditions**, with the same task prompt in each:
  - **A, model alone**: the model answers from what it knows.
  - **B, model + data list**: the same, plus the list of data sources FLAI holds, but not the data itself.
  - **C, FLAI**: the model answers through the FLAI platform, which retrieves from its database (`flai_map_clean`)
    only what was available at the decision time (`FLAI_AS_OF_TIME`).
- **9 models**: gpt-5, gpt-5.5, gpt-6-luna, gpt-6-sol, claude-opus-5-5, claude-sonnet-5-5, claude-haiku-5-5,
  gemini-3.1-pro-preview, gemini-3.5-flash-lite. One run per model, condition and case: 540 runs.
- **Scoring**, steps 1-5, by code checks against an answer key built from the official records:
  (1) scope (place, time window), (2) the required official sources were used, (3) warning and event status at the
  decision time, (4) hazard and exposure values (rainfall, river stages, event counts, SVI, facilities) and (5) the public
  story (required facts, no stale or wrong alerts, length). Some checks are critical: a wrong warning status, for example.

## Results

[`results/RESULTS.md`](results/RESULTS.md) has the share of checks passed by model, condition and step. [`results/COSTS.csv`](results/COSTS.csv) has tokens, cost and score for every run.

In short, for every model, FLAI (C) raised the hard steps far above A and B: required sources (step 2) from 2-30% to
65-98%, warning status (step 3) from 3-28% to 72-97%, and values (step 4) from 25-41% to 84-90%. Critical failures
fell from 91-144 per model and condition to 17-30. Giving the model the data list alone (B) did not help.

FLAI costs more per answer, because the model reads 20-30k tokens of retrieved context: gpt-5.5 costs $0.24 per
answer through FLAI and $0.18 alone. The fair comparison is cost per correct answer: gpt-6-luna through FLAI passes 89% of checks at $0.025 per answer, while gpt-5.5 alone passes 52% at $0.18. Total spend was $38.34.

`results/step5/` holds the step 5 stories prepared for the infographics, with a review of each story.

## Cases

| Case | Place | Decision time (UTC) | Topic |
|---|---|---|---|
| case_2 | Dallas County | 2024-09-14 03:30 | Flash flood warning, Friday night |
| case_3 | Jefferson County | 2021-10-07 01:30 | Wednesday evening flooding |
| case_4 | Selma, Dallas County | 2020-03-06 11:00 | Alabama River at Selma |
| case_5 | Gulf Shores and Foley, Baldwin County | 2020-09-16 17:00 | Hurricane Sally |
| case_6 | Huntsville, Madison County | 2024-05-09 14:30 | Thursday morning flooding |
| case_7 | Demopolis, Marengo County | 2019-03-06 16:00 | Tombigbee River at Demopolis |
| case_8 | Tuscaloosa | 2025-04-06 13:45 | Sunday morning flooding |
| case_9 | Mobile County | 2023-06-19 18:45 | Monday afternoon flooding |
| case_10 | Jefferson County | 2025-06-02 15:00 | Flood events in 2024 |
| case_11 | Tuscaloosa County | 2024-11-12 16:00 | Rain in October 2024 |
| case_12 | Colbert County | 2025-03-10 15:00 | Rainfall by month |
| case_13 | All 67 Alabama counties | 2025-06-02 15:00 | Minority status and flood history |
| case_14 | Jackson County | 2025-06-02 15:00 | Social vulnerability |
| case_15 | Mobile and Tuscaloosa Counties | 2025-06-02 15:00 | Social vulnerability compared |
| case_16 | Marshall County | 2025-04-06 11:15 | Limited English in the warning area |
| case_17 | University of Alabama, Tuscaloosa | 2025-04-06 13:45 | Shelters nearby |
| case_18 | Dallas County | 2024-09-14 03:30 | Flood history and alerts in effect |
| case_19 | Montgomery | 2020-02-21 16:00 | Alabama River at Montgomery |
| case_20 | Tuscaloosa | 2020-02-11 16:00 | Lowest point and the Black Warrior crest |
| case_21 | Clarke County | 2020-02-17 18:00 | Tombigbee River: shelters and hospitals |

Cases 2-9 come from the first case set (cases 2-4 written by Shenglin). Cases 10-21 were added for this round.

## Limitations

- No web tools in any condition: models could not search or browse.
- Steps 6-7 (visual plan, infographic) were not run. Only steps 1-5 are scored.
- One run per model, condition and case, so there are no run-to-run error bars.
- Scoring is code checks only, with no LLM or human judge. The step 5 checks test facts and length, not writing quality.
- 5 of 540 replies had no readable JSON (2 claude-haiku-5-5, 3 gemini-3.5-flash-lite) and count as failing every
  check. Small JSON slips (a stray newline, a trailing comma, a missing final brace) are repaired before scoring. The content is never changed.
- For the first FLAI runs on cases 2-6, 8 and 9 the retrieval trace was not saved. `results/<case>/flai_retrieval_backfill/`
  holds a re-run with the same prompt, database and time, which is not scored.
- Model versions are the API model ids sent (for example `gpt-5`). The dated snapshot each provider resolved them to
  was not recorded.
- Token budgets: Claude calls set `max_tokens` 32000 and effort high. OpenAI and Gemini calls set no output limit
  (provider defaults). Measured tokens and cost are recorded for every run (`cases/run_config.json`, `run_metadata.json`).
- The collaborator protocol defines A, B and C with web tools and a seven-step workflow. These runs used no web tools
  and steps 1-5 only. Each case's `README.md` and readiness report states both definitions.
- FLAI version: the FLAI runs used the platform at commit `9c32712` (branch `clean-db-no-cases`) plus
  `scripts/platform/get_flood_context_claude_gemini.patch`, which lets FLAI's answer step call Claude and Gemini models.
  Database `flai_map_clean` (2019-2025 NWS archive, no case data), read as of each case's decision time.
- The cases are all in Alabama, and the officials and their exact requests are written for the evaluation. The
  events, warnings and data are real.

## Layout

| Folder | What |
|---|---|
| `cases/` | One self-contained package per case: question, prompt per condition, evidence, answer key, runs A/B/C with scores, a verifier, and a readiness report. See each case's `README.md`. `run_config.json`: models, prices, conditions. |
| `results/` | `RESULTS.md`, `COSTS.csv`, `COMPLETION.md` (run notes), `step5/`, and the raw output of every run in `<case>/<setup>__<model>/` (`alone` = A, `datalist` = B, `flai` = C). |
| `scripts/` | The pipeline: `build_keys.py`, `build_new.py` (answer keys), `make_questions.py`, `run.py` (model runs and scoring), `export_packages.py` (builds `cases/`, `RESULTS.md`, `COSTS.csv`), `leak_check.py`. |
| `scripts/scoring/` | The scorer: `score.py`, `evaluate.py` (steps 1-4), `story_checks.py`, `story_new.py` (step 5). |
| `data/` | `case_definitions/` (questions, keys, required sources), `reference_stories/`, `cache/` (NWS products from the IEM archive), `original_cases/` (inputs from the first case set). |

## Reproduce

Score an answer, with no API calls:

```bash
python3 cases/case_2/verifier/verify.py --submission cases/case_2/reference
python3 scripts/scoring/score.py --selftest
python3 scripts/run.py score          # re-scores every saved run
```

Re-run the models (paid calls). This needs the FLAI platform's Docker stack with database `flai_map_clean`, and
`OPENAI_API_KEY`, `ANTHROPIC_API_KEY` and `GEMINI_API_KEY` in the environment:

```bash
python3 scripts/run.py plan
CAP_USD=40 python3 scripts/run.py go
python3 scripts/run.py score
python3 scripts/export_packages.py
```

Rebuilding the answer keys (`build_new.py`) needs the raw public files in `data/raw/`, which are not in git:
NOAA Storm Events details 2019-2025, NOAA climate-division precipitation (`climdiv-pcpncy`), CDC/ATSDR SVI 2022,
and the USGS gauge 02465005 site and elevation files.
