Selma belongs to Timezone: America/Chicago (Central Time)  
Edmund Pettus Bridge belongs to Timezone: America/Chicago (Central Time)  
Vaughan Regional Medical Center belongs to Timezone: America/Chicago (Central Time)

## Situation overview

This is a historical, frozen briefing for **5:00 a.m. CST Friday, March 6, 2020**—**2020-03-06T11:00:00Z**—covering the 96-hour window through **6:00 a.m. CDT Tuesday, March 10, 2020**. The assessment uses only NWS Birmingham products issued by the decision time and does not use later observations or outcomes.

## What the data shows

### Observed river conditions at Selma

The latest NWS Birmingham Flood Statement for **Alabama River at Selma**, warning **KBMX.FL.W.0067**, was issued at **2020-03-06T10:28:00Z**—**4:28 a.m. CST**. It reported:

- Gauge: **SELA1**
- Latest observed stage: **46.1 feet at 2020-03-06T09:00:00Z**, or **3:00 a.m. CST**
- Flood stage: **45.0 feet**
- Above flood stage: **46.1 − 45.0 = 1.1 feet**
- Current category: **minor flooding**
- Warning status: **in effect**, continuing until further notice

The immediately preceding Selma observation in the prior product was **44.7 feet at 2020-03-06T04:00:00Z**. Therefore:

- Observed rise: **46.1 − 44.7 = 1.4 feet**
- Observation interval: **5 hours**
- Average observed change: **1.4 ÷ 5 = 0.28 feet per hour**

That rate describes the observed interval only; it is not a projection.

### Latest forecast

The latest bulletin stated that the river would continue rising to approximately **51.5 feet by early Tuesday morning**, encoded in the H-VTEC as **2020-03-10T05:00:00Z**—approximately **midnight CDT Tuesday, March 10** after the daylight-saving-time change.

- Forecast category: **moderate flooding**
- Forecast crest: **51.5 feet**
- Forecast above flood stage: **51.5 − 45.0 = 6.5 feet**
- Forecast minus latest observed stage: **51.5 − 46.1 = 5.4 feet**
- Forecast revision from the preceding product: **51.5 − 51.4 = +0.1 feet**
- Additional rises: **possible thereafter**
- Actual crest: **not known at the cutoff**

The NWS impact statements were conditional:

- At **50.0 feet**, low-lying areas of **Selmont, West Selmont, and East Selmont** flood; portions of **County Road 17** become inundated, and water enters yards of some residences in **Blackwell Bend**.
- At **52.0 feet**, most of **Cahaba**, as well as large portions of **Selmont, West Selmont, and East Selma**, flood.

These statements do not provide a house-by-house count or an inundation map for residences near the Edmund Pettus Bridge. The bridge location has an address-level elevation of **78.99 feet**, but that elevation is not a river stage, water depth, or determination that the bridge or nearby properties are safe.

### Vaughan Regional Medical Center and FEMA BFE

Vaughan Regional Medical Center is listed at **1015 Medical Center Parkway, Selma**, with an address-level elevation of **170.44 feet**. The infrastructure record gives **169.57 feet** for the same facility. Both are below the county median elevation of **183.73 feet**, but this comparison does not establish flood risk.

The nearest listed FEMA-style cross-section information includes an Alabama River BFE of **119.7 feet NAVD88**, but it is identified as a cross-section **0.57 mile from the general Selma location** and **3.1 miles from the hospital location** in the respective datasets. A cross-section BFE is not a site-specific determination. Consequently, the data cannot establish that Vaughan Regional Medical Center is above its applicable BFE, outside the floodplain, or protected from flooding. **Vaughan’s BFE clearance is unknown.**

### Evacuation access and staging

The NWS products do not identify:

- A designated evacuation route
- A safe staging area
- An activated shelter
- A road-closure list
- A hospital evacuation order
- A safe crossing or access route near the Edmund Pettus Bridge

Therefore, no route or staging location can be certified from these data. Residents should avoid driving through floodwater or around barricades and should follow current instructions from local emergency management, law enforcement, and hospital officials. The NWS area discussion issued **2020-03-06T07:53:00Z** described improving conditions behind a cold front, sunny conditions through Saturday, and no flooding concerns from the later Monday-night-to-Tuesday rainfall forecast; those weather statements do not cancel or reduce the ongoing river warning.

## What domain knowledge adds

The provided flood-planning evidence links **Flood Warning** with warning systems, infrastructure impacts, and evacuation procedures. According to **planning-considerations-evacuation-and-shelter-in-place.md**, suitable shelters should not themselves be exposed to the incident hazard, and evacuation planning should account for accessibility requirements. Those principles support verifying routes, shelter status, transportation, and hospital continuity with local authorities rather than treating elevation alone as proof of safety.

## Key takeaways

- The Selma gauge was at **46.1 feet**, **1.1 feet above flood stage**, and rising at an observed average of **0.28 feet per hour** over the preceding five hours.
- The official forecast was for **51.5 feet by 2020-03-10T05:00:00Z**, with **moderate flooding forecast** and additional rises possible afterward.
- The NWS data do not establish house-specific impacts near the bridge, Vaughan’s FEMA BFE clearance, or a safe evacuation route/staging area. Residents should obtain route and shelter instructions from local officials and avoid floodwater.

---

## `assessment.json`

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
        "product": "NWS Birmingham Flood Statement for Alabama River at Selma, KBMX.FL.W.0067",
        "issuer": "National Weather Service Birmingham, Alabama (KBMX)",
        "issue_time_utc": "2020-03-06T10:28:00+00:00"
      },
      {
        "product": "Preceding NWS Birmingham Flood Statement for Alabama River at Selma, KBMX.FL.W.0067",
        "issuer": "National Weather Service Birmingham, Alabama (KBMX)",
        "issue_time_utc": "2020-03-06T05:26:00+00:00"
      },
      {
        "product": "NWS Birmingham Area Forecast Discussion",
        "issuer": "National Weather Service Birmingham, Alabama (KBMX)",
        "issue_time_utc": "2020-03-06T07:53:00+00:00"
      },
      {
        "product": "NWS Birmingham Flood Watch",
        "issuer": "National Weather Service Birmingham, Alabama (KBMX)",
        "issue_time_utc": "2020-03-05T09:44:00+00:00"
      },
      {
        "dataset": "Address-level elevation for Edmund Pettus Bridge, Selma",
        "issuer": "Provided location dataset",
        "issue_time_utc": null
      },
      {
        "dataset": "Address-level elevation and critical-infrastructure record for Vaughan Regional Medical Center",
        "issuer": "Provided critical infrastructure dataset",
        "issue_time_utc": null
      },
      {
        "dataset": "County elevation statistics and nearest FEMA cross-section BFE records",
        "issuer": "Provided elevation and base-flood-elevation datasets",
        "issue_time_utc": null
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "Historical replay frozen at 2020-03-06T11:00:00Z; later observations and outcomes were excluded.",
      "The latest Selma bulletin reported an observation at 2020-03-06T09:00:00Z and was issued at 2020-03-06T10:28:00Z.",
      "The immediately preceding Selma observation was 44.7 feet at 2020-03-06T04:00:00Z.",
      "Daylight saving time begins during the assessment window; the window end is 6:00 a.m. CDT on March 10.",
      "The 50.0-foot and 52.0-foot values are conditional impact levels from the bulletin, not numeric moderate- or major-category thresholds.",
      "The listed BFE values are FEMA cross-section references and do not establish site-specific clearance for Vaughan Regional Medical Center."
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
    "forecast_timing": "early Tuesday morning, approximately 2020-03-10T05:00:00Z, or about midnight CDT Tuesday",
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
    "interpretation": "At the cutoff, minor flooding was occurring at the Alabama River at Selma, with the stage 1.1 feet above the 45.0-foot flood stage. The river had risen 1.4 feet over the preceding five hours, from 44.7 to 46.1 feet. The latest NWS forecast called for a rise to near 51.5 feet by early Tuesday morning, with moderate flooding forecast and additional rises possible thereafter. At 50.0 feet, the bulletin conditionally described flooding in low-lying portions of Selmont, West Selmont, and East Selmont, inundation of portions of County Road 17, and water entering some Blackwell Bend residence yards. At 52.0 feet, it described flooding in most of Cahaba and large portions of Selmont, West Selmont, and East Selma. The products do not provide a house count, site-specific inundation near the Edmund Pettus Bridge, Vaughan Regional Medical Center BFE clearance, a certified evacuation route, or a safe staging area."
  }
}
```

## `story.md`

```markdown
# Selma river-flood briefing — historical replay

**Frozen place and time:** Selma, Dallas County, Alabama, at 5:00 a.m. CST Friday, March 6, 2020 (2020-03-06T11:00:00Z). This briefing covers the next 96 hours, ending at 6:00 a.m. CDT Tuesday, March 10; daylight saving time begins during the window.

## Observation

The latest NWS Birmingham Flood Statement for the Alabama River at Selma, gauge SELA1, was issued at 4:28 a.m. CST March 6 (2020-03-06T10:28:00Z). It reported a stage of **46.1 feet at 3:00 a.m. CST**, compared with **44.7 feet at 10:00 p.m. CST March 5**. The river therefore rose **1.4 feet in five hours**, or an observed average of **0.28 feet per hour**. Flood stage is **45.0 feet**, so the river was **1.1 feet above flood stage**. The bulletin characterized current conditions as **minor flooding**.

## Forecast

The same bulletin forecast the river to rise near **51.5 feet by early Tuesday morning**, encoded as **2020-03-10T05:00:00Z**, approximately midnight CDT. It stated that **moderate flooding is forecast** and that additional rises may be possible afterward.

## Conditional local impacts and uncertainty

At **50.0 feet**, the NWS said low-lying areas of Selmont, West Selmont, and East Selmont could flood, portions of County Road 17 could become inundated, and water could enter some Blackwell Bend residence yards. At **52.0 feet**, larger portions of East Selma and nearby communities could flood. The data do not provide a house count or a property-specific inundation map near the Edmund Pettus Bridge.

Vaughan Regional Medical Center, 1015 Medical Center Parkway, is listed near 170 feet elevation, but the available BFE is a nearby cross-section reference—not a site clearance determination. No safe evacuation route, shelter activation, or staging area is identified.

Residents should monitor local officials, avoid floodwater and barricades, and leave early if directed. Sources: NWS KBMX Flood Statement, issued 2020-03-06 10:28Z; preceding Selma product, issued 05:26Z; NWS KBMX Area Forecast Discussion, issued 07:53Z.
```