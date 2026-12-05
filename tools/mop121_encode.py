#!/usr/bin/env python3
"""Mop-up-121 encoder (2026-10-28 EDT / 2026-10-29 UTC): Sudan 1931,
Almanac gap check -- the last remaining Almanac work.

Live-browser leg (read-only, runtime-measured 01:15-01:17 UTC
2026-10-29; no sign-in, download, enquiry, form, or payment):
the Durham IIIF Sudan Almanac collection (t1c707957654) lists
50 entries in chronological order, 1885-1956. Entry 7 is the
1890 issue and entry 8 jumps directly to 1892; entry 9 is the
1893 issue and entry 10 jumps directly to 1895. There is NO
1891 entry between 1890 and 1892 and NO 1894 entry between
1893 and 1895. A neighbour check confirmed the structure: the
1890 entry is a single manifest (t1mr781wg38g) with 9 canvases,
so each yearly row is one issue, not a group that could conceal
another year. No January page, Time line, facing NOTE page, or
Greenwich/standard-time mention could therefore be read for
either year from this collection, and no wording is guessed.

HEADLINE: the Almanac leg is CLOSED. Every surviving pre-1903
January issue has now been read (Suakin 1885; Wady/Wadi Halfa
1886-1897; Berber 1899; 'Sudan mean time' 1903+), and the gaps
1891, 1894, 1898, 1900-1902, 1905, 1908, 1909 have no issue in
this collection. The wording bracket is UNCHANGED at (1899,
1903]. This absence is a collection-coverage finding only; it
does not prove that 1891 or 1894 issues were never published
or do not exist elsewhere. Standing caution unchanged: the
Almanac basis is the basis of the tables, not a legal-time
statement, so no wording brackets a civil adoption date.

ENCODED: addendum appended to the 1930 rows of the 5 Sudan/South
Sudan cities; 1 new registry source (the collection listing
itself, as the auditable evidence for the negative). No new
rows, no deletions, no value/certainty changes. Rows stay
estimated; instants unchanged for chain continuity.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from compile_tzdata import regenerate_attributions  # noqa: E402

CITIES = os.path.join(DB, "data", "cities.json")
REGISTRY = os.path.join(DB, "sources", "registry.json")

TARGETS = ["khartoum-sd", "omdurman-sd", "port-sudan-sd",
           "wad-medani-sd", "juba-ss"]

ADDENDUM = (
    " Mop-up-121 addendum (2026-10-28 EDT / 2026-10-29 UTC): "
    "ALMANAC LEG CLOSED -- COLLECTION-COVERAGE NEGATIVE FOR "
    "1891 AND 1894. Live-browser leg (Durham IIIF, read-only, "
    "runtime-measured 01:15-01:17 UTC 2026-10-29; no sign-in, "
    "download, enquiry, form, or payment): the Sudan Almanac "
    "collection (t1c707957654) lists 50 entries in chronological "
    "order, 1885-1956. Entry 7 is the 1890 issue and entry 8 "
    "jumps directly to 1892; entry 9 is the 1893 issue and "
    "entry 10 jumps directly to 1895. There is NO 1891 entry "
    "between 1890 and 1892 and NO 1894 entry between 1893 and "
    "1895. Neighbour check: the 1890 entry is a single manifest "
    "(t1mr781wg38g) with 9 canvases, so each yearly row is one "
    "issue, not a group that could conceal another year. No "
    "January page, Time line, facing NOTE page, or Greenwich/"
    "standard-time mention could therefore be read for either "
    "year from this collection, and no wording is guessed. "
    "This closes the last remaining Almanac work: every surviving "
    "pre-1903 January issue has now been read, and the gaps "
    "1891, 1894, 1898, 1900-1902, 1905, 1908, 1909 have no issue "
    "in this collection. Wording bracket UNCHANGED at (1899, "
    "1903]. Collection-coverage finding only: it does not prove "
    "that 1891 or 1894 issues were never published or do not "
    "exist elsewhere. Standing caution unchanged: the Almanac "
    "basis is the basis of the tables, not a legal-time "
    "statement, so no wording brackets a civil adoption date. "
    "Rows stay estimated; instants unchanged for chain "
    "continuity. Still open, in order: (1) FO 867/17 + /16 "
    "inspection; (2) African World 21 Feb 1931 p. 181 text; (3) "
    "1931 Sudan Almanac remaining pages via the mop-up-107 "
    "manifest; (4) SAD.969/13/28-30 (low priority)."
)

NEW_SOURCES = {
    "src_mop121_durham_iiif_almanac_collection": {
        "id": "src_mop121_durham_iiif_almanac_collection",
        "title": ("Sudan Almanac collection listing, Durham Digital "
                   "Collections IIIF (SudA PK1500 SUD)"),
        "url": ("https://iiif.durham.ac.uk/collection_view.html"
                 "?collection=t1c707957654"),
        "license": "Durham catalogue record (facts cited; no prose copied)",
        "attribution": "Durham University Library, Sudan Archive",
        "note": ("Mop-up-121 (2026-10-29 UTC, live IIIF, read-only): "
                 "collection lists 50 entries, 1885-1956, in "
                 "chronological order; entry 7 = 1890, entry 8 = "
                 "1892 (no 1891 entry), entry 9 = 1893, entry 10 "
                 "= 1895 (no 1894 entry). 1890 entry verified as "
                 "a single manifest (t1mr781wg38g, 9 canvases). "
                 "Evidence for the 1891/1894 collection-coverage "
                 "negative only; no page text read or reproduced."),
    },
}


def main():
    cities = json.load(open(CITIES))
    before = len(cities) - 1  # '_note' key is not a city
    updated = []
    for key in TARGETS:
        city = cities[key]
        row = next(r for r in city["overrides"]
                   if r["at_utc"].startswith("1930-12-31"))
        before_vals = (row["at_utc"], row["offset_before_s"],
                       row["offset_after_s"], row["certainty"])
        if "Mop-up-121 addendum" not in row["note"]:
            row["note"] += ADDENDUM
        after_vals = (row["at_utc"], row["offset_before_s"],
                      row["offset_after_s"], row["certainty"])
        assert before_vals == after_vals, (key, before_vals, after_vals)
        updated.append(key)
    json.dump(cities, open(CITIES, "w"), indent=2, ensure_ascii=False)
    after = len(json.load(open(CITIES))) - 1
    assert before == after, (before, after)

    reg = json.load(open(REGISTRY))
    reg_before = len(reg)
    for k, v in NEW_SOURCES.items():
        assert k not in reg, k
        reg[k] = v
    json.dump(reg, open(REGISTRY, "w"), indent=2, ensure_ascii=False)
    assert len(json.load(open(REGISTRY))) == reg_before + 1

    regenerate_attributions(DB)
    print(f"cities before={before} after={after} rows_updated={updated} "
          f"registry {reg_before}->{reg_before + 1}")


if __name__ == "__main__":
    main()
