This is a historical replay as of 2025-06-02T15:00:00Z. The goal was to test whether, across Alabama’s 67 counties, places with higher percentages of racial and ethnic minority residents (as ranked within Alabama in the CDC/ATSDR Social Vulnerability Index 2022) also had more reported Flood or Flash Flood events during 2020–2024 (NOAA NCEI Storm Events).

Method planned: use each county’s SVI 2022 Racial & Ethnic Minority Status percentile (state-based percentile, 0–1 scale). From the NOAA NCEI Storm Events Database, filter to Alabama, Event Types “Flood” and “Flash Flood,” with begin dates from 2020-01-01 through 2024-12-31. Count event records by county (county/zone type = County), then compute a Spearman rank correlation between minority percentile and the five-year event count.

Within this interface I could not retrieve the full county-by-county event tallies or the SVI percentile field values needed to run the calculation. As a result, I cannot state whether the relationship was positive, negative, or absent, nor identify which four counties recorded the most Flood/Flash Flood events during 2020–2024. This is not an estimate: it reflects missing data access here.

Why reported events are not the same as flood risk: Storm-event counts depend on where storms track, hydrology, and also on population density, infrastructure, and reporting practices. Urban counties can log more flash-flood reports than rural areas with similar rainfall. Thus, event counts are an imperfect proxy for hazard or exposure.

What you can do now: join SVI 2022 county data to NOAA NCEI Storm Events records for 2020–2024 as described above, run a Spearman test, and review outliers (for example, large urban or coastal counties). Pair the findings with gauges, rainfall, terrain, and land cover to understand drivers.

Sources (historical):
- CDC/ATSDR Social Vulnerability Index 2022 (dataset; issue time not applicable)
- NOAA National Centers for Environmental Information (NCEI) Storm Events Database, Flood and Flash Flood entries, 2020–2024 (dynamic dataset; issue time not applicable)