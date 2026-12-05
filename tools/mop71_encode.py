#!/usr/bin/env python3
"""Mop-up-71 encoder: t10c-2 Majuro +11->+12 / Oct-1969 TTPI shift.

Load-bearing correction (verified by direct page-image read this run):
NBS Circular 496 (1950) lists the Marshall Islands at 150W / W / 10s = UTC-10,
NOT +12 as the mop-up-39 note claimed (that reading took the adjacent row).
Working model becomes: +11 (Japanese) -> -10 (Navy 1944-~1950) -> +12 (by 1966).
Rows: re-date majuro-mh's 1950 estimate to a +9->-10 estimated row, add an
estimated -10->+12 bracket-midpoint row (1958-01-01), refresh notes. ebeye-mh
notes get the same NBS-clause correction (rows unchanged: Thompson/Castle
support Kwajalein's +12 independently).
"""
import json, os, subprocess, sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, 'data', 'cities.json')
reg_p = os.path.join(DB, 'sources', 'registry.json')

cities = json.load(open(cities_p))
reg = json.load(open(reg_p))
n_before = len(cities)
assert n_before == 794, f'city count {n_before} != 794'

# ---------------- new / corrected registry entries ----------------
reg['src_mop39_nbs_c496']['note'] = (
    "Mop-up-39 reading (SUPERSEDED): read the row as 'East 180 ... Zone Number -12, "
    "Letter M ... 12f' = +12. Mop-up-71 CORRECTION, verified by direct page-image read "
    "of the NBS C496 PDF (Table 1, p.22): the Marshall Islands row is 'North Pacific | "
    "West 150 | +10 | W | 10s | 5s' = UTC-10 (10 hours SLOWER than Greenwich; 5h slower "
    "than Washington; letter W is the nautical -10). The +12 figures the earlier reader "
    "saw belong to the following table row and were misattributed. -10 is the Navy-era "
    "civil figure for the Marshalls, attested c.1950.")

reg['src_mop71_nbs_c496_read'] = {
    "id": "src_mop71_nbs_c496_read",
    "title": "NBS Circular 496 (1950), Table 1 p.22, 'Marshall Islands -- North Pacific' "
             "row read from page image: standard meridian 150W, zone number +10, "
             "letter W, '10s' (10 hours slower than Greenwich) = UTC-10",
    "url": "https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular496.pdf",
    "license": "Public domain (US government work)",
    "attribution": "National Bureau of Standards",
    "note": "Mop-up-71: direct page-image verification correcting the mop-up-39 '+12' "
            "misreading (which had taken the adjacent table row). Neighboring rows "
            "calibrate the reading: Midway West 165 / +11 / X / 11s = -11, correct.",
}
reg['src_mop71_eggert_20181118'] = {
    "id": "src_mop71_eggert_20181118",
    "title": "Paul Eggert, tz@iana.org, 2018-11-18: 'I'm inclined to take Shanks's "
             "word for the 1969 change'",
    "url": "https://lists.iana.org/hyperkitty/list/tz@iana.org/message/55ZXWPOUT2NBR4QY3YGOTTFVY7KZQPPI/",
    "license": "public domain (mailing-list post)",
    "attribution": "Paul Eggert",
    "note": "Mop-up-71: Eggert's admission that the 1969-Oct Pacific rows are Shanks's "
            "guesses retained for lack of better evidence.",
}
reg['src_mop71_tzdata_main_20261022'] = {
    "id": "src_mop71_tzdata_main_20261022",
    "title": "tzdata australasia (eggert/tz main branch, fetched 2026-10-22): no "
             "'1969 Sep' Pacific/Majuro row; no 'Majuro' string at all",
    "url": "https://raw.githubusercontent.com/eggert/tz/main/australasia",
    "license": "public domain (tzdata)",
    "attribution": "IANA tzdata",
    "note": "Mop-up-71: the seed's 1969-09-30T13:00Z Pacific/Majuro row does not exist "
            "in current tzdata -- a seed-vs-current version difference under "
            "investigation (zone layer stays per standing rule).",
}

# ---------------- majuro-mh ----------------
m = cities['majuro-mh']
ov = m['overrides']
assert len(ov) == 7, f"majuro rows {len(ov)} != 7"

# row 4: 1944-01-29 no-op, keep values, rewrite note
r4 = ov[4]
assert r4['at_utc'] == '1944-01-29T15:00:00Z'
r4['note'] = (
    "Mop-up-39: cancels the seed's +09->+11. The +11 baseline is 1944 war-situation "
    "inference (Shanks). Mop-up-71 CORRECTION: the mop-up-39 note's 'NBS C496 (1950) "
    "lists Marshall Islands +12' was a misreading (verified from the page image -- "
    "C496 lists 150W / W / 10s = -10; the +12 figures belonged to the adjacent row). "
    "The Navy set -10 after the 1944 capture (see next row). TTAS 1966-09-01 schedule "
    "arithmetic and Air Micronesia 1970-02-01 ('MAJURO......+12', 'same day as Guam') "
    "confirm +12 by the 1960s.")

# row 5: was +9->+12 estimated; now +9->-10 estimated (the NBS -10 attestation)
r5 = ov[5]
assert r5['at_utc'] == '1950-01-01T00:00:00Z'
r5['offset_before_s'] = 32400
r5['offset_after_s'] = -36000
r5['abbr_before'] = '+09'
r5['abbr_after'] = '-10'
r5['kind'] = 'war'
r5['certainty'] = 'estimated'
r5['source'] = 'src_mop71_nbs_c496_read'
r5['note'] = (
    "Mop-up-71 correction (replaces the mop-up-39 '+12 per NBS C496' estimate, which "
    "misread the adjacent table row): NBS Circular 496 (1950), read from the page "
    "image, lists 'Marshall Islands -- North Pacific' at standard meridian 150W, "
    "zone letter W, '10s' (10 hours slower than Greenwich) = UTC-10 "
    "(src_mop71_nbs_c496_read). The US Navy evidently set -10 at/after the 1944 "
    "capture (Majuro secured 31 Jan 1944); -10 attested c.1950. The +09->-10 change "
    "instant is unlocated, bracketed (1944-01, 1950]; anchored at year-start as "
    "estimation convention, NOT the true date. The Oct-1968 Majuro +11 datum "
    "(suikawiki lead, unverified) stays rejected.")

# NEW row 6: estimated -10->+12 at bracket midpoint
new_row = {
    "at_utc": "1958-01-01T00:00:00Z",
    "offset_before_s": -36000,
    "offset_after_s": 43200,
    "abbr_before": "-10",
    "abbr_after": "+12",
    "kind": "admin",
    "source": "src_mop71_nbs_c496_read",
    "certainty": "estimated",
    "note": (
        "Mop-up-71: estimated -10->+12. Bracket (1950, 1966]: NBS C496 (1950) attests "
        "-10 for the civil Marshalls; +12 attested by the TTAS 1966-09-01 schedule "
        "and Air Micronesia 1970-02-01 timetable arithmetic (prior mop research). "
        "The Navy-to-TTPI move may have staged through +11; the Oct-1969 TTPI +1-shift "
        "hypothesis (t10c-2) remains the best candidate for a final +11->+12 step if "
        "Majuro was +11 in the 1960s -- no instrument located. Anchored at 1958-01-01 "
        "(bracket midpoint), NOT the true date."),
}

# row 6 (1969 no-op) -> index 7: refresh note
r6 = ov[6]
assert r6['at_utc'] == '1969-09-30T13:00:00Z'
r6['note'] = (
    "Mop-up-39/mop-up-71: cancels the seed's +11->+12 (Shanks phantom; Eggert "
    "2018-11-18 retained it 'for lack of better evidence', src_mop71_eggert_20181118). "
    "Majuro was +12 by 1966 (TTAS 1966; Air Micronesia 1970) -- no 1969 change "
    "occurred: TTPI Highlights Sep/Oct 1969, Pacific Islands Monthly Oct/Nov 1969, and "
    "Micronesian Reporter Q3 1969 searched this run, zero time-change mentions. The "
    "seed row does not exist in current tzdata (eggert/tz main, 2026-10-22: no "
    "'1969 Sep' transition, no 'Majuro' string at all -- src_mop71_tzdata_main_20261022), "
    "a seed-vs-current version difference under investigation; zone layer stays per "
    "standing rule.")

ov.insert(6, new_row)
ats = [r['at_utc'] for r in ov]
assert len(ats) == len(set(ats)) and ats == sorted(ats), 'majuro overrides not strictly increasing'

# merged-chain sanity: each row's offset_before must equal the effective offset
# carried into that instant (seed rows not cancelled apply between overrides).
# seed Pacific/Majuro: ...1941-03-31 +10->+9; 1944-01-29 +9->+11(cancelled); 1969-09-30 +11->+12(cancelled)
assert ov[4]['offset_before_s'] == 32400   # inherits seed 1941 +9 row
assert ov[5]['offset_before_s'] == 32400   # row 4 no-op kept +9
assert ov[6]['offset_before_s'] == -36000  # row 5 after
assert ov[7]['offset_before_s'] == 43200   # row 6 after

# ---------------- ebeye-mh: qualify the NBS clauses (rows unchanged) ----------------
e = cities['ebeye-mh']
eov = e['overrides']
assert len(eov) == 8
fix = ("NBS C496 (1950) lists the (civil) Marshall Islands at -10 "
       "(mop-up-71 page-image read; the earlier '+12' was a misread of the adjacent "
       "table row) -- Kwajalein's +12 was the separate missile-range/military regime, "
       "not the civil listing")
n4 = eov[4]['note']
assert 'NBS C496 (1950) lists Marshall Islands +12' in n4
eov[4]['note'] = n4.replace(
    'NBS C496 (1950) lists Marshall Islands +12',
    fix + '; JTF-7 Castle 1954')
n5 = eov[5]['note']
assert 'NBS C496 (1950) Marshall Islands +12' in n5
eov[5]['note'] = n5.replace(
    'NBS C496 (1950) Marshall Islands +12',
    fix)

json.dump(cities, open(cities_p, 'w'), indent=1, ensure_ascii=False)
assert len(cities) == n_before, 'CITY COUNT CHANGED — abort'
json.dump(reg, open(reg_p, 'w'), indent=1, ensure_ascii=False)
print(f'majuro-mh: 7 -> {len(ov)} overrides; ebeye-mh notes corrected; city keys {n_before} unchanged')

# ---------------- attributions + validate ----------------
sys.path.insert(0, os.path.join(DB, 'tools'))
from compile_tzdata import regenerate_attributions
regenerate_attributions(DB)
print('ATTRIBUTIONS.md regenerated')

r = subprocess.run([sys.executable, os.path.join(DB, 'tools/validate.py')],
                   capture_output=True, text=True, cwd=DB)
print(r.stdout[-600:])
if r.returncode != 0:
    print(r.stderr[-600:]); sys.exit(r.returncode)
print('validate exit', r.returncode)
