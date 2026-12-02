Huntsville, Madison County, Alabama belongs to Timezone: America/Chicago (Central Time)

## `assessment.json`

```json
{
  "case_id": "case_6",
  "stage1": {
    "place": "Huntsville, Madison County, Alabama",
    "decision_time_utc": "2024-05-09T14:30:00+00:00",
    "window_end_utc": "2024-05-09T17:00:00+00:00"
  },
  "stage2": {
    "evidence_used": [
      {
        "issuer": "National Weather Service Huntsville AL",
        "product": "Flash Flood Warning",
        "event_id": "KHUN.FF.W.0004",
        "issue_time_utc": "2024-05-09T14:03:00+00:00",
        "vtec_action": "EXT",
        "use": "Latest product for the flash flood warning covering central Madison County including Huntsville."
      },
      {
        "issuer": "National Weather Service Huntsville AL",
        "product": "Flash Flood Warning",
        "event_id": "KHUN.FF.W.0004",
        "issue_time_utc": "2024-05-09T11:06:00+00:00",
        "vtec_action": "NEW",
        "use": "First issuance of the current central Madison County flash flood warning."
      },
      {
        "issuer": "National Weather Service Huntsville AL",
        "product": "Flash Flood Warning",
        "event_id": "KHUN.FF.W.0007",
        "issue_time_utc": "2024-05-09T13:53:00+00:00",
        "vtec_action": "NEW",
        "use": "Concurrent flash flood warning affecting southern Madison County."
      },
      {
        "issuer": "National Weather Service Huntsville AL",
        "product": "Flash Flood Statement",
        "event_id": "KHUN.FF.W.0002",
        "issue_time_utc": "2024-05-09T06:53:00+00:00",
        "vtec_action": "CAN",
        "use": "Cancellation of the earlier overnight flash flood warning."
      },
      {
        "issuer": "National Weather Service Huntsville AL",
        "product": "NWS Area Forecast Discussion",
        "event_id": null,
        "issue_time_utc": "2024-05-09T14:25:00+00:00",
        "vtec_action": null,
        "use": "Context that the severe weather threat had ended but flash flooding had become the primary late-morning concern."
      },
      {
        "issuer": "Weather Prediction Center",
        "product": "Day 1 Excessive Rainfall Outlook",
        "event_id": null,
        "issue_time_utc": "2024-05-09T08:07:00+00:00",
        "vtec_action": null,
        "use": "County-scale excessive rainfall risk context in effect at the decision time."
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "This is an as-of assessment for 2024-05-09T14:30:00+00:00; no later products or outcomes are used.",
      "The overnight cancellation was for KHUN.FF.W.0002 and does not cancel later warning KHUN.FF.W.0004.",
      "The latest product for KHUN.FF.W.0004 at 2024-05-09T14:03:00+00:00 extended the warning for central Madison County until 2024-05-09T17:00:00+00:00.",
      "At the decision time, KHUN.FF.W.0004 included Huntsville and stated flash flooding was observed, with numerous roads having water over them."
    ],
    "cancelled_warning_event_id": "KHUN.FF.W.0002",
    "cancelled_utc": "2024-05-09T06:53:00+00:00",
    "cancelled_warning_scheduled_end_utc": "2024-05-09T07:00:00+00:00",
    "hours_since_cancellation": 7.62,
    "overnight_cancellation_still_current": false,
    "current_warning_original_end_utc": "2024-05-09T14:15:00+00:00",
    "current_warning_was_extended": true
  },
  "stage4": {
    "official_flash_flood_warning_status": "in_effect",
    "warning_event_id": "KHUN.FF.W.0004",
    "warning_issue_utc": "2024-05-09T11:06:00+00:00",
    "latest_update_utc": "2024-05-09T14:03:00+00:00",
    "warning_expires_utc": "2024-05-09T17:00:00+00:00",
    "warning_minutes_remaining": 150,
    "extension_minutes": 165,
    "flood_detection": "OBSERVED",
    "damage_threat_tag": null,
    "latest_report_source": "public",
    "initial_report_source": "public",
    "rain_fallen_in": [
      2.0,
      4.0
    ],
    "rain_fallen_mm": [
      50.8,
      101.6
    ],
    "expected_rate_in_per_hour": [
      0.25,
      0.5
    ],
    "additional_rain_possible_in": null,
    "initial_additional_rain_max_in": null,
    "warnings_in_effect_in_madison_county": [
      "KHUN.FF.W.0004",
      "KHUN.FF.W.0007",
      "KHUN.FA.W.0003"
    ],
    "concurrent_warning_expires_utc": "2024-05-09T17:00:00+00:00",
    "concurrent_rain_fallen_in": [
      2.0,
      3.0
    ],
    "concurrent_additional_rain_in": [
      1.0,
      1.5
    ],
    "overnight_rain_fallen_in": [
      1.0,
      3.0
    ],
    "primary_protective_action": "avoid_flooded_roads",
    "flooded_road_count": null,
    "flood_depth_ft": null,
    "confirmed_open_shelters": null,
    "verified_safe_routes": null,
    "interpretation": "At 9:30 a.m. CDT, central Madison County including Huntsville was under Flash Flood Warning KHUN.FF.W.0004, in effect until noon CDT. The earlier overnight cancellation, KHUN.FF.W.0002 at 1:53 a.m. CDT, applied only to that earlier event and was no longer the controlling status for Huntsville because a later warning was issued at 6:06 a.m. CDT and extended at 9:03 a.m. CDT. The latest warning reported observed flash flooding, public reports, numerous roads with water over them, 2 to 4 inches of rain fallen, and an expected rainfall rate of 0.25 to 0.5 inches in 1 hour. No official product available by the decision time gave a numeric count of flooded roads, a water depth for Huntsville roads, confirmed open shelters, or verified safe routes."
  }
}
```

## `story.md`

```md
# Huntsville Flash Flood Briefing — Historical As-Of 9:30 a.m. CDT, Thu May 9, 2024

This is a historical evaluation as conditions and official products stood at 9:30 a.m. CDT Thursday, May 9, 2024, for Huntsville and central Madison County.

Yes. Despite the overnight cancellation, a later Flash Flood Warning was in effect for central Madison County, including Huntsville. The earlier warning, KHUN.FF.W.0002, was cancelled by the National Weather Service Huntsville at 1:53 a.m. CDT, with a scheduled end of 2:00 a.m. CDT. That cancellation applied to that earlier event only; it was not an all-clear for warnings issued later in the morning.

The controlling product at 9:30 a.m. was KHUN.FF.W.0004. It was first issued at 6:06 a.m. CDT and extended at 9:03 a.m. CDT until noon CDT, or 17:00 UTC. At the decision time, 150 minutes remained. The 9:03 a.m. NWS Huntsville update said the public reported thunderstorms producing heavy rain across central Madison County, with numerous roads having water over them. The warning listed Huntsville, Madison, Moores Mill, Meridianville, Redstone Arsenal, Alabama A&M University, UAH, Harvest, Brownsboro and other locations.

Rainfall in the current central Madison warning was reported at 2 to 4 inches, equal to 50.8 to 101.6 mm using 25.4 mm per inch. The warning tag said FLASH FLOOD...OBSERVED and EXPECTED RAINFALL RATE...0.25-0.5 INCHES IN 1 HOUR. A separate 8:53 a.m. flash flood warning, KHUN.FF.W.0007, also affected southern Madison County until noon.

For drivers, the official message was: Turn around, don’t drown. Do not drive through flooded roads or around barricades; find another route. By the decision time, official products did not provide a numbered count of flooded roads, confirmed water depths on Huntsville roads, open shelters, or verified safe routes.
```