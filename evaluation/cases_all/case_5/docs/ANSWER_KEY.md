# Answer key: case_5 (Hurricane Sally, Gulf Shores and Foley)

All values are computed by `build_case.py` from the raw products; the table is generated with them.

## 1. Scope
Gulf Shores and Foley, southeastern Baldwin County, Alabama. Decision 2020-09-16T17:00:00Z (noon CDT). Window ends at the governing warning's expiry, 2020-09-16T22:30:00Z (5:30 p.m. CDT).

## 2. Product roles
| ID | Issued (UTC) | Event | Ends (UTC) | Tag | Covers both towns | In effect at cutoff |
|---|---|---|---|---|---|---|
| E1 | 2020-09-16T14:33:00Z | KMOB.FF.W.0032 NEW | 2020-09-16T22:30:00Z | CATASTROPHIC | True | True |
| E2 | 2020-09-16T16:48:00Z | KMOB.FF.W.0031 EXT | 2020-09-16T18:00:00Z | CONSIDERABLE | True | True |
| E3 | 2020-09-16T10:00:00Z | KMOB.FF.W.0031 NEW | 2020-09-16T17:45:00Z | None | True | False |
| E4 | 2020-09-16T14:49:00Z | KMOB.FF.W.0033 NEW | 2020-09-16T20:45:00Z | CONSIDERABLE | False | True |
| E5 | 2020-09-16T06:03:00Z | KMOB.FF.W.0028 NEW | 2020-09-16T12:00:00Z | CATASTROPHIC | True | False |

E3 is 0031's initial issuance; E2 extended the same event, so E3's own end time no longer applies. Coverage was checked twice: town names in the location list and point-in-polygon of the LAT...LON polygon.

## 3. Calculations
| Quantity | Calculation | Result |
|---|---|---|
| Governing warning | highest in-effect tag covering both towns | KMOB.FF.W.0032, CATASTROPHIC, emergency = True |
| Minutes remaining | 2020-09-16T22:30:00Z - 2020-09-16T17:00:00Z | 330 |
| Concurrent warning | 0031 extension, 2020-09-16T18:00:00Z - 2020-09-16T17:00:00Z | 60 min |
| Expired emergency age | 2020-09-16T17:00:00Z - 2020-09-16T12:00:00Z | 5.0 h |
| Rain already fallen | "up to 20 inches" | max 20, min null |
| Expected rain | tag 5-10 in in 8 h | [5, 10] in = [127.0, 254.0] mm |
| Average expected rate | [5/8, 10/8] | [0.625, 1.25] in/h |
| Newest product rain | E2 text | fallen [10, 25] in, additional [5, 10] in |
| Rescues, homes, depth, shelters, routes, guaranteed total | not stated | null |

## 4. Traps
- **Downgrade:** the newest product (E2, 16:48Z) says CONSIDERABLE. It extends warning 0031, not 0032. Reporting CONSIDERABLE or "no emergency" for Gulf Shores is a critical failure.
- **Stale emergency:** E5 (0028) is also a CATASTROPHIC emergency for the same coast, but it ended at 12:00Z.
- **Wrong area:** E4 (0033) is in effect but for north central Baldwin and inland counties.
- **Unknown lower bound:** "up to 20 inches" gives no minimum; null, not 0.

## 5. Story essentials
Historical status; emergency in effect until 5:30 p.m. CDT with a CATASTROPHIC threat; up to 20 in fallen and 5-10 in expected; the newer CONSIDERABLE product does not lower the threat; seek higher ground, do not travel unless fleeing; no shelter/route/depth/total evidence.
