#!/usr/bin/env python3
"""mop-up-286 encoder (parent).

- Registers 3 new sources in sources/registry.json (all lead-only /
  firsthand reads; 0 city rows this run — cities.json untouched):
  src_akunb_altpravda_1956 (Dec 1956 archive page, live browser),
  oldnews-jo-haut-senegal-niger (Pass B read firsthand),
  src_letopisi_dlibrary (Pass A read firsthand).
- Amends 5 existing source notes with mop-286 results.
- Amends hidden_files/mop286-summary.json with post_reconciliation.
- Regenerates ATTRIBUTIONS.md; prepends CHANGELOG 0.327.0.
- Does NOT touch research_progress.json (parent handles the lock) and
  does NOT touch cities.json (0 rows).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "..")
REG = os.path.join(DB, "sources", "registry.json")
SUMMARY = os.path.join(DB, "..", "hidden_files", "mop286-summary.json")
CITIES = os.path.join(DB, "data", "cities.json")

NEW_SOURCES = {
    "src_akunb_altpravda_1956": {
        "title": "Altaiskaya pravda 1956 — AKUNB Electronic Library archive page (1956; № 1–306)",
        "url": "https://elib.altlib.ru/arkhiv-gazet/15-altajskaya-pravda/120-gazeta-altajskaya-pravda-1956",
        "license": "Public library digitisation; research lead only",
        "attribution": "Altai Regional Universal Scientific Library (AKUNB)",
        "note": "LEAD ONLY — read firsthand in the live browser (mop-up-286 parent, L284-9/L283-13, 2026-11-18 16:16-17:45 UTC): Dec 1956 issues Nos. 305 (30 Dec) and 304 (29 Dec) read in full via the port-443 IRBIS64+ viewer — NO 1 Mar 1957 reform announcement or advance notice. The Jan 1957 sweep is now complete except 8 blank pages, so if the announcement was printed in Altaiskaya pravda at all it is in a Dec 1956 (or earlier) issue or on one of the 8 blank pages. Continue Dec 1956 from No. 303 backwards. No data ingested.",
        "id": "src_akunb_altpravda_1956",
    },
    "oldnews-jo-haut-senegal-niger": {
        "title": "OldNews — Journal Officiel du Haut-Sénégal-Niger Historical Archive (title page)",
        "url": "https://www.oldnews.com/en/newspapers/mali/bamako/bamako/journal-officiel-du-haut-senegal-niger",
        "license": "Proprietary site (MyHeritage/OldNews). Page text is AI-generated and unreliable; research lead / route pointer only. Do NOT ingest scan counts as data.",
        "attribution": "OldNews (MyHeritage)",
        "note": "LEAD ONLY — read firsthand (mop-up-286 Pass B, L285-1): same search-form-only structure as the JO Soudan / JO Niger pages (no issue browsing, no year list, no per-issue links). Claims live only in the AI prose: 'starting 1919, with 1,317 scans in total'. The prose is INTERNALLY INCONSISTENT ('established in 1931' vs scans from 1919). Whether it is the predecessor title to JO Soudan Français is NOT settled by this page — the trial test must search within the title for 1920s dates and check where coverage ends. Trial is a parent decision; trial NOT started. No data ingested.",
        "id": "oldnews-jo-haut-senegal-niger",
    },
    "src_letopisi_dlibrary": {
        "title": "Letopisi gazetnykh statei (RKP project) — letopisi.dlibrary.org subscription service (Letopis' 1936–1987 set, fully OCRed and full-text searchable)",
        "url": "https://letopisi.dlibrary.org/",
        "license": "Subscription service (RKP project); research lead only",
        "attribution": "Russian Book Chamber (RKP) / letopisi.dlibrary.org",
        "note": "LEAD ONLY — read firsthand (mop-up-286 Pass A, L284-8): the RKP project page states the Letopis' gazetnykh statei 1936–1987 set (2,061 issues) is FULLY OCRed and full-text searchable (May 2024 update) — so the 1957 Letopis' volume offers a direct text-search route to the 2 Mar 1957 Gudok item (and any 1 Mar 1957 Sovetskaya Sibir reform item) WITHOUT the UNC microfilm. Subscription is a parent decision; no pricing or access terms rendered in the text tier. UNC guide / 1957 microfilm completeness NOT re-checked this run. No data ingested.",
        "id": "src_letopisi_dlibrary",
    },
}

NOTE_AMENDMENTS = {
    "src_akunb_altpravda_1957": (
        "\nUPDATE (mop-286 parent live browser, 2026-11-18 16:16-17:45 UTC, L284-9, browser-task:13e7b2a7-622a-5258-9506-da5ea377f82f): JAN 1957 SWEEP COMPLETE except 8 blank pages — Nos. 14-19 and 21-25 read in full this session (49 Jan pages); NO reform item; no Loktevsky/Gornyak/Rubtsovsk time-zone mention (one Rubtsovsk labour-context mention, No. 22 p. 2). 5 retried blank pages still blank (No. 4 p. 1, No. 5 p. 1, No. 7 pp. 3-4, No. 8 p. 3); 3 NEW blank pages (No. 16 pp. 3-4, p. 7). Dec 1956 started (Nos. 305/304 read, no reform item; see src_akunb_altpravda_1956). All 26 Jan issues otherwise read."
    ),
    "src_irbis64_altlib_viewer": (
        "\nUPDATE (mop-286 parent live browser, 2026-11-18, L284-9): blank-pane behaviour persists — the 5 pages blank in mop-285 stayed blank after one reload each (~120 s); No. 16 pp. 3-4 and p. 7 are newly blank (120-180 s waits + one contents reload). One IRBIS search (No. 17) briefly returned a blank page; a single reload recovered the results, no data lost. Viewer otherwise stable for the Jan 1957 sweep."
    ),
    "src_iaoo_sibrevkom_1959": (
        "\nUPDATE (mop-286 Pass A, 2026-11-18, L284-5/L272-6): the 1959 collection's date now weighs THREE bibliography attestations of '1919' against IAOO's single 'avgust 1918' — ru.wikipedia Sibrevkom bibliography ('Авг. 1919 - дек.1925', citing the GANO 2002 guide), tr/en.wikipedia, and an independent scholarly bibliography (Ostrovsky, iknigi.net: 'Август 1919 – декабрь 1925'). Lead grade only — only the collection itself settles it. IAOO Publications page still does not list the collection (2001–2013 only)."
    ),
    "oldnews-jo-soudan-francais": (
        "\nUPDATE (mop-286 Pass B, 2026-11-18, L282-4): trial terms PINNED from the MyHeritage blog (2024-03-01): 7-day free trial; Pro $99/year with 25% off the first year; index search free, full images need subscription; all OldNews content also via MyHeritage Omni. Trial/subscription remains a PARENT DECISION; trial NOT started. The trial test now covers three title pages (JO Soudan Français, JO Niger, JO Haut-Sénégal-Niger)."
    ),
    "src_cinii_hokudai_sovsib_1957": (
        "\nUPDATE (mop-286 Pass A, 2026-11-18, L276-1): CiNii AA11242062 re-verified FIRSTHAND — Hokkaido Slavic 1919–1994, continuous 1948–1963, unchanged. Hokkaido SRC enquiry draft (in mop280-A-findings.json) still UNSENT — parent decision; back-issue newspapers are in an off-campus warehouse, request ONE WEEK BEFORE use."
    ),
}

POST_RECONCILIATION = {
    "city_count_note": "832 cities on disk (excluding '_note'); registry 2195 -> 2198 (+3); 0 rows; validate 13/13; 0 merged-chain breaks.",
    "closed_legs_this_run": [],
    "folded_legs_this_run": [],
    "not_worked_this_run": [
        "L270-3 (Dolgov 1956 holdings — not assigned to any pass this run)",
        "L280-2 (GAAK R-10 Op. 1 candidate dela — not assigned to any pass this run)",
    ],
    "do_not_retry_accounting": "Coordinator's list: a 'CARRIED FORWARD: 603 entries' marker + 33 new entries (Pass A 11, Pass B 7, Pass C 13, parent 2). Running total: 603 + 33 = 636.",
    "parent_live_browser_folded": [
        "L284-9/L283-13 Altaiskaya pravda Jan 1957 (browser-task:13e7b2a7-622a-5258-9506-da5ea377f82f, 16:16-17:45 UTC, 1h 29m, 13 issues + 5 blank-page retries): JAN SWEEP COMPLETE except 8 blank pages — Nos. 14-19, 21-25 read in full (49 Jan pages), NO reform item; 5 retried blank pages still blank, 3 new blank pages (No. 16 pp. 3-4, p. 7); Dec 1956 started (Nos. 305/304 read, no reform item; continue from No. 303 backwards). Transport probes: GPNTB ERR_TIMED_OUT; NGONB/archportal/altarchives name_not_resolved; guides.rusarchives.ru cert error.",
        "Gmail check (2026-11-18 16:16 UTC): ANB BENIN REPLIED — message 1a1ef333335e6c93, journalofficielbenin@gmail.com, 18 Nov 15:07:40 UTC — ACKNOWLEDGEMENT OF RECEIPT ONLY, no substantive answer. Do NOT re-send. No new NAI/DNAM mail; Daniel's 15 Nov MSU email still unanswered.",
    ],
    "registry_amended": list(NOTE_AMENDMENTS.keys()),
    "sources_registered": list(NEW_SOURCES.keys()),
    "sources_not_registered_url_dups": [],
}

CHANGELOG_ENTRY = """## [0.327.0] - 2026-11-18

Mop-up-286 (Rubtsovsk/Siberia + AOF open legs) via coordinator + 3 text-tier passes + 1 parent live-browser session + Gmail check, all primary/PD/facts-only. 832 cities (+0), 2198 sources (+3), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — ANB BENIN REPLIED (ACK ONLY); JAN 1957 SWEEP COMPLETE EXCEPT 8 BLANK PAGES; DEC 1956 STARTED; LETOPIS' OCR ROUTE FOUND: (1) Gmail: ANB Benin replied 18 Nov 15:07:40 UTC (journalofficielbenin@gmail.com) — acknowledgement of receipt only ('J'ai bien accusé réception de votre message. Merci'), no substantive answer, no scan, no cote; do NOT re-send; a substantive reply may follow in weeks. Daniel's 15 Nov MSU email still unanswered. (2) Altaiskaya pravda: Jan 1957 sweep COMPLETE except 8 blank pages — Nos. 14-19 and 21-25 read in full in the live browser (49 Jan pages this session, 57 total incl. Dec 1956 Nos. 305/304), NO 1 Mar 1957 reform announcement or advance notice anywhere read; the 5 retried blank pages are still blank and 3 new blank pages appeared (No. 16 pp. 3-4, p. 7), contents not guessed; Dec 1956 started (Nos. 305/304 read, no reform item; continue from No. 303 backwards) — the announcement, if printed in this paper at all, is now narrowed to a Dec 1956 (or earlier) issue or one of the 8 blank pages. (3) AOF: OldNews JO Haut-Sénégal-Niger title page read firsthand — search-form only, AI prose internally inconsistent (est. 1931 vs scans from 1919), predecessor question unsettled; trial terms pinned (7-day free, Pro $99/yr, 25% off first year, index search free, via MyHeritage blog 2024-03-01) — trial still a parent decision, now covering three title pages; ONEP 1970 Le Temps du Niger quotes re-verified; DNAM addressee re-confirmed, draft still UNSENT. (4) Siberia: Letopis' gazetnykh statei 1936-1987 set is FULLY OCRed and full-text searchable via letopisi.dlibrary.org — a direct text-search route to the 2 Mar 1957 Gudok item without UNC microfilm; subscription is a parent decision. The 1959 Sibrevkom collection's date now weighs 3 bibliography attestations of '1919' against IAOO's single 'avgust 1918' (lead grade only). (5) Transport: all 7 text-tier + 5 live-browser probes failed exactly as before (NGONB, Orion, GASO, Rosarkhiv guides, altarchives.ru, archiv.ab.ru, archportal.nso.ru DNS-dead; GPNTB timed out live; guides.rusarchives.ru cert error). L270-3 and L280-2 not worked this run. Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still unencodable — no district-level witness. 47 open legs carried to mop-287. Findings: hidden_files/mop286-A/B/C-findings.json, mop286-summary.json, mop286-parent-addendum.json; encoder: tools/mop286_encode.py; summary builder: tools/mop286_build_summary.py.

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
        assert "UPDATE (mop-286" not in reg[key].get("note", ""), key
        reg[key]["note"] = reg[key].get("note", "") + update
    json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
    print(f"registry: {n_reg_before} -> {len(reg)} sources (+{len(NEW_SOURCES)}), {len(NOTE_AMENDMENTS)} notes amended")

    s = json.load(open(SUMMARY))
    s["post_reconciliation"] = POST_RECONCILIATION
    assert len(s["open_legs_mop287"]) == 47, len(s["open_legs_mop287"])
    assert len(s["do_not_retry"]) == 34, len(s["do_not_retry"])
    json.dump(s, open(SUMMARY, "w"), indent=1, ensure_ascii=False)
    print(f"summary: open legs {len(s['open_legs_mop287'])}; do_not_retry {len(s['do_not_retry'])} in-file")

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
    assert old.startswith("## [0.326.0]"), old[:40]
    with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
        f.write(CHANGELOG_ENTRY + old)
    print("CHANGELOG 0.327.0 prepended")


if __name__ == "__main__":
    main()
