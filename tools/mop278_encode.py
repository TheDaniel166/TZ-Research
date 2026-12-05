#!/usr/bin/env python3
"""mop-up-278 encoder (parent).

- Registers 7 new sources in sources/registry.json (all lead-only /
  firsthand catalogue/service-page reads; 0 city rows this run — cities.json
  untouched).
- Amends hidden_files/mop278-summary.json with post_reconciliation
  (parent live-browser results, registry additions, do_not_retry
  accounting incl. a 3-entry carry fix from mop-277), leg-text updates to
  the open_legs_mop279 entries, and 10 further parent do_not_retry entries.
- Regenerates ATTRIBUTIONS.md; prepends CHANGELOG 0.319.0.
- Does NOT touch research_progress.json (parent handles the lock) and
  does NOT touch cities.json (0 rows).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "..")
REG = os.path.join(DB, "sources", "registry.json")
SUMMARY = os.path.join(DB, "..", "hidden_files", "mop278-summary.json")
CITIES = os.path.join(DB, "data", "cities.json")

NEW_SOURCES = {
    "src_bse_scilib_shokalsky": {
        "title": "Great Soviet Encyclopedia, 3rd ed., vol. 29 — 'Shokalsky Yuliy Mikhaylovich' entry, via bse.sci-lib.com (article124294.html)",
        "url": "https://bse.sci-lib.com/article124294.html",
        "license": "BSE 3rd ed. text under copyright in Russia; facts extracted only, paraphrase, no text ingested; mirror provenance not verified",
        "attribution": "Great Soviet Encyclopedia (3rd ed.), via bse.sci-lib.com",
        "note": "LEAD ONLY — entry read FIRSTHAND in full (mop-up-278 Pass A, text tier, L269-7/L271-6): NEGATIVE for the commission question — no mention anywhere of the 1919 time commission, the 1919 decree, time zones, or decree time. Third full authoritative-bio negative (BRE mop-269, DSB mop-277, BSE now); the vol. 29 entry-text question is CLOSED. The entry's literature list confirms Andreeva 1956 exists in a 2nd edition. bse.sci-lib.com is a freely readable full-text mirror of the BSE 3rd edition (articleNNNNNN.html URLs, alphabetical path index) — the working route for any future BSE 3rd-ed. entry check; vols 11-30 remain under copyright in Russia, paraphrase-only recording still applies. No data ingested.",
        "id": "src_bse_scilib_shokalsky",
    },
    "src_pantoproject_gaak_2022": {
        "title": "GAAK collection 'Maralovodstvo na Altae 1917-1997' (2022, Barnaul) — full-text PDF via pantoproject.ru",
        "url": "https://pantoproject.ru/museum/knigi/maralovodstvo_1917-1997.pdf",
        "license": "Public domain (official archival publication)",
        "attribution": "State Archive of Altai Krai (GAAK)",
        "note": "Read FIRSTHAND in full (mop-up-278 Pass C, text tier, 30,809 lines) for L270-6: exactly two 'R-10' matches (fond list + Op. 1 D. 617, Doc. No. 10, 20 July 1920 Order No. 48) — the THIRD published GAAK f. R-10 Op. 1 delo citation (D.194, D.298, D.617); 'poyasnoe' zero hits. Confirmed Op. 1 range now 194, 298, 617 — Op. 1 holds 1920 material and runs to 600+ dela, but D.617 is not the 1924 resolution. No data ingested.",
        "id": "src_pantoproject_gaak_2022",
    },
    "src_hokudai_src_user_guidance": {
        "title": "Hokkaido University Library — Slavic-Eurasian Research Center Library user guidance (EN)",
        "url": "https://www.lib.hokudai.ac.jp/en/slv/user-guidance/",
        "license": "library service page; facts extracted only",
        "attribution": "Hokkaido University Library",
        "note": "LEAD ONLY — read firsthand (mop-up-278 parent live browser, L276-1): anyone may visit the SRC Library in person Mon-Fri 9:00-17:00; reference books, periodicals, newspapers and microform materials cannot be checked out; borrowing limited to Hokkaido staff, students and graduates; microform must be located via the special card catalog at the SRC Library. SRC Library contact: slv@lib.hokudai.ac.jp; Kita 9, Nishi 7, Kita-ku, Sapporo 060-0809; Tel 011-706-3310; Fax 011-706-4952. No data ingested.",
        "id": "src_hokudai_src_user_guidance",
    },
    "src_hokudai_visitors_ill": {
        "title": "Hokkaido University Library — Interlibrary Loan for visitors from outside Japan (EN)",
        "url": "https://www.lib.hokudai.ac.jp/en/services/visitors/ill/",
        "license": "library service page; facts extracted only",
        "attribution": "Hokkaido University Library",
        "note": "LEAD ONLY — read firsthand (mop-up-278 parent live browser, L276-1): remote requests must go through the researcher's own university or public library — direct requests from individuals are NOT accepted. Outside-Japan route (requesting library emails sogo@lib.hokudai.ac.jp; Interlibrary Loan, Kita-8 Nishi-5, Kita-ku, Sapporo 060-0808; Tel 011-706-4095, weekdays 8:30-17:00) is accepted only when ALL conditions are met, including that the material was published in Japan AND Hokkaido University is the only holding institution in Japan (exceptions if other Japanese holders declined, or if Hokkaido published it), max 10 requests per library per fiscal year (Apr 1-Mar 31). Sovetskaya Sibir was published in the USSR, not Japan, so on the published wording it does NOT meet that condition — the next step is to ask the SRC Library directly (slv@lib.hokudai.ac.jp) whether an exception or a direct SRC copy service applies to this foreign-published microfilm newspaper, citing reel 1957(1-151), barcode 1370601413. Photocopies sent by airmail only; charges/payment for outside-Japan requests 'contact us via e-mail for details'. PRICE CORRECTION: the '1,500-7,000 JPY per document, 1-2 months' figure pinned in mop-277 Pass B is for HU members requesting a photocopy FROM a foreign library, NOT a price for outsiders requesting material FROM Hokkaido — do not cite it as the inward price. No data ingested.",
        "id": "src_hokudai_visitors_ill",
    },
    "src_eastview_gudok_ondemand": {
        "title": "East View on-demand — 'Gudok (PDF, page-based)', Gudok Digital Archive (DA-GUDO), publication 86347, 'Issue count by year' table",
        "url": "https://on-demand.eastview.com/browse/publication/86347/udb/3231/",
        "license": "product page; facts extracted only",
        "attribution": "East View Information Services",
        "note": "LEAD ONLY — read firsthand (mop-up-278 parent live browser, L274-3): public 'Issue count by year' table gives 1957: 305 issues (1956: 304; 1958: 306), in line with the ~300 expected, so the count alone does NOT flag missing issues including 2 Mar 1957; overall range 1918-2025; latest issue shown No. 196, 30 Dec 2025. The 2 Mar 1957 issue's presence is still unconfirmed (count is necessary, not sufficient). NOTE: the dlib.eastview.com/browse/publication/86347/udb/3231 path redirects to a login page — the on-demand host is the public route. No data ingested.",
        "id": "src_eastview_gudok_ondemand",
    },
    "src_ndlsearch_dolgov": {
        "title": "National Diet Library Search — title/author/year searches for Dolgov 1956 'Poyasnoe vremya i novye granitsy chasovykh poyasov' (0 results)",
        "url": "https://ndlsearch.ndl.go.jp/",
        "license": "catalog search result; facts extracted only",
        "attribution": "National Diet Library",
        "note": "SEARCH-GRADE NEGATIVE — executed firsthand (mop-up-278 parent live browser, L274-4): keyword search for the full Russian title, then a detailed title-field search (title 'Поясное время и новые границы часовых поясов', author 'Долгов', publication year 1956-1956), then a looser title-only search for 'Поясное время' — ALL returned 0 results ('該当する資料はありませんでした'). No NDL Search record exists for Dolgov P.N.'s 1956 book; the NDL leg for L274-4 is CLOSED negative (web UI, not SRU — the text-tier SRU title query had timed out once, inconclusive). The Dolgov print/ILL legs (National Library of Armenia book; Hamburg/Gottingen/FU Berlin map edition) remain. No data ingested.",
        "id": "src_ndlsearch_dolgov",
    },
    "src_nlb_image_catalog": {
        "title": "National Library of Belarus — Image-Catalog (card-image catalogue, General alphabetical catalog + Classified catalog of cartographic materials, 1700-2006), image.nlb.by",
        "url": "https://image.nlb.by/",
        "license": "catalog record; facts extracted only",
        "attribution": "National Library of Belarus",
        "note": "LEAD ONLY — entry point pinned from the NLB databases page (mop-up-278 Pass B, text tier, read firsthand); the 1925 Shokalsky booklet falls inside the 1700-2006 window. BOTH tiers failed to load the host in mop-278 (text tier: unresolvable public URL, one attempt; live browser: ERR_CONNECTION_RESET x2) — no card-image search for Shokalsky's 1925 'Poyasnoe vremya' was possible. Retry only when the host loads. No data ingested.",
        "id": "src_nlb_image_catalog",
    },
}

POST_RECONCILIATION = {
    "note": "Parent reconciliation (2026-11-17 ~17:00 UTC): the coordinator's summary already folds in all three text-tier passes; this post-reconciliation folds in the four parent live-browser tasks (transport re-probe, GANO e-catalogue, Hokkaido/Jisc, NLB-Gudok-NDL) — nothing was pending at reconciliation. City count on disk is 832 (excluding the '_note' key) — the coordinator's '833 cities' counts the _note key, as in mop-273/275/276/277; disk is authoritative.",
    "parent_live_browser_folded": [
        "Transport re-probe (browser-task:20d09d2c-4ea0-5dfc-b583-5cb6e92b9f33, 16:16-16:24 UTC): 0 of 9 hosts loaded, each tried once, no retries — poisk.ngonb.ru DNS failure; search.rsl.ru DNS failure; primo.nlr.ru TIMEOUT (ERR_TIMED_OUT; DNS resolved, connection never completed — failure mode changed from DNS failure in mop-276/277); lib.tsu.ru DNS failure; astro.uni-altai.ru DNS failure; archive.nso.ru DNS failure; irbis.akunb.altlib.ru:81 CONNECTION REFUSED (DNS resolved, port 81 refused); altarchives.ru DNS failure; cat.gpntb.ru TIMEOUT (ERR_TIMED_OUT — failure mode changed from ERR_CONNECTION_RESET in mop-277). GPNTB Aprelev title search NOT performed (condition unmet — catalogue did not load); GPNTB remains the only unsearched catalogue for L272-2.",
        "GANO e-catalogue (browser-task:866ba597-e0c9-5d5e-a7fc-554a69049912, 16:16 UTC): e-archive.nso.ru does NOT load in the live browser — DNS_PROBE_STARTED / name_not_resolved on two attempts (initial load + one reload). FIRST live-browser probe of this host (mop-277 text-tier probe was DNS-dead); the host is now DNS-dead in BOTH tiers. L272-6 searches impossible: F. R-1 Sibrevkom 22 Apr 1924 resolution number NOT found; F. R-1133 gubispolkom No. 51 existence/title/opis NOT confirmed. No substitute host used. Retry only when the host resolves.",
        "Hokkaido + Jisc (browser-task:23a7b018-51ce-55ed-9809-52774cfe9447, 16:16-16:58 UTC): (A) Hokkaido COMPLETED — East View reel re-verified in the OPAC (bibid 3000055252, 1957(1-151) barcode 1370601413, non-circulating); SRC procedure pinned (see src_hokudai_src_user_guidance / src_hokudai_visitors_ill). PRICE CORRECTION: the '1,500-7,000 JPY/doc, 1-2 months' figure from mop-277 Pass B is the HU-members-OUTWARD price, not the inward price — the mop-277 procedure pin is corrected here. Outside-Japan ILL requires the material to have been published in Japan and HU to be the only Japanese holder — Sovetskaya Sibir fails the published-in-Japan condition on the wording; next step is a direct SRC enquiry (slv@lib.hokudai.ac.jp) citing the reel/barcode. (B) Jisc Library Hub Discover BLOCKED — Cloudflare Turnstile verify-then-reset loop (9 Ray IDs, 3 challenge attempts across search URL and home page, one environment replacement used, second refused as budget-spent); no holdings obtained for Bakulin-Blinov 1968 or Dolgov 1956, and no appendix information — NOT evidence of absence. Retry needs a fresh network route. No login/payment.",
        "NLB / Gudok / NDL (browser-task:6570e89f-2a63-5d35-8b48-8b66fc4d9860, 16:34-16:45 UTC): (1) L272-7 image.nlb.by NOT LOADED — ERR_CONNECTION_RESET x2; no Shokalsky card-image search possible. (2) L274-3 Gudok FOUND — East View on-demand page, 1957 issue count 305 (1956: 304; 1958: 306), in line with ~300, so no missing-issue flag; range 1918-2025; dlib.eastview.com path redirects to login, on-demand host is the public route. (3) L274-4 NDL Search EXECUTED, NO RECORD — full-title keyword + detailed title/author/year (1956) + looser 'Poyasnoe vremya' title searches all 0 results; NDL leg CLOSED negative.",
    ],
    "sources_registered": list(NEW_SOURCES.keys()),
    "do_not_retry_accounting": "Coordinator's list: a 'CARRIED FORWARD: 230 entries' marker + 35 new pass entries = 36 in-file. This encoder appends 10 parent entries (7 new this run + 3 mop-277 parent entries that the coordinator's 230-base did NOT cover: GPNTB live-browser unreachable; Hokkaido OPAC Latin-title 0 hits; HU ILL members-only — those live only in mop277-summary.json's own list, so the coordinator's 230 base undercounts the true running total by 3; appending them here closes the gap). Running total by the coordinator's base: 230 + 35 + 10 = 275. NOTE: mop-277's post_reconciliation claimed 'Running total 238', which matches neither 230 nor 233 (195+35+3) — an arithmetic slip in mop-277, superseded by this accounting.",
    "city_count_note": "832 cities on disk (excluding '_note'); registry 2132 -> 2139 (+7); 0 rows; validate 13/13; 0 merged-chain breaks.",
}

LEG_UPDATES = {
    "L272-1": "\nUPDATE (mop-278 parent, 2026-11-17 16:16-16:24 UTC): transport re-probe — irbis.akunb.altlib.ru:81 still ERR_CONNECTION_REFUSED (DNS resolved, port 81 refused). The three unread Altaiskaya pravda pages (No. 59 pp. 1+3, No. 71 p. 2) stay unread. Remaining routes: the :81 PDF return, or a scan request.",
    "L272-2": "\nUPDATE (mop-278 parent, 2026-11-17 16:16-16:24 UTC): transport re-probe — cat.gpntb.ru ERR_TIMED_OUT (failure mode changed from ERR_CONNECTION_RESET in mop-277). GPNTB Aprelev title search NOT performed (catalogue did not load); GPNTB remains the only unsearched catalogue for the proceedings. NARROWED to print/reading-room only; RSL/NLR Primo/TSU live legs transport-blocked (see L272-4).",
    "L272-3": "\nUPDATE (mop-278 parent, 2026-11-17 16:16-16:24 UTC): transport re-probe — poisk.ngonb.ru still DNS-fails (name_not_resolved, one attempt). 0 Sovetskaya Sibir issues read. Retry only when the host resolves/connects. The Hokkaido microfilm leg (L276-1) remains the concrete alternative for the Feb-Mar 1957 Sovetskaya Sibir reform item.",
    "L272-4": "\nUPDATE (mop-278 parent, 2026-11-17 16:16-16:24 UTC): re-probe — search.rsl.ru DNS failure; primo.nlr.ru TIMEOUT (ERR_TIMED_OUT; DNS resolved, connection never completed — failure mode changed from DNS failure in mop-276/277); lib.tsu.ru DNS failure. No Dolgov 1956 title search possible anywhere. Transport block unchanged; retry only when the hosts resolve/connect. (NDL Search leg is now separate — see L274-4, CLOSED negative.)",
    "L272-5": "\nUPDATE (mop-278 parent, 2026-11-17 16:16-16:24 UTC): transport re-probe — altarchives.ru DNS failure again (name_not_resolved). The op.4/delo premise stays in doubt (notarc.org mirror: opis 4 is a 1958-only inventory); reconcile the opis discrepancy first (retry altarchives.ru when it resolves, or obtain the opis 4 inventory by another route), then locate Feb-Mar 1957 decision dela.",
    "L272-6": "\nUPDATE (mop-278 parent, 2026-11-17 16:16 UTC): e-archive.nso.ru does NOT load in the live browser — DNS_PROBE_STARTED / name_not_resolved on two attempts. FIRST live-browser probe of this host (mop-277 text-tier probe was DNS-dead); the host is now DNS-dead in BOTH tiers. F. R-1 Sibrevkom 22 Apr 1924 resolution number NOT found; F. R-1133 gubispolkom No. 51 existence/title/opis NOT confirmed. Retry only when the host resolves.\nUPDATE (mop-278 Pass A, 2026-11-17): 1959 Sibrevkom document collection — no holding established (WorldCat text-tier JS shell = capability failure; CiNii OpenSearch failed once, HTTP 202, not retried; alib.ru no copy). NEW lead: Kondakova 'Otkrytyy arkhiv — 2' (ROSSPEN, 2005) as a locator for the collection's catalogue entry; bsk.nios.ru Sibrevkom page untested.",
    "L272-7": "\nUPDATE (mop-278 Pass B, 2026-11-17): NLB Image-Catalog entry point PINNED — https://image.nlb.by/ (from the NLB databases page, read firsthand); General alphabetical catalog + Classified catalog of cartographic materials, 1700-2006; the 1925 booklet falls inside the window. Host unresolvable in the text tier (one attempt).\nUPDATE (mop-278 parent, 2026-11-17 16:34-16:45 UTC): image.nlb.by NOT LOADED in the live browser either — ERR_CONNECTION_RESET on two attempts; no Shokalsky 1925 'Poyasnoe vremya' card-image search possible. Retry only when the host loads. Source registered: src_nlb_image_catalog.",
    "L272-10": "\nUPDATE (mop-278 Pass B, 2026-11-17): LoC catalogue web UI HTTP 403 (one attempt); BnF catalogue domain policy-blocked (one attempt). LoC copy QB221 .B35 LANDOVR stands as the top ILL target, NOT re-verified.\nUPDATE (mop-278 parent, 2026-11-17 16:16-16:58 UTC): Jisc Library Hub Discover BLOCKED by Cloudflare Turnstile — verify-then-reset loop (9 Ray IDs, 3 challenge attempts across the search URL and home page, one environment replacement used, second refused as budget-spent). No UK/Irish holdings obtained for Bakulin-Blinov 1968 or Dolgov 1956, no appendix information — NOT evidence of absence. Retry needs a fresh network route.",
    "L273-3": "\nUPDATE (mop-278 Pass B, 2026-11-17): UT OPAC link for BA72666661 tried once — HTTP 403 (canonical openurl form; exact verbatim link not copied from the CiNii record, so this is a block on that form, not proof no UT record exists). App. III at pp. 752-753 still unconfirmed. East View CDSP product page read firsthand: full run 1949-2025, full text + image, but no Vol. IX nos. 4-5 issue-level detail.",
    "L267-1": "\nUPDATE (mop-278 parent, 2026-11-17 16:16-16:24 UTC): transport re-probe — irbis.akunb.altlib.ru:81 still ERR_CONNECTION_REFUSED. Retry ONLY when irbis.akunb.altlib.ru:81 returns to service.",
    "L269-4": "\nUPDATE (mop-278 parent, 2026-11-17 16:16-16:24 UTC): transport re-probe — astro.uni-altai.ru still DNS failure. Retry only when it resolves again. Its Wayback capture is HTTP 403 — do not repeat.",
    "L269-8": "\nUPDATE (mop-278 parent, 2026-11-17 16:16-16:24 UTC): transport re-probe — archive.nso.ru still DNS failure. Retry only from a resolving network. GANO e-catalogue host e-archive.nso.ru is a DISTINCT host — see L272-6 (also DNS-dead, both tiers).",
    "L270-6": "\nUPDATE (mop-278 Pass C, 2026-11-17): third published GAAK f. R-10 Op. 1 delo citation — D.617 (20 July 1920 Order No. 48) in the 2022 GAAK collection on pantoproject.ru, read in full (30,809 lines; 'poyasnoe' zero hits). Confirmed Op. 1 range now 194, 298, 617 — Op. 1 holds 1920 material and runs to 600+ dela, but D.617 is not the 1924 resolution. 2018 expanded edition (806 pp., ISBN 9785985504552, CiNii BC1002776X) read at catalogue grade — no contents note, no holding, no digitised copy, no bookseller listing; print/ILL only. Source registered: src_pantoproject_gaak_2022.",
    "L271-9": "\nUPDATE (mop-278 Pass C, 2026-11-17): KU ArchivesSpace record 261079 read firsthand — bracketed English title + repository/contact only (ksrlref@ku.edu). No Russian title, pagination, imprint, or contents. The enquiry should FIRST ask whether it is an archive guide or a general regional guidebook — that decides whether it serves the R834 opisi leg at all. Lead grade: ticfia was managed by KU Libraries, plausibly explaining the holding.",
    "L274-3": "\nUPDATE (mop-278 Pass C, 2026-11-17): East View on-demand Gudok page found (publication/86347/udb/3231) — its 'Issue count by year' table is public and crawler-visible but not readable in the text tier. DBIS Gudok entry read firsthand (description + FID Nationallizenz only). Illinois gives Gudok 1918-2019 vs Harvard 1920-2018 — one-year end-date discrepancy, unresolved. No missing-issues list published anywhere; no bypass attempted.\nUPDATE (mop-278 parent, 2026-11-17 16:34-16:45 UTC): on-demand page read firsthand — 1957 issue count is 305 (1956: 304; 1958: 306), in line with the ~300 expected, so the count alone does NOT flag missing issues including 2 Mar 1957; overall range 1918-2025. The 2 Mar 1957 issue's presence is still unconfirmed (count is necessary, not sufficient). NOTE: the dlib.eastview.com path redirects to a login page — the on-demand host is the public route. Source registered: src_eastview_gudok_ondemand.",
    "L274-4": "\nUPDATE (mop-278 parent, 2026-11-17 16:34-16:45 UTC): NDL Search web UI EXECUTED, NO RECORD — keyword search for the full Dolgov 1956 title, detailed title/author/year (1956) search, and looser 'Poyasnoe vremya' title search all returned 0 results. No NDL Search record for Dolgov 1956. NDL leg CLOSED negative (web UI, not SRU). The Dolgov print/ILL legs (National Library of Armenia book; Hamburg/Gottingen/FU Berlin map edition) remain. Source registered: src_ndlsearch_dolgov.",
    "L274-6": "\nUPDATE (mop-278 Pass B, 2026-11-17): Google Books 2cGaHc_0NhUC opened once — metadata only (Vol. 9, AAASS 1957, Ohio State original, digitised 6 May 2022), no preview in the text tier. East View CDSP product page read firsthand: full run 1949-2025, full text + image, PDF article-based; no Vol. IX nos. 4-5 issue-level detail. Readable-copy part still open (print/ILL/East View subscription).",
    "L274-7": "\nUPDATE (mop-278 Pass C, 2026-11-17): lib.permkrai.ru/node/1377 failed in the text tier a SECOND time (not repeated per runtime instruction); site-scoped search for a Zvezda entry returned nothing; perm-book.ru periodika page also failed to open. Print leg stands. Incidental: Perm Gorky Library's new Regional Centre for Conservation and Restoration (opening Nov 2026) is a possible future scan-request contact.",
    "L276-1": "\nUPDATE (mop-278 parent, 2026-11-17 16:16-16:58 UTC): Hokkaido OPAC re-verified firsthand — East View ed. CONFIRMED (bibid 3000055252, Slavic Research Center Film Room): 1957(1-151), material no. 1370601413, comment '1 Jan.-30 June' covers Feb-Mar 1957; 1957(152-303) also held; both non-circulating. SRC procedure pinned: reading room open to anyone Mon-Fri 9-17; microform reading-room only via special card catalog; remote requests only via the researcher's own library (no direct individual requests); ILL contact sogo@lib.hokudai.ac.jp, 011-706-4095. PRICE CORRECTION: the '1,500-7,000 JPY/doc, 1-2 months' figure pinned in mop-277 Pass B is for HU members requesting a photocopy FROM a foreign library, NOT a price for outsiders requesting material FROM Hokkaido — do not cite it as the inward price. Outside-Japan ILL is accepted only when ALL conditions are met, including material published in Japan AND HU the only holding institution in Japan (max 10 requests/library/fiscal year) — Sovetskaya Sibir was published in the USSR, so on the published wording it does NOT meet that condition. NEXT STEP: ask the SRC Library directly (slv@lib.hokudai.ac.jp; Kita 9, Nishi 7, Kita-ku, Sapporo 060-0809; Tel 011-706-3310) whether an exception or a direct SRC copy service applies to this foreign-published microfilm newspaper, citing reel 1957(1-151), barcode 1370601413. Sources registered: src_hokudai_src_user_guidance, src_hokudai_visitors_ill.",
}

NEW_DO_NOT_RETRY_PARENT = [
    "NEW (mop-278 parent): cat.gpntb.ru live-browser probe 2026-11-17 16:16-16:24 UTC — ERR_TIMED_OUT (failure mode changed from ERR_CONNECTION_RESET in mop-277). Retry only when it loads.",
    "NEW (mop-278 parent): primo.nlr.ru live-browser probe 2026-11-17 16:16-16:24 UTC — ERR_TIMED_OUT (DNS resolved, connection never completed; failure mode changed from DNS failure in mop-276/277). Retry only when it loads.",
    "NEW (mop-278 parent): e-archive.nso.ru live-browser probe 2026-11-17 16:16 UTC — DNS name_not_resolved, two attempts (initial load + one reload). DNS-dead in both tiers now. Retry only when it resolves.",
    "NEW (mop-278 parent): image.nlb.by live-browser probe 2026-11-17 16:34-16:45 UTC — ERR_CONNECTION_RESET x2. Retry only when it loads.",
    "NEW (mop-278 parent): NDL Search web UI Dolgov 1956 searches 2026-11-17 — full-title keyword + detailed title/author/year (1956) + looser 'Poyasnoe vremya' title searches, all 0 results. NDL leg CLOSED negative; do not re-run the same title searches.",
    "NEW (mop-278 parent): East View Gudok on-demand publication/86347/udb/3231 — 1957 issue count 305 read firsthand 2026-11-17; do not re-read for the count. dlib.eastview.com direct path redirects to login — use on-demand.eastview.com.",
    "NEW (mop-278 parent): Jisc Library Hub Discover (discover.libraryhub.jisc.ac.uk) Cloudflare Turnstile 2026-11-17 16:16-16:58 UTC — verify-then-reset loop, 9 Ray IDs (a5c00a8d7e35d2e5, a5c01f5df9bfb4c0, a5c02293a5b9ce80c, a5c03562fb2055bd, a5c03b597b7755bd, a5c03ce5f85755bd, a5c03e6d0bb755bd, a5c040f3c83a55bd, a5c0438b1e8955bd), 3 challenge attempts, one environment replacement used, second refused as budget-spent. No holdings obtained; NOT evidence of absence. Retry only from a fresh network route.",
    "NEW (mop-277 parent, carried into mop-278 to close the accounting gap): GPNTB e-catalogue cat.gpntb.ru UNREACHABLE from the live browser (2026-11-17 13:15-13:29 UTC) — timed out twice (ERR_TIMED_OUT); plain-HTTP attempt ended ERR_CONNECTION_RESET. No Aprelev search could be run there. Retry only from a resolving network; do not re-burn the same attempts.",
    "NEW (mop-277 parent, carried into mop-278 to close the accounting gap): Hokkaido OPAC Latin-title search for 'Sovetskaya Sibir' returns ZERO hits — the Cyrillic title 'Советская Сибирь' is required (50 hits). Do not re-run Latin-title OPAC searches for this newspaper.",
    "NEW (mop-277 parent, carried into mop-278 to close the accounting gap): Hokkaido University Library document delivery (文献取寄) is HU-members only — the Library Web Service login page gates copy/ILL requests. No scan-on-request procedure is visible without login and no login was attempted. Do not re-probe the login page; the non-HU route is own-library ILL or direct Slavic Research Center contact.",
]

CHANGELOG_ENTRY = """## [0.319.0] - 2026-11-17

Mop-up-278 (Rubtsovsk/Siberia open legs) via coordinator + 3 text-tier passes + 4 parent live-browser sessions, all primary/PD/facts-only. 832 cities (+0), 2139 sources (+7), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — BSE ENTRY READ, THIRD BIO NEGATIVE; NEPRIYATEL HUNT CLOSED; HOKKAIDO PRICE CORRECTED; NDL DOLGOV CLOSED: (1) L277-1 CLOSED: nl.wikipedia 'Tijdzones in Rusland' (420 lines, 17 refs, none pre-1981, no 1956 citation) + ur.wikipedia stub (63 lines, no refs at all) read in full, negative — the Wikipedia multilingual angle for the Nepriyatel blog URL is now fully exhausted except one premise correction: ja.wikipedia 'ロシア時間' DOES exist (mop-277's 'no dedicated article' was search-grade wrong), new micro-leg L278-1. (2) L269-7/L271-6 entry-text part CLOSED: the BSE 3rd ed. 'Shokalsky Yuliy Mikhaylovich' entry read firsthand in full via the new freely readable mirror bse.sci-lib.com (article124294.html) — NEGATIVE for any time-commission mention, third full authoritative-bio negative (BRE mop-269, DSB mop-277, BSE now); rubricon.com is dead as an encyclopedia route (now a US waste/recycling company). (3) L276-1 HOKKAIDO PRICE CORRECTION: the '1,500-7,000 JPY/doc, 1-2 months' figure pinned in mop-277 is the HU-members-OUTWARD price, not the inward price; outside-Japan ILL requires the material to have been published in Japan and HU to be the only Japanese holder — Sovetskaya Sibir fails the published-in-Japan condition on the wording, so the next step is a direct SRC enquiry (slv@lib.hokudai.ac.jp) citing reel 1957(1-151), barcode 1370601413; in-person reading room open to anyone Mon-Fri 9-17, reel non-circulating. (4) L274-4 CLOSED negative: NDL Search web UI executed — Dolgov 1956, 0 results in all search forms. (5) L274-3: Gudok 1957 issue count is 305 (East View on-demand page, read firsthand) — in line with ~300, no missing-issue flag; 2 Mar 1957 presence still unconfirmed. (6) L270-6: third published GAAK f. R-10 Op. 1 delo citation — D.617 (1920) in the 2022 pantoproject.ru collection, read in full; Op. 1 runs to 600+ dela. (7) BLOCKED: e-archive.nso.ru DNS-dead in the live browser too (both tiers now); image.nlb.by connection-reset in the live browser; Jisc Discover Turnstile-blocked (verify-then-reset, 9 Ray IDs) — no Bakulin-Blinov/Dolgov holdings, not evidence of absence; transport re-probe 0/9 hosts (Primo + GPNTB now TIMEOUT, failure modes changed). Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still unencodable — no district-level witness. 27 open legs carried to mop-279. Findings: hidden_files/mop278-A/B/C-findings.json, mop278-summary.json, mop278-parent-addendum.json; encoder: tools/mop278_encode.py.

"""


def main():
    cities_before = json.load(open(CITIES))
    n_cities_before = len([k for k in cities_before if k != "_note"])
    reg = json.load(open(REG))
    n_reg_before = len(reg)
    for key, entry in NEW_SOURCES.items():
        assert key not in reg, f"collision: {key}"
        reg[key] = entry
    json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
    print(f"registry: {n_reg_before} -> {len(reg)} sources (+{len(NEW_SOURCES)})")

    s = json.load(open(SUMMARY))
    s["post_reconciliation"] = POST_RECONCILIATION
    kept = []
    for leg in s["open_legs_mop279"]:
        lid = leg["leg"]
        if lid in LEG_UPDATES:
            leg["task"] = leg["task"] + LEG_UPDATES[lid]
        kept.append(leg)
    assert len(kept) == 27, f"expected 27 open legs, got {len(kept)}"
    assert "L277-1" not in [l["leg"] for l in kept]
    assert "L269-7" not in [l["leg"] for l in kept]
    assert "L271-6" not in [l["leg"] for l in kept]
    assert "L278-1" in [l["leg"] for l in kept]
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
    assert old.startswith("## [0.318.0]"), old[:40]
    with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
        f.write(CHANGELOG_ENTRY + old)
    print("CHANGELOG 0.319.0 prepended")


if __name__ == "__main__":
    main()
