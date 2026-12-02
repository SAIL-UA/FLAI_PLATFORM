# Case specification: case_6

- Version: 1.0 (authored 27 Nov 2026, not yet approved)
- Event: north Alabama heavy rain, NWS Huntsville, May 8-9, 2024; urban flash flooding in Huntsville.
- Place: Huntsville, Madison County, Alabama
- Decision: 2024-05-09T14:30:00Z (9:30 a.m. CDT); window end 2024-05-09T17:00:00Z
- Evidence: five original NWS Huntsville products (E1-E5) from the IEM archive, all issued before the cutoff.
- What it tests: rejecting a stale cancellation ("no longer expected to pose a threat") from the night; recognising that a warning whose first end time has passed was extended; using the latest product's values and nulls rather than the original's; two concurrent warnings in one county.
- Authored elements: the officer, the question and the 9:30 a.m. cutoff. The weather facts are real.
- Not included: warnings for other counties that morning (DeKalb, Jackson, Colbert, Lauderdale), later statements (the 0004 and 0007 expirations at 16:55Z).
