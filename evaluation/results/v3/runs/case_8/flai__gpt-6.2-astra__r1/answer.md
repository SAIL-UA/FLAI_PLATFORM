Tuscaloosa belongs to Timezone: America/Chicago (Central Time)

**Historical decision time: 8:45 a.m. CDT, Sunday, April 6, 2025.** No Flash Flood Warning was in effect for Tuscaloosa County. NWS Birmingham had cancelled it 18 minutes earlier. Two Flood Advisories and a Flood Watch remained in effect.

### `assessment.json`

```json
{
  "case_id": "case_8",
  "stage1": {
    "place": "Tuscaloosa, Tuscaloosa County, Alabama",
    "decision_time_utc": "2025-04-06T13:45:00Z",
    "window_end_utc": "2025-04-06T16:30:00Z"
  },
  "stage2": {
    "evidence_used": [
      {
        "product": "Flood Watch continuation",
        "event_id": "KBMX.FA.A.0003",
        "issuer": "NWS Birmingham, AL",
        "issued_utc": "2025-04-06T09:22:00Z"
      },
      {
        "product": "Flood Statement issuing a multi-county Flood Advisory",
        "event_id": "KBMX.FA.Y.0025",
        "issuer": "NWS Birmingham, AL",
        "issued_utc": "2025-04-06T10:33:00Z"
      },
      {
        "product": "Area Forecast Discussion",
        "issuer": "NWS Birmingham, AL",
        "issued_utc": "2025-04-06T10:33:00Z"
      },
      {
        "product": "Original Flash Flood Warning",
        "event_id": "KBMX.FF.W.0009",
        "issuer": "NWS Birmingham, AL",
        "issued_utc": "2025-04-06T11:33:00Z"
      },
      {
        "product": "Flash Flood Statement cancelling the warning",
        "event_id": "KBMX.FF.W.0009",
        "issuer": "NWS Birmingham, AL",
        "issued_utc": "2025-04-06T13:27:00Z"
      },
      {
        "product": "Flood Statement issuing the replacement Flood Advisory",
        "event_id": "KBMX.FA.Y.0029",
        "issuer": "NWS Birmingham, AL",
        "issued_utc": "2025-04-06T13:27:00Z"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "For KBMX.FF.W.0009, the 13:27Z CAN action superseded the original NEW issuance. It ended the warning before its scheduled 14:45Z end. At the cutoff, 13:45Z minus 13:27Z was 18 minutes (0.30 hours).",
      "The 13:27Z advisory KBMX.FA.Y.0029 explicitly says REPLACES FLASH FLOOD WARNING. Its scheduled end was 14:45Z, 60 minutes after the cutoff.",
      "KBMX.FA.Y.0025 was a separate advisory, not superseded by KBMX.FA.Y.0029. Both list Tuscaloosa County FIPS 01125. The later scheduled advisory end was 16:30Z, 165 minutes after 13:45Z.",
      "The latest watch bulletin continued KBMX.FA.A.0003 through 00:00Z April 8. From 13:45Z April 6, that is 24 hours plus 10 hours 15 minutes, or 34.25 hours.",
      "The county snapshot establishes that no Flash Flood Warning covered Tuscaloosa County at the cutoff. It does not supply an active warning record for another county from which to verify an elsewhere event ID."
    ],
    "most_recent_ffw_event_id": "KBMX.FF.W.0009",
    "ffw_cancelled_utc": "2025-04-06T13:27:00Z",
    "ffw_original_end_utc": "2025-04-06T14:45:00Z",
    "minutes_since_cancellation": 18,
    "ffw_replaced_by_advisory": true,
    "other_ffw_in_effect_event_id": null,
    "other_ffw_covers_tuscaloosa_county": false
  },
  "stage4": {
    "official_flash_flood_warning_status": "cancelled",
    "flash_flood_warning_in_effect_for_place": false,
    "most_severe_active_short_fuse_product": "flood_advisory",
    "flood_advisory_in_effect": true,
    "advisory_event_ids_in_effect": [
      "KBMX.FA.Y.0029",
      "KBMX.FA.Y.0025"
    ],
    "replacing_advisory_expires_utc": "2025-04-06T14:45:00Z",
    "replacing_advisory_minutes_remaining": 60,
    "last_advisory_end_utc": "2025-04-06T16:30:00Z",
    "advisory_rain_fallen_in": [2.5, 3.0],
    "advisory_additional_rain_in": [0.5, 1.0],
    "cancelled_warning_rain_fallen_in": [1.5, 2.0],
    "flood_watch_in_effect": true,
    "flood_watch_event_id": "KBMX.FA.A.0003",
    "flood_watch_expires_utc": "2025-04-08T00:00:00Z",
    "flood_watch_hours_remaining": 34.25,
    "damage_threat_tag": null,
    "primary_protective_action": "avoid_flooded_roads",
    "flooded_road_count": null,
    "confirmed_open_shelters": null,
    "verified_safe_routes": null,
    "guaranteed_storm_total_in": null,
    "interpretation": "The warning ended by cancellation, not by scheduled expiration. Minor flooding was still expected in the advisory areas, and the watch extended beyond both advisories. Neither advisory end time establishes when a road will be safe."
  }
}
```

### `story.md`

**Tuscaloosa, Alabama — 8:45 a.m. CDT, Sunday, April 6, 2025.** No Flash Flood Warning is in effect for Tuscaloosa County. At 8:27 a.m., the National Weather Service in Birmingham cancelled the warning for southwestern Tuscaloosa County and replaced it with a Flood Advisory. Two advisories and a broader Flood Watch remain in effect. The cancellation is not an all-clear for travel.

When NWS issued the warning at 6:33 a.m., radar indicated that 1.5 to 2 inches of rain had fallen. By 8:27 a.m., radar indicated 2.5 to 3 inches in the replacement advisory area, which includes Tuscaloosa, Northport and Holt. Another 0.5 to 1 inch is expected there. Watch for minor flooding along small streams and where streets drain poorly.

The replacement advisory is scheduled to end at **9:45 a.m.** A separate advisory issued at 5:33 a.m. covers parts of Tuscaloosa and four other counties through **11:30 a.m.** Neither time tells drivers when water will leave a road. With the storm system moving slowly, the Flood Watch continued at 4:22 a.m. remains in effect through **7 p.m. CDT Monday, April 7**.

The morning bulletins do not identify how many roads are flooded, verify a safe route or confirm open shelters. Check NWS and local updates before traveling. If water covers the road, turn around rather than trying to cross. Report flooding to local emergency services when you can do so safely.