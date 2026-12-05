#!/usr/bin/env python3
"""Mop-up-127 encoder (m5-aden-gazette-1949-50, Aden 1950 +3 adoption,
intermediate-attestation leg).

Firsthand text research 2026-10-29:
- The NBS 'Standard Time Throughout the World' series has NO
  intermediate edition between Circular 406 (Mar 1935) and Circular
  496 (1950): Rob van Gent's tz-list enumeration (23 Jul 2025) and
  the UPenn Online Books Page Bureau of Standards listing each list
  exactly four editions (1925, 1932, 1935, 1950). The NBS route to
  narrowing the (Mar 1935, 1950] bracket is therefore CLOSED.
- Indiscernibility: the step is 6 seconds (Milne 2:59:54 ->
  +3:00:00), so no hour- or minute-precision table can discriminate
  the two values; only a seconds-precision table, an explicit
  'standard time adopted' remark, or a legal instrument could
  narrow the bracket, and none is known in-window.
- Wartime-DST sweep: no Aden summer-time instrument surfaced
  (negative search only; seed's no-wartime-DST stance unchanged).
- Flagged, NOT changed: the '1950 adoption' may be a compiler
  rounding of the 2:59:54 meridian to the 45E zone meridian rather
  than a physical 6-second clock change; no evidence of such a
  clock move exists. The encoded row stays an estimated
  year-boundary placeholder for chain continuity.

ENCODED: addendum appended to the aden-ye adoption-row note only.
No new rows, no deletions, no value/certainty/instant changes,
no new registry source (the addendum cites the already-registered
src_mop69_nbs406 and src_mop64_nbs_circular496; the tz-list/UPenn
listings are bibliographic corroboration, not ingested data).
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

ADDENDUM_ADOPT = (
    " [Mop-up-127, 2026-10-29] NBS ROUTE CLOSED, bracket "
    "unchanged: the U.S. Bureau of Standards 'Standard Time "
    "Throughout the World' series has no intermediate edition "
    "between Circular 406 (Mar 1935, 'No standard time' for Aden, "
    "registry: src_mop69_nbs406) and Circular 496 (1950, Aden at "
    "45E/+3, registry: src_mop64_nbs_circular496) -- the tz-list "
    "enumeration of 23 Jul 2025 and the UPenn Online Books Page "
    "Bureau of Standards listing each list exactly four editions "
    "(1925, 1932, 1935, 1950). There is no 1936-1949 NBS circular "
    "to read. INDISCERNIBILITY NOTE: the step is only 6 seconds "
    "(Milne's 2:59:54 saluting-battery meridian to +3:00:00), so "
    "no hour- or minute-precision table can discriminate the two "
    "values; only a seconds-precision table, an explicit standard-"
    "time remark, or a legal instrument could narrow (Mar 1935, "
    "1950], and none is known in-window. FLAGGED, NOT CHANGED: "
    "the '1950 adoption' may be a compiler rounding of the "
    "2:59:54 meridian to the 45E zone meridian rather than a "
    "physical 6-second clock change -- no evidence of such a "
    "clock move exists; the row stays an estimated year-boundary "
    "placeholder for chain continuity. A wartime summer-time "
    "sweep found no Aden instrument (negative search only). "
    "Still open: the Aden Colony Gazette Dec 1949/Jan 1950 "
    "instrument (archival, BL IOR/R/20). Findings: "
    "hidden_files/mop127-text-findings.json."
)


def main():
    cities = json.load(open(CITIES))
    before = len(cities) - 1  # '_note' key is not a city
    rows = cities["aden-ye"]["overrides"]
    assert len(rows) == 2, len(rows)
    marker, adopt = rows
    assert adopt["at_utc"] == "1949-12-31T21:00:06Z"
    vals_before = [(r["at_utc"], r["offset_before_s"],
                    r["offset_after_s"], r["certainty"]) for r in rows]
    if "Mop-up-127" not in adopt["note"]:
        adopt["note"] += ADDENDUM_ADOPT
    vals_after = [(r["at_utc"], r["offset_before_s"],
                   r["offset_after_s"], r["certainty"]) for r in rows]
    assert vals_before == vals_after, (vals_before, vals_after)
    json.dump(cities, open(CITIES, "w"), indent=2, ensure_ascii=False)
    after = len(json.load(open(CITIES))) - 1
    assert before == after, (before, after)

    reg = json.load(open(REGISTRY))
    reg_before = len(reg)
    regenerate_attributions(DB)
    assert len(json.load(open(REGISTRY))) == reg_before
    print(f"cities before={before} after={after} rows_updated=['aden-ye'] "
          f"registry unchanged at {reg_before}")


if __name__ == "__main__":
    main()
