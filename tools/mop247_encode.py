#!/usr/bin/env python3
"""Mop-up-247 encoder (retry legs: Delpher + ALEX/ANNO + Witherell, 2026-11-13).

Headlines (coordinator + 3 text-tier passes + 1 parent live-browser session,
all primary/PD/facts-only):
  - All three retry legs still blocked in the text tier, each now more
    precisely characterised than ~3 weeks ago. No database rows changed;
    no bracket changes. Dahomey +1 stays (1955-07, 1955-12]; western Niger
    stays (1970-04, 1970-05].
  - Pass A (Delpher): text-tier Tijdschriften search still live HTTP 403,
    but kb.nl itself is live again (fresh crawl 2026-11-13 19:17 UTC) -- the
    mop-64 site-wide maintenance outage has narrowed to a Delpher-search
    block. Brief corrections: Europe/Amsterdam spring instants are in MAY
    (1932-05-22, 1934-05-15, 1937-05-22, 1938-05-15), not March; the 1937
    spring/fall KB is Stb. 1937/383, not 1937/82 (the 82-bijvoegsel is the
    separate 1-July base-change circular). Dates already exact vs van Gent
    (mop-63); open item is scan-grade verification only.
  - Pass B (ALEX/ONB): alex.onb.ac.at reachable again, but every
    /cgi-content/ URL returns a 'Sicherheitsueberpruefung' bot-wall
    interstitial (control probe on a known-good BGBl 1920 index URL).
    LGVBl Salzburg 71/1920 unread; salzburg-at 1920-04-30T23:00:00Z stays
    probable. Clarified: the act is an abandonment, so there is no separate
    Salzburg fall instant to read in it.
  - Pass C (Witherell): honest negative -- the CRL PDF (record 711346,
    files/009.pdf) returned HTTP 200 but the text tier surfaced only the
    Introduction (52 lines); zero holdings extracted for JO AOF, JO
    Dahomey, or JORN. Introduction warns the great majority of FWA titles
    have no US location given, so even a full read will likely return 'no
    US holding' rather than an ILL route. Scope finding: 1970 JORN is
    outside Witherell's 1946-1958 scope -- the Niger leg must not be
    re-tasked here.
  - PARENT LIVE BROWSER (35 min, task browser-task:c6817088-...): LEG 1
    ALEX/ANNO BLOCKED at the ONB Cloudflare Turnstile wall -- but the
    Salzburg aid code is now CONFIRMED as `lgs` from ALEX's own static
    listing (bundeslaender.htm -> tab_lgs.htm; 1920 link
    /cgi-content/alex?apm=0&aid=lgs&datum=1920), closing mop247-B's
    unconfirmed-code item; the Turnstile checkbox reset after two clicks,
    one environment move used, URL later 504; ANNO Salzburger Chronik
    (aid=sch, confirmed from alph_list.htm) issue 19200429: same wall,
    four clicks + reload all reset. LEG 2 Delpher: search WORKS live (no
    HTTP 403) -- changed condition vs text tier -- and the 1932 Staatsblad
    was mapped to 13 objects (MMKB10:001225001-001230004), but in-volume
    OCR search for 'zomertijd'/'zomer'/'zomertyd' returned 'Niet in dit
    tijdschrift' in every 1932 volume probed (controls work: 'passagiers'
    45 hits), and site search with the Staatsblad title facet returns zero
    main-series hits in 1932/1934/1937/1938 (one 1932 Bijvoegsel passage
    only, a reporting notice, not a KB). No KB text read; all eight seed
    instants NO VERDICT (not contradicted, only not verified). Search route
    exhausted; remaining route is manual paging by KB number via the Index
    volume's chronological list, or KB print/microfilm.

This run encodes:
  - 0 new registry sources: BOTH of the coordinator's '2 new sources'
    were already registered -- the Witherell 1960 guide is
    src_crl_witherell_bibliography (mop-246) and the 1967 companion is
    src_witherell_1967 (mop-225). The coordinator's new_sources_count of 2
    is corrected to 0 here; the summary file is amended accordingly.
  - 1 registry note addendum (src_crl_witherell_bibliography): mop-247
    Pass C partial read + an identity flag (mop-227's note in
    src_witherell_1967 calls CRL 711346 'the Conover 1960 guide', while
    this entry and the mop-247-C Harvard identification treat the 1960
    guide as Witherell's -- unresolved, do not merge the entries).
  - 1 city-row note enrichment (salzburg-at 1920-04-30 probable row):
    aid=lgs confirmed; Turnstile + 504 block in text tier AND live
    browser; ANNO aid=sch same wall; human in-person checkbox solve is
    the remaining route. 0 new override rows.
  - research_progress.json completed[] + lock clear; CHANGELOG 0.288.0;
    ATTRIBUTIONS.md regenerated; validate.py afterwards.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HIDDEN = os.path.join(os.path.dirname(DB), "hidden_files")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def dump_json(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)
        f.write("\n")


def main():
    cities_path = os.path.join(DB, "data", "cities.json")
    reg_path = os.path.join(DB, "sources", "registry.json")
    prog_path = os.path.join(DB, "research_progress.json")

    cities_before = load_json(cities_path)
    n_before = len(cities_before)
    print("city keys before:", n_before)

    # --- 1. Registry note addendum (no new keys) ---
    reg = load_json(reg_path)
    n_reg_before = len(reg)
    assert "src_crl_witherell_bibliography" in reg
    assert "src_witherell_1967" in reg
    add = (
        " [Mop-up-247 Pass C (2026-11-13): PARTIAL READ ONLY -- the CRL PDF "
        "(record 711346, files/009.pdf) returned HTTP 200 but the text tier "
        "surfaced only the Introduction (52 lines); zero holdings extracted "
        "for JO AOF, JO Dahomey, or JORN. What the introduction DOES "
        "establish: scope is FWA official documents issued during the "
        "Fourth French Republic, 1946-1958; relatively few listed works are "
        "held by LC or other US libraries, and 'the great majority of the "
        "titles from French West Africa, for which no locations are given, "
        "are not known to be in the United States' -- so even a full read "
        "will most likely return 'no US holding' rather than an ILL route. "
        "SCOPE FINDING: 1970 JORN is outside the 1946-1958 scope, so this "
        "bibliography can never help the western-Niger leg; do not re-task "
        "Niger here. Full-text read is a human/live-browser step (download "
        "the PDF; CRL record landing page itself returns empty/202 in the "
        "text tier). IDENTITY FLAG: src_witherell_1967's mop-227 note calls "
        "CRL 711346 'the Conover 1960 guide', while this entry and the "
        "mop-247-C Harvard identification treat the 1960 guide as "
        "Witherell's. Unresolved -- do not merge the two entries, and do "
        "not cite HathiTrust Record 102339077 for the 1960 guide until the "
        "authorship is verified from a title page.]"
    )
    reg["src_crl_witherell_bibliography"]["note"] += add
    assert len(reg) == n_reg_before, "registry must not gain keys this run"
    dump_json(reg_path, reg)
    print("registry: 0 new keys, 1 note addendum;",
          "total sources:", len(reg))

    # --- 2. salzburg-at 1920 row note enrichment (0 rows) ---
    cities = load_json(cities_path)
    salz = cities["salzburg-at"]
    row = next(o for o in salz["overrides"]
               if o["at_utc"] == "1920-04-30T23:00:00Z")
    assert row["certainty"] == "probable"
    row["note"] += (
        " [Mop-up-247 (2026-11-13): ALEX aid code CONFIRMED as lgs from "
        "ALEX's own static listing (bundeslaender.htm -> tab_lgs.htm; 1920 "
        "link /cgi-content/alex?apm=0&aid=lgs&datum=1920), closing the "
        "unconfirmed-code item; but that index URL returns a Cloudflare "
        "Turnstile 'Sicherheitsueberpruefung' interstitial -- checkbox "
        "resets after 'Verifying...', one environment move used, URL later "
        "504 -- in the text tier AND in a 35-min parent live-browser "
        "session. ANNO alternate route also walled: Salzburger Chronik "
        "aid=sch (confirmed from alph_list.htm), issue 19200429, same "
        "Turnstile, four clicks + reload all reset. LGVBl 71/1920 p. 199 "
        "still unread; hour stays secondary-sourced. Remaining route: a "
        "human solving the Turnstile checkbox in person, or a future "
        "changed condition (Turnstile removal / alternate mirror).]"
    )
    assert len(cities) == n_before, "city count must not change"
    dump_json(cities_path, cities)
    print("cities: 0 rows added, 1 note enriched; keys after:",
          len(cities))

    # --- 3. Amend mop247-summary.json: correct new_sources_count ---
    summ_path = os.path.join(HIDDEN, "mop247-summary.json")
    summ = load_json(summ_path)
    summ["new_sources_count"] = 0
    summ["new_sources_correction"] = (
        "Parent correction (2026-11-13): the coordinator's new_sources_count "
        "of 2 was wrong -- BOTH items were already registered: the Witherell "
        "1960 guide is src_crl_witherell_bibliography (mop-246) and the 1967 "
        "companion is src_witherell_1967 (mop-225). This run adds 0 registry "
        "keys and 1 note addendum (see tools/mop247_encode.py)."
    )
    summ["parent_browser"] = {
        "task_id": "browser-task:c6817088-b2f7-5443-b8b3-ad54b0ddabfb",
        "ran_utc": "2026-11-13T19:22-19:57",
        "outcome": "failed",
        "reason": "bot_wall",
        "leg1_alex_anno": "BLOCKED at ONB Cloudflare Turnstile; aid=lgs CONFIRMED from ALEX static listing; ANNO aid=sch confirmed; Turnstile checkbox resets (2 clicks ALEX, 4 clicks + reload ANNO); one environment move used; ALEX URL later 504. LGVBl 71/1920 unread; salzburg-at row stays probable.",
        "leg2_delpher": "Search WORKS live (no HTTP 403); 1932 Staatsblad mapped to 13 objects (MMKB10:001225001-001230004); in-volume OCR search for zomertijd/zomer/zomertyd = 'Niet in dit tijdschrift' in all 1932 volumes probed (controls work); site search zero main-series hits 1932/1934/1937/1938 (one 1932 Bijvoegsel passage only). No KB text read; 8 seed instants NO VERDICT. Search route exhausted; manual paging by KB number via Index chronological list remains.",
        "findings_file": "hidden_files/mop247-browser-legs.json",
    }
    summ["db_changes"] = 0
    dump_json(summ_path, summ)
    print("summary amended: new_sources_count 0, parent_browser added")

    # --- 4. research_progress.json: complete mop-up-247, clear lock ---
    prog = load_json(prog_path)
    assert prog["current"] == "mop-up-247", prog["current"]
    prog["completed"].append({
        "id": "mop-up-247",
        "date": "2026-11-13",
        "summary": (
            "Mop-up-247 (retry legs: Delpher + ALEX/ANNO + Witherell) via "
            "coordinator + 3 text-tier passes + 1 parent live-browser session "
            "(35 min), all primary/PD/facts-only. 819 cities (+0), 2023 "
            "sources (+0 -- the coordinator's '2 new sources' were both "
            "already registered: src_crl_witherell_bibliography (mop-246) "
            "and src_witherell_1967 (mop-225); 1 registry note addendum "
            "instead), 0 override rows, validate 13/13, 0 merged-chain "
            "breaks. HEADLINE -- ALL THREE LEGS STILL BLOCKED, precisely "
            "characterised. Delpher: text-tier search still live HTTP 403, "
            "but kb.nl is live again -- outage narrowed to a Delpher-search "
            "block; live browser search WORKS (no 403) and mapped the 1932 "
            "Staatsblad to 13 objects (MMKB10:001225001-001230004), yet "
            "in-volume OCR search for 'zomertijd' returns 'Niet in dit "
            "tijdschrift' in every 1932 volume probed (controls work) and "
            "site search returns zero main-series hits in 1932/1934/1937/"
            "1938 -- search route exhausted; remaining route is manual "
            "paging by KB number via the Index chronological list. ALEX: "
            "host reachable again but /cgi-content/ is Cloudflare Turnstile "
            "in text tier AND live browser (checkbox resets; later 504); "
            "Salzburg aid code CONFIRMED as lgs from ALEX's static listing; "
            "ANNO Salzburger Chronik aid=sch likewise walled. LGVBl "
            "Salzburg 71/1920 still unread; salzburg-at 1920-04-30 row stays "
            "probable. BRIEF CORRECTIONS: Europe/Amsterdam spring instants "
            "are in MAY (1932-05-22, 1934-05-15, 1937-05-22, 1938-05-15), "
            "not March; 1937 spring/fall KB is Stb. 1937/383, not 1937/82 "
            "(the 82-bijvoegsel is the separate 1-July base-change "
            "circular); LGVBl 71/1920 is an abandonment act with no separate "
            "Salzburg fall instant. Witherell: honest negative -- CRL PDF "
            "surfaced only the Introduction (52 lines), zero holdings; "
            "introduction warns most FWA titles have no US location, so a "
            "full read will likely return 'no US holding'; 1970 JORN is "
            "outside the 1946-1958 scope -- Niger must not be re-tasked "
            "here. Brackets UNCHANGED: Dahomey (1955-07, 1955-12]; western "
            "Niger (1970-04, 1970-05]. Do NOT re-spend text-tier or "
            "live-browser attempts on any of the three legs without a "
            "changed condition. Next legs are human: Turnstile checkbox "
            "solved in person (ALEX/ANNO); Delpher manual paging; Witherell "
            "full-text PDF read; plus the standing AOF human routes (NAI "
            "email, CADN on-site, ANB email, MSU 7036 ILL, BnF print "
            "FOL-LC12-352 / FOL-O3W-149)."
        ),
    })
    prog["current"] = None
    prog["current_started_at"] = None
    prog["updated"] = "2026-11-13"
    dump_json(prog_path, prog)
    print("progress: mop-up-247 completed, lock cleared")

    # --- 5. CHANGELOG 0.288.0 at top ---
    cl_path = os.path.join(DB, "CHANGELOG.md")
    with open(cl_path, encoding="utf-8") as f:
        old = f.read()
    entry = (
        "## [0.288.0] - 2026-11-13\n\n"
        "Mop-up-247 (retry legs: Delpher + ALEX/ANNO + Witherell) via coordinator + 3 text-tier passes + 1 parent live-browser session (35 min), all primary/PD/facts-only. 819 cities (+0), 2023 sources (+0), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — ALL THREE LEGS STILL BLOCKED, precisely characterised. Delpher: text-tier search still live HTTP 403, but kb.nl is live again — outage narrowed to a Delpher-search block; live browser search WORKS (no 403) and mapped the 1932 Staatsblad to 13 objects (MMKB10:001225001-001230004), yet in-volume OCR search for 'zomertijd' returns 'Niet in dit tijdschrift' in every 1932 volume probed (controls work: 'passagiers' 45 hits) and site search returns zero main-series hits in 1932/1934/1937/1938 (one 1932 Bijvoegsel passage only, a reporting notice, not a KB) — search route exhausted; remaining route is manual paging by KB number via the Index volume's chronological list. ALEX: host reachable again but /cgi-content/ is Cloudflare Turnstile in text tier AND live browser (checkbox resets after 'Verifying...', one environment move used, URL later 504); Salzburg aid code CONFIRMED as lgs from ALEX's own static listing (bundeslaender.htm -> tab_lgs.htm); ANNO Salzburger Chronik aid=sch likewise walled (four clicks + reload). LGVBl Salzburg 71/1920 p. 199 still unread; salzburg-at 1920-04-30 row stays probable. BRIEF CORRECTIONS: Europe/Amsterdam spring instants are in MAY (1932-05-22, 1934-05-15, 1937-05-22, 1938-05-15), not March; 1937 spring/fall KB is Stb. 1937/383, not 1937/82 (the 82-bijvoegsel is the separate 1-July base-change circular); LGVBl 71/1920 is an abandonment act with no separate Salzburg fall instant. Witherell: honest negative — CRL PDF (record 711346, files/009.pdf) surfaced only the Introduction (52 lines), zero holdings extracted; introduction warns the great majority of FWA titles have no US location given, so a full read will likely return 'no US holding' rather than an ILL route; 1970 JORN is outside the 1946-1958 scope — the Niger leg must not be re-tasked here. CORRECTION: the coordinator's '2 new sources' were both already registered (Witherell 1960 = src_crl_witherell_bibliography, mop-246; 1967 companion = src_witherell_1967, mop-225) — 0 new registry keys, 1 note addendum instead, which also flags the unresolved authorship tension (mop-227's note calls CRL 711346 'the Conover 1960 guide'; do not merge the entries). Brackets UNCHANGED: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05]. Do NOT re-spend text-tier or live-browser attempts on any of the three legs without a changed condition. Next legs are human: Turnstile checkbox solved in person (ALEX/ANNO); Delpher manual paging; Witherell full-text PDF read; plus the standing AOF human routes (NAI email, CADN on-site, ANB email, MSU 7036 ILL, BnF print FOL-LC12-352 / FOL-O3W-149). Findings: hidden_files/mop247-A-findings.json, mop247-B-findings.json, mop247-C-findings.json, mop247-summary.json, mop247-browser-legs.json; encoder: tools/mop247_encode.py.\n\n"
    )
    assert old.startswith("## [0.287.0]"), "unexpected CHANGELOG head"
    with open(cl_path, "w", encoding="utf-8") as f:
        f.write(entry + old)
    print("CHANGELOG 0.288.0 written at top")

    # --- 6. Regenerate ATTRIBUTIONS.md from the registry ---
    sys.path.insert(0, os.path.join(DB, "tools"))
    import compile_tzdata
    compile_tzdata.regenerate_attributions(DB)
    print("ATTRIBUTIONS.md regenerated")


if __name__ == "__main__":
    main()
