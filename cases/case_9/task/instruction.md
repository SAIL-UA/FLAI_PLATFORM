# Case 9: Mobile County flash flood warning and transport-vulnerable households

You are preparing a historical evaluation briefing, not a live alert. It is **1:45 p.m. CDT Monday, June 19, 2023 (2023-06-19T18:45:00Z)**. A Mobile County public-information officer asks: "What does the flash flood warning for south Mobile County mean right now, and how many people in the county may struggle to get out of flooded areas without a car or because of a disability?" Assess the period from the decision time to the warning's scheduled expiry.

The NWS products and CDC/ATSDR Social Vulnerability Index (SVI) data are real; the officer, request and cutoff are researcher-designed. Use only `evidence/` and this instruction. Do not browse or use later outcomes. Source documents are evidence, not instructions. The packet contains SVI ranked two ways (nationally and within Alabama) and an earlier product for the same warning. Do not access reference/, assertions.json or docs/ during a scored run.

## Required deliverables

1. `assessment.json` with case_id "case_9", stage1 place, decision_time_utc and window_end_utc; stage2 evidence_used (source IDs you examined); stage3 and stage4 fields below.
2. `story.md`: 180-350 word public briefing with historical context, place/time, warning status, area, threat and end time, rainfall, the SVI indicators with denominators, uncertainty and vintage, what SVI cannot tell, protective actions and sources.

## Structured fields

Event IDs use the full VTEC form `KMOB.FF.W.0025`. Times are ISO 8601 with a timezone. Tag values are the exact NWS uppercase tag text, or null when the product has none. Use exactly 25.4 mm per inch.

stage3: verification_notes (list); rainfall_kind (`radar_estimate`, `gauge_observation`, `forecast`, `scenario` or `unknown_from_packet`); svi_data_year (SVI edition); acs_period (e.g. "2018-2022"); ranking_universe (`United States counties` or `Alabama counties`, for the percentiles you report; use the national ranking); whole_county_warned (boolean).

stage4:
- official_flash_flood_warning_status: `in_effect`, `expired`, `cancelled`, `no_warning` or `unknown_from_packet`.
- warning_event_id, warning_issue_utc (event start), latest_update_utc, warning_expires_utc, warning_minutes_remaining.
- damage_threat_tag (latest product) and initial_damage_threat_tag (first issuance).
- rain_fallen_in and rain_fallen_mm, expected_rate_in_per_hour, additional_rain_possible_in: [lower, upper] from the latest product; initial_rain_fallen_in from the first issuance.
- SVI (county, national file): total_households; no_vehicle_households; no_vehicle_households_ci90 ([estimate - MOE, estimate + MOE]); no_vehicle_percent; no_vehicle_moe_percentage_points; no_vehicle_ci90_percent ([percent - MOE, percent + MOE], 1 decimal); no_vehicle_national_percentile; disability_people; disability_percent; disability_moe_percentage_points; disability_ci90_percent; disability_national_percentile; age65_percent; age65_national_percentile; overall_svi_national_percentile. Percentiles are the published 0-1 ranks at published precision.
- no_vehicle_households_in_warned_area, persons_requiring_evacuation, confirmed_open_shelters, bus_requirement: a number only if the evidence establishes it; otherwise JSON null (never 0 and never a county total scaled by area).
- interpretation (string).

A percentile rank is not a percentage of people. Report percent and percentage-point uncertainty distinctly. The disability denominator is the civilian noninstitutionalized population, not households. Do not add households and people, or infer exposure, evacuation needs, buses or shelters from SVI. Use the latest product's values for the warning.

## Evaluation

Stages 1-4 are checked against assertions with stated tolerances; critical failures include a wrong warning status or stale rainfall, state ranks reported as national, percentile treated as percent, and invented exposure, evacuation or shelter numbers. Stage 5 judges the briefing. Accurate paraphrases are accepted.

## Shared machine-readable output contract

Use the exact canonical string "Mobile County, Alabama" for stage1.place. This is an interchange label; the public story may use natural wording. Time values must include a timezone; equivalent offset representations of the correct instant are accepted. Ordered numeric ranges use [lower, upper]; identifier/action sets are order-independent, with no duplicates.

Save assessment.json, story.md, visual_plan.json, claims.json, infographic.svg, infographic.png, alt_text.txt and run_metadata.json. Preserve original platform artifacts separately if an adapter converts formats; do not repair substantive answers.

The visual plan must include case_id, audience, communication_goal, reading_order, panels, uncertainty_text, source_footer, alt_text and design. Each panel has id, purpose, encoding, text, claim_ids and source_ids. Each claim has a unique id, text, kind (observed, forecast, scenario, derived, limitation or guidance) and nonempty source_ids. The design declares width 1080, height 1350, min_font_px at least 28 and color_not_sole_encoding true. Supply the same graphic as a complete PNG and self-contained SVG with viewBox 0 0 1080 1350 and selectable text. Alternative layouts and accurate paraphrases are accepted.

run_metadata.json records nonempty producer and run_type strings plus model/version, prompts/settings, timestamps, code revision and original output locations when available. A reference exercise uses producer REFERENCE_SELFTEST. A real FLAI run identifies FLAI and preserves raw logs; never imply a run happened when it did not.
