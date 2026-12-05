#!/usr/bin/env python3
"""Mop-up-124 encoder (t9b-m4-sudan-1931): 1930 Sudan Almanac
pre-adoption control leg.

Text research firsthand 2026-10-29: Google Books about-page for
'Sudan Almanac' 1930 (id mmUJAQAAIAAJ, Egypt Survey Dept.)
confirms the 1930 volume exists; snippet view only, so no page
text read from that route. Its 'Common terms' list includes
'Sudan mean' -- page-unattributed, recorded as a lead only, NOT
as a finding about the 1930 tables' basis.

Live-browser leg (browser-task:7ae9a6ae-5f81-591e-8b3d-920aacdedb1a):
Durham IIIF Sudan almanac collection, 1930 issue manifest via
the trifle route proven for the 1931 manifest t1m9593tv50j.
Read-only; no sign-in, download, enquiry, form, or payment.
At commit time the leg had located the 1930 manifest but its
page reading had NOT been delivered (see addendum).

ENCODED (this script):
addendum appended to the 1930 rows of the 5 Sudan/South Sudan
cities recording the text research + the 1930-manifest location
+ the browser leg's status at commit time; no new registry
source; no value/certainty changes; instants unchanged for
chain continuity. If the browser log arrives after this commit,
a mop-up-124 supplement must correct this addendum, per the
mop-up-109/112/122/123 pattern.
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
    " Mop-up-124 addendum (2026-10-29): the mop-up-107 priority-1 "
    "pre-adoption control -- the 1930 Sudan Almanac's time basis "
    "-- was worked this run. Text research firsthand: the 1930 "
    "volume exists (Google Books about-page, id mmUJAQAAIAAJ, "
    "Egypt Survey Department, published 1930, snippet view only, "
    "so no page text read from that route); its 'Common terms' "
    "list includes 'Sudan mean', which is page-unattributed and "
    "recorded as a lead only, NOT as evidence of the 1930 tables' "
    "basis. Live-browser leg dispatched (Durham IIIF Sudan almanac "
    "collection, 1930 issue via the trifle route proven for the "
    "1931 manifest t1m9593tv50j; read-only, no sign-in, download, "
    "enquiry, form, or payment) and observed working, and the "
    "1930 manifest was LOCATED firsthand via the collection "
    "listing this run: manifest t2mbz60cw68g, label 'Sudan "
    "almanac / prepared at the Intelligence Department, War "
    "Office. - 1930 (SudA PK1500 SUD)', sitting between the "
    "1929 and 1931 issues in collection 32150/t1c707957654. "
    "But the leg's PAGE READING (January heading + Astronomical "
    "Calculations wording) had NOT been delivered at commit "
    "time, so NO 1930 time-basis claim is recorded from this "
    "run. Any late log belongs in a mop-up-124 supplement. "
    "Rows stay estimated; instants unchanged for chain "
    "continuity. The seed instant stays undecided. Still open, "
    "in order: (1) 1930 Almanac January heading + Astronomical "
    "Calculations wording (this leg, pending delivery); (2) FO "
    "867/17 + /16 inspection (Kew / copy quotation -- both "
    "pieces re-verified not digitised in mop-up-122/supplement; "
    "inspection needs a copy order or visit, a decision for "
    "Daniel, not a remote leg); (3) African World 21 Feb 1931 "
    "p. 181 text (BL NEWS7930 Jan-Jun 1931 item barcode "
    "NP000386807, requestable signed-in from Boston Spa; "
    "issue-level presence inside the bound part NOT "
    "catalogue-proven, per mop-up-123 supplement); (4) 1931 "
    "Sudan Almanac remaining pages via the mop-up-107 manifest; "
    "(5) SAD.969/13/28-30 (low priority)."
)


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
        assert "Mop-up-123 supplement" in row["note"], key
        if "Mop-up-124 addendum" not in row["note"]:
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
    regenerate_attributions(DB)
    assert len(json.load(open(REGISTRY))) == reg_before
    print(f"cities before={before} after={after} rows_updated={updated} "
          f"registry unchanged at {reg_before}")


if __name__ == "__main__":
    main()
