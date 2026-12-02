# Case 4: Selma's actual March 2020 river flood

Version 2.0-real-events replaces the quiet November snapshot with a documented active NWS Flood Warning.

case_4_step_by_step.pdf introduces the real event, research, seven reference stages and pending FLAI comparison. docs/REALISM_AND_RESEARCH.md explains why this task is realistic, governmental findings, source links, data readiness and limitations. task/instruction.md is the scored prompt.

The historical decision is 5 a.m. CST March 6, 2020; the 96-hour window ends 6 a.m. CDT March 10. Three original NWS products give 46.1 ft observed, 45 ft flood stage, minor flooding occurring and near 51.5 ft/moderate flooding forecast with possible additional rises. Individual property safety is not established.

Deploy only task/ and evidence/. Keep research/, reference/, assertions.json, authoring/ and answer keys evaluator-only. IEM is the university archive host of official NWS text. Later government sources corroborate the event and operational task class without entering the historical solver packet.

build_case.py rebuilds extracts and written reference materials from local frozen bytes, without network access or FLAI execution. The shared parent builder renders images/PDFs and packages inputs. Actual FLAI results are NOT RUN until saved outputs are supplied.
