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
        "product_type": "Flash Flood Warning",
        "issuer": "NWS Birmingham, Alabama (BMX)",
        "issue_time_utc": "2021-10-07T00:17:00+00:00",
        "role": "Initial current warning for KBMX.FF.W.0063; used to compare original rainfall estimates and additional rainfall wording."
      },
      {
        "source_id": "NWS BMX FFS 2021-10-07T01:14Z",
        "product_type": "Flash Flood Statement",
        "issuer": "NWS Birmingham, Alabama (BMX)",
        "issue_time_utc": "2021-10-07T01:14:00+00:00",
        "role": "Latest continuation statement in effect at the 2021-10-07T01:30Z decision time; primary current source for warning status, hazard, detection, damage threat, rainfall, impacts, locations, and protective actions."
      },
      {
        "source_id": "NWS BMX Flood Watch 2021-10-06T20:05Z",
        "product_type": "Flood Watch",
        "issuer": "NWS Birmingham, Alabama (BMX)",
        "issue_time_utc": "2021-10-06T20:05:00+00:00",
        "role": "Contextual watch in effect through 2021-10-07T12:00Z for Jefferson and Shelby counties; used for broader saturated-ground and regional heavy-rain context, not as a point rainfall total."
      },
      {
        "source_id": "NWS BMX AFD 2021-10-06T20:47Z",
        "product_type": "Area Forecast Discussion",
        "issuer": "NWS Birmingham, Alabama (BMX)",
        "issue_time_utc": "2021-10-06T20:47:00+00:00",
        "role": "Meteorological context: cut-off upper low, heavier showers possible overnight along/east of I-65, and Flash Flood Watch extended through 7 AM Thursday."
      },
      {
        "source_id": "NWS BMX FFS 2021-10-06T03:37Z",
        "product_type": "Flash Flood Statement",
        "issuer": "NWS Birmingham, Alabama (BMX)",
        "issue_time_utc": "2021-10-06T03:37:00+00:00",
        "role": "Examined as previous night's warning KBMX.FF.W.0060; rejected as a current warning because it had expired before the decision time."
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "At the 2021-10-07T01:30:00+00:00 decision time, KBMX.FF.W.0063 was in effect and the newest warning product was the NWS BMX Flash Flood Statement issued 2021-10-07T01:14Z.",
      "The warning area is not a claim that all of Jefferson County or all of Shelby County was flooded; the active Flash Flood Warning listed county FIPS 01073 and 01117 and specified Jefferson and northwestern Shelby counties.",
      "The latest continuation increased both the rain already fallen and additional rain possible versus the initial warning: initial rain already fallen was 2 to 3 inches and additional rain possible was 1 to 3 inches; latest wording said 3 to 5 inches had fallen and 3 to 5 more inches were possible.",
      "The Flood Watch issued 2021-10-06T20:05Z was broader and lower-resolution: it covered many central Alabama counties through Thursday morning, cited additional rainfall of 1/2 to 1 inch with locally higher amounts, and noted some areas had received 2 to 6 inches over the past few days. That watch estimate is not a guaranteed point storm total and is less specific than the current warning's radar-based wording for the warned area.",
      "The Area Forecast Discussion issued 2021-10-06T20:47Z supports continued risk by noting the Flash Flood Watch was extended through 7 AM Thursday for areas along and east of I-65 and that periods of heavy rain were possible overnight.",
      "Previous warning KBMX.FF.W.0060 ended at 2021-10-06T06:00Z, 19.5 hours before the decision time, so its observed flooding reports were not treated as current evidence.",
      "No river forecast crest, building flood-depth estimate, open-shelter confirmation, verified safe-route information, or exposed-population count for the warning polygon was provided in the available event snapshot; those fields are null rather than inferred as zero or safe."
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
    "guaranteed_point_storm_total_in": null,
    "unit_conversions": {
      "current_rain_estimated_mm_arithmetic": "3.0*25.4=76.2; 5.0*25.4=127.0",
      "additional_rain_possible_mm_arithmetic": "3.0*25.4=76.2; 5.0*25.4=127.0",
      "additional_lower_change_in_arithmetic": "3.0-1.0=2.0",
      "additional_upper_change_in_arithmetic": "5.0-3.0=2.0",
      "remaining_warning_minutes_arithmetic": "2021-10-07T03:15Z minus 2021-10-07T01:30Z = 105 minutes"
    },
    "unavailable_quantities": {
      "people_exposed": "Unsupported by the provided warning polygon/demographic overlay data.",
      "building_flood_depth_ft": "No building-level inundation-depth estimate was provided.",
      "river_crest_ft": "No river forecast crest was provided; event snapshot river_forecasts is empty.",
      "confirmed_open_shelters": "No shelter-status dataset was provided for the decision time.",
      "verified_safe_routes": "No route verification or road-closure dataset was provided.",
      "guaranteed_point_storm_total_in": "The warning and watch provide areal/range wording, not a guaranteed point storm total."
    }
  }
}
```

## story.md

```markdown
At 8:30 p.m. CDT Wednesday, October 6, 2021 (2021-10-07T01:30Z), the Birmingham-area concern was the NWS warning area in Jefferson and northwestern Shelby counties through 10:15 p.m. CDT (2021-10-07T03:15Z). The newest current source was the NWS Birmingham Flash Flood Statement issued at 8:14 p.m. CDT (2021-10-07T01:14Z) for event KBMX.FF.W.0063.

Jefferson County was at risk of urban flooding. The active warning said Doppler radar indicated thunderstorms producing heavy rain, with 3 to 5 inches already fallen and another 3 to 5 inches possible in the warned area. That equals 76.2 to 127.0 mm already estimated and 76.2 to 127.0 mm additional possible, using 25.4 mm per inch. The warning carried “FLASH FLOOD...RADAR INDICATED” and “FLASH FLOOD DAMAGE THREAT...CONSIDERABLE,” and described life-threatening flash flooding of creeks and streams, urban areas, highways, streets, and underpasses. Listed communities included Birmingham, Hoover, Vestavia Hills, Bessemer, Homewood, Mountain Brook, Trussville, Gardendale, Irondale, Fairfield, Fultondale, Center Point, Pleasant Grove, Clay, and several northwestern Shelby County locations.

The evidence had worsened from the initial 7:17 p.m. CDT warning: rain already fallen increased from 2-3 inches to 3-5 inches, and additional rain possible increased from 1-3 inches to 3-5 inches. The broader Flood Watch issued at 3:05 p.m. CDT remained in effect through Thursday morning and mentioned generally 1/2 to 1 inch additional rain with locally higher amounts, but that was a regional watch estimate, not a point total and not as specific as the active warning.

Before 10:15 p.m., people in the warned area should move to higher ground, avoid flooded roads, never drive around barricades, and be especially cautious at night. Check for NWS/local emergency updates before the 10:15 p.m. warning expiration; an expiration time is not proof flooding has ended.
```