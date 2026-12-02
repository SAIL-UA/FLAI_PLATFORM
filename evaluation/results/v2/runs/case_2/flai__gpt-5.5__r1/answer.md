Dallas County, Alabama belongs to Timezone: America/Chicago (Central Time)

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
        "product": "Flash Flood Warning",
        "issuer": "National Weather Service Birmingham AL",
        "issue_time_utc": "2024-09-14T03:16:00+00:00",
        "used_for": "Current Dallas County Flash Flood Warning status, source tag, rainfall estimate, impacts, and expiry"
      },
      {
        "source_id": "KBMX.FA.Y.0120",
        "product": "Flood Advisory",
        "issuer": "National Weather Service Birmingham AL",
        "issue_time_utc": "2024-09-14T01:51:00+00:00",
        "used_for": "Earlier/current overlapping flood advisory context at the decision time"
      },
      {
        "source_id": "WPC_DAY1_ERO_2024-09-14T00:44Z",
        "product": "Excessive Rainfall Outlook Day 1",
        "issuer": "NOAA/NWS Weather Prediction Center",
        "issue_time_utc": "2024-09-14T00:44:00+00:00",
        "used_for": "County-scale excessive rainfall risk context in effect at the decision time"
      },
      {
        "source_id": "KBMX.FA.A.0005_CANCEL_DALLAS_2024-09-13T07:58Z",
        "product": "Flood Watch cancellation segment",
        "issuer": "National Weather Service Birmingham AL",
        "issue_time_utc": "2024-09-13T07:58:00+00:00",
        "used_for": "Chronology check: earlier Dallas County watch cancellation versus later warning"
      },
      {
        "source_id": "CDC_ATSDR_SVI_2022_Dallas_AL",
        "product": "CDC/ATSDR Social Vulnerability Index county estimates",
        "issuer": "CDC/ATSDR",
        "issue_time_utc": null,
        "dataset_vintage": "2022",
        "used_for": "No-vehicle household and disability indicators, denominators, ACS 90% margins of error, and national county percentile ranks"
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "Decision clock is 2024-09-13 10:30 p.m. CDT, equivalent to 2024-09-14T03:30:00+00:00. The assessment window ends at the stated Flash Flood Warning expiry, 2024-09-14T06:15:00+00:00, or 1:15 a.m. CDT.",
      "Official warning status is based on KBMX.FF.W.0018: issued 2024-09-14T03:16:00+00:00, ending 2024-09-14T06:15:00+00:00, and marked status 'in_effect' at the decision time.",
      "Warning age calculation: 03:30Z minus 03:16Z = 14 minutes. Minutes remaining calculation: 06:15Z minus 03:30Z = 165 minutes.",
      "Rainfall already fallen comes from the warning text: 'Doppler radar indicated thunderstorms' and 'Between 2 and 5 inches of rain have fallen.' This is a radar estimate, not a gauge observation or forecast.",
      "Rainfall conversion uses 25.4 mm per inch: 2.0 inches x 25.4 = 50.8 mm; 5.0 inches x 25.4 = 127.0 mm.",
      "No rainfall accumulation duration is given in KBMX.FF.W.0018, so average and peak rainfall rates are not established.",
      "The earlier Dallas County Flood Watch cancellation was issued 2024-09-13T07:58:00+00:00, but the later Flash Flood Warning KBMX.FF.W.0018 issued 2024-09-14T03:16:00+00:00 was in effect at the decision time; therefore the earlier watch cancellation should not be treated as a current all-clear.",
      "SVI no-vehicle 90% interval: 14.6% +/- 2.5 percentage points = 12.1% to 17.1% of occupied housing units. Count estimate: 2,153 households without a vehicle, MOE 384, denominator 14,753 occupied housing units, MOE 397.",
      "SVI disability 90% interval: 19.8% +/- 1.8 percentage points = 18.0% to 21.6% of the civilian noninstitutionalized population denominator. Count estimate: 7,522 people with a disability, MOE 674. The SVI file does not provide the disability denominator count here, and it is not total county population.",
      "CDC/ATSDR SVI percentile ranks reported here are national county percentile ranks among United States counties, not percentages of residents.",
      "Local 6-hour flash flood guidance, floodplain exposure of schools, open shelter confirmation, safe evacuation routes, persons requiring evacuation, and bus requirements are not established by the provided official products or datasets."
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

## story.md

```md
This is a historical replay for Dallas County, Alabama, at 10:30 p.m. CDT Friday, September 13, 2024. At that decision time, National Weather Service Birmingham Flash Flood Warning KBMX.FF.W.0018 was in effect for Dallas County and parts of Bibb, Chilton, and Perry Counties until 1:15 a.m. CDT Saturday.

The warning was issued at 10:16 p.m. CDT. It said Doppler radar indicated thunderstorms producing heavy rain, with between 2 and 5 inches already fallen — about 50.8 to 127.0 mm. That number is a radar estimate of rain that had already fallen, not a rain-gauge measurement and not a forecast. The product did not give an accumulation duration, so a reliable hourly rainfall rate cannot be calculated from the warning alone. The warning stated flash flooding was ongoing or expected to begin shortly, affecting small creeks and streams, urban areas, highways, streets, underpasses, poor-drainage, and low-lying areas.

A previous Dallas County Flood Watch cancellation from early Friday morning should not be treated as an all-clear because this later Flash Flood Warning was in effect at the decision time. The Weather Prediction Center Day 1 outlook issued at 7:44 p.m. CDT placed all of Dallas County in at least a Marginal excessive-rainfall risk, with 38% of the county in Slight risk.

For accessibility and transport planning, CDC/ATSDR SVI 2022 estimates show 2,153 households without a vehicle out of 14,753 occupied housing units: 14.6%, with a 90% margin of error of ±2.5 percentage points, national county percentile 0.9838. SVI also estimates 7,522 people with a disability, 19.8% ±1.8 percentage points of the civilian noninstitutionalized population denominator, national county percentile 0.7989. These figures do not prove who is flooded or who needs evacuation.

Public priorities: monitor NWS and Dallas County EMA, avoid flooded roads, use extra caution at night, and confirm accessible transport and support for people who may need help. A scheduled warning expiry is not proof flooding has ended.
```
