#!/usr/bin/env python3
"""mop-up-280 encoder (parent).

- Registers 5 new sources in sources/registry.json (all lead-only /
  firsthand catalogue/service-page reads; 0 city rows this run — cities.json
  untouched). Amends 4 existing source notes with mop-280 results.
- Amends hidden_files/mop280-summary.json with post_reconciliation
  (parent live-browser + Gmail results folded in; the summary builder
  already carries the pass findings and leg updates).
- Regenerates ATTRIBUTIONS.md; prepends CHANGELOG 0.321.0.
- Does NOT touch research_progress.json (parent handles the lock) and
  does NOT touch cities.json (0 rows).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "..")
REG = os.path.join(DB, "sources", "registry.json")
SUMMARY = os.path.join(DB, "..", "hidden_files", "mop280-summary.json")
CITIES = os.path.join(DB, "data", "cities.json")

NEW_SOURCES = {
    "src_archiv_ab_ru": {
        "title": "State Archive of Altai Krai (GAAK) portal: searchable fond database with scanned PDF opisi (archiv.ab.ru)",
        "url": "https://www.archiv.ab.ru/fond_info/catalog/search_org/",
        "license": "Russian state archive catalogue/inventory pages; facts extracted only",
        "attribution": "State Archive of Altai Krai (GAAK)",
        "note": "LEAD ONLY — read FIRSTHAND in the live browser (mop-up-280 parent, L270-6/L272-5): portal loads; Home > Fondy > Bazy dannykh > Arkhivnyy fond is a searchable database by fond name/number or case-title words with start/end years. Fond R-10 ('Р10'): 6 records, Op. 1 scanned 22.4 MB (1919–1972 per table); R-10 Op. 1 PDF rendered (106 pp., cover handwritten 'фонд Р-10 опись-1 … 1919 г. Начато: 1920 г. Окончено: 1925 г.'). Fond R-834 ('Р834'): 16 records, ALL 16 opisi scanned, incl. Op. 4 (68.8 MB) and Op. 5 (1942–1965, 25.4 MB). R-834 Op. 4 PDF read firsthand (74 pp.): cover 1937–1959 (table's 1931–1966 is wrong), 850/857 dela; the 1957 section (pp. 68–69) holds ONLY dela 812–816, all statistical reports — NO Feb–Mar 1957 time-zone decision delo; portal case-title search 1957 'поясное время' / 'часовых поясов' 0 records. The delo 405–425 premise is REFUTED at inventory grade. Next: R-834 Op. 5 1957 section (L280-1), R-10 Op. 1 full read (L280-2). No data ingested.",
        "id": "src_archiv_ab_ru",
    },
    "src_eastview_cdsp_no7": {
        "title": "East View on-demand: Current Digest of the Soviet Press, No. 7, Vol. 9, March 27, 1957 (issue page)",
        "url": "https://on-demand.eastview.com/browse/issue/729375/udb/350",
        "license": "product page; facts extracted only",
        "attribution": "East View Information Services",
        "note": "LEAD ONLY — read FIRSTHAND in the live browser (mop-up-280 parent, L274-6): issue page exists ('Current Digest of the Soviet Press, Mar. 27, 1957, No. 7, Vol. 9'; 20 articles per page, 5 pages). Article pages show 'Price: $14.00', 'Add to cart', 'Buy the whole issue: $41.00' (two articles checked: masthead/contents pp. 1–2, 497 words; Rakhmatov speech pp. 14–15, 716 words). Nothing bought, no login. The 1 Mar 1957 Sovetskaya Rossiya item is on pp. 35–36 — which article covers it is NOT yet identified (new leg L280-6, free identification step before any purchase). The earlier '$1.00' was an unverified text-layer artifact — DISREGARD. No data ingested.",
        "id": "src_eastview_cdsp_no7",
    },
    "src_alib_khobbit_1962": {
        "title": "Alib.ru — BS-Khobbit listing: Astronomical Calendar, Permanent Part, 5th ed., ed. P. I. Bakulin (Fizmatgiz, 1962, 772 pp.)",
        "url": "https://www.alib.ru/5_sobe_panek_m_v_kak_ustroena_vselennaya_w1t10468c485a149638e9b132477d3ac33ab85c.html",
        "license": "bookseller listing metadata (title/editor/year/pages/price); facts extracted only",
        "attribution": "alib.ru / BS-Khobbit",
        "note": "LEAD ONLY — re-verified FIRSTHAND (mop-up-280 Pass A, text tier, L273-3; crawled 2026-09-12): the exact 1962 5th edition, 772 pp., print run 9000, 340 rub, condition good. The listing sits on the seller's page for another book; canonical per-book URL still unpinned (a live-browser click on 'Купить' would reveal it). PARENT-DECISION purchase for a physical read of Appendix III 'GRANITSY CHASOVYKH POYASOV NA TERRITORII SOVETSKOGO SOYUZA' pp. 752-753; confirm live availability at purchase time (crawl grade). NAOJ A3:Ba:1962 and UT 52:S-ATLAS:A2-1 remain the ILL targets. No data ingested.",
        "id": "src_alib_khobbit_1962",
    },
    "src_alib_radavam_1967": {
        "title": "Alib.ru — BS-RadaVam listing: State Archive of Altai Krai guide (Barnaul, 1967, ed. P. A. Borodkin)",
        "url": "https://www.alib.ru/bs.php4?n9=1500&all=2036&key=vtime+desc&bs=RadaVam&desc&&bstema=tiross2",
        "license": "bookseller listing metadata (title/editor/year/pages/price); facts extracted only",
        "attribution": "alib.ru / BS-RadaVam",
        "note": "LEAD ONLY — re-verified FIRSTHAND (mop-up-280 Pass A + Pass B, text tier, L271-9; crawled 2026-09-13): 352 pp., 920 rub, block excellent / binding very good; seller Rada, rada_alibova@mail.ru, 100% prepayment, Sberbank card. PARENT-DECISION purchase; pagination discrepancy (286 pp. per r-696/GIN RAS vs 352 pp. per alib.ru) stands — check on receipt. CONFLATION TRAP: the 2022 GAAK maralovodstvo collection is ALSO 352 pp. 'r-696' surfaces nothing and is not a public identifier — stop using it as a search key. (Pass B believed this registered in mop-279; it was absent from the registry — registered here.) No data ingested.",
        "id": "src_alib_radavam_1967",
    },
    "src_ndl_search_dolgov": {
        "title": "National Diet Library Search — keyword searches for Dolgov 'Poyasnoe vremya i novye granitsy chasovykh poyasov' (1956)",
        "url": "https://ndlsearch.ndl.go.jp/search?cs=bib&display=panel&from=0&size=20&keyword=%D0%9F%D0%BE%D1%8F%D1%81%D0%BD%D0%BE%D0%B5+%D0%B2%D1%80%D0%B5%D0%BC%D1%8F+%D0%B8+%D0%BD%D0%BE%D0%B2%D1%8B%D0%B5+%D0%B3%D1%80%D0%B0%D0%BD%D0%B8%D1%86%D1%8B+%D1%87%D0%B0%D1%81%D0%BE%D0%B2%D1%8B%D1%85+%D0%BF%D0%BE%D1%8F%D1%81%D0%BE%D0%B2&f-ht=ndl&f-ht=library",
        "license": "public library catalogue search; facts extracted only",
        "attribution": "National Diet Library (Japan)",
        "note": "LEAD ONLY — executed in the LIVE BROWSER (mop-up-280 parent, L274-4, CLOSED at keyword grade): NDL Search loads and searches execute. Full Dolgov title 'Поясное время и новые границы часовых поясов': 0 results ('検索結果 0件' / '該当する資料はありませんでした'); 'Поясное время' alone: 0 results. This is a KEYWORD-SEARCH negative — it does not prove the work is absent from NDL holdings. Do not re-run these exact keyword searches expecting different results. No data ingested.",
        "id": "src_ndl_search_dolgov",
    },
}

NOTE_AMENDMENTS = {
    "src_eastview_ondemand_cdsp": (
        "\nUPDATE (mop-280 parent, 2026-11-17 22:15-22:50 UTC, live browser): "
        "Vol. IX (1957) IS listed. 'Issue count by year' chart-data table for "
        "1957: 54 issues (1956: 53, 1958: 53) — BUT the issue dropdown enumerates "
        "only 46 numbered issues, No. 1 (9 Jan 1957)–No. 46 (25 Dec 1957); "
        "discrepancy unresolved, nothing on the pages explains it. No. 7 issue "
        "page exists (browse/issue/729375/udb/350; 20 articles per page, 5 pages). "
        "PURCHASE ROUTE PINNED: article pages show 'Price: $14.00', 'Add to cart', "
        "'Buy the whole issue: $41.00' (two articles checked; nothing bought, no "
        "login). The earlier '$1.00' was an unverified text-layer artifact — "
        "DISREGARD. Parent decision; identify the pp. 35–36 article first (L280-6). "
        "Source registered for the issue page: src_eastview_cdsp_no7."
    ),
    "src_tilda_archives_index": (
        "\nUPDATE (mop-280 parent, 2026-11-17 22:15-22:50 UTC, live browser): "
        "PREMISE NOW VERIFIED, not just index-grade. The portal "
        "https://www.archiv.ab.ru/ loads: searchable fond database by fond "
        "name/number or case-title words, with scanned PDF opisi. Fond R-10: 6 "
        "records, Op. 1 scanned 22.4 MB; fond R-834: 16 records, ALL 16 opisi "
        "scanned. R-10 Op. 1 PDF (106 pp.) and R-834 Op. 4 PDF (74 pp.) both "
        "rendered. Leg L270-6 CLOSED as premise-verified; successor legs L280-1 "
        "(R-834 Op. 5 1957 section) and L280-2 (R-10 Op. 1 full read). Source "
        "registered for the portal: src_archiv_ab_ru."
    ),
    "src_hokudai_visitors_ill": (
        "\nUPDATE (mop-280 Pass A, 2026-11-17, text tier): visitors ILL page read "
        "FIRSTHAND IN FULL (78 lines, crawled 2026-11-17 22:18 UTC). In-Japan "
        "visitors via own library: 50 yen mono / 100 yen colour per page + postage, "
        "bill enclosed, pay by bank transfer. Outside Japan: via own library ONLY, "
        "no direct individual requests, and ALL conditions must be met — including "
        "'the requested material must be published in Japan' and HU the sole holding "
        "institution in Japan; outside-Japan price unpublished ('contact us via "
        "e-mail', sogo@lib.hokudai.ac.jp). Microfilm/newspapers are NON-CIRCULATING "
        "for loan — the Sovetskaya Sibir reel can never be borrowed, only an article "
        "photocopied. CONSEQUENCE: Sovetskaya Sibir (published in the USSR) fails "
        "the published-in-Japan condition on its face — the inward ILL route is "
        "LIKELY BLOCKED unless an exception applies. On-site use open (microreader, "
        "2nd floor Central Library, view/copy/convert to PC, 2-hour limit when "
        "busy). DRAFT ENQUIRY staged in mop280-A-findings.json (hokkaido_enquiry_"
        "draft) to the SRC Library (slv@lib.hokudai.ac.jp). NOT sent; PARENT DECISION."
    ),
    "src_notarc_gaak_r834": (
        "\nUPDATE (mop-280 Pass B, text tier + parent live browser): the notarc "
        "mirror is now SUPERSEDED on opis 4 scope. Text tier rendered 15 of 23 "
        "units (all 1958 orders or 1948 religious-affairs correspondence; the only "
        "'Локтевском' hit, delo 747, is a prayer-house closure list, not a "
        "time-zone item). The authoritative GAAK portal's Op. 4 PDF (read "
        "firsthand in the live browser, 74 pp.) shows the opis covers 1937–1959 "
        "with 850/857 dela and a 1957 section of statistics only — the mirror's "
        "1958-only/23-unit framing is stale/wrong. Do not cite the mirror for "
        "opis 4 scope; use src_archiv_ab_ru."
    ),
}

POST_RECONCILIATION = {
    "note": "Parent reconciliation (2026-11-17 ~23:00 UTC): the coordinator's summary already folds in all three text-tier passes; this post-reconciliation folds in the two parent live-browser tasks (East View CDSP + archiv.ab.ru + transport re-probe + NEB + NDL; R-834 Op. 4 + R-10 Op. 1 PDF reads + CDSP purchase-route check) and the parent Gmail check (NAI reply). Nothing was pending at reconciliation. City count on disk is 832 (excluding the '_note' key) — the coordinator's '833 cities' counts the _note key, as in mop-273/275/276/277/278/279; disk is authoritative.",
    "parent_live_browser_folded": [
        "East View CDSP + archiv.ab.ru + transport + NEB + NDL (browser-task:74f68670-aa1d-50d0-ac84-b9a9aa965327, 22:15-22:28 UTC, 13 min): (1) CDSP publication page read — Vol. IX 1957 listed, chart 54 issues vs dropdown 46 (unresolved); No. 7 issue page exists; no per-issue price on the issue page; first-load '$1.00' unverified. (2) archiv.ab.ru loads — searchable fond DB; R-10: 6 records, Op. 1 scanned 22.4 MB; R-834: 16 records, all scanned; R-10 Op. 1 PDF rendered (106 pp.). (3) Transport 0/9 — poisk ERR_CONNECTION_RESET; search.rsl.ru DNS; primo.nlr.ru TIMEOUT; lib.tsu.ru DNS; astro.uni-altai.ru DNS; archive.nso.ru DNS; irbis :81 DNS (was refused); altarchives.ru DNS; cat.gpntb.ru DNS (was timeout). (4) NEB Zvezda record rusneb.ru DNS failure. (5) NDL Search live browser CAN search — Dolgov full title 0 results, 'Поясное время' 0 results (keyword negative).",
        "R-834 Op. 4 + R-10 Op. 1 PDF reads + CDSP purchase route (same browser task, continued, 22:28-22:50 UTC, 22 min): (1) R-834 Op. 4 PDF read firsthand (74 pp., 68.8 MB; viewer has no usable text search) — cover 1937–1959 (table's 1931–1966 wrong); 850/857 dela; 1957 section (pp. 68–69) only dela 812–816, all statistical reports; NO Feb–Mar 1957 time-zone decision delo; portal case-title search 1957 'поясное время'/'часовых поясов' 0 records. Delo 405–425 premise REFUTED at inventory grade. (2) R-10 Op. 1 PDF sampled (pp. 7, 53–54, 93, 106 of 106) — no 1924 zone-time entry seen; case-title searches 1924 0; 'обязательные постановления' 1924 returns 33 opisi records (delo numbers only from the PDF); full read still needed (L280-2). (3) CDSP No. 7 purchase route pinned — article pages $14.00, whole issue $41.00 (two articles checked; nothing bought, no login); $1.00 disregarded as artifact.",
        "Gmail check (2026-11-17 22:29 UTC): NAI replied 16 Nov 2026 (Mattias Åkesson) — NO Apr/May 1970 Le Temps du Niger at NAI (holdings to Feb 1970, then from July 1970); NAI article-copy route CLOSED. No ANB Benin reply yet; do NOT re-send.",
    ],
    "sources_registered": list(NEW_SOURCES.keys()),
    "registry_amended": list(NOTE_AMENDMENTS.keys()),
    "do_not_retry_accounting": "Coordinator's list: a 'CARRIED FORWARD: 300 entries' marker + 55 new entries (Pass A 13, Pass B 16, Pass C 18, parent 8) = 56 in-file entries. Running total: 300 + 55 = 355.",
    "city_count_note": "832 cities on disk (excluding '_note'); registry 2143 -> 2148 (+5); 0 rows; validate 13/13; 0 merged-chain breaks.",
}

CHANGELOG_ENTRY = """## [0.321.0] - 2026-11-17

Mop-up-280 (Rubtsovsk/Siberia + AOF open legs) via coordinator + 3 text-tier passes + 2 parent live-browser sessions + Gmail check, all primary/PD/facts-only. 832 cities (+0), 2148 sources (+5), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — GAAK PORTAL WORKS; OP. 4 PREMISE REFUTED; CDSP PRICE PINNED; NAI ROUTE CLOSED: (1) L270-6 CLOSED (premise verified): archiv.ab.ru is a live searchable fond database with scanned PDF opisi — R-10 Op. 1 (106 pp.) and R-834 Op. 4 (74 pp.) both rendered. R-834 Op. 4 read firsthand: cover 1937–1959 (not 1931–1966), 850/857 dela; its 1957 section (pp. 68–69) holds ONLY dela 812–816, all statistical reports — NO Feb–Mar 1957 time-zone decision delo; portal case-title search 1957 'поясное время'/'часовых поясов' 0 records. The delo 405–425 premise is REFUTED at inventory grade; the notarc mirror's 1958-only/23-unit claim is superseded. Next candidate: R-834 Op. 5 (1942–1965) 1957 section (new leg L280-1); R-10 Op. 1 full read for the 1924 resolution still needed (L280-2; sampled pp. 7/53–54/93/106, no zone-time entry seen; 'обязательные постановления' 1924 returns 33 opisi records). (2) L274-6 ADVANCED: East View on-demand CDSP read — Vol. IX 1957 listed (chart 54 issues vs dropdown 46, unresolved); No. 7 issue page exists; PURCHASE ROUTE PINNED: $14/article, $41/whole issue (parent decision; identify the pp. 35–36 article first, L280-6). Google Books Vol. IX checked firsthand: metadata only, no Loktevsky/Gornyak snippet (search-grade negative). (3) L276-1: Hokkaido inward ILL likely BLOCKED by the published-in-Japan condition (visitors ILL page read in full: 50 yen mono / 100 yen colour per page + postage in-Japan; outside-Japan price unpublished; microfilm non-circulating); SRC enquiry draft staged, unsent (parent decision); on-site use open. (4) NAI REPLIED 16 Nov: NO Apr/May 1970 Le Temps du Niger (holdings to Feb, then from July) — NAI article-copy route CLOSED; new Niamey print legs (Archives nationales du Niger, ONEP) and a HathiTrust JORN live-browser leg (record found, correcting mop-246's API-based negative; Record 008560450 is a JORF false positive). (5) L274-4 CLOSED at keyword grade: NDL Search CAN be searched in the live browser — 0 results for the Dolgov title and 'Поясное время'. (6) PARENT LIVE BROWSER: transport 0/9 again (irbis :81 and cat.gpntb.ru now DNS failures; Primo back to timeout); NEB Zvezda record DNS-dead. Purchase listings re-verified at crawl grade: 1962 Astronomical Calendar 340 rub (exact URL now pinned), 1967 GAAK guide 920 rub (352 pp.; 2022 maralovodstvo collection also 352 pp. — conflation trap; 'r-696' is not a public identifier), Bakulin-Blinov 1968 cheapest 180 rub. Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still unencodable — no district-level witness. 29 open legs carried to mop-281. Findings: hidden_files/mop280-A/B/C-findings.json, mop280-summary.json, mop280-parent-addendum.json; encoder: tools/mop280_encode.py; summary builder: tools/mop280_build_summary.py.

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
        assert "UPDATE (mop-280" not in reg[key].get("note", ""), key
        reg[key]["note"] = reg[key].get("note", "") + update
    json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
    print(f"registry: {n_reg_before} -> {len(reg)} sources (+{len(NEW_SOURCES)}), {len(NOTE_AMENDMENTS)} notes amended")

    s = json.load(open(SUMMARY))
    s["post_reconciliation"] = POST_RECONCILIATION
    assert len(s["open_legs_mop281"]) == 29, len(s["open_legs_mop281"])
    assert len(s["do_not_retry"]) == 56, len(s["do_not_retry"])
    json.dump(s, open(SUMMARY, "w"), indent=1, ensure_ascii=False)
    print(f"summary: open legs {len(s['open_legs_mop281'])}; do_not_retry {len(s['do_not_retry'])} in-file")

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
    assert old.startswith("## [0.320.0]"), old[:40]
    with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
        f.write(CHANGELOG_ENTRY + old)
    print("CHANGELOG 0.321.0 prepended")


if __name__ == "__main__":
    main()
