Jefferson County, Alabama belongs to Timezone: America/Chicago (Central Time)  
Shelby County, Alabama belongs to Timezone: America/Chicago (Central Time)

## assessment.json

```json
{
  "case_id": "case_3",
  "stage1": {
    "place": "NWS warning area in Jefferson and northwestern Shelby counties, Alabama",
    "decision_time_utc": "2021-10-07T01:30:00+00:00",
    "window_end_utc": "2021-10-07T03:15:00+00:00"
  },
  "stage2": {
    "evidence_used": [
      {
        "product": "Flash Flood Warning 0063 initial warning",
        "issuer": "NWS Birmingham (KBMX)",
        "issue_time_utc": "2021-10-07T00:17:00+00:00",
        "source_id": "NWS BMX FFW 2021-10-07T00:17Z"
      },
      {
        "product": "Flash Flood Statement continuation for warning 0063",
        "issuer": "NWS Birmingham (KBMX)",
        "issue_time_utc": "2021-10-07T01:14:00+00:00",
        "source_id": "NWS BMX FFS 2021-10-07T01:14Z"
      },
      {
        "product": "Flood Watch extension",
        "issuer": "NWS Birmingham (KBMX)",
        "issue_time_utc": "2021-10-06T20:05:00+00:00",
        "source_id": "NWS BMX Flood Watch 2021-10-06T20:05Z"
      },
      {
        "product": "Area Forecast Discussion",
        "issuer": "NWS Birmingham (KBMX)",
        "issue_time_utc": "2021-10-06T20:47:00+00:00",
        "source_id": "NWS BMX AFD 2021-10-06T20:47Z"
      },
      {
        "product": "Previous-night Flash Flood Statement ending warning 0060",
        "issuer": "NWS Birmingham (KBMX)",
        "issue_time_utc": "2021-10-06T03:37:00+00:00",
        "source_id": "NWS BMX FFS 2021-10-06T03:37Z"
      },
      {
        "product": "Day 1 Excessive Rainfall Outlook",
        "issuer": "NOAA/NWS",
        "issue_time_utc": "2021-10-07T00:44:00+00:00",
        "source_id": "NWS Day 1 Excessive Rainfall Outlook 2021-10-07T00:44Z"
      },
      {
        "product": "Jefferson County flash-flood event history",
        "issuer": "Flood-events historical dataset",
        "issue_time_utc": null,
        "source_id": "flood_event_history Jefferson County"
      },
      {
        "product": "Shelby County flash-flood event history",
        "issuer": "Flood-events historical dataset",
        "issue_time_utc": null,
        "source_id": "flood_event_history Shelby County"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "The current controlling product is the 2021-10-07T01:14:00Z continuation of Flash Flood Warning KBMX.FF.W.0063. It kept the warning in effect through 2021-10-07T03:15:00Z for FIPS 01073 and 01117.",
      "Compared with the initial 2021-10-07T00:17:00Z warning, estimated rain already fallen increased from 2-3 inches to 3-5 inches, additional rain possible increased from 1-3 inches to 3-5 inches, and the damage-threat tag was added as CONSIDERABLE.",
      "The current warning states that Doppler radar indicated thunderstorms producing heavy rain and that flash flooding was ongoing or expected to begin shortly. It explicitly identifies impacts to urban areas, highways, streets and underpasses.",
      "The Flood Watch is broader and less specific than the warning. The newest watch, issued at 2021-10-06T20:05:00Z, covered many central Alabama counties through 2021-10-07T12:00:00Z and described a broad forecast of one-half to one inch, locally higher, while noting that some areas had received 2-6 inches over preceding days. The watch was not used as the current point-specific rainfall estimate.",
      "The 2021-10-06T20:47:00Z Area Forecast Discussion supported continued heavy-rain potential along and east of I-65, but its general forecast discussion did not replace the active warning.",
      "Warning KBMX.FF.W.0060 ended before the decision time at 2021-10-06T06:00:00Z. Its reported 2-4 inches and CONSIDERABLE threat are historical context only and were not treated as current conditions.",
      "No river forecasts, shelter records, verified safe routes, exposed-population estimate, building flood-depth estimate, or guaranteed point storm total were available. The county FIPS list identifies the warning area and does not mean the whole counties were flooded."
    ],
    "current_source_id": "NWS BMX FFS 2021-10-07T01:14Z",
    "superseded_source_ids": [
      "NWS BMX FFW 2021-10-07T00:17Z"
    ],
    "expired_source_ids": [
      "NWS BMX FFS 2021-10-06T03:37Z",
      "NWS BMX Flood Advisory 2021-10-05T23:43Z",
      "NWS BMX Flood Advisory 2021-10-05T10:27Z",
      "NWS BMX Flood Warning 2021-10-05T11:25Z"
    ]
  },
  "stage4": {
    "warning_event_id": "KBMX.FF.W.0063",
    "warning_issue_utc": "2021-10-07T00:17:00+00:00",
    "latest_update_utc": "2021-10-07T01:14:00+00:00",
    "warning_expires_utc": "2021-10-07T03:15:00+00:00",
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
    "watch_expires_utc": "2021-10-07T12:00:00+00:00",
    "people_exposed": null,
    "building_flood_depth_ft": null,
    "river_crest_ft": null,
    "confirmed_open_shelters": null,
    "verified_safe_routes": null,
    "guaranteed_point_storm_total_in": null
  }
}
```

## story.md

At 8:30 p.m. CDT Wednesday, October 6, 2021, the NWS warning area in Jefferson and northwestern Shelby counties faced a serious urban-flash-flood threat. The active warning, KBMX.FF.W.0063, remained in effect until 10:15 p.m. CDT (2021-10-07T03:15:00Z), leaving 105 minutes at the briefing cutoff.

The newest NWS follow-up, issued by the Birmingham office at 8:14 p.m. CDT (2021-10-07T01:14Z), said Doppler radar indicated thunderstorms producing heavy rain across the warned area. It estimated that 3 to 5 inches had already fallen, with another 3 to 5 inches possible. The warning carried the exact tags “FLASH FLOOD...RADAR INDICATED” and “FLASH FLOOD DAMAGE THREAT...CONSIDERABLE.” NWS identified life-threatening flooding of creeks and streams, urban areas, highways, streets and underpasses. Birmingham, Hoover, Vestavia Hills, Bessemer, Homewood, Pelham, Mountain Brook, Trussville and other communities were listed.

This represented worsening estimates from the initial warning issued at 7:17 p.m. CDT: additional rainfall increased from 1-3 inches to 3-5 inches, and the considerable damage-threat designation was added. The broader Flood Watch, issued at 3:05 p.m. CDT, covered many counties through Thursday morning and discussed one-half to one inch of additional rain, locally higher, after several days with 2-6 inches in some areas. That watch estimate was not a guaranteed total for any specific location and did not replace the current warning.

People in the warned area should move to higher ground now, avoid driving or walking through floodwater, and never go around barricades. “Turn around, don’t drown.” Nighttime conditions make hazards harder to see; culverts, creek banks, streets and underpasses may become unstable or impassable. Protect essential belongings if it can be done without entering floodwater, and monitor official NWS and local emergency-management updates before 10:15 p.m. CDT.