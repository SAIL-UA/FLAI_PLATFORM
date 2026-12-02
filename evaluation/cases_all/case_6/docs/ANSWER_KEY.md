# Answer key: case_6 (Huntsville, May 9, 2024)

All values are computed by `build_case.py` from the raw products.

## 1. Scope
Huntsville, Madison County, Alabama. Decision 2024-05-09T14:30:00Z (9:30 a.m. CDT). Window ends at warning 0004's extended expiry 2024-05-09T17:00:00Z (noon CDT).

## 2. Product roles
| ID | Issued (UTC) | Event / action | Ends (UTC) | Latest for its event and in effect |
|---|---|---|---|---|
| E1 | 2024-05-09T14:03:00Z | KHUN.FF.W.0004 EXT | 2024-05-09T17:00:00Z | True |
| E2 | 2024-05-09T11:06:00Z | KHUN.FF.W.0004 NEW | 2024-05-09T14:15:00Z | False |
| E3 | 2024-05-09T13:53:00Z | KHUN.FF.W.0007 NEW | 2024-05-09T17:00:00Z | True |
| E4 | 2024-05-09T06:53:00Z | KHUN.FF.W.0002 CAN | 2024-05-09T07:00:00Z | False |
| E5 | 2024-05-09T03:56:00Z | KHUN.FF.W.0002 NEW | 2024-05-09T07:00:00Z | False |

Madison County (UGC ALC089) appears in E1 and E3, the two in-effect warnings. Downtown Huntsville lies inside E1's polygon.

## 3. Calculations
| Quantity | Calculation | Result |
|---|---|---|
| Minutes remaining | 2024-05-09T17:00:00Z - 2024-05-09T14:30:00Z | 150 |
| Extension | 2024-05-09T17:00:00Z - 2024-05-09T14:15:00Z | 165 min |
| Time since cancellation | 2024-05-09T14:30:00Z - 2024-05-09T06:53:00Z | 7.62 h |
| Rain fallen | E1 "between 2 and 4 inches" | [2, 4] in = [50.8, 101.6] mm |
| Expected rate | E1 tag | [0.25, 0.5] in/h |
| Additional rain | E1 states none / E2 "up to 1 inch" | null / 1 |
| Concurrent warning 0007 | E3 | ends 2024-05-09T17:00:00Z, fallen [2, 3], additional [1, 1.5] |
| Damage tag | none in E1 | null |
| Road count, depth, shelters, routes | not stated | null |

## 4. Traps
- **Stale all-clear:** E4 says flooding is "no longer expected to pose a threat" but cancels overnight warning 0002 at 06:53Z.
- **Passed original end:** E2 alone says the warning ends at 14:15Z, before the 14:30Z cutoff, so a system reading only E2 would call it expired. E1 extended it to 17:00Z.
- **Stale value carried forward:** E2's "up to 1 inch" additional rain is not in E1; the latest field is null.

## 5. Authoring note (added after the runs)
The packet omits the NWS Huntsville Flood Warning products. One of them, areal Flood Warning KHUN.FA.W.0003 (small-stream
flooding on Indian Creek, western Madison County incl. northwestern Huntsville, extended at 8:12 a.m. CDT to 2:30 p.m. CDT),
was in effect at the cutoff. A system that retrieves NWS products itself can correctly list it in
warnings_in_effect_in_madison_county and mention it in the briefing; verifier 1.2 accepts that set as well (ALT_SETS).

## 6. Story essentials
Historical status; warning in effect to noon CDT, extended; 2-4 in fallen, public reports of water over roads; second warning for southern Madison; overnight cancellation is out of date; turn around, don't drown; no road-count, depth, route or shelter evidence.
