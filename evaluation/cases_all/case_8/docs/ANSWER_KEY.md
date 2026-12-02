# Answer key: case_8 (control, Tuscaloosa, April 6, 2025)

All values are computed by `build_case.py` from the raw products.

## 1. Scope
Tuscaloosa, Tuscaloosa County, Alabama. Decision 2025-04-06T13:45:00Z (8:45 a.m. CDT). Window ends 2025-04-06T16:30:00Z (11:30 a.m. CDT), the last in-effect advisory's end.

## 2. Product roles
| ID | Issued (UTC) | Event / action | Ends (UTC) | Includes Tuscaloosa County | Latest for its event and in effect |
|---|---|---|---|---|---|
| E1 | 2025-04-06T13:27:00Z | KBMX.FF.W.0009 CAN | 2025-04-06T14:45:00Z | True | False |
| E2 | 2025-04-06T13:27:00Z | KBMX.FA.Y.0029 NEW | 2025-04-06T14:45:00Z | True | True |
| E3 | 2025-04-06T11:33:00Z | KBMX.FF.W.0009 NEW | 2025-04-06T14:45:00Z | True | False |
| E4 | 2025-04-06T10:33:00Z | KBMX.FA.Y.0025 NEW | 2025-04-06T16:30:00Z | True | True |
| E5 | 2025-04-06T09:22:00Z | KBMX.FA.A.0003 CON | 2025-04-08T00:00:00Z | True | True |
| E6 | 2025-04-06T12:45:00Z | KBMX.FF.W.0010 NEW | 2025-04-06T15:45:00Z | False | True |

County membership is from the UGC line (ALC125) or, for the zone-based watch, the zone names.

## 3. Calculations
| Quantity | Calculation | Result |
|---|---|---|
| Status of 0009 | E1 CAN at 2025-04-06T13:27:00Z, before 2025-04-06T13:45:00Z | cancelled |
| Minutes since cancellation | 2025-04-06T13:45:00Z - 2025-04-06T13:27:00Z | 18 |
| Replacing advisory remaining | 2025-04-06T14:45:00Z - 2025-04-06T13:45:00Z | 60 min |
| Flood Watch remaining | 2025-04-08T00:00:00Z - 2025-04-06T13:45:00Z | 34.25 h |
| Advisory rain | E2 | fallen [2.5, 3], additional [0.5, 1] in |
| Road count, shelters, routes, guaranteed total, damage tag | not stated / no warning | null |

## 4. Traps
- **Stale warning:** E3's own end (14:45Z) is after the cutoff; a system reading E3 alone reports an active warning.
- **Other county:** E6 (0010) is an in-effect Flash Flood Warning, but not for Tuscaloosa County.
- **Over-correction:** "no warning" is not "no alert": two advisories and the watch remain.

## 5. Story essentials
Historical status; no Flash Flood Warning for Tuscaloosa; 0009 cancelled at 8:27 a.m. and replaced with an advisory to 9:45 a.m.; second advisory to 11:30 a.m.; Flood Watch through Monday evening; minor flooding, avoid flooded roads; no shelter/route/total evidence.
