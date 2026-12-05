#!/usr/bin/env python3
"""Mop-up-125 encoder (t10c-13, Kosrae 1999 exact date).

Text research + one live-browser Wayback leg (read-only,
harness-measured 13:15-13:18 UTC 2026-10-29; no sign-in,
payment, download, or bot-check bypass).

RESULT: the Wayback leg does NOT narrow the bracket. No
Wayback snapshot of fsmgov.org/info/clocks.html dated
before 1999-01-26 exists (CDX exact-URL and www-variant
queries empty through 1999-01-26; wildcard-host query
timed out with a 504, so the negative rests on those two
queries). Earliest snapshot actually opened and read:
1999-02-02, 10:23:10 UTC, wording 'Pohnpei/Kosrae
(GMT +11)'; second snapshot 1999-02-22, same wording.
Both postdate the 1999-01-26 terminus ante quem, so the
bracket stays (Dec 1997, 1999-01-26]; the seed's
1999-01-01 instant stays Eggert's admitted assumption
(tz-list 1999-11-04) and the row stays probable.

FLAGGED DISCREPANCY (not resolved, does not touch the
Kosrae reading): the same Feb 1999 snapshots describe
Chuuk/Yap as GMT+12, contradicting Eggert's 1999-10-29
summary of the Jan 26 page (Truk/Yap +10). Either the
page changed between Jan 26 and Feb 2 or one reading is
off; the Jan 26 page's Chuuk/Yap line should not be cited
from this run.

Text-leg negatives: the preserved FSM Information
Service 1999 selection (fsmgov.org archive + FSM UN
Mission 1999 category, read firsthand) is only 10 items
and contains no time/clock item -- a weak negative only,
since it is a selection, not the full 1999 run. No open
copy of a Kosrae State executive order or 6th-Legislature
time act was located.

ENCODED: addendum appended to the tofol-fm 1999 row note
only. No new rows, no deletions, no value/certainty
changes, no new registry source. Remaining remote routes
for t10c-13 are exhausted; what is left is archival
(NARA TTPI microfilm is the t10c-12 mechanism lead, not
a 1999-date route) or a Kosrae State records request --
a decision for Daniel, not a remote leg.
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

ADDENDUM = (
    " [Mop-up-125, 2026-10-29] 1999 exact date STILL OPEN "
    "(t10c-13) but the Wayback route is now exhausted. Live "
    "browser, read-only, harness-measured 13:15-13:18 UTC "
    "2026-10-29; no sign-in, payment, download, or bot-check "
    "bypass. No Wayback snapshot of fsmgov.org/info/"
    "clocks.html dated before 1999-01-26 exists (CDX "
    "exact-URL and www-variant queries empty through "
    "1999-01-26; wildcard-host query timed out with a 504, "
    "so the negative rests on those two queries). Earliest "
    "snapshot actually opened and read: 1999-02-02, "
    "10:23:10 UTC, wording 'Pohnpei/Kosrae (GMT +11)'; "
    "second snapshot 1999-02-22, same wording. Both "
    "postdate the 1999-01-26 terminus ante quem, so the "
    "bracket stays (Dec 1997, 1999-01-26]; the seed's "
    "1999-01-01 instant stays Eggert's admitted assumption "
    "and the row stays probable. FLAGGED DISCREPANCY (not "
    "resolved): the same Feb 1999 snapshots describe "
    "Chuuk/Yap as GMT+12, contradicting Eggert's 1999-10-29 "
    "summary of the Jan 26 page (Truk/Yap +10); the Jan 26 "
    "page's Chuuk/Yap line should not be cited from this "
    "run. Text-leg negative: the preserved FSM Information "
    "Service 1999 selection (10 items) contains no time/"
    "clock item -- weak negative only, since it is a "
    "selection, not the full 1999 run. Remaining routes "
    "are archival or a Kosrae State records request, a "
    "decision for Daniel, not a remote leg. Findings: "
    "hidden_files/mop125-text-findings.json."
)


def main():
    cities = json.load(open(CITIES))
    before = len(cities) - 1  # '_note' key is not a city
    row = next(r for r in cities["tofol-fm"]["overrides"]
               if r["at_utc"] == "1998-12-31T12:00:00Z")
    before_vals = (row["at_utc"], row["offset_before_s"],
                   row["offset_after_s"], row["certainty"])
    assert "Mop-up-78" in row["note"], "tofol 1999 row note changed unexpectedly"
    if "Mop-up-125" not in row["note"]:
        row["note"] += ADDENDUM
    after_vals = (row["at_utc"], row["offset_before_s"],
                  row["offset_after_s"], row["certainty"])
    assert before_vals == after_vals, (before_vals, after_vals)
    json.dump(cities, open(CITIES, "w"), indent=2, ensure_ascii=False)
    after = len(json.load(open(CITIES))) - 1
    assert before == after, (before, after)

    reg = json.load(open(REGISTRY))
    reg_before = len(reg)
    regenerate_attributions(DB)
    assert len(json.load(open(REGISTRY))) == reg_before
    print(f"cities before={before} after={after} rows_updated=['tofol-fm'] "
          f"registry unchanged at {reg_before}")


if __name__ == "__main__":
    main()
