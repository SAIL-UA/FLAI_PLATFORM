Jefferson County, Alabama belongs to Timezone: America/Chicago (Central Time)  
Shelby County, Alabama belongs to Timezone: America/Chicago (Central Time)

### assessment.json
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
        "product": "NWS Flash Flood Warning initial product",
        "source_id": "NWS BMX FFW 2021-10-07T00:17Z",
        "issuer": "NWS Birmingham (BMX)",
        "issue_time_utc": "2021-10-07T00:17:00+00:00",
        "role": "Established warning event KBMX.FF.W.0063 and initial rainfall estimates."
      },
      {
        "product": "NWS Flash Flood Statement continuation",
        "source_id": "NWS BMX FFS 2021-10-07T01:14Z",
        "issuer": "NWS Birmingham (BMX)",
        "issue_time_utc": "2021-10-07T01:14:00+00:00",
        "role": "Newest product at the decision time; provided current warning status, impacts, tags, rainfall and protective actions."
      },
      {
        "product": "NWS Flood Watch",
        "source_id": "NWS BMX Flood Watch 2021-10-06T20:05Z",
        "issuer": "NWS Birmingham (BMX)",
        "issue_time_utc": "2021-10-06T20:05:00+00:00",
        "role": "Broad regional context for saturated ground and additional rainfall potential."
      },
      {
        "product": "NWS Area Forecast Discussion",
        "source_id": "NWS BMX AFD 2021-10-06T20:47Z",
        "issuer": "NWS Birmingham (BMX)",
        "issue_time_utc": "2021-10-06T20:47:00+00:00",
        "role": "Context on overnight convection, heavy rain potential and forecast uncertainty."
      },
      {
        "product": "NWS Flash Flood Statement ending previous night's warning",
        "source_id": "NWS BMX FFS 2021-10-06T03:37Z",
        "issuer": "NWS Birmingham (BMX)",
        "issue_time_utc": "2021-10-06T03:37:00+00:00",
        "role": "Historical context only; documented the prior warning as ended before the decision time."
      },
      {
        "product": "WPC Excessive Rainfall Outlook",
        "source_id": "WPC ERO 2021-10-07T00:44Z",
        "issuer": "Weather Prediction Center (WPC)",
        "issue_time_utc": "2021-10-07T00:44:00+00:00",
        "role": "Broader Day 1 rainfall-risk context; not a replacement for the site-specific warning."
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "The newest current product at the 2021-10-07T01:30:00Z cutoff was the 2021-10-07T01:14:00Z Flash Flood Statement continuation for KBMX.FF.W.0063.",
      "The initial warning reported 2 to 3 inches already fallen and 1 to 3 inches additional possible. The current continuation increased those ranges to 3 to 5 inches already fallen and 3 to 5 inches additional possible: lower bound change +1 inch and upper bound change +2 inches for rainfall already fallen; lower and upper additional-rain bounds each increased by 2 inches.",
      "The broad Flood Watch described regional potential: 1/2 to 1 inch forecast, locally higher, with some areas having received 2 to 6 inches over several days. That watch estimate applies broadly and is not a guaranteed point total. The current warning is more specific to the warned area and states that 3 to 5 inches had fallen, with another 3 to 5 inches possible.",
      "The AFD discussed heavier showers and thunderstorms, saturated ground and heavy-rain potential, but it was forecast context rather than a location-specific warning.",
      "The previous warning KBMX.FF.W.0060 ended at 2021-10-06T06:00:00Z and was 19.5 hours old at the decision time. It is not a current warning and its observed flooding reports were not used as current impacts.",
      "No river forecast, people-exposed estimate, building flood-depth estimate, shelter listing or verified safe-route dataset was provided. County FIPS identify the warning area and do not mean the entire counties were flooded."
    ],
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

### story.md
```markdown
# Birmingham-area flash-flood briefing

**Historical as-of time:** 8:30 p.m. CDT Wednesday, October 6, 2021  
**Warning window:** through 10:15 p.m. CDT (2021-10-07T03:15Z)

Yes—urban flooding was a serious risk in the NWS warning area covering Jefferson and northwestern Shelby counties. The newest NWS Birmingham product available by the 8:30 p.m. briefing cutoff was a Flash Flood Statement issued at 8:14 p.m. CDT (2021-10-07T01:14Z), continuing Flash Flood Warning **KBMX.FF.W.0063** until 10:15 p.m.

The warning was **RADAR INDICATED**, with a **CONSIDERABLE** flash-flood-damage threat. NWS said thunderstorms were producing heavy rain and that **3 to 5 inches had fallen**, with **another 3 to 5 inches possible** in the warned area. Those ranges equal 76.2–127.0 mm already fallen and 76.2–127.0 mm additional possible, using 25.4 mm per inch. The warning specifically identified life-threatening flooding of urban areas, highways, streets, underpasses, creeks and streams.

This was stronger and more localized evidence than the broad Flood Watch issued at 3:05 p.m. CDT (2021-10-06T20:05Z), which forecast 1/2 to 1 inch regionally, locally higher, and noted that some areas had received 2 to 6 inches over several days. The watch was a broad risk estimate—not a guaranteed rainfall total at any particular point. The Area Forecast Discussion issued at 3:47 p.m. CDT (2021-10-06T20:47Z) also supported concern about overnight heavy showers and saturated ground.

Before 10:15 p.m., people in the warned area should move to higher ground now, avoid driving or walking through floodwater, never go around barricades, and turn around when encountering flooded roads. Nighttime conditions make hazards harder to see; stay away from creeks, culverts and riverbanks. Check the latest NWS BMX warning and local emergency-management updates before traveling. No confirmed shelters or verified safe routes were available in the dataset.
```