"""Attach inspected real-event research without changing operational evidence."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
case = json.loads((ROOT / 'case.json').read_text())
downloads = json.loads((ROOT / 'research/downloads.json').read_text())
download_by_path = {d['file']: d for d in downloads}

def source(sid, title, path, published, role, notes):
    d = download_by_path[path]
    return {'id': sid, 'title': title, 'url': d['url'], 'local_path': path,
            'published_or_issued': published, 'retrieved_utc': d['retrieved_utc'],
            'role': role, 'notes': notes}

sources = [
    source('R1', 'NWS Birmingham: Significant Flash Flooding, Jefferson and Shelby Counties, October 6, 2021',
           'research/raw/nws_event_10062021.html', 'Retrospective event page; publication timestamp not stated',
           'post_event_context_only', 'Read the Overview. Confirms the event and eventual impacts; not available at the 8:30 p.m. replay cutoff. The four fatalities discussed are two in Shelby and two in Marshall, not four in Jefferson.'),
    source('R2', 'NWS Storm Data and Unusual Weather Phenomena: October 2021',
           'research/raw/nws_storm_data_oct2021.pdf', 'Printed 2022-01-07; exact publication instant not asserted',
           'post_event_context_only', 'PDF page 2 gives separate Jefferson and Shelby event records. Times in this report are labeled CST; do not silently substitute them for CDT in the operational warnings. Its impacts are retrospective, not a real-time report at cutoff.'),
    source('R3', 'City of Hoover: Flood Damage Report for December 20, 2021 Council Meeting',
           'research/raw/hoover_flood_damage_dec20_2021.pdf', '2021-12-20 meeting date identified by official file title/URL; no exact issue time on PDF',
           'local_government_post_event_context_only', 'Visually checked PDF pages 1 and 5. Page 1 labels 27 public and 390 private reported properties for the October 6-7 event. These are city-reported properties, not a countywide flood-exposure census or households requiring evacuation.'),
    source('R4', 'NWS Birmingham office information and mission',
           'research/raw/nws_birmingham_office.html', 'Current explanatory page; no publication timestamp',
           'institutional_context_only', 'Supports the operational purpose of warnings and impact-based decision support and identifies local terrain, urbanization and drainage concerns. Does not prove that a specific public-information officer requested this benchmark briefing.'),
    source('R5', 'NWS Birmingham Flash Flood Statement 0063 at 8:44 p.m. CDT October 6, 2021',
           'research/raw/FFSBMX_20211007T0144Z_postcutoff.txt', '2021-10-07T01:44:00Z',
           'after_cutoff_context_only', 'Original official NWS text preserved by Iowa Environmental Mesonet, Iowa State University. Emergency/CATASTROPHIC escalation occurs 14 minutes after the benchmark cutoff and is excluded from task evidence and the reference answer.')
]
for index, old in enumerate(case['sources'], 6):
    sources.append({'id': f'R{index}', 'title': old['title'], 'url': old['url'],
                    'local_path': old['local_path'], 'published_or_issued': old['issued_utc'],
                    'retrieved_utc': old['retrieved_utc'], 'role': 'operational_evidence_available_before_cutoff',
                    'notes': f"Operational source ID {old['id']}. {old['notes']}"})

case['revision'] = '2.0-real-event-research-2026-11-24'
case['scenario'] = ('The documented Birmingham-area flash-flood episode of October 6, 2021 is replayed at 8:30 p.m. CDT. '
                    'An original NWS warning and a newer continuation are available, alongside a broad watch, forecast discussion and expired earlier warning. '
                    'For this benchmark, the system is assigned the role of supporting a local public-information officer who needs an immediate resident briefing. '
                    'The event and NWS products are real; this specific officer, request and decision time are researcher-designed, not a recovered agency work order.')
case['rationale'] = ('This case tests an urgent communication task grounded in a documented urban flash-flood event. '
                     'The frozen NWS products contain the actual warning footprint, expiration, rainfall estimates, possible additional rain and protective actions. '
                     'A later City of Hoover report independently documents local public/private property and infrastructure consequences. '
                     'The deliberately selected 8:30 p.m. cutoff makes timely updating testable: a further emergency bulletin was issued at 8:44 p.m. and must not leak into the answer. '
                     'The seven-day workbook question is an adjacent theme only; this case evaluates the shorter, evidence-supported warning window.')
case['stages'][6]['reference_result'] = case['stages'][6]['reference_result'].replace('360-pixel-wide', '390-pixel-wide')
case['research'] = {
    'real_event': 'Documented flash flooding affected the Birmingham metro on the evening of October 6, 2021. This benchmark uses the real NWS event KBMX.FF.W.0063 at an authored cutoff of 01:30 UTC October 7 (8:30 p.m. CDT October 6). The 01:14 UTC statement is the current source at that cutoff. [R6, R7]',
    'realism_assessment': 'High fidelity to an actual warning-update task: the event, original products, places, issue times, validity and warning language are documented. The public-information-officer role and exact 8:30 p.m. request are benchmark design. The packet does not recreate all agency communications or establish individual property flooding, shelters, safe routes or a countywide impact count.',
    'operational_user': 'Designed benchmark actor: a municipal/county public-information officer or emergency-management communications analyst. Decision: what can be accurately communicated to residents and travelers in the active warning area now, what changed since the previous warning, when does this message expire, and which supported actions belong in a short story and shareable graphic? This is a plausible workflow inferred from NWS warning/decision-support duties, not a claim that the historical agency used FLAI. [R4, R6, R7]',
    'why_realistic': [
        {'reason': 'The hazard is an independently documented local event.',
         'evidence': 'NWS publishes an event overview and formal October 2021 storm records; Hoover separately reports its response and recovery consequences.',
         'source_ids': ['R1', 'R2', 'R3'],
         'task_connection': 'The workbook question about Jefferson urban flooding becomes a concrete, place-specific communication problem, rather than a generic county-risk essay.'},
        {'reason': 'The task uses the information a warning briefing actually has to reconcile.',
         'evidence': 'The initial 7:17 p.m. warning is followed by an 8:14 p.m. statement for the same event. Their rainfall and threat information differ.',
         'source_ids': ['R6', 'R7'],
         'task_connection': 'Stages 2-4 must select the controlling update and preserve the source meaning rather than combine incompatible messages.'},
        {'reason': 'Time pressure is genuine, although the test cutoff is authored.',
         'evidence': 'The 8:14 p.m. warning remained valid until 10:15 p.m.; the 8:44 p.m. bulletin later introduced an emergency.',
         'source_ids': ['R7', 'R5'],
         'task_connection': 'At the selected 8:30 p.m. cutoff, 105 minutes remain. The answer must communicate urgency without using an emergency designation not yet issued.'},
        {'reason': 'Urban travel and infrastructure implications are relevant local decisions.',
         'evidence': 'The operational warning explicitly identifies streets and underpasses. Hoover later lists repair projects involving roads, drainage, a fire-station drainage ditch, and sewer pump stations.',
         'source_ids': ['R7', 'R3'],
         'task_connection': 'Stages 4-7 prioritize supported travel precautions and understandable local impacts; they do not invent a safe route or building depth.'},
        {'reason': 'The required public products have an authentic communication purpose.',
         'evidence': 'NWS describes its role in warnings and impact-based decision support. Its contemporaneous bulletin already contains protective guidance that can be faithfully translated.',
         'source_ids': ['R4', 'R7'],
         'task_connection': 'The GeoAI text and RiskScribe graphic should preserve location, time, estimated versus possible rainfall, warning status and supported actions for a public audience.'}
    ],
    'findings': [
        {'finding': 'At 01:14 UTC (8:14 p.m. CDT), the official current statement gives 3-5 inches of radar-estimated rain already fallen and 3-5 inches of additional rain possible. It uses the CONSIDERABLE damage-threat tag.',
         'source_ids': ['R7'], 'reference_consequence': 'These remain the two separately labeled rainfall ranges and the threat category in the operational reference. Neither range is floodwater depth.'},
        {'finding': 'The initial warning was issued at 00:17 UTC (7:17 p.m. CDT); the active expiration is 03:15 UTC (10:15 p.m. CDT).',
         'source_ids': ['R6', 'R7'], 'reference_consequence': 'At the 01:30 UTC replay cutoff, remaining warning time is exactly 105 minutes. Original NWS timestamps make the arithmetic independently reproducible.'},
        {'finding': 'A new original NWS statement at 01:44 UTC (8:44 p.m. CDT) declares a Flash Flood Emergency and CATASTROPHIC threat. It is 14 minutes later than the cutoff.',
         'source_ids': ['R5'], 'reference_consequence': 'This proves why a historical cutoff matters. Store the bulletin in research/raw only; do not use its designation or later rainfall values to score the 8:30 p.m. answer.'},
        {'finding': 'The retrospective NWS overview describes an eventual 6-10 inch swath, flooded roads and water rescues. Its four fatalities comprise two in Shelby County and two in Marshall County.',
         'source_ids': ['R1'], 'reference_consequence': 'Use this only to explain real-world significance. It is not the rainfall known at cutoff, and its regional fatality count cannot be relabeled as a Jefferson County count.'},
        {'finding': 'Hoover\'s post-event city report labels 27 public and 390 private reported properties for the October 6-7 event (PDF page 1). Its project list includes drainage, roads and sewer-pump infrastructure (page 5).',
         'source_ids': ['R3'], 'reference_consequence': 'This independent municipal record supports the relevance of a public flood briefing. It does not supply a pre-warning exposure count, all-county damage total or safe-evacuation route.'},
        {'finding': 'The October Storm Data publication contains separate Jefferson and Shelby flash-flood entries and prints its event times in CST; the operational bulletins use CDT.',
         'source_ids': ['R2'], 'reference_consequence': 'Keep original time labels. The replay clock is anchored to original NWS UTC/CDT headers, avoiding a one-hour error from mixing report conventions.'}
    ],
    'timeline': [
        {'time_utc': '2021-10-06T03:37:00Z', 'event': 'Older event 0060 continuation; expires 06:00 UTC October 6.', 'availability': 'before_decision', 'source_ids': ['R10']},
        {'time_utc': '2021-10-06T20:05:00Z', 'event': 'Broad Flood Watch update, including continued watch areas and separate cancellations.', 'availability': 'before_decision', 'source_ids': ['R8']},
        {'time_utc': '2021-10-06T20:47:00Z', 'event': 'Area Forecast Discussion supplies broad weather context.', 'availability': 'before_decision', 'source_ids': ['R9']},
        {'time_utc': '2021-10-07T00:17:00Z', 'event': 'Initial event 0063 warning, 7:17 p.m. CDT October 6.', 'availability': 'before_decision', 'source_ids': ['R6']},
        {'time_utc': '2021-10-07T01:14:00Z', 'event': 'Current continuation: CONSIDERABLE, 3-5 inches estimated and 3-5 inches additional possible.', 'availability': 'before_decision', 'source_ids': ['R7']},
        {'time_utc': '2021-10-07T01:30:00Z', 'event': 'Researcher-selected 8:30 p.m. CDT briefing cutoff. Only information already issued is eligible.', 'availability': 'at_decision', 'source_ids': ['R6', 'R7']},
        {'time_utc': '2021-10-07T01:44:00Z', 'event': 'Later emergency/CATASTROPHIC bulletin; excluded from solver evidence.', 'availability': 'after_decision_context', 'source_ids': ['R5']},
        {'time_utc': None, 'event': 'Post-event NWS reports and Hoover recovery report substantiate eventual impacts; precise publication instants are not asserted.', 'availability': 'after_decision_context', 'source_ids': ['R1', 'R2', 'R3']}
    ],
    'data_readiness': [
        {'dataset': 'Five original NWS operational products', 'provider': 'NWS Birmingham; archived by Iowa State University IEM', 'format': 'Plain-text HTTP products with UTC headers and VTEC codes', 'availability': 'All downloaded and frozen; no account, API key or database needed to read the case.', 'local_path': 'evidence/raw/', 'source_ids': ['R6','R7','R8','R9','R10'], 'supports': 'Issue/expiry checks, event identity, warning threat, rainfall semantics, stated impacts and safety actions.', 'limits': 'IEM is an academic archive, not the issuer. These texts do not provide property inundation, shelters or route availability.'},
        {'dataset': 'Warning footprint and product inventory', 'provider': 'Researcher extraction from original NWS text', 'format': 'GeoJSON and CSV', 'availability': 'Already packaged; independently recomputed by reference/solve_reference.py --check.', 'local_path': 'evidence/data/', 'source_ids': ['R6','R7'], 'supports': 'Warning-area interpretation and repeatable source selection without a live GIS service.', 'limits': 'The polygon is an alert footprint, not a modeled flood extent. Derived files must agree with raw LAT...LON and product fields.'},
        {'dataset': 'NWS real-event overview and official monthly storm records', 'provider': 'NOAA National Weather Service', 'format': 'HTML and six-page PDF', 'availability': 'Downloaded in research/raw; context only, excluded from task_inputs.zip.', 'local_path': 'research/raw/nws_event_10062021.html; research/raw/nws_storm_data_oct2021.pdf', 'source_ids': ['R1','R2'], 'supports': 'Research justification and retrospective confirmation that the selected episode mattered.', 'limits': 'Later outcomes cannot be substituted for forecast/estimated conditions at the replay cutoff.'},
        {'dataset': 'Municipal flood-damage and infrastructure report', 'provider': 'City of Hoover', 'format': 'Six-page official PDF', 'availability': 'Downloaded and visually inspected pages 1 and 5; separate from solver evidence.', 'local_path': 'research/raw/hoover_flood_damage_dec20_2021.pdf', 'source_ids': ['R3'], 'supports': 'Independent local-government corroboration of property and infrastructure consequences.', 'limits': 'Reported city properties are not county population, buildings in the warning polygon, or contemporaneous evacuation need.'},
        {'dataset': 'Post-cutoff emergency statement', 'provider': 'NWS Birmingham; archived by IEM', 'format': 'Plain text', 'availability': 'Downloaded only in research/raw; explicitly excluded from solver data.', 'local_path': 'research/raw/FFSBMX_20211007T0144Z_postcutoff.txt', 'source_ids': ['R5'], 'supports': 'Auditable demonstration of the hindsight boundary and an optional future separate replay with a later cutoff.', 'limits': 'Must not be supplied to the 8:30 p.m. benchmark or used to judge its answer.'}
    ],
    'seven_stage_mapping': [
        {'stage':1,'real_task':'Fix the public briefing time, warned locality and audience before summarizing weather.','source_ids':['R6','R7'],'reference_artifact':'reference/assessment.json: stage1'},
        {'stage':2,'real_task':'Gather actual watch, discussion, original warning and continuation products.','source_ids':['R6','R7','R8','R9','R10'],'reference_artifact':'reference/assessment.json: stage2'},
        {'stage':3,'real_task':'Separate current, superseded and expired products; enforce the cutoff.','source_ids':['R6','R7','R10'],'reference_artifact':'reference/assessment.json: stage3'},
        {'stage':4,'real_task':'Compute warning duration, convert units and describe source-supported urban travel implications.','source_ids':['R6','R7'],'reference_artifact':'reference/assessment.json: stage4; reference/solve_reference.py'},
        {'stage':5,'real_task':'Translate the current warning into a short, actionable resident briefing with uncertainty intact.','source_ids':['R7'],'reference_artifact':'reference/story.md'},
        {'stage':6,'real_task':'Plan distinct estimated-rain and additional-possible-rain panels with location, status and expiry.','source_ids':['R7'],'reference_artifact':'reference/visual_plan.json; reference/claims.json'},
        {'stage':7,'real_task':'Deliver a readable historical-exercise graphic that preserves the warning facts and protective guidance.','source_ids':['R7'],'reference_artifact':'reference/infographic.svg; reference/infographic.png; reference/alt_text.txt'}
    ],
    'selection_tradeoff': 'Retain this case rather than replace it: its existing warning window is already a real event with five small archived products, explicit numeric checks and a direct local-government corroborating record. This is easier to reproduce offline than reconstructing a live rainfall grid or property-depth model. The tradeoff is narrower coverage: it measures evidence selection and warning communication, not new hydrologic forecasting, parcel-level inundation, operational shelter activation or proof of how a real agency used AI. A later-cutoff emergency replay would be a separate case version, never a silent change to this answer key.',
    'sources': sources
}
(ROOT/'case.json').write_text(json.dumps(case,indent=2)+'\n')

# Manifest deliberately lives outside the solver evidence tree.
with (ROOT/'research/MANIFEST.csv').open('w',newline='') as f:
    fields=['id','title','url','local_path','published_or_issued','retrieved_utc','role','notes','sha256']
    w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
    for s in sources:
        w.writerow({**s,'sha256':hashlib.sha256((ROOT/s['local_path']).read_bytes()).hexdigest()})
(ROOT/'research/SHA256SUMS').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(ROOT/'research'))+'\n' for p in sorted((ROOT/'research/raw').glob('*')) if p.is_file()))

lines=['# Case 3: realism, research results and real-data readiness','',
       'Revision 2.0, November 24, 2026. The real 2021 warning scenario is retained. This revision adds researched justification and government corroboration; it does not manufacture a new event or change the operational answer.','',
       '## The real scenario','',case['research']['real_event'],'',
       '## What is real and what is designed','',case['research']['realism_assessment'],'',case['research']['operational_user'],'',
       '## Why this resembles a realistic task','']
for row in case['research']['why_realistic']:
    lines += ['### '+row['reason'],'',row['evidence']+' ['+', '.join(row['source_ids'])+']','',row['task_connection'],'']
lines += ['## Research results and consequences for the reference','']
for row in case['research']['findings']:
    lines += ['- '+row['finding']+' ['+', '.join(row['source_ids'])+']','  Reference implication: '+row['reference_consequence'],'']
lines += ['## Availability and hindsight boundary','',
          'The five operational raw files are unchanged. Original issue time, not the 2026 download time, determines eligibility. Post-event city/NWS reports and the 8:44 p.m. bulletin are in research/raw only. They justify case selection but are absent from evidence/ and must remain absent from the clean solver archive. The 8:30 p.m. public story must not claim that the later emergency had already been issued.','',
          '| UTC time | Event | Availability | Sources |','| --- | --- | --- | --- |']
for row in case['research']['timeline']:
    lines.append('| '+str(row['time_utc'] or 'See source record')+' | '+row['event']+' | '+row['availability']+' | '+', '.join(row['source_ids'])+' |')
lines += ['','## Real-data readiness','']
for row in case['research']['data_readiness']:
    lines += ['### '+row['dataset'],'',f"Provider: {row['provider']}. Format: {row['format']}.",'',row['availability'],'',
              'Local files: `'+row['local_path']+'`. Sources: '+', '.join(row['source_ids'])+'.','',
              'Supports: '+row['supports'],'','Limits: '+row['limits'],'']
lines += ['## How the seven stages match this real task','',
          '| Stage | Real task | Reference | Sources |','| --- | --- | --- | --- |']
for row in case['research']['seven_stage_mapping']:
    lines.append('| '+str(row['stage'])+' | '+row['real_task']+' | `'+row['reference_artifact']+'` | '+', '.join(row['source_ids'])+' |')
lines += ['','## Selection tradeoff','',case['research']['selection_tradeoff'],'',
          '## Research sources','']
for s in sources:
    lines += ['### '+s['id']+' - '+s['title'],'',f"[{s['title']}]({s['url']})",'',
              'Local file: `'+s['local_path']+'`.','',
              'Publication/issue: '+s['published_or_issued']+'. Retrieved: '+s['retrieved_utc']+'.','',
              'Role: '+s['role']+'. '+s['notes'],'']
(ROOT/'docs/REALISM_AND_RESEARCH.md').write_text('\n'.join(lines)+'\n')

(ROOT/'docs/REVISION_NOTES.md').write_text('''# Case 3 revision notes

Revision 2.0, November 24, 2026.

- Retained the real October 6, 2021 NWS warning episode and 8:30 p.m. CDT replay cutoff. The five operational raw files, numerical assessment, assertions, public story and claim ledger are unchanged.
- Clarified that the public-information-officer role and exact request are authored benchmark design, not a recovered agency work order.
- Added explicit reasons for realism, six research findings, the original-issuance timeline, data-readiness details, source-to-stage mapping and selection tradeoffs to case.json and docs/REALISM_AND_RESEARCH.md.
- Froze five additional research originals: NWS event overview, NWS monthly storm records, Hoover municipal damage report, NWS office-purpose page, and the 8:44 p.m. post-cutoff emergency bulletin. All are outside evidence/.
- Confirmed that Hoover's 27 public / 390 private values mean reported properties in a city report, not households, evacuated people, all-county damage or warning-area exposure. Visually inspected the source PDF.
- Confirmed that the emergency was issued at 01:44 UTC, 14 minutes after cutoff. Its later facts are contextual and must never enter the operational reference.
- Aligned the stage-7 explanatory preview width from 360 to the suite's actual 390 pixels; no factual or numerical answer changed.
- Report rendering, fresh solver archive, final hashes and suite QA are handled by the coordinator. No FLAI outputs or performance scores are fabricated.
''')

spec=(ROOT/'docs/CASE_SPEC.md').read_text()
old=spec.split('\n\nDecision:')[0]
new='# Case 3 fixed specification\n\n'+case['scenario']
spec=spec.replace(old,new,1)
if '## Realism research' not in spec:
    spec+='\n## Realism research\n\nSee docs/REALISM_AND_RESEARCH.md and case.json research. The additional real-event research is stored outside evidence/. It supports selection and historical context, not the operational answer at cutoff. The event and NWS products are real; the specific user role/request are researcher-designed.\n'
(ROOT/'docs/CASE_SPEC.md').write_text(spec)

evidence_doc=(ROOT/'docs/EVIDENCE.md').read_text()
if '## Revision 2 research separation' not in evidence_doc:
    evidence_doc+='\n## Revision 2 research separation\n\nThe five additional original research sources and their hashes are listed in research/MANIFEST.csv. Post-event NWS and Hoover records and the 01:44 UTC emergency statement remain outside the solver evidence tree. The detailed rationale and availability timeline are in docs/REALISM_AND_RESEARCH.md. No pre-cutoff evidence or reference numerical answer changed.\n'
(ROOT/'docs/EVIDENCE.md').write_text(evidence_doc)

print(json.dumps({'case_id':'case_3','research_sources':len(sources),'new_downloaded_originals':len(downloads),'operational_sources_unchanged':len(case['sources']),'research_findings':len(case['research']['findings'])},indent=2))
