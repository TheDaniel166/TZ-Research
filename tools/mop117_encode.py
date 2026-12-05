#!/usr/bin/env python3
"""Mop-up-117 encoder (2026-10-28): Sudan 1931, Almanac bracket to 1885.

Live-browser leg (read-only, runtime-measured 13:13-13:17 UTC):
- Durham IIIF Sudan almanac collection (t1c707957654): pre-1910
  listing inventoried (18 entries: 1885 Jan-Jun, 1885, 1886, 1887,
  1888, 1889, 1890, 1892, 1893, 1895, 1896, 1896 revised, 1897,
  1899, 1903, 1904, 1906, 1907; gaps 1891, 1894, 1898, 1900-1902,
  1905, 1908, 1909; next after 1907 is 1910).
- Two earliest issues OPENED, January pages read at full size
  (IIIF image view as well as Mirador; no sign-in, download,
  form, enquiry, payment, or copy request):
  * 1885 (Jan-Jun): manifest t1mkh04dq13z, January canvas
    t1t5712mh77n (labelled p.1; January is printed page 3,
    right side of the spread), headed 'JANUARY 1885.' with
    'Lat. of Suakin = 19 deg 2' N.' / 'Long. ,, = 37 deg 30' E.'
    and the time line 'Time = mean time at Suakin.'
  * 1885: manifest t1mgb19f6232, January canvas t1tqj72pj929
    (labelled p.1; January is printed page 3, right side of
    the spread), same heading, latitude/longitude lines, and
    time line 'Time = mean time at Suakin.'
- Neither January spread mentions 'Sudan mean time',
  'standard time', or 'Greenwich'. The facing left page of
  each carries a NOTE table giving other local times slower
  than Suakin (Cairo 24:58, Dongola 26:16, Berber 14:00,
  Khartoum 18:24) -- reported, not converted or interpreted.

HEADLINE: the earliest Almanac issues use Suakin mean time,
not 'Sudan mean time'. The 'Sudan mean time' wording therefore
appears somewhere between 1885 and January 1910 (the mop-up-116
bracket). Standing caution unchanged: the Almanac basis is the
basis of the tables, not a legal-time statement, so neither
wording proves a civil adoption date; the 1885 reading only
brackets the Almanac wording change, not the legal change.

ENCODED: addendum appended to the 1930-12-31 rows of the 5
Sudan/South Sudan cities; 2 new registry sources (both 1885
Almanac IIIF issues). No new rows, no deletions, no
value/certainty changes. Rows stay estimated; instants
unchanged for chain continuity.
Still open, in order: (1) FO 867/17 + /16 inspection (Kew /
copy quotation); (2) African World 21 Feb 1931 p. 181 text;
(3) 1931 Sudan Almanac remaining pages via the mop-up-107
manifest (carried forward); (4) intermediate Almanac issues
1886-1907 to date the Suakin -> 'Sudan mean time' wording
change (listing inventoried this run); (5) SAD.969/13/28-30
(low priority).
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
    " Mop-up-117 addendum (2026-10-28): ALMANAC BRACKET EXTENDED "
    "TO JANUARY 1885 -- AND THE WORDING CHANGES. Live-browser leg "
    "(Durham IIIF, read-only, runtime-measured 13:13-13:17 UTC; "
    "no sign-in, download, enquiry, form, or payment): the two "
    "earliest issues in the Sudan almanac collection "
    "(t1c707957654) were opened and their January pages read at "
    "full size (IIIF image view as well as Mirador). The 1885 "
    "(Jan-Jun) issue (manifest t1mkh04dq13z, January canvas "
    "t1t5712mh77n, labelled p.1; January is printed page 3, "
    "right side of the spread) is headed 'JANUARY 1885.', "
    "preceded by 'Lat. of Suakin = 19 deg 2' N.' and 'Long. ,, "
    "= 37 deg 30' E.', with the time line 'Time = mean time at "
    "Suakin.' The 1885 issue (manifest t1mgb19f6232, January "
    "canvas t1tqj72pj929, labelled p.1; January is printed page "
    "3, right side of the spread) has the same heading, "
    "latitude/longitude lines, and time line. Neither January "
    "spread mentions 'Sudan mean time', 'standard time', or "
    "'Greenwich'. The facing left page of each carries a NOTE "
    "table giving other local times slower than Suakin (Cairo "
    "24:58, Dongola 26:16, Berber 14:00, Khartoum 18:24) -- "
    "reported, not converted or interpreted. The 'Sudan mean "
    "time' wording therefore appears somewhere between 1885 "
    "and January 1910 (the mop-up-116 bracket). Standing "
    "caution unchanged: the Almanac basis is the basis of the "
    "tables, not a legal-time statement, so neither wording "
    "proves a civil adoption date; the 1885 reading only "
    "brackets the Almanac wording change, not the legal "
    "change. Rows stay estimated; instants unchanged for chain "
    "continuity. Pre-1910 collection listing inventoried this "
    "run (18 entries: 1885 Jan-Jun, 1885, 1886, 1887, 1888, "
    "1889, 1890, 1892, 1893, 1895, 1896, 1896 revised, 1897, "
    "1899, 1903, 1904, 1906, 1907; gaps 1891, 1894, 1898, "
    "1900-1902, 1905, 1908, 1909; next after 1907 is 1910) -- "
    "the intermediate issues are the next Almanac step. Still "
    "open, in order: (1) FO 867/17 + /16 inspection (Kew / copy "
    "quotation); (2) African World 21 Feb 1931 p. 181 text; "
    "(3) 1931 Sudan Almanac remaining pages via the mop-up-107 "
    "manifest (carried forward); (4) intermediate Almanac "
    "issues 1886-1907; (5) SAD.969/13/28-30 (low priority)."
)

NEW_SOURCES = {
    "src_mop117_durham_iiif_almanac1885_janjun": {
        "id": "src_mop117_durham_iiif_almanac1885_janjun",
        "title": "Sudan Almanac 1885 (Jan-Jun) (prepared at the Intelligence Department, War Office), Durham Digital Collections IIIF (SudA PK1500 SUD)",
        "url": "https://iiif.durham.ac.uk/collection_view.html?collection=t1c707957654&manifest=t1mkh04dq13z&canvas=t1t5712mh77n",
        "license": "Public domain (UK Crown publication, 1885)",
        "attribution": "Durham University Library, Sudan Archive (digitised copy)",
        "note": "Mop-up-117 (2026-10-28, live IIIF, read-only): January (printed page 3, right side of the spread) headed 'JANUARY 1885.' with the time line 'Time = mean time at Suakin.' No 'Sudan mean time', 'standard time', or 'Greenwich' on the spread. Almanac basis only, not a legal-time statement.",
    },
    "src_mop117_durham_iiif_almanac1885": {
        "id": "src_mop117_durham_iiif_almanac1885",
        "title": "Sudan Almanac 1885 (prepared at the Intelligence Department, War Office), Durham Digital Collections IIIF (SudA PK1500 SUD)",
        "url": "https://iiif.durham.ac.uk/collection_view.html?collection=t1c707957654&manifest=t1mgb19f6232&canvas=t1tqj72pj929",
        "license": "Public domain (UK Crown publication, 1885)",
        "attribution": "Durham University Library, Sudan Archive (digitised copy)",
        "note": "Mop-up-117 (2026-10-28, live IIIF, read-only): January (printed page 3, right side of the spread) headed 'JANUARY 1885.' with the time line 'Time = mean time at Suakin.' Same facing NOTE table as the Jan-Jun issue. Almanac basis only, not a legal-time statement.",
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
        if "Mop-up-117 addendum" not in row["note"]:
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
