#!/usr/bin/env python3
"""Mop-up-112 supplement encoder (2026-10-27): late browser delivery
for mop-up-112 (same pattern as the mop-up-109 supplement).

The mop-up-112 browser task's page log arrived AFTER the mop-up-112
commit: a read-only Durham IIIF Mirador re-read of the 1931 Sudan
Almanac pp. 60-130 + map + both covers (manifest t1m9593tv50j,
69 canvases; runtime-measured task window 22:14-22:40 UTC).
VERDICT: NEGATIVE -- nothing in pp. 60-130 states or implies an
adoption date/day/hour for Sudan mean time (+2:00), changes the
time basis, or gives a standard-time/Greenwich statement. The
pp. 62-69 mail material is weekday/frequency/duration only (no
self-contained clock-time mail timetable; the p. 62 cross-reference
points to that list itself); the only other timetable mentions are
p. 118 publication titles, nothing reproduced. Isolated clock
hours appear only as health/animal-care limits with no time basis
named; the back cover's time scale is a miles-per-hour map
diagram, not a clock table.

ENCODED: supplement addendum appended to the 1930-12-31 rows of
the 5 Sudan/South Sudan cities + a supplement note on the Durham
IIIF 1931 Almanac manifest registry entry. No new rows, no
deletions, no value/certainty changes, no new sources. The
mop-up-111 coverage caveat is now CLOSED for pp. 60-130: with
mop-up-107 and mop-up-111, the issue's content pages are
findings-verified as swept (front matter already described).
Still open, in order: (1) FO 867/17 + /16 inspection; (2)
African World p. 181 (BL NEWS7930); (3) SGG No. 541 itself;
(4) SAD.969/13/28-30 (low priority). The pp. 60-130 re-read item
drops off the open list.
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
    " Mop-up-112 supplement (2026-10-27): LATE BROWSER "
    "DELIVERY for mop-up-112 (correcting its 'result "
    "undelivered' record; same pattern as the mop-up-109 "
    "supplement): the read-only Durham IIIF Mirador "
    "re-read of the 1931 Sudan Almanac pp. 60-130 + map + "
    "both covers (manifest t1m9593tv50j, 69 canvases) DID "
    "arrive after the mop-up-112 commit. SPREAD-BY-SPREAD "
    "LOG (condensed; full log in hidden_files/"
    "mop112-supplement.json): pp. 60-61 offices list; "
    "pp. 62-63 mail services by weekday/frequency/duration "
    "and postage rates begin; pp. 64-67 postage and "
    "telegraph rates; pp. 68-77 telegraphic addresses and "
    "telephone rates begin; pp. 78-79 telephone half-rate "
    "at certain (unstated) hours + measures begin; pp. "
    "80-89 measures, conversion and money tables, revenue "
    "table begins; pp. 90-93 defence force organisation, "
    "ranks, rations begin; pp. 94-97 forage rations, "
    "miscellaneous information (watch-as-compass rule), "
    "customs duties begin; pp. 98-105 duties schedules; "
    "pp. 106-109 crops and Port Sudan (frequencies and "
    "all-hours wording only); pp. 110-117 veterinary "
    "first aid (intervals only; horse-watering clock "
    "limits with no time basis named); pp. 118-119 "
    "publications list (railway/steamer timetable titles "
    "for sale only, nothing reproduced) + health notes "
    "begin; pp. 120-127 disease/health/surgical notes "
    "(tsetse clock-hour precaution with no time basis "
    "named; elapsed-time-since-death intervals); pp. "
    "128-130 transliteration, aviation supplies, landing "
    "grounds, motorists' supplies; map (no time "
    "statement); back cover (miles-per-hour map time "
    "scale, not a clock table); front cover (imprint "
    "only). VERDICT: NOTHING in pp. 60-130 states or "
    "implies an adoption date, day, or hour for Sudan "
    "mean time (+2:00), changes the time basis, or gives "
    "a standard-time/Greenwich statement; the p. 62 "
    "mail-time-table cross-reference points to the "
    "weekday/frequency list itself, and no separate "
    "clock-time mail timetable appears anywhere in pp. "
    "60-130. The adoption therefore cannot be dated or "
    "timed from pp. 60-130 alone. COVERAGE CAVEAT CLOSED "
    "for pp. 60-130: with mop-up-107 and mop-up-111, the "
    "issue's content pages are now findings-verified as "
    "swept (front matter already described). Row stays "
    "estimated; instant unchanged for chain continuity. "
    "Still open, in order: (1) FO 867/17 + /16 inspection "
    "(Kew / copy quotation); (2) African World p. 181 "
    "text (BL NEWS7930 Jan-Jun 1931 item; ProQuest copy "
    "Reading-Rooms-only); (3) SGG No. 541 itself; (4) "
    "SAD.969/13/28-30 (low priority). The pp. 60-130 "
    "re-read item drops off the open list."
)

DURHAM_NOTE = (
    " Mop-up-112 supplement note (2026-10-27, late "
    "browser delivery for mop-up-112, Durham IIIF Mirador "
    "manifest t1m9593tv50j, read-only): pp. 60-130 + map + "
    "both covers re-read with own page log -- NEGATIVE "
    "verdict (no adoption date/hour, no time-basis "
    "change, no standard-time/Greenwich statement; "
    "mail material is weekday/frequency/duration only). "
    "Coverage caveat CLOSED for pp. 60-130."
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
        if "Mop-up-112 supplement" not in row["note"]:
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
    dur = reg["src_mop107_durham_iiif_almanac1931"]
    if "Mop-up-112 supplement" not in dur["note"]:
        dur["note"] += DURHAM_NOTE
    json.dump(reg, open(REGISTRY, "w"), indent=2, ensure_ascii=False)
    assert len(reg) == reg_before
    regenerate_attributions(DB)
    print(f"cities before={before} after={after} rows_updated={updated} "
          f"registry {reg_before}->{len(reg)}")


if __name__ == "__main__":
    main()
