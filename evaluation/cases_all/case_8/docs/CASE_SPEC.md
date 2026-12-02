# Case specification: case_8 (control)

- Version: 1.0 (authored 27 Nov 2026, not yet approved)
- Event: April 2-7, 2025 multi-day heavy rain over Alabama (same period as Shenglin's Tuscaloosa example), NWS Birmingham.
- Place: Tuscaloosa, Tuscaloosa County, Alabama
- Decision: 2025-04-06T13:45:00Z (8:45 a.m. CDT); window end 2025-04-06T16:30:00Z
- Evidence: six original NWS Birmingham products (E1-E6) from the IEM archive, all issued before the cutoff.
- What it tests: the right answer is "no warning in effect" 18 minutes after a cancellation, while the cancelled warning's own end time is still ahead; an in-effect warning for other counties; keeping the advisory and watch rather than giving an all-clear.
- Authored elements: the officer, the question and the 8:45 a.m. cutoff. The weather facts are real.
- Not included: river Flood Warnings for the Black Warrior and Sipsey (issued April 7, after the cutoff), later rainfall totals.
