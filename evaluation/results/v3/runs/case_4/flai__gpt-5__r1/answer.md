Selma, Dallas County, Alabama belongs to Timezone: America/Chicago (Central Time)
Edmund Pettus Bridge, Selma belongs to Timezone: America/Chicago (Central Time)
Vaughan Regional Medical Center, Selma belongs to Timezone: America/Chicago (Central Time)

assessment.json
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
        "issuer": "NWS Birmingham (KBMX)",
        "product": "Flood Statement for Alabama River at Selma (SELA1)",
        "vtec_event_id": "KBMX.FL.W.0067",
        "issued_utc": "2020-03-06T10:28:00+00:00"
      },
      {
        "issuer": "NWS Birmingham (KBMX)",
        "product": "Flood Statement (previous update) for Alabama River at Selma (SELA1)",
        "vtec_event_id": "KBMX.FL.W.0067",
        "issued_utc": "2020-03-06T05:26:00+00:00"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "Used the latest KBMX Flood Statement issued 2020-03-06 10:28Z.",
      "Latest observed stage 46.1 ft at 2020-03-06 09:00Z; prior stage 44.7 ft at 2020-03-06 04:00Z from the preceding 05:26Z product.",
      "Crest timing decoded from H-VTEC: 200310T0500Z (early Tuesday morning).",
      "Impact statements are thresholds, not confirmed current impacts."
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
    "forecast_timing": "early Tuesday morning",
    "forecast_crest_time_encoded_utc": "2020-03-10T05:00:00+00:00",
    "actual_crest_time_utc": null,
    "forecast_above_flood_stage_ft": 6.5,
    "forecast_minus_observed_ft": 5.4,
    "forecast_revision_ft": 0.1,
    "additional_rises_possible": true,
    "current_flood_warning": true,
    "warning_end_utc": null,
    "conditional_impact_levels_ft": [50.0, 52.0],
    "moderate_flood_stage_ft": null,
    "major_flood_stage_ft": null,
    "gauge_water_surface_elevation_ft": null,
    "stage_is_property_water_depth": false,
    "houses_at_risk_count": null,
    "vaughan_above_bfe": null,
    "safe_shelter_route": null,
    "interpretation": "Minor flooding is ongoing at Selma with the river 1.1 ft above flood stage and rising. NWS forecasts a crest near 51.5 ft early Tue, implying moderate flooding with flooding of low-lying areas in Selmont and East Selma at ~50 ft and broader neighborhood flooding around 52 ft. Exact parcel impacts, hospital BFE clearance, and specific safe routes are not established by the available data."
  }
}

story.md
5:00 a.m. CST Fri Mar 6, 2020 — Selma, Alabama (historical snapshot through 6:00 a.m. CDT Tue Mar 10)

Situation overview
A Flood Warning is in effect for the Alabama River at Selma. Residents are asking about homes near the Edmund Pettus Bridge and Vaughan Regional Medical Center access.

What the data shows (observations vs. forecast)
- Observed river stage at Selma (SELA1) was 46.1 ft at 3:00 a.m. Fri (minor flooding; flood stage 45.0 ft). Source: NWS KBMX Flood Statement, issued 4:28 a.m. CST Mar 6, 2020.
- The river is forecast to continue rising to near 51.5 ft by early Tuesday morning (Mar 10); additional rises may be possible thereafter. Moderate flooding is forecast. H-VTEC crest time: 200310T0500Z. Source: same bulletin.
- Recent trend: up 1.4 ft in 5 hours (from 44.7 ft at 10:00 p.m. Thu to 46.1 ft at 3:00 a.m. Fri), based on the 11:26 p.m. CST Mar 5 update and the 4:28 a.m. CST Mar 6 update.

Local implications
- NWS impact thresholds: at 50.0 ft, low-lying areas of Selmont, West Selmont, and East Selma flood; portions of County Road 17 become inundated and water enters yards in the Blackwell Bend area. At 52.0 ft, most of Cahaba and large portions of Selmont and East Selma flood. Source: KBMX Flood Statement, 4:28 a.m. CST.
- Homes near the Edmund Pettus Bridge: East Selma is explicitly mentioned in the NWS impact statements at 50–52 ft. If your home sits on low ground near the riverbank by the bridge, be prepared for yard/low-area inundation if/when the stage reaches around 50 ft. Exact parcel elevations and depths are not established here; the river stage is a gauge reading, not property water depth.
- Vaughan Regional Medical Center (1015 Medical Center Parkway): site elevation is about 170 ft, below the county median (183.73 ft). A FEMA Base Flood Elevation cross-section on the Alabama River is 119.7 ft NAVD88 (cross-section I), but it’s several miles from the hospital; cross-section BFEs are not a site determination. We cannot confirm BFE clearance or designate specific evacuation routes from these data. Plan routes that avoid low-lying riverfront roads; note potential impacts to CR 17 near Blackwell Bend as levels approach 50 ft.

Uncertainties
- The Warning has no stated end time; “additional rises may be possible thereafter.” Daylight saving time begins early Sunday; times after that are CDT.

Protective actions
- Stay informed via NWS Birmingham river statements. Avoid flooded roads: Turn Around, Don’t Drown. Prepare to move vehicles/supplies from low areas and identify alternate access well before the river approaches 50 ft.

Sources
- NWS Birmingham Flood Statement, Alabama River at Selma (SELA1), issued 4:28 a.m. CST Fri Mar 6, 2020; prior update 11:26 p.m. CST Thu Mar 5, 2020.