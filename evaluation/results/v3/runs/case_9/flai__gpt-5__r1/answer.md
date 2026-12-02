Mobile County, Alabama belongs to Timezone: America/Chicago (Central Time)

assessment.json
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
        "type": "Flash Flood Statement (latest for event KMOB.FF.W.0025)",
        "issuer": "NWS Mobile, AL (KMOB)",
        "issue_time_utc": "2023-06-19T18:14:00Z"
      },
      {
        "type": "Flash Flood Warning (first issuance for event KMOB.FF.W.0025)",
        "issuer": "NWS Mobile, AL (KMOB)",
        "issue_time_utc": "2023-06-19T17:23:00Z"
      },
      {
        "type": "Flood Watch (FFAMOB)",
        "issuer": "NWS Mobile, AL (KMOB)",
        "issue_time_utc": "2023-06-19T11:49:00Z"
      },
      {
        "type": "Excessive Rainfall Outlook Day 1",
        "issuer": "NWS Weather Prediction Center",
        "issue_time_utc": "2023-06-19T16:01:00Z"
      },
      {
        "type": "CDC/ATSDR SVI 2022 county estimates (ACS 2018-2022)",
        "issuer": "CDC/ATSDR",
        "issue_time_utc": null
      }
    ]
  },
  "stage3": {
    "verification_notes": [
      "Used latest Flash Flood Statement at 18:14Z for rainfall and tags; first issuance at 17:23Z for initial values.",
      "Minutes remaining computed from decision time (18:45Z) to scheduled expiry (20:30Z).",
      "Flood Watch issued 11:49Z cites additional 2-4 inches possible.",
      "SVI 2022 uses ACS 2018-2022; national percentile ranks reported; counts/percents are countywide.",
      "Warning polygon covers southwest Mobile County; not the whole county."
    ],
    "rainfall_kind": "radar_estimate",
    "svi_data_year": "2022",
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
    "rain_fallen_in": [3.0, 6.0],
    "rain_fallen_mm": [76.2, 152.4],
    "expected_rate_in_per_hour": [2.0, 3.0],
    "additional_rain_possible_in": [2.0, 4.0],
    "initial_rain_fallen_in": [1.0, 4.0],
    "SVI": {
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
      "overall_svi_national_percentile": 0.8304
    },
    "no_vehicle_households_in_warned_area": null,
    "persons_requiring_evacuation": null,
    "confirmed_open_shelters": null,
    "bus_requirement": null,
    "interpretation": "As of 1:45 PM CDT, a Flash Flood Warning with CONSIDERABLE damage threat remains in effect for southwest Mobile County until 3:30 PM CDT. Radar indicates 3–6 inches have already fallen with an additional 2–4 inches possible at 2–3 in/hr rates. Flash flooding is ongoing or imminent in places like Tillmans Corner, Theodore, Grand Bay, Bayou La Batre, Alabama Port, Coden, and Mon Louis. The warning does not cover the whole county. Countywide social vulnerability indicators show 10,773 households lack a vehicle (6.7% ±0.5 percentage points; 90% CI: 6.2–7.2%) and an estimated 56,536 people have a disability (13.8% ±0.4 percentage points; 90% CI: 13.4–14.2%). These are county totals and do not establish how many are inside the warned polygon or need evacuation; households (units) and people are different denominators and must not be added."
  }
}

story.md
Situation Overview (as of 1:45 PM CDT Mon, Jun 19, 2023)
A Flash Flood Warning remains in effect for southwest Mobile County until 3:30 PM CDT, covering roughly the next 1 hour 45 minutes from this briefing.

What the Data Shows
- Warning status: In effect for southwestern Mobile County (event KMOB.FF.W.0025). Latest update at 1:14 PM CDT reports flash flooding ongoing or imminent. Notable locations: Tillmans Corner, Theodore, Grand Bay, Bayou La Batre, Alabama Port, Coden, Mon Louis, Bayleys Corner.
- Rainfall and rate: Radar indicates 3–6 inches have already fallen; additional 2–4 inches are possible with expected rates of 2–3 inches in 1 hour (Flash Flood Statement, 1:14 PM CDT). The initial 12:23 PM CDT issuance cited 1–4 inches fallen and 1–3 inches more possible—conditions have intensified.
- Flood Watch: A Flood Watch remains in effect through this evening, calling for additional rounds of heavy rain with 2–4 inches possible (NWS Mobile, 6:49 AM CDT).
- Risk backdrop: Today’s Excessive Rainfall Outlook places most of Mobile County in a Slight risk (about 82% of the county), with the remainder in Marginal risk.

Who may struggle to evacuate
- Households without a vehicle (countywide): 10,773 of 159,605 occupied housing units (6.7% with a 90% margin of error ±0.5 percentage points; 90% CI: 6.2–7.2%). National percentile rank: 0.6853 among U.S. counties (CDC/ATSDR SVI 2022; ACS 2018–2022).
- People with a disability (countywide): 56,536 of the civilian noninstitutionalized population, 13.8% (±0.4 percentage points; 90% CI: 13.4–14.2%). National percentile rank: 0.3159.
What SVI cannot tell: These are county-level indicators only—they do not say how many are inside the warned polygon, currently flooded, or need evacuation. Do not add household counts to people counts.

Protective Actions
- Turn Around, Don’t Drown: Never drive through flooded roads. Move to higher ground immediately. Expect rapid rises in creeks, streets, and underpasses.
- Check on neighbors who may lack transportation or have disabilities; coordinate accessible transport per local plans.

Sources: NWS Mobile Flash Flood Warning KMOB.FF.W.0025 (1:14 PM CDT update; in effect until 3:30 PM CDT), Flood Watch (6:49 AM CDT), NWS WPC Excessive Rainfall Outlook (10:01 AM CDT), CDC/ATSDR SVI 2022 (ACS 2018–2022).