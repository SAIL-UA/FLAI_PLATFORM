# Frozen evidence and time roles

Decision cutoff: 2024-09-14T03:30:00Z. Source IDs below are the allowed registry. Operational NWS texts are archived pre-cutoff issuances; later research context is excluded. Static edition records and current general guidance have the historical-version limitations stated below. Retrieval is not issuance.

## REPLAY — Authored historical replay decision context
Local: `evidence/data/replay_context.json`.
URL: None
Issued: None; valid through: 2024-09-14T06:15:00Z; retrieved: None.
Benchmark-defined actor, cutoff and output request. This file does not invent weather, official actions or observed impacts.

## NWS_WARNING — NWS Birmingham Flash Flood Warning 0018: Dallas and neighboring counties
Local: `evidence/raw/FFWBMX_20240914T0316Z.txt`.
URL: https://mesonet.agron.iastate.edu/api/1/nwstext/202409140316-KBMX-WGUS54-FFWBMX
Issued: 2024-09-14T03:16:00Z; valid through: 2024-09-14T06:15:00Z; retrieved: 2026-11-24T21:47:40Z.
Issued by NWS Birmingham; original text preserved by Iowa Environmental Mesonet (university archive). Retrieval timestamp is bundle-collection completion, not weather issuance.

## EARLIER_WATCH — NWS Birmingham: Dallas Flood Watch cancellation earlier September 13
Local: `evidence/raw/FFABMX_20240913T0758Z.txt`.
URL: https://mesonet.agron.iastate.edu/api/1/nwstext/202409130758-KBMX-WGUS64-FFABMX
Issued: 2024-09-13T07:58:00Z; valid through: None; retrieved: 2026-11-24T21:47:40Z.
Issued by NWS Birmingham; original text preserved by Iowa Environmental Mesonet (university archive). Retrieval timestamp is bundle-collection completion, not weather issuance.

## LATER_WATCH — NWS Birmingham: afternoon Flood Watch extension for other counties
Local: `evidence/raw/FFABMX_20240913T1802Z.txt`.
URL: https://mesonet.agron.iastate.edu/api/1/nwstext/202409131802-KBMX-WGUS64-FFABMX
Issued: 2024-09-13T18:02:00Z; valid through: 2024-09-15T00:00:00Z; retrieved: 2026-11-24T21:47:40Z.
Issued by NWS Birmingham; original text preserved by Iowa Environmental Mesonet (university archive). Retrieval timestamp is bundle-collection completion, not weather issuance.

## NWS_AFD — NWS Birmingham evening Area Forecast Discussion
Local: `evidence/raw/AFDBMX_20240914T0136Z.txt`.
URL: https://mesonet.agron.iastate.edu/api/1/nwstext/202409140136-KBMX-FXUS64-AFDBMX
Issued: 2024-09-14T01:36:00Z; valid through: None; retrieved: 2026-11-24T21:47:40Z.
Issued by NWS Birmingham; original text preserved by Iowa Environmental Mesonet (university archive). Retrieval timestamp is bundle-collection completion, not weather issuance.

## SVI — CDC/ATSDR SVI 2022 United States county record: Dallas County, Alabama
Local: `evidence/raw/cdc_svi2022_dallas_county.json`.
URL: https://onemap.cdc.gov/onemapservices/rest/services/SVI/CDC_ATSDR_Social_Vulnerability_Index_2022_USA/FeatureServer/1/query?where=FIPS%3D%2701047%27&outFields=*&returnGeometry=false&f=pjson
Issued: None; valid through: 2022-12-31T23:59:59Z; retrieved: 2026-11-24T20:54:37.295758Z.
One feature, FIPS 01047. National county percentiles, 2018-2022 ACS estimates. Exact dataset publication instant unavailable; retrieve date is not the estimate date. This is the 2022 edition downloaded in 2026, not a byte-for-byte archived September 2024 API response; no event-time demographic update is inferred.

## SVI_META — CDC SVI 2022 county layer metadata
Local: `evidence/raw/cdc_svi2022_county_layer_metadata.json`.
URL: https://onemap.cdc.gov/onemapservices/rest/services/SVI/CDC_ATSDR_Social_Vulnerability_Index_2022_USA/FeatureServer/1?f=pjson
Issued: None; valid through: None; retrieved: 2026-11-24T20:54:37.538305Z.
Official field aliases and layer provenance. No operational valid time. This is the 2022 edition downloaded in 2026, not a byte-for-byte archived September 2024 API response; no event-time demographic update is inferred.

## SVI_DOC — CDC/ATSDR Social Vulnerability Index 2022 documentation
Local: `evidence/raw/cdc_svi2022_documentation.pdf`.
URL: https://svi.cdc.gov/map/data/docs/SVI2022Documentation_5.17.2024.pdf
Issued: None; valid through: None; retrieved: 2026-11-24T20:54:52.001582Z.
The document header says 5/7/2024; URL filename says 5.17.2024. Both precede the replay. Exact publication instant unavailable. Describes 2018-2022 ACS, national county rankings, 90% margins of error, and field denominators. Do not infer a release instant from a filename.

## FFG — NWS Flash Flood Guidance explanatory page
Local: `evidence/raw/nws_flash_flood_guidance.html`.
URL: https://www.weather.gov/ohrfc/ffg
Issued: None; valid through: None; retrieved: 2026-11-24T20:54:52.344369Z.
Explains FFG, not a current Alabama FFG value; Ohio RFC page supplies general methodology only. Publication time absent. Frozen current methodological/background page, not a verified snapshot of the September 2024 website. It supplies no event-time operational status.

## WARN — NWS Flood Watch, Warning and Advisory definitions
Local: `evidence/raw/nws_flood_watch_warning.html`.
URL: https://www.weather.gov/safety/flood-watch-warning
Issued: None; valid through: None; retrieved: 2026-11-24T20:54:52.766727Z.
General definitions, not an operational warning bulletin. Publication time absent. Frozen current methodological/background page, not a verified snapshot of the September 2024 website. It supplies no event-time operational status.

## SAFETY — NWS During a Flood
Local: `evidence/raw/nws_flood_during.html`.
URL: https://www.weather.gov/safety/flood-during
Issued: None; valid through: None; retrieved: 2026-11-24T20:55:08.321310Z.
General flood response actions, not evidence of an evacuation order. Publication time absent. Frozen current methodological/background page, not a verified snapshot of the September 2024 website. It supplies no event-time operational status.

## ACCESS — CDC Sheltering and Evacuating for people with disabilities
Local: `evidence/raw/cdc_accessible_transport.html`.
URL: https://www.cdc.gov/disability-emergency-preparedness/people-with-disabilities/sheltering-and-evacuating.html
Issued: None; valid through: None; retrieved: 2026-11-24T20:55:07.938419Z.
Page dated September 11, 2024, but exact time not asserted. Recommends identifying accessible emergency transportation ahead of time; availability is not guaranteed. Frozen current methodological/background page, not a verified snapshot of the September 2024 website. It supplies no event-time operational status.

## TX_DISTRACTOR — Dallas County Texas emergency management flood guidance
Local: `evidence/raw/dallas_texas_flood_guidance_distractor.html`.
URL: https://www.dallascounty.org/departments/hsem/be-prepared/threats/floods.php
Issued: None; valid through: None; retrieved: 2026-11-24T20:55:08.681503Z.
Dallas, Texas address. Reject as local authority for Dallas County, Alabama. No Alabama active warning or shelter can be inferred. Frozen current methodological/background page, not a verified snapshot of the September 2024 website. It supplies no event-time operational status.

## NWS_SAFETY_INDEX — NWS Flood Safety and Preparedness index
Local: `evidence/raw/nws_flood_safety.html`.
URL: https://www.weather.gov/safety/flood
Issued: None; valid through: None; retrieved: 2026-11-24T20:54:52.693139Z.
Optional background, not required to cite if SAFETY and WARN are used. No issuance or valid period. Frozen current methodological/background page, not a verified snapshot of the September 2024 website. It supplies no event-time operational status.
