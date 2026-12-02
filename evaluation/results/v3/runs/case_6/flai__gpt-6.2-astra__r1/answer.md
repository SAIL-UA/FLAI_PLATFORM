Huntsville, Madison County, Alabama belongs to Timezone: America/Chicago (Central Time)

**Historical decision time: 9:30 a.m. CDT Thursday, May 9, 2024.** Yes. Central Madison County, including Huntsville, was under a Flash Flood Warning until **noon CDT**, with **150 minutes remaining**. The overnight cancellation applied to a different warning. Drivers were advised to turn around rather than cross flooded roads.

### `assessment.json`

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
        "product": "Flash Flood Warning (NEW)",
        "event_id": "KHUN.FF.W.0002",
        "issuer": "National Weather Service Huntsville",
        "issued_utc": "2024-05-09T03:56:00Z"
      },
      {
        "product": "Flash Flood Statement (CAN)",
        "event_id": "KHUN.FF.W.0002",
        "issuer": "National Weather Service Huntsville",
        "issued_utc": "2024-05-09T06:53:00Z"
      },
      {
        "product": "Flash Flood Warning (NEW; first-issuance summary)",
        "event_id": "KHUN.FF.W.0004",
        "issuer": "National Weather Service Huntsville",
        "issued_utc": "2024-05-09T11:06:00Z"
      },
      {
        "product": "Flood Warning for the Flint River at Brownsboro",
        "event_id": "KHUN.FL.W.0009",
        "issuer": "National Weather Service Huntsville",
        "issued_utc": "2024-05-09T12:15:00Z"
      },
      {
        "product": "Flood Warning for the Paint Rock River near Woodville",
        "event_id": "KHUN.FL.W.0010",
        "issuer": "National Weather Service Huntsville",
        "issued_utc": "2024-05-09T12:19:00Z"
      },
      {
        "product": "Flood Warning extension for Indian Creek",
        "event_id": "KHUN.FA.W.0003",
        "issuer": "National Weather Service Huntsville",
        "issued_utc": "2024-05-09T13:12:00Z"
      },
      {
        "product": "Flash Flood Warning (NEW), including southern Madison County",
        "event_id": "KHUN.FF.W.0007",
        "issuer": "National Weather Service Huntsville",
        "issued_utc": "2024-05-09T13:53:00Z"
      },
      {
        "product": "Flash Flood Warning (EXT), central Madison County",
        "event_id": "KHUN.FF.W.0004",
        "issuer": "National Weather Service Huntsville",
        "issued_utc": "2024-05-09T14:03:00Z"
      },
      {
        "product": "Area Forecast Discussion (AFDHUN), near-term section",
        "issuer": "National Weather Service Huntsville",
        "issued_utc": "2024-05-09T14:25:00Z"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "The CAN action ended KHUN.FF.W.0002 at 06:53Z, seven minutes before its scheduled 07:00Z end. At 14:30Z the cancellation was 457 minutes old: 457 / 60 = 7.62 hours, rounded.",
      "The 14:03Z EXT action explicitly extended KHUN.FF.W.0004 to 17:00Z. The supplied first-issuance summary omits its original end, report source and maximum additional rainfall. The extension is verified, but its length cannot be calculated from that summary.",
      "Time remaining for KHUN.FF.W.0004: 17:00Z minus 14:30Z = 2 hours 30 minutes = 150 minutes. Rain already fallen: [2, 4] inches multiplied by 25.4 mm per inch = [50.8, 101.6] mm.",
      "The latest KHUN.FF.W.0004 product gives an EXPECTED RAINFALL RATE of '0.25-0.5 INCHES IN 1 HOUR', not an additional accumulation through noon. It states no additional total and has no damage-threat tag.",
      "KHUN.FF.W.0007 was the other active flash flood warning, with 150 minutes remaining. KHUN.FA.W.0003 was also active, with 300 minutes remaining, but was an areal flood warning for Indian Creek. The two issued river warnings were not yet active: KHUN.FL.W.0009 started at 15:44Z and KHUN.FL.W.0010 at 20:40Z.",
      "The 14:25Z Area Forecast Discussion distinguished the end of the severe-storm threat from ongoing flash flooding. It was not a cancellation of KHUN.FF.W.0004."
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
    "rain_fallen_in": [2, 4],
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
    "concurrent_rain_fallen_in": [2, 3],
    "concurrent_additional_rain_in": [1, 1.5],
    "overnight_rain_fallen_in": [1, 3],
    "primary_protective_action": "avoid_flooded_roads",
    "flooded_road_count": null,
    "flood_depth_ft": null,
    "confirmed_open_shelters": null,
    "verified_safe_routes": null,
    "interpretation": "The overnight cancellation ended only KHUN.FF.W.0002. The 9:03 a.m. CDT extension of KHUN.FF.W.0004 controls central Madison County, including Huntsville. It cites public reports and water over numerous roads. Noon is the scheduled warning end, not a determination that roads will be passable."
  }
}
```

### `story.md`

**Historical briefing — 9:30 a.m. CDT, Thursday, May 9, 2024.** Yes. Huntsville and central Madison County are under a Flash Flood Warning until **noon CDT**, two and a half hours from now. The National Weather Service in Huntsville issued this warning at 6:06 a.m. and extended it at 9:03 a.m. Its advice to drivers: if water covers the road, turn around.

The 1:53 a.m. cancellation applied only to the overnight warning, which had reported 1 to 3 inches of rain. It was not an all-clear for the morning. The 9:03 a.m. update cited public reports of heavy thunderstorms, with water over numerous roads and 2 to 4 inches of rain already fallen in central Madison County. It listed flash flooding as observed and gave an expected rainfall rate of a quarter to half an inch in one hour, but no additional total through noon.

A separate 8:53 a.m. warning for southern Madison County, including southern Huntsville, also runs until noon. It reported 2 to 3 inches already fallen and another 1 to 1.5 inches possible in that warned area. At 9:25 a.m., forecasters said the severe-storm threat had ended but flash flooding was now the primary concern.

The bulletins give no exact flooded-road count or water depth and identify no verified safe route or open shelter. Avoid flooded underpasses and low-water crossings, and check official updates before traveling. **Noon is the warning’s scheduled end, not a promise that roads will be safe.**