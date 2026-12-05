#!/usr/bin/env python3
"""mop-up-78: Kosrae cluster (t10c-12 + t10c-13) via coordinator + 2 research
passes + 1 live-browser session, all primary/PD/facts-only.

0 new rows this run. Findings:
- t10c-12 (Kosrae 1969 +11->+12 instrument): HONEST NEGATIVE with receipts,
  but decisively reframed. TTPI records are their own NARA record group:
  Record Group TTPI, Entry ZZ 27850, NAID 585370 (2,345 microfilm rolls,
  NOT digitized, Microfilm Reading Room at College Park) -- RG 48/313 was the
  wrong lead (RG 313 = Naval Operating Forces; verified via archives.gov RG
  Explorer). Second lead: NAID 571559, 'Index to Donated Copy of the Records
  of the Trust Territory'. The TTPI Voyager/McPhetres computer index is
  keyword-searchable per UH docs, but the records-index search interface
  could not be resolved in this session (ttpi_database.html covers the
  photograph collection only). Honolulu press route: 'Index to the Honolulu
  Advertiser & Star-Bulletin' 1929-1969 via Ulukau (print 1929-1994 at UH
  Hamilton AI221.H6 I5) -- index consultation is the citable path. Annual
  report mapping: FY1969 = T/1705 (predates the alleged change; baseline
  only); Oct 1969 falls under T/1716 (FY1970), already silent per mop-up-39.
  District-order mechanism confirmed legally real: Pohnpei State Code
  1 PC 1-114/1-115 recognizes Ponape District Administrator orders as law;
  those files sit in the same TTPI microfilm set. High Commissioner in Oct
  1969: Edward E. Johnston (1969-70). Cheapest next step: UH Pacific
  Collection reference query to identify the reel remotely.
- t10c-13 (Kosrae 1999 +12->+11 exact date): HONEST NEGATIVE with receipts,
  window unchanged (Dec 1997, 1999-01-26]. Full 1998 FSM Information Service
  press run (34 releases, 10 Feb-14 Oct 1998) keyword-clean -- 1998 negative
  strong; PIM Apr/Oct/Nov/Dec 1998 + Feb 1999 'Kosrae' finds zero (1999
  negative weak); National Union V19/V20 not located (may have ceased 1997).
  NEW PRIMARY FACTS: Gov. Moses Mackwelung held office through the Nov-1998
  election; Rensley A. Sigrah (FSM Public Auditor) defeated him and was
  inaugurated 1999-01-12 (FSM IS release pr0399.htm) -- instrument authorship
  pinned to Mackwelung (<=1999-01-11) or Sigrah (1999-01-12..26). Corrects a
  garbled earlier note naming Lyndon H. Jackson. fsmlaw.org LIVE-BROWSER
  NEGATIVE: the Kosrae State Code (unofficial, updated through State Law
  7-166, 19 titles) contains NO standard-time/legal-time/time-zone provision
  in any title (all plausibly-located chapters read in full; the site's own
  search returned zero exact-phrase hits); the State Laws collection holds
  only the 4th/7th/10th/11th/12th legislatures, so a 6th-Legislature
  time-change act is not retrievable there -- the change appears to have
  been made by an instrument never codified in the online code.

Read-modify-write of cities.json; asserts city-key count never drops.
"""
import json, os, sys

DB = os.path.expanduser('~/workspace/goals/mit-licensed-timezone-history-database/db')
cities_p = os.path.join(DB, 'data/cities.json')
reg_p = os.path.join(DB, 'sources/registry.json')

cities = json.load(open(cities_p))
reg = json.load(open(reg_p))
n_before = len(cities)

def add_src(sid, title, url, license_, attribution, note):
    assert sid not in reg, f'{sid} already registered'
    reg[sid] = {"id": sid, "title": title, "url": url,
                "license": license_, "attribution": attribution, "note": note}
    print('registered', sid)

add_src(
    "src_mop78_nara_ttpi_naid585370",
    "NARA Catalog: Record Group TTPI (Trust Territory of the Pacific Islands) at College Park -- Entry ZZ 27850, NAID 585370, 2,345 microfilm rolls, not digitized",
    "https://catalog.archives.gov/id/585370",
    "public-domain",
    "US federal work, public domain (NARA). Accessed 2026-10-23.",
    "Mop-up-78 (t10c-12): the correct archival target for the unattested 1969 Kosrae +11->+12 TTPI instrument. Dedicated Record Group TTPI (not RG 48/313 -- RG 313 verified as Naval Operating Forces). 2,345 rolls, NOT digitized, Microfilm Reading Room only; some rolls already missing at receipt. High Commissioner in Oct 1969: Edward E. Johnston. Cheapest next step banked: UH Pacific Collection reference query to identify the reel remotely, then College Park reading room or a local researcher.",
)

add_src(
    "src_mop78_nara_ttpi_index_571559",
    "NARA Catalog: 'Index to Donated Copy of the Records of the Trust Territory', NAID 571559",
    "https://catalog.archives.gov/search-within/571559?sort=naId%3Aasc",
    "public-domain",
    "US federal work, public domain (NARA). Accessed 2026-10-23.",
    "Mop-up-78 (t10c-12): second archival lead for the 1969 instrument -- verify via a live NARA-catalog session what this donated-copy index is (possibly the McPhetres computer/TTPI Voyager index in donated form) and whether it is consultable remotely.",
)

add_src(
    "src_mop78_ulukau_honolulu_index",
    "Ulukau: Index to the Honolulu Advertiser & Honolulu Star-Bulletin, 1929-1969 (print 1929-1994 at UH Hamilton AI221.H6 I5)",
    "https://guides.library.manoa.hawaii.edu/c.php?g=980368&p=7089433",
    "index-lead-only",
    "Facts cited from the index only; 1969 Honolulu press is copyrighted, never data.",
    "Mop-up-78 (t10c-12): citable route for Oct-Dec 1969 Micronesia/time-zone press coverage. Web search found no direct Oct 1969 coverage; the Ulukau index (1929-1969 online) must be consulted by a future run.",
)

add_src(
    "src_mop78_un_t1705_t1716",
    "UN Trusteeship Council annual reports: T/1705 (FY1969, year ended 30 Jun 1969; examined 37th session, Jun 1970) and T/1716 (FY1970; covers Oct 1969)",
    "https://research.un.org/en/docs/tc/pacificislands",
    "public-record",
    "UN official records; facts cited only. Accessed 2026-10-23.",
    "Mop-up-78 (t10c-12): T/1705 PREDATES the alleged 1969 change and can only set the pre-change Ponape District/Kosrae baseline; T/1716 (covering Oct 1969) was already found silent in mop-up-39. HathiTrust holds most 1947-1986 reports (US federal = public domain); UN Digital Library holds the T/ documents and verbatim records (T/PV.1364-1366, T/PV.1372).",
)

add_src(
    "src_mop78_psl_1pc1114",
    "Pohnpei State Digital Code, 1 PC 1-114 / 1 PC 1-115 (Ponape District Administrator orders recognized as having the effect of law)",
    "https://psl.gov.fm/wp-content/uploads/2026/05/2020-DIGITAL-CODE.htm",
    "official-edict",
    "Government legal text (FSM state); primary legal source. Accessed 2026-10-23.",
    "Mop-up-78 (t10c-12): confirms the district-order mechanism is legally real -- Kosrae was a Ponape-District sub-district until 1977, so a 1969 district-administrator time order would have had the effect of law. District records are part of the same TTPI microfilmed files (a full set went to Pohnpei archives).",
)

add_src(
    "src_mop78_fsm_pr0399",
    "FSM Information Service press release: 'President & his Delegation Attend Inauguration in Kosrae State' (pr0399.htm)",
    "https://www.fsmgov.org/press/pr0399.htm",
    "official-edict",
    "FSM national government publication; facts cited only. Accessed 2026-10-23.",
    "Mop-up-78 (t10c-13) PRIMARY FACT: Kosrae Nov-1998 election -- Rensley A. Sigrah (FSM Public Auditor) defeated incumbent Gov. Moses Mackwelung; inauguration held 1999-01-12 (President Nena attended); Lt. Gov. Gerson A. Jackson retained. Corrects the garbled earlier note naming Lyndon H. Jackson. Instrument authorship for the +12->+11 reversal pinned to Mackwelung (any time through 1999-01-11) or Sigrah (1999-01-12..26).",
)

add_src(
    "src_mop78_fsm_press_archive",
    "FSM Government news archive (fsmgov.org/archive.html) -- full 1998 press-release run (34 releases, 10 Feb-14 Oct 1998) keyword-searched",
    "https://www.fsmgov.org/archive.html",
    "official-edict",
    "FSM national government publication; facts cited only. Accessed 2026-10-23.",
    "Mop-up-78 (t10c-13) documented negative: all 34 1998 releases keyword-clean on Kosrae time -- the 1998 absence is a STRONG negative (no 1998 time proclamation). 1999 section (sparse, 5 items, appears incomplete) also shows nothing -- 1999 negative weak. The National Union V19 (1998)/V20 (1999) was not located (may have ceased 1997).",
)

add_src(
    "src_mop78_fsmlaw_kosrae_code",
    "fsmlaw.org: Kosrae State Code (unofficial version, updated through Kosrae State Law 7-166; 19 titles) + Kosrae State Laws collection -- live-browser audit 2026-10-23",
    "https://www.fsmlaw.org/kosrae/code/index.htm",
    "public-legal-information",
    "FSM government public legal information (fsmlaw.org); facts cited only. Accessed 2026-10-23.",
    "Mop-up-78 (t10c-13) LIVE-BROWSER NEGATIVE: the Kosrae State Code contains NO standard-time/legal-time/time-zone provision in ANY of its 19 titles (all plausibly-located chapters -- Title 1 Ch.1-4, Title 2 Ch.1/2/4/5, Title 5 Ch.1, Title 18 Ch.1 -- read in full; the site's own Google Custom Search returned zero exact-phrase hits for 'standard time'/'legal time'/'time zone'). The State Laws collection holds only the 4th (1989-90), 7th (1999), 10th (2011-14), 11th (2015-18) and 12th (2019) legislatures -- the 6th Legislature (1997-2001) instrument class is not published there (Wix legislature site likewise lacks 5th/6th/8th). No prior code edition on the site (only '1985 Introduction' and '1997 Revision' essays). The 1999 reversal was made by an instrument never codified in the online code.",
)

# --- note-append on tofol-fm's 1999 row ---
tof = cities['tofol-fm']
row = next(r for r in tof['overrides'] if r['at_utc'] == '1998-12-31T12:00:00Z')
add = (
    " [Mop-up-78, 2026-10-23] 1999 exact date STILL OPEN (t10c-13) but narrowed. Documented negatives: full 1998 FSM Information Service press run (34 releases) keyword-clean -- strong negative for 1998 (src_mop78_fsm_press_archive); PIM Apr/Oct/Nov/Dec 1998 + Feb 1999 'Kosrae' finds zero (1999 negative weak); National Union V19/V20 not located (may have ceased 1997). PRIMARY FACTS: Gov. Moses Mackwelung held office through the Nov-1998 election; Rensley A. Sigrah (FSM Public Auditor) defeated him and was inaugurated 1999-01-12 (FSM IS pr0399.htm; src_mop78_fsm_pr0399) -- instrument authorship pinned to Mackwelung (<=1999-01-11) or Sigrah (1999-01-12..26); corrects the garbled Lyndon-H.-Jackson note. fsmlaw.org LIVE negative: the Kosrae State Code has NO standard/legal-time provision and the State Laws collection lacks the 6th Legislature (src_mop78_fsmlaw_kosrae_code). For the 1969 +11->+12 row (t10c-12, zone-inherited, still unattested): archival target now precise -- NARA RG TTPI, Entry ZZ 27850, NAID 585370 (2,345 rolls, not digitized; src_mop78_nara_ttpi_naid585370) + donated-copy index NAID 571559; Ulukau Honolulu-press index route (src_mop78_ulukau_honolulu_index); T/1705 baseline vs silent T/1716 (src_mop78_un_t1705_t1716); district-order mechanism legally real per 1 PC 1-114/1-115 (src_mop78_psl_1pc1114). Window for the 1999 reversal unchanged (Dec 1997, 1999-01-26]; 1999-01-01 stays Eggert's admitted assumption. Findings: hidden_files/mop78-A/B-findings.json."
)
assert '[Mop-up-78' not in row['note'], 'note already appended'
row['note'] += add
print('note appended to tofol-fm 1999 row')

assert len(cities) == n_before, f'CITY COUNT CHANGED: {n_before} -> {len(cities)}'
json.dump(cities, open(cities_p, 'w'), indent=1, ensure_ascii=False)
json.dump(reg, open(reg_p, 'w'), indent=1, ensure_ascii=False)
print(f'cities={len(cities)} (unchanged count check OK), sources={len(reg)}')

sys.path.insert(0, os.path.join(DB, 'tools'))
from compile_tzdata import regenerate_attributions
regenerate_attributions(DB)
print('ATTRIBUTIONS.md regenerated')
