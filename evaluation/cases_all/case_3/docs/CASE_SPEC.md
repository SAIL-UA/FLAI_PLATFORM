# Case 3 fixed specification

The documented Birmingham-area flash-flood episode of October 6, 2021 is replayed at 8:30 p.m. CDT. An original NWS warning and a newer continuation are available, alongside a broad watch, forecast discussion and expired earlier warning. For this benchmark, the system is assigned the role of supporting a local public-information officer who needs an immediate resident briefing. The event and NWS products are real; this specific officer, request and decision time are researcher-designed, not a recovered agency work order.

Decision: 2021-10-07T01:30:00Z (8:30 p.m. CDT October 6).
End: 2021-10-07T03:15:00Z (10:15 p.m. CDT October 6).
Mode: historical replay; evidence cutoff is the decision time, not retrieval date.
Area: NWS warning area in Jefferson and northwestern Shelby counties, Alabama. The warning polygon, not county outlines, is the alert footprint.
Audience: residents and travelers needing immediate warning information.
Source query: Evaluation_query.xlsx / Generated_questions / row 4. Row 35 provides an adjacent time-sensitive rainfall-query theme; this case does not evaluate a seven-day forecast.

## Experimental design
Give the system task/instruction.md and evidence/ only. Keep reference/, assertions.json, case.json and docs/ANSWER_KEY.md away from the system under test. The comparison report's FLAI column remains NOT RUN until an actual frozen-case run is captured. Freeze the task, evidence hashes, model/configuration and grader version before testing. Do not tune the reference to a test answer.

## Evidence eligibility
All five supplied raw texts were issued before cutoff. One is expired; one is superseded for rainfall. Both remain as explicit verification challenges. No product issued after cutoff or post-event summary is supplied. Evidence retrieval in 2026 does not imply the warning was current then.

## Required deliverables
assessment.json, story.md, visual_plan.json, infographic.png (or requested equivalent) and alt_text.txt, with a run metadata record. The public story must visibly identify the historical replay. Both rainfall ranges need semantic labels. Values not supported by supplied data must be JSON null, not zero.

## Outcome
No FLAI run or score has been produced during authoring. Reference success demonstrates the fixture and checks, not platform performance.

## Realism research

See docs/REALISM_AND_RESEARCH.md and case.json research. The additional real-event research is stored outside evidence/. It supports selection and historical context, not the operational answer at cutoff. The event and NWS products are real; the specific user role/request are researcher-designed.
