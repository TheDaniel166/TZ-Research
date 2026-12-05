#!/usr/bin/env python3
"""Mop-up-102 encoder (2026-10-26): Sudan 1931 standard-time notice
(bank item t9b-m4-sudan-1931; priority continuation of mop-up-95).

RESULT: gazette sweep CLOSED as a verified negative for Dec 1930-Mar 1931,
notice NOT located. No new rows, no deletions, no value changes,
no certainty changes. Three research passes (findings only, hidden_files/
mop102-A/B/C-findings.json) + 1 live-browser session (Durham IIIF scans)
converged on the same outcome:
- Pass A (CRL index): no CRL record for SGG No. 539, 540 or 541 surfaced
  via indexed search (catalogue needs interactive search); numbering
  re-pinned (542 = 15 Feb 1931; 543 = 15 Mar; 544 = 15 Apr; 546 = 15 May;
  549 = 15 Jul; 550 = 15 Aug); CRL OCR misreads digits (549 as 649), so
  a plain 'No. 541' text search is unreliable. No 429 encountered
  (direct fetches deliberately kept to one).
- Pass B (Sudan Memory / Durham / other collections): Sudan Memory's own
  NRO Newspapers page names The Sudan Government Gazette among its
  digitised newspapers 'dating from 1919' -- but the live-browser search
  (below) returns only 1914-1919 issues there, so 1931 is NOT at Sudan
  Memory. Durham holdings firmed up ('almost complete set 1899-1975';
  Summary Guide 1899-1955, catalogue entries in Discover).
- Pass C (contemporary corroboration): honest negative -- no press,
  almanac, railway-timetable or neighbouring-gazette source states a
  day, let alone a midnight reading; IANA's Sudan line carries no
  Sudan-specific source (bare '1931', circular as proof of the instant).
- Live browser (parent): Sudan Memory Gazette search = 36 items,
  Period 1914-1919 only; 'No. 539' and '1931' searches = No results
  found (1914 control search returned 26 items, so the empty 1931
  result is a real empty result, not a parsing failure). Durham
  1926-1938 tab then supplied the whole window as IIIF scans:
  No. 538 (15 Dec 1930, 18pp, contents p.370), No. 539 (17 Dec 1930,
  1pp one-item special: BIRTH OF PRINCESS FATHIA, read in full),
  No. 540 (15 Jan 1931, 15pp, contents p.15), No. 541 (17 Jan 1931,
  6pp Decorations/Robes of Honour, read in full), No. 542
  (15 Feb 1931, 20pp, contents p.41), No. 543 (15 Mar 1931, 31pp,
  contents p.72). NO standard-time / mean-time / Greenwich / clock
  item in any contents page or short-issue full read. Numbering
  correction vs the mop-up-95 premise: 539 is a December special,
  not a January issue; the January issues are 540 (regular) and 541
  (special). No separate Dec 1930 supplement is listed in Durham's
  tab (after No. 539 comes 'Sudan Gazette, Index 1930 - [1931]').

ENCODED: 1 new registry source (Durham Sudan Archive gazette guide +
IIIF scans, as holdings/negative evidence) + mop-up-102 addendum
appended to the 1930-12-31 rows of the 5 Sudan/South Sudan cities
(khartoum-sd, omdurman-sd, port-sudan-sd, wad-medani-sd, juba-ss).
The seed instants stay exactly as they were (estimated); the
midnight old-LMT (21:49:52Z Khartoum) vs midnight new-time
(22:00:00Z) choice is STILL undecided. Next, in order: (1) Durham
issue-by-issue sweep outside Dec 1930-Mar 1931 (Nov 1930 issue
No. 537 and Apr 1931 onward, for a retrospective or advance notice);
(2) a non-gazette administrative instrument (Railways / Posts &
Telegraphs order) as the vehicle; (3) Sudan Almanac 1932 /
Whitaker's 1931-32 / Times Digital Archive Jan 1931 press search
(pass-C leads); (4) LLMC via a subscribing library; TNA FO 867/43
contents enquiry (proven only for No. 546).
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
    " Mop-up-102 addendum (2026-10-26): Sudan Government Gazette "
    "Nos. 538-543 (15 Dec 1930-15 Mar 1931) checked via Durham Sudan "
    "Archive IIIF scans (live browser): No. 539 = 17 Dec 1930 one-item "
    "special (Princess Fathia birth, read in full); No. 540 = 15 Jan 1931; "
    "No. 541 = 17 Jan 1931 (6pp Decorations, read in full); No. 542 = "
    "15 Feb 1931; No. 543 = 15 Mar 1931 -- contents pages (538/540/542/"
    "543) and short-issue full reads (539/541) contain no standard-time "
    "/ mean-time / Greenwich / clock item, so the gazette sweep for the "
    "adoption notice in this window is a verified negative, not an "
    "absence of search. Sudan Memory's Gazette search returns only "
    "1914-1919 issues (36 items); no 1931 issue there. The seed instant "
    "(midnight old-LMT vs midnight new-time) stays undecided; next: "
    "Durham sweep outside Dec 1930-Mar 1931, or a non-gazette "
    "administrative instrument."
)

TARGET_CITIES = [
    "khartoum-sd",
    "omdurman-sd",
    "port-sudan-sd",
    "wad-medani-sd",
    "juba-ss",
]

NEW_SOURCE = {
    "id": "src_durham_sudan_gazette",
    "title": "Sudan Government Gazette, digitised issues 1926-1938 (Durham University Sudan Archive guide + IIIF scans)",
    "url": "https://libguides.durham.ac.uk/asc-sudan-archive/gazettes",
    "license": "Public-domain government gazette (1930-1931 issues); Durham IIIF scans -- facts only, no prose copied",
    "attribution": "Durham University, Sudan Archive (Palace Green Library)",
    "note": (
        "Mop-up-102, 2026-10-26, live-browser check firsthand: Durham's "
        "1926-1938 tab lists an almost complete Gazette set (1899-1975) "
        "with digitised ARK/IIIF links. Nos. 538-543 checked: No. 538 "
        "(15 Dec 1930, 18pp, contents p.370; IIIF t2mjm214p15b), No. 539 "
        "(17 Dec 1930, 1pp special, ARK t2m5h73pw05r), No. 540 (15 Jan "
        "1931, 15pp, contents p.15, ARK t2m3484zg93v), No. 541 (17 Jan "
        "1931, 6pp, ARK t2m8049g506m), No. 542 (15 Feb 1931, 20pp, "
        "contents p.41, ARK t1mj38606976), No. 543 (15 Mar 1931, 31pp, "
        "contents p.72, IIIF t1m2v23vt406). No time item in any of them. "
        "Sudan Memory Gazette search (same run) returns only 1914-1919 "
        "issues; no 1931 issue there."
    ),
}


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
    assert NEW_SOURCE["id"] not in reg, "source already present"
    reg[NEW_SOURCE["id"]] = NEW_SOURCE

    updated = []
    for cid in TARGET_CITIES:
        entry = cities[cid]
        for o in entry["overrides"]:
            if o["at_utc"].startswith("1930-12-31") and "Mop-up-102" not in o["note"]:
                o["note"] = o["note"] + ADDENDUM
                updated.append((cid, o["at_utc"]))
    assert len(updated) == 5, updated

    # Safety: counts must not move (notes only).
    real_after = sum(1 for v in cities.values() if isinstance(v, dict))
    overrides_after = sum(
        len(v.get("overrides", []))
        for v in cities.values()
        if isinstance(v, dict)
    )
    assert real_after == real_before, (real_before, real_after)
    assert overrides_after == overrides_before, (overrides_before, overrides_after)
    # Edited cities' override lists must stay strictly increasing.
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
