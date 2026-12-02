Tuscaloosa, Tuscaloosa County, Alabama belongs to Timezone: America/Chicago (Central Time)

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
        "product": "Flash Flood Warning KBMX.FF.W.0009, initial issuance",
        "issuer": "National Weather Service Birmingham (KBMX)",
        "issue_time_utc": "2025-04-06T11:33:00+00:00"
      },
      {
        "product": "Flash Flood Statement cancelling/replacing KBMX.FF.W.0009",
        "issuer": "National Weather Service Birmingham (KBMX)",
        "issue_time_utc": "2025-04-06T13:27:00+00:00"
      },
      {
        "product": "Flood Advisory KBMX.FA.Y.0029",
        "issuer": "National Weather Service Birmingham (KBMX)",
        "issue_time_utc": "2025-04-06T13:27:00+00:00"
      },
      {
        "product": "Flood Advisory KBMX.FA.Y.0025",
        "issuer": "National Weather Service Birmingham (KBMX)",
        "issue_time_utc": "2025-04-06T10:33:00+00:00"
      },
      {
        "product": "Flood Watch KBMX.FA.A.0003 continuation",
        "issuer": "National Weather Service Birmingham (KBMX)",
        "issue_time_utc": "2025-04-06T09:22:00+00:00"
      },
      {
        "product": "Area Forecast Discussion",
        "issuer": "National Weather Service Birmingham (KBMX)",
        "issue_time_utc": "2025-04-06T10:33:00+00:00"
      },
      {
        "product": "Day 1 Excessive Rainfall Outlook",
        "issuer": "National Weather Service",
        "issue_time_utc": "2025-04-06T08:15:00+00:00"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "The latest Flash Flood Warning covering Tuscaloosa County was KBMX.FF.W.0009.",
      "KBMX.FF.W.0009 was cancelled by a Flash Flood Statement issued at 13:27 UTC, 18 minutes before the 13:45 UTC decision time.",
      "The cancellation statement explicitly said the warning for southwestern Tuscaloosa County was replaced with Flood Advisory KBMX.FA.Y.0029.",
      "Flood Advisory KBMX.FA.Y.0025 also remained in effect and extended through 16:30 UTC.",
      "A separate in-effect Flash Flood Warning for another county was not identified in the provided snapshot."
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
    "flood_watch_hours_remaining": 10.25,
    "damage_threat_tag": null,
    "primary_protective_action": "avoid_flooded_roads",
    "flooded_road_count": null,
    "confirmed_open_shelters": null,
    "verified_safe_routes": null,
    "guaranteed_storm_total_in": null,
    "interpretation": "No Flash Flood Warning was in effect for Tuscaloosa County at 8:45 a.m. CDT. KBMX.FF.W.0009 was cancelled at 8:27 a.m. CDT and replaced by Flood Advisory KBMX.FA.Y.0029, which remained in effect until 9:45 a.m. CDT. A second Flood Advisory, KBMX.FA.Y.0025, remained in effect until 11:30 a.m. CDT, so the county still had an active flood advisory through the end of the assessment window. The Flood Watch KBMX.FA.A.0003 also remained in effect through Monday evening, expiring at 7:00 p.m. CDT Monday, April 7. Residents should continue avoiding flooded roads, monitoring updates, and reporting observed flooding when safe; the data do not provide shelter status, verified routes, flooded-road counts, or a guaranteed storm-total rainfall."
  }
}
```

## `story.md`

At **8:45 a.m. CDT Sunday, April 6, 2025**—the historical decision time—Tuscaloosa County’s Flash Flood Warning was **not still in effect**. The latest warning, **KBMX.FF.W.0009**, issued at **6:33 a.m. CDT** (11:33 UTC), was cancelled by an NWS Birmingham Flash Flood Statement issued at **8:27 a.m. CDT** (13:27 UTC). That statement said the warning for southwestern Tuscaloosa County was replaced by **Flood Advisory KBMX.FA.Y.0029**.

Residents should still treat conditions seriously. Advisory 0029 remained in effect until **9:45 a.m. CDT**, with **2.5–3.0 inches of rain already fallen** and **0.5–1.0 inch more possible**. A second advisory, **KBMX.FA.Y.0025**, covered Tuscaloosa County through **11:30 a.m. CDT** and reported **0.5–1.5 inches already fallen**, with **1.0–2.0 inches additional rainfall possible**. The NWS Flood Watch, **KBMX.FA.A.0003**, remained active through **Monday evening**, expiring at **7:00 p.m. CDT Monday, April 7**; its 4:22 a.m. CDT update cited flooding from excessive rainfall and earlier northwest Alabama rainfall of **2–4 inches**.

Tell the public: **do not drive onto flooded roads, turn around rather than pass barricades, and remain alert for new warnings or rising water**. Report flooding to emergency services or law enforcement only when it is safe. The available products do not identify confirmed open shelters, verified safe routes, a flooded-road count, or a guaranteed storm-total rainfall. The NWS outlook issued at **3:15 a.m. CDT** placed all of Tuscaloosa County in at least a Slight risk for excessive rainfall, with **33.9%** in the Moderate-risk area.