#!/usr/bin/env python3
"""Mop-up-118 encoder (2026-10-28): Sudan 1931, Almanac bracket to (1895, 1903].

Live-browser leg (read-only, runtime-measured 16:14-16:21 UTC; no sign-in,
download, enquiry, form, or payment): January pages of four Sudan Almanac
issues in the Durham IIIF collection (t1c707957654) read at full size:
- 1890 (manifest t1mr781wg38g, canvas t1tpz50h701p, labelled p.2-3;
  January printed p.3, right side): 'Time=mean time at Wady Halfa.'
- 1895 (manifest t1m9w0323572, canvas t1th128nq83m, labelled p.2-3;
  January printed p.3, right side): 'Time=mean time at Wadi Halfa.'
  (spelling Wadi, not Wady). Facing NOTES page: Greenwich 2h 5m slower
  than Wadi Halfa time; no 'Sudan mean time', no 'standard time'.
- 1903 (manifest t1mf7623c963, canvas t1tww72bn87f, labelled p.1):
  'Time=Sudan mean time.' No NOTE table (facing side is the inside
  front cover); foot note about Fashoda, not time-related.
- 1906 (manifest t1mtt44pn161, canvas t1tr494vv208, labelled p.3;
  January printed p.3): 'Time=Sudan mean time.' Preceding p.2 is the
  LIST OF CONTENTS, not a NOTE table.

HEADLINE: the 'Sudan mean time' wording change falls between 1895 and
1903, and the immediate predecessor wording was Wady/Wadi Halfa local
mean time -- not the 1885 Suakin wording. The wording chain is now:
Suakin mean time (1885 issues) -> Wady/Wadi Halfa mean time (1890,
1895) -> 'Sudan mean time' (1903, 1906, 1910, 1912, 1921, 1928-1931).
Standing caution unchanged: the Almanac basis is the basis of the
tables, not a legal-time statement, so no wording brackets a civil
adoption date; only the Almanac wording change is bracketed.

ENCODED: addendum appended to the 1930-12-31 rows of the 5
Sudan/South Sudan cities; 4 new registry sources (1890, 1895, 1903,
1906 Almanac IIIF issues). No new rows, no deletions, no
value/certainty changes. Rows stay estimated; instants unchanged for
chain continuity. Next Almanac step: January pages of the surviving
in-window issues 1896, 1896 revised, 1897, 1899 (gaps 1898, 1900-1902
have no issues in the collection).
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
    " Mop-up-118 addendum (2026-10-28): ALMANAC WORDING BRACKET "
    "NARROWED TO (1895, 1903] -- AND THE PREDECESSOR WORDING "
    "CORRECTED. Live-browser leg (Durham IIIF, read-only, "
    "runtime-measured 16:14-16:21 UTC; no sign-in, download, "
    "enquiry, form, or payment): January pages of four Sudan "
    "Almanac issues read at full size from the page images. "
    "1890 (manifest t1mr781wg38g, canvas t1tpz50h701p, labelled "
    "p.2-3; January printed p.3, right side; heading 'JANUARY, "
    "1890.'): 'Time=mean time at Wady Halfa.' Facing NOTE page: "
    "calculations made for Wady Halfa (Lat. 21 deg 55' N, Long. "
    "31 deg 18' E); 'The time in all cases is mean local solar "
    "time'; Cairo same as Wady Halfa, Alexandria 6m slower, "
    "Assuan 7m faster, Korosko 4m faster, Suakin 25m faster; no "
    "'Sudan mean time', no 'standard time', no 'Greenwich'. "
    "1895 (manifest t1m9w0323572, canvas t1th128nq83m, labelled "
    "p.2-3; January printed p.3, right side; heading 'JANUARY, "
    "1895.'): 'Time=mean time at Wadi Halfa.' (spelling Wadi, "
    "not Wady). Facing NOTES page: calculations for Wadi Halfa "
    "(Lat. 21 deg 54' 50'' N, Long. 31 deg 19' E, Commandant's "
    "Quarters); Greenwich 2h 5m slower than Wadi Halfa time; no "
    "'Sudan mean time', no 'standard time'. 1903 (manifest "
    "t1mf7623c963, canvas t1tww72bn87f, labelled p.1; heading "
    "'SUDAN ALMANAC. JANUARY, 1903.'): 'Time=Sudan mean time.' "
    "No NOTE table (facing side is the inside front cover). "
    "1906 (manifest t1mtt44pn161, canvas t1tr494vv208, labelled "
    "p.3; January printed p.3; heading 'JANUARY, 1906.'): "
    "'Time=Sudan mean time.' Preceding p.2 is the LIST OF "
    "CONTENTS, not a NOTE table. The 'Sudan mean time' wording "
    "therefore appears between 1895 and 1903, and its immediate "
    "predecessor was Wady/Wadi Halfa local mean time, not the "
    "1885 Suakin wording: Suakin (1885) -> Wady/Wadi Halfa "
    "(1890, 1895) -> 'Sudan mean time' (1903, 1906, and the "
    "1910/1912/1921/1928-1931 brackets already read). Standing "
    "caution unchanged: the Almanac basis is the basis of the "
    "tables, not a legal-time statement, so no wording brackets "
    "a civil adoption date; only the Almanac wording change is "
    "bracketed. Rows stay estimated; instants unchanged for "
    "chain continuity. Next Almanac step: January pages of the "
    "surviving in-window issues 1896, 1896 revised, 1897, 1899 "
    "(gaps 1898, 1900-1902 have no issues in the collection). "
    "Still open, in order: (1) FO 867/17 + /16 inspection (Kew / "
    "copy quotation); (2) African World 21 Feb 1931 p. 181 text; "
    "(3) 1931 Sudan Almanac remaining pages via the mop-up-107 "
    "manifest (carried forward); (4) intermediate Almanac "
    "issues 1896-1899; (5) SAD.969/13/28-30 (low priority)."
)

NEW_SOURCES = {
    "src_mop118_durham_iiif_almanac1890": {
        "id": "src_mop118_durham_iiif_almanac1890",
        "title": "Sudan Almanac 1890 (prepared at the Intelligence Department, War Office), Durham Digital Collections IIIF (SudA PK1500 SUD)",
        "url": "https://iiif.durham.ac.uk/collection_view.html?collection=t1c707957654&manifest=t1mr781wg38g&canvas=t1tpz50h701p",
        "license": "Public domain (UK Crown publication, 1890)",
        "attribution": "Durham University Library, Sudan Archive (digitised copy)",
        "note": "Mop-up-118 (2026-10-28, live IIIF, read-only): January (printed p.3, right side) headed 'JANUARY, 1890.' with the time line 'Time=mean time at Wady Halfa.' No 'Sudan mean time', 'standard time', or 'Greenwich' on the spread. Almanac basis only, not a legal-time statement.",
    },
    "src_mop118_durham_iiif_almanac1895": {
        "id": "src_mop118_durham_iiif_almanac1895",
        "title": "Sudan Almanac 1895 (prepared at the Intelligence Department, War Office), Durham Digital Collections IIIF (SudA PK1500 SUD)",
        "url": "https://iiif.durham.ac.uk/collection_view.html?collection=t1c707957654&manifest=t1m9w0323572&canvas=t1th128nq83m",
        "license": "Public domain (UK Crown publication, 1895)",
        "attribution": "Durham University Library, Sudan Archive (digitised copy)",
        "note": "Mop-up-118 (2026-10-28, live IIIF, read-only): January (printed p.3, right side) headed 'JANUARY, 1895.' with the time line 'Time=mean time at Wadi Halfa.' Facing NOTES page gives Greenwich 2h 5m slower than Wadi Halfa time; no 'Sudan mean time' or 'standard time'. Almanac basis only, not a legal-time statement.",
    },
    "src_mop118_durham_iiif_almanac1903": {
        "id": "src_mop118_durham_iiif_almanac1903",
        "title": "Sudan Almanac 1903 (prepared at the Intelligence Department, War Office), Durham Digital Collections IIIF (SudA PK1500 SUD)",
        "url": "https://iiif.durham.ac.uk/collection_view.html?collection=t1c707957654&manifest=t1mf7623c963&canvas=t1tww72bn87f",
        "license": "Public domain (UK Crown publication, 1903)",
        "attribution": "Durham University Library, Sudan Archive (digitised copy)",
        "note": "Mop-up-118 (2026-10-28, live IIIF, read-only): January headed 'SUDAN ALMANAC. JANUARY, 1903.' with the time line 'Time=Sudan mean time.' No NOTE table (facing side is the inside front cover). Almanac basis only, not a legal-time statement.",
    },
    "src_mop118_durham_iiif_almanac1906": {
        "id": "src_mop118_durham_iiif_almanac1906",
        "title": "Sudan Almanac 1906 (prepared at the Intelligence Department, War Office), Durham Digital Collections IIIF (SudA PK1500 SUD)",
        "url": "https://iiif.durham.ac.uk/collection_view.html?collection=t1c707957654&manifest=t1mtt44pn161&canvas=t1tr494vv208",
        "license": "Public domain (UK Crown publication, 1906)",
        "attribution": "Durham University Library, Sudan Archive (digitised copy)",
        "note": "Mop-up-118 (2026-10-28, live IIIF, read-only): January (printed p.3) headed 'JANUARY, 1906.' with the time line 'Time=Sudan mean time.' Preceding p.2 is the LIST OF CONTENTS, not a NOTE table. Almanac basis only, not a legal-time statement.",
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
        if "Mop-up-118 addendum" not in row["note"]:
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
    assert len(json.load(open(REGISTRY))) == reg_before + 4

    regenerate_attributions(DB)
    print(f"cities before={before} after={after} rows_updated={updated} "
          f"registry {reg_before}->{reg_before + 4}")


if __name__ == "__main__":
    main()
