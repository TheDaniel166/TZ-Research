#!/usr/bin/env python3
"""Mop-up-119 encoder (2026-10-28): Sudan 1931, Almanac bracket to (1899, 1903].

Live-browser leg (read-only, runtime-measured 19:14-19:27 UTC; no sign-in,
download, enquiry, form, or payment): January pages of the four surviving
in-window Sudan Almanac issues in the Durham IIIF collection
(t1c707957654), each read at full size in Mirador, not from thumbnails:
- 1896 (manifest t1m3197xm456, canvas t1t1n79hf88c, labelled p.1;
  heading 'SUDAN ALMANAC. / JANUARY, 1896.'): 'Time=mean time at
  Wadi Halfa.'
- 1896 revised (manifest t1m0k225b41t, canvas t1tzp38wp646, labelled
  p.1; heading 'SUDAN ALMANAC. / JANUARY, 1896.'): 'Time=mean time at
  Wadi Halfa.'
- 1897 (manifest t2mtt44pn197, canvas t2ttq57p231n, labelled p.1;
  heading 'SUDAN ALMANAC. / JANUARY, 1897.'): 'Time=mean time at
  Wadi Halfa.'
- 1899 (manifest t1mms35t905b, canvas t1t3f462g55t, labelled p.1;
  heading 'SUDAN ALMANAC. / JANUARY, 1899.'): 'Time=mean time at
  Berber.'
In all four, the facing left-hand page of the p.1 spread is blank
except for the UNIVERSITY LIBRARY DURHAM bookplate: no NOTE table,
latitude/longitude lines, 'mean local solar time', or '2 hours fast
of Greenwich' statement; 'Sudan mean time', 'standard time', and
'Greenwich' appear nowhere on any January spread. A Google
unusual-traffic page on one route was left alone; the collection was
reached via Durham's own IIIF guide and Jalava viewer.

HEADLINE: none of the four January pages uses 'Sudan mean time', so
the wording bracket narrows from (1895, 1903] to (1899, 1903] -- and
the 1899 issue changes only the calculation PLACE (Wadi Halfa ->
Berber), not the wording form (still local mean time, not 'Sudan
mean time'). The chain is now: Suakin (1885) -> Wady/Wadi Halfa
(1890, 1895, 1896, 1896 revised, 1897) -> Berber (1899) -> 'Sudan
mean time' (1903, 1906, 1910, 1912, 1921, 1928-1931). The bracket
cannot narrow further from surviving January issues: gaps 1898 and
1900-1902 have no issues in the collection, and the next surviving
January after 1899 is 1903 (already 'Sudan mean time'). Standing
caution unchanged: the Almanac basis is the basis of the tables,
not a legal-time statement, so no wording brackets a civil
adoption date; only the Almanac wording change is bracketed.

ENCODED: addendum appended to the 1930-12-31 rows of the 5
Sudan/South Sudan cities; 4 new registry sources (1896, 1896
revised, 1897, 1899 Almanac IIIF issues). No new rows, no deletions,
no value/certainty changes. Rows stay estimated; instants unchanged
for chain continuity.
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
    " Mop-up-119 addendum (2026-10-28): ALMANAC WORDING BRACKET "
    "NARROWED TO (1899, 1903] -- AS NARROW AS THE SURVIVING "
    "JANUARY ISSUES ALLOW. Live-browser leg (Durham IIIF, "
    "read-only, runtime-measured 19:14-19:27 UTC; no sign-in, "
    "download, enquiry, form, or payment; a Google "
    "unusual-traffic page on one route was left alone): January "
    "pages of the four surviving in-window issues read at full "
    "size in Mirador, not from thumbnails. 1896 (manifest "
    "t1m3197xm456, canvas t1t1n79hf88c, labelled p.1; heading "
    "'SUDAN ALMANAC. / JANUARY, 1896.'): 'Time=mean time at Wadi "
    "Halfa.' 1896 revised (manifest t1m0k225b41t, canvas "
    "t1tzp38wp646, labelled p.1; heading 'SUDAN ALMANAC. / "
    "JANUARY, 1896.'): 'Time=mean time at Wadi Halfa.' 1897 "
    "(manifest t2mtt44pn197, canvas t2ttq57p231n, labelled p.1; "
    "heading 'SUDAN ALMANAC. / JANUARY, 1897.'): 'Time=mean time "
    "at Wadi Halfa.' 1899 (manifest t1mms35t905b, canvas "
    "t1t3f462g55t, labelled p.1; heading 'SUDAN ALMANAC. / "
    "JANUARY, 1899.'): 'Time=mean time at Berber.' In all four, "
    "the facing left-hand page is blank except for the "
    "UNIVERSITY LIBRARY DURHAM bookplate (no NOTE table, "
    "latitude/longitude lines, 'mean local solar time', or '2 "
    "hours fast of Greenwich' statement), and 'Sudan mean time', "
    "'standard time', and 'Greenwich' appear nowhere on any "
    "January spread. None of the four uses 'Sudan mean time', "
    "and 1899 changes only the calculation PLACE (Wadi Halfa -> "
    "Berber), not the wording form. Chain now: Suakin (1885) -> "
    "Wady/Wadi Halfa (1890, 1895, 1896, 1896 revised, 1897) -> "
    "Berber (1899) -> 'Sudan mean time' (1903, 1906, and the "
    "1910/1912/1921/1928-1931 brackets already read). The "
    "bracket cannot narrow further from surviving January "
    "issues: gaps 1898 and 1900-1902 have no issues in the "
    "collection, and the next surviving January after 1899 is "
    "1903 (already 'Sudan mean time'). Standing caution "
    "unchanged: the Almanac basis is the basis of the tables, "
    "not a legal-time statement, so no wording brackets a civil "
    "adoption date; only the Almanac wording change is "
    "bracketed. Rows stay estimated; instants unchanged for "
    "chain continuity. Still open, in order: (1) FO 867/17 + /16 "
    "inspection (Kew / copy quotation); (2) African World 21 Feb "
    "1931 p. 181 text; (3) 1931 Sudan Almanac remaining pages "
    "via the mop-up-107 manifest (carried forward); (4) "
    "SAD.969/13/28-30 (low priority). Remaining Almanac work is "
    "confirmatory/backward only: 1904 and 1907 January pages "
    "(continuity check), 1886-1889/1892/1893 January pages "
    "(backward extension of the Suakin/Wadi Halfa chain)."
)

NEW_SOURCES = {
    "src_mop119_durham_iiif_almanac1896": {
        "id": "src_mop119_durham_iiif_almanac1896",
        "title": "Sudan Almanac 1896 (prepared at the Intelligence Department, War Office), Durham Digital Collections IIIF (SudA PK1500 SUD)",
        "url": "https://iiif.durham.ac.uk/collection_view.html?collection=t1c707957654&manifest=t1m3197xm456&canvas=t1t1n79hf88c",
        "license": "Public domain (UK Crown publication, 1896)",
        "attribution": "Durham University Library, Sudan Archive (digitised copy)",
        "note": "Mop-up-119 (2026-10-28, live IIIF, read-only): January (labelled p.1) headed 'SUDAN ALMANAC. / JANUARY, 1896.' with the time line 'Time=mean time at Wadi Halfa.' No 'Sudan mean time', 'standard time', or 'Greenwich' on the spread. Almanac basis only, not a legal-time statement.",
    },
    "src_mop119_durham_iiif_almanac1896rev": {
        "id": "src_mop119_durham_iiif_almanac1896rev",
        "title": "Sudan Almanac 1896 revised (prepared at the Intelligence Department, War Office), Durham Digital Collections IIIF (SudA PK1500 SUD)",
        "url": "https://iiif.durham.ac.uk/collection_view.html?collection=t1c707957654&manifest=t1m0k225b41t&canvas=t1tzp38wp646",
        "license": "Public domain (UK Crown publication, 1896)",
        "attribution": "Durham University Library, Sudan Archive (digitised copy)",
        "note": "Mop-up-119 (2026-10-28, live IIIF, read-only): January (labelled p.1) headed 'SUDAN ALMANAC. / JANUARY, 1896.' with the time line 'Time=mean time at Wadi Halfa.' No 'Sudan mean time', 'standard time', or 'Greenwich' on the spread. Almanac basis only, not a legal-time statement.",
    },
    "src_mop119_durham_iiif_almanac1897": {
        "id": "src_mop119_durham_iiif_almanac1897",
        "title": "Sudan Almanac 1897 (prepared at the Intelligence Department, War Office), Durham Digital Collections IIIF (SudA PK1500 SUD)",
        "url": "https://iiif.durham.ac.uk/collection_view.html?collection=t1c707957654&manifest=t2mtt44pn197&canvas=t2ttq57p231n",
        "license": "Public domain (UK Crown publication, 1897)",
        "attribution": "Durham University Library, Sudan Archive (digitised copy)",
        "note": "Mop-up-119 (2026-10-28, live IIIF, read-only): January (labelled p.1) headed 'SUDAN ALMANAC. / JANUARY, 1897.' with the time line 'Time=mean time at Wadi Halfa.' No 'Sudan mean time', 'standard time', or 'Greenwich' on the spread. Almanac basis only, not a legal-time statement.",
    },
    "src_mop119_durham_iiif_almanac1899": {
        "id": "src_mop119_durham_iiif_almanac1899",
        "title": "Sudan Almanac 1899 (prepared at the Intelligence Department, War Office), Durham Digital Collections IIIF (SudA PK1500 SUD)",
        "url": "https://iiif.durham.ac.uk/collection_view.html?collection=t1c707957654&manifest=t1mms35t905b&canvas=t1t3f462g55t",
        "license": "Public domain (UK Crown publication, 1899)",
        "attribution": "Durham University Library, Sudan Archive (digitised copy)",
        "note": "Mop-up-119 (2026-10-28, live IIIF, read-only): January (labelled p.1) headed 'SUDAN ALMANAC. / JANUARY, 1899.' with the time line 'Time=mean time at Berber.' No 'Sudan mean time', 'standard time', or 'Greenwich' on the spread. Almanac basis only, not a legal-time statement.",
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
        if "Mop-up-119 addendum" not in row["note"]:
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
