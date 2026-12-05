#!/usr/bin/env python3
"""Mop-up-120 encoder (2026-10-28): Sudan 1931, Almanac backward
extension + forward continuity check.

Live-browser leg (read-only, runtime-measured 22:17-22:28 UTC;
no sign-in, download, enquiry, form, or payment): January pages
of eight surviving Sudan Almanac issues in the Durham IIIF
collection (t1c707957654), each read at full size in Mirador:
- 1886 (manifest t2mxk81jk78h, canvas t2tgq67k1935, p.2-3,
  January printed p.3): 'Time=mean time at Wady Halfa.'
- 1887 (t1m5425kb15s, t1tzs25xm242, p.2-3, printed p.3):
  'Time=mean time at Wady Halfa.'
- 1888 (t1mg732d941v, t1txw42nk24m, p.2-3, printed p.3):
  'Time=mean time at Wady Halfa.'
- 1889 (t1mcc08hg01z, t1td504rw814, p.2-3, printed p.3):
  'Time=mean time at Wady Halfa.'
- 1892 (t1m5712m699p, t1txs55mp35d, p.2-3, printed p.3):
  'Time=mean time at Wady Halfa.'
- 1893 (t2m4x51hj52w, t2t2801ps49s, p.2-3, printed p.3):
  'Time=mean time at Wady Halfa.'
- 1904 (t2mm613mx80c, t2tq811kt959, single p.3):
  'Time=Sudan mean time.'
- 1907 (t2mpn89d695v, t2tvt150t20k, single p.3):
  'Time=Sudan mean time.'
No January page in this chunk mentions Greenwich or 'standard
time'. The 1886-1893 facing NOTE pages give Wady Halfa
(21 deg 55' N., 31 deg 18' E.) with 'mean local solar time'
(1886: Suakin 24m 58s faster, Dongola 3m 36s slower; 1887-1893:
Cairo same, Alexandria 6m slower, Assuan 7m faster, Korosko 4m
faster, Suakin 25m faster). The 1904/1907 January pages are
single pages whose preceding p.2 is a LIST OF CONTENTS, not a
NOTE page.

HEADLINE: the backward chain is now continuous from Suakin
(1885) through Wady/Wadi Halfa (1886-1893 read this run, plus
1890, 1895-1897 already read; spelling 'Wady' on the 1886-1893
and 1890 pages, 'Wadi' on the 1895-1897 pages) to Berber (1899),
then 'Sudan mean time' (1903, 1904, 1906, 1907, 1910, 1912, 1921,
1928-1931). The wording bracket is UNCHANGED at (1899, 1903]:
this chunk confirms continuity on both sides of it but does not
narrow it. Standing caution unchanged: the Almanac basis is the
basis of the tables, not a legal-time statement, so no wording
brackets a civil adoption date.

ENCODED: addendum appended to the 1930 rows of the 5 Sudan/South
Sudan cities; 8 new registry sources. No new rows, no deletions,
no value/certainty changes. Rows stay estimated; instants
unchanged for chain continuity.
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
    " Mop-up-120 addendum (2026-10-28): ALMANAC BACKWARD CHAIN "
    "EXTENDED, FORWARD CONTINUITY CONFIRMED; WORDING BRACKET "
    "UNCHANGED AT (1899, 1903]. Live-browser leg (Durham IIIF, "
    "read-only, runtime-measured 22:17-22:28 UTC; no sign-in, "
    "download, enquiry, form, or payment): January pages of "
    "eight surviving issues read at full size in Mirador. "
    "1886 (manifest t2mxk81jk78h, canvas t2tgq67k1935, p.2-3, "
    "January printed p.3): 'Time=mean time at Wady Halfa.' "
    "1887 (t1m5425kb15s, t1tzs25xm242): same line. 1888 "
    "(t1mg732d941v, t1txw42nk24m): same line. 1889 "
    "(t1mcc08hg01z, t1td504rw814): same line. 1892 "
    "(t1m5712m699p, t1txs55mp35d): same line. 1893 "
    "(t2m4x51hj52w, t2t2801ps49s): same line. 1904 "
    "(t2mm613mx80c, t2tq811kt959, single p.3): 'Time=Sudan mean "
    "time.' 1907 (t2mpn89d695v, t2tvt150t20k, single p.3): "
    "'Time=Sudan mean time.' No January page in this chunk "
    "mentions Greenwich or 'standard time'. The 1886-1893 "
    "facing NOTE pages give Wady Halfa (21 deg 55' N., 31 deg "
    "18' E.), 'mean local solar time' (1886: Suakin 24m 58s "
    "faster, Dongola 3m 36s slower; 1887-1893: Cairo same, "
    "Alexandria 6m slower, Assuan 7m faster, Korosko 4m faster, "
    "Suakin 25m faster); the 1904/1907 preceding p.2 is a LIST "
    "OF CONTENTS, not a NOTE page. Chain now: Suakin (1885) -> "
    "Wady/Wadi Halfa (1886-1893 this run, plus 1890 and "
    "1895-1897 already read; 'Wady' on the 1886-1893 and 1890 "
    "pages, 'Wadi' on the 1895-1897 pages) -> Berber (1899) -> "
    "'Sudan mean time' (1903, 1904, 1906, 1907, 1910, 1912, "
    "1921, 1928-1931). This chunk does NOT narrow the (1899, "
    "1903] bracket; it confirms continuity on both sides. "
    "Standing caution unchanged: the Almanac basis is the "
    "basis of the tables, not a legal-time statement, so no "
    "wording brackets a civil adoption date. Rows stay "
    "estimated; instants unchanged for chain continuity. "
    "Still open, in order: (1) FO 867/17 + /16 inspection; (2) "
    "African World 21 Feb 1931 p. 181 text; (3) 1931 Sudan "
    "Almanac remaining pages via the mop-up-107 manifest; (4) "
    "SAD.969/13/28-30 (low priority). Remaining Almanac work: "
    "January pages of 1891 and 1894 (not yet read; existence "
    "in the collection unchecked)."
)


def _src(year, manifest, canvas, line):
    return {
        "id": f"src_mop120_durham_iiif_almanac{year}",
        "title": (f"Sudan Almanac {year} (prepared at the Intelligence "
                   "Department, War Office), Durham Digital Collections "
                   "IIF (SudA PK1500 SUD)"),
        "url": ("https://iiif.durham.ac.uk/collection_view.html"
                f"?collection=t1c707957654&manifest={manifest}"
                f"&canvas={canvas}"),
        "license": f"Public domain (UK Crown publication, {year})",
        "attribution": "Durham University Library, Sudan Archive (digitised copy)",
        "note": (f"Mop-up-120 (2026-10-28, live IIIF, read-only): "
                 f"January page with the time line '{line}' No "
                 "Greenwich or 'standard time' on the January page. "
                 "Almanac basis only, not a legal-time statement."),
    }


READINGS = [
    ("1886", "t2mxk81jk78h", "t2tgq67k1935", "Time=mean time at Wady Halfa."),
    ("1887", "t1m5425kb15s", "t1tzs25xm242", "Time=mean time at Wady Halfa."),
    ("1888", "t1mg732d941v", "t1txw42nk24m", "Time=mean time at Wady Halfa."),
    ("1889", "t1mcc08hg01z", "t1td504rw814", "Time=mean time at Wady Halfa."),
    ("1892", "t1m5712m699p", "t1txs55mp35d", "Time=mean time at Wady Halfa."),
    ("1893", "t2m4x51hj52w", "t2t2801ps49s", "Time=mean time at Wady Halfa."),
    ("1904", "t2mm613mx80c", "t2tq811kt959", "Time=Sudan mean time."),
    ("1907", "t2mpn89d695v", "t2tvt150t20k", "Time=Sudan mean time."),
]
NEW_SOURCES = {f"src_mop120_durham_iiif_almanac{y}": _src(y, m, c, l)
               for y, m, c, l in READINGS}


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
        if "Mop-up-120 addendum" not in row["note"]:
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
    assert len(json.load(open(REGISTRY))) == reg_before + 8

    regenerate_attributions(DB)
    print(f"cities before={before} after={after} rows_updated={updated} "
          f"registry {reg_before}->{reg_before + 8}")


if __name__ == "__main__":
    main()
