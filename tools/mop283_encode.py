#!/usr/bin/env python3
"""mop-up-283 encoder (parent).

- Registers 4 new sources in sources/registry.json (all lead-only /
  firsthand catalogue/finding-aid reads; 0 city rows this run — cities.json
  untouched). Amends 13 existing source notes with mop-283 results.
- Amends hidden_files/mop283-summary.json with post_reconciliation
  (parent live-browser + Gmail results folded in; the summary builder
  already carries the pass findings and leg updates).
- Regenerates ATTRIBUTIONS.md; prepends CHANGELOG 0.324.0.
- Does NOT touch research_progress.json (parent handles the lock) and
  does NOT touch cities.json (0 rows).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "..")
REG = os.path.join(DB, "sources", "registry.json")
SUMMARY = os.path.join(DB, "..", "hidden_files", "mop283-summary.json")
CITIES = os.path.join(DB, "data", "cities.json")

NEW_SOURCES = {
    "src_yale_ms1552_niger": {
        "title": "Yale University Library, Guide to the Niger Collection, MS 1552",
        "url": "https://ead-pdfs.library.yale.edu/3419.pdf",
        "license": "finding aid (bibliographic; facts only)",
        "attribution": "Yale University Library (Manuscripts and Archives)",
        "note": "LEAD ONLY — read firsthand (mop-up-283 Pass B): Le Temps du Niger 1963, b.1 f.1, accession 2010-M-077 (finding aid lists accession 2015-M-001 'Printed material 1960-1991', b.1 f.1, unitemised); open for research. NOT May 1970 — the first US holding of the title beyond NAI/Amistad. New leg L283-3: check whether accession 2015-M-001 contains Le Temps du Niger May 1970 issues or JORN material (reading-room request via hdl.handle.net/10079/fa/mssa.ms.1552; reproduction enquiry is a parent decision if email). No data ingested.",
        "id": "src_yale_ms1552_niger",
    },
    "src_archives_russia_index": {
        "title": "Архивы и архивные фонды региональных архивов России (Указатель списков фондов и АИС региональных архивов России)",
        "url": "https://metrics.tilda.ws/archives-russia",
        "license": "unknown — privately compiled index; route-finder / research lead only, never data",
        "attribution": "metrics.tilda.ws (archives-russia index)",
        "note": "LEAD ONLY — surfaced via search rendering (mop-up-283 Pass C): the index is the source that surfaced archportal.nso.ru (GANO GIS 'Electronic Archive of Novosibirsk Oblast') and altarchives.ru (GAAK opisi portal) as current hosts. GANO row: 'В электронном каталоге фондов ГАНО выложено большинство описей архива, возможен сквозной поиск по названиям дел. На отдельном сайте https://archportal.nso.ru/doc_arc/ возможен онлайн-просмотр метрических книг, актовых записей ЗАГС, хранящихся в архиве, и других документов (доступ платный).' No data ingested.",
        "id": "src_archives_russia_index",
    },
    "src_altarchives_portal": {
        "title": "Портал Архивы Алтайского края (altarchives.ru)",
        "url": "https://altarchives.ru/",
        "license": "unknown — state archive portal; opisi and document images are government/administrative records; verify terms before citing as a source",
        "attribution": "State Archive of Altai Krai (GAAK) / altarchives.ru",
        "note": "LEAD ONLY — surfaced via the archives-russia index (mop-up-283 Pass C); text-tier DNS-unresolvable (2026-11-18 ~07:20 UTC, 1 attempt — do not re-probe in the text tier). Route-finder value: GAAK + district-archive opisi with online viewing of individual files. Live-browser leg L283-11: check fond R834 Op. 8/11/12/13 1957 sections (feeds L281-5). No data ingested.",
        "id": "src_altarchives_portal",
    },
    "src_perm_book_periodika": {
        "title": "ПЕРИОДИКА — ПЕРМСКИЙ КНИГОЕД (perm-book.ru periodicals index)",
        "url": "https://perm-book.ru/book/periodika/",
        "license": "unknown — private enthusiast site (contact radom@ya.ru); route-finder / research lead only, never data",
        "attribution": "perm-book.ru (Пермский книговед)",
        "note": "LEAD ONLY — index lists Zvezda (Perm) but the text-tier rendering (2026-11-18 07:15 UTC, mop-up-283 Pass C) exposes no per-title detail or outlinks. A per-title page may exist behind the index links — live-browser follow L283-4 (years/holdings for 1957). Low value: the RNL guide already settles the digitisation question (1917-24 + 1941-45 only). No data ingested.",
        "id": "src_perm_book_periodika",
    },
}

NOTE_AMENDMENTS = {
    "src_iucat_jo_aof": (
        "\nUPDATE (mop-283 Pass B, 2026-11-18 ~07:20 UTC): L282-2 CLOSED ON COVERAGE — IUCAT librarian view read firsthand lists item-level holdings for JO AOF 1955: BOTH '1955 Jan.-June' and '1955 July-Dec.' (KRS1.5 .F74, Microfilm LL 02078, ACRPP Paris 1968, 35mm; OCoLC 47007263). 1955 IS held at IU/LC. Remaining work is reading the film, not finding it — new leg L283-8 (read JO AOF Jul-Dec 1955 for the Dahomey +1 instrument or a federal cross-reference; reading-room or ILL)."
    ),
    "src_lefebvre_niger_archives_2006": (
        "\nUPDATE (mop-283 Pass B, 2026-11-18 ~07:20 UTC): VERIFIED FIRSTHAND IN FULL via Cairn — Archives nationales du Niger (Niamey) holds ~7,000 m, an important JO collection and ~1,030 periodicals incl. the Le Temps du Niger lineage. NEW ACCESS CAVEAT (§10): post-early-1960s material is 'en grande majorité non-consultables' in practice despite the 30-year rule — a May 1970 read may need a derogation from the Director. NEW ADJACENT HOLDING: Yale MS 1552 holds Le Temps du Niger 1963 (see src_yale_ms1552_niger) — not May 1970. Legs L280-4 / L282-9 carried with the caveat."
    ),
    "src_crl_314531": (
        "\nUPDATE (mop-283 Pass B, 2026-11-18 ~07:20 UTC): IDENTIFIED — files/001.pdf is the cover: 'Répertoire des fonds clos du Cercle de Kayes (Document provisoire), 275 cartons, 30.25 m, août 2010'. The cartons are the Kayes circle's closed fonds held IN MALI, NOT at CRL Chicago (CRL hosts only the digitised inventory; no CRL catalogue record exists). Legs L281-3 / L282-7 CLOSED as identified. Successor: AN Mali enquiry re cartons 1D/3-7 (JO Soudan 1955-1958) and 1D/3-4 (JO Soudan 1955-1956) — new leg L283-7 (a new contact; parent decision if email)."
    ),
    "src_amistad_temps_niger": (
        "\nUPDATE (mop-283 Pass B, 2026-11-18 ~07:20 UTC): holding re-confirmed firsthand at newsletter grade (catalogued 2015, in Tulane's library catalogue); dates held STILL unknown; May 1970 inclusion unconfirmed. Successor leg L283-4: Tulane Primo catalogue (live browser) — find the Amistad Le Temps du Niger record and record dates held. The 2015 newsletter's Voyager link is legacy; the current Primo catalogue must be searched directly."
    ),
    "src_ials_flare": (
        "\nUPDATE (mop-283 Pass B, 2026-11-18 ~07:20 UTC): FLARE search page found and opened; exact entry-page URL captured: https://resources.ials.sas.ac.uk/flare-foreign-official-government-gazettes-search — but the search itself is NOT submittable in the text tier, so no FLARE record for JO Soudan/Dahomey/Niger surfaced. Leg L282-6 closed as a text-tier leg; successor is the live-browser search L283-5 (title + country searches; record UK print holdings with classmarks and any digitised links)."
    ),
    "src_irbis64_altlib_viewer": (
        "\nUPDATE (mop-283 parent live browser, 2026-11-18 07:14-07:51 UTC, L272-1): CLOSED as a negative for the Feb-Mar 1957 window — all 13 gap issues (Nos. 61-64, 66-70, 72-75) read IN FULL + No. 59 p. 4 read; NO reform coverage; only No. 59 p. 1 and No. 71 p. 2 still unread (persistent blank-pane failures). Combined with mop-282, the full Feb-Mar 1957 run Nos. 44-76 is now read except 2 pages. DATE CORRECTION: mastheads/index give 13-30 Mar for Nos. 61-75, not 12-29 Mar as briefed. The announcement, if printed in this paper at all, is in a Jan 1957 (or 1956) issue — new leg L283-13."
        "\nUPDATE (mop-283 parent live browser, 2026-11-18 07:14-07:23 UTC, L267-1): VIEWER ROUTE REFUTED for Krasny Altay 1924 — all six issues (K122/1924/94-99) show 'File not found or the gateway does not have full access to it' (0 pages read, retry once each); control check proves the viewer works (Altaiskaya pravda 1979 No. 211 rendered). Files missing on AKUNB's systems. Do NOT re-probe :81 or the 443 viewer for these six; next step is another holding library/archive."
    ),
    "src_elib_altlib": (
        "\nUPDATE (mop-283 parent live browser, 2026-11-18 07:14-07:51 UTC, L272-1): Feb-Mar 1957 run complete except 2 pages (see src_irbis64_altlib_viewer). Index-date unreliability confirmed again: the index/mastheads give 13-30 Mar for Nos. 61-75 (briefed as 12-29 Mar); No. 76's dateline is 31 Mar though the index lists 30 Mar (mop-282). Jan 1957 sweep is the remaining Altaiskaya pravda leg (L283-13)."
    ),
    "src_eastview_ondemand_cdsp": (
        "\nUPDATE (mop-283 parent live browser, 2026-11-18 07:14-07:15 UTC, L280-6): BLOCKED (sign-in) — the No. 7 issue page now redirects to https://on-demand.eastview.com/login; no saved login for eastview.com, nothing bought. NOTE: mop-280 parent read this same issue page openly on 2026-11-17 (46 numbered issues, $14/article, $41/issue) — access has changed or was session-dependent. The pp. 35-36 article (1 Mar 1957 Sovetskaya Rossiya item) was NOT identified. Do NOT retry the same URL expecting open contents; next step needs an East View account (parent decision) or the UW Suzzallo print copy (947.08 CU)."
    ),
    "src_eastview_cdsp_no7": (
        "\nUPDATE (mop-283 parent live browser, 2026-11-18 07:14-07:15 UTC, L280-6): the on-demand issue page now requires sign-in (redirects to the login page); the pp. 35-36 article was NOT identified. See src_eastview_ondemand_cdsp. Purchase ($14/article, $41/whole issue) remains a PARENT DECISION; article identification must come first."
    ),
    "src_geneanet_jo_soudan": (
        "\nUPDATE (mop-283 Pass B, 2026-11-18 ~07:20 UTC): TEXT TIER EXHAUSTED for phrase variants — two genuinely new queries, both search-grade negatives: 'heure de Greenwich' 6 results, all Le Petit Méridional radio listings, 0 JO Soudan; 'temps universel' 0 free results. (Caveat stands: OCR errors could hide occurrences; a decree could phrase the change without any of the four tested terms.) Premium price PINNED firsthand: $8.90/1 month, $59/1 year, $109/2 years. Subscription remains a PARENT DECISION. Leg L281-1 closed (text tier exhausted); successor is the Premium live-browser read L282-3."
    ),
    "src_oldnews_gazettes": (
        "\nUPDATE (mop-283 Pass B, 2026-11-18 ~07:20 UTC): NO Journal Officiel du Dahomey title page exists on OldNews — now confirmed at BROWSE grade, not just search grade. Leg L281-2 CLOSED-NEGATIVE. OldNews Pro 7-day trial live-browser test (L282-4) remains a parent decision."
    ),
    "src_unc_gudok_microfilm": (
        "\nUPDATE (mop-283 Pass A, 2026-11-18 ~07:18 UTC): guide VERIFIED FIRSTHAND in the text tier ('Gudok ... 1945-1988 on microfilm via UNC University Libraries'; no missing-issues qualifier for Gudok on the page — absence of a qualifier is not a completeness guarantee for Mar 1957). Catalogue record NOT obtained: the guide's catalogue link resolves to UNCb1634872 but the open failed with a network error (1 attempt; do not re-probe that URL in the text tier — live browser). Reel/call number and Mar 1957 completeness still unconfirmed. Adjacent low-priority check: UNC Letopis' gazetnykh statei (1954, 1968-2004 print; 1943-1984 microfilm) may index the 2 Mar 1957 Gudok item by topic — 1957 volume holding unverified."
    ),
    "src_msu_jo_dahomey_7036": (
        "\nUPDATE (mop-283 Pass B, 2026-11-18 ~07:20 UTC): MSU LibGuide entry re-confirmed firsthand (JO Dahomey microfilm 7036, 1894-1955); whether Dec 1955 issues are included is STILL UNCONFIRMED (no LIB. HAS qualifier, no separate catalogue record). Consult route pinned: catalogue record / staff enquiry, then read JO Dahomey Aug-Dec 1955 (leg L282-1)."
    ),
    "src_cinii_hokudai_sovsib_1957": (
        "\nUPDATE (mop-283 Pass A, 2026-11-18 ~07:15 UTC): CiNii record AA11242062 read FIRSTHAND in the text tier for the first time (previously live-browser OPAC only): 'Sovetskaya Sibir, East View Publication, [Microfilm ed.]', 'Originally published: Omsk', 'Description based on: 1919, no. 41 (26 Nov. 1919)'. Holdings line verbatim: 'Hokkaido University Library — Slavic 1919-1994', with the continuous 1948-1963 segment covering Feb-Mar 1957 — corroborating the OPAC reel 1957(1-151) '1 Jan.-30 June' finding at catalogue grade. The bibid/material-no. detail (3000055252 / 1370601413) is not shown on the CiNii page itself; that detail still rests on the mop-277/278 live-browser OPAC reads. Hokkaido enquiry draft CONFIRMED still present and unsent (mop280-A-findings.json) — parent decision pending. Do NOT cite 1,500-7,000 JPY as the inward price (mop-278 correction stands)."
    ),
}

POST_RECONCILIATION = {
    "city_count_note": "832 cities on disk (excluding '_note'); registry 2167 -> 2171 (+4); 0 rows; validate 13/13; 0 merged-chain breaks.",
    "closed_legs_this_run": [
        "L272-1 (Altaiskaya pravda Feb-Mar 1957 — CLOSED as a negative; full run read except No. 59 p. 1 + No. 71 p. 2)",
        "L281-1 (Geneanet text tier exhausted; successor L282-3 Premium read)",
        "L281-2 (no OldNews JO Dahomey page — browse-grade negative)",
        "L282-2 (JO AOF 1955 coverage confirmed at IU/LC; successor read leg L283-8)",
        "L281-3 + L282-7 (CRL 314531 identified: Kayes circle closed fonds held in Mali; successor AN Mali enquiry L283-7)",
        "L282-6 (FLARE text tier unsubmittable; successor live-browser search L283-5)",
    ],
    "do_not_retry_accounting": "Coordinator's list: a 'CARRIED FORWARD: 454 entries' marker + 52 new entries (Pass A 17 genuinely new + 1 flagged repeat, Pass B 15, Pass C 13, parent 7). Running total: 454 + 52 = 506.",
    "parent_live_browser_folded": [
        "L272-1 Altaiskaya pravda gap issues (browser-task:bd165ab1-c66c-5ab0-a33c-2f9786db461d, 07:14-07:51 UTC, 36 min): CLOSED as a negative for the Feb-Mar window — Nos. 61-64, 66-70, 72-75 read IN FULL (4 pp. each) + No. 59 p. 4 read; NO 1 Mar 1957 reform item; Loktevsky/Gornyak/Rubtsovsk not named in any time-zone connection. Only No. 59 p. 1 and No. 71 p. 2 still unread (persistent blank-pane failures, 4x/3x attempts). Date correction: Nos. 61-75 are 13-30 Mar, not 12-29 Mar. :81 re-confirmed dead (connection refused; HTTPS 404).",
        "L267-1 Krasny Altay viewer (browser-task:0075ddaf-2df8-577a-8fd1-290b6591e2c3, 07:14-07:23 UTC, 8 min): VIEWER ROUTE REFUTED — all six 1924 issues 'File not found' in the 443 viewer (control check proves the viewer works); files missing on AKUNB's systems. Next step: another holding library.",
        "L280-6 CDSP article ID (browser-task:771984ff-66a1-5110-9354-f16f6c400441, 07:14-07:15 UTC, <1 min): BLOCKED (sign-in) — East View on-demand issue page now redirects to login; no saved login; pp. 35-36 article NOT identified. Access changed since mop-280.",
        "L272-3 NGONB + L280-2 R-10 Op. 1 (browser-task:3d83ef26-8ccd-5572-ae3c-41c4231f7291, 07:14-07:21 UTC, 6 min): NGONB DNS failure again (name_not_resolved, 1 attempt). R-10 Op. 1 PDF loaded; 1924 section (pp. 78-83, dela 990-1060) read — NO time-zone title (title-search negative); candidate generic dela 1011/1021/999/1004 for a contents read; delo 1034 is the metric system.",
        "Gmail check (2026-11-18 07:13 UTC): no ANB Benin reply yet (sent 13 Nov 2026; do NOT re-send). Only hit: known NAI reply of 16 Nov 2026 (route CLOSED in mop-280).",
    ],
    "registry_amended": list(NOTE_AMENDMENTS.keys()),
    "sources_registered": list(NEW_SOURCES.keys()),
}

CHANGELOG_ENTRY = """## [0.324.0] - 2026-11-18

Mop-up-283 (Rubtsovsk/Siberia + AOF open legs) via coordinator + 3 text-tier passes + 4 parent live-browser sessions + Gmail check, all primary/PD/facts-only. 832 cities (+0), 2171 sources (+4), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — ALTAISKAYA PRAVDA FEB-MAR 1957 RUN NOW FULLY READ: NO REFORM COVERAGE; KRASNY ALTAY VIEWER ROUTE REFUTED; CRL KAYES CARTONS LOCATED IN MALI: (1) L272-1 CLOSED as a negative for the Feb-Mar window in the live browser: all 13 gap issues (Nos. 61-64, 66-70, 72-75) read IN FULL (4 pp. each) + No. 59 p. 4 read — NO 1 Mar 1957 reform item in any page read, Loktevsky district / Gornyak / Rubtsovsk NOT named in any time-zone connection. Only No. 59 p. 1 and No. 71 p. 2 still unread (persistent blank-pane failures). Combined with mop-282, the full Feb-Mar 1957 run Nos. 44-76 is now read except those 2 pages; the announcement, if printed in this paper at all, is in a Jan 1957 (or 1956) issue (new leg L283-13). Date correction: mastheads give 13-30 Mar for Nos. 61-75, not 12-29 Mar. (2) L267-1 viewer route REFUTED: all six Krasny Altay 1924 issues (K122/1924/94-99) show 'File not found' in the port-443 viewer (control check proves the viewer works) — files missing on AKUNB's systems; next step is another holding library. (3) L280-2 NARROWED: R-10 Op. 1 1924 section read (pp. 78-83, dela 990-1060) — no delo title mentions zone time; candidate generic dela 1011/1021/999/1004 identified for a contents read (delo 1034 is the metric system). (4) AOF: CiNii AA11242062 verified firsthand in the text tier (Hokkaido Sovetskaya Sibir holding 1919-1994, continuous 1948-1963 segment covers Feb-Mar 1957); JO AOF 1955 coverage CONFIRMED at IU/LC, both halves (L282-2 closed; read leg L283-8); CRL 314531 identified as the Kayes circle's closed fonds held IN MALI, not at CRL (L281-3/L282-7 closed; AN Mali enquiry L283-7); Lefebvre 2006 verified firsthand in full via Cairn, with a new §10 access caveat (post-early-1960s material mostly non-consultable in practice — a May 1970 read may need a Director's derogation); Yale MS 1552 holds Le Temps du Niger 1963 (new US holding, leg L283-3); Geneanet Premium price pinned ($8.90/1mo, $59/yr, $109/2yr); no OldNews JO Dahomey page exists (browse grade, L281-2 closed). (5) CDSP: East View on-demand issue page now REQUIRES SIGN-IN (access changed since mop-280) — pp. 35-36 article NOT identified (L280-6 blocked). (6) NGONB DNS failure again in the live browser; new live-browser routes: East View Sovetskaya Sibir on-demand page (L283-9), archportal.nso.ru GANO GIS (L283-10), altarchives.ru GAAK opisi portal (L283-11). (7) Gmail: no ANB Benin reply yet (do NOT re-send). Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still unencodable — no district-level witness. 46 open legs carried to mop-284. Findings: hidden_files/mop283-A/B/C-findings.json, mop283-summary.json, mop283-parent-addendum.json; encoder: tools/mop283_encode.py; summary builder: tools/mop283_build_summary.py.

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
        assert "UPDATE (mop-283" not in reg[key].get("note", ""), key
        reg[key]["note"] = reg[key].get("note", "") + update
    json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
    print(f"registry: {n_reg_before} -> {len(reg)} sources (+{len(NEW_SOURCES)}), {len(NOTE_AMENDMENTS)} notes amended")

    s = json.load(open(SUMMARY))
    s["post_reconciliation"] = POST_RECONCILIATION
    assert len(s["open_legs_mop284"]) == 46, len(s["open_legs_mop284"])
    assert len(s["do_not_retry"]) == 53, len(s["do_not_retry"])
    json.dump(s, open(SUMMARY, "w"), indent=1, ensure_ascii=False)
    print(f"summary: open legs {len(s['open_legs_mop284'])}; do_not_retry {len(s['do_not_retry'])} in-file")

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
    assert old.startswith("## [0.323.0]"), old[:40]
    with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
        f.write(CHANGELOG_ENTRY + old)
    print("CHANGELOG 0.324.0 prepended")


if __name__ == "__main__":
    main()
