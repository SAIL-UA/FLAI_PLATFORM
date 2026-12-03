# Case 21: Tombigbee River in Clarke County: shelters and hospitals

**Situation.** It is noon CST on Monday, February 17, 2020, during a Tombigbee River flood. A Clarke County, Alabama emergency manager asks: "Based on the inundation map for the Tombigbee River in Clarke County, are there any available shelters in the affected area? And are hospitals in this region at risk or likely to have issues?"

**Rules.** This is a historical replay, not a live alert. Use only information that existed at the decision time: National Weather Service (NWS) products issued at or before it, and the Homeland Infrastructure Foundation-Level Data (HIFLD) hospital and shelter facility lists. Do not use later events or present-day data. If the sources do not state a value, write `null` (not 0 and not an estimate).

**Formats.** Times are ISO 8601 in UTC with "Z". Event IDs use the full VTEC form, for example `KXXX.FF.W.0001` (office, phenomenon, significance, number). Percentiles are the published 0-1 values with 4 decimals. Lists are in any order. Stages are in feet as the products report them. A warning area is the polygon (LAT...LON) of a gauge's latest product.

Work in five steps. Fill the matching part of `assessment.json` (`case_id`: "case_21") at each step.

## Step 1: Understand the question (`stage1`)
- `place`: write exactly "Clarke County, Alabama"
- `decision_time_utc`
- `window_end_utc`: the decision time plus 72 hours.

## Step 2: Gather evidence (`stage2`)
- `evidence_used`: every product or dataset you used, each as `{"issuer": ..., "product_type": ..., "issue_utc": ...}`; for a dataset give its name as `product_type` and `null` as `issue_utc` (for example `{"issuer": "CDC/ATSDR", "product_type": "SVI 2022", "issue_utc": null}`).

## Step 3: Check the evidence (`stage3`)
- `verification_notes`: list of notes. For each product, say whether it is current, replaced, or about another gauge, and why.

## Step 4: Analysis (`stage4`)
For each of the two Tombigbee River forecast points on Clarke County's border, in `stage4.coffeeville` (near Coffeeville Dam) and `stage4.leroy` (near Leroy): `gauge_id` (for example `XXXA1`), `warning_event_id`, `selected_product_issued_utc`, `latest_stage_ft`, `latest_observation_utc`, `flood_stage_ft`, `above_flood_stage_ft`, `current_category` and `forecast_category` (lowercase, the product's words), `forecast_crest_ft`, `forecast_crest_time_encoded_utc` (H-VTEC), `current_flood_warning`, `warning_end_utc` (`null` if until further notice).

Then:
- `inundation_extent_in_products`: true if an official product issued by the decision time maps or states the flooded extent.
- `hospitals_in_county_count`, `hospitals_inside_warning_areas` (Clarke County hospitals inside either warning area).
- `shelters_in_county_count`, `shelters_inside_warning_areas` (Clarke County listed shelters inside either warning area).
- `hospitals_at_risk_stated`: true if an official product issued by the decision time says a hospital is at risk.
- `interpretation`: two or three plain sentences.

## Step 5: Public story (`story.md`, 180-350 words, plain language)
Say that this is a historical replay. Give both gauges' levels, categories and forecasts, that no inundation map exists in the products, what the facility lists show, and what people near the river should do. Say what is not known, what people should do, and list your sources with their issue times.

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