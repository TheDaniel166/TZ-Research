#!/usr/bin/env python3
"""Mop-up-123 supplement encoder: the BL NEWS7930 browser log
arrived after the mop-up-123 commit (same pattern as the
mop-up-109/112/122 supplements). CORRECTION to the mop-up-123
record: the BL re-verification leg IS now verified -- live
browser, read-only, harness-measured 07:15-07:22 UTC
2026-10-29; no sign-in, download, enquiry, form, or payment.
Physical record ALMA 990139038790109251, 'The African World
and Cape-Cairo Express.', 1902-1946, NEWS7930 as the holdings/
shelfmark code for the whole physical run (Boston Spa, 48hr
delivery, 'Item on shelf', 'May be available'; request needs
Reader sign-in, not done). Year filter 1931 returns exactly
two items: (1931:Jan.-Jun., barcode NP000386807) and
(1931:Jul.-Dec.). QUALIFICATION: the Jan-Jun display does
NOT label Vol. 114 and does NOT itemize issues, so it does
not by itself prove the 21 Feb 1931 issue No. 1476 is
present; that issue falls inside the range IF the bound part
is complete. NEWS7930 keyword search returns 'No records
found' -- visible in holdings display only. Links: 'No links
are available for this record'; no microfilm label. A
separate online Journal record (ALMA 994920000002511742,
NCCO, LoC reproduction, ends v.172 no.2264, 30 Mar 1946) is
labelled 'Available Online'; its link was not followed, so
open vs licensed access is unconfirmed. The mop-up-123
addendum's 'undelivered' wording is SUPERSEDED.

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
    " Mop-up-123 supplement (2026-10-29): CORRECTION to the "
    "mop-up-123 addendum -- the BL browser log DID arrive "
    "after the mop-up-123 commit, so the BL NEWS7930 leg IS "
    "now verified, not undelivered. Live browser, read-only, "
    "harness-measured 07:15-07:22 UTC 2026-10-29; no sign-in, "
    "download, enquiry, form, or payment. Physical record "
    "ALMA 990139038790109251, 'The African World and "
    "Cape-Cairo Express.', 1902-1946, NEWS7930 as the "
    "holdings/shelfmark code for the whole physical run "
    "(Boston Spa, 48hr delivery, 'Item on shelf', 'May be "
    "available'; request needs Reader sign-in, not done). "
    "Year filter 1931 returns exactly two items: "
    "(1931:Jan.-Jun., barcode NP000386807) and "
    "(1931:Jul.-Dec.). QUALIFICATION: the Jan-Jun display "
    "does NOT label Vol. 114 and does NOT itemize issues, so "
    "it does not by itself prove the 21 Feb 1931 issue "
    "No. 1476 is present; that issue falls inside the range "
    "IF the bound part is complete. NEWS7930 keyword search "
    "returns 'No records found' -- visible in holdings "
    "display only, which also explains mop-up-113's 'no "
    "record' result (title searches in Everything/Our "
    "Catalogue scopes did not surface the record; only the "
    "Journal search did). Links: 'No links are available for "
    "this record'; no microfilm label. A separate online "
    "Journal record (ALMA 994920000002511742, NCCO, Library "
    "of Congress reproduction, ends v.172 no.2264, 30 Mar "
    "1946) is labelled 'Available Online'; its link was not "
    "followed, so open vs licensed access is unconfirmed. "
    "The p. 181 'SUDAN ALMANAC, 1931' review stays UNSIGHTED. "
    "Rows stay estimated; instants unchanged for chain "
    "continuity. The seed instant stays undecided."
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
        assert "Mop-up-123 addendum" in row["note"], key
        if "Mop-up-123 supplement" not in row["note"]:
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
