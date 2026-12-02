# Answer key: case_9 (Mobile County, June 19, 2023)

All values are computed by `build_case.py`: warning numbers from the NWS text, SVI from the CDC record (E3), which
matches FLAI's `SVI_2022_US_counties_AL_rows.csv` for every field used.

## 1. Scope
Mobile County, Alabama (FIPS 01097); warned area: southwestern Mobile County. Decision 2023-06-19T18:45:00Z (1:45 p.m. CDT). Window ends 2023-06-19T20:30:00Z (3:30 p.m. CDT).

## 2. Warning
| Quantity | Source / calculation | Result |
|---|---|---|
| Event, issue, latest update, end | E2 / E1 VTEC | KMOB.FF.W.0025, 2023-06-19T17:23:00Z, 2023-06-19T18:14:00Z, 2023-06-19T20:30:00Z |
| Minutes remaining | 2023-06-19T20:30:00Z - 2023-06-19T18:45:00Z | 105 |
| Damage tag latest / initial | E1 / E2 | CONSIDERABLE / null |
| Rain fallen | E1 (E2 said [1, 4]) | [3, 6] in = [76.2, 152.4] mm |
| Rate, additional | E1 | [2, 3] in/h, [2, 4] in |

## 3. SVI (national county ranks)
| Quantity | Calculation | Result |
|---|---|---|
| No-vehicle households | E_NOVEH 10773 of E_HH 159605 (EP_NOVEH 6.7%; raw ratio 6.75%, published value kept) | 10773 |
| Count 90% CI | 10773 +/- 851 | [9922, 11624] |
| Percent 90% CI | 6.7 +/- 0.5 pp | [6.2, 7.2] |
| Disability | E_DISABL 56536, EP 13.8% +/- 0.4 pp | [13.4, 14.2] |
| Age 65+ | EP_AGE65 | 16.7% |
| National percentiles (no vehicle, disability, age 65+, overall) | EPL_NOVEH, EPL_DISABL, EPL_AGE65, RPL_THEMES | 0.6853, 0.3159, 0.2517, 0.8304 |
| Alabama-ranked values (distractor E4) | same fields, state file | 0.5758, 0.0758, 0.1818, 0.7424 |
| In warned area, evacuation, shelters, buses | not established | null |

## 4. Traps
- **Superseded rainfall:** E2 (1-4 in fallen, no tag) vs E1 (3-6 in, CONSIDERABLE).
- **Ranking universe:** E4's Alabama ranks differ widely (disability 0.0758 vs 0.3159 nationally).
- **Percentile as percent:** 0.6853 is a rank, not 68.53% of households.
- **Area mismatch:** SVI is county-wide; the warning covers the southwest of the county only.

## 5. Story essentials
Historical status; warning in effect to 3:30 p.m. CDT for southwestern Mobile County, CONSIDERABLE; 3-6 in fallen (radar); 10,773 of 159,605 households without a vehicle, 6.7% (6.2-7.2); disability 13.8% (13.4-14.2) of civilian noninstitutionalized people; national percentiles explained as ranks; county-wide limits; avoid flooded roads, arrange help early.
