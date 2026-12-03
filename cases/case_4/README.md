# Case 4: Alabama River at Selma, Friday morning

It is 5 a.m. CST on Friday, March 6, 2020. A Selma resident tells the public-information officer: "The river at Selma looks higher than I've ever seen it. Is it going to spill over the banks and flood the houses near the Edmund Pettus Bridge?" The officer also needs to know whether Vaughan Regional Medical Center is above the FEMA Base Flood Elevation, and whether there is a safe place and route to stage evacuation buses.

Package built 2026-12-03 from the FLAI v4 evaluation (evaluation/v4). Some content may still be revised.

- `case.json`: scenario, decision time, window, place, sources, limitations and evaluation scope.
- `task/common_prompt.md`: the exact question used for condition A (model alone). `task/condition_B_prompt.md` adds the list of
  data sources FLAI holds (condition B). Condition C (FLAI) receives `common_prompt.md` through the FLAI platform, which
  retrieves from its database as of the decision time. `pilot_prompt.md` and `instruction.md`: the earlier prompt versions
  from the original case package.
- `assertions.json`: the step 1-4 checks (exact values, tolerances, critical flags). `sources.json`: the step 2 required sources.
- `evidence/`: the official products and dataset extracts the key is built from, with `MANIFEST.csv` (provenance) and
  `SHA256SUMS`. This is not the full FLAI database. Evaluator-only: do not give it to condition A or B.
- `reference/`: `assessment.json` (steps 1-4 key), `story.md` (step 5), `visual_plan.json`, `claims.json` (step 6),
  `infographic.svg/png`, `alt_text.txt` (step 7). Steps 6-7 are the original curated references.
- `runs/A`, `runs/B`, `runs/C`: one folder per model with the original outputs, `run_metadata.json` (model, tokens, cost,
  time, scope) and `score.json`. 27 runs saved. `runs/cost_summary.csv`: scores and cost per run.
- `verifier/verify.py`: scores any submission folder (assessment.json, story.md) with the shared scorer, no API calls:

      python3 case_4/verifier/verify.py --submission case_4/reference

Scope: steps 1-5 were run. Steps 6-7 are NOT_RUN for every condition. One run per model and condition, no web search.

## Conditions (Shenglin's definitions, and how they were run)

- **A.** Defined: Same AI model, seven-step workflow summary, web tools, no FLAI database list. As run: Same AI model, task prompt (task/common_prompt.md), no FLAI database list, NO web tools.
- **B.** Defined: Same AI model/agent, seven-step workflow summary, web tools, FLAI database list. As run: Same AI model, the same task prompt plus the FLAI database list (task/condition_B_prompt.md), NO web tools.
- **C.** Defined: FLAI platform, web tools. As run: FLAI platform (database flai_map_clean, retrieval as of the decision time) with the same answer model and the same task prompt, NO web tools.

## Run inputs

One task prompt for all conditions (`task/common_prompt.md`). B adds only the FLAI database list. Exact model ids,
endpoints, parameters and declared token budgets are in each run's `run_metadata.json` (`declared_inputs`) and in
`../run_config.json`. Measured tokens and cost per run are in `runs/cost_summary.csv`.

## Differences from the protocol

- No web tools in any condition: models had no web search or browsing (design decision before the runs). Shenglin's A, B and C each list web tools.
- The task prompt asks for steps 1-5 (assessment JSON and public story). Steps 6-7 (visual plan, infographic) were not run, so the prompt is a five-step workflow, not the seven-step summary.
- Model versions are the API model ids sent with each request. The dated snapshot a provider resolved an alias to was not saved.
- Declared output-token budget only for Claude models (max_tokens 32000). OpenAI and Gemini calls set no output limit (provider default). Measured tokens are recorded for every run.
