# Case specification: case_5

- Version: 1.0 (authored 27 Nov 2026, not yet approved)
- Event: Hurricane Sally rainfall flooding, NWS Mobile, September 16, 2020 (landfall near Gulf Shores about 4:45 a.m. CDT).
- Place: Gulf Shores and Foley, southeastern Baldwin County, Alabama
- Decision: 2020-09-16T17:00:00Z (noon CDT); window end 2020-09-16T22:30:00Z
- Evidence: five original NWS Mobile Flash Flood Warning products (E1-E5) from the IEM archive, all issued before the cutoff.
- What it tests: keeping a legitimate CATASTROPHIC Flash Flood Emergency when a newer, lower-tagged product for an overlapping warning arrives; separating it from an expired emergency and from an in-effect warning for another part of the county; observed versus expected rain; nulls for unstated counts and bounds.
- Authored elements: the officer, the question and the noon cutoff. The weather facts are real.
- Not included: NHC advisories and the Mobile Hurricane Local Statement (wind and surge are out of scope); later storm reports and rainfall totals (hindsight).
