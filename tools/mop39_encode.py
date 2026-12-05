#!/usr/bin/env python3
"""mop-up-39: T10c followups — Marshall Islands date corrections (t10c-1, t10c-2),
Nauru NBS C406 note upgrade (t10c-3), Johnston LA-6405 direct-view note upgrade
(t10c-14), Canton -12 1937 attestation (t10c-8), Kosrae 1969/1999 honesty notes
(t10c-12, t10c-13).

Genuine corrections (Pass A, via 3 threads):
- Kwajalein (ebeye-mh): the db's 1944-02-01 +10->-12 estimated row is DISPROVEN
  (Thompson journal: +12 Asiatic-date in use 1950-07-24; NBS C496 (1950) lists
  Marshall Islands +12; JTF-7 Castle 1954 "zone time minus TWELVE (MIKE)"). The
  row is replaced: no-op at the seed's 1944-02-05 instant (cancels the seed's
  +09->+11), estimated +09->+12 anchored 1950-07-24 (Thompson bound), estimated
  +12->-12 anchored 1966-09-01 (TTAS schedule, first directly-viewed -12
  attestation; true adoption in (1950-07-24, 1968-10]).
- Majuro (majuro-mh): the seed's 1969-10-01 +11->+12 is a SHANKS PHANTOM --
  Majuro was +12 continuously from <=1950 (NBS C496; TTAS 1966 arithmetic;
  Air Micronesia 1970 explicit '+12'/'same day as Guam'). No-op at the seed's
  1944-01-29 instant (cancels +09->+11), estimated +09->+12 anchored 1950-01-01,
  no-op at 1969-09-30 (+12->+12).
Note upgrades (no value changes): tofol-fm 1998 row (Eggert 1999-11-04 admits
the 1999-01-01 was an assumption), kanton-ki 1937 row (Science News Letter
1937-05-29 attests -12 on 1937-06-08, pre-dating the Aug-1937 expeditions),
johnston-atoll-um rows (LA-6405 direct view; 'ships time' was McElhaney's
inference), yaren-nr/aiwo-nr 1921 rows (C406 direct view; bracket (1937,1941]).

Read-modify-write of cities.json; asserts city-key count never drops, rows
strictly increasing within overrides, and merged-chain continuity on touched
cities. Pre-existing breaks on untouched cities are not re-asserted here.
"""
import json, os, sys, subprocess

DB = os.path.expanduser('~/workspace/goals/mit-licensed-timezone-history-database/db')
cities_p = os.path.join(DB, 'data/cities.json')
zones_p = os.path.join(DB, 'data/zones.json')
reg_p = os.path.join(DB, 'sources/registry.json')

cities = json.load(open(cities_p))
zones = json.load(open(zones_p))
reg = json.load(open(reg_p))
n_before = len(cities)
print('city keys before:', n_before)

# ---------------- new sources ----------------
new_sources = {
 'src_mop39_thompson1950': {
  'title': 'Personal Journal - 1950-1952 (R.B. Thompson, USMC officer): Hickam departure 19:00 HST 22 Jul 1950, Kwajalein arrival 07:30 24 Jul 1950',
  'url': 'http://thompsonsanders.com/Assets/RBT/Journals/Journal_7-Kwajalein.htm',
  'license': 'facts-only (dates/times extracted, no prose copied)',
  'attribution': 'R.B. Thompson',
  'note': 'Mop-up-39: directly read. 19:00 HST 22 Jul = 05:00 UTC 23 Jul; arrival 07:30 local 24 Jul = 19:30 UTC 23 Jul on +12 (14.5 h elapsed, consistent with a C-54 + one refuel) vs 38.5 h on -12 (impossible). Proves Kwajalein on the Asiatic date at +12 (wall) on 1950-07-24 -- disproves the db\'s 1944-02-01 +10->-12 estimated row.'},
 'src_mop39_nbs_c496': {
  'title': 'U.S. National Bureau of Standards Circular 496: Standard Time Throughout the World (1950)',
  'url': 'https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular496.pdf',
  'license': 'Public domain (US government work)',
  'attribution': 'National Bureau of Standards',
  'note': 'Mop-up-39: table row "Marshall Islands ... North Pacific ... East 180 ... Zone Number -12, Letter M ... 12f" = +12 (12 hours faster than Greenwich) in 1950. Kwajalein not listed separately.'},
 'src_mop39_ttas1966': {
  'title': 'Trust Territory Air Service timetable, effective September 1, 1966 (Pan Am-operated; scan)',
  'url': 'http://www.timetableimages.com/ttimages/trust66.htm',
  'license': 'facts-only (schedule arithmetic extracted, no prose copied)',
  'attribution': 'Trust Territory Air Service / Pan American World Airways',
  'note': 'Mop-up-39: header "TRUST TERRITORY --- ALL TIMES LOCAL". FLT 400 KWA L 8:00A -> MAJ A 9:55A / FLT 401 MAJ L 10:25A -> KWA A 11:55A (~276 mi): legs are 1h55m/1h30m only if Majuro is +12 (at +11 they would be 2h55m/0h30m, the latter impossible) and -12 consistent for Kwajalein.'},
 'src_mop39_airmicronesia1970': {
  'title': 'Air Micronesia (Continental) timetable, effective February 1, 1970 (scan)',
  'url': 'https://web.archive.org/web/2004/http://www.airtimes.com/cgat/gu/airmicronesia/detail/timetable70020',
  'license': 'facts-only (times/verbatim notes extracted, no prose copied)',
  'attribution': 'Air Micronesia / Continental Air Lines',
  'note': 'Mop-up-39: "HOURS from GMT" column lists "MAJURO......+12" and "KWAJALEIN...-12". Footer verbatim: "Majuro observes same day as Guam--GMT plus 12:00" / "Kwajalein observes same day as Honolulu on local time--GMT minus 12:00."'},
 'src_mop39_cmh7088': {
  'title': 'CMH Pub 70-88-1, "Seize the High Ground: The Army in Space and Missile Defense" (U.S. Army Center of Military History)',
  'url': 'https://history.army.mil/html/books/070/70-88-1/cmhPub_70-88-1.pdf',
  'license': 'Public domain (US government work)',
  'attribution': 'U.S. Army Center of Military History',
  'note': 'Mop-up-39: "The Kwajalein Test Center was officially established on 1 October 1960" (Navy); "the transfer of the site from the U.S. Navy to the U.S. Army on 1 July 1964". Full text has zero "time zone" hits -- the dates are verified but their candidacy as the -12 switch date is NOT. Chronology also records "20 August 1993 Kwajalein converted to the west side of the international [dateline]".'},
 'src_mop39_army_ivy': {
  'title': 'U.S. Army, "The Island is Missing!" on Operation Ivy (Mike shot, Enewetak, 1952-11-01)',
  'url': 'https://www.army.mil/article-amp/47341',
  'license': 'Public domain (US government work)',
  'attribution': 'U.S. Army',
  'note': 'Mop-up-39: "H-hour for the Mike bomb was at 7:15 on the morning of November 1 (October 31 in the continental U.S. time zone)" -- 07:15 local 1 Nov = 19:15 GMT 31 Oct = +12 operational time at Enewetak (northern Marshalls), Nov 1952.'},
 'src_mop39_jtf7_castle': {
  'title': 'CTG 7.3 Operation Orders No. 4-54 / No. 5-54 (Operation Castle, Feb 1954), via ICAAD nuclear docs archive',
  'url': 'https://rminucleardocs.icaad.ngo/api/files/161067633015948hqyy6yp8q.pdf',
  'license': 'Public domain (US government work)',
  'attribution': 'Commander Task Group 7.3, Joint Task Force 7',
  'note': 'Mop-up-39: order dated 15 February 1954 with schedule column "MIKE Date and Time of Commencement" and instruction "Use zone time minus TWELVE (MIKE)". U.S. task force in the Marshalls on Mike (+12) in Feb 1954.'},
 'src_mop39_eggert1999_kosrae': {
  'title': 'Paul Eggert, tz mailing list, 1999-11-04 ("proposed tz fix for Brazil, Tasmania, Romania, Kosrae, Tonga, etc.")',
  'url': 'https://mm.icann.org/pipermail/tz/1999-November/035745.html',
  'license': 'public mailing-list archive (facts extracted, no prose reproduced)',
  'attribution': 'Paul Eggert',
  'note': 'Mop-up-39: verbatim "We don\'t know when Kosrae switched from GMT+12; assume January 1 for now" -- tzdata\'s 1999-01-01 was always an admitted assumption, anchored only by the FSM Visitors Board page of 1999-01-26.'},
 'src_mop39_snl1937': {
  'title': 'Science News Letter, Vol. 31 No. 842 (May 29, 1937), pp. 340-341: June 8, 1937 total solar eclipse at Canton and Enderbury Islands',
  'url': 'https://archive.org/download/sim_science-news-us_1937-05-29_31_842/sim_science-news-us_1937-05-29_31_842.pdf',
  'license': 'facts-only (date/time equivalence extracted, no prose copied)',
  'attribution': 'Science Service / James Stokley',
  'note': 'Mop-up-39: "The total eclipse occurs at each about 7:07 a.m. local time, or 2:07 p.m. Eastern Standard Time" -- 19:07 UTC both ways, so Canton was exactly UTC-12 on 1937-06-08. The article\'s "sun about 23 degrees above the horizon" independently corroborates -12 over -11/-10:30 (~21.7 deg vs ~8 deg). Two months BEFORE the Aug-1937 British occupation/US settlement expeditions.'},
 'src_mop39_frus1937_d91': {
  'title': 'FRUS 1937, Vol. II, doc. 91 (British Order-in-Council of March 18, 1937: Phoenix Group into the Gilbert and Ellice Islands Colony); FRUS 1938, Vol. II, doc. 69 (British naval party occupied Canton Aug 5, 1937)',
  'url': 'https://history.state.gov/historicaldocuments/frus1937v02/d91',
  'license': 'Public domain (US government work)',
  'attribution': 'U.S. Department of State',
  'note': 'Mop-up-39: British occupation of Canton Aug 5, 1937; settlers/equipment expedition sailed Aug 27, 1937 -- both AFTER the 1937-06-08 -12 attestation, so the -12 was de facto island time, not a product of the expeditions.'},
}
registered = 0
for key, entry in new_sources.items():
    if key not in reg:
        reg[key] = entry
        registered += 1
json.dump(reg, open(reg_p, 'w'), indent=1, ensure_ascii=False)
print(f'registered {registered} new sources')

# ---------------- row edits ----------------
S = 'src_mop39_nbs_c496'
TH = 'src_mop39_thompson1950'
TT = 'src_mop39_ttas1966'
AM = 'src_mop39_airmicronesia1970'
CMH = 'src_mop39_cmh7088'
IVY = 'src_mop39_army_ivy'
JTF = 'src_mop39_jtf7_castle'

def R(at, bo, ao, ab, aa, kind, src, cert, note):
    return {'at_utc': at, 'offset_before_s': bo, 'offset_after_s': ao,
            'abbr_before': ab, 'abbr_after': aa, 'kind': kind,
            'source': src, 'certainty': cert, 'note': note}

# --- ebeye-mh: replace the disproven 1944-02-01 row ---
ek = 'ebeye-mh'
ovr = cities[ek]['overrides']
old = [r for r in ovr if r['at_utc'] == '1944-02-01T00:00:00Z']
assert len(old) == 1 and old[0]['offset_after_s'] == -43200, 'expected disproven 1944-02-01 row'
ovr.remove(old[0])
print('ebeye-mh: removed disproven 1944-02-01 +10->-12 row')

new_ebeye = [
 R('1944-02-05T15:00:00Z', 32400, 32400, '+09', '+09', 'war', S, 'disputed',
   "Mop-up-39: cancels the seed's +09->+11. The capture-restores-+11 is Shanks/war-situation inference; post-capture Kwajalein ran +12 (Mike) on the Asiatic date -- Thompson journal proves +12 in use 1950-07-24, NBS C496 (1950) lists Marshall Islands +12, JTF-7 Castle 1954 'zone time minus TWELVE (MIKE)'. Exact +09->+12 adoption instant unlocated. REPLACES the disproven 1944-02-01 +10->-12 estimated row."),
 R('1950-07-24T00:00:00Z', 32400, 43200, '+09', '+12', 'war', TH, 'estimated',
   "Mop-up-39 estimated: +12 (Mike, Asiatic date) verified in use -- Thompson's 1950-07-24 arrival (14.5 h Hickam->Kwajalein arithmetic); NBS C496 (1950) Marshall Islands +12; Enewetak Mike-shot 1952-11-01 07:15 local = 19:15 GMT; JTF-7 Castle Feb 1954. Adoption instant unlocated, in [1944-02, 1950-07-24]; anchored at the Thompson attestation bound, NOT the true date."),
 R('1966-09-01T00:00:00Z', 43200, -43200, '+12', '-12', 'admin', TT, 'estimated',
   "Mop-up-39 estimated: -12 first attested by the TTAS 1966-09-01 Pan Am schedule ('ALL TIMES LOCAL' flight-time arithmetic); Air Micronesia 1970-02-01 explicit 'KWAJALEIN...-12' ('same day as Honolulu--GMT minus 12:00'). True adoption in (1950-07-24, 1968-10]; 1960-10-01 (KTC established, Navy) and 1964-07-01 (Navy->Army transfer) are verified dates (CMH) but unverified as the switch. Anchored at first directly-viewed attestation."),
]
for r in cities[ek]['overrides']:
    if r['at_utc'] == '1969-09-30T13:00:00Z':
        r['note'] = ("No-op: cancels the seed's +11->-12 at this instant -- the seed row is doubly wrong: "
                     "Kwajalein was already -12 (TTAS 1966-09-01, Air Micronesia 1970-02-01) and its pre-switch "
                     "offset was +12, not +11. (Mop-up-39 update.)")
print('ebeye-mh: 1969 no-op note updated')

# --- majuro-mh ---
mk = 'majuro-mh'
new_majuro = [
 R('1944-01-29T15:00:00Z', 32400, 32400, '+09', '+09', 'war', S, 'disputed',
   "Mop-up-39: cancels the seed's +09->+11. The +11 baseline is 1944 war-situation inference (Shanks); NBS C496 (1950) lists Marshall Islands +12; TTAS 1966-09-01 schedule arithmetic and Air Micronesia 1970-02-01 ('MAJURO......+12', 'same day as Guam') confirm +12. Exact +09->+12 adoption instant unlocated."),
 R('1950-01-01T00:00:00Z', 32400, 43200, '+09', '+12', 'war', S, 'estimated',
   "Mop-up-39 estimated: Marshall Islands +12 per NBS C496 (1950); corroborated by TTAS 1966 schedule arithmetic and Air Micronesia 1970-02-01 verbatim. Adoption instant unlocated, in [1944-01, 1950]; anchored at year-start as estimation convention, NOT the true date. The Oct-1968 Majuro +11 datum (suikawiki lead, unverified) is rejected -- it would demand an unevidenced +12->+11->+12 double flip."),
 R('1969-09-30T13:00:00Z', 43200, 43200, '+12', '+12', 'war', AM, 'probable',
   "Mop-up-39: cancels the seed's +11->+12 (Shanks phantom; retained on Shanks's authority per Eggert 2018-11-19). Majuro was +12 continuously from <=1950 (NBS C496; TTAS 1966; Air Micronesia 1970); TTPI Highlights Oct 1969, Micronesian Reporter Oct 1969, UN T/1716 all silent -- no 1969 change occurred."),
]

# note-only updates
def set_note(ck, at, note, sources=None):
    rows = [r for r in cities[ck]['overrides'] if r['at_utc'] == at]
    assert len(rows) == 1, f'{ck} {at}: row not found'
    rows[0]['note'] = note
    if sources:
        rows[0]['source'] = sources if len(sources) > 1 else sources[0]

set_note('tofol-fm', '1998-12-31T12:00:00Z',
 "Downgrades the seed's 'certain' to probable. tzdata's 1999-01-01 is Eggert's admitted assumption (tz-list 1999-11-04: 'We don't know when Kosrae switched from GMT+12; assume January 1 for now'); the switch is confirmed only in (1997-12, 1999-01-26] (FSM Visitors Board). Micronesian Reporter Oct 1969 + Jan 1970, TTPI Highlights Nov 1969, PIM Nov/Dec 1969, and the 1980 TTPI Code are all silent on any Oct-1969 +11->+12 instrument -- likely an unpublished High Commissioner directive (TTPI microfilm only). (Mop-up-39 update.)")

set_note('kanton-ki', '1937-08-31T00:00:00Z',
 "T11: Canton LMT -11:26:53 -> -12:00:00 at the seed's Pacific/Kanton instant (replaces the seed's reference-meridian row; seed instant kept for chain continuity). Mop-up-39: Science News Letter 1937-05-29 (pp. 340-341) attests Canton at -12 on 1937-06-08 ('7:07 a.m. local time, or 2:07 p.m. EST' = 19:07 UTC both; solar-altitude cross-check rules out -11/-10:30) -- two months BEFORE the Aug-1937 British occupation/US settlement (FRUS 1937 d91 / 1938 d69). The -12 was de facto island time; adopting authority and exact adoption date still unknown. (See also src_mop39_snl1937, src_mop39_frus1937_d91.)")

set_note('johnston-atoll-um', '1958-08-01T00:00:00Z',
 "Mop-up-39 (direct archive.org view of LA-6405, PD): Table I fn e: 'JI Time = Hawaii Time Minus One Hour.' First documented -11 use: Operation Hardtack I Teak, 1958-08-01T10:50Z; onset unknown -- row kept at 1958-08-01T00:00Z, estimated. The document says nothing about ships vs island -- the 'ships' time' framing is McElhaney's 2014 tz-list inference, not Hoerlin's text.")

set_note('johnston-atoll-um', '1962-11-04T00:00:00Z',
 "Mop-up-39 (direct LA-6405 view, PD): last documented -11 use: Operation Fishbowl Tightrope, 1962-11-04T07:30Z (JI local 1962-11-03 20:30); return bound estimated. Whether -11 was in force between the test series (Sep 1958-Jul 1962) is not established.")

nr_note = ("Mop-up-1 correction: the seed's 1921-01-15 +11:30 is contradicted -- NBS Circular 399 (1932) and Circular 406 "
 "(1935) both list Nauru at +11 (165 deg E). The 1921-01-15 DATE is genuine (NBS 406 adoption table: '1921 January 15 -- "
 "Costa Rica, Nauru') but the offset adopted was +11. +11:30 is confirmed by 1941 (Japanese chart, per T10c research) and as "
 "the 'Present Time' in force 1978-12-21 (Nauru Standard Time Act 1978 s.2). Mop-up-39: C406 viewed directly (nvlpubs PDF, "
 "issued 1935-03-20, Gould; Table 4 p.19 '11 fast' = +11:00); the +11->+11:30 change brackets (1937, 1941] -- the 1941 "
 "Japanese chart traces to SuikaWiki citing an unidentified '1941 Japanese government time-zone map', publisher/title "
 "unlocated -- exact instrument unlocated; the merged timeline's 1936-1941 era is approximate pending the mop-up pass.")
set_note('yaren-nr', '1921-01-14T12:52:20Z', nr_note)
set_note('aiwo-nr', '1921-01-14T12:52:20Z', nr_note)
print('note updates applied: tofol, kanton, johnston x2, yaren, aiwo')

# ---------------- apply row additions with chain checks ----------------
def merged_chain(city_key):
    z = zones[cities[city_key]['default_zone']]['transitions']
    m = {t['at_utc']: (t['offset_before_s'], t['offset_after_s']) for t in z}
    for r in cities[city_key]['overrides']:
        m[r['at_utc']] = (r['offset_before_s'], r['offset_after_s'])
    return m

def apply(city_key, rows):
    chain = merged_chain(city_key)
    for r in sorted(rows, key=lambda x: x['at_utc']):
        at = r['at_utc']
        ovr_ats = [x['at_utc'] for x in cities[city_key]['overrides']]
        assert at not in ovr_ats, f'{city_key}: duplicate override instant {at}'
        assert r['source'] in reg or isinstance(r['source'], list) and all(s in reg for s in r['source']), f'unregistered source'
        prev_at = max(k for k in chain if k < at)
        assert chain[prev_at][1] == r['offset_before_s'], (
            f'{city_key} {at}: chain break, prev effective {chain[prev_at][1]} != offset_before {r["offset_before_s"]}')
        chain[at] = (r['offset_before_s'], r['offset_after_s'])
    ats = sorted(chain)
    for i in range(1, len(ats)):
        assert chain[ats[i]][0] == chain[ats[i-1]][1], (
            f'{city_key}: break between {ats[i-1]} and {ats[i]}')
    print(f'{city_key}: {len(rows)} rows chain-OK')

apply(ek, new_ebeye)
apply(mk, new_majuro)

cities[ek]['overrides'].extend(new_ebeye)
cities[mk]['overrides'].extend(new_majuro)
for ck in (ek, mk):
    cities[ck]['overrides'].sort(key=lambda r: r['at_utc'])
    ats = [r['at_utc'] for r in cities[ck]['overrides']]
    assert len(ats) == len(set(ats)) and ats == sorted(ats), f'{ck}: overrides not strictly increasing'

json.dump(cities, open(cities_p, 'w'), indent=1, ensure_ascii=False)
assert len(cities) == n_before, 'CITY COUNT CHANGED — abort'
print(f'net: +{len(new_ebeye)+len(new_majuro)} rows, -1 row removed; city keys {n_before} unchanged')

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
