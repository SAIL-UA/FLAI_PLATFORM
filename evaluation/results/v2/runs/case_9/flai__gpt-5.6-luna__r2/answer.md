Mobile County, Alabama belongs to Timezone: America/Chicago (Central Time)

### assessment.json
```json
{
  "case_id": "case_9",
  "stage1": {
    "place": "Mobile County, Alabama",
    "decision_time_utc": "2023-06-19T18:45:00+00:00",
    "window_end_utc": "2023-06-19T20:30:00+00:00"
  },
  "stage2": {
    "evidence_used": [
      {
        "dataset": "NWS Flash Flood Warning KMOB.FF.W.0025 initial issuance",
        "issuer": "National Weather Service Mobile (KMOB)",
        "issue_time_utc": "2023-06-19T17:23:00+00:00"
      },
      {
        "dataset": "NWS Flash Flood Statement continuation for KMOB.FF.W.0025",
        "issuer": "National Weather Service Mobile (KMOB)",
        "issue_time_utc": "2023-06-19T18:14:00+00:00"
      },
      {
        "dataset": "NWS Flood Watch",
        "issuer": "National Weather Service Mobile (MOB)",
        "issue_time_utc": "2023-06-19T11:49:00+00:00"
      },
      {
        "dataset": "NWS Area Forecast Discussion",
        "issuer": "National Weather Service Mobile (MOB)",
        "issue_time_utc": "2023-06-19T18:05:00+00:00"
      },
      {
        "dataset": "CDC/ATSDR Social Vulnerability Index 2022 county estimates, ACS 2018-2022",
        "issuer": "CDC/ATSDR",
        "issue_time_utc": null
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "The warning was in effect at the 2023-06-19 13:45 CDT decision time; the latest product was a continuation Flash Flood Statement issued at 1:14 PM CDT.",
      "The latest product superseded the initial rainfall and rate values; latest-product values are used in stage4.",
      "The warning covers southwestern Mobile County and southwestern Baldwin County, not the entire counties.",
      "The SVI county estimates are from the 2022 edition using ACS 2018-2022 5-year estimates.",
      "No-vehicle households use occupied housing units as the denominator.",
      "Disability estimates use the civilian noninstitutionalized population as the denominator; this denominator count was not supplied.",
      "SVI national percentile ranks are ranks among United States counties, not percentages of residents.",
      "No official count was supplied for no-vehicle households within the warned area, evacuation-required persons, open shelters, or buses."
    ],
    "rainfall_kind": "radar_estimate",
    "svi_data_year": 2022,
    "acs_period": "2018-2022",
    "ranking_universe": "United States counties",
    "whole_county_warned": false
  },
  "stage4": {
    "official_flash_flood_warning_status": "in_effect",
    "warning_event_id": "KMOB.FF.W.0025",
    "warning_issue_utc": "2023-06-19T17:23:00+00:00",
    "latest_update_utc": "2023-06-19T18:14:00+00:00",
    "warning_expires_utc": "2023-06-19T20:30:00+00:00",
    "warning_minutes_remaining": 105,
    "damage_threat_tag": "CONSIDERABLE",
    "initial_damage_threat_tag": null,
    "rain_fallen_in": [
      3.0,
      6.0
    ],
    "rain_fallen_mm": [
      76.2,
      152.4
    ],
    "expected_rate_in_per_hour": [
      2.0,
      3.0
    ],
    "additional_rain_possible_in": [
      2.0,
      4.0
    ],
    "initial_rain_fallen_in": [
      1.0,
      4.0
    ],
    "SVI": {
      "county": "Mobile County, Alabama",
      "national_file": true,
      "total_households": 159605,
      "no_vehicle_households": 10773,
      "no_vehicle_households_ci90": [
        9922,
        11624
      ],
      "no_vehicle_percent": 6.7,
      "no_vehicle_moe_percentage_points": 0.5,
      "no_vehicle_ci90_percent": [
        6.2,
        7.2
      ],
      "no_vehicle_national_percentile": 0.6853,
      "disability_people": 56536,
      "disability_percent": 13.8,
      "disability_moe_percentage_points": 0.4,
      "disability_ci90_percent": [
        13.4,
        14.2
      ],
      "disability_national_percentile": 0.3159,
      "age65_percent": null,
      "age65_national_percentile": null,
      "overall_svi_national_percentile": 0.8304
    },
    "no_vehicle_households_in_warned_area": null,
    "persons_requiring_evacuation": null,
    "confirmed_open_shelters": null,
    "bus_requirement": null,
    "interpretation": "At the decision time, KMOB.FF.W.0025 remained in effect for southwestern Mobile and southwestern Baldwin counties, with 105 minutes until its scheduled 3:30 PM CDT expiry. The latest NWS product reported radar-indicated thunderstorms, 3-6 inches of rain already fallen, an expected rate of 2-3 inches in 1 hour, and another 2-4 inches possible. Mobile County's ACS 2018-2022 SVI estimates identify 10,773 households without a vehicle out of 159,605 occupied housing units, or 6.7% with a 90% confidence interval of 6.2%-7.2%; the county's national no-vehicle percentile rank is 0.6853. The disability estimate is 56,536 people, or 13.8% of the civilian noninstitutionalized population, with a 90% interval of 13.4%-14.2% and a national percentile rank of 0.3159. These are countywide estimates and cannot establish how many affected households or people are inside the warned area. They also cannot determine who needs evacuation, transportation, shelter, or assistance. The two groups use different denominators and must not be added."
  }
}
```

### story.md
```markdown
## Historical public briefing — Mobile County

Mobile County belongs to Timezone: America/Chicago (Central Time). At 1:45 p.m. CDT Monday, June 19, 2023, Flash Flood Warning **KMOB.FF.W.0025** was in effect and scheduled to expire at 3:30 p.m. CDT—105 minutes later. This is a historical evaluation using only products available by that decision time.

The latest NWS continuation, issued at 1:14 p.m. CDT, covered southwestern Mobile County and southwestern Baldwin County—not all of either county. Radar indicated thunderstorms producing life-threatening flash flooding. NWS estimated that **3–6 inches** had already fallen, equivalent to **76.2–152.4 mm** using 25.4 mm per inch. Rain was falling at an expected **2–3 inches per hour**, with another **2–4 inches** possible. The warning carried the tag **FLASH FLOOD DAMAGE THREAT...CONSIDERABLE** and identified threats to creeks, streams, urban areas, highways, streets and underpasses. The initial 12:23 p.m. CDT issuance had estimated 1–4 inches already fallen and 1–3 inches more possible. A broader Flood Watch, issued at 6:49 a.m. CDT, also anticipated 2–4 inches with locally higher amounts.

CDC/ATSDR SVI 2022 estimates, based on ACS 2018–2022 data, count **10,773 households without a vehicle out of 159,605 occupied housing units**: **6.7%**, with a 90% interval of **6.2%–7.2%**. The national percentile rank is **0.6853**, a county ranking—not a percentage of residents. The disability estimate is **56,536 people**, or **13.8% of the civilian noninstitutionalized population**, with a 90% interval of **13.4%–14.2%** and national percentile rank **0.3159**.

These countywide estimates cannot show how many affected residents were inside the warned area or determine evacuation, shelter or bus needs. Residents should avoid flooded roads, turn around rather than drive through water, move to higher ground when threatened, and arrange accessible transportation or assistance early. Sources: NWS KMOB warning and watch products; CDC/ATSDR SVI 2022.
```