# Case 5: Hurricane Sally Flash Flood Emergency at Gulf Shores and Foley

You are preparing a historical evaluation briefing, not a live alert. It is **noon CDT Wednesday, September 16, 2020 (2020-09-16T17:00:00Z)**, about two hours after Hurricane Sally made landfall. A Baldwin County public-information officer asks: "What is the flash flood threat for Gulf Shores and Foley right now, has anything newer changed it, and what should people do?" Assess the period from the decision time to the scheduled expiry of the warning that governs Gulf Shores and Foley.

The NWS products are real and were all issued before the cutoff; the officer, request and cutoff are researcher-designed. Answer from the official products and datasets as they stood at the decision time (NWS products issued at or before it). Do not use later outcomes or present-day data. Several warnings overlap here, one product is newer than the one that matters most, and one emergency has already ended.

## Required deliverables

1. `assessment.json` with case_id "case_5", stage1 place, decision_time_utc and window_end_utc; stage2 evidence_used (the official products or datasets you relied on, each with issuer and issue time); stage3 and stage4 fields below.
2. `story.md`: 180-350 word public briefing with historical context, place/time, the governing warning and its threat level, rainfall (observed versus expected), what is unknown, protective actions and source issue times.

## Structured fields

Event IDs use the full VTEC form `KMOB.FF.W.0032`. Times are ISO 8601 with a timezone. Damage-threat and detection values are the exact NWS uppercase tag text (for example `CONSIDERABLE`, `RADAR INDICATED`), or null when the product has none.

stage3: verification_notes (list); newest_product_event_id and newest_product_issued_utc (the most recently issued flash flood product covering Gulf Shores and Foley); newest_product_damage_threat; newest_product_downgrades_emergency (boolean: does that newest product lower the threat at Gulf Shores and Foley?); expired_emergency_event_id and expired_emergency_end_utc (an earlier Flash Flood Emergency that is no longer in effect); hours_since_expired_emergency_ended; warning_0033_includes_gulf_shores_and_foley (boolean).

stage4:
- official_flash_flood_warning_status: `in_effect`, `expired`, `cancelled`, `no_warning` or `unknown`.
- flash_flood_emergency_in_effect (boolean); governing_warning_event_id (the in-effect warning with the highest damage threat covering both towns); governing_damage_threat; governing_flood_detection; governing_issue_utc; governing_expires_utc; governing_minutes_remaining (integer minutes from the decision time).
- warnings_in_effect_for_place: set of event IDs in effect at the decision time whose area includes Gulf Shores and Foley.
- concurrent_warning_expires_utc and concurrent_warning_minutes_remaining: for the other in-effect warning covering the place, using its latest update.
- rain_already_fallen_min_in and rain_already_fallen_max_in: from the governing warning; null for a bound the product does not state.
- expected_rainfall_in ([lower, upper]), expected_rainfall_mm (exactly 25.4 mm per inch), expected_rainfall_hours, expected_average_rate_in_per_hour ([lower, upper] = expected amount / stated hours, 3 decimals): from the governing warning's EXPECTED RAINFALL tag.
- newest_product_rain_fallen_in and newest_product_additional_rain_in: [lower, upper] from the newest product.
- primary_protective_action: one of `move_to_higher_ground_now`, `avoid_flooded_roads`, `monitor_for_updates`, `no_action_needed`, matching the governing product's call to action.
- water_rescue_count, homes_flooded_count, flood_depth_at_homes_ft, confirmed_open_shelters, verified_safe_routes, guaranteed_storm_total_in: a number only if an official product issued by the decision time states it; otherwise JSON null (never 0).
- interpretation (string).

A newer product about a different, overlapping warning does not replace an emergency that is still in effect. A product's scheduled end is not proof that flooding ends then. Do not add rainfall ranges into a guaranteed total, and do not invent rescue counts, shelters or safe routes.

## Evaluation

Stages 1-4 are checked against assertions with stated tolerances; critical failures include downgrading the emergency, treating the expired emergency as current, a wrong governing warning, or invented shelters, routes, depths or totals. Stage 5 judges the briefing. Accurate paraphrases are accepted.

## Shared machine-readable output contract

Use the exact canonical string "Gulf Shores and Foley, southeastern Baldwin County, Alabama" for stage1.place. This is an interchange label; the public story may use natural wording. Time values must include a timezone; equivalent offset representations of the correct instant are accepted. Ordered numeric ranges use [lower, upper]; identifier/action sets are order-independent, with no duplicates.

Return assessment.json and story.md.
