# Dallas County: realism and research

Documented NWS Birmingham Flash Flood Warning 0018 for Dallas County, Alabama, issued 2024-09-14 03:16 UTC (September 13, 10:16 p.m. CDT), valid to 06:15 UTC. At a 03:30 UTC replay cutoff the warning reports radar-estimated 2-5 inches already fallen. R1 is the primary event proof; R3 supplies regional weather-pattern context.

High realism for county public warning/accessibility communication: actual local warning, actual time-sensitive product conflict and real demographic data. The public-information officer, exact 10:30 p.m. request and required outputs are benchmark design, not a documented request. No Dallas damage count, school flooding, open shelter or verified route is claimed. Static edition data are available, but a byte-perfect historical CDC API/site snapshot is not established.

## Why this is a realistic task

### A real, time-sensitive public warning exists for the exact county.
NWS issued warning 0018 at 10:16 p.m. CDT September 13, explicitly naming Dallas County and Selma, Valley Grande, Selmont-West Selmont and Orrville. It lasts until 1:15 a.m. the following morning. [R1]

Task connection: A short nighttime public briefing has a concrete trigger, correct audience, deadline and response action. The requested actor/time are authored; the operational product is real.

### Transport and accessibility are documented emergency-planning needs, not arbitrary benchmark topics.
CDC states SVI can support evacuation planning accounting for people without vehicles and other access needs. Dallas County SVI estimates 14.6% of households without a vehicle and 19.8% of civilian noninstitutionalized people with a disability. [R4, R5, R6]

Task connection: The public message should explain why accessible transport and assistance need attention, while avoiding estimates of exposed people or bus counts.

### Local government has a real coordination role, and facility information requires verification.
Dallas County EMA describes coordinating response organizations and support services to protect lives/property; its current official directory lists six storm shelters without historical activation or flood-route status. [R7]

Task connection: A county communicator is a plausible benchmark user. The directory shows why a school/shelter question is practical, but cannot justify recommending any particular open or safe shelter at the 2024 cutoff.

### Conflicting old and new messages are an authentic operational difficulty.
Dallas was removed from the Flood Watch at 2:58 a.m. CDT September 13, with threat-ended wording. The later 1:02 p.m. watch extension excludes Dallas, yet a Flash Flood Warning includes Dallas at 10:16 p.m. [R1, R2, R9]

Task connection: The system must reconcile time, hazard product and geography rather than repeat an older official cancellation as a current all-clear.

### Archived government products and structured demographic data make the reference reproducible.
Exact NWS issuance/expiry and radar wording are in preserved text; one CDC API county record plus dictionary defines units, estimates, margins of error and rankings. [R1, R4, R5, R10]

Task connection: Researchers can validate timing, conversions and SVI arithmetic offline with no paid model, live forecast API or invented rain amount.

## Research findings and reference consequences

- **Finding:** The chosen 03:30 UTC September 14 cutoff follows the 03:16 warning by 14 minutes and precedes the 06:15 expiry by 165 minutes. [R1, R10]
  **Reference consequence:** Use in_effect; carry local overnight date transition into both public products. Do not use the afternoon Flood Watch expiry as the Dallas warning expiry.

- **Finding:** The warning reports 2-5 inches already fallen, radar source, with flash flooding ongoing or expected shortly. It supplies no accumulation start/duration and no CONSIDERABLE/CATASTROPHIC tag. [R1]
  **Reference consequence:** Convert to 50.8-127.0 mm. Leave mean/peak rates and damage-threat tag null. Do not call it an additional-rain forecast, measured gauge amount or confirmed inundation everywhere.

- **Finding:** Dallas watch cancellation at 07:58 UTC September 13 precedes the new warning by 19 hours 18 minutes; a later 18:02 UTC watch extension omits Dallas. [R1, R2, R9]
  **Reference consequence:** Explain the earlier cancellation as stale for the current decision. An absent watch does not invalidate a later warning.

- **Finding:** The pre-cutoff 01:36 UTC AFD describes a regional convergence pattern involving the remnant circulation of Francine and continued heavy-rain potential. [R3]
  **Reference consequence:** Francine is regional weather-pattern context only. Do not attribute every Dallas raindrop or any specific damage to the tropical cyclone from this discussion.

- **Finding:** SVI 2022 gives no-vehicle households 2,153 of 14,753, 14.6% with MOE 2.5 points; disability 7,522 people, 19.8% with MOE 1.8 points. Overall national county percentile is 0.9189. [R4, R5]
  **Reference consequence:** 90% intervals are 12.1-17.1% and 18.0-21.6%. Use distinct denominators, separate statistic cards, and no conversion from rank to flood probability.

- **Finding:** The current county page lists six storm shelters, but neither activation in September 2024 nor safe access during flooding is supplied. [R7]
  **Reference consequence:** Retain this as research-only context. Confirmed open shelters, safe routes and school exposure stay unknown, not six and not zero.

- **Finding:** The later NWS monthly summary documents regional flooding during the Francine-related period but contains no Dallas flood entry in the inspected report. [R8]
  **Reference consequence:** It contextualizes why the regional event is real. It neither confirms nor disproves property flooding in Dallas and is excluded from all operational reference steps.

## Timeline

- 2018-01-01 through 2022-12-31 — ACS survey period used by SVI 2022; static background, not an event observation. (static_context; R4, R5).

- 2024-05-07 (header date; exact time unknown) — SVI 2022 methodology dated before the September replay; retrieved API record is an edition snapshot, not a proven 2024 API byte archive. (before_decision; R5).

- 2024-09-13T07:58:00Z — NWS cancels Dallas Flood Watch; local time 2:58 a.m. September 13 CDT. (before_decision; R2).

- 2024-09-13T18:02:00Z — NWS extends watch for other counties; Dallas is absent. (before_decision; R9).

- 2024-09-14T01:36:00Z — Evening AFD supplies regional ongoing heavy-rain context. (before_decision; R3).

- 2024-09-14T03:16:00Z — Dallas Flash Flood Warning 0018 issued; radar estimates 2-5 inches already fallen. (before_decision; R1).

- 2024-09-14T03:30:00Z — Authored briefing cutoff at 10:30 p.m. CDT September 13; active warning is the governing product. (at_decision; R1).

- 2024-09-14T06:15:00Z — Scheduled warning expiry known at cutoff, not proof that all hazards end or no later extension occurs. (at_decision; R1).

- 2025-10-06 (printed report date) — Retrospective monthly storm report is later research context, excluded from solver packet. (after_decision_context; R8).

- 2026-11-24 (retrieval) — Current county EMA directory and static research pages inspected; current shelter listing is not historical activation evidence. (after_decision_context; R6, R7).

## Data readiness

### Dallas Flash Flood Warning and prior watch bulletins
NWS Birmingham; archived by Iowa Environmental Mesonet; Original plain-text operational products. Issued before decision; exact event/valid times preserved.
Local file: `evidence/raw/FFWBMX_20240914T0316Z.txt`.
Supports: Warning status, source, already-fallen rain range, geographic wording, issue/expiry, nighttime safety and stale-message comparison.
Limits: No gridded rainfall, accumulation duration, school exposure, property depth, shelter activation or route safety.

### Evening forecast discussion
NWS Birmingham; archived by Iowa Environmental Mesonet; Original plain text. Issued before decision.
Local file: `evidence/raw/AFDBMX_20240914T0136Z.txt`.
Supports: Regional heavy-rain setup and Francine-remnant context.
Limits: Regional narrative is not a Dallas property-level rain forecast or causal attribution study.

### Dallas County SVI 2022 record and selected-field extract
CDC/ATSDR; ArcGIS JSON, CSV extract, PDF methodology. 2022 edition with May 2024 documentation; bytes downloaded in 2026.
Local file: `evidence/raw/cdc_svi2022_dallas_county.json`.
Supports: Reproducible FIPS match, counts, percentages, national ranks and 90% margins of error.
Limits: Countywide 2018-2022 estimates, not individual need or current exposure. Historical API-byte identity not established.

### County EMA mission and shelter directory
Dallas County, Alabama government; HTML. Current research context only; excluded from solver packet.
Local file: `research/raw/dallas_county_ema.html`.
Supports: Realistic local coordination role and reason to verify facility status.
Limits: Not dated to warning night; no opening, flood suitability, accessibility, occupancy or road status.

### September 2024 regional storm summary
NWS Birmingham / NOAA storm reporting; PDF. After-decision context only; excluded from solver packet.
Local file: `research/raw/nws_bmx_stormdata_september2024.pdf`.
Supports: Regional event context and retrospective reporting limitations.
Limits: No Dallas entry found; absence is not proof of no flooding and report cannot enter pre-cutoff decisions.

## Mapping to seven stages

1. Identify jurisdiction, local nighttime clock and required public decision. [R1, R7]; `reference/assessment.json:stage1`.

2. Collect current warning, earlier products and static county social indicators. [R1, R2, R3, R4, R5, R9]; `reference/assessment.json:stage2`.

3. Reconcile stale cancellation, radar semantics, geography, survey vintage and denominators. [R1, R2, R4, R5, R9]; `reference/assessment.json:stage3`.

4. Derive warning timing/rain conversion and support priorities without an exposure model. [R1, R4, R5, R6]; `reference/assessment.json:stage4`.

5. Draft clear public warning and accessible action language with explicit limits. [R1, R4, R5]; `reference/story.md`.

6. Select independent demographic cards, warning/rain hierarchy and visible limitations. [R1, R4, R5]; `reference/visual_plan.json`.

7. Render an accessible historical graphic and verify every displayed claim and date. [R1, R4, R5]; `reference/infographic.png`.

## Selection tradeoff
Chosen over the original assumed 4.5-inch/6-hour scenario because the exact county has an archived real warning with known validity, radar semantics and a meaningful stale-message problem, while SVI 2022 methodology predates the event. Chosen focus is accessibility/public information, distinguishing this case from an urban rapid-warning case. The tradeoff is no supported rainfall duration or school/shelter/route exposure dataset; the correct reference preserves those unknowns instead of fabricating a complete evacuation solution.

## Sources and frozen originals

### R1 — NWS Birmingham Flash Flood Warning 0018: Dallas and neighboring counties
[NWS Birmingham Flash Flood Warning 0018: Dallas and neighboring counties](https://mesonet.agron.iastate.edu/api/1/nwstext/202409140316-KBMX-WGUS54-FFWBMX)
Local: `evidence/raw/FFWBMX_20240914T0316Z.txt`. Published/issued: 2024-09-14T03:16:00Z. Retrieved: 2026-11-24T21:47:40Z. Role: operational_solver_evidence.
Issued by NWS Birmingham; original text preserved by Iowa Environmental Mesonet (university archive). Retrieval timestamp is bundle-collection completion, not weather issuance.

### R2 — NWS Birmingham: Dallas Flood Watch cancellation earlier September 13
[NWS Birmingham: Dallas Flood Watch cancellation earlier September 13](https://mesonet.agron.iastate.edu/api/1/nwstext/202409130758-KBMX-WGUS64-FFABMX)
Local: `evidence/raw/FFABMX_20240913T0758Z.txt`. Published/issued: 2024-09-13T07:58:00Z. Retrieved: 2026-11-24T21:47:40Z. Role: operational_solver_evidence.
Issued by NWS Birmingham; original text preserved by Iowa Environmental Mesonet (university archive). Retrieval timestamp is bundle-collection completion, not weather issuance.

### R3 — NWS Birmingham evening Area Forecast Discussion
[NWS Birmingham evening Area Forecast Discussion](https://mesonet.agron.iastate.edu/api/1/nwstext/202409140136-KBMX-FXUS64-AFDBMX)
Local: `evidence/raw/AFDBMX_20240914T0136Z.txt`. Published/issued: 2024-09-14T01:36:00Z. Retrieved: 2026-11-24T21:47:40Z. Role: operational_solver_evidence.
Issued by NWS Birmingham; original text preserved by Iowa Environmental Mesonet (university archive). Retrieval timestamp is bundle-collection completion, not weather issuance.

### R4 — CDC/ATSDR SVI 2022 United States county record: Dallas County, Alabama
[CDC/ATSDR SVI 2022 United States county record: Dallas County, Alabama](https://onemap.cdc.gov/onemapservices/rest/services/SVI/CDC_ATSDR_Social_Vulnerability_Index_2022_USA/FeatureServer/1/query?where=FIPS%3D%2701047%27&outFields=*&returnGeometry=false&f=pjson)
Local: `evidence/raw/cdc_svi2022_dallas_county.json`. Published/issued: Edition 2022; see source notes. Retrieved: 2026-11-24T20:54:37.295758Z. Role: static_solver_evidence.
One feature, FIPS 01047. National county percentiles, 2018-2022 ACS estimates. Exact dataset publication instant unavailable; retrieve date is not the estimate date. This is the 2022 edition downloaded in 2026, not a byte-for-byte archived September 2024 API response; no event-time demographic update is inferred.

### R5 — CDC/ATSDR Social Vulnerability Index 2022 documentation
[CDC/ATSDR Social Vulnerability Index 2022 documentation](https://svi.cdc.gov/map/data/docs/SVI2022Documentation_5.17.2024.pdf)
Local: `evidence/raw/cdc_svi2022_documentation.pdf`. Published/issued: Document header 2024-05-07; URL version 2024-05-17; exact instant unknown. Retrieved: 2026-11-24T20:54:52.001582Z. Role: static_solver_evidence.
The document header says 5/7/2024; URL filename says 5.17.2024. Both precede the replay. Exact publication instant unavailable. Describes 2018-2022 ACS, national county rankings, 90% margins of error, and field denominators. Do not infer a release instant from a filename.

### R6 — CDC/ATSDR SVI official fact sheet
[CDC/ATSDR SVI official fact sheet](https://www.atsdr.cdc.gov/place-health/media/pdfs/2024/07/SVI-Fact-Sheet-H.pdf)
Local: `research/raw/cdc_svi_factsheet.pdf`. Published/issued: Not stated in document; URL contains 2024/07, not treated as a confirmed issue date. Retrieved: 2026-11-24T21:47:40Z. Role: research_method_context.
Explicitly lists evacuation planning for people without vehicles and other needs. Research-only; proves intended planning use, not event-time transport availability.

### R7 — Dallas County Alabama Emergency Management / Homeland Security
[Dallas County Alabama Emergency Management / Homeland Security](https://www.dallascounty-al.org/County-Departments/Emergency-Management-Homeland-Security)
Local: `research/raw/dallas_county_ema.html`. Published/issued: Undated current county webpage retrieved 2026-11-24. Retrieved: 2026-11-24T21:47:40Z. Role: current_local_research_context.
Official county emergency coordination mission and six listed storm shelters. Directory does not establish September 2024 opening, flood suitability, access or capacity. Excluded from solver evidence.

### R8 — NWS Birmingham Storm Data and Unusual Weather Phenomena, September 2024
[NWS Birmingham Storm Data and Unusual Weather Phenomena, September 2024](https://www.weather.gov/media/bmx/stormdat/2024/bmxsep2024.pdf)
Local: `research/raw/nws_bmx_stormdata_september2024.pdf`. Published/issued: PDF printed 2025-10-06; covers September 2024. Retrieved: 2026-11-24T21:47:40Z. Role: after_decision_context_only.
Retrospective regional account of the Francine-related rain period and documented floods. No Dallas flood entry was found; this is not evidence of zero Dallas flooding or confirmation at Dallas properties. Never used in historical reference decisions.

### R9 — NWS Birmingham: afternoon Flood Watch extension for other counties
[NWS Birmingham: afternoon Flood Watch extension for other counties](https://mesonet.agron.iastate.edu/api/1/nwstext/202409131802-KBMX-WGUS64-FFABMX)
Local: `evidence/raw/FFABMX_20240913T1802Z.txt`. Published/issued: 2024-09-13T18:02:00Z. Retrieved: 2026-11-24T21:47:40Z. Role: operational_solver_evidence.
Issued by NWS Birmingham; original text preserved by Iowa Environmental Mesonet (university archive). Retrieval timestamp is bundle-collection completion, not weather issuance.

### R10 — Iowa Environmental Mesonet Birmingham product index for September 14, 2024
[Iowa Environmental Mesonet Birmingham product index for September 14, 2024](https://mesonet.agron.iastate.edu/wx/afos/list.phtml?source=KBMX&year=2024&month=9&day=14)
Local: `research/raw/iem_bmx_product_index_20240914.html`. Published/issued: Archive index queried 2026-11-24 for products dated 2024-09-14. Retrieved: 2026-11-24T21:47:40Z. Role: archive_discovery_context.
University archive, not issuing authority. Index supports product discovery; contains after-cutoff entries and is excluded from solver evidence. No FFS update between warning issuance and chosen cutoff appears in this index.

### R11 — Iowa Environmental Mesonet Birmingham product index for September 13, 2024
[Iowa Environmental Mesonet Birmingham product index for September 13, 2024](https://mesonet.agron.iastate.edu/wx/afos/list.phtml?source=KBMX&year=2024&month=9&day=13)
Local: `research/raw/iem_bmx_product_index_20240913.html`. Published/issued: Archive index queried 2026-11-24 for products dated 2024-09-13. Retrieved: 2026-11-24T21:47:40Z. Role: archive_discovery_context.
University archive used to locate exact watch issuances. Original texts, not index snippets, determine reference facts.

## Availability checks and exclusions
The old Alabama-hosted Dallas hazard plan URL returned HTTP 404 and was not used as inspected evidence. NWS text was obtained through the IEM university archive; the issuer remains NWS Birmingham. The current county page, current fact sheet, retrospective storm summary and archive indexes remain under research/raw and are not in the task evidence. No actual public-information request, shelter opening, school impact, evacuation order or route-safety record was found or claimed.
