#!/usr/bin/env python3
"""Mop-up-126 encoder (m5-aden-gazette-1949-50, Aden 1950 +3 adoption).

Firsthand text research 2026-10-29: U.S. Bureau of Standards /
National Bureau of Standards circulars, all read directly from
the nvlpubs.nist.gov PDFs (US federal public-domain works):
- C280 (29 Oct 1925), Table 2: Aden on local time (45E) --
  OCR merges the Abyssinia/Aden/Afghanistan rows, so this is
  consistency evidence only, not a bracket endpoint.
- C399 (issued 15 Sep 1932), Table 2 (legal time): 'Arabia
  Aden ... Asia (45 deg E.) ... No standard time.'
- C406 (issued Mar 1935, supersedes C399), Table 4: the
  Arabia/Aden row again carries 'No standard time.'
- C496 (1950), Table 1: 'Arabia ... Aden ... 45 -- 3 c 3f 8f'
  = standard meridian 45E, +3 vs Greenwich, zone C.

RESULT: the +3 zone-standard adoption brackets to
(Mar 1935, 1950]. The seed's '1950' is year precision only
and is NOT confirmed as the adoption year; the encoded
1949-12-31T21:00:06Z instant is the compiler's year-boundary
placeholder, kept for chain continuity. The change is only
6 seconds from Milne's 2:59:54 saluting-battery meridian to
+3:00 -- a rounding to the 45E zone meridian, not a
noticeable clock jump, which helps explain why no press or
Gazette trace surfaced. No Dec 1949/Jan 1950 Aden Colony
Gazette text was located (CRL entry is catalogue-level;
BL IOR/R/20 is physical, not digitised for this); that route
stays open but archival. worldtimezone.com's '3:00:48,
adopted 1950' is a secondary compilation, lead only, and its
3:00:48 conflicts with Milne's 2:59:54 -- NOT ingested.

ENCODED: addenda appended to both aden-ye row notes only.
No new rows, no deletions, no value/certainty/instant
changes, no new registry source (the three circulars are
already registered: src_mop1_nbs_circ399,
src_mop69_nbs406, src_mop64_nbs_circular496).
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

ADDENDUM_LMT = (
    " [Mop-up-126, 2026-10-29] The 'no record of pre-1949 "
    "local-time practice' premise is now superseded in part: "
    "U.S. Bureau of Standards Circular 280 (29 Oct 1925, Table 2) "
    "lists Aden on local time (45E), and Circular 399 (issued "
    "15 Sep 1932, Table 2, legal time) and Circular 406 (issued "
    "Mar 1935, Table 4) both carry the Arabia/Aden row with the "
    "remark 'No standard time' (registry: src_mop1_nbs_circ399, "
    "src_mop69_nbs406). Aden therefore still had no zone "
    "standard as of Mar 1935. The C280 row's OCR merges the "
    "Abyssinia/Aden/Afghanistan rows, so C280 is consistency "
    "evidence only, not a bracket endpoint. Findings: "
    "hidden_files/mop126-text-findings.json."
)

ADDENDUM_ADOPT = (
    " [Mop-up-126, 2026-10-29] BRACKET NARROWED, instant NOT "
    "confirmed: NBS Circular 496 (1950), Table 1, lists 'Arabia "
    "... Aden ... 45 -- 3 c 3f 8f' = standard meridian 45E, +3 "
    "vs Greenwich, zone C (registry: "
    "src_mop64_nbs_circular496), while Circular 406 (Mar 1935) "
    "still called Aden 'No standard time'. The +3 zone-standard "
    "adoption therefore brackets to (Mar 1935, 1950]; the seed's "
    "'1950' is year precision only and is NOT confirmed as the "
    "adoption year. The encoded 1949-12-31T21:00:06Z instant is "
    "the compiler's year-boundary placeholder, kept for chain "
    "continuity, and the row stays estimated. The change is only "
    "6 seconds (Milne's 2:59:54 saluting-battery meridian to "
    "+3:00) -- a rounding to the 45E zone meridian. No Dec "
    "1949/Jan 1950 Aden Colony Gazette instrument was located "
    "(CRL entry is catalogue-level; BL IOR/R/20 is physical, "
    "not digitised for this); that route stays open but "
    "archival. worldtimezone.com's '3:00:48, adopted 1950' is a "
    "secondary compilation, lead only, and its 3:00:48 conflicts "
    "with Milne's 2:59:54 -- NOT ingested. Findings: "
    "hidden_files/mop126-text-findings.json."
)


def main():
    cities = json.load(open(CITIES))
    before = len(cities) - 1  # '_note' key is not a city
    rows = cities["aden-ye"]["overrides"]
    assert len(rows) == 2, len(rows)
    marker, adopt = rows
    assert marker["at_utc"] == "-9999-01-01T00:00:00Z"
    assert adopt["at_utc"] == "1949-12-31T21:00:06Z"
    vals_before = [(r["at_utc"], r["offset_before_s"],
                    r["offset_after_s"], r["certainty"]) for r in rows]
    if "Mop-up-126" not in marker["note"]:
        marker["note"] += ADDENDUM_LMT
    if "Mop-up-126" not in adopt["note"]:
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
