Tombigbee River at Demopolis Lock and Dam, Demopolis, Marengo County, Alabama belongs to Timezone: America/Chicago (Central Time)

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
        "product": "Flood Statement",
        "issuer": "National Weather Service Birmingham, AL (KBMX)",
        "issue_time_utc": "2019-03-06T15:25:00+00:00",
        "event_id": "KBMX.FL.W.0016",
        "reason_used": "Latest in-effect Flood Warning statement for the Tombigbee River at Demopolis Lock and Dam at the decision time."
      },
      {
        "product": "Flood Statement",
        "issuer": "National Weather Service Birmingham, AL (KBMX)",
        "issue_time_utc": "2019-03-06T01:45:00+00:00",
        "event_id": "KBMX.FL.W.0016",
        "reason_used": "Immediately preceding statement used only for observed-stage trend comparison and prior fall-below target."
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "Assessment treats 2019-03-06T16:00:00+00:00 as the cutoff/decision time and uses only products issued at or before that time.",
      "The latest in-effect statement was issued at 2019-03-06T15:25:00+00:00 and supersedes earlier statements for current category, stage, impacts, and warning end.",
      "The observed trend is descriptive only: 75.8 ft at 2019-03-06T14:15:00+00:00 minus 77.0 ft at 2019-03-06T01:15:00+00:00 equals -1.2 ft over 13.0 hours.",
      "The impact statement at 77 ft is a conditional threshold statement, not a current count or confirmation that cabins were flooded at the latest observed stage.",
      "The latest statement encodes the flood-end/fall-below time as 2019-03-10T14:00:00+00:00; after the daylight saving time change, that is Sunday 9:00 AM CDT.",
      "No later observations or present-day gauge data were used."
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
    "previous_product_category": null,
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
    "interpretation": "At the 10:00 AM CST March 6 decision time, the latest NWS Birmingham Flood Statement kept Flood Warning KBMX.FL.W.0016 in effect for the Tombigbee River at Demopolis Lock and Dam. The river was still flooding: 75.8 ft at 8:15 AM CST, 7.8 ft above the 68.0 ft flood stage, with the bulletin saying minor flooding was occurring and minor flooding was forecast. It was falling, down 1.2 ft from the immediately preceding 77.0 ft observation 13 hours earlier, an average descriptive change of -0.092 ft per hour. The encoded crest time, 2019-03-02T12:30:00+00:00, was already in the past; the latest statement did not state a crest stage and did not forecast a future crest. The encoded fall-below-flood-stage target was 2019-03-10T14:00:00+00:00, or 9:00 AM CDT Sunday after the daylight saving time change. The warning itself was extended until 2019-03-11T02:00:00+00:00, or 9:00 PM CDT Sunday. The latest stage was 1.2 ft below the 77 ft conditional impact level for flooding of numerous cabins and trailers near the river, so the product does not confirm current cabin flooding or give a flooded-cabin count."
  }
}
```

## story.md

```markdown
At 10:00 AM CST Wednesday, March 6, 2019, this historical briefing is for the Tombigbee River at Demopolis Lock and Dam in Marengo County. The source in effect was the NWS Birmingham Flood Statement issued at 9:25 AM CST March 6 for Flood Warning KBMX.FL.W.0016; the immediately preceding statement was issued at 7:45 PM CST March 5.

The river was still in flood. The latest statement reported 75.8 feet at 8:15 AM CST Wednesday, while flood stage was 68.0 feet, so the river was 7.8 feet above flood stage. The bulletin’s category wording was: “Minor flooding is occurring and Minor flooding is forecast.”

The river was going down. The prior observation was 77.0 feet at 7:15 PM CST Tuesday. That is a drop of 1.2 feet over 13.0 hours, or about 0.092 feet per hour on average. That rate describes the observed interval only; it is not a projection.

The crest had already occurred: the H-VTEC crest time encoded in the warning was 2019-03-02T12:30Z, early Saturday morning CST. The latest statement did not state a crest stage and did not forecast a future crest. It forecast the river would “continue to fall to below flood stage by late Sunday morning,” encoded as 2019-03-10T14:00Z, which is 9:00 AM CDT Sunday after daylight saving time begins. The warning end was 2019-03-11T02:00Z, or 9:00 PM CDT Sunday.

For riverside cabins, the key impact statement was conditional: at 77 feet, flooding of numerous cabins and trailers near the river can be expected. The latest stage, 75.8 feet, was 1.2 feet below that level. The product does not confirm how many cabins remained flooded.

Residents should continue to avoid flooded areas, obey any road closures, and monitor official updates until the warning is cancelled or expires.
```
