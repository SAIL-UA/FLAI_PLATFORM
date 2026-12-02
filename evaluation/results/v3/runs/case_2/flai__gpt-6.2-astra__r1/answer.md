Dallas County, Alabama belongs to Timezone: America/Chicago (Central Time)

**Historical replay — decision time: Friday, September 13, 2024, at 10:30 p.m. CDT. This is not a live alert.**

### `assessment.json`

```json
{
  "case_id": "dallas_ffw_2024_09",
  "stage1": {
    "place": "Dallas County, Alabama",
    "county_fips": "01047",
    "decision_time_utc": "2024-09-14T03:30:00+00:00",
    "window_end_utc": "2024-09-14T06:15:00+00:00"
  },
  "stage2": {
    "evidence_used": [
      {
        "product": "Flash Flood Warning",
        "id": "KBMX.FF.W.0018",
        "issuer": "National Weather Service Birmingham AL",
        "issued_utc": "2024-09-14T03:16:00+00:00",
        "use": "Controlling warning for Dallas County: NEW action, radar estimate, impacts, precautions and scheduled end."
      },
      {
        "product": "Flood Statement: Flood Advisory",
        "id": "KBMX.FA.Y.0120",
        "issuer": "National Weather Service Birmingham AL",
        "issued_utc": "2024-09-14T01:51:00+00:00",
        "use": "Separate advisory still in effect at the decision time."
      },
      {
        "product": "Flood Watch: Dallas County cancellation segment",
        "id": "KBMX.FA.A.0005",
        "issuer": "National Weather Service Birmingham AL",
        "issued_utc": "2024-09-13T07:58:00+00:00",
        "use": "Establishes when Dallas County was removed from the watch."
      },
      {
        "product": "Flood Watch: extension for other Alabama counties",
        "id": "KBMX.FA.A.0005",
        "issuer": "National Weather Service Birmingham AL",
        "issued_utc": "2024-09-13T18:02:00+00:00",
        "use": "County list confirms the extension did not put Dallas County back under the watch."
      },
      {
        "product": "Flood Statement: expired Flood Advisory",
        "id": "KBMX.FA.Y.0108",
        "issuer": "National Weather Service Birmingham AL",
        "issued_utc": "2024-09-12T21:09:00+00:00",
        "use": "Chronology only; not evidence of current rainfall or impacts."
      },
      {
        "product": "CDC/ATSDR Social Vulnerability Index 2022, United States county data, FIPS 01047",
        "issuer": "CDC/ATSDR",
        "issued_utc": null,
        "use": "2022 edition, based on 2018–2022 ACS five-year estimates. Exact release timestamp not supplied. Used county_estimates and overall_ranking.national."
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "Matched Alabama FIPS 01047 in the warning and the SVI record. No out-of-state Dallas County product identifier was supplied to list as a rejected local source.",
      "The 2:58 a.m. CDT September 13 cancellation applied to the watch. The 1:02 p.m. CDT extension omitted Dallas County. The new 10:16 p.m. CDT warning named Dallas County; it controls protective action without reinstating the watch.",
      "For KBMX.FF.W.0018, 03:30 UTC minus 03:16 UTC = 14 minutes elapsed; 06:15 UTC minus 03:30 UTC = 165 minutes remaining. The scheduled end is not an all-clear.",
      "Advisory KBMX.FA.Y.0120 had 15 minutes remaining, to 10:45 p.m. CDT. Its earlier radar estimate of 1–3 inches is not added to or subtracted from the warning's 2–5 inches. Advisory KBMX.FA.Y.0108 had expired 27.25 hours before the decision.",
      "The warning says 'Between 2 and 5 inches of rain have fallen' and 'FLASH FLOOD...RADAR INDICATED'. At 25.4 mm/in, 2 × 25.4 = 50.8 mm and 5 × 25.4 = 127.0 mm. No accumulation start time, peak intensity or explicit FLASH FLOOD DAMAGE THREAT tag is given. Warning age and duration do not measure rainfall duration.",
      "No vehicle: 2,153 ± 384 households out of 14,753 ± 397 occupied housing units (ACS 90% count margins). Published share: 14.6% ± 2.5 percentage points; 90% interval = [14.6 − 2.5, 14.6 + 2.5]% = [12.1, 17.1]%.",
      "Disability: 7,522 ± 674 people (ACS 90% count margin). Denominator: civilian noninstitutionalized population; its count is not supplied. Published share: 19.8% ± 1.8 percentage points; 90% interval = [19.8 − 1.8, 19.8 + 1.8]% = [18.0, 21.6]%.",
      "National percentile ranks compare counties on a 0–1 scale; they are not percentages of residents. The household and person counts cannot be added or used as evacuation counts.",
      "No time-matched local six-hour flash flood guidance or six-hour accumulation is supplied. Facility locations do not establish school floodplain status, shelter activation or road safety. No operational assessment establishes evacuation demand or bus requirements."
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

### `story.md`

**Historical replay, not a live alert — Dallas County, Alabama, Friday, September 13, 2024, 10:30 p.m. CDT.** A Flash Flood Warning was in effect for the warned area, including Selma, Valley Grande and Orrville. The National Weather Service in Birmingham issued warning **0018** at 10:16 p.m. Its scheduled end was **1:15 a.m. CDT Saturday**, 165 minutes away. The earlier watch cancellation did not cancel this warning. Its scheduled end did not mean roads would then be safe.

At 10:16 p.m., Doppler radar indicated that thunderstorms had already dropped **2–5 inches (50.8–127 mm)** across the warned area. That was an estimate of rain already fallen, not a forecast of additional rain or a gauge measurement at every home. The warning gave no accumulation duration, so it does not support an hourly rate. NWS said flash flooding was ongoing or expected shortly, including along small creeks and on streets and underpasses.

The **2022 CDC/ATSDR Social Vulnerability Index**, using 2018–2022 American Community Survey estimates, counted **2,153 of 14,753 households** without a vehicle (14.6%, with a 90% margin of ±2.5 percentage points). An estimated **7,522 people** had a disability (19.8% of the *civilian noninstitutionalized population*, ±1.8 percentage points). These countywide figures help officials plan whom to reach; they do not identify who is flooded, who needs evacuation or how many buses to send.

**For this nighttime warning:** Share the message in plain-language text and audio. Ask residents what help they need, including a ride that accommodates a wheelchair or other equipment. Confirm transport, road status and an accessible destination with local emergency management before announcing pickup arrangements; the records do not establish an open shelter or safe route. Monitor NWS and local emergency management updates, follow official evacuation instructions, and turn around at flooded roads. Water is harder to see at night.