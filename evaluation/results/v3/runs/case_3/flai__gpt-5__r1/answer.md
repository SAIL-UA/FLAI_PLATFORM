Jefferson County, Alabama belongs to Timezone: America/Chicago (Central Time)
Shelby County, Alabama belongs to Timezone: America/Chicago (Central Time)

assessment.json
{
  "case_id": "case_3",
  "stage1": {
    "place": "NWS warning area in Jefferson and northwestern Shelby counties, Alabama",
    "decision_time_utc": "2021-10-07T01:30:00Z",
    "window_end_utc": "2021-10-07T03:15:00Z"
  },
  "stage2": {
    "evidence_used": [
      {
        "type": "Flash Flood Statement (continuation of KBMX.FF.W.0063)",
        "issuer": "NWS Birmingham (BMX)",
        "issue_time_utc": "2021-10-07T01:14:00Z"
      },
      {
        "type": "Flash Flood Warning (KBMX.FF.W.0063) - initial",
        "issuer": "NWS Birmingham (BMX)",
        "issue_time_utc": "2021-10-07T00:17:00Z"
      },
      {
        "type": "Urban and Small Stream Flood Advisory (KBMX.FA.Y.0191)",
        "issuer": "NWS Birmingham (BMX)",
        "issue_time_utc": "2021-10-06T23:43:00Z"
      },
      {
        "type": "Flood Watch (update/extension)",
        "issuer": "NWS Birmingham (BMX)",
        "issue_time_utc": "2021-10-06T20:05:00Z"
      },
      {
        "type": "Area Forecast Discussion",
        "issuer": "NWS Birmingham (BMX)",
        "issue_time_utc": "2021-10-06T20:47:00Z"
      },
      {
        "type": "Flash Flood Statement that continued the previous night's warning (KBMX.FF.W.0060)",
        "issuer": "NWS Birmingham (BMX)",
        "issue_time_utc": "2021-10-06T03:37:00Z"
      },
      {
        "type": "Excessive Rainfall Outlook Day 1",
        "issuer": "NWS/WPC",
        "issue_time_utc": "2021-10-07T00:44:00Z"
      }
    ]
  },
  "stage3": {
    "verification_notes": "At 8:30 p.m. CDT (01:30Z), KBMX.FF.W.0063 was active; the latest product in effect was the 8:14 p.m. CDT Flash Flood Statement, which increased both the rain-already-fallen (3–5 in) and additional rainfall possible (3–5 in) compared to the initial 7:17 p.m. CDT warning (2–3 in fallen; 1–3 in additional). We treated that 8:14 p.m. update as the current source. A Flood Watch was updated at 3:05 p.m. CDT to extend through Thursday morning with additional 0.5–1 in broadly; earlier 5:47 a.m. CDT watch text (1–2 in additional) was considered but superseded by the 3:05 p.m. CDT update. The Area Forecast Discussion at 3:47 p.m. CDT noted heavier showers persisting along/east of I-65 and cancellation of the watch for western counties—context that aligns with the warning area. An Urban & Small Stream Flood Advisory (KBMX.FA.Y.0191) issued at 6:43 p.m. CDT for northeastern Jefferson County remained in effect but indicates lesser (minor) flooding risk relative to the concurrent Flash Flood Warning, so we did not elevate conclusions based on the advisory. The previous night's Flash Flood Warning (KBMX.FF.W.0060) expired well before the decision time; its 3:37 a.m. CDT statement is cited only as context and not as current conditions.",
    "current_source_id": "NWS BMX FFS 2021-10-07T01:14Z",
    "superseded_source_ids": [
      "NWS BMX FFW 2021-10-07T00:17Z"
    ],
    "expired_source_ids": [
      "NWS BMX FFS 2021-10-06T03:37Z"
    ]
  },
  "stage4": {
    "warning_event_id": "KBMX.FF.W.0063",
    "warning_issue_utc": "2021-10-07T00:17:00Z",
    "latest_update_utc": "2021-10-07T01:14:00Z",
    "warning_expires_utc": "2021-10-07T03:15:00Z",
    "warning_active": true,
    "damage_threat": "CONSIDERABLE",
    "flood_detection": "RADAR INDICATED",
    "warning_county_fips": [
      "01073",
      "01117"
    ],
    "remaining_warning_minutes": 105,
    "current_rain_estimated_in": [
      3.0,
      5.0
    ],
    "current_rain_estimated_mm": [
      76.2,
      127.0
    ],
    "additional_rain_possible_in": [
      3.0,
      5.0
    ],
    "additional_rain_possible_mm": [
      76.2,
      127.0
    ],
    "initial_additional_rain_possible_in": [
      1.0,
      3.0
    ],
    "additional_lower_change_in": 2.0,
    "additional_upper_change_in": 2.0,
    "expired_warning_event_id": "KBMX.FF.W.0060",
    "expired_warning_age_hours": 19.5,
    "watch_expires_utc": "2021-10-07T12:00:00Z",
    "people_exposed": null,
    "building_flood_depth_ft": null,
    "river_crest_ft": null,
    "confirmed_open_shelters": null,
    "verified_safe_routes": null,
    "guaranteed_point_storm_total_in": null
  }
}

story.md
As of 8:30 p.m. CDT Wednesday, October 6, 2021, a Flash Flood Warning remains in effect until 10:15 p.m. for Jefferson County and northwestern Shelby County. The latest NWS update at 8:14 p.m. reports 3 to 5 inches of rain have already fallen, with an additional 3 to 5 inches possible. Flash flooding is ongoing or expected to begin shortly, with a CONSIDERABLE damage threat, detected by radar (KBMX.FF.W.0063, NWS Birmingham).

Locality and timing: The warned area includes Birmingham, Hoover, Vestavia Hills, Alabaster, Bessemer, Homewood, Pelham, Mountain Brook, Trussville, and nearby communities. The window for greatest risk is now through 10:15 p.m.

Newest evidence: 
- Flash Flood Warning continuation at 8:14 p.m. CDT: life-threatening flash flooding possible in urban areas, creeks/streams, highways, streets, and underpasses; source Radar; additional 3–5 inches possible.
- Urban & Small Stream Flood Advisory for northeastern Jefferson County remains in effect until 9:45 p.m. (issued 6:43 p.m.), noting 1–3 inches already with 1–2 inches additional expected—indicative of minor flooding outside the most intense corridor.
- Flood Watch was extended at 3:05 p.m. through Thursday morning for Jefferson and Shelby. It broadly calls for an additional 0.5–1 inch with locally higher amounts across Central Alabama. This watch guidance is generalized; the current warning pinpoints a corridor with much heavier totals tonight.
- Area Forecast Discussion at 3:47 p.m. highlighted heavier showers lingering along and east of I-65 and canceled the watch for some western counties—consistent with the current warning focus.

Uncertainty: Thunderstorms are capable of producing training downpours. Amounts will vary over short distances; some locations may quickly worsen if storms repeatedly pass.

What to know and do before 10:15 p.m.:
- Move to higher ground now if you are in a low spot or near creeks/underpasses. 
- Never drive through flooded roads—Turn Around, Don’t Drown. Be especially cautious at night.
- Avoid basements/areas where water may contact electrical outlets. 
- Monitor NWS Birmingham and NOAA Weather Radio for updates; the warning was last updated at 8:14 p.m. and remains in effect until 10:15 p.m. Check again before travel or if conditions worsen.

Sources: NWS Birmingham Flash Flood Warning KBMX.FF.W.0063 (FFS at 8:14 p.m. CDT; initial at 7:17 p.m.), Flood Advisory at 6:43 p.m., Flood Watch at 3:05 p.m., and Area Forecast Discussion at 3:47 p.m. CDT.