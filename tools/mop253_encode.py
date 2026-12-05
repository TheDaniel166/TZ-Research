#!/usr/bin/env python3
"""Mop-up-253 encoder (Turkey pre-1978 follow-through from mop-up-252,
2026-11-14).

Pass A (text tier): RG 8087 (16 Apr 1952) re-read -- karar 3/14574 repeals
3/5049, and the Dustur table printed below it cites 3/5049's publication
as RG 6492, 28/12/1946 (parse probable, OCR column interleave).
Live browser (32 min): 3/5049 RECOVERED in RG 6492 (28 Dec 1946, Sahife
11593) -- adopts the Montreux 10/10/1946 date rules, NO hour clause.
RG 6482/6484/6486 all NEGATIVE. RG 5066 footer '2512' CONFIRMED;
RG 4670 has NO global footer page number (the ~15188 expectation is
struck). 1942 hour STILL uncertified (2/17570 date-only; Cumhuriyet
26 Mar 1942 p. 1 no hour, continuation pointer a misprint; Ulus 26 Mar
1942 unreadable on all three routes).

Date-rule verification (computed independently this run): the Montreux
rule (spring = Sunday after the third Saturday of April, or the
preceding Sunday in some years; fall = Sunday after the first Saturday
of October) at Sunday 00:00 local reproduces all ten 1947-1951 seed
instants exactly. 1949 spring uses the 'preceding Sunday' exception:
the rule Sunday would have been 17 Apr 1949, which was Easter Sunday,
so the advance fell on the preceding Sunday, 10 Apr 1949 (Easter
trigger is our calendar inference, not stated in the karar).

This run encodes:
  - 3 new registry sources (RG 8087 repeal + Dustur citation; RG 6482/
    6484/6486 negatives; Gaste Arsivi Ulus archive with the 1947/1948
    midnight announcements).
  - 3 registry note amendments: src_mop44_rg6492 (verbatim read of
    3/5049, Sahife 11593, no hour clause); src_mop44_rg4670 (footer
    correction: no global page number, issue-relative 'Sayfa: 86/88';
    ~15188 struck); src_mop251_rg5066 (footer 2512 CONFIRMED; 2/17570
    re-read, still no hour clause; Cumhuriyet 26 Mar 1942 negative).
  - istanbul-tr + izmir-tr (11 replicating rows each, probable, at
    unchanged seed instants): 1942-03-31T22:00Z spring (2/17570,
    date-only, hour inferred from the uniform 'saat 24' pattern) +
    the ten 1947-1951 Montreux pairs (3/5049, date rules certain, hour
    inferred from the midnight convention; corroborated by Ulus for the
    1947 and 1948 springs). 0 seed-instant changes.
  - 0 new cities; small towns: none (all instruments territory-wide).
  - Open: 1942 hour (Milli Kutuphane Ulus sayi 7411 page images, or
    physical/microfilm Ulus read); 1910 real +2 date (BOA MV 204/86);
    Izmir 1919-22 occupation check; 3/5049 first-line transcription
    (two words ambiguous in the RG 6492 scan).
  - research_progress.json completed[] + lock clear; CHANGELOG 0.294.0;
    ATTRIBUTIONS.md regenerated; validate.py afterwards.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def dump_json(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)
        f.write("\n")


RG_LICENSE = (
    "public-domain (Turkish Law 5846 art. 31: officially published laws, "
    "decrees, regulations, notifications, circulars and court decisions "
    "may be reproduced/exploited)"
)

NEW_SOURCES = {
    "src_mop253_rg8087": {
        "id": "src_mop253_rg8087",
        "title": "Resmi Gazete no. 8087, 16 Apr 1952, p. 3389: kararname 3/14574 (decided 3/3/1952) repealing 3/5049 + Dustur table citing 3/5049's publication as RG 6492, 28/12/1946",
        "url": "https://www.resmigazete.gov.tr/arsiv/8087.pdf",
        "license": RG_LICENSE,
        "attribution": "Republic of Turkiye, Resmi Gazete",
        "note": "Read 2026-11-14 (mop-up-253 Pass A) VERBATIM: 'Memleketimizde yaz saatinin kabul ve tesbiti hakkindaki 5/12/1946 tarihli ve 3/5049 sayili kararin kaldirilmasi; Ulastirma Bakanliginin 5/2/1952 tarihli ve 5110-10/26070 sayili yazisi uzerine, Bakanlar Kurulunca 3/3/1952 tarihinde kararlastirilmistir.' Single operative sentence, no numbered articles, no effective-date article (effective date defaults to publication, 16 Apr 1952 -- probable inference). The Dustur 'Yururlukten kaldirilan Bakanlar Kurulu Karari' table printed immediately below cites 3/5049's publication as RG Sayi 6492, 28/12/1946 (Dustur 3rd Tertip, Cilt 28, s. 976 -- parse probable, OCR column interleave; CONFIRMED firsthand by the live-browser read of RG 6492, see src_mop44_rg6492). Caution: the '25/3/1952' date in the same block belongs to the preceding karar 14573, not 14574.",
    },
    "src_mop253_rg_negative_1946b": {
        "id": "src_mop253_rg_negative_1946b",
        "title": "T.C. Resmi Gazete archive PDFs, issues 6482, 6484, 6486 (17/19/21 Dec 1946) — negative probes for 3/5049",
        "url": "https://www.resmigazete.gov.tr/arsiv/6482.pdf",
        "license": RG_LICENSE,
        "attribution": "Republic of Turkiye, Resmi Gazete",
        "note": "Checked 2026-11-14 (mop-up-253, live browser). RG 6482 (17 Dec 1946, Sahife 11525): Bakanlar Kurulu Kararlari section holds only 3/5020 and 3/5025 (both decided 29/11/1946). RG 6484 (19 Dec 1946, Sahife 11545): structural negative -- no Bakanlar Kurulu Kararlari section at all. RG 6486 (21 Dec 1946): BKK section (p. 6) holds only 3/5055, 3/5061, 3/5062. All three PDFs loaded and rendered normally. 3/5049 was recovered in RG 6492 (28 Dec 1946); cumulative negatives for 3/5049 now 11 issues (6477, 6479, 6480, 6481, 6482, 6483, 6484, 6485, 6486, 6487, 6488).",
    },
    "src_mop253_ulus_gastearsivi": {
        "id": "src_mop253_ulus_gastearsivi",
        "title": "Gaste Arsivi — Ulus newspaper archive (1934-1955): 'yaz saati' announcements, 19 Apr 1947 and 1 Apr 1948",
        "url": "https://www.gastearsivi.com/gazete/ulus",
        "license": "facts only (1947/1948 press announcements; short factual headlines quoted, no prose copied)",
        "attribution": "Ulus gazetesi, via Gaste Arsivi",
        "note": "Found 2026-11-14 (mop-up-253, live browser) via the Gaste Arsivi 'yaz saati' full-text search (1,110 hits). Ulus 19 Apr 1947: 'Bu gece 24'te Saatler 1 saat ileri alinacak' (midnight advance for the 1947 spring). Ulus 1 Apr 1948: '17 nisan gunu saat 24 de saatler ileri alinacak' (midnight advance for the 1948 spring). Both corroborate the midnight hour of the 1947/1948 springs under the 3/5049 framework, whose kararname itself states no hour. The same archive holds NO Ulus issue for any day of March 1942 (calendar check), so it cannot certify the 1942 hour.",
    },
}

NOTE_ADDENDA = {
    "src_mop44_rg6492": (
        " Mop-up-253: read VERBATIM from the RG 6492 PDF (live browser, "
        "28 Dec 1946 issue, Sahife 11593, PDF p. 1; masthead unnumbered): "
        "'Karar Sayisi: 5049', decided 5/12/1946, signed President Ismet "
        "Inonu. Operative text adopts the Montreux 10/10/1946 conference "
        "date rules (spring: Sunday after the third Saturday of April, or "
        "the preceding Sunday in some years; fall: Sunday after the first "
        "Saturday of October); NO hour clause. The conference name renders "
        "in the scan as 'Avrupa dogru munasebetleri ve tren orerleri "
        "konferansi' (two words ambiguous at high zoom; not normalized). "
        "Recovery route: the Dustur table in RG 8087 (see src_mop253_"
        "rg8087) cited RG 6492; mop-251/252 text-tier fetches of 6482/6484/"
        "6486 had timed out (now negative, see src_mop253_rg_negative_"
        "1946b). The 1947-1951 seed instants are all consistent with the "
        "rule at Sunday 00:00 local (1949 spring uses the 'preceding "
        "Sunday' exception: 17 Apr 1949 was Easter Sunday)."
    ),
    "src_mop44_rg4670": (
        " Mop-up-253 CORRECTION: live-browser read of the RG 4670 PDF -- "
        "the issue has NO printed global footer page number at all. Pages "
        "carry issue-relative running heads ('Sayfa: 86', 'Sayfa: 88'; "
        "masthead unnumbered; icindekiler p. 9 unnumbered), implying a run "
        "of 85-93. The '~15188' expectation does not appear anywhere and "
        "is struck; do not cite a global page for RG 4670. Kararname "
        "2/14707 is on 'Sayfa: 88' (PDF p. 4); its 'gece yarisi saat 24' "
        "clause re-confirmed verbatim."
    ),
    "src_mop251_rg5066": (
        " Mop-up-253: footer CONFIRMED (live browser) -- PDF p. 4 carries "
        "the printed running head 'Sayfa: 2512 (Resmi Gazete) 25 MART "
        "1942'; sequence p. 2 = 2510, p. 3 = 2511, p. 4 = 2512, masthead = "
        "2509 implied; no dropped digits. Kararname 2/17570 is on 'Sayfa: "
        "2511' (PDF p. 3); its text re-read verbatim -- date only "
        "(1/4/1942), still NO hour clause. Cumhuriyet 26 Mar 1942 (sayi "
        "6323) p. 1 announces the 1 April start with no hour; its "
        "'(Arkasi sahife 3, sutun 3 te)' pointer is a misprint (no yaz-"
        "saati continuation in the issue). The 1942 hour therefore stays "
        "uncertified; the 1942-03-31T22:00Z instant stays probable."
    ),
}

ROW_1942_NOTE = (
    "Mop-up-253: REPLICATING row (seed instant unchanged). Kararname "
    "2/17570 (decided 12/3/1942), RG 5066 (25 Mar 1942), Sayfa 2511: "
    "'1/4/1942 tarihinden itibaren butun memlekette yaz saatinin "
    "tatbikine karar verilmistir' -- a DATE with NO hour clause, read "
    "verbatim (mop-up-251; re-read mop-up-253 live browser). Hour 22:00Z "
    "= 1 Apr 00:00 local inferred from the uniform 'saat 24' pattern of "
    "the sibling instruments (1940/41/45/46), so the row stays probable, "
    "not certain. Cumhuriyet 26 Mar 1942 (sayi 6323) p. 1 announces the "
    "1 April start with no hour; its '(Arkasi sahife 3, sutun 3 te)' "
    "pointer is a misprint -- no yaz-saati continuation exists in the "
    "issue (pp. 2-4 checked). Ulus 26 Mar 1942 (sayi 7411) unreadable: "
    "Istanbul University portal holds only Jul-Dec 1942 Ulus; Milli "
    "Kutuphane catalogue lists the issue but its page images fail to "
    "load; Gaste Arsivi has no March 1942 Ulus issue."
)


def spring_note(local_date, extra=""):
    return (
        "Mop-up-253: REPLICATING row (seed instant unchanged). Bakanlar "
        "Kurulu kararnamesi 3/5049 (decided 5/12/1946), RG 6492 (28 Dec "
        "1946) Sahife 11593: adopts the Montreux 10/10/1946 conference "
        "date rules -- spring on the Sunday following the third Saturday "
        "of April (or the preceding Sunday in some years), fall on the "
        "Sunday following the first Saturday of October; NO hour clause "
        "(read verbatim, live browser). This instant = Sunday %s 00:00 "
        "local; hour inferred from the uniform Turkish midnight ('saat "
        "24') convention.%s Probable, not certain (no hour clause in the "
        "karar)."
        % (local_date, extra)
    )


def fall_note(local_date, extra=""):
    return (
        "Mop-up-253: REPLICATING row (seed instant unchanged). Bakanlar "
        "Kurulu kararnamesi 3/5049 (decided 5/12/1946), RG 6492 (28 Dec "
        "1946) Sahife 11593: adopts the Montreux 10/10/1946 conference "
        "date rules (see the spring-row note for the full text); NO hour "
        "clause (read verbatim, live browser). This instant = Sunday %s "
        "00:00 local; hour inferred from the uniform midnight convention; "
        "no press corroboration located for the fall hour.%s Probable, "
        "not certain (no hour clause in the karar)."
        % (local_date, extra)
    )


# (at_utc, before, after, abbr_before, abbr_after, source, note)
NEW_ROWS = [
    ("1942-03-31T22:00:00Z", 7200, 10800, "EET", "EEST",
     "src_mop251_rg5066", ROW_1942_NOTE),
    ("1947-04-19T22:00:00Z", 7200, 10800, "EET", "EEST",
     "src_mop44_rg6492", spring_note(
         "20 Apr 1947",
         " Press corroboration: Ulus 19 Apr 1947, 'Bu gece 24'te Saatler "
         "1 saat ileri alinacak' (see src_mop253_ulus_gastearsivi).")),
    ("1947-10-04T21:00:00Z", 10800, 7200, "EEST", "EET",
     "src_mop44_rg6492", fall_note("5 Oct 1947")),
    ("1948-04-17T22:00:00Z", 7200, 10800, "EET", "EEST",
     "src_mop44_rg6492", spring_note(
         "18 Apr 1948",
         " Press corroboration: Ulus 1 Apr 1948, '17 nisan gunu saat 24 "
         "de saatler ileri alinacak' (see src_mop253_ulus_gastearsivi).")),
    ("1948-10-02T21:00:00Z", 10800, 7200, "EEST", "EET",
     "src_mop44_rg6492", fall_note("3 Oct 1948")),
    ("1949-04-09T22:00:00Z", 7200, 10800, "EET", "EEST",
     "src_mop44_rg6492", spring_note(
         "10 Apr 1949",
         " 1949 applies the karar's 'preceding Sunday' exception: the "
         "rule Sunday would have been 17 Apr 1949, which was Easter "
         "Sunday, so the advance fell on the preceding Sunday, 10 Apr "
         "1949. The Easter trigger is our inference from the calendar, "
         "not stated in the karar. No press corroboration located for "
         "this season's hour.")),
    ("1949-10-01T21:00:00Z", 10800, 7200, "EEST", "EET",
     "src_mop44_rg6492", fall_note("2 Oct 1949")),
    ("1950-04-15T22:00:00Z", 7200, 10800, "EET", "EEST",
     "src_mop44_rg6492", spring_note(
         "16 Apr 1950", " No press corroboration located for this "
         "season's hour.")),
    ("1950-10-07T21:00:00Z", 10800, 7200, "EEST", "EET",
     "src_mop44_rg6492", fall_note("8 Oct 1950")),
    ("1951-04-21T22:00:00Z", 7200, 10800, "EET", "EEST",
     "src_mop44_rg6492", spring_note(
         "22 Apr 1951", " No press corroboration located for this "
         "season's hour.")),
    ("1951-10-06T21:00:00Z", 10800, 7200, "EEST", "EET",
     "src_mop44_rg6492", fall_note(
         "7 Oct 1951",
         " Framework repealed by karar 3/14574 (decided 3/3/1952), RG "
         "8087 (16 Apr 1952) p. 3389; no 1952 season followed "
         "(1952-1962 no-DST gap). (src_mop253_rg8087.)")),
]


def find_row(city, at_utc):
    for r in city["overrides"]:
        if r["at_utc"] == at_utc:
            return r
    return None


def main():
    cities_path = os.path.join(DB, "data", "cities.json")
    registry_path = os.path.join(DB, "sources", "registry.json")
    zones_path = os.path.join(DB, "data", "zones.json")
    cities = load_json(cities_path)
    registry = load_json(registry_path)
    zones = load_json(zones_path)
    n_keys_before = len(cities)
    n_src_before = len(registry)

    # --- 1. New registry sources ---
    for key, src in NEW_SOURCES.items():
        assert key not in registry, f"source {key} already registered"
        registry[key] = src

    # --- 2. Registry note amendments ---
    for key, addendum in NOTE_ADDENDA.items():
        assert key in registry, f"missing source {key}"
        assert "Mop-up-253" not in registry[key].get("note", ""), key
        registry[key]["note"] = registry[key].get("note", "") + addendum

    # --- 3. Verify each new row replicates a zone transition, then add ---
    zone = zones["Europe/Istanbul"]["transitions"]
    zone_by_instant = {t["at_utc"]: t for t in zone}
    for at_utc, before, after, abbr_b, abbr_a, source, note in NEW_ROWS:
        zt = zone_by_instant.get(at_utc)
        assert zt is not None, f"no zone transition at {at_utc}"
        assert zt["offset_before_s"] == before, at_utc
        assert zt["offset_after_s"] == after, at_utc
        assert source in registry, source

    for key in ("istanbul-tr", "izmir-tr"):
        city = cities[key]
        for at_utc, before, after, abbr_b, abbr_a, source, note in NEW_ROWS:
            assert find_row(city, at_utc) is None, f"{key} {at_utc} exists"
            city["overrides"].append({
                "at_utc": at_utc,
                "offset_before_s": before, "offset_after_s": after,
                "abbr_before": abbr_b, "abbr_after": abbr_a,
                "kind": "dst", "source": source,
                "certainty": "probable", "note": note,
            })
        city["overrides"].sort(key=lambda r: r["at_utc"])

    # --- 4. City-key count guard + write ---
    assert len(cities) == n_keys_before, "city-key count changed!"
    dump_json(cities_path, cities)
    dump_json(registry_path, registry)
    print(f"cities keys: {n_keys_before} (unchanged); "
          f"sources: {n_src_before} -> {len(registry)}")

    # --- 5. Merged-chain check for the two touched cities ---
    for key in ("istanbul-tr", "izmir-tr"):
        city = cities[key]
        by_instant = {t["at_utc"]: t for t in zone}
        for ov in city["overrides"]:
            by_instant[ov["at_utc"]] = ov
        merged = [by_instant[k] for k in sorted(by_instant)]
        assert merged[0]["at_utc"].startswith("-9999"), key
        prev_after = None
        for t in merged:
            if prev_after is not None:
                assert t["offset_before_s"] == prev_after, (
                    f"{key} chain break at {t['at_utc']}: "
                    f"before {t['offset_before_s']} != prev after {prev_after}"
                )
            prev_after = t["offset_after_s"]
        print(f"merged chain {key}: {len(merged)} rows, 0 breaks")

    # --- 6. CHANGELOG 0.294.0 at top ---
    cl_path = os.path.join(DB, "CHANGELOG.md")
    with open(cl_path, encoding="utf-8") as f:
        old_cl = f.read()
    entry = (
        "## [0.294.0] - 2026-11-14\n\n"
        "Mop-up-253 (Turkey pre-1978 follow-through from mop-up-252) via 1 "
        "text-tier pass + 1 live-browser session (32 min), all primary/PD/"
        "facts-only. 819 cities (+0), 2056 sources (+3), 22 replicating "
        "rows (probable), validate 13/13, 0 merged-chain breaks. HEADLINE "
        "-- 3/5049 RECOVERED in RG 6492 (28 Dec 1946, Sahife 11593; "
        "Dustur table in RG 8087 cited the issue): the Montreux-framework "
        "karar adopts date rules only -- spring on the Sunday after the "
        "third Saturday of April (or the preceding Sunday in some years), "
        "fall on the Sunday after the first Saturday of October -- and "
        "states NO hour clause. All ten 1947-1951 seed instants verified "
        "consistent with the rule at Sunday 00:00 local (1949 spring uses "
        "the 'preceding Sunday' exception: 17 Apr 1949 was Easter Sunday); "
        "the 1947/1948 spring midnight hours are corroborated by Ulus "
        "announcements (19 Apr 1947, 1 Apr 1948). RG 6482/6484/6486 all "
        "NEGATIVE for 3/5049 (cumulative negatives now 11 issues). RG 5066 "
        "footer 'Sayfa: 2512' CONFIRMED; RG 4670 has NO printed global "
        "footer page number (issue-relative 'Sayfa: 86/88' only -- the "
        "~15188 expectation is struck). 1942 hour STILL uncertified: "
        "2/17570 (RG 5066, Sayfa 2511) is date-only, Cumhuriyet 26 Mar "
        "1942 p. 1 states no hour and its p. 3 continuation pointer is a "
        "misprint, Ulus 26 Mar 1942 unreadable on all three routes "
        "(Istanbul University holds only Jul-Dec 1942; Milli Kutuphane "
        "page images fail to load; Gaste Arsivi has no March 1942 Ulus). "
        "Framework repeal 3/14574 recovered (RG 8087, 16 Apr 1952, p. "
        "3389; no effective-date article, publication date is the "
        "inference). Small towns: none -- all instruments territory-wide. "
        "Findings: hidden_files/mop253-A-findings.json, mop253-browser-"
        "legs.json, mop253-summary.json; encoder: tools/mop253_encode.py.\n\n"
    )
    assert old_cl.startswith("## [0.293.0]"), "unexpected CHANGELOG head"
    with open(cl_path, "w", encoding="utf-8") as f:
        f.write(entry + old_cl)
    print("CHANGELOG 0.294.0 written at top")

    # --- 7. Regenerate ATTRIBUTIONS.md from the registry ---
    sys.path.insert(0, os.path.join(DB, "tools"))
    import compile_tzdata

    compile_tzdata.regenerate_attributions(DB)
    print("ATTRIBUTIONS.md regenerated")

    # --- 8. research_progress.json: complete mop-up-253, clear lock ---
    prog_path = os.path.join(DB, "research_progress.json")
    prog = load_json(prog_path)
    assert prog.get("current") == "mop-up-253", "lock mismatch"
    prog["completed"].append({
        "id": "mop-up-253",
        "date": "2026-11-14",
        "summary": (
            "Mop-up-253 (Turkey pre-1978 follow-through) via 1 text-tier "
            "pass + 1 live-browser session (32 min), all primary/PD/"
            "facts-only. 819 cities (+0), 2056 sources (+3), 22 "
            "replicating rows (probable), validate 13/13, 0 merged-chain "
            "breaks. HEADLINE — 3/5049 RECOVERED in RG 6492 (28 Dec 1946, "
            "Sahife 11593; Düstur table in RG 8087 cited the issue): "
            "Montreux date rules only, NO hour clause; all ten 1947-1951 "
            "seed instants consistent with the rule at Sunday 00:00 local "
            "(1949 spring = 'preceding Sunday' exception, Easter); "
            "1947/1948 spring midnight hours corroborated by Ulus. RG "
            "6482/6484/6486 all NEGATIVE (cumulative 11). RG 5066 footer "
            "'2512' CONFIRMED; RG 4670 has NO global footer page number "
            "(~15188 struck). 1942 hour STILL uncertified (2/17570 "
            "date-only; Cumhuriyet p. 1 no hour, pointer misprint; Ulus "
            "26 Mar 1942 unreadable). Repeal 3/14574 recovered (RG 8087, "
            "16 Apr 1952, p. 3389). CHANGELOG 0.294.0."
        ),
    })
    prog["current"] = None
    prog.pop("current_started_at", None)
    prog["updated"] = "2026-11-14"
    dump_json(prog_path, prog)
    print("research_progress.json: mop-up-253 complete, lock cleared")


if __name__ == "__main__":
    main()
