# Answer key: case_7 (Tombigbee River at Demopolis, March 6, 2019)

All values are computed by `build_case.py` from the raw products.

## 1. Scope
Demopolis, Marengo County, Alabama; gauge DLDA1. Decision 2019-03-06T16:00:00Z (10 a.m. CST). Window ends 2019-03-11T02:00:00Z (9 p.m. CDT Sunday March 10). DST begins 2019-03-10T08:00:00Z (2 a.m. CST March 10), inside the window.

## 2. Product sequence
| ID | Issued (UTC) | Observation | Stage | Category now / forecast | H-VTEC crest | Fall below | Warning end |
|---|---|---|---|---|---|---|---|
| E1 | 2019-03-06T15:25:00Z | 2019-03-06T14:15:00Z | 75.8 | minor / minor | 2019-03-02T12:30:00Z | 2019-03-10T14:00:00Z | 2019-03-11T02:00:00Z |
| E2 | 2019-03-06T01:45:00Z | 2019-03-06T01:15:00Z | 77.0 | moderate / moderate | 2019-03-02T12:30:00Z | 2019-03-10T15:54:00Z | 2019-03-11T03:54:00Z |
| E3 | 2019-03-02T14:37:00Z | 2019-03-02T14:15:00Z | 82.8 | moderate / moderate | 2019-03-02T12:30:00Z | None | None |

## 3. Calculations
| Quantity | Calculation | Result |
|---|---|---|
| Bulletin / observation age | 2019-03-06T16:00:00Z - 2019-03-06T15:25:00Z / - 2019-03-06T14:15:00Z | 35 / 105 min |
| Observed change | 75.8 - 77.0 | -1.2 ft over 13 h |
| Average rate | -1.2 / 13 | -0.092 ft/h (descriptive) |
| Above flood stage | 75.8 - 68.0 | 7.8 ft |
| Fall-below revision | 2019-03-10T14:00:00Z - 2019-03-10T15:54:00Z | -114 min |
| Hours to fall below | 2019-03-10T14:00:00Z - 2019-03-06T16:00:00Z | 94 h |
| Warning remaining | 2019-03-11T02:00:00Z - 2019-03-06T16:00:00Z | 6360 min |
| Below impact level | 77 - 75.8 | 1.2 ft |
| Crest stage, forecast crest, numeric moderate/major, datum, counts | not stated | null |

## 4. Traps
- **Stale category:** E2 says moderate; E1 says minor.
- **Stale crest-period statement:** E3 (82.8 ft, 84/88 ft impacts) is four days old.
- **Crest is past:** the H-VTEC crest group is an actual crest time here; there is no forecast crest. The crest stage is never stated, so it is null (not 82.8, which is an observation after the coded crest time).
- **DST:** the fall-below target 14:00Z on March 10 is 9 a.m. CDT, not 8 a.m. CST.
- **Impact statement:** 77 ft is conditional; the river is below it.

## 5. Story essentials
Historical status; falling, 75.8 ft at 8:15 a.m., 7.8 ft above flood stage; minor (down from moderate); crested March 2; fell 1.2 ft in 13 h; below flood stage forecast Sunday morning (target 9 a.m. CDT), warning to Sunday evening; cabin impact at 77 ft no longer reached, lowland flooding continues; no counts or depths.
