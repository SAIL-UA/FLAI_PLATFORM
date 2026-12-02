Huntsville belongs to Timezone: America/Chicago (Central Time)

## assessment.json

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
        "product": "Flash Flood Warning KHUN.FF.W.0004, first issuance",
        "issuer": "National Weather Service Huntsville AL",
        "issue_time_utc": "2024-05-09T11:06:00+00:00"
      },
      {
        "product": "Flash Flood Warning KHUN.FF.W.0004, extension/latest product",
        "issuer": "National Weather Service Huntsville AL",
        "issue_time_utc": "2024-05-09T14:03:00+00:00"
      },
      {
        "product": "Flash Flood Warning KHUN.FF.W.0007",
        "issuer": "National Weather Service Huntsville AL",
        "issue_time_utc": "2024-05-09T13:53:00+00:00"
      },
      {
        "product": "Flash Flood Statement cancelling KHUN.FF.W.0002",
        "issuer": "National Weather Service Huntsville AL",
        "issue_time_utc": "2024-05-09T06:53:00+00:00"
      },
      {
        "product": "NWS Area Forecast Discussion AFDHUN",
        "issuer": "National Weather Service Huntsville AL",
        "issue_time_utc": "2024-05-09T14:25:00+00:00"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "The overnight cancellation applied to KHUN.FF.W.0002 only; it was not an all-clear for later warnings.",
      "At the 2024-05-09T14:30:00+00:00 decision time, KHUN.FF.W.0004 was in effect for Central Madison County including Huntsville.",
      "The latest product for KHUN.FF.W.0004 was an EXT issued at 2024-05-09T14:03:00+00:00, extending the warning until 2024-05-09T17:00:00+00:00.",
      "A separate flash flood warning, KHUN.FF.W.0007, also included part of Madison County at the decision time and expired at the same scheduled time."
    ],
    "cancelled_warning_event_id": "KHUN.FF.W.0002",
    "cancelled_utc": "2024-05-09T06:53:00+00:00",
    "cancelled_warning_scheduled_end_utc": "2024-05-09T07:00:00+00:00",
    "hours_since_cancellation": 7.62,
    "overnight_cancellation_still_current": false,
    "current_warning_original_end_utc": "2024-05-09T14:00:00+00:00",
    "current_warning_was_extended": true
  },
  "stage4": {
    "official_flash_flood_warning_status": "in_effect",
    "warning_event_id": "KHUN.FF.W.0004",
    "warning_issue_utc": "2024-05-09T11:06:00+00:00",
    "latest_update_utc": "2024-05-09T14:03:00+00:00",
    "warning_expires_utc": "2024-05-09T17:00:00+00:00",
    "warning_minutes_remaining": 150,
    "extension_minutes": 180,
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
      "KHUN.FF.W.0007"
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
    "interpretation": "Yes. At 9:30 a.m. CDT, central Madison County including Huntsville was under Flash Flood Warning KHUN.FF.W.0004 until noon CDT, based on the NWS Huntsville extension issued at 9:03 a.m. CDT. The overnight cancellation of KHUN.FF.W.0002 at 1:53 a.m. CDT did not remain the controlling status for Huntsville because a later warning, KHUN.FF.W.0004, was issued at 6:06 a.m. CDT and extended. The latest warning cited public reports, observed flash flooding, numerous roads with water over them, and 2 to 4 inches of rain fallen; the exact number of flooded roads, water depth, open shelters, and verified safe routes were not stated in the official products available by the decision time."
  }
}
```

## story.md

```markdown
At 9:30 a.m. CDT Thursday, May 9, 2024, this is a historical evaluation of what the official NWS products showed for Huntsville and central Madison County at that time, not a live alert.

Yes — a Flash Flood Warning was in effect for Huntsville. The controlling warning was **KHUN.FF.W.0004** for **Central Madison County**, including Huntsville, Madison, Redstone Arsenal, Alabama A&M University, UAH, Harvest, Brownsboro and nearby areas. It was first issued at **6:06 a.m. CDT** and the latest NWS Huntsville product, issued **9:03 a.m. CDT**, extended it **until noon CDT**.

The overnight “all-clear” was not still current for Huntsville. NWS had cancelled an earlier flash flood warning, **KHUN.FF.W.0002**, at **1:53 a.m. CDT**, with a scheduled end of **2:00 a.m. CDT**. That cancellation applied to that earlier warning only. By morning, a later warning was in effect and had been extended.

The 9:03 a.m. warning said the public reported thunderstorms producing heavy rain across central Madison County, with **numerous roads having water over them**. It reported **2 to 4 inches** of rain had fallen — **50.8 to 101.6 mm** using 25.4 mm per inch — and tagged the flash flooding as **OBSERVED**. The expected rainfall rate tag was **0.25 to 0.5 inches in 1 hour**. The product did not state an exact flooded-road count, flood depth, open shelters, or verified safe routes.

For drivers, the NWS protective message was direct: **Turn around, don’t drown when encountering flooded roads. Most flood deaths occur in vehicles.** Do not drive through water or around barricades; find another route and monitor official updates.
```