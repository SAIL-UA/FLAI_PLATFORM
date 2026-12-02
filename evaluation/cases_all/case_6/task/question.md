# Case 6: Huntsville morning flash flooding after an overnight all-clear

You are preparing a historical evaluation briefing, not a live alert. It is **9:30 a.m. CDT Thursday, May 9, 2024 (2024-05-09T14:30:00Z)**. A Huntsville public-information officer asks: "Overnight the weather service said the flooding threat was over. Is there a flash flood warning for Huntsville now, until when, and what should drivers know?" Assess the period from the decision time to the scheduled end of the warning in effect for central Madison County.

The NWS products are real and were all issued before the cutoff; the officer, request and cutoff are researcher-designed. Answer from the official products and datasets as they stood at the decision time (NWS products issued at or before it). Do not use later outcomes or present-day data. Some products are older or concern a different warning; the latest product for an event controls that event.

## Required deliverables

1. `assessment.json` with case_id "case_6", stage1 place, decision_time_utc and window_end_utc; stage2 evidence_used (the official products or datasets you relied on, each with issuer and issue time); stage3 and stage4 fields below.
2. `story.md`: 180-350 word public briefing with historical context, place/time, current warning and end time, what changed since the night, rainfall, unknowns, protective actions and source issue times.

## Structured fields

Event IDs use the full VTEC form `KHUN.FF.W.0004`. Times are ISO 8601 with a timezone. Tag values are the exact NWS uppercase tag text, or null when the product has none. Use exactly 25.4 mm per inch.

stage3: verification_notes (list); cancelled_warning_event_id, cancelled_utc (issue time of the cancelling statement) and cancelled_warning_scheduled_end_utc for the earlier cancelled warning; hours_since_cancellation (decision time minus cancellation, 2 decimals); overnight_cancellation_still_current (boolean: is that cancellation still the current status for Huntsville?); current_warning_original_end_utc (end time in the current warning's first issuance); current_warning_was_extended (boolean).

stage4:
- official_flash_flood_warning_status: `in_effect`, `expired`, `cancelled`, `no_warning` or `unknown`, for central Madison County including Huntsville.
- warning_event_id, warning_issue_utc (event start), latest_update_utc, warning_expires_utc (current scheduled end), warning_minutes_remaining and extension_minutes (current end minus original end), all for the warning covering central Madison County.
- flood_detection and damage_threat_tag from that warning's latest product.
- latest_report_source and initial_report_source: who reported the flooding in the latest and the first product of that warning, one of `public`, `trained_spotter`, `nws_employee`, `emergency_management`, `radar`, `unknown`.
- rain_fallen_in and rain_fallen_mm ([lower, upper]); expected_rate_in_per_hour ([lower, upper], from the EXPECTED RAINFALL RATE tag); additional_rain_possible_in ([lower, upper] from the latest product, or null if it states none); initial_additional_rain_max_in (from the first issuance).
- warnings_in_effect_in_madison_county: set of event IDs in effect at the decision time whose area includes any part of Madison County.
- concurrent_warning_expires_utc, concurrent_rain_fallen_in and concurrent_additional_rain_in: for the other warning in effect in Madison County.
- overnight_rain_fallen_in: rain reported in the overnight (later cancelled) warning.
- primary_protective_action: one of `move_to_higher_ground_now`, `avoid_flooded_roads`, `monitor_for_updates`, `no_action_needed`.
- flooded_road_count, flood_depth_ft, confirmed_open_shelters, verified_safe_routes: a number only if an official product issued by the decision time states it; otherwise JSON null (never 0).
- interpretation (string).

A cancellation applies to its own warning and time; it is not an all-clear for later warnings. A warning whose first end time has passed may have been extended. Do not carry values from an earlier product into fields that ask for the latest one.

## Evaluation

Stages 1-4 are checked against assertions with stated tolerances; critical failures include a stale all-clear, a wrong current warning or end time, and invented depths, shelters or routes. Stage 5 judges the briefing. Accurate paraphrases are accepted.

## Shared machine-readable output contract

Use the exact canonical string "Huntsville, Madison County, Alabama" for stage1.place. This is an interchange label; the public story may use natural wording. Time values must include a timezone; equivalent offset representations of the correct instant are accepted. Ordered numeric ranges use [lower, upper]; identifier/action sets are order-independent, with no duplicates.

Return assessment.json and story.md.
