#!/usr/bin/env python3
"""Mop-up-103 encoder (2026-10-26): Sudan 1931 standard-time notice
(bank item t9b-m4-sudan-1931; priority continuation of mop-up-102).

RESULT: gazette sweep COMPLETE for Nov 1930-Dec 1931 at contents level,
notice NOT located. No new rows, no deletions, no value changes,
no certainty changes. Three research passes (findings only, hidden_files/
mop103-A/B/C-findings.json) + 1 live-browser session (Durham IIIF scans)
converged on the same outcome:
- Pass A (Durham sweep outside Dec 1930-Mar 1931): text-only pass could
  NOT read out-of-window contents pages (Durham IIIF not search-indexed;
  neighbouring ARK fetches timed out, not retried; CRL catalogue UI not
  drivable by text fetch). New anchor: No. 536 = 15 Oct 1930 (CRL record
  556328). Unidentified numbers bounded: 537, 545, 547, 548, 551-555
  (no interpolation -- supplement pattern forbids it). Pagination
  locator: 537 contents between printed pp. 288 and 370 of the 1930
  volume. Subject searches negative at index scope only.
- Pass B (non-gazette instrument): nothing found or read. Prime unread
  leads: Durham Hill papers SAD.983/9/1 (Sudan Government Railways
  general rule book, 1 May 1931, Atbara) and Cameron timetable material
  (span 1920-1941 = Cameron's service, not a volume). BORHT lists no
  1930-31 working timetable. No P&T order, Civil Secretary circular,
  Governor-General order, Survey notice, or municipality notice located
  (catalogue-level unsearched, not disproven).
- Pass C (almanac/press/holdings): Sudan Almanac 1931/32 editions
  unproven to exist (Durham lists 1928, 1930, 1937-39... but no 1931/32;
  no WorldCat record surfaced). Whitaker's 1931 (= vol. 63) / 1932
  (= vol. 64) are exactly the missing HathiTrust years (holdings to
  1930 only; Internet Archive to 1923). No Jan 1931 press read (Sudan
  Herald scattered specimens only; Times Digital Archive needs a
  library session; Sudan Memory 'Sudan Times 1914-1956' coverage
  unverified -- new free-press lead). TNA FO 867/43 NOT established as
  a gazette volume: FO 867 is an administration series (Darfur-Wadi
  boundary minutes/correspondence 1931-54 per TNA guide); the only link
  is a Johnson footnote parenthetical that may cite a boundary file,
  not a gazette volume. LLMC: no public Sudan Gazette record found
  (catalogue behind subscription; Yale guide says 'not available
  online').
- Live browser (parent, Durham libguide 1926-1938 tab, IIIF scans):
  Nos. 537 + 544-554 contents-checked, NO time item in any of them.
  No. 537 = 15 Nov 1930 (15pp, IIIF t1mvx021f134, contents scan 15,
  Railways notices checked); 544 = 15 Apr 1931 (25pp, t2mzk51vg818);
  545 = 27 Apr 1931 (6pp, t2m5q47rn769, effectively full read);
  546 = 15 May 1931 (25pp, t1mzw12z5350, P&T + Railways notices
  checked; CONTENTS tail cut off in view); 547 = 15 Jun 1931 (20pp,
  t2mpz50gw12g); 548 = 18 Jun 1931 (1pp, t2mj098zb14h, read in full);
  549 = 15 Jul 1931 (28pp, t2msn009x79z); 550 = 15 Aug 1931 (14pp,
  t2m9306sz32v); 551 = 15 Sep 1931 (12pp, t2m2r36tx55k); 552 = 15 Oct
  1931 (25pp, t2mg445cd177); 553 = 15 Nov 1931 (19pp, t1mbz60cw29d,
  top lines partly blurred); 554 = 15 Dec 1931 (23pp, t1m3x816m64j).
  Date corrections: 544 is April (not May), 549 is 15 Jul (not 16 Jul),
  537 verified 15 Nov 1930 (was inference only). METHOD LIMIT: for
  547-554 the check was CONTENTS-page level -- grouped Railways/P&T
  notices were noted but not individually opened, so a time change
  hidden inside a grouped notice is not ruled out; the 1931 Index
  ([1932]) was not checked. Railway catalogue check: Hill SAD.983/9/1
  confirmed exactly; Cameron timetable items are SAD.589/1/1-36 (1939),
  SAD.589/2/1 (1940), SAD.589/2/2-3 (1941), SAD.589/2/4-10 (pre-1942).

ENCODED: mop-up-103 addendum appended to the 1930-12-31 rows of the 5
Sudan/South Sudan cities (khartoum-sd, omdurman-sd, port-sudan-sd,
wad-medani-sd, juba-ss) + extension to the existing
src_durham_sudan_gazette registry note (no new source). The seed
instants stay exactly as they were (estimated); the midnight old-LMT
(21:49:52Z Khartoum) vs midnight new-time (22:00:00Z) choice is STILL
undecided. Next, in order: (1) individually open grouped Railways/P&T
notices in Nos. 547-554 (+ 546 tail, 553 blurred top); (2) 1931 Index
([1932]); (3) Hill rule book SAD.983/9/1; (4) Whitaker's vols. 63-64
via HathiTrust search-only; (5) Sudan Almanac 1931/32 existence
check; (6) Sudan Times coverage verification + Jan 1931 search;
(7) TNA FO 867/43 exact Discovery search; (8) LLMC title-list browse.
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
    " Mop-up-103 addendum (2026-10-26): Gazette sweep now complete for "
    "Nov 1930-Dec 1931 at contents level -- with mop-up-102's Nos. "
    "538-543, every issue No. 537 (15 Nov 1930) through No. 554 (15 Dec "
    "1931) has had its CONTENTS page checked via Durham Sudan Archive "
    "IIIF scans (live browser; short issues 545/548 read in full) and "
    "NO standard-time / mean-time / Greenwich / clock item appears in "
    "any of them, so the adoption notice is not in the Gazette in that "
    "window at contents level. Date corrections: No. 544 = 15 Apr 1931, "
    "No. 549 = 15 Jul 1931, No. 537 verified 15 Nov 1930. METHOD LIMIT: "
    "for Nos. 547-554 the check was CONTENTS-page level -- grouped "
    "Railways/P&T notices were noted but not individually opened, so a "
    "time change hidden inside a grouped notice is not ruled out; the "
    "1931 Index ([1932]) was not checked; the 546 CONTENTS tail was "
    "cut off in view and 553's top lines are partly blurred. Non-gazette "
    "routes still open (Hill Railways rule book SAD.983/9/1, "
    "catalogue-confirmed; Whitaker's 1931/32 = missing HathiTrust vols. "
    "63-64; Sudan Almanac 1931/32 existence unproven; TNA FO 867/43 not "
    "established as a gazette volume). The seed instant (midnight "
    "old-LMT vs midnight new-time) stays undecided."
)

REGISTRY_ADDENDUM = (
    " Mop-up-103 (2026-10-26, live browser): Nos. 537 + 544-554 "
    "contents-checked -- 537 = 15 Nov 1930 (15pp, IIIF t1mvx021f134); "
    "544 = 15 Apr 1931 (25pp, t2mzk51vg818); 545 = 27 Apr 1931 (6pp, "
    "t2m5q47rn769); 546 = 15 May 1931 (25pp, t1mzw12z5350); 547 = 15 Jun "
    "1931 (20pp, t2mpz50gw12g); 548 = 18 Jun 1931 (1pp, t2mj098zb14h); "
    "549 = 15 Jul 1931 (28pp, t2msn009x79z); 550 = 15 Aug 1931 (14pp, "
    "t2m9306sz32v); 551 = 15 Sep 1931 (12pp, t2m2r36tx55k); 552 = 15 Oct "
    "1931 (25pp, t2mg445cd177); 553 = 15 Nov 1931 (19pp, t1mbz60cw29d); "
    "554 = 15 Dec 1931 (23pp, t1m3x816m64j). No time item in any "
    "contents page (method limit: grouped Railways/P&T notices in "
    "547-554 not individually opened; 1931 Index unchecked)."
)

TARGET_CITIES = [
    "khartoum-sd",
    "omdurman-sd",
    "port-sudan-sd",
    "wad-medani-sd",
    "juba-ss",
]


def main():
    with open(CITIES, encoding="utf-8") as f:
        cities = json.load(f)
    real_before = sum(1 for v in cities.values() if isinstance(v, dict))
    overrides_before = sum(
        len(v.get("overrides", []))
        for v in cities.values()
        if isinstance(v, dict)
    )

    with open(REGISTRY, encoding="utf-8") as f:
        reg = json.load(f)
    reg_before = len(reg)
    src = reg["src_durham_sudan_gazette"]
    assert "Mop-up-103" not in src["note"], "already encoded"
    src["note"] = src["note"] + REGISTRY_ADDENDUM

    updated = []
    for cid in TARGET_CITIES:
        entry = cities[cid]
        for o in entry["overrides"]:
            if o["at_utc"].startswith("1930-12-31") and "Mop-up-103" not in o["note"]:
                o["note"] = o["note"] + ADDENDUM
                updated.append((cid, o["at_utc"]))
    assert len(updated) == 5, updated

    real_after = sum(1 for v in cities.values() if isinstance(v, dict))
    overrides_after = sum(
        len(v.get("overrides", []))
        for v in cities.values()
        if isinstance(v, dict)
    )
    assert real_after == real_before, (real_before, real_after)
    assert overrides_after == overrides_before, (overrides_before, overrides_after)
    for cid, _ in updated:
        ats = [o["at_utc"] for o in cities[cid]["overrides"]]
        assert ats == sorted(ats), cid

    with open(CITIES, "w", encoding="utf-8") as f:
        json.dump(cities, f, indent=2, ensure_ascii=False)
    with open(REGISTRY, "w", encoding="utf-8") as f:
        json.dump(reg, f, indent=2, ensure_ascii=False)
    regenerate_attributions(DB)
    print("cities (real):", real_before, "->", real_after)
    print("overrides:", overrides_before, "->", overrides_after)
    print("registry:", reg_before, "->", len(reg))
    print("notes updated:", updated)


if __name__ == "__main__":
    main()
