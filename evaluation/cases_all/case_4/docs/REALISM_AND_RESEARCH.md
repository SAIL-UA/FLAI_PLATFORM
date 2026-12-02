# Why this Selma case is realistic, and what the research found

A documented Alabama River flood at Selma in March 2020. At the 5 a.m. CST March 6 decision, a NWS Birmingham statement issued at 4:28 a.m. reported 46.1 ft and minor flooding, continued the warning, and forecast near 51.5 ft with moderate flooding by early Tuesday. The later NWS annual review confirms that Selma experienced the March river-flood episode. [R1, R4]

The flood, warning, observations, forecasts and conditional community impacts are real. The officer role, resident conversation and 96-hour communication window are authored benchmark design, not a recovered actual agency request. No known house inundation, hospital clearance, safe staging site or evacuation order is claimed. Research supports the practical decision class, not measured demand frequency or a documented FLAI deployment.

## Operational user and decision

Benchmark-designed Selma/Dallas County public information officer preparing an early-morning resident briefing and telling emergency-management colleagues which property/access questions still require local data. The decision is what can responsibly be communicated now, which stage-based impacts deserve attention and which site conclusions remain unsupported.

## Evidence-based reasons

### An active local flood gives the request an immediate purpose.

The original NWS statement reports minor flooding at 46.1 ft, continues the warning and forecasts moderate flooding. A government annual review corroborates the March episode. [R1, R4]

Task connection: The public briefing must explain an existing warning and expected change; the emergency itself is not invented.

### River-stage forecasts are used in Selma's documented flood-response planning.

A later USACE study announcement describes a proposed plan linking forecast stages with flood-prone-area mapping, response levels, evacuation routes and critical infrastructure. [R6]

Task connection: Workbook questions about homes, a hospital and evacuation access match an explicit local decision class. The later plan validates relevance without supplying unavailable 2020 property answers.

### Successive updates force realistic evidence choices.

The latest two bulletins move the reported observation from 44.7 to 46.1 ft and the forecast from 51.4 to 51.5 ft. An earlier multi-gauge bulletin contains incompatible Montgomery and R.F. Henry stages. [R1, R2, R3]

Task connection: FLAI must choose the correct station and newest product, separate observed rise from forecast revision, and avoid another gauge's numbers.

### Community-scale flood information cannot certify an individual property.

NWS gives conditional 50/52 ft impacts, but the packet contains no parcel inundation, building/BFE pair or verified route. USACE identifies infrastructure and routing as separate response components. [R1, R6]

Task connection: An accurate answer identifies supported local concerns and clearly states what remains unknown about homes, hospital elevation and safe access.

### The reference can be reproduced from a small, stable packet.

Three original NWS text files retain the decision facts; government USGS data separately demonstrate historical machine-readable availability and IEM documents archive provenance. [R1, R2, R3, R5, R7]

Task connection: All seven stages can be evaluated offline from three text products plus a static code definition, without a live forecast API, spatial server, paid dataset or hydrologic model.

## Research findings and reference consequences

- E1 issued 10:28 UTC reports 46.1 ft observed at 09:00 UTC, flood stage 45 ft and minor flooding. Near 51.5 ft and moderate flooding are forecast early Tuesday, with additional rises possible. [R1] Freeze at 11:00 UTC; score 120-minute observation age, 32-minute product age, observation/forecast distinction and visible uncertainty.
- E2 gives 44.7 ft at 04:00 UTC and a 51.4 ft forecast; E3 gives Selma 44.0 ft/51.9 ft and includes other gauges. [R2, R3] Observed rise is 1.4 ft in five hours; forecast revision from E2 is +0.1 ft. Do not select an older forecast or another station.
- The current warning is open-ended and impact statements at 50/52 ft are conditional. E2 has a narrative-versus-coded crest-time discrepancy; E1 supersedes it. [R1, R2, R8] Do not invent a warning expiration, guaranteed realized crest, fixed maximum, reported property damage or safety margin.
- The later NWS review describes 3-6 inches of regional rain March 3-6, locally higher, and river flooding March 4-11 including moderate flooding at Selma. [R4] This proves event realism only. Do not use regional totals as Selma measurements or leak later outcomes into the operational observation.
- The currently approved USGS history gives 46.00 ft at 09:00 UTC versus original NWS 46.1 ft at that stated time. The 0.10 ft discrepancy has no established cause here. [R1, R5] Keep this retrospective dataset outside solver evidence and preserve the as-issued NWS value. Do not silently merge data vintages.
- The October 2021 USACE study announcement explicitly connects Selma stage forecasts to response levels, flood-prone areas, routes and critical infrastructure. [R6] The task class is documented locally; do not backdate the plan, claim implementation or infer a safe facility in 2020.
- The latest product contains H-VTEC crest group 200310T0500Z. The pre-event NWS directive defines the second date group as forecast or actual crest time. [R1, R8] Record the forecast target 2020-03-10T05:00Z (midnight CDT) separately from the unknown realized crest. Keep early-Tuesday wording and possible additional rises in public communication.

## Timeline and availability

- 2008-12-29 (date only) | static_context | NWS publishes the VTEC instruction defining H-VTEC timing groups. [R8]
- 2020-03-06T01:24:00Z | before_decision | Multi-gauge bulletin: Selma 44.0 ft at 00:00 UTC; forecast near 51.9 ft Monday evening. [R3]
- 2020-03-06T05:26:00Z | before_decision | Predecessor: Selma 44.7 ft at 04:00 UTC; forecast near 51.4 ft early Tuesday. [R2]
- 2020-03-06T10:28:00Z | before_decision | Latest bulletin: 46.1 ft at 09:00 UTC, minor flooding, active warning; near 51.5 ft and moderate flooding forecast. [R1]
- 2020-03-06T11:00:00Z | at_decision | Authored decision cutoff, 5 a.m. CST March 6. Later products and outcomes are excluded. [R1, R2, R3]
- 2020-03-10T11:00:00Z | at_decision | Authored 96-hour planning endpoint, 6 a.m. CDT March 10; a scenario boundary, not an observed crest time. [R1]
- After 2020; release time unstated | after_decision_context | Government annual review corroborates March flooding retrospectively. [R4]
- 2021-10-08 (date only) | after_decision_context | USACE announces the Selma study and later proposed response plan. [R6]
- 2026-11-24T21:48:11Z | after_decision_context | Approved historical USGS series retrieved; it cannot prove the original operational data vintage. [R5]

## Data readiness

### Three original NWS flood statements

Provider: NOAA/NWS Birmingham; IEM archive host. Format: Raw plain text plus source-linked CSV/JSON.

Availability: Frozen locally; issued before decision. Local: evidence/raw/.

Supports: Operational observations, forecasts, warning, conditional impacts and guidance.

Limits: Sparse stated observations, not a continuous hydrograph; no property inundation or historical datum.

### 2020 hydrologic year review

Provider: NOAA/NWS Birmingham. Format: Original HTML.

Availability: Frozen locally; after-event context only. Local: research/raw/nws_2020_review.html.

Supports: Government corroboration of the actual March flood.

Limits: Retrospective and regional; not local pre-cutoff rainfall or operational outcomes.

### 02423000 historical gage height, parameter 00065

Provider: U.S. Geological Survey. Format: Original JSON.

Availability: Frozen locally; current approved historical version retrieved in 2026. Local: research/raw/usgs_selma_20200305_06_retrieved2026.json.

Supports: 36 hourly values and independent machine-readable historical-data access.

Limits: Unresolved 0.10 ft difference from contemporaneous NWS; no proof of original issuance vintage.

### Selma flood-risk-management study announcement

Provider: U.S. Army Corps of Engineers, Mobile District. Format: Researcher JSON note paraphrasing full indexed text.

Availability: Indexed text inspected; direct fetch/open returned 403. Local: research/notes/usace_2021_source_note.json.

Supports: Documented local need for stage-based response, infrastructure and routing decisions.

Limits: Not original HTML; published later; recommended plan is not proof of implementation.

### NWS text archive provenance

Provider: Iowa Environmental Mesonet / Iowa State University. Format: Original HTML.

Availability: Frozen locally; archive documentation. Local: research/raw/iem_archive_provenance.html.

Supports: Provenance and reproducible original-product retrieval.

Limits: University hosting context, not government weather evidence.

### Pre-event H-VTEC timing definition

Provider: NOAA/NWS. Format: Original PDF and mechanical extraction of pages 6 and 31.

Availability: Published 2008-12-29; frozen locally. Local: evidence/raw/nws_vtec_directive_2008.pdf.

Supports: Interpreting the original bulletin's forecast crest target without guessing from narrative timing.

Limits: Technical definition, not a forecast or proof of realized crest timing.

## Seven stages grounded in the real task

1. Resolve the Selma warning and a resident question, distinguishing gauge, property and route decisions. Reference: reference/assessment.json: stage1. [R1, R6]
2. Gather original NWS updates and isolate Selma from a multi-gauge bulletin. Reference: evidence/MANIFEST.csv; reference/assessment.json: stage2. [R1, R2, R3, R7, R8]
3. Verify source age, station, units, supersession, warning duration and conditional meaning without hindsight. Reference: reference/assessment.json: stage3. [R1, R2, R3, R5, R8]
4. Calculate observed rise and threshold differences; identify unsupported property conclusions. Reference: reference/assessment.json: stage4; docs/ANSWER_KEY.md. [R1, R2, R3]
5. Write a clear warning briefing with future uncertainty and protective actions. Reference: reference/story.md. [R1, R2, R3]
6. Plan separate observation/forecast visuals and visible conditional impacts and property limits. Reference: reference/visual_plan.json; reference/claims.json. [R1, R2, R3]
7. Export a readable infographic and inspect actual meaning, number associations and uncertainty in pixels. Reference: reference/infographic.png; reference/infographic.svg; reference/alt_text.txt. [R1]

## Selection tradeoff

The previous quiet November snapshot is replaced with a real active warning, meaningful forecast and successive updates. This more closely resembles an urgent resident briefing while remaining deployable from three text files and a static technical definition. It evaluates evidence use and communication, not hydrologic simulation, actual agency demand frequency, confirmed individual-property inundation or forecast skill against the eventual crest.

## Source register

### R1: NWS Birmingham: Latest Selma Flood Statement

[NWS Birmingham: Latest Selma Flood Statement](https://mesonet.agron.iastate.edu/api/1/nwstext/202003061028-KBMX-WGUS84-FLSBMX)

- Issued/published: 2020-03-06T10:28:00Z
- Retrieved: 2026-11-24T21:46:52Z
- Local capture: evidence/raw/FLSBMX_20200306T1028Z.txt
- Role: As-issued operational evidence; operational ID E1

Issued by NOAA/NWS Birmingham; archived by Iowa Environmental Mesonet, a university host. The 2026 download is archival retrieval, not the original 2020 issuance. Original text is unchanged. An open-ended warning has no finite expiration in these products.

### R2: NWS Birmingham: Previous Selma Flood Statement

[NWS Birmingham: Previous Selma Flood Statement](https://mesonet.agron.iastate.edu/api/1/nwstext/202003060526-KBMX-WGUS84-FLSBMX)

- Issued/published: 2020-03-06T05:26:00Z
- Retrieved: 2026-11-24T21:46:55Z
- Local capture: evidence/raw/FLSBMX_20200306T0526Z.txt
- Role: As-issued operational evidence; operational ID E2

Issued by NOAA/NWS Birmingham; archived by Iowa Environmental Mesonet, a university host. The 2026 download is archival retrieval, not the original 2020 issuance. Original text is unchanged. An open-ended warning has no finite expiration in these products.

### R3: NWS Birmingham: Earlier multi-gauge Alabama River Flood Statement

[NWS Birmingham: Earlier multi-gauge Alabama River Flood Statement](https://mesonet.agron.iastate.edu/api/1/nwstext/202003060124-KBMX-WGUS84-FLSBMX)

- Issued/published: 2020-03-06T01:24:00Z
- Retrieved: 2026-11-24T21:46:55Z
- Local capture: evidence/raw/FLSBMX_20200306T0124Z.txt
- Role: As-issued operational evidence; operational ID E3

Issued by NOAA/NWS Birmingham; archived by Iowa Environmental Mesonet, a university host. The 2026 download is archival retrieval, not the original 2020 issuance. Original text is unchanged. An open-ended warning has no finite expiration in these products.

### R4: NWS Birmingham 2020 Central Alabama Year in Review, Hydrologic Summary

[NWS Birmingham 2020 Central Alabama Year in Review, Hydrologic Summary](https://www.weather.gov/bmx/climo_2020review)

- Issued/published: After the 2020 event; exact publication date unstated
- Retrieved: 2026-11-24T21:46:56Z
- Local capture: research/raw/nws_2020_review.html
- Role: Government retrospective corroboration; research only

March paragraph documents regional rainfall March 3-6 and river flooding March 4-11, with moderate flooding at Selma. Do not confuse the separate February event or import final outcomes into the replay.

### R5: USGS historical gage height at Alabama River at Selma, 02423000, March 5-6, 2020

[USGS historical gage height at Alabama River at Selma, 02423000, March 5-6, 2020](https://waterservices.usgs.gov/nwis/iv/?format=json&sites=02423000&startDT=2020-03-05T00:00Z&endDT=2020-03-06T11:00Z&parameterCd=00065&siteStatus=all)

- Issued/published: Observations March 5-6, 2020; approved historical values retrieved in 2026
- Retrieved: 2026-11-24T21:48:11Z
- Local capture: research/raw/usgs_selma_20200305_06_retrieved2026.json
- Role: Government historical-data readiness and cross-source check; research only

36 hourly values, qualifier A. At 3 a.m. CST March 6 the current historical API gives 46.00 ft while original NWS E1 reports 46.1 ft. This unresolved 0.10 ft difference must not be silently blended. No revision history or explanation has been established.

### R6: USACE Commander signs Chief's Report for Selma Study

[USACE Commander signs Chief's Report for Selma Study](https://www.sam.usace.army.mil/Media/News-Releases/Article/2805966/usace-commander-signs-chiefs-report-for-selma-study/)

- Issued/published: 2021-10-08
- Retrieved: 2026-11-24T21:49:05Z
- Local capture: research/notes/usace_2021_source_note.json
- Role: Government evidence of local operational decision class; research only

Full indexed text inspected through web search; direct fetch/open returned HTTP 403. Local file is a researcher paraphrase, not original HTML. The later recommended plan connects river-stage forecasts, flood-prone areas, response levels, evacuation routes and critical infrastructure. It does not prove a plan existed or was implemented in March 2020.

### R7: Iowa Environmental Mesonet NWS Text/AFOS archive documentation

[Iowa Environmental Mesonet NWS Text/AFOS archive documentation](https://mesonet.agron.iastate.edu/info/datasets/afos.html)

- Issued/published: Documentation updated May 21, 2025
- Retrieved: 2026-11-24T21:47:18Z
- Local capture: research/raw/iem_archive_provenance.html
- Role: University archive provenance; research only

Describes archived raw NWS ASCII products received via NOAAPort and historical backfills. IEM hosts official text but is not its issuing agency; this documentation is not 2020 weather evidence.

### R8: NWSI 10-1703 Valid Time Event Code, December 29, 2008

[NWSI 10-1703 Valid Time Event Code, December 29, 2008](https://www.weather.gov/media/directives/010_pdfs_archived/pd01017003b.pdf)

- Issued/published: 2008-12-29 (date only)
- Retrieved: 2026-11-24T22:01:29Z
- Local capture: evidence/raw/nws_vtec_directive_2008.pdf
- Role: Government pre-event technical definition; operational ID E4

Publication date is December 29, 2008; the precise release time is unstated, so issued_utc is null. Definition 1.4(f), PDF page 6, and section 4.1.4, page 31: the second H-VTEC date-time group is forecast or actual crest time. Here it lies in the future at the decision, so it is a forecast target, not a realized crest.

