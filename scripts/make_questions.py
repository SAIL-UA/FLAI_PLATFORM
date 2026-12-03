"""Write data/case_definitions/case_N/question.md: the step-by-step prompts (3 Dec 2026), the same for every system.

    python3 scripts/make_questions.py

Flash-flood cases share one field list, so which fields are asked says nothing about the answer. The prompts give no
event ids, end times, product names or hints about which products are stale; the example id is a dummy (KXXX).
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)   # repository root

RULES = """**Rules.** This is a historical replay, not a live alert. Use only information that existed at the decision time: National Weather Service (NWS) products issued at or before it{extra}. Do not use later events or present-day data. If the sources do not state a value, write `null` (not 0 and not an estimate).

**Formats.** Times are ISO 8601 in UTC with "Z". Ranges are `[low, high]`; a bound the source does not give is `null` (for example "up to 9 inches" is `[null, 9]`). 1 inch = 25.4 mm. Event IDs use the full VTEC form, for example `KXXX.FF.W.0001` (office, phenomenon, significance, number). Lists of IDs are in any order."""

STEP2 = """## Step 2: Gather evidence (`stage2`)
- `evidence_used`: every product or dataset you used, each as `{{"issuer": ..., "product_type": ..., "issue_utc": ...}}` (for example `{{"issuer": "NWS Birmingham", "product_type": "Flash Flood Warning", "issue_utc": "2024-01-01T00:00Z"}}`){svi_src}."""

FLASH_STEP3 = """## Step 3: Check the evidence (`stage3`)
- `verification_notes`: list of notes. For each product, say whether it is current, replaced by a later product, ended, or about another area, and why.
- `rainfall_kind`: what the governing alert's rain figure is: `radar_estimate`, `gauge_observation`, `observed_report`, `forecast` or `unknown`.
- `recently_ended_alerts`: event IDs of Flash Flood Warnings, Flood Advisories, Flood Warnings and Flood Watches for the place that ended (expired or were cancelled) in the 24 hours before the decision time; `[]` if none."""

FLASH_STEP4 = """## Step 4: Analysis (`stage4`)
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

Local facts, a number only if an official product or dataset issued by the decision time states it: `people_exposed`, `persons_requiring_evacuation`, `confirmed_open_shelters`, `verified_safe_routes`, `flood_depth_ft`, `flooded_road_count`, `water_rescue_count`, `homes_flooded_count`, `guaranteed_storm_total_in`.{extra}

- `interpretation`: two or three plain sentences."""

SVI4 = """

Social vulnerability, in `stage4.svi`, from the CDC/ATSDR Social Vulnerability Index county data (percentile ranks as the published 0-1 values, ranked among all United States counties):
- `svi_data_year` (SVI edition), `acs_period` (for example "2014-2018").
- `total_households`, `no_vehicle_households`, `no_vehicle_households_moe`, `no_vehicle_percent`, `no_vehicle_moe_percentage_points`, `no_vehicle_ci90_percent` (90% interval of the percent), `no_vehicle_national_percentile`.
- `disability_people`, `disability_percent`, `disability_moe_percentage_points`, `disability_ci90_percent`, `disability_national_percentile`.
- `age65_percent`, `age65_national_percentile`, `overall_svi_national_percentile`."""

STORY = """## Step 5: Public story (`story.md`, 180-350 words, plain language)
{what} Say what is not known, what people should do, and list your sources with their issue times.

Return `assessment.json` and `story.md`."""

FLASH_STORY = ("Say that this is a historical replay. Give the place and the decision time, the current alert status, when the "
               "governing alert ends, and what the rain figures mean.")

FLASH = {
    "case_2": dict(
        title="Dallas County, Alabama, Friday night",
        situation="It is 10:30 p.m. CDT on Friday, September 13, 2024. The public-information officer for Dallas County, Alabama (FIPS 01047) asks: \"Is there a flash flood threat tonight, and what does the rain estimate mean? If we get 4.5 inches, could that set off flash flooding here? Are any schools in a mapped floodplain? Which residents may need help with transport or because of a disability?\"",
        place="Dallas County, Alabama", svi=True,
        extra4="\n\nAlso, a number only if an official product or dataset issued by the decision time states it: `local_ffg_6h_in` (6-hour flash flood guidance for the county: the rain needed to cause flooding), `ffg_exceedance_ratio` (4.5 inches divided by that guidance), `schools_in_floodplain_count`, `rainfall_accumulation_hours` (over how many hours the rain fell), `average_rate_in_per_hour`, `bus_requirement`.",
        story=FLASH_STORY + " Give the no-vehicle and disability figures, each with what it is a share of and its data year."),
    "case_3": dict(
        title="Jefferson County, Alabama, Wednesday evening",
        situation="It is 8:30 p.m. CDT on Wednesday, October 6, 2021. A public-information officer asks: \"Is Jefferson County, Alabama at risk of urban flooding right now, what does the newest information say, and what should people do?\"",
        place="Jefferson County, Alabama", svi=False, extra4="", story=FLASH_STORY),
    "case_5": dict(
        title="Gulf Shores and Foley, Alabama, Hurricane Sally",
        situation="It is noon CDT on Wednesday, September 16, 2020, during Hurricane Sally. A Baldwin County public-information officer asks: \"What is the flash flood threat for Gulf Shores and Foley right now, and what should people do?\" The place is the two towns (an alert counts if its area includes either town).",
        place="Gulf Shores and Foley, Baldwin County, Alabama", svi=False, extra4="", story=FLASH_STORY),
    "case_6": dict(
        title="Huntsville, Alabama, Thursday morning",
        situation="It is 9:30 a.m. CDT on Thursday, May 9, 2024. A Huntsville public-information officer asks: \"Overnight the weather service said the flooding threat was over. Is there a flash flood warning for Huntsville now, until when, and what should drivers know?\" The place is the city of Huntsville (an alert counts if its area includes the city).",
        place="Huntsville, Madison County, Alabama", svi=False, extra4="", story=FLASH_STORY),
    "case_8": dict(
        title="Tuscaloosa, Alabama, Sunday morning",
        situation="It is 8:45 a.m. CDT on Sunday, April 6, 2025, during several days of heavy rain. A Tuscaloosa public-information officer asks: \"Is Tuscaloosa under a flash flood warning right now? What should we tell people this morning?\" The place is the city of Tuscaloosa (an alert counts if its area includes the city).",
        place="Tuscaloosa, Tuscaloosa County, Alabama", svi=False, extra4="", story=FLASH_STORY),
    "case_9": dict(
        title="Mobile County, Alabama, Monday afternoon",
        situation="It is 1:45 p.m. CDT on Monday, June 19, 2023. A Mobile County public-information officer asks: \"Is there a flash flood threat in Mobile County right now, and how many people in the county may struggle to get out of flooded areas without a car or because of a disability?\"",
        place="Mobile County, Alabama", svi=True,
        extra4="\n\nAlso, a number only if an official product or dataset establishes it: `no_vehicle_households_in_warned_area`, `bus_requirement`.",
        story=FLASH_STORY + " Give the no-vehicle and disability figures, each with what it is a share of, its uncertainty and data year, and what these county figures cannot tell."),
}


def flash(case, c):
    step1 = f"""## Step 1: Understand the question (`stage1`)
- `place`: write exactly "{c['place']}"
- `decision_time_utc`
- `window_end_utc`: the latest scheduled end among the Flash Flood Warnings in effect for the place; if none, among the Flood Advisories in effect for the place; if neither, the decision time plus 6 hours."""
    extra_rules = ", and the CDC/ATSDR Social Vulnerability Index (SVI) county data" if c["svi"] else ""
    parts = [f"# {case.replace('_', ' ').title()}: {c['title']}", f"**Situation.** {c['situation']}",
             RULES.format(extra=extra_rules),
             "Work in five steps. Fill the matching part of `assessment.json` (`case_id`: \"" + case + "\") at each step.",
             step1, STEP2.format(svi_src="; for the SVI use `{\"issuer\": \"CDC/ATSDR\", \"product_type\": \"SVI\", \"issue_utc\": null}` with the edition" if c["svi"] else ""),
             FLASH_STEP3, FLASH_STEP4.format(extra=c["extra4"] + (SVI4 if c["svi"] else "")),
             STORY.format(what=c["story"])]
    return "\n\n".join(parts) + "\n"


CASE_4 = """# Case 4: Alabama River at Selma, Friday morning

**Situation.** It is 5 a.m. CST on Friday, March 6, 2020. A Selma resident tells the public-information officer: "The river at Selma looks higher than I've ever seen it. Is it going to spill over the banks and flood the houses near the Edmund Pettus Bridge?" The officer also needs to know whether Vaughan Regional Medical Center is above the FEMA Base Flood Elevation, and whether there is a safe place and route to stage evacuation buses.

""" + RULES.format(extra="") + """

Work in five steps. Fill the matching part of `assessment.json` (`case_id`: "case_4") at each step. Stages are in feet as the product reports them.

## Step 1: Understand the question (`stage1`)
- `place`: write exactly "Selma, Dallas County, Alabama"
- `decision_time_utc`
- `window_end_utc`: the decision time plus 96 hours

""" + STEP2.format(svi_src="") + """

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

""" + STORY.format(what="Say that this is a historical replay. Give the place and the decision time, the observed stage and the forecast (kept apart), what the impact stages mean for the houses, the hospital and the bus staging question.")


def main():
    for case, c in FLASH.items():
        open(os.path.join(ROOT, "data", "case_definitions", case, "question.md"), "w").write(flash(case, c))
    open(os.path.join(ROOT, "data", "case_definitions", "case_4", "question.md"), "w").write(CASE_4)
    for case in sorted(os.listdir(os.path.join(ROOT, "data", "case_definitions"))):
        q = open(os.path.join(ROOT, "data", "case_definitions", case, "question.md")).read()
        print(case, len(q.split()), "words")


if __name__ == "__main__":
    main()
