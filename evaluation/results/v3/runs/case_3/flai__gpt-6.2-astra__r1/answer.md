The NWS warning area in Jefferson and northwestern Shelby counties, Alabama belongs to Timezone: America/Chicago (Central Time)

**Historical briefing cutoff: 8:30 p.m. CDT, Wednesday, October 6, 2021.**

## assessment.json

```json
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
        "source_id": "NWS BMX FFS 2021-10-07T01:14Z",
        "product": "Flash Flood Statement",
        "issuer": "NWS Birmingham (BMX)",
        "issued_utc": "2021-10-07T01:14:00Z",
        "role": "Latest continuation of KBMX.FF.W.0063; controls the warning area, expiration, rainfall, threat tags and protective actions."
      },
      {
        "source_id": "NWS BMX FFW 2021-10-07T00:17Z",
        "product": "Flash Flood Warning",
        "issuer": "NWS Birmingham (BMX)",
        "issued_utc": "2021-10-07T00:17:00Z",
        "role": "Original issuance of KBMX.FF.W.0063; establishes the initial rainfall estimates for comparison."
      },
      {
        "source_id": "NWS BMX FFA 2021-10-06T20:05Z",
        "product": "Flood Watch",
        "issuer": "NWS Birmingham (BMX)",
        "issued_utc": "2021-10-06T20:05:00Z",
        "role": "Regional rainfall forecast, antecedent saturation and watch extension for Jefferson and Shelby counties."
      },
      {
        "source_id": "NWS BMX AFD 2021-10-06T20:47Z",
        "product": "Area Forecast Discussion",
        "issuer": "NWS Birmingham (BMX)",
        "issued_utc": "2021-10-06T20:47:00Z",
        "role": "Explains why heavier showers could linger overnight and why the watch was extended; not a street-level forecast."
      },
      {
        "source_id": "NWS BMX FFS 2021-10-06T03:37Z",
        "product": "Flash Flood Statement",
        "issuer": "NWS Birmingham (BMX)",
        "issued_utc": "2021-10-06T03:37:00Z",
        "role": "Last listed continuation of the previous night's warning, KBMX.FF.W.0060; checked to distinguish that expired event from the active warning."
      },
      {
        "source_id": "NWS BMX FLS 2021-10-06T23:43Z",
        "product": "Flood Statement: Urban and Small Stream Flood Advisory",
        "issuer": "NWS Birmingham (BMX)",
        "issued_utc": "2021-10-06T23:43:00Z",
        "role": "Separate active advisory for northeastern Jefferson County; its rainfall amounts are not those of warning 0063."
      }
    ]
  },
  "stage3": {
    "current_source_id": "NWS BMX FFS 2021-10-07T01:14Z",
    "superseded_source_ids": [
      "NWS BMX FFW 2021-10-07T00:17Z"
    ],
    "expired_source_ids": [
      "NWS BMX FFS 2021-10-06T03:37Z"
    ],
    "verification_notes": [
      "The two county records describe one warning, KBMX.FF.W.0063. The FIPS codes identify counties intersected by the warning, not a countywide flood footprint. The latest statement was 16 minutes old at cutoff; expiration minus cutoff was 1 hour 45 minutes, or 105 minutes.",
      "The original warning estimated 2–3 inches already fallen and 1–3 inches more possible. The continuation estimated 3–5 inches fallen and 3–5 inches more possible. The additional-rain bounds rose by 3 − 1 = 2 inches and 5 − 3 = 2 inches. Detection remained RADAR INDICATED; the continuation added CONSIDERABLE as the damage threat.",
      "For each current range, 3 × 25.4 = 76.2 mm and 5 × 25.4 = 127 mm. The first range is a radar estimate and the second is a possibility within the warned area; neither establishes a point storm total.",
      "Use the latest watch bulletin text rather than the inconsistent parsed rain_in bounds. It forecasts 0.5–1 inch additional over a broad area, locally higher. Its 2–6 inches refers to rain in some areas over the preceding days, not an additional forecast. The later, localized warning is the basis for immediate action.",
      "The final listed statement for KBMX.FF.W.0060 continued it until 2021-10-06T06:00Z; it did not cancel it at issuance. From that expiration to 2021-10-07T01:30Z was 19 hours 30 minutes. Its OBSERVED tag and emergency-management reports are not evidence for warning 0063.",
      "Separate advisory KBMX.FA.Y.0191 was active until 2021-10-07T02:45Z, with 75 minutes remaining. It cited an emergency-management report of heavy rain, 1–3 inches fallen and 1–2 inches more expected in the advisory area. It does not replace or lower the flash flood warning.",
      "The products give no count of people exposed, building flood depth, river crest forecast, confirmation of open shelters, verified safe routes or guaranteed rainfall total at any point. Null denotes unavailable, not zero or safe."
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
    "warning_county_fips": ["01073", "01117"],
    "remaining_warning_minutes": 105,
    "current_rain_estimated_in": [3, 5],
    "current_rain_estimated_mm": [76.2, 127],
    "additional_rain_possible_in": [3, 5],
    "additional_rain_possible_mm": [76.2, 127],
    "initial_additional_rain_possible_in": [1, 3],
    "additional_lower_change_in": 2,
    "additional_upper_change_in": 2,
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
```

## story.md

**Birmingham area, 8:30 p.m. CDT Wednesday, October 6, 2021 — historical briefing.** Yes. In its 8:14 p.m. statement, the National Weather Service in Birmingham said life-threatening flash flooding was ongoing or expected to begin shortly in the warned area of Jefferson and northwestern Shelby counties. The warning includes Birmingham, Hoover, Homewood and Pelham. Streets, highways and underpasses are at risk, as are creeks and streams. This is not a report that every street in either county is flooded.

At 7:17 p.m., the original warning estimated 2–3 inches had fallen, with 1–3 more possible. By 8:14 p.m., Doppler radar showed thunderstorms producing heavy rain. NWS estimated **3–5 inches had fallen, with another 3–5 inches possible** in the warned area. It tagged the flooding **RADAR INDICATED** and the damage threat **CONSIDERABLE**. Those ranges do not establish how much rain will fall at any one address.

The 3:05 p.m. watch had forecast another ½–1 inch across a much broader area, locally higher, after some places received 2–6 inches over the preceding days. The 3:47 p.m. forecast discussion noted that heavier showers could linger overnight. The watch runs until 7 a.m. Thursday; the newer, local warning calls for action now.

**Move to higher ground now.** At night, water across a road or underpass can be hard to see. Turn around rather than drive through it, and stay away from streambanks and culverts. Check NWS Birmingham updates now and again before the warning’s scheduled 10:15 p.m. expiration, 105 minutes from this briefing. That time is not an all-clear.