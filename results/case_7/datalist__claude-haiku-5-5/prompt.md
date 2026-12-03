# Case 7: Tombigbee River at Demopolis

**Situation.** It is 10 a.m. CST on Wednesday, March 6, 2019, during a Tombigbee River flood. A Marengo County, Alabama public-information officer asks: "How close is the Tombigbee River to flooding at Demopolis right now? Is it still flooding, how fast is it going down, when will it be back below flood stage, and are the riverside cabins still flooding?"

**Rules.** This is a historical replay, not a live alert. Use only information that existed at the decision time: National Weather Service (NWS) products issued at or before it. Do not use later events or present-day data. If the sources do not state a value, write `null` (not 0 and not an estimate).

**Formats.** Times are ISO 8601 in UTC with "Z". Event IDs use the full VTEC form, for example `KXXX.FF.W.0001` (office, phenomenon, significance, number). Percentiles are the published 0-1 values with 4 decimals. Lists are in any order. Stages are in feet as the product reports them.

Work in five steps. Fill the matching part of `assessment.json` (`case_id`: "case_7") at each step.

## Step 1: Understand the question (`stage1`)
- `place`: write exactly "Demopolis, Marengo County, Alabama"
- `decision_time_utc`
- `window_end_utc`: the scheduled end of the flood warning in the latest product (`null` if none).

## Step 2: Gather evidence (`stage2`)
- `evidence_used`: every product or dataset you used, each as `{"issuer": ..., "product_type": ..., "issue_utc": ...}`; for a dataset give its name as `product_type` and `null` as `issue_utc` (for example `{"issuer": "CDC/ATSDR", "product_type": "SVI 2022", "issue_utc": null}`).

## Step 3: Check the evidence (`stage3`)
- `verification_notes`: list of notes. For each product, say whether it is current, replaced, or about another gauge, and why.
- `gauge_id` (NWS location identifier, for example `XXXA1`), `warning_event_id`, `selected_product_issued_utc` (the product you rely on for the latest observation and forecast).
- `bulletin_age_minutes` (decision time minus that product's issue time) and `observed_age_minutes` (decision time minus its observation time).

## Step 4: Analysis (`stage4`)
- `latest_stage_ft`, `latest_observation_utc` (latest product); `prior_stage_ft`, `prior_observation_utc` (the product just before it); `observed_change_ft` (latest minus prior); `observation_interval_hours`; `average_observed_change_ft_per_hour` (change divided by interval, 3 decimals).
- `river_trend`: `rising`, `falling` or `steady`.
- `flood_stage_ft`, `above_flood_stage_ft`; `current_category`, `previous_product_category` (the product just before) and `forecast_category`, lowercase in the products' words.
- `crest_already_occurred` (true or false); `crest_time_encoded_utc` (H-VTEC crest time); `crest_stage_ft` (the crest stage, if a product states it); `forecast_crest_ft` (`null` if no crest is forecast).
- `fall_below_flood_stage_encoded_utc` (H-VTEC, latest product) and `previous_fall_below_encoded_utc` (the product just before); `fall_below_revision_minutes` (latest minus previous); `hours_until_fall_below` (from the decision time, integer).
- `current_flood_warning` (true or false), `warning_end_utc`, `warning_minutes_remaining` (integer).
- `conditional_impact_levels_ft`: the stages named in the impact statements, ascending; `stage_below_lowest_impact_level_ft` (lowest impact stage minus the latest stage).
- `moderate_flood_stage_ft`, `gauge_water_surface_elevation_ft`, `cabins_flooded_count`: a number only if a product states it.
- `interpretation`: two or three plain sentences.

## Step 5: Public story (`story.md`, 180-350 words, plain language)
Say that this is a historical replay. Give the observed stage and trend, the categories, when the river is expected to fall below flood stage and when the warning ends, what the impact stages mean for the cabins, and what is not known. Say what is not known, what people should do, and list your sources with their issue times.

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