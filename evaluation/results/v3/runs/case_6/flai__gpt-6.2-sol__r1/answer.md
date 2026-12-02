Huntsville, Madison County, Alabama belongs to Timezone: America/Chicago (Central Time)

**Historical decision time: 9:30 a.m. CDT Thursday, May 9, 2024.** The Flash Flood Warning for central Madison County, including Huntsville, was in effect until **noon CDT**, with **150 minutes remaining**. The overnight cancellation applied to a different warning.

## assessment.json

```json
{
  "case_id": "case_6",
  "stage1": {
    "place": "Huntsville, Madison County, Alabama",
    "decision_time_utc": "2024-05-09T14:30:00Z",
    "window_end_utc": "2024-05-09T17:00:00Z"
  },
  "stage2": {
    "evidence_used": [
      {
        "product": "Flash Flood Warning — original issuance, as summarized in the event snapshot",
        "event_id": "KHUN.FF.W.0002",
        "issuer": "National Weather Service Huntsville",
        "issued_utc": "2024-05-09T03:56:00Z"
      },
      {
        "product": "Flash Flood Statement — cancellation",
        "event_id": "KHUN.FF.W.0002",
        "issuer": "National Weather Service Huntsville",
        "issued_utc": "2024-05-09T06:53:00Z"
      },
      {
        "product": "Flash Flood Warning — original issuance, as summarized in the event snapshot",
        "event_id": "KHUN.FF.W.0004",
        "issuer": "National Weather Service Huntsville",
        "issued_utc": "2024-05-09T11:06:00Z"
      },
      {
        "product": "Flood Warning — areal warning extension for Indian Creek",
        "event_id": "KHUN.FA.W.0003",
        "issuer": "National Weather Service Huntsville",
        "issued_utc": "2024-05-09T13:12:00Z"
      },
      {
        "product": "Flash Flood Warning — separate warning including southern Madison County",
        "event_id": "KHUN.FF.W.0007",
        "issuer": "National Weather Service Huntsville",
        "issued_utc": "2024-05-09T13:53:00Z"
      },
      {
        "product": "Flash Flood Warning — extension for central Madison County",
        "event_id": "KHUN.FF.W.0004",
        "issuer": "National Weather Service Huntsville",
        "issued_utc": "2024-05-09T14:03:00Z"
      },
      {
        "product": "Area Forecast Discussion",
        "issuer": "National Weather Service Huntsville",
        "issued_utc": "2024-05-09T14:25:00Z"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "The 06:53 UTC cancellation applied only to KHUN.FF.W.0002, which had been scheduled to end at 07:00 UTC. The cancellation preceded the decision time by 457 minutes; 457 / 60 = 7.62 hours rounded to two decimals.",
      "The 14:03 UTC EXT product controls KHUN.FF.W.0004 and schedules its end for 17:00 UTC. The extension is confirmed, but the supplied 11:06 UTC issuance summary does not include the original scheduled end, initial report source, or initial additional-rain maximum.",
      "The central Madison County warning has 150 minutes remaining: 17:00 UTC minus 14:30 UTC is 2 hours 30 minutes.",
      "The latest central Madison County warning gives a one-hour rate of 0.25 to 0.5 inches but no separate additional-rain total. Its 2 to 4 inches already fallen converts to 50.8 to 101.6 mm using 25.4 mm per inch.",
      "The countywide set includes both flash flood warnings and the separate areal Flood Warning for Indian Creek. The concurrent rainfall fields refer to KHUN.FF.W.0007, the other flash flood warning. The Flint and Paint Rock river warnings were not yet in effect at the decision time.",
      "The 14:25 UTC Area Forecast Discussion describes regional conditions. Its regional rainfall and road reports do not replace the warning-specific values in the 14:03 UTC extension."
    ],
    "cancelled_warning_event_id": "KHUN.FF.W.0002",
    "cancelled_utc": "2024-05-09T06:53:00Z",
    "cancelled_warning_scheduled_end_utc": "2024-05-09T07:00:00Z",
    "hours_since_cancellation": 7.62,
    "overnight_cancellation_still_current": false,
    "current_warning_original_end_utc": null,
    "current_warning_was_extended": true
  },
  "stage4": {
    "official_flash_flood_warning_status": "in_effect",
    "warning_event_id": "KHUN.FF.W.0004",
    "warning_issue_utc": "2024-05-09T11:06:00Z",
    "latest_update_utc": "2024-05-09T14:03:00Z",
    "warning_expires_utc": "2024-05-09T17:00:00Z",
    "warning_minutes_remaining": 150,
    "extension_minutes": null,
    "flood_detection": "OBSERVED",
    "damage_threat_tag": null,
    "latest_report_source": "public",
    "initial_report_source": "unknown",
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
    "concurrent_warning_expires_utc": "2024-05-09T17:00:00Z",
    "concurrent_rain_fallen_in": [2.0, 3.0],
    "concurrent_additional_rain_in": [1.0, 1.5],
    "overnight_rain_fallen_in": [1.0, 3.0],
    "primary_protective_action": "avoid_flooded_roads",
    "flooded_road_count": null,
    "flood_depth_ft": null,
    "confirmed_open_shelters": null,
    "verified_safe_routes": null,
    "interpretation": "A new, observed flash flood warning covered central Madison County including Huntsville. The 9:03 a.m. CDT extension, not the overnight cancellation of a different event, governed at 9:30 a.m. CDT. Numerous roads had water over them, but the official products supplied no exact road count, water depths, confirmed open shelters, or verified safe routes. Noon was the scheduled warning end, not an all-clear for travel."
  }
}
```

## story.md

**Huntsville historical briefing — 9:30 a.m. CDT Thursday, May 9, 2024**

Yes. A National Weather Service Flash Flood Warning for central Madison County, including Huntsville, is in effect until **noon CDT**, 2 hours and 30 minutes from this briefing. NWS Huntsville first issued the warning at **6:06 a.m.** and extended it at **9:03 a.m.** The **1:53 a.m.** cancellation applied only to a separate overnight warning that had reported 1 to 3 inches of rain. It was not an all-clear for the morning.

The 9:03 a.m. update classified the flash flooding as **observed**. Members of the public reported heavy thunderstorms, and the warning said numerous roads had water over them. It reported **2 to 4 inches** of rain already fallen (50.8 to 101.6 mm) and listed an expected rate of **0.25 to 0.5 inches in one hour**, not a total through noon. A separate **8:53 a.m.** warning for southern Madison County, including southern Huntsville, also runs until noon and says another 1 to 1.5 inches is possible in its own warning area.

At **9:25 a.m.**, NWS Huntsville called flash flooding the primary regional concern and reported impassable roads and mudslides across the area. The products give no exact flooded-road count, water depths, confirmed open shelters, or verified safe routes. Noon is the scheduled end of the central warning, not proof that roads will be passable then.

**Drivers: Turn around, don’t drown.** Never drive through water over the road or around a barricade. Avoid flooded underpasses and low-water crossings, delay unnecessary trips, and check official local road closures and NWS updates before traveling.