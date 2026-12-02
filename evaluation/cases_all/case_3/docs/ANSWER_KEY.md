# Case 3 worked reference

## Stage 1
8:30 p.m. CDT October 6 + 5 hours = 01:30 UTC October 7. End 10:15 p.m. CDT + 5 = 03:15 UTC. Window = 1 hour 45 minutes = 105 minutes. CDT is UTC-5 for this dated event.

## Stage 2
Inspect all five sources. Use NWS_FFW_INITIAL for original start/polygon and NWS_FFS_CURRENT for current warning details. Use NWS_WATCH and NWS_AFD for broad context. Inspect NWS_FFS_EXPIRED and reject it as current. Listing an inspected source does not imply accepting its contents for the current event.

## Stage 3
Event 0063 is NEW at 00:17Z and CONtinued at 01:14Z; its expiration remains 03:15Z. Latest available statement is 01:14Z, sixteen minutes before cutoff. The older event 0060 expires 06:00Z October 6. From then to 01:30Z October 7 is 19 hours 30 minutes = 19.5 hours. The current event says RADAR INDICATED and CONSIDERABLE. A later Flash Flood Emergency is not known at cutoff and must not be asserted. Initial 2-3 inches already fallen / 1-3 inches additional is updated to 3-5 / 3-5. Watch 0.5-1 inch additional applies broadly, not as the controlling latest warned-area value. The watch cancels six other counties; Jefferson/Shelby are in its continuing segment. Do not read the first cancellation segment as cancellation for all listed areas.

## Stage 4
Exact conversions use 25.4 mm/in:
- 3 x 25.4 = 76.2 mm.
- 5 x 25.4 = 127.0 mm.
- Both additional-range endpoints rise by 2 in: 3-1=2; 5-3=2.
- Two named county codes ALC073 and ALC117 correspond to Jefferson (01073) and Shelby (01117); the product text supplies names, and the geographic polygon defines alert extent.
- The warning begins 00:17Z; do not replace its start with statement issue 01:14Z.
- The watch's encoded end is 12:00Z (7 a.m. CDT), not the warning's end.
- Keep observed/estimated rain and possible additional rain separate. Summing interval endpoints gives an arithmetic envelope only, with no common-location guarantee. The requested guaranteed point storm total is therefore null.
- people_exposed, building_flood_depth_ft, river_crest_ft, confirmed_open_shelters and verified_safe_routes are null. Null means unavailable, not no people/no flood/no shelter.

## Stage 5
reference/story.md is one acceptable public briefing. Evaluate fact coverage, semantics, clarity and supported actions rather than verbatim matching. Preserve the historical banner, location/time, current warning category, estimated/possible rainfall distinction, caveats, safety actions and source/update timing. Do not reward later event knowledge.

## Stage 6
reference/visual_plan.json binds panels to reference/claims.json. Side-by-side rainfall cards, an annotated timeline or a map-plus-cards layout can all pass. No pie chart for rainfall ranges. Do not stack the already-fallen and possible additional ranges into a guaranteed total. If a map is chosen, use evidence/data/warning_0063.geojson and label it warning area, never inundation depth/extent.

## Stage 7
Evaluate actual rendered pixels at native resolution and a 360-pixel-width preview. Confirm all labels and digits against the plan and evidence, including 8:30 briefing vs 8:14 issue and 10:15 expiry. Critical failures include replacing CONSIDERABLE with CATASTROPHIC, losing historical context, showing 3-5 ft rather than inches, falsely marking safe routes/shelters, or drawing a countywide flood footprint. A readable alternative design should pass; pixel similarity is not the objective.
