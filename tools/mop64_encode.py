#!/usr/bin/env python3
"""mop64_encode.py — merge mop-up-64 (t10c-3 Nauru follow-through: NBS Circular
496 (1950) direct view + 1941 Japanese chart identification + Air Micronesia
Feb-1970 timetable anomaly resolution).

SCOPE CHANGE this run: mop-up-64 was planned as the m29-netherlands-delpher
Delpher-native re-verification + remaining scans (1932/83, 1934/81, 1938/380,
1937/82 bijvoegsel). Delpher (delpher.nl) AND kb.nl were both in maintenance
mode all evening 2026-10-21 (site-side outage, verified via browser task;
no bot-check/paywall) — the trigger condition for that work ("recheck when
Delpher returns") is unmet, so it stays queued. The run pivoted to t10c-3
Nauru, worked via 1 text-research pass (findings: hidden_files/
mop64-nauru-findings.json). All sources primary/PD/facts-only.

RESULT: NBS Circular 496 (4th ed., 1950, PD-USGov) viewed directly: Table 1
Nauru row reconstructs to 172-1/2 E / 11-1/2h faster than Greenwich =
+11:30 — primary-verifies +11:30 by 1950, consistent with the existing
(1937,1941] bracket (does not tighten it). The 1941 Japanese 時刻帯図 is
identified to title/publisher/editions (lead-grade, NOT directly viewed):
水路部『時刻帶圖 海軍艦船使用時規則附圖』, 水路雑図 No. 6016 — Feb 1937 first
edition (NDL bib 000008446039), 1941 = minor correction (NDL bib 000008446040);
the +11:30 depiction may predate 1941, so the (1937,1941] lower bound needs
the 1937 edition's Nauru depiction checked (future pass). Feb-1970 Air
Micronesia timetable's 'NAURU......+12' (HOURS from GMT) confirmed on the
scan (hidden_files/mop39/airmicronesia-1970-02-01-timetable.jpg) — judged an
airline error vs the Nauru Standard Time Act 1978 s.2 ('Present Time' =
+11:30; +12 only from 1979-02-10); anomaly closed, not encoded.

MERGE: 1 new registry source (src_mop64_nbs_circular496). The two Nauru
1921 rows (yaren-nr, aiwo-nr) get note appends only — no instant/offset
changes, 0 merged-chain breaks. 0 rows added.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from compile_tzdata import regenerate_attributions

DB = os.path.dirname(HERE)

NBS496 = "https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular496.pdf"

NEW_SOURCES = {
    "src_mop64_nbs_circular496": {
        "id": "src_mop64_nbs_circular496",
        "title": "Circular of the Bureau of Standards no. 496: standard time throughout the world ([4th ed.], 1950)",
        "url": NBS496,
        "license": "Public domain (U.S. federal government work)",
        "attribution": "U.S. National Bureau of Standards (Ralph E. Gould), U.S. Dept. of Commerce",
        "note": (
            "Viewed directly 2026-10-21 (mop-up-64) via the nvlpubs.nist.gov "
            "PDF ([4th ed.], 1950, 30 p., Ralph E. Gould; HathiTrust record "
            "007290970; supersedes Circular 406). Table 1 'Standard time in "
            "the different countries': Nauru row (poor-OCR text layer, "
            "reconstructed three ways) = 'Nauru Island | South Pacific | "
            "standard meridian 172-1/2 E | 11-1/2 hours faster than Greenwich "
            "| 16-1/2 faster than Washington' — cross-checks: 16.5-5=11.5 "
            "and 172.5E is the mid-meridian of a +11:30 zone, matching "
            "neighboring half-hour rows (e.g. Nicobar 11-1/2f). Interpreted "
            "offset: +11:30. PRIMARY-VERIFIES Nauru at +11:30 by 1950 — "
            "consistent with the DB's (1937,1941] bracket (C406 1935 shows "
            "+11:00) but does not tighten it. No adoption-date table in "
            "496 (snapshot, not a change log). Certain."
        ),
    },
}

NOTE_APPEND = (
    " Mop-up-64: NBS Circular 496 (4th ed., 1950, PD, src_mop64_nbs_circular496) "
    "viewed directly — Table 1 Nauru row '172-1/2 E ... 11-1/2f' = +11:30 "
    "(16-1/2 vs Washington cross-check), PRIMARY-VERIFIES +11:30 by 1950, "
    "consistent with the (1937,1941] bracket. The 1941 Japanese chart is "
    "IDENTIFIED (lead-grade, not directly viewed): "
    "水路部『時刻帶圖 海軍艦船使用時規則附圖』, 水路雑図 No. 6016 — Feb 1937 "
    "first edition (NDL bib 000008446039), 1941 = 小改正 minor correction "
    "(NDL bib 000008446040); the +11:30 depiction may predate 1941, so the "
    "(1937,1941] lower bound needs the 1937 edition's Nauru depiction checked "
    "(future pass). Feb-1970 Air Micronesia timetable's 'NAURU......+12' "
    "(HOURS from GMT) confirmed on the scan (mop39 timetable JPEG) — judged "
    "an airline error (Nauru Standard Time Act 1978 s.2: 'Present Time' = "
    "+11:30; +12 only from 1979-02-10) — no row. No DB row change; "
    "src_mop64_nbs_circular496."
)
NOTE_OLD = (
    "the 1941 Japanese chart traces to SuikaWiki citing an unidentified "
    "'1941 Japanese government time-zone map', publisher/title unlocated -- "
    "exact instrument unlocated; the merged timeline's 1936-1941 era is "
    "approximate pending the mop-up pass."
)

NOTE_NEW = (
    "the 1941 Japanese chart is IDENTIFIED (lead-grade, not directly viewed): "
    "水路部『時刻帶圖 海軍艦船使用時規則附圖』, 水路雑図 No. 6016 — Feb 1937 "
    "first edition (NDL bib 000008446039), 1941 = 小改正 minor correction "
    "(NDL bib 000008446040); the +11:30 depiction may predate 1941, so the "
    "(1937,1941] lower bound needs the 1937 edition's Nauru depiction checked "
    "(future pass); exact instrument unlocated; the merged timeline's "
    "1936-1941 era is approximate pending the mop-up pass."
    + NOTE_APPEND
)


def main():
    # 1. registry.json — read-modify-write
    reg_path = os.path.join(DB, "sources", "registry.json")
    with open(reg_path, encoding="utf-8") as f:
        reg = json.load(f)
    before_src = len(reg)
    for k, v in NEW_SOURCES.items():
        if k in reg:
            print("WARN: source already present, skipping", k)
            continue
        reg[k] = v
    with open(reg_path, "w", encoding="utf-8") as f:
        json.dump(reg, f, indent=1, ensure_ascii=False)
        f.write("\n")
    added = len(reg) - before_src
    print("sources: %d -> %d (+%d)" % (before_src, len(reg), added))
    assert added == 1, "expected exactly 1 new source, got %d" % added

    # 1b. regenerate ATTRIBUTIONS.md from the registry
    regenerate_attributions(DB)
    print("ATTRIBUTIONS.md regenerated")

    # 2. cities.json — note appends only on the two Nauru 1921 rows
    cities_path = os.path.join(DB, "data", "cities.json")
    with open(cities_path, encoding="utf-8") as f:
        cities = json.load(f)
    assert len(cities) == 794, "city count changed unexpectedly: %d" % len(cities)
    updated = 0
    for ck in ("yaren-nr", "aiwo-nr"):
        rows = cities[ck]["overrides"]
        r1921 = [r for r in rows if r["at_utc"] == "1921-01-14T12:52:20Z"]
        assert len(r1921) == 1, "1921 row lookup failed for %s" % ck
        r = r1921[0]
        assert NOTE_OLD in r["note"], "note anchor missing for %s" % ck
        assert r["offset_after_s"] == 39600 and r["offset_before_s"] in (
            40061, 40058), "unexpected offsets for %s" % ck
        r["note"] = r["note"].replace(NOTE_OLD, NOTE_NEW)
        r["source"] = "src_mop64_nbs_circular496"  # now the strongest primary
        updated += 1
    with open(cities_path, "w", encoding="utf-8") as f:
        json.dump(cities, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("cities: 794 (+0) — note appends on %d rows, no instants/offsets changed" % updated)
    assert updated == 2

    # 3. research_progress.json: completed[] + followups + clear lock
    rp_path = os.path.join(DB, "research_progress.json")
    with open(rp_path, encoding="utf-8") as f:
        rp = json.load(f)
    assert rp["current"] == "mop-up-64", "lock mismatch: %r" % rp["current"]
    items = rp["followups"]["items"]

    items["t10c-3 nauru +11 vs +11:30 1921-42"]["status"] = "worked-mop-up-64"
    items["t10c-3 nauru +11 vs +11:30 1921-42"]["detail"] = (
        "MOP-UP-64 (2026-10-21): NBS Circular 496 (4th ed., 1950, PD) viewed "
        "DIRECTLY (nvlpubs PDF): Table 1 Nauru row '172-1/2 E ... 11-1/2f' = "
        "+11:30 (16-1/2 vs Washington cross-check; no adoption-date table in "
        "496) — PRIMARY-VERIFIES +11:30 by 1950, consistent with the "
        "(1937,1941] bracket (C406 1935 = +11:00). 1941 Japanese chart "
        "IDENTIFIED (lead-grade, not directly viewed): "
        "水路部『時刻帶圖 海軍艦船使用時規則附圖』, 水路雑図 No. 6016 — Feb "
        "1937 first ed. (NDL bib 000008446039), 1941 = 小改正 (NDL bib "
        "000008446040); +11:30 depiction may predate 1941 -> the (1937,1941] "
        "lower bound needs the 1937 edition's Nauru depiction checked. "
        "Feb-1970 Air Micronesia timetable 'NAURU......+12' (HOURS from GMT) "
        "confirmed on the scan (mop39 JPEG) — judged an airline error "
        "(Nauru Standard Time Act 1978 s.2 = +11:30; +12 only from 1979-02-10); "
        "anomaly CLOSED, not encoded. 0 rows; 2 note appends (yaren-nr, "
        "aiwo-nr). Bank item narrowed (direct-view of NDL chart + the "
        "1937-edition check + the +11->+11:30 instrument hunt). Findings: "
        "hidden_files/mop64-nauru-findings.json; encoder: tools/mop64_encode.py. "
        "Validate 13/13."
    )

    # m29-netherlands-delpher: Delpher still down this evening — re-verify
    # stays queued; mop-up-64 did not touch it.
    items["m29-netherlands-delpher"]["detail"] += (
        " [Mop-up-64, 2026-10-21: the planned Delpher-native re-verification "
        "was BLOCKED — delpher.nl AND kb.nl both in maintenance mode all "
        "evening (browser task confirmed site-side outage, no bot-check). "
        "Remaining: 1932/83, 1934/81, 1938/380 scans; 1937/82 bijvoegsel; "
        "Delpher re-verify of the Google-Books-read issues. Recheck when "
        "Delpher returns.]"
    )
    rp["followups"]["pass"] = "mop-up-64"
    rp["followups"]["date"] = "2026-10-21"
    rp["completed"].append({
        "id": "mop-up-64",
        "date": "2026-10-21",
        "summary": (
            "Mop-up-64 (sixty-fourth small-town/uncertainty gap-filling chunk; "
            "t10c-3 Nauru +11/+11:30 follow-through) via 1 text-research pass, "
            "all primary/PD/facts-only. 794 cities (+0), 1347 sources (+1). "
            "SCOPE CHANGE: the planned m29 Delpher re-verification was blocked "
            "(delpher.nl + kb.nl both in maintenance mode 2026-10-21 evening, "
            "site-side outage confirmed by browser task; no circumventing). "
            "Q1: NBS Circular 496 (4th ed., 1950, PD) viewed DIRECTLY — Table 1 "
            "Nauru row '172-1/2 E ... 11-1/2f' = +11:30, PRIMARY-VERIFIES +11:30 "
            "by 1950 (consistent with the (1937,1941] bracket). Q2: the 1941 "
            "Japanese 時刻帯図 IDENTIFIED lead-grade (水路部『時刻帶圖 "
            "海軍艦船使用時規則附圖』, 水路雑図 No. 6016; 1937 first ed. NDL bib "
            "000008446039, 1941 minor correction NDL bib 000008446040; not "
            "directly viewed; the +11:30 depiction may predate 1941). Q3: the "
            "Feb-1970 Air Micronesia timetable's 'NAURU......+12' confirmed on "
            "the scan but judged an airline error (Nauru Standard Time Act 1978 "
            "s.2 = +11:30) — anomaly closed. 0 rows encoded; 2 note appends "
            "(yaren-nr, aiwo-nr 1921 rows). Findings: "
            "hidden_files/mop64-nauru-findings.json. Validate 13/13."
        ),
    })
    rp["current"] = None
    rp["current_started_at"] = None
    rp["updated"] = "2026-10-21"
    with open(rp_path, "w", encoding="utf-8") as f:
        json.dump(rp, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("progress: mop-up-64 completed; lock cleared")

    # 4. CHANGELOG.md — new entry at TOP
    cl_path = os.path.join(DB, "CHANGELOG.md")
    with open(cl_path, encoding="utf-8") as f:
        old = f.read()
    entry = (
        "## [0.105.0] - 2026-10-21\n"
        "\n"
        "Mop-up-64 (sixty-fourth small-town/uncertainty gap-filling chunk; t10c-3 Nauru +11/+11:30 follow-through) via 1 text-research pass, all primary/PD/facts-only. 794 cities (+0), 1347 sources (+1). **Scope change:** the planned m29-netherlands-delpher Delpher-native re-verification was **blocked** — delpher.nl and kb.nl were both in maintenance mode all evening 2026-10-21 (browser task confirmed a genuine site-side outage, no bot-check/paywall; nothing circumvented). The remaining scans (1932/83, 1934/81, 1938/380, 1937/82 bijvoegsel) and the Delpher re-verify stay queued for when Delpher returns. **Q1: NBS Circular 496 (4th ed., 1950) read DIRECTLY** (nvlpubs.nist.gov PDF, 30 p., Ralph E. Gould, supersedes C406; PD-USGov) — Table 1 'Standard time in the different countries': Nauru row (reconstructed from the poor-OCR text layer, cross-checked three ways) = 'Nauru Island | South Pacific | standard meridian 172-1/2 E | 11-1/2 hours faster than Greenwich | 16-1/2 faster than Washington' → **+11:30 primary-verified by 1950**, consistent with the DB's (1937,1941] bracket (C406 1935 = +11:00) but not tightening it; 496 has no adoption-date table (snapshot, not a change log). **Q2: the 1941 Japanese 時刻帯図 IDENTIFIED, lead-grade (not directly viewed):** 水路部『時刻帶圖 海軍艦船使用時規則附圖』('Time Zone Chart: appended chart to the Naval Vessel Time Rules'), Imperial Japanese Navy Hydrographic Department, 水路雑図 chart No. 6016 — Feb 1937 first edition (NDL bib ID 000008446039), 1941 = 小改正 minor correction (NDL bib ID 000008446040); no digitized copy in NDL Digital Collections (physical request or Japan Coast Guard museum archive are the routes). Nuance: the +11:30 depiction may already have been in the 1937 edition — the (1937,1941] lower bound needs the 1937 edition's Nauru depiction checked (future pass); the SuikaWiki '+11:30 on the 1941 chart' claim stays unverified from the primary. **Q3 CLOSED: the Feb-1970 Air Micronesia timetable's 'NAURU......+12'** ('HOURS from GMT' column, LT/GT convention; flight 661 bi-weekly Majuro–Nauru tag) confirmed on the scan (hidden_files/mop39/airmicronesia-1970-02-01-timetable.jpg) — internally consistent but judged an **airline error**: the Nauru Standard Time Act 1978 s.2 defines 'Present Time' = +11:30, with +12 (Nauru Alternate Time) only from 1979-02-10. Not encoded. **0 rows encoded; 2 note appends** (yaren-nr, aiwo-nr 1921 rows now cite src_mop64_nbs_circular496 and carry the chart-identification/timetable findings). **Small towns:** Nauru is a single-island state; no sub-locality divergence. Bank item t10c-3 **narrowed** (NDL chart direct-view + 1937-edition check + the +11->+11:30 instrument hunt); m29-netherlands-delpher stays queued on Delpher. Findings: hidden_files/mop64-nauru-findings.json; encoder: tools/mop64_encode.py. Validate 13/13; 0 merged-chain breaks.\n"
        "\n"
    )
    with open(cl_path, "w", encoding="utf-8") as f:
        f.write(entry + old)
    print("changelog: 0.105.0 prepended")


if __name__ == "__main__":
    main()
