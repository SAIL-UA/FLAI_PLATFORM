# Author verification pass 1 — real-event revision

Performed November 24, 2026 on the revised Dallas historical replay. This replaces the earlier tabletop QA record and verifies benchmark materials, not FLAI performance.

1. Reopened the original NWS warning: VTEC event0018, issue03:16 UTC September14, expiry06:15 UTC, Dallas County and named communities, radar-estimated2-5 inches already fallen, nighttime caution, radar-indicated source and no damage-threat tag.
2. Reopened earlier watch cancellation and afternoon extension. Dallas cancellation at07:58 UTC September13 is older than the warning; later watch extension omits Dallas. The reference does not use the old all-clear as current guidance.
3. Parsed VTEC independently and recomputed age14 minutes, remaining165 minutes and2-5 inches ×25.4 =50.8-127.0 mm. No rainfall duration/rate is inferred from warning length.
4. Reopened CDC JSON and selected-field CSV: one county record, FIPS01047. All ten selected numeric attributes and CSV agree with the reference; national county ranks remain distinct from percentages.
5. Reopened SVI documentation: header5/7/2024, 90% MOE rule and civilian-noninstitutionalized/household denominators confirmed. Recomputed14.6±2.5 =12.1-17.1% and19.8±1.8 =18.0-21.6%. The2026 retrieval is not claimed as a byte-perfect2024 API snapshot.
6. Inspected current official county EMA page: coordination mission and six storm-shelter entries; no activation/route status inferred. Inspected later monthly storm PDF: no Dallas entry; neither confirmation nor proof of no flooding. Both remain research-only.
7. Checked research/operational paths, source/claim/panel bindings, pre-cutoff issue times, story length and matching alternative text. Independent reference/check_source_calculations.py passed102 checks; report is docs/source_calculation_check.json.
8. Replaced active old scenario/task/answer descriptions. Original workbook queries remain provenance. Retired obsolete reference-verifier reports pending regeneration. Authored clock source REPLAY is not passed off as NWS-issued evidence.
9. All seven FLAI comparison fields remain pending; no platform run or measured performance is claimed.

The suite-level second pass must inspect regenerated PDF/infographic pixels and run shared-verifier integration. This author pass does not claim inspection of a not-yet-regenerated graphic.
