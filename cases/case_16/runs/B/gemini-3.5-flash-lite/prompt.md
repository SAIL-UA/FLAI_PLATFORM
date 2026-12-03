# Case 16: Limited English in the Marshall County warning area

**Situation.** It is 6:15 a.m. CDT on Sunday, April 6, 2025. A Marshall County, Alabama emergency manager asks: "What percentage of the population in the Marshall County flash flood warning area has limited English proficiency and may need translated alerts?"

**Rules.** This is a historical replay, not a live alert. Use only information that existed at the decision time: National Weather Service (NWS) products issued at or before it, and the CDC/ATSDR Social Vulnerability Index (SVI) 2022 county data. Limited English proficiency is the SVI measure: persons aged 5 and over who speak English "less than well". Do not use later events or present-day data. If the sources do not state a value, write `null` (not 0 and not an estimate).

**Formats.** Times are ISO 8601 in UTC with "Z". Event IDs use the full VTEC form, for example `KXXX.FF.W.0001` (office, phenomenon, significance, number). Percentiles are the published 0-1 values with 4 decimals. Lists are in any order.

Work in five steps. Fill the matching part of `assessment.json` (`case_id`: "case_16") at each step.

## Step 1: Understand the question (`stage1`)
- `place`: write exactly "Marshall County, Alabama"
- `decision_time_utc`
- `window_end_utc`: the latest scheduled end among the Flash Flood Warnings in effect for the place; if none, the decision time plus 6 hours.

## Step 2: Gather evidence (`stage2`)
- `evidence_used`: every product or dataset you used, each as `{"issuer": ..., "product_type": ..., "issue_utc": ...}`; for a dataset give its name as `product_type` and `null` as `issue_utc` (for example `{"issuer": "CDC/ATSDR", "product_type": "SVI 2022", "issue_utc": null}`).

## Step 3: Check the evidence (`stage3`)
- `verification_notes`: list of notes: which products and values you used and any doubts about them.

## Step 4: Analysis (`stage4`)
- `flash_flood_warnings_in_effect`, `flood_advisories_in_effect`: event IDs in effect whose area includes the place (`[]` if none).
- `flood_watch_in_effect` (true or false) and `flood_watch_event_id`.
- `warning_expires_utc`: the latest scheduled end among those Flash Flood Warnings (`null` if none).
- `county_fully_in_warning`: true if the warnings in effect cover the whole county, false if only part.

In `stage4.svi`: `svi_data_year`, `acs_period` (for example "2014-2018"), `limited_english_people` and `limited_english_people_moe`, `limited_english_percent` (1 decimal) and `limited_english_moe_percentage_points`, `limited_english_state_percentile` (among Alabama counties) and `limited_english_national_percentile` (among all United States counties).
- `interpretation`: two or three plain sentences.

## Step 5: Public story (`story.md`, 180-350 words, plain language)
Say that this is a historical replay. Give the warning and how long it runs, the limited-English share and count with its uncertainty and data year, and what that means for translated alerts. Say what is not known, what people should do, and list your sources with their issue times.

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