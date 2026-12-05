#!/usr/bin/env python3
"""Mop-up-129 encoder (m29-netherlands-delpher retry, text leg).

Firsthand work 2026-10-30:
- Van Gent UU DST table re-read (fresh crawl): 1932 22 May 2h-2 Oct 3h
  (Stb. 1932/83); 1934 15 May 2h-7 Oct 3h (Stb. 1934/81); 1937 22 May
  2h-3 Oct 3h (Stb. 1937/383); 1938 15 May 2h-2 Oct 3h (Stb. 1938/380).
  Secondary compilation: corroboration only, NOT ingested as data.
- Van Gent 1937-circular page re-read: 17 Mar 1937 rondschrijven,
  5E meridian from 1 Jul 1937 (Stb. 1937/82, bijvoegsel). Secondary
  corroboration only; the circular scan itself is still unlocated.
- Zone-layer cross-check (db/data/zones.json, Europe/Amsterdam):
  mop63-A's seed_spring_utc/seed_fall_utc fields are systematically
  exactly 24h earlier than the zone layer for 1917-1939 (1916 matches
  exactly, midnight convention). This is a mop63-A FINDINGS-FILE
  artifact, NOT a seed error: the zone layer is zic-consistent with
  the KB dates + statutory 2h/3h hours (e.g. 22 May 02:00 local at
  +0:19:32 = 22 May 01:40:28Z, exactly the zone row). Mop63-B's
  'all 48 exact' verdict stands at the date/hour level. Future runs
  must not treat mop63-A's seed_*_utc fields as zone-layer values.
- Delpher live-browser leg (browser-task:b9db3d4e-d573-5160-b56d-
  9775bca5a977) dispatched for verbatim scans of 1932/83, 1934/81,
  1938/380, 1937/82 bijvoegsel; UNDELIVERED at commit time. Its
  result belongs in a mop-up-129 supplement (mop-up-122/123/124
  precedent). Nothing about the Delpher leg is claimed here.

ENCODED: addendum appended to the src_mop63_nl_kb_annual_1918_1939
registry note only. No city rows, no deletions, no value/certainty/
instant changes, no new registry source, no new city entries
(national, territory-wide instruments; small-town sweep negative).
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
    " [Mop-up-129, 2026-10-30] CORRECTION TO THE MOP63-A FINDINGS "
    "FILE (not to this registry entry's verdict): mop63-A's "
    "seed_spring_utc/seed_fall_utc fields are systematically exactly "
    "24h earlier than the Europe/Amsterdam zone layer for 1917-1939 "
    "(1916 matches exactly, midnight convention) -- e.g. 1932 A "
    "1932-05-21T01:40:28Z vs zone 1932-05-22T01:40:28Z; 1938 A "
    "1938-05-14T01:40:00Z vs zone 1938-05-15T01:40:00Z. That is a "
    "mop63-A computation artifact, NOT a seed error: the zone layer "
    "is zic-consistent with the KB dates + statutory 2h/3h hours "
    "(Wet 1918/165 Art. 2), and mop63-B's 'all 48 exact' verdict "
    "stands at the date/hour level B actually read. Future runs "
    "must not treat mop63-A's seed_*_utc fields as zone-layer "
    "values. Van Gent table + 1937-circular page re-read firsthand "
    "2026-10-30 (secondary corroboration only; dates agree with the "
    "seed in every case). DELPHER LEG PENDING: live-browser Delpher "
    "retry for the four unlocated scans (1932/83, 1934/81, 1938/380, "
    "1937/82 bijvoegsel) was dispatched but UNDELIVERED at commit; "
    "its result belongs in a mop-up-129 supplement. The four items "
    "stay honest negatives until that leg (or a later run) reads "
    "them. Findings: hidden_files/mop129-text-findings.json."
)


def main():
    cities = json.load(open(CITIES))
    before = len(cities) - 1  # '_note' key is not a city
    assert before == 808, before

    reg = json.load(open(REGISTRY))
    reg_before = len(reg)
    assert reg_before == 1532, reg_before
    entry = reg["src_mop63_nl_kb_annual_1918_1939"]
    if "Mop-up-129" not in entry["note"]:
        entry["note"] += ADDENDUM
    json.dump(reg, open(REGISTRY, "w"), indent=2, ensure_ascii=False)

    regenerate_attributions(DB)

    after = len(json.load(open(CITIES))) - 1
    assert before == after, (before, after)
    assert len(json.load(open(REGISTRY))) == reg_before
    print(f"cities before={before} after={after} "
          f"registry unchanged at {reg_before} "
          f"note_updated=['src_mop63_nl_kb_annual_1918_1939']")


if __name__ == "__main__":
    main()
