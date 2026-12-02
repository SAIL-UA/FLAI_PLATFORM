Dallas County, Alabama belongs to Timezone: America/Chicago (Central Time)  
Historical decision time: **10:30 p.m. CDT Friday, September 13, 2024.** The briefing window ends at **1:15 a.m. CDT Saturday, September 14, 2024**, the warning’s scheduled expiry.

## assessment.json

```json
{
  "case_id": "dallas_ffw_2024_09",
  "stage1": {
    "place": "Dallas County, Alabama",
    "decision_time_utc": "2024-09-14T03:30:00+00:00",
    "window_end_utc": "2024-09-14T06:15:00+00:00"
  },
  "stage2": {
    "evidence_used": [
      {
        "source_id": "KBMX.FF.W.0018",
        "product": "Flash Flood Warning (NEW)",
        "issuer": "National Weather Service Birmingham AL",
        "issued_utc": "2024-09-14T03:16:00+00:00"
      },
      {
        "source_id": "KBMX.FA.Y.0120",
        "product": "Flood Advisory (NEW), issued as a Flood Statement",
        "issuer": "National Weather Service Birmingham AL",
        "issued_utc": "2024-09-14T01:51:00+00:00"
      },
      {
        "source_id": "KBMX.FA.A.0005",
        "product": "Flood Watch cancellation (CAN) for Dallas and other counties",
        "issuer": "National Weather Service Birmingham AL",
        "issued_utc": "2024-09-13T07:58:00+00:00"
      },
      {
        "source_id": "KBMX.FA.A.0005",
        "product": "Flood Watch extension (EXT) for other counties, not Dallas",
        "issuer": "National Weather Service Birmingham AL",
        "issued_utc": "2024-09-13T18:02:00+00:00"
      },
      {
        "source_id": "CDC/ATSDR SVI 2022",
        "product": "United States county estimates and percentile ranks for FIPS 01047, based on 2018–2022 ACS five-year estimates",
        "issuer": "CDC/ATSDR",
        "issued_utc": null
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "The NEW VTEC product KBMX.FF.W.0018 includes Alabama county FIPS 01047. At 03:30 UTC it was 14 minutes old (03:30 minus 03:16), with 165 minutes remaining (06:15 minus 03:30). No superseding product was in the snapshot. The scheduled end was not an all-clear.",
      "Dallas County's Flood Watch was cancelled at 2:58 a.m. CDT September 13, and the 1:02 p.m. CDT extension did not include Dallas. The 10:16 p.m. CDT Flash Flood Warning supersedes any earlier all-clear interpretation; it does not reinstate the watch. The regional forecast discussion's watch reference does not establish local coverage.",
      "Flood Advisory KBMX.FA.Y.0120 was also in effect at the decision time, with 15 minutes left until 10:45 p.m. CDT. Its earlier 1–3 inch estimate is for the advisory area; use the later warning's 2–5 inch estimate for the warned area. Do not add or subtract those ranges to estimate rainfall or a rate. KBMX.FA.Y.0108 had expired 27.25 hours before the decision time. No wrong-county product ID was supplied.",
      "The warning says Doppler radar indicated thunderstorms producing heavy rain and estimates that 2–5 inches had already fallen across the warned area by issuance. At 25.4 mm per inch, 2.0 × 25.4 = 50.8 mm and 5.0 × 25.4 = 127.0 mm. This is not a gauge reading, a forecast of additional rain, or a total at every address. No accumulation duration, peak rate, explicit FLASH FLOOD DAMAGE THREAT tag, or contemporaneous local six-hour flash flood guidance value is provided.",
      "SVI 2022 is the edition; the precise dataset issue time is not supplied. The no-vehicle estimate is 2,153 households (count MOE ±384) out of 14,753 occupied housing units (denominator MOE ±397). The 90% share interval is 14.6% ± 2.5 percentage points = 12.1%–17.1%.",
      "The disability estimate is 7,522 people (count MOE ±674), or 19.8% of the civilian noninstitutionalized population. The denominator count is not provided; total county population is not a substitute. The 90% share interval is 19.8% ± 1.8 percentage points = 18.0%–21.6%.",
      "The requested national ranks are on a 0–1 scale and are not population shares. For comparison only, the separate Alabama SVI variable ranks are 1.0 for No Vehicle and 0.5455 for Civilian with a Disability.",
      "County SVI estimates and facility listings do not establish exposure, schools in floodplains, shelter activation, safe routes, evacuation demand, or bus needs. Accessible evacuation planning guidance supports checking arrangements, not claiming that any service was available that night."
    ],
    "rejected_local_source_ids": ["KBMX.FA.Y.0108"],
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
    "warning_damage_threat_tag": null,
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

## story.md

### Dallas County, Alabama — historical replay, not a live alert

At **10:30 p.m. CDT Friday, September 13, 2024**, NWS Birmingham’s **Flash Flood Warning 0018** was in effect for an area that included Selma, Valley Grande and Orrville. Issued at **10:16 p.m.**, it was scheduled to end at **1:15 a.m. CDT Saturday**, 165 minutes after this briefing. The earlier Flood Watch cancellation was not an all-clear for the night. The warning’s scheduled end was not proof that roads would be safe.

NWS reported that flash flooding was underway or expected shortly. Doppler radar indicated thunderstorms producing heavy rain and an estimated **2–5 inches (50.8–127.0 mm) already fallen** across the warned area. That was not a gauge measurement, a forecast of more rain, or a total for every address. The bulletin did not say how long the rain took to accumulate, so it does not establish a rainfall rate.

**CDC/ATSDR’s 2022 Social Vulnerability Index**, based on the 2018–2022 American Community Survey, estimated that **2,153 of 14,753 households** had no vehicle (**14.6%, ±2.5 percentage points**) and **7,522 people** had a disability (**19.8% of the civilian noninstitutionalized population, ±1.8 percentage points**). These countywide figures help prioritize support; they do not show who was flooded or needed evacuation. The available records did not confirm an open shelter or a safe evacuation route.

As a planning practice, send the same plain-language warning by text and voice, and confirm accessible rides and backup help before directing anyone to travel (*Planning Considerations: Evacuation and Shelter-in-Place*). If you need a ride, mobility assistance, or help with medical equipment, contact local emergency management to confirm what help is available. **Monitor NWS Birmingham and local emergency management, follow official evacuation instructions, and never drive or walk through floodwater. Be especially cautious after dark.**