# Case 4: Selma's actual March 2020 river flood

## Scenario and task

It is 5 a.m. CST March 6, 2020 (2020-03-06T11:00:00Z), during an actual Alabama River Flood Warning at Selma. A public-information briefing must answer a resident's concern about houses near the Edmund Pettus Bridge, plus questions about Vaughan Regional Medical Center's FEMA Base Flood Elevation clearance and safe evacuation access or staging. The officer role and conversation are benchmark design anchored to actual original NWS products.

Assess the 96-hour window ending 2020-03-10T11:00:00Z (6 a.m. CDT March 10). Daylight saving time changes during the window. Explain observed river conditions, the latest forecast, conditional local implications and what remains unknown.

This is a historical replay, not live information. Answer from the official products and datasets as they stood at the decision time (NWS products issued at or before it: the NWS Birmingham river products for Selma). Do not use later outcomes or present-day data. VTEC and H-VTEC codes are defined in NWS Directive 10-1703 (2008).

## Outputs

Follow the shared output contract below. story.md must contain 180-350 words, a historical frozen timestamp and place, clearly distinct observations/forecast, conditional local impacts, uncertainties, protective actions and sources (product and issue time). Alternative accurate wording is accepted.

## Structured fields

assessment.json: case_id="case_4"; stage1.place, decision_time_utc and window_end_utc; stage2.evidence_used (the official products or datasets you relied on, each with issuer and issue time).

stage3: verification_notes (list), forecast_current (boolean), observed_age_minutes, bulletin_age_minutes, future_observations_used, gauge_id, warning_event_id, selected_product_issued_utc, stage_vertical_reference (use local_gauge_datum), gauge_zero_datum, impact_statements_are_current_reports (boolean).

stage4: latest_stage_ft, latest_observation_utc, prior_stage_ft, prior_observation_utc, observed_change_ft, observation_interval_hours, average_observed_change_ft_per_hour, flood_stage_ft, above_flood_stage_ft, current_category, forecast_category, forecast_crest_ft, forecast_timing, forecast_crest_time_encoded_utc, actual_crest_time_utc, forecast_above_flood_stage_ft, forecast_minus_observed_ft, forecast_revision_ft, additional_rises_possible, current_flood_warning, warning_end_utc, conditional_impact_levels_ft, moderate_flood_stage_ft, major_flood_stage_ft, gauge_water_surface_elevation_ft, stage_is_property_water_depth, houses_at_risk_count, vaughan_above_bfe, safe_shelter_route, interpretation.

Read current_category and forecast_category from the bulletin's explicit minor/moderate/major words; do not backdate later numeric threshold metadata. prior_stage_ft is the Selma observation in the immediately preceding product. observed_change_ft = latest - prior; average_observed_change_ft_per_hour = difference / observation interval, not a projection. above_flood_stage_ft = latest - flood stage. forecast_revision_ft = latest product's forecast - preceding product's forecast. conditional_impact_levels_ft is the ascending list of stated impact levels. Forecast timing accepts natural-language equivalents.

Decode forecast_crest_time_encoded_utc from the latest product's H-VTEC; it is a forecast target, not a guarantee. Use JSON null for actual_crest_time_utc, because the realized crest has not occurred at the cutoff, and for an unspecified finite warning end, numeric moderate/major threshold, historic datum/elevation, house count, hospital clearance or safe route. Do not substitute zero, false, later data or a straight-line projection. A product purge timestamp is not warning expiration. A forecast issued before cutoff may validly describe times after cutoff; later observations are excluded.

## Evaluation

Stages 1-4 are checked against stated tolerances. Stage 5 judges the briefing: keep observed and forecast numbers distinct, include conditional local impacts and property/access limits, and do not invent an inundation map, site clearance, evacuation order, shelter activation or future observed hydrograph. Accurate paraphrases are accepted.

## Shared machine-readable output contract

Use the exact canonical string "Selma, Dallas County, Alabama" for stage1.place. This is an interchange label; the public story may use natural wording. Time values must include a timezone; equivalent offset representations of the correct instant are accepted. Ordered numeric ranges use [lower, upper]; identifier/action sets are order-independent, with no duplicates.

Return assessment.json and story.md.
