#!/usr/bin/env python3
"""mop-up-287 encoder (parent).

- Registers 0 new sources (0 city rows this run — cities.json untouched;
  the Ex Libris 360 KB Gudok-migration note's URL was not captured in the
  findings, so it is recorded via an amended note, not a new entry; the
  Yale MS 1552 EAD PDF new host was already the URL of
  src_yale_ms1552_niger).
- Amends 8 existing source notes with mop-287 results.
- Amends hidden_files/mop287-summary.json with post_reconciliation.
- Regenerates ATTRIBUTIONS.md; prepends CHANGELOG 0.328.0.
- Does NOT touch research_progress.json (parent handles the lock) and
  does NOT touch cities.json (0 rows).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "..")
REG = os.path.join(DB, "sources", "registry.json")
SUMMARY = os.path.join(DB, "..", "hidden_files", "mop287-summary.json")
CITIES = os.path.join(DB, "data", "cities.json")

NEW_SOURCES = {}

NOTE_AMENDMENTS = {
    "src_cdl_eastview_infoteka": (
        "\nUPDATE (mop-287 Pass A, 2026-11-18, L274-3/L284-7): GUDOK MIGRATION CONFIRMED at guide grade — an Ex Libris 360 KB name-change note (Aug 2026) lists 'GUDWO Gudok -> Infoteka Gudok Digital Archive (DA-GUDO)'. The migration question is settled; access still needs an institutional login. Coverage-end discrepancy UNRESOLVED: UChicago's Gudok 1918-2022 listing re-surfaced this rendering vs Harvard DA-GUDO 1920-2018 and BSB (127,957 pp., first 27 Jan 1918, last 28 Dec 2018), both re-confirmed verbatim. Whether the 2 Mar 1957 issue is listed/available on Infoteka is still unconfirmed."
    ),
    "src_iaoo_sibrevkom_1959": (
        "\nUPDATE (mop-287 Pass A, 2026-11-18, L284-5): FOURTH '1919' attestation (lead grade) — the Great Soviet Encyclopedia 'Revolutionary Committees' article (via The Free Dictionary) cites 'Sibirskii revoliutsionnyi komitet (Sibrevkom), Avgust 1919-dekabr' 1925: Sb. dokumentov i materialov. Novosibirsk, 1959'. Weight now FOUR bibliography attestations of '1919' against IAOO's single 'avgust 1918'. No WorldCat record surfaced for the 1959 collection. Discrepancy stands formally — only the collection itself settles it."
    ),
    "src_letopisi_dlibrary": (
        "\nUPDATE (mop-287 Pass A, 2026-11-18, L284-8): NEW NEGATIVE — UW Suzzallo's Letopis' Gazetnykh Statei microfilm (call no. A5563) covers 1936-1948; 1958-1971; 1973; 1976-1977 — 1957 is NOT in the UW microfilm range, so UW is not a 1957-volume route. NEW print target: Harvard holds Letopis' gazetnykh statei 1956- (Widener Slav 590.154), untested. UNC guide re-confirmed verbatim again (print 1954, 1968-2004; microfilm 1943-1984, some issues missing); 1957 volume issue-level completeness at UNC still unknown."
    ),
    "src_geneanet_jo_soudan": (
        "\nUPDATE (mop-287 Pass B, 2026-11-18, L282-3): BOTH target issues CONFIRMED INDEXED — JO Soudan 1956/01/06 AND 1956/01/10 are indexed on Geneanet (search snippets, crawled 9-10 days ago); free snippets are name-index entries only, no decree text. Geneanet's own text: 'La consultation du document est reservee aux abonnes Premium.' Premium read still a PARENT DECISION. Incidental: CRL digitised Kayes inventory (record 314531) re-surfaced, corroborating the DNAM draft's carton refs (1D/3-7 JO Soudan 1955-1958; 1D/3-4 1938-1956 / 1955-1956)."
    ),
    "src_yale_ms1552_niger": (
        "\nUPDATE (mop-287 Pass B, 2026-11-18, L283-3): finding aid surfaced on the NEW host ead-pdfs.library.yale.edu/3419.pdf (crawled 179 days ago), resolving mop-285's host question — this registry URL is already that host. Same PDF/export (10 Jan 2025), same content: MS 1552, 1960-1996, 0.77 linear feet; accession 2015-M-001 b.1 f.1 'Printed material 1960-1991' still unitemised. NO update; reading-room request remains the only route."
    ),
    "src_irbis64_altlib_viewer": (
        "\nUPDATE (mop-287 parent live browser, 2026-11-18 19:15-19:16 UTC, L284-9, browser-task:4a6740cd-2883-507c-8141-7996cbdacc1b): VIEWER DOWN — irbis.akunb.altlib.ru refused to connect (ERR_CONNECTION_REFUSED) on Altaiskaya pravda No. 303 (28 Dec 1956) first click + one reload, and on No. 302 (27 Dec 1956) as a viewer-wide check. Main site elib.altlib.ru and the 1956 issue index loaded normally. 0 pages read; Dec 1956 sweep stalled at No. 303. Do NOT re-probe the viewer unless the host is known to have returned to service. In mop-283 the same viewer worked; the :81 PDF route stays refuted."
    ),
    "src_akunb_altpravda_1956": (
        "\nUPDATE (mop-287 parent live browser, 2026-11-18 19:15-19:16 UTC, L284-9): DEC 1956 SWEEP COULD NOT START — viewer down (ERR_CONNECTION_REFUSED), 0 pages read. Resume Dec 1956 from No. 303 backwards when the viewer returns. Jan 1957 sweep remains complete except 8 blank pages; Dec Nos. 305/304 remain read (mop-286)."
    ),
    "src_cinii_hokudai_sovsib_1957": (
        "\nUPDATE (mop-287 Pass A, 2026-11-18, L276-1): CiNii AA11242062 re-verified FIRSTHAND again — Hokkaido Slavic 1919-1994, continuous 1948-1963, unchanged. Hokkaido SRC enquiry draft (in mop280-A-findings.json) still UNSENT — parent decision; back-issue newspapers are in an off-campus warehouse, request ONE WEEK BEFORE use."
    ),
}

POST_RECONCILIATION = {
    "city_count_note": "832 cities on disk (excluding '_note'); registry 2198 -> 2198 (+0, 8 notes amended); 0 rows; validate 13/13; 0 merged-chain breaks.",
    "closed_legs_this_run": [],
    "folded_legs_this_run": [],
    "not_worked_this_run": [
        "L282-10 (UNC Gudok microfilm — not assigned to any pass this run)",
    ],
    "do_not_retry_accounting": "Coordinator's list: a 'CARRIED FORWARD: 636 entries' marker + 28 new entries (Pass A 11, Pass B 5, Pass C 10, parent 2). Running total: 636 + 28 = 664.",
    "parent_live_browser_folded": [
        "L284-9/L283-13 Altaiskaya pravda Dec 1956 (browser-task:4a6740cd-2883-507c-8141-7996cbdacc1b, 19:15-19:16 UTC, 1 min, 0 issues read): VIEWER DOWN — irbis.akunb.altlib.ru ERR_CONNECTION_REFUSED on No. 303 + reload and No. 302; elib.altlib.ru + 1956 index load fine. Sweep stalled at No. 303; resume when the viewer returns.",
        "Gmail check (2026-11-18 ~19:15 UTC): NO new mail. Only hit was the already-recorded ANB Benin acknowledgement (message 1a1ef333335e6c93). No ANB/CCODJO/NAI/DNAM/MSU replies; Daniel's 15 Nov MSU email still unanswered. No reply sent.",
    ],
    "registry_amended": list(NOTE_AMENDMENTS.keys()),
    "sources_registered": list(NEW_SOURCES.keys()),
    "sources_not_registered_url_dups": [],
}

CHANGELOG_ENTRY = """## [0.328.0] - 2026-11-18

Mop-up-287 (Rubtsovsk/Siberia + AOF open legs) via coordinator + 3 text-tier passes + 1 parent live-browser session + Gmail check, all primary/PD/facts-only. 832 cities (+0), 2198 sources (+0, 8 notes amended), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — GUDOK MIGRATION SETTLED; SIBREVKOM '1919' NOW 4-TO-1; UW LETOPIS' CLOSED-NEGATIVE; GENEANET BOTH ISSUES INDEXED; DEC 1956 SWEEP STALLED BY VIEWER OUTAGE: (1) Siberia: Ex Libris 360 KB name-change note (Aug 2026) confirms East View migrated to Infoteka and lists 'GUDWO Gudok -> Infoteka Gudok Digital Archive (DA-GUDO)' — the L284-7 migration question is settled at guide grade (access still login-gated); UChicago Gudok 1918-2022 re-surfaced, so the 2022-vs-2018 coverage-end discrepancy stays unresolved; Harvard DA-GUDO 1920-2018 and BSB (127,957 pp.) re-confirmed verbatim. The 1959 Sibrevkom collection's date now weighs FOUR bibliography attestations of '1919' (new: Great Soviet Encyclopedia 'Revolutionary Committees' article) against IAOO's single 'avgust 1918' (lead grade only; no WorldCat record). UW Suzzallo's Letopis' microfilm (A5563) does NOT cover 1957 (1936-1948; 1958-1971; 1973; 1976-1977) — UW is not a 1957-volume route; new print target: Harvard Widener Slav 590.154 (1956-). CiNii AA11242062 re-verified firsthand, unchanged. (2) AOF: Geneanet confirms BOTH target JO Soudan issues (1956/01/06 and 1956/01/10) are indexed — free snippets are name-index entries only, consultation Premium-only; Premium read still a parent decision. CRL Kayes inventory (record 314531) re-surfaced, corroborating the DNAM draft's carton refs (1D/3-7, 1D/3-4). Yale MS 1552 finding aid surfaced on the new host ead-pdfs.library.yale.edu/3419.pdf (same 10 Jan 2025 export/content; 2015-M-001 still unitemised — reading-room request remains the only route). Diffa centre access detail: archives 'consultables sur demande' (no professional staff); Sep 2024 visit report re-verified. CDSP No. 7: UW Suzzallo search-grade negative; pp. 35-36 article still unidentified. DNAM draft carried verbatim, UNSENT. (3) Parent live browser: Altaiskaya pravda Dec 1956 sweep COULD NOT START — the IRBIS64+ viewer host refused all connections (ERR_CONNECTION_REFUSED, 19:15-19:16 UTC); 0 pages read; resume at No. 303 when the viewer returns. (4) Gmail: no new mail; Daniel's 15 Nov MSU email still unanswered. (5) Transport: all 7 text-tier probes failed exactly as before (NGONB, Orion, GASO, Rosarkhiv guides, altarchives.ru, archiv.ab.ru, archportal.nso.ru DNS-dead). L282-10 not worked this run. Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still unencodable — no district-level witness. 47 open legs carried to mop-288. Findings: hidden_files/mop287-A/B/C-findings.json, mop287-summary.json, mop287-parent-addendum.json; encoder: tools/mop287_encode.py; summary builder: tools/mop287_build_summary.py.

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
        assert "UPDATE (mop-287" not in reg[key].get("note", ""), key
        reg[key]["note"] = reg[key].get("note", "") + update
    json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
    print(f"registry: {n_reg_before} -> {len(reg)} sources (+{len(NEW_SOURCES)}), {len(NOTE_AMENDMENTS)} notes amended")

    s = json.load(open(SUMMARY))
    s["post_reconciliation"] = POST_RECONCILIATION
    assert len(s["open_legs_mop288"]) == 47, len(s["open_legs_mop288"])
    assert len(s["do_not_retry"]) == 29, len(s["do_not_retry"])
    json.dump(s, open(SUMMARY, "w"), indent=1, ensure_ascii=False)
    print(f"summary: open legs {len(s['open_legs_mop288'])}; do_not_retry {len(s['do_not_retry'])} in-file")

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
    assert old.startswith("## [0.327.0]"), old[:40]
    with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
        f.write(CHANGELOG_ENTRY + old)
    print("CHANGELOG 0.328.0 prepended")


if __name__ == "__main__":
    main()
