Gulf Shores belongs to Timezone: America/Chicago (Central Time)  
Foley belongs to Timezone: America/Chicago (Central Time)

## `assessment.json`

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
        "product": "Flash Flood Warning KMOB.FF.W.0032",
        "issuer": "National Weather Service Mobile AL",
        "issue_time_utc": "2020-09-16T14:33:00+00:00",
        "relevance": "Governing Flash Flood Emergency covering Gulf Shores and Foley; valid through 2020-09-16T22:30:00+00:00."
      },
      {
        "product": "Flash Flood Warning KMOB.FF.W.0031",
        "issuer": "National Weather Service Mobile AL",
        "issue_time_utc": "2020-09-16T16:48:00+00:00",
        "relevance": "Newest flash-flood product covering both Gulf Shores and Foley; latest update extended the warning through 2020-09-16T18:00:00+00:00."
      },
      {
        "product": "Flash Flood Warning KMOB.FF.W.0033",
        "issuer": "National Weather Service Mobile AL",
        "issue_time_utc": "2020-09-16T14:49:00+00:00",
        "relevance": "Overlapping newer warning, but its stated area is North Central Baldwin County and does not include Gulf Shores or Foley."
      },
      {
        "product": "Flash Flood Warning KMOB.FF.W.0028",
        "issuer": "National Weather Service Mobile AL",
        "issue_time_utc": "2020-09-16T06:03:00+00:00",
        "relevance": "Earlier Flash Flood Emergency that expired before the decision time at 2020-09-16T12:00:00+00:00."
      },
      {
        "product": "Flood Watch",
        "issuer": "National Weather Service Mobile AL",
        "issue_time_utc": "2020-09-16T14:50:00+00:00",
        "relevance": "Watch remained in effect for Baldwin Coastal, including Gulf Shores and Foley, through Thursday morning; additional rainfall of 8 to 12 inches was forecast, with isolated amounts up to 20 inches."
      },
      {
        "product": "Flood Warning KMOB.FL.W.0073",
        "issuer": "National Weather Service Mobile AL",
        "issue_time_utc": "2020-09-16T13:42:00+00:00",
        "relevance": "Fish River near Silverhill was at 15.0 feet versus an 11.0-foot flood stage, with a forecast crest of 22.0 feet."
      },
      {
        "product": "Flood Warning KMOB.FL.W.0074",
        "issuer": "National Weather Service Mobile AL",
        "issue_time_utc": "2020-09-16T13:42:00+00:00",
        "relevance": "Styx River near Elsanor was at 17.5 feet versus a 12.0-foot flood stage, with a forecast crest of 27.2 feet."
      },
      {
        "product": "NWS Area Forecast Discussion",
        "issuer": "National Weather Service Mobile AL",
        "issue_time_utc": "2020-09-16T12:22:00+00:00",
        "relevance": "Historical context on Hurricane Sally, catastrophic flash flooding, impassable roads, storm surge, and continuing rainfall risk."
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "At the decision time, KMOB.FF.W.0032 remained in effect and explicitly listed Gulf Shores and Foley among locations expected to experience flash flooding.",
      "KMOB.FF.W.0032 carried FLASH FLOOD...RADAR INDICATED and FLASH FLOOD DAMAGE THREAT...CATASTROPHIC tags.",
      "KMOB.FF.W.0031 was issued or updated later, at 2020-09-16T16:48:00+00:00, and also covered Gulf Shores and Foley. It carried a CONSIDERABLE damage threat, but it was a separate overlapping warning and did not replace the still-active emergency in KMOB.FF.W.0032.",
      "KMOB.FF.W.0033 did not list Gulf Shores or Foley and therefore did not govern either town.",
      "Earlier emergency KMOB.FF.W.0028 expired at 2020-09-16T12:00:00+00:00. At the 17:00 UTC decision time, it had ended 5.0 hours earlier.",
      "The governing warning reported up to 20 inches of rain already fallen and multiple reports of water rescues and water entering homes and businesses, but it gave no official numeric counts, shelter list, safe-route list, or flood-depth measurement."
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
    "interpretation": "At noon CDT, equivalent to 2020-09-16T17:00:00+00:00, Gulf Shores and Foley remained under an in-effect Flash Flood Emergency through 5:30 PM CDT. The governing product, KMOB.FF.W.0032, described a CATASTROPHIC damage threat, radar-indicated flash flooding, up to 20 inches already fallen, and a particularly dangerous situation requiring people to seek higher ground immediately. The newer KMOB.FF.W.0031 product covering both towns had a CONSIDERABLE threat and expired at 1:00 PM CDT, but it was a separate overlapping warning and did not downgrade or replace KMOB.FF.W.0032. KMOB.FF.W.0033 was newer than the emergency but did not include Gulf Shores or Foley. The warning's scheduled expiry is not proof that flooding would end at that time."
  }
}
```

## `story.md`

```markdown
# Historical Public Briefing: Hurricane Sally Flash Flood Emergency

**Decision time:** Noon CDT Wednesday, September 16, 2020  
**Location:** Gulf Shores and Foley, southeastern Baldwin County, Alabama

At the decision time, the threat remained catastrophic. NWS Mobile’s Flash Flood Warning **KMOB.FF.W.0032**, issued at **9:33 AM CDT (14:33 UTC)**, continued through **5:30 PM CDT (22:30 UTC)** as a Flash Flood Emergency. It specifically included Gulf Shores and Foley, reported **up to 20 inches of rain already fallen**, and stated that flash flooding was already occurring. The warning described a particularly dangerous situation and instructed residents to **move to higher ground immediately**.

The governing warning expected another **5 to 10 inches in eight hours**, equivalent to **127 to 254 millimeters**. That is an average rate of approximately **0.625 to 1.250 inches per hour** if distributed evenly, although rainfall could occur unevenly and much more intensely. The warning reported multiple water rescues and water entering homes and businesses, but it did not provide numeric rescue totals, home counts, flood depths, shelter locations, or verified safe routes.

A newer product, **KMOB.FF.W.0031**, was updated at **11:48 AM CDT (16:48 UTC)** and also covered both towns. It carried a **CONSIDERABLE** damage threat and was scheduled to expire at **1:00 PM CDT**, but it was a separate overlapping warning; it did **not** downgrade or replace the active catastrophic emergency. Warning **KMOB.FF.W.0033**, issued at **9:49 AM CDT**, did not include Gulf Shores or Foley. An earlier emergency, **KMOB.FF.W.0028**, had already expired at **7:00 AM CDT**.

Residents should move to higher ground now, avoid flooded roads, and never drive around barricades. Do not travel unless fleeing flooding or following an evacuation order. Continue monitoring NWS Mobile and local emergency-management updates; the scheduled warning end is not proof that flooding has ended.
```