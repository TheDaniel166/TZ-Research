#!/usr/bin/env python3
"""Mop-up-73 encoder: Tarawa 1901 / Banaba / Kosrae 1969 / Kosrae 1999.
0 new rows; 3 note appends; 17 new registry entries (all PD / public records / leads).
Findings: ../hidden_files/mop73-{A,B,C,D}-findings.json"""
import json, sys

DB = '/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db'

cities_path = DB + '/data/cities.json'
reg_path = DB + '/sources/registry.json'

d = json.load(open(cities_path))
cities = d.get('cities', d)
before = len(cities)

def find_row(city_key, at_utc):
    rows = cities[city_key]['overrides']
    hits = [r for r in rows if r['at_utc'] == at_utc]
    assert len(hits) == 1, f'{city_key} {at_utc}: {len(hits)} hits'
    return hits[0]

def append_note(city_key, at_utc, text):
    r = find_row(city_key, at_utc)
    old = r['note']
    r['note'] = old + ' ' + text
    print(f'note-append {city_key}@{at_utc}: +{len(text)} chars')

# --- A: tarawa-ki 1900-12-31T12:27:56Z ---
append_note('tarawa-ki', '1900-12-31T12:27:56Z',
 "[mop73-A] PROVENANCE UPGRADE (no instant change): US NBS Circular 496 (1950), Table 1, lists 'Gilbert Islands. Pacific Ocean 180 -- 12 M 12f_ 17f.' (standard meridian 180 deg E, +12 vs Greenwich, zone M) -- US federal PD source corroborating the +12 offset as of 1950. Does not establish the 1901 adoption date or instrument. (NBS Circular 496: https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular496.pdf) "
 "COVERAGE NOTE: NBS Circulars 280 (1925) and 399 (1932) contain no Gilbert/Ellice Islands entry at all (verified by full-text search); the NBS series first lists the Gilberts in Circular 496 (1950). The absence is a coverage fact about the NBS tables, not evidence for or against the 1901 adoption. "
 "The estimated LMT->+12 row at 1900-12-31T12:27:56Z remains 'estimated' -- no adoption instrument found: no digitized 1900/01 WPHC adoption notice exists anywhere; best route is the physical Western Pacific Archives at the University of Auckland (WPHC printed papers / GEIC 1875-1967 series) or TNA Kew CO 225. "
 "Terminology correction for the bank: in 1900-1901 the territory was the Gilbert and Ellice Islands PROTECTORATE, so the sought instrument would be a WPHC regulation, not a GEIC ordinance.")

# --- B: banaba-ki 1900-12-31T12:27:56Z ---
append_note('banaba-ki', '1900-12-31T12:27:56Z',
 "Mop73-B (2026-10-22): +11 corroborated as the listed state by a second primary US-PD source -- NBS Circular 496 (1950), Table 1: 'Ocean Island -- South Pacific -- 165 -- -11 -- L -- 11f -- 16f' (= +11; zone letter L; 11h faster than Greenwich), with 'Gilbert Islands -- Pacific Ocean -- 180 -- -12 -- M -- 12f -- 17f' (= +12) in the same table. "
 "NBS Circular 399 (1932) checked 2026-10-22: NO Ocean Island/Banaba/Gilbert/BPC row (honest negative; Table 1 alphabetical, Nova Zembla -> Oceania, French). "
 "The 1900 start instant remains ESTIMATED (no pre-1935 instrument). The +11 -> +12 change is still unlocated: bracket (1950, present], probably (1978, present] -- Gov. John Smith's memoir 'An Island in the Autumn' (2014) reports the BPC 'operated on Melbourne time rather than Tarawa time' into the late 1970s (lead, unverified wording). No transition row proposed.")

# --- C + D: tofol-fm 1998-12-31T12:00:00Z ---
append_note('tofol-fm', '1998-12-31T12:00:00Z',
 "mop73-C: Oct 1969 instrument still unlocated. UN admin report T/1716 (FY1970, primary, read in full) is silent on time; Congress of Micronesia enacted no time act in 1969-70 (App. D, PL 3C-13 to 3C-50), ruling out territorial-legislature action; no time-related Secretarial Order (standing authority: SO 2918). HICOM FY1969/70 report exists at HathiTrust (008334008, yr.1966/67-1970/71) but was unreadable this session (403). Mechanism narrowed to HICOM directive or district-level order. Secondary accounts (oikofuge; tz@iana.org 2018 thread, Shanks-derived) place the Marshalls +11->+12 at local midnight Sept 30/Oct 1, 1969 with Kwajalein excepted -- leads only, not data. Next: UH OneSearch TTPI Archives index (HICOM directives 1969), NARA RG 284 / RG 126.6.4 / RG 313.6.9, Honolulu press index Oct 1-3 1969, Ponape District 1969 orders.")
append_note('tofol-fm', '1998-12-31T12:00:00Z',
 "mop73-D (2026-10-22): exact date still unpinned after targeted research. Provenance re-confirmed: Eggert 1999-11-04 ('I don't know when they switched to UTC+11. For now, let's assume they switched in 1999'); +11 upper bound 1999-01-26 from FSM Visitors Board clocks.html via Eggert 1999-10-29. Negative results: IATA SSIM Sep1996-Feb1997 (no FM change); PIM Dec 1998 (no coverage); cfsm.gov.fm 10th Congress sampled acts (no time act -- consistent with state-level jurisdiction); fsmlaw.org reachable, no time provision found. Bracket unchanged: (Dec 1997, 1999-01-26]. Certainty remains estimated.")

after = len(cities)
assert after == before, f'city count changed: {before} -> {after}'
json.dump(d, open(cities_path, 'w'), indent=1, ensure_ascii=False)
print(f'cities: {before} keys, unchanged')

# --- registry ---
reg = json.load(open(reg_path))
def add(entry):
    k = entry['id']
    assert k not in reg, f'duplicate registry key {k}'
    reg[k] = entry
    print('registry +', k)

# A: archives / leads (NBS 280/399/496 already registered as src_mm_nbs_circ_280,
# src_mop1_nbs_circ399, src_mop71_nbs_c496_read / src_mop64_nbs_circular496 -- reused)
add({"id": "src_mop73_tna_co225",
     "title": "TNA catalogue: CO 225 Colonial Office - Western Pacific Original Correspondence (1878-1951)",
     "url": "https://beta.nationalarchives.gov.uk/catalogue/id/C4416/?search=c3ViamVjdD1JbnRlcm5hdGlvbmFsJnBhZ2U9MTUmZGlzcGxheT1saXN0",
     "license": "Catalogue metadata; underlying records are UK Public Records (physical access, Kew)",
     "attribution": "The National Archives, UK"})
add({"id": "src_mop73_auckland_wphc_general",
     "title": "Univ. of Auckland ArchivesSpace: Western Pacific High Commission general correspondence 1-100 series (WPA, MSS Archives-2003/01-WPHC 9)",
     "url": "https://archives.library.auckland.ac.nz/repositories/8/resources/1370",
     "license": "Finding aid; WPA material under UK Crown copyright - free to transcribe/quote with attribution for non-commercial research",
     "attribution": "University of Auckland, He Mara Mahara / Western Pacific Archives"})
add({"id": "src_mop73_auckland_wphc_printed",
     "title": "Univ. of Auckland ArchivesSpace: WPHC printed papers - 'documents relating to the Gilbert and Ellice Islands 1875-1967'",
     "url": "https://archives.library.auckland.ac.nz/repositories/8/archival_objects/55959",
     "license": "Finding aid; Crown copyright terms as above",
     "attribution": "University of Auckland, He Mara Mahara / Western Pacific Archives"})
add({"id": "src_mop73_auckland_libguide",
     "title": "Univ. of Auckland LibGuide: Pacific - History (WPHC Gazette listed under Gazettes)",
     "url": "https://auckland.libguides.com/history/pacific",
     "license": "Library guide; lead only",
     "attribution": "University of Auckland Library"})
add({"id": "src_mop73_hathitrust_wphc_gazette",
     "title": "HathiTrust catalog: 'Western Pacific High Commission gazette' (published 1900), author Great Britain. High Commission for Western Pacific Islands",
     "url": "https://catalog.hathitrust.org/Search/Home?lookfor=%22%20Tuvalu%22&type=subject&inst=",
     "license": "Catalog record; full-view status unverified - lead only",
     "attribution": "HathiTrust Digital Library"})
add({"id": "src_mop73_lawcat_188648",
     "title": "Berkeley LawCat 188648 (WPHC gazette 1941 no. 54 via LLMC-Digital)",
     "url": "https://lawcat.berkeley.edu/record/188648",
     "license": "Catalog record; LLMC-Digital is subscription - lead only",
     "attribution": "Berkeley Law Library / LLMC-Digital"})
add({"id": "src_mop73_eap005",
     "title": "British Library EAP005/1: Gilbert and Ellice Islands Colony Collection (digitized lands records - checked, not time instruments)",
     "url": "https://eap.bl.uk/collection/EAP005-1",
     "license": "Digitized collection; checked - content is Tuvalu lands/court records, not time instruments",
     "attribution": "British Library Endangered Archives Programme"})

# C: TTPI / 1969 mechanism
add({"id": "src_mop73_un_t1716",
     "title": "Report of the Government of the United States of America on the administration of the Trust Territory of the Pacific Islands for the period 1 July 1969 to 30 June 1970 (T/1716)",
     "url": "https://digitallibrary.un.org/record/3935423/files/T_1716-EN.pdf",
     "license": "UN parliamentary document, publicly accessible via UN Digital Library; US-furnished administrative material",
     "attribution": "United States / United Nations Digital Library"})
add({"id": "src_mop73_nara_rg126",
     "title": "NARA Guide to Federal Records - RG 126, Records of the Office of Territories (sec. 126.6.4: Trust Territory of the Pacific Islands)",
     "url": "https://www.archives.gov/research/guide-fed-records/groups/126.html",
     "license": "US federal government work, public domain",
     "attribution": "U.S. National Archives and Records Administration"})
add({"id": "src_mop73_hathitrust_008334008",
     "title": "HathiTrust catalog record 008334008 - Annual report of the High Commissioner of the TTPI to the Secretary of the Interior (full-view yr.1966/67-1970/71)",
     "url": "https://catalog.hathitrust.org/Record/008334008",
     "license": "Catalog metadata; underlying reports are U.S. G.P.O. publications (US federal, public domain)",
     "attribution": "HathiTrust Digital Library"})
add({"id": "src_mop73_uh_tta_guide",
     "title": "UH Manoa Research Guide - Trust Territory of the Pacific Islands Archives (index/microfilm holdings description)",
     "url": "https://guides.library.manoa.hawaii.edu/tta",
     "license": "Informational guide; underlying TTPI records are US federal PD",
     "attribution": "University of Hawaii at Manoa Library"})
add({"id": "src_mop73_uh_press_guide",
     "title": "UH Manoa History Research Guide - Honolulu Advertiser / Star-Bulletin holdings and indexes (access route for Oct 1969 press)",
     "url": "https://guides.library.manoa.hawaii.edu/c.php?g=105202&p=683962",
     "license": "Informational guide",
     "attribution": "University of Hawaii at Manoa Library"})

# D: Kosrae 1999 (the Eggert 1999-11-04 message already registered as src_mop39_eggert1999_kosrae)
add({"id": "src_mop73_tzdb_australasia_kosrae",
     "title": "tzdb australasia commentary on Micronesia/Kosrae (Eggert 1999-10-29 note citing FSM Visitors Board)",
     "url": "https://alvinalexander.com/java/jwarehouse/openjdk-8/jdk/make/data/tzdata/australasia.shtml",
     "license": "Public domain (tz database content); page is a third-party mirror - lead only for the official tzdb",
     "attribution": "IANA time zone database (via alvinalexander.com mirror)"})
add({"id": "src_mop73_tzlist_ssim_19970326",
     "title": "tz mailing list: Gwillim Law, 'Timezone changes reported in IATA manual' (1997-03-26)",
     "url": "https://mm.icann.org/pipermail/tz/1997-March/034906.html",
     "license": "Public mailing-list archive; factual summary of IATA SSIM edition differences",
     "attribution": "Gwillim Law via IANA tz mailing list archive (mm.icann.org)"})
add({"id": "src_mop73_fsmlaw",
     "title": "Legal Information System of the Federated States of Micronesia (fsmlaw.org)",
     "url": "https://fsmlaw.org/",
     "license": "FSM government public legal information; site states free public access as a public service",
     "attribution": "FSM Supreme Court / LIS Project (ADB-funded)"})
add({"id": "src_mop73_cfsm_pl",
     "title": "FSM Congress public laws, 10th Congress (cfsm.gov.fm)",
     "url": "https://www.cfsm.gov.fm/wp-content/uploads/2024/08/PL10.136.pdf",
     "license": "Official government edicts; public domain",
     "attribution": "Congress of the Federated States of Micronesia"})
add({"id": "src_mop73_comfsm_diglib",
     "title": "COM-FSM Digital Library (National Union digitized issues)",
     "url": "http://shark.comfsm.fm/library/digitallibrary/",
     "license": "College of Micronesia-FSM (public institution) digital library; free public access. Issues are official FSM government publications",
     "attribution": "College of Micronesia-FSM Learning Resources Center"})

json.dump(reg, open(reg_path, 'w'), indent=1, ensure_ascii=False)
print(f'registry: 1385 -> {len(reg)} sources')
