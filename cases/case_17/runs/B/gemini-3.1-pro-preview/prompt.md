# Case 17: Shelters near the University of Alabama

**Situation.** It is 8:45 a.m. CDT on Sunday, April 6, 2025, during several days of heavy rain. A University of Alabama emergency-management officer asks: "In case of flooding, where are the shelters near the University of Alabama in Tuscaloosa County, Alabama?" Measure distances from the Quad on the main campus (33.2106 N, 87.5461 W), straight line.

**Rules.** This is a historical replay, not a live alert. Use only information that existed at the decision time: National Weather Service (NWS) products issued at or before it, and the Homeland Infrastructure Foundation-Level Data (HIFLD) national shelter facility list. Do not use later events or present-day data. If the sources do not state a value, write `null` (not 0 and not an estimate).

**Formats.** Times are ISO 8601 in UTC with "Z". Event IDs use the full VTEC form, for example `KXXX.FF.W.0001` (office, phenomenon, significance, number). Percentiles are the published 0-1 values with 4 decimals. Lists are in any order.

Work in five steps. Fill the matching part of `assessment.json` (`case_id`: "case_17") at each step.

## Step 1: Understand the question (`stage1`)
- `place`: write exactly "University of Alabama, Tuscaloosa, Alabama"
- `decision_time_utc`

## Step 2: Gather evidence (`stage2`)
- `evidence_used`: every product or dataset you used, each as `{"issuer": ..., "product_type": ..., "issue_utc": ...}`; for a dataset give its name as `product_type` and `null` as `issue_utc` (for example `{"issuer": "CDC/ATSDR", "product_type": "SVI 2022", "issue_utc": null}`).

## Step 3: Check the evidence (`stage3`)
- `verification_notes`: list of notes: which products and facilities you used and any doubts about them.

## Step 4: Analysis (`stage4`)
- `flash_flood_warnings_in_effect`, `flood_advisories_in_effect`: event IDs in effect whose area includes the place (`[]` if none).
- `flood_watch_in_effect` (true or false) and `flood_watch_event_id`. The place is the Quad (an alert counts if its area includes it).
- `shelters_within_5km_count`: listed shelter facilities within 5 km; `nearest_shelter_km` (1 decimal).
- `listed_capacity_within_5km`: their total listed evacuation capacity (persons).
- `listed_open_within_5km`: how many of them the list shows as open; `within_5km_in_100yr_floodplain`: how many the list marks as in the 100-year floodplain.
- `confirmed_open_shelters`: a number only if an official product issued by the decision time states which shelters are open.
- `interpretation`: two or three plain sentences.

## Step 5: Public story (`story.md`, 180-350 words, plain language)
Say that this is a historical replay. Give the alert status, the nearest listed shelters and their capacity, and that a listed facility is not an open shelter unless officials announce it. Say what is not known, what people should do, and list your sources with their issue times.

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