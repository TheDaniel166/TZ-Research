#!/usr/bin/env python3
"""mop-up-288 encoder (parent).

- Registers 0 new sources (0 city rows this run — cities.json untouched;
  the Ostrovsky '1919' citation and the ProQuest catalog coverage are
  lead-grade and recorded via amended notes, not new entries; the
  Harvard HOLLIS route is guide-grade and likewise recorded via notes).
- Amends 14 existing source notes with mop-288 results.
- Amends hidden_files/mop288-summary.json with post_reconciliation.
- Regenerates ATTRIBUTIONS.md; prepends CHANGELOG 0.329.0.
- Does NOT touch research_progress.json (parent handles the lock) and
  does NOT touch cities.json (0 rows).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "..")
REG = os.path.join(DB, "sources", "registry.json")
SUMMARY = os.path.join(DB, "..", "hidden_files", "mop288-summary.json")
CITIES = os.path.join(DB, "data", "cities.json")

NEW_SOURCES = {}

NOTE_AMENDMENTS = {
    "src_iaoo_sibrevkom_1959": (
        "\nUPDATE (mop-288 Pass A, 2026-11-18, L284-5): FIFTH '1919' attestation (lead grade) — L. K. Ostrovsky, 'Polyaki v Zapadnoy Sibiri' (iknigi.net, crawled 2 days ago), cites 'Sibirskiy revolyutsionnyy komitet (Sibrevkom). Avgust 1919 – dekabr 1925: sb. dokumentov i materialov. Novosibirsk, 1959.' Wikipedia ru/en leads re-confirm the same 'Avgust 1919 — dekabr 1925' citation. Weight now FIVE bibliography attestations of '1919' against IAOO's single 'avgust 1918'. HathiTrust site angle: no 1959 collection record (only unrelated revolutionary-movement titles). No catalogue record or ILL holding surfaced. Discrepancy stands formally — only the collection itself settles it."
    ),
    "src_letopisi_dlibrary": (
        "\nUPDATE (mop-288 Pass A, 2026-11-18, L284-8): NEW ROUTE at guide grade — Harvard's Soviet History guide states the 1936-1987 Letopis' issues 'are available online through HOLLIS as Nauchno-izdatel\\'skii proekt \"Elektronnaia kollektsiia Letopisei RKP za 100 let (1917-2017 gg.)\"' — i.e. the 1957 volume is in the HOLLIS online collection (Harvard-authenticated). Duke's guide confirms fee-based online access to Letopis' gazetnykh statei via the Russian National Bibliography. letopisi.dlibrary.org pricing/access terms did NOT newly surface (UNC: 'a subscription service exists in the Russian Federation: http://letopisi.dlibrary.org; UNC University Libraries is investigating it'). UW remains a closed negative for 1957 (microfilm A5563 skips 1957)."
    ),
    "src_unc_letopis": (
        "\nUPDATE (mop-288 Pass A, 2026-11-18, L284-8): Harvard Widener Slav 590.154 (1956-) print holding re-confirmed verbatim via Harvard's newspaper guide ('Letopis\\' gazetnykh statei, 1956- . LOCATION: Widener: Slav 590.154') — the untested print target for the 1957 volume. Harvard's Soviet History guide adds the HOLLIS online route for the 1936-1987 run (Harvard-authenticated); see src_letopisi_dlibrary."
    ),
    "src_mop228_proquest_french_studies_catalog": (
        "\nUPDATE (mop-288 Pass B, 2026-11-18, L282-1): ADVANCED (partial) — the catalog lists 'Journal officiel du Dahomey * 1894-1937, 1942, 1945-1950 & 1953-1955 Benin Includes Supplements 1953-1956 23 reels 35mm' — lead-grade coverage evidence that a commercial 35mm microfilm set runs through 1955 with supplements through 1956. This is a commercial sales catalog, not a holdings record: it corroborates that a Dec 1955 microfilm run exists in the trade, but does NOT prove MSU's own 7036 set is the same filming or that its last reel reaches Dec 1955."
    ),
    "src_msu_jo_dahomey_7036": (
        "\nUPDATE (mop-288 Pass B, 2026-11-18, L282-1): ProQuest French Studies subject catalog (yumpu) lists a JO Dahomey microfilm set '1894-1937, 1942, 1945-1950 & 1953-1955 ... Includes Supplements 1953-1956, 23 reels 35mm' — lead-grade coverage evidence a Dec 1955 run exists in the trade, but it does NOT prove MSU's 7036 set is the same filming or that its last reel reaches Dec 1955. MSU LibGuide still reads bare '(1894-1955)' (mop-285, not re-opened). Daniel's 15 Nov email to MSU (Mr Ponder) still unanswered per the mop-287 parent Gmail check; do not contact MSU."
    ),
    "onep-contact-lesahel": (
        "\nUPDATE (mop-288 Pass B, 2026-11-18, L282-8): NEW alternate contact surfaced — contact@lesahel.org appears in the Le Sahel masthead alongside onep@intnet.ne (multiple yumpu renderings of Le Sahel / Sahel Dimanche mastheads: 'E-mail : onep@intnet.ne contact@lesahel.org Site web : www.lesahel.ne'). Also surfaced: ONEP mobile +227 89 43 26 20 (lesahel.org place listing, search grade) and fax 20 73 30 90, plus the www.lesahel.ne domain variant (vs lesahel.org). All contact details are search grade; deliverability of BOTH emails is unconfirmed. NOTHING SENT — any ONEP enquiry is a PARENT DECISION. May 1970 Le Temps du Niger search negative; LIBRIS 2254090 re-confirmed (NAI only holding, No 1-3023 1966-1973)."
    ),
    "src_dnam_mali": (
        "\nUPDATE (mop-288 Pass B, 2026-11-18, L284-1/L284-2): DNAM enquiry draft REFINED (full text in mop288-B-findings.json, l284_1_draft_email_refined): carton 1D/3-4 corrected from '1955-1956' to '1938-1956 (dont une sous-serie 1955-1956)' — the CRL inventory gives TWO mentions for 1D/3-4, so the email now asks DNAM to clarify the carton's exact contents; inventory citation tightened ('repertoire d\\'aout 2010, 275 cartons, numerise par le Center for Research Libraries, cote CRL 314531'); both cartons noted as covering the Jan-Feb 1956 window. NOT SENT — sending remains a PARENT DECISION. Site watch: DNAM site still stale (last news 17 Aug 2023); latest Kayes item still the 2-4 Sep 2020 mission article — new detail rendered from it: the burned bureaus held '300 metres lineaires' of documents including archives dating from 1896."
    ),
    "src_yale_ms1552_niger": (
        "\nUPDATE (mop-288 Pass B, 2026-11-18, L283-3): NEGATIVE — site:archives.yale.edu 'MS 1552' Niger returns 'No results found'; the Archives at Yale host exposes no MS 1552 / Niger Collection record to the search index. The finding aid on ead-pdfs.library.yale.edu/3419.pdf (export 10 Jan 2025) stands as the current version: MS 1552, 1960-1996, 0.77 linear feet; accession 2015-M-001 b.1 f.1 'Printed material 1960-1991' still unitemised; Le Temps du Niger only in accession 2010-M-077 b.1 f.1 (1963). No itemisation or digitised content has appeared. Reading-room request remains the only route; reproduction enquiry is a parent decision."
    ),
    "src_akunb_elib_krasny_altay": (
        "\nUPDATE (mop-288 parent live browser, 2026-11-18 22:16-22:24 UTC, L284-6, browser-task:a8e90b44-764f-599f-89e5-60f5723c0641): YEAR-LINK ANSWERED — the 1924 year link (elib.altlib.ru/arkhiv-gazet/22-krasnyj-altaj/249-krasnyj-altaj-1924) renders the FULL issue list by month (Jan Nos. 1-25 ... Dec Nos. 274-297). Nos. 94-99 present (No. 94 24 Apr, No. 95 25 Apr, No. 96 26 Apr, No. 97 30 Apr, No. 98 1 May, No. 99 3 May). Link targets (read from the page, NOT opened): direct :81 PDFs irbis.akunb.altlib.ru:81/pm/pm000040/pm0000401924094.pdf through ...1924099.pdf. The page offers NOTHING beyond those links: no HTML full text, no OCR, no alternative viewer, no elib-hosted copy. Anomalies: April jumps No. 96 (26 Apr) to No. 97 (30 Apr) — no 27-29 Apr issues listed; October lists No. 243 twice (22/23 Oct) with no No. 242. The :81 PDF route stays refuted (files missing server-side, mop-283)."
    ),
    "src_cdl_eastview_infoteka": (
        "\nUPDATE (mop-288 parent live browser, 2026-11-18 22:16-22:24 UTC, L284-7, browser-task:a8e90b44-764f-599f-89e5-60f5723c0641): STOPPED AT SIGN-IN — online.infoteka.com redirects to /login (Username/Password form, 'Log in by IP', OpenAthens 'Find your institution'); no database list, no Gudok entry, no coverage dates visible without signing in. Public East View site searches (eastview.com/?s=Gudok and ?s=Infoteka) both returned 'Nothing Found', 0 results — no public UDB-to-Infoteka migration list found there. Whether Gudok is listed as migrated on Infoteka, and what coverage dates Infoteka shows, could NOT be determined; UChicago 1918-2022 vs Harvard DA-GUDO 1920-2018 / BSB 127,957 pp. discrepancy stays unreconciled. The migration itself stays settled at guide grade via the Ex Libris 360 KB note (mop-287). Do NOT re-probe Infoteka expecting a public list."
    ),
    "src_geneanet_jo_soudan": (
        "\nUPDATE (mop-288 Pass B, 2026-11-18, L282-3): NEGATIVE — mirror hunt (Geneanet excluded) found no mirror of either target issue (JO Soudan 1956/01/06 or 1956/01/10). Geneanet remains the only known host for both issues; free snippets are name-index entries only and consultation is Premium-only ('La consultation du document est reservee aux abonnes Premium'). Premium read ($8.90/1mo) remains a PARENT DECISION. Do NOT attempt purchase."
    ),
    "src_unc_gudok_microfilm": (
        "\nUPDATE (mop-288 Pass B, 2026-11-18, L282-10): NEGATIVE — exact catalogue-record-number angle ('UNCb1634872'): pure noise (genetics UNITE/ClinVar UNC80, NC State photo collections, NIH manuscripts); no UNC catalogue record and no Gudok hit surfaced. The UNC guide-grade holding stands (Gudok 1945-1988 on microfilm via UNC); Mar 1957 / 2 Mar 1957 issue-level completeness still unknown; catalogue record UNCb1634872 not re-probed per do-not-retry (network error in mop-282; live browser only). Reading-room/ILL leg stands. Do not repeat this phrasing."
    ),
    "src_cinii_hokudai_sovsib_1957": (
        "\nUPDATE (mop-288 Pass C, 2026-11-18, L276-1): SRC contact NOT found — slv@lib.hokudai.ac.jp did NOT surface verbatim on any indexed page (still unverified); no SRC contact email, enquiry form, or overseas-researcher microfilm route surfaced. SRC News no. 17 one-week warehouse rule re-confirmed verbatim ('Back issues of newspapers are the exception... request the necessary parts one week before'). NEW holdings figure: global.hokudai.ac.jp (crawled 3h ago) lists the Slavic-Eurasian Research Center at 81,476 books (3,618 Japanese + 77,858 foreign), data as of 31 Mar 2026. CiNii AA11242062 NOT re-verified (already re-verified mop-285/286/287). Hokkaido SRC enquiry draft (in mop280-A-findings.json) still UNSENT — parent decision; outward-price figure not re-asked."
    ),
    "src_irbis64_altlib_viewer": (
        "\nUPDATE (mop-288 parent, 2026-11-18, L284-9): NOT re-probed this run per mop-287 do-not-retry (viewer down ERR_CONNECTION_REFUSED, mop-287). Dec 1956 Altaiskaya pravda sweep remains stalled at No. 303 (28 Dec 1956); resume ONLY when the viewer is known to have returned to service. Jan 1957 sweep remains complete except 8 blank pages; Dec Nos. 305/304 remain read (mop-286)."
    ),
}

POST_RECONCILIATION = {
    "city_count_note": "832 cities on disk (excluding '_note'); registry 2198 -> 2198 (+0, 14 notes amended); 0 rows; validate 13/13; 0 merged-chain breaks.",
    "closed_legs_this_run": [],
    "folded_legs_this_run": [],
    "not_worked_this_run": [
        "L272-9 (Zvezda Perm 1957 — not assigned to any pass this run)",
        "L272-10+L275-3 (Bakulin-Blinov 1968 appendix — not assigned this run)",
        "L269-12 (Shokalskaya life sketch — not assigned this run)",
        "L274-3 (East View Gudok archive — not assigned this run)",
        "L274-7 (Zvezda Perm firsthand read — not assigned this run)",
        "L280-6 (CDSP No. 7 article identification — not assigned this run)",
        "L283-9 (East View Sovetskaya Sibir on-demand — not assigned this run)",
    ],
    "do_not_retry_accounting": "Coordinator's list: a 'CARRIED FORWARD: 664 entries' marker + 38 new entries (Pass A 15, Pass B 13, Pass C 7, parent 3). Running total: 664 + 38 = 702.",
    "parent_live_browser_folded": [
        "L284-6 AKUNB Krasny Altay 1924 year-link (browser-task:a8e90b44-764f-599f-89e5-60f5723c0641, 22:16-22:24 UTC): ANSWERED — full 1924 issue list renders; Nos. 94-99 present with dates; only links are the :81 PDFs (not opened); no HTML/OCR/alternative viewer. L267-1's next step stays another holding library.",
        "L283-12 perm-book.ru Zvezda (same browser task): INDEX-ONLY — 'Zvezda (Perm)' is plain unlinked text in the periodicals index; no per-title page, no 1957 holdings. Print leg stands.",
        "L284-7 Infoteka Gudok migration list (same browser task): STOPPED AT SIGN-IN — online.infoteka.com redirects to /login; eastview.com searches for 'Gudok'/'Infoteka' both 'Nothing Found'. No public migration list; coverage discrepancy unreconciled.",
        "L284-9/L283-13 Dec 1956 sweep: NOT re-probed this run per mop-287 do-not-retry (viewer down). Still stalled at No. 303.",
        "Gmail check (2026-11-18 ~22:16 UTC): NO new mail. Only hit was the already-recorded ANB Benin acknowledgement (message 1a1ef333335e6c93). No ANB/CCODJO/NAI/DNAM/MSU replies; Daniel's 15 Nov MSU email still unanswered. No reply sent.",
    ],
    "registry_amended": list(NOTE_AMENDMENTS.keys()),
    "sources_registered": list(NEW_SOURCES.keys()),
    "sources_not_registered_url_dups": [],
}

CHANGELOG_ENTRY = """## [0.329.0] - 2026-11-18

Mop-up-288 (Rubtsovsk/Siberia + AOF open legs) via coordinator + 3 text-tier passes + 1 parent live-browser session + Gmail check, all primary/PD/facts-only. 832 cities (+0), 2198 sources (+0, 14 notes amended), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — SIBREVKOM '1919' NOW 5-TO-1; HARVARD HOLLIS LETOPIS' ROUTE; JO DAHOMEY MICROFILM COVERAGE; KRASNY ALTAY YEAR-LINK ANSWERED: (1) Siberia: fifth '1919' attestation for the 1959 Sibrevkom collection — L. K. Ostrovsky, 'Polyaki v Zapadnoy Sibiri' (iknigi.net), cites 'Avgust 1919 – dekabr 1925' (lead grade only; no WorldCat/HathiTrust record). NEW guide-grade route for the Letopis' 1957 volume: Harvard's Soviet History guide states the 1936-1987 issues are 'available online through HOLLIS' as the RKP electronic collection (Harvard-authenticated); Widener Slav 590.154 (1956-) print re-confirmed; Duke confirms fee-based access via the Russian National Bibliography; letopisi.dlibrary.org pricing still not surfaced. Hokkaido SRC contact NOT found — slv@lib.hokudai.ac.jp did not surface verbatim; no SRC contact email, enquiry form, or overseas microfilm route; SRC News no. 17 one-week warehouse rule re-confirmed; new holdings figure 81,476 books (31 Mar 2026); enquiry draft still UNSENT. IANA tz-list thread re-confirms the 1957 two-time-zones story false ('Time was changed in the early 1920's - not in 1957'). (2) AOF: ProQuest French Studies subject catalog lists JO Dahomey microfilm '1894-1937, 1942, 1945-1950 & 1953-1955 ... Includes Supplements 1953-1956, 23 reels 35mm' — lead-grade evidence a Dec 1955 microfilm run exists in the trade; does NOT prove MSU's 7036 set is the same filming; Daniel's 15 Nov MSU email still unanswered. DNAM draft REFINED (carton 1D/3-4 corrected to '1938-1956 (dont une sous-serie 1955-1956)', CRL cote 314531 added, clarification question added) — still UNSENT, parent decision; burned Kayes bureaus held 300 m of documents incl. archives from 1896. NEW contacts: ONEP alternate contact@lesahel.org + mobile +227 89 43 26 20 (search grade, deliverability unconfirmed, nothing sent); AN Niger BP 550 / tel 227-20-72-2682 and JORN publisher BP 116 / tel 227-20-72-2059 (directory grade). Geneanet mirror hunt negative — Geneanet is the only host for JO Soudan 1956/01/06 + 1956/01/10; Premium read still a parent decision. (3) Parent live browser: AKUNB Krasny Altay 1924 year-link ANSWERED — full issue list renders, Nos. 94-99 present with dates, but the only links are the :81 PDFs already known missing server-side (no HTML/OCR/alternative viewer); perm-book.ru is index-only for Zvezda (no per-title page, no 1957 holdings); Infoteka is login-walled with no public migration list (eastview.com searches 'Nothing Found'), so the Gudok coverage discrepancy stays unreconciled. Dec 1956 Altaiskaya pravda sweep NOT re-attempted (viewer down mop-287; resume at No. 303 only when the host is known returned). (4) Gmail: no new mail; Daniel's 15 Nov MSU email still unanswered. (5) Transport: no DNS-dead host re-probed in the text tier this run (record-only per do-not-retry). 7 legs not worked this run. Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still unencodable — no district-level witness. 47 open legs carried to mop-289. Findings: hidden_files/mop288-A/B/C-findings.json, mop288-summary.json, mop288-parent-addendum.json; encoder: tools/mop288_encode.py; summary builder: tools/mop288_build_summary.py.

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
        assert "UPDATE (mop-288" not in reg[key].get("note", ""), key
        reg[key]["note"] = reg[key].get("note", "") + update
    json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
    print(f"registry: {n_reg_before} -> {len(reg)} sources (+{len(NEW_SOURCES)}), {len(NOTE_AMENDMENTS)} notes amended")

    s = json.load(open(SUMMARY))
    s["post_reconciliation"] = POST_RECONCILIATION
    assert len(s["open_legs_mop289"]) == 47, len(s["open_legs_mop289"])
    assert len(s["do_not_retry"]) == 39, len(s["do_not_retry"])
    json.dump(s, open(SUMMARY, "w"), indent=1, ensure_ascii=False)
    print(f"summary: open legs {len(s['open_legs_mop289'])}; do_not_retry {len(s['do_not_retry'])} in-file")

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
    assert old.startswith("## [0.328.0]"), old[:40]
    with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
        f.write(CHANGELOG_ENTRY + old)
    print("CHANGELOG 0.329.0 prepended")


if __name__ == "__main__":
    main()
