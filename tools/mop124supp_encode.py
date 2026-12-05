#!/usr/bin/env python3
"""Mop-up-124 supplement encoder: the Durham IIIF 1930 Sudan
Almanac page reading arrived after the mop-up-124 commit (same
pattern as the mop-up-109/112/122/123 supplements). CORRECTION
to the mop-up-124 record: the 1930 reading IS now delivered --
live browser, read-only, harness-measured 10:13-10:19 UTC
2026-10-29; no sign-in, download, enquiry, form, or payment.

VERDICT (paraphrased, short fragments only): the 1930 issue's
basis is Sudan mean time (+2:00, Eastern Europe time), not
Khartoum local mean time as a separate basis. January 1930
(printed p. 6, canvas t2thm50v2565) heads its tables with the
basis line 'Time = Sudan mean time'; the facing February page
(printed p. 7) carries the same line. The Astronomical
Calculations passage (printed p. 21, canvas t2tfb494j99j) gives
Khartoum (15 deg 36 min N, 32 deg 32 min E) as the calculation
point and states the time throughout is Sudan mean time,
equated to Eastern Europe time, 2 hours ahead of Greenwich.
No contents entry (printed pp. 2-4) announces a time change
or adoption, and no passage presents +2:00 as newly adopted
in 1930.

INTERPRETATION, recorded plainly: this CONTRADICTS the
mop-up-107 premise that the 1930 issue would be a
pre-adoption control showing a different basis -- the 1930
issue already uses the same basis wording as the 1931 issue.
Standing caution UNCHANGED and now strengthened: an
almanac's table basis is not a legal-time statement, so this
reading does NOT prove civil time was +2:00 in 1930, does NOT
date any civil adoption, and does NOT discriminate between
the two candidate seed instants. It closes the '1930 Almanac
as pre-adoption control' route.

ENCODED: supplement addendum appended to the 1930 rows of
the 5 Sudan/South Sudan cities; no new registry source. No
new rows, no deletions, no value/certainty changes. Rows
stay estimated; instants unchanged for chain continuity.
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
    " Mop-up-124 supplement (2026-10-29): CORRECTION to the "
    "mop-up-124 addendum -- the 1930 page reading DID arrive "
    "after the mop-up-124 commit, so the reading is delivered, "
    "not pending. Live browser, read-only, harness-measured "
    "10:13-10:19 UTC 2026-10-29; no sign-in, download, enquiry, "
    "form, or payment. Durham IIIF Sudan almanac collection, "
    "1930 manifest t2mbz60cw68g (mop-up-124's location "
    "confirmed). VERDICT (paraphrased, short fragments only): "
    "the 1930 issue's basis is Sudan mean time (+2:00, Eastern "
    "Europe time), not Khartoum local mean time as a separate "
    "basis. January 1930 (printed p. 6, canvas t2thm50v2565) "
    "heads its tables 'Time = Sudan mean time'; the facing "
    "February page (printed p. 7) carries the same line. The "
    "Astronomical Calculations passage (printed p. 21, canvas "
    "t2tfb494j99j) gives Khartoum (15 deg 36 min N, 32 deg 32 "
    "min E) as the calculation point and states the time "
    "throughout is Sudan mean time, equated to Eastern Europe "
    "time, 2 hours ahead of Greenwich. No contents entry "
    "(printed pp. 2-4) announces a time change or adoption, "
    "and no passage presents +2:00 as newly adopted in 1930. "
    "INTERPRETATION: this CONTRADICTS the mop-up-107 premise "
    "that the 1930 issue would be a pre-adoption control "
    "showing a different basis -- the 1930 issue already uses "
    "the same basis wording as the 1931 issue. Standing "
    "caution UNCHANGED and now strengthened: an almanac's "
    "table basis is not a legal-time statement, so this "
    "reading does NOT prove civil time was +2:00 in 1930, "
    "does NOT date any civil adoption, and does NOT "
    "discriminate between the two candidate seed instants. "
    "It closes the '1930 Almanac as pre-adoption control' "
    "route. Rows stay estimated; instants unchanged for chain "
    "continuity. The seed instant stays undecided. Still open, "
    "in order: (1) FO 867/17 + /16 inspection (Kew / copy "
    "quotation -- both pieces re-verified not digitised in "
    "mop-up-122/supplement; inspection needs a copy order or "
    "visit, a decision for Daniel, not a remote leg); (2) "
    "African World 21 Feb 1931 p. 181 text (BL NEWS7930 "
    "Jan-Jun 1931 item barcode NP000386807, requestable "
    "signed-in from Boston Spa; issue-level presence inside "
    "the bound part NOT catalogue-proven, per mop-up-123 "
    "supplement); (3) 1931 Sudan Almanac remaining pages via "
    "the mop-up-107 manifest; (4) SAD.969/13/28-30 (low "
    "priority)."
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
        assert "Mop-up-124 addendum" in row["note"], key
        if "Mop-up-124 supplement" not in row["note"]:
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
