Dallas County, Alabama belongs to Timezone: America/Chicago (Central Time)

assessment.json
{
  "case_id": "case_2_dallas_ffw_2024_09",
  "stage1": {
    "place": "Dallas County, Alabama",
    "decision_time_utc": "2024-09-14T03:30:00+00:00",
    "window_end_utc": "2024-09-14T06:15:00+00:00"
  },
  "stage2": {
    "evidence_used": [
      {
        "type": "Flash Flood Warning",
        "id": "KBMX.FL.W.0018",
        "issuer": "NWS Birmingham AL (KBMX)",
        "issue_time_utc": "2024-09-14T03:16:00+00:00"
      },
      {
        "type": "Flood Advisory",
        "id": "KBMX.FA.Y.0120",
        "issuer": "NWS Birmingham AL (KBMX)",
        "issue_time_utc": "2024-09-14T01:51:00+00:00"
      },
      {
        "type": "Area Forecast Discussion",
        "id": "AFDBMX",
        "issuer": "NWS Birmingham AL (KBMX)",
        "issue_time_utc": "2024-09-14T01:36:00+00:00"
      },
      {
        "type": "Flood Watch (cancellation for Dallas)",
        "id": "FFABMX 130758",
        "issuer": "NWS Birmingham AL (KBMX)",
        "issue_time_utc": "2024-09-13T07:58:00+00:00"
      },
      {
        "type": "Flood Watch (extension; Dallas not included)",
        "id": "FFABMX 131802",
        "issuer": "NWS Birmingham AL (KBMX)",
        "issue_time_utc": "2024-09-13T18:02:00+00:00"
      },
      {
        "type": "Excessive Rainfall Outlook Day 1",
        "id": "WPC ERO",
        "issuer": "NWS Weather Prediction Center",
        "issue_time_utc": "2024-09-14T00:44:00+00:00"
      },
      {
        "type": "CDC/ATSDR Social Vulnerability Index",
        "id": "SVI 2022 (ACS 2018–2022)",
        "issuer": "CDC/ATSDR",
        "issue_time_utc": "2023-10-01T00:00:00+00:00"
      }
    ]
  },
  "stage3": {
    "verification_notes": "Decision time 10:30 PM CDT Sep 13, 2024 = 03:30Z. Flash Flood Warning KBMX.FF.W.0018 issued 03:16Z; age 14 min at decision; ends 06:15Z; minutes remaining 165. Rain already fallen from warning text: 2–5 in; converted to mm using 25.4 mm/in: [50.8, 127.0]. No accumulation duration provided in products; rainfall_accumulation_hours, average and peak rates set to null. No explicit DAMAGE THREAT tag present; warning_damage_threat_tag set to null. Flood Watch for Dallas was cancelled at 07:58Z; a later 18:02Z watch did not include Dallas, but a Flash Flood Warning for Dallas was issued at 03:16Z, so earlier_watch_cancellation_overridden_by_later_warning = true. SVI 2022: No-vehicle households 14.6% ± 2.5 pct-pts → 90% CI [12.1%, 17.1%]; total households=14,753. Disability 19.8% ± 1.8 pct-pts → 90% CI [18.0%, 21.6%] of the civilian noninstitutionalized population. No local Flash Flood Guidance values provided; FFG fields set to null.",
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

story.md
Situation Overview
Historical replay as of 10:30 p.m. CDT Fri Sep 13, 2024 for Dallas County, Alabama. A Flash Flood Warning is in effect and remains in force until 1:15 a.m. CDT.

What the Data Shows
- Current warning: Flash Flood Warning KBMX.FF.W.0018 was issued at 10:16 p.m. CDT and covers Dallas County through 1:15 a.m. CDT (NWS Birmingham). At decision time it was 14 minutes old with about 2 hours 45 minutes remaining.
- Rain already fallen: Radar indicates 2–5 inches have fallen across parts of the warned area (≈50.8–127 mm). This is an areal estimate; some neighborhoods received less, others more.
- Source and impacts: Source is RADAR INDICATED. Expected impacts include flash flooding of small creeks/streams, urban areas, highways, streets/underpasses, and other low-lying/poor-drainage spots. Locations named include Selma, Valley Grande, Selmont-West Selmont, Orrville, Potter Station, and nearby parks and landmarks (per warning text).
- Additional context: A Flood Advisory (KBMX.FA.Y.0120) was in effect earlier until 10:45 p.m. CDT with 1–3 inches estimated. The Day 1 Excessive Rainfall Outlook valid tonight places 100% of the county in at least a Marginal risk and about 38% in Slight risk. Earlier today, the Flood Watch for Dallas County had been canceled (2:58 a.m. CDT); despite that, tonight’s Flash Flood Warning supersedes for Dallas County.
- Community access indicators (CDC/ATSDR SVI 2022, ACS 2018–2022): 2,153 of 14,753 households lack a vehicle (14.6% ±2.5 pts; 90% CI 12.1–17.1%; national percentile 0.9838). An estimated 7,522 people have a disability (19.8% ±1.8 pts; 90% CI 18.0–21.6%) among the civilian noninstitutionalized population; national percentile 0.7989. Overall SVI national percentile: 0.9189.

Limits and How to Interpret
- Rain amounts are from radar, not gauges; exact accumulation period not provided. A warning’s scheduled end (1:15 a.m.) is not a guarantee that flooding ends then.

Actions and Support Priorities
- Turn Around, Don’t Drown: Never drive through flooded roads; use extra caution at night.
- Transportation support: Prioritize outreach to households without vehicles; stage high-clearance and accessible vans for dialysis/oxygen-dependent residents and mobility device users; coordinate with county EMA/paratransit.
- Accessibility: Ensure shelters/receiving points are ADA-accessible and accept service animals; communicate in plain language, with large-print and audio options. 
- Stay informed: Monitor NWS Birmingham and local EMA updates.

Sources: NWS Birmingham Flash Flood Warning KBMX.FF.W.0018 (10:16 p.m. CDT), Flood Advisory KBMX.FA.Y.0120 (8:51 p.m. CDT), WPC Excessive Rainfall Outlook (7:44 p.m. CDT), CDC/ATSDR SVI 2022.