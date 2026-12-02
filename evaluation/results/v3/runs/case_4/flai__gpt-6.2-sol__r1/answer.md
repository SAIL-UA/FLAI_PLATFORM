Selma, Dallas County, Alabama belongs to Timezone: America/Chicago (Central Time)

**Historical decision time:** 5:00 a.m. CST Friday, March 6, 2020. The 96-hour window ends at 6:00 a.m. CDT Tuesday, March 10, after the March 8 daylight saving change.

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
        "product": "Flood Statement continuing the Flood Warning for the Alabama River at Selma",
        "issuer": "NWS Birmingham (KBMX)",
        "issued_utc": "2020-03-06T10:28:00Z",
        "event_id": "KBMX.FL.W.0067",
        "use": "Controlling warning, latest observation and forecast, H-VTEC timing, and conditional impacts."
      },
      {
        "product": "Flood Statement extending the Flood Warning for the Alabama River at Selma",
        "issuer": "NWS Birmingham (KBMX)",
        "issued_utc": "2020-03-06T05:26:00Z",
        "event_id": "KBMX.FL.W.0067",
        "use": "Immediately preceding Selma observation and forecast, used only for comparison."
      },
      {
        "product": "Supplied Vaughan point-elevation and Dallas County terrain records",
        "issuer": null,
        "issued_utc": null,
        "use": "Undated terrain context only; not a verified March 2020 site survey or access record."
      },
      {
        "product": "Supplied FEMA Base Flood Elevation cross-section records for streams near Vaughan",
        "issuer": "FEMA",
        "issued_utc": null,
        "use": "Undated reference context only; the records are for stream cross-sections, not the hospital parcel."
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "The 10:28 UTC Flood Statement is the latest Selma product available at the 11:00 UTC cutoff and supersedes the 05:26 UTC statement.",
      "Observation age: 11:00 minus 09:00 UTC = 120 minutes. Bulletin age: 11:00 minus 10:28 UTC = 32 minutes.",
      "Under NWS Directive 10-1703 (2008), CON continues event KBMX.FL.W.0067. The warning is in effect until further notice, so a finite number of minutes remaining cannot be calculated. ALC047-062227 contains a product purge time, not a warning expiration.",
      "The H-VTEC string /SELA1.2.ER.200306T0447Z.200310T0500Z.000000T0000Z.NO/ encodes 200310T0500Z as the forecast crest target: midnight CDT at the start of March 10. It is not a realized crest or a guarantee.",
      "The bulletin explicitly reports minor flooding and forecasts moderate flooding. It does not state numerical moderate or major thresholds. The 50.0- and 52.0-foot statements describe conditional impacts, not verified incident reports.",
      "Observed change: 46.1 - 44.7 = 1.4 ft over 09:00 - 04:00 UTC = 5 hours; 1.4 / 5 = 0.28 ft per hour. This is a retrospective average, not a projection.",
      "Stage differences: 46.1 - 45.0 = 1.1 ft above flood stage; 51.5 - 45.0 = 6.5 ft forecast above flood stage; 51.5 - 46.1 = 5.4 ft forecast above the latest reading; 51.5 - 51.4 = 0.1 ft upward forecast revision."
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
    "forecast_timing": "Near 51.5 feet by early Tuesday morning, March 10 (CDT); additional rises possible thereafter.",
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
    "interpretation": "The forecast is above the 50.0-foot impact level and 0.5 ft below the 52.0-foot impact level, but further rises are possible. These impacts do not establish which homes near the Edmund Pettus Bridge would flood, whether bridge approaches would remain passable, or how deep water would be at any property. The cutoff record does not establish a site-specific FEMA BFE or surveyed clearance for Vaughan Regional Medical Center – Parkway Campus at 1015 Medical Center Parkway, Selma. It also does not verify an open evacuation route, shelter, or staging site."
  }
}
```

## story.md

**Historical replay — Selma, Dallas County, Alabama, 5:00 a.m. CST Friday, March 6, 2020.** This briefing covers the 96 hours through 6:00 a.m. CDT Tuesday, March 10. Clocks advance Sunday, March 8.

**Observed:** At 3:00 a.m. CST, the Alabama River at Selma gauge (SELA1) read **46.1 feet**, 1.1 feet above its 45.0-foot flood stage. NWS Birmingham reported minor flooding in its 4:28 a.m. CST Flood Statement. The preceding statement, issued at 11:26 p.m. CST Thursday, reported 44.7 feet at 10:00 p.m. The river rose 1.4 feet in five hours; that rate is not a forecast.

**Forecast:** The 4:28 a.m. statement continues Flood Warning `KBMX.FL.W.0067` until further notice. It forecasts moderate flooding, with the river rising to near **51.5 feet by early Tuesday**, up from 51.4 feet. The encoded target is midnight CDT at the start of Tuesday, not a guaranteed crest. Further rises are possible.

**Local implications:** If the gauge reaches 50.0 feet, low areas of Selmont, West Selmont and East Selmont can flood, along with parts of County Road 17 and some Blackwell Bend yards. At 52.0 feet, most of Cahaba and large portions of Selmont, West Selmont and East Selma can flood. These are conditional impacts, not current reports. Gauge stage is not water depth at a home. The statement cannot identify or count threatened homes near the Edmund Pettus Bridge or verify that its approaches are passable.

**Hospital and access:** Undated terrain records list the address point at Vaughan Regional Medical Center – Parkway Campus, 1015 Medical Center Parkway, Selma, at 170.44 feet, below the Dallas County median of 183.73 feet. That comparison says nothing about flood clearance. The supplied FEMA elevations are for stream cross-sections, not the hospital site. No safe route, open shelter, or staging site is verified.

**What to do:** Monitor NWS and Dallas County emergency management updates. Arrange transport early if needed, confirm routes and destinations with local officials, and follow evacuation instructions promptly. Never walk or drive through floodwater or around barricades.