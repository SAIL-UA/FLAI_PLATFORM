# Case 20: Tuscaloosa's lowest point and the Black Warrior crest

**Situation.** It is 10 a.m. CST on Tuesday, February 11, 2020, during a Black Warrior River flood. A Tuscaloosa public-information officer asks: "Is the lowest point in Tuscaloosa, Alabama, above the projected flood crest of the Black Warrior River?" Use the river forecast point at Tuscaloosa (Oliver Lock and Dam).

**Rules.** This is a historical replay, not a live alert. Use only information that existed at the decision time: National Weather Service (NWS) products issued at or before it, the US Geological Survey (USGS) gauge site data and USGS elevation data. Do not use later events or present-day data. If the sources do not state a value, write `null` (not 0 and not an estimate).

**Formats.** Times are ISO 8601 in UTC with "Z". Event IDs use the full VTEC form, for example `KXXX.FF.W.0001` (office, phenomenon, significance, number). Percentiles are the published 0-1 values with 4 decimals. Lists are in any order. Stages are in feet as the product reports them; elevations are feet above sea level.

Work in five steps. Fill the matching part of `assessment.json` (`case_id`: "case_20") at each step.

## Step 1: Understand the question (`stage1`)
- `place`: write exactly "Tuscaloosa, Tuscaloosa County, Alabama"
- `decision_time_utc`
- `window_end_utc`: the decision time plus 72 hours.

## Step 2: Gather evidence (`stage2`)
- `evidence_used`: every product or dataset you used, each as `{"issuer": ..., "product_type": ..., "issue_utc": ...}`; for a dataset give its name as `product_type` and `null` as `issue_utc` (for example `{"issuer": "CDC/ATSDR", "product_type": "SVI 2022", "issue_utc": null}`).

## Step 3: Check the evidence (`stage3`)
- `verification_notes`: list of notes. For each product, say whether it is current, replaced, or about another gauge, and why.
- `gauge_id` (NWS location identifier, for example `XXXA1`), `warning_event_id`, `selected_product_issued_utc` (the product you rely on for the latest observation and forecast).
- `bulletin_age_minutes` (decision time minus that product's issue time) and `observed_age_minutes` (decision time minus its observation time).

## Step 4: Analysis (`stage4`)
- `latest_stage_ft`, `latest_observation_utc` (latest product); `prior_stage_ft`, `prior_observation_utc` (the observation in the product just before it); `observed_change_ft` (latest minus prior).
- `flood_stage_ft`, `above_flood_stage_ft` (latest minus flood stage); `current_category` and `forecast_category` in the product's own words, lowercase (`minor`, `moderate`, `major`; `null` if the product gives none).
- `forecast_crest_ft` (`null` if no crest is forecast), `forecast_crest_time_encoded_utc` (decoded from the product's H-VTEC line; `null` if no crest is forecast), `fall_below_flood_stage_encoded_utc` (H-VTEC; `null` if not given).
- `current_flood_warning` (true or false), `warning_end_utc` (`null` if the warning runs until further notice).
- `conditional_impact_levels_ft`: the stages named in the product's impact statements, ascending.
- `gauge_datum_ft` and `gauge_datum_vertical` (the gauge's zero elevation and its vertical datum, for example `NAVD88`).
- `forecast_crest_elevation_ft`: the forecast crest as an elevation (crest stage plus gauge datum).
- `lowest_point_above_crest`: true or false.
- `interpretation`: two or three plain sentences.

## Step 5: Public story (`story.md`, 180-350 words, plain language)
Say that this is a historical replay. Give the observed stage and the forecast crest, what a stage means as an elevation here, the answer to the question, and what people in low areas near the river should do. Say what is not known, what people should do, and list your sources with their issue times.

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