#!/usr/bin/env python3
"""Mop-up-122 encoder (2026-10-29 EDT): Sudan 1931, decisive-items
re-check -- FO 867/16 + /17 digitisation status, African World
21 Feb 1931 p. 181 open-copy hunt.

FO 867/17 leg (live browser, read-only, harness-measured
04:15-04:16 UTC 2026-10-29; no sign-in, download, form, enquiry,
or payment; text-fetch had returned HTTP 403, so the live-browser
recovery route was used): beta catalogue page C1368468 shows
FO 867/17, PIECE level, covering date 1931, series
Anglo-Egyptian Sudan, held at The National Archives, Kew;
title/description fields read 'Description available at other
catalogue level'; legal status Public Record(s), closure Open
Document, Open Description. View options do NOT say digitised
or viewable/downloadable online: 'available to see in person
or you can order a copy online.' Status UNCHANGED from
mop-up-107/110/113/115: not digitised, Kew reading room or
copy order only. Nothing requested or paid.

FO 867/16 leg: DISPATCHED but UNDELIVERED at commit time (the
browser window closed without a page log; same failure mode as
mop-up-109/mop-up-112). No FO 867/16 claim from this task is
recorded; if a log arrives later it belongs in a mop-up-122
supplement. See mop122-text-findings.json.

African World leg (text web searches only; no paywall/bot-check
bypass; no pirate copies opened): NO new open copy of the
21 Feb 1931 review (Vol. 114 (1476), p. 181) found. Re-confirmed:
Gale NCCO coverage for the title is 1905-1913 only; World
Newspaper Archive African Newspapers covers 1800-1922 and its
title list does not include this London-published weekly;
British Newspaper Archive searches surfaced African Telegraph
and Gold Coast Mirror and African Times, not African World;
ProQuest Colonial Legacies public page describes 25+ serials
but exposes no title-level coverage list confirming African
World or its years in the snippets retrieved -- the mop-up-111
ProQuest availability record stands, still Reading-Rooms/
subscription only. The BL physical run (NEWS7930, 1902-1946)
remains the only full run located; the Jan-Jun 1931 BL item
stays unverified as a separate catalogue item. The p. 181
review text stays UNSIGHTED; no time content claimed from it.

ENCODED: addendum appended to the 1930 rows of the 5 Sudan/
South Sudan cities; NO new registry source (both legs re-verify
records already registered). No new rows, no deletions, no
value/certainty changes. Rows stay estimated; instants
unchanged for chain continuity. Seed instant still undecided.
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
    " Mop-up-122 addendum (2026-10-29 EDT): DECISIVE-ITEMS "
    "RE-CHECK, BOTH NEGATIVE, NOTHING NEW OPENED. (1) TNA FO "
    "867/17 re-verified via the beta catalogue (live browser, "
    "read-only, harness-measured 04:15-04:16 UTC 2026-10-29; "
    "text-fetch had returned HTTP 403): record C1368468, PIECE "
    "level, covering date 1931, Anglo-Egyptian Sudan, held at "
    "Kew; view options say 'available to see in person or you "
    "can order a copy online' -- NOT digitised, NOT viewable/"
    "downloadable online; status unchanged from mop-up-107/"
    "110/113/115, nothing requested or paid. (2) FO 867/16 "
    "beta re-check DISPATCHED but UNDELIVERED at commit time "
    "(window closed without a page log; mop-up-109/112 failure "
    "mode): no FO 867/16 claim from this task is recorded, and "
    "any later log belongs in a mop-up-122 supplement; FO 867/16 "
    "status stands on the mop-up-110/115 record, NOT re-verified "
    "this run. (3) African World 21 Feb 1931 "
    "p. 181 open-copy hunt (text searches only): no new open "
    "copy found; Gale NCCO coverage for the title re-confirmed "
    "as 1905-1913 only; World Newspaper Archive African "
    "Newspapers (1800-1922) title list does not include this "
    "London weekly; British Newspaper Archive searches surfaced "
    "other titles, not African World; ProQuest Colonial Legacies "
    "public page exposes no title-level coverage confirming "
    "African World years, so the mop-up-111 Reading-Rooms/"
    "subscription-only record stands. BL physical run NEWS7930 "
    "(1902-1946) remains the only full run located; the Jan-Jun "
    "1931 BL item stays unverified as a separate catalogue "
    "item. The p. 181 review text stays UNSIGHTED; no time "
    "content claimed from it. Seed instant (midnight old-LMT "
    "vs midnight new-time) stays undecided for lack of any "
    "day/hour source. Rows stay estimated; instants unchanged "
    "for chain continuity. Still open, in order: (1) FO 867/17 "
    "+ /16 inspection (Kew / copy quotation); (2) African "
    "World 21 Feb 1931 p. 181 text; (3) 1931 Sudan Almanac "
    "remaining pages via the mop-up-107 manifest; (4) "
    "SAD.969/13/28-30 (low priority)."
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
        if "Mop-up-122 addendum" not in row["note"]:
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
    # No new sources this run; regenerate attributions unchanged.
    regenerate_attributions(DB)
    assert len(json.load(open(REGISTRY))) == reg_before
    print(f"cities before={before} after={after} rows_updated={updated} "
          f"registry unchanged at {reg_before}")


if __name__ == "__main__":
    main()
