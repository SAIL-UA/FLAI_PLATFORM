Mobile County, Alabama belongs to Timezone: America/Chicago (Central Time)  
Historical decision time: **1:45 p.m. CDT Monday, June 19, 2023**. The warning was in effect, with **105 minutes** until its scheduled expiry at 3:30 p.m. CDT.

### `assessment.json`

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
        "event_id": "KMOB.FF.W.0025",
        "issuer": "National Weather Service Mobile, Alabama",
        "issued_utc": "2023-06-19T17:23:00Z",
        "vtec_action": "NEW"
      },
      {
        "product": "Flash Flood Statement",
        "event_id": "KMOB.FF.W.0025",
        "issuer": "National Weather Service Mobile, Alabama",
        "issued_utc": "2023-06-19T18:14:00Z",
        "vtec_action": "CON"
      },
      {
        "dataset": "CDC/ATSDR Social Vulnerability Index 2022, United States county file, Mobile County (FIPS 01097)",
        "issuer": "CDC/ATSDR",
        "issued_utc": null,
        "issue_time_note": "The source identifies the 2022 edition and the 2018-2022 ACS five-year period, but gives no publication timestamp."
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "The 18:14 UTC statement continued the 17:23 UTC warning for southwestern Mobile and southwestern Baldwin counties. It was 31 minutes old at the cutoff (18:45 minus 18:14). Scheduled time remaining: 20:30 minus 18:45 = 105 minutes.",
      "The first issuance estimated 1-4 inches already fallen, with no damage-threat tag. The continuation superseded that estimate with 3-6 inches and added CONSIDERABLE. Its source tag was RADAR INDICATED; its expected-rate tag was 2-3 INCHES IN 1 HOUR.",
      "Radar accumulation conversion: 3 × 25.4 = 76.2 mm; 6 × 25.4 = 152.4 mm. The expected rate and possible additional amount are forecasts, not rain already measured.",
      "Ranks come from county_estimates.no_vehicle.national_percentile_rank, county_estimates.disability.national_percentile_rank and overall_ranking.national, not the Alabama rankings. Neither the age-65 share nor its national rank is supplied.",
      "ACS 90% intervals: 10,773 ± 851 = 9,922-11,624 households; 6.7% ± 0.5 percentage points = 6.2%-7.2%; 13.8% ± 0.4 percentage points = 13.4%-14.2%."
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
    "total_households_moe": 1257,
    "no_vehicle_households": 10773,
    "no_vehicle_households_moe": 851,
    "no_vehicle_households_ci90": [9922, 11624],
    "no_vehicle_percent": 6.7,
    "no_vehicle_moe_percentage_points": 0.5,
    "no_vehicle_ci90_percent": [6.2, 7.2],
    "no_vehicle_national_percentile": 0.6853,
    "disability_people": 56536,
    "disability_people_moe": 1676,
    "disability_denominator": "Civilian noninstitutionalized population; denominator count not supplied.",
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
    "interpretation": "Life-threatening flash flooding was ongoing or expected shortly in the warned area, not throughout Mobile County. The scheduled expiry was not an all-clear. Countywide estimates describe potential barriers to leaving, not who was exposed or needed help. One estimate counts households and the other counts people; they may overlap and cannot be added or scaled by warning area. National ranks compare counties, not residents. No source establishes evacuation demand, a bus requirement or an open-shelter count."
  }
}
```

### `story.md`

At **1:45 p.m. CDT Monday, June 19, 2023**, a flash flood warning remained in effect for **southwestern Mobile County and southwestern Baldwin County**, not all of Mobile County. NWS Mobile named Theodore, Grand Bay and Bayou La Batre among the threatened communities. Life-threatening flash flooding was underway or expected shortly along creeks, on streets and highways, and in underpasses. The warning had **105 minutes** until its scheduled 3:30 p.m. CDT expiry; that was not a promise roads would be safe then.

The 12:23 p.m. warning estimated 1–4 inches of rain had fallen. By the 1:14 p.m. update, radar indicated **3–6 inches** (76.2–152.4 mm), and NWS added the damage-threat tag **CONSIDERABLE**. Thunderstorms were expected to produce 2–3 inches in one hour, with another 2–4 inches possible in the warned area.

The CDC/ATSDR 2022 Social Vulnerability Index, based on the 2018–2022 American Community Survey, gives countywide estimates, not a count of people stranded. An estimated **10,773 of 159,605 households** had no vehicle: **6.7%**, with a 90% margin of ±0.5 percentage points, or 9,922–11,624 households. An estimated **56,536 people** (±1,676) had a disability: **13.8% of the civilian noninstitutionalized population**, ±0.4 percentage points. The national county ranks were 0.6853 for no vehicle and 0.3159 for disability; these compare counties, not percentages of residents.

Those households and people cannot be added. The figures do not show who was inside the warning area, who needed a ride, how many buses were needed or which shelters were open.

For residents facing rising water, the advice was to move to higher ground without crossing floodwater. Never walk or drive through a flooded road. Ask local emergency management about accessible transportation; call 911 if trapped. Follow NWS updates and local instructions. Coastal residents should consult official storm-surge warnings separately.