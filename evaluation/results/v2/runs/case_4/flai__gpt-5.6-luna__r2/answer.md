Selma belongs to Timezone: America/Chicago (Central Time)  
Edmund Pettus Bridge, Selma belongs to Timezone: America/Chicago (Central Time)  
Vaughan Regional Medical Center, Selma belongs to Timezone: America/Chicago (Central Time)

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
        "product": "NWS Birmingham Flood Statement for the Alabama River at Selma, VTEC KBMX.FL.W.0067, event 0067",
        "issuer": "National Weather Service Birmingham (KBMX/BMX)",
        "issue_time_utc": "2020-03-06T10:28:00+00:00"
      },
      {
        "product": "Preceding NWS Birmingham Flood Statement for the Alabama River at Selma",
        "issuer": "National Weather Service Birmingham (KBMX/BMX)",
        "issue_time_utc": "2020-03-06T05:26:00+00:00"
      },
      {
        "product": "NWS Birmingham Area Forecast Discussion",
        "issuer": "National Weather Service Birmingham (KBMX/BMX)",
        "issue_time_utc": "2020-03-06T07:53:00+00:00"
      },
      {
        "product": "NWS Birmingham Flood Watch, FF.A.0007",
        "issuer": "National Weather Service Birmingham (KBMX/BMX)",
        "issue_time_utc": "2020-03-05T09:44:00+00:00"
      },
      {
        "product": "Address elevation, Vaughan Regional Medical Center and Edmund Pettus Bridge",
        "issuer": "Provided structured elevation dataset",
        "issue_time_utc": null
      },
      {
        "product": "Nearby FEMA cross-section base flood elevation records",
        "issuer": "Provided structured flood-elevation dataset",
        "issue_time_utc": null
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "This is a historical replay frozen at 2020-03-06T11:00:00Z; later observations and outcomes were excluded.",
      "The latest Selma product was issued 32 minutes before the decision time and reported a 3:00 AM CST observation.",
      "The immediately preceding Selma product reported 44.7 feet at 4:00 AM CST.",
      "The 96-hour window crosses the March 8 daylight-saving transition from CST to CDT.",
      "The flood warning is until further notice; the H-VTEC purge timestamp is not treated as a warning expiration.",
      "FEMA BFE records are nearby cross-sections, not a site-specific clearance determination."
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
    "impact_statements_are_current_reports": true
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
    "forecast_timing": "early Tuesday morning, March 10, 2020",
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
    "interpretation": "At the cutoff, the Alabama River at Selma was in minor flooding, 1.1 feet above its 45.0-foot flood stage, and had risen 1.4 feet over the preceding 5 hours. The latest NWS forecast called for a rise to near 51.5 feet by early Tuesday morning, reaching moderate flooding, with additional rises possible thereafter. The 50.0- and 52.0-foot impact statements are conditional stage thresholds, not a parcel-specific inundation map. The data do not establish whether houses near the Edmund Pettus Bridge or Vaughan Regional Medical Center will flood, whether Vaughan is above its applicable BFE, or whether any evacuation route or staging area is safe."
  }
}
```

## story.md

**Historical briefing frozen at 5:00 a.m. CST Friday, March 6, 2020 — Selma, Dallas County, Alabama.** This replay uses only NWS Birmingham products issued by that time and does not use later observations. Daylight saving time begins March 8, so the window ends at 6:00 a.m. CDT Tuesday, March 10.

**Observed conditions:** The NWS Flood Statement for the Alabama River at Selma, issued at 4:28 a.m. CST March 6, reported gauge SELA1 at **46.1 feet at 3:00 a.m. CST**, above the **45.0-foot flood stage**. The immediately preceding statement reported **44.7 feet at 10:00 p.m. CST March 5**; therefore, the river rose **1.4 feet in five hours**, an observed average of **0.28 feet per hour**. The bulletin explicitly said **minor flooding was occurring**.

**Forecast:** The same statement forecast the river to continue rising to near **51.5 feet by early Tuesday morning, March 10**—encoded in the H-VTEC as **2020-03-10 05:00 UTC**, or midnight CDT—with **moderate flooding forecast**. Additional rises were possible thereafter. At **50 feet**, low-lying areas of Selmont, West Selmont, and East Selmont were expected to flood, with portions of County Road 17 inundated and water entering some Blackwell Bend yards. At **52 feet**, the bulletin said most of Cahaba and large portions of Selmont, West Selmont, and East Selma would flood.

These thresholds do not determine whether a particular house near the Edmund Pettus Bridge—whose mapped elevation is **78.99 feet**—will flood, and no house count or inundation map is provided. Vaughan Regional Medical Center, **1015 Medical Center Parkway, Selma**, has mapped elevation **170.44 feet**. A nearby Alabama River FEMA cross-section lists **119.7 feet NAVD88**, but it is **3.1 miles away** and is not a site-specific BFE clearance; Vaughan’s clearance is therefore unknown.

No safe evacuation route, shelter activation, or staging area is identified in these products. Residents should avoid floodwater and barricades, monitor official warnings, and evacuate promptly if directed. NWS Birmingham sources: Flood Statement, issued **2020-03-06 10:28 UTC**; preceding statement, **2020-03-06 05:26 UTC**; Area Forecast Discussion, **2020-03-06 07:53 UTC**.