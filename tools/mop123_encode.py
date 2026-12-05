#!/usr/bin/env python3
"""Mop-up-123 encoder (t9b-m4-sudan-1931): BL NEWS7930
re-verification leg dispatched but UNDELIVERED at commit time
(window closed with no page log -- the mop-up-109/112/122
failure mode), so NO new BL catalogue claim is recorded.
Text-route corroboration only: WorldCat firsthand (title,
1902-1946, African Publishers Ltd., London); catalogue.bl.uk
confirmed as the BL's current catalogue; NEWS7930 string not
search-indexed (consistent with mop-up-113); Gale NCCO
1905-1913 only re-confirmed. The p. 181 'SUDAN ALMANAC, 1931'
review stays UNSIGHTED. The mop-up-111 BL record
(ALMA 990139038790109251, shelfmark NEWS7930, Boston Spa,
1931 Jan-Jun + Jul-Dec items 'Item on shelf') stands
unre-verified by this run, NOT refuted; any late browser log
belongs in a mop-up-123 supplement.

ENCODED: mop-up-123 addendum appended to the 1930 rows of the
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
    " Mop-up-123 addendum (2026-10-29): BL NEWS7930 "
    "re-verification leg DISPATCHED but UNDELIVERED at commit "
    "time -- the live-browser catalogue task reached the BL "
    "journal search for the title and then a main-catalogue "
    "search for 'any,contains,NEWS7930', but the window closed "
    "with no page log delivered (the mop-up-109/112/122 failure "
    "mode), so NO new BL catalogue claim is recorded from this "
    "run and any late log belongs in a mop-up-123 supplement. "
    "The mop-up-111 BL record (ALMA 990139038790109251, "
    "shelfmark NEWS7930, Boston Spa, 1931 items Jan-Jun and "
    "Jul-Dec 'Item on shelf') stands unre-verified by this run, "
    "NOT refuted. Text-route corroboration this run (firsthand, "
    "no paywall/bot-check bypass): WorldCat title page "
    "(search.worldcat.org/title/1119842122) confirms 'African "
    "world and Cape-Cairo Express', Journal 1902-1946, African "
    "Publishers Ltd., London, with no holdings list surfaced; "
    "catalogue.bl.uk confirmed as the BL's current catalogue "
    "landing page; exact-string searches return no BL record "
    "for NEWS7930 (consistent with mop-up-113 -- the string is "
    "a shelfmark inside the record, not a web-searchable "
    "identifier); Gale NCCO coverage re-confirmed 1905-1913 "
    "only, so the 1931 issue is not in the open Gale run. The "
    "p. 181 'SUDAN ALMANAC, 1931' review stays UNSIGHTED "
    "(Reading Rooms / subscription only). Rows stay estimated; "
    "instants unchanged for chain continuity. Still open, in "
    "order: (1) FO 867/17 + /16 inspection (Kew / copy "
    "quotation -- both pieces re-verified not digitised in "
    "mop-up-122/supplement; inspection needs a copy order or "
    "visit, a decision for Daniel, not a remote leg); "
    "(2) African World 21 Feb 1931 p. 181 text (BL NEWS7930 "
    "Jan-Jun 1931 item / ProQuest Reading-Rooms copy); "
    "(3) 1931 Sudan Almanac remaining pages via the mop-up-107 "
    "manifest (carried forward); (4) SAD.969/13/28-30 (low "
    "priority). The seed instant stays undecided."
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
        assert "Mop-up-122 supplement" in row["note"], key
        if "Mop-up-123 addendum" not in row["note"]:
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
