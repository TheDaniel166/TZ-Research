#!/usr/bin/env python3
"""mop-up-279 encoder (parent).

- Registers 4 new sources in sources/registry.json (all lead-only /
  firsthand catalogue/service-page reads; 0 city rows this run — cities.json
  untouched). Amends the existing src_nlb_image_catalog note with the
  mop-279 plain-HTTP negative result.
- Amends hidden_files/mop279-summary.json with post_reconciliation
  (parent live-browser results, registry additions, leg-text updates to
  the open_legs_mop280 entries, and 5 further parent do_not_retry entries).
- Regenerates ATTRIBUTIONS.md; prepends CHANGELOG 0.320.0.
- Does NOT touch research_progress.json (parent handles the lock) and
  does NOT touch cities.json (0 rows).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "..")
REG = os.path.join(DB, "sources", "registry.json")
SUMMARY = os.path.join(DB, "..", "hidden_files", "mop279-summary.json")
CITIES = os.path.join(DB, "data", "cities.json")

NEW_SOURCES = {
    "src_bsb_gudok": {
        "title": "Bavarian State Library: 'Digital archive of the Russian daily \"Gudok\" accessible Germany-wide free of charge'",
        "url": "https://www.bsb-muenchen.de/en/article/digitales-archiv-der-russischen-tageszeitung-gudok-deutschlandweit-kostenfrei-zugaenglich0-3557/",
        "license": "library service announcement; facts extracted only",
        "attribution": "Bavarian State Library",
        "note": "LEAD ONLY — read FIRSTHAND in full (mop-up-279 Pass A, text tier, 21 lines, crawled 2026-06-17): first issue available 27 Jan 1918 (no. 2-3), last 28 Dec 2018 (no. 236), 127,957 PDF pages. RESOLVES the mop-278 Gudok run-date discrepancy: ILLINOIS (1918) is right on the start; Harvard's 1920 reflects the East View archive's coverage window as marketed (and echoes Foster's 1925 'founded in 1920' claim, refuted by the surviving Jan 1918 issues). Neither end date is the paper's end — it continues to the present (on-demand shows 2024/2025 issues). Missing issues are 'listed in detail on the information pages of the database provider' — the East View provider information pages are the only untested source for a Gudok missing-issues list, low value (1957 issue count 305 already established). No data ingested.",
        "id": "src_bsb_gudok",
    },
    "src_ia_cdsp_collection": {
        "title": "Internet Archive advancedsearch: CDSP collection pub_current-digest-of-the-russian-press, year 1957 (numFound 0) and newest-3 sort (36 items, newest 1952-08-09 Vol 4 Iss 26)",
        "url": "https://archive.org/advancedsearch.php?q=collection%3A%28pub_current-digest-of-the-russian-press%29&fl%5B%5D=identifier&fl%5B%5D=title&fl%5B%5D=date&rows=3&sort%5B%5D=date+desc&output=json",
        "license": "public metadata API (JSON); East View Press microfilm digitisation",
        "attribution": "Internet Archive / East View Press",
        "note": "LEAD ONLY — read firsthand (mop-up-279 Pass B, text tier, L274-6): archive.org DOES host CDSP (collection pub_current-digest-of-the-russian-press, UNCG microfilm IA40608307-03) but the run stops at 1952: 36 items, newest 1952-08-09 Vol 4 Iss 26; collection+year:1957 and title+date 1957-03-27 both numFound 0. A free readable route five years short of No. 7 — re-check the collection extent in a later mop-up; later reels may be scanned and added. No data ingested.",
        "id": "src_ia_cdsp_collection",
    },
    "src_eastview_ondemand_cdsp": {
        "title": "East View on-demand: Current Digest of the Russian Press browse page (udb/350)",
        "url": "https://on-demand.eastview.com/browse/udb/350",
        "license": "product page; facts extracted only",
        "attribution": "East View Information Services",
        "note": "LEAD ONLY — read firsthand (mop-up-279 Pass B, text tier, L274-6): text tier renders the description only (10 lines), no issue table; indexed on-demand issues at search grade are 2021-2025 only. NEW LIVE-BROWSER leg for mop-280: read its 'Issue count by year' table for 1957 (same pattern as the Gudok on-demand page, mop-278); a single-issue purchase may be possible (parent decision; no purchase made or attempted). No data ingested.",
        "id": "src_eastview_ondemand_cdsp",
    },
    "src_tilda_archives_index": {
        "title": "Указатель списков фондов и автоматизированных информационных систем (АИС) региональных архивов России",
        "url": "https://metrics.tilda.ws/archives-russia",
        "license": "public web index page (famiry.ru / metrics.tilda.ws); short factual description quoted only",
        "attribution": "famiry.ru / metrics.tilda.ws",
        "note": "LEAD ONLY — read FIRSTHAND (mop-up-279 Pass C, text tier, L270-6; index updated 09.11.2026): PREMISE CORRECTION — states most GAAK opisi ARE online as a searchable database + PDF with title search, plus portal altarchives.ru. This contradicts the standing 'no opisi are online' premise; the opisi route may now be a live-browser database search rather than reading-room-only — but no Op. 1 inventory was actually read this run, so this is index-grade, not verified. NEW LIVE-BROWSER leg: archiv.ab.ru opisi section / site map for the F. R-10 Op. 1 inventory by title search; altarchives.ru deep link pinned (https://altarchives.ru/funds/438409459) — test only when the portal resolves. No data ingested.",
        "id": "src_tilda_archives_index",
    },
}

NLB_NOTE_UPDATE = (
    "\nUPDATE (mop-279 parent, 2026-11-17 19:16-19:33 UTC): https://image.nlb.by/ "
    "still ERR_CONNECTION_RESET (x2), BUT http://image.nlb.by/ loads — it is the "
    "Svodny elektronny katalog bibliotek Belarusi (Union Electronic Catalogue of "
    "Belarus Libraries), a TEXT OPAC, not a scanned-card-image catalogue (premise "
    "correction). Searches executed (control 'vremya' = 10,000 records): 'Poyasnoe "
    "vremya' with and without a 1925-1925 filter 0 records; 'Shokalsky' with 1925 "
    "filter 0; 'Shokalsky' unfiltered 12 records, none 1925, none titled 'Poyasnoe "
    "vremya' (1910 atlas, 1938 Globus, 1912 instructions, 1917 Okeanografiya, 1956 "
    "Andreeva bio, 1989 reprint, 1931 atlas, 1905 reference book, 1959 "
    "Okeanografiya, 1950 lecture, 1948 album, 1937 Vokrug Yuzhnogo polyusa); "
    "'poyasnoe' alone 3 biology dissertations on altitudinal-zonal distribution. "
    "The 1925 Shokalsky 'Poyasnoe vremya' booklet is ABSENT from the Belarus union "
    "catalogue under these spellings — NLB leg CLOSED-negative. Remaining Shokalsky "
    "routes: RSL record 01009112258, NEB digitised copy, GPNTB — all "
    "transport-blocked. No data ingested."
)

POST_RECONCILIATION = {
    "note": "Parent reconciliation (2026-11-17 ~19:40 UTC): the coordinator's summary already folds in all three text-tier passes; this post-reconciliation folds in the four parent live-browser tasks (transport re-probe, Krasny Altay 1924, Rosarkhiv guides + NLB catalogue, Perm Zvezda) — nothing was pending at reconciliation. City count on disk is 832 (excluding the '_note' key) — the coordinator's '833 cities' counts the _note key, as in mop-273/275/276/277/278; disk is authoritative.",
    "parent_live_browser_folded": [
        "Transport re-probe (browser-task:b4cca0cd-593d-5b14-bfb4-c81a999e4ae1, 19:16-19:21 UTC): 0 of 9 hosts loaded, each tried once, no retries — poisk.ngonb.ru ERR_CONNECTION_RESET (failure mode changed from DNS failure in mop-278); search.rsl.ru DNS failure; primo.nlr.ru ERR_CONNECTION_RESET (failure mode changed from ERR_TIMED_OUT in mop-278); lib.tsu.ru DNS failure; astro.uni-altai.ru DNS failure; archive.nso.ru DNS failure; irbis.akunb.altlib.ru:81 ERR_CONNECTION_REFUSED (DNS resolved, port 81 refused); altarchives.ru DNS failure; cat.gpntb.ru ERR_TIMED_OUT (unchanged). GPNTB Aprelev title search NOT performed (condition unmet — catalogue did not load); GPNTB remains the only unsearched catalogue for L272-2.",
        "Krasny Altay 1924 (browser-task:e194c343-41ee-500c-a0e4-b1da49caa500, 19:16-19:30 UTC): 0 of 6 issues rendered. The direct-path filename guess was WRONG: elib catalogue links point to http://irbis.akunb.altlib.ru:81/pm/pm000040/pm0000401924094.pdf ...99.pdf (doubled pm000040 segment); :81 still ERR_CONNECTION_REFUSED on all six plus an https variant for No. 94. Corrected filename on port 443 for No. 94: 404 'Category not found'. IRBIS64+ search front end works on port 443 (Guest ticket); all six records exist (call numbers K122/1924/94-99) but each carries 'File not found or the gateway does not have full access to it', 0 full-text hits, no viewer/download link (a 1928 control issue does offer page-by-page view). Full-text search for 'poyasnoe vremya': 39 docs, none from 1924. Issue dates confirmed from the elib catalogue page: No. 94 24 Apr 1924, No. 95 25 Apr, No. 96 26 Apr, No. 97 30 Apr, No. 98 1 May, No. 99 3 May 1924. Blockage is server-side (files missing on AKUNB's own systems); retrying the same links or credentials will not help. Next step: another holding library/archive for Krasny Altay 1924 Nos. 94-99. L267-1 stays open.",
        "Rosarkhiv guides + NLB catalogue (browser-task:3e0387e9-711a-5df1-863a-db3c4d0b6da3, 19:16-19:33 UTC): (1) L269-13 guides.rusarchives.ru does NOT load — NET::ERR_CERT_AUTHORITY_INVALID on every attempt (initial load + reload); Advanced panel offers no Proceed link, only Reload; plain http redirects to the same HTTPS error. The host is UP (completes a TLS handshake, serves a certificate this browser does not trust — Russian domestic-CA pattern). Main site rusarchives.ru separately ERR_TIMED_OUT. Whether the 2002 GANO guide is listed / what the portal now covers / the Sibrevkom fond entry could NOT be verified; the 2020 note (16 recent guides, 5 federal archives) neither confirmed nor updated. Unblock: a browser/machine trusting the domestic CA, or the portal obtaining a publicly trusted certificate. (2) L272-7 image.nlb.by: https still ERR_CONNECTION_RESET (x2), BUT http://image.nlb.by/ LOADS — it is the Svodny elektronny katalog bibliotek Belarusi, a TEXT OPAC, not a scanned-card-image catalogue (premise correction). Searches executed: 'Poyasnoe vremya' ±1925 filter 0 records; 'Shokalsky' 1925 filter 0; 'Shokalsky' unfiltered 12 records, none 1925, none titled 'Poyasnoe vremya'; 'poyasnoe' 3 biology dissertations. The 1925 Shokalsky booklet is ABSENT from the Belarus union catalogue — NLB leg CLOSED-negative. Records are text bibliographic records with MARC views, no scanned card image (e.g. BY-CNB-br3032395, Okeanografiya, Petrograd 1917). Registry note for src_nlb_image_catalog amended. No login/payment.",
        "Perm Zvezda 1 Mar 1957 (browser-task:7e970d27-f59a-59a7-a9ac-0fc42bb24673, 19:16-19:33 UTC): NOT read — lib.permkrai.ru/node/1377 ERR_TIMED_OUT on 5 attempts (direct, from the library's own link, after a 60-second wait, HTTP gave ERR_CONNECTION_RESET); homepage also timed out. Address verified via the official Gorky Library link. Gorky Library's own page (gorkilib.ru/events/elektronnaya-kollektsiya-gazety-zvezda): its Zvezda electronic collection covers 1941-1945 ONLY (1,400 issues, complete annual sets) — the only digitisation scope the library states. Search-indexed lib.permkrai.ru pages show Zvezda 1921/22/24/39/44/45/46, no 1957 (Yandex tags 'Missing: 1957'; Yandex SmartCaptcha cleared by specialist with one checkbox click). DuckDuckGo/Yandex searches for the exact article title + district names found no indexed copy; the Wikipedia-quoted passage is NOT repeated as verified. NEW LEAD: NEB catalog lists a 1957 Zvezda run — rusneb.ru/catalog/000199_000009_014960259 — 'Zvezda: общественно-политическая газета Пермского края 1957, № 1 (янв.)-105, 107-305 (дек.)', with RSL record search.rsl.ru/ru/record/01004503918; both DNS-dead from this browser, so viewability/access and 1 Mar 1957 inclusion unconfirmed. L274-7 stays open; next step: retry lib.permkrai.ru from a responding network, or consult the NEB/RSL 1957 record in person / from a resolving network. No login/payment.",
    ],
    "sources_registered": list(NEW_SOURCES.keys()),
    "registry_amended": ["src_nlb_image_catalog (note appended with mop-279 plain-HTTP negative result)"],
    "do_not_retry_accounting": "Coordinator's list: a 'CARRIED FORWARD: 265 entries' marker + 30 new pass entries = 31 in-file. This encoder appends 5 parent entries (transport re-probe; Krasny Altay direct-path + IRBIS file-not-found; guides.rusarchives.ru cert error; image.nlb.by HTTP negative; lib.permkrai.ru timeout + NEB 1957-run lead). Running total by the coordinator's base: 265 + 30 + 5 = 300.",
    "city_count_note": "832 cities on disk (excluding '_note'); registry 2139 -> 2143 (+4); 0 rows; validate 13/13; 0 merged-chain breaks.",
}

LEG_UPDATES = {
    "L272-1": "\nUPDATE (mop-279 parent, 2026-11-17 19:16-19:21 UTC): transport re-probe — irbis.akunb.altlib.ru:81 still ERR_CONNECTION_REFUSED (DNS resolved, port 81 refused). The three unread Altaiskaya pravda pages (No. 59 pp. 1+3, No. 71 p. 2) stay unread. Remaining routes: the :81 PDF return, or a scan request.",
    "L272-2": "\nUPDATE (mop-279 parent, 2026-11-17 19:16-19:21 UTC): transport re-probe — cat.gpntb.ru ERR_TIMED_OUT (unchanged). GPNTB Aprelev title search NOT performed (catalogue did not load); GPNTB remains the only unsearched catalogue for the proceedings. NARROWED to print/reading-room only; RSL/NLR Primo/TSU live legs transport-blocked (see L272-4).",
    "L272-3": "\nUPDATE (mop-279 parent, 2026-11-17 19:16-19:21 UTC): transport re-probe — poisk.ngonb.ru ERR_CONNECTION_RESET (failure mode changed from DNS failure in mop-278). 0 Sovetskaya Sibir issues read. Retry only when the host resolves/connects. The Hokkaido microfilm leg (L276-1) remains the concrete alternative for the Feb-Mar 1957 Sovetskaya Sibir reform item.",
    "L272-4": "\nUPDATE (mop-279 parent, 2026-11-17 19:16-19:21 UTC): re-probe — search.rsl.ru DNS failure; primo.nlr.ru ERR_CONNECTION_RESET (failure mode changed from ERR_TIMED_OUT in mop-278); lib.tsu.ru DNS failure. No Dolgov 1956 title search possible anywhere. Transport block unchanged; retry only when the hosts resolve/connect. (NDL Search leg is now separate — see L274-4, CLOSED negative.)",
    "L272-5": "\nUPDATE (mop-279 parent, 2026-11-17 19:16-19:21 UTC): transport re-probe — altarchives.ru DNS failure again (name_not_resolved). The op.4/delo premise stays in doubt (notarc.org mirror: opis 4 is a 1958-only inventory); reconcile the opis discrepancy first (retry altarchives.ru when it resolves, or obtain the opis 4 inventory by another route), then locate Feb-Mar 1957 decision dela.",
    "L272-6": "\nUPDATE (mop-279 parent, 2026-11-17 19:16-19:21 UTC): transport re-probe — e-archive.nso.ru DNS failure again (live browser). DNS-dead in BOTH tiers. F. R-1 Sibrevkom 22 Apr 1924 resolution number NOT found; F. R-1133 gubispolkom No. 51 existence/title/opis NOT confirmed. Retry only when the host resolves.",
    "L272-7": "\nUPDATE (mop-279 parent, 2026-11-17 19:16-19:33 UTC): image.nlb.by — https still ERR_CONNECTION_RESET (x2), BUT http://image.nlb.by/ LOADS: it is the Svodny elektronny katalog bibliotek Belarusi, a TEXT OPAC, not a scanned-card-image catalogue (premise correction). Searches executed: 'Poyasnoe vremya' ±1925 filter 0 records; 'Shokalsky' 1925 filter 0; 'Shokalsky' unfiltered 12 records, none 1925, none titled 'Poyasnoe vremya'; 'poyasnoe' 3 biology dissertations. The 1925 Shokalsky booklet is ABSENT from the Belarus union catalogue — NLB leg CLOSED-negative. Remaining Shokalsky routes: RSL record 01009112258, NEB digitised copy, GPNTB — all transport-blocked. Registry note for src_nlb_image_catalog amended.",
    "L272-9": "\nUPDATE (mop-279 parent, 2026-11-17 19:16-19:33 UTC): Zvezda (Perm) 1 Mar 1957 NOT read — lib.permkrai.ru/node/1377 ERR_TIMED_OUT on 5 attempts; homepage also timed out. Gorky Library's own page states its Zvezda electronic collection covers 1941-1945 ONLY (1,400 issues). Search-indexed lib.permkrai.ru pages show Zvezda 1921/22/24/39/44/45/46, no 1957 (Yandex 'Missing: 1957'). NEW LEAD: NEB catalog lists a 1957 Zvezda run — rusneb.ru/catalog/000199_000009_014960259, Nos. 1-105, 107-305, with RSL record search.rsl.ru/ru/record/01004503918; both DNS-dead here. Print leg at PGKUB/GAPK/PKM/RNB stands; NEB/RSL 1957 record is the next live-browser/in-person target (see L274-7).",
    "L267-1": "\nUPDATE (mop-279 parent, 2026-11-17 19:16-19:30 UTC): 0 of 6 issues rendered — the direct-path filename guess was WRONG: elib catalogue links point to http://irbis.akunb.altlib.ru:81/pm/pm000040/pm0000401924094.pdf ...99.pdf (doubled pm000040 segment); :81 still ERR_CONNECTION_REFUSED on all six plus an https variant for No. 94. Corrected filename on port 443 for No. 94: 404 'Category not found'. IRBIS64+ search front end works on port 443 (Guest ticket); all six records exist (call numbers K122/1924/94-99) but each carries 'File not found or the gateway does not have full access to it', 0 full-text hits, no viewer/download link (a 1928 control issue does offer page-by-page view). Full-text search for 'poyasnoe vremya': 39 docs, none from 1924. Issue dates confirmed: No. 94 24 Apr 1924, No. 95 25 Apr, No. 96 26 Apr, No. 97 30 Apr, No. 98 1 May, No. 99 3 May 1924. Blockage is server-side (files missing on AKUNB's own systems); retrying the same links or credentials will not help. Next step: another holding library/archive for Krasny Altay 1924 Nos. 94-99.",
    "L269-4": "\nUPDATE (mop-279 parent, 2026-11-17 19:16-19:21 UTC): transport re-probe — astro.uni-altai.ru still DNS failure. Retry only when it resolves again. Its Wayback capture is HTTP 403 — do not repeat. With L278-1 now closed, the Orion post is the last untested Wikipedia-adjacent route for the 1956 decision text (alongside the Hokkaido reel and print/ILL).",
    "L269-8": "\nUPDATE (mop-279 parent, 2026-11-17 19:16-19:21 UTC): transport re-probe — archive.nso.ru still DNS failure. Retry only from a resolving network. GANO e-catalogue host e-archive.nso.ru is a DISTINCT host — see L272-6 (also DNS-dead, both tiers).",
    "L269-13": "\nUPDATE (mop-279 parent, 2026-11-17 19:16-19:33 UTC): guides.rusarchives.ru does NOT load — NET::ERR_CERT_AUTHORITY_INVALID on every attempt (initial load + reload); Advanced panel offers no Proceed link, only Reload; plain http redirects to the same HTTPS error. The host is UP (completes a TLS handshake, serves a certificate this browser does not trust — Russian domestic-CA pattern). Main site rusarchives.ru separately ERR_TIMED_OUT. Whether the 2002 GANO guide is listed / what the portal now covers / the Sibrevkom fond entry could NOT be verified; the 2020 note (16 recent guides, 5 federal archives) neither confirmed nor updated. Unblock: a browser/machine trusting the domestic CA, or the portal obtaining a publicly trusted certificate.",
    "L274-6": "\nUPDATE (mop-279 parent): the East View on-demand CDSP page (browse/udb/350) was NOT read in the live browser this run — it is a NEW live-browser leg for mop-280: read its 'Issue count by year' table for 1957; a single-issue purchase may be possible (parent decision). Source registered: src_eastview_ondemand_cdsp.",
    "L274-7": "\nUPDATE (mop-279 parent, 2026-11-17 19:16-19:33 UTC): lib.permkrai.ru/node/1377 ERR_TIMED_OUT on 5 attempts (direct, from the library's own link, after a 60-second wait, HTTP gave ERR_CONNECTION_RESET); homepage also timed out. Address verified via the official Gorky Library link. Gorky Library's own page states its Zvezda electronic collection covers 1941-1945 ONLY (1,400 issues, complete annual sets). Search-indexed pages show Zvezda 1921/22/24/39/44/45/46, no 1957 (Yandex 'Missing: 1957'). DuckDuckGo/Yandex searches for the exact article title + district names found no indexed copy; the Wikipedia-quoted passage is NOT repeated as verified. NEW LEAD: NEB catalog lists a 1957 Zvezda run — rusneb.ru/catalog/000199_000009_014960259, 'Zvezda: общественно-политическая газета Пермского края 1957, № 1 (янв.)-105, 107-305 (дек.)', with RSL record search.rsl.ru/ru/record/01004503918; both DNS-dead from this browser, so viewability/access and 1 Mar 1957 inclusion unconfirmed. Next step: retry lib.permkrai.ru from a responding network, or consult the NEB/RSL 1957 record in person / from a resolving network. Perm Gorky Library's new Regional Centre for Conservation and Restoration (opening Nov 2026) remains a possible future scan-request contact.",
}

NEW_DO_NOT_RETRY_PARENT = [
    "NEW (mop-279 parent): transport re-probe 2026-11-17 19:16-19:21 UTC — 0 of 9 hosts loaded, each tried once: poisk.ngonb.ru ERR_CONNECTION_RESET (was DNS failure in mop-278); search.rsl.ru DNS failure; primo.nlr.ru ERR_CONNECTION_RESET (was ERR_TIMED_OUT in mop-278); lib.tsu.ru DNS failure; astro.uni-altai.ru DNS failure; archive.nso.ru DNS failure; irbis.akunb.altlib.ru:81 ERR_CONNECTION_REFUSED; altarchives.ru DNS failure; cat.gpntb.ru ERR_TIMED_OUT. Retry only when a host loads.",
    "NEW (mop-279 parent): Krasny Altay 1924 direct-path attempts 2026-11-17 19:16-19:30 UTC — elib.altlib.ru/pm/pm000040/1924094.pdf ...1924099.pdf all 404 'Material not found'; the elib catalogue's real links double the segment (pm/pm000040/pm0000401924094.pdf) on the :81 server, which refused all connections; corrected filename on port 443 for No. 94 gives 404 'Category not found'. IRBIS64+ records K122/1924/94-99 all carry 'File not found or the gateway does not have full access to it' — files missing server-side. Do not re-try these paths; the next step is another holding library.",
    "NEW (mop-279 parent): guides.rusarchives.ru live-browser probe 2026-11-17 19:16-19:33 UTC — NET::ERR_CERT_AUTHORITY_INVALID on every attempt, no Proceed link; plain http redirects to the same error; rusarchives.ru ERR_TIMED_OUT. Host is up but serves a domestic-CA certificate. Retry only from a machine trusting that CA or after the portal gets a publicly trusted certificate.",
    "NEW (mop-279 parent): image.nlb.by live-browser probe 2026-11-17 19:16-19:33 UTC — https still ERR_CONNECTION_RESET (x2), but http://image.nlb.by/ loads (text OPAC, not card images). Searches executed: 'Poyasnoe vremya' ±1925 filter 0 records; 'Shokalsky' 1925 filter 0; 'Shokalsky' unfiltered 12 records, none 1925/none titled 'Poyasnoe vremya'; 'poyasnoe' 3 biology dissertations. Shokalsky 1925 booklet ABSENT from the Belarus union catalogue — do not re-search these spellings there.",
    "NEW (mop-279 parent): lib.permkrai.ru live-browser probe 2026-11-17 19:16-19:33 UTC — node/1377 ERR_TIMED_OUT x5 (incl. HTTP -> ERR_CONNECTION_RESET), homepage also timed out. Gorky Library's own page states its Zvezda electronic collection covers 1941-1945 only. NEB 1957 Zvezda run pinned instead: rusneb.ru/catalog/000199_000009_014960259 (Nos. 1-105, 107-305), RSL record search.rsl.ru/ru/record/01004503918 — both DNS-dead here; do not re-probe the same lib.permkrai.ru URLs until the host responds.",
]

CHANGELOG_ENTRY = """## [0.320.0] - 2026-11-17

Mop-up-279 (Rubtsovsk/Siberia open legs) via coordinator + 3 text-tier passes + 4 parent live-browser sessions, all primary/PD/facts-only. 832 cities (+0), 2143 sources (+4), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — WIKIPEDIA HUNT FULLY EXHAUSTED; GUDOK DATES RESOLVED; NLB CATALOGUE NEGATIVE; ZVEZDA NEB LEAD: (1) L278-1 CLOSED: ja.wikipedia 'ロシア時間' read in full (303 lines, 7 refs all 2010-2020, no 1956/decision/Nepriyatel/Orion mention) — the Wikipedia multilingual hunt for the Nepriyatel blog URL is now fully exhausted across every edition with a 'Time in Russia' article; fr remains the only edition citing the 1956 decision, and it cites Orion, not Nepriyatel. (2) Gudok run-date discrepancy RESOLVED: BSB announcement read firsthand — first surviving issue 27 Jan 1918 (no. 2-3), last 28 Dec 2018 (no. 236); Illinois 1918 right on the start, Harvard 1920 reflects the archive coverage window (echoes Foster's 1925 'founded in 1920' claim); the paper continues to the present. (3) L274-6 ADVANCED: archive.org DOES host CDSP but only 1949-1952 (36 items, newest 1952-08-09) — a free readable route five years short of No. 7; East View on-demand lists the Current Digest (udb/350) — new live-browser leg to read its 1957 issue-count table; ProQuest/Readex/CIA/Open Library all negative. (4) L273-3 ADVANCED: alib.ru BS-Khobbit lists the exact 1962 Astronomical Calendar 5th ed. (772 pp., 340 rub) — parent-decision purchase for App. III pp. 752-753; HathiTrust/NDL/WorldCat/CiNii/Google Books all negative; NAOJ + UT remain the ILL targets. (5) L270-6 PREMISE CORRECTION: the tilda.ws regional-archives index (updated 09.11.2026) states most GAAK opisi ARE online as a searchable database + PDF — contradicting the standing 'no opisi are online' premise; new live-browser leg at archiv.ab.ru opisi section; altarchives.ru deep link pinned (funds/438409459). (6) L271-9: alib.ru BS-RadaVam lists the 1967 GAAK guide (920 rub) — parent-decision purchase; pagination discrepancy 286 pp. (r-696/GIN RAS) vs 352 pp. (alib.ru) unresolved. (7) PARENT LIVE BROWSER: transport re-probe 0/9 hosts (NGONB + Primo now RESET, failure modes changed); Krasny Altay 1924 Nos. 94-99 — files missing on AKUNB's own systems (IRBIS records carry 'file not found', :81 still refused; real links double the pm000040 segment); issue dates confirmed 24 Apr-3 May 1924; next step another holding library. Rosarkhiv guides portal up but cert-untrusted (ERR_CERT_AUTHORITY_INVALID, no Proceed link) — unblock needs a domestic-CA-trusting machine. NLB catalogue reachable over plain HTTP — it is a TEXT OPAC, not a card-image catalogue, and Shokalsky's 1925 'Poyasnoe vremya' is ABSENT (0 hits) — NLB leg of L272-7 closed negative. Zvezda (Perm) 1 Mar 1957 NOT read — lib.permkrai.ru timed out x5; Gorky Library's own stated digitisation scope is 1941-1945 only; NEW lead: NEB catalog lists a 1957 Zvezda run (000199_000009_014960259, Nos. 1-105, 107-305) with an RSL record — both DNS-dead here. Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still unencodable — no district-level witness. 26 open legs carried to mop-280. Findings: hidden_files/mop279-A/B/C-findings.json, mop279-summary.json, mop279-parent-addendum.json; encoder: tools/mop279_encode.py.

"""


def main():
    cities_before = json.load(open(CITIES))
    n_cities_before = len([k for k in cities_before if k != "_note"])
    reg = json.load(open(REG))
    n_reg_before = len(reg)
    for key, entry in NEW_SOURCES.items():
        assert key not in reg, f"collision: {key}"
        reg[key] = entry
    assert "src_nlb_image_catalog" in reg, "src_nlb_image_catalog missing"
    assert "UPDATE (mop-279 parent" not in reg["src_nlb_image_catalog"].get("note", "")
    reg["src_nlb_image_catalog"]["note"] = (
        reg["src_nlb_image_catalog"].get("note", "") + NLB_NOTE_UPDATE
    )
    json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
    print(f"registry: {n_reg_before} -> {len(reg)} sources (+{len(NEW_SOURCES)}), 1 note amended")

    s = json.load(open(SUMMARY))
    s["post_reconciliation"] = POST_RECONCILIATION
    kept = []
    for leg in s["open_legs_mop280"]:
        lid = leg["leg"]
        if lid in LEG_UPDATES:
            leg["task"] = leg["task"] + LEG_UPDATES[lid]
        kept.append(leg)
    assert len(kept) == 26, f"expected 26 open legs, got {len(kept)}"
    assert "L278-1" not in [l["leg"] for l in kept]
    n_dnr_before = len(s["do_not_retry"])
    s["do_not_retry"].extend(NEW_DO_NOT_RETRY_PARENT)
    json.dump(s, open(SUMMARY, "w"), indent=1, ensure_ascii=False)
    print(f"summary: open legs {len(kept)}; do_not_retry {n_dnr_before} -> {len(s['do_not_retry'])}")

    cities_after = json.load(open(CITIES))
    n_cities_after = len([k for k in cities_after if k != "_note"])
    assert n_cities_after == n_cities_before == 832, (
        n_cities_before, n_cities_after)
    print(f"cities.json untouched: {n_cities_after} cities (excl. _note), 0 rows")

    # Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
    sys.path.insert(0, os.path.join(DB, "tools"))
    import compile_tzdata
    compile_tzdata.regenerate_attributions(DB)
    print("ATTRIBUTIONS.md regenerated")

    # Prepend CHANGELOG entry (newest first).
    with open(os.path.join(DB, "CHANGELOG.md"), encoding="utf-8") as f:
        old = f.read()
    assert old.startswith("## [0.319.0]"), old[:40]
    with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
        f.write(CHANGELOG_ENTRY + old)
    print("CHANGELOG 0.320.0 prepended")


if __name__ == "__main__":
    main()
