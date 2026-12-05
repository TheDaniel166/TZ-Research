#!/usr/bin/env python3
"""Mop-up-122 supplement encoder: the FO 867/16 browser log arrived
after the mop-up-122 commit (same pattern as the mop-up-109 /
mop-up-112 supplements). CORRECTION to the mop-up-122 record:
FO 867/16 IS now verified -- beta catalogue page C1368467
(live browser, read-only, harness-measured 04:16-04:17 UTC
2026-10-29; no sign-in, download, form, enquiry, or payment;
page loaded normally, not blocked) shows FO 867/16, PIECE
level, covering date 1930, Anglo-Egyptian Sudan, held at The
National Archives, Kew; title field 'Description available at
other catalogue level'; legal status Public Record(s),
closure Open Document, Open Description. View options do NOT
show online viewing or download: 'available to see in person
or you can order a copy online.' So FO 867/16, like FO 867/17
this run, is NOT digitised -- Kew reading room or copy order
only. Nothing requested or paid. The mop-up-122 addendum's
'undelivered, stands on mop-up-110/115, NOT re-verified'
wording for FO 867/16 is SUPERSEDED by this verification.

ENCODED: supplement addendum appended to the 1930 rows of the
5 Sudan/South Sudan cities; no new registry source. No new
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
    " Mop-up-122 supplement (2026-10-29 EDT): CORRECTION to "
    "the mop-up-122 addendum -- the FO 867/16 browser log DID "
    "arrive after the mop-up-122 commit, so FO 867/16 IS now "
    "verified, not undelivered. Beta catalogue page C1368467 "
    "(live browser, read-only, harness-measured 04:16-04:17 "
    "UTC 2026-10-29; no sign-in, download, form, enquiry, or "
    "payment; page loaded normally, not blocked) shows FO "
    "867/16, PIECE level, covering date 1930, Anglo-Egyptian "
    "Sudan, held at The National Archives, Kew; title field "
    "'Description available at other catalogue level'; legal "
    "status Public Record(s), closure Open Document, Open "
    "Description. View options do NOT show online viewing or "
    "download: 'available to see in person or you can order a "
    "copy online.' FO 867/16, like FO 867/17 this run, is NOT "
    "digitised -- Kew reading room or copy order only; nothing "
    "requested or paid. Both Council-Minutes pieces are now "
    "re-verified not digitised in this chunk. The seed instant "
    "stays undecided; rows stay estimated; instants unchanged "
    "for chain continuity."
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
        assert "Mop-up-122 addendum" in row["note"], key
        if "Mop-up-122 supplement" not in row["note"]:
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
