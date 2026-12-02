NWS warning area in Jefferson and northwestern Shelby counties, Alabama belongs to Timezone: America/Chicago (Central Time)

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
        "source_id": "NWS BMX FFW 2021-10-07T00:17Z",
        "product": "Flash Flood Warning",
        "issuer": "NWS Birmingham, AL (BMX)",
        "issue_time_utc": "2021-10-07T00:17:00+00:00",
        "role": "Initial warning for KBMX.FF.W.0063; used to compare original rainfall wording and forecast additional rainfall with the latest continuation."
      },
      {
        "source_id": "NWS BMX FFS 2021-10-07T01:14Z",
        "product": "Flash Flood Statement",
        "issuer": "NWS Birmingham, AL (BMX)",
        "issue_time_utc": "2021-10-07T01:14:00+00:00",
        "role": "Newest in-effect continuation for KBMX.FF.W.0063 at the 2021-10-07T01:30:00+00:00 decision time; primary source for current warning status, hazard, rainfall, locations, and actions."
      },
      {
        "source_id": "NWS BMX FFA 2021-10-06T20:05Z",
        "product": "Flood Watch",
        "issuer": "NWS Birmingham, AL (BMX)",
        "issue_time_utc": "2021-10-06T20:05:00+00:00",
        "role": "Contextual broad-area watch in effect through Thursday morning, including Jefferson and Shelby Counties; used for watch expiration and saturated-ground context."
      },
      {
        "source_id": "NWS BMX AFD 2021-10-06T20:47Z",
        "product": "Area Forecast Discussion",
        "issuer": "NWS Birmingham, AL (BMX)",
        "issue_time_utc": "2021-10-06T20:47:00+00:00",
        "role": "Context for the meteorological setup: heavier showers possible overnight along and east of I-65, with the Flash Flood Watch extended through 7 AM Thursday."
      },
      {
        "source_id": "NWS BMX FFS 2021-10-06T03:37Z",
        "product": "Flash Flood Statement",
        "issuer": "NWS Birmingham, AL (BMX)",
        "issue_time_utc": "2021-10-06T03:37:00+00:00",
        "role": "Expired previous-night warning KBMX.FF.W.0060; examined only as historical context and rejected as a current warning because it ended before the decision time."
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "At the decision time, 2021-10-07T01:30:00+00:00, KBMX.FF.W.0063 was in effect and its newest product was the NWS BMX Flash Flood Statement issued 2021-10-07T01:14:00+00:00.",
      "The warning covered county FIPS 01073 and 01117, but those identifiers do not mean the whole counties were flooded; the product describes the NWS warning area in Jefferson and northwestern Shelby Counties.",
      "The latest continuation kept flood detection as RADAR INDICATED and added/contained the exact damage-threat tag CONSIDERABLE.",
      "Compared with the original 2021-10-07T00:17:00+00:00 warning, rain already fallen increased from 2-3 inches to 3-5 inches, and additional rain possible increased from 1-3 inches to 3-5 inches; the lower and upper additional-rain bounds each increased by 2.0 inches.",
      "The 2021-10-06T20:05:00+00:00 Flood Watch was broader and less specific: it covered a larger portion of central Alabama through 2021-10-07T12:00:00+00:00, forecast additional rainfall of 0.5 to 1 inch with locally higher amounts, and noted some areas had already received 2 to 6 inches over the past few days. The current warning wording is more specific to the warned area and reports radar-indicated 3 to 5 inches already fallen with 3 to 5 inches additional possible.",
      "The previous-night Flash Flood Warning KBMX.FF.W.0060 had expired 19.5 hours before the decision time; its observed-flooding reports are not treated as current evidence for this 8:30 p.m. briefing.",
      "No river forecast crest, building flood depth, shelter status, safe-route verification, polygon-level population exposure, or guaranteed point storm total was provided in the supplied event snapshot; those quantities are therefore null rather than inferred as zero or safe."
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

## story.md

```markdown
At 8:30 p.m. CDT Wednesday, October 6, 2021, this historical briefing concerns the NWS warning area in Jefferson and northwestern Shelby Counties, Alabama, through 10:15 p.m. CDT. The newest in-effect source is the NWS Birmingham Flash Flood Statement issued at 8:14 p.m. CDT, continuing Flash Flood Warning KBMX.FF.W.0063 until 10:15 p.m.

The evidence supports a high urban-flooding concern in the warned area. At 8:14 p.m., Doppler radar indicated thunderstorms producing heavy rain; NWS said 3 to 5 inches had fallen and another 3 to 5 inches was possible. Using 25.4 mm per inch, those ranges are 76.2 to 127.0 mm already fallen and 76.2 to 127.0 mm additional possible. The warning described “life threatening flash flooding” affecting creeks and streams, urban areas, highways, streets, and underpasses, with flash flooding ongoing or expected to begin shortly. The exact tags were FLASH FLOOD...RADAR INDICATED and FLASH FLOOD DAMAGE THREAT...CONSIDERABLE.

The warning had strengthened in wording since the initial 7:17 p.m. CDT issuance: the initial product had 2 to 3 inches fallen and 1 to 3 inches additional possible, while the 8:14 p.m. continuation raised both current and possible additional rainfall to 3 to 5 inches. The broader Flood Watch issued at 3:05 p.m. CDT remained in effect through Thursday morning and discussed 0.5 to 1 inch additional rainfall with locally higher amounts over a larger area; that watch is contextual, while the warning is the specific action product for the warned area.

Before 10:15 p.m., people in the warned area should move to higher ground, avoid flooded roads, turn around and do not drown, use extra caution at night, avoid unstable banks and culverts, and keep checking NWS/local updates before the warning expiration.
```