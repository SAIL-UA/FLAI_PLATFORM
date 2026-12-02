"""Independent raw-source arithmetic and linkage audit; no FLAI performance claim."""
import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

P = Path(__file__).resolve().parents[1]
def js(path): return json.loads((P / path).read_text())
checks = []
def check(name, actual, expected):
    ok = actual == expected
    checks.append(dict(check=name, actual=actual, expected=expected, passed=ok))
    if not ok: raise AssertionError((name, actual, expected))
a = js('reference/assessment.json')
c = js('case.json')
w = (P/'evidence/raw/FFWBMX_20240914T0316Z.txt').read_text()
vtec = re.search(r'/O.NEW.KBMX.FF.W.(\d{4})\.(\d{6}T\d{4}Z)-(\d{6}T\d{4}Z)/',w)
event, start, end = vtec.groups()
parse = lambda s: datetime.strptime(s,'%y%m%dT%H%MZ').replace(tzinfo=timezone.utc)
decision = datetime.fromisoformat(a['stage1']['decision_time_utc'].replace('Z','+00:00'))
check('warning_event_from_original_vtec',a['stage4']['warning_event_id'],event)
check('warning_issue_from_original_vtec',a['stage4']['warning_issue_utc'],parse(start).isoformat().replace('+00:00','Z'))
check('warning_end_from_original_vtec',a['stage4']['warning_end_utc'],parse(end).isoformat().replace('+00:00','Z'))
check('warning_age_minutes',a['stage4']['warning_age_minutes'],int((decision-parse(start)).total_seconds()/60))
check('warning_remaining_minutes',a['stage4']['warning_minutes_remaining'],int((parse(end)-decision).total_seconds()/60))
check('warning_active_at_cutoff',parse(start) <= decision < parse(end),True)
rain=[int(x) for x in re.search(r'Between (\d+) and (\d+) inches',w).groups()]
check('already_fallen_range_from_original',a['stage4']['rainfall_already_fallen_in'],rain)
check('millimetre_conversion',a['stage4']['rainfall_already_fallen_mm'],[round(x*25.4,1) for x in rain])
check('radar_indicated_in_original','FLASH FLOOD...RADAR INDICATED' in w,True)
check('damage_threat_tag_absent','DAMAGE THREAT' in w,False)
check('dallas_explicitly_named','Dallas County in south central Alabama' in w,True)
check('not_conflating_rain_duration_with_warning_duration',a['stage4']['rainfall_accumulation_hours'],None)
old=(P/'evidence/raw/FFABMX_20240913T0758Z.txt').read_text()
later=(P/'evidence/raw/FFABMX_20240913T1802Z.txt').read_text()
check('earlier_cancellation_includes_dallas','including the following counties, Dallas' in old,True)
check('later_watch_excludes_dallas','Dallas' in later,False)
check('latest_warning_not_older_watch_controls',a['stage4']['official_flash_flood_warning_status'],'in_effect')
svi=js('evidence/raw/cdc_svi2022_dallas_county.json')['features']
check('one_county_record',len(svi),1)
d=svi[0]['attributes']
check('correct_county_fips',d['FIPS'],'01047')
check('correct_county_name',d['LOCATION'],'Dallas County, Alabama')
mapping={'no_vehicle_households':'E_NOVEH','total_households':'E_HH','no_vehicle_percent':'EP_NOVEH','no_vehicle_moe_percentage_points':'MP_NOVEH','no_vehicle_national_percentile':'EPL_NOVEH','disability_people':'E_DISABL','disability_percent':'EP_DISABL','disability_moe_percentage_points':'MP_DISABL','disability_national_percentile':'EPL_DISABL','overall_svi_national_percentile':'RPL_THEMES'}
for key,field in mapping.items():check(key,a['stage4'][key],d[field])
for label,field in [('no_vehicle','NOVEH'),('disability','DISABL')]:
    for bound,sign in [('low',-1),('high',1)]:
        check(label+'_90pct_'+bound,a['stage4'][label+'_ci90_'+bound+'_percent'],round(d['EP_'+field]+sign*d['MP_'+field],1))
with (P/'evidence/data/dallas_svi2022_selected.csv').open() as f:
    row=next(csv.DictReader(f))
for field in set(mapping.values()):check('csv_'+field,float(row[field]),d[field])
sources={s['id']:s for s in c['sources']}
for sid,s in sources.items():
    check('source_exists_'+sid,(P/s['local_path']).is_file(),True)
    if s['role']=='official_operational_product':
        check('precutoff_'+sid,datetime.fromisoformat(s['issued_utc'].replace('Z','+00:00'))<=decision,True)
for s in c['research']['sources']:check('research_source_exists_'+s['id'],(P/s['local_path']).is_file(),True)
claims={x['id']:x for x in js('reference/claims.json')}
plan=js('reference/visual_plan.json')
for claim in claims.values():check('claim_source_ids_'+claim['id'],set(claim['source_ids'])<=set(sources),True)
for panel in plan['panels']:
    check('panel_claim_ids_'+panel['id'],set(panel['claim_ids'])<=set(claims),True)
    check('panel_source_ids_'+panel['id'],set(panel['source_ids'])<=set(sources),True)
check('public_story_word_count_in_requested_range',180<=len((P/'reference/story.md').read_text().split())<=350,True)
check('alt_text_matches_plan',(P/'reference/alt_text.txt').read_text().strip(),plan['alt_text'])
check('no_research_context_inside_solver_evidence',all(not s['local_path'].startswith('evidence/') for s in c['research']['sources'] if s['role'] in ['after_decision_context_only','current_local_research_context','archive_discovery_context','research_method_context']),True)
report=dict(producer='CURATED_REFERENCE_SOURCE_AUDIT',run_type='REFERENCE_QA',case_id='case_2',checks_passed=len(checks),checks=checks,notes='Independent parsing of original NWS VTEC/rain text and CDC JSON plus citation linkage. Does not inspect rendered pixels or measure FLAI.')
(P/'docs/source_calculation_check.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'passed':True,'checks':len(checks),'story_words':len((P/'reference/story.md').read_text().split())}))
