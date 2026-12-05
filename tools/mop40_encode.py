#!/usr/bin/env python3
"""mop-up-40: m38-manitoba-1964-66 — Manitoba 1964/65/66 DST seed corrections.

Statutory framework (primary: Manitoba Gov. news release 1967-02-03,
src_mb_news_1967_02_03; Bill 34 assent 1963-05-06; Bill 41 assent 1965-04-22):
DST = last Sunday in April -> first Sunday after Labour Day, province-wide;
from 1965 Metro Winnipeg (by bylaw) extended to the last Sunday in October.
The tzdata seed has NO 1964/65 rows for America/Winnipeg (Shanks-derived
absence-of-records) and encodes 1966 as Apr 24 -> Oct 30 zone-wide (Metro-only).

Live-browser press verification (newspaperarchive.com OCR snippets, 2026-10-18):
- Tribune 1964-04-25: 'Daylight Saving Time starts officially throughout
  Manitoba at 2 a.m. Sunday.' (Free Press same date: 'begins at midnight
  Saturday' — hour conflict noted in the row.)
- Brandon Sun 1965-04-24: 'Daylight Saving Time comes to Brandon Sunday at
  2 a.m. ... 2 a.m. CST becomes 3 a.m. CDT.'
- Arborg Lake Centre News 1965-09-10: 'Turn Your Clocks Back Saturday' —
  rural Manitoba fell back while Metro kept DST to late October (split real).
- Tribune 1965-10-30: 'As of 2 a.m. Sunday all of Manitoba will return to
  Standard Time. This year, Metro Winnipeg had daylight saving extended...'
  (Metro fall-back Oct 31, 2 a.m.).
- Brandon Sun 1966-09-09: municipalities revert 'on the first Sunday after
  Labour Day' (rest-of-province fall-back Sep 11, 1966).
- Free Press 1966-10-29: 'Winnipeg will revert to central standard time ...
  at 2 am, Sunday.' (Metro fall-back Oct 30, 2 a.m. — matches the seed).

Rows (10): winnipeg-mb x4 (1964 spring+fall; 1965 spring + Metro Oct-31 fall);
brandon-mb x6 (1964 spring+fall; 1965 spring+fall; 1966 Sep-11 correction +
Oct-30 no-op). 1966 Metro rows = seed matches (no rows on winnipeg-mb).
Fall-backs encoded at 2:00 AM CST (08:00Z) per the db/seed convention;
certainty probable throughout (statutory dates certain-as-law; hours from
press snippets, except the 1964 fall which rests on the 1963-row convention).

Read-modify-write of cities.json; asserts city-key count never drops, rows
strictly increasing within overrides, and merged-chain continuity.
"""
import json, os, sys

DB = os.path.expanduser('~/workspace/goals/mit-licensed-timezone-history-database/db')
cities_p = os.path.join(DB, 'data/cities.json')
zones_p = os.path.join(DB, 'data/zones.json')
reg_p = os.path.join(DB, 'sources/registry.json')

cities = json.load(open(cities_p))
zones = json.load(open(zones_p))
reg = json.load(open(reg_p))
n_before = len(cities)
print('city keys before:', n_before)

LIC = 'copyrighted (facts cited; no text copied)'
new_sources = [
    {'key': 'src_mop40_tribune_19640425', 'license': LIC,
     'title': 'Winnipeg Evening Tribune, 1964-04-25 — clock-ahead notice (OCR snippet via newspaperarchive.com)',
     'url': 'https://newspaperarchive.com/search/location/ca/mb/winnipeg/',
     'note': '"Daylight Saving Time starts officially throughout Manitoba at 2 a.m. Sunday" (Sat Apr 25, 1964; switch Sun Apr 26). Facts only; snippet.'},
    {'key': 'src_mop40_freepress_19640425', 'license': LIC,
     'title': 'Winnipeg Free Press, 1964-04-25 — "DST Starts At Midnight Tonight" (OCR snippet via newspaperarchive.com)',
     'url': 'https://newspaperarchive.com/search/location/ca/mb/winnipeg/',
     'note': 'Says "Officially, daylight saving time begins at midnight Saturday" — conflicts with the Tribune\'s 2 a.m.; the 2-a.m. statutory form is encoded, conflict flagged.'},
    {'key': 'src_mop40_brandonsun_19650424', 'license': LIC,
     'title': 'Brandon Sun, 1965-04-24 — "Daylight Time Starts Sunday" (OCR snippet via newspaperarchive.com)',
     'url': 'https://newspaperarchive.com/brandon-sun-may-27-1965-p-1/',
     'note': '"Daylight Saving Time comes to Brandon Sunday at 2 a.m. ... 2 a.m. CST becomes 3 a.m. CDT" (switch Sun Apr 25, 1965). Facts only; snippet.'},
    {'key': 'src_mop40_arbor_lakecentre_19650910', 'license': LIC,
     'title': 'Arborg Lake Centre News, 1965-09-10 — "Turn Your Clocks Back Saturday" (OCR snippet via newspaperarchive.com)',
     'url': 'https://newspaperarchive.com/search/location/ca/mb/brandon/brandon-daily-sun/',
     'note': 'Rural Manitoba turned back Sat Sep 11, 1965 while noting DST continued (Metro Winnipeg) to late October — confirms the 1965 Metro/rest split. Facts only; snippet.'},
    {'key': 'src_mop40_tribune_19651030', 'license': LIC,
     'title': 'Winnipeg Evening Tribune, 1965-10-30 — "Clocks turn back one hour Sunday" (OCR snippet via newspaperarchive.com)',
     'url': 'https://newspaperarchive.com/search/location/ca/mb/winnipeg/',
     'note': '"As of 2 a.m. Sunday all of Manitoba will return to Standard Time. This year, Metro Winnipeg had daylight saving extended..." (switch Sun Oct 31, 1965). Facts only; snippet.'},
    {'key': 'src_mop40_brandonsun_19660909', 'license': LIC,
     'title': 'Brandon Sun, 1966-09-09 — fall-back notice (OCR snippet via newspaperarchive.com)',
     'url': 'https://newspaperarchive.com/search/location/ca/mb/brandon/brandon-daily-sun/',
     'note': 'Municipalities revert "on the first Sunday after Labour Day" (= Sep 11, 1966). Facts only; snippet.'},
    {'key': 'src_mop40_freepress_19661029', 'license': LIC,
     'title': 'Winnipeg Free Press, 1966-10-29 — "Clocks Lose Hour Tonight" (OCR snippet via newspaperarchive.com)',
     'url': 'https://newspaperarchive.com/search/location/ca/mb/winnipeg/',
     'note': '"Winnipeg will revert to central standard time, from central daylight, at 2 am, Sunday" (switch Sun Oct 30, 1966). Matches the seed instant. Facts only; snippet.'},
]
registered = 0
for s in new_sources:
    if s['key'] not in reg:
        reg[s['key']] = {k: v for k, v in s.items() if k != 'key'}
        registered += 1
json.dump(reg, open(reg_p, 'w'), indent=1, ensure_ascii=False)
print(f'registered {registered} new sources')

SRC_STAT = 'src_mb_news_1967_02_03'
for s in [SRC_STAT]:
    assert s in reg, f'missing source {s}'

def row(at, bo, ao, kind, src, cert, note):
    return {'at_utc': at, 'offset_before_s': bo, 'offset_after_s': ao,
            'abbr_before': None, 'abbr_after': None, 'kind': kind,
            'source': src, 'certainty': cert, 'note': note}

W = [
    row('1964-04-26T08:00:00Z', -21600, -18000, 'dst',
        'src_mop40_tribune_19640425', 'probable',
        '1964 spring: Official Time Act 1963 (last Sunday April) + Tribune 1964-04-25 "DST starts officially '
        'throughout Manitoba at 2 a.m. Sunday". Hour conflict: Free Press same date said "midnight Saturday"; '
        'the 2 a.m. statutory form is encoded.'),
    row('1964-09-13T08:00:00Z', -18000, -21600, 'dst',
        SRC_STAT, 'probable',
        '1964 fall: first Sunday after Labour Day 1964 (= Sep 13) under the unamended 1963 Act. No 1964 '
        'fall-back press verbatim located; hour 2 a.m. CST by the 1963-row/1965-66-press convention.'),
    row('1965-04-25T08:00:00Z', -21600, -18000, 'dst',
        'src_mop40_brandonsun_19650424', 'probable',
        '1965 spring (province-wide): last Sunday April 1965 under the Act; Brandon Sun 1965-04-24: Brandon '
        '2 a.m. CST -> 3 a.m. CDT.'),
    row('1965-10-31T08:00:00Z', -18000, -21600, 'dst',
        'src_mop40_tribune_19651030', 'probable',
        '1965 Metro Winnipeg fall: Bill 41 extension exercised — Tribune 1965-10-30 "As of 2 a.m. Sunday ... '
        'Metro Winnipeg had daylight saving extended".'),
]
B = [
    row('1964-04-26T08:00:00Z', -21600, -18000, 'dst',
        'src_mop40_tribune_19640425', 'probable',
        '1964 spring (province-wide): as winnipeg-mb; same hour conflict noted.'),
    row('1964-09-13T08:00:00Z', -18000, -21600, 'dst',
        SRC_STAT, 'probable',
        '1964 fall (province-wide): as winnipeg-mb.'),
    row('1965-04-25T08:00:00Z', -21600, -18000, 'dst',
        'src_mop40_brandonsun_19650424', 'probable',
        '1965 spring (Brandon): Brandon Sun 1965-04-24 verbatim, 2 a.m. CST -> 3 a.m. CDT.'),
    row('1965-09-12T08:00:00Z', -18000, -21600, 'dst',
        'src_mop40_arbor_lakecentre_19650910', 'probable',
        '1965 rest-of-province fall: first Sunday after Labour Day 1965 (= Sep 12); Arborg Lake Centre News '
        '1965-09-10 confirms rural Manitoba fell back while Metro kept DST to late October. Hour by convention.'),
    row('1966-09-11T08:00:00Z', -18000, -21600, 'dst',
        'src_mop40_brandonsun_19660909', 'probable',
        '1966 rest-of-province fall CORRECTION: Brandon Sun 1966-09-09 — municipalities revert on the first '
        'Sunday after Labour Day (= Sep 11, 1966). The seed\'s 1966-10-30 fall is Metro-only. Hour by convention.'),
    row('1966-10-30T08:00:00Z', -21600, -21600, 'dst',
        SRC_STAT, 'probable',
        'No-op cancels the seed\'s 1966-10-30T08:00:00Z fall for Brandon: the Metro extension did not apply '
        'to the rest of the province (no opt-in bylaw found).'),
]

rows_to_add = {'winnipeg-mb': W, 'brandon-mb': B}
assert set(rows_to_add) <= set(cities), 'unknown city key'

for ck, rows in rows_to_add.items():
    for r in rows:
        assert r['source'] in reg, f"unregistered source {r['source']}"

def merged_chain(city_key):
    z = zones[cities[city_key]['default_zone']]['transitions']
    m = {}
    for t in z:
        m[t['at_utc']] = (t['offset_before_s'], t['offset_after_s'])
    for r in cities[city_key]['overrides']:
        m[r['at_utc']] = (r['offset_before_s'], r['offset_after_s'])
    return m

for city_key, rows in rows_to_add.items():
    chain = merged_chain(city_key)
    for r in sorted(rows, key=lambda x: x['at_utc']):
        at = r['at_utc']
        ovr_ats = [x['at_utc'] for x in cities[city_key]['overrides']]
        assert at not in ovr_ats, f'{city_key}: duplicate override instant {at}'
        prev_at = max(k for k in chain if k < at)
        assert chain[prev_at][1] == r['offset_before_s'], (
            f'{city_key} {at}: chain break, prev effective {chain[prev_at][1]} '
            f'!= offset_before {r["offset_before_s"]}')
        chain[at] = (r['offset_before_s'], r['offset_after_s'])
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
