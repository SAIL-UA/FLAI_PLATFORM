Mobile County, Alabama belongs to Timezone: America/Chicago (Central Time)

## assessment.json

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
        "source": "Flash Flood Warning, initial issuance for KMOB.FF.W.0025",
        "issuer": "National Weather Service Mobile, AL (KMOB)",
        "issue_time_utc": "2023-06-19T17:23:00+00:00"
      },
      {
        "source": "Flash Flood Statement continuing KMOB.FF.W.0025",
        "issuer": "National Weather Service Mobile, AL (KMOB)",
        "issue_time_utc": "2023-06-19T18:14:00+00:00"
      },
      {
        "source": "Flood Watch KMOB.FA.A.0004",
        "issuer": "National Weather Service Mobile, AL (KMOB)",
        "issue_time_utc": "2023-06-19T11:49:00+00:00"
      },
      {
        "source": "Day 1 Excessive Rainfall Outlook",
        "issuer": "Weather Prediction Center / National Weather Service",
        "issue_time_utc": "2023-06-19T16:01:00+00:00"
      },
      {
        "source": "Area Forecast Discussion",
        "issuer": "National Weather Service Mobile, AL (KMOB)",
        "issue_time_utc": "2023-06-19T18:05:00+00:00"
      },
      {
        "source": "CDC/ATSDR Social Vulnerability Index county estimates",
        "issuer": "CDC/ATSDR",
        "issue_time": "2022 edition; ACS 2018-2022 5-year estimates"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "This is a historical as-of assessment using only products issued at or before 2023-06-19T18:45:00+00:00.",
      "The current warning product at the decision time was the 2023-06-19T18:14:00+00:00 Flash Flood Statement continuing KMOB.FF.W.0025; the earlier 2023-06-19T17:23:00+00:00 warning is treated as superseded.",
      "The latest product reported radar-indicated flash flooding, 3 to 6 inches of rain already fallen, an expected rainfall rate of 2 to 3 inches in 1 hour, and 2 to 4 additional inches possible.",
      "The warning headline covered southwestern Mobile County and southwestern Baldwin County, not all of Mobile County.",
      "SVI counts and percentages are county-level estimates and do not establish how many no-vehicle households or people with disabilities were inside the warned polygon.",
      "SVI percentile ranks reported here are national ranks among United States counties and are not percentages of residents.",
      "The disability estimate uses the civilian noninstitutionalized population denominator, not households and not total county population."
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
    "interpretation": "At 1:45 p.m. CDT on June 19, 2023, KMOB.FF.W.0025 was in effect for southwestern Mobile County and southwestern Baldwin County until 3:30 p.m. CDT. The latest NWS product upgraded the impact language to a CONSIDERABLE flash-flood damage threat and reported radar-indicated storms with 3 to 6 inches of rain already fallen, 2 to 3 inches per hour expected, and 2 to 4 more inches possible. Countywide SVI indicates 10,773 Mobile County households without a vehicle, with a 90% interval of 9,922 to 11,624, and 56,536 people with a disability, but these are county estimates and cannot be converted into warned-area exposure, evacuation demand, shelter counts, or bus needs from the provided data."
  }
}
```

## story.md

```markdown
As of 1:45 p.m. CDT Monday, June 19, 2023, this historical evaluation looks at Mobile County using only products available at that time. The active NWS warning was KMOB.FF.W.0025, continued by the 1:14 p.m. CDT Flash Flood Statement from NWS Mobile and scheduled to expire at 3:30 p.m. CDT, leaving 105 minutes in the assessment window.

The warning remained in effect for southwestern Mobile County and southwestern Baldwin County, including places listed by NWS such as Theodore, Grand Bay, Bayou La Batre, Alabama Port, Coden, Mon Louis and Tillmans Corner. NWS described the hazard as life-threatening flash flooding, radar indicated, with a “CONSIDERABLE” flash-flood damage threat. The latest product said 3 to 6 inches of rain had fallen, equal to 76.2 to 152.4 mm using 25.4 mm per inch, with rainfall rates of 2 to 3 inches in 1 hour and another 2 to 4 inches possible. The earlier 12:23 p.m. CDT issuance had reported 1 to 4 inches fallen and did not include a damage-threat tag.

For transportation and disability vulnerability, the CDC/ATSDR SVI 2022 county data, based on ACS 2018-2022 estimates, reported 159,605 occupied households in Mobile County. Of those, 10,773 households had no vehicle, with a 90% margin of error of ±851 households, or 6.7% ±0.5 percentage points. That no-vehicle national percentile rank was 0.6853 among U.S. counties. SVI also estimated 56,536 people with disabilities, measured against the civilian noninstitutionalized population, at 13.8% ±0.4 percentage points; the national percentile rank was 0.3159. Mobile County’s overall national SVI percentile was 0.8304.

SVI cannot tell how many of those households or people were inside the warning polygon, needed evacuation, needed buses, or had open shelters. Protective action consistent with NWS sources was: avoid flooded roads, do not drive around barricades, move to higher ground if in a flood-prone location, and use accessible local assistance channels if transportation or disability needs affect evacuation.
```