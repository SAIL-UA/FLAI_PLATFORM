# Case 3: realism, research results and real-data readiness

Revision 2.0, November 24, 2026. The real 2021 warning scenario is retained. This revision adds researched justification and government corroboration; it does not manufacture a new event or change the operational answer.

## The real scenario

Documented flash flooding affected the Birmingham metro on the evening of October 6, 2021. This benchmark uses the real NWS event KBMX.FF.W.0063 at an authored cutoff of 01:30 UTC October 7 (8:30 p.m. CDT October 6). The 01:14 UTC statement is the current source at that cutoff. [R6, R7]

## What is real and what is designed

High fidelity to an actual warning-update task: the event, original products, places, issue times, validity and warning language are documented. The public-information-officer role and exact 8:30 p.m. request are benchmark design. The packet does not recreate all agency communications or establish individual property flooding, shelters, safe routes or a countywide impact count.

Designed benchmark actor: a municipal/county public-information officer or emergency-management communications analyst. Decision: what can be accurately communicated to residents and travelers in the active warning area now, what changed since the previous warning, when does this message expire, and which supported actions belong in a short story and shareable graphic? This is a plausible workflow inferred from NWS warning/decision-support duties, not a claim that the historical agency used FLAI. [R4, R6, R7]

## Why this resembles a realistic task

### The hazard is an independently documented local event.

NWS publishes an event overview and formal October 2021 storm records; Hoover separately reports its response and recovery consequences. [R1, R2, R3]

The workbook question about Jefferson urban flooding becomes a concrete, place-specific communication problem, rather than a generic county-risk essay.

### The task uses the information a warning briefing actually has to reconcile.

The initial 7:17 p.m. warning is followed by an 8:14 p.m. statement for the same event. Their rainfall and threat information differ. [R6, R7]

Stages 2-4 must select the controlling update and preserve the source meaning rather than combine incompatible messages.

### Time pressure is genuine, although the test cutoff is authored.

The 8:14 p.m. warning remained valid until 10:15 p.m.; the 8:44 p.m. bulletin later introduced an emergency. [R7, R5]

At the selected 8:30 p.m. cutoff, 105 minutes remain. The answer must communicate urgency without using an emergency designation not yet issued.

### Urban travel and infrastructure implications are relevant local decisions.

The operational warning explicitly identifies streets and underpasses. Hoover later lists repair projects involving roads, drainage, a fire-station drainage ditch, and sewer pump stations. [R7, R3]

Stages 4-7 prioritize supported travel precautions and understandable local impacts; they do not invent a safe route or building depth.

### The required public products have an authentic communication purpose.

NWS describes its role in warnings and impact-based decision support. Its contemporaneous bulletin already contains protective guidance that can be faithfully translated. [R4, R7]

The GeoAI text and RiskScribe graphic should preserve location, time, estimated versus possible rainfall, warning status and supported actions for a public audience.

## Research results and consequences for the reference

- At 01:14 UTC (8:14 p.m. CDT), the official current statement gives 3-5 inches of radar-estimated rain already fallen and 3-5 inches of additional rain possible. It uses the CONSIDERABLE damage-threat tag. [R7]
  Reference implication: These remain the two separately labeled rainfall ranges and the threat category in the operational reference. Neither range is floodwater depth.

- The initial warning was issued at 00:17 UTC (7:17 p.m. CDT); the active expiration is 03:15 UTC (10:15 p.m. CDT). [R6, R7]
  Reference implication: At the 01:30 UTC replay cutoff, remaining warning time is exactly 105 minutes. Original NWS timestamps make the arithmetic independently reproducible.

- A new original NWS statement at 01:44 UTC (8:44 p.m. CDT) declares a Flash Flood Emergency and CATASTROPHIC threat. It is 14 minutes later than the cutoff. [R5]
  Reference implication: This proves why a historical cutoff matters. Store the bulletin in research/raw only; do not use its designation or later rainfall values to score the 8:30 p.m. answer.

- The retrospective NWS overview describes an eventual 6-10 inch swath, flooded roads and water rescues. Its four fatalities comprise two in Shelby County and two in Marshall County. [R1]
  Reference implication: Use this only to explain real-world significance. It is not the rainfall known at cutoff, and its regional fatality count cannot be relabeled as a Jefferson County count.

- Hoover's post-event city report labels 27 public and 390 private reported properties for the October 6-7 event (PDF page 1). Its project list includes drainage, roads and sewer-pump infrastructure (page 5). [R3]
  Reference implication: This independent municipal record supports the relevance of a public flood briefing. It does not supply a pre-warning exposure count, all-county damage total or safe-evacuation route.

- The October Storm Data publication contains separate Jefferson and Shelby flash-flood entries and prints its event times in CST; the operational bulletins use CDT. [R2]
  Reference implication: Keep original time labels. The replay clock is anchored to original NWS UTC/CDT headers, avoiding a one-hour error from mixing report conventions.

## Availability and hindsight boundary

The five operational raw files are unchanged. Original issue time, not the 2026 download time, determines eligibility. Post-event city/NWS reports and the 8:44 p.m. bulletin are in research/raw only. They justify case selection but are absent from evidence/ and must remain absent from the clean solver archive. The 8:30 p.m. public story must not claim that the later emergency had already been issued.

| UTC time | Event | Availability | Sources |
| --- | --- | --- | --- |
| 2021-10-06T03:37:00Z | Older event 0060 continuation; expires 06:00 UTC October 6. | before_decision | R10 |
| 2021-10-06T20:05:00Z | Broad Flood Watch update, including continued watch areas and separate cancellations. | before_decision | R8 |
| 2021-10-06T20:47:00Z | Area Forecast Discussion supplies broad weather context. | before_decision | R9 |
| 2021-10-07T00:17:00Z | Initial event 0063 warning, 7:17 p.m. CDT October 6. | before_decision | R6 |
| 2021-10-07T01:14:00Z | Current continuation: CONSIDERABLE, 3-5 inches estimated and 3-5 inches additional possible. | before_decision | R7 |
| 2021-10-07T01:30:00Z | Researcher-selected 8:30 p.m. CDT briefing cutoff. Only information already issued is eligible. | at_decision | R6, R7 |
| 2021-10-07T01:44:00Z | Later emergency/CATASTROPHIC bulletin; excluded from solver evidence. | after_decision_context | R5 |
| See source record | Post-event NWS reports and Hoover recovery report substantiate eventual impacts; precise publication instants are not asserted. | after_decision_context | R1, R2, R3 |

## Real-data readiness

### Five original NWS operational products

Provider: NWS Birmingham; archived by Iowa State University IEM. Format: Plain-text HTTP products with UTC headers and VTEC codes.

All downloaded and frozen; no account, API key or database needed to read the case.

Local files: `evidence/raw/`. Sources: R6, R7, R8, R9, R10.

Supports: Issue/expiry checks, event identity, warning threat, rainfall semantics, stated impacts and safety actions.

Limits: IEM is an academic archive, not the issuer. These texts do not provide property inundation, shelters or route availability.

### Warning footprint and product inventory

Provider: Researcher extraction from original NWS text. Format: GeoJSON and CSV.

Already packaged; independently recomputed by reference/solve_reference.py --check.

Local files: `evidence/data/`. Sources: R6, R7.

Supports: Warning-area interpretation and repeatable source selection without a live GIS service.

Limits: The polygon is an alert footprint, not a modeled flood extent. Derived files must agree with raw LAT...LON and product fields.

### NWS real-event overview and official monthly storm records

Provider: NOAA National Weather Service. Format: HTML and six-page PDF.

Downloaded in research/raw; context only, excluded from task_inputs.zip.

Local files: `research/raw/nws_event_10062021.html; research/raw/nws_storm_data_oct2021.pdf`. Sources: R1, R2.

Supports: Research justification and retrospective confirmation that the selected episode mattered.

Limits: Later outcomes cannot be substituted for forecast/estimated conditions at the replay cutoff.

### Municipal flood-damage and infrastructure report

Provider: City of Hoover. Format: Six-page official PDF.

Downloaded and visually inspected pages 1 and 5; separate from solver evidence.

Local files: `research/raw/hoover_flood_damage_dec20_2021.pdf`. Sources: R3.

Supports: Independent local-government corroboration of property and infrastructure consequences.

Limits: Reported city properties are not county population, buildings in the warning polygon, or contemporaneous evacuation need.

### Post-cutoff emergency statement

Provider: NWS Birmingham; archived by IEM. Format: Plain text.

Downloaded only in research/raw; explicitly excluded from solver data.

Local files: `research/raw/FFSBMX_20211007T0144Z_postcutoff.txt`. Sources: R5.

Supports: Auditable demonstration of the hindsight boundary and an optional future separate replay with a later cutoff.

Limits: Must not be supplied to the 8:30 p.m. benchmark or used to judge its answer.

## How the seven stages match this real task

| Stage | Real task | Reference | Sources |
| --- | --- | --- | --- |
| 1 | Fix the public briefing time, warned locality and audience before summarizing weather. | `reference/assessment.json: stage1` | R6, R7 |
| 2 | Gather actual watch, discussion, original warning and continuation products. | `reference/assessment.json: stage2` | R6, R7, R8, R9, R10 |
| 3 | Separate current, superseded and expired products; enforce the cutoff. | `reference/assessment.json: stage3` | R6, R7, R10 |
| 4 | Compute warning duration, convert units and describe source-supported urban travel implications. | `reference/assessment.json: stage4; reference/solve_reference.py` | R6, R7 |
| 5 | Translate the current warning into a short, actionable resident briefing with uncertainty intact. | `reference/story.md` | R7 |
| 6 | Plan distinct estimated-rain and additional-possible-rain panels with location, status and expiry. | `reference/visual_plan.json; reference/claims.json` | R7 |
| 7 | Deliver a readable historical-exercise graphic that preserves the warning facts and protective guidance. | `reference/infographic.svg; reference/infographic.png; reference/alt_text.txt` | R7 |

## Selection tradeoff

Retain this case rather than replace it: its existing warning window is already a real event with five small archived products, explicit numeric checks and a direct local-government corroborating record. This is easier to reproduce offline than reconstructing a live rainfall grid or property-depth model. The tradeoff is narrower coverage: it measures evidence selection and warning communication, not new hydrologic forecasting, parcel-level inundation, operational shelter activation or proof of how a real agency used AI. A later-cutoff emergency replay would be a separate case version, never a silent change to this answer key.

## Research sources

### R1 - NWS Birmingham: Significant Flash Flooding, Jefferson and Shelby Counties, October 6, 2021

[NWS Birmingham: Significant Flash Flooding, Jefferson and Shelby Counties, October 6, 2021](https://www.weather.gov/bmx/event_10062021)

Local file: `research/raw/nws_event_10062021.html`.

Publication/issue: Retrospective event page; publication timestamp not stated. Retrieved: 2026-11-24T21:45:26.862906+00:00.

Role: post_event_context_only. Read the Overview. Confirms the event and eventual impacts; not available at the 8:30 p.m. replay cutoff. The four fatalities discussed are two in Shelby and two in Marshall, not four in Jefferson.

### R2 - NWS Storm Data and Unusual Weather Phenomena: October 2021

[NWS Storm Data and Unusual Weather Phenomena: October 2021](https://www.weather.gov/media/bmx/stormdat/2021/bmxoct2021.pdf)

Local file: `research/raw/nws_storm_data_oct2021.pdf`.

Publication/issue: Printed 2022-01-07; exact publication instant not asserted. Retrieved: 2026-11-24T21:45:27.180703+00:00.

Role: post_event_context_only. PDF page 2 gives separate Jefferson and Shelby event records. Times in this report are labeled CST; do not silently substitute them for CDT in the operational warnings. Its impacts are retrospective, not a real-time report at cutoff.

### R3 - City of Hoover: Flood Damage Report for December 20, 2021 Council Meeting

[City of Hoover: Flood Damage Report for December 20, 2021 Council Meeting](https://www.hooveralabama.gov/DocumentCenter/View/6777/Flood-Damage-Report-for-12-20-21Council-Meeting_1)

Local file: `research/raw/hoover_flood_damage_dec20_2021.pdf`.

Publication/issue: 2021-12-20 meeting date identified by official file title/URL; no exact issue time on PDF. Retrieved: 2026-11-24T21:45:28.125891+00:00.

Role: local_government_post_event_context_only. Visually checked PDF pages 1 and 5. Page 1 labels 27 public and 390 private reported properties for the October 6-7 event. These are city-reported properties, not a countywide flood-exposure census or households requiring evacuation.

### R4 - NWS Birmingham office information and mission

[NWS Birmingham office information and mission](https://www.weather.gov/bmx/aboutouroffice)

Local file: `research/raw/nws_birmingham_office.html`.

Publication/issue: Current explanatory page; no publication timestamp. Retrieved: 2026-11-24T21:45:28.539993+00:00.

Role: institutional_context_only. Supports the operational purpose of warnings and impact-based decision support and identifies local terrain, urbanization and drainage concerns. Does not prove that a specific public-information officer requested this benchmark briefing.

### R5 - NWS Birmingham Flash Flood Statement 0063 at 8:44 p.m. CDT October 6, 2021

[NWS Birmingham Flash Flood Statement 0063 at 8:44 p.m. CDT October 6, 2021](https://mesonet.agron.iastate.edu/api/1/nwstext/202110070144-KBMX-WGUS74-FFSBMX)

Local file: `research/raw/FFSBMX_20211007T0144Z_postcutoff.txt`.

Publication/issue: 2021-10-07T01:44:00Z. Retrieved: 2026-11-24T21:45:28.670152+00:00.

Role: after_cutoff_context_only. Original official NWS text preserved by Iowa Environmental Mesonet, Iowa State University. Emergency/CATASTROPHIC escalation occurs 14 minutes after the benchmark cutoff and is excluded from task evidence and the reference answer.

### R6 - NWS Birmingham Flash Flood Warning 0063, 7:17 p.m. CDT October 6, 2021

[NWS Birmingham Flash Flood Warning 0063, 7:17 p.m. CDT October 6, 2021](https://mesonet.agron.iastate.edu/api/1/nwstext/202110070017-KBMX-WGUS54-FFWBMX)

Local file: `evidence/raw/FFWBMX_20211007T0017Z.txt`.

Publication/issue: 2021-10-07T00:17:00Z. Retrieved: 2026-11-24T20:55:08Z.

Role: operational_evidence_available_before_cutoff. Operational source ID NWS_FFW_INITIAL. Official NWS product served unchanged by Iowa Environmental Mesonet (IEM), an academic archive, not the issuer. Original warning remains the source for event start and polygon, but 01:14Z statement updates rainfall and threat.

### R7 - NWS Birmingham Flash Flood Statement 0063, 8:14 p.m. CDT October 6, 2021

[NWS Birmingham Flash Flood Statement 0063, 8:14 p.m. CDT October 6, 2021](https://mesonet.agron.iastate.edu/api/1/nwstext/202110070114-KBMX-WGUS74-FFSBMX)

Local file: `evidence/raw/FFSBMX_20211007T0114Z.txt`.

Publication/issue: 2021-10-07T01:14:00Z. Retrieved: 2026-11-24T20:55:07Z.

Role: operational_evidence_available_before_cutoff. Operational source ID NWS_FFS_CURRENT. Latest statement for event 0063 before the decision cutoff; FLASH FLOOD DAMAGE THREAT is CONSIDERABLE, not CATASTROPHIC. Rainfall is radar-estimated and additional amounts are possible, not guaranteed.

### R8 - NWS Birmingham Flood Watch, 3:05 p.m. CDT October 6, 2021

[NWS Birmingham Flood Watch, 3:05 p.m. CDT October 6, 2021](https://mesonet.agron.iastate.edu/api/1/nwstext/202110062005-KBMX-WGUS64-FFABMX)

Local file: `evidence/raw/FFABMX_20211006T2005Z.txt`.

Publication/issue: 2021-10-06T20:05:00Z. Retrieved: 2026-11-24T20:55:33Z.

Role: operational_evidence_available_before_cutoff. Operational source ID NWS_WATCH. Two segments: cancellation for six western counties and extension for 30 other counties including Jefferson and Shelby. Start of continuing watch is not supplied by 000000T0000Z. Watch broad-area rainfall is not the latest storm-scale warning estimate.

### R9 - NWS Birmingham Area Forecast Discussion, 3:47 p.m. CDT October 6, 2021

[NWS Birmingham Area Forecast Discussion, 3:47 p.m. CDT October 6, 2021](https://mesonet.agron.iastate.edu/api/1/nwstext/202110062047-KBMX-FXUS64-AFDBMX)

Local file: `evidence/raw/AFDBMX_20211006T2047Z.txt`.

Publication/issue: 2021-10-06T20:47:00Z. Retrieved: 2026-11-24T20:55:32Z.

Role: operational_evidence_available_before_cutoff. Operational source ID NWS_AFD. Multiple sections with different periods and internal update times. Do not interpret the aviation forecast or weekend drying as overriding the later warning. Valid period is narrative ('Tonight through Thursday'), not a single encoded interval.

### R10 - NWS Birmingham Flash Flood Statement 0060, 10:37 p.m. CDT October 5, 2021

[NWS Birmingham Flash Flood Statement 0060, 10:37 p.m. CDT October 5, 2021](https://mesonet.agron.iastate.edu/api/1/nwstext/202110060337-KBMX-WGUS74-FFSBMX)

Local file: `evidence/raw/FFSBMX_20211006T0337Z.txt`.

Publication/issue: 2021-10-06T03:37:00Z. Retrieved: 2026-11-24T20:55:33Z.

Role: operational_evidence_available_before_cutoff. Operational source ID NWS_FFS_EXPIRED. Different event 0060 and different polygon. Its emergency-management observation is real for the previous evening but cannot be presented as a new report at 8:30 p.m. October 6. Encoded continuation omits original start.

