Gulf Shores and Foley, Baldwin County, Alabama belongs to Timezone: America/Chicago (Central Time)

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
        "issue_time_utc": "2020-09-16T14:33:00+00:00",
        "reason_used": "Governing in-effect Flash Flood Emergency for southeastern Baldwin County including Gulf Shores and Foley; damage threat CATASTROPHIC; expires 2020-09-16T22:30:00+00:00."
      },
      {
        "product_or_dataset": "Flash Flood Warning KMOB.FF.W.0031 latest update",
        "issuer": "National Weather Service Mobile AL",
        "issue_time_utc": "2020-09-16T16:48:00+00:00",
        "reason_used": "Newest flash flood product in effect at the decision time that listed Gulf Shores and Foley; damage threat CONSIDERABLE; expires 2020-09-16T18:00:00+00:00."
      },
      {
        "product_or_dataset": "Flash Flood Warning KMOB.FF.W.0033",
        "issuer": "National Weather Service Mobile AL",
        "issue_time_utc": "2020-09-16T14:49:00+00:00",
        "reason_used": "Checked as an overlapping warning; it covered North Central Baldwin County and did not include Gulf Shores and Foley."
      },
      {
        "product_or_dataset": "Expired Flash Flood Warning KMOB.FF.W.0028",
        "issuer": "National Weather Service Mobile AL",
        "issue_time_utc": "2020-09-16T06:03:00+00:00",
        "reason_used": "Earlier Flash Flood Emergency with CATASTROPHIC tag that expired before the decision time at 2020-09-16T12:00:00+00:00."
      },
      {
        "product_or_dataset": "Flash Flood Watch FF.A.0007",
        "issuer": "National Weather Service Mobile AL",
        "issue_time_utc": "2020-09-16T14:50:00+00:00",
        "reason_used": "Context for continuing flood risk through Thursday morning, including Baldwin Coastal and Baldwin Central zones."
      },
      {
        "product_or_dataset": "Day 1 Excessive Rainfall Outlook",
        "issuer": "National Weather Service / Weather Prediction Center",
        "issue_time_utc": "2020-09-16T15:28:00+00:00",
        "reason_used": "County-scale excessive-rainfall risk context valid during the decision window."
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "At the decision time, 2020-09-16T17:00:00+00:00, KMOB.FF.W.0032 was in_effect and explicitly listed Gulf Shores and Foley among locations that would experience flash flooding.",
      "KMOB.FF.W.0032 carried the headline FLASH FLOOD EMERGENCY and the tag FLASH FLOOD DAMAGE THREAT...CATASTROPHIC, with FLASH FLOOD...RADAR INDICATED.",
      "KMOB.FF.W.0031 was newer, issued at 2020-09-16T16:48:00+00:00, and also listed Gulf Shores and Foley, but it was a separate overlapping warning with damage threat CONSIDERABLE and did not cancel or downgrade KMOB.FF.W.0032.",
      "KMOB.FF.W.0033 was in effect but described North Central Baldwin County and listed Bay Minette/Stockton-area locations, not Gulf Shores or Foley.",
      "The earlier Flash Flood Emergency KMOB.FF.W.0028 ended at 2020-09-16T12:00:00+00:00, five hours before the decision time, and was not current."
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
      "KMOB.FF.W.0032",
      "KMOB.FF.W.0031"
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
    "interpretation": "As of noon CDT on 2020-09-16, the governing flash-flood product for Gulf Shores and Foley was KMOB.FF.W.0032, a Flash Flood Emergency for southeastern Baldwin County with CATASTROPHIC damage threat and RADAR INDICATED flooding, scheduled to expire at 5:30 PM CDT. A newer 11:48 AM CDT product, KMOB.FF.W.0031, listed Gulf Shores and Foley with CONSIDERABLE threat, but it was a separate overlapping warning and did not downgrade or replace the still-active emergency. The official emergency product stated up to 20 inches had already fallen and expected 5 to 10 additional inches in 8 hours, equal to 127.0 to 254.0 mm and an average rate of 0.625 to 1.25 inches per hour. The product reported multiple water rescues and water entering homes and businesses, but did not state numeric counts, flood depths, confirmed shelters, verified safe routes, or a guaranteed storm total."
  }
}
```

## story.md

```markdown
At noon CDT Wednesday, September 16, 2020, this historical evaluation finds that Gulf Shores and Foley in southeastern Baldwin County remained under an active Flash Flood Emergency. The governing warning was KMOB.FF.W.0032, issued by the National Weather Service in Mobile at 9:33 AM CDT (2020-09-16T14:33:00Z) and scheduled to expire at 5:30 PM CDT (2020-09-16T22:30:00Z), leaving 330 minutes in the assessment window.

That warning carried the highest listed threat: FLASH FLOOD DAMAGE THREAT...CATASTROPHIC, with FLASH FLOOD...RADAR INDICATED. It specifically listed Gulf Shores and Foley among locations expected to experience flash flooding. The product said up to 20 inches of rain had already fallen, flash flooding was already occurring, and “multiple reports of water rescues” and water entering homes and businesses were beginning to come in. It also forecast EXPECTED RAINFALL...5-10 INCHES IN 8 HOURS, which is 127.0-254.0 mm, averaging about 0.625-1.25 inches per hour.

A newer flash flood product, KMOB.FF.W.0031, was issued at 11:48 AM CDT (2020-09-16T16:48:00Z) and also listed Gulf Shores and Foley, but it was a separate overlapping warning with CONSIDERABLE damage threat. It did not cancel, replace, or downgrade the still-active CATASTROPHIC emergency in KMOB.FF.W.0032. Another warning, KMOB.FF.W.0033, did not include Gulf Shores or Foley. An earlier emergency, KMOB.FF.W.0028, had expired at 7:00 AM CDT and was no longer current.

What is unknown from the official products by noon: exact rescue counts, number of flooded homes, flood depth at homes, verified safe routes, confirmed open shelters, and a guaranteed final storm total. The protective message from the governing warning was direct: move to higher ground now, avoid travel unless fleeing flood danger or under evacuation order, and never drive into flooded roads.
```