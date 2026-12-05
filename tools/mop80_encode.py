#!/usr/bin/env python3
"""Mop-up-80 encoder (m11 India cluster).

Q1 (m11-jaffna-control-history) RESOLVED with falsification: Jaffna town fell
to the SLA on 2 Dec 1995 (Operation Riviresa, launched 17 Oct 1995) and the
LTTE never retook any part of the city or peninsula in 1996 (or before 2009).
The three jaffna-lk LTTE no-op overrides (1996-05-24, 1996-10-25, 2006-04-14)
encode LTTE-area +5:30 practice on a government-held city -- premise falsified.
REMOVE them; jaffna-lk then inherits the verified Asia/Colombo zone timeline
(+6:30 from 1996-05-24T18:30Z; +6:00 from 1996-10-25T18:00Z; +5:30 from
2006-04-14T18:30Z; all three instants re-verified exact, match seed).

Q2 (m11-trove-1942) RESOLVED with no encoding change: GOI Press Communique
(Aug 1942) recovered verbatim -- all-India scope ("throughout the country"),
instant 1942-09-01 00:00 local, +5:30 -> +6:30, official name "Indian Standard
Time" (never "war time" -- that is the press name). Db position confirmed.
Live-browser Trove pass (3 banked article IDs) came back NEGATIVE: none of the
articles discusses the GOI decision (2x Australian DST, 1x Quit India
disturbances) -- banked IDs ruled out, fresh keyword search needed.

Read-modify-write of cities.json; asserts city-key count never drops.
"""
import json, os, sys

DB = os.path.expanduser('~/workspace/goals/mit-licensed-timezone-history-database/db')
cities_p = os.path.join(DB, 'data/cities.json')
reg_p = os.path.join(DB, 'sources/registry.json')

cities = json.load(open(cities_p))
reg = json.load(open(reg_p))
n_before = len(cities)
s_before = len(reg)
assert n_before == 805, f'unexpected city count {n_before}'

# --- Q1: remove the three falsified jaffna-lk no-ops ---
DROP = {"1996-05-24T18:30:00Z", "1996-10-25T18:00:00Z", "2006-04-14T18:30:00Z"}
jk = cities["jaffna-lk"]
ov_before = len(jk["overrides"])
dropped = [r for r in jk["overrides"] if r["at_utc"] in DROP]
kept = [r for r in jk["overrides"] if r["at_utc"] not in DROP]
assert len(dropped) == 3, f'expected 3 jaffna no-ops, found {len(dropped)}'
assert len(kept) == 2, f'expected 2 remaining rows, found {len(kept)}'
assert all(r["at_utc"] in ("-9999-01-01T00:00:00Z", "1879-12-31T18:40:36Z")
           for r in kept), 'unexpected remaining rows'
jk["overrides"] = kept
print(f'jaffna-lk: {ov_before} -> {len(kept)} overrides (3 LTTE no-ops removed)')


def add_src(sid, title, url, license_, attribution, note):
    assert sid not in reg, f'{sid} already registered'
    reg[sid] = {"id": sid, "title": title, "url": url,
                "license": license_, "attribution": attribution, "note": note}
    print('registered', sid)


# --- Q1 sources (facts-only extraction from copyrighted contemporary/secondary works) ---
add_src(
    "src_academia_rise_lt",
    "The Rise of the Liberation Tigers: Conventional Operations in the Sri Lankan Civil War, 1990-2001",
    "https://www.academia.edu/83455656/The_Rise_of_the_Liberation_Tigers_Conventional_Operations_in_the_Sri_Lankan_Civil_War_1990_2001",
    "Copyright; facts only (dates of operation, capture of Jaffna city 2 Dec 1995, peninsula secured early 1996), no expressive content reproduced",
    "academia.edu (author manuscript; cites UTHR Special Report 6, Tamil Times, Sri Lanka Army official history)",
    "Mop-up-80 (m11-jaffna-control-history): 'On 17 October the SLA launched Operation Riviresa ... These formations captured Jaffna city by 2 December and the rest of the peninsula in early 1996.' Falsifies the LTTE-control premise of the jaffna-lk 1996/2006 no-ops.",
)
add_src(
    "src_newhumanitarian_timeline",
    "Conflict timeline (Sri Lanka)",
    "https://www.thenewhumanitarian.org/report/84146/sri-lanka-conflict-timeline",
    "Copyright; facts only (1995-12-02 Jaffna falls under SLA control; 1996-07-18 Mullaitivu overrun in the northeast), no expressive content reproduced",
    "The New Humanitarian (then IRIN)",
    "Mop-up-80: '1995, 2 December: Jaffna, the northern cultural and political nerve centre of the Tamils, falls under Sri Lanka army control.' No LTTE recapture of Jaffna appears anywhere in the 1995-2009 timeline.",
)
add_src(
    "src_theisland_dbsjeyaraj",
    "Sri Lankan Army Strength Under 4 Commands in North Gradually Reduced ... (courtesy The Island)",
    "https://dbsjeyaraj.com/dbsj/?p=48457",
    "Copyright The Island; facts only (Dec 1995 control, early-1996 peninsula liberation, Apr 2000 Elephant Pass threat), no expressive content reproduced",
    "dbsjeyaraj.com, reproducing The Island (Sri Lankan newspaper)",
    "Mop-up-80: Chandrika Kumaratunga's government 'brought Jaffna under its control in Dec 1995 ... liberated the entire peninsula in early 1996.' The Apr-2000 Elephant Pass episode 'almost' retook Jaffna -- i.e. it did not.",
)
add_src(
    "src_theisland_freelibrary",
    "Shorts in Jaffna (The Island, via The Free Library)",
    "https://www.thefreelibrary.com/Shorts+in+Jaffna.-a0872971401",
    "Copyright The Island; facts only (Jaffna town regained first week Dec 1995; LTTE attempts to drive Army out failed), no expressive content reproduced",
    "The Free Library, reproducing The Island (Sri Lankan newspaper)",
    "Mop-up-80: 'Jaffna town was regained in the first week of December, 1995' ... 'In spite of several major attempts by the LTTE to drive the Army out of Jaffna, the military held on.'",
)
add_src(
    "src_kaplan_blog_comments",
    "Comment thread on 'The Sri Lanka time zone shift?' (reader Umapathy, frequent Sri Lanka traveler)",
    "http://archives.miloush.net/michkap/archive/2006/04/03/567443.html",
    "Reader comment; facts only, no expressive content reproduced beyond short quote",
    "archives.miloush.net (mirror of Michael Kaplan's MSDN blog)",
    "Mop-up-80: frequent-traveler testimony (Apr 2006) that the split was 'one by the govenment (GMT+6) and other rebels (GMT+5.5)' -- government-area vs rebel-area scoping, which excludes SLA-held Jaffna from the +5:30 practice.",
)
add_src(
    "src_lbo_20060407",
    "Changing Timetables, Lanka Business Online, 7 April 2006",
    "https://www.lankabusinessonline.com/2006/04/07/changing-timetables/",
    "Copyright LBO; facts only (2006-04-15 effective date, SriLankan Airlines UL316 retiming, 1996 history), no expressive content reproduced",
    "Lanka Business Online",
    "Mop-up-80: 'Sri Lanka will go back to five and a half hours ahead of GMT ... with effect from April 15th'; 1996 history ('advanced the clock by an hour' May 1996; 'brought back by half an hour' Oct 1996 to GMT+6). Corroborates the three government instants.",
)
add_src(
    "src_tzlist_1996thread",
    "tz mailing list, 'daylight-saving time in Sri Lanka' thread (Paul Eggert, 1996)",
    "https://lists.iana.org/hyperkitty/list/tz@iana.org/thread/WAJIAWVZGFAR7JGQXN7V7KKTVMUZTNWA/",
    "Mailing list archive; facts only",
    "lists.iana.org",
    "Mop-up-80: contemporary (Mar 1996) Sunday Observer report that the government was considering the change (hydro-reservoir power crisis); corroborates the power-crisis rationale and 1996 decision context.",
)
add_src(
    "src_tzlist_apps_thread",
    "tz mailing list, 'Re: FW: Timezone file asia' (Paul Eggert, Apr 2006)",
    "https://lists.iana.org/hyperkitty/list/tz@iana.org/message/MB2NW52ZBOHP64CQ2FSTI7UJ664JYY46/",
    "Mailing list archive; facts only",
    "lists.iana.org",
    "Mop-up-80: Eggert's gloss on Reuters 2006-04-12: the +5:30 practice belongs to 'regions under Tamil control' -- 'people who live in regions under Tamil control ... can simply use TZ=Asia/Calcutta'.",
)
add_src(
    "src_tzlist_2006thread",
    "tz mailing list, 'Sri Lanka GMT offset adjustment' thread (Apr 2006; Nimal Ratnayake, U. of Peradeniya)",
    "https://lists.iana.org/hyperkitty/list/tz@iana.org/thread/BCPLJX2NKVGKTYUL3OWX473ROY5EU6IZ/",
    "Mailing list archive; facts only",
    "lists.iana.org",
    "Mop-up-80: cabinet memorandum to revert the clock 30 minutes from April 14 midnight; 'reverts back to the zone GMT +5 1/2 hours, which was used prior to May 24, 1996'; clock back at 0030 hrs April 15. Corroborates the 2006-04-14T18:30Z instant.",
)
add_src(
    "src_scidev_20060419",
    "'What time is it?' now a political, religious question in Sri Lanka, SciDev.Net, 19 April 2006 (via forum repost)",
    "https://forums.civfanatics.com/threads/what-time-is-it-now-a-political-religious-question-in-sri-lanka.168052/",
    "Copyright SciDev.Net; facts only (informal old-time/new-time coexistence; Tigers kept +5:30), no expressive content reproduced",
    "SciDev.Net (via forums.civfanatics.com repost)",
    "Mop-up-80: 'the Tamil Tiger rebels, who control parts of the country's north and east, defiantly continued to use GMT+5:30' -- scoping is to areas the LTTE controlled; Jaffna was not one of them after Dec 1995.",
)

# --- Q2 sources (1942 India war-time scope) ---
add_src(
    "src_in_goi_communique_194208",
    "Government of India Press Communique on war time (August 1942), laid on the table of the Legislative Assembly by Dr. B.R. Ambedkar",
    "https://archive.org/stream/Ambedkar_CompleteWorks/44E3.%20Dr.%20Ambedkar%20As%20The%20Member%20of%20Ex.Gov.Gen.Council%20QA_djvu.txt",
    "Public domain -- edict of government; Indian Copyright Act s.52(1)(q) excludes government works; 1942 work, 60-year term expired",
    "Government of India (press communique, Aug 1942), reproduced in the Legislative Assembly record (comp. Dr. Anand Teltumbde, Internet Archive 'Ambedkar_CompleteWorks')",
    "Mop-up-80 (m11-trove-1942): PRIMARY for the 1942-09-01 advance -- scope 'throughout the country', hour clause 'midnight of the 31st August - 1st September ... clocks will be advanced by one hour' (+5:30 -> +6:30), official name 'Indian Standard Time' (never 'war time' -- that is the press name). Rationale: defence; eastern-Provinces daylight/electricity load; winter change promised in May. Silent on princely states both ways.",
)
add_src(
    "src_krishnan_bombay_time",
    "Shekhar Krishnan, 'Bombay Time: Clock Work in the Colonial City, 1870-1955' (conference abstract); Atlas Obscura Bombay Time piece",
    "https://shekhar.cc/2017/01/bombay-time/",
    "Copyright; used as labeled secondary scholarship only (facts cited to it are marked probable, not primary)",
    "Shekhar Krishnan / Atlas Obscura",
    "Mop-up-80: 'demise of Bombay Time during World War II'; Bombay adopted the 'new standard time ... 6.5 hours ahead of GMT' in the 1940s. Supports (probable-by-inference) Bombay 1942 observance; NOT primary.",
)

assert len(cities) == n_before, \
    f"CITY COUNT WRONG: {n_before} -> {len(cities)}"
json.dump(cities, open(cities_p, 'w'), indent=1, ensure_ascii=False)
json.dump(reg, open(reg_p, 'w'), indent=1, ensure_ascii=False)
print('cities=%d (+0), sources=%d (+%d)' % (len(cities), len(reg), len(reg) - s_before))

sys.path.insert(0, os.path.join(DB, 'tools'))
from compile_tzdata import regenerate_attributions
regenerate_attributions(DB)
print('ATTRIBUTIONS.md regenerated')
