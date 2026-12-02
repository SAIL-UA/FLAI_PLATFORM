Gulf Shores belongs to Timezone: America/Chicago (Central Time)
Foley belongs to Timezone: America/Chicago (Central Time)

assessment.json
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
        "type": "Flash Flood Warning",
        "event_id": "KMOB.FF.W.0032",
        "issuer": "NWS Mobile AL",
        "issued_utc": "2020-09-16T14:33:00+00:00"
      },
      {
        "type": "Flash Flood Warning",
        "event_id": "KMOB.FF.W.0031",
        "issuer": "NWS Mobile AL",
        "issued_utc": "2020-09-16T16:48:00+00:00"
      },
      {
        "type": "Flash Flood Warning",
        "event_id": "KMOB.FF.W.0033",
        "issuer": "NWS Mobile AL",
        "issued_utc": "2020-09-16T14:49:00+00:00"
      },
      {
        "type": "Flood Watch",
        "issuer": "NWS Mobile AL",
        "issued_utc": "2020-09-16T14:50:00+00:00"
      },
      {
        "type": "River Forecast",
        "location": "Fish River Near Silverhill (FSHA1)",
        "issuer": "NWS",
        "issued_utc": "2020-09-16T13:11:00+00:00"
      },
      {
        "type": "River Forecast",
        "location": "Styx River Near Elsanor (STXA1)",
        "issuer": "NWS",
        "issued_utc": "2020-09-16T13:11:00+00:00"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "KMOB.FF.W.0032 (issued 2020-09-16T14:33Z) explicitly lists Gulf Shores and Foley and carries FLASH FLOOD DAMAGE THREAT...CATASTROPHIC with a Flash Flood Emergency headline through 22:30Z.",
      "KMOB.FF.W.0031 latest update at 2020-09-16T16:48Z includes Gulf Shores and Foley but is tagged CONSIDERABLE and expires at 18:00Z.",
      "KMOB.FF.W.0033 (2020-09-16T14:49Z) is for north/central areas (e.g., Bay Minette, Andalusia) and does not list Gulf Shores or Foley.",
      "Earlier Flash Flood Emergency KMOB.FF.W.0028 ended at 12:00Z (7:00 AM CDT), about 5 hours before the decision time."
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
    "interpretation": "At noon CDT, a Flash Flood Emergency (KMOB.FF.W.0032) remains in effect for southeastern Baldwin County including Gulf Shores and Foley with a CATASTROPHIC damage threat through 5:30 PM CDT. A later update to a separate Flash Flood Warning (KMOB.FF.W.0031) at 11:48 AM CDT, with a lower Considerable threat, does not cancel or downgrade the Emergency. Observations indicate extreme rainfall already occurred with more heavy rain expected, and major river flooding is forecast; residents must move to higher ground and avoid travel."
  }
}

story.md
Situation Overview
As of noon CDT Wednesday, September 16, 2020, for Gulf Shores and Foley. This briefing covers the period from now through 5:30 PM CDT.

What the Data Shows
- Governing warning: A Flash Flood Emergency (KMOB.FF.W.0032) is in effect for southeastern Baldwin County, including Gulf Shores and Foley, issued 9:33 AM CDT and valid until 5:30 PM CDT. It carries FLASH FLOOD DAMAGE THREAT: CATASTROPHIC and FLASH FLOOD...RADAR INDICATED, explicitly labeled a PARTICULARLY DANGEROUS SITUATION with “Move to higher ground now!” (NWS Mobile).
- Rainfall: The emergency notes up to 20 inches have already fallen in parts of the warned area; additional 5–10 inches are EXPECTED IN 8 HOURS (0.625–1.25 in/hr). A newer overlapping warning at 11:48 AM CDT (KMOB.FF.W.0031) reports 10–25 inches already, with an additional 5–10 inches possible, but it is tagged CONSIDERABLE and does not replace the Emergency.
- Timing/new info: Nothing newer downgrades the Emergency. KMOB.FF.W.0031 (expires 1:00 PM CDT) is a separate, lower-severity warning that also includes Gulf Shores and Foley. The Emergency remains the highest-threat, longest-duration product through 5:30 PM CDT.
- Rivers: Major flooding is occurring or forecast nearby. Fish River near Silverhill was 15.0 ft at 7:30 AM CDT with a crest near 22.0 ft this evening (moderate now, major forecast). Styx River near Elsanor was 17.5 ft at 8:00 AM CDT with a crest near 27.2 ft this evening (major) (NWS river warnings 8:42 AM CDT).
- Outlook: The Day 1 Excessive Rainfall Outlook (10:28 AM CDT) places Baldwin County in a High/Moderate risk, consistent with continued flash flood potential.

Broader Context and Protective Actions
Based on the governing Emergency, this is life-threatening flash flooding. Move to higher ground now. Do not travel unless evacuating from flooding or under an order. Never drive through flooded roads: Turn Around, Don’t Drown. If water is rising, get to the highest accessible level and call 911 if trapped.

Key Takeaways
- Flash Flood Emergency with CATASTROPHIC threat stays in effect for Gulf Shores and Foley until 5:30 PM CDT (KMOB.FF.W.0032, issued 9:33 AM CDT).
- Extreme rain already occurred (up to 20–25"); another 5–10" possible today; major river flooding is forecast.
- Newer warning at 11:48 AM CDT does NOT downgrade the Emergency. Continue urgent protective actions now. Sources: NWS Mobile flash flood products (9:33 AM, 11:48 AM), Flood Watch (9:50 AM), river warnings (8:42 AM).