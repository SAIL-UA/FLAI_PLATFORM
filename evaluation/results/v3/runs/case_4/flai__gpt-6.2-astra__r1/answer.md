Selma, Dallas County, Alabama belongs to Timezone: America/Chicago (Central Time)  
Historical decision time: **5:00 a.m. CST, Friday, March 6, 2020**. The 96-hour window ends at **6:00 a.m. CDT, Tuesday, March 10, 2020**; daylight saving time begins March 8.

## assessment.json

```json
{
  "case_id": "case_4",
  "stage1": {
    "place": "Selma, Dallas County, Alabama",
    "decision_time_utc": "2020-03-06T11:00:00Z",
    "window_end_utc": "2020-03-10T11:00:00Z"
  },
  "stage2": {
    "evidence_used": [
      {
        "product": "Flood Statement, Alabama River at Selma, KBMX.FL.W.0067 (CON)",
        "issuer": "National Weather Service Birmingham, Alabama",
        "issued_utc": "2020-03-06T10:28:00Z",
        "use": "Current warning, observation, forecast, categories, H-VTEC crest target and conditional impacts."
      },
      {
        "product": "Flood Statement, Alabama River at Selma, KBMX.FL.W.0067 (EXT)",
        "issuer": "National Weather Service Birmingham, Alabama",
        "issued_utc": "2020-03-06T05:26:00Z",
        "use": "Immediately preceding Selma observation and forecast; superseded by the 10:28 UTC statement."
      },
      {
        "dataset": "Supplied input_location, critical_infrastructure and elevation_data records",
        "issuer": null,
        "issued_utc": null,
        "use": "Facility address and terrain context only. Issuer and issue time are not supplied; the points are not historical water levels, floor surveys or road reports."
      },
      {
        "dataset": "Supplied FEMA base_flood_elevation cross-sections and hospital floodplain_100yr query",
        "issuer": "FEMA (cross-sections)",
        "issued_utc": null,
        "use": "The nearest listed section is Jones Creek M, 128.6 ft NAVD88, 0.66 miles from the hospital query point. No issue time or hospital-site flood-zone determination is supplied."
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "Selected the latest pre-cutoff statement for SELA1, not a forecast for another Dallas County gauge. At 11:00 UTC the 09:00 UTC observation was 120 minutes old and the 10:28 UTC statement was 32 minutes old.",
      "The five-hour observation interval is 09:00 minus 04:00 UTC. The rise was 46.1 - 44.7 = 1.4 ft; 1.4 / 5 = 0.28 ft/hour. This is a measured average, not a projection.",
      "Observed excess above flood stage: 46.1 - 45.0 = 1.1 ft. Forecast excess: 51.5 - 45.0 = 6.5 ft. Forecast rise from the last reading: 51.5 - 46.1 = 5.4 ft. Forecast revision: 51.5 - 51.4 = +0.1 ft.",
      "Under NWS Directive 10-1703 (2008), 200310T0500Z in /SELA1.2.ER.200306T0447Z.200310T0500Z.000000T0000Z.NO/ is the forecast crest target, midnight CDT at the start of Tuesday. No actual crest is known at cutoff.",
      "The VTEC action CON continues the warning until further notice. The product purge time 062227 is not the warning expiration; no finite minutes remaining can be calculated.",
      "The bulletin explicitly says minor flooding is occurring and moderate flooding is forecast. Its 50.0 and 52.0 ft impacts are neither category thresholds nor reports of present inundation.",
      "No later observations, annual gauge averages or later threshold metadata were used. The historical gauge-zero elevation and datum tie are not supplied, so stage cannot be converted to an absolute water-surface elevation."
    ],
    "forecast_current": true,
    "observed_age_minutes": 120,
    "bulletin_age_minutes": 32,
    "future_observations_used": 0,
    "gauge_id": "SELA1",
    "warning_event_id": "KBMX.FL.W.0067",
    "selected_product_issued_utc": "2020-03-06T10:28:00Z",
    "stage_vertical_reference": "local_gauge_datum",
    "gauge_zero_datum": null,
    "impact_statements_are_current_reports": false
  },
  "stage4": {
    "latest_stage_ft": 46.1,
    "latest_observation_utc": "2020-03-06T09:00:00Z",
    "prior_stage_ft": 44.7,
    "prior_observation_utc": "2020-03-06T04:00:00Z",
    "observed_change_ft": 1.4,
    "observation_interval_hours": 5,
    "average_observed_change_ft_per_hour": 0.28,
    "flood_stage_ft": 45.0,
    "above_flood_stage_ft": 1.1,
    "current_category": "minor",
    "forecast_category": "moderate",
    "forecast_crest_ft": 51.5,
    "forecast_timing": "By early Tuesday morning, March 10, 2020",
    "forecast_crest_time_encoded_utc": "2020-03-10T05:00:00Z",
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
    "interpretation": "The 51.5 ft forecast lies between the two stated impact levels. Prepare for the 50 ft impacts; reaching 52 ft is not forecast but cannot be ruled out. The bridge query point (78.99 ft) and both hospital points (170.44 ft at the address, 169.57 ft in the facility inventory) are below the county terrain median of 183.73 ft. None is a surveyed floor or a measure of water depth. These data do not identify affected houses, establish hospital BFE clearance, verify road access or designate a shelter or staging site."
  }
}
```

## story.md

**Selma, Alabama — historical briefing as of 5:00 a.m. CST, Friday, March 6, 2020.** The Alabama River Flood Warning continues until further notice. This briefing covers the next 96 hours, through 6:00 a.m. CDT Tuesday, March 10.

**Observed:** At 3:00 a.m. CST Friday, the Selma gauge read **46.1 feet**, 1.1 feet above the 45.0-foot flood stage. Minor flooding was occurring. The river had risen from 44.7 feet at 10:00 p.m. Thursday. That five-hour rise does not tell us when water will reach a particular street.

**Forecast:** In its 4:28 a.m. CST March 6 Flood Statement, NWS Birmingham forecast **moderate flooding**, with the river rising to near **51.5 feet by early Tuesday morning**. Its preceding Flood Statement, issued at 11:26 p.m. CST March 5, forecast 51.4 feet. The updated target is midnight CDT at the start of Tuesday, not a guaranteed peak; further rises are possible.

**Homes and roads:** At 50 feet, NWS expects flooding in low-lying parts of Selmont, West Selmont and East Selmont, on portions of County Road 17, and in some Blackwell Bend yards. At 52 feet, most of Cahaba and large portions of Selmont, West Selmont and East Selma would flood. These are conditional impacts, not current damage reports. For residents near the Edmund Pettus Bridge, the gauge cannot tell which houses will flood, how many are at risk or how deep water would be inside.

**Hospital and evacuation access:** At Vaughan Regional Medical Center – Parkway Campus, 1015 Medical Center Parkway, Selma, the nearby FEMA cross-section is on Jones Creek, not at the hospital. Without a site-specific base flood elevation and a surveyed floor elevation, clearance is unknown. No safe route, open shelter or staging site is verified. Check NWS updates and confirm routes and destinations with local emergency management. If rising water threatens you, move to higher ground; never walk or drive through floodwater or around barricades.