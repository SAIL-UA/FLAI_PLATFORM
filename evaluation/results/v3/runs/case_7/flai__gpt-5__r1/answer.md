Demopolis, Marengo County, Alabama belongs to Timezone: America/Chicago (Central Time)

assessment.json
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
        "type": "NWS Flood Statement",
        "issuer": "NWS Birmingham (KBMX)",
        "product_role": "latest product for KBMX.FL.W.0016",
        "issue_time_utc": "2019-03-06T15:25:00Z",
        "key_lines": [
          "/O.EXT.KBMX.FL.W.0016.000000T0000Z-190311T0200Z/",
          "/DLDA1.2.ER.190221T2016Z.190302T1230Z.190310T1400Z.NO/",
          "At  8:15 AM Wednesday the stage was 75.8 feet.",
          "Flood stage is 68 feet.",
          "Minor flooding is occurring and Minor flooding is forecast.",
          "Forecast...The river will continue to fall to below flood stage by late Sunday morning.",
          "Impact...At 77 feet...Flooding of numerous cabins and trailers near the river can be expected."
        ]
      },
      {
        "type": "NWS Flood Statement",
        "issuer": "NWS Birmingham (KBMX)",
        "product_role": "immediately preceding product for KBMX.FL.W.0016",
        "issue_time_utc": "2019-03-06T01:45:00Z",
        "key_lines": [
          "Observed stage 77.0 ft at 2019-03-06T01:15Z",
          "The river will fall below 77 feet overnight...and continue to fall to below flood stage by late Sunday morning."
        ]
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "Used the latest KBMX Flood Statement issued 9:25 AM CST Wed Mar 6, 2019 for DLDA1.",
      "Latest observed stage/time taken from that statement: 75.8 ft at 8:15 AM CST (2019-03-06T14:15Z).",
      "Compared against the immediately preceding KBMX statement issued 7:45 PM CST Tue Mar 5 (2019-03-06T01:45Z).",
      "Decoded H-VTEC groups in the latest statement for crest time (2019-03-02T12:30Z) and fall-below target (2019-03-10T14:00Z).",
      "No observations or products issued after the decision time were used.",
      "Impact statements are conditional thresholds, not current on-the-ground reports."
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
    "interpretation": "As of 10 AM CST Wed Mar 6, the Tombigbee at Demopolis (DLDA1) is still in minor flood at 75.8 ft and falling. It has dropped 1.2 ft over the last 13 hours (~0.09 ft/hr). The NWS projects a fall below flood stage (68 ft) by late Sunday morning, encoded as 2019-03-10T14:00Z (9 AM CDT). The widespread cabin/trailer flooding associated with 77 ft is a conditional impact; the latest stage is 1.2 ft below that threshold, so that particular impact level is not expected at the current stage. The crest already occurred on Sat Mar 2, 2019 at 12:30Z (6:30 AM CST). The Flood Warning remains in effect through Sun evening, scheduled to end 9 PM CDT (2019-03-11T02:00Z)."
  }
}

story.md
Situation Overview
As of 10:00 AM CST Wednesday, March 6, 2019, we are evaluating ongoing river flooding on the Tombigbee River at Demopolis Lock and Dam (Marengo County) through the end of the current Flood Warning Sunday evening, March 10.

What the Data Shows
- Latest official observation: 75.8 feet at 8:15 AM CST Wed (KBMX Flood Statement issued 9:25 AM CST Mar 6). Flood stage is 68 feet.
- Category: Minor flooding is occurring and minor flooding is forecast (same statement).
- Trend and rate: The river is falling. It dropped from 77.0 ft at 7:15 PM CST Tue (statement issued 7:45 PM CST Mar 5) to 75.8 ft at 8:15 AM CST Wed, a fall of 1.2 ft over 13 hours (~0.09 ft per hour).
- Crest status: The crest already occurred last weekend—6:30 AM CST Sat Mar 2 (H‑VTEC crest time 2019-03-02T12:30Z).
- Fall-below target: NWS projects the river will fall below flood stage by late Sunday morning; the encoded target is 9:00 AM CDT Sun Mar 10 (2019-03-10T14:00Z). The Flood Warning continues until Sunday evening, scheduled to end at 9:00 PM CDT (2019-03-11T02:00Z). Note Daylight Saving Time begins 2:00 AM Sun Mar 10.
- Riverside cabins: The bulletin’s impact note says “At 77 feet… Flooding of numerous cabins and trailers near the river can be expected.” The current stage (75.8 ft) is 1.2 ft below that threshold and falling, so that widespread cabin/trailer flooding level is not expected at this time. The statement does not provide counts; isolated low-lying cabins may still have water depending on site elevation.

Key Takeaways
- The Tombigbee at Demopolis is still in minor flood (75.8 ft) but steadily falling; below flood stage is targeted for late Sunday morning.
- The specific “77 ft” cabin-flooding impact threshold has been passed on the way down; widespread cabin flooding indicated at 77 ft is no longer expected at current stages, though some low spots may remain affected.
- Continue to avoid flooded areas and never drive through water-covered roads. Monitor NWS updates from Birmingham (latest issued 9:25 AM CST Mar 6).