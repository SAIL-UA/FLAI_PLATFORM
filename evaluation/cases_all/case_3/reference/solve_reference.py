#!/usr/bin/env python3
"""Recompute case 3 numerical reference from original NWS text. No network/deps.

Usage: python3 reference/solve_reference.py [--check]
Outputs derived stage4 fields, or checks those fields against assessment.json.
It is a reference fixture check, not an FLAI execution.
"""
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def instant(value):
    return datetime.strptime(value, '%y%m%dT%H%MZ').replace(tzinfo=timezone.utc)


def iso(value):
    return value.strftime('%Y-%m-%dT%H:%M:%SZ')


def product(name):
    return (ROOT / 'evidence' / 'raw' / name).read_text()


def derive():
    current = product('FFSBMX_20211007T0114Z.txt')
    initial = product('FFWBMX_20211007T0017Z.txt')
    expired = product('FFSBMX_20211006T0337Z.txt')
    watch = product('FFABMX_20211006T2005Z.txt')
    cutoff = datetime(2021, 10, 7, 1, 30, tzinfo=timezone.utc)
    event = re.search(r'/O.NEW.(KBMX.FF.W.\d+).(\d{6}T\d{4}Z)-(\d{6}T\d{4}Z)/', initial)
    continuation = re.search(r'/O.CON.(KBMX.FF.W.\d+).000000T0000Z-(\d{6}T\d{4}Z)/', current)
    old = re.search(r'/O.CON.(KBMX.FF.W.\d+).000000T0000Z-(\d{6}T\d{4}Z)/', expired)
    assert event and continuation and old, 'Missing expected VTEC event structure'
    assert event[1] == continuation[1] and event[3] == continuation[2], 'Event/expiry mismatch'
    start, end, old_end = instant(event[2]), instant(event[3]), instant(old[2])
    estimated = [float(x) for x in re.search(r'Between (\d+) and (\d+) inches', current).groups()]
    additional = [float(x) for x in re.search(r'Additional rainfall amounts of (\d+) to (\d+)', current).groups()]
    prior = [float(x) for x in re.search(r'Additional rainfall amounts of (\d+) to (\d+)', initial).groups()]
    damage = re.search(r'FLASH FLOOD DAMAGE THREAT\.\.\.(\w+)', current)[1]
    detection = re.search(r'FLASH FLOOD\.\.\.([^\n]+)', current)[1].strip()
    assert 'WGUS74 KBMX 070114' in current, 'Unexpected issue time header'
    assert 'ALC073-117-' in current and 'Northwestern Shelby County' in initial
    watch_end = instant(re.search(r'/O.EXT.KBMX.FF.A.0008.000000T0000Z-(\d{6}T\d{4}Z)/', watch)[1])
    values = dict(warning_event_id=event[1], warning_issue_utc=iso(start),
                  latest_update_utc='2021-10-07T01:14:00Z', warning_expires_utc=iso(end),
                  warning_active=start <= cutoff < end, damage_threat=damage,
                  flood_detection=detection, warning_county_fips=['01073', '01117'],
                  remaining_warning_minutes=(end-cutoff).total_seconds()/60,
                  current_rain_estimated_in=estimated,
                  current_rain_estimated_mm=[round(x*25.4, 1) for x in estimated],
                  additional_rain_possible_in=additional,
                  additional_rain_possible_mm=[round(x*25.4, 1) for x in additional],
                  initial_additional_rain_possible_in=prior,
                  additional_lower_change_in=additional[0]-prior[0],
                  additional_upper_change_in=additional[1]-prior[1],
                  expired_warning_event_id=old[1],
                  expired_warning_age_hours=(cutoff-old_end).total_seconds()/3600,
                  watch_expires_utc=iso(watch_end))
    vertices = [int(x) for x in re.search(r'LAT\.\.\.LON\s+([\d\s]+)', current)[1].split()]
    coords = [[-vertices[i+1]/100, vertices[i]/100] for i in range(0, len(vertices), 2)]
    coords.append(coords[0])
    saved = json.loads((ROOT/'evidence/data/warning_0063.geojson').read_text())
    assert saved['features'][0]['geometry']['coordinates'][0] == coords, 'Polygon transcription mismatch'
    return values


if __name__ == '__main__':
    values = derive()
    if '--check' in sys.argv:
        reference = json.loads((ROOT/'reference/assessment.json').read_text())['stage4']
        errors = [key for key, value in values.items() if reference.get(key) != value]
        if errors:
            raise SystemExit('Reference mismatch: '+', '.join(errors))
        print(json.dumps({'status':'PASS','numeric_and_controlled_fields_checked':len(values),
                          'warning_polygon_vertices_checked':8,
                          'meaning':'Reference fixture verification, not FLAI performance'}))
    else:
        print(json.dumps(values, indent=2))
