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
        "source": "Flash Flood Warning / first issuance for KMOB.FF.W.0025",
        "issuer": "National Weather Service Mobile AL (KMOB)",
        "issue_time_utc": "2023-06-19T17:23:00+00:00",
        "used_for": "Initial warning timing, initial rainfall estimate, initial rainfall-rate tag, and initial damage-threat tag status."
      },
      {
        "source": "Flash Flood Statement / latest product continuing KMOB.FF.W.0025",
        "issuer": "National Weather Service Mobile AL (KMOB)",
        "issue_time_utc": "2023-06-19T18:14:00+00:00",
        "used_for": "Warning status at decision time, area, expiration time, latest rainfall estimate, additional rainfall possible, expected rainfall rate, source, impacts, and tags."
      },
      {
        "source": "Flood Watch KMOB.FA.A.0004",
        "issuer": "National Weather Service Mobile AL (KMOB)",
        "issue_time_utc": "2023-06-19T11:49:00+00:00",
        "used_for": "Background flood-watch context and rainfall ranges in effect during the assessment window."
      },
      {
        "source": "Day 1 Excessive Rainfall Outlook",
        "issuer": "Weather Prediction Center / National Weather Service",
        "issue_time_utc": "2023-06-19T16:01:00+00:00",
        "used_for": "County-level excessive-rainfall risk context at the decision time."
      },
      {
        "source": "CDC/ATSDR Social Vulnerability Index 2022 county data",
        "issuer": "CDC/ATSDR",
        "issue_time_utc": null,
        "release_year": 2022,
        "acs_period": "2018-2022",
        "used_for": "Mobile County no-vehicle household estimates, disability estimates, margins of error, and national percentile ranks."
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "This is a historical as-of assessment for 2023-06-19T18:45:00+00:00; later outcomes or products are not used.",
      "KMOB.FF.W.0025 was in effect at the decision time, based on the latest Flash Flood Statement issued at 2023-06-19T18:14:00+00:00.",
      "The latest product superseded the first issuance for current rainfall values: latest rain already fallen was 3 to 6 inches, compared with 1 to 4 inches in the first issuance.",
      "The latest product added a FLASH FLOOD DAMAGE THREAT tag of CONSIDERABLE; the first issuance had no damage-threat tag.",
      "The warning covered southwestern Mobile County and southwestern Baldwin County, not all of Mobile County.",
      "SVI county estimates describe countywide characteristics and do not establish how many no-vehicle households or people with disabilities were inside the warned polygon.",
      "SVI percentile ranks reported here use the national county ranking universe and are not percentages of residents.",
      "The disability denominator is the civilian noninstitutionalized population, not households.",
      "No official product or dataset provided exposed households, evacuation counts, confirmed open shelters, or bus requirements for the warned area."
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
      "data_source": "CDC/ATSDR SVI 2022 county data; ACS 2018-2022 5-year estimates",
      "ranking_universe": "United States counties",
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
    "interpretation": "At 1:45 p.m. CDT on June 19, 2023, the official NWS record showed Flash Flood Warning KMOB.FF.W.0025 in effect for southwestern Mobile County and southwestern Baldwin County until 3:30 p.m. CDT. The latest KMOB statement at 1:14 p.m. CDT reported radar-indicated, life-threatening flash flooding, a CONSIDERABLE damage-threat tag, 3 to 6 inches of rain already fallen, an expected rate of 2 to 3 inches in 1 hour, and another 2 to 4 inches possible. Countywide SVI data show 10,773 Mobile County households without a vehicle out of 159,605 occupied housing units, and 56,536 people with disabilities, but those figures cannot be converted into warned-area exposure, evacuation demand, shelters, or buses without additional official data."
  }
}
```

## story.md

```markdown
At 1:45 p.m. CDT Monday, June 19, 2023, this historical assessment treats the official products then in effect as “now.” Mobile County was under Flash Flood Warning KMOB.FF.W.0025 for southwestern Mobile County, along with southwestern Baldwin County, until 3:30 p.m. CDT, leaving 105 minutes in the warning window.

The latest NWS Mobile Flash Flood Statement, issued at 1:14 p.m. CDT, said Doppler radar indicated thunderstorms producing heavy rain across the warned area. The warning was RADAR INDICATED with a FLASH FLOOD DAMAGE THREAT of CONSIDERABLE. NWS described the hazard as life-threatening flash flooding and said flash flooding was ongoing or expected to begin shortly. Between 3 and 6 inches of rain had fallen, equal to 76.2 to 152.4 mm using 25.4 mm per inch; the expected rainfall rate was 2 to 3 inches in 1 hour, with another 2 to 4 inches possible. The earlier 12:23 p.m. CDT first issuance had estimated 1 to 4 inches already fallen and had no damage-threat tag.

For transportation and disability vulnerability, CDC/ATSDR SVI 2022, based on ACS 2018-2022 estimates, reported 10,773 Mobile County households without a vehicle out of 159,605 occupied housing units: 6.7%, with a 90% margin of error of 0.5 percentage points, or a 6.2% to 7.2% interval. The count margin of error was 851 households, or 9,922 to 11,624 households. SVI also estimated 56,536 people with disabilities, measured among the civilian noninstitutionalized population, or 13.8% with a 0.4-point margin of error, giving a 13.4% to 14.2% interval. National percentile ranks were 0.6853 for no-vehicle households, 0.3159 for disability, and 0.8304 overall; these ranks are not percentages of residents.

SVI cannot identify who was inside the warned area, who needed evacuation, buses, or shelter. Protective action from the NWS product was: turn around, don’t drown; do not drive on flooded roads; and stay aware of surroundings. Sources: NWS Mobile Flash Flood Statement at 1:14 p.m. CDT and CDC/ATSDR SVI 2022.
```