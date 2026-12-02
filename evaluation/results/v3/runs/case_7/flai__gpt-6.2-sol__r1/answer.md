Demopolis, Marengo County, Alabama belongs to Timezone: America/Chicago (Central Time)

**Historical decision time:** 10:00 a.m. CST Wednesday, March 6, 2019.

## `assessment.json`

```json
{
  "case_id": "case_7",
  "stage1": {
    "place": "Demopolis, Marengo County, Alabama",
    "decision_time_utc": "2019-03-06T16:00:00+00:00",
    "window_end_utc": "2019-03-11T02:00:00+00:00"
  },
  "stage2": {
    "evidence_used": [
      {
        "product": "Flood Statement for the Tombigbee River at Demopolis Lock and Dam, KBMX.FL.W.0016 (latest)",
        "issuer": "National Weather Service Birmingham, Alabama",
        "issued_utc": "2019-03-06T15:25:00+00:00"
      },
      {
        "product": "Flood Statement for the Tombigbee River at Demopolis Lock and Dam, KBMX.FL.W.0016 (immediately preceding; supplied excerpt)",
        "issuer": "National Weather Service Birmingham, Alabama",
        "issued_utc": "2019-03-06T01:45:00+00:00"
      },
      {
        "product": "Flood Statement for the Tombigbee River at Demopolis Lock and Dam, KBMX.FL.W.0016 (historical context; supplied excerpt)",
        "issuer": "National Weather Service Birmingham, Alabama",
        "issued_utc": "2019-03-02T14:37:00+00:00"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "The latest Flood Statement was issued at 15:25 UTC and used a 14:15 UTC observation. At the 16:00 UTC decision time, the statement was 35 minutes old and the observation was 105 minutes old.",
      "The March 2 statement reported 82.8 ft at 14:15 UTC, after the encoded crest at 12:30 UTC. This was neither the crest height nor the current stage at the decision time.",
      "The latest bulletin explicitly says minor flooding is occurring and minor flooding is forecast. Those words control the categories rather than the H-VTEC severity digit or separate gauge thresholds.",
      "The 15:25 UTC statement supersedes the conflicting 15:18 UTC river forecast record: the crest was already past, and the official statement called for a continued fall, not a future crest.",
      "The immediately preceding statement is supplied only as an excerpt. It says below flood stage by late Sunday morning but provides neither its exact H-VTEC end group nor its current category wording. The previous encoded target, its revision in minutes, and the previous category therefore cannot be verified.",
      "The latest H-VTEC end group, 190310T1400Z, is the forecast target for falling below flood stage. The P-VTEC end group, 190311T0200Z, is the scheduled warning end. These correspond to 9:00 a.m. and 9:00 p.m. CDT on March 10, respectively.",
      "The stage change is 75.8 - 77.0 = -1.2 ft over 13 hours, or -0.092 ft per hour rounded to three decimals. The gauge was 75.8 - 68.0 = 7.8 ft above flood stage and 77.0 - 75.8 = 1.2 ft below the listed impact level.",
      "The forecast fall-below target was 94 hours from the decision time; the scheduled warning end was 106 hours away, or 6,360 minutes. These elapsed times are calculated in UTC across the March 10 daylight saving transition."
    ],
    "gauge_id": "DLDA1",
    "warning_event_id": "KBMX.FL.W.0016",
    "selected_product_issued_utc": "2019-03-06T15:25:00+00:00",
    "bulletin_age_minutes": 35,
    "observed_age_minutes": 105,
    "future_observations_used": false,
    "impact_statements_are_current_reports": false,
    "window_crosses_dst_change": true
  },
  "stage4": {
    "latest_stage_ft": 75.8,
    "latest_observation_utc": "2019-03-06T14:15:00+00:00",
    "prior_stage_ft": 77.0,
    "prior_observation_utc": "2019-03-06T01:15:00+00:00",
    "observed_change_ft": -1.2,
    "observation_interval_hours": 13,
    "average_observed_change_ft_per_hour": -0.092,
    "river_trend": "falling",
    "flood_stage_ft": 68.0,
    "above_flood_stage_ft": 7.8,
    "current_category": "minor",
    "forecast_category": "minor",
    "previous_product_category": null,
    "crest_already_occurred": true,
    "crest_time_encoded_utc": "2019-03-02T12:30:00+00:00",
    "crest_stage_ft": null,
    "forecast_crest_ft": null,
    "fall_below_flood_stage_encoded_utc": "2019-03-10T14:00:00+00:00",
    "previous_fall_below_encoded_utc": null,
    "fall_below_revision_minutes": null,
    "hours_until_fall_below": 94,
    "current_flood_warning": true,
    "warning_end_utc": "2019-03-11T02:00:00+00:00",
    "warning_minutes_remaining": 6360,
    "conditional_impact_levels_ft": [77.0],
    "stage_below_lowest_impact_level_ft": 1.2,
    "moderate_flood_stage_ft": null,
    "major_flood_stage_ft": null,
    "gauge_water_surface_elevation_ft": null,
    "stage_is_property_water_depth": false,
    "cabins_flooded_count": null,
    "road_closure_count": null,
    "interpretation": "The Tombigbee was still in minor flood at Demopolis Lock and Dam, but it was falling after its March 2 crest. The observed overnight fall rate describes the two readings and is not a projection. The latest statement anticipated a drop below flood stage by late Sunday morning, with an encoded target of 9:00 a.m. CDT. The warning was scheduled to end at 9:00 p.m. CDT unless canceled earlier. Neither time establishes when a particular property or road will be safe. The 77-ft impact statement describes expected conditions at that gauge stage; the latest reading was below it, but the bulletin does not confirm whether any cabins were still flooded or roads were closed."
  }
}
```

## `story.md`

### Tombigbee still flooding at Demopolis, but falling after Saturday’s crest

**Historical briefing — 10:00 a.m. CST Wednesday, March 6, 2019.** The Tombigbee River at Demopolis Lock and Dam in Marengo County was still flooding. NWS Birmingham’s 9:25 a.m. CST statement said **minor flooding was occurring and minor flooding was forecast**. At 8:15 a.m., the gauge read **75.8 feet**, or **7.8 feet above** the 68-foot flood stage.

The river had crested at **6:30 a.m. CST Saturday, March 2**. That morning’s 8:37 a.m. statement reported a later reading of 82.8 feet, not the crest height. Tuesday’s 7:45 p.m. CST statement reported 77.0 feet at 7:15 p.m. By Wednesday morning the river had dropped **1.2 feet in 13 hours**, averaging about **0.092 feet per hour**. That describes the observed fall, not how fast it will fall next.

NWS expected the river to drop below flood stage by late Sunday morning, March 10, with a forecast target of **9:00 a.m. CDT**. The Flood Warning was scheduled to run until **9:00 p.m. CDT Sunday**, unless canceled earlier, with 6,360 minutes remaining at briefing time. Both Sunday times reflect the change to daylight saving time. The forecast target is not a guarantee, and the warning’s scheduled end is not an all-clear.

At a **77-foot gauge stage**, NWS said numerous riverside cabins and trailers could be expected to flood and considerable lowland flooding would continue. Wednesday’s reading was 1.2 feet below that level, but that does **not** establish whether individual cabins or access roads were dry. Gauge stage is not water depth at a property, and the statement gave no cabin or road closure counts.

Check NWS Birmingham updates and local emergency management before returning to riverside property. Never walk or drive through floodwater or go around barricades, and follow any evacuation instructions.