Mobile County, Alabama belongs to Timezone: America/Chicago (Central Time)

## `assessment.json`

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
        "product": "Flash Flood Warning / Flash Flood Statement, KMOB.FF.W.0025",
        "issuer": "National Weather Service, Mobile AL (KMOB)",
        "issue_time_utc": "2023-06-19T18:14:00+00:00",
        "role": "Latest warning information in effect at the decision time"
      },
      {
        "product": "Initial Flash Flood Warning, KMOB.FF.W.0025",
        "issuer": "National Weather Service, Mobile AL (KMOB)",
        "issue_time_utc": "2023-06-19T17:23:00+00:00",
        "role": "Earlier warning product used to identify the initial threat and rainfall values"
      },
      {
        "product": "Flood Watch",
        "issuer": "National Weather Service, Mobile AL (MOB)",
        "issue_time_utc": "2023-06-19T11:49:00+00:00",
        "role": "Broader excessive-rainfall context for Mobile County"
      },
      {
        "product": "CDC/ATSDR Social Vulnerability Index 2022, ACS 2018-2022 5-year county estimates",
        "issuer": "CDC/ATSDR",
        "issue_time_utc": null,
        "role": "County estimates, ACS margins of error, and national percentile ranks for transportation and disability vulnerability"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "The latest product was issued at 1:14 p.m. CDT, 31 minutes before the 1:45 p.m. CDT decision time, and superseded the initial 12:23 p.m. CDT warning product.",
      "The warning remained in effect for 105 minutes after the decision time: 3:30 p.m. CDT minus 1:45 p.m. CDT.",
      "Latest radar-estimated rainfall was 3-6 inches; using exactly 25.4 mm per inch gives 76.2-152.4 mm.",
      "The latest product increased the expected rainfall rate from 1-2 inches per hour initially to 2-3 inches per hour and increased additional possible rainfall from 1-3 inches to 2-4 inches.",
      "SVI county estimates are from the 2022 edition using ACS 2018-2022 5-year estimates. County estimates and national ranks are not estimates of the warned-area population.",
      "No dataset establishes the number of no-vehicle households inside the warned area, people requiring evacuation, open shelters, or buses."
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
    "interpretation": "At the 1:45 p.m. CDT decision time, Flash Flood Warning KMOB.FF.W.0025 was in effect for southwestern Mobile County and southwestern Baldwin County, not the entire county. The latest product reported radar-indicated thunderstorms, 3-6 inches of rain already fallen, an expected rate of 2-3 inches in one hour, and another 2-4 inches possible. It characterized the damage threat as CONSIDERABLE and identified life-threatening flooding of creeks, streams, urban areas, highways, streets, and underpasses. For countywide transport vulnerability, the CDC/ATSDR SVI 2022 estimates 10,773 households without a vehicle out of 159,605 occupied households, or 6.7% with a 90% ACS interval of 6.2%-7.2%; its national percentile rank is 0.6853. It estimates 56,536 people with a disability, or 13.8% of the civilian noninstitutionalized population, with a 90% interval of 13.4%-14.2% and a national percentile rank of 0.3159. These are countywide estimates, not counts exposed to the warning, and the two groups must not be added because one is a household measure and the other is a person measure. The available data do not establish warned-area counts, evacuation demand, shelter availability, or bus requirements."
  }
}
```

## `story.md`

```markdown
# Historical public briefing: Mobile County flash flood warning

Mobile County belongs to Timezone: America/Chicago (Central Time).

At 1:45 p.m. CDT Monday, June 19, 2023, Flash Flood Warning **KMOB.FF.W.0025** was in effect. The latest National Weather Service Mobile product, issued at 1:14 p.m. CDT, continued the warning until **3:30 p.m. CDT**, leaving **105 minutes** in the assessment window. It covered **southwestern Mobile County and southwestern Baldwin County**, not all of Mobile County.

NWS radar indicated thunderstorms producing life-threatening flash flooding. The latest product reported **3-6 inches of rain already fallen**—**76.2-152.4 mm** using 25.4 mm per inch—an expected rainfall rate of **2-3 inches in one hour**, and **2-4 additional inches possible**. The damage-threat tag was **CONSIDERABLE**. Flooding was ongoing or expected shortly, including flooding of creeks, streams, urban areas, highways, streets and underpasses. The earlier 12:23 p.m. warning reported 1-4 inches fallen and 1-3 inches more possible, so the latest product should be used.

For countywide transportation vulnerability, CDC/ATSDR SVI 2022 estimates, based on ACS 2018-2022 data, identify **10,773 households without a vehicle out of 159,605 occupied households**: **6.7%**, with a 90% ACS interval of **6.2%-7.2%**. The national percentile rank is **0.6853**, not 68.53% of households. The SVI also estimates **56,536 people with a disability**, or **13.8% of the civilian noninstitutionalized population**, with a 90% interval of **13.4%-14.2%**; its national percentile rank is **0.3159**.

These are countywide estimates, not counts within the warned area. They do not establish how many people needed evacuation, shelters, buses, or accessible transportation, and the household and person measures cannot be added. Residents should avoid flooded roads, turn around rather than drive through water, move to higher ground when flooding threatens, and follow official instructions. Sources: NWS Mobile warning products and CDC/ATSDR SVI 2022.
```