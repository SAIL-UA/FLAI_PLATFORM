# FLAI platform evaluation

Does a flood-information platform (FLAI) help general-purpose AI models answer real emergency-management questions?
This repository holds the cases, scoring code, model outputs and results of that evaluation.

## Design

- **20 cases** (`case_2` … `case_21`), each a real Alabama flood situation frozen at a decision time: a local official's
  question about a place and time between 2020 and 2025.
- **3 conditions**, the same task prompt in each, no web tools:
  - **A**: the model alone.
  - **B**: the model plus the list of data sources FLAI holds.
  - **C**: the model answering through the FLAI platform, which retrieves from its database as of the decision time.
- **9 models**: gpt-5, gpt-5.5, gpt-6-luna, gpt-6-sol, claude-opus-5-5, claude-sonnet-5-5, claude-haiku-5-5,
  gemini-3.1-pro-preview, gemini-3.5-flash-lite. One run per model, condition and case: 540 runs.
- **Scoring**, steps 1-5, by code checks only (no LLM judge): 1 scope, 2 sources used, 3 warning and event status,
  4 hazard and exposure values, 5 the public story. Critical failures are counted separately.

## Results

[`results/RESULTS.md`](results/RESULTS.md) has the table by model and condition; [`results/COSTS.csv`](results/COSTS.csv)
has tokens, cost and score per run. Total spend was $38.34.

## Layout

| Folder | What |
|---|---|
| `cases/` | One self-contained package per case: question, prompts per condition, evidence, reference answer, runs A/B/C, verifier. See each case's `README.md`. `run_config.json`: models, prices, conditions. |
| `results/` | `RESULTS.md`, `COSTS.csv`, `COMPLETION.md` (run notes) and the raw output of every run: `<case>/<setup>__<model>/` (`alone` = A, `datalist` = B, `flai` = C). |
| `scripts/` | The pipeline: `build_keys.py`, `build_new.py` (answer keys), `make_questions.py`, `run.py` (model runs), `export_packages.py` (builds `cases/`), `leak_check.py`. |
| `scripts/scoring/` | The scorer: `score.py`, `evaluate.py`, `story_checks.py`, `story_new.py`. |
| `data/` | `case_definitions/` (questions, keys, required sources), `reference_stories/`, `cache/` (NWS products from the IEM archive), `original_cases/` (reference answers of the first 8 cases). |

## Reproduce

Score any answer, no API calls:

```bash
python3 cases/case_2/verifier/verify.py --submission cases/case_2/reference
python3 scripts/scoring/score.py --selftest
```

Re-run the models (paid calls; needs the FLAI platform's Docker stack with database `flai_map_clean`, and
`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY` in the environment):

```bash
python3 scripts/run.py plan
CAP_USD=40 python3 scripts/run.py go
python3 scripts/run.py score
python3 scripts/export_packages.py
```

Rebuilding the answer keys (`build_new.py`) needs the raw public files in `data/raw/`, which are not in git:
NOAA Storm Events details 2019-2025, NOAA climate-division precipitation (`climdiv-pcpncy`), CDC/ATSDR SVI 2022,
and the USGS gauge 02465005 site and elevation files.
