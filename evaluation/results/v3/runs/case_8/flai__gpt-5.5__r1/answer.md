Tuscaloosa, Tuscaloosa County, Alabama belongs to Timezone: America/Chicago (Central Time)

## assessment.json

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
        "source": "Flash Flood Statement cancelling Flash Flood Warning KBMX.FF.W.0009",
        "issuer": "NWS Birmingham, AL (KBMX)",
        "issue_time_utc": "2025-04-06T13:27:00+00:00",
        "event_id": "KBMX.FF.W.0009",
        "details_used": "Latest VTEC action CAN; status cancelled before the 13:45 UTC decision time; headline says the warning was replaced with a Flood Advisory."
      },
      {
        "source": "Flood Advisory / Flood Statement KBMX.FA.Y.0029",
        "issuer": "NWS Birmingham, AL (KBMX)",
        "issue_time_utc": "2025-04-06T13:27:00+00:00",
        "event_id": "KBMX.FA.Y.0029",
        "details_used": "In effect for Tuscaloosa County until 2025-04-06T14:45:00+00:00; replaced the Flash Flood Warning; 2.5 to 3.0 inches had fallen with 0.5 to 1.0 inch additional expected."
      },
      {
        "source": "Flood Advisory / Flood Statement KBMX.FA.Y.0025",
        "issuer": "NWS Birmingham, AL (KBMX)",
        "issue_time_utc": "2025-04-06T10:33:00+00:00",
        "event_id": "KBMX.FA.Y.0025",
        "details_used": "In effect for Tuscaloosa County and other central Alabama counties until 2025-04-06T16:30:00+00:00; 0.5 to 1.5 inches had fallen with 1.0 to 2.0 inches additional expected."
      },
      {
        "source": "Flood Watch KBMX.FA.A.0003",
        "issuer": "NWS Birmingham, AL (KBMX)",
        "issue_time_utc": "2025-04-06T09:22:00+00:00",
        "event_id": "KBMX.FA.A.0003",
        "details_used": "Flood Watch remained in effect through Monday evening, ending 2025-04-08T00:00:00+00:00; expected rainfall range 2.0 to 4.0 inches."
      },
      {
        "source": "NWS Area Forecast Discussion",
        "issuer": "NWS Birmingham, AL (KBMX)",
        "issue_time_utc": "2025-04-06T10:33:00+00:00",
        "event_id": null,
        "details_used": "Heavy rainfall expected through the day; slow-moving system; flooding concern through the day."
      },
      {
        "source": "Day 1 Excessive Rainfall Outlook",
        "issuer": "Weather Prediction Center",
        "issue_time_utc": "2025-04-06T08:15:00+00:00",
        "event_id": null,
        "details_used": "Tuscaloosa County was fully covered by Slight Risk and 33.9% covered by Moderate Risk during the valid period beginning 2025-04-06T12:00:00+00:00."
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "At the 2025-04-06T13:45:00+00:00 decision time, Flash Flood Warning KBMX.FF.W.0009 was not current; the latest product had VTEC action CAN at 2025-04-06T13:27:00+00:00.",
      "The cancelled Flash Flood Warning KBMX.FF.W.0009 covered Tuscaloosa County FIPS 01125 and originally had a scheduled end time of 2025-04-06T14:45:00+00:00, but that scheduled end did not determine status after the cancellation product.",
      "Flood Advisory KBMX.FA.Y.0029 was in effect at the decision time for Tuscaloosa County and explicitly stated it replaced the Flash Flood Warning.",
      "Flood Advisory KBMX.FA.Y.0025 also covered Tuscaloosa County and remained in effect until 2025-04-06T16:30:00+00:00, defining the end of the requested assessment window.",
      "Flood Watch KBMX.FA.A.0003 remained in effect for Tuscaloosa County through 2025-04-08T00:00:00+00:00.",
      "No in-effect Flash Flood Warning for Tuscaloosa County was listed in the provided event snapshot at the decision time."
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
    "interpretation": "For Tuscaloosa County at 8:45 a.m. CDT on Sunday, April 6, 2025, the Flash Flood Warning KBMX.FF.W.0009 was no longer in effect because NWS Birmingham cancelled it at 8:27 a.m. CDT and replaced it with Flood Advisory KBMX.FA.Y.0029. However, flood messaging was still active: KBMX.FA.Y.0029 remained in effect until 9:45 a.m. CDT, KBMX.FA.Y.0025 remained in effect until 11:30 a.m. CDT, and Flood Watch KBMX.FA.A.0003 remained in effect through Monday evening. Public messaging should not say the warning is still on, and should not say there are no flood alerts; the correct emphasis is advisory-level urban and small stream flooding, avoiding flooded roads, monitoring updates, and staying prepared for additional warnings under the ongoing watch."
  }
}
```

## story.md

```markdown
At 8:45 a.m. CDT Sunday, April 6, 2025, this historical briefing covers Tuscaloosa County from the decision time through 11:30 a.m. CDT, the end of the last Flood Advisory then in effect.

The Flash Flood Warning for Tuscaloosa County was **not still on**. NWS Birmingham cancelled Flash Flood Warning **KBMX.FF.W.0009** at **8:27 a.m. CDT** (13:27 UTC), 18 minutes before this briefing time. Although the warning had originally been scheduled to run until 9:45 a.m. CDT, the later cancellation product ended it and stated it was replaced with a Flood Advisory.

Flood alerts did remain in effect. Flood Advisory **KBMX.FA.Y.0029**, issued at **8:27 a.m. CDT**, covered Tuscaloosa County until **9:45 a.m. CDT**. It reported Doppler-radar-indicated heavy rain, **2.5 to 3.0 inches** already fallen, and **0.5 to 1.0 inch** additional expected, with minor flooding in low-lying and poor-drainage areas. A broader Flood Advisory, **KBMX.FA.Y.0025**, issued at **5:33 a.m. CDT**, also included Tuscaloosa County and remained in effect until **11:30 a.m. CDT**; it reported **0.5 to 1.5 inches** fallen and **1.0 to 2.0 inches** additional possible.

A Flood Watch, **KBMX.FA.A.0003**, issued at **4:22 a.m. CDT**, also remained in effect through Monday evening, with a forecast rainfall range of **2 to 4 inches**.

Tell people: the flash flood warning has been cancelled, but flooding risk continues. Do not drive through flooded roads; “Turn Around, Don’t Drown.” Monitor later forecasts, report flooding safely through local officials, and be ready for additional warnings. The official products did not state a flooded-road count, verified safe routes, confirmed open shelters, or a guaranteed storm-total rainfall amount.
```