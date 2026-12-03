# Case 14: Jackson County vulnerabilities

**Situation.** It is 10 a.m. CDT on Monday, June 2, 2025. A Jackson County, Alabama emergency manager asks: "If flooding were to occur in Jackson County, what vulnerabilities are the most pronounced?"

**Rules.** This is a historical replay. Use only information that existed at the decision time: the CDC/ATSDR Social Vulnerability Index (SVI) 2022 county data. State percentiles rank a county among Alabama counties, national percentiles among all United States counties. Do not use later events or present-day data. If the sources do not state a value, write `null` (not 0 and not an estimate).

**Formats.** Times are ISO 8601 in UTC with "Z"; dates are `YYYY-MM-DD`. Percentiles are the published 0-1 values with 4 decimals. Lists are in any order unless a field says otherwise.

Work in five steps. Fill the matching part of `assessment.json` (`case_id`: "case_14") at each step.

## Step 1: Understand the question (`stage1`)
- `place`: write exactly "Jackson County, Alabama"
- `decision_time_utc`

## Step 2: Gather evidence (`stage2`)
- `evidence_used`: every product or dataset you used, each as `{"issuer": ..., "product_type": ..., "issue_utc": ...}`; for a dataset give its name as `product_type` and `null` as `issue_utc` (for example `{"issuer": "CDC/ATSDR", "product_type": "SVI 2022", "issue_utc": null}`).

## Step 3: Check the evidence (`stage3`)
- `verification_notes`: list of notes: which records or values you used and any doubts about them.

## Step 4: Analysis (`stage4`)
- `overall_svi_state_percentile` and `overall_svi_national_percentile`.
- `theme_state_percentiles`: an object with `socioeconomic`, `household_characteristics`, `minority_status` and `housing_transportation` (theme percentiles ranked among Alabama counties).
- `highest_theme`: the theme with the highest state percentile (one of the four names).
- `top_three_variables`: the three variables with the highest state percentiles, from the 16 SVI variables by their CDC codes in lowercase: `pov150`, `unemp`, `hburd`, `nohsdp`, `uninsur`, `age65`, `age17`, `disabl`, `sngpnt`, `limeng`, `minrty`, `munit`, `mobile`, `crowd`, `noveh`, `groupq` (include ties at third place); `top_variable`: the highest one.
- `interpretation`: two or three plain sentences.

## Step 5: Public story (`story.md`, 180-350 words, plain language)
Say that this is a historical replay. Give the most pronounced vulnerabilities in plain words, what they mean during a flood, and that these are county-wide rankings, not people at a flooded street. Say what is not known, what people should do, and list your sources with their issue times.

Return `assessment.json` and `story.md`.


**Data sources.** FLAI, the flood platform this question comes from, holds these datasets for Alabama. They are listed
so you know what exists; their contents are not given here.
- NWS text products from the Birmingham, Huntsville, Mobile and Tallahassee offices, 2019-2025: Flash Flood Warnings and
  Flash Flood Statements, Flood Watches, Flood Warnings, Flood Statements and Flood Advisories, Hydrologic Statements,
  Area Forecast Discussions.
- NWS river forecasts (every HML issuance, 2019-2025) and the forecast points' flood stages.
- River gauge yearly mean and maximum levels, 2020-2025.
- NOAA NCEI Storm Events flood and flash flood reports, 2020 to May 2025.
- Monthly precipitation totals by county, 2020-2025.
- CDC/ATSDR Social Vulnerability Index 2022, by county and census tract.
- NLCD land cover by county; elevation by county.
- HIFLD infrastructure: hospitals, shelters, public and private schools, colleges, fire/EMS and police stations.

Return ONE JSON object and nothing else, with two keys: "assessment_json" (the assessment.json object) and
"story_md" (the story.md text as a string).