#!/usr/bin/env python3
"""mop-up-37 stage 1: T4 Canada followups round 2.

Encodes the 16 banked override rows from Pass C:
- BC 1919 DST (OIC under Daylight Saving Act 1919 c.17, BC Gazette Vol. LIX
  Apr 24 1919 p.1233, CERTAIN): 1919-03-30T10:00:00Z + 1919-10-31T19:00:00Z
  (noon end hour) x7 America/Vancouver cities (kamloops, kelowna,
  prince-george, prince-rupert, terrace, vancouver, victoria).
- Victoria 1922 municipal DST (Daily Colonist 1922-04-28, PROBABLE):
  1922-04-30T08:00:00Z + 1922-10-01T07:00:00Z.

Pass A's 2 rows (halifax-ns / moncton-nb 1942-02-09T06:00:00Z P.C. 365) are
deliberately NOT encoded: the seed zones America/Halifax and America/Moncton
already carry that instant with identical values, so city rows would be pure
duplicates. The primary verification is recorded in the tranche notes
(verified-no-change with provenance upgrade).

Registers 27 new sources (Pass A x5, Pass B x8, Pass C x14).

Read-modify-write of cities.json; asserts the city-key count never drops,
rows stay strictly increasing, and each inserted row is chain-continuous
with the merged timeline (seed transitions + existing overrides).
"""
import json, os, sys

DB = os.path.expanduser('~/workspace/goals/mit-licensed-timezone-history-database/db')
cities_p = os.path.join(DB, 'data/cities.json')
zones_p = os.path.join(DB, 'data/zones.json')
reg_p = os.path.join(DB, 'sources/registry.json')
HID = os.path.expanduser('~/workspace/goals/mit-licensed-timezone-history-database/hidden_files')

cities = json.load(open(cities_p))
zones = json.load(open(zones_p))
reg = json.load(open(reg_p))
n_before = len(cities)

# ---- sources ----
new_sources = []
for fn in ['mop37-A-findings.json', 'mop37-B-findings.json', 'mop37-C-findings.json']:
    d = json.load(open(os.path.join(HID, fn)))
    new_sources.extend(d.get('new_sources', []))

registered = 0
for s in new_sources:
    key = s['key']
    entry = {k: v for k, v in s.items() if k != 'key'}
    if key not in reg:
        reg[key] = entry
        registered += 1
json.dump(reg, open(reg_p, 'w'), indent=1, ensure_ascii=False)
print(f'registered {registered} new sources ({len(new_sources)} in findings)')

# ---- rows ----
dC = json.load(open(os.path.join(HID, 'mop37-C-findings.json')))
rows_to_add = dC['override_rows']
assert set(rows_to_add) <= set(cities), 'unknown city key'

def merged_chain(city_key):
    """(at_utc, offset_before, offset_after, origin) sorted, seed + overrides."""
    z = zones[cities[city_key]['default_zone']]['transitions']
    items = [(t['at_utc'], t['offset_before_s'], t['offset_after_s'], 'seed') for t in z]
    items += [(r['at_utc'], r['offset_before_s'], r['offset_after_s'], 'ovr')
              for r in cities[city_key]['overrides']]
    items.sort(key=lambda x: x[0])
    return items

# pre-check: chain continuity at each insertion point, strictly increasing.
# Insert rows into a working copy of the chain one by one so later rows see
# the offset state left by earlier ones.
for city_key, rows in rows_to_add.items():
    chain = merged_chain(city_key)
    for r in sorted(rows, key=lambda x: x['at_utc']):
        at = r['at_utc']
        assert at not in [i[0] for i in chain], f'{city_key}: duplicate instant {at}'
        prev = [i for i in chain if i[0] < at][-1]
        assert prev[2] == r['offset_before_s'], (
            f'{city_key} {at}: chain break, prev effective {prev[2]} != '
            f'offset_before {r["offset_before_s"]}')
        chain.append((at, r['offset_before_s'], r['offset_after_s'], 'new'))
        chain.sort(key=lambda x: x[0])

total = 0
for city_key, rows in rows_to_add.items():
    cities[city_key]['overrides'].extend(rows)
    cities[city_key]['overrides'].sort(key=lambda r: r['at_utc'])
    # strictly increasing
    ats = [r['at_utc'] for r in cities[city_key]['overrides']]
    assert len(ats) == len(set(ats)) and ats == sorted(ats), f'{city_key}: not strictly increasing'
    total += len(rows)

json.dump(cities, open(cities_p, 'w'), indent=1, ensure_ascii=False)
assert len(cities) == n_before, 'CITY COUNT CHANGED — abort'
print(f'added {total} override rows to {len(rows_to_add)} cities; city keys {n_before} unchanged')

# ---- attributions + validate ----
sys.path.insert(0, os.path.join(DB, 'tools'))
from compile_tzdata import regenerate_attributions
regenerate_attributions(DB)
print('ATTRIBUTIONS.md regenerated')

import subprocess
r = subprocess.run([sys.executable, os.path.join(DB, 'tools/validate.py')],
                   capture_output=True, text=True, cwd=DB)
print(r.stdout[-500:])
if r.returncode != 0:
    print(r.stderr[-500:]); sys.exit(r.returncode)
print('validate exit', r.returncode)
