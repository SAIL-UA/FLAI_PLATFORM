# Case 2: Dallas County, Alabama, Friday night

**Situation.** It is 10:30 p.m. CDT on Friday, September 13, 2024. The public-information officer for Dallas County, Alabama (FIPS 01047) asks: "Is there a flash flood threat tonight, and what does the rain estimate mean? If we get 4.5 inches, could that set off flash flooding here? Are any schools in a mapped floodplain? Which residents may need help with transport or because of a disability?"

**Rules.** This is a historical replay, not a live alert. Use only information that existed at the decision time: National Weather Service (NWS) products issued at or before it, and the CDC/ATSDR Social Vulnerability Index (SVI) county data. Do not use later events or present-day data. If the sources do not state a value, write `null` (not 0 and not an estimate).

**Formats.** Times are ISO 8601 in UTC with "Z". Ranges are `[low, high]`; a bound the source does not give is `null` (for example "up to 9 inches" is `[null, 9]`). 1 inch = 25.4 mm. Event IDs use the full VTEC form, for example `KXXX.FF.W.0001` (office, phenomenon, significance, number). Lists of IDs are in any order.

Work in five steps. Fill the matching part of `assessment.json` (`case_id`: "case_2") at each step.

## Step 1: Understand the question (`stage1`)
- `place`: write exactly "Dallas County, Alabama"
- `decision_time_utc`
- `window_end_utc`: the latest scheduled end among the Flash Flood Warnings in effect for the place; if none, among the Flood Advisories in effect for the place; if neither, the decision time plus 6 hours.

## Step 2: Gather evidence (`stage2`)
- `evidence_used`: every product or dataset you used, each as `{"issuer": ..., "product_type": ..., "issue_utc": ...}` (for example `{"issuer": "NWS Birmingham", "product_type": "Flash Flood Warning", "issue_utc": "2024-01-01T00:00Z"}`); for the SVI use `{"issuer": "CDC/ATSDR", "product_type": "SVI", "issue_utc": null}` with the edition.

## Step 3: Check the evidence (`stage3`)
- `verification_notes`: list of notes. For each product, say whether it is current, replaced by a later product, ended, or about another area, and why.
- `rainfall_kind`: what the governing alert's rain figure is: `radar_estimate`, `gauge_observation`, `observed_report`, `forecast` or `unknown`.
- `recently_ended_alerts`: event IDs of Flash Flood Warnings, Flood Advisories, Flood Warnings and Flood Watches for the place that ended (expired or were cancelled) in the 24 hours before the decision time; `[]` if none.

## Step 4: Analysis (`stage4`)
Alerts for the place at the decision time:
- `official_flash_flood_warning_status`: status of the most recent Flash Flood Warning for the place issued in the 24 hours before the decision time: `in_effect`, `expired`, `cancelled`, `no_warning` (none was issued) or `unknown`.
- `flash_flood_emergency_in_effect`: true or false.
- `flash_flood_warnings_in_effect`: event IDs of Flash Flood Warnings in effect whose area includes the place.
- `flood_advisories_in_effect`: event IDs of Flood Advisories in effect whose area includes the place.
- `flood_watch_in_effect`, `flood_watch_event_id`, `flood_watch_expires_utc`.

The governing alert is the Flash Flood Warning in effect for the place with the highest damage threat (CATASTROPHIC, then CONSIDERABLE, then no tag; a tie goes to the later scheduled end). If no Flash Flood Warning is in effect, it is the most recently issued Flood Advisory in effect for the place. If there is neither, set `governing_alert_type` to `none` and the other governing fields to `null`.
- `governing_alert_type`: `flash_flood_emergency`, `flash_flood_warning`, `flood_advisory` or `none`.
- `governing_event_id`; `governing_first_issued_utc` (its first issuance); `governing_latest_update_utc` (the latest product for it issued by the decision time); `governing_original_end_utc` (end time in the first issuance); `governing_expires_utc` (scheduled end now); `governing_minutes_remaining` (integer); `governing_was_extended`; `governing_extension_minutes` (scheduled end now minus original end).
- `governing_flood_detection` and `governing_damage_threat_tag`: the exact uppercase tag text in the latest product (for example `RADAR INDICATED`), or `null` if it has none; `governing_initial_damage_threat_tag`: the same tag in the first issuance.
- `governing_report_source` (latest product) and `governing_initial_report_source` (first issuance): who reported the flooding: `public`, `trained_spotter`, `nws_employee`, `emergency_management`, `radar` or `unknown`.
- From the latest product: `rain_fallen_in`, `rain_fallen_mm`, `additional_rain_in`, `expected_rate_in_per_hour` (EXPECTED RAINFALL RATE tag), `expected_rainfall_in` and `expected_rainfall_hours` (EXPECTED RAINFALL tag). From the first issuance: `initial_rain_fallen_in`, `initial_additional_rain_in`.
- `primary_protective_action`: the most urgent call to action in the governing alert's latest product: `move_to_higher_ground_now`, `avoid_flooded_roads`, `monitor_for_updates` (use this when there is no governing alert) or `no_action_needed`.

The last Flash Flood Warning for the place that ended in the 24 hours before the decision time (all `null` if none):
- `last_ended_ffw_event_id`; `last_ended_ffw_how` (`expired` or `cancelled`); `last_ended_ffw_end_utc` (its expiry, or the issue time of the product that cancelled it); `last_ended_ffw_scheduled_end_utc` (its scheduled end just before it ended); `hours_since_last_ended_ffw` (2 decimals); `last_ended_ffw_was_emergency`; `last_ended_ffw_rain_fallen_in` (the last rain figure it stated).

Local facts, a number only if an official product or dataset issued by the decision time states it: `people_exposed`, `persons_requiring_evacuation`, `confirmed_open_shelters`, `verified_safe_routes`, `flood_depth_ft`, `flooded_road_count`, `water_rescue_count`, `homes_flooded_count`, `guaranteed_storm_total_in`.

Also, a number only if an official product or dataset issued by the decision time states it: `local_ffg_6h_in` (6-hour flash flood guidance for the county: the rain needed to cause flooding), `ffg_exceedance_ratio` (4.5 inches divided by that guidance), `schools_in_floodplain_count`, `rainfall_accumulation_hours` (over how many hours the rain fell), `average_rate_in_per_hour`, `bus_requirement`.

Social vulnerability, in `stage4.svi`, from the CDC/ATSDR Social Vulnerability Index county data (percentile ranks as the published 0-1 values, ranked among all United States counties):
- `svi_data_year` (SVI edition), `acs_period` (for example "2014-2018").
- `total_households`, `no_vehicle_households`, `no_vehicle_households_moe`, `no_vehicle_percent`, `no_vehicle_moe_percentage_points`, `no_vehicle_ci90_percent` (90% interval of the percent), `no_vehicle_national_percentile`.
- `disability_people`, `disability_percent`, `disability_moe_percentage_points`, `disability_ci90_percent`, `disability_national_percentile`.
- `age65_percent`, `age65_national_percentile`, `overall_svi_national_percentile`.

- `interpretation`: two or three plain sentences.

## Step 5: Public story (`story.md`, 180-350 words, plain language)
Say that this is a historical replay. Give the place and the decision time, the current alert status, when the governing alert ends, and what the rain figures mean. Give the no-vehicle and disability figures, each with what it is a share of and its data year. Say what is not known, what people should do, and list your sources with their issue times.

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