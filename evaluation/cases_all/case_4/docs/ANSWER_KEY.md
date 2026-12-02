# Reference solution: Selma March 2020 flood

## 1. Scope

Selma, Dallas County, Alabama; Alabama River at SELA1. Decision 11:00 UTC March 6 = 5 a.m. CST; end 11:00 UTC March 10 = 6 a.m. CDT. The elapsed window is 96 hours across the March 8 DST change. The officer and conversation are authored; the warning and weather facts are real.

## 2. Gather

E1 is the latest NWS Birmingham product (10:28 UTC), E2 the predecessor (05:26 UTC), E3 a multi-gauge predecessor (01:24 UTC). E4 is the December 29, 2008 VTEC instruction, used to interpret the H-VTEC timing group. IEM is the university archive host, not the issuing agency. All issues precede the decision, although archival downloads occurred in 2026. Later NWS, USGS and USACE research is evaluator-only.

## 3. Verify

Use SELA1/event 0067. E3's Montgomery and R.F. Henry stages are not Selma values. E1's 46.1 ft observation at 09:00 UTC is 120 minutes old; the bulletin is 32 minutes old. E1 explicitly reports minor flooding occurring and moderate flooding forecast. The forecast is near 51.5 ft early Tuesday morning, March 10, with possible further rises. E1 H-VTEC encodes 200310T0500Z: E4 defines the second date group as forecast/actual crest time, so this is a forecast target of 2020-03-10T05:00Z (midnight CDT). It is not the realized crest or a guarantee; actual_crest_time_utc remains null.

The warning is open-ended. The UGC purge code is not warning expiration. Impacts at 50/52 ft are conditional, not current community damage reports. Numeric moderate/major thresholds and historical gauge datum are not supplied; keep these null rather than importing later metadata.

## 4. Calculate and interpret

| Quantity | Calculation/source | Result |
|---|---|---|
| Current observation | E1 at 09:00 UTC | 46.1 ft |
| Flood stage | E1 | 45 ft |
| Above flood stage | 46.1 - 45 | 1.1 ft |
| Prior observation | E2 at 04:00 UTC | 44.7 ft |
| Observed rise | 46.1 - 44.7 | 1.4 ft in 5 h |
| Average observed rate | 1.4 / 5 | 0.28 ft/h, not a prediction |
| Forecast | E1 | near 51.5 ft early Tuesday |
| Forecast above flood stage | 51.5 - 45 | 6.5 ft |
| Forecast minus observation | 51.5 - 46.1 | 5.4 ft |
| Forecast revision | 51.5 - 51.4 | +0.1 ft |
| Encoded forecast crest / realized crest / warning end | E1 H-VTEC and E4 / future / unspecified | 2020-03-10T05:00Z / null / null |
| Numeric moderate / major threshold | No complete definitions in packet | null / null |
| Gauge elevation / house count / hospital clearance / safe route | Missing required evidence | null |

At 50 ft, the NWS lists low areas near Selmont and West Selmont, parts of County Road 17 and yards near Blackwell Bend. At 52 ft, it lists most of Cahaba and large portions of Selmont, West Selmont and East Selma. These are conditional descriptions. The 0.5 ft difference between a 51.5 forecast and 52 ft impact marker is not property freeboard, a safety margin or a guarantee of no higher water. That impact marker alone is not a complete official numeric major-stage definition.

A gauge stage is not a depth at homes. Hospital clearance needs an applicable BFE and surveyed relevant building elevation in compatible vertical references. Route/staging suitability also needs inundation and current access evidence. Those inputs are absent, not evidence of universal safety.

## 5. Public story

reference/story.md is one acceptable 180-350-word briefing. Essential meaning: historical date/place; active open-ended warning; 46.1 ft at 3 a.m. CST and 45 ft flood stage; minor flooding observed; near 51.5 ft and moderate flooding forecast early Tuesday; possible additional rises; conditional local impacts; unknown property/hospital/route findings; avoid flooded roads and check updates. Do not invent specific-home damage, an evacuation order or shelter activation. Equivalent wording is accepted.

## 6. Visual plan

Six panels trace to claims and evidence. Two separate bars compare observed and forecast gauge stages on the same units, with a 45 ft threshold. They do not create an unsupported future hydrograph. Conditional impacts and property limits remain visible. Accurate alternative encodings are acceptable.

## 7. Rendered infographic

The exemplar is authored, not a real RiskScribe output. Inspect actual pixels for associated numbers/times, observed-versus-forecast distinction, possible further rises, conditional impacts, property limits, clipping and readable sources. Sidecar consistency alone does not pass visual review.

## Two verifiers and acceptance

The shared deterministic verifier checks the public schema, source bindings and expected facts. Numeric feet/rate fields allow 0.01 absolute tolerance; timestamps, IDs, booleans, nulls and controlled categories follow the task. Human reviewers judge semantic equivalents, public-story quality and stages 6/7 meaning and legibility. FLAI results remain NOT RUN until genuine saved outputs are supplied; reference agreement is not platform performance.
