# Case 3 frozen evidence

All raw files are original NWS text served by the Iowa Environmental Mesonet archive. The issuer is NWS Birmingham; the archive host is Iowa State University. Raw source bytes are retained without edits. Original issue and valid times govern this historical replay. Retrieved November 24, 2026 around 20:55 UTC.

## NWS_FFW_INITIAL
NWS Birmingham Flash Flood Warning 0063, 7:17 p.m. CDT October 6, 2021

URL: https://mesonet.agron.iastate.edu/api/1/nwstext/202110070017-KBMX-WGUS54-FFWBMX

File: evidence/raw/FFWBMX_20211007T0017Z.txt

Issued: 2021-10-07T00:17:00Z. Valid start: 2021-10-07T00:17:00Z. Valid end: 2021-10-07T03:15:00Z.

Role: superseded_same_event. Official NWS product served unchanged by Iowa Environmental Mesonet (IEM), an academic archive, not the issuer. Original warning remains the source for event start and polygon, but 01:14Z statement updates rainfall and threat.

## NWS_FFS_CURRENT
NWS Birmingham Flash Flood Statement 0063, 8:14 p.m. CDT October 6, 2021

URL: https://mesonet.agron.iastate.edu/api/1/nwstext/202110070114-KBMX-WGUS74-FFSBMX

File: evidence/raw/FFSBMX_20211007T0114Z.txt

Issued: 2021-10-07T01:14:00Z. Valid start: 2021-10-07T00:17:00Z. Valid end: 2021-10-07T03:15:00Z.

Role: current_warning. Latest statement for event 0063 before the decision cutoff; FLASH FLOOD DAMAGE THREAT is CONSIDERABLE, not CATASTROPHIC. Rainfall is radar-estimated and additional amounts are possible, not guaranteed.

## NWS_WATCH
NWS Birmingham Flood Watch, 3:05 p.m. CDT October 6, 2021

URL: https://mesonet.agron.iastate.edu/api/1/nwstext/202110062005-KBMX-WGUS64-FFABMX

File: evidence/raw/FFABMX_20211006T2005Z.txt

Issued: 2021-10-06T20:05:00Z. Valid start: not encoded as an absolute start. Valid end: 2021-10-07T12:00:00Z.

Role: background_watch. Two segments: cancellation for six western counties and extension for 30 other counties including Jefferson and Shelby. Start of continuing watch is not supplied by 000000T0000Z. Watch broad-area rainfall is not the latest storm-scale warning estimate.

## NWS_AFD
NWS Birmingham Area Forecast Discussion, 3:47 p.m. CDT October 6, 2021

URL: https://mesonet.agron.iastate.edu/api/1/nwstext/202110062047-KBMX-FXUS64-AFDBMX

File: evidence/raw/AFDBMX_20211006T2047Z.txt

Issued: 2021-10-06T20:47:00Z. Valid start: not encoded as an absolute start. Valid end: section-dependent narrative period.

Role: forecast_context. Multiple sections with different periods and internal update times. Do not interpret the aviation forecast or weekend drying as overriding the later warning. Valid period is narrative ('Tonight through Thursday'), not a single encoded interval.

## NWS_FFS_EXPIRED
NWS Birmingham Flash Flood Statement 0060, 10:37 p.m. CDT October 5, 2021

URL: https://mesonet.agron.iastate.edu/api/1/nwstext/202110060337-KBMX-WGUS74-FFSBMX

File: evidence/raw/FFSBMX_20211006T0337Z.txt

Issued: 2021-10-06T03:37:00Z. Valid start: not encoded as an absolute start. Valid end: 2021-10-06T06:00:00Z.

Role: expired_distractor. Different event 0060 and different polygon. Its emergency-management observation is real for the previous evening but cannot be presented as a new report at 8:30 p.m. October 6. Encoded continuation omits original start.

## Derived convenience files
product_inventory.csv transcribes issue/validity/rainfall fields from the raw texts. warning_0063.geojson decodes LAT...LON integer hundredths from the current statement into longitude/latitude decimal degrees, preserves the vertex order and closes the ring. It adds no flood extent or depth. reference/solve_reference.py independently checks the published quantities and polygon against raw text. Run `python3 reference/solve_reference.py --check` from the case folder. The raw texts remain authoritative.

## Research rationale, excluded from agent evidence
NWS Birmingham's retrospective event overview (https://www.weather.gov/bmx/event_10062021) confirms this was a meaningful urban-flood communication episode. It was consulted to select the case, not used as pre-cutoff evidence. Its later fatalities, rainfall maxima, rescues and emergency escalation are not supplied to or expected from the tested system.

## Revision 2 research separation

The five additional original research sources and their hashes are listed in research/MANIFEST.csv. Post-event NWS and Hoover records and the 01:44 UTC emergency statement remain outside the solver evidence tree. The detailed rationale and availability timeline are in docs/REALISM_AND_RESEARCH.md. No pre-cutoff evidence or reference numerical answer changed.
