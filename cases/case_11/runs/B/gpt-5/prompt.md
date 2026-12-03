# Case 11: Tuscaloosa County rain in October 2024

**Situation.** It is 10 a.m. CST on Tuesday, November 12, 2024. A Tuscaloosa County, Alabama extension agent asks: "How much rain fell in Tuscaloosa County in October 2024, and how does that compare with recent Octobers?"

**Rules.** This is a historical replay. Use only information that existed at the decision time: the NOAA NCEI county monthly precipitation totals (nClimGrid) as published by then. Rain is in inches with 2 decimals; 1 inch = 25.4 mm. Do not use later events or present-day data. If the sources do not state a value, write `null` (not 0 and not an estimate).

**Formats.** Times are ISO 8601 in UTC with "Z"; dates are `YYYY-MM-DD`. Percentiles are the published 0-1 values with 4 decimals. Lists are in any order unless a field says otherwise.

Work in five steps. Fill the matching part of `assessment.json` (`case_id`: "case_11") at each step.

## Step 1: Understand the question (`stage1`)
- `place`: write exactly "Tuscaloosa County, Alabama"
- `decision_time_utc`
- `period_month`: the month asked about, as `YYYY-MM`.

## Step 2: Gather evidence (`stage2`)
- `evidence_used`: every product or dataset you used, each as `{"issuer": ..., "product_type": ..., "issue_utc": ...}`; for a dataset give its name as `product_type` and `null` as `issue_utc` (for example `{"issuer": "CDC/ATSDR", "product_type": "SVI 2022", "issue_utc": null}`).

## Step 3: Check the evidence (`stage3`)
- `verification_notes`: list of notes: which records or values you used and any doubts about them.

## Step 4: Analysis (`stage4`)
- `precip_in` and `precip_mm` (1 decimal): the county total for the month.
- `october_mean_2020_2023_in`: the mean October total over 2020-2023 (2 decimals).
- `percent_of_mean` (integer) and `drier_than_mean` (true or false).
- `interpretation`: two or three plain sentences.

## Step 5: Public story (`story.md`, 180-350 words, plain language)
Say that this is a historical replay. Give the total in inches and millimetres, the comparison with recent Octobers, and what a county average hides. Say what is not known, what people should do, and list your sources with their issue times.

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