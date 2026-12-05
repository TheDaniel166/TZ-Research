#!/usr/bin/env python3
"""mop-up-284 encoder (parent).

- Registers 10 new sources in sources/registry.json (all lead-only /
  firsthand guide/catalogue/finding-aid reads; 0 city rows this run —
  cities.json untouched). Amends 12 existing source notes with mop-284 results.
- Amends hidden_files/mop284-summary.json with post_reconciliation
  (parent live-browser + Gmail results folded in; the summary builder
  already carries the pass findings and leg updates).
- Regenerates ATTRIBUTIONS.md; prepends CHANGELOG 0.325.0.
- Does NOT touch research_progress.json (parent handles the lock) and
  does NOT touch cities.json (0 rows).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "..")
REG = os.path.join(DB, "sources", "registry.json")
SUMMARY = os.path.join(DB, "..", "hidden_files", "mop284-summary.json")
CITIES = os.path.join(DB, "data", "cities.json")

NEW_SOURCES = {
    "src_dnam_mali": {
        "title": "Direction nationale des Archives du Mali — site officiel (archivesmali.gouv.ml)",
        "url": "https://archivesmali.gouv.ml/",
        "license": "government site (bibliographic; facts only)",
        "attribution": "Direction nationale des Archives du Mali",
        "note": "LEAD ONLY — read firsthand (mop-up-284 Pass A): footer publishes contact email archives@archivesmali.gouv.ml (postal BP 159, ACI 2000 Bamako from the civil-service directory, search grade). The site reports the 13 MAY 2020 FIRE that ravaged the Kayes prefecture/sub-prefecture archives (DNAM mission 2-4 Sep 2020: buildings in ruins, documents largely consumed, 300 linear metres in the offices, archives from 1896 in the lot; the governorate archive room fared better, many documents saved). Survival of the Cercle de Kayes Serie 1D cartons (1D/3-7, JO Soudan 1955-1958; 1D/3-4, JO Soudan 1955-1956) is now UNKNOWN. New legs L284-1 (DNAM enquiry, parent decision; no email sent) and L284-2 (watch the site for Kayes salvage digitisation). No data ingested.",
        "id": "src_dnam_mali",
    },
    "src_bl_african_official_publications": {
        "title": "British Library — African official publications (reference guide, PDF, 86 pp.)",
        "url": "https://bl.libguides.com/ld.php?content_id=35481121",
        "license": "guide (bibliographic; facts only)",
        "attribution": "British Library",
        "note": "LEAD ONLY — read firsthand (mop-up-284 Pass A + parent live browser): contents cover exactly 16 Anglophone countries (Botswana, Gambia, Ghana, Kenya, Lesotho, Malawi, Namibia, Nigeria, Sierra Leone, Somalia, South Africa, Swaziland, Tanzania, Uganda, Zambia, Zimbabwe); introduction states 'our official publications collections are strongest for Anglophone countries'. Find for Mali (Somalia substrings only), Dahomey 0, Benin 0, Soudan 0. NO Mali/Niger/Benin entries — no JO Soudan, JO Dahomey or JORN shelfmarks or holdings. Leg L283-2 CLOSED-NEGATIVE. No data ingested.",
        "id": "src_bl_african_official_publications",
    },
    "src_tulane_primo_temps_niger": {
        "title": "Tulane University Libraries — Primo catalogue record for Le Temps du Niger (alma9935045493806326)",
        "url": "https://library.search.tulane.edu/discovery/fulldisplay?docid=alma9935045493806326",
        "license": "catalogue record (bibliographic; facts only)",
        "attribution": "Tulane University Libraries / Amistad Research Center",
        "note": "LEAD ONLY — read firsthand in the live browser (mop-up-284 parent): 'Le temps du Niger.', Service de l'information, Niamey, 'Began in 1960; ceased in 1974?; 1960-1974' (LCCN sn 94021931, OCLC 12275202), 'Available at Amistad Research Center (Newspapers)'. Summary holdings run ONLY 1973-1974 (no. 2047-2049, 2062, 2064, 2065-2070, 2072-2094, 2096-3000, 2102 through no. 3147-3155); holdings begin 2 Jan 1973. May 1970 is NOT included. Legs L282-5 / L283-4 CLOSED-NEGATIVE for Amistad. No data ingested.",
        "id": "src_tulane_primo_temps_niger",
    },
    "src_anom_irel": {
        "title": "Archives nationales d'outre-mer — IREL catalogue (recherche-anom.culture.gouv.fr)",
        "url": "https://recherche-anom.culture.gouv.fr/",
        "license": "government catalogue (bibliographic; facts only)",
        "attribution": "Archives nationales d'outre-mer (ANOM)",
        "note": "LEAD ONLY — searched firsthand in the live browser (mop-up-284 parent; Anubis bot-gate cleared automatically, 'Recherche libre' worked normally): 'Journal officiel du Dahomey' 1955-1955: 0 reponses. 'Journal officiel du Soudan' 1956-1956: 'Lineaire - 2 reponses dans 2 inventaires' (Fonds Gaston Boyer; Organisation commune des regions sahariennes); visible notice 219 APOM 23 is a personal file (1949-1982) merely mentioning 'Journal Officiel' — NOT 1956 JO Soudan holdings. Un-dated 'Journal officiel du Dahomey': 9 responses in 5 inventories, all 1890-1899 (cotes DAHO XV 1, DAHO VII 1, DAHO I 19/20/22). Legs L281-4 / L283-6 CLOSED. No data ingested.",
        "id": "src_anom_irel",
    },
    "src_dan_gouv_bj": {
        "title": "Archives nationales du Bénin — Recherche avancée portal (dan.gouv.bj/recherche)",
        "url": "https://dan.gouv.bj/recherche",
        "license": "government site (bibliographic; facts only)",
        "attribution": "Direction des Archives nationales du Bénin",
        "note": "LEAD ONLY — opened firsthand in the live browser (mop-up-284 parent): the ANB site is https://dan.gouv.bj/ and its 'Recherche avancee' portal ('Effectuer une recherche dans tous les inventaires en ligne des fonds conserves aux Archives nationales du Benin') loads, but a search for 'Journal officiel du Dahomey' returns 'Aucun resultat trouve'; no microfilm-reels portal or ANOM-cooperation mention was identified there. The unnamed ANB electronic-reels portal (L281-4) remains unidentified. No data ingested.",
        "id": "src_dan_gouv_bj",
    },
    "src_akunb_elib_krasny_altay": {
        "title": "Altai Regional Universal Scientific Library (AKUNB) — e-library Krasny Altay collection page (elib.altlib.ru)",
        "url": "https://elib.altlib.ru/",
        "license": "library catalogue (bibliographic; facts only)",
        "attribution": "Altai Regional Universal Scientific Library (AKUNB)",
        "note": "LEAD ONLY — read firsthand in the text tier (mop-up-284 Pass B): the Krasny Altay 'collection' is only 12 secondary/about items — NOT 1924 issues — so Nos. 94-99 remain unread. But the page states the collection was 'Dopolneno otdelnymi nomerami iz fonda RGB (s mikroplenki)': RSL holds Krasny Altay on microfilm. New leg L284-3 (RSL microfilm catalogue -> 1924 Nos. 94-99). Also new leg L284-6: the page's 1924 year-link issue list needs a live-browser follow (no issue list renders in the text tier). :81/viewer NOT re-probed, per refutation (L267-1). No data ingested.",
        "id": "src_akunb_elib_krasny_altay",
    },
    "src_iaoo_sibrevkom_1959": {
        "title": "Historical Archive of Omsk Oblast (IAOO) — reference-information fund listing for the 1959 Sibrevkom document collection",
        "url": "https://iaoo.ru/",
        "license": "archive listing (bibliographic; facts only)",
        "attribution": "Historical Archive of Omsk Oblast (IAOO)",
        "note": "LEAD ONLY — surfaced via search (mop-up-284 Pass B): IAOO's reference-information fund lists 'Sibirskiy revolyutsionnyy komitet (Sibrevkom), avgust 1918 - dekabr 1925 (Novosibirsk, 1959)'. Flagged discrepancy: IAOO says 'avgust 1918' vs 'Avgust 1919' everywhere else. New leg L284-5 (reading-room/scan target: does the collection print the Sibrevkom 22 Apr 1924 resolution number or the 23 Apr 1924 gubispolkom decree No. 51?). No data ingested.",
        "id": "src_iaoo_sibrevkom_1959",
    },
    "src_unc_letopis": {
        "title": "UNC University Libraries — Letopis' gazetnykh statei (guide)",
        "url": "https://library.unc.edu/",
        "license": "library guide (bibliographic; facts only)",
        "attribution": "UNC University Libraries",
        "note": "LEAD ONLY — read firsthand (mop-up-284 Pass C): Letopis' gazetnykh statei indexes BOTH Gudok and Sovetskaya Rossiya. The 1957 volume is NOT in UNC print (1954, 1968-2004 only) but IS within UNC microfilm range 1943-1984 ('some issues missing') — issue-level completeness unknown. New leg L284-8 (check 1957 microfilm completeness, then read for the 2 Mar 1957 Gudok item by topic index). No data ingested.",
        "id": "src_unc_letopis",
    },
    "src_cdl_eastview_infoteka": {
        "title": "California Digital Library — East View UDB Russian/Belarusian resources move to Infoteka (news, 16 Nov 2026)",
        "url": "https://cdlib.org/",
        "license": "news page (bibliographic; facts only)",
        "attribution": "California Digital Library",
        "note": "LEAD ONLY — read firsthand (mop-up-284 Pass C): CDL (16 Nov 2026) confirms East View UDB Russian/Belarusian resources moved to Infoteka (online.infoteka.com) as of Oct 2026, but names only Pravda and Post-Perestroika for UC systemwide — Gudok is NOT named, so its migration status stays unconfirmed. East View's complete migration list page failed to open in the text tier (no extractable content, 1 attempt — do not re-probe). New leg L284-7 (live-browser read of the Infoteka migration list for Gudok). No data ingested.",
        "id": "src_cdl_eastview_infoteka",
    },
    "src_uchicago_gudok": {
        "title": "University of Chicago Library — Gudok Digital Archive listing (1918-2022)",
        "url": "https://www.lib.uchicago.edu/",
        "license": "library guide (bibliographic; facts only)",
        "attribution": "University of Chicago Library",
        "note": "LEAD ONLY — surfaced via search (mop-up-284 Pass C): UChicago now lists Gudok Digital Archive 1918-2022 — a coverage-end discrepancy vs Harvard/BSB 1920-2018 that is unresolved (guide-grade, not verified against East View). See L284-7. No data ingested.",
        "id": "src_uchicago_gudok",
    },
}

NOTE_AMENDMENTS = {
    "src_loc_flg_guide": (
        "\nUPDATE (mop-284 parent live browser, 2026-11-18 10:15-10:55 UTC, L283-1): CLOSED-NEGATIVE — the Guide's ArcGIS dashboard (loc.maps.arcgis.com/apps/dashboards/72089675f5e845f99d8e6c12e892b96a) filtered to Benin/Mali/Niger returns only 5 rows, all modern republic gazettes with empty Historical Jurisdiction cells (Benin JORPB 2012/2014-, 1997-1998/2004-2011/2013, 1991-1995/1999/2002; Mali JORM 2018-; Niger JORN 2011-2013/2015/2017-). No JO Soudan, JO Dahomey or JORN entries and no 1955/1956 coverage. (Text tier 403s on loc.gov — Pass A.)"
    ),
    "src_ials_flare": (
        "\nUPDATE (mop-284 parent live browser, 2026-11-18 10:15-10:55 UTC, L283-5): CLOSED-NEGATIVE — FLARE searched by title ('Journal officiel du Dahomey', 'Journal officiel du Soudan francais', 'Journal officiel du Niger'), title keyword 'Dahomey', and full-text 'Niger' as control; every search returned 'No Results Found'. No UK print holdings, classmarks or digitised links exist for these titles in the FLARE FOGG index (its country list is European)."
    ),
    "src_amistad_temps_niger": (
        "\nUPDATE (mop-284 parent live browser, 2026-11-18 10:15-10:55 UTC, L282-5/L283-4): CLOSED-NEGATIVE — Tulane Primo record alma9935045493806326 (see src_tulane_primo_temps_niger): Amistad holds Le Temps du Niger only 1973-1974 (no. 2047-3155); holdings begin 2 Jan 1973. May 1970 is NOT included."
    ),
    "src_yale_ms1552_niger": (
        "\nUPDATE (mop-284 Pass A, 2026-11-18 ~10:17 UTC, L283-3): NARROWED — finding aid read firsthand in full (EAD PDF 3419.pdf, exported 2025-01-10): Le Temps du Niger appears only in Accession 2010-M-077, b.1 f.1, dated 1963 — not May 1970. Only the unitemised 2015-M-001 folder ('b.1 f.1 Printed material 1960-1991') could still hold May 1970/JORN material; that needs a reading-room request. The handle URL 403s in the text tier (1 attempt; EAD PDF is the working route)."
    ),
    "src_msu_jo_dahomey_7036": (
        "\nUPDATE (mop-284 Pass A, 2026-11-18 ~10:17 UTC, L282-1): UNCHANGED — new search-grade negative: no separate MSU catalogue record for JO Dahomey (site:catalog.lib.msu.edu, no results); Dec 1955 inclusion still unconfirmed. UPDATE (mop-284 parent, Gmail 2026-11-18 10:14 UTC): Daniel himself emailed MSU (Mr Ponder) on 2026-11-15 02:30 EST re 'Reel contents of Africana microfilm 7036 — Journal officiel du Dahomey, 1894-1955 (which reel holds Aug-Dec 1955?)' — a live enquiry by Daniel; await his reply, do not duplicate."
    ),
    "src_unc_gudok_microfilm": (
        "\nUPDATE (mop-284 Pass C, 2026-11-18 ~10:15 UTC, L282-10): ADVANCED — UNC guide read firsthand: Letopis' gazetnykh statei indexes BOTH Gudok and Sovetskaya Rossiya (see src_unc_letopis). The 1957 volume is NOT in UNC print (1954, 1968-2004 only) but IS within UNC microfilm range 1943-1984 ('some issues missing') — issue-level completeness unknown. UNCb1634872 not re-probed per do-not-retry. New leg L284-8."
    ),
    "src_cinii_hokudai_sovsib_1957": (
        "\nUPDATE (mop-284 Pass C, 2026-11-18 ~10:15 UTC, L276-1): ADVANCED — CiNii AA11242062 re-verified in the text tier: Hokkaido Slavic holding 1919-1994, continuous 1948-1963, unchanged. NEW access detail: SRC News no. 17 — back-issue newspapers are in an off-campus warehouse and must be requested ONE WEEK BEFORE use (belongs in the enquiry). SRC library page exposes no contact email in the text tier, so slv@lib.hokudai.ac.jp is not re-verified. Enquiry draft still UNSENT (parent decision); outward price not re-asked."
    ),
    "src_oldnews_gazettes": (
        "\nUPDATE (mop-284 Pass A, 2026-11-18 ~10:17 UTC, L282-4): NOTE — an OldNews Journal Officiel du Niger title page EXISTS (claims 1,584 scans from 1938) but its own text is unreliable (places it in Ouagadougou, Burkina Faso, 'established 1963'); route pointer only. Trial/subscription remains a PARENT DECISION. New leg L284-10 (live-browser test of issue browsing and years actually covered)."
    ),
    "src_irbis64_altlib_viewer": (
        "\nUPDATE (mop-284 parent live browser, 2026-11-18 10:15-10:55 UTC, L283-13): Jan 1957 SAMPLED — read No. 1 (1 Jan, pp. 1-2 only), No. 13 (pp. 1-2), No. 20 (pp. 1-2), No. 26 (31 Jan, all 4 pp.); NO 1 Mar 1957 reform announcement or advance notice in any page read. 22 January issues (Nos. 2-12, 14-19, 21-25) NOT read; Dec 1956 not started. Method note: IRBIS full-text search does NOT cover the 1957 newspaper PDFs — proved by control search 'Khraptsov' (a p.1 headline word in No. 26) returning only a 2020 collection; phrase searches ('chasovykh poyasov' 105 hits, earliest 1963; 'poyasnoe vremya' 39 hits) therefore cannot prove absence, and the viewer's in-document text search silently returns nothing on image-only PDFs. Follow-up leg L284-9 (complete the Jan sweep + Dec 1956)."
    ),
    "src_elib_altlib": (
        "\nUPDATE (mop-284 parent live browser, 2026-11-18 10:15-10:55 UTC, L283-13): Jan 1957 sampled via the 443 viewer (Nos. 1, 13, 20 pp. 1-2; No. 26 in full) — no reform item; 22 January issues unread, Dec 1956 not started (new leg L284-9). IRBIS full-text search does NOT cover the 1957 PDFs (control search proved it). See src_irbis64_altlib_viewer."
    ),
    "src_eastview_ondemand_cdsp": (
        "\nUPDATE (mop-284 parent live browser, 2026-11-18 10:15-10:55 UTC, L283-9): BLOCKED (sign-in) — the East View on-demand Sovetskaya Sibir publication page now redirects to https://on-demand.eastview.com/login; no saved login for eastview.com, nothing bought. NOTE: the sign-in wall now covers publication pages too, not just the CDSP No. 7 issue page (mop-283). The 'Issue count by year' table for 1957 could NOT be read. Do NOT retry the same URL expecting open contents; next step needs an East View account (parent decision)."
    ),
    "src_eastview_cdsp_no7": (
        "\nUPDATE (mop-284 Pass C, 2026-11-18 ~10:15 UTC, L274-6): UNCHANGED — no indexed No. 7 contents listing exists. Corroboration only: an Ohio thesis citation pins No. 7's date as 27 Mar 1957 (p. 28) — secondary, not the issue itself. The pp. 35-36 article still unidentified; UW Suzzallo print route still unverified at catalogue grade. East View issue page not retried (sign-in blocked mop-283)."
    ),
}

POST_RECONCILIATION = {
    "city_count_note": "832 cities on disk (excluding '_note'); registry 2171 -> 2181 (+10); 0 rows; validate 13/13; 0 merged-chain breaks.",
    "closed_legs_this_run": [
        "L283-1 (LoC guide — CLOSED-negative; dashboard returns only 5 modern republic-gazette rows)",
        "L283-2 (BL guide — CLOSED-negative; Anglophone-only, 16 countries)",
        "L283-5 (FLARE — CLOSED-negative; 'No Results Found' for all three titles)",
        "L283-6 + L281-4 (ANOM IREL searched; JO Dahomey 1955 = 0 reponses, JO Soudan 1956 = personal files only; ANB portal found, no JO Dahomey results)",
        "L282-5 + L283-4 (Amistad — CLOSED-negative; Tulane Primo holdings only 1973-1974, May 1970 NOT included)",
    ],
    "do_not_retry_accounting": "Coordinator's list: a 'CARRIED FORWARD: 506 entries' marker + 42 new entries (Pass A 8, Pass B 16, Pass C 7, parent 11). Running total: 506 + 42 = 548.",
    "parent_live_browser_folded": [
        "L283-13 Altaiskaya pravda Jan 1957 (browser-task:9ea77bc2-1dd8-5139-8ad6-1eb42669fccc, 10:15-10:55 UTC, 40 min, 10 legs total): SAMPLED — Nos. 1, 13, 20 (pp. 1-2) and No. 26 (all 4 pp.) read via the 443 IRBIS64+ viewer; NO reform item. 22 January issues unread, Dec 1956 not started (new leg L284-9). IRBIS full-text search proven NOT to cover the 1957 PDFs (control search 'Khraptsov').",
        "L283-9 East View Sovetskaya Sibir: BLOCKED (sign-in) — publication page now redirects to login; 'Issue count by year' table unread.",
        "L283-10 archportal.nso.ru: BLOCKED (DNS) in the live browser — DNS-dead in BOTH tiers.",
        "L283-11/L281-5 altarchives.ru + archiv.ab.ru: BLOCKED (DNS) in the live browser — DNS-dead in BOTH tiers (archiv.ab.ru worked in mop-280/281, so the failure may be environment-specific).",
        "L283-5 FLARE: DONE — 'No Results Found' for all three titles + controls; country list European. CLOSED-negative.",
        "L283-6/L281-4 ANOM IREL + ANB portal: DONE — IREL searched (JO Dahomey 1955 = 0; JO Soudan 1956 = 2 personal-file responses only; un-dated JO Dahomey = 9 responses, all 1890-1899); ANB portal dan.gouv.bj/recherche found, 'Journal officiel du Dahomey' = 'Aucun resultat trouve'. CLOSED.",
        "L283-4/L282-5 Tulane Primo: DONE — Amistad Le Temps du Niger holdings only 1973-1974; May 1970 NOT included. CLOSED-negative.",
        "L283-1 LoC guide: DONE — ArcGIS dashboard returns only 5 modern republic-gazette rows; no JO Soudan/Dahomey/JORN. CLOSED-negative.",
        "L283-2 BL guide: DONE — Anglophone-only PDF confirmed. CLOSED-negative.",
        "Leg 10 transport re-probes (10:53-10:54 UTC, 1 attempt each): poisk.ngonb.ru, astro.uni-altai.ru, archive.nso.ru, e-archive.nso.ru all DNS failures; guides.rusarchives.ru cert error PERSISTS (no Proceed option).",
        "Gmail check (2026-11-18 10:14 UTC): no ANB Benin reply yet (sent 13 Nov 2026; do NOT re-send). NEW: Daniel himself emailed MSU (Mr Ponder) on 2026-11-15 02:30 EST re microfilm 7036 reel contents — a live enquiry by Daniel on L282-1; await his reply, do not duplicate.",
    ],
    "registry_amended": list(NOTE_AMENDMENTS.keys()),
    "sources_registered": list(NEW_SOURCES.keys()),
}

CHANGELOG_ENTRY = """## [0.325.0] - 2026-11-18

Mop-up-284 (Rubtsovsk/Siberia + AOF open legs) via coordinator + 3 text-tier passes + 1 parent live-browser session + Gmail check, all primary/PD/facts-only. 832 cities (+0), 2181 sources (+10), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — AOF GUIDES CLOSED-NEGATIVE; AMISTAD CLOSED-NEGATIVE; KAYES CARTONS MAY HAVE BURNED IN 2020; JAN 1957 SAMPLED: (1) LoC Foreign Legal Gazettes dashboard returns only 5 modern republic-gazette rows (L283-1 closed-negative); BL 'African official publications' guide is Anglophone-only, 16 countries (L283-2 closed-negative, confirmed firsthand by Pass A + browser); FLARE returns 'No Results Found' for all three titles, country list European (L283-5 closed-negative). (2) ANOM IREL searched in the live browser (Anubis gate cleared automatically): JO Dahomey 1955 = 0 reponses; JO Soudan 1956 = 2 personal-file responses only; un-dated JO Dahomey = 9 responses, all 1890-1899. ANB portal FOUND (dan.gouv.bj/recherche) but 'Journal officiel du Dahomey' returns 'Aucun resultat trouve' — L281-4/L283-6 closed. (3) Amistad CLOSED-negative: Tulane Primo record shows Le Temps du Niger holdings only 1973-1974 — May 1970 NOT included (L282-5/L283-4). (4) Kayes cartons: DNAM site publishes archives@archivesmali.gouv.ml, and the 13 May 2020 Kayes prefecture fire means the 1D/3-7 JO Soudan 1955-1958 cartons' survival is UNKNOWN — new enquiry leg L284-1 (parent decision). Yale MS 1552 narrowed: Le Temps du Niger appears only as 1963 in accession 2010-M-077; only the unitemised 2015-M-001 folder could still hold May 1970 (L283-3). (5) Altaiskaya pravda Jan 1957 SAMPLED in the live browser (Nos. 1, 13, 20 pp. 1-2; No. 26 in full) — no reform item; 22 January issues unread, Dec 1956 not started (new leg L284-9); IRBIS full-text search proven NOT to cover the 1957 PDFs (control search 'Khraptsov'). (6) Siberia: AKUNB elib page says its Krasny Altay collection was supplemented from RSL microfilm — new leg L284-3; IAOO Omsk lists the 1959 Sibrevkom collection — new leg L284-5; alib.ru prices re-verified (GAAK guide 920 rub, Bakulin-Blinov 180/200 rub). (7) Gudok: UChicago lists 1918-2022 (vs 2018); CDL confirms UDB→Infoteka Oct 2026, Gudok not named — new leg L284-7; UNC Letopis' indexes both Gudok and Sovetskaya Rossiya, 1957 vol on microfilm — new leg L284-8. (8) East View sign-in wall now covers publication pages too (L283-9 blocked). (9) Gmail: no ANB Benin reply yet (do NOT re-send); Daniel himself emailed MSU (Mr Ponder) 15 Nov re microfilm 7036 reel contents — await his reply. Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still unencodable — no district-level witness. 49 open legs carried to mop-285. Findings: hidden_files/mop284-A/B/C-findings.json, mop284-summary.json, mop284-parent-addendum.json; encoder: tools/mop284_encode.py; summary builder: tools/mop284_build_summary.py.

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
        assert "UPDATE (mop-284" not in reg[key].get("note", ""), key
        reg[key]["note"] = reg[key].get("note", "") + update
    json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
    print(f"registry: {n_reg_before} -> {len(reg)} sources (+{len(NEW_SOURCES)}), {len(NOTE_AMENDMENTS)} notes amended")

    s = json.load(open(SUMMARY))
    s["post_reconciliation"] = POST_RECONCILIATION
    assert len(s["open_legs_mop285"]) == 49, len(s["open_legs_mop285"])
    assert len(s["do_not_retry"]) == 43, len(s["do_not_retry"])
    json.dump(s, open(SUMMARY, "w"), indent=1, ensure_ascii=False)
    print(f"summary: open legs {len(s['open_legs_mop285'])}; do_not_retry {len(s['do_not_retry'])} in-file")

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
    assert old.startswith("## [0.324.0]"), old[:40]
    with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
        f.write(CHANGELOG_ENTRY + old)
    print("CHANGELOG 0.325.0 prepended")


if __name__ == "__main__":
    main()
