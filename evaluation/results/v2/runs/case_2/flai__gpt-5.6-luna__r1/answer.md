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
        "product": "Flash Flood Warning",
        "issuer": "National Weather Service Birmingham AL",
        "issue_time_utc": "2024-09-14T03:16:00+00:00",
        "relevance": "Current warning at the 10:30 p.m. CDT decision time; includes radar-indicated rainfall, impacts, warning expiry, and precautionary actions."
      },
      {
        "source_id": "KBMX.FA.Y.0120",
        "product": "Flood Advisory / Flood Statement",
        "issuer": "National Weather Service Birmingham AL",
        "issue_time_utc": "2024-09-14T01:51:00+00:00",
        "relevance": "Earlier Dallas County flooding product and radar rainfall estimate; expired before the decision time."
      },
      {
        "source_id": "KBMX.FA.A.0005",
        "product": "Flood Watch cancellation",
        "issuer": "National Weather Service Birmingham AL",
        "issue_time_utc": "2024-09-13T07:58:00+00:00",
        "relevance": "Earlier cancellation affecting Dallas County; superseded operationally by the later Flash Flood Warning."
      },
      {
        "source_id": "KBMX.FA.A.0005",
        "product": "Flood Watch extension",
        "issuer": "National Weather Service Birmingham AL",
        "issue_time_utc": "2024-09-13T18:02:00+00:00",
        "relevance": "Later regional watch product available before the decision time; Dallas County is not listed in this extension."
      },
      {
        "source_id": "CDC/ATSDR SVI 2022 Dallas County",
        "product": "Social Vulnerability Index county estimates",
        "issuer": "CDC/ATSDR",
        "issue_time": "SVI 2022 edition; ACS 2018-2022 5-year estimates",
        "relevance": "County transportation and disability indicators, including denominators, ACS margins of error, and national county percentile ranks."
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "The decision time is 2024-09-13 10:30 p.m. CDT, equivalent to 2024-09-14T03:30:00+00:00.",
      "Flash Flood Warning KBMX.FF.W.0018 was issued at 10:16 p.m. CDT and remained in effect at the decision time until 1:15 a.m. CDT, or 165 minutes later.",
      "The warning states that Doppler radar indicated thunderstorms producing heavy rain and that 2 to 5 inches had fallen. This is a radar estimate, not a gauge observation or forecast.",
      "No accumulation duration was supplied for the 2-to-5-inch estimate; therefore average and peak rainfall rates are not computed.",
      "The earlier Dallas County Flood Watch cancellation does not establish an all-clear after the later Flash Flood Warning. The later warning controls the status at the decision time.",
      "The NWS products do not establish a local flash-flood-guidance value, schools in a floodplain, an open shelter, safe evacuation routes, an evacuation population, or a bus requirement.",
      "No-vehicle 90% interval: 14.6% +/- 2.5 percentage points = 12.1% to 17.1%. Disability 90% interval: 19.8% +/- 1.8 percentage points = 18.0% to 21.6%. The disability denominator is the civilian noninstitutionalized population, not total population.",
      "SVI percentile ranks are rankings among United States counties, not percentages of Dallas County residents."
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

# Dallas County nighttime flood briefing

This historical briefing is for **Dallas County, Alabama**, at **10:30 p.m. CDT on Friday, September 13, 2024**. At that time, **Flash Flood Warning 0018** was in effect through **1:15 a.m. CDT Saturday, September 14**—165 minutes remained. The warning covered Dallas County and nearby counties and was based on **radar-indicated** thunderstorms producing heavy rain.

The National Weather Service estimated that **2 to 5 inches**—about **50.8 to 127.0 millimeters**—had already fallen. This is a radar rainfall estimate, not a gauge measurement or forecast. Because the product did not provide the accumulation duration, a rainfall rate cannot be calculated. The warning identified possible flooding of small creeks and streams, urban areas, highways, streets, underpasses, poor-drainage locations, and low-lying areas. Its explicit tag was **“FLASH FLOOD...RADAR INDICATED.”**

Transportation planning should account for CDC/ATSDR **SVI 2022** data using ACS 2018–2022 estimates: **2,153 of 14,753 occupied households** lacked a vehicle, or **14.6% ± 2.5 percentage points** (90% interval: **12.1%–17.1%**), ranking at the **0.9838** national county percentile. **7,522 people** with disabilities represented **19.8% ± 1.8 percentage points** of the civilian noninstitutionalized population (90% interval: **18.0%–21.6%**); this is not a total-population denominator, and the national percentile was **0.7989**.

The data do not confirm an open shelter, safe route, evacuation count, bus requirement, or which schools are in a floodplain. Confirm accessible transportation and support needs with local emergency management, provide accessible warnings and assistance, monitor NWS updates, avoid flooded roads, follow official evacuation instructions, and use extra caution at night. The warning’s expiry is not proof that flooding ends then.

**Sources:** NWS Birmingham Flash Flood Warning **KBMX.FF.W.0018**; CDC/ATSDR **SVI 2022**; accessible-evacuation planning guidance.