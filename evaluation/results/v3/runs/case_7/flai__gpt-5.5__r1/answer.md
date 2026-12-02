Demopolis, Marengo County, Alabama belongs to Timezone: America/Chicago (Central Time)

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
        "issuer": "NWS Birmingham, AL (KBMX)",
        "product": "Flood Statement for Tombigbee River at Demopolis Lock and Dam",
        "event_id": "KBMX.FL.W.0016",
        "issue_time_utc": "2019-03-06T15:25:00+00:00",
        "notes": "Latest Flood Statement in effect at the 2019-03-06T16:00:00Z decision time; contains observed stage, category, forecast fall-below time, H-VTEC groups, warning end time, and impact statement."
      },
      {
        "issuer": "NWS Birmingham, AL (KBMX)",
        "product": "Flood Statement for Tombigbee River at Demopolis Lock and Dam",
        "event_id": "KBMX.FL.W.0016",
        "issue_time_utc": "2019-03-06T01:45:00+00:00",
        "notes": "Immediately preceding statement; used for prior observed stage, prior observation time, and comparison of trend and fall-below target."
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "Assessment is made as of 2019-03-06T16:00:00+00:00 only; no later observations or outcomes are used.",
      "The selected/latest statement was issued at 2019-03-06T15:25:00+00:00, 35 minutes before the decision time.",
      "The latest observation in the selected statement was 75.8 ft at 2019-03-06T14:15:00+00:00, 105 minutes before the decision time.",
      "The latest statement says: 'Minor flooding is occurring and Minor flooding is forecast.' The older/current-category wording from the prior product is not used as the current condition.",
      "The H-VTEC crest time, 2019-03-02T12:30:00+00:00, is before the decision time, so it is treated as an observed/past crest, not a future crest.",
      "The H-VTEC fall-below time, 2019-03-10T14:00:00+00:00, is a forecast target, not a guarantee.",
      "The impact statement at 77 ft is conditional for that stage; it is not a direct current report of cabin flooding at the observed 75.8 ft stage."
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
    "previous_product_category": "moderate",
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
    "interpretation": "At the 10 a.m. CST March 6 decision time, the latest NWS Birmingham Flood Statement kept Flood Warning KBMX.FL.W.0016 in effect for the Tombigbee River at Demopolis Lock and Dam. The river had already crested, based on the H-VTEC crest time of 2019-03-02T12:30:00+00:00, and was falling: from 77.0 ft at 2019-03-06T01:15:00+00:00 to 75.8 ft at 2019-03-06T14:15:00+00:00, a 1.2 ft drop over 13 hours, averaging -0.092 ft/hour. It remained 7.8 ft above the 68.0 ft flood stage, so flooding was still occurring, but the latest bulletin’s own category was minor flooding occurring and minor flooding forecast. The latest H-VTEC end group forecast the river to fall below flood stage at 2019-03-10T14:00:00+00:00, about 94 hours after the decision time, while the P-VTEC warning end was 2019-03-11T02:00:00+00:00, 6360 minutes after the decision time. The cabin/trailer impact is conditional at 77 ft; because the latest observed stage was 75.8 ft, 1.2 ft below that impact level, the statement does not establish a current count of flooded cabins or that cabins were still flooding at the decision time."
  }
}
```

## story.md

```markdown
### Historical briefing — Tombigbee River at Demopolis Lock and Dam

As of 10:00 a.m. CST Wednesday, March 6, 2019, Marengo County remained under NWS Birmingham Flood Warning **KBMX.FL.W.0016** for the Tombigbee River at Demopolis Lock and Dam. The latest Flood Statement was issued at **9:25 a.m. CST March 6** (**2019-03-06T15:25:00Z**), and the preceding statement used for trend comparison was issued at **7:45 p.m. CST March 5** (**2019-03-06T01:45:00Z**).

The river was **still flooding**. The latest statement reported **75.8 feet at 8:15 a.m. CST Wednesday** (**2019-03-06T14:15:00Z**), which was **7.8 feet above** the **68-foot flood stage**. The bulletin’s own wording was: **“Minor flooding is occurring and Minor flooding is forecast.”**

The river had already crested last weekend: the H-VTEC crest time in the latest warning was **2019-03-02T12:30:00Z**. It was going down at the decision time. Compared with the immediately preceding observation of **77.0 feet at 7:15 p.m. CST March 5** (**2019-03-06T01:15:00Z**), the river had fallen **1.2 feet in 13 hours**, an average observed change of about **0.092 feet per hour downward**. That rate describes the recent observed fall; it is not a projection.

The latest H-VTEC fall-below-flood-stage target was **2019-03-10T14:00:00Z**, which is **9:00 a.m. CDT Sunday, March 10** after the daylight-saving-time change. The Flood Warning itself was extended until **9:00 p.m. CDT Sunday** (**2019-03-11T02:00:00Z**) unless cancelled earlier.

For riverside cabins: the statement said, **“At 77 feet...Flooding of numerous cabins and trailers near the river can be expected.”** The latest stage, **75.8 feet**, was **1.2 feet below** that conditional impact level. The product did **not** give a current count of flooded cabins or road closures. Residents should continue avoiding flooded lowlands and roads, monitor official updates, and not drive through floodwater.
```
