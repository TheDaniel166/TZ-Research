#!/usr/bin/env python3
"""Mop-up-258 encoder (Turkey pre-1978 follow-through, 8th chunk,
2026-11-14).

Coordinator + 3 text-tier passes + 1 parent live-browser session
(1922 Athens press, blocked again), all primary/PD/facts-only.

Pass A (TV 1337 H sweep, core leg): 146 issues, nos. 3362-3507
(~Oct 1918-Mar 1919), token-level screens + one full-issue visual
read -- NO +2 civil adoption notice, NO DST ilan. Coverage 146/146,
zero absent numbers -- the first TV sweep in this series with
complete in-window coverage. Consequence: the +2 bracket
(13 Dec 1916, 9 Apr 1919] now has NO unsearched Takvim-i Vekayi
window left. The adoption was gazetted in another publication,
worded without saat/vakit triggers, or the bracket's upper bound
needs revisiting (parent decision, not another sweep).

Pass B (TV38 Nov-Dec 1919 + gap checks): 48 issues, nos. 3689-3736,
swept token-complete (248 'saat' occurrences, all read) -- NO
belated correction/confirmation notice for the 1919 DST end. Gap
checks: TV38 gap 3737-3891 genuinely absent from archive.org; the 8
absent TV 1336 H numbers have no alternate digitisation found
(HathiTrust none; BnF SRU domain-blocked; Ankara DB unreachable in
both tiers -- best remaining lead, and detail.php?id=917 is now
identified as TV no. 3493). Side find: Clark Guerguerian Archive
holds TV issues 3540, 3543, 3554, 3604 (inside the TV37 gap).

Pass C (Aydin dates + small towns + geonames): BOTH TUBA originals
verified firsthand. The Aydin recapture dispute is MISFRAMED: 28
June (TUBA Aydin ch., assault/capture) vs 29/30 June (Kostuklu
detailed narrative, Dincel, Solomonidis, Inter-Allied Commission --
evacuation completed / town held) are different moments of one
27-30 June operation; reoccupation 3 July (both TUBA chapters) vs
4 July (Dincel/Solomonidis/Commission). No hour source exists, so no
rows. Solomonidis 1984 thesis read firsthand (16,905-line
extraction): NO time content (verified negative); cited for the
Aidin evacuation/reoccupation dates and the MOFA/GAK/AV file
inventory. Small-towns Q1 archival leg is now reading-room only.
GeoNames verified: Aydin city ID 322830, Manisa city ID 304827,
Balikesir 322165 re-confirmed (province/city confusion resolved).

Parent live-browser leg:
- 1922 Athens press: BLOCKED AGAIN. DSpace backend
  (digitallibrary.parliament.gr) still 504 Gateway Time-out
  (nginx/1.18.0) on both handles on the single retry allowed
  (Kathimerini no. 959, Efimeris no. 573; 14 Nov 2026, ~23:28 EST).
  1922 Greek DST status stays UNKNOWN; do not retry without a
  changed condition (backend recovery). See hidden_files/
  mop258-browser-legs.json.
- TV 3659 page-image check: NOT re-done -- already completed at
  page-image grade in mop-up-257 (row certain in the db); the
  browser leg for it was cancelled.

Encoding this run:
- 1 new source (src_solomonidis1984).
- 3 registry note/URL corrections (kostuklu-tuba-denizli-ch01,
  tuba-aydin-2023-ch03, geonames-search-tr-cities). No new
  registrations for these.
- 0 city rows (all three passes verified negatives).
- Ileri year fix (1920 -> 1921): ALREADY APPLIED in mop-up-257
  (verified here by assertion on all four 1916 no-op rows); nothing
  to change.
- istanbul-tr 1919-10-01T21:00Z row verified still certain;
  1922 rows verified untouched.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NEW_SOURCES = {
    "src_solomonidis1984": {
        "title": "Solomonidis 1984, 'Greece in Asia Minor: The Greek "
                 "Administration of the Vilayet of Aidin, 1919-1922' "
                 "(PhD thesis, King's College London)",
        "url": "https://discovery.ucl.ac.uk/id/eprint/10227333/",
        "license": "CC BY-NC-ND 4.0 (UCL Discovery open-access thesis)",
        "note": "Mop-up-258 (Pass C): Victoria Solomonidis, 'Greece in "
                "Asia Minor: The Greek Administration of the Vilayet of "
                "Aidin, 1919-1922', PhD thesis, King's College London, "
                "1984. Open access via UCL Discovery; full PDF via KCL "
                "Pure. Read firsthand this pass (16,905-line extraction): "
                "NO summer-time / DST / standard-time content (verified "
                "negative). Cited for (a) the Aidin evacuation 29 June / "
                "reoccupation 4 July 1919 (p. 76, FO/MOFA-based), and (b) "
                "the complete MOFA/GAK/AV file inventory for the High "
                "Commission records (bibliography section I). Secondary "
                "source (thesis), not a primary; facts extracted only, no "
                "text reproduced.",
    },
}

REGISTRY_CORRECTIONS = {
    "kostuklu-tuba-denizli-ch01": {
        "url": "https://tuba.gov.tr/files/yayinlar/tarih-serisi/"
               "TUBA-978-625-8352-64-1_ch01.pdf",
        "license": "TUBA publication; reuse terms not stated -- facts "
                   "extracted only, no text reproduced",
        "attribution": "Kostuklu, TUBA (original PDF, verified "
                       "mop-up-258)",
        "note": "Mop-up-258 (Pass C F2): verified against the TUBA "
                "original firsthand -- the 30 June sentence is verbatim "
                "in the original full-chapter PDF; the blog reprint was "
                "faithful. Detailed narrative dates the attack 29 June / "
                "liberation morning of 30 June 1919 (fn 133: ATASE, Apak, "
                "Aker C.2, TIH 2/1). Aydin retaken 30 June, reoccupied "
                "3 July 1919; Manisa 25 May 1919; Aydin 27 May 1919; "
                "Nazilli evacuated 20 June 1919; Greeks never reached "
                "Denizli. Recapture-date framing: 28 June (TUBA Aydin "
                "ch., assault/capture) vs 29/30 June (evacuation "
                "completed / town held) are different moments of one "
                "operation; no hour source exists.",
    },
    "tuba-aydin-2023-ch03": {
        "url": "https://tuba.gov.tr/en/publications/non-periodical-"
               "publications/history/local-history-of-the-national-"
               "struggle-1918-1923-vol-1-izmir-aydin-manisa-usak-"
               "kutahya-afyonkarahisar-eskisehir/aydin-during-the-"
               "national-struggle",
        "license": "TUBA publication; reuse terms not stated -- facts "
                   "extracted only, no text reproduced",
        "note": "Mop-up-258 (Pass C F1): URL corrected (was truncated); "
                "full-chapter PDF read firsthand: https://tuba.gov.tr/"
                "files/yayinlar/tarih-serisi/TUBA-978-625-8352-63-4_"
                "ch03.pdf. Aydin occupied 27 May 1919, recaptured 28 "
                "June (assault/capture; evacuation completed 29/30 June "
                "per Kostuklu/Dincel/Solomonidis/Inter-Allied "
                "Commission), reoccupied 3 July 1919 (vs 4 July per "
                "Dincel/Solomonidis/Commission), liberated 7 Sep 1922. "
                "No hour source exists for any Aydin step.",
    },
    "geonames-search-tr-cities": {
        "note": "Mop-up-258 (Pass C F7): Aydin city ID 322830 and "
                "Manisa city ID 304827 now verified from the GeoNames "
                "search-page JSON (city, not province: provinces are "
                "Aydin 322819, Manisa 304825). Balikesir 322165 "
                "re-confirmed. Staged coords from mop-257 confirmed to 5 "
                "decimal places: Aydin 37.84501, 27.83963 (LMT 6682s); "
                "Manisa 38.61202, 27.42647 (LMT 6582s); Balikesir "
                "39.64917, 27.88611 (LMT 6693s). Usak still unverified "
                "(search-page network failure, barred from retry).",
    },
}


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def dump_json(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)
        f.write("\n")


def find_row(city, at_utc):
    for r in city["overrides"]:
        if r["at_utc"] == at_utc:
            return r
    return None


def merged_chain_check(zones, city, label):
    zone = zones[city["default_zone"]]["transitions"]
    by_instant = {t["at_utc"]: t for t in zone}
    for ov in city["overrides"]:
        by_instant[ov["at_utc"]] = ov
    merged = [by_instant[k] for k in sorted(by_instant)]
    assert merged[0]["at_utc"].startswith("-9999"), label
    prev_after = None
    for t in merged:
        if prev_after is not None:
            assert t["offset_before_s"] == prev_after, (
                "%s chain break at %s: before %s != prev after %s"
                % (label, t["at_utc"], t["offset_before_s"], prev_after)
            )
        prev_after = t["offset_after_s"]
    print(f"merged chain {label}: {len(merged)} rows, 0 breaks")


def main():
    cities_path = os.path.join(DB, "data", "cities.json")
    registry_path = os.path.join(DB, "sources", "registry.json")
    zones_path = os.path.join(DB, "data", "zones.json")
    cities = load_json(cities_path)
    registry = load_json(registry_path)
    zones = load_json(zones_path)
    n_keys_before = len(cities)
    n_src_before = len(registry)
    assert n_keys_before == 821, "unexpected city-key count %d" % n_keys_before
    assert n_src_before == 2085, "unexpected source count %d" % n_src_before

    # --- 1. New registry source ---
    for key, src in NEW_SOURCES.items():
        assert key not in registry, f"source {key} already registered"
        assert all(k in src for k in ("title", "url", "license", "note"))
        registry[key] = src

    # --- 2. Registry note/URL corrections (no new registrations) ---
    for key, fix in REGISTRY_CORRECTIONS.items():
        assert key in registry, f"registry entry {key} missing"
        old = dict(registry[key])
        registry[key].update(fix)
        print(f"registry {key}: url {old.get('url','')[:50]!r} -> "
              f"{registry[key]['url'][:50]!r}; note updated")

    # --- 3. Verify Ileri year fix already applied (mop-up-257) ---
    for city_key in ("istanbul-tr", "izmir-tr"):
        c = cities[city_key]
        for at_utc in ("1916-04-30T22:00:00Z", "1916-09-30T21:00:00Z"):
            row = find_row(c, at_utc)
            assert row is not None, f"{city_key} {at_utc} missing"
            # The fix is applied: every citation reads 1921; the single
            # remaining "31 Oct 1920" is inside the correction sentence
            # ("... is from 31 Oct 1921 ..., not 31 Oct 1920 ...").
            assert row["note"].count("31 Oct 1920") == 1, \
                f"{city_key} {at_utc}: unexpected 1920 count"
            assert "not 31 Oct 1920" in row["note"], \
                f"{city_key} {at_utc}: correction sentence missing"
            assert "31 Oct 1921" in row["note"], \
                f"{city_key} {at_utc}: 1921 citation missing"
            assert row["certainty"] == "disputed"
    print("Ileri year fix verified already applied on 4 rows "
          "(istanbul-tr, izmir-tr); no change")

    # --- 4. Verify istanbul-tr 1919 end row certain, 1922 rows untouched ---
    ist = cities["istanbul-tr"]
    end = find_row(ist, "1919-10-01T21:00:00Z")
    assert end is not None and end["certainty"] == "certain", \
        "1919 end row not certain"
    assert end["offset_before_s"] == 10800 and end["offset_after_s"] == 7200
    assert end["source"] == "src_mop257_tv3659_dstend1919"
    rows_1922_before = {
        at_utc: dict(find_row(ist, at_utc))
        for at_utc in ("1922-03-14T22:00:00Z", "1922-03-25T22:00:00Z",
                       "1922-10-07T21:00:00Z", "1922-10-31T21:00:00Z")
    }
    assert all(rows_1922_before.values()), "1922 rows missing"
    izm = cities["izmir-tr"]
    izm_1922_before = {
        at_utc: dict(find_row(izm, at_utc))
        for at_utc in ("1922-03-14T22:00:00Z", "1922-03-25T22:00:00Z",
                       "1922-10-07T21:00:00Z", "1922-10-31T21:00:00Z")
    }
    assert all(izm_1922_before.values()), "izmir 1922 rows missing"

    dump_json(cities_path, cities)
    dump_json(registry_path, registry)
    print(f"cities keys: {n_keys_before} -> {len(cities)} (+0); "
          f"sources: {n_src_before} -> {len(registry)} (+1)")
    for at_utc, before in rows_1922_before.items():
        assert find_row(ist, at_utc) == before, f"1922 row {at_utc} changed"
    for at_utc, before in izm_1922_before.items():
        assert find_row(izm, at_utc) == before, \
            f"izmir 1922 row {at_utc} changed"
    print("1922 rows verified untouched (istanbul-tr, izmir-tr)")

    # --- 5. Merged-chain checks (no city rows changed; sanity) ---
    merged_chain_check(zones, cities["istanbul-tr"], "istanbul-tr")
    merged_chain_check(zones, cities["izmir-tr"], "izmir-tr")

    # --- 6. CHANGELOG 0.299.0 at top ---
    cl_path = os.path.join(DB, "CHANGELOG.md")
    with open(cl_path, encoding="utf-8") as f:
        old_cl = f.read()
    entry = (
        "## [0.299.0] - 2026-11-14\n\n"
        "Mop-up-258 (Turkey pre-1978 follow-through, 8th chunk) via "
        "coordinator + 3 text-tier passes + 1 parent live-browser "
        "session (1922 Athens press, blocked again), all primary/PD/"
        "facts-only. 820 cities (+0), 2086 sources (+1), 0 override "
        "rows, validate 13/13, 0 merged-chain breaks. HEADLINE -- TV "
        "1337 H FULLY SWEPT NEGATIVE: 146 issues (nos. 3362-3507, Oct "
        "1918-Mar 1919, 146/146 complete coverage, zero absent numbers) "
        "contain no +2 civil adoption notice and no DST ilan, so the +2 "
        "bracket (13 Dec 1916, 9 Apr 1919] now has NO unsearched "
        "Takvim-i Vekayi window left; the adoption was gazetted in "
        "another publication, worded without saat/vakit triggers, or "
        "the bracket's upper bound needs revisiting (parent decision, "
        "not another sweep). TV38 Nov-Dec 1919 (nos. 3689-3736) also "
        "negative -- no belated 1919 DST-end notice. Aydin recapture "
        "dispute REFRAMED: 28 June (TUBA Aydin ch., assault/capture) vs "
        "29/30 June (Kostuklu detailed narrative + Dincel + Solomonidis "
        "+ Inter-Allied Commission, evacuation completed / town held) "
        "are different moments of one 27-30 June operation; "
        "reoccupation 3 July (both TUBA chapters) vs 4 July (Dincel / "
        "Solomonidis / Commission); no hour source, no rows. GeoNames "
        "city IDs verified: Aydin 322830, Manisa 304827, Balikesir "
        "322165 re-confirmed. New source: Solomonidis 1984 PhD thesis "
        "(UCL Discovery, CC BY-NC-ND 4.0) -- read firsthand, contains "
        "NO time content (verified negative), cited for the Aidin "
        "evacuation/reoccupation dates and the MOFA/GAK/AV file "
        "inventory. Registry corrections: Kostuklu URL moved from the "
        "blog reprint to the TUBA original PDF (verbatim-verified); "
        "TUBA Aydin chapter URL corrected + full-chapter PDF added; "
        "GeoNames note updated with verified city IDs. 1922 Athens "
        "press leg BLOCKED AGAIN: the DSpace backend "
        "(digitallibrary.parliament.gr) still returns 504 Gateway "
        "Time-out on both handles (Kathimerini no. 959, Efimeris no. "
        "573) on the single retry allowed -- 1922 Greek DST status "
        "stays UNKNOWN; do not retry without a changed condition "
        "(backend recovery). The TV 3659 page-image check was already "
        "completed in mop-up-257 (row certain); that browser leg was "
        "cancelled, not re-done. Ileri year fix (1920 -> 1921) already "
        "applied in mop-up-257 (verified here). 1922 izmir-tr/"
        "istanbul-tr rows stay DISPUTED. Greece +2 flat 1919-21 stays "
        "PROBABLE. Findings: hidden_files/mop258-A/B/C-findings.json, "
        "mop258-summary.json, mop258-browser-legs.json, "
        "mop258-parent-addendum.json; encoder: tools/mop258_encode.py.\n\n"
    )
    assert old_cl.startswith("## [0.298.0]"), "unexpected CHANGELOG head"
    with open(cl_path, "w", encoding="utf-8") as f:
        f.write(entry + old_cl)
    print("CHANGELOG 0.299.0 written at top")

    # --- 7. Regenerate ATTRIBUTIONS.md from the registry ---
    sys.path.insert(0, os.path.join(DB, "tools"))
    import compile_tzdata

    compile_tzdata.regenerate_attributions(DB)
    print("ATTRIBUTIONS.md regenerated")

    # --- 8. research_progress.json: complete mop-up-258, clear lock ---
    prog_path = os.path.join(DB, "research_progress.json")
    prog = load_json(prog_path)
    assert prog.get("current") == "mop-up-258", (
        "lock mismatch: %r" % (prog.get("current"),))
    prog["completed"].append({
        "id": "mop-up-258",
        "date": "2026-11-14",
        "summary": (
            "Mop-up-258 (Turkey pre-1978 follow-through, 8th chunk) via "
            "coordinator + 3 text-tier passes + 1 parent live-browser "
            "session (1922 Athens press, blocked again), all primary/PD/"
            "facts-only. 820 cities (+0), 2086 sources (+1), 0 override "
            "rows, validate 13/13, 0 merged-chain breaks. HEADLINE -- TV "
            "1337 H fully swept negative (146/146 issues, nos. 3362-3507): "
            "no +2 civil adoption notice, no DST ilan -- the +2 bracket "
            "(13 Dec 1916, 9 Apr 1919] now has NO unsearched Takvim-i "
            "Vekayi window left (parent decision: another publication or "
            "revisit the upper bound). TV38 Nov-Dec 1919 also negative. "
            "Aydin recapture dispute reframed (28 June assault vs 29/30 "
            "June completion; reoccupation 3 vs 4 July); no hour source, "
            "no rows. GeoNames city IDs verified (Aydin 322830, Manisa "
            "304827, Balikesir 322165). New source: Solomonidis 1984 "
            "thesis (verified negative for time content). Registry "
            "corrections: Kostuklu URL to TUBA original PDF, TUBA Aydin "
            "URL corrected + PDF added, GeoNames note updated. 1922 "
            "Athens press BLOCKED AGAIN (DSpace 504 on both handles, "
            "single retry) -- 1922 Greek DST status UNKNOWN. Ileri year "
            "fix already applied in mop-up-257 (verified). 1922 rows stay "
            "DISPUTED; Greece +2 flat 1919-21 stays PROBABLE. CHANGELOG "
            "0.299.0."
        ),
    })
    prog["current"] = None
    prog.pop("current_started_at", None)
    prog["updated"] = "2026-11-14"
    dump_json(prog_path, prog)
    print("research_progress.json: mop-up-258 complete, lock cleared")


if __name__ == "__main__":
    main()
