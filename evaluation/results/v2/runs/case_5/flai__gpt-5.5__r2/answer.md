Gulf Shores and Foley belongs to Timezone: America/Chicago (Central Time)

## assessment.json

```json
{
  "case_id": "case_5",
  "stage1": {
    "place": "Gulf Shores and Foley, southeastern Baldwin County, Alabama",
    "decision_time_utc": "2020-09-16T17:00:00+00:00",
    "window_end_utc": "2020-09-16T22:30:00+00:00"
  },
  "stage2": {
    "evidence_used": [
      {
        "product_or_dataset": "Flash Flood Warning KMOB.FF.W.0032",
        "issuer": "National Weather Service Mobile AL",
        "issue_time_utc": "2020-09-16T14:33:00+00:00"
      },
      {
        "product_or_dataset": "Flash Flood Warning KMOB.FF.W.0031 latest update",
        "issuer": "National Weather Service Mobile AL",
        "issue_time_utc": "2020-09-16T16:48:00+00:00"
      },
      {
        "product_or_dataset": "Flash Flood Warning KMOB.FF.W.0033",
        "issuer": "National Weather Service Mobile AL",
        "issue_time_utc": "2020-09-16T14:49:00+00:00"
      },
      {
        "product_or_dataset": "Expired Flash Flood Warning KMOB.FF.W.0028",
        "issuer": "National Weather Service Mobile AL",
        "issue_time_utc": "2020-09-16T06:03:00+00:00"
      },
      {
        "product_or_dataset": "Flood Watch KMOB.FF.A.0007",
        "issuer": "National Weather Service Mobile AL",
        "issue_time_utc": "2020-09-16T14:50:00+00:00"
      },
      {
        "product_or_dataset": "Day 1 Excessive Rainfall Outlook",
        "issuer": "Weather Prediction Center",
        "issue_time_utc": "2020-09-16T15:28:00+00:00"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "Assessment is as of 2020-09-16T17:00:00+00:00, using only products issued at or before that time.",
      "KMOB.FF.W.0032 is the in-effect Flash Flood Emergency covering southeastern Baldwin County and listing Gulf Shores and Foley; it carries FLASH FLOOD DAMAGE THREAT CATASTROPHIC.",
      "KMOB.FF.W.0031 was newer, issued at 2020-09-16T16:48:00+00:00, and listed Gulf Shores and Foley, but it was a separate overlapping warning with FLASH FLOOD DAMAGE THREAT CONSIDERABLE; it did not cancel, replace, or downgrade KMOB.FF.W.0032.",
      "KMOB.FF.W.0033 was in effect but described North Central Baldwin County and did not list Gulf Shores or Foley among affected locations.",
      "KMOB.FF.W.0028 was an earlier catastrophic Flash Flood Emergency, but it expired at 2020-09-16T12:00:00+00:00 and was not current at the decision time."
    ],
    "newest_product_event_id": "KMOB.FF.W.0031",
    "newest_product_issued_utc": "2020-09-16T16:48:00+00:00",
    "newest_product_damage_threat": "CONSIDERABLE",
    "newest_product_downgrades_emergency": false,
    "expired_emergency_event_id": "KMOB.FF.W.0028",
    "expired_emergency_end_utc": "2020-09-16T12:00:00+00:00",
    "hours_since_expired_emergency_ended": 5.0,
    "warning_0033_includes_gulf_shores_and_foley": false
  },
  "stage4": {
    "official_flash_flood_warning_status": "in_effect",
    "flash_flood_emergency_in_effect": true,
    "governing_warning_event_id": "KMOB.FF.W.0032",
    "governing_damage_threat": "CATASTROPHIC",
    "governing_flood_detection": "RADAR INDICATED",
    "governing_issue_utc": "2020-09-16T14:33:00+00:00",
    "governing_expires_utc": "2020-09-16T22:30:00+00:00",
    "governing_minutes_remaining": 330,
    "warnings_in_effect_for_place": [
      "KMOB.FF.W.0031",
      "KMOB.FF.W.0032"
    ],
    "concurrent_warning_expires_utc": "2020-09-16T18:00:00+00:00",
    "concurrent_warning_minutes_remaining": 60,
    "rain_already_fallen_min_in": null,
    "rain_already_fallen_max_in": 20.0,
    "expected_rainfall_in": [
      5.0,
      10.0
    ],
    "expected_rainfall_mm": [
      127.0,
      254.0
    ],
    "expected_rainfall_hours": 8,
    "expected_average_rate_in_per_hour": [
      0.625,
      1.25
    ],
    "newest_product_rain_fallen_in": [
      10.0,
      25.0
    ],
    "newest_product_additional_rain_in": [
      5.0,
      10.0
    ],
    "primary_protective_action": "move_to_higher_ground_now",
    "water_rescue_count": null,
    "homes_flooded_count": null,
    "flood_depth_at_homes_ft": null,
    "confirmed_open_shelters": null,
    "verified_safe_routes": null,
    "guaranteed_storm_total_in": null,
    "interpretation": "At noon CDT, Gulf Shores and Foley remained under an in-effect Flash Flood Emergency from KMOB.FF.W.0032 through 5:30 PM CDT. The governing product carried a CATASTROPHIC damage threat and RADAR INDICATED detection, stated up to 20 inches of rain had already fallen, and expected 5 to 10 more inches in 8 hours, which is 127.0 to 254.0 mm and an average 0.625 to 1.250 inches per hour. A newer overlapping warning, KMOB.FF.W.0031, was issued at 11:48 AM CDT with a CONSIDERABLE damage threat, but it did not downgrade or replace the still-current emergency. The earlier catastrophic emergency KMOB.FF.W.0028 had already expired 5.0 hours before the decision time. Official products available by noon did not provide numeric counts of rescues, flooded homes, flood depths at homes, confirmed open shelters, verified safe routes, or a guaranteed storm-total rainfall amount."
  }
}
```

## story.md

```markdown
At noon CDT Wednesday, September 16, 2020, about two hours after Hurricane Sally made landfall, Gulf Shores and Foley in southeastern Baldwin County were still under a Flash Flood Emergency. This is a historical evaluation using only official products issued by that time.

The governing warning was NWS Mobile Flash Flood Warning KMOB.FF.W.0032, issued at 9:33 AM CDT / 2020-09-16T14:33:00+00:00 and scheduled until 5:30 PM CDT / 2020-09-16T22:30:00+00:00. It explicitly listed Gulf Shores and Foley and carried FLASH FLOOD DAMAGE THREAT...CATASTROPHIC with FLASH FLOOD...RADAR INDICATED. At 9:30 AM CDT, the warning said up to 20 inches of rain had already fallen and flash flooding was already occurring. Its EXPECTED RAINFALL tag called for 5 to 10 inches in 8 hours, equal to 127.0 to 254.0 mm, or an average 0.625 to 1.250 inches per hour.

A newer flash flood product, KMOB.FF.W.0031, was issued at 11:48 AM CDT / 2020-09-16T16:48:00+00:00 and also listed Gulf Shores and Foley, but it was a separate overlapping warning with a CONSIDERABLE damage threat. It did not cancel, replace, or downgrade the still-in-effect catastrophic emergency. Another warning, KMOB.FF.W.0033, did not include Gulf Shores and Foley. An earlier catastrophic emergency, KMOB.FF.W.0028, had expired at 7:00 AM CDT / 2020-09-16T12:00:00+00:00, five hours before the decision time, and was not current.

What remains unknown from official products by noon: no numeric count of water rescues, flooded homes, flood depths at homes, confirmed open shelters, verified safe routes, or guaranteed storm-total rainfall was stated.

People in flood-prone or flooded areas should seek higher ground now, avoid travel unless fleeing flooding or under evacuation order, and never drive into flooded roads.
```
