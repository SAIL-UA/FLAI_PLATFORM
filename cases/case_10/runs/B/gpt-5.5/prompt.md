# Case 10: Jefferson County flood events in 2024

**Situation.** It is 10 a.m. CDT on Monday, June 2, 2025. A Jefferson County, Alabama emergency-management planner writing the annual hazard report asks: "How many flood events were recorded in 2024 in Jefferson County?"

**Rules.** This is a historical replay. Use only information that existed at the decision time: the NOAA National Centers for Environmental Information (NCEI) Storm Events database as published by then. A flood event is one Storm Events record of type Flood or Flash Flood in the county. Do not use later events or present-day data. If the sources do not state a value, write `null` (not 0 and not an estimate).

**Formats.** Times are ISO 8601 in UTC with "Z"; dates are `YYYY-MM-DD`. Percentiles are the published 0-1 values with 4 decimals. Lists are in any order unless a field says otherwise.

Work in five steps. Fill the matching part of `assessment.json` (`case_id`: "case_10") at each step.

## Step 1: Understand the question (`stage1`)
- `place`: write exactly "Jefferson County, Alabama"
- `decision_time_utc`
- `period_year`: the calendar year asked about (integer).

## Step 2: Gather evidence (`stage2`)
- `evidence_used`: every product or dataset you used, each as `{"issuer": ..., "product_type": ..., "issue_utc": ...}`; for a dataset give its name as `product_type` and `null` as `issue_utc` (for example `{"issuer": "CDC/ATSDR", "product_type": "SVI 2022", "issue_utc": null}`).

## Step 3: Check the evidence (`stage3`)
- `verification_notes`: list of notes: which records or values you used and any doubts about them.

## Step 4: Analysis (`stage4`)
- `flood_event_count`: number of flood events (Flood plus Flash Flood records) that began in the year.
- `flash_flood_event_count`, `flood_type_event_count`: the same split by record type.
- `episode_count`: number of distinct storm episodes those records belong to.
- `event_dates`: the distinct local begin dates, as a list.
- `most_recent_event_date`.
- `interpretation`: two or three plain sentences.

## Step 5: Public story (`story.md`, 180-350 words, plain language)
Say that this is a historical replay. Give the count, how it splits by type, the dates, and what a Storm Events record does and does not count. Say what is not known, what people should do, and list your sources with their issue times.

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