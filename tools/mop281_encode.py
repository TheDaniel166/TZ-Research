#!/usr/bin/env python3
"""mop-up-281 encoder (parent).

- Registers 10 new sources in sources/registry.json (all lead-only /
  firsthand catalogue/service-page reads; 0 city rows this run — cities.json
  untouched). Amends 2 existing source notes with mop-281 results.
- Amends hidden_files/mop281-summary.json with post_reconciliation
  (parent live-browser + Gmail results folded in; the summary builder
  already carries the pass findings and leg updates).
- Regenerates ATTRIBUTIONS.md; prepends CHANGELOG 0.322.0.
- Does NOT touch research_progress.json (parent handles the lock) and
  does NOT touch cities.json (0 rows).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "..")
REG = os.path.join(DB, "sources", "registry.json")
SUMMARY = os.path.join(DB, "..", "hidden_files", "mop281-summary.json")
CITIES = os.path.join(DB, "data", "cities.json")

NEW_SOURCES = {
    "src_gaak_r834_op5": {
        "title": "State Archive of Altai Krai (GAAK), fond R-834, Opis 5 (1942–1962) — scanned PDF inventory",
        "url": "https://www.archiv.ab.ru/files/inventory/%D0%A0834-5.pdf",
        "license": "Russian state archive inventory; facts extracted only",
        "attribution": "State Archive of Altai Krai (GAAK)",
        "note": "LEAD ONLY — read FIRSTHAND in the live browser (mop-up-281 parent, L280-1, 2026-11-18 01:15-01:30 UTC): 46 pages. Cover: 'Фонд № 834 / Опись № 5 / Документов постоянного хранения / за 1942–1962 гг.' and 'На 44 листах' — the portal table says 1942–1965 (discrepancy; last delo seen dated 1961). The whole opis (delo 1–381) is AWARDS material (protocols/decisions on awarding orders and medals); no '1957 год' section heading; NO delo concerning the 1 Mar 1957 time-zone reform found in a sampled visual scan of all 46 pages (tops read at pp. 1, 5, 8, 10, 13, 15, 18, 21, 23, 26, 28, 31, 34, 36, 39, 41, 44, 46). Portal case-title search 1957 'поясное время' / 'часовых поясов': 0 records each. CAVEAT: sampled scan, not a line-by-line OCR read (scanned images, no text layer). Leg L280-1 CLOSED at sampled-scan grade; remaining R-834 opisi covering 1957 are Op. 8 (1949–1973), Op. 11 (1938–2008), Op. 12 (1938–1980), Op. 13 (1936–2008) — new leg L281-5. No data ingested.",
        "id": "src_gaak_r834_op5",
    },
    "src_hathitrust_jorn_102467595": {
        "title": "HathiTrust catalogue record 102467595: Journal officiel de la République du Niger (Published 1950, Author Niger)",
        "url": "https://catalog.hathitrust.org/Record/102467595",
        "license": "library catalogue record; facts extracted only",
        "attribution": "HathiTrust",
        "note": "LEAD ONLY — opened FIRSTHAND in the live browser (mop-up-281 parent, L280-3, 2026-11-18 01:15-01:30 UTC; JS catalogue app rendered after ~20–25 s). Record fields: Title 'Journal officiel de la République du Niger.'; 'Previous Title: Journal officiel du Niger'; 'Corporate Author: Niger.'; 'Language: French'; 'Published: Porto-Novo : Impr. officielle du Dahomey'; Notes: 'Published: Niamey : Impr. générale du Niger, 1963-<1964>; Niamey : Impr. nationale du Niger, <1987- ; for <1995-2006>: Direction du Journal officiel. Has supplements and special issues numbered within each year.'; 'Physical Description: v. ; 34 cm.' HOLDINGS: exactly ONE item row — 'Limited (search only) INDEX: yr.1971 mi.Index', Original Source University of California. NO 1970 volumes in this record at all; no item Full View. The HathiTrust route for the Apr–May 1970 western-Niger GMT→+1 instrument is DEAD. Record 008560450 remains the JORF false positive — do not cite it as a JORN holding. No data ingested.",
        "id": "src_hathitrust_jorn_102467595",
    },
    "src_cinii_jorn_acrpp": {
        "title": "CiNii Books records for Journal officiel de la République du Niger / Journal officiel du Niger (A.C.R.P.P. microfilm ed. 1972)",
        "url": "https://ci.nii.ac.jp/ncid/AA12067751",
        "license": "library catalogue records; facts extracted only",
        "attribution": "CiNii Books (National Institute of Informatics, Japan)",
        "note": "LEAD ONLY — search grade (mop-up-281 Pass C): NCID AA12067751, Journal officiel de la République du Niger, A.C.R.P.P. microfilm ed. 1972, 25e année no 345 (31 déc. 1958)-, sole Japanese holding Meiji University Library 1958–1959 only. NCID AA12067591, Journal officiel du Niger, A.C.R.P.P. microfilm ed. 1972, 1er année no 1 (1er janv. 1933)-2e année no 38 (15 juil. 1934), Meiji 1933–1934 only. The ACRPP microfilm series is the 1970-volumes format, but no holder beyond 1959 was found; BnF print FOL-O3W-149 (1959–1977) remains the print leg. ISSN 1729-6358 and twice-monthly (1st and 15th) publication are Wikipedia-lead only, not data. No data ingested.",
        "id": "src_cinii_jorn_acrpp",
    },
    "src_geneanet_jo_soudan": {
        "title": "Geneanet library — Journal officiel du Soudan français (OCR-indexed issues)",
        "url": "https://www.geneanet.org/archives/",
        "license": "commercial genealogy library; facts extracted only",
        "attribution": "Geneanet",
        "note": "LEAD ONLY — verified FIRSTHAND in the text tier (mop-up-281 Pass C; the mop-230 lead, premium-gated): Geneanet's library surname-search page renders with OCR snippets for Journal officiel du Soudan français issues 1933/01/08, 1947/01/03, 1949/09/15, 1953/01/05, 1954/01/01, 1954/01/15, 1956/01/06, 1956/01/10, 1956/08/15, 1956/10/15, 1956/11/15, 1957/01/02, 1957/02/15 — the bracket window (to 1956-02-25) is indexed. The interface is surname-based (nom=); no keyword or 'heure légale' search is available through it in the text tier, and page-image access / paywall status is untested. Live-browser leg L281-1 must test keyword/full-text search or Premium page-image access and read the Jan–Feb 1956 issues for the French Sudan return instrument. Exact Geneanet title-page URL was not captured in the findings — capture it in L281-1. No data ingested.",
        "id": "src_geneanet_jo_soudan",
    },
    "src_crl_314531": {
        "title": "Center for Research Libraries (CRL) digitalcollections record 314531 — carton inventory (JO Soudan français)",
        "url": "https://digitalcollections.crl.edu/",
        "license": "library collection inventory; facts extracted only",
        "attribution": "Center for Research Libraries",
        "note": "LEAD ONLY — read FIRSTHAND (mop-up-281 Pass C): record 314531, file 028.pdf, a carton inventory listing Journal officiel du Soudan français (1937–1951) in Carton 1D/3-6, Journaux officiels du Soudan français et de la Fédération du Mali (1950–1959) in 1D/3-5, and Journal officiel du Soudan Français (1955–1958) in Carton 1D/3-7 — the bracket window (to 1956-02-25) falls inside 1D/3-7. The collection itself is unidentified ('nanna' collection); whether the cartons are physical, microfilm or digitised is unknown. New print leg L281-3: identify the collection, confirm the cartons' format, and how to consult/copy the Jan–Feb 1956 issues. Exact record-page URL was not captured in the findings — capture it in L281-3. NOTE: the CRL digitised-gazette programme does NOT cover Niger (IALS guide: ten countries, Niger not among them), so there is no CRL digitised JORN route. No data ingested.",
        "id": "src_crl_314531",
    },
    "src_oldnews_gazettes": {
        "title": "OldNews (MyHeritage) — Journal Officiel du Niger / Journal Officiel du Soudan Français title pages",
        "url": "https://www.myheritage.com/old-news/",
        "license": "commercial newspaper service; facts extracted only",
        "attribution": "MyHeritage / OldNews",
        "note": "LEAD ONLY — title pages opened FIRSTHAND (mop-up-281 Pass C): Journal Officiel du Niger, scans starting 1938, 1,584 scans; Journal Officiel du Soudan Français, scans including 1925, 9,011 scans. Both pages render only a search form plus AI-generated prose containing FALSE claims (Niger gazette described as based in Ouagadougou, established 1963; Soudan described as founded in 1972). The text tier cannot use the search form. Treat scan counts as unverified leads and the prose as unreliable. Live-browser leg L281-2 must test whether the search returns 1970 / 1956 / 1955 issues and whether access is paywalled. No OldNews Dahomey title page surfaced at search grade. Exact title-page URLs were not captured in the findings — capture them in L281-2. No data ingested.",
        "id": "src_oldnews_gazettes",
    },
    "src_anom_bibnum": {
        "title": "ANOM Bibliothèque numérique — Journaux officiels list (Archives nationales d'outre-mer)",
        "url": "https://anom.archivesnationales.culture.gouv.fr/",
        "license": "French public archive site; facts extracted only",
        "attribution": "Archives nationales d'outre-mer (ANOM)",
        "note": "LEAD ONLY — read FIRSTHAND (mop-up-281 Pass C): the Bibliothèque numérique Journaux officiels list is Gallica links only — Empire français, Afrique équatoriale française, Algérie, Congo et Moyen Congo, Guadeloupe, Martinique, Guyane française, Inde, Indochine, Madagascar, Réunion, Nouvelle-Calédonie, Océanie. NO AOF, NO Dahomey, NO Soudan, NO Niger. ANOM offers no digitised JO for any of the three brackets. The ANOM catalogue host (anom.archivesnationales.culture.gouv.fr) is Anubis bot-gated in the text tier; IREL catalogue search is a live-browser leg (L281-4). The ANOM Afrique press list (411 lines, read firsthand) holds no JO du Dahomey / Soudan / Niger — its single Journal officiel hit is a Dahomey party paper, L'Opinion du pays (GPEE, 1955–1956, BIB SOMPOM B295). No data ingested.",
        "id": "src_anom_bibnum",
    },
    "src_uw_cdsp": {
        "title": "University of Washington Libraries — Current Digest of the Soviet Press holding (Suzzallo Periodical Stacks, 947.08 CU)",
        "url": "https://depts.washington.edu/",
        "license": "library catalogue/guide; facts extracted only",
        "attribution": "University of Washington Libraries",
        "note": "LEAD ONLY — search grade (mop-up-281 Pass B): 'Current Digest of the Soviet Press. 1949-1992. Call number 947.08 CU located in Suzzallo Periodical Stacks' (depts.washington.edu newspaper-indexes guide). A concrete print/ILL target for a readable copy of CDSP No. 7 (27 Mar 1957), in addition to the East View on-demand purchase route (parent decision) and the Harvard DCC 'Access through East View' entry. Indiana University guide confirms the East View full-text archive runs 1949–present (already known). Exact guide-page URL was not captured in the findings — capture it when the print/ILL route is pursued. No data ingested.",
        "id": "src_uw_cdsp",
    },
    "src_rgo_library_shokalsky": {
        "title": "Russian Geographical Society (RGO) digital library / library catalogue (elib.rgo.ru)",
        "url": "https://elib.rgo.ru/",
        "license": "library catalogue; facts extracted only",
        "attribution": "Russian Geographical Society",
        "note": "LEAD ONLY — transport-blocked in the text tier (mop-up-281 Pass A, 2026-11-18 01:17 UTC): https://elib.rgo.ru/ is DNS-unresolvable here (1 attempt, spent). The route is real — the Harvard DCC guide confirms the RGO e-library exists at elib.rgo.ru with an electronic catalogue — and it is the most promising unsearched catalogue for the Shokalsky 1925 booklet 'Poyasnoe vremya': the RGO library holds Shokalsky's 13,000-item personal library (rgo.ru). Retry only when elib.rgo.ru resolves; a live-browser probe is the next step. No data ingested.",
        "id": "src_rgo_library_shokalsky",
    },
    "src_elib_altlib": {
        "title": "Electronic Library of Altai (elib.altlib.ru) — Altaiskaya pravda newspaper collection",
        "url": "https://elib.altlib.ru/",
        "license": "library digital collection; facts extracted only",
        "attribution": "Altai Regional Universal Scientific Library (AKUNB)",
        "note": "LEAD ONLY — LOADED in the live browser (mop-up-281 parent, 2026-11-18 01:15-01:30 UTC): home page of 'Постоянная Алтая / Электронная библиотека Алтая' (Altai Regional Universal Scientific Library named V. Ya. Shishkov, Barnaul, ul. Molodezhnaya 5) rendered with its collections, including 'Алтайская правда, газета'; a 'Новое на сайте' note lists 2026 Apr–Jun issues. No newspaper issue was opened or read in this session. The elib.altlib.ru load makes L272-1 (read the Feb–Mar 1957 Altaiskaya pravda issues, Nos. ~44–76, for the 1 Mar 1957 reform coverage — the Rubtsovsk/Loktevsky change-list test) ACTIONABLE in a live-browser session next run. No data ingested.",
        "id": "src_elib_altlib",
    },
}

NOTE_AMENDMENTS = {
    "src_archiv_ab_ru": (
        "\nUPDATE (mop-281 parent, 2026-11-18 01:15-01:30 UTC, live browser): "
        "R-834 Op. 5 PDF read firsthand (46 pp., "
        "https://www.archiv.ab.ru/files/inventory/Р834-5.pdf): cover "
        "'Фонд № 834 / Опись № 5 / Документов постоянного хранения / за "
        "1942–1962 гг.' (portal table says 1942–1965 — discrepancy; last delo "
        "seen dated 1961). The whole opis (delo 1–381) is AWARDS material; no "
        "'1957 год' section heading; NO Feb–Mar 1957 time-zone decision delo "
        "found in a sampled visual scan of all 46 pages. Portal case-title "
        "search 1957 'поясное время' / 'часовых поясов': 0 records each. "
        "Leg L280-1 CLOSED at sampled-scan grade (caveat: sampled scan, not a "
        "line-by-line OCR read). Remaining R-834 opisi covering 1957: Op. 8 "
        "(1949–1973), Op. 11 (1938–2008), Op. 12 (1938–1980), Op. 13 "
        "(1936–2008) — new leg L281-5. Source registered for the Op. 5 PDF: "
        "src_gaak_r834_op5."
    ),
    "src_eastview_cdsp_no7": (
        "\nUPDATE (mop-281 Pass B, 2026-11-18 01:15 UTC, text tier): the issue "
        "page renders ONLY the 25-line site shell in the text tier — no issue "
        "metadata block, no article list, no page/word counts, no prices. "
        "Article identification is NOT possible in the text tier; do not "
        "re-open expecting article contents. L280-6 is now LIVE-BROWSER ONLY: "
        "paginate the 5 article pages (20 per page) and identify the article "
        "covering pp. 35–36 — the 1 Mar 1957 Sovetskaya Rossiya item. Prices "
        "pinned ($14/article, $41/whole issue); purchase is a PARENT DECISION; "
        "do not buy."
    ),
}

POST_RECONCILIATION = {
    "note": "Parent reconciliation (2026-11-18 ~01:45 UTC): the coordinator's summary already folds in all three text-tier passes; this post-reconciliation folds in the one parent live-browser task (R-834 Op. 5 + HathiTrust JORN + transport re-probe + elib.altlib.ru load check) and the parent Gmail check (no ANB Benin reply yet; do NOT re-send). Nothing was pending at reconciliation. City count on disk is 832 (excluding the '_note' key) — the coordinator's '833 cities' counts the _note key, as in mop-273/275/276/277/278/279/280; disk is authoritative.",
    "parent_live_browser_folded": [
        "R-834 Op. 5 + HathiTrust JORN + transport + elib.altlib.ru (browser-task:996c49a7-eda5-521b-952a-76623de9b442, 01:15-01:30 UTC, 14 min): (1) R-834 Op. 5 PDF read firsthand (46 pp.) — cover 1942–1962 (table's 1942–1965 wrong); whole opis awards material, no 1957 section, no time delo (sampled scan); case-title searches 1957 0 records. L280-1 CLOSED at sampled-scan grade. (2) HathiTrust JORN record opened — Record 102467595, Limited (search only), exactly ONE item (yr.1971 mi.Index, UC source); NO 1970 volumes; no Full View. L280-3 CLOSED-negative; HathiTrust route for the 1970 instrument is DEAD. (3) Transport 0/9 — poisk DNS; search.rsl.ru DNS; primo.nlr.ru TIMEOUT; lib.tsu.ru DNS; astro.uni-altai.ru DNS; archive.nso.ru DNS; irbis :81 ERR_CONNECTION_REFUSED (was DNS failure in mop-280); altarchives.ru DNS; cat.gpntb.ru TIMEOUT. (4) elib.altlib.ru LOADED — Altaiskaya pravda collection listed; L272-1 now actionable in a live-browser session.",
        "Gmail check (2026-11-18 01:16 UTC): no ANB Benin reply yet (sent 13 Nov 2026; replies take weeks; do NOT re-send). Only message in the query window is the known NAI reply of 16 Nov 2026 (route CLOSED in mop-280).",
    ],
    "sources_registered": list(NEW_SOURCES.keys()),
    "registry_amended": list(NOTE_AMENDMENTS.keys()),
    "do_not_retry_accounting": "Coordinator's list: a 'CARRIED FORWARD: 355 entries' marker + 53 new entries (Pass A 16, Pass B 6, Pass C 27, parent 4) = 54 in-file entries. Running total: 355 + 53 = 408.",
    "city_count_note": "832 cities on disk (excluding '_note'); registry 2148 -> 2158 (+10); 0 rows; validate 13/13; 0 merged-chain breaks.",
}

CHANGELOG_ENTRY = """## [0.322.0] - 2026-11-17

Mop-up-281 (Rubtsovsk/Siberia + AOF open legs) via coordinator + 3 text-tier passes + 1 parent live-browser session + Gmail check, all primary/PD/facts-only. 832 cities (+0), 2158 sources (+10), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — OP. 5 IS AWARDS ONLY; HATHITRUST JORN HAS NO 1970 VOLUMES; ELIB.ALTLIB.RU LOADS: (1) L280-1 CLOSED at sampled-scan grade: R-834 Op. 5 read firsthand in the live browser (46 pp.; cover 1942–1962 vs table 1942–1965) — the whole opis (delo 1–381) is awards material, no 1957 section heading, no time-zone delo; portal case-title searches 1957 'поясное время'/'часовых поясов' 0 records. Caveat: sampled visual scan, not a line-by-line OCR read. Remaining R-834 opisi covering 1957 (Op. 8/11/12/13) become new leg L281-5; L272-5 CLOSED as resolved (opis discrepancy reconciled; delo 405–425 premise refuted). (2) L280-3 CLOSED-negative: HathiTrust JORN record captured — Record 102467595, Limited (search only), exactly ONE item (yr.1971 mi.Index, UC source); NO 1970 volumes held at all, no Full View — the HathiTrust route for the Apr–May 1970 western-Niger instrument is DEAD. (3) elib.altlib.ru LOADS in the live browser — the Feb–Mar 1957 Altaiskaya pravda read (L272-1) is now actionable in a live-browser session. (4) AOF: Geneanet JO Soudan français verified firsthand (issues indexed incl. 1956/01/06 + 1956/01/10 — new live-browser leg L281-1); new CRL carton leg (record 314531, Carton 1D/3-7, JO Soudan 1955–1958 — L281-3); OldNews/MyHeritage lead (9,011 Soudan scans, 1,584 Niger scans claimed; prose AI-generated and false in places — L281-2); ANOM digital library holds NO digitised JO for any bracket; ANB site confirms Série A is reading-room only with an unnamed ANOM-cooperation electronic-reels portal (L281-4). (5) Text tier exhausted for Aprelev (L272-2) and Shokalsky (L272-7) across every fresh union catalogue (HathiTrust catalogue inconclusive this run — identical default rendering; Finna 403; KVK no content; Google Books API 429; IA/Open Library 0; LIBRIS network error; RGO elib DNS-unresolvable); GPNTB remains the only catalogue never actually searched; RGO catalogue (Shokalsky's 13,000-item personal library) is the most promising unsearched catalogue once elib.rgo.ru resolves. (6) CDSP No. 7 article identification is now LIVE-BROWSER ONLY (East View issue page shell-only in the text tier); new UW Suzzallo print target (947.08 CU, 1949–1992). (7) Gmail: no ANB Benin reply yet (do NOT re-send). (8) Transport still 0/9 (irbis :81 back to ERR_CONNECTION_REFUSED). Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still unencodable — no district-level witness. 31 open legs carried to mop-282. Findings: hidden_files/mop281-A/B/C-findings.json, mop281-summary.json, mop281-parent-addendum.json; encoder: tools/mop281_encode.py; summary builder: tools/mop281_build_summary.py.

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
        assert "UPDATE (mop-281" not in reg[key].get("note", ""), key
        reg[key]["note"] = reg[key].get("note", "") + update
    json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
    print(f"registry: {n_reg_before} -> {len(reg)} sources (+{len(NEW_SOURCES)}), {len(NOTE_AMENDMENTS)} notes amended")

    s = json.load(open(SUMMARY))
    s["post_reconciliation"] = POST_RECONCILIATION
    assert len(s["open_legs_mop282"]) == 31, len(s["open_legs_mop282"])
    assert len(s["do_not_retry"]) == 54, len(s["do_not_retry"])
    json.dump(s, open(SUMMARY, "w"), indent=1, ensure_ascii=False)
    print(f"summary: open legs {len(s['open_legs_mop282'])}; do_not_retry {len(s['do_not_retry'])} in-file")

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
    assert old.startswith("## [0.321.0]"), old[:40]
    with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
        f.write(CHANGELOG_ENTRY + old)
    print("CHANGELOG 0.322.0 prepended")


if __name__ == "__main__":
    main()
