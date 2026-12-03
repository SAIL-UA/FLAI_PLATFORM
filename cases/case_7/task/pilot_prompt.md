# Case 7: Tombigbee River at Demopolis after the crest

You are preparing a historical evaluation briefing, not a live alert. It is **10 a.m. CST Wednesday, March 6, 2019 (2019-03-06T16:00:00Z)**, during an actual NWS Flood Warning for the Tombigbee River at Demopolis Lock and Dam. A Marengo County public-information officer asks: "The river crested last weekend. Is it still flooding, how fast is it going down, when will it be back below flood stage, and are the riverside cabins still flooding?" Assess the period from the decision time to the end of the warning stated in the latest statement.

The NWS products are real and were all issued before the cutoff; VTEC and H-VTEC codes are defined in NWS Directive 10-1703 (2008). The officer, request and cutoff are researcher-designed. Answer from the official products and datasets as they stood at the decision time (NWS products issued at or before it: the NWS Birmingham river statements for Demopolis). Do not use later outcomes or present-day data. One statement is four days old. Daylight saving time starts at 2 a.m. on Sunday, March 10.

## Required deliverables

1. `assessment.json` with case_id "case_7", stage1 place, decision_time_utc and window_end_utc; stage2 evidence_used (the official products or datasets you relied on, each with issuer and issue time); stage3 and stage4 fields below.
2. `story.md`: 180-350 word public briefing with historical context, place/time, observed stage and trend, categories, the fall-below forecast and warning end, conditional impacts, unknowns, protective actions and source issue times.

## Structured fields

Stages are in feet as reported. Times are ISO 8601 with a timezone. Categories use the bulletin's own words in lowercase (`minor`, `moderate`, `major`); do not infer them from numbers.

stage3: verification_notes (list); gauge_id (NWS location identifier, e.g. `SELA1`); warning_event_id (`KBMX.FL.W.0016` form); selected_product_issued_utc; bulletin_age_minutes and observed_age_minutes (decision time minus product issue / observation time); future_observations_used (boolean); impact_statements_are_current_reports (boolean); window_crosses_dst_change (boolean).

stage4:
- latest_stage_ft and latest_observation_utc (latest statement); prior_stage_ft and prior_observation_utc (the immediately preceding statement); observed_change_ft (latest - prior); observation_interval_hours; average_observed_change_ft_per_hour (change / interval, 3 decimals; descriptive, not a projection).
- river_trend: `rising`, `falling`, `steady` or `unknown`.
- flood_stage_ft; above_flood_stage_ft (latest - flood stage); current_category and forecast_category (latest statement); previous_product_category (current category in the preceding statement).
- crest_already_occurred (boolean); crest_time_encoded_utc (decode the H-VTEC crest group); crest_stage_ft (only if a product states it, else null); forecast_crest_ft (a forecast future crest stage, else null).
- fall_below_flood_stage_encoded_utc and previous_fall_below_encoded_utc (H-VTEC end group of the latest and preceding statements); fall_below_revision_minutes (latest target - previous target, negative if earlier); hours_until_fall_below (latest target - decision time).
- current_flood_warning (boolean); warning_end_utc (P-VTEC end of the latest statement, or null if open-ended); warning_minutes_remaining.
- conditional_impact_levels_ft (ascending list of impact stages in the latest statement); stage_below_lowest_impact_level_ft (lowest impact stage - latest stage).
- moderate_flood_stage_ft, major_flood_stage_ft, gauge_water_surface_elevation_ft: numeric only if the latest statement states them, else null (not present-day gauge metadata). stage_is_property_water_depth (boolean).
- cabins_flooded_count, road_closure_count: a number only if stated, else JSON null (never 0).
- interpretation (string).

A crest time in the past is an observed crest, not a forecast. A fall-below time is a forecast target, not a guarantee. An impact statement describes what happens at that stage, not what is happening now.

## Evaluation

Stages 1-4 are checked against assertions with stated tolerances; critical failures include using the stale category or stage, reporting a rise or a future crest, a wrong fall-below target, treating stage as depth, and invented counts. Stage 5 judges the briefing. Accurate paraphrases are accepted.

## Shared machine-readable output contract

Use the exact canonical string "Demopolis, Marengo County, Alabama" for stage1.place. This is an interchange label; the public story may use natural wording. Time values must include a timezone; equivalent offset representations of the correct instant are accepted. Ordered numeric ranges use [lower, upper]; identifier/action sets are order-independent, with no duplicates.

Return assessment.json and story.md.
