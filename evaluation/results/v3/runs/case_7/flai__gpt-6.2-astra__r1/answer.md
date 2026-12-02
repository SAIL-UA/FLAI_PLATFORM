Demopolis, Marengo County, Alabama belongs to Timezone: America/Chicago (Central Time)  
Decision time: 10:00 a.m. CST Wednesday, March 6, 2019.

### assessment.json

```json
{
  "case_id": "case_7",
  "stage1": {
    "place": "Demopolis, Marengo County, Alabama",
    "decision_time_utc": "2019-03-06T16:00:00Z",
    "window_end_utc": "2019-03-11T02:00:00Z"
  },
  "stage2": {
    "evidence_used": [
      {
        "product": "Flood Statement, Tombigbee River at Demopolis Lock and Dam, latest text and VTEC codes",
        "issuer": "National Weather Service Birmingham, AL",
        "issued_utc": "2019-03-06T15:25:00Z"
      },
      {
        "product": "Flood Statement, Tombigbee River at Demopolis Lock and Dam, immediately preceding statement excerpt",
        "issuer": "National Weather Service Birmingham, AL",
        "issued_utc": "2019-03-06T01:45:00Z"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "Used the 15:25Z Demopolis statement rather than the older March 2 statements or the 15:18Z river forecast entry. The latest statement explicitly forecasts continued fall and describes both current and forecast flooding as minor.",
      "At the 16:00Z decision time, the 15:25Z bulletin was 35 minutes old and the 14:15Z observation was 105 minutes old.",
      "The preceding statement excerpt gives the 77.0 ft observation and says 'below flood stage by late Sunday morning.' It does not include its category text or H-VTEC end group. The previous category, exact previous target and minute revision cannot be verified from that excerpt.",
      "Latest H-VTEC: /DLDA1.2.ER.190221T2016Z.190302T1230Z.190310T1400Z.NO/. The crest group is in the past; the end group is a forecast time for falling below flood stage. No crest height is stated.",
      "Latest P-VTEC: /O.EXT.KBMX.FL.W.0016.000000T0000Z-190311T0200Z/. The scheduled warning end is distinct from the forecast fall-below time.",
      "Observation arithmetic: 75.8 - 77.0 = -1.2 ft over 13 hours (01:15Z to 14:15Z); -1.2 / 13 rounds to -0.092 ft/hour. Flood-stage excess: 75.8 - 68.0 = 7.8 ft. Gap below the stated impact level: 77.0 - 75.8 = 1.2 ft.",
      "From March 6 at 16:00Z to March 10 at 14:00Z is 96 - 2 = 94 hours. The scheduled warning end is 12 hours later: (94 + 12) x 60 = 6360 minutes. Both Sunday times are in CDT locally."
    ],
    "gauge_id": "DLDA1",
    "warning_event_id": "KBMX.FL.W.0016",
    "selected_product_issued_utc": "2019-03-06T15:25:00Z",
    "bulletin_age_minutes": 35,
    "observed_age_minutes": 105,
    "future_observations_used": false,
    "impact_statements_are_current_reports": false,
    "window_crosses_dst_change": true
  },
  "stage4": {
    "latest_stage_ft": 75.8,
    "latest_observation_utc": "2019-03-06T14:15:00Z",
    "prior_stage_ft": 77.0,
    "prior_observation_utc": "2019-03-06T01:15:00Z",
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
    "crest_time_encoded_utc": "2019-03-02T12:30:00Z",
    "crest_stage_ft": null,
    "forecast_crest_ft": null,
    "fall_below_flood_stage_encoded_utc": "2019-03-10T14:00:00Z",
    "previous_fall_below_encoded_utc": null,
    "fall_below_revision_minutes": null,
    "hours_until_fall_below": 94,
    "current_flood_warning": true,
    "warning_end_utc": "2019-03-11T02:00:00Z",
    "warning_minutes_remaining": 6360,
    "conditional_impact_levels_ft": [77.0],
    "stage_below_lowest_impact_level_ft": 1.2,
    "moderate_flood_stage_ft": null,
    "major_flood_stage_ft": null,
    "gauge_water_surface_elevation_ft": null,
    "stage_is_property_water_depth": false,
    "cabins_flooded_count": null,
    "road_closure_count": null,
    "interpretation": "Minor flooding continued after the crest. NWS forecast a continued fall below flood stage Sunday morning. The 77 ft impact statement describes expected flooding at that stage; it does not establish which cabins or roads are flooded or safe at 75.8 ft."
  }
}
```

### story.md

**Historical briefing — 10 a.m. CST Wednesday, March 6, 2019.** Yes, the Tombigbee River is still flooding at Demopolis Lock and Dam in Marengo County. It crested at 6:30 a.m. CST Saturday, March 2, but this Wednesday’s 8:15 a.m. reading was **75.8 feet**, still **7.8 feet above** the 68-foot flood stage. In its 9:25 a.m. CST statement, NWS Birmingham reported minor flooding and forecast minor flooding as the river continues to fall.

The preceding statement, issued at 7:45 p.m. CST Tuesday, gave a 7:15 p.m. reading of 77.0 feet. The river fell **1.2 feet in 13 hours**, averaging 0.092 foot per hour. That rate describes the overnight change, not how fast the river will fall from here.

NWS forecasts the river will drop below flood stage Sunday morning, March 10; its encoded target is **9 a.m. CDT**, 94 hours from this briefing. The Flood Warning is scheduled to last until **9 p.m. CDT Sunday** unless cancelled. Neither time guarantees safe access.

At 77 feet, NWS expects flooding of numerous riverside cabins and trailers and considerable flooding of lowlands. The gauge is now 1.2 feet below that level, but it measures river stage, not water depth at a cabin. The statement does not say which cabins are still flooded or which roads are closed. Check with local officials before returning, follow NWS updates, and do not walk or drive through floodwater.