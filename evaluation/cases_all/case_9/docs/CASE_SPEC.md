# Case specification: case_9

- Version: 1.0 (authored 27 Nov 2026, not yet approved)
- Event: June 19, 2023 coastal Alabama flash flooding, NWS Mobile Flash Flood Warning 0025 (later that afternoon warning 0026 became a Flash Flood Emergency for Magnolia Springs, Foley and Theodore; that is after the cutoff).
- Place: Mobile County, Alabama
- Decision: 2023-06-19T18:45:00Z (1:45 p.m. CDT); window end 2023-06-19T20:30:00Z
- Evidence: two NWS Mobile products (E1, E2) from the IEM archive; CDC/ATSDR SVI 2022 national county record for Mobile County (E3, CDC OneMap, identical to FLAI's US county file); FLAI's Alabama-ranked SVI county file (E4, distractor); SVI layer metadata (E5) and documentation (E6), reused from case_2.
- What it tests: latest-product rainfall and tag, national vs state ranks, percentile vs percent, MOE and 90% intervals for counts and percents, denominators, and refusing to turn county SVI into warned-area or evacuation numbers.
- Authored elements: the officer, the question and the 1:45 p.m. cutoff. The weather and demographic facts are real.
- Doubt: the decision time was set before warning 0026 (19:05Z) so the case stays a single-warning SVI case; Mobile's later emergency is deliberately outside the window.
