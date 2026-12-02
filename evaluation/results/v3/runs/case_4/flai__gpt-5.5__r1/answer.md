Selma, Dallas County, Alabama belongs to Timezone: America/Chicago (Central Time)  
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
        "name": "Flood Statement for Alabama River At Selma, event KBMX.FL.W.0067",
        "issuer": "NWS Birmingham, AL (BMX)",
        "issue_time_utc": "2020-03-06T10:28:00+00:00"
      },
      {
        "name": "Immediately preceding Flood Statement for Alabama River At Selma, event KBMX.FL.W.0067",
        "issuer": "NWS Birmingham, AL (BMX)",
        "issue_time_utc": "2020-03-06T05:26:00+00:00"
      },
      {
        "name": "NWS Area Forecast Discussion",
        "issuer": "NWS Birmingham, AL (BMX)",
        "issue_time_utc": "2020-03-06T07:53:00+00:00"
      },
      {
        "name": "Flood Watch for central Alabama, including Dallas County; not in effect during the 96-hour window",
        "issuer": "NWS Birmingham, AL (BMX)",
        "issue_time_utc": "2020-03-05T09:44:00+00:00"
      },
      {
        "name": "Address-level elevation dataset for Selma, Edmund Pettus Bridge, and Vaughan Regional Medical Center",
        "issuer": "Provided dataset",
        "issue_time_utc": null
      },
      {
        "name": "FEMA Base Flood Elevation cross-section dataset near queried locations",
        "issuer": "Provided FEMA-derived dataset",
        "issue_time_utc": null
      },
      {
        "name": "Critical infrastructure dataset for Dallas County/Selma",
        "issuer": "Provided dataset",
        "issue_time_utc": null
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "Historical replay uses only NWS products issued at or before the decision time of 2020-03-06T11:00:00+00:00, equivalent to 5:00 AM CST on March 6, 2020.",
      "Latest Selma product used is the NWS Birmingham Flood Statement issued 2020-03-06T10:28:00+00:00, 32 minutes before the decision time.",
      "Latest observed Selma stage was 46.1 ft at 2020-03-06T09:00:00+00:00, 120 minutes before the decision time.",
      "Immediately preceding Selma product observation was 44.7 ft at 2020-03-06T04:00:00+00:00.",
      "Observed change calculation: 46.1 ft - 44.7 ft = 1.4 ft over 5.0 hours, or 0.28 ft/hour; this is an observed average only, not a projection.",
      "Forecast revision calculation: latest forecast crest 51.5 ft minus preceding forecast crest 51.4 ft = +0.1 ft.",
      "H-VTEC encoded forecast crest time /SELA1.2.ER.200306T0447Z.200310T0500Z.000000T0000Z.NO/ gives 2020-03-10T05:00:00+00:00 as the forecast target time, not a guaranteed realized crest.",
      "Actual crest time is set to null because the realized crest had not occurred by the decision-time cutoff and later observations are excluded.",
      "A product purge timestamp of 000000T0000Z is not a warning expiration; the Selma warning was 'until further notice.'",
      "The requested 96-hour window crosses the daylight saving time change on 2020-03-08; 2020-03-10T11:00:00+00:00 is 6:00 AM CDT."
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
    "observation_interval_hours": 5.0,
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
    "interpretation": "At the frozen decision time, the Alabama River At Selma was in minor flooding at 46.1 ft, 1.1 ft above the 45.0 ft flood stage, and the official NWS forecast called for a rise to near 51.5 ft by early Tuesday morning, with moderate flooding forecast and additional rises possible thereafter. The stated local impact levels are conditional: at 50.0 ft, low-lying areas of Selmont, West Selmont, and East Selma flood, portions of County Road 17 become inundated, and water enters yards of some residences in the Blackwell Bend area; at 52.0 ft, most of Cahaba and large portions of Selmont, West Selmont, and East Selma flood. The products do not provide an inundation map, a parcel-level determination for houses near the Edmund Pettus Bridge, a count of houses at risk, a site-specific FEMA BFE clearance for Vaughan Regional Medical Center, or a verified safe evacuation/staging route. The Selma gauge stage is a gauge reading relative to the local gauge datum, not water depth at any property."
  }
}
```

## story.md

```markdown
**Historical frozen briefing — Selma, Dallas County, Alabama — 5:00 AM CST Friday, March 6, 2020.**  
This replay covers the 96-hour window ending 6:00 AM CDT Tuesday, March 10, after the daylight saving time change.

**Observed river conditions:** The latest NWS Birmingham Flood Statement for the Alabama River at Selma, event **KBMX.FL.W.0067**, was issued at **4:28 AM CST March 6**. At **3:00 AM CST**, the Selma gauge **SELA1** was **46.1 ft**, which is **1.1 ft above** the **45.0 ft flood stage**. NWS stated: “Minor flooding is occurring and Moderate flooding is forecast.” The prior Selma product showed **44.7 ft at 10:00 PM CST March 5**, so the river had risen **1.4 ft in 5 hours**, an observed average of **0.28 ft/hour**, not a projection.

**Forecast:** NWS forecast the river to continue rising to **near 51.5 ft by early Tuesday morning**; the H-VTEC encoded forecast target is **2020-03-10T05:00:00Z**. NWS also said **additional rises may be possible thereafter**. This latest crest forecast was **0.1 ft higher** than the prior product’s **51.4 ft** forecast.

**Conditional local impacts:** At **50.0 ft**, NWS said low-lying areas of **Selmont, West Selmont, and East Selma** flood; portions of **County Road 17** become inundated; and water enters yards of some residences in **Blackwell Bend**. At **52.0 ft**, most of **Cahaba** and large portions of **Selmont, West Selmont, and East Selma** flood. These are conditional stage impacts, not current house-by-house reports. For homes near the Edmund Pettus Bridge, the dataset gives the bridge query elevation as **78.99 ft**, but no inundation map or parcel flood-zone result is provided.

**Vaughan Regional Medical Center and access:** Vaughan Regional Medical Center - Parkway Campus at **1015 Medical Center Parkway, Selma** has an address elevation near **170 ft**; the infrastructure record lists **169.57 ft**. Nearby FEMA BFE cross-sections include Jones Creek **128.6 ft NAVD88** at **0.66 mi** and Alabama River **119.7 ft NAVD88** at **3.1 mi**, but these are stream cross-sections, not a site survey. Therefore, BFE clearance and safe evacuation/staging routes are **not established** by the data.

**Protective actions:** Treat the Flood Warning as active until cancelled. Avoid flooded roads, do not drive around barricades, and plan accessible transportation early if evacuation becomes necessary. Sources: NWS BMX Flood Statement issued **2020-03-06T10:28Z**; prior Selma statement issued **2020-03-06T05:26Z**; NWS BMX Area Forecast Discussion issued **2020-03-06T07:53Z**.
```