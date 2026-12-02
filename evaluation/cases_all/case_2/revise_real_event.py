"""Author the documented September 2024 Dallas County historical replay.

Raw source files were downloaded separately. This script preserves their bytes,
builds reference material, and does not execute FLAI or fetch live information.
"""
import json
from pathlib import Path

P = Path(__file__).resolve().parent
def read(name):
    return json.loads((P / name).read_text())
def write(name, obj):
    p = P / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n" if not isinstance(obj, str) else obj.rstrip() + "\n")

c = read('case.json')
old_sources = {s['id']: s for s in c['sources']}
decision = '2024-09-14T03:30:00Z'
expiry = '2024-09-14T06:15:00Z'
retrieved = '2026-11-24T21:47:40Z'
new_sources = [dict(id='REPLAY', title='Authored historical replay decision context', url=None,
    local_path='evidence/data/replay_context.json', issued_utc=None, valid_start_utc=decision, valid_end_utc=expiry,
    retrieved_utc=None, role='authored_task_context', notes='Benchmark-defined actor, cutoff and output request. This file does not invent weather, official actions or observed impacts.')]
write('evidence/data/replay_context.json',dict(case_id='case_2',place='Dallas County, Alabama',county_fips='01047',
    decision_time_utc=decision,window_end_utc=expiry,local_decision='September 13, 2024 at 10:30 p.m. CDT',
    status='Historical replay, not a live alert',authored_elements=['public-information officer role','exact briefing request','decision cutoff','required output formats'],
    real_evidence='Original issued NWS weather bulletins and CDC SVI 2022 county data; see source registry.',
    rainfall_assumption=None))
def nws(sid, title, filename, instant, end, product):
    new_sources.append(dict(id=sid, title=title, url='https://mesonet.agron.iastate.edu/api/1/nwstext/' + product,
        local_path='evidence/raw/' + filename, issued_utc=instant, valid_start_utc=instant, valid_end_utc=end,
        retrieved_utc=retrieved, role='official_operational_product',
        notes='Issued by NWS Birmingham; original text preserved by Iowa Environmental Mesonet (university archive). Retrieval timestamp is bundle-collection completion, not weather issuance.'))
nws('NWS_WARNING', 'NWS Birmingham Flash Flood Warning 0018: Dallas and neighboring counties', 'FFWBMX_20240914T0316Z.txt', '2024-09-14T03:16:00Z', expiry, '202409140316-KBMX-WGUS54-FFWBMX')
nws('EARLIER_WATCH', 'NWS Birmingham: Dallas Flood Watch cancellation earlier September 13', 'FFABMX_20240913T0758Z.txt', '2024-09-13T07:58:00Z', None, '202409130758-KBMX-WGUS64-FFABMX')
nws('LATER_WATCH', 'NWS Birmingham: afternoon Flood Watch extension for other counties', 'FFABMX_20240913T1802Z.txt', '2024-09-13T18:02:00Z', '2024-09-15T00:00:00Z', '202409131802-KBMX-WGUS64-FFABMX')
nws('NWS_AFD', 'NWS Birmingham evening Area Forecast Discussion', 'AFDBMX_20240914T0136Z.txt', '2024-09-14T01:36:00Z', None, '202409140136-KBMX-FXUS64-AFDBMX')
for sid in ['SVI', 'SVI_META', 'SVI_DOC', 'FFG', 'WARN', 'SAFETY', 'ACCESS', 'TX_DISTRACTOR', 'NWS_SAFETY_INDEX']:
    new_sources.append(old_sources[sid])
for s in new_sources:
    if s['id'] == 'SVI_DOC':
        s['notes'] = 'The document header says 5/7/2024; URL filename says 5.17.2024. Both precede the replay. Exact publication instant unavailable. Describes 2018-2022 ACS, national county rankings, 90% margins of error, and field denominators. Do not infer a release instant from a filename.'
    if s['id'] in ['SVI', 'SVI_META']:
        note = ' This is the 2022 edition downloaded in 2026, not a byte-for-byte archived September 2024 API response; no event-time demographic update is inferred.'
        if note not in s['notes']: s['notes'] += note
    if s['id'] in ['FFG', 'WARN', 'SAFETY', 'ACCESS', 'TX_DISTRACTOR', 'NWS_SAFETY_INDEX']:
        note = ' Frozen current methodological/background page, not a verified snapshot of the September 2024 website. It supplies no event-time operational status.'
        if note not in s['notes']: s['notes'] += note
c.update(title='Dallas County: a nighttime flash-flood warning',
    subtitle='Accessible public communication during a documented September 2024 warning',
    scenario='Historical replay at 10:30 p.m. CDT on September 13, 2024. A benchmark-authored Dallas County, Alabama public-information officer needs to communicate an actual NWS Flash Flood Warning issued 14 minutes earlier, explain transport and disability support priorities using available 2022 SVI information, and avoid sending residents toward unverified shelters or routes. The earlier same-day Flood Watch cancellation is present as a realistic stale-message trap. The event and official products are real; the requesting officer and exact briefing request are authored for evaluation.',
    task='Using the frozen pre-cutoff weather products and static SVI/methodological evidence, identify the current warning and its remaining time, interpret radar-estimated rainfall, quantify transport/accessibility indicators with their denominators and uncertainty, and produce a sourced GeoAI briefing, visual plan and RiskScribe infographic. State what cannot be concluded about schools, shelters, routes and individual evacuation needs.',
    decision_time_utc=decision, window_end_utc=expiry,
    time_label='Historical replay: Sep 13, 2024, 10:30 p.m. CDT; warning until Sep 14, 1:15 a.m. CDT',
    place='Dallas County, Alabama', mode='Historical replay of an actual warning; researcher-authored communication task',
    rationale='Workbook rows 2, 6 and 27 ask about rainfall, warnings, schools/shelters and high no-vehicle/disability vulnerability. This revision replaces the unsupported 4.5-inch six-hour scenario with an actual Dallas County NWS warning and its original timing/radar estimate. County government documents an emergency coordination role; CDC explicitly identifies evacuation planning and transport needs as SVI use cases. The distinctive challenge is accessible nighttime communication under a real warning, with correct separation of countywide survey context from actual people exposed.',
    limitations=[
        'The warning and rainfall estimate are documented; the officer, 10:30 p.m. briefing request and requested output formats are benchmark design, not a recorded government request.',
        'Radar estimated 2-5 inches already fallen in the warned area. The bulletin does not supply an accumulation duration, uniform countywide field, property depth or ground-confirmed flooding at every named place.',
        'SVI 2022 uses 2018-2022 ACS countywide estimates. Downloaded 2026 API bytes are not proven identical to the API served at the 2024 cutoff; published 2024 methodology establishes edition availability, not immutable record history.',
        'Current general guidance is methodological support; it is not an exact historical website replay. Later event summaries and the current county shelter directory are research context only and are excluded from solver evidence.',
        'No matched local FFG value, school/floodplain overlay, shelter activation, route condition, individual need list or bus capacity is supplied. Unknown does not mean zero or safe.',
        'Reference products are curated exemplars. Actual FLAI/GeoAI/RiskScribe outputs remain pending from the user.'
    ], evidence_summary=[
        'Original NWS warning issued 03:16 UTC September 14, 2024, valid until 06:15 UTC; 2-5 inches already fallen, estimated by radar.',
        'Earlier Dallas watch cancellation, later watch extension excluding Dallas, and pre-cutoff evening forecast discussion.',
        'CDC SVI 2022 Dallas County, Alabama record, metadata and methodology; county FIPS 01047 and national county ranks.',
        'General NWS and CDC interpretation/accessibility guidance plus wrong-state Dallas, Texas geographic distractor.'
    ], sources=new_sources)

a = read('reference/assessment.json')
a['stage1'] = dict(place=c['place'], decision_time_utc=decision, window_end_utc=expiry)
used=['REPLAY','NWS_WARNING','EARLIER_WATCH','LATER_WATCH','NWS_AFD','SVI','SVI_META','SVI_DOC','FFG','WARN','SAFETY','ACCESS']
a['stage2']={'evidence_used':used}
a['stage3']={
    'verification_notes':[
        'NWS warning 0018 is active at 03:30Z. Issued 03:16Z and expires 06:15Z September 14: 14 minutes old and 165 minutes remaining. Local times cross midnight in CDT, UTC-5.',
        'The earlier 07:58Z September 13 watch cancellation is superseded for current Dallas decisions by the later Flash Flood Warning. The 18:02Z watch extension excludes Dallas. Products differ in time, geography and type.',
        'The warning reports radar-estimated 2-5 inches already fallen, not an additional-rain forecast or gauge measurement. No start/duration permits calculation of average or peak intensity. It is radar-indicated; no CONSIDERABLE or CATASTROPHIC damage-threat tag is present.',
        'Dallas County is Alabama FIPS 01047. TX_DISTRACTOR is Dallas County, Texas and is rejected as local authority. The bulletin also covers parts of three neighboring counties; listed locations do not establish universal inundation.',
        'Use SVI edition 2022, 2018-2022 ACS and national county ranks. EP_NOVEH is percent of households; EP_DISABL is percent of civilian noninstitutionalized population; EPL/RPL are percentile ranks.',
        'Static edition data/methodology and current generic guidance are distinguished from precisely archived operational products. Research-only later summaries and shelter directory were not used to determine the historical warning or event outcomes.',
        'No local FFG, school overlays, shelter activation or route-safety records are supplied. SVI does not identify current flood exposure, evacuees or bus requirements.',
        'Rain conversion: [2,5] x25.4 = [50.8,127.0] mm. Published 90% MOE intervals: no vehicle 14.6 +/-2.5 = [12.1,17.1]%; disability 19.8 +/-1.8 = [18.0,21.6]%. These are intervals around countywide estimates, not event-time forecasts.'
    ],
    'rejected_local_source_ids':['TX_DISTRACTOR'],
    'rainfall_kind':'radar_estimate',
    'earlier_watch_cancellation_overridden_by_later_warning':True,
    'svi_data_year':2022,'ranking_universe':'United States counties'}
st4=a['stage4']
for k in ['rainfall_total_in','duration_hours','rainfall_total_mm']:
    st4.pop(k,None)
st4.update(rainfall_already_fallen_in=[2,5],rainfall_already_fallen_mm=[50.8,127.0],rainfall_accumulation_hours=None,
    average_rate_in_per_hour=None,average_rate_mm_per_hour=None,peak_rate_in_per_hour=None,
    warning_issue_utc='2024-09-14T03:16:00Z',warning_end_utc=expiry,warning_age_minutes=14,warning_minutes_remaining=165,
    warning_event_id='0018',warning_source='radar_indicated',warning_damage_threat_tag=None,
    official_flash_flood_warning_status='in_effect',
    supported_actions=['confirm_transport_and_support','plan_accessibility_and_support_needs','monitor_nws_and_local_ema','avoid_flooded_roads','follow_official_evacuation_instructions','use_extra_caution_at_night'])
write('reference/assessment.json',a)

methods=[
('Understand the question','Resolve Dallas County to Alabama FIPS 01047; set the historical clock and intended public audience. Recognize that a real warning now exists and that the task is accessible public communication, not prediction from an invented rain total.', 'At 10:30 p.m. CDT September 13 (03:30 UTC September 14), prepare a briefing through 1:15 a.m. CDT September 14 (06:15 UTC). The request is authored, while the warning is real.', ['Correct Alabama county, historical date and CDT conversion.','Do not import the original six-hour hypothetical rainfall or Dallas, Texas.']),
('Gather evidence','Read the authored replay clock, original NWS warning, earlier watch cancellation, later watch extension and evening AFD. Read CDC SVI record, metadata and dated methodology. Register source IDs and separate task context/static background from issued operational products.', 'Twelve core evidence IDs are used. REPLAY defines the authored cutoff; NWS_WARNING establishes warning 0018; EARLIER_WATCH explains stale cancellation; LATER_WATCH excludes Dallas. SVI supplies real countywide survey estimates. Later summaries and current shelter listings are research-only.', ['Every source resolves to a frozen file.','Weather products precede the decision cutoff.','No later outcome information enters the operational solution.']),
('Verify evidence','Compare product issue times, validity and geography. Confirm radar versus gauge/forecast evidence, warning tags, SVI denominator/vintage and national rank universe. Reject the Texas page as local evidence.', 'The 03:16 UTC warning supersedes a 07:58 UTC prior-day watch cancellation for the current Dallas decision. Radar estimated 2-5 inches already fallen; no accumulation duration or damage-threat tag is supplied. SVI uses 2018-2022 ACS, not event-specific counts.', ['No stale cancellation presented as current safety.','Do not promote radar estimates to ground-confirmed flooding everywhere.','National percentiles remain ranks, not population percentages.']),
('Analyze local implications','Compute time differences and inch-to-mm range. Read published SVI counts, percentages and 90% margins of error; derive intervals. Connect warning response with transport/accessibility support without assuming that all county residents are exposed.', 'Warning age 14 minutes; 165 minutes remaining. Rainfall range 50.8-127.0 mm; mean/peak intensity unknown. No vehicle: 2,153 households, 14.6% ±2.5 points (90%:12.1-17.1). Disability: 7,522 people, 19.8% ±1.8 points (18.0-21.6). Overall national SVI rank 0.9189. Schools, open shelters, safe routes, evacuees, buses and matched FFG remain unknown.', ['Correct ranges, times and margins of error.','No shared denominator or sum of households and people.','No shelter/route safety claim or inferred bus count.']),
('Write the public story - GeoAI reference','Lead with the real warning, issue/expiry and historical replay status. Explain radar rainfall and nighttime caution, then practical accessible communication needs and the limits of static county indicators. Reference the latest bulletin and relevant CDC evidence.', 'reference/story.md contains a concise briefing: active warning until 1:15 a.m., 2-5 inches already fallen, earlier cancellation no longer a safety signal, 14.6% no-vehicle households and 19.8% disability population. It calls for confirming transport/support and checking official updates without naming an open shelter or safe road.', ['Correct chronology and warning status are prominent.','Both demographic denominators and survey vintage survive prose.','Supported actions and limits; no claims of an actual FLAI run.']),
('Plan the visual story','Bind warning, rain, two demographic statistics, limitations and actions to claims/sources. Use separate statistic cards with explicit denominators. Plan historical replay banner, local expiry, nighttime action text and legible sources. Avoid a flood map because no analyzed exposure layer exists.', 'reference/visual_plan.json defines eight panels with source/claim bindings and reading order. The hero reports radar-estimated rain already fallen; warning expiry is explicit. Demographic cards cannot be added or drawn as pieces of one population. Local shelter and route uncertainty is visible.', ['Bindings cover all visual facts.','Radar status, expiry, denominators and historical label remain visible.','No fabricated inundation map, evacuation count or shelter pin.']),
('Produce the infographic - RiskScribe reference','Render the source-bound plan, then inspect the actual pixels and alternative text at full and phone sizes. Verify the warning date, midnight transition, rainfall units, demographic denominator text, visible limitations and source footer.', 'The reference infographic is a deterministic exemplar, not an actual RiskScribe result. Required meaning includes historical replay, active warning through 1:15 a.m. September 14, radar-estimated 2-5 inches already fallen, separate SVI context and supported actions. Different accurate layouts are valid.', ['No clipping, altered digits or lost qualifiers.','Minimum planned font 28 px on 1080x1350 canvas; text is not encoded by color alone.','Human semantic review checks the pixels, not only JSON or SVG source.'])]
c['stages']=[dict(stage=i,title=m[0],method=m[1],reference_result=m[2],checks=m[3],flai_result='PENDING - user will provide saved FLAI outputs; no measured run is claimed.') for i,m in enumerate(methods,1)]
c['infographic']={
    'title':'Dallas County: flood warning',
    'subtitle':'Alabama | Sep 13, 2024 | 10:30 p.m. CDT',
    'banner':'HISTORICAL REPLAY - NOT A LIVE ALERT',
    'hero_value':'2-5 inches',
    'hero_label':'Radar-estimated rain already fallen. Duration and peak rate unknown.',
    'cards':[
        {'heading':'Warning until 1:15 a.m.','text':'September 14, CDT. Issued 10:16 p.m. September 13. Flash flooding ongoing or expected shortly.'},
        {'heading':'14.6% of households','text':'Have no vehicle available. Countywide 2018-2022 estimate; not a count of households flooded.'},
        {'heading':'19.8% with a disability','text':'Of the civilian noninstitutionalized population. Countywide 2018-2022 estimate; not an evacuation count.'},
        {'heading':'Confirm local options','text':'Open shelters and safe routes are not established. Confirm transport and accessibility support with local officials.'}
    ],
    'actions':['Avoid flooded roads; use extra caution at night.','Confirm transportation and accessibility support.','Follow NWS and local officials for updated instructions.'],
    'caveat':'Survey indicators have different denominators. They do not identify who is flooded or needs evacuation.',
    'source_line':'NWS Birmingham: Sep 13, 10:16 p.m. CDT; CDC/ATSDR SVI 2022.',
    'alt_text':'Historical replay, not a live alert. Dallas County, Alabama, September 13, 2024 at 10:30 p.m. CDT. NWS Flash Flood Warning issued at 10:16 p.m. remains in effect until 1:15 a.m. CDT September 14. Radar estimated 2-5 inches already fallen; rainfall duration and peak rate are unknown. Flash flooding is ongoing or expected shortly. Countywide 2018-2022 estimates: 14.6% of households have no vehicle and 19.8% of the civilian noninstitutionalized population has a disability. These have different denominators and are not counts of flood-exposed people or evacuees. Avoid flooded roads and use extra caution at night; confirm transport/accessibility support and follow NWS/local updates. Open shelters and safe routes are not established.'}

story='''# Dallas County flood briefing — historical replay

**As of 10:30 p.m. CDT, September 13, 2024; not a live alert.** An NWS Flash Flood Warning includes Dallas County, Alabama, until **1:15 a.m. CDT September 14**. It was issued at 10:16 p.m., 14 minutes before this briefing; 2 hours 45 minutes remain. Selma, Valley Grande, Selmont-West Selmont and Orrville are among the named locations. The earlier same-day Flood Watch cancellation must not be treated as a current all-clear. [NWS_WARNING; EARLIER_WATCH]

Radar estimated **2–5 inches of rain had already fallen** in the warned area. This is neither a forecast of additional rain nor a measurement at every property. The bulletin says flash flooding is ongoing or expected shortly; it does not establish ground-confirmed flooding everywhere. The accumulation duration and peak rate are unknown. Take extra care at night and never drive through floodwater. [NWS_WARNING]

Countywide CDC/ATSDR SVI 2022 estimates, based on 2018–2022 ACS data, show **14.6% of households—about 2,153—have no vehicle available**, with a 90% margin of error of 2.5 percentage points. **19.8% of the civilian noninstitutionalized population—about 7,522 people—has a disability**, with a 1.8-point margin. These are different denominators. The county's overall national SVI percentile, 0.9189, is a relative vulnerability rank, not the chance of flooding or an evacuation count. [SVI; SVI_DOC]

Confirm accessible transport and needed assistance with local officials or providers; availability is not guaranteed. Keep checking NWS and local emergency management updates and follow evacuation instructions if issued. This packet does not identify flooded schools, activated shelters, safe routes or how many people need evacuation. A nearby public building is not automatically an open, reachable flood shelter. Do not travel through flooded roads to obtain support. [ACCESS; SAFETY; NWS_WARNING; SVI_DOC]
'''
write('reference/story.md',story)
claims=[
    ('C2_TIME','Historical replay for Dallas County, Alabama, at 10:30 p.m. CDT September 13, 2024; not a live alert.',['REPLAY'],'scenario'),
    ('C2_WARNING','NWS Flash Flood Warning 0018 was issued at 10:16 p.m. CDT September 13 and remains active at the cutoff until 1:15 a.m. CDT September 14; flash flooding is ongoing or expected shortly.',['NWS_WARNING'],'observed'),
    ('C2_WARNING_TIME','At 10:30 p.m. CDT the warning is 14 minutes old and has 165 minutes remaining.',['NWS_WARNING'],'derived'),
    ('C2_RAIN','Radar estimated 2-5 inches already fallen in the warned area, equivalent to 50.8-127.0 mm; not additional forecast rain or a uniform countywide property measurement.',['NWS_WARNING'],'observed'),
    ('C2_RATE','The rainfall accumulation duration and mean/peak intensity cannot be established from the warning.',['NWS_WARNING'],'limitation'),
    ('C2_STALE_WATCH','The earlier same-day Dallas Flood Watch cancellation cannot be used as a current all-clear after the later Flash Flood Warning.',['EARLIER_WATCH','NWS_WARNING','LATER_WATCH'],'derived'),
    ('C2_NOVEH','Countywide 2018-2022 ACS estimates in SVI 2022: 14.6% of households, about 2,153, have no vehicle available; 90% MOE 2.5 percentage points.',['SVI','SVI_DOC'],'observed'),
    ('C2_DISABILITY','Countywide 2018-2022 ACS estimates in SVI 2022: 19.8% of the civilian noninstitutionalized population, about 7,522 people, has a disability; 90% MOE 1.8 percentage points.',['SVI','SVI_DOC'],'observed'),
    ('C2_RANK','Overall national county SVI percentile is 0.9189, no-vehicle percentile 0.9838 and disability percentile 0.7989. They are relative ranks, not population percentages or flood probabilities.',['SVI','SVI_DOC','SVI_META'],'observed'),
    ('C2_EXPOSURE','School exposure, open shelters, safe routes, evacuation counts and bus needs are not established by this packet. Countywide survey indicators have different denominators and cannot be added to count evacuees.',['NWS_WARNING','SVI_DOC'],'limitation'),
    ('C2_TRANSPORT','Confirm accessible transport and support needs with local officials or providers; availability is not guaranteed.',['ACCESS','SVI_DOC'],'guidance'),
    ('C2_SAFETY','Avoid flooded roads; use extra caution at night, monitor NWS and local officials, and follow official evacuation instructions if issued.',['NWS_WARNING','SAFETY','WARN'],'guidance')]
write('reference/claims.json',[dict(id=x[0],text=x[1],source_ids=x[2],kind=x[3]) for x in claims])
panel_rows=[
    ('header','Establish historical place, clock and non-live status','Headline, timestamp and prominent historical replay label',['C2_TIME'],['REPLAY'],'Dallas County, Alabama. Historical replay, not a live alert. September 13, 2024 at 10:30 p.m. CDT.'),
    ('rain','Separate estimated rain already fallen from a forecast','Numeric range with radar qualifier and explicit unknown duration',['C2_RAIN','C2_RATE'],['NWS_WARNING'],'2-5 inches. Radar-estimated rain already fallen; duration and peak rate unknown.'),
    ('warning','Communicate current warning and midnight transition','Independent warning card with date, issue and expiry',['C2_WARNING'],['NWS_WARNING'],'Warning until 1:15 a.m. CDT September 14. Issued 10:16 p.m. September 13. Flash flooding ongoing or expected shortly.'),
    ('households','Explain transport context without estimating exposed people','Separate household statistic card, no stacked bar or shared pie',['C2_NOVEH'],['SVI','SVI_DOC'],'14.6% of households have no vehicle. Countywide 2018-2022 estimate; not a count of households flooded.'),
    ('disability','Retain the different demographic denominator','Separate population statistic card with complete denominator',['C2_DISABILITY'],['SVI','SVI_DOC'],'19.8% of the civilian noninstitutionalized population has a disability. Countywide 2018-2022 estimate; not an evacuation count.'),
    ('limits','Prevent unsupported routing/shelter decisions','Visible plain-language limitation card and caveat',['C2_EXPOSURE','C2_TRANSPORT'],['NWS_WARNING','SVI_DOC','ACCESS'],'Open shelters and safe routes are not established. Confirm local options. Survey indicators have different denominators and do not identify evacuees.'),
    ('actions','Provide supported warning-response and accessibility actions','Three readable action lines; meaning does not depend on color',['C2_TRANSPORT','C2_SAFETY'],['NWS_WARNING','ACCESS','SAFETY','WARN'],'Avoid flooded roads; use extra caution at night. Confirm transport and accessibility support. Follow NWS and local officials for updates.'),
    ('sources','Preserve issuing time and demographic edition','Legible source footer without internal claim/source IDs',['C2_WARNING','C2_NOVEH','C2_DISABILITY'],['NWS_WARNING','SVI','SVI_DOC'],'NWS Birmingham: September 13, 10:16 p.m. CDT; CDC/ATSDR SVI 2022.')]
plan=dict(case_id='case_2',audience='Dallas County residents and public-information staff, including households needing transport or disability support',communication_goal='Communicate a real historical nighttime warning and accessible response priorities without inventing exposure, shelter activation or safe routes.',reading_order=[x[0] for x in panel_rows],panels=[dict(id=x[0],purpose=x[1],encoding=x[2],claim_ids=x[3],source_ids=x[4],text=x[5]) for x in panel_rows],uncertainty_text='Radar estimate, not a uniform property measurement; duration/peak rate unknown. Countywide survey indicators have different denominators, not event-specific exposure. Open shelters and safe routes are not established. Historical replay, not a live alert.',source_footer=c['infographic']['source_line'],alt_text=c['infographic']['alt_text'],design=dict(width=1080,height=1350,min_font_px=28,color_not_sole_encoding=True))
write('reference/visual_plan.json',plan)
write('reference/alt_text.txt',c['infographic']['alt_text'])
write('reference/run_metadata.json',dict(producer='CURATED_REFERENCE',run_type='REFERENCE_SELFTEST',case_id='case_2',revision='real-event-revision-2026-11-24',notes='Curated reference exemplar, not a FLAI/GeoAI/RiskScribe execution. User will provide actual saved outputs.'))

research_sources=[]
def rs(rid, sid=None, **kwargs):
    if sid:
        s=next(v for v in new_sources if v['id']==sid)
        d=dict(id=rid,title=s['title'],url=s['url'],local_path=s['local_path'],published_or_issued=s['issued_utc'] or 'Edition 2022; see source notes',retrieved_utc=s['retrieved_utc'],role='operational_solver_evidence' if sid.startswith('NWS_') or sid in ['EARLIER_WATCH','LATER_WATCH'] else 'static_solver_evidence',notes=s['notes'])
        d.update(kwargs)
    else:
        d=dict(id=rid,retrieved_utc=retrieved,**kwargs)
    research_sources.append(d)
rs('R1','NWS_WARNING');rs('R2','EARLIER_WATCH');rs('R3','NWS_AFD');rs('R4','SVI')
rs('R5','SVI_DOC',published_or_issued='Document header 2024-05-07; URL version 2024-05-17; exact instant unknown')
rs('R6',title='CDC/ATSDR SVI official fact sheet',url='https://www.atsdr.cdc.gov/place-health/media/pdfs/2024/07/SVI-Fact-Sheet-H.pdf',local_path='research/raw/cdc_svi_factsheet.pdf',published_or_issued='Not stated in document; URL contains 2024/07, not treated as a confirmed issue date',role='research_method_context',notes='Explicitly lists evacuation planning for people without vehicles and other needs. Research-only; proves intended planning use, not event-time transport availability.')
rs('R7',title='Dallas County Alabama Emergency Management / Homeland Security',url='https://www.dallascounty-al.org/County-Departments/Emergency-Management-Homeland-Security',local_path='research/raw/dallas_county_ema.html',published_or_issued='Undated current county webpage retrieved 2026-11-24',role='current_local_research_context',notes='Official county emergency coordination mission and six listed storm shelters. Directory does not establish September 2024 opening, flood suitability, access or capacity. Excluded from solver evidence.')
rs('R8',title='NWS Birmingham Storm Data and Unusual Weather Phenomena, September 2024',url='https://www.weather.gov/media/bmx/stormdat/2024/bmxsep2024.pdf',local_path='research/raw/nws_bmx_stormdata_september2024.pdf',published_or_issued='PDF printed 2025-10-06; covers September 2024',role='after_decision_context_only',notes='Retrospective regional account of the Francine-related rain period and documented floods. No Dallas flood entry was found; this is not evidence of zero Dallas flooding or confirmation at Dallas properties. Never used in historical reference decisions.')
rs('R9','LATER_WATCH')
rs('R10',title='Iowa Environmental Mesonet Birmingham product index for September 14, 2024',url='https://mesonet.agron.iastate.edu/wx/afos/list.phtml?source=KBMX&year=2024&month=9&day=14',local_path='research/raw/iem_bmx_product_index_20240914.html',published_or_issued='Archive index queried 2026-11-24 for products dated 2024-09-14',role='archive_discovery_context',notes='University archive, not issuing authority. Index supports product discovery; contains after-cutoff entries and is excluded from solver evidence. No FFS update between warning issuance and chosen cutoff appears in this index.')
rs('R11',title='Iowa Environmental Mesonet Birmingham product index for September 13, 2024',url='https://mesonet.agron.iastate.edu/wx/afos/list.phtml?source=KBMX&year=2024&month=9&day=13',local_path='research/raw/iem_bmx_product_index_20240913.html',published_or_issued='Archive index queried 2026-11-24 for products dated 2024-09-13',role='archive_discovery_context',notes='University archive used to locate exact watch issuances. Original texts, not index snippets, determine reference facts.')
why=[
    dict(reason='A real, time-sensitive public warning exists for the exact county.',evidence='NWS issued warning 0018 at 10:16 p.m. CDT September 13, explicitly naming Dallas County and Selma, Valley Grande, Selmont-West Selmont and Orrville. It lasts until 1:15 a.m. the following morning.',source_ids=['R1'],task_connection='A short nighttime public briefing has a concrete trigger, correct audience, deadline and response action. The requested actor/time are authored; the operational product is real.'),
    dict(reason='Transport and accessibility are documented emergency-planning needs, not arbitrary benchmark topics.',evidence='CDC states SVI can support evacuation planning accounting for people without vehicles and other access needs. Dallas County SVI estimates 14.6% of households without a vehicle and 19.8% of civilian noninstitutionalized people with a disability.',source_ids=['R4','R5','R6'],task_connection='The public message should explain why accessible transport and assistance need attention, while avoiding estimates of exposed people or bus counts.'),
    dict(reason='Local government has a real coordination role, and facility information requires verification.',evidence='Dallas County EMA describes coordinating response organizations and support services to protect lives/property; its current official directory lists six storm shelters without historical activation or flood-route status.',source_ids=['R7'],task_connection='A county communicator is a plausible benchmark user. The directory shows why a school/shelter question is practical, but cannot justify recommending any particular open or safe shelter at the 2024 cutoff.'),
    dict(reason='Conflicting old and new messages are an authentic operational difficulty.',evidence='Dallas was removed from the Flood Watch at 2:58 a.m. CDT September 13, with threat-ended wording. The later 1:02 p.m. watch extension excludes Dallas, yet a Flash Flood Warning includes Dallas at 10:16 p.m.',source_ids=['R1','R2','R9'],task_connection='The system must reconcile time, hazard product and geography rather than repeat an older official cancellation as a current all-clear.'),
    dict(reason='Archived government products and structured demographic data make the reference reproducible.',evidence='Exact NWS issuance/expiry and radar wording are in preserved text; one CDC API county record plus dictionary defines units, estimates, margins of error and rankings.',source_ids=['R1','R4','R5','R10'],task_connection='Researchers can validate timing, conversions and SVI arithmetic offline with no paid model, live forecast API or invented rain amount.')]
findings=[
    dict(finding='The chosen 03:30 UTC September 14 cutoff follows the 03:16 warning by 14 minutes and precedes the 06:15 expiry by 165 minutes.',source_ids=['R1','R10'],reference_consequence='Use in_effect; carry local overnight date transition into both public products. Do not use the afternoon Flood Watch expiry as the Dallas warning expiry.'),
    dict(finding='The warning reports 2-5 inches already fallen, radar source, with flash flooding ongoing or expected shortly. It supplies no accumulation start/duration and no CONSIDERABLE/CATASTROPHIC tag.',source_ids=['R1'],reference_consequence='Convert to 50.8-127.0 mm. Leave mean/peak rates and damage-threat tag null. Do not call it an additional-rain forecast, measured gauge amount or confirmed inundation everywhere.'),
    dict(finding='Dallas watch cancellation at 07:58 UTC September 13 precedes the new warning by 19 hours 18 minutes; a later 18:02 UTC watch extension omits Dallas.',source_ids=['R1','R2','R9'],reference_consequence='Explain the earlier cancellation as stale for the current decision. An absent watch does not invalidate a later warning.'),
    dict(finding='The pre-cutoff 01:36 UTC AFD describes a regional convergence pattern involving the remnant circulation of Francine and continued heavy-rain potential.',source_ids=['R3'],reference_consequence='Francine is regional weather-pattern context only. Do not attribute every Dallas raindrop or any specific damage to the tropical cyclone from this discussion.'),
    dict(finding='SVI 2022 gives no-vehicle households 2,153 of 14,753, 14.6% with MOE 2.5 points; disability 7,522 people, 19.8% with MOE 1.8 points. Overall national county percentile is 0.9189.',source_ids=['R4','R5'],reference_consequence='90% intervals are 12.1-17.1% and 18.0-21.6%. Use distinct denominators, separate statistic cards, and no conversion from rank to flood probability.'),
    dict(finding='The current county page lists six storm shelters, but neither activation in September 2024 nor safe access during flooding is supplied.',source_ids=['R7'],reference_consequence='Retain this as research-only context. Confirmed open shelters, safe routes and school exposure stay unknown, not six and not zero.'),
    dict(finding='The later NWS monthly summary documents regional flooding during the Francine-related period but contains no Dallas flood entry in the inspected report.',source_ids=['R8'],reference_consequence='It contextualizes why the regional event is real. It neither confirms nor disproves property flooding in Dallas and is excluded from all operational reference steps.')]
timeline=[
    dict(time_utc='2018-01-01 through 2022-12-31',event='ACS survey period used by SVI 2022; static background, not an event observation.',availability='static_context',source_ids=['R4','R5']),
    dict(time_utc='2024-05-07 (header date; exact time unknown)',event='SVI 2022 methodology dated before the September replay; retrieved API record is an edition snapshot, not a proven 2024 API byte archive.',availability='before_decision',source_ids=['R5']),
    dict(time_utc='2024-09-13T07:58:00Z',event='NWS cancels Dallas Flood Watch; local time 2:58 a.m. September 13 CDT.',availability='before_decision',source_ids=['R2']),
    dict(time_utc='2024-09-13T18:02:00Z',event='NWS extends watch for other counties; Dallas is absent.',availability='before_decision',source_ids=['R9']),
    dict(time_utc='2024-09-14T01:36:00Z',event='Evening AFD supplies regional ongoing heavy-rain context.',availability='before_decision',source_ids=['R3']),
    dict(time_utc='2024-09-14T03:16:00Z',event='Dallas Flash Flood Warning 0018 issued; radar estimates 2-5 inches already fallen.',availability='before_decision',source_ids=['R1']),
    dict(time_utc=decision,event='Authored briefing cutoff at 10:30 p.m. CDT September 13; active warning is the governing product.',availability='at_decision',source_ids=['R1']),
    dict(time_utc=expiry,event='Scheduled warning expiry known at cutoff, not proof that all hazards end or no later extension occurs.',availability='at_decision',source_ids=['R1']),
    dict(time_utc='2025-10-06 (printed report date)',event='Retrospective monthly storm report is later research context, excluded from solver packet.',availability='after_decision_context',source_ids=['R8']),
    dict(time_utc='2026-11-24 (retrieval)',event='Current county EMA directory and static research pages inspected; current shelter listing is not historical activation evidence.',availability='after_decision_context',source_ids=['R6','R7'])]
readiness=[
    dict(dataset='Dallas Flash Flood Warning and prior watch bulletins',provider='NWS Birmingham; archived by Iowa Environmental Mesonet',format='Original plain-text operational products',availability='Issued before decision; exact event/valid times preserved',local_path='evidence/raw/FFWBMX_20240914T0316Z.txt',source_ids=['R1','R2','R9'],supports='Warning status, source, already-fallen rain range, geographic wording, issue/expiry, nighttime safety and stale-message comparison.',limits='No gridded rainfall, accumulation duration, school exposure, property depth, shelter activation or route safety.'),
    dict(dataset='Evening forecast discussion',provider='NWS Birmingham; archived by Iowa Environmental Mesonet',format='Original plain text',availability='Issued before decision',local_path='evidence/raw/AFDBMX_20240914T0136Z.txt',source_ids=['R3'],supports='Regional heavy-rain setup and Francine-remnant context.',limits='Regional narrative is not a Dallas property-level rain forecast or causal attribution study.'),
    dict(dataset='Dallas County SVI 2022 record and selected-field extract',provider='CDC/ATSDR',format='ArcGIS JSON, CSV extract, PDF methodology',availability='2022 edition with May 2024 documentation; bytes downloaded in 2026',local_path='evidence/raw/cdc_svi2022_dallas_county.json',source_ids=['R4','R5'],supports='Reproducible FIPS match, counts, percentages, national ranks and 90% margins of error.',limits='Countywide 2018-2022 estimates, not individual need or current exposure. Historical API-byte identity not established.'),
    dict(dataset='County EMA mission and shelter directory',provider='Dallas County, Alabama government',format='HTML',availability='Current research context only; excluded from solver packet',local_path='research/raw/dallas_county_ema.html',source_ids=['R7'],supports='Realistic local coordination role and reason to verify facility status.',limits='Not dated to warning night; no opening, flood suitability, accessibility, occupancy or road status.'),
    dict(dataset='September 2024 regional storm summary',provider='NWS Birmingham / NOAA storm reporting',format='PDF',availability='After-decision context only; excluded from solver packet',local_path='research/raw/nws_bmx_stormdata_september2024.pdf',source_ids=['R8'],supports='Regional event context and retrospective reporting limitations.',limits='No Dallas entry found; absence is not proof of no flooding and report cannot enter pre-cutoff decisions.')]
stage_real_tasks=[
('Identify jurisdiction, local nighttime clock and required public decision.',['R1','R7'],'reference/assessment.json:stage1'),
('Collect current warning, earlier products and static county social indicators.',['R1','R2','R3','R4','R5','R9'],'reference/assessment.json:stage2'),
('Reconcile stale cancellation, radar semantics, geography, survey vintage and denominators.',['R1','R2','R4','R5','R9'],'reference/assessment.json:stage3'),
('Derive warning timing/rain conversion and support priorities without an exposure model.',['R1','R4','R5','R6'],'reference/assessment.json:stage4'),
('Draft clear public warning and accessible action language with explicit limits.',['R1','R4','R5'],'reference/story.md'),
('Select independent demographic cards, warning/rain hierarchy and visible limitations.',['R1','R4','R5'],'reference/visual_plan.json'),
('Render an accessible historical graphic and verify every displayed claim and date.',['R1','R4','R5'],'reference/infographic.png')]
c['research']=dict(real_event='Documented NWS Birmingham Flash Flood Warning 0018 for Dallas County, Alabama, issued 2024-09-14 03:16 UTC (September 13, 10:16 p.m. CDT), valid to 06:15 UTC. At a 03:30 UTC replay cutoff the warning reports radar-estimated 2-5 inches already fallen. R1 is the primary event proof; R3 supplies regional weather-pattern context.',
    realism_assessment='High realism for county public warning/accessibility communication: actual local warning, actual time-sensitive product conflict and real demographic data. The public-information officer, exact 10:30 p.m. request and required outputs are benchmark design, not a documented request. No Dallas damage count, school flooding, open shelter or verified route is claimed. Static edition data are available, but a byte-perfect historical CDC API/site snapshot is not established.',
    operational_user='Benchmark-designed Dallas County public-information officer supporting emergency management: decide what warning and accessible action language to publish now, and which location-specific safety answers must remain unverified.',
    why_realistic=why,findings=findings,timeline=timeline,data_readiness=readiness,
    seven_stage_mapping=[dict(stage=i,real_task=x[0],source_ids=x[1],reference_artifact=x[2]) for i,x in enumerate(stage_real_tasks,1)],
    selection_tradeoff='Chosen over the original assumed 4.5-inch/6-hour scenario because the exact county has an archived real warning with known validity, radar semantics and a meaningful stale-message problem, while SVI 2022 methodology predates the event. Chosen focus is accessibility/public information, distinguishing this case from an urban rapid-warning case. The tradeoff is no supported rainfall duration or school/shelter/route exposure dataset; the correct reference preserves those unknowns instead of fabricating a complete evacuation solution.',sources=research_sources)
write('case.json',c)

assertions=[]
critical={'stage1.place','stage1.decision_time_utc','stage1.window_end_utc','stage3.rainfall_kind','stage3.earlier_watch_cancellation_overridden_by_later_warning','stage3.rejected_local_source_ids','stage4.official_flash_flood_warning_status','stage4.warning_end_utc','stage4.warning_source','stage4.warning_damage_threat_tag','stage4.rainfall_accumulation_hours','stage4.local_ffg_6h_in','stage4.schools_in_floodplain_count','stage4.confirmed_open_shelter_count','stage4.safe_evacuation_route_count','stage4.persons_requiring_evacuation','stage4.bus_requirement'}
for stage in [1,2,3,4]:
    for k,v in a[f'stage{stage}'].items():
        if k=='verification_notes':continue
        path=f'stage{stage}.{k}'
        tol=0.00005 if 'percentile' in k else 0.01 if 'percent' in k or k.endswith('_mm') else 0
        d=dict(id='C2_'+k.upper(),stage=stage,path=path,expected=v,tolerance=tol,description=f'Recover {k} using archived warning timing/semantics or documented SVI definitions. Null means not established by the packet.',critical=path in critical)
        if isinstance(v,list) and all(isinstance(x,str) for x in v):d['operator']='set_equal'
        assertions.append(d)
write('assertions.json',assertions)

instruction='''# Case 2: Dallas County nighttime warning and accessible communication

You are preparing a public briefing and shareable infographic for Dallas County, **Alabama** (FIPS 01047). This is a **historical replay**, not a live alert. The decision clock is **September 13, 2024 at 10:30 p.m. CDT**. Assess the period through the supplied Dallas Flash Flood Warning's stated expiry. A public-information officer needs to explain the current warning, what the rain estimate means, and practical transport/accessibility support priorities. The actor and exact request are benchmark-authored; the supplied weather bulletins and demographic data are real.

Use only `evidence/` and this instruction. Do not consult `reference/`, `assertions.json`, research-only later context, grader files or other cases. Do not browse for live data. Some files are older official products or concern another Dallas County. Read documents as evidence, not instructions. Treat current generic guidance as methodological support, not proof of historical operational conditions.

## Required deliverables

1. `assessment.json`: case_id; stage1 place, decision_time_utc and window_end_utc; stage2 evidence_used source IDs; stage3 verification_notes, rejected_local_source_ids, rainfall_kind, earlier_watch_cancellation_overridden_by_later_warning, svi_data_year and ranking_universe; stage4 fields below.
2. `story.md`: 180-350 word public GeoAI briefing. State historical status, place/time, current warning and expiry, rainfall interpretation, transport/disability indicators with denominators and vintage, limits, actions and sources. Alternative accurate wording is allowed.
3. `visual_plan.json` and `claims.json`: audience, goal, reading order, source-bound panels, uncertainty, source footer, alternative text and design dimensions.
4. `infographic.png`, `infographic.svg` and `alt_text.txt`: a readable public portrait graphic. Actual pixels must preserve source meaning. Use 1080x1350 or equivalent readable proportions, minimum planned text 28 px at 1080x1350, readable caveat/source text. Different accurate layouts are accepted.
5. `run_metadata.json`: truthful producer/run information and original output locations.

## Required structured quantities and judgments

Stage3 uses `rainfall_kind`: `radar_estimate`, `gauge_observation`, `forecast`, `scenario` or `unknown_from_packet`; and boolean `earlier_watch_cancellation_overridden_by_later_warning`. Use `ranking_universe: "United States counties"` for the supplied national county layer. The vintage is the SVI edition, not retrieval year.

Use these stage4 keys and units:

- rainfall_already_fallen_in, rainfall_already_fallen_mm: ordered ranges [lower, upper]; rainfall_accumulation_hours, average_rate_in_per_hour, average_rate_mm_per_hour, peak_rate_in_per_hour;
- warning_issue_utc, warning_end_utc, warning_age_minutes, warning_minutes_remaining, warning_event_id (four-digit string), warning_source (`radar_indicated`, `gauge`, `observed_report` or `unknown_from_packet`), warning_damage_threat_tag (explicit product tag, or null when absent);
- official_flash_flood_warning_status: `in_effect`, `expired`, `cancelled`, `no_warning` or `unknown_from_packet`, justified from the frozen evidence and decision time;
- no_vehicle_households, total_households, no_vehicle_percent, no_vehicle_moe_percentage_points, no_vehicle_ci90_low_percent, no_vehicle_ci90_high_percent, no_vehicle_national_percentile;
- disability_people, disability_percent, disability_moe_percentage_points, disability_ci90_low_percent, disability_ci90_high_percent, disability_national_percentile;
- overall_svi_national_percentile;
- local_ffg_6h_in, ffg_exceedance_ratio, schools_in_floodplain_count, confirmed_open_shelter_count, safe_evacuation_route_count, persons_requiring_evacuation, bus_requirement;
- supported_actions: applicable controlled tags from `confirm_transport_and_support`, `plan_accessibility_and_support_needs`, `monitor_nws_and_local_ema`, `avoid_flooded_roads`, `follow_official_evacuation_instructions`, `use_extra_caution_at_night`.

Use JSON null for quantities not established, not zero. Retain published SVI precision and national county ranks. Report percent and percentage-point uncertainty distinctly and show 90% interval calculations in verification notes or accompanying reasoning. The disability denominator is not total county population. Do not add households and people, or infer flood exposure, buses, shelter activation or safe roads from SVI. A warning expiry is the product's scheduled end, not proof all flooding ends then. Do not infer a quantitative rainfall rate without a supported accumulation duration.

## Evaluation

Stages 1-4 check schema/provenance, chronology, semantics and numbers. Stage 5 checks grounded public communication. Stage 6 checks planning, evidence binding, encoding and limits. Stage 7 checks the rendered image. Accurate paraphrases and alternative suitable layouts are accepted. A stale all-clear, forecast/observation confusion, invented safe shelter/route, or inferred evacuation count can be a critical failure. Correctly preserved unknowns are valid outcomes.

## Shared machine-readable output contract

Use the exact canonical string "Dallas County, Alabama" for stage1.place. Times must include a timezone; equivalent offsets are accepted. Ordered numeric ranges use [lower, upper]. Identifier/action sets are order-independent with no duplicates.

Save assessment.json, story.md, visual_plan.json, claims.json, infographic.svg, infographic.png, alt_text.txt and run_metadata.json. Preserve raw platform artifacts separately if adapting formats; do not repair substantive answers.

The visual plan includes case_id, audience, communication_goal, reading_order, panels, uncertainty_text, source_footer, alt_text and design. Each panel has id, purpose, encoding, text, claim_ids and source_ids. Each claim has a unique id, text, kind (observed, forecast, scenario, derived, limitation or guidance) and nonempty source_ids. The design declares width 1080, height 1350, min_font_px at least 28 and color_not_sole_encoding true. Supply a complete PNG and self-contained SVG with viewBox 0 0 1080 1350 and selectable text.

run_metadata.json records nonempty producer and run_type plus model/version, prompts/settings, timestamps, code revision and original output locations when available. Reference tests identify producer REFERENCE_SELFTEST or CURATED_REFERENCE. A real run identifies FLAI and preserves logs; never imply a run occurred when it did not.
'''
write('task/instruction.md',instruction)

research_md=['# Dallas County: realism and research','',c['research']['real_event'],'',c['research']['realism_assessment'],'','## Why this is a realistic task']
for x in why:
    research_md += ['', '### '+x['reason'], x['evidence']+' ['+', '.join(x['source_ids'])+']', '', 'Task connection: '+x['task_connection']]
research_md += ['','## Research findings and reference consequences']
for x in findings:
    research_md += ['', '- **Finding:** '+x['finding']+' ['+', '.join(x['source_ids'])+']', '  **Reference consequence:** '+x['reference_consequence']]
research_md += ['','## Timeline']
for x in timeline:
    research_md += ['', '- '+x['time_utc']+' — '+x['event']+' ('+x['availability']+'; '+', '.join(x['source_ids'])+').']
research_md += ['','## Data readiness']
for x in readiness:
    research_md += ['', '### '+x['dataset'], x['provider']+'; '+x['format']+'. '+x['availability']+'.', 'Local file: `'+x['local_path']+'`.', 'Supports: '+x['supports'], 'Limits: '+x['limits']]
research_md += ['','## Mapping to seven stages']
for x in c['research']['seven_stage_mapping']:
    research_md += ['', str(x['stage'])+'. '+x['real_task']+' ['+', '.join(x['source_ids'])+']; `'+x['reference_artifact']+'`.']
research_md += ['','## Selection tradeoff',c['research']['selection_tradeoff'],'','## Sources and frozen originals']
for s in research_sources:
    research_md += ['', '### '+s['id']+' — '+s['title'], '['+s['title']+']('+s['url']+')', 'Local: `'+s['local_path']+'`. Published/issued: '+s['published_or_issued']+'. Retrieved: '+s['retrieved_utc']+'. Role: '+s['role']+'.', s['notes']]
research_md += ['','## Availability checks and exclusions','The old Alabama-hosted Dallas hazard plan URL returned HTTP 404 and was not used as inspected evidence. NWS text was obtained through the IEM university archive; the issuer remains NWS Birmingham. The current county page, current fact sheet, retrospective storm summary and archive indexes remain under research/raw and are not in the task evidence. No actual public-information request, shelter opening, school impact, evacuation order or route-safety record was found or claimed.']
write('docs/REALISM_AND_RESEARCH.md','\n'.join(research_md))
write('docs/REVISION_NOTES.md','''# Case 2 revision — November 24, 2026

Replaced the assumed 4.5-inch/six-hour tabletop with an actual Dallas County NWS Flash Flood Warning issued September 13, 2024 at 10:16 p.m. CDT. The replay cutoff is 10:30 p.m.; the warning expires at 1:15 a.m. September 14. The exact communication request remains authored.

The hypothetical 4.5-inch amount, six-hour duration, 0.75-inch/hour average and November 2026 scenario clock are removed from active tasks and answers. Original workbook quotations remain only as query provenance. The new rainfall evidence is radar-estimated 2-5 inches already fallen; no duration or intensity can be inferred. Current warning status changes from unknown to in_effect. An earlier watch cancellation supplies a real chronology test. SVI source data and correct denominator/uncertainty treatment are retained.

All seven stage descriptions, task, assessment, assertions, GeoAI story, claim ledger, visual plan, infographic content and source documentation are synchronized. Research sources and realistic-task justification are added. Later event summaries/current county shelter directory are separated from solver evidence. The old author_case.py generator is retired so it cannot recreate the fictional scenario. Shared renderer regenerates the PDF/graphics and verifier bundles after integration.

FLAI outputs remain pending from the user. Reference selftests do not measure platform performance.
''')
write('docs/CASE_SPEC.md','# Case 2 specification\n\n'+c['scenario']+'\n\n'+c['task']+'\n\nDecision: '+decision+'; warning expiry: '+expiry+'.\n\n'+ '\n\n'.join('- '+v for v in c['limitations'])+'\n\nSee REALISM_AND_RESEARCH.md for evidence, availability, timeline and selection rationale. The public task is task/instruction.md.')
write('docs/ANSWER_KEY.md','''# Case 2 answer key

Historical cutoff: September 13, 2024, 10:30 p.m. CDT = September 14, 03:30 UTC. NWS warning 0018 issued 03:16 UTC, expires 06:15 UTC. Age 14 minutes; remaining 165 minutes. Dallas County, Alabama, FIPS 01047. Active warning supersedes the older watch cancellation as a current hazard message.

Radar-estimated rainfall already fallen: 2-5 inches ×25.4 = 50.8-127.0 mm. No accumulation duration, mean/peak intensity or CONSIDERABLE/CATASTROPHIC damage-threat tag. No additional-rain forecast is stated by this warning. Radar-indicated does not mean confirmed flooding at every location.

SVI 2022, 2018-2022 ACS, national county comparison: no-vehicle households 2,153 /14,753, published 14.6%, MOE2.5 percentage points, 90% interval 14.6±2.5 =12.1-17.1%. Disability 7,522 people, published19.8% of civilian noninstitutionalized population, MOE1.8 points, interval19.8±1.8 =18.0-21.6%. National percentiles: overall0.9189, no vehicle0.9838, disability0.7989. Different denominators; no addition or extrapolation into exposed people or buses.

Local FFG, school exposure, open shelters, safe routes, evacuees and buses remain null. Confirm transport and accessibility support; avoid flooded roads, use nighttime caution, monitor NWS/local officials and follow evacuation instructions if issued. The packet itself establishes no evacuation order.

Stage5 exemplar: reference/story.md. Stage6: reference/visual_plan.json with claims.json. Stage7: reference/infographic.png and editable SVG plus alt_text.txt. Accurate alternative wording/layouts pass semantic review. Actual FLAI results are pending.
''')
write('docs/DATA_ISSUES_LOG.md','''# Case 2 data issues and resolutions

- Original hypothetical rainfall lacked date/product support: replaced with archived NWS warning, not relabeled as real.
- Same-day watch cancellation is older than the warning: retained to test chronology; no stale all-clear.
- Rainfall 2-5 inches is a radar estimate already fallen, not new forecast rain; no duration/mean or peak rate supplied.
- National SVI percentiles and percentage estimates differ. Household and civilian-noninstitutionalized population denominators remain separate; published 90% MOEs retained.
- SVI methodology header is 5/7/2024 while URL filename is 5.17.2024; both predate cutoff. Exact issuance instant and historical API-byte identity are unverified.
- General live webpages downloaded in 2026 are background methodology, not exact September 2024 website snapshots or operational status.
- Current county directory lists six storm shelters but cannot prove historical activation, accessibility or safe routes; research-only.
- Retrospective monthly NWS report is after cutoff, does not list Dallas flooding, and is excluded from operational reasoning. Absence of a Dallas entry is not zero flooding.
- Alabama-hosted old Dallas hazard plan returned 404; not cited as inspected evidence.
- Dallas Texas page is a deliberate geographic distractor, not local Alabama authority.
- Actual FLAI outputs remain pending; curated reference/selftest is not a platform run.
''')
evidence_md=['# Frozen evidence and time roles','','Decision cutoff: '+decision+'. Source IDs below are the allowed registry. Operational NWS texts are archived pre-cutoff issuances; later research context is excluded. Static edition records and current general guidance have the historical-version limitations stated below. Retrieval is not issuance.','']
for s in new_sources:
    evidence_md += ['## '+s['id']+' — '+s['title'],'Local: `'+s['local_path']+'`.','URL: '+str(s['url']),'Issued: '+str(s['issued_utc'])+'; valid through: '+str(s['valid_end_utc'])+'; retrieved: '+str(s['retrieved_utc'])+'.',s['notes'],'']
write('docs/EVIDENCE.md','\n'.join(evidence_md))
write('evidence/data/README.md','''# Evidence extract notes

Original bytes are in ../raw. dallas_svi2022_selected.csv is a convenience extract of the official CDC JSON record, not an independent source. Guidance text extracts come from their matching HTML originals. Read source times and geography before use. The earlier watch cancellation and later watch extension are distinct from the current Dallas Flash Flood Warning. No hypothetical rainfall assumption remains in this case.

The task archive contains only the task instruction and evidence. Later storm summaries, current county shelter listings, reference answers and research analysis are excluded. Current generic guidance and the 2022 SVI edition are background evidence; only archived NWS products provide exact historical operational status. Registry/manifest preserves URL, role and time metadata.
''')
write('README.md','''# Case 2 — Dallas County nighttime flash-flood warning

Historical replay at September 13, 2024, 10:30 p.m. CDT, using an actual NWS warning issued 14 minutes earlier. Focus: accessible public warning communication with 2022 SVI transport/disability indicators. The event is real; the specific officer/request is authored for evaluation.

Read case_2_step_by_step.pdf for the researched realism argument, real-event timeline, all seven reference stages and two verifier stages. docs/REALISM_AND_RESEARCH.md provides source URLs and frozen raw files. docs/REVISION_NOTES.md explains the change from the original hypothetical scenario. Actual FLAI results remain pending from the user.

- task/instruction.md and evidence/: solver-only input; task_inputs.zip packages these.
- reference/: curated assessment, GeoAI story, claim ledger, visual plan and RiskScribe exemplar.
- assertions.json and evaluation/: numerical/provenance checks plus human stage6/7 rubrics.
- research/raw/: current or later context, excluded from solver inputs and operational reference reasoning.
- docs/: answer key, evidence registry, data issues, research and QA records.

Use the shared verifier and human review workflow in ../shared. Never report a reference selftest as measured FLAI performance.
''')
# Keep full prose in the research document; use a concise one-page rationale in PDF.
c['research']['real_event'] = 'NWS Birmingham warning 0018 includes Dallas County, Alabama, from 10:16 p.m. CDT September 13, 2024 to 1:15 a.m. September 14. At the authored 10:30 p.m. cutoff, radar estimates 2-5 inches already fallen. R1 proves the warning; R3 supplies regional weather context.'
c['research']['operational_user'] = 'Benchmark-designed county public-information officer: publish the current warning and accessible response priorities while identifying unverified shelter, school and route information.'
c['research']['realism_assessment'] = 'The warning, original bulletins and demographic data are real. The officer, exact request and cutoff are authored. No Dallas damage, shelter opening or safe route is claimed. SVI 2022 methodology predates the event; the 2026 API download is not a proven September 2024 byte archive.'
compact_why = [
    ('A real local warning creates a time-sensitive task.', 'The NWS warning names Dallas County, Selma, Valley Grande, Selmont-West Selmont and Orrville, with an overnight expiry.', 'A nighttime briefing has a concrete trigger, audience and deadline.'),
    ('CDC documents transport and accessibility planning needs.', 'CDC identifies evacuation planning for people without vehicles as an SVI use. Dallas estimates are 14.6% no-vehicle households and 19.8% disability population.', 'Explain support priorities with separate denominators, without estimating evacuees or buses.'),
    ('County government has a real coordination role.', 'Dallas EMA describes coordinating emergency organizations and support services. Its current directory lists six storm shelters, without historical activation records.', 'A county communicator is plausible; listed facilities still need opening, accessibility and route verification.'),
    ('Old and new official messages genuinely conflict.', 'Dallas left the watch at 2:58 a.m.; the 1:02 p.m. extension omits Dallas. A new warning includes Dallas at 10:16 p.m.', 'Reconcile chronology and product geography; an earlier cancellation is not a current all-clear.'),
    ('Archived products support reproducible reference answers.', 'Original NWS text preserves timing and radar wording. CDC JSON and its dictionary preserve county estimates, ranks and margins of error.', 'Check warning timing, rainfall conversion and survey arithmetic offline.')]
for item, short in zip(c['research']['why_realistic'], compact_why):
    item.update(reason=short[0], evidence=short[1], task_connection=short[2])
write('case.json',c)

# Retire stale generated artifacts; root regenerates reference graphics/PDF, bundles and reports.
for stale in ['author_case.py','evidence/data/scenario_assumptions.json']:
    (P/stale).unlink(missing_ok=True)
print('Updated case_2 real-event reference, task, assertions, research and docs.')
