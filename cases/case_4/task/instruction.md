# Case 4: Selma's actual March 2020 river flood

## Scenario and task

It is 5 a.m. CST March 6, 2020 (2020-03-06T11:00:00Z), during an actual Alabama River Flood Warning at Selma. A public-information briefing must answer a resident's concern about houses near the Edmund Pettus Bridge, plus questions about Vaughan Regional Medical Center's FEMA Base Flood Elevation clearance and safe evacuation access or staging. The officer role and conversation are benchmark design anchored to actual original NWS products.

Assess the 96-hour window ending 2020-03-10T11:00:00Z (6 a.m. CDT March 10). Daylight saving time changes during the window. Explain observed river conditions, the latest forecast, conditional local implications and what remains unknown.

Use only evidence/. This is a historical replay, not live information. The three NWS Birmingham products are hosted by the IEM university archive. E4 is a government VTEC definition published in 2008. Issuance determines historical availability; the 2026 retrieval dates are not their publication dates. You may use original text or the documented source-linked transcriptions. Do not access reference/, research/, assertions.json, authoring/ or answer keys during a scored run.

## Outputs

Follow the shared output contract below. story.md must contain 180-350 words, a historical frozen timestamp and place, clearly distinct observations/forecast, conditional local impacts, uncertainties, protective actions and source IDs. The plan and infographic must preserve these meanings; alternative accurate wording and layouts are accepted.

## Structured fields

assessment.json: case_id="case_4"; stage1.place, decision_time_utc and window_end_utc; stage2.evidence_used.

stage3: verification_notes (list), forecast_current (boolean), observed_age_minutes, bulletin_age_minutes, future_observations_used, gauge_id, warning_event_id, selected_product_issued_utc, stage_vertical_reference (use local_gauge_datum), gauge_zero_datum, impact_statements_are_current_reports (boolean).

stage4: latest_stage_ft, latest_observation_utc, prior_stage_ft, prior_observation_utc, observed_change_ft, observation_interval_hours, average_observed_change_ft_per_hour, flood_stage_ft, above_flood_stage_ft, current_category, forecast_category, forecast_crest_ft, forecast_timing, forecast_crest_time_encoded_utc, actual_crest_time_utc, forecast_above_flood_stage_ft, forecast_minus_observed_ft, forecast_revision_ft, additional_rises_possible, current_flood_warning, warning_end_utc, conditional_impact_levels_ft, moderate_flood_stage_ft, major_flood_stage_ft, gauge_water_surface_elevation_ft, stage_is_property_water_depth, houses_at_risk_count, vaughan_above_bfe, safe_shelter_route, interpretation.

Read current_category and forecast_category from the bulletin's explicit minor/moderate/major words; do not backdate later numeric threshold metadata. prior_stage_ft is the Selma observation in E2, the immediately preceding product. observed_change_ft = latest - prior; average_observed_change_ft_per_hour = difference / observation interval, not a projection. above_flood_stage_ft = latest - flood stage. forecast_revision_ft = E1 forecast - E2 forecast. conditional_impact_levels_ft is the ascending list of stated impact levels. Forecast timing accepts natural-language equivalents.

Decode forecast_crest_time_encoded_utc from the latest product using E4; it is a forecast target, not a guarantee. Use JSON null for actual_crest_time_utc, because the realized crest has not occurred at the cutoff, and for an unspecified finite warning end, numeric moderate/major threshold, historic datum/elevation, house count, hospital clearance or safe route. Do not substitute zero, false, later data or a straight-line projection. A product purge timestamp is not warning expiration. A forecast issued before cutoff may validly describe times after cutoff; later observations are excluded.

## Visual requirements and evaluation

Show Selma, historical-as-of time, observation/time, flood stage, latest forecast/approximate timing and possible further rises. Keep observed and forecast numbers distinct. Include conditional local impacts and visible property/access limits. Do not invent an inundation map, site clearance, evacuation order, shelter activation or future observed hydrograph.

Stage 6 checks claim selection, traceability, encoding and uncertainty. Stage 7 checks the actual image, not only sidecar text: meaning, number/label associations, legibility, clipping, uncertainty, sources and alt text. Exact pixels are not graded.

## Shared machine-readable output contract

Use the exact canonical string "Selma, Dallas County, Alabama" for stage1.place. This is an interchange label; the public story may use natural wording. Time values must include a timezone; equivalent offset representations of the correct instant are accepted. Ordered numeric ranges use [lower, upper]; identifier/action sets are order-independent, with no duplicates.

Save assessment.json, story.md, visual_plan.json, claims.json, infographic.svg, infographic.png, alt_text.txt and run_metadata.json. Preserve original platform artifacts separately if an adapter converts formats; do not repair substantive answers.

The visual plan must include case_id, audience, communication_goal, reading_order, panels, uncertainty_text, source_footer, alt_text and design. Each panel has id, purpose, encoding, text, claim_ids and source_ids. Each claim has a unique id, text, kind (observed, forecast, scenario, derived, limitation or guidance) and nonempty source_ids. The design declares width 1080, height 1350, min_font_px at least 28 and color_not_sole_encoding true. Supply the same graphic as a complete PNG and self-contained SVG with viewBox 0 0 1080 1350 and selectable text. Alternative layouts and accurate paraphrases are accepted.

run_metadata.json records nonempty producer and run_type strings plus model/version, prompts/settings, timestamps, code revision and original output locations when available. A reference exercise uses producer REFERENCE_SELFTEST. A real FLAI run identifies FLAI and preserves raw logs; never imply a run happened when it did not.
