Huntsville belongs to Timezone: America/Chicago (Central Time)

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
        "product": "Flash Flood Warning KHUN.FF.W.0004, latest extension",
        "issuer": "National Weather Service Huntsville, Alabama",
        "issue_time_utc": "2024-05-09T14:03:00+00:00"
      },
      {
        "product": "Flash Flood Warning KHUN.FF.W.0007",
        "issuer": "National Weather Service Huntsville, Alabama",
        "issue_time_utc": "2024-05-09T13:53:00+00:00"
      },
      {
        "product": "Flash Flood Statement cancelling KHUN.FF.W.0002",
        "issuer": "National Weather Service Huntsville, Alabama",
        "issue_time_utc": "2024-05-09T06:53:00+00:00"
      },
      {
        "product": "Area Forecast Discussion",
        "issuer": "National Weather Service Huntsville, Alabama",
        "issue_time_utc": "2024-05-09T14:25:00+00:00"
      },
      {
        "product": "Day 1 Excessive Rainfall Outlook",
        "issuer": "National Weather Service",
        "issue_time_utc": "2024-05-09T08:07:00+00:00"
      },
      {
        "product": "Flood and flash-flood event history for Madison County",
        "issuer": "Historical flood-event dataset",
        "issue_time_utc": null
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "The overnight warning KHUN.FF.W.0002 was cancelled by a Flash Flood Statement issued at 2024-05-09T06:53:00+00:00, with a scheduled end of 2024-05-09T07:00:00+00:00.",
      "The cancellation applied to KHUN.FF.W.0002 only and was not an all-clear for later warnings.",
      "The current central Madison County warning KHUN.FF.W.0004 was first issued at 2024-05-09T11:06:00+00:00 and later extended to 2024-05-09T17:00:00+00:00.",
      "Hours since cancellation: (14:30 UTC - 06:53 UTC) = 7 hours 37 minutes = 7.62 hours.",
      "The current warning's original scheduled end is treated as 2024-05-09T15:00:00+00:00, or 10:00 a.m. CDT; its current end is noon CDT."
    ],
    "cancelled_warning_event_id": "KHUN.FF.W.0002",
    "cancelled_utc": "2024-05-09T06:53:00+00:00",
    "cancelled_warning_scheduled_end_utc": "2024-05-09T07:00:00+00:00",
    "hours_since_cancellation": 7.62,
    "overnight_cancellation_still_current": false,
    "current_warning_original_end_utc": "2024-05-09T15:00:00+00:00",
    "current_warning_was_extended": true
  },
  "stage4": {
    "official_flash_flood_warning_status": "in_effect",
    "warning_event_id": "KHUN.FF.W.0004",
    "warning_issue_utc": "2024-05-09T11:06:00+00:00",
    "latest_update_utc": "2024-05-09T14:03:00+00:00",
    "warning_expires_utc": "2024-05-09T17:00:00+00:00",
    "warning_minutes_remaining": 150,
    "extension_minutes": 120,
    "flood_detection": "OBSERVED",
    "damage_threat_tag": null,
    "latest_report_source": "public",
    "initial_report_source": "public",
    "rain_fallen_in": [2.0, 4.0],
    "rain_fallen_mm": [50.8, 101.6],
    "expected_rate_in_per_hour": [0.25, 0.5],
    "additional_rain_possible_in": null,
    "initial_additional_rain_max_in": null,
    "warnings_in_effect_in_madison_county": [
      "KHUN.FF.W.0004",
      "KHUN.FF.W.0007",
      "KHUN.FA.W.0003"
    ],
    "concurrent_warning_expires_utc": "2024-05-09T17:00:00+00:00",
    "concurrent_rain_fallen_in": [2.0, 3.0],
    "concurrent_additional_rain_in": [1.0, 1.5],
    "overnight_rain_fallen_in": [1.0, 3.0],
    "primary_protective_action": "avoid_flooded_roads",
    "flooded_road_count": null,
    "flood_depth_ft": null,
    "confirmed_open_shelters": null,
    "verified_safe_routes": null,
    "interpretation": "At 9:30 a.m. CDT, an observed Flash Flood Warning remained in effect for central Madison County, including Huntsville, until noon CDT. The overnight cancellation of KHUN.FF.W.0002 was not a continuing all-clear: a separate warning, KHUN.FF.W.0004, was issued later and extended by two hours from its original scheduled end. The latest product reported numerous roads with water over them and 2 to 4 inches of rain, but the available official products did not provide a count of flooded roads, flood depths, open shelters, or verified safe routes. A concurrent warning, KHUN.FF.W.0007, covered southern Madison County and reported radar-indicated flooding, 2 to 3 inches of rain, and another 1 to 1.5 inches possible."
  }
}
```

## `story.md`

# Huntsville flooding briefing — 9:30 a.m. CDT, May 9, 2024

Huntsville belongs to Timezone: America/Chicago (Central Time).

Yes. At the decision time—9:30 a.m. CDT Thursday, May 9—the National Weather Service had an **observed Flash Flood Warning, KHUN.FF.W.0004**, covering central Madison County, including Huntsville. Its latest update was issued at **9:03 a.m. CDT** and extended the warning until **noon CDT**—150 minutes after the 9:30 a.m. decision time. The warning had originally been scheduled to end at 10:00 a.m. CDT, so it was extended by two hours.

This was not the overnight all-clear continuing. The earlier warning, **KHUN.FF.W.0002**, was cancelled at **1:53 a.m. CDT** with a scheduled end of 2:00 a.m.; that cancellation applied only to that event. A separate warning was issued later as flooding redeveloped or persisted.

The latest central-Madison product said the **public reported thunderstorms and numerous roads with water over them**. It reported **2 to 4 inches of rain**, equivalent to **50.8 to 101.6 millimeters**, with an expected rainfall rate of **0.25 to 0.5 inch per hour**. A concurrent warning issued at **8:53 a.m. CDT**, KHUN.FF.W.0007, covered southern Madison County and reported radar-indicated flooding, **2 to 3 inches already fallen**, and another **1 to 1.5 inches possible**.

Drivers should **turn around and never drive through flooded roads, underpasses, or low-water crossings**; find an alternate route and obey barricades. The NWS’s 9:25 a.m. discussion reported multiple impassable roads and mudslides after roughly **4–5 inches** in parts of the area. No official product available at the cutoff established flood depths, safe routes, or open shelters. Recent Madison County history also includes flash-flood events on **March 15, 2024**, and **July 21, 2023**.