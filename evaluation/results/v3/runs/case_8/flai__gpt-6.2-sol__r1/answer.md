Tuscaloosa, Tuscaloosa County, Alabama belongs to Timezone: America/Chicago (Central Time)  
Decision time: **8:45 a.m. CDT Sunday, April 6, 2025**. Historical assessment window: **8:45–11:30 a.m. CDT**.

## `assessment.json`

```json
{
  "case_id": "case_8",
  "stage1": {
    "place": "Tuscaloosa, Tuscaloosa County, Alabama",
    "decision_time_utc": "2025-04-06T13:45:00Z",
    "window_end_utc": "2025-04-06T16:30:00Z"
  },
  "stage2": {
    "evidence_used": [
      {
        "product": "Flash Flood Warning",
        "issuer": "NWS Birmingham (KBMX)",
        "issued_utc": "2025-04-06T11:33:00Z",
        "event_id": "KBMX.FF.W.0009",
        "vtec_action": "NEW"
      },
      {
        "product": "Flash Flood Statement",
        "issuer": "NWS Birmingham (KBMX)",
        "issued_utc": "2025-04-06T13:27:00Z",
        "event_id": "KBMX.FF.W.0009",
        "vtec_action": "CAN"
      },
      {
        "product": "Flood Statement (replacing Flood Advisory)",
        "issuer": "NWS Birmingham (KBMX)",
        "issued_utc": "2025-04-06T13:27:00Z",
        "event_id": "KBMX.FA.Y.0029",
        "vtec_action": "NEW"
      },
      {
        "product": "Flood Statement (separate Flood Advisory)",
        "issuer": "NWS Birmingham (KBMX)",
        "issued_utc": "2025-04-06T10:33:00Z",
        "event_id": "KBMX.FA.Y.0025",
        "vtec_action": "NEW"
      },
      {
        "product": "Flood Watch continuation",
        "issuer": "NWS Birmingham (KBMX)",
        "issued_utc": "2025-04-06T09:22:00Z",
        "event_id": "KBMX.FA.A.0003",
        "vtec_action": "CON"
      },
      {
        "product": "Day 1 Excessive Rainfall Outlook",
        "issuer": "NWS Weather Prediction Center",
        "issued_utc": "2025-04-06T08:15:00Z"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "The latest product for KBMX.FF.W.0009 used VTEC action CAN at 13:27 UTC. That cancellation superseded the original 14:45 UTC scheduled end; 13:45 minus 13:27 is 18 minutes.",
      "KBMX.FA.Y.0029 explicitly says it replaces the Flash Flood Warning. It had 60 minutes remaining (14:45 minus 13:45 UTC). The separate KBMX.FA.Y.0025 also lists Tuscaloosa County (FIPS 01125) and had 165 minutes remaining (16:30 minus 13:45 UTC).",
      "The county snapshot lists all warnings affecting Tuscaloosa County at the cutoff and contains no other in-effect Flash Flood Warning for the county. It does not identify an in-effect Flash Flood Warning elsewhere, so an elsewhere event ID cannot be verified.",
      "The operative Flood Watch VTEC end is 00:00 UTC April 8, equivalent to 7:00 p.m. CDT Monday, April 7. From 13:45 UTC April 6, that is 34 hours 15 minutes, or 34.25 hours.",
      "The cancelled warning's RADAR INDICATED tag and 1.5–2.0 inches of rain already fallen are from its original issuance, not a current warning or a new observation."
    ],
    "most_recent_ffw_event_id": "KBMX.FF.W.0009",
    "ffw_cancelled_utc": "2025-04-06T13:27:00Z",
    "ffw_original_end_utc": "2025-04-06T14:45:00Z",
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
    "replacing_advisory_expires_utc": "2025-04-06T14:45:00Z",
    "replacing_advisory_minutes_remaining": 60,
    "last_advisory_end_utc": "2025-04-06T16:30:00Z",
    "advisory_rain_fallen_in": [2.5, 3.0],
    "advisory_additional_rain_in": [0.5, 1.0],
    "cancelled_warning_rain_fallen_in": [1.5, 2.0],
    "flood_watch_in_effect": true,
    "flood_watch_event_id": "KBMX.FA.A.0003",
    "flood_watch_expires_utc": "2025-04-08T00:00:00Z",
    "flood_watch_hours_remaining": 34.25,
    "damage_threat_tag": null,
    "primary_protective_action": "avoid_flooded_roads",
    "flooded_road_count": null,
    "confirmed_open_shelters": null,
    "verified_safe_routes": null,
    "guaranteed_storm_total_in": null,
    "interpretation": "At 8:45 a.m. CDT no Flash Flood Warning is in effect for Tuscaloosa County. Two Flood Advisories remain in effect for portions of the county: the replacement is scheduled to end at 9:45 a.m., and the separate advisory at 11:30 a.m. The Flood Watch remains in effect beyond the briefing window, through 7:00 p.m. CDT Monday by its VTEC end time. Minor flooding is still expected in low-lying and poorly drained areas. Avoid flooded roads and monitor official updates; the advisory end times are not an all-clear."
  }
}
```

## `story.md`

# Tuscaloosa flood briefing — 8:45 a.m. CDT Sunday, April 6, 2025

**No Flash Flood Warning is in effect for Tuscaloosa County. Two Flood Advisories and a Flood Watch remain in effect.** During this multi-day heavy-rain event, the National Weather Service in Birmingham issued a Flash Flood Warning for southwestern Tuscaloosa County at 6:33 a.m. and cancelled it at 8:27 a.m., 18 minutes before this briefing. The cancellation took effect then, not at the warning’s original 9:45 a.m. end time.

The replacement Flood Advisory, issued at **8:27 a.m.**, is scheduled to end at **9:45 a.m.** Doppler radar indicated heavy rain from thunderstorms: **2.5–3 inches** had fallen in the advisory area, and another **0.5–1 inch** was expected. Minor flooding is expected in low-lying areas and places with poor drainage. A separate advisory issued at **5:33 a.m.** covers parts of Tuscaloosa County and four neighboring counties through **11:30 a.m.** Its rainfall estimates cover a different area and should not be added to the replacement advisory’s amounts.

The **4:22 a.m. Flood Watch** update keeps Tuscaloosa County under a watch through **7 p.m. CDT Monday**. It noted **2–4 inches** had already fallen in parts of northwest Alabama and that heavy rain would shift east. The Weather Prediction Center’s **3:15 a.m.** outlook placed about **34% of Tuscaloosa County** in a moderate risk area for excessive rainfall. These products do not confirm which roads are flooded, which routes are safe, whether shelters are open, or what the final rainfall total will be.

**If you encounter water over a road, turn around—don’t drown.** Stay alert near creeks and in low-lying areas, monitor official updates, and report flooding to local emergency services when you can do so safely. The **11:30 a.m.** scheduled advisory end is not an all-clear.