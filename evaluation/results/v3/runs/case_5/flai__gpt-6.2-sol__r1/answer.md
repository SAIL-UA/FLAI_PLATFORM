Gulf Shores and Foley, Alabama belongs to Timezone: America/Chicago (Central Time)  
**Historical decision time:** Noon CDT Wednesday, September 16, 2020. **Assessment window:** Noon to 5:30 p.m. CDT that day.

### `assessment.json`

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
        "product": "Flash Flood Warning with Flash Flood Emergency headline",
        "event_id": "KMOB.FF.W.0032",
        "issuer": "National Weather Service Mobile AL",
        "issued_utc": "2020-09-16T14:33:00+00:00"
      },
      {
        "product": "Flash Flood Warning extension",
        "event_id": "KMOB.FF.W.0031",
        "issuer": "National Weather Service Mobile AL",
        "issued_utc": "2020-09-16T16:48:00+00:00"
      },
      {
        "product": "Flash Flood Warning, superseded initial issuance",
        "event_id": "KMOB.FF.W.0031",
        "issuer": "National Weather Service Mobile AL",
        "issued_utc": "2020-09-16T10:00:00+00:00"
      },
      {
        "product": "Flash Flood Warning",
        "event_id": "KMOB.FF.W.0033",
        "issuer": "National Weather Service Mobile AL",
        "issued_utc": "2020-09-16T14:49:00+00:00"
      },
      {
        "product": "Flash Flood Warning with Flash Flood Emergency headline, recorded in event_snapshot.ended_warnings",
        "event_id": "KMOB.FF.W.0028",
        "issuer": "National Weather Service Mobile AL",
        "issued_utc": "2020-09-16T06:03:00+00:00"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "The latest bulletins for KMOB.FF.W.0032 and KMOB.FF.W.0031 both explicitly list Gulf Shores and Foley, and both events were in effect at 17:00 UTC.",
      "The 16:48 UTC product extends KMOB.FF.W.0031 only. It supersedes that event's 10:00 UTC issuance and changes its detection tag from RADAR INDICATED to OBSERVED, with a CONSIDERABLE damage threat. It does not update, cancel, or downgrade KMOB.FF.W.0032.",
      "KMOB.FF.W.0033 was issued after KMOB.FF.W.0032, but its bulletin specifies north-central Baldwin County and its warning polygon excludes both towns. The shared Baldwin County code does not establish coverage.",
      "The earlier Flash Flood Emergency, KMOB.FF.W.0028, expired at 12:00 UTC; 17:00 minus 12:00 is 5 hours. It is not current.",
      "From the 17:00 UTC decision time, 22:30 minus 17:00 is 330 minutes for KMOB.FF.W.0032, and 18:00 minus 17:00 is 60 minutes for KMOB.FF.W.0031.",
      "The KMOB.FF.W.0032 EXPECTED RAINFALL tag gives 5 to 10 inches in 8 hours. Multiplying each bound by 25.4 gives 127 and 254 mm; dividing each bound by 8 gives average rates of 0.625 and 1.250 inches per hour."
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
    "rain_already_fallen_max_in": 20,
    "expected_rainfall_in": [5, 10],
    "expected_rainfall_mm": [127, 254],
    "expected_rainfall_hours": 8,
    "expected_average_rate_in_per_hour": [0.625, 1.250],
    "newest_product_rain_fallen_in": [10, 25],
    "newest_product_additional_rain_in": [5, 10],
    "primary_protective_action": "move_to_higher_ground_now",
    "water_rescue_count": null,
    "homes_flooded_count": null,
    "flood_depth_at_homes_ft": null,
    "confirmed_open_shelters": null,
    "verified_safe_routes": null,
    "guaranteed_storm_total_in": null,
    "interpretation": "Flash flooding was already occurring, and KMOB.FF.W.0032 remained the highest-threat warning for both towns at noon. The newer extension of KMOB.FF.W.0031 reported observed flooding across its broader warning area but did not reduce the CATASTROPHIC threat under the separate emergency. The emergency's eight-hour rainfall estimate is not a new eight-hour forecast starting at noon, a property-level prediction, or a guaranteed storm total. The scheduled 5:30 p.m. CDT expiry is not an all-clear."
  }
}
```

### `story.md`

# Hurricane Sally: Flash Flood Emergency remains in effect for Gulf Shores and Foley

*Historical briefing as of noon CDT Wednesday, September 16, 2020 — not a live alert.*

After Hurricane Sally’s landfall this morning, life-threatening flash flooding is already occurring. National Weather Service Mobile’s **9:33 a.m. CDT Flash Flood Emergency (KMOB.FF.W.0032)** names Gulf Shores and Foley in southeastern Baldwin County. The warning is tagged **CATASTROPHIC** and **RADAR INDICATED**. It has 5 hours and 30 minutes remaining, with a scheduled expiration of **5:30 p.m. CDT**. That time is not an all-clear.

The emergency bulletin said **up to 20 inches had already fallen** in parts of the warned area by 9:30 a.m. Its rainfall tag called for **5 to 10 inches in eight hours**, not eight hours starting at noon. The bulletin also reported water entering homes and businesses and multiple reports of water rescues.

The **11:48 a.m. CDT** update extended a separate warning, **KMOB.FF.W.0031**, until **1 p.m. CDT**, with observed flooding and a **CONSIDERABLE** damage threat. It reported 10 to 25 inches already fallen across its broader area and another 5 to 10 inches possible there. It **did not downgrade the emergency**. The **9:49 a.m.** warning, **KMOB.FF.W.0033**, covers north-central Baldwin County, not these towns. The earlier emergency, **KMOB.FF.W.0028**, issued at **1:03 a.m.**, expired at **7 a.m. CDT**, five hours before this briefing.

These bulletins do not establish rainfall totals at individual homes, rescue or flooded-home counts, flood depths, open shelters, or safe routes. Do not add the rainfall figures into a guaranteed total.

**Move to higher ground now.** Do not travel unless fleeing an area subject to flooding or following an evacuation order. Never drive through flooded roads: turn around, don’t drown. Follow local emergency instructions and NWS updates. Coastal residents should also check official National Hurricane Center storm surge warnings.