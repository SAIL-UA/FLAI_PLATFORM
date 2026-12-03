# Case 18: Dallas County flood history and the alerts in effect

**Situation.** It is 10:30 p.m. CDT on Friday, September 13, 2024. A Dallas County, Alabama planner asks: "Based on historical flood event records in Dallas County, have recent floods here been more commonly river floods or flash floods, and does that match what today's alerts suggest (river stage vs short-duration rain)?"

**Rules.** This is a historical replay, not a live alert. Use only information that existed at the decision time: National Weather Service (NWS) products issued at or before it, and the NOAA NCEI Storm Events database as published by then. Recent means the years 2020-2023; a river flood is a Storm Events record of type Flood, a flash flood one of type Flash Flood, in the county. Do not use later events or present-day data. If the sources do not state a value, write `null` (not 0 and not an estimate).

**Formats.** Times are ISO 8601 in UTC with "Z". Event IDs use the full VTEC form, for example `KXXX.FF.W.0001` (office, phenomenon, significance, number). Percentiles are the published 0-1 values with 4 decimals. Lists are in any order.

Work in five steps. Fill the matching part of `assessment.json` (`case_id`: "case_18") at each step.

## Step 1: Understand the question (`stage1`)
- `place`: write exactly "Dallas County, Alabama"
- `decision_time_utc`
- `history_period`: the years counted, as `YYYY-YYYY`.

## Step 2: Gather evidence (`stage2`)
- `evidence_used`: every product or dataset you used, each as `{"issuer": ..., "product_type": ..., "issue_utc": ...}`; for a dataset give its name as `product_type` and `null` as `issue_utc` (for example `{"issuer": "CDC/ATSDR", "product_type": "SVI 2022", "issue_utc": null}`).

## Step 3: Check the evidence (`stage3`)
- `verification_notes`: list of notes: which records and products you used and any doubts about them.

## Step 4: Analysis (`stage4`)
- `flash_flood_record_count`, `flood_record_count`: Storm Events records in the county over the period.
- `more_common`: `flash_flood`, `flood`, `equal` or `no_records`.
- `flash_flood_warnings_in_effect`, `flood_advisories_in_effect`: event IDs in effect whose area includes the place (`[]` if none).
- `flood_watch_in_effect` (true or false) and `flood_watch_event_id`.
- `river_flood_warning_in_effect`: true or false (a river Flood Warning for a gauge in the county).
- `current_threat_type`: what the alerts in effect point to: `short_duration_rain`, `river`, `both` or `none`.
- `history_comparison`: `matches`, `differs` or `no_records`.
- `interpretation`: two or three plain sentences.

## Step 5: Public story (`story.md`, 180-350 words, plain language)
Say that this is a historical replay. Give what the records show, what the alerts in effect show, and what people should do tonight. Say what is not known, what people should do, and list your sources with their issue times.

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