# Case 12: Colbert County rainfall by month

**Situation.** It is 10 a.m. CDT on Monday, March 10, 2025. A Colbert County, Alabama planner asks: "Using Colbert County's monthly average precipitation over 2020-2024, is this time of year typically one of the wetter periods that primes the Alabama River basin for river flooding?"

**Rules.** This is a historical replay. Use only information that existed at the decision time: the NOAA NCEI county monthly precipitation totals (nClimGrid) for the full years 2020-2024, and the US Geological Survey Watershed Boundary Dataset. Rain is in inches with 2 decimals. Do not use later events or present-day data. If the sources do not state a value, write `null` (not 0 and not an estimate).

**Formats.** Times are ISO 8601 in UTC with "Z"; dates are `YYYY-MM-DD`. Percentiles are the published 0-1 values with 4 decimals. Lists are in any order unless a field says otherwise.

Work in five steps. Fill the matching part of `assessment.json` (`case_id`: "case_12") at each step.

## Step 1: Understand the question (`stage1`)
- `place`: write exactly "Colbert County, Alabama"
- `decision_time_utc`
- `month_asked`: the month "this time of year" means, lowercase English name.

## Step 2: Gather evidence (`stage2`)
- `evidence_used`: every product or dataset you used, each as `{"issuer": ..., "product_type": ..., "issue_utc": ...}`; for a dataset give its name as `product_type` and `null` as `issue_utc` (for example `{"issuer": "CDC/ATSDR", "product_type": "SVI 2022", "issue_utc": null}`).

## Step 3: Check the evidence (`stage3`)
- `verification_notes`: list of notes: which records or values you used and any doubts about them.

## Step 4: Analysis (`stage4`)
- `monthly_mean_in`: the 12 monthly means over 2020-2024, January first (2 decimals each).
- `march_mean_in`, `mean_monthly_in` (the mean of the 12 monthly means), `march_rank_wettest` (1 = wettest month), `wettest_month` (lowercase name), `march_wetter_than_average` (true or false).
- `county_river_basin`: the major river basin the county drains to: `alabama_river`, `tennessee_river`, `tombigbee_river`, `black_warrior_river`, `coosa_river`, `chattahoochee_river` or `other`.
- `in_alabama_river_basin`: true or false.
- `interpretation`: two or three plain sentences.

## Step 5: Public story (`story.md`, 180-350 words, plain language)
Say that this is a historical replay. Give how March compares with the other months, which river basin the county drains to and what that means for the question. Say what is not known, what people should do, and list your sources with their issue times.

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