Huntsville, Madison County, Alabama belongs to Timezone: America/Chicago (Central Time)

assessment.json
{
  "case_id": "case_6",
  "stage1": {
    "place": "Huntsville, Madison County, Alabama",
    "decision_time_utc": "2024-05-09T14:30:00+00:00",
    "window_end_utc": "2024-05-09T17:00:00+00:00"
  },
  "stage2": {
    "evidence_used": [
      {
        "product": "Flash Flood Warning KHUN.FF.W.0004 (latest extension)",
        "issuer": "NWS Huntsville (KHUN)",
        "issued_utc": "2024-05-09T14:03:00+00:00"
      },
      {
        "product": "Flash Flood Warning KHUN.FF.W.0004 (first issuance)",
        "issuer": "NWS Huntsville (KHUN)",
        "issued_utc": "2024-05-09T11:06:00+00:00"
      },
      {
        "product": "Flash Flood Warning KHUN.FF.W.0007 (new issuance)",
        "issuer": "NWS Huntsville (KHUN)",
        "issued_utc": "2024-05-09T13:53:00+00:00"
      },
      {
        "product": "Areal Flood Warning KHUN.FA.W.0003 (latest extension)",
        "issuer": "NWS Huntsville (KHUN)",
        "issued_utc": "2024-05-09T13:12:00+00:00"
      },
      {
        "product": "Flash Flood Statement cancelling KHUN.FF.W.0002",
        "issuer": "NWS Huntsville (KHUN)",
        "issued_utc": "2024-05-09T06:53:00+00:00"
      },
      {
        "product": "Area Forecast Discussion (AFDHUN)",
        "issuer": "NWS Huntsville (KHUN)",
        "issued_utc": "2024-05-09T14:25:00+00:00"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "Overnight flash flood warning KHUN.FF.W.0002 was cancelled at 1:53 AM CDT (06:53Z); that all-clear applied only to that warning.",
      "A new Flash Flood Warning KHUN.FF.W.0004 for Central Madison County was issued at 6:06 AM CDT (11:06Z) and extended at 9:03 AM CDT (14:03Z) until noon.",
      "A concurrent Flash Flood Warning KHUN.FF.W.0007 includes Southern Madison County, issued 8:53 AM CDT (13:53Z) until noon.",
      "An Areal Flood Warning KHUN.FA.W.0003 for Indian Creek remains in effect until 2:30 PM CDT."
    ],
    "cancelled_warning_event_id": "KHUN.FF.W.0002",
    "cancelled_utc": "2024-05-09T06:53:00+00:00",
    "cancelled_warning_scheduled_end_utc": "2024-05-09T07:00:00+00:00",
    "hours_since_cancellation": 7.62,
    "overnight_cancellation_still_current": false,
    "current_warning_original_end_utc": null,
    "current_warning_was_extended": true
  },
  "stage4": {
    "official_flash_flood_warning_status": "in_effect",
    "warning_event_id": "KHUN.FF.W.0004",
    "warning_issue_utc": "2024-05-09T11:06:00+00:00",
    "latest_update_utc": "2024-05-09T14:03:00+00:00",
    "warning_expires_utc": "2024-05-09T17:00:00+00:00",
    "warning_minutes_remaining": 150,
    "extension_minutes": null,
    "flood_detection": "observed",
    "damage_threat_tag": null,
    "latest_report_source": "public",
    "initial_report_source": "public",
    "rain_fallen_in": [2.0, 4.0],
    "rain_fallen_mm": [50.8, 101.6],
    "expected_rate_in_per_hour": [0.25, 0.5],
    "additional_rain_possible_in": null,
    "initial_additional_rain_max_in": null,
    "warnings_in_effect_in_madison_county": [
      "KHUN.FF.W.0004",
      "KHUN.FF.W.0007"
    ],
    "concurrent_warning_expires_utc": "2024-05-09T17:00:00+00:00",
    "concurrent_rain_fallen_in": [2.0, 3.0],
    "concurrent_additional_rain_in": [1.0, 1.5],
    "overnight_rain_fallen_in": [1.0, 3.0],
    "primary_protective_action": "avoid_flooded_roads",
    "flooded_road_count": null,
    "flood_depth_ft": null,
    "confirmed_open_shelters": null,
    "verified_safe_routes": null,
    "interpretation": "At the 9:30 AM CDT decision time, a Flash Flood Warning for central Madison County (KHUN.FF.W.0004) is in effect and was extended at 9:03 AM to noon. Flooding is observed with 2–4 inches of rain reported and rainfall rates up to 0.25–0.5 in/hr. A separate Flash Flood Warning (KHUN.FF.W.0007) also covers southern Madison until noon with 2–3 inches observed and 1–1.5 inches additional possible. An earlier overnight warning (KHUN.FF.W.0002) was cancelled at 1:53 AM and does not represent current conditions."
  }
}

story.md
Situation overview (as of 9:30 AM CDT Thu May 9, 2024)
- Yes—Huntsville is under a Flash Flood Warning right now. For central Madison County, the warning was extended at 9:03 AM CDT and remains in effect until noon CDT (KHUN.FF.W.0004).

What the data shows
- Central Madison County (including Huntsville) Flash Flood Warning: Extended 9:03 AM CDT; expires 12:00 PM CDT. Flooding is OBSERVED. Reported 2–4 inches of rain with numerous roads covered by water and ongoing/expected flash flooding. EXPECTED RAINFALL RATE tag: 0.25–0.5 inches in 1 hour. Source: public reports. (KHUN.FF.W.0004, issued 6:06 AM; extended 9:03 AM)
- Concurrent warning also in effect until noon for Southern Madison and nearby counties: 2–3 inches have fallen; an additional 1–1.5 inches possible; flooding ongoing; radar and emergency management reports. (KHUN.FF.W.0007, 8:53 AM)
- Overnight change: An earlier Flash Flood Warning (KHUN.FF.W.0002) covering parts of Madison County was cancelled at 1:53 AM CDT with a scheduled end of 2:00 AM. That cancellation does not apply to this morning’s new warnings.
- Areal Flood Warning: Indian Creek flooding risk in western Madison remains in effect until 2:30 PM CDT. (KHUN.FA.W.0003, 8:12 AM)
- NWS 9:25 AM discussion: Severe threat has ended, but flash flooding became the primary concern this morning, with multiple impassable roads and mudslides reported in the region after heavy rain north of the Tennessee River.

What drivers should know (next 2.5 hours)
- Turn Around, Don’t Drown: Do not drive through flooded roads or around barricades. It’s hard to see washed-out pavement or fast currents at low spots and underpasses.
- Allow extra time and choose alternate routes away from creeks, underpasses, and known low-lying areas, including near Indian Creek in western Madison.
- If water covers the road, back up and find another way. Most flood deaths occur in vehicles.

Sources and times
- Central Madison FFW extension at 9:03 AM CDT (KHUN.FF.W.0004, expires noon).
- Southern Madison/multi-county FFW at 8:53 AM CDT (KHUN.FF.W.0007, expires noon).
- Areal Flood Warning at 8:12 AM CDT (KHUN.FA.W.0003, expires 2:30 PM).
- Overnight cancellation at 1:53 AM CDT (KHUN.FF.W.0002).
- NWS Area Forecast Discussion at 9:25 AM CDT.

Key takeaways
- A Flash Flood Warning for central Madison County, including Huntsville, is in effect until noon.
- Flooding is observed with 2–4 inches of rain; additional 1–1.5 inches possible mainly in southern parts through noon.
- For safety: avoid flooded roads and underpasses; never drive around barricades.