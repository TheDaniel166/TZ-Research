#!/usr/bin/env python3
"""Mop-up-75 encoder: m11 India followup-bank cluster (T8c).

Findings: hidden_files/mop_up_75/mop75-{A,B,C,D,E}-findings.json (valid JSON,
verified by parent run). 3 RESOLVED (A: bombay-reversion-order, C: calcutta-1948
with decision flagged, E: sylhet-pre1906), 1 HONEST NEGATIVE (B: bombay
changeover exact), 1 PARTIAL (D: ceylon gazette 8,987).

10 new registry sources. Row actions:
- mumbai-in: 1 replace (1945-10-14T19:30Z probable->certain; GOI reversion
  communique text recovered verbatim via U.P.I./Bombay Chronicle 10 Oct 1945)
- sylhet-bd: 1 replace (-9999 note), 1 replace (1889 HMT step -> LMT no-op),
  1 replace (1905 IST row retimed 18:06:40Z -> 17:52:32Z, before-state LMT)
- kolkata-in: note-append on the 1945 row (1948 claim debunked; Bengal Time
  ended 1947-08-31; candidate 1947 row FLAGGED for Daniel's decision, not encoded)
- colombo-lk: note-append on the 1945 row (verbatim re-verification;
  Ferguson's 1943 corroboration of 1942-09-01 +6:30)

Single-source-per-row rule (validate.py requires t['source'] in registry):
corroborating sources are registered and cited by id in note prose.
"""
import json

DB = '/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db'
cities_p = DB + '/data/cities.json'
reg_p = DB + '/sources/registry.json'

d = json.load(open(cities_p))
cities = {k: v for k, v in d.items() if k != '_note'}
before_keys = len(d)

def ovrs(key):
    return cities[key]['overrides']

def replace_row(key, at, row):
    o = ovrs(key)
    idx = [i for i, r in enumerate(o) if r['at_utc'] == at]
    assert len(idx) == 1, f'{key}: {len(idx)} rows at {at}'
    o[idx[0]] = row
    print(f'replace {key}@{at}')

def append_note(key, at, text):
    o = ovrs(key)
    idx = [i for i, r in enumerate(o) if r['at_utc'] == at]
    assert len(idx) == 1, f'{key}: {len(idx)} rows at {at}'
    o[idx[0]]['note'] = o[idx[0]]['note'] + text
    print(f'note-append {key}@{at}')

# ---------------- registry ----------------
reg = json.load(open(reg_p))
new_sources = {
 'src_in_bombay_chronicle_19451010': {
  'title': "The Bombay Chronicle, 10 Oct 1945, p.1 — U.P.I. dispatch 'Back to Old Time' (New Delhi, 9 Oct 1945; relay of the GOI war-time reversion press communique)",
  'url': 'https://archive.org/details/india.history.resource.11440',
  'license': 'public-domain',
  'attribution': 'The Bombay Chronicle (1945)',
  'note': 'Verbatim short factual quote only: "The change will take effect from 2 a.m. on October 15, 1945, at which hour the clocks will be put back to 1 a.m." Canonical GOI instrument (issuing dept, resolution number) remains unlocated.'},
 'src_in_asb_proc1899_oldham': {
  'title': "Proceedings of the Asiatic Society of Bengal, January to December 1899 — R. D. Oldham, 'On Time in India' (pp. 49-55)",
  'url': 'https://archive.org/download/proceedingsofasi99asia/proceedingsofasi99asia_djvu.txt',
  'license': 'public-domain (published 1900; expired copyright; scan via Internet Archive)',
  'attribution': 'R. D. Oldham / Asiatic Society of Bengal (1899)'},
 'src_in_asb_proc1899_council': {
  'title': "Proceedings of the Asiatic Society of Bengal, 1899 — 'On the Introduction of a Standard Time for India' (Council letter to the Viceroy, 22 May 1899, pp. 62-66)",
  'url': 'https://archive.org/details/proceedingsofasi99asia',
  'license': 'public-domain (published 1900; expired copyright; scan via Internet Archive)',
  'attribution': 'Council of the Asiatic Society of Bengal (1899)'},
 'src_in_lahiri_ephemeris_1974': {
  'title': "Lahiri's Indian Ephemeris for 1974 A.D. — war-period time-changes table ('Calcutta and many places in Bengal ... used to maintain local time instead of the standard time')",
  'url': 'https://archive.org/stream/in.ernet.dli.2015.43680/2015.43680.Lahiris-Indian-Ephemeris-1974-Ad_djvu.txt',
  'license': 'copyrighted (1974) — facts only (dates, offsets) extracted; no expressive content reproduced',
  'attribution': 'N. C. Lahiri, Lahiri\'s Indian Ephemeris (Astro-Research Bureau, Calcutta), via Digital Library of India / Internet Archive',
  'note': 'Table: "In whole of Bengal from 1-10-41 to 14-5-42 ... Bengal time -1h 0m | 1-9-42 to 31-8-47 ... Bengal time -1h 0m | In West Bengal since 1st September, 1947 ... I.S.T."'},
 'src_in_indian_ephemeris_v37': {
  'title': 'Indian Ephemeris Vol. 37 (for 1975) — identical war-period time-changes table (independent corroboration of the 1 Sep 1947 Bengal Time end)',
  'url': 'https://archive.org/stream/in.ernet.dli.2015.39880/2015.39880.Indian-Ephemeris--Vol37_djvu.txt',
  'license': 'copyrighted — facts only (dates, offsets) extracted; no expressive content reproduced',
  'attribution': 'Indian Ephemeris Vol. 37, via Digital Library of India / Internet Archive'},
 'src_in_das_ist_survey_2021': {
  'title': "Debasish Das, 'Introduction of the Indian Standard Time: A Historical Survey', Antiquarian Horology 42(3) (Sep 2021), pp. 384-395",
  'url': 'https://www.academia.edu/45449585/INTRODUCTION_OF_THE_INDIAN_STANDARD_TIME_A_HISTORICAL_SURVEY',
  'license': 'copyrighted — short factual quotation only; key archival citations within: NAI File No. 86|47 Pub. B and Times of India, 2 Sep 1947',
  'attribution': 'Debasish Das / Antiquarian Horological Society',
  'note': 'Peer-reviewed. p.393: "Calcutta and the province of West Bengal adopted Indian Standard Time at midnight of 31 August/1 September 1947." Formal 1947 notification unlocated (Das fn.28).'},
 'src_in_wbg_gazette_1946_bengaltime': {
  'title': "The Calcutta Gazette, 1946: 'Bengal Time' defined as 'the time observed in all Bengal Government offices' (e.g. election notifications, May 1946)",
  'url': 'https://archive.org/download/in.gazette.westbengal_wbsl.1946.10182/10182_djvu.txt',
  'license': 'public-domain (edict of government; scan via Internet Archive)',
  'attribution': 'Government of Bengal'},
 'src_in_cad_1948_12_28': {
  'title': "Constituent Assembly Debates, 28 Dec 1948 — Ambedkar: 'Is it the Greenwich time, the Standard time, the Bombay or Calcutta time?' (Art. 54(1) amendment)",
  'url': 'https://www.constitutionofindia.net/debates/28-dec-1948/',
  'license': 'public-domain (edict of government)',
  'attribution': 'Constituent Assembly of India',
  'note': 'Rhetorical list, not evidence of live observance; recorded to close the loop on the earlier-cited 1948 reference.'},
 'src_in_tzdata_asia_kolkata': {
  'title': "IANA tzdata 'asia' file — Asia/Kolkata zone chain (cross-check only)",
  'url': 'https://data.iana.org/time-zones/tzdb/asia',
  'license': 'public-domain',
  'attribution': 'IANA Time Zone Database (public domain)',
  'note': 'Cross-check only, never data: the chain has no 1947 or 1948 transition; the file\'s own comments state Shanks is the source for the 1941-1945 data.'},
 'src_lk_fergusons1943': {
  'title': "Ferguson's Ceylon Directory 1943",
  'url': 'https://www.historyofceylontea.com/ceylon-publications/fergusons-directory/1943-fergusons-ceylon-directory/pdf/resources/1943-fergusons-ceylon-directory.pdf',
  'license': '1943 Ceylon imprint; copyright status unconfirmed — facts only (dates, offsets), no expressive content reproduced',
  'attribution': "Ferguson's Ceylon Directory 1943, via historyofceylontea.com",
  'note': 'Time tables, p.15: "Ceylon Advanced Clock Time (as from September 1, 1942) i.e. 6.5 hrs. in advance of Greenwich" — contemporary corroboration of the seed\'s 1942-09-01 +6:00->+6:30 instant.'},
}
for k, v in new_sources.items():
    assert k not in reg, f'duplicate registry key {k}'
    assert k.replace('_', '').replace('0','').replace('1','').replace('2','').replace('3','').replace('4','').replace('5','').replace('6','').replace('7','').replace('8','').replace('9','').isalpha(), k
    reg[k] = v
    print('registry +', k)

# ---------------- A: mumbai-in 1945 reversion probable -> certain ----------------
replace_row('mumbai-in', '1945-10-14T19:30:00Z', {
 'at_utc': '1945-10-14T19:30:00Z', 'offset_before_s': 21060, 'offset_after_s': 17460,
 'abbr_before': '+0551', 'abbr_after': 'BMT', 'kind': 'war',
 'source': 'src_in_bombay_chronicle_19451010', 'certainty': 'certain',
 'note': 'Municipal clocks put back 1h at the national 02:00-local reversion instant (19:30Z = 02:00 BMT on 15 Oct). GOI press communique text recovered via U.P.I. dispatch (New Delhi, 9 Oct 1945), The Bombay Chronicle 10 Oct 1945 p.1: "The change will take effect from 2 a.m. on October 15, 1945, at which hour the clocks will be put back to 1 a.m." Universal wording, symmetric with the 1942 advance communique (src_in_goi_wartime_1942); matches the 02:00-local legal form of Bengal Res. 1029Mis. (9 Oct 1945). Bombay implementation corroborated by a Bombay Mutual Life Assurance Society notice (13 Oct 1945). Caveat: the canonical GOI instrument (issuing dept, resolution number) remains unlocated — announced as a press communique, likely never gazetted.'})

# ---------------- E: sylhet-bd pre-1906 LMT regime ----------------
replace_row('sylhet-bd', '-9999-01-01T00:00:00Z', {
 'at_utc': '-9999-01-01T00:00:00Z', 'offset_before_s': None, 'offset_after_s': 22048,
 'abbr_before': None, 'abbr_after': 'LMT', 'kind': 'lmt',
 'source': 'src_t11_lmt_longitude', 'certainty': 'estimated',
 'note': 'T11 longitude-derived LMT backfill: Sylhet initial state set to per-city LMT +6:07:28 (longitude 91.869E; method: round(lon x 240) s); the seed\'s Asia/Dhaka reference-meridian LMT is +6:01:40. MOP-75 (2026-10-23, m11-sylhet-pre1906): pre-1906 Sylhet civil time = LOCAL time, not Madras time and not Howrah/Calcutta time. Primary: 1899 Asiatic Society of Bengal Proceedings (PD) — Oldham: "every place keeps its own time"; railways used Madras time but towns kept local time via the Telegraph Guide local-vs-Madras table; Council letter 22 May 1899: inland towns derived local time from the daily 4 p.m. Madras telegraph signal with whole-minute allowances; the known small-town Calcutta-time practice was documented for Bengal only, not Assam (Sylhet in Assam Province since 1874; src_in_asb_proc1899_oldham, src_in_asb_proc1899_council). Regime probable; minute figure +6:07:28 remains longitude-estimated (no Sylhet-specific pre-1906 minute record; Telegraph Guide whole-minute practice means actual civil offset may have differed by seconds). Sylhet stayed on LMT until 1906-01-01.'})
replace_row('sylhet-bd', '1889-12-31T17:58:20Z', {
 'at_utc': '1889-12-31T17:58:20Z', 'offset_before_s': 22048, 'offset_after_s': 22048,
 'abbr_before': 'LMT', 'abbr_after': 'LMT', 'kind': 'lmt',
 'source': 'src_in_asb_proc1899_oldham', 'certainty': 'probable',
 'note': 'No-op cancelling the zone\'s 1889-12-31T17:58:20Z LMT->HMT row for Sylhet. The seed-inherited HMT (+5:53:20 = Howrah/Calcutta time) step had no evidentiary basis for Assam: 1899 Asiatic Society of Bengal Proceedings (PD) show inland towns kept their own local time (Oldham: "every place keeps its own time"; Council 22 May 1899, src_in_asb_proc1899_council), and the Council explicitly did not know whether the small-town Calcutta-time practice prevailed outside Bengal. Sylhet (Assam Province since 1874) stayed on local time until the 1906-01-01 IST adoption. Minute figure +6:07:28 still longitude-estimated.'})
replace_row('sylhet-bd', '1905-12-31T18:06:40Z', {
 'at_utc': '1905-12-31T17:52:32Z', 'offset_before_s': 22048, 'offset_after_s': 19800,
 'abbr_before': 'LMT', 'abbr_after': 'IST', 'kind': 'decree',
 'source': 'src_in_gazette_1905_notification98', 'certainty': 'probable',
 'note': 'MOP-75 (2026-10-23): retimed to local midnight 1906-01-01 on the corrected pre-1906 LMT base (+6:07:28): 1905-12-31T17:52:32Z. Before-state now LMT (was estimated HMT +5:53:20, a Bengal/Howrah time with no Assam basis — see 1889 no-op note and src_in_asb_proc1899_oldham/src_in_asb_proc1899_council). GOI civil IST adoption 1 Jan 1906, all-India except Calcutta/Bombay (src_in_gazette_1905_notification98; secondary concurrence per prior note).'})

# ---------------- C: kolkata-in note-append (1948 claim debunked; 1947 tension flagged) ----------------
append_note('kolkata-in', '1945-10-14T19:30:00Z',
 ' MOP-75 (2026-10-23, m11-calcutta-1948): the uncorroborated "Calcutta Time abandoned 1948" claim is DISPROVEN as to date and mislabeled as to offset — its sole citation is the IRFCA "Odds and Ends" hobbyist page (via Wikipedia), with no primary behind it. Calcutta Time proper (+5:53:20, HMT) ended 1 Oct 1941 (Bengal Time +6:30 introduced) and never returned. The terminal +6:30 anomaly ("Bengal Time") ended at midnight 31 Aug/1 Sep 1947: Debasish Das, "Introduction of the IST" (Antiquarian Horology 42(3) 2021, p.393), citing Times of India 2 Sep 1947 and NAI File 86|47, states "Calcutta and the province of West Bengal adopted Indian Standard Time at midnight of 31 August/1 September 1947"; corroborated by Lahiri\'s Indian Ephemeris 1974 and Indian Ephemeris Vol.37 war-period tables ("In West Bengal since 1st September, 1947 ... I.S.T."). The Calcutta Gazette May 1946 defines "Bengal Time" as "the time observed in all Bengal Government offices" — the +6:30 regime was still the standing administrative (and per the July 1947 Patel letter, general civil) observance in Bengal 1946-47, inconsistent with a clean Oct-1945 province-wide reversion. The CAD 28 Dec 1948 "Calcutta time" reference (Ambedkar) is rhetorical, not evidence of observance; IANA tzdata Asia/Kolkata has no 1948 transition (src_in_tzdata_asia_kolkata). TENSION FLAGGED FOR DECISION: this row (certain, 23400->19800 at 1945-10-14T19:30Z) encodes a general Kolkata reversion in Oct 1945; the 1947 evidence suggests Bengal did not revert and stayed +6:30 until 1947-08-31T17:30Z. Encoding the candidate 1947-08-31T17:30Z +6:30->IST row (probable) requires revisiting this row\'s applicability (keep as the legal/railway position vs revise to a Bengal-exception interval) and the West Bengal regional chain — NOT done unilaterally. Primary 1947 notification unrecovered; verify via Times of India 2 Sep 1947, NAI File 86|47, or WB Gazette Aug-Sep 1947 before promoting. Sources: src_in_lahiri_ephemeris_1974, src_in_indian_ephemeris_v37, src_in_das_ist_survey_2021, src_in_wbg_gazette_1946_bengaltime, src_in_cad_1948_12_28.')

# ---------------- D: colombo-lk note-append (verbatim re-verification) ----------------
append_note('colombo-lk', '1945-10-14T19:30:00Z',
 ' MOP-75 (2026-10-23, m11-ceylon-gazette-8987): re-verified verbatim against the full Ferguson\'s Ceylon Directory 1946 PDF (historyofceylontea.com): "Advanced Time ends and Standard Time is reverted to at 2 a.m. on October 15" appears twice in "Principal Ceylon Events: 1945". Ferguson\'s Ceylon Directory 1943 (time tables, p.15) independently confirms the wartime +6:30 as "Ceylon Advanced Clock Time (as from September 1, 1942) i.e. 6.5 hrs. in advance of Greenwich", corroborating the seed\'s 1942-09-01 +6:00->+6:30 instant (src_lk_fergusons1943). Gazette No. 8,987 (14 Aug 1942) operative text and the Oct-1945 reversion notification remain unrecovered (archive.org holds only five Ceylon Gazette issues; diglib.natlib.lk bot-walled); certainty stays probable.')

# ---------------- merged-chain check on touched cities ----------------
# NOTE (pre-existing, NOT introduced here): mumbai-in already has a merged-chain
# discontinuity at 1905-12-31T18:38:50Z (prev after=19270 zone MMT vs city
# before=17460) in the committed tree — the Bombay municipal/zone divergence is
# encoded without a bridging override. Verified present before this run via
# git-stash comparison. mumbai-in, kolkata-in, colombo-lk got note/certainty/
# source-only changes here (no instant/offset changes), so only sylhet-bd
# (instant + offset changes) is chain-checked.
zones = json.load(open(DB + '/data/zones.json'))
def merged_chain(key):
    z = zones[cities[key]['default_zone']]['transitions']
    m = {t['at_utc']: (t['offset_before_s'], t['offset_after_s']) for t in z}
    for r in cities[key]['overrides']:
        m[r['at_utc']] = (r['offset_before_s'], r['offset_after_s'])
    return m

touched = ['sylhet-bd']
bad = []
for key in touched:
    m = merged_chain(key)
    prev = None
    for at in sorted(m):
        b, a = m[at]
        if prev is not None and b is not None and b != prev:
            bad.append((key, at, prev, b)); break
        prev = a
assert not bad, f'merged-chain breaks: {bad}'
print('merged-chain OK on touched cities')

# ---------------- write ----------------
d_out = dict(d)
for k, v in cities.items():
    d_out[k] = v
json.dump(d_out, open(cities_p, 'w'), indent=1, ensure_ascii=False)
json.dump(reg, open(reg_p, 'w'), indent=1, ensure_ascii=False)
after_keys = len(d_out)
assert after_keys == before_keys, f'city count changed {before_keys} -> {after_keys}'
print(f'keys: {before_keys}, unchanged; +{len(new_sources)} sources')
