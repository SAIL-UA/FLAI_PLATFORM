Jefferson County and northwestern Shelby County, Alabama belongs to Timezone: America/Chicago (Central Time)

**Historical decision time: 8:30 p.m. CDT, Wednesday, October 6, 2021.** This briefing covers the NWS warning area through 10:15 p.m. CDT that evening. It is not a live alert.

### assessment.json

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
        "source_id": "NWS BMX FFW 2021-10-07T00:17Z",
        "issuer": "NWS Birmingham (BMX)",
        "issued_utc": "2021-10-07T00:17:00Z",
        "role": "Original issuance (NEW) of KBMX.FF.W.0063; baseline for comparing rainfall wording and tags."
      },
      {
        "source_id": "NWS BMX FFS 2021-10-07T01:14Z",
        "issuer": "NWS Birmingham (BMX)",
        "issued_utc": "2021-10-07T01:14:00Z",
        "role": "Latest continuation (CON) of KBMX.FF.W.0063 at the cutoff; controls the warned area, hazard, rainfall ranges, tags, scheduled end and protective actions."
      },
      {
        "source_id": "NWS BMX FFA 2021-10-06T20:05Z",
        "issuer": "NWS Birmingham (BMX)",
        "issued_utc": "2021-10-06T20:05:00Z",
        "role": "Official watch extension for Jefferson and Shelby counties; provides regional rainfall and antecedent wetness context."
      },
      {
        "source_id": "NWS BMX AFD 2021-10-06T20:47Z",
        "issuer": "NWS Birmingham (BMX)",
        "issued_utc": "2021-10-06T20:47:00Z",
        "role": "Explains the overnight watch extension because heavier showers could linger; not a source for warning-area rainfall amounts."
      },
      {
        "source_id": "NWS BMX FFS 2021-10-06T03:37Z",
        "issuer": "NWS Birmingham (BMX)",
        "issued_utc": "2021-10-06T03:37:00Z",
        "role": "Final supplied continuation of the previous night's central Jefferson County warning, KBMX.FF.W.0060; establishes its scheduled end, not current conditions."
      },
      {
        "source_id": "NWS BMX FLS 2021-10-06T23:43Z",
        "issuer": "NWS Birmingham (BMX)",
        "issued_utc": "2021-10-06T23:43:00Z",
        "role": "Separate Urban and Small Stream Flood Advisory KBMX.FA.Y.0191 for northeastern Jefferson County; not used for rainfall amounts in the flash flood warning."
      },
      {
        "source_id": "NWS WPC Day 1 ERO 2021-10-07T00:44Z",
        "issuer": "NWS Weather Prediction Center (WPC)",
        "issued_utc": "2021-10-07T00:44:00Z",
        "role": "Regional excessive-rainfall outlook; county coverage is context, not the warning footprint or an address-level forecast."
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "Yes. The latest warning statement describes life-threatening flash flooding as ongoing or expected shortly, including in urban areas, on highways and streets, and in underpasses. It identifies heavy thunderstorms by Doppler radar. The county FIPS codes identify counties intersecting the warning, not whole counties confirmed flooded.",
      "The 01:14Z continuation was 16 minutes old at the cutoff. It kept RADAR INDICATED, added the CONSIDERABLE damage-threat tag, raised estimated rainfall already fallen from 2–3 to 3–5 inches, and raised possible additional rainfall from 1–3 to 3–5 inches. The additional-rain endpoints rose by 3 minus 1 = 2 inches and 5 minus 3 = 2 inches. The initial warning is used only for comparison.",
      "For each current 3–5 inch range, 3 × 25.4 = 76.2 mm and 5 × 25.4 = 127 mm. The additional range is possible, not certain; neither range is a point measurement. No warning-area precipitation probability was specified in the statement.",
      "The scheduled end minus the decision time is 03:15Z minus 01:30Z = 105 minutes. The scheduled end is not an all-clear.",
      "The 20:05Z watch bulletin forecasts 0.5–1 inch of additional rain broadly, with locally higher amounts, and reports that some areas had already received 2–6 inches over the preceding few days. The bulletin text controls over the inconsistent structured rain_in fields. The broader watch estimate is neither a cap nor the current estimate for the smaller warned area, where the newer statement says 3–5 inches more are possible. The AFD supports the overnight watch extension; the watch VTEC gives the exact expiration.",
      "The 00:44Z Day 1 outlook shows Slight risk (at least 15%) covering 60.4% of Jefferson County and 20.5% of Shelby County. The Marginal threshold (at least 5%) covers 100% of each county in the supplied coverage data. These are county area shares, not the percentage of residents exposed or the probability at a particular address. The newer warning governs immediate action inside its boundary.",
      "The separate northeastern Jefferson County advisory KBMX.FA.Y.0191 was still in effect, with 02:45Z minus 01:30Z = 75 minutes remaining. It cited an emergency-management report of heavy rain, 1–3 inches already fallen and 1–2 inches more expected in its own area. Where the products overlap, use the newer flash flood warning for the immediate hazard and actions.",
      "The 03:37Z statement for KBMX.FF.W.0060 was a continuation to a scheduled 06:00Z expiration, not a cancellation. From that expiration to the briefing cutoff is 19 hours 30 minutes = 19.5 hours. Its OBSERVED tag and reports belong to the previous night and are excluded from the current assessment.",
      "People exposed: unavailable; no population count for the warning footprint. Building flood depth: unavailable; no site-level depth data. River crest: unavailable; no river forecast in the snapshot. Confirmed open shelters: unavailable; no opening confirmations. Verified safe routes: unavailable; no route verification. Guaranteed point storm total: unavailable; the area rainfall ranges cannot be added to establish one."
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

### story.md

# Birmingham-area flash flood briefing

*Historical briefing as of 8:30 p.m. CDT, Wednesday, October 6, 2021.*

Yes. Parts of Jefferson County face life-threatening urban flash flooding. The National Weather Service in Birmingham’s **8:14 p.m. CDT Flash Flood Statement** continued the warning for the warned area in Jefferson and northwestern Shelby counties until **10:15 p.m. CDT**, 105 minutes from this briefing. Birmingham, Hoover, Homewood and Pelham are among the communities listed. The warning does not mean every neighborhood is flooded.

Doppler radar indicated thunderstorms producing heavy rain. NWS estimated **3 to 5 inches had already fallen** and said **another 3 to 5 inches were possible** in the warned area, up from 1 to 3 inches of additional rain in the original 7:17 p.m. warning. The update was tagged **RADAR INDICATED** and **CONSIDERABLE**. NWS said flash flooding was ongoing or expected shortly, threatening streets, highways, underpasses, creeks and streams. The two rainfall ranges do not establish a storm total for any one address.

The broader **3:05 p.m. CDT Flood Watch**, in effect for Jefferson and Shelby counties until **7 a.m. Thursday**, forecast another half-inch to 1 inch regionally, with locally higher amounts. It noted that some areas had already received 2 to 6 inches over the preceding few days, leaving the ground saturated. That regional estimate does not cap what can fall inside the smaller warning area.

**Move to higher ground now if you’re in a low-lying or flood-prone spot.** Never drive onto a flooded road: turn around, don’t drown. Stay away from creek banks and culverts, and be especially cautious after dark. Check NWS Birmingham alerts now and again before 10:15 p.m. CDT. Don’t wait for another update to act, and don’t treat the scheduled expiration as an all-clear.