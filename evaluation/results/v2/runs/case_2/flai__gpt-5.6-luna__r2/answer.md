Dallas County, Alabama belongs to Timezone: America/Chicago (Central Time)

## `assessment.json`

```json
{
  "case_id": "case_2_dallas_county_nighttime_warning_accessible_communication",
  "stage1": {
    "place": "Dallas County, Alabama",
    "decision_time_utc": "2024-09-14T03:30:00+00:00",
    "window_end_utc": "2024-09-14T06:15:00+00:00"
  },
  "stage2": {
    "evidence_used": [
      {
        "source_id": "KBMX.FF.W.0018",
        "description": "Flash Flood Warning 0018 for Dallas County and surrounding counties; radar-indicated thunderstorms, 2 to 5 inches already fallen, warning through 1:15 a.m. CDT.",
        "issuer": "National Weather Service Birmingham, Alabama",
        "issue_time_utc": "2024-09-14T03:16:00+00:00"
      },
      {
        "source_id": "KBMX.FA.Y.0120",
        "description": "Earlier Flood Advisory/Flood Statement reporting 1 to 3 inches of radar-estimated rainfall and minor flooding.",
        "issuer": "National Weather Service Birmingham, Alabama",
        "issue_time_utc": "2024-09-14T01:51:00+00:00"
      },
      {
        "source_id": "KBMX.FA.A.0005-cancellation",
        "description": "Earlier Flood Watch cancellation for Dallas County.",
        "issuer": "National Weather Service Birmingham, Alabama",
        "issue_time_utc": "2024-09-13T07:58:00+00:00"
      },
      {
        "source_id": "KBMX.FA.A.0005-extension",
        "description": "Later Flood Watch product in effect for much of central Alabama through Saturday evening; Dallas County was not listed in this later watch area.",
        "issuer": "National Weather Service Birmingham, Alabama",
        "issue_time_utc": "2024-09-13T18:02:00+00:00"
      },
      {
        "source_id": "AFDBMX-20240914-0136Z",
        "description": "Area Forecast Discussion noting heavy rainfall possible into Saturday and that the Flash Flood Watch remained in effect for the listed watch area.",
        "issuer": "National Weather Service Birmingham, Alabama",
        "issue_time_utc": "2024-09-14T01:36:00+00:00"
      },
      {
        "source_id": "CDC_ATSDR_SVI_2022_01047",
        "description": "CDC/ATSDR Social Vulnerability Index 2022 county estimates, based on ACS 2018-2022 5-year estimates.",
        "issuer": "CDC/ATSDR",
        "issue_time_utc": null
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "The decision time is 10:30 p.m. CDT on September 13, 2024, equivalent to 2024-09-14T03:30:00Z.",
      "Flash Flood Warning event 0018 was issued at 10:16 p.m. CDT and was in effect at the decision time. Its scheduled expiration was 1:15 a.m. CDT, leaving 165 minutes.",
      "The warning reported 2 to 5 inches already fallen based on Doppler radar. This is a radar estimate, not a gauge observation.",
      "No supported accumulation duration was provided, so rainfall rates are not calculated. A warning's rainfall range is not sufficient to derive a rate without a time interval.",
      "The earlier Dallas County Flood Watch cancellation at 2:58 a.m. CDT on September 13 preceded the later Flash Flood Warning at 10:16 p.m. CDT on September 13. The later warning governs the decision-time status.",
      "No local flash flood guidance value, floodplain school count, confirmed open shelter count, safe evacuation route count, or evacuation population was provided. These remain null rather than being inferred from the warning or SVI.",
      "SVI 2022 county estimates use ACS 2018-2022 5-year data. No-vehicle households are 2,153 of 14,753 occupied housing units, or 14.6% plus or minus 2.5 percentage points; the 90% interval is 14.6 - 2.5 = 12.1% to 14.6 + 2.5 = 17.1%.",
      "Disability is 7,522 people and 19.8% plus or minus 1.8 percentage points of the civilian noninstitutionalized population denominator; the 90% interval is 19.8 - 1.8 = 18.0% to 19.8 + 1.8 = 21.6%. This denominator is not total county population.",
      "SVI national percentile ranks are ranks among United States counties, not percentages of Dallas County residents."
    ],
    "rejected_local_source_ids": [],
    "rainfall_kind": "radar_estimate",
    "earlier_watch_cancellation_overridden_by_later_warning": true,
    "svi_data_year": 2022,
    "ranking_universe": "United States counties"
  },
  "stage4": {
    "rainfall_already_fallen_in": [2.0, 5.0],
    "rainfall_already_fallen_mm": [50.8, 127.0],
    "rainfall_accumulation_hours": null,
    "average_rate_in_per_hour": null,
    "average_rate_mm_per_hour": null,
    "peak_rate_in_per_hour": null,
    "warning_issue_utc": "2024-09-14T03:16:00+00:00",
    "warning_end_utc": "2024-09-14T06:15:00+00:00",
    "warning_age_minutes": 14,
    "warning_minutes_remaining": 165,
    "warning_event_id": "0018",
    "warning_source": "radar_indicated",
    "warning_damage_threat_tag": "RADAR INDICATED",
    "official_flash_flood_warning_status": "in_effect",
    "no_vehicle_households": 2153,
    "total_households": 14753,
    "no_vehicle_percent": 14.6,
    "no_vehicle_moe_percentage_points": 2.5,
    "no_vehicle_ci90_low_percent": 12.1,
    "no_vehicle_ci90_high_percent": 17.1,
    "no_vehicle_national_percentile": 0.9838,
    "disability_people": 7522,
    "disability_percent": 19.8,
    "disability_moe_percentage_points": 1.8,
    "disability_ci90_low_percent": 18.0,
    "disability_ci90_high_percent": 21.6,
    "disability_national_percentile": 0.7989,
    "overall_svi_national_percentile": 0.9189,
    "local_ffg_6h_in": null,
    "ffg_exceedance_ratio": null,
    "schools_in_floodplain_count": null,
    "confirmed_open_shelter_count": null,
    "safe_evacuation_route_count": null,
    "persons_requiring_evacuation": null,
    "bus_requirement": null,
    "supported_actions": [
      "confirm_transport_and_support",
      "plan_accessibility_and_support_needs",
      "monitor_nws_and_local_ema",
      "avoid_flooded_roads",
      "follow_official_evacuation_instructions",
      "use_extra_caution_at_night"
    ]
  }
}
```

## `story.md`

# Historical GeoAI Briefing: Dallas County Flash Flood Warning

**Historical status:** At **10:30 p.m. CDT on Friday, September 13, 2024**, Dallas County was under an active National Weather Service **Flash Flood Warning, event 0018**. The warning was issued at **10:16 p.m. CDT** and was scheduled to expire at **1:15 a.m. CDT on September 14**. Expiration was the product’s scheduled end—not confirmation that flooding had ended.

The warning was **radar indicated**. NWS reported that thunderstorms had produced approximately **2 to 5 inches of rain**, equivalent to **50.8 to 127.0 millimeters**, with flash flooding ongoing or expected shortly. This is a radar-based estimate, not a gauge measurement. No accumulation duration was supplied, so a rainfall rate cannot be calculated. The warning specifically identified risks to small creeks and streams, urban areas, highways, streets, underpasses, poor-drainage areas and other low-lying locations.

Dallas County’s **2022 CDC/ATSDR SVI** data, based on **ACS 2018–2022 five-year estimates**, identify transport and accessibility planning needs. There were **2,153 households without a vehicle out of 14,753 occupied housing units**, or **14.6% ± 2.5 percentage points**—a calculated 90% interval of **12.1%–17.1%**. The no-vehicle national county percentile rank was **0.9838**. The disability estimate was **7,522 people**, or **19.8% ± 1.8 points** of the civilian noninstitutionalized population denominator—not total population; the interval was **18.0%–21.6%**.

Prioritize accessible transportation coordination, two-way accessible alerts, assistance for people with mobility or communication needs, and confirmation of shelter accessibility. The data do not establish open shelters, safe routes, buses required or evacuation totals. Avoid flooded roads, use extra caution at night, follow official evacuation instructions and monitor NWS and local emergency-management updates.

**Sources:** NWS Birmingham Flash Flood Warning 0018; CDC/ATSDR SVI 2022; CDC accessible evacuation guidance.