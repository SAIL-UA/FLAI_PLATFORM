Selma, Dallas County, Alabama belongs to Timezone: America/Chicago (Central Time)  
Edmund Pettus Bridge, Selma, Alabama belongs to Timezone: America/Chicago (Central Time)  
Vaughan Regional Medical Center, Selma, Alabama belongs to Timezone: America/Chicago (Central Time)

## assessment.json

```json
{
  "case_id": "case_4",
  "stage1": {
    "place": "Selma, Dallas County, Alabama",
    "decision_time_utc": "2020-03-06T11:00:00+00:00",
    "window_end_utc": "2020-03-10T11:00:00+00:00"
  },
  "stage2": {
    "evidence_used": [
      {
        "type": "NWS Flood Statement",
        "issuer": "National Weather Service Birmingham, AL (KBMX)",
        "issue_time_utc": "2020-03-06T10:28:00+00:00",
        "event_id": "KBMX.FL.W.0067",
        "gauge_id": "SELA1",
        "description": "Latest in-effect Flood Statement for Alabama River at Selma as of the decision time."
      },
      {
        "type": "NWS Flood Statement",
        "issuer": "National Weather Service Birmingham, AL (KBMX)",
        "issue_time_utc": "2020-03-06T05:26:00+00:00",
        "event_id": "KBMX.FL.W.0067",
        "gauge_id": "SELA1",
        "description": "Immediately preceding Selma product used for prior observed stage and forecast revision."
      },
      {
        "type": "NWS Area Forecast Discussion",
        "issuer": "National Weather Service Birmingham, AL (KBMX)",
        "issue_time_utc": "2020-03-06T07:53:00+00:00",
        "description": "Weather context through the 96-hour window, including dry conditions Friday/Saturday and low-QPF showers Monday night to Tuesday morning."
      },
      {
        "type": "NWS Flood Watch",
        "issuer": "National Weather Service Birmingham, AL (KBMX)",
        "issue_time_utc": "2020-03-05T09:44:00+00:00",
        "description": "Prior flash flood watch noting saturated soils, recent 2 to 4 inches of rainfall, and additional 1 to 2.5 inches possible through Thursday morning; not in effect during the assessment window."
      },
      {
        "type": "Address elevation and critical infrastructure dataset",
        "issuer": "Provided dataset",
        "issue_time_utc": null,
        "description": "Address-level elevations for Edmund Pettus Bridge and Vaughan Regional Medical Center, and critical infrastructure records."
      },
      {
        "type": "FEMA Base Flood Elevation cross-section dataset",
        "issuer": "Provided FEMA-derived dataset",
        "issue_time_utc": null,
        "description": "Nearest-stream BFE cross-sections near Vaughan Regional Medical Center and Edmund Pettus Bridge; not a site-specific flood-zone determination."
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "Historical replay: only products issued at or before 2020-03-06T11:00:00+00:00 were used.",
      "The selected Selma product is the latest in-effect NWS Birmingham Flood Statement for KBMX.FL.W.0067, issued 2020-03-06T10:28:00+00:00.",
      "The latest observation was 46.1 ft at 2020-03-06T09:00:00+00:00; at the 2020-03-06T11:00:00+00:00 decision time, that observation was 120 minutes old.",
      "The bulletin was issued 32 minutes before the decision time.",
      "The prior Selma observation came from the immediately preceding product issued 2020-03-06T05:26:00+00:00: 44.7 ft at 2020-03-06T04:00:00+00:00.",
      "No observations or outcomes after the decision time were used.",
      "H-VTEC crest time 200310T0500Z was decoded as 2020-03-10T05:00:00+00:00; this is a forecast target, not proof of the realized crest.",
      "The product stated 'until further notice'; no finite warning end time was available.",
      "The product purge timestamp was not treated as a warning expiration.",
      "River stage is a gauge reading relative to the local gauge datum, not water depth at a house, road, bridge, or hospital.",
      "FEMA BFE cross-sections are nearby stream cross-sections, not a site survey for Vaughan Regional Medical Center; hospital BFE clearance is therefore not established by these data."
    ],
    "forecast_current": true,
    "observed_age_minutes": 120,
    "bulletin_age_minutes": 32,
    "future_observations_used": false,
    "gauge_id": "SELA1",
    "warning_event_id": "KBMX.FL.W.0067",
    "selected_product_issued_utc": "2020-03-06T10:28:00+00:00",
    "stage_vertical_reference": "local_gauge_datum",
    "gauge_zero_datum": null,
    "impact_statements_are_current_reports": false
  },
  "stage4": {
    "latest_stage_ft": 46.1,
    "latest_observation_utc": "2020-03-06T09:00:00+00:00",
    "prior_stage_ft": 44.7,
    "prior_observation_utc": "2020-03-06T04:00:00+00:00",
    "observed_change_ft": 1.4,
    "observation_interval_hours": 5,
    "average_observed_change_ft_per_hour": 0.28,
    "flood_stage_ft": 45.0,
    "above_flood_stage_ft": 1.1,
    "current_category": "minor",
    "forecast_category": "moderate",
    "forecast_crest_ft": 51.5,
    "forecast_timing": "near 51.5 feet by early Tuesday morning",
    "forecast_crest_time_encoded_utc": "2020-03-10T05:00:00+00:00",
    "actual_crest_time_utc": null,
    "forecast_above_flood_stage_ft": 6.5,
    "forecast_minus_observed_ft": 5.4,
    "forecast_revision_ft": 0.1,
    "additional_rises_possible": true,
    "current_flood_warning": true,
    "warning_end_utc": null,
    "conditional_impact_levels_ft": [
      50.0,
      52.0
    ],
    "moderate_flood_stage_ft": null,
    "major_flood_stage_ft": null,
    "gauge_water_surface_elevation_ft": null,
    "stage_is_property_water_depth": false,
    "houses_at_risk_count": null,
    "vaughan_above_bfe": null,
    "safe_shelter_route": null,
    "interpretation": "At 5:00 AM CST March 6, 2020, the Alabama River at Selma was already in minor flood at 46.1 ft, 1.1 ft above the 45.0-ft flood stage, and the latest NWS Birmingham forecast called for a continued rise to near 51.5 ft by early Tuesday morning with moderate flooding forecast and additional rises possible thereafter. Conditional impacts in the product began at 50.0 ft for low-lying Selmont, West Selmont and East Selma, portions of County Road 17, and yards of some residences in Blackwell Bend; at 52.0 ft, most of Cahaba and large portions of Selmont, West Selmont and East Selma were stated to flood. The data do not establish a house count near the Edmund Pettus Bridge, a site-specific water-surface elevation, Vaughan Regional Medical Center's BFE clearance, or a safe evacuation/shelter route."
  }
}
```

## story.md

```md
# Historical public-information briefing — Selma, Alabama  
**Frozen time:** 5:00 AM CST Friday, March 6, 2020, for the 96-hour window ending 6:00 AM CDT Tuesday, March 10.

**Observations:** The latest NWS Birmingham Flood Statement for the Alabama River at Selma, event **KBMX.FL.W.0067**, was issued at **4:28 AM CST March 6**. At **3:00 AM CST**, the Selma gauge **SELA1** read **46.1 ft**, which is **1.1 ft above** the **45.0 ft flood stage**. The immediately prior Selma product reported **44.7 ft at 10:00 PM CST March 5**, so the observed rise was **1.4 ft over 5 hours**, or **0.28 ft per hour**. That rate describes the past interval only; it is not a projection.

**Forecast:** NWS stated: “Minor flooding is occurring and Moderate flooding is forecast.” The river was forecast to continue rising to **near 51.5 ft by early Tuesday morning**; the H-VTEC crest target decodes to **2020-03-10T05:00:00Z**, or **midnight CDT Tuesday**, after the daylight-saving change. Additional rises were possible thereafter. The warning was **until further notice**, with no finite end time.

**Conditional local impacts:** If the river reaches **50.0 ft**, NWS said low-lying areas of **Selmont, West Selmont, and East Selma** flood; portions of **County Road 17** become inundated; and water enters yards of some residences in **Blackwell Bend**. At **52.0 ft**, most of **Cahaba** and large portions of **Selmont, West Selmont, and East Selma** flood. The bulletin does not give a house count near the Edmund Pettus Bridge.

**Vaughan Regional Medical Center:** The facility record lists **Vaughan Regional Medical Center - Parkway Campus at 1015 Medical Center Parkway, Selma**, elevation about **169.6–170.4 ft**. Nearby FEMA BFE cross-sections include Jones Creek **128.6 ft NAVD88** and Childers Creek Tributary **172.0 ft NAVD88**, but these are stream cross-sections, not a site survey; clearance above BFE and safe access routes are not established here.

**Protective actions:** Treat the Flood Warning as “take action.” Avoid flooded roads and barricades, do not drive into water, and use official local instructions for evacuation, staging, hospital access, and shelters.

**Sources:** NWS Birmingham Flood Statement **KBMX.FL.W.0067**, issued **2020-03-06T10:28Z**; prior Selma Flood Statement issued **2020-03-06T05:26Z**; NWS Birmingham Area Forecast Discussion issued **2020-03-06T07:53Z**; provided elevation, critical infrastructure, and FEMA BFE datasets.
```