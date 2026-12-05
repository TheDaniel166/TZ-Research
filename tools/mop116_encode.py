#!/usr/bin/env python3
"""Mop-up-116 encoder (2026-10-28): Sudan 1931, Almanac bracket to 1910.

Live-browser leg (read-only, runtime-measured 10:13-10:16 UTC):
- Durham IIIF Sudan almanac collection (t1c707957654), the precise
  next Almanac step from mop-up-115 (1910/1912 January headings
  listed but not opened there).
- 1910 issue OPENED: manifest t1m5712m688z, January canvas
  t1tcv43p6140 (labelled p.5, printed page 5; following page p.6
  is February, confirming p.5 is January), headed
  'JANUARY, 1910.--First Month-31 Days.' with the time line
  'Time=Sudan mean time.' No other time-basis statement seen;
  '[Noon.' appears at the far right of the same line and is
  noted, not interpreted (the page does not explain it).
- 1912 issue OPENED: manifest t1mzc77sq60k, January canvas
  t1tx346df970 (labelled p.4-5; January is the right-hand page
  of the spread, printed page 5; left-hand p.4 is 'SUDAN ALMANAC
  1912' / 'GOVERNMENT HOLIDAYS', not January's monthly table),
  headed 'JANUARY, 1912.--First Month-31 Days.' with the time
  line 'Time=Sudan mean time.' No other time-basis statement
  seen on the January page itself.
- Mirador main pane did not render the pages; each January page
  was read at large size through the IIIF image view linked from
  that issue's viewer thumbnails. No sign-in, download, form,
  enquiry, payment, or copy request.

HEADLINE: the Almanac's +2 basis already stood in January 1910,
eleven years before the mop-up-115 bracket (January 1921) and
two decades before the seed's 1931 year. Standing caution
unchanged: the Almanac basis is the basis of the tables, not a
legal-time statement, so this does NOT prove civil adoption by
1910; it only shows the Almanac basis cannot date a civil
adoption to 1931, 1928, or 1921.

ENCODED: addendum appended to the 1930-12-31 rows of the 5
Sudan/South Sudan cities; 2 new registry sources (1910 + 1912
Almanac IIIF issues). No new rows, no deletions, no
value/certainty changes. Rows stay estimated; instants
unchanged for chain continuity.
Still open, in order: (1) FO 867/17 + /16 inspection (Kew / copy
quotation); (2) African World 21 Feb 1931 p. 181 text; (3) 1931
Sudan Almanac remaining pages via the mop-up-107 manifest
(carried forward); (4) SAD.969/13/28-30 (low priority).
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
    " Mop-up-116 addendum (2026-10-28): ALMANAC BRACKET EXTENDED "
    "TO JANUARY 1910. Live-browser leg (Durham IIIF, read-only, "
    "runtime-measured 10:13-10:16 UTC; no sign-in, download, "
    "enquiry, form, or payment; Mirador main pane did not "
    "render, so each January page was read at large size "
    "through the IIIF image view linked from the viewer "
    "thumbnails): the 1910 issue (manifest t1m5712m688z, "
    "January canvas t1tcv43p6140, labelled p.5, printed page "
    "5; following page p.6 is February, confirming p.5 is "
    "January) is headed 'JANUARY, 1910.--First Month-31 Days.' "
    "with the time line 'Time=Sudan mean time.' No other "
    "time-basis statement was seen; '[Noon.' at the far right "
    "of the same line is noted, not interpreted. The 1912 "
    "issue (manifest t1mzc77sq60k, January canvas "
    "t1tx346df970, labelled p.4-5; January is the right-hand "
    "page of the spread, printed page 5) is headed 'JANUARY, "
    "1912.--First Month-31 Days.' with the time line "
    "'Time=Sudan mean time.' No other time-basis statement "
    "was seen on the January page itself. The Almanac's +2 "
    "basis therefore already stood in January 1910, eleven "
    "years before the mop-up-115 bracket (January 1921) and "
    "two decades before the seed's 1931 year. Standing "
    "caution unchanged: the Almanac basis is the basis of "
    "the tables, not a legal-time statement, so this does "
    "NOT prove civil adoption by 1910; it only shows the "
    "Almanac basis cannot date a civil adoption to 1931, "
    "1928, or 1921. Rows stay estimated; instants unchanged "
    "for chain continuity. Still open, in order: (1) FO "
    "867/17 + /16 inspection (Kew / copy quotation); "
    "(2) African World 21 Feb 1931 p. 181 text; (3) 1931 "
    "Sudan Almanac remaining pages via the mop-up-107 "
    "manifest (carried forward); (4) SAD.969/13/28-30 (low "
    "priority)."
)

NEW_SOURCES = {
    "src_mop116_durham_iiif_almanac1910": {
        "id": "src_mop116_durham_iiif_almanac1910",
        "title": "Sudan Almanac 1910 (prepared at the Intelligence Department, War Office), Durham Digital Collections IIIF (SudA PK1500 SUD)",
        "url": "https://iiif.durham.ac.uk/collection_view.html?collection=t1c707957654&manifest=t1m5712m688z&canvas=t1tcv43p6140",
        "license": "Public domain (UK Crown publication, 1910)",
        "attribution": "Durham University Library, Sudan Archive (digitised copy)",
        "note": "Mop-up-116 (2026-10-28, live IIIF, read-only): January p.5 headed 'JANUARY, 1910.--First Month-31 Days.' with the time line 'Time=Sudan mean time.' '[Noon.' at the far right of the same line is noted, not interpreted. Almanac basis only, not a legal-time statement.",
    },
    "src_mop116_durham_iiif_almanac1912": {
        "id": "src_mop116_durham_iiif_almanac1912",
        "title": "Sudan Almanac 1912 (prepared at the Intelligence Department, War Office), Durham Digital Collections IIIF (SudA PK1500 SUD)",
        "url": "https://iiif.durham.ac.uk/collection_view.html?collection=t1c707957654&manifest=t1mzc77sq60k&canvas=t1tx346df970",
        "license": "Public domain (UK Crown publication, 1912)",
        "attribution": "Durham University Library, Sudan Archive (digitised copy)",
        "note": "Mop-up-116 (2026-10-28, live IIIF, read-only): January (right-hand page of the p.4-5 spread, printed page 5) headed 'JANUARY, 1912.--First Month-31 Days.' with the time line 'Time=Sudan mean time.' Almanac basis only, not a legal-time statement.",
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
        if "Mop-up-116 addendum" not in row["note"]:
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
    assert len(json.load(open(REGISTRY))) == reg_before + 2

    regenerate_attributions(DB)
    print(f"cities before={before} after={after} rows_updated={updated} "
          f"registry {reg_before}->{reg_before + 2}")


if __name__ == "__main__":
    main()
