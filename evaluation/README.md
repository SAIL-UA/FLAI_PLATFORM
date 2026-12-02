# FLAI evaluation (steps 1-5)

**Current design (1 Dec 2026).** Each case gives FLAI and the plain models the same question (`cases_all/case_N/task/question.md`, written by `scripts/make_questions.py`), with no evidence packet. They are scored against the reference answer:
- steps 1-4 by `shared/evaluate.py` (code checks);
- step 5, the public story, by `shared/story_checks.py` (deterministic checks).

Results: `results/v3/results.md` (5 models, 1 run each) and `results/v2/results.md` (GPT-5.5 and GPT-5.6 Luna, 2 runs each), each with its `FLAI_vs_AI_results.xlsx`.

```bash
EVAL_V2=1 EVAL_MODELS=gpt-5.5,gpt-5.6-luna FLAI_DB=flai_map_eval_v3 python3 scripts/final_eval.py run   # then adapt, verify, judge, tables
python3 scripts/write_results_v2_workbook.py
```

Run from `evaluation/` with FLAI_PLATFORM's Docker stack up. Cases 2-4 are Shenglin's and cases 5-9 are the FLAI team's.
Database dumps (`data/freeze/*.dump`, 48 MB) and the 27 Nov raw run outputs are not in git; `data/freeze/MANIFEST*.txt` describes them.
`results/final_27nov/` holds the earlier evidence-packet comparison (summary files only).

---

# FLAI platform evaluation (EMS paper)

Plan: https://claude.ai/artifact/RtuFuBihNsPVdMjbRrYp1t

## Done (steps 1-5, 25 Nov 2026, no API spend)

| Step | Output | Script |
|---|---|---|
| 1 Clean spreadsheet copy | `AI_Map_Evaluation_v2.xlsx` (sheets `changes`: 42 edits, `flags`: 18 unusable scores, `notes`). Original in ~/Downloads untouched | `scripts/clean_spreadsheet.py` |
| 2 Freeze | `data/freeze/MANIFEST.txt`, `flai_map_eval.dump` (pg_dump -Fc), `platform_uncommitted.patch` + untracked file list/tarball (the platform has uncommitted Nov 2026 work: Isaias event, tracts, floodplain tables) | shell, see below |
| 3 Data-bug check | see "Data findings" | |
| 4 Test set + gold key | `data/questions.csv` (40), `data/gold.json` (25 static facts with the SQL that produced each) | `scripts/build_questions.py`, `scripts/build_gold.py` |
| 5 RiskScribe cases | see "RiskScribe cases" | |

## Frozen database

`flai_map_eval` in the `flai_postgres` container: a fresh database seeded exactly once from the working tree.
Run the FLAI CLI against it with:

```bash
echo "question" | docker exec -i -e POSTGRES_DB=flai_map_eval -w /app/AI_assistance_map alabama-map /app/.venv/bin/python3 get_flood_context.py --format json
```

Restore elsewhere: `pg_restore -U postgres -d flai_map_eval --create data/freeze/flai_map_eval.dump`.

## Data findings

- Precipitation: fixed in this build (Tuscaloosa Oct 2024 = 0.16 in; one row per county-month).
- Elevation: converted to feet in code (Dallas mean 203.8 ft).
- Flood events: `populate_flood_events` is not idempotent. Every `docker compose up` re-inserts all events.
  The team database `flai_map` holds 12,002 rows for 690 distinct events; a single seed gives 706 (16 exact
  duplicates in the source files). Fixed in FLAI_PLATFORM commit ffc471f (branch fix/seed-dedup-svi-prompt, local):
  a reseed now inserts 0; `flai_map_eval` was rebuilt with it (690 events). The team database still holds the old
  duplicates until it is cleaned or rebuilt.
- SVI: the team database holds each SVI row 14 times (left over from before the 16 Sep loader fix); a fresh seed has 1,340 rows.
- SVI values are state percentile ranks (EPL_*_state, rank among 67 counties). The answer prompt example
  (`get_flood_context.py` line 1221) says a percentile "indicates a moderate proportion of households", which
  teaches the percentile-as-percent error. Fixed in the same commit. The running alabama-map image predates it:
  rebuild (`docker compose build alabama-map`) before step 6.
- Land cover values are 30 m cell counts, not acres or m2.
- The new event tables (Isaias) are loaded but `get_flood_context.py` does not query them yet.
- Jefferson 2024 flood events: database says 5 (4 flash, 1 flood); the rejected paper counted 3 as correct.
  Cross-check with NOAA Storm Events before publishing.

## RiskScribe cases

- `riskscribe/riskscribe_supplement/data/run_records/chart30/`: 30 chart cases, each with `immutable_registry.json`,
  manifests and case results (RESULTS.md). Renders are not saved there.
- `~/Downloads/supplemental_20/`: 5 of the 20 AAAI data-chart cases with requirement, registry and PNG/SVG.
- AAAI paper (`~/Downloads/RiskScribe_AAAI_27.pdf`): Table 1 = 20 data-chart cases, Table 2 = 82 agency reference
  posters. The 82 originals are probably in `~/Documents/infographics_pass`; not yet matched.
- Related: `~/Downloads/Isaias study case.pdf` and `Isaias case package.zip`: a frozen Hurricane Isaias scenario with
  answer key and automatic grader (Terminal-Bench task); a candidate end-to-end case study.

## Scenario tests (main layer, added 25 Nov)

- FLAI_PLATFORM branch `isaias-case-data` (local): Margulan's Isaias work (1157579), as-of mode `FLAI_AS_OF_EVENT`
  (a04e4a6), generic fetch/build for event cases + nine new cases (1a56729).
- `data/scenarios.json`: 12 scenario prompts over 10 frozen events (one statewide, one in Shenglin's exact wording,
  two dry controls), each with an answer key: outlooks and county coverage, watches, river crests, population, SVI,
  risk level by the rule in `scripts/build_scenarios.py`, key conclusions, required and forbidden actions.
- Isaias statewide key recomputes the Terminal-Bench reference: 11 counties, 935,607 people, 67 counties under a watch.
- S10 (Houston County, Feb 2024): the products at 7 a.m. showed no outlook risk, yet 20 flood events followed. The
  key follows the products; the case shows the platform is only as good as the forecasts it reads.
- Known limit: a Flood Watch's rainfall range is taken from the first range in the product, so inland counties of a
  multi-zone watch can get the coastal range. Judges read the bulletin text as well.
