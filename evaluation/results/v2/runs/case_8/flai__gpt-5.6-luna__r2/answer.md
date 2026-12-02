Tuscaloosa belongs to Timezone: America/Chicago (Central Time)

## `assessment.json`

```json
{
  "case_id": "case_8",
  "stage1": {
    "place": "Tuscaloosa, Tuscaloosa County, Alabama",
    "decision_time_utc": "2025-04-06T13:45:00+00:00",
    "window_end_utc": "2025-04-06T16:30:00+00:00"
  },
  "stage2": {
    "evidence_used": [
      {
        "product": "Flash Flood Statement cancelling KBMX.FF.W.0009 and replacing it with a Flood Advisory",
        "event_id": "KBMX.FF.W.0009",
        "issuer": "National Weather Service Birmingham, Alabama (KBMX)",
        "issue_time_utc": "2025-04-06T13:27:00+00:00",
        "relevance": "Established that the Tuscaloosa County Flash Flood Warning was cancelled and replaced before the decision time."
      },
      {
        "product": "Flood Advisory / Flood Statement",
        "event_id": "KBMX.FA.Y.0029",
        "issuer": "National Weather Service Birmingham, Alabama (KBMX)",
        "issue_time_utc": "2025-04-06T13:27:00+00:00",
        "relevance": "Current advisory for Tuscaloosa County through 945 AM CDT, with rainfall already fallen and additional rainfall expected."
      },
      {
        "product": "Flood Advisory / Flood Statement",
        "event_id": "KBMX.FA.Y.0025",
        "issuer": "National Weather Service Birmingham, Alabama (KBMX)",
        "issue_time_utc": "2025-04-06T10:33:00+00:00",
        "relevance": "Current broader advisory including Tuscaloosa County through 1130 AM CDT."
      },
      {
        "product": "Flood Watch",
        "event_id": "KBMX.FA.A.0003",
        "issuer": "National Weather Service Birmingham, Alabama (KBMX)",
        "issue_time_utc": "2025-04-06T09:22:00+00:00",
        "relevance": "Flood Watch remained in effect for Tuscaloosa through Monday evening, expiring 2025-04-08T00:00:00Z."
      },
      {
        "product": "Area Forecast Discussion",
        "issuer": "National Weather Service Birmingham, Alabama (KBMX)",
        "issue_time_utc": "2025-04-06T10:33:00+00:00",
        "relevance": "Provided event context, including continued heavy rain and localized flooding concerns."
      },
      {
        "product": "Excessive Rainfall Outlook, Day 1",
        "issuer": "National Weather Service",
        "issue_time_utc": "2025-04-06T08:15:00+00:00",
        "relevance": "Moderate-risk coverage over 33.9% of Tuscaloosa County and Slight-risk coverage over the entire county."
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "At 8:45 AM CDT, the Tuscaloosa County Flash Flood Warning was not current: its latest product was a cancellation issued at 8:27 AM CDT.",
      "The cancellation explicitly stated that the warning was replaced with Flood Advisory KBMX.FA.Y.0029.",
      "Flood Advisory KBMX.FA.Y.0029 remained in effect until 9:45 AM CDT, while Flood Advisory KBMX.FA.Y.0025 remained in effect until 11:30 AM CDT.",
      "The Flood Watch remained in effect for Tuscaloosa County through Monday evening.",
      "No flooded-road count, confirmed shelter count, verified safe-route count, or guaranteed storm-total rainfall was stated in the official products."
    ],
    "most_recent_ffw_event_id": "KBMX.FF.W.0009",
    "ffw_cancelled_utc": "2025-04-06T13:27:00+00:00",
    "ffw_original_end_utc": "2025-04-06T14:45:00+00:00",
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
    "replacing_advisory_expires_utc": "2025-04-06T14:45:00+00:00",
    "replacing_advisory_minutes_remaining": 60,
    "last_advisory_end_utc": "2025-04-06T16:30:00+00:00",
    "advisory_rain_fallen_in": [
      2.5,
      3.0
    ],
    "advisory_additional_rain_in": [
      0.5,
      1.0
    ],
    "cancelled_warning_rain_fallen_in": [
      1.5,
      2.0
    ],
    "flood_watch_in_effect": true,
    "flood_watch_event_id": "KBMX.FA.A.0003",
    "flood_watch_expires_utc": "2025-04-08T00:00:00+00:00",
    "flood_watch_hours_remaining": 34.25,
    "damage_threat_tag": null,
    "primary_protective_action": "avoid_flooded_roads",
    "flooded_road_count": null,
    "confirmed_open_shelters": null,
    "verified_safe_routes": null,
    "guaranteed_storm_total_in": null,
    "interpretation": "The Flash Flood Warning for Tuscaloosa County was cancelled at 8:27 AM CDT and replaced by a Flood Advisory; it was not in effect at the 8:45 AM CDT decision time. Minor urban and small-stream flooding remained possible, with 2.5 to 3.0 inches already reported and another 0.5 to 1.0 inches possible under the replacing advisory. A second Flood Advisory remained in effect through 11:30 AM CDT, and the broader Flood Watch continued through Monday evening. Residents should avoid flooded roads, turn around rather than drive through floodwater, report flooding safely, and continue monitoring official updates."
  }
}
```

## `story.md`

# Tuscaloosa Flood Briefing — 8:45 AM CDT, April 6, 2025

Tuscaloosa belongs to Timezone: America/Chicago (Central Time). This historical briefing reflects National Weather Service products available at **8:45 AM CDT Sunday, April 6, 2025** during a multi-day heavy-rain event.

The **Flash Flood Warning for southwestern Tuscaloosa County was no longer in effect**. NWS Birmingham cancelled warning **KBMX.FF.W.0009** at **8:27 AM CDT**—18 minutes before this briefing—and replaced it with **Flood Advisory KBMX.FA.Y.0029**, valid until **9:45 AM CDT**. A broader advisory, **KBMX.FA.Y.0025**, also included Tuscaloosa County and remained valid until **11:30 AM CDT**. Therefore, the current short-fuse product was a **Flood Advisory**, not a Flash Flood Warning.

The replacing advisory reported **2.5 to 3 inches of rain already fallen**, with another **0.5 to 1 inch possible**. The broader advisory cited **0.5 to 1.5 inches already fallen** and **1 to 2 additional inches possible** across its larger area. A **Flood Watch, KBMX.FA.A.0003, remained in effect through Monday evening**, expiring at **7:00 PM CDT Monday, April 7**. The watch was issued at **4:22 AM CDT** and updated at **5:22 AM CDT**. The Day 1 Excessive Rainfall Outlook issued at **3:15 AM CDT** placed all of Tuscaloosa County in the Slight-risk area, with Moderate-risk coverage over **33.9%** of the county.

Tell residents to **avoid flooded roads, turn around rather than drive through water, and report flooding only when safe**. Continue monitoring official updates because additional rain was possible. The products did not provide counts of flooded roads, open shelters, verified safe routes, or a guaranteed storm-total rainfall.