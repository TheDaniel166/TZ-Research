#!/usr/bin/env python3
"""Mop-up-109 supplement encoder (2026-10-27): late browser delivery.

CORRECTION to mop-up-109: the 1929/1928 Sudan Almanac page wording
WAS read after all -- the browser result arrived after mop-up-109
was committed, when the window had appeared closed. This supplement
replaces the 'page wording NOT read / control question open' status
with the delivered readings. No values change; notes only.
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
    " Mop-up-109 supplement (2026-10-27, late browser delivery): "
    "CORRECTION to the mop-up-109 addendum -- the 1929/1928 page "
    "wording WAS read after all; the browser result arrived after "
    "mop-up-109 was committed. PRE-ADOPTION CONTROL NOW ANSWERED: "
    "the 1929 issue (manifest t2mn870zr23n) January page p.6 heads "
    "'Time = Sudan mean time', and its p.20 'NOTES. LATITUDE AND "
    "LONGITUDE.' states the time in all cases is Sudan mean time, "
    "i.e. 'Eastern Europe' time, 2 hours fast of Greenwich, "
    "calculated for Khartoum 15 deg 36'N, 32 deg 32'E; the 1928 "
    "issue (manifest t1mf4752h215) January page p.6 heads "
    "'Time=Sudan mean time' (no spaces in print) with the "
    "identical p.20 statement. The 1929 volume also carries a "
    "January 1930 page (p.18) headed the same. CONCLUSION: the "
    "Almanac's time basis already stood at Sudan mean time (+2) "
    "in January 1928 and January 1929, so it CANNOT date a civil "
    "adoption to 1930/31 -- it is either a standing calculation "
    "convention or evidence that civil time already matched it "
    "years earlier; either way it does not discriminate the seed "
    "instant. Pagination note: in 1928/1929 the full statement "
    "sits on p.20 (not p.21 as in 1930/1931), and no separately "
    "headed 'Astronomical Calculations' page was found on pp.20-21 "
    "(title pages attribute the calculations to the Survey of "
    "Egypt Computation Office). The seed instant remains undecided "
    "for lack of any day/hour source; row stays estimated; instant "
    "unchanged for chain continuity."
)

REG_NOTES = {
    "src_mop109_durham_iiif_almanac1929": (
        " Mop-up-109 supplement (2026-10-27, late browser delivery): "
        "CORRECTION -- the page wording WAS read: January page p.6 "
        "heads 'Time = Sudan mean time'; p.20 'NOTES. LATITUDE AND "
        "LONGITUDE.' states the time in all cases is Sudan mean "
        "time, i.e. 'Eastern Europe' time, 2 hours fast of "
        "Greenwich, calculated for Khartoum 15 deg 36'N, 32 deg "
        "32'E. The volume also carries a January 1930 page (p.18) "
        "headed the same. The pre-adoption control question is now "
        "answered: the Almanac basis already stood at +2 in January "
        "1929, so it cannot date a civil adoption to 1930/31."
    ),
    "src_mop109_durham_iiif_almanac1928": (
        " Mop-up-109 supplement (2026-10-27, late browser delivery): "
        "CORRECTION -- the page wording WAS read: January page p.6 "
        "heads 'Time=Sudan mean time' (no spaces in print); p.20 "
        "'NOTES. LATITUDE AND LONGITUDE.' carries the identical "
        "statement to 1929 (Sudan mean time, i.e. 'Eastern Europe' "
        "time, 2 hours fast of Greenwich, Khartoum 15 deg 36'N, 32 "
        "deg 32'E). The pre-adoption control question is now "
        "answered: the Almanac basis already stood at +2 in January "
        "1928, so it cannot date a civil adoption to 1930/31."
    ),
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
        assert "Mop-up-109" in row["note"], key
        if "Mop-up-109 supplement" not in row["note"]:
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
    for k, note in REG_NOTES.items():
        entry = reg[k]
        if "Mop-up-109 supplement" not in entry["note"]:
            entry["note"] += note
    json.dump(reg, open(REGISTRY, "w"), indent=2, ensure_ascii=False)
    assert len(reg) == reg_before
    regenerate_attributions(DB)
    print(f"cities before={before} after={after} rows_updated={updated} "
          f"registry {reg_before}->{len(reg)}")


if __name__ == "__main__":
    main()
