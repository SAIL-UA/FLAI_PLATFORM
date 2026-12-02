Demopolis belongs to Timezone: America/Chicago (Central Time)

## assessment.json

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
        "product": "NWS Birmingham Flood Statement, Flood Warning KBMX.FL.W.0016, latest extension",
        "issuer": "National Weather Service Birmingham, Alabama (KBMX)",
        "issue_time_utc": "2019-03-06T15:25:00+00:00"
      },
      {
        "product": "NWS Birmingham Flood Statement, preceding continuation statement",
        "issuer": "National Weather Service Birmingham, Alabama (KBMX)",
        "issue_time_utc": "2019-03-06T01:45:00+00:00"
      },
      {
        "product": "NWS Birmingham Flood Statement, original warning and crest-history product",
        "issuer": "National Weather Service Birmingham, Alabama (KBMX)",
        "issue_time_utc": "2019-03-02T02:13:00+00:00"
      },
      {
        "product": "Event snapshot of official products in effect at the decision time",
        "issuer": "NWS Birmingham event dataset",
        "issue_time_utc": "2019-03-06T16:00:00+00:00"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "The latest statement was issued at 9:25 AM CST on March 6, 2019 and reported an 8:15 AM CST observation.",
      "The immediately preceding statement was issued at 7:45 PM CST on March 5 and reported a 7:15 PM CST observation.",
      "The warning remained in effect under VTEC event KBMX.FL.W.0016.",
      "The encoded crest time is March 2, 2019 at 12:30 UTC, which is 6:30 AM CST.",
      "The encoded fall-below-flood-stage time is March 10, 2019 at 14:00 UTC, or 9:00 AM CDT after the daylight-saving-time change.",
      "The 77-foot cabin statement is a conditional impact description, not a current count or confirmation of flooded cabins."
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
    "observation_interval_hours": 13.0,
    "average_observed_change_ft_per_hour": -0.092,
    "river_trend": "falling",
    "flood_stage_ft": 68.0,
    "above_flood_stage_ft": 7.8,
    "current_category": "minor",
    "forecast_category": "minor",
    "previous_product_category": "minor",
    "crest_already_occurred": true,
    "crest_time_encoded_utc": "2019-03-02T12:30:00+00:00",
    "crest_stage_ft": null,
    "forecast_crest_ft": null,
    "fall_below_flood_stage_encoded_utc": "2019-03-10T14:00:00+00:00",
    "previous_fall_below_encoded_utc": "2019-03-10T14:00:00+00:00",
    "fall_below_revision_minutes": 0,
    "hours_until_fall_below": 94.0,
    "current_flood_warning": true,
    "warning_end_utc": "2019-03-11T02:00:00+00:00",
    "warning_minutes_remaining": 6360,
    "conditional_impact_levels_ft": [77.0],
    "stage_below_lowest_impact_level_ft": 1.2,
    "moderate_flood_stage_ft": 77.0,
    "major_flood_stage_ft": 92.0,
    "gauge_water_surface_elevation_ft": null,
    "stage_is_property_water_depth": false,
    "cabins_flooded_count": null,
    "road_closure_count": null,
    "interpretation": "The Tombigbee River was still above flood stage and under an active Flood Warning at the decision time, but it was falling after its March 2 crest. The latest observed stage was 7.8 feet above the 68-foot flood stage and 1.2 feet below the 77-foot conditional impact level for numerous cabins and trailers. NWS forecast the river to fall below flood stage by late Sunday morning, March 10, at the encoded target time of 14:00 UTC. This is a forecast target, not a guarantee. The warning was scheduled to continue until 02:00 UTC Monday, March 11, or 9:00 PM CDT Sunday. The gauge stage is not water depth at a cabin or other property, and the products do not provide a current count of flooded cabins or closed roads."
  }
}
```

## story.md

# Tombigbee River at Demopolis: March 6, 2019

**Demopolis belongs to Timezone: America/Chicago (Central Time).** At 10:00 a.m. CST Wednesday, March 6, the Flood Warning remained in effect for the Tombigbee River at Demopolis Lock and Dam, gauge DLDA1.

The river had already crested. The warning’s encoded crest time was 12:30 UTC Saturday, March 2—6:30 a.m. CST—with no later crest forecast in the latest statement. At 8:15 a.m. CST March 6, the stage was **75.8 feet**, compared with **77.0 feet at 7:15 p.m. CST March 5**. That is a fall of **1.2 feet in 13 hours**, or an observed average decline of **0.092 feet per hour**. This rate describes the recent observations; it is not a guaranteed projection.

Flood stage is **68 feet**, so the river was still **7.8 feet above flood stage**. NWS classified both the current and forecast condition as **minor flooding**. The latest statement, issued at **9:25 a.m. CST March 6**, forecast the river to fall below flood stage by late Sunday morning. The encoded target was **2:00 p.m. UTC March 10**, or approximately **9:00 a.m. CDT Sunday** after daylight saving time begins. The warning was scheduled to end at **9:00 p.m. CDT Sunday, March 10**, although it could be cancelled earlier.

Regarding the riverside cabins, the statement says: **“At 77 feet...Flooding of numerous cabins and trailers near the river can be expected.”** The current stage was 1.2 feet below that conditional impact level. However, this is not a current report, and NWS gave no count of flooded cabins or closed roads. Residents should continue avoiding floodwater and flooded roads, follow local instructions, and not treat the falling river or forecast fall-below time as proof that individual properties are safe.