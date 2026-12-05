#!/usr/bin/env python3
"""mop-up-281 summary builder (parent/coordinator).

Builds hidden_files/mop281-summary.json from:
- mop280-summary.json (29 open legs + 355 do_not_retry running total)
- mop281-A/B/C-findings.json (3 text-tier passes)
- mop281-parent-addendum.json (parent live-browser + Gmail check)

Does NOT touch db/ (no cities, registry, changelog, progress writes).
"""
import json
import os

GOAL = os.path.expanduser(
    "~/workspace/goals/mit-licensed-timezone-history-database")
HID = os.path.join(GOAL, "hidden_files")

m280 = json.load(open(os.path.join(HID, "mop280-summary.json")))
pa = json.load(open(os.path.join(HID, "mop281-A-findings.json")))
pb = json.load(open(os.path.join(HID, "mop281-B-findings.json")))
pc = json.load(open(os.path.join(HID, "mop281-C-findings.json")))
add = json.load(open(os.path.join(HID, "mop281-parent-addendum.json")))

# ---- do_not_retry -------------------------------------------------------
# mop-280: 300 carried + 55 new = 355 running total.
NEW_DNR = (
    pa["do_not_retry"] + pb["do_not_retry"] + pc["do_not_retry"]
    + [
        "NEW (mop-281 parent): transport re-probe 2026-11-18 01:15-01:30 UTC — 0 of 9 hosts loaded, each tried once: poisk.ngonb.ru DNS failure; search.rsl.ru DNS failure; primo.nlr.ru ERR_TIMED_OUT; lib.tsu.ru DNS failure; astro.uni-altai.ru DNS failure; archive.nso.ru DNS failure; irbis.akunb.altlib.ru:81 ERR_CONNECTION_REFUSED (DNS resolved; was DNS failure in mop-280); altarchives.ru DNS failure; cat.gpntb.ru ERR_TIMED_OUT. Retry only when a host loads.",
        "NEW (mop-281 parent): GAAK fond R-834 Op. 5 PDF read firsthand in the live browser (https://www.archiv.ab.ru/files/inventory/Р834-5.pdf, 46 pp.): cover 'ФОНД № 834, ОПИСЬ № 5 ... за 1942–1962 гг.' (portal table says 1942–1965 — discrepancy); the whole opis (delo 1–381) is AWARDS material, no 1957 section heading, no time-zone delo found in a sampled visual scan of all 46 pages; portal case-title search 1957 'поясное время' / 'часовых поясов' 0 records. Do not re-read Op. 5 for a 1957 time delo; remaining R-834 opisi whose ranges cover 1957 are Op. 8 (1949–1973), Op. 11 (1938–2008), Op. 12 (1938–1980), Op. 13 (1936–2008) — see new leg L281-5.",
        "NEW (mop-281 parent): HathiTrust JORN record OPENED in the live browser — Record 102467595, 'Journal officiel de la République du Niger.', Published 1950, Author Niger, Limited (search only). Holdings: exactly ONE item row, 'Limited (search only) INDEX: yr.1971 mi.Index' (University of California). NO 1970 volumes in this record; no item Full View. The HathiTrust route for the Apr–May 1970 western-Niger instrument is DEAD. Record 008560450 remains the JORF false positive. Do not re-open expecting 1970 volumes.",
        "NEW (mop-281 parent): Gmail check 2026-11-18 01:16 UTC — no ANB Benin reply yet (ccodjo@gouv.bj / journalofficielbenin@gmail.com; sent 13 Nov 2026; replies take weeks; do NOT re-send). Only message in the query window is the known NAI reply of 16 Nov 2026 (route CLOSED in mop-280).",
    ]
)
DNR = [
    "CARRIED FORWARD: 355 entries from mop280-summary.json (mop-279 list of 300 + 55 new in mop-280), carried forward in full by reference — NOT duplicated here. The new entries added this run are listed below (Pass A 16, Pass B 6, Pass C 27, parent 4). Running total 408."
] + NEW_DNR

# ---- open legs ----------------------------------------------------------
UPDATES = {
    "L272-1": "\nUPDATE (mop-281 parent, 2026-11-18 01:15-01:30 UTC): elib.altlib.ru LOADED in the live browser (home page of 'Постоянная Алтая / Электронная библиотека Алтая'; collections include 'Алтайская правда, газета'; 'Новое на сайте' notes 2026 Apr–Jun issues). The Feb–Mar 1957 Altaiskaya pravda read is now ACTIONABLE in a live-browser session — the top Siberia leg for mop-282. irbis.akunb.altlib.ru:81 back to ERR_CONNECTION_REFUSED (DNS resolved; was DNS failure in mop-280) — the three unread pages (No. 59 pp. 1+3, No. 71 p. 2) stay unread via :81.",
    "L272-2": "\nUPDATE (mop-281 Pass A, 2026-11-18 01:16-01:20 UTC): fresh text-tier catalogues exhausted with NO holding — HathiTrust web catalogue INCONCLUSIVE (identical 938-line default rendering for all queries, query not applied; NOT a negative); HathiTrust bib API full/title.json HTTP 404; Finna web+API HTTP 403; KVK CGI+homepage no extractable content; Google Books API HTTP 429; IA advancedsearch (Cyrillic title) numFound 0; Open Library search.json numFound 0 (numFoundExact true); LIBRIS network error; RGO elib.rgo.ru DNS-unresolvable. GPNTB remains the ONLY catalogue never actually searched; leg narrows to print/reading-room + GPNTB-when-it-loads.",
    "L272-3": "\nUPDATE (mop-281 parent, 2026-11-18 01:15-01:30 UTC): transport re-probe — poisk.ngonb.ru DNS failure again (name_not_resolved). 0 Sovetskaya Sibir issues read. Retry only when the host resolves/connects. The Hokkaido microfilm leg (L276-1) remains the concrete alternative.",
    "L272-4": "\nUPDATE (mop-281 parent, 2026-11-18 01:15-01:30 UTC): transport re-probe — search.rsl.ru DNS failure; primo.nlr.ru ERR_TIMED_OUT (was ERR_CONNECTION_RESET in mop-279); lib.tsu.ru DNS failure. No Dolgov 1956 title search possible anywhere. Transport block unchanged; retry only when the hosts resolve/connect. (NDL Search leg is separate — see L274-4, CLOSED at keyword grade in mop-280.)",
    "L272-6": "\nUPDATE (mop-281 Pass A, 2026-11-18 01:16 UTC): ONE text-tier open of https://cfc.rusarchives.ru/CFC-search/ failed — 'requires a resolvable public HTTP(S) URL', no HTTP status, 1 attempt; host DNS-unresolvable in the text tier, so F. R-1 (Sibrevkom 22 Apr 1924 resolution number) and F. R-1133 (gubispolkom No. 51) searchability is UNTESTED. e-archive.nso.ru NOT touched (DNS-dead in both tiers; spent). UPDATE (mop-281 parent, 2026-11-18 01:15-01:30 UTC): transport re-probe — e-archive.nso.ru DNS failure again (live browser). DNS-dead in BOTH tiers. Live-browser TsFK probe still open.",
    "L272-7": "\nUPDATE (mop-281 Pass A, 2026-11-18 01:16-01:20 UTC): fresh text-tier routes exhausted with NO copy — HathiTrust web catalogue INCONCLUSIVE (same default-rendering issue as L272-2); Google Books API HTTP 429; Google Books via search engine noise only; IA advancedsearch title+creator (Cyrillic) numFound 0; Open Library search.json numFound 0 (numFoundExact true); Finna 403; KVK no extractable content; LIBRIS network error; RGO elib.rgo.ru DNS-unresolvable. NLB leg CLOSED-negative in mop-279 stands. NEW LEAD: the RGO library holds Shokalsky's 13,000-item personal library (rgo.ru), so IF elib.rgo.ru ever resolves, the RGO catalogue is the single most promising unsearched catalogue for this booklet. RSL 01009112258 / NEB / GPNTB remain transport-blocked and were not re-probed.",
    "L272-9": "\nUPDATE (mop-281): not worked; carried forward unchanged. NEB Zvezda record (rusneb.ru/catalog/000199_000009_014960259) was DNS-dead in mop-280; do not re-probe until rusneb.ru resolves. Print leg at PGKUB/GAPK/PKM/RNB stands.",
    "L272-10": "\nUPDATE (mop-281): not worked; carried forward unchanged. alib.ru Bakulin-Blinov 1968 listings re-verified in mop-280 (cheapest 180 rub BS-ivanhoe). Print/ILL legs stand; LoC copy QB221 .B35 remains the top ILL target.",
    "L273-3": "\nUPDATE (mop-281 Pass B): CDSP No. 7 article identification is now LIVE-BROWSER ONLY (East View issue page shell-only in the text tier; L280-6). Google Books q= search-inside hit HTTP 429 on the 'time zone boundaries' query — do not retry until the 429 clears; the hit-count route is untested, not negative. No HathiTrust item id for CDSP Vol. 9 surfaced, so no PageTurner search-inside form could be built. NEW PRINT TARGET pinned: University of Washington, Suzzallo Periodical Stacks, CDSP 1949–1992, call number 947.08 CU (depts.washington.edu newspaper-indexes guide). 1962 Astronomical Calendar purchase remains a parent decision.",
    "L267-1": "\nUPDATE (mop-281 parent, 2026-11-18 01:15-01:30 UTC): transport re-probe — irbis.akunb.altlib.ru:81 ERR_CONNECTION_REFUSED again (DNS resolved, port 81 refused; was DNS failure in mop-280). The three unread Altaiskaya pravda pages (No. 59 pp. 1+3, No. 71 p. 2) stay unread via :81. Remaining routes: the :81 PDF return, or a scan request. NOTE: elib.altlib.ru itself LOADS (see L272-1) — the Feb–Mar 1957 issues may be readable there instead.",
    "L269-4": "\nUPDATE (mop-281 parent, 2026-11-18 01:15-01:30 UTC): transport re-probe — astro.uni-altai.ru DNS failure again (name_not_resolved). Orion blog still unreachable in both tiers; retry only when it resolves.",
    "L269-8": "\nUPDATE (mop-281 parent, 2026-11-18 01:15-01:30 UTC): transport re-probe — archive.nso.ru DNS failure again. GASO online newspaper collections still unreachable in both tiers; retry only from a resolving network.",
    "L269-11": "\nUPDATE (mop-281 parent, 2026-11-18 01:15-01:30 UTC): elib.altlib.ru LOADS in the live browser — Altaiskaya pravda 1957 confirmed live there (see L272-1). Sovetskaya Sibir 1957 holding in Elektronnaya Sibir still repository-unverified.",
    "L274-3": "\nUPDATE (mop-281 Pass B): text-tier free angles exhausted — Harvard DA-GUDO row unchanged (no new access note; coverage still stated 1920–2018); two search phrasings (Russian + English) find the Gudok 2 Mar 1957 time-zone map image quoted nowhere indexed. BSB announcement stands (first issue 27 Jan 1918, last 28 Dec 2018, 127,957 PDF pages; missing issues listed on login-gated provider information pages). 1957 issue count 305 is necessary but not sufficient for 2 Mar presence. Subscription / live-browser only.",
    "L274-6": "\nUPDATE (mop-281 Pass B): text-tier routes exhausted again — East View issue page is shell-only in the text tier (25 lines; L280-6 now live-browser only); Google Books q= search-inside hit HTTP 429 on the 'time zone boundaries' query (do not retry until the 429 clears); no HathiTrust item id surfaced, so no PageTurner search-inside form could be built for the English title rendering; no indexed No. 7 table of contents. NEW print target pinned: University of Washington, Suzzallo, call number 947.08 CU, run 1949–1992. Purchase ($14/article, $41/issue) remains a PARENT DECISION; identify the pp. 35–36 article first (L280-6).",
    "L280-2": "\nUPDATE (mop-281): not worked; carried forward unchanged. R-10 Op. 1 PDF (106 pp., handwritten) was sampled only in mop-280 (pp. 7, 53–54, 93, 106) — no zone-time entry seen; case-title searches 1924 'поясное время' / 'часовых поясов' 0 records; 'обязательные постановления' 1924 returns 33 opisi records (delo numbers only from the PDF). Full read still needed. Note the portal works (Op. 5 read this run), so a live-browser full read is the route.",
    "L280-4": "\nUPDATE (mop-281): not worked; carried forward unchanged. NAI route CLOSED in mop-280; HathiTrust JORN route CLOSED-negative this run (L280-3: no 1970 volumes held). Remaining: Archives nationales du Niger / ONEP Niamey print legs; BnF print JORN FOL-O3W-149 (1959–1977); OldNews JO Niger test (new leg L281-2).",
    "L280-6": "\nUPDATE (mop-281 Pass B, 2026-11-18 01:15 UTC): NOW LIVE-BROWSER ONLY. The East View on-demand No. 7 issue page (https://on-demand.eastview.com/browse/issue/729375/udb/350) renders ONLY the 25-line site shell in the text tier — no article list, no page/word counts, no prices. In the live browser, paginate the 5 article pages (20 articles per page) and identify the article covering pp. 35–36 — the 1 Mar 1957 Sovetskaya Rossiya item — recording its exact title, article-page URL, and word count. Prices pinned ($14/article, $41/whole issue); purchase is a PARENT DECISION; do not buy.",
}

CLOSED = {"L272-5", "L280-1", "L280-3"}

old_legs = m280["open_legs_mop281"]
assert len(old_legs) == 29, len(old_legs)
legs282 = []
for leg in old_legs:
    lid = leg["leg"]
    if lid in CLOSED:
        continue
    leg = dict(leg)
    if lid in UPDATES:
        leg["task"] = leg["task"] + UPDATES[lid]
    legs282.append(leg)

NEW_LEGS = [
    {
        "leg": "L281-1",
        "priority": 1,
        "source": "NEW in mop-281 Pass C (Geneanet JO Soudan, mop-230 lead verified firsthand)",
        "task": "Geneanet JO Soudan français live-browser read: Geneanet's library indexes OCR'd Journal officiel du Soudan français issues including 1956/01/06 and 1956/01/10 (bracket window to 1956-02-25; full indexed set verified in the text tier: 1933/01/08, 1947/01/03, 1949/09/15, 1953/01/05, 1954/01/01, 1954/01/15, 1956/01/06, 1956/01/10, 1956/08/15, 1956/10/15, 1956/11/15, 1957/01/02, 1957/02/15). In the live browser, test whether Geneanet offers a keyword/full-text search or Premium page-image access for the title, and read the Jan–Feb 1956 issues for the French Sudan return instrument (bracket (1937-04-03, 1956-02-25]). Note: the text-tier interface is surname-based (nom=) with no keyword search; page-image/paywall status untested.",
        "type": "live-browser",
    },
    {
        "leg": "L281-2",
        "priority": 2,
        "source": "NEW in mop-281 Pass C (OldNews/MyHeritage title pages opened firsthand)",
        "task": "OldNews (MyHeritage) test: on the Journal Officiel du Soudan Français page (9,011 scans claimed) test the search for 1956 issues; on the Journal Officiel du Niger page (1,584 scans from 1938) test the search for Apr–May 1970 issues; check whether an OldNews Journal Officiel du Dahomey page exists at all. Record paywall/subscription status and whether any issue page actually renders. Do NOT trust the pages' prose descriptions (AI-generated; false claims — e.g. Niger gazette described as based in Ouagadougou, established 1963; Soudan described as founded in 1972). Treat scan counts as unverified leads.",
        "type": "live-browser",
    },
    {
        "leg": "L281-3",
        "priority": 2,
        "source": "NEW in mop-281 Pass C (CRL digitalcollections record 314531, file 028.pdf, read firsthand)",
        "task": "CRL digitalcollections record 314531 ('nanna' collection): identify the collection (open the record page in the live browser), confirm whether Carton 1D/3-7 (Journal officiel du Soudan Français, 1955–1958) is physical, microfilm or digitised, and how to consult or copy the Jan–Feb 1956 issues for the French Sudan return instrument (bracket (1937-04-03, 1956-02-25]). Cartons 1D/3-5 (1950–1959) and 1D/3-6 (1937–1951) are adjacent coverage. NOTE: the CRL digitised-gazette programme does NOT cover Niger (IALS guide: ten countries, Niger not among them), so there is no CRL digitised JORN route.",
        "type": "print / live-browser",
    },
    {
        "leg": "L281-4",
        "priority": 2,
        "source": "NEW in mop-281 Pass C (ANOM catalogue Anubis bot-gated in the text tier)",
        "task": "ANOM IREL catalogue: the anom.archivesnationales.culture.gouv.fr host is Anubis bot-gated in the text tier. In the live browser, search the IREL catalogue (recherche-anom.culture.gouv.fr) for Journal officiel du Dahomey 1955 and Journal officiel du Soudan 1956 holdings, and for the ANB electronic microfilm reels made 'grâce à la coopération avec les ANOM' (portal unnamed on the ANB site). ANOM's Bibliothèque numérique itself holds NO digitised JO for any of the three brackets (Gallica links only — verified firsthand in mop-281 Pass C).",
        "type": "live-browser",
    },
    {
        "leg": "L281-5",
        "priority": 2,
        "source": "NEW in mop-281 parent (R-834 Op. 5 read; Op. 4 + Op. 5 both negative)",
        "task": "R-834 remaining opisi covering 1957: Op. 8 (1949–1973), Op. 11 (1938–2008), Op. 12 (1938–1980), Op. 13 (1936–2008) — check their 1957 sections via the archiv.ab.ru portal (search 'Р834'; all 16 opisi scanned). The Feb–Mar 1957 kraiispolkom implementation decision for the 1 Mar 1957 reform, if in R-834 at all, is not in Op. 4 (statistics only, mop-280) or Op. 5 (awards only, mop-281); these four opisi are the remaining candidates. Read each opis's 1957 section (or run the portal case-title search for 1957 'поясное время' / 'часовых поясов' — already 0 records across the whole database in mop-280/281, so the check is the opis PDFs themselves) and report any time-zone delo with delo number and exact title.",
        "type": "live-browser",
    },
]
legs282.extend(NEW_LEGS)
assert len(legs282) == 31, len(legs282)

summary = {
    "mop": "mop-up-281",
    "date": "2026-11-17",
    "coordinator": "research coordinator (parent; three text-tier passes A/B/C + 1 parent live-browser session + Gmail check)",
    "convergence": {
        "agree": True,
        "rows_total": 0,
        "summary": "All three passes agree: zero city rows proposed; no pass produced readable evidence that would add, correct, or re-certify any city row. No pass disagreed with another on any finding. Headline advances: (1) R-834 Op. 5 READ firsthand in the live browser (46 pp.) — the whole opis (delo 1–381) is AWARDS material, no 1957 section heading, no time-zone delo; portal case-title searches 1957 'поясное время'/'часовых поясов' 0 records; L280-1 CLOSED at sampled-scan grade (caveat: sampled visual scan, not a line-by-line OCR read). (2) HathiTrust JORN record CAPTURED in the live browser — Record 102467595, Limited (search only), exactly ONE item (yr.1971 mi.Index, UC source); NO 1970 volumes held at all; L280-3 CLOSED-negative, the HathiTrust route for the Apr–May 1970 western-Niger instrument is DEAD. (3) elib.altlib.ru LOADS in the live browser — the Feb–Mar 1957 Altaiskaya pravda read (L272-1) is now actionable. (4) AOF: Geneanet JO Soudan français verified firsthand (issues indexed incl. 1956/01/06 + 1956/01/10); new CRL carton leg (record 314531, Carton 1D/3-7, JO Soudan 1955–1958); OldNews/MyHeritage lead (9,011 Soudan scans, 1,584 Niger scans claimed — prose AI-generated and false in places); ANOM digital library holds NO digitised JO for any bracket; ANB site confirms Série A is reading-room only with an unnamed ANOM-cooperation electronic-reels portal. Four new legs L281-1..L281-4. (5) Text tier exhausted for Aprelev (L272-2) and Shokalsky (L272-7) across every fresh union catalogue (HathiTrust catalogue inconclusive this run — identical default rendering; Finna 403; KVK no content; Google Books API 429; IA/Open Library 0; LIBRIS network error; RGO elib DNS-unresolvable); GPNTB remains the only catalogue never actually searched; RGO catalogue (Shokalsky's 13,000-item personal library) is the most promising unsearched catalogue once elib.rgo.ru resolves. (6) CDSP No. 7 article identification is now LIVE-BROWSER ONLY (East View issue page shell-only in the text tier); new UW Suzzallo print target (947.08 CU, 1949–1992). (7) Gmail: no ANB Benin reply yet (do NOT re-send). (8) Transport still 0/9 (irbis :81 back to ERR_CONNECTION_REFUSED). Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still unencodable — no district-level witness."
    },
    "closed_legs_this_run": [
        {
            "detail": "Parent live browser 2026-11-18 01:15-01:30 UTC: R-834 Op. 5 PDF read firsthand (46 pp., https://www.archiv.ab.ru/files/inventory/Р834-5.pdf). Cover: 'Фонд № 834 / Опись № 5 / Документов постоянного хранения / за 1942–1962 гг.' (portal table says 1942–1965 — discrepancy; last delo seen dated 1961). The whole opis (delo 1–381) is AWARDS material — protocols/decisions on awarding orders and medals; no '1957 год' section heading; no delo concerning the 1 Mar 1957 reform. Sampled visual scan of all 46 pages (tops read at pp. 1, 5, 8, 10, 13, 15, 18, 21, 23, 26, 28, 31, 34, 36, 39, 41, 44, 46) — every page seen was awards. Portal case-title search 1957 'поясное время' / 'часовых поясов': 0 records each. Source registered: src_gaak_r834_op5. CAVEAT: sampled scan, not a line-by-line OCR read; a time delo on an intermediate page cannot be fully ruled out. Successor leg: L281-5 (remaining R-834 opisi covering 1957: Op. 8/11/12/13).",
            "leg": "L280-1",
            "status": "CLOSED-negative-sampled-scan-grade",
        },
        {
            "detail": "Parent live browser 2026-11-18 01:15-01:30 UTC: HathiTrust catalogue title search returned '1 to 1 of 1 results' (JS app rendered after ~20–25 s); record opened: https://catalog.hathitrust.org/Record/102467595 — 'Journal officiel de la République du Niger.', Published 1950, Author Niger, Limited (search only). Holdings: exactly ONE item row — 'Limited (search only) INDEX: yr.1971 mi.Index', Original Source University of California. NO 1970 volumes in this record; no item Full View. Previous-title search returns the same single record; no separate record for the earlier title. Record 008560450 remains the JORF false positive. The HathiTrust route for the Apr–May 1970 western-Niger instrument is DEAD. Source registered: src_hathitrust_jorn_102467595.",
            "leg": "L280-3",
            "status": "CLOSED-negative",
        },
        {
            "detail": "The GAAK f.834 op.4 leg is resolved: the opis discrepancy is reconciled (authoritative portal supersedes the notarc mirror; Op. 4 covers 1937–1959 with 850/857 dela, 1957 section statistics only — mop-280) and the Feb–Mar 1957 decision delo is not in Op. 4 (mop-280) or Op. 5 (mop-281, L280-1). The delo 405–425 premise is refuted at inventory grade. Successor: L281-5 (remaining R-834 opisi covering 1957).",
            "leg": "L272-5",
            "status": "CLOSED-resolved",
        },
    ],
    "do_not_retry": DNR,
    "notes": [
        "No db/ data files touched by any pass; the parent encoder registers 10 new sources + 2 note amendments (registry only), 0 city rows, cities.json untouched. Findings JSON + this summary + parent addendum only, per hard rules.",
        "No Shanks/Doane/Gabriel/Le Corre/Wikipedia-text/ODbL data ingested as data. Wikipedia used as a research lead only (Pass B: Sovetskaya Rossiya / Gudok / Zvezda 1 Mar 1957 citations, already known; Pass C: JORN ISSN 1729-6358, first issue 1934, twice-monthly publication). Pass verbatim_quotes: short catalogue/metadata/service-page lines only.",
        "Mop-280 do_not_retry list (355 entries) carried forward in full by reference; 53 new entries added this run (Pass A 16, Pass B 6, Pass C 27, parent 4). Running total 408.",
        "Open legs carried forward: 31 entries for mop-282 (29 carried from mop-280 minus 3 closed this run, plus 5 new). L272-5 closed as resolved; L280-1 closed at sampled-scan grade with successor L281-5; L280-3 closed negative (no 1970 volumes).",
        "Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25].",
        "Parent decisions pending (nothing purchased, nobody contacted, nothing sent): (1) CDSP No. 7 — $14/article or $41/whole issue on East View on-demand; identify the pp. 35–36 article first (L280-6, now live-browser only). (2) alib.ru BS-Khobbit 1962 Astronomical Calendar 5th ed. (772 pp., 340 rub, exact URL pinned) — physical read of App. III pp. 752-753. (3) alib.ru BS-RadaVam 1967 GAAK guide (920 rub, 352 pp.) — resolves the 286 vs 352 pp. discrepancy on receipt. (4) Bakulin-Blinov 1968 1st ed. (cheapest 180 rub, BS-ivanhoe) — appendix question. (5) Hokkaido SRC enquiry draft (in mop280-A-findings.json, hokkaido_enquiry_draft) to slv@lib.hokudai.ac.jp — exception/direct-copy question for the Feb–Mar 1957 Sovetskaya Sibir reform article. (6) East View on-demand single-issue purchase for CDSP No. 7 is the same item as (1). No ANB Benin reply yet — do NOT re-send.",
        "Pass A caveat recorded: the HathiTrust web-catalogue Search/Home form returned byte-identical default content for three different queries this run, while mop-280 Pass C got an explicit 'No results matched your search' page from the same form — the text-tier rendering of this catalogue is unreliable; treat HathiTrust web-catalogue reads this run as inconclusive, not negatives. (The parent's live-browser catalogue read this run rendered correctly after ~20–25 s.)",
        "Pass B caveat recorded: Google Books q= search-inside DOES work in principle for CDSP Vol. 9 (q=funeral rendering reports 11 pages), but the fresh q=time+zone+boundaries open returned HTTP 429 after 3 attempts and the runtime instruction bars repeating it — the hit count for 'time zone boundaries' is untested, not negative. Do not retry Google Books q= opens in the text tier until the 429 clears.",
        "Pass C caveat recorded: OldNews/MyHeritage title-page prose is AI-generated and contains false claims (Niger gazette described as based in Ouagadougou, established 1963; Soudan described as founded in 1972) — treat scan counts (9,011 Soudan; 1,584 Niger) as unverified leads and the prose as unreliable; L281-2 must test the search and paywall status. IA advancedsearch 0s do NOT establish absence for the nautical almanacs (mop-280 Pass C caveat, unchanged).",
        "No parent live-browser work beyond the single browser task (R-834 Op. 5 + HathiTrust JORN + transport re-probe + elib.altlib.ru load check, browser-task:996c49a7-eda5-521b-952a-76623de9b442, 01:15-01:30 UTC, 14 min) and the Gmail check reported to the coordinator this run.",
    ],
    "open_legs_mop282": legs282,
}

json.dump(summary, open(os.path.join(HID, "mop281-summary.json"), "w"),
          indent=1, ensure_ascii=False)
print("mop281-summary.json written")
print("open legs mop-282:", len(legs282))
print("do_not_retry in-file:", len(DNR), "; running total 408")
