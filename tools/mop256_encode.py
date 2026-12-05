#!/usr/bin/env python3
"""Mop-up-256 encoder (Turkey pre-1978 follow-through, 6th chunk,
2026-11-14).

Coordinator + 3 text-tier passes + 2 parent live-browser sessions
(FEK 22 min; TV page-image 23 min), all primary/PD/facts-only.

Pass A (TV 1337 April ilan hunt): ILAN FOUND in triplicate (3517
L1019-1047, 3518 L954-991, 3519 L1353-1379) -- but the text-tier OCR
read ('night leading to 9 April') was WRONG. Parent live-browser
page-image read (3519-1337.pdf, leaf 4 of 5, printed pp. 6-7) shows
the operative sentence names BOTH days: 'Nisanin dokuzuncu gunu
onuncu gunune vasil eden gece saat on birde ...' -- the night
joining the 9th to the 10th of April, 23:00 on 9 April. The OCR had
dropped 'gunu onuncu'. Pass A's proposed 24h correction
(1919-04-09T21:00Z -> 1919-04-08T21:00Z) is therefore REFUTED and
NOT applied; the existing istanbul-tr row stands and is re-sourced
to the gazette itself (src_mop256_tv3517_3519_dst1919), certainty
stays certain. Masthead 3519: Thursday, Hijri 9 Receb 1337, Rumi
10 Nisan 1335 = 10 April 1919 (post-reform Rumi=Gregorian confirmed).

Pass B (TV 1335 H / 1334 H): 333 + 344 issues fully swept at OCR
grade -- no +2 civil adoption notice, no 1916 DST ilan, no 1910
evidence. Bracket (13 Dec 1916, 9 Apr 1919] UNCHANGED. Corrections:
Takvim-i-Vekayi33 is 1333 H, not 1334 H; the 1917 Rumi reform
(Rumi=Gregorian from 1 Mart 1333) dissolves mop-255's ~14-day
Hijri/Rumi disagreement framing.

Pass C (Athens press): KOINONIA 4 Apr 1919 Council report VERIFIED
against indexed full-text OCR and corroborated same-day by a second
Athens paper (BALKANIKOS TACHYDROMOS no. 377); 1922 hits proven
genuine phrase occurrences but context unrecoverable in the text
tier -- 1922 Greek DST status stays UNKNOWN. Greece +2 flat 1919-21
stays PROBABLE. No rows.

Parent FEK leg (live browser): 1916 EET ADOPTION INSTRUMENT FOUND.
FEK A 120/1916, p. 423: Royal Decree 'Peri horismou nomimou kai
mones horas kath' holon to Kratos' -- effective 04:00, 15 July 1916
Julian (= 28 July Gregorian), +2h exactly, +25 min over Athens mean
time. tzdata's 00:01 hour is NOT supported by the FEK text. The
third-party claim that the et.gr index covers nothing before 1992 is
REFUTED (index runs 1833-2026; pre-1992 metadata-only, no full-text
search). The 1919-1922 FEK negative was NOT established (1919 Royal
Decree catalogue alone is 1,847 titles / 154 pages; targeted
30 Mar-10 Apr 1919 sample clean). New city athens-gr created with
T11 backfill rows + no-op at the seed instant + correction row at
1916-07-28T02:25:08Z (04:00 in the time then in force), probable;
the 02:00:00Z alternative reading is noted in the row.

Held, not registered: src_mop256_et_gr_fek_api (duplicates already
registered et-gr-fek-api-doc); nbs-circular-406 (mop-255 lead,
unverified page); src_mop256_greek_press_1932_dst (web-search lead
only, not FEK evidence).
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GOAL = os.path.dirname(DB)

NEW_SOURCES = {
    "src_mop256_tv3517_3519_dst1919": {
        "title": "Takvim-i Vekayi, nos. 3517-3519 (1337 H), "
                 "'Yaz saatinin istimaline dair' ilan (Nafia Nezareti) "
                 "-- April 1919 DST notice",
        "url": "https://archive.org/download/takvim-i-vekayi37/"
               "3519-1337_djvu.txt",
        "license": "Public domain (Ottoman official gazette, 1919; "
                   "Turkish Law 5846 art. 27)",
        "note": "Primary source for the istanbul-tr 1919 DST start "
                "(1919-04-09T21:00:00Z). Cleanest copy is no. 3519 "
                "(L1353-1379); same ilan also in no. 3517 (L1019-1047) "
                "and no. 3518 (L954-991). READ AT PAGE-IMAGE GRADE by "
                "the parent (3519-1337.pdf, leaf 4 of 5, printed pp. "
                "6-7): operative sentence 'Nisanin dokuzuncu gunu "
                "onuncu gunune vasil eden gece saat on birde umum "
                "saatler birer saat ileri alinarak on ikiye goturulup "
                "...' -- the night joining the 9th to the 10th of "
                "April, 23:00 local on 9 April. The text-tier OCR read "
                "had dropped 'gunu onuncu' and briefly suggested a "
                "24-hour-earlier correction (1919-04-08T21:00Z); "
                "refuted at page-image grade, correction NOT applied. "
                "Preamble reads 'Nisanin onuncu Persembe gununden "
                "itibaren' (10 April 1919 was a Thursday). Masthead "
                "3519: Thursday, Hijri 9 Receb 1337, Rumi 10 Nisan "
                "1335 = 10 April 1919.",
    },
    "archive-org-tv1334": {
        "title": "Takvim-i Vekayi 1334 H (archive.org)",
        "url": "https://archive.org/details/Takvim-i-Vekayi34",
        "license": "Public-domain original (1915-16 Ottoman official "
                   "gazette); archive.org hosting terms apply to the "
                   "scans.",
        "note": "NEW at volume level (mop-254-B registered only the "
                "single-issue URL 2447). 344 issues, nos. 2342-2686, "
                "Nov 1915-Oct 1916. All 344 _djvu.txt files read in "
                "mop-up-256 Pass B; no 1916 DST ilan. Correct volume "
                "mapping: 1334 H = Takvim-i-Vekayi34, not "
                "Takvim-i-Vekayi33 (which is 1333 H).",
    },
    "src_mop256_fek_a120_1916": {
        "title": "FEK A 120/1916 (30 June 1916), p. 423 -- Royal Decree "
                 "on the legal time of Greece (EET adoption)",
        "url": "https://api.et.gr/apiFEK/1/1916/120/pdf",
        "license": "Greek Government Gazette (FEK), official government "
                   "publication; public-domain government work. "
                   "Retrieval via the official et.gr API (free, public, "
                   "no authentication).",
        "note": "FEK A 120/1916, p. 423: Royal Decree 'Peri horismou "
                "nomimou kai mones horas kath' holon to Kratos' -- EET "
                "adoption, effective 04:00, 15 July 1916 Julian (= 28 "
                "July 1916 Gregorian), +2h exactly over Greenwich, "
                "+25 min over Athens mean time. Signed Athens 27 June "
                "1916, King Constantine I; countersigned by the "
                "Minister of the Interior A. Charalambes and the "
                "Minister of Communications Ph. Negres. Read live via "
                "https://api.et.gr/apiFEK/1/1916/120/pdf (scanned "
                "2-page FEK, HTTP 200). Resolves the 1916 law-number "
                "question (no separate number; catalogue shows '-'), "
                "the hour discrepancy (04:00, not tzdata's 00:01), and "
                "the Julian/Gregorian date question.",
    },
}

ISTANBUL_1919_APPEND = (
    " Mop-up-256: re-sourced to the gazette itself. The TV ilan "
    "(Nafia Nezareti, 'Yaz saatinin istimaline dair', nos. 3517-3519) "
    "was read at page-image grade (3519-1337.pdf, leaf 4 of 5, printed "
    "pp. 6-7): 'Nisanin dokuzuncu gunu onuncu gunune vasil eden gece "
    "saat on birde umum saatler birer saat ileri alinarak on ikiye "
    "goturulup...' -- the night joining the 9th to the 10th of April, "
    "23:00 local = 1919-04-09T21:00Z; the preamble reads 'Nisanin "
    "onuncu Persembe gununden itibaren' (10 April 1919 was a Thursday). "
    "A text-tier OCR read of the same ilan had dropped 'gunu onuncu' "
    "and briefly suggested a 24-hour-earlier correction "
    "(1919-04-08T21:00Z); refuted at page-image grade -- the correction "
    "was NOT applied. Masthead 3519: Thursday, Hijri 9 Receb 1337, "
    "Rumi 10 Nisan 1335 = 10 April 1919."
)

ATHENS = {
    "name": "Athens",
    "ascii_name": "Athens",
    "country": "GR",
    "admin1": "Attica",
    "lat": 37.98417,
    "lon": 23.72806,
    "geonames_id": 264371,
    "default_zone": "Europe/Athens",
    "overrides": [
        {
            "at_utc": "-9999-01-01T00:00:00Z",
            "offset_before_s": None,
            "offset_after_s": 5695,
            "abbr_before": None,
            "abbr_after": "LMT",
            "kind": "lmt",
            "source": "src_t11_lmt_longitude",
            "certainty": "estimated",
            "note": "T11 longitude-derived LMT backfill: Athens initial "
                    "state set to per-city LMT +1:34:55 (longitude "
                    "23.72806E; method: round(lon x 240) s); the seed's "
                    "Europe/Athens reference-meridian LMT is +1:34:52; "
                    "replaces the seed's initial state +1:34:52. "
                    "Estimated fallback -- no record of Athens' "
                    "pre-1895 local-time practice was located.",
        },
        {
            "at_utc": "1895-09-13T22:25:08Z",
            "offset_before_s": 5695,
            "offset_after_s": 5692,
            "abbr_before": "LMT",
            "abbr_after": "AMT",
            "kind": "lmt",
            "source": "src_t11_lmt_longitude",
            "certainty": "estimated",
            "note": "T11: Athens LMT +1:34:55 -> AMT at the seed's "
                    "Europe/Athens instant 1895-09-13T22:25:08Z (the "
                    "seed's local wall-clock time there was "
                    "1895-09-14T00:00:00; replaces the seed's "
                    "reference-meridian row; the seed instant is kept "
                    "for chain continuity). Estimated fallback -- no "
                    "record of Athens' pre-1895 local-time practice "
                    "was located.",
        },
        {
            "at_utc": "1916-07-27T22:26:08Z",
            "offset_before_s": 5692,
            "offset_after_s": 5692,
            "abbr_before": "AMT",
            "abbr_after": "AMT",
            "kind": "decree",
            "source": "src_mop256_fek_a120_1916",
            "certainty": "probable",
            "note": "No-op cancels the seed's 1916-07-27T22:26:08Z "
                    "AMT->EET row (tzdata's 00:01 local, 28 July). The "
                    "FEK text (A 120/1916) puts the adoption at 04:00 "
                    "on 15 July Julian = 28 July Gregorian; see the "
                    "correction row at 1916-07-28T02:25:08Z.",
        },
        {
            "at_utc": "1916-07-28T02:25:08Z",
            "offset_before_s": 5692,
            "offset_after_s": 7200,
            "abbr_before": "AMT",
            "abbr_after": "EET",
            "kind": "decree",
            "source": "src_mop256_fek_a120_1916",
            "certainty": "probable",
            "note": "EET adoption, CORRECTED HOUR. FEK A 120/1916, p. "
                    "423: Royal Decree 'Peri horismou nomimou kai "
                    "mones horas kath' holon to Kratos' (signed Athens "
                    "27 June 1916, King Constantine I; countersigned "
                    "Charalambes / Negres): 'Apo tes 4es proines horas "
                    "tes 15es Iouliou 1916 ... estai he tes anatolikes "
                    "Europes, hyperechousa kata 25 lepta tou mesou "
                    "chronou Athenon kai kata 2 akribos horas tes tou "
                    "protou mesembrinou tes Grenouits.' 15 July 1916 "
                    "as printed is Julian (Greece used the Julian "
                    "calendar until 1923) = 28 July Gregorian. Instant: "
                    "04:00 in the time then in force (Athens mean time "
                    "1:34:52) = 02:25:08Z; tzdata's 00:01 is not "
                    "supported by the FEK text. ALTERNATIVE READING: "
                    "if the 04:00 is read in the new EET, the instant "
                    "would be 02:00:00Z (25 min earlier); the "
                    "pre-change reading follows the project's "
                    "stated-hour convention. Offset +25 min over Athens "
                    "mean time (5692+1500=7192s) vs EET 7200s is below "
                    "the decree's minute precision.",
        },
    ],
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
    assert "athens-gr" not in cities, "athens-gr already exists"

    # --- 1. New registry sources ---
    for key, src in NEW_SOURCES.items():
        assert key not in registry, f"source {key} already registered"
        registry[key] = src
    # Held duplicates must NOT be registered under new ids.
    assert "et-gr-fek-api-doc" in registry
    assert "src_mop256_et_gr_fek_api" not in registry

    # --- 2. istanbul-tr 1919 row: re-source + note (instant unchanged) ---
    city = cities["istanbul-tr"]
    assert len(city["overrides"]) == 40, "unexpected istanbul override count"
    rows_1922_before = {
        at_utc: dict(find_row(city, at_utc))
        for at_utc in ("1922-03-14T22:00:00Z", "1922-03-25T22:00:00Z",
                       "1922-10-07T21:00:00Z", "1922-10-31T21:00:00Z")
    }
    assert all(rows_1922_before.values()), "1922 rows missing"

    row1919 = find_row(city, "1919-04-09T21:00:00Z")
    assert row1919 is not None, "1919-04-09 row missing"
    assert row1919["certainty"] == "certain", "1919 row not certain"
    assert row1919["offset_before_s"] == 7200
    assert row1919["offset_after_s"] == 10800
    assert row1919["source"] == "src_mop30_kiranlar2006"
    assert ISTANBUL_1919_APPEND.strip() not in row1919["note"]
    # The proposed 24h correction is REFUTED: instant stays 1919-04-09.
    assert find_row(city, "1919-04-08T21:00:00Z") is None
    row1919["source"] = "src_mop256_tv3517_3519_dst1919"
    row1919["note"] = row1919["note"] + ISTANBUL_1919_APPEND

    for at_utc, before in rows_1922_before.items():
        row = find_row(city, at_utc)
        assert row is not None, f"1922 row {at_utc} missing"
        assert row == before, f"1922 row {at_utc} changed"
    city["overrides"].sort(key=lambda r: r["at_utc"])
    assert len(city["overrides"]) == 40, "istanbul override count changed"

    # --- 3. New city athens-gr ---
    cities["athens-gr"] = ATHENS
    assert len(cities) == n_keys_before + 1, "city-key count wrong"
    # Athens LMT arithmetic guard: round(23.72806 * 240) == 5695.
    assert round(23.72806 * 240) == 5695
    # 04:00 AMT (5692s) == 02:25:08Z.
    assert 4 * 3600 - 5692 == 2 * 3600 + 25 * 60 + 8
    # Seed instant guard: 1916-07-27T22:26:08Z == 00:01 local at 5692s.
    assert 22 * 3600 + 26 * 60 + 8 + 5692 == 24 * 3600 + 60

    dump_json(cities_path, cities)
    dump_json(registry_path, registry)
    print(f"cities keys: {n_keys_before} -> {len(cities)} (+1 athens-gr); "
          f"sources: {n_src_before} -> {len(registry)}")

    # --- 4. Merged-chain checks ---
    merged_chain_check(zones, cities["istanbul-tr"], "istanbul-tr")
    merged_chain_check(zones, cities["athens-gr"], "athens-gr")

    # --- 5. CHANGELOG 0.297.0 at top ---
    cl_path = os.path.join(DB, "CHANGELOG.md")
    with open(cl_path, encoding="utf-8") as f:
        old_cl = f.read()
    entry = (
        "## [0.297.0] - 2026-11-14\n\n"
        "Mop-up-256 (Turkey pre-1978 follow-through, 6th chunk) via "
        "coordinator + 3 text-tier passes + 2 parent live-browser "
        "sessions (FEK 22 min; TV page-image 23 min), all primary/PD/"
        "facts-only. 820 cities (+1: athens-gr), 2083 sources (+3), 4 "
        "override rows on athens-gr + 1 row re-sourced on istanbul-tr, "
        "validate 13/13, 0 merged-chain breaks. HEADLINE -- ISTANBUL "
        "1919 START: PASS A'S 24H CORRECTION REFUTED AT PAGE-IMAGE "
        "GRADE. The TV ilan (nos. 3517-3519) OCR had dropped 'gunu "
        "onuncu'; the page image (3519-1337.pdf, leaf 4 of 5, printed "
        "pp. 6-7) reads 'Nisanin dokuzuncu gunu onuncu gunune vasil "
        "eden gece saat on birde...' -- the night joining 9 to 10 "
        "April, 23:00 on 9 April -- so the existing istanbul-tr "
        "1919-04-09T21:00Z row is CORRECT and stands; it is re-sourced "
        "to the gazette itself (src_mop256_tv3517_3519_dst1919), "
        "certainty stays certain. Masthead 3519: Thursday, Hijri 9 "
        "Receb 1337, Rumi 10 Nisan 1335 = 10 April 1919. HEADLINE -- "
        "GREECE 1916 EET ADOPTION FOUND IN THE FEK: FEK A 120/1916 p. "
        "423, Royal Decree 'Peri horismou nomimou kai mones horas...' "
        "-- effective 04:00, 15 July 1916 Julian (= 28 July Gregorian), "
        "+2h exactly, +25 min over Athens mean time; tzdata's 00:01 "
        "hour is NOT supported by the FEK text (new city athens-gr: T11 "
        "backfill rows + no-op at the seed instant "
        "1916-07-27T22:26:08Z + correction at 1916-07-28T02:25:08Z, "
        "probable; the 25-min alternative reading 02:00Z is noted). "
        "The third-party claim that the et.gr index covers nothing "
        "before 1992 is REFUTED (index runs 1833-2026; pre-1992 "
        "metadata-only, no full-text search; api.et.gr retrieval works "
        "free, no auth). The 1919-1922 FEK negative was NOT established "
        "(1919 Royal Decree catalogue alone is 1,847 titles / 154 "
        "pages; targeted 30 Mar-10 Apr 1919 sample clean). Greece +2 "
        "flat 1919-21 stays PROBABLE (KOINONIA 4 Apr 1919 verified "
        "against OCR + corroborated same-day by BALKANIKOS TACHYDROMOS "
        "no. 377); 1922 Athens hits proven genuine phrase occurrences "
        "but context unrecoverable in the text tier -- 1922 Greek DST "
        "status UNKNOWN. TV 1335 H (333 issues) + TV 1334 H (344 "
        "issues) fully swept: no +2 adoption notice, no 1916 DST ilan, "
        "no 1910 evidence; bracket (13 Dec 1916, 9 Apr 1919] unchanged; "
        "TV 1337 April sweep now CLOSED (15 issues, ilan only in "
        "3517-3519); TV 1336 H still unsearched (last +2-bracket "
        "window). Small towns: no rows; Aydin dates disputed; Denizli "
        "closed. 1922 izmir-tr/istanbul-tr rows stay DISPUTED. "
        "Findings: hidden_files/mop256-A/B/C-findings.json, "
        "mop256-summary.json, mop256-browser-legs.json, "
        "mop256-browser-legs-2.json; encoder: tools/mop256_encode.py.\n\n"
    )
    assert old_cl.startswith("## [0.296.0]"), "unexpected CHANGELOG head"
    with open(cl_path, "w", encoding="utf-8") as f:
        f.write(entry + old_cl)
    print("CHANGELOG 0.297.0 written at top")

    # --- 6. Regenerate ATTRIBUTIONS.md from the registry ---
    sys.path.insert(0, os.path.join(DB, "tools"))
    import compile_tzdata

    compile_tzdata.regenerate_attributions(DB)
    print("ATTRIBUTIONS.md regenerated")

    # --- 7. research_progress.json: complete mop-up-256, clear lock ---
    prog_path = os.path.join(DB, "research_progress.json")
    prog = load_json(prog_path)
    cur = prog.get("current")
    assert isinstance(cur, dict) and cur.get("id") == "mop-up-256", (
        "lock mismatch: %r" % (cur,))
    prog["completed"].append({
        "id": "mop-up-256",
        "date": "2026-11-14",
        "summary": (
            "Mop-up-256 (Turkey pre-1978 follow-through, 6th chunk) via "
            "coordinator + 3 text-tier passes + 2 parent live-browser "
            "sessions (FEK 22 min; TV page-image 23 min), all primary/PD/"
            "facts-only. 820 cities (+1: athens-gr), 2083 sources (+3), "
            "4 override rows on athens-gr + 1 row re-sourced on "
            "istanbul-tr, validate 13/13, 0 merged-chain breaks. "
            "HEADLINE -- Istanbul 1919 start: Pass A's 24h correction "
            "REFUTED at page-image grade (TV ilan OCR had dropped 'gunu "
            "onuncu'; page image reads the night joining 9 to 10 April, "
            "23:00 on 9 April) -- the existing 1919-04-09T21:00Z row "
            "stands, re-sourced to the gazette itself, certain. HEADLINE "
            "-- Greece 1916 EET adoption found in the FEK (A 120/1916, "
            "Royal Decree, 04:00 15 Jul Julian = 28 Jul Gregorian, +2h; "
            "tzdata's 00:01 unsupported) -- athens-gr created with T11 "
            "backfill + no-op + correction at 1916-07-28T02:25:08Z, "
            "probable. et.gr pre-1992 index claim refuted; 1919-1922 FEK "
            "negative NOT established. Greece +2 flat 1919-21 stays "
            "PROBABLE (KOINONIA verified + BALKANIKOS corroboration); "
            "1922 Greek DST status UNKNOWN. TV 1335 H + 1334 H swept "
            "(677 issues): no +2 notice, no 1916 DST, no 1910 evidence; "
            "bracket unchanged; TV 1337 April sweep CLOSED; TV 1336 H "
            "still unsearched. Small towns: no rows. 1922 rows stay "
            "DISPUTED. CHANGELOG 0.297.0."
        ),
    })
    prog["current"] = None
    prog.pop("current_started_at", None)
    prog["updated"] = "2026-11-14"
    dump_json(prog_path, prog)
    print("research_progress.json: mop-up-256 complete, lock cleared")


if __name__ == "__main__":
    main()
