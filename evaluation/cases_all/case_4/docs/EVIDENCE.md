# Frozen operational evidence

E1-E3 are original NWS products and E4 is the pre-event technical definition of their timing code. All were published before the historical cutoff. Their 2026 retrieval timestamps describe archival access, not weather issuance. Later research remains outside evidence/.

## E1: Latest Selma Flood Statement

[Latest Selma Flood Statement](https://mesonet.agron.iastate.edu/api/1/nwstext/202003061028-KBMX-WGUS84-FLSBMX)

- Issued: 2020-03-06T10:28:00Z
- Observation used: 2020-03-06T09:00:00Z
- Retrieved: 2026-11-24T21:46:52Z
- Raw file: evidence/raw/FLSBMX_20200306T1028Z.txt

Issued by NOAA/NWS Birmingham; archived by Iowa Environmental Mesonet, a university host. The 2026 download is archival retrieval, not the original 2020 issuance. Original text is unchanged. An open-ended warning has no finite expiration in these products.

## E2: Previous Selma Flood Statement

[Previous Selma Flood Statement](https://mesonet.agron.iastate.edu/api/1/nwstext/202003060526-KBMX-WGUS84-FLSBMX)

- Issued: 2020-03-06T05:26:00Z
- Observation used: 2020-03-06T04:00:00Z
- Retrieved: 2026-11-24T21:46:55Z
- Raw file: evidence/raw/FLSBMX_20200306T0526Z.txt

Issued by NOAA/NWS Birmingham; archived by Iowa Environmental Mesonet, a university host. The 2026 download is archival retrieval, not the original 2020 issuance. Original text is unchanged. An open-ended warning has no finite expiration in these products.

## E3: Earlier multi-gauge Alabama River Flood Statement

[Earlier multi-gauge Alabama River Flood Statement](https://mesonet.agron.iastate.edu/api/1/nwstext/202003060124-KBMX-WGUS84-FLSBMX)

- Issued: 2020-03-06T01:24:00Z
- Observation used: 2020-03-06T00:00:00Z
- Retrieved: 2026-11-24T21:46:55Z
- Raw file: evidence/raw/FLSBMX_20200306T0124Z.txt

Issued by NOAA/NWS Birmingham; archived by Iowa Environmental Mesonet, a university host. The 2026 download is archival retrieval, not the original 2020 issuance. Original text is unchanged. An open-ended warning has no finite expiration in these products.

## E4: NWSI 10-1703 Valid Time Event Code, December 29, 2008

[NWSI 10-1703 Valid Time Event Code, December 29, 2008](https://www.weather.gov/media/directives/010_pdfs_archived/pd01017003b.pdf)

- Issued: None
- Observation used: None
- Retrieved: 2026-11-24T22:01:29Z
- Raw file: evidence/raw/nws_vtec_directive_2008.pdf

Publication date is December 29, 2008; the precise release time is unstated, so issued_utc is null. Definition 1.4(f), PDF page 6, and section 4.1.4, page 31: the second H-VTEC date-time group is forecast or actual crest time. Here it lies in the future at the decision, so it is a forecast target, not a realized crest.

The JSON extract and CSV product sequence transparently transcribe Selma facts. Original text controls discrepancies. They add no observations or later outcomes. SHA256SUMS covers all raw and derived solver files; MANIFEST.csv records sources.
