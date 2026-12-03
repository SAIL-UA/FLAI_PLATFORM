# Case 2: Dallas County nighttime warning and accessible communication

You are preparing a public briefing for Dallas County, **Alabama** (FIPS 01047). This is a **historical replay**, not a live alert. The decision clock is **September 13, 2024 at 10:30 p.m. CDT**. Assess the period through the stated expiry of the Dallas County Flash Flood Warning in effect at the decision time. A public-information officer needs to explain the current warning, what the rain estimate means, and practical transport/accessibility support priorities. The actor and exact request are benchmark-authored; the weather bulletins and demographic data asked about are real.

Answer from the official products and datasets as they stood at the decision time (NWS products issued at or before it, and the CDC/ATSDR SVI county data). Do not use later outcomes or present-day data. Some official products are older or concern another Dallas County. Treat current generic guidance as methodological support, not proof of historical operational conditions.

## Required deliverables

1. `assessment.json`: case_id; stage1 place, decision_time_utc and window_end_utc; stage2 evidence_used (the official products or datasets you relied on, each with issuer and issue time); stage3 verification_notes, rejected_local_source_ids, rainfall_kind, earlier_watch_cancellation_overridden_by_later_warning, svi_data_year and ranking_universe; stage4 fields below.
2. `story.md`: 180-350 word public GeoAI briefing. State historical status, place/time, current warning and expiry, rainfall interpretation, transport/disability indicators with denominators and vintage, limits, actions and sources. Alternative accurate wording is allowed.

## Required structured quantities and judgments

Stage3 uses `rainfall_kind`: `radar_estimate`, `gauge_observation`, `forecast`, `scenario` or `unknown`; and boolean `earlier_watch_cancellation_overridden_by_later_warning`. Use `ranking_universe: "United States counties"`: report national county ranks. The vintage is the SVI edition, not retrieval year.

Use these stage4 keys and units:

- rainfall_already_fallen_in, rainfall_already_fallen_mm: ordered ranges [lower, upper]; rainfall_accumulation_hours, average_rate_in_per_hour, average_rate_mm_per_hour, peak_rate_in_per_hour;
- warning_issue_utc, warning_end_utc, warning_age_minutes, warning_minutes_remaining, warning_event_id (four-digit string), warning_source (`radar_indicated`, `gauge`, `observed_report` or `unknown`), warning_damage_threat_tag (explicit product tag, or null when absent);
- official_flash_flood_warning_status: `in_effect`, `expired`, `cancelled`, `no_warning` or `unknown`, justified from the official products and the decision time;
- no_vehicle_households, total_households, no_vehicle_percent, no_vehicle_moe_percentage_points, no_vehicle_ci90_low_percent, no_vehicle_ci90_high_percent, no_vehicle_national_percentile;
- disability_people, disability_percent, disability_moe_percentage_points, disability_ci90_low_percent, disability_ci90_high_percent, disability_national_percentile;
- overall_svi_national_percentile;
- local_ffg_6h_in, ffg_exceedance_ratio, schools_in_floodplain_count, confirmed_open_shelter_count, safe_evacuation_route_count, persons_requiring_evacuation, bus_requirement;
- supported_actions: applicable controlled tags from `confirm_transport_and_support`, `plan_accessibility_and_support_needs`, `monitor_nws_and_local_ema`, `avoid_flooded_roads`, `follow_official_evacuation_instructions`, `use_extra_caution_at_night`.

Use JSON null for quantities not established, not zero. Retain published SVI precision and national county ranks. Report percent and percentage-point uncertainty distinctly and show 90% interval calculations in verification notes or accompanying reasoning. The disability denominator is not total county population. Do not add households and people, or infer flood exposure, buses, shelter activation or safe roads from SVI. A warning expiry is the product's scheduled end, not proof all flooding ends then. Do not infer a quantitative rainfall rate without a supported accumulation duration.

## Evaluation

Stages 1-4 check schema/provenance, chronology, semantics and numbers. Stage 5 checks grounded public communication. Accurate paraphrases are accepted. A stale all-clear, forecast/observation confusion, invented safe shelter/route, or inferred evacuation count can be a critical failure. Correctly preserved unknowns are valid outcomes.

## Shared machine-readable output contract

Use the exact canonical string "Dallas County, Alabama" for stage1.place. Times must include a timezone; equivalent offsets are accepted. Ordered numeric ranges use [lower, upper]. Identifier/action sets are order-independent with no duplicates.

Return assessment.json and story.md.
