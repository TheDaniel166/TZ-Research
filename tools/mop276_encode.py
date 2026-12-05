#!/usr/bin/env python3
"""mop-up-276 encoder (parent).

- Registers 7 new sources in sources/registry.json (all lead-only / PD
  firsthand reads; 0 city rows this run — cities.json untouched).
- Amends hidden_files/mop276-summary.json with the post-reconciliation
  parent live-browser results (L272-1, L275-1+L274-6, L275-2+L272-5),
  which landed after the coordinator wrote the summary: closes L275-1
  and L275-2, narrows L274-6 / L272-5 / L272-10 / L276-2 / L269-4,
  and updates the L272-1 entry. Open-leg count 31 -> 29.
- Appends the spent browser routes to the summary's do_not_retry list.
- Does NOT touch research_progress.json (parent handles the lock) and
  does NOT touch cities.json (0 rows).
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "..")
REG = os.path.join(DB, "sources", "registry.json")
SUMMARY = os.path.join(DB, "..", "hidden_files", "mop276-summary.json")

NEW_SOURCES = {
    "src_libussr_decree_925_1980": {
        "title": "Decree No. 925 'O poryadke ischisleniya vremeni na territorii SSSR' (Council of Ministers of the USSR, 24 Oct 1980) — libussr.ru text via Wayback Machine",
        "url": "https://web.archive.org/web/20160304091849/http://www.libussr.ru/doc_ussr/usr_10503.htm",
        "license": "Public domain (official document of the USSR)",
        "attribution": "libussr.ru via the Wayback Machine",
        "note": "Read FIRSTHAND in full (mop-up-276 parent live browser; Wayback capture 2016-03-04 09:18:49, HTTP 200 in CDX; 30 captures 2014-07-14 to 2025-10-03; original http://www.libussr.ru/doc_ussr/usr_10503.htm, 2nd link in ref 7 of ru.wikipedia 'Vremya v Tadzhikistane'). Text as amended by Decrees No. 126 (18.02.1982) and No. 967 (13.09.1984). Para. 1: zone time +1h permanently; annual +1h 02:00 last Sunday March, -1h 03:00 last Sunday September (1984 amd). Para. 2: from 1 Oct 1981 boundaries as in the attached description; USSR in 11 zones (2nd-12th). Para. 5-6: State Commission for Unified Time clarifies boundaries under Appendix No. 2 rules; its decisions binding. CORRECTION to mop-275 lead-grade premise: Appendix No. 1 'OPISANIE GRANITS CHASOVYKH POYASOV' is a BOUNDARY DESCRIPTION (traces each inter-zone boundary by meridian, then by the administrative borders it follows; footnote: compiled per the administrative-territorial division of the union republics as of 1 Jan 1980) — NOT a list of territories by belt. Appendix No. 2 rules: boundaries coincide with admin boundaries of union/autonomous republics, krais, oblasts, autonomous okrugs, and where necessary with DISTRICT boundaries. Altai Krai entry (only mention of Altai Krai in the whole page): the 5th/6th boundary follows the Kazakh SSR-Altai Krai border to the USSR state border, placing Altai Krai on the 6th-zone side. 'Loktevskiy' occurs NOWHERE in the full text. Consequence: corroborates the whole-krai 6th-belt state (post-1981 boundaries) and CONFIRMS the document can never name Loktevsky — L274-2 and L275-4 CLOSED. No city rows use this source (no district-level content). Premise note: Golosunov's PD tzdata comment (read firsthand, mop-276 Pass A) states the 925 file's 1982-amendment material lists Khatangsky district separately — district-level entries DO occur in the file, but not for Altai.",
        "id": "src_libussr_decree_925_1980",
    },
    "src_lccn_bakulin_blinov_1968": {
        "title": "Library of Congress catalog record for Bakulin-Blinov 'Sluzhba tochnogo vremeni' (Nauka, Moscow, 1968) — LCCN 71422915",
        "url": "https://lccn.loc.gov/71422915",
        "license": "catalog record; facts extracted only",
        "attribution": "Library of Congress",
        "note": "LEAD ONLY — mop-up-276 parent live browser (WorldCat leg L275-2): LC catalog confirms the 1968 1st edition, 320 p., LCCN 71422915, OCLC 30537695, LC class QB221 .B35; availability '1 of 1 copies remaining', location Offsite General Collections Offsite, call number 'QB221 .B35 LANDOVR', status Available. Top ILL target for the 1968 appendix question (does the appendix carry a new-boundaries table?). HathiTrust search-inside (mop-276, L275-1) shows an appendix exists on scans #323-325 with tables, but no boundaries term occurs there — no sign it is a boundaries table; a physical/ILL read is still needed. No data ingested.",
        "id": "src_lccn_bakulin_blinov_1968",
    },
    "src_worldcat_bakulin_blinov_1968": {
        "title": "WorldCat title page for Bakulin-Blinov 'Sluzhba tochnogo vremeni' (Nauka, Moscow, 1968) — OCLC 30537695",
        "url": "https://search.worldcat.org/title/30537695",
        "license": "catalog record; facts extracted only",
        "attribution": "WorldCat",
        "note": "LEAD ONLY — mop-up-276 parent live browser (L275-2): '8 editions in 23 libraries'; 18 distinct libraries verified by sampling the Find-in-a-library panel across 6 locations (Los Angeles, Osaka, London, New York, Chicago, Berlin). US: USC, UC Berkeley, UC Systemwide Library Facility-North, Linda Hall Library, Center for Research Libraries, Library of Congress, Cornell, Princeton, NYPL. Canada: University of Toronto (Gerstein). UK: British Library. Germany: Staatsbibliothek zu Berlin, SLUB Dresden, TU Chemnitz, ThULB Jena. Poland: Warsaw University of Technology Main Library, AGH Krakow. Armenia: National Library of Armenia. Remaining 5 holders belong to other editions behind the Formats & Editions sign-in wall (no account created). OCLC 218536267 has NO live WorldCat page (404 — withdrawn/merged). Osaka University Main Library copy (06958142918) does NOT appear among OCLC 30537695 holders. Best ILL candidates: LoC (QB221 .B35), CRL, Linda Hall, Cornell, Princeton, UC Berkeley/SLF-North, BL. No data ingested.",
        "id": "src_worldcat_bakulin_blinov_1968",
    },
    "src_rnl_guide_zvezda_180405": {
        "title": "RNL guide record 180405 — 'Kollektsiya otsifrovannykh nomerov s 1920 goda' (Zvezda, Perm, digitised issues)",
        "url": "https://www.nlr.ru/res/inv/ukazat55/record_full.php?record_ID=180405",
        "license": "catalog record; facts extracted only",
        "attribution": "Russian National Library",
        "note": "LEAD ONLY — read firsthand in full (mop-up-276 Pass B, text tier, crawled 2025-07-16): the collection is the Perm Digital Library (PGKUB + PKM + GAPK copies), 2,618 issues, years 1917-1924 and 1941-1945 ONLY — no 1957. Per-year counts sum to ~2,606 + extras, consistent with the 2,618 total, so the list reads as complete. The record also confirms the 1 Mar 1957 issue was published in Molotov ('1940, 10 marta - 1957, 2 okt. Molotov (b. Perm)'). Digitisation question RESOLVED at guide grade: the 1 Mar 1957 'Po novomu vremeni' issue is NOT digitised in this collection; it is a print leg now (PGKUB/GAPK/PKM/RNB). RNL guide Nov 2026 updates list also read — Zvezda not among the updates. No data ingested.",
        "id": "src_rnl_guide_zvezda_180405",
    },
    "src_cinii_hokudai_sovsib_1957": {
        "title": "CiNii records for Hokkaido University Library microfilm holdings of 'Sovetskaya Sibir' 1957 (East View ed. AA11242062; LoC Photoduplication 1985 ed. AA12462938)",
        "url": "https://ci.nii.ac.jp/ncid/AA11242062",
        "license": "catalog record; facts extracted only",
        "attribution": "CiNii / Hokkaido University Library",
        "note": "LEAD ONLY — verified firsthand via CiNii (mop-up-276 Pass B): Hokkaido University Library (Slavic collection) holds the Sovetskaya Sibir 1957 run on microfilm in two editions — (a) East View microfilm ed. (NCID AA11242062), holdings 1919-1994 including continuous '1948-1963' (whole of 1957); (b) LoC Photoduplication Service 1985 microfilm ed. (NCID AA12462938, https://ci.nii.ac.jp/ncid/AA12462938), holdings 1924-1959 itemised including '1957(285)' (a December 1957 issue, not the Feb-Mar window). Both are microfilm legs (reading room / ILL / scan request), not text-tier readable. New leg L276-1: the Feb-Mar 1957 issues are the change-list test for the Altai wedge (same test as L272-1/L272-3). Neither record states issue-level completeness for Feb-Mar 1957. No data ingested.",
        "id": "src_cinii_hokudai_sovsib_1957",
    },
    "src_hathitrust_bakulin_blinov_1968": {
        "title": "HathiTrust record 006090663 — Bakulin-Blinov 'Sluzhba tochnogo vremeni' (Nauka, Moscow, 1968), UC item uc1.$b560621 (search-only)",
        "url": "https://catalog.hathitrust.org/Record/006090663",
        "license": "catalog record; facts extracted only",
        "attribution": "HathiTrust Digital Library",
        "note": "LEAD ONLY — search-inside read live (mop-up-276 parent, L275-1, no login): item 'Limited - search only', 330 page scans. METHOD: HathiTrust search-only returns NO verbatim snippets — only hit counts and scan/printed-page numbers. Latin transliterations return zero (script artifact; OCR is Cyrillic). Cyrillic results: 'prilozhenie' 1 hit (#35, p. 31); 'granitsy chasovykh poyasov' 2 hits (#34 p. 30, 10 terms; #35 p. 31, 9); 'chasovye poyasa' 2 hits (#34, 8; #36 p. 32, 2); 'chasovykh poyasov' also #260 (p. 256, 2); 'granitsy' only #34/#35; 'prilozheniya' (plural) 4 hits — #10 (p. 6, contents) + #323, #324, #325 (final text scans); 'tablitsa' on each of #323-325; 'literatura' on #326 (bibliography); '1957' only #47 (p. 43), #260, #311 (p. 307); 'Altay' NO results in the whole book. CONCLUSION: an appendix section DOES exist in the 1968 1st edition, but no boundaries term occurs on the appendix scans — no sign the appendix is a time-zone boundaries table; its actual titles/content cannot be read from HathiTrust. A physical/ILL read is still needed (LoC QB221 .B35 LANDOVR is the top target; precise scan target scans #323-325 / pp. ~319-326). No data ingested.",
        "id": "src_hathitrust_bakulin_blinov_1968",
    },
    "src_hathitrust_cdsp_1957_v9": {
        "title": "HathiTrust item uiug.30112065544006 — Current Digest of the Soviet Press, v.9:1-13 (1957:Feb.13-May.8) (search-only)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112065544006",
        "license": "catalog record; facts extracted only",
        "attribution": "HathiTrust Digital Library",
        "note": "LEAD ONLY — search-inside read live (mop-up-276 parent, L274-6, no login): item 'Limited - search only', 634 page scans. METHOD: no verbatim snippets — hit counts and scan/page numbers only. 'Loktevsky': No results found (run twice). 'Lokot': No results found. 'Gornyak': No results found — in the WHOLE of v.9:1-13 as OCRed. 'time zones': 11 results; the two heaviest hits are exactly scans #299 (p. 35, 12 terms) and #300 (p. 36, 8 terms) — independently confirms the boundaries cluster as No. 7 (Mar 27, 1957), pp. 35-36. 'Altai': 42 results in the volume, but NO hit on scans #299-300; nearest hits inside No. 7 are #308 (p. 44) and #309 (p. 45). CONCLUSION: the CDSP No. 7 translated item does NOT name Loktevsky district or Gornyak (search-grade negative; caveat: OCR/transliteration could in principle miss a rendering, but zero hits for all three spellings across the volume is strong). The translated text itself remains unread — a readable copy via print/ILL/East View stays the only route for the text. No data ingested.",
        "id": "src_hathitrust_cdsp_1957_v9",
    },
}

POST_RECONCILIATION = {
    "note": "Parent addendum: the three live-browser tasks that were still pending when the coordinator reconciled have all returned (2026-11-17 10:15-10:30 UTC). Their results are folded in below; the coordinator's 'pending' note is superseded. Full receipts: hidden_files/mop276-parent-addendum.json.",
    "legs_returned": [
        {
            "leg": "L272-1",
            "status": "OPEN, narrowed — port-443 viewer route SPENT for the three pages",
            "ran": "2026-11-17 10:15-10:30 UTC",
            "findings": [
                "IRBIS64+ on port 443 works (https://irbis.akunb.altlib.ru/ loads; guest login works; catalogue search finds both issues: A33/1957/59, document \\pm\\pm000035\\1957059.pdf, 4 pp.; A33/1957/71, \\pm\\pm000035\\1957071.pdf, 4 pp.). Correct access is the catalogue's 'Postranichnyy prosmotr polnogo teksta' (page-by-page viewer) link.",
                "Direct static path does NOT work on port 443: https://irbis.akunb.altlib.ru/pm/pm000035/1957059.pdf returns 404 (Apache/2.4.62, Port 443); https://elib.altlib.ru/pm/pm000035/1957059.pdf returns 404 'Material ne nayden'. A directly constructed CGI download/viewer URL (C21COM=2 with Image_file_name) lands on a blank new tab. The elib.altlib.ru index page still links only to the down :81 PDF URLs (not tried, per assignment).",
                "No. 59, 10 March 1957, No. 59 (10663): pp. 2 and 4 render — no time-change / Loktevsky / Gornyak / Lokot item on either (p. 2 headlines incl. 'Partiynaya organizatsiya i initsiativa rabochikh'; p. 4 incl. 'V Kitay!', 'Bolinder'). No. 71, 24 March 1957, No. 71 (10675): p. 1 renders; its 'Segodnya v nomere' contents list gives the p. 2 contents as party-organisation letters (Klepikov, Sleptsov, Panin), Goncharov on a party-history study circle, Iziumsky on amateur theatre — no time-zone / Loktevsky / Gornyak / Lokot item listed for p. 2.",
                "The three pages STILL DO NOT RENDER in the port-443 viewer: No. 59 p. 1 and p. 3, No. 71 p. 2 — page pane stays blank white ('loading...' then nothing) after 30-60 s, in two-page and single-page modes, on a second fresh opening for No. 59. Neighbouring pages render normally, so this is page-specific, not a general viewer failure. 'Skachat stranitsu' for No. 71 p. 2 triggered a download (button then read 'Vy uzhe skachali dannuyu stranitsu') but the viewer image still did not display. The viewer's in-document search for 'Loktev'/'Gornyak' is inconclusive (nonsense control word behaved identically) — not evidence of absence.",
                "Consequence: whether Loktevsky/Gornyak was named in connection with the 1 Mar 1957 reform remains untested on No. 59 pp. 1+3 and No. 71 p. 2. Remaining routes for those pages: the :81 PDF return, or a scan request. The 443-viewer route is spent for them.",
            ],
        },
        {
            "leg": "L275-1",
            "status": "CLOSED as a search-inside leg (L272-10 print/ILL leg stays open, narrowed)",
            "ran": "2026-11-17 10:15-10:29 UTC",
            "findings": [
                "HathiTrust search-inside on record 006090663 / UC item uc1.$b560621 (no login; METHOD: search-only returns NO verbatim snippets — only hit counts and scan/printed-page numbers; Latin transliterations return zero, script artifact, OCR is Cyrillic).",
                "An appendix section DOES exist in the 1968 1st edition: 'prilozheniya' in the contents (scan #10, p. 6) and on final text scans #323-325, with 'tablitsa' on each; 'literatura' on scan #326 (bibliography).",
                "But a new-boundaries table is NOT confirmed: every boundaries term occurs only in the main text (pp. 30-32, plus p. 256 for 'chasovykh poyasov'); neither 'granitsy' nor '1957' nor 'Altay' occurs on the appendix scans at all; 'Altay' returns NO results in the whole book.",
                "Consequence: on keyword evidence there is no sign the appendix is a time-zone boundaries table, but its actual titles/content cannot be read from HathiTrust. The appendix question still needs a physical/ILL read — now with a precise scan target (scans #323-325 / pp. ~319-326) and the LoC copy (QB221 .B35 LANDOVR) from L275-2. Registered src_hathitrust_bakulin_blinov_1968.",
            ],
        },
        {
            "leg": "L274-6",
            "status": "PARTIALLY CLOSED — listing question answered negative at search grade; readable-copy part stays open (print/ILL/subscription)",
            "ran": "2026-11-17 10:15-10:29 UTC",
            "findings": [
                "HathiTrust search-inside on CDSP v.9:1-13 (uiug.30112065544006, 634 scans, no login): 'Loktevsky' No results found (run twice); 'Lokot' No results found; 'Gornyak' No results found — in the WHOLE volume as OCRed.",
                "'time zones' 11 results; the two heaviest hits are exactly scans #299 (p. 35, 12 terms) and #300 (p. 36, 8 terms) — independently confirms the boundaries cluster as No. 7 (Mar 27, 1957), pp. 35-36. 'Altai' 42 results in the volume, but NO hit on scans #299-300 (nearest inside No. 7: #308 p. 44, #309 p. 45).",
                "Consequence: the CDSP No. 7 translated item does NOT name Loktevsky district or Gornyak (search-grade negative; caveat: OCR/transliteration could in principle miss a rendering, but zero hits for all three spellings across the volume is strong). The translated text itself remains unread — a readable copy via print/ILL/East View stays the only route for the text. Registered src_hathitrust_cdsp_1957_v9.",
            ],
        },
        {
            "leg": "L275-2",
            "status": "CLOSED",
            "ran": "2026-11-17 10:15-10:24 UTC",
            "findings": [
                "WorldCat OCLC 30537695 live record: '8 editions in 23 libraries'; 18 distinct libraries verified by sampling the Find-in-a-library panel across 6 locations (Los Angeles, Osaka, London, New York, Chicago, Berlin). US: USC, UC Berkeley, UC Systemwide Library Facility-North, Linda Hall Library, Center for Research Libraries, Library of Congress, Cornell, Princeton, NYPL. Canada: University of Toronto (Gerstein). UK: British Library. Germany: Staatsbibliothek zu Berlin, SLUB Dresden, TU Chemnitz, ThULB Jena. Poland: Warsaw University of Technology Main Library, AGH Krakow. Armenia: National Library of Armenia. Remaining 5 holders belong to other editions behind the Formats & Editions sign-in wall (no account created).",
                "Library of Congress copy CONFIRMED with shelfmark: https://lccn.loc.gov/71422915 — 320 p., LCCN 71422915, OCLC 30537695, LC class QB221 .B35; availability '1 of 1 copies remaining', location Offsite General Collections Offsite, call number 'QB221 .B35 LANDOVR', status Available. Top ILL target for the 1968 appendix question.",
                "OCLC 218536267 has NO live WorldCat page (404 — withdrawn/merged). Osaka University Main Library copy (06958142918) does NOT appear among OCLC 30537695 holders. WorldCat title page shows no call numbers for any holder (only Borrow links).",
                "Consequence: L275-2 CLOSED (its task was the WorldCat lookup). L272-10 stays open as the print/ILL leg, narrowed to concrete targets. Registered src_worldcat_bakulin_blinov_1968 + src_lccn_bakulin_blinov_1968.",
            ],
        },
        {
            "leg": "L272-5 (ref-53 sub-route)",
            "status": "NARROWED — ref-53 sub-route CLOSED, leg stays open (GAAK op.4 inventory-scan part)",
            "ran": "2026-11-17 10:15-10:24 UTC",
            "findings": [
                "CORRECTION to the mop-275 framing: ru.wikipedia 'Vremya v Rossii' ref 53's destination URL (verbatim, from the live link and the raw wikitext) is http://astro.uni-altai.ru/~orion/blog/2011/11/novyie-granitsyi-chasovyih-poyasov-v-sssr/ — the ORION 2011 blog post, NOT a Nepriyatel blog. No Nepriyatel URL appears anywhere in ref 53. The Nepriyatel-blog hosting claim rests on cs.wikipedia ref 4 / uz refs 5/7, not on ref 53.",
                "The Orion URL does NOT load: HTTPS fails ('doesn't support a secure connection'), then HTTP fails DNS (DNS_PROBE_STARTED, name_not_resolved) — astro.uni-altai.ru unresolvable/dead from the live browser too. Its Wayback capture (20170519124400) was NOT retried (spent, HTTP 403). The same article also cites two other Orion posts on the same host (2015 reform post, 2014 mezhdunarodnoe-poyasnoe-vremya post).",
                "Consequence: the 'read ref 53 href to expose the Nepriyatel blog URL' sub-route is CLOSED — it exposes Orion, not Nepriyatel. The Nepriyatel blog URL remains unknown; uk edition read in full negative (Pass C); remaining editions ja/no/de/fr/ar/id/ko/sv are leg L276-2. L272-5 stays open for its GAAK f.834 op.4 inventory-scan part. L269-4 note: Orion host DNS-dead confirmed again in the live browser (2026-11-17).",
            ],
        },
    ],
    "legs_closed_post_reconciliation": ["L275-1", "L275-2"],
    "legs_partially_closed_post_reconciliation": ["L274-6"],
    "open_legs_mop277_count": 29,
    "open_legs_mop277_note": "31 (coordinator count) minus L275-1 and L275-2 (closed post-reconciliation) = 29. L274-6 stays open in narrowed form (readable-copy part only).",
}

# Leg-text updates to apply to open_legs_mop277 entries.
LEG_UPDATES = {
    "L272-1": "\nUPDATE (mop-276 parent, 2026-11-17 10:15-10:30 UTC): port-443 IRBIS64+ viewer route TESTED and SPENT for the three pages. The viewer works (https://irbis.akunb.altlib.ru/ loads; guest login works; catalogue search finds A33/1957/59 and A33/1957/71; correct access is the catalogue's 'Postranichnyy prosmotr polnogo teksta' link), but No. 59 p. 1 and p. 3 and No. 71 p. 2 still do NOT render (blank white pane, 'loading...' then nothing, 30-60 s, both modes, second fresh opening for No. 59; neighbouring pages render normally — page-specific failure). Direct static path 404s on port 443; CGI C21COM=2 URL lands on a blank tab; elib index page still links only to the down :81 PDFs. Pages that DID render carry no time item: No. 59 (10 Mar 1957) pp. 2+4; No. 71 (24 Mar 1957) p. 1, whose 'Segodnya v nomere' list shows p. 2 has no time-zone item either. The viewer's in-document search is inconclusive (control word behaved identically). The three pages remain unread; remaining routes: the :81 PDF return, or a scan request.",
    "L272-5": "\nUPDATE (mop-276 parent, 2026-11-17 10:15-10:24 UTC): CORRECTION — ref 53's destination is the ORION 2011 blog post URL (http://astro.uni-altai.ru/~orion/blog/2011/11/novyie-granitsyi-chasovyih-poyasov-v-sssr/), NOT a Nepriyatel blog; no Nepriyatel URL appears anywhere in ref 53. The Orion host is DNS-dead in the live browser too (HTTPS fails, then HTTP DNS_PROBE_STARTED). The 'read ref 53 href' sub-route is CLOSED. Nepriyatel blog URL still unknown (uk edition read in full, negative, Pass C); remaining editions ja/no/de/fr/ar/id/ko/sv are leg L276-2. Leg stays open for the GAAK f.834 op.4 inventory-scan part.",
    "L272-10": "\nUPDATE (mop-276 parent, 2026-11-17): HathiTrust search-inside DONE (L275-1, CLOSED as a probe): an appendix section DOES exist in the 1968 1st edition (scans #323-325, with tables; bibliography scan #326) but no boundaries term occurs on the appendix scans and 'Altay' occurs nowhere in the book — no sign the appendix is a boundaries table; a physical/ILL read is still needed, now with a precise scan target (scans #323-325 / pp. ~319-326). WorldCat DONE (L275-2, CLOSED): 18 libraries on OCLC 30537695; LoC copy CONFIRMED, call number QB221 .B35 LANDOVR, available — the top ILL target; OCLC 218536267 is dead (404). Best ILL candidates: LoC, CRL, Linda Hall, Cornell, Princeton, UC Berkeley/SLF-North, BL. Jisc Discover text tier spent in both query forms (HTTP 403) — live browser only. Sources registered: src_hathitrust_bakulin_blinov_1968, src_worldcat_bakulin_blinov_1968, src_lccn_bakulin_blinov_1968.",
    "L274-6": "\nUPDATE (mop-276 parent, 2026-11-17 10:15-10:29 UTC): HathiTrust search-inside DONE — 'Loktevsky', 'Lokot' and 'Gornyak' all return ZERO hits in the whole of CDSP v.9:1-13 as OCRed; 'time zones' heaviest hits are exactly scans #299-300, pp. 35-36 (12 and 8 terms), confirming the cluster location; 'Altai' 42 hits in the volume but none on #299-300. The CDSP No. 7 translated item does NOT name Loktevsky/Gornyak (search-grade negative). PARTIALLY CLOSED: the listing question is answered; what stays open is obtaining a READABLE copy of the translated text (print/ILL/East View). Registered src_hathitrust_cdsp_1957_v9.",
    "L276-2": "\nUPDATE (mop-276 parent, 2026-11-17): the live-browser read of ru.wikipedia ref 53's href is DONE and CLOSED as a route — it exposes the Orion 2011 post URL, not a Nepriyatel blog URL (see L272-5 update). Do not re-read ref 53 for the blog URL.",
    "L269-4": "\nUPDATE (mop-276 parent, 2026-11-17): Orion host DNS-dead confirmed AGAIN in the live browser (via the ref-53 click: HTTPS fails, then HTTP DNS_PROBE_STARTED). Retry only when astro.uni-altai.ru resolves again. Its Wayback capture is HTTP 403 — do not repeat.",
}

NEW_DO_NOT_RETRY = [
    "NEW (mop-276 parent): IRBIS64+ direct static PDF path on port 443 — https://irbis.akunb.altlib.ru/pm/pm000035/1957059.pdf returns 404 (Apache/2.4.62, Port 443); https://elib.altlib.ru/pm/pm000035/1957059.pdf returns 404 'Material ne nayden'; directly constructed CGI C21COM=2 viewer URL lands on a blank tab (2026-11-17 live browser). The catalogue's 'Postranichnyy prosmotr polnogo teksta' viewer is the only working 443 access — and the three pages (No. 59 pp. 1+3, No. 71 p. 2) render blank in it (page-specific, reproduced). Do not re-test the viewer for those three pages without a changed condition (different network / :81 return / scan request).",
    "NEW (mop-276 parent): HathiTrust search-only items return NO verbatim text snippets — only hit counts and scan/printed-page numbers; clicking a result heading does nothing. Do not expect quoted text from a search-only item; use hit counts / page numbers only.",
    "NEW (mop-276 parent): WorldCat Formats & Editions page (search.worldcat.org/formats-editions/30537695) is behind a WorldCat sign-in wall — the 5 remaining holders across the 8 editions are not retrievable anonymously. No account was created. Do not re-probe without sign-in (parent decision).",
    "NEW (mop-276 parent): OCLC 218536267 has no live WorldCat page (404 / 'title does not exist or is currently unavailable') — withdrawn or merged; no holdings pullable from it. Do not re-check.",
    "NEW (mop-276 parent): NGONB / RSL / NLR Primo / TSU OPAC live-browser re-probe (2026-11-17 10:15-10:18 UTC): poisk.ngonb.ru DNS failure (same mode as 07:20-07:28 UTC today); search.rsl.ru DNS failure; primo.nlr.ru connection timeout; lib.tsu.ru DNS failure. All first attempt, no retries. Transport block unchanged; retry only when the hosts resolve/connect.",
    "NEW (mop-276 parent): ru.wikipedia ref 53 href read live — it is the Orion 2011 post URL, NOT a Nepriyatel blog URL. Do not re-read ref 53 for the Nepriyatel blog URL.",
]


def main():
    reg = json.load(open(REG))
    for key, entry in NEW_SOURCES.items():
        assert key not in reg, f"collision: {key}"
        reg[key] = entry
    json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
    print(f"registry: 2119 -> {len(reg)} sources (+{len(NEW_SOURCES)})")

    s = json.load(open(SUMMARY))
    s["post_reconciliation"] = POST_RECONCILIATION
    # Remove the two legs closed post-reconciliation from the open list.
    closed = {"L275-1", "L275-2"}
    kept = []
    for leg in s["open_legs_mop277"]:
        lid = leg["leg"]
        if lid in closed:
            continue
        if lid in LEG_UPDATES:
            leg["task"] = leg["task"] + LEG_UPDATES[lid]
        kept.append(leg)
    s["open_legs_mop277"] = kept
    assert len(kept) == 29, f"expected 29 open legs, got {len(kept)}"
    s["do_not_retry"].extend(NEW_DO_NOT_RETRY)
    json.dump(s, open(SUMMARY, "w"), indent=1, ensure_ascii=False)
    print(f"summary: open legs 31 -> {len(kept)}; do_not_retry -> {len(s['do_not_retry'])}")
    print("cities.json untouched (0 rows).")


if __name__ == "__main__":
    main()
