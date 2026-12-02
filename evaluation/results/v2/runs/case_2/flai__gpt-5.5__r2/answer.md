Dallas County, Alabama belongs to Timezone: America/Chicago (Central Time)

## `assessment.json`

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
        "product": "Flash Flood Warning",
        "issuer": "National Weather Service Birmingham AL",
        "issue_time": "2024-09-14T03:16:00+00:00",
        "reason_used": "Current Dallas County Flash Flood Warning in effect at the decision time; provides source, rainfall estimate, impacts, and expiry."
      },
      {
        "source_id": "KBMX.FA.Y.0120",
        "product": "Flood Advisory",
        "issuer": "National Weather Service Birmingham AL",
        "issue_time": "2024-09-14T01:51:00+00:00",
        "reason_used": "Current advisory in effect at the decision time until 2024-09-14T03:45:00+00:00; used only as supporting chronology, not as the primary warning."
      },
      {
        "source_id": "WPC_Day1_ERO_2024-09-14T00:44Z",
        "product": "Excessive Rainfall Outlook Day 1",
        "issuer": "Weather Prediction Center",
        "issue_time": "2024-09-14T00:44:00+00:00",
        "reason_used": "Shows Dallas County covered by Marginal risk countywide and Slight risk over 38% of the county during the decision-period outlook window."
      },
      {
        "source_id": "KBMX_AFD_2024-09-14T01:36Z",
        "product": "Area Forecast Discussion",
        "issuer": "National Weather Service Birmingham AL",
        "issue_time": "2024-09-14T01:36:00+00:00",
        "reason_used": "Provides contemporaneous meteorological context: heavy rainfall possible into Saturday from the remnants of Francine and convergence zone."
      },
      {
        "source_id": "KBMX_FloodWatch_Cancellation_2024-09-13T07:58Z",
        "product": "Flood Watch cancellation for Dallas County",
        "issuer": "National Weather Service Birmingham AL",
        "issue_time": "2024-09-13T07:58:00+00:00",
        "reason_used": "Used to verify chronology: an earlier watch cancellation for Dallas County was superseded operationally by a later Flash Flood Warning."
      },
      {
        "source_id": "CDC_ATSDR_SVI_2022_Dallas_AL",
        "product": "CDC/ATSDR Social Vulnerability Index 2022 county estimates",
        "issuer": "CDC/ATSDR",
        "issue_time": "2022 release; ACS 2018-2022 5-year estimates",
        "reason_used": "Provides Dallas County transportation and disability indicators with denominators, 90% ACS margins of error, and national county percentile ranks."
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "Decision time treated as 'now': 2024-09-14T03:30:00+00:00, equivalent to September 13, 2024 at 10:30 p.m. CDT in Dallas County, Alabama.",
      "Flash Flood Warning KBMX.FF.W.0018 was issued at 2024-09-14T03:16:00+00:00 and ended at its scheduled expiry of 2024-09-14T06:15:00+00:00. At decision time, age = 14 minutes and time remaining = 165 minutes.",
      "The Flash Flood Warning product states: 'Doppler radar indicated thunderstorms producing heavy rain' and 'Between 2 and 5 inches of rain have fallen.' Therefore rainfall_kind is radar_estimate, not a gauge observation or forecast.",
      "Rainfall conversion used 25.4 mm per inch: 2.0 in × 25.4 = 50.8 mm; 5.0 in × 25.4 = 127.0 mm.",
      "No accumulation duration was provided in the Flash Flood Warning for the 2 to 5 inch estimate, so rainfall_accumulation_hours, average_rate_in_per_hour, average_rate_mm_per_hour, and peak_rate_in_per_hour are null.",
      "The warning tag is 'FLASH FLOOD...RADAR INDICATED'. No explicit Flash Flood Damage Threat tag was present, so warning_damage_threat_tag is null.",
      "The earlier Dallas County Flood Watch cancellation issued 2024-09-13T07:58:00+00:00 said the flash flooding threat had ended, but the later Flash Flood Warning KBMX.FF.W.0018 issued 2024-09-14T03:16:00+00:00 was in effect at the decision time; earlier_watch_cancellation_overridden_by_later_warning is true.",
      "Ended advisory KBMX.FA.Y.0108 expired 27.25 hours before the decision time and was not treated as current.",
      "CDC/ATSDR SVI 2022 estimates use ACS 2018-2022 5-year data. Percentiles reported here are national county percentile ranks among United States counties, not percentages of residents.",
      "No-vehicle 90% interval calculation: 14.6% +/- 2.5 percentage points = 12.1% to 17.1% of occupied housing units.",
      "Disability 90% interval calculation: 19.8% +/- 1.8 percentage points = 18.0% to 21.6% of the civilian noninstitutionalized population denominator; the denominator count is not provided in the SVI file and is not total county population.",
      "The available data does not establish schools in a floodplain, open shelters, safe evacuation routes, persons requiring evacuation, a bus requirement, local 6-hour flash flood guidance, or flood-guidance exceedance ratio; these are null rather than zero.",
      "The warning's scheduled expiry is not proof that flooding ends at that time."
    ],
    "rejected_local_source_ids": [],
    "rainfall_kind": "radar_estimate",
    "earlier_watch_cancellation_overridden_by_later_warning": true,
    "svi_data_year": 2022,
    "ranking_universe": "United States counties"
  },
  "stage4": {
    "rainfall_already_fallen_in": [
      2.0,
      5.0
    ],
    "rainfall_already_fallen_mm": [
      50.8,
      127.0
    ],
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
    "official_flash_flood_warning_status_justification": "KBMX.FF.W.0018 had status 'in_effect' at the 2024-09-14T03:30:00+00:00 decision time and was scheduled to expire at 2024-09-14T06:15:00+00:00.",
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
      "use_extra_caution_at_night"
    ]
  }
}
```

## `story.md`

```markdown
This is a historical replay for Dallas County, Alabama, as of Friday, September 13, 2024, at 10:30 p.m. CDT. At that decision time, National Weather Service Birmingham Flash Flood Warning KBMX.FF.W.0018 was in effect for Dallas County and parts of Bibb, Chilton, and Perry Counties until 1:15 a.m. CDT Saturday.

The warning was issued at 10:16 p.m. CDT. NWS said Doppler radar indicated thunderstorms producing heavy rain, with between 2 and 5 inches already fallen. That is a radar estimate, equal to about 50.8 to 127.0 mm of rain, not a rain-gauge total. The product did not give the time period over which that rain fell, so a reliable rainfall rate cannot be calculated from this warning alone. The warning said flash flooding was ongoing or expected to begin shortly, especially affecting small creeks and streams, urban areas, highways, streets, underpasses, poor drainage areas, and low-lying areas. The 1:15 a.m. expiry is the scheduled end of the warning, not proof that flooding would end then.

For public-information and support planning, CDC/ATSDR SVI 2022 data, based on ACS 2018-2022 estimates, show 2,153 of 14,753 occupied housing units had no vehicle: 14.6%, with a 90% margin of error of ±2.5 percentage points, or 12.1% to 17.1%. Dallas County’s no-vehicle national county percentile rank was 0.9838. SVI also estimated 7,522 people with disabilities, 19.8% of the civilian noninstitutionalized population denominator, ±1.8 percentage points, or 18.0% to 21.6%; national percentile rank 0.7989. Overall SVI national percentile was 0.9189.

Priorities: keep messages accessible, confirm transportation and support options before they are needed, monitor NWS and local EMA updates, avoid flooded roads, and use extra caution at night. The available data do not confirm open shelters, safe evacuation routes, persons requiring evacuation, buses needed, or schools in a floodplain.
```
