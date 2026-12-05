#!/usr/bin/env python3
"""mop-up-38: m25-winnipeg-1963-seed — Manitoba 1963 DST seed correction.

Thread A (statute): 1963 Bill No. 34 'An Act to provide for the Observance of
Official Time in the Province' (short title 'The Official Time Act'), passed
3rd reading Sat May 4, 1963 (36-15), assent May 6, 1963. Rule: last Sunday in
April -> first Sunday after Labour Day, province-wide, overriding municipal
schemes. Fall-back 1963 = Sun Sep 8 (date certain).
Thread B (press + live browser, U of M Digital Collections):
- Tribune 1963-04-27 p.43 'PUT CLOCKS AHEAD ONE HOUR TONIGHT': Greater
  Winnipeg municipal start night of Sat Apr 27 (= 1963-04-28T08:00:00Z) —
  the seed's spring instant is VERIFIED for Winnipeg; no spring rows there.
- Tribune 1963-05-04 p.25: all Manitoba to DST on MAY 12 (not May 15);
  'The May 12 date would apply this year'; single uniform time province-wide.
- Tribune 1963-09-06 p.13 'TURN CLOCKS BACK ONE HOUR SATURDAY': Saturday
  Sep 7 was the last day of DST in Manitoba — fall-back Sun Sep 8, refuting
  the seed's Sep-22 fall (and Sep-29/Oct-27 candidates).

Rows (6): winnipeg-mb x2 (Sep-8 correction + Sep-22 no-op; spring verified
as seed-match, no rows); brandon-mb x4 (Apr-28 no-op, May-12 correction,
Sep-8 correction, Sep-22 no-op). Hours 2:00 a.m. local presumed from the
1967 act's identical statutory form -> probable throughout.

Read-modify-write of cities.json; asserts city-key count never drops, rows
strictly increasing within overrides, and merged-chain continuity.
"""
import json, os, sys

DB = os.path.expanduser('~/workspace/goals/mit-licensed-timezone-history-database/db')
cities_p = os.path.join(DB, 'data/cities.json')
zones_p = os.path.join(DB, 'data/zones.json')
reg_p = os.path.join(DB, 'sources/registry.json')
HID = os.path.join(DB, 'hidden_files')

cities = json.load(open(cities_p))
zones = json.load(open(zones_p))
reg = json.load(open(reg_p))
n_before = len(cities)
print('city keys before:', n_before)

# ---- sources ----
new_sources = []
for fn in ['mop38-direct-findings.json', 'mop38-A-findings.json', 'mop38-B-findings.json']:
    d = json.load(open(os.path.join(HID, fn)))
    new_sources.extend(d.get('new_sources', []))

registered = 0
for s in new_sources:
    key = s['key']
    entry = {k: v for k, v in s.items() if k != 'key'}
    if key not in reg:
        reg[key] = entry
        registered += 1
    else:
        # enrich note if the existing entry is thinner (keep first-seen title/url)
        pass
json.dump(reg, open(reg_p, 'w'), indent=1, ensure_ascii=False)
print(f'registered {registered} new sources ({len(new_sources)} proposed)')

# ---- rows ----
dB = json.load(open(os.path.join(HID, 'mop38-B-findings.json')))
rows_to_add = dB['override_rows']
assert set(rows_to_add) <= set(cities), 'unknown city key'

# validate every cited source exists in the registry
for ck, rows in rows_to_add.items():
    for r in rows:
        assert r['source'] in reg, f"unregistered source {r['source']}"

def merged_chain(city_key):
    z = zones[cities[city_key]['default_zone']]['transitions']
    m = {}
    for t in z:
        m[t['at_utc']] = (t['offset_before_s'], t['offset_after_s'])
    for r in cities[city_key]['overrides']:
        m[r['at_utc']] = (r['offset_before_s'], r['offset_after_s'])  # override wins
    return m

for city_key, rows in rows_to_add.items():
    chain = merged_chain(city_key)
    for r in sorted(rows, key=lambda x: x['at_utc']):
        at = r['at_utc']
        # duplicate instant allowed only against the SEED (override cancels it)
        ovr_ats = [x['at_utc'] for x in cities[city_key]['overrides']]
        assert at not in ovr_ats, f'{city_key}: duplicate override instant {at}'
        prev_at = max(k for k in chain if k < at)
        assert chain[prev_at][1] == r['offset_before_s'], (
            f'{city_key} {at}: chain break, prev effective {chain[prev_at][1]} '
            f'!= offset_before {r["offset_before_s"]}')
        chain[at] = (r['offset_before_s'], r['offset_after_s'])
    # full continuity sweep incl. new rows
    ats = sorted(chain)
    for i in range(1, len(ats)):
        assert chain[ats[i]][0] == chain[ats[i-1]][1], (
            f'{city_key}: break between {ats[i-1]} and {ats[i]}')
    print(f'{city_key}: {len(rows)} rows chain-OK')

total = 0
for city_key, rows in rows_to_add.items():
    cities[city_key]['overrides'].extend(rows)
    cities[city_key]['overrides'].sort(key=lambda r: r['at_utc'])
    ats = [r['at_utc'] for r in cities[city_key]['overrides']]
    assert len(ats) == len(set(ats)) and ats == sorted(ats), f'{city_key}: overrides not strictly increasing'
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
print(r.stdout[-600:])
if r.returncode != 0:
    print(r.stderr[-600:]); sys.exit(r.returncode)
print('validate exit', r.returncode)
