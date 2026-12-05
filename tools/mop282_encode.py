#!/usr/bin/env python3
"""mop-up-282 encoder (parent).

- Registers 10 new sources in sources/registry.json (all lead-only /
  firsthand catalogue/service-page reads; 0 city rows this run — cities.json
  untouched). Amends 5 existing source notes with mop-282 results.
- Amends hidden_files/mop282-summary.json with post_reconciliation
  (parent live-browser + Gmail results folded in; the summary builder
  already carries the pass findings and leg updates).
- Regenerates ATTRIBUTIONS.md; prepends CHANGELOG 0.323.0.
- Does NOT touch research_progress.json (parent handles the lock) and
  does NOT touch cities.json (0 rows).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "..")
REG = os.path.join(DB, "sources", "registry.json")
SUMMARY = os.path.join(DB, "..", "hidden_files", "mop282-summary.json")
CITIES = os.path.join(DB, "data", "cities.json")

NEW_SOURCES = {
    "src_irbis64_altlib_viewer": {
        "title": "IRBIS64+ electronic-library viewer at irbis.akunb.altlib.ru (port 443) — Altaiskaya pravda 1957 issue pages",
        "url": "https://irbis.akunb.altlib.ru/cgi-bin/irbis64r_plus/cgiirbis_64_ft.exe",
        "license": "library digital collection; facts extracted only",
        "attribution": "Altai Regional Universal Scientific Library (AKUNB)",
        "note": "LEAD ONLY — read FIRSTHAND in the live browser (mop-up-282 parent, L272-1, 2026-11-18 04:15-04:59 UTC): the :81 file server (http://irbis.akunb.altlib.ru:81/pm/pm000035/1957NNN.pdf) is STILL dead (ERR_CONNECTION_REFUSED, http and https), BUT the same host is alive on port 443 — the IRBIS64+ interface (guest login works) and its page-by-page full-text viewer (document \\pm\\pm000035\\1957NNN.pdf) renders the Altaiskaya pravda issue pages. The /pm/ path on port 443 returns 404 (Apache 2.4.56); the 'Skachat polny tekst' CGI link only triggers a file download, not an in-browser PDF. ELIB full-text search does NOT index the 1957 newspaper OCR (control 'svininy 1957' failed to return No. 51, whose p. 3 headline it is) — keyword negatives prove nothing; evidence is visual reading. RESULT: Nos. 44-58, 60, 65, 76 read in full, No. 59 pp. 2-3 and No. 71 pp. 1, 3-4 read — NO 1 Mar 1957 reform coverage, Loktevsky district / Gornyak NOT named anywhere in the pages read (bounded negative: 13 gap issues 61-64, 66-70, 72-75 unread; No. 59 pp. 1, 4 and No. 71 p. 2 failed to load, blank pane). The 443 viewer is also a NEW untested route for Krasny Altay Nos. 94-99 (L267-1). No data ingested.",
        "id": "src_irbis64_altlib_viewer",
    },
    "src_unc_gudok_microfilm": {
        "title": "UNC University Libraries — Soviet newspapers guide (Gudok 1945–1988 on microfilm)",
        "url": "https://guides.lib.unc.edu/c.php?g=917121&p=9353136",
        "license": "library guide; facts extracted only",
        "attribution": "University of North Carolina Libraries",
        "note": "LEAD ONLY — search grade (mop-up-282 Pass A): 'Gudok (Gudok) ... 1945-1988 on microfilm via UNC University Libraries.' The 2 Mar 1957 issue falls inside the run. New microfilm leg L282-10: check the UNC catalogue record for the microfilm (reel/call number, completeness for Mar 1957), then a reading-room/ILL read of the 2 Mar 1957 issue for the time-zone map item — the parallel contemporary witness to Sovetskaya Rossiya 1 Mar 1957. Duke is UNC's partner for shorter runs. Toronto guide's Gudok 'online access' is the East View subscription route, not a new free route. No data ingested.",
        "id": "src_unc_gudok_microfilm",
    },
    "src_cdl_infoteka_move": {
        "title": "California Digital Library — 'Titles Moving from East View to Infoteka' (Oct 2026)",
        "url": "https://cdlib.org/cdlinfo/2026/11/16/titles-moving-from-east-view-to-infoteka/",
        "license": "library news page; facts extracted only",
        "attribution": "California Digital Library",
        "note": "LEAD ONLY — read via search rendering (mop-up-282 Pass A): 'As of October 2026, Russian & Belarusian resources from East View's UDB platform (dlib.eastview.com) have moved to a new provider, Infoteka (online.infoteka.com).' Gudok is NOT named in the CDL systemwide list and the East View complete migration list is text-tier unreadable, so Gudok's migration status is UNCONFIRMED. Relevant to L274-3 (Gudok access route) and to the East View on-demand CDSP route. No data ingested.",
        "id": "src_cdl_infoteka_move",
    },
    "src_iucat_jo_aof": {
        "title": "IUCAT — Journal officiel de l'Afrique occidentale française (microfilm, ACRPP 1968, OCoLC 47007263)",
        "url": "https://iucat.iu.edu/catalog/6859344/librarian_view",
        "license": "library catalogue record; facts extracted only",
        "attribution": "Indiana University Libraries",
        "note": "LEAD ONLY — read via search rendering (mop-up-282 Pass B): 'Journal officiel de l'Afrique occidentale française', microfilm Paris A.C.R.P.P. 1968, 35mm reels, OCoLC 47007263, IU call Microfilm LL 02078 / KRS1.5 .F74; LC holds the same class. Holdings shown include 1951 July-Dec; whether 1955 is held is UNCONFIRMED. The Dahomey +1 instrument could have been published at federal (JO AOF) level or cross-referenced there — the 1912 adoption instrument was an AOF-level arrete (No 1077, Dakar). Gallica JO AOF coverage is only 1946 (4 nos.) / 1947 (17 nos.) — no 1955 digitised JO AOF. New leg L282-2. No data ingested.",
        "id": "src_iucat_jo_aof",
    },
    "src_libris_temps_niger_2254090": {
        "title": "LIBRIS 2254090 — Le Temps du Niger (Nordiska Afrikainstitutet holdings)",
        "url": "https://libris.kb.se/bib/2254090",
        "license": "library catalogue record; facts extracted only",
        "attribution": "LIBRIS (National Library of Sweden)",
        "note": "LEAD ONLY — LOADED firsthand (mop-up-282 Pass B, crawled 2025-11-30): 'Le Temps du Niger, quotidien républicain d'information', held at Nordiska Afrikainstitutets bibliotek ONLY. Holdings: 'Per Temps — Bestånd: No 1258-1739 (1964-1966)' and 'Bestånd: No 1-3023 (1966-1973)'. Successor: Le Sahel. No digitised copy indicated; 'Fjärrlåna/beställ' (ILL/order) offered. The May 1970 issues fall inside No 1-3023 (1966-1973). NAI remains the only confirmed May-1970 holding outside Niger (NAI itself replied 16 Nov 2026 that it holds NO Apr/May 1970 issues — the LIBRIS run is the print holding, not a digitised one; the NAI article-copy route is CLOSED, mop-280). WorldCat search for Le Temps du Niger: NO WorldCat record surfaced (search-grade negative). No data ingested.",
        "id": "src_libris_temps_niger_2254090",
    },
    "src_lefebvre_niger_archives_2006": {
        "title": "Lefebvre, 'Archives et centres documentaires au Niger', Afrique & histoire 2006/1, vol. 5, pp. 175-183",
        "url": "https://shs.cairn.info/article/AFHI_005_0175/pdf?lang=fr",
        "license": "journal article (Cairn); facts extracted only",
        "attribution": "Lefebvre / Afrique & histoire (Cairn.info)",
        "note": "LEAD ONLY — re-confirmed (mop-up-282 Pass B): Archives nationales du Niger (Niamey) holds ~1030 periodical titles including Le Temps du Niger, plus a large JO collection (France, AOF, post-independence African states). Reading-room only; no email route established. New leg L282-9 (in-person confirmation that the JO collection includes JORN 1970 and the Le Temps du Niger run is complete for May 1970). No data ingested.",
        "id": "src_lefebvre_niger_archives_2006",
    },
    "src_amistad_temps_niger": {
        "title": "Amistad Research Center newsletter — newspaper holdings incl. Le Temps du Niger",
        "url": "http://archive.constantcontact.com/fs104/1101492877409/archive/1121118713848.html",
        "license": "newsletter; facts extracted only",
        "attribution": "Amistad Research Center (Tulane University)",
        "note": "LEAD ONLY — read firsthand (mop-up-282 Pass B): 'Newspaper titles at the Center are international in scope... Examples include Burkina Faso's Carrefour Africain and Niger's Le Sahel and Le Temps du Niger'. Dates/years held NOT stated; no catalogue record surfaced. New leg L282-5: query the Tulane library catalogue / Amistad finding aids for dates held — is May 1970 included? Reading-room / scan request route. No data ingested.",
        "id": "src_amistad_temps_niger",
    },
    "src_lesahel_temps_niger_1970": {
        "title": "Le Sahel (ONEP) — Le Temps du Niger issues of 29 Jan / 24 Feb / 4 Apr 1970 quoted",
        "url": "https://www.lesahel.org/chronique-du-lundi-interrogeons-lhistoire/",
        "license": "news site; facts extracted only",
        "attribution": "Office National d'Édition et de Presse (ONEP, Niger)",
        "note": "LEAD ONLY — read firsthand (mop-up-282 Pass B): lesahel.org (ONEP's own site) articles quote Le Temps du Niger issues of 29 Jan 1970, 24 Feb 1970 and 4 Apr 1970 with front-page headlines ('Le Général Gowon félicite notre pays', 4 Apr 1970). ONEP journalists evidently work from the back run in Niamey — archive access PROVEN in use. No digitised back-issue archive on lesahel.org surfaced. New leg L282-8 (ONEP enquiry route for a May 1970 look-up or scan; sub-leg: Direction régionale des Archives de Diffa holds the run, in-person). No data ingested.",
        "id": "src_lesahel_temps_niger_1970",
    },
    "src_ials_flare": {
        "title": "IALS FLARE (Foreign Official Government Gazettes) database",
        "url": "https://resources.ials.sas.ac.uk/",
        "license": "library database; facts extracted only",
        "attribution": "Institute of Advanced Legal Studies (IALS)",
        "note": "LEAD ONLY — search grade (mop-up-282 Pass B): FLARE describes itself as searchable by title/country with UK print-holding classmarks and links to digitised versions — NOT indexed by title in the search engine, so no JO Soudan/Dahomey/Niger record could be verified in the text tier. New untested catalogue leg L282-6. Exact entry-page URL was not captured in the findings — capture it when the leg is worked. No data ingested.",
        "id": "src_ials_flare",
    },
}

NOTE_AMENDMENTS = {
    "src_elib_altlib": (
        "\nUPDATE (mop-282 Pass A, 2026-11-18 04:15-04:16 UTC): TEXT-TIER RECON COMPLETE — elib.altlib.ru loads in the text tier; the 1957 year page renders the full issue list — Feb No. 27-50, Mar No. 51-76 (leg's ~44-76 corrected); 1 Mar 1957 = No. 51, 2 Mar = No. 52. Individual issue links are NOT exposed as outlinks in the text-tier rendering, so the text tier cannot open an issue. Collection page: 'Kollektsiya soderzhit 28 dokumentov; nomera gazety Golos truda za 1917-1918 gg., nomera gazety Altaiskaya pravda za 1937-2026 gg.'"
        "\nUPDATE (mop-282 parent live browser, 2026-11-18 04:15-04:59 UTC, L272-1): Altaiskaya pravda Feb-Mar 1957 READ — Nos. 44-58, 60, 65, 76 in full, No. 59 pp. 2-3 and No. 71 pp. 1, 3-4, via the port-443 IRBIS64+ viewer (see src_irbis64_altlib_viewer). NO 1 Mar 1957 reform coverage; Loktevsky district / Gornyak NOT named anywhere in the pages read (bounded negative: 13 gap issues 61-64, 66-70, 72-75 unread; No. 59 pp. 1, 4 and No. 71 p. 2 failed to load). ELIB search does NOT index the 1957 OCR. Leg L272-1 NARROWED, not closed."
    ),
    "src_geneanet_jo_soudan": (
        "\nUPDATE (mop-282 Pass B, 2026-11-18 ~04:20 UTC): TEXT TIER EXHAUSTED. The library search (en.geneanet.org/fonds/bibliotheque/?go=1&nom=...) DOES accept arbitrary text in nom= and searches the OCR of the indexed press: nom=Bamako returns 849 results incl. JO Soudan 1938/12/15 and 1947/03/15 hits; nom=arrete 8,326+ results. nom='heure legale' returns exactly 4 results library-wide, NONE from JO Soudan (La Presse 28 May 1916; L'Action francaise 8 Sep 1916; Annuaire de legislation etrangere 1921 and 1929) — search-grade negative for the phrase in the Geneanet-indexed JO Soudan OCR (caveat: OCR errors could hide occurrences; a decree could phrase the change without either term). nom='fuseau horaire' returns 0 free results. Control query nom='zzzqqqx' returns the IDENTICAL page ('No individuals were found matching your criteria. Results are however available with the Premium options'), proving the Premium message is generic upsell, not evidence of hidden hits. No title/issue-list browse in the text tier (presse-category browse without nom= returns HTTP 400). Page images are Premium-only: every JO Soudan result ends 'Document reserved for Premium members'. Successor leg L282-3 (Geneanet Premium live-browser read of 1956/01/06 + 1956/01/10; subscription is a parent decision)."
    ),
    "src_crl_314531": (
        "\nUPDATE (mop-282 Pass B, 2026-11-18 ~04:16 UTC): IDENTIFIED as a digitised inventory of PHYSICAL cartons. Record page itself is JS-only (HTTP 202 empty body — do NOT re-open; use the files/*.pdf URLs, which render text). Inventory file 028.pdf read firsthand (https://digitalcollections.crl.edu/nanna/record/314531/files/028.pdf): cartons 1D/3-5 through 1D/3-10. Inventory file 027.pdf read firsthand (files/027.pdf): cartons 1D/3-1 through 1D/3-4 + Assemblee territoriale 1956 material (3D/6). Carton 1D/3-7 holds JO Soudan Francais (1955-1958), JO Federation du Mali (1959), Bulletin officiel de l'administration generale des services du Ministere de la France d'Outre-Mer (1955-1960), JO de la Republique Soudanaise (juillet 1960) — the full Jan-Feb 1956 window. Adjacent: 1D/3-4 holds JO Soudan francais (1938-1956) and (1955-1956); 1D/3-3 holds JO Soudan Francais (1956-1959) and JO AOF (1942-1958); 1D/3-6 holds (1937-1951); 1D/3-5 holds (1950-1959). The inventory also lists non-gazette material (cercle correspondence, Fort de Medine, electoral registers, Assemblee territoriale 1956 sessions, 'Historique du canton du Sero') — a physical colonial-administration archive, not a gazette collection per se. Collection name ('nanna') and physical holding repository NOT identified: 'nanna' is the CRL digitalcollections platform path shared by many unrelated records; inventory PDFs carry no collection title header in extracted text. Successor leg L282-7 (identify the holding repository + consult/copy route — CRL enquiry or CRL catalogue record)."
    ),
    "src_oldnews_gazettes": (
        "\nUPDATE (mop-282 Pass B, 2026-11-18 ~04:20 UTC): PAYWALL PINNED. Soudan page opened firsthand (https://www.oldnews.com/en/newspapers/mali/bamako/bamako/journal-officiel-du-soudan-francais) and Niger page (https://www.oldnews.com/en/newspapers/burkina-faso/centre/ouagadougou/journal-officiel-du-niger): search form + AI prose only; no issue list, no year breakdown, no result counts beyond the prose claim. Paywall CONFIRMED via MyHeritage wiki/blog: searching the index is free; viewing/downloading pages needs a subscription — OldNews Pro $99/year with 7-day free trial; MyHeritage Omni $399/year includes OldNews. No account held; nothing trialled (parent decision). Scan counts (9,011 Soudan; 1,584 Niger) repeated verbatim but still UNVERIFIED. NO OldNews Journal Officiel du Dahomey title page exists in the search index (search-grade negative). Side discovery: OldNews also carries JO du Haut-Senegal-Niger (1,317 scans from 1919) and JO de la Guinee Francaise (13,832 scans from 1901) — not our brackets. Successor leg L282-4 (OldNews Pro 7-day trial live-browser test; trial/subscription is a parent decision)."
    ),
    "src_msu_jo_dahomey_7036": (
        "\nUPDATE (mop-282 Pass B, 2026-11-18 ~04:20 UTC): re-found independently and re-verified firsthand — MSU LibGuide Benin section still lists 'Dahomey. Journal officiel de la Republique du Dahomey. 7036 Microfilm (1894-1955)'. The run ENDS 1955 — the Aug-Dec 1955 window is at the very end of the run; whether Dec 1955 issues are included is UNCONFIRMED (open question for leg L282-1). No separate MSU catalogue record surfaced for 7036. Same MSU guide: NO JO Soudan, NO JO Niger, NO Le Temps du Niger at MSU; Mali section lists only L'Essor (Bamako) 1961-1979 on microfilm 11188."
    ),
    "src_uw_cdsp": (
        "\nUPDATE (mop-282 Pass C, 2026-11-18 04:17 UTC): print target VERIFIED FIRSTHAND in the text tier at GUIDE GRADE — UW Libraries newspaper-indexes guide, http://depts.washington.edu/mcnews/indexes/news.cgi, L399-403: 'Current Digest of the Soviet Press. 1949-1992. Call number 947.08 CU located in Suzzallo Periodical Stacks. Indexes selected articles from the Soviet Union press. In English.' CAVEAT: this is the UW Libraries newspaper-indexes guide, not the UW Libraries catalogue (search.lib.washington.edu) record itself — a site:search.lib.washington.edu 'Current Digest of the Soviet Press' search returned NO results, so the catalogue record is not search-indexed and was not read. Print target verified at guide grade; a catalogue-record read still needs the live browser."
    ),
}

POST_RECONCILIATION = {
    "city_count_note": "832 cities on disk (excluding '_note'); registry 2158 -> 2167 (+9); 0 rows; validate 13/13; 0 merged-chain breaks.",
    "closed_legs_this_run": [],
    "do_not_retry_accounting": "Coordinator's list: a 'CARRIED FORWARD: 408 entries' marker + 46 new entries (Pass A 14, Pass B 12, Pass C 16, parent 4) = 47 in-file entries. Running total: 408 + 46 = 454.",
    "parent_live_browser_folded": [
        "L272-1 Altaiskaya pravda read (browser-task:58ed4e4a-d2ed-56a4-b643-69b59fa396dc, 04:15-04:59 UTC, 44 min): VERIFIED NEGATIVE (bounded) — Nos. 44-58, 60, 65, 76 read in full via the NEW port-443 IRBIS64+ viewer (guest login; :81 file server still ERR_CONNECTION_REFUSED); No. 59 pp. 2-3 and No. 71 pp. 1, 3-4 read; no 1 Mar 1957 reform coverage, Loktevsky district / Gornyak not named anywhere in the pages read. 13 gap issues (61-64, 66-70, 72-75) unread; No. 59 pp. 1, 4 and No. 71 p. 2 failed to load (blank pane). ELIB search does not index the 1957 OCR (control 'svininy 1957' failed to return No. 51). No. 76 dateline is 31 Mar though the elib index lists 30 Mar. L272-1 NARROWED, not closed.",
        "Gmail check (2026-11-18 ~04:30 UTC): no ANB Benin reply yet (sent 13 Nov 2026; replies take weeks; do NOT re-send). Only message in the query window is the known NAI reply of 16 Nov 2026 (route CLOSED in mop-280).",
    ],
    "registry_amended": list(NOTE_AMENDMENTS.keys()),
    "sources_registered": list(NEW_SOURCES.keys()),
}

CHANGELOG_ENTRY = """## [0.323.0] - 2026-11-17

Mop-up-282 (Rubtsovsk/Siberia + AOF open legs) via coordinator + 3 text-tier passes + 1 parent live-browser session + Gmail check, all primary/PD/facts-only. 832 cities (+0), 2167 sources (+9), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — ALTAISKAYA PRAVDA 1957 READ: NO REFORM COVERAGE; IRBIS VIEWER ON PORT 443 WORKS: (1) L272-1 VERIFIED NEGATIVE (bounded) in the live browser: Altaiskaya pravda Nos. 44-58, 60, 65, 76 read in full (all 4 pages), No. 59 pp. 2-3 and No. 71 pp. 1, 3-4 read — NO 1 Mar 1957 time-zone reform item in any page read, Loktevsky district / Gornyak NOT named anywhere. BREAKTHROUGH: the :81 file server is still dead (ERR_CONNECTION_REFUSED), but the same host serves the IRBIS64+ viewer on port 443 (guest login, page-by-page viewer renders the issues) — the working route for the 13 unread gap issues (61-64, 66-70, 72-75) and the 3 failed pages (59 pp. 1, 4; 71 p. 2), and a new untested route for Krasny Altay Nos. 94-99 (L267-1). ELIB full-text search does NOT index the 1957 OCR (control 'svininy 1957' failed to return No. 51) — keyword negatives prove nothing; the evidence is the visual reading. The announcement, if printed at all, is not in the 21 Feb-10 Mar window; a Jan 1957 (or 1956) issue is the remaining possibility. (2) AOF: Geneanet text tier EXHAUSTED ('heure légale' 4 hits library-wide, 0 JO Soudan; 'fuseau horaire' 0; page images Premium-only — new leg L282-3); OldNews paywall pinned (Pro $99/yr, 7-day trial; scan counts unverified; no Dahomey title page — L282-4); CRL 314531 identified as a digitised inventory of PHYSICAL cartons (1D/3-7 = JO Soudan 1955-1958, the Jan-Feb 1956 window; repository unpinned — L282-7); LIBRIS loads (NAI Le Temps du Niger 1966-1973 confirmed incl. May 1970); new holdings: Amistad (L282-5), ONEP/Diffa (L282-8), MSU JO Dahomey microfilm 1894-1955 (L282-1), JO AOF 1955 microfilm at IU/LC (L282-2), IALS FLARE (L282-6). (3) CDSP: UW Suzzallo print target verified at guide grade (947.08 CU, 1949-1992); East View issue page still shell-only; no WorldCat/HathiTrust digitised copy. (4) Catalogues still dead: GPNTB both hosts, RGO both hosts, Google Books API still 429; Gudok NOT in the Global Press Archive; East View UDB Russian titles moved to Infoteka (Oct 2026, Gudok migration unconfirmed) — new UNC Gudok microfilm leg (L282-10, 1945-1988). (5) Gmail: no ANB Benin reply yet (do NOT re-send). Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still unencodable — no district-level witness. 41 open legs carried to mop-283. Findings: hidden_files/mop282-A/B/C-findings.json, mop282-summary.json, mop282-parent-addendum.json; encoder: tools/mop282_encode.py; summary builder: tools/mop282_build_summary.py.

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
        assert "UPDATE (mop-282" not in reg[key].get("note", ""), key
        reg[key]["note"] = reg[key].get("note", "") + update
    json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
    print(f"registry: {n_reg_before} -> {len(reg)} sources (+{len(NEW_SOURCES)}), {len(NOTE_AMENDMENTS)} notes amended")

    s = json.load(open(SUMMARY))
    s["post_reconciliation"] = POST_RECONCILIATION
    assert len(s["open_legs_mop283"]) == 41, len(s["open_legs_mop283"])
    assert len(s["do_not_retry"]) == 47, len(s["do_not_retry"])
    json.dump(s, open(SUMMARY, "w"), indent=1, ensure_ascii=False)
    print(f"summary: open legs {len(s['open_legs_mop283'])}; do_not_retry {len(s['do_not_retry'])} in-file")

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
    assert old.startswith("## [0.322.0]"), old[:40]
    with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
        f.write(CHANGELOG_ENTRY + old)
    print("CHANGELOG 0.323.0 prepended")


if __name__ == "__main__":
    main()
