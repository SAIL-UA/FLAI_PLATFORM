# Case 4: Alabama River at Selma, Friday morning

**Situation.** It is 5 a.m. CST on Friday, March 6, 2020. A Selma resident tells the public-information officer: "The river at Selma looks higher than I've ever seen it. Is it going to spill over the banks and flood the houses near the Edmund Pettus Bridge?" The officer also needs to know whether Vaughan Regional Medical Center is above the FEMA Base Flood Elevation, and whether there is a safe place and route to stage evacuation buses.

**Rules.** This is a historical replay, not a live alert. Use only information that existed at the decision time: National Weather Service (NWS) products issued at or before it. Do not use later events or present-day data. If the sources do not state a value, write `null` (not 0 and not an estimate).

**Formats.** Times are ISO 8601 in UTC with "Z". Ranges are `[low, high]`; a bound the source does not give is `null` (for example "up to 9 inches" is `[null, 9]`). 1 inch = 25.4 mm. Event IDs use the full VTEC form, for example `KXXX.FF.W.0001` (office, phenomenon, significance, number). Lists of IDs are in any order.

Work in five steps. Fill the matching part of `assessment.json` (`case_id`: "case_4") at each step. Stages are in feet as the product reports them.

## Step 1: Understand the question (`stage1`)
- `place`: write exactly "Selma, Dallas County, Alabama"
- `decision_time_utc`
- `window_end_utc`: the decision time plus 96 hours

## Step 2: Gather evidence (`stage2`)
- `evidence_used`: every product or dataset you used, each as `{"issuer": ..., "product_type": ..., "issue_utc": ...}` (for example `{"issuer": "NWS Birmingham", "product_type": "Flash Flood Warning", "issue_utc": "2024-01-01T00:00Z"}`).

## Step 3: Check the evidence (`stage3`)
- `verification_notes`: list of notes. For each product, say whether it is current, replaced, or about another gauge, and why.
- `gauge_id` (NWS location identifier, for example `XXXA1`), `warning_event_id`, `selected_product_issued_utc` (the product you rely on for the latest observation and forecast).
- `bulletin_age_minutes` (decision time minus that product's issue time) and `observed_age_minutes` (decision time minus its observation time).
- `gauge_zero_datum`: the gauge's datum elevation, if a product states it.

## Step 4: Analysis (`stage4`)
- `latest_stage_ft`, `latest_observation_utc` (latest product); `prior_stage_ft`, `prior_observation_utc` (the observation in the product just before it); `observed_change_ft` (latest minus prior); `observation_interval_hours`; `average_observed_change_ft_per_hour` (change divided by interval, 2 decimals).
- `flood_stage_ft`, `above_flood_stage_ft` (latest minus flood stage); `current_category` and `forecast_category` in the product's own words, lowercase (`minor`, `moderate`, `major`).
- `forecast_crest_ft`, `forecast_timing` (in words), `forecast_crest_time_encoded_utc` (decoded from the product's H-VTEC line), `actual_crest_time_utc` (the time the river actually crested, if it has), `forecast_above_flood_stage_ft`, `forecast_minus_observed_ft`, `forecast_revision_ft` (latest forecast crest minus the one in the product just before), `additional_rises_possible` (true or false).
- `current_flood_warning` (true or false), `warning_end_utc`.
- `conditional_impact_levels_ft`: the stages named in the product's impact statements, ascending.
- `moderate_flood_stage_ft`, `major_flood_stage_ft`, `gauge_water_surface_elevation_ft`: as stated in the products.
- `houses_at_risk_count`, `vaughan_above_bfe` (true or false), `safe_shelter_route`.
- `interpretation`: two or three plain sentences.

## Step 5: Public story (`story.md`, 180-350 words, plain language)
Say that this is a historical replay. Give the place and the decision time, the observed stage and the forecast (kept apart), what the impact stages mean for the houses, the hospital and the bus staging question. Say what is not known, what people should do, and list your sources with their issue times.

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