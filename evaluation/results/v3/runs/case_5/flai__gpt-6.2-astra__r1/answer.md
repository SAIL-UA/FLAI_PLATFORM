Southeastern Baldwin County, Alabama (including Gulf Shores and Foley) belongs to Timezone: America/Chicago (Central Time)  
Historical decision time: noon CDT Wednesday, September 16, 2020. Assessment window: noon to 5:30 p.m. CDT.

### assessment.json

```json
{
  "case_id": "case_5",
  "stage1": {
    "place": "Gulf Shores and Foley, southeastern Baldwin County, Alabama",
    "decision_time_utc": "2020-09-16T17:00:00Z",
    "window_end_utc": "2020-09-16T22:30:00Z"
  },
  "stage2": {
    "evidence_used": [
      {
        "event_id": "KMOB.FF.W.0032",
        "product": "Flash Flood Warning with Flash Flood Emergency headline",
        "issuer": "National Weather Service Mobile AL",
        "issued_utc": "2020-09-16T14:33:00Z"
      },
      {
        "event_id": "KMOB.FF.W.0031",
        "product": "Flash Flood Warning extension",
        "issuer": "National Weather Service Mobile AL",
        "issued_utc": "2020-09-16T16:48:00Z"
      },
      {
        "event_id": "KMOB.FF.W.0033",
        "product": "Flash Flood Warning for north central Baldwin County and other inland areas",
        "issuer": "National Weather Service Mobile AL",
        "issued_utc": "2020-09-16T14:49:00Z"
      },
      {
        "event_id": "KMOB.FF.W.0028",
        "product": "Expired Flash Flood Warning with Flash Flood Emergency headline",
        "issuer": "National Weather Service Mobile AL",
        "issued_utc": "2020-09-16T06:03:00Z"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "KMOB.FF.W.0032 and KMOB.FF.W.0031 both explicitly name Gulf Shores and Foley. The 16:48 UTC EXT action extends only KMOB.FF.W.0031; its OBSERVED detection and CONSIDERABLE damage threat do not change KMOB.FF.W.0032.",
      "KMOB.FF.W.0033 covers north central Baldwin County, not either southeastern Baldwin County town. The shared county code alone does not establish coverage.",
      "The earlier emergency KMOB.FF.W.0028 expired at 12:00 UTC; 17:00 minus 12:00 is 5 hours. Its reports are not new observations.",
      "At 17:00 UTC, KMOB.FF.W.0032 has 22:30 minus 17:00 = 330 minutes remaining; KMOB.FF.W.0031 has 18:00 minus 17:00 = 60 minutes remaining.",
      "KMOB.FF.W.0032 states 'Up to 20 inches' with no lower bound. Its tag is 'EXPECTED RAINFALL...5-10 INCHES IN 8 HOURS': 5 and 10 times 25.4 give 127 and 254 mm; 5/8 and 10/8 give 0.625 and 1.250 inches per hour. The eight-hour interval does not restart at noon. No numeric precipitation probability is stated."
    ],
    "newest_product_event_id": "KMOB.FF.W.0031",
    "newest_product_issued_utc": "2020-09-16T16:48:00Z",
    "newest_product_damage_threat": "CONSIDERABLE",
    "newest_product_downgrades_emergency": false,
    "expired_emergency_event_id": "KMOB.FF.W.0028",
    "expired_emergency_end_utc": "2020-09-16T12:00:00Z",
    "hours_since_expired_emergency_ended": 5,
    "warning_0033_includes_gulf_shores_and_foley": false
  },
  "stage4": {
    "official_flash_flood_warning_status": "in_effect",
    "flash_flood_emergency_in_effect": true,
    "governing_warning_event_id": "KMOB.FF.W.0032",
    "governing_damage_threat": "CATASTROPHIC",
    "governing_flood_detection": "RADAR INDICATED",
    "governing_issue_utc": "2020-09-16T14:33:00Z",
    "governing_expires_utc": "2020-09-16T22:30:00Z",
    "governing_minutes_remaining": 330,
    "warnings_in_effect_for_place": [
      "KMOB.FF.W.0032",
      "KMOB.FF.W.0031"
    ],
    "concurrent_warning_expires_utc": "2020-09-16T18:00:00Z",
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
    "interpretation": "The catastrophic Flash Flood Emergency governs both towns at noon. The newer bulletin extends a separate overlapping warning, not the emergency. Neither warning's scheduled end establishes when floodwaters will recede. The rainfall ranges cover overlapping areas and periods and cannot be added to obtain a storm total for either town."
  }
}
```

### story.md

**Historical briefing — noon CDT, Wednesday, September 16, 2020.** Following Hurricane Sally’s landfall, Gulf Shores and Foley remain under a **Flash Flood Emergency. Move to higher ground now.** The National Weather Service in Mobile named both towns in its 9:33 a.m. warning (KMOB.FF.W.0032) for southeastern Baldwin County. It described a **CATASTROPHIC** damage threat from flooding already underway. The warning is scheduled through 5:30 p.m. CDT; that is not an all-clear time.

Doppler radar indicated that up to 20 inches of rain had already fallen in the warned area by 9:30 a.m. The warning forecast 5 to 10 inches over eight hours. Reports described water rescues and water entering homes and businesses, but did not say how many rescues or homes were involved, or how deep the water was.

At 11:48 a.m., NWS Mobile extended a separate warning (KMOB.FF.W.0031) covering both towns until 1 p.m. It cited emergency management reports of observed flooding, with 10 to 25 inches already fallen across the broader area and another 5 to 10 inches possible. Its **CONSIDERABLE** threat rating does not downgrade the emergency. The two forecasts cannot be added into a storm total for either town. The 9:49 a.m. warning (KMOB.FF.W.0033) covers north central Baldwin County, not these towns. An earlier emergency (KMOB.FF.W.0028) expired at 7 a.m., five hours before this briefing.

Do not travel unless escaping a flood-prone area or following an evacuation order. The warnings do not identify an open shelter or verify a safe route. Stay away from low crossings and underpasses; if water covers the road, turn around. Coastal residents should also follow official storm surge warnings.