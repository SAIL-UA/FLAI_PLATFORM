Demopolis, Marengo County, Alabama belongs to Timezone: America/Chicago (Central Time)

## `assessment.json`

```json
{
  "case_id": "case_7",
  "stage1": {
    "place": "Demopolis, Marengo County, Alabama"
  },
  "decision_time_utc": "2019-03-06T16:00:00+00:00",
  "window_end_utc": "2019-03-11T02:00:00+00:00",
  "stage2": {
    "evidence_used": [
      {
        "product": "NWS Birmingham Flood Statement, KBMX.FL.W.0016, latest EXT product",
        "issuer": "National Weather Service Birmingham, Alabama (KBMX)",
        "issue_time_utc": "2019-03-06T15:25:00+00:00"
      },
      {
        "product": "NWS Birmingham Flood Statement, KBMX.FL.W.0016, immediately preceding CON product",
        "issuer": "National Weather Service Birmingham, Alabama (KBMX)",
        "issue_time_utc": "2019-03-06T01:45:00+00:00"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "The latest official statement was issued at 9:25 AM CST on March 6, 2019, 35 minutes before the 10:00 AM CST decision time.",
      "The latest observation was 75.8 feet at 8:15 AM CST on March 6; the preceding statement reported 77.0 feet at 7:15 PM CST on March 5.",
      "The latest statement says minor flooding is occurring and minor flooding is forecast.",
      "The encoded H-VTEC crest group is 190302T1230Z, indicating the crest time was March 2, 2019, at 12:30 UTC.",
      "The H-VTEC fall-below group is 190310T1400Z, a forecast target rather than a guarantee.",
      "The impact statement at 77 feet is conditional and is not a current report that cabins are flooding."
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
    "hours_until_fall_below": 118.0,
    "current_flood_warning": true,
    "warning_end_utc": "2019-03-11T02:00:00+00:00",
    "warning_minutes_remaining": 6360,
    "conditional_impact_levels_ft": [
      77.0
    ],
    "stage_below_lowest_impact_level_ft": 1.2,
    "moderate_flood_stage_ft": null,
    "major_flood_stage_ft": null,
    "gauge_water_surface_elevation_ft": null,
    "stage_is_property_water_depth": false,
    "cabins_flooded_count": null,
    "road_closure_count": null,
    "interpretation": "The river is still above the 68.0-foot flood stage, so the Flood Warning remains in effect, but it is falling. It dropped 1.2 feet in 13 hours, an observed average of -0.092 feet per hour; this descriptive rate is not a projection. The encoded crest time was March 2 at 12:30 UTC, so the crest had already occurred. The latest statement forecast a fall below flood stage by March 10 at 14:00 UTC, or 9:00 AM CDT after the March 10 daylight-saving-time change. The warning was scheduled to continue until March 11 at 02:00 UTC, or 9:00 PM CDT March 10. At 75.8 feet, the river was 1.2 feet below the bulletin's conditional 77-foot impact threshold for numerous cabins and trailers. The data do not state how many cabins were flooded or establish whether any specific cabin remained flooded. River stage is not property water depth."
  }
}
```

## `story.md`

```markdown
# Tombigbee River at Demopolis: historical briefing

At 10:00 a.m. CST Wednesday, March 6, 2019, the Tombigbee River at Demopolis Lock and Dam was still flooding, but it was falling after its March 2 crest. The latest NWS Birmingham Flood Statement was issued at 9:25 a.m. CST March 6 (15:25 UTC); the preceding statement was issued at 7:45 p.m. CST March 5 (01:45 UTC).

The latest observation was 75.8 feet at 8:15 a.m. CST March 6, compared with 77.0 feet at 7:15 p.m. CST March 5. That is a 1.2-foot fall over 13 hours, or an observed average decline of 0.092 feet per hour. This describes the recent trend; it is not a projection. The H-VTEC record encoded the crest time as March 2 at 12:30 UTC, confirming that the crest had already occurred.

Flood stage is 68 feet, so the river remained 7.8 feet above flood stage. NWS classified conditions as **minor flooding occurring**, with **minor flooding forecast**. The statement forecast the river to fall below flood stage by late Sunday morning, encoded as March 10 at 14:00 UTC—9:00 a.m. CDT after daylight saving time began. The warning was scheduled to remain in effect until 9:00 p.m. CDT Sunday, March 10.

The bulletin says that at 77 feet, flooding of numerous cabins and trailers near the river can be expected. The current stage was 1.2 feet below that conditional impact level, but the products do not report a cabin count or confirm conditions at any specific cabin. River stage is not water depth at a property.

Residents and cabin owners should continue avoiding floodwater, follow local access restrictions, and monitor official updates until the warning ends. NWS sources: 9:25 a.m. CST and 7:45 p.m. CST statements.
```