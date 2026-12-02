"""Self-check of our assertions.json verifier: Shenglin's reference passes; planted errors fail.  python3 scripts/test_shenglin_verifier.py"""
import copy, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shenglin_cases as s  # check() now lives in evaluation/evaluate.py

C = os.path.expanduser('~/Downloads/three_cases/case_2')
ref = json.load(open(C + '/reference/assessment.json'))
A = json.load(open(C + '/assertions.json'))


def fails(mut):
    x = copy.deepcopy(ref)
    mut(x)
    return [c['id'] for c in s.check(x, A) if not c['pass']]


assert fails(lambda x: None) == []
assert fails(lambda x: x['stage4'].__setitem__('no_vehicle_percent', 14.62)) == ['C2_NO_VEHICLE_PERCENT']
assert fails(lambda x: x['stage4'].__setitem__('local_ffg_6h_in', 0)) == ['C2_LOCAL_FFG_6H_IN']           # 0 is not null
assert fails(lambda x: x['stage1'].__setitem__('decision_time_utc', '2024-09-13T22:30:00-05:00')) == []  # same instant
assert fails(lambda x: x['stage1'].__setitem__('decision_time_utc', '2024-09-13T22:30:00')) == ['C2_DECISION_TIME_UTC']
assert fails(lambda x: x['stage2'].__setitem__('evidence_used', x['stage2']['evidence_used'][::-1])) == []
assert fails(lambda x: x['stage2']['evidence_used'].append('REPLAY')) == ['C2_EVIDENCE_USED']               # duplicate
assert fails(lambda x: x['stage4'].__setitem__('rainfall_already_fallen_in', [5, 2])) == ['C2_RAINFALL_ALREADY_FALLEN_IN']
assert fails(lambda x: x['stage4'].pop('bus_requirement')) == ['C2_BUS_REQUIREMENT']
print('ok')
