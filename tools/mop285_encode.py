#!/usr/bin/env python3
"""mop-up-285 encoder (parent).

- Registers 14 new sources in sources/registry.json (all lead-only /
  firsthand guide/catalogue/finding-aid reads; 0 city rows this run —
  cities.json untouched). Two pass-proposed sources were NOT registered:
  msu-libguide-africana-microform and iucat-jo-aof-6859344 duplicate
  existing registry URLs (src_msu_jo_dahomey_7036 and src_iucat_jo_aof);
  their findings are recorded as note amendments on those entries instead.
- Amends 14 existing source notes with mop-285 results.
- Amends hidden_files/mop285-summary.json with post_reconciliation
  (parent live-browser + Gmail results folded in; the summary builder
  already carries the pass findings and leg updates).
- Regenerates ATTRIBUTIONS.md; prepends CHANGELOG 0.326.0.
- Does NOT touch research_progress.json (parent handles the lock) and
  does NOT touch cities.json (0 rows).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "..")
REG = os.path.join(DB, "sources", "registry.json")
SUMMARY = os.path.join(DB, "..", "hidden_files", "mop285-summary.json")
CITIES = os.path.join(DB, "data", "cities.json")

NEW_SOURCES = {
    "src_cinii_gano_guide_2002": {
        "title": "CiNii Books record BA71360101 — Gosudarstvennyĭ arkhiv Novosibirskoĭ oblasti : putevoditelʹ (State Archive of Novosibirsk Region guide, Zvenya, 2002)",
        "url": "http://ci.nii.ac.jp/ncid/BA71360101",
        "license": "Bibliographic catalogue metadata (CiNii Books); research lead only",
        "attribution": "CiNii Books (National Institute of Informatics)",
        "note": "LEAD ONLY — read firsthand (mop-up-285 Pass A): CiNii record for the 2002 GANO guide (Zvenya, 2002; refs pp. 956–959, index) — new ILL target for the guide's Sibrevkom entry (L272-6). GANO contact email ganso@nso.ru surfaced (search grade; no email sent). F. R-1 Sibrevkom 22 Apr 1924 resolution NUMBER and F. R-1133 decree No. 51 still unconfirmed. No data ingested.",
        "id": "src_cinii_gano_guide_2002",
    },
    "src_iaoo_publications": {
        "title": "IAOO (Historical Archive of Omsk Oblast) — Publications page (izdaniya), listing the archive's own downloadable document collections",
        "url": "https://iaoo.ru/stuff/category/izdaniya",
        "license": "Public archive website; research lead only",
        "attribution": "Historical Archive of Omsk Oblast (IAOO)",
        "note": "LEAD ONLY — read firsthand (mop-up-285 Pass A): the IAOO Publications page lists the archive's own downloadable document collections, 2001–2013 only — the 1959 Sibrevkom collection is NOT among them (L284-5). Reading-room/scan target stands. No data ingested.",
        "id": "src_iaoo_publications",
    },
    "src_hokudai_microform_list": {
        "title": "Hokkaido University Library, Slavic Research Center — Microform Materials list (incl. 'Newspapers from the Russian Revolutionary Era', Research Publications, 51 titles, 458 reels)",
        "url": "https://www.lib.hokudai.ac.jp/faculties/slv/library/general3-e.html",
        "license": "Public university library page; research lead only",
        "attribution": "Hokkaido University Library, Slavic Research Center",
        "note": "LEAD ONLY — read firsthand (mop-up-285 Pass A): Microform Materials list incl. 'Newspapers from the Russian Revolutionary Era' (Research Publications, 51 titles, 458 reels). Hokkaido Sovetskaya Sibir microfilm re-verified via CiNii AA11242062 (see src_cinii_hokudai_sovsib_1957). Enquiry draft still UNSENT (parent decision). No data ingested.",
        "id": "src_hokudai_microform_list",
    },
    "src_djvu_bakulin_blinov_1977_lead": {
        "title": "Bakulin P.I., Blinov N.S., Sluzhba tochnogo vremeni, 2nd revised edition, Nauka, Moscow, 1977, 352 pp. (djvu.online full text) — §9 mentions the 1956 boundary revision; appendix is conversion tables only, no boundary list",
        "url": "https://djvu.online/file/FCtaj8l2GmqrB",
        "license": "Unknown — 1977 Soviet monograph full text on djvu.online; RESEARCH LEAD ONLY, do not ingest text as data",
        "attribution": "Bakulin & Blinov (1977); djvu.online (host)",
        "note": "LEAD ONLY — read firsthand (mop-up-285 Pass A): the 1977 2nd edition full text does NOT carry the 1956-decision boundary material. §9 (pp. 28–29) mentions the revision — 'V 1956 g. … granitsy chasovykh poyasov … byli peresmotreny i s 1 dekabrya 1956 g. ustanovleny novye (sm. prilozhenie)' — but the appendix is only conversion Tables 1–5, and 'Altay' occurs 0 times in the whole book. The '(sm. prilozhenie)' pointer is a dead end in this edition; the 1968 1st-edition appendix question (L272-10+L275-3) can only be settled from the 1st edition itself. Leg L284-4 CLOSED-ANSWERED. Do NOT ingest djvu.online text as data.",
        "id": "src_djvu_bakulin_blinov_1977_lead",
    },
    "oldnews-jo-niger": {
        "title": "OldNews — Journal Officiel du Niger Historical Archive (title page)",
        "url": "https://www.oldnews.com/en/newspapers/burkina-faso/centre/ouagadougou/journal-officiel-du-niger",
        "license": "Proprietary site (MyHeritage/OldNews). Page text is AI-generated and unreliable; research lead / route pointer only. Do NOT ingest scan counts as data.",
        "attribution": "OldNews (MyHeritage)",
        "note": "LEAD ONLY — read firsthand (mop-up-285 Pass B): title page claims 1,584 scans from 1938, but the page exposes only a keyword/date search form — no issue browsing, no year list — and its prose is false in the same paragraph (places the Niger gazette in Ouagadougou, Burkina Faso, 'established 1963'). Counts are page grade only. Trial test still a parent decision (L282-4/L284-10). New sub-leg L285-1 (JO Haut-Sénégal-Niger, 1,317 scans from 1919). No data ingested.",
        "id": "oldnews-jo-niger",
    },
    "oldnews-jo-soudan-francais": {
        "title": "OldNews — Journal Officiel du Soudan Français Historical Archive (title page)",
        "url": "https://www.oldnews.com/en/newspapers/mali/bamako/bamako/journal-officiel-du-soudan-francais",
        "license": "Proprietary site (MyHeritage/OldNews). Page text is AI-generated and unreliable; research lead / route pointer only. Do NOT ingest scan counts as data.",
        "attribution": "OldNews (MyHeritage)",
        "note": "LEAD ONLY — read firsthand (mop-up-285 Pass B): title page claims 9,011 scans incl. 1925, but the page exposes only a keyword/date search form — no issue browsing, no year list — and its prose is false in the same paragraph ('Founded in 1972…' for the Soudan gazette). Counts are page grade only. Trial test still a parent decision (L282-4). No data ingested.",
        "id": "oldnews-jo-soudan-francais",
    },
    "dnam-kayes-mission-2020": {
        "title": "DNAM — Conservation des archives : Une mission exploratoire à Kayes (Sep 2020 mission report)",
        "url": "https://archivesmali.gouv.ml/conservation-des-archives-une-mission-exploratoire-a-kayes/",
        "license": "Official Mali government site; reuse terms not stated. Research lead only.",
        "attribution": "Direction nationale des Archives du Mali",
        "note": "LEAD ONLY — read firsthand (mop-up-285 Pass B): DNAM Sep 2020 Kayes mission report; site stale — last news 17 Aug 2023; no salvage digitisation or Kayes directorate-building news (L284-2). DNAM's own account: thousands of unique documents, 135 years of memory, 'ont disparu à jamais'. No data ingested.",
        "id": "dnam-kayes-mission-2020",
    },
    "onep-contact-lesahel": {
        "title": "ONEP contact details via Le Sahel author-page footer (onep@intnet.ne; tel 20 73 34 86/87; BP 13182 Niamey)",
        "url": "https://www.lesahel.org/author/onep/page/74/",
        "license": "Search-rendering of lesahel.org footer; host DNS-dead in the text tier. Contact information only, not data.",
        "attribution": "Office National d'Édition et de Presse (ONEP)",
        "note": "CONTACT ROUTE ONLY — search rendering of the lesahel.org footer (host DNS-dead in the text tier, not opened): onep@intnet.ne, tel +227 20 73 34 86/87, BP 13182 Niamey, Place du Petit Marché; mobile +227 89432620 (search grade). Le Sahel was renamed from Le Temps du Niger on 29 Apr 1974, so ONEP is the successor publisher. Deliverability of the legacy intnet.ne address unconfirmed. Any enquiry is a parent decision — nothing sent (L282-8). Contact information only, not data.",
        "id": "onep-contact-lesahel",
    },
    "state-media-monitor-onep-2026": {
        "title": "State Media Monitor — Office National d'Édition et de Presse (ONEP) / Le Sahel (2026 profile)",
        "url": "https://statemediamonitor.com/2026/05/le-sahel/",
        "license": "State Media Monitor (Media and Journalism Research Center); page text quoted as a research lead only.",
        "attribution": "State Media Monitor (Media and Journalism Research Center)",
        "note": "LEAD ONLY — 2026 profile of ONEP / Le Sahel (mop-up-285 Pass B, L282-8); page text quoted as a research lead only. No data ingested.",
        "id": "state-media-monitor-onep-2026",
    },
    "src_cinii_sovsib_loc_microfilm_1985": {
        "title": "Sovetskaya Sibir [Microfilm ed.] - Library of Congress Photoduplication Service, 1985 (CiNii NCID AA12462938; Hokkaido University Slavic Library 1924-1959, 1957 issue No. 285 only)",
        "url": "https://ci.nii.ac.jp/ncid/AA12462938",
        "license": "CiNii catalogue metadata (National Institute of Informatics) - catalogue record only, no text ingested",
        "attribution": "CiNii Books (National Institute of Informatics)",
        "note": "LEAD ONLY — CiNii AA12462938 (mop-up-285 Pass C, L269-11): Sovetskaya Sibir, LoC Photoduplication Service 1985 microfilm ed., Hokkaido Univ Slavic Library 1924–1959 — but 1957 coverage is a single issue (No. 285, December 1957), so it does NOT cover the Feb–Mar reform window. Catalogue record only; no text ingested.",
        "id": "src_cinii_sovsib_loc_microfilm_1985",
    },
    "src_shevtsov_2016_siberian_newspapers": {
        "title": "Shevtsov, V., 'Siberian Newspapers of the Russian Empire and USSR Periods: Issues of Conservation, Digitization, and Scientific Use', Sibirica 15(1), Spring 2016, pp. 102-111 (doi: 10.3167/sib.2016.150105)",
        "url": "https://www.researchgate.net/publication/304531211_Siberian_Newspapers_of_the_Russian_Empire_and_USSR_Periods_Issues_of_Conservation_Digitization_and_Scientific_Use",
        "license": "© Berghahn Books - research lead only; do not ingest text as data",
        "attribution": "V. Shevtsov / Berghahn Books (Sibirica)",
        "note": "LEAD ONLY — Shevtsov 2016, Sibirica 15(1), pp. 102-111, survey of Siberian newspaper digitisation (mop-up-285 Pass C, L269-8). Research lead only; do not ingest text as data.",
        "id": "src_shevtsov_2016_siberian_newspapers",
    },
    "src_harvard_oarrsh_gaso_digital_library": {
        "title": "Harvard OARRSH item 716: Digital Library of the State Archive of Novosibirsk Oblast (parent source archive.nso.ru/page/28)",
        "url": "https://dccollection.share.library.harvard.edu/exhibits/show/majorresource/item/716",
        "license": "Harvard Digital Handbook for Research on Soviet History - guide description, research lead only",
        "attribution": "Harvard University (OARRSH)",
        "note": "LEAD ONLY — Harvard OARRSH item 716: Digital Library of the State Archive of Novosibirsk Oblast; parent source cited as archive.nso.ru/page/28 (live-browser lead, mop-up-285 Pass C, L269-8). Guide description only; no data ingested.",
        "id": "src_harvard_oarrsh_gaso_digital_library",
    },
    "src_alib_primuzee_gaso_2001_guide": {
        "title": "alib.ru BS-Primuzee listing: 'Tsentr khraneniya arkhivnogo fonda Altaiskogo kraya. Otdel spetsialnoi dokumentatsii: Putevoditel' (M.: Zvenya, 2001, 960 pp.), 900 rub",
        "url": "https://www.alib.ru/5_centralnmnnyj_gosudarstvennyj_arhiv_istoriko_politicheskih_dokumentov_sankt_peterburga_putev_w1t26780de45779e0b5be35e73a63147d7ba58e.html",
        "license": "Commercial bookseller listing (alib.ru) - research lead only; purchase is a parent decision",
        "attribution": "alib.ru (BS-Primuzee listing)",
        "note": "LEAD ONLY — alib.ru listing: 'Tsentr khraneniya arkhivnogo fonda Altaiskogo kraya. Otdel spetsialnoi dokumentatsii: Putevoditelʹ' (M.: Zvenya, 2001, 960 pp.), 900 rub (mop-up-285 Pass C, L271-9). Commercial bookseller listing; purchase is a parent decision. No data ingested.",
        "id": "src_alib_primuzee_gaso_2001_guide",
    },
    "src_cinii_pamyati_shokalsky_1946": {
        "title": "Pamyati Yuliya Mikhailovicha Shokalskogo: sbornik statei i materialov, ch. 1 (Izd-vo AN SSSR, 1946, 375 pp.) - CiNii NCID BD04626880; life sketch pp. 9-108",
        "url": "http://ci.nii.ac.jp/ncid/BD04626880",
        "license": "CiNii catalogue metadata (National Institute of Informatics) - catalogue record only, no text ingested",
        "attribution": "CiNii Books (National Institute of Informatics)",
        "note": "LEAD ONLY — CiNii BD04626880 (mop-up-285 Pass C, L269-12): Pamyati Yuliya Mikhailovicha Shokalskogo, ch. 1 (1946, 375 pp.); life sketch pp. 9-108. No digitised copy found; deprioritisation stands (contents show no time chapter). Catalogue record only; no text ingested.",
        "id": "src_cinii_pamyati_shokalsky_1946",
    },
}

NOTE_AMENDMENTS = {
    "src_irbis64_altlib_viewer": (
        "\nUPDATE (mop-285 parent live browser, 2026-11-18 13:16-14:53 UTC, L284-9, browser-task:14840b8e-9ca0-54e5-8eeb-676d2abc9ca9): Jan 1957 issues Nos. 2-12 read visually (43 of 48 pages); NO 1 Mar 1957 reform announcement or advance notice in any page read. 5 pages remain unread, NOT guessed (No. 4 p. 1, No. 5 p. 1, No. 7 pp. 3-4, No. 8 p. 3 — blank panes despite repeated attempts). Nos. 14-19 NOT attempted (batch took ~95 min; load times rose to ~120 s per spread). Remaining: Jan Nos. 14-19, 21-25 unread, the 5 blank pages to retry, Dec 1956 not started. Method notes: reach per-issue records via the bibliographic index I=А33/1957/N (keyword search tokenises the ID, 326 documents); viewer occasionally stuck after closing/reopening (record-URL reload cleared it for No. 6, not No. 7 pp. 3-4). Do not re-read Nos. 1-13, 20, 26 for the reform item."
    ),
    "src_elib_altlib": (
        "\nUPDATE (mop-285 parent live browser, 2026-11-18 13:16-14:53 UTC, L284-9): Jan 1957 Nos. 2-12 read via the 443 viewer (43/48 pages) — no reform item; 5 pages blank/unread, Nos. 14-19, 21-25 unread, Dec 1956 not started. See src_irbis64_altlib_viewer."
    ),
    "src_msu_jo_dahomey_7036": (
        "\nUPDATE (mop-285 Pass B, 2026-11-18 ~13:16 UTC, L282-1): UNCHANGED — MSU LibGuide re-read firsthand: still bare 'Dahomey. Journal officiel de la Republique du Dahomey. 7036 Microfilm (1894-1955)' with no LIB. HAS qualifier and no reel breakdown (neighbouring entries on the same page DO carry LIB. HAS holdings, so the bare range is the guide's whole statement). Dec 1955 inclusion still unconfirmed. UPDATE (mop-285 parent, Gmail 2026-11-18 13:15 UTC): Daniel's 15 Nov email to MSU (Mr Ponder) is still unanswered in Gmail; await his reply, do not duplicate. The LibGuide URL is also the pass-proposed source msu-libguide-africana-microform — NOT registered separately (same URL as this entry)."
    ),
    "src_iucat_jo_aof": (
        "\nUPDATE (mop-285 Pass B, 2026-11-18, L283-8): ADVANCED — IUCAT record 6859344 read firsthand in full: IU Wells Library holds 'KRS1.5 .F74 1955 July-Dec.' (barcode 30000054739523) and '1955 Jan.-June' (30000054739515), plus both 1956 halves — so the Dahomey +1 window AND the French Sudan return window are both readable from one microfilm set (Microfilm LL 02078, OCoLC 47007263). Reading-room or ILL is the next step; nothing read yet. The pass-proposed source iucat-jo-aof-6859344 was NOT registered separately (same URL as this entry)."
    ),
    "src_oldnews_gazettes": (
        "\nUPDATE (mop-285 Pass B, 2026-11-18, L282-4/L284-10): ADVANCED — both OldNews title pages read firsthand: JO Soudan Français 9,011 scans incl. 1925; JO Niger 1,584 scans from 1938 — but both pages expose only a keyword/date search form, NO issue browsing or year list, and their prose is false in the same paragraph ('Founded in 1972…' for the Soudan gazette; Ouagadougou/'established 1963' for Niger). Counts are page grade only. Trial test still a parent decision; trial NOT started. New sub-leg L285-1: OldNews JO Haut-Sénégal-Niger (1,317 scans from 1919) as a possible predecessor-title route. See also oldnews-jo-niger / oldnews-jo-soudan-francais (registered this run)."
    ),
    "src_cinii_hokudai_sovsib_1957": (
        "\nUPDATE (mop-285 Pass A, 2026-11-18, L276-1): RE-VERIFIED firsthand — CiNii AA11242062, Hokkaido Slavic Sovetskaya Sibir microfilm 1919–1994, continuous 1948–1963, unchanged. Enquiry draft still UNSENT (parent decision); outward price not re-asked."
    ),
    "src_unc_letopis": (
        "\nUPDATE (mop-285 Pass A, 2026-11-18, L284-8): RE-CONFIRMED verbatim, unchanged — UNC guide: Letopis' ranges (print 1954, 1968–2004; microfilm 1943–1984, some issues missing). New incidental lead: UNC guide notes a Letopis' subscription service at letopisi.dlibrary.org (Russia) — possible future route; subscription is a parent decision."
    ),
    "src_unc_gudok_microfilm": (
        "\nUPDATE (mop-285 Pass A, 2026-11-18, L282-10): RE-CONFIRMED verbatim, unchanged — UNC Gudok microfilm guide (1945–1988). UNCb1634872 not re-probed per do-not-retry."
    ),
    "src_cdl_eastview_infoteka": (
        "\nUPDATE (mop-285 Pass A, 2026-11-18, L284-7): ADVANCED — the Infoteka landing page itself is login-gated in the text tier ('Log In to Browse Databases'). Gudok migration status still unconfirmed; live-browser leg only."
    ),
    "src_dnam_mali": (
        "\nUPDATE (mop-285 Pass B, 2026-11-18, L284-2): UNCHANGED/STALE — DNAM site last news 17 Aug 2023; no published inventory or digitised output from the Kayes salvage, no Kayes regional archives directorate building news. Watch leg stands."
    ),
    "src_yale_ms1552_niger": (
        "\nUPDATE (mop-285 Pass B, 2026-11-18, L283-3): UNCHANGED — no updated Yale MS 1552 finding aid; two searches noise only. Accession 2015-M-001 ('Printed material 1960-1991', b.1 f.1, unitemised) still the only candidate for May 1970/JORN material; reproduction enquiry is a parent decision."
    ),
    "src_eastview_cdsp_no7": (
        "\nUPDATE (mop-285 Pass C, 2026-11-18, L280-6): UNCHANGED — no indexed CDSP No. 7 contents; WorldCat search surfaced no record (route exhausted at search grade); Google Books Vol. 9 re-confirmed. The pp. 35-36 article still unidentified; purchase ($14/article, $41/issue) remains a parent decision. L274-6 folded into L280-6 (same task)."
    ),
    "src_iaoo_sibrevkom_1959": (
        "\nUPDATE (mop-285 Pass A, 2026-11-18, L284-5): ADVANCED — the 1959 Sibrevkom collection is NOT among IAOO's downloadable publications (Publications page read firsthand, 2001–2013 only; see src_iaoo_publications). Reading-room/scan target at IAOO or another holding library stands; the 'avgust 1918' vs 'Avgust 1919' discrepancy is unresolved."
    ),
    "src_akunb_elib_krasny_altay": (
        "\nUPDATE (mop-285 Pass C, 2026-11-18, L267-1/L284-6): UNCHANGED — search for an alternate AKUNB path for Krasny Altay 1924 Nos. 94–99 returned noise only. No RSL microfilm record found either (Pass A, L284-3); AKUNB's claim remains the only evidence RSL holds it. RSL microfilm route (L284-3) stands."
    ),
}

POST_RECONCILIATION = {
    "city_count_note": "832 cities on disk (excluding '_note'); registry 2181 -> 2195 (+14); 0 rows; validate 13/13; 0 merged-chain breaks.",
    "closed_legs_this_run": [
        "L284-4 (Bakulin-Blinov 1977 2nd ed. — CLOSED-ANSWERED; no 1956-decision boundary material in this edition)",
        "L283-7 (AN Mali enquiry — CLOSED, superseded by L284-1 DNAM enquiry; draft written, NOT sent)",
    ],
    "folded_legs_this_run": [
        "L274-6 folded into L280-6 (same CDSP No. 7 article-ID task)",
    ],
    "do_not_retry_accounting": "Coordinator's list: a 'CARRIED FORWARD: 548 entries' marker + 55 new entries (Pass A 19, Pass B 15, Pass C 19, parent 2). Running total: 548 + 55 = 603.",
    "parent_live_browser_folded": [
        "L284-9 Altaiskaya pravda Jan 1957 (browser-task:14840b8e-9ca0-54e5-8eeb-676d2abc9ca9, 13:16-14:53 UTC, 1h 37m, 11 issues): ADVANCED-PARTIAL — Nos. 2-12 read (43/48 pages), NO reform item; 5 pages blank/unread (No. 4 p. 1, No. 5 p. 1, No. 7 pp. 3-4, No. 8 p. 3), not guessed; Nos. 14-19 not attempted; load times rose to ~120 s per spread. Remaining: Jan Nos. 14-19, 21-25 unread, 5 blank pages to retry, Dec 1956 not started.",
        "Gmail check (2026-11-18 13:15 UTC): no ANB Benin reply yet (do NOT re-send); no new NAI/DNAM mail; Daniel's 15 Nov MSU email still unanswered.",
    ],
    "registry_amended": list(NOTE_AMENDMENTS.keys()),
    "sources_registered": list(NEW_SOURCES.keys()),
    "sources_not_registered_url_dups": [
        "msu-libguide-africana-microform (Pass B) — URL duplicates src_msu_jo_dahomey_7036; recorded as a note amendment instead",
        "iucat-jo-aof-6859344 (Pass B) — URL duplicates src_iucat_jo_aof; recorded as a note amendment instead",
    ],
}

CHANGELOG_ENTRY = """## [0.326.0] - 2026-11-18

Mop-up-285 (Rubtsovsk/Siberia + AOF open legs) via coordinator + 3 text-tier passes + 1 parent live-browser session + Gmail check, all primary/PD/facts-only. 832 cities (+0), 2195 sources (+14), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — JAN 1957 SWEEP HALF DONE, NO REFORM ITEM; 1977 BAKULIN-BLINOV A DEAD END; JO AOF CONFIRMED ITEM-LEVEL: (1) Altaiskaya pravda Jan 1957 issues Nos. 2-12 read in the live browser (43/48 pages, ~95 min; NO 1 Mar 1957 reform announcement or advance notice; 5 pages blank/unread — No. 4 p. 1, No. 5 p. 1, No. 7 pp. 3-4, No. 8 p. 3 — not guessed; Nos. 14-19, 21-25 still unread, Dec 1956 not started) — L284-9 advanced-partial; 15 of 26 January issues now read. (2) L284-4 CLOSED-ANSWERED: the Bakulin-Blinov 1977 2nd edition on djvu.online does NOT carry the 1956-decision boundary material (§9 cites an appendix that is only conversion tables; 'Altay' occurs 0 times) — the 1968 1st-edition appendix question can only be settled from the 1st edition itself. (3) AOF: JO AOF Jul-Dec 1955 confirmed item-level at IU (IUCAT 6859344 — both 1955 halves plus both 1956 halves, Microfilm LL 02078), so the Dahomey +1 window and the French Sudan return window are both readable from one microfilm set; ONEP contact route found (onep@intnet.ne, search grade, nothing sent); OldNews counts re-verified but issue browsing refuted on both title pages (new sub-leg L285-1, JO Haut-Sénégal-Niger); DNAM enquiry DRAFTED (full French draft in mop285-B-findings.json, NOT sent — parent decision); L283-7 closed (superseded by L284-1). (4) Siberia: CiNii record for the 2002 GANO guide read firsthand (new ILL target); GANO contact email ganso@nso.ru surfaced (search grade, nothing sent); Hokkaido CiNii record re-verified; GPNTB still the only catalogue never searched; RSL/NLR/TSU all DNS-unresolvable again; Infoteka landing page is login-gated in the text tier. (5) Cross-checks: HathiTrust title endpoints confirmed 404 in the text tier; new pin CiNii AA12462938 (Sovetskaya Sibir LoC microfilm ed. — but 1957 coverage is only No. 285, December, useless for the Feb-Mar window); Harvard OARRSH cites a GASO page as a live-browser lead; L274-6 folded into L280-6 (same CDSP No. 7 task). (6) Gmail: no ANB Benin reply yet (do NOT re-send); Daniel's 15 Nov MSU email still unanswered. Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still unencodable — no district-level witness. 47 open legs carried to mop-286. Findings: hidden_files/mop285-A/B/C-findings.json, mop285-summary.json, mop285-parent-addendum.json; encoder: tools/mop285_encode.py; summary builder: tools/mop285_build_summary.py.

"""


def main():
    cities_before = json.load(open(CITIES))
    n_cities_before = len([k for k in cities_before if k != "_note"])
    reg = json.load(open(REG))
    n_reg_before = len(reg)
    for key, entry in NEW_SOURCES.items():
        assert key not in reg, f"collision: {key}"
        reg[key] = entry
    for key, update in NOTE_AMENDMENTS.items():
        assert key in reg, f"missing for amendment: {key}"
        assert "UPDATE (mop-285" not in reg[key].get("note", ""), key
        reg[key]["note"] = reg[key].get("note", "") + update
    json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
    print(f"registry: {n_reg_before} -> {len(reg)} sources (+{len(NEW_SOURCES)}), {len(NOTE_AMENDMENTS)} notes amended")

    s = json.load(open(SUMMARY))
    s["post_reconciliation"] = POST_RECONCILIATION
    assert len(s["open_legs_mop286"]) == 47, len(s["open_legs_mop286"])
    assert len(s["do_not_retry"]) == 56, len(s["do_not_retry"])
    json.dump(s, open(SUMMARY, "w"), indent=1, ensure_ascii=False)
    print(f"summary: open legs {len(s['open_legs_mop286'])}; do_not_retry {len(s['do_not_retry'])} in-file")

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
    assert old.startswith("## [0.325.0]"), old[:40]
    with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
        f.write(CHANGELOG_ENTRY + old)
    print("CHANGELOG 0.326.0 prepended")


if __name__ == "__main__":
    main()
