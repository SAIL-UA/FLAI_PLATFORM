Gulf Shores belongs to Timezone: America/Chicago (Central Time)  
Foley belongs to Timezone: America/Chicago (Central Time)

## assessment.json

```json
{
  "case_id": "case_5",
  "stage1": {
    "place": "Gulf Shores and Foley, southeastern Baldwin County, Alabama",
    "decision_time_utc": "2020-09-16T17:00:00+00:00",
    "window_end_utc": "2020-09-16T22:30:00+00:00",
    "decision_time_local": "2020-09-16T12:00:00-05:00",
    "timezone": "America/Chicago",
    "timezone_display_name": "Central Time"
  },
  "stage2": {
    "evidence_used": [
      {
        "event_id": "KMOB.FF.W.0032",
        "product": "Flash Flood Warning / Flash Flood Emergency",
        "issuer": "National Weather Service Mobile AL (MOB)",
        "issue_time_utc": "2020-09-16T14:33:00+00:00"
      },
      {
        "event_id": "KMOB.FF.W.0031",
        "product": "Flash Flood Warning, latest extension",
        "issuer": "National Weather Service Mobile AL (MOB)",
        "issue_time_utc": "2020-09-16T16:48:00+00:00"
      },
      {
        "event_id": "KMOB.FF.W.0033",
        "product": "Flash Flood Warning",
        "issuer": "National Weather Service Mobile AL (MOB)",
        "issue_time_utc": "2020-09-16T14:49:00+00:00"
      },
      {
        "event_id": "KMOB.FF.W.0028",
        "product": "Expired Flash Flood Warning / earlier Flash Flood Emergency",
        "issuer": "National Weather Service Mobile AL (MOB)",
        "issue_time_utc": "2020-09-16T06:03:00+00:00"
      },
      {
        "event_id": "KMOB.FF.A.0007",
        "product": "Flood Watch, latest continuation",
        "issuer": "National Weather Service Mobile AL (MOB)",
        "issue_time_utc": "2020-09-16T14:50:00+00:00"
      },
      {
        "event_id": "KMOB.FL.W.0073",
        "product": "Flood Warning, Fish River near Silverhill",
        "issuer": "National Weather Service Mobile AL (MOB)",
        "issue_time_utc": "2020-09-16T13:42:00+00:00"
      },
      {
        "event_id": "KMOB.FL.W.0074",
        "product": "Flood Warning, Styx River near Elsanor",
        "issuer": "National Weather Service Mobile AL (MOB)",
        "issue_time_utc": "2020-09-16T13:42:00+00:00"
      },
      {
        "event_id": "NWS_MOB_AFD_20200916",
        "product": "Area Forecast Discussion",
        "issuer": "National Weather Service Mobile AL (MOB)",
        "issue_time_utc": "2020-09-16T12:22:00+00:00"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "KMOB.FF.W.0032 explicitly includes Gulf Shores and Foley and remains in effect at the decision time.",
      "KMOB.FF.W.0032 is the governing warning because it carries the highest damage-threat tag, CATASTROPHIC, and is a Flash Flood Emergency.",
      "KMOB.FF.W.0031 was updated later, at 16:48 UTC (11:48 AM CDT), and covers Gulf Shores and Foley with a CONSIDERABLE damage threat. It does not cancel, replace, or downgrade the still-in-effect emergency KMOB.FF.W.0032.",
      "KMOB.FF.W.0033 was issued at 14:49 UTC but covers north central Baldwin County and does not include Gulf Shores or Foley.",
      "The earlier emergency KMOB.FF.W.0028 expired at 12:00 UTC. At the 17:00 UTC decision time, it had ended 5.0 hours earlier and is not a current warning.",
      "The scheduled expiry of KMOB.FF.W.0032 is 22:30 UTC (5:30 PM CDT); that time does not establish when flooding will end."
    ],
    "newest_product_event_id": "KMOB.FF.W.0031",
    "newest_product_issued_utc": "2020-09-16T16:48:00+00:00",
    "newest_product_damage_threat": "CONSIDERABLE",
    "newest_product_downgrades_emergency": true,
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
    "interpretation": "At noon CDT, Gulf Shores and Foley remained under an in-effect Flash Flood Emergency through the scheduled 5:30 PM CDT expiry of KMOB.FF.W.0032. The warning described a particularly dangerous, life-threatening situation, with up to 20 inches already fallen and 5 to 10 additional inches expected in 8 hours. The later KMOB.FF.W.0031 product covering the same towns used the lower CONSIDERABLE tag, but it was an overlapping warning rather than a replacement for KMOB.FF.W.0032; therefore the emergency remained the controlling threat. KMOB.FF.W.0033 was newer than the emergency but did not include Gulf Shores or Foley. No official product supplied numerical counts of rescues, flooded homes, shelter availability, verified safe routes, flood depth at homes, or a guaranteed storm-total rainfall."
  }
}
```

## story.md

```markdown
# Historical Public Briefing: Hurricane Sally Flash Flood Emergency

**Decision time: noon CDT, Wednesday, September 16, 2020 (17:00 UTC).** This assessment covers Gulf Shores and Foley in southeastern Baldwin County through the scheduled **5:30 PM CDT (22:30 UTC)** expiration of the governing warning.

Hurricane Sally was producing a catastrophic, rapidly evolving flood emergency along coastal Baldwin County. The NWS Mobile Area Forecast Discussion issued at **7:22 AM CDT (12:22 UTC)** described life-threatening flash flooding, inundated and impassable roads, and dangerous river flooding as Sally moved ashore.

The controlling product was **Flash Flood Warning KMOB.FF.W.0032**, issued at **9:33 AM CDT (14:33 UTC)**. It explicitly included **Gulf Shores and Foley**, carried the tags **FLASH FLOOD—RADAR INDICATED** and **FLASH FLOOD DAMAGE THREAT—CATASTROPHIC**, and called this a **Flash Flood Emergency** and “particularly dangerous situation.” Up to **20 inches** had already fallen; another **5–10 inches in 8 hours** was expected. That equals **127–254 mm**, or an average rate of **0.625–1.25 inches per hour**.

A newer product, **KMOB.FF.W.0031**, was issued at **11:48 AM CDT (16:48 UTC)** and covered both towns with a **CONSIDERABLE** threat. It did not replace or downgrade the still-active emergency. Warning **0033**, issued at **9:49 AM CDT**, did not include Gulf Shores or Foley. An earlier emergency, **KMOB.FF.W.0028**, expired at **7:00 AM CDT** and was no longer current.

Residents should **move to higher ground now**, obey evacuation instructions, and do not travel unless fleeing flooding or an evacuation order. Turn around at flooded roads; never drive around barricades. Exact flood depths, shelter availability, safe routes, and rescue totals were not provided by the official products. River flooding was also worsening: Fish River and Styx River forecasts called for major flooding.

**Sources:** NWS products issued 9:33 AM, 9:49 AM, 11:48 AM, and 11:50 AM CDT; NWS Area Forecast Discussion issued 7:22 AM CDT.
```