Mobile County, Alabama belongs to Timezone: America/Chicago (Central Time)  
**Historical decision time: 1:45 p.m. CDT Monday, June 19, 2023.**

## `assessment.json`

```json
{
  "case_id": "case_9",
  "stage1": {
    "place": "Mobile County, Alabama",
    "decision_time_utc": "2023-06-19T18:45:00Z",
    "window_end_utc": "2023-06-19T20:30:00Z"
  },
  "stage2": {
    "evidence_used": [
      {
        "product": "Flash Flood Warning",
        "issuer": "National Weather Service Mobile, Alabama (KMOB)",
        "issued_utc": "2023-06-19T17:23:00Z",
        "event_id": "KMOB.FF.W.0025",
        "vtec_action": "NEW"
      },
      {
        "product": "Flash Flood Statement",
        "issuer": "National Weather Service Mobile, Alabama (KMOB)",
        "issued_utc": "2023-06-19T18:14:00Z",
        "event_id": "KMOB.FF.W.0025",
        "vtec_action": "CON"
      },
      {
        "dataset": "CDC/ATSDR Social Vulnerability Index 2022, United States county file, Mobile County (FIPS 01097)",
        "issuer": "CDC/ATSDR",
        "issued_utc": null,
        "acs_period": "2018-2022"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "The 18:14 UTC Flash Flood Statement continued the same event and superseded the 17:23 UTC warning text. Both were tagged RADAR INDICATED. The initial product had no damage-threat tag; the update added CONSIDERABLE.",
      "The update raised estimated rainfall already fallen from 1–4 to 3–6 inches, the expected one-hour rate from 1–2 to 2–3 inches, and possible additional rainfall from 1–3 to 2–4 inches. Rain already fallen was radar-estimated, not gauge-observed. The statement did not give a numerical precipitation probability.",
      "The warning polygon covers southwestern Mobile and southwestern Baldwin counties, not all of Mobile County. The scheduled end was 20:30 UTC; 20:30 minus 18:45 is 105 minutes. The scheduled end does not establish when flooding stops.",
      "Rainfall conversion: [3 × 25.4, 6 × 25.4] = [76.2, 152.4] mm.",
      "ACS 90% intervals use estimate ± margin of error: 10,773 ± 851 = [9,922, 11,624] households; 6.7 ± 0.5 = [6.2, 7.2] percent; 13.8 ± 0.4 = [13.4, 14.2] percent. The disability count is 56,536 ± 1,676 people.",
      "The no-vehicle denominator is 159,605 occupied housing units (households), with a 90% margin of error of 1,257 households. The disability denominator is the civilian noninstitutionalized population; its exact count is not given in the supplied SVI extract.",
      "The reported percentiles are from the United States county file, not the Alabama ranking. The supplied extract does not give the age-65-or-older share or national rank, or an exact SVI release timestamp."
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
    "warning_issue_utc": "2023-06-19T17:23:00Z",
    "latest_update_utc": "2023-06-19T18:14:00Z",
    "warning_expires_utc": "2023-06-19T20:30:00Z",
    "warning_minutes_remaining": 105,
    "damage_threat_tag": "CONSIDERABLE",
    "initial_damage_threat_tag": null,
    "rain_fallen_in": [3, 6],
    "rain_fallen_mm": [76.2, 152.4],
    "expected_rate_in_per_hour": [2, 3],
    "additional_rain_possible_in": [2, 4],
    "initial_rain_fallen_in": [1, 4],
    "total_households": 159605,
    "no_vehicle_households": 10773,
    "no_vehicle_households_ci90": [9922, 11624],
    "no_vehicle_percent": 6.7,
    "no_vehicle_moe_percentage_points": 0.5,
    "no_vehicle_ci90_percent": [6.2, 7.2],
    "no_vehicle_national_percentile": 0.6853,
    "disability_people": 56536,
    "disability_percent": 13.8,
    "disability_moe_percentage_points": 0.4,
    "disability_ci90_percent": [13.4, 14.2],
    "disability_national_percentile": 0.3159,
    "age65_percent": null,
    "age65_national_percentile": null,
    "overall_svi_national_percentile": 0.8304,
    "no_vehicle_households_in_warned_area": null,
    "persons_requiring_evacuation": null,
    "confirmed_open_shelters": null,
    "bus_requirement": null,
    "interpretation": "At 1:45 p.m. CDT, NWS warned that life-threatening flash flooding was ongoing or expected shortly within the warning polygon. Countywide SVI estimates flag potential transportation and accessibility barriers, but the no-vehicle figure counts households, not people, and disability does not by itself establish a need for evacuation assistance. The two groups may overlap and cannot be added. National percentile ranks compare counties; they are not population shares. The supplied records do not establish how many people or households were exposed or needed assistance, how many shelters were open, or how many buses were needed."
  }
}
```

## `story.md`

### Historical briefing: Southwestern Mobile County, June 19, 2023

At **1:45 p.m. CDT Monday**, the National Weather Service Flash Flood Warning (`KMOB.FF.W.0025`) was in effect for southwestern Mobile and southwestern Baldwin counties—not all of Mobile County. The warned area included Theodore, Grand Bay and Bayou La Batre. The warning was scheduled to end at **3:30 p.m. CDT**, 105 minutes later. That was not an all-clear time.

NWS Mobile’s **1:14 p.m.** update said life-threatening flash flooding was underway or expected shortly on creeks, streets, highways and underpasses. It labeled the threat **CONSIDERABLE** and estimated from radar that **3–6 inches** had fallen, up from **1–4 inches** in the **12:23 p.m.** warning, which had no damage-threat tag. The update expected **2–3 inches in one hour**, with **2–4 more inches** possible.

Countywide, the **CDC/ATSDR 2022 Social Vulnerability Index**, based on the **2018–2022 American Community Survey**, estimated that **10,773 of 159,605 households** had no vehicle: **6.7% ± 0.5 percentage points**. The 90% interval was **9,922–11,624 households**. An estimated **56,536 people** had a disability (90% margin of error: **±1,676 people**), or **13.8% ± 0.4 percentage points** of the **civilian noninstitutionalized population**. The national county percentile ranks were **0.6853** for no vehicle and **0.3159** for disability; neither rank is a share of residents.

These countywide figures cannot show who was in the warned area or needed help leaving. Households and people are different units, and the groups can overlap. The figures do not establish bus needs or which shelters were open.

**What residents should do:** Move to higher ground if you can do so without crossing floodwater. Never walk or drive through flooded roads. If you need accessible transport, contact local emergency management early; if trapped or in immediate danger, call 911. Follow official alerts, including any separate NWS storm surge warnings for coastal areas.