"""Mop-up-178 (t9b-m4-spanish-protectorate, Tangier GPA page-image leg).

Creates tangier-ma on the Africa/Casablanca seed with two probable rows
from the Tangier Gazette TANGIER NOTES items of 20 and 27 October 1950
(full page-image + OCR-text read, live browser 2026-11-04 11:14-11:19 PM EST):
a no-op cancelling the seed's 1950-10-28 fall-back, and the actual
sixty-minute put-back at 0h on 5 November 1950, encoded 1950-11-04T23:00:00Z
on the seed's local-midnight convention. This supersedes mop-up-162's
snippet classification of the 20 October item as a Cwmbach church notice.
No newspaper wording is quoted in the data: facts only, paraphrased.

City count must go 809 -> 810; registry count must stay 1595
(note enrichment only, no new source).
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_path = os.path.join(DB, "data", "cities.json")
reg_path = os.path.join(DB, "sources", "registry.json")
zones_path = os.path.join(DB, "data", "zones.json")

cities = json.load(open(cities_path))
n_before = len(cities) - (1 if "_note" in cities else 0)
assert n_before == 809, f"unexpected city count: {n_before}"
assert "tangier-ma" not in cities, "tangier-ma already exists"

reg = json.load(open(reg_path))
assert len(reg) == 1595, f"unexpected source count: {len(reg)}"

SRC = "src_gpa_tangier_gazette_1949_1950_clock_pages"
assert SRC in reg, "missing registry entry"
assert "Mop-up-178" not in reg[SRC].get("note", ""), "already updated"
reg[SRC]["note"] = reg[SRC].get("note", "") + (
    " Mop-up-178 correction (live browser 2026-11-04, 11:14-11:19 PM EST):"
    " full page-image + OCR-text reads supersede the mop-up-162 snippet"
    " classifications for the two October pages. 1950.10.20 p. 4 and"
    " 1950.10.27 p. 4 each carry, under TANGIER NOTES, an announcement of a"
    " sixty-minute put-back to take effect at 0h on 5 November 1950 (the 27"
    " October issue repeats the 20 October item). The mop-up-162 reading of"
    " the 20 October item as a St John's Church, Cwmbach notice rested on a"
    " search snippet only and is superseded; whether a Cwmbach item also"
    " appears on the 20 October page was not determined. The other three"
    " classifications stand: 1949.09.30 p. 3 and 1950.06.16 p. 5 contain no"
    " clock-change notice, and 1949.10.07 p. 5's clock wording is a Big Ben"
    " picture caption. Tangier entry tangier-ma created on this evidence with"
    " two probable rows (no-op at the seed's 1950-10-28 instant; +01 -> +00"
    " at 1950-11-04T23:00:00Z)."
)

ROW_NOOP = {
    "at_utc": "1950-10-28T23:00:00Z",
    "offset_before_s": 3600,
    "offset_after_s": 3600,
    "abbr_before": "+01",
    "abbr_after": "+01",
    "kind": "standard",
    "source": SRC,
    "certainty": "probable",
    "note": (
        "No-op cancelling the seed's 1950-10-28 +01 -> +00 row for Tangier:"
        " Tangier had not fallen back by 28 October. Tangier Gazette TANGIER"
        " NOTES items of 20 and 27 October 1950 announced a sixty-minute"
        " put-back to take effect at 0h on 5 November 1950, so the fall-back"
        " happened a week after the seed date, not on it. The +01"
        " before-offset is the seed's summer offset (seed 1950-06-11 +00 ->"
        " +01), inherited, not stated in the notice; the seed's 11 June"
        " advance itself is unverified for Tangier."
    ),
}
ROW_FALLBACK = {
    "at_utc": "1950-11-04T23:00:00Z",
    "offset_before_s": 3600,
    "offset_after_s": 0,
    "abbr_before": "+01",
    "abbr_after": "+00",
    "kind": "standard",
    "source": SRC,
    "certainty": "probable",
    "note": (
        "Tangier fall-back: sixty-minute put-back announced in Tangier"
        " Gazette TANGIER NOTES, issues of 20 and 27 October 1950, to take"
        " effect at 0h on 5 November 1950. Encoded at 1950-11-04T23:00:00Z on"
        " the seed's convention that a local-midnight fall-back from +01 is"
        " 23:00Z the previous day (the seed's own 1950-10-28 row uses"
        " 23:00Z); if 0h meant new time, the instant is 1950-11-05T00:00:00Z."
        " Before-offset +01 is the seed's summer offset, inherited, not"
        " stated in the notice. This full-page-image read (mop-up-178)"
        " supersedes mop-up-162's snippet classification of the 20 October"
        " page as a St John's Church, Cwmbach notice: the item sits under"
        " TANGIER NOTES in both issues. A Cwmbach church item elsewhere on"
        " the 20 October page is not excluded. Tangier's 1949 regime, spring"
        " 1950 advance date, and post-November-1950 track are unverified;"
        " outside these two rows the entry follows the Africa/Casablanca"
        " seed by inheritance, not by verification."
    ),
}

cities["tangier-ma"] = {
    "name": "Tangier",
    "country": "Morocco",
    "admin1": "Tanger-Tetouan-Al Hoceima",
    "lat": 35.77667,
    "lon": -5.80389,
    "geonames_id": None,
    "default_zone": "Africa/Casablanca",
    "overrides": [ROW_NOOP, ROW_FALLBACK],
}

# Merged-chain check: seed transitions minus overridden instants, plus
# overrides, sorted; every step must be continuous.
zones = json.load(open(zones_path))
seed = zones["Africa/Casablanca"]["transitions"]
overridden = {r["at_utc"] for r in cities["tangier-ma"]["overrides"]}
kept = [t for t in seed if t["at_utc"] not in overridden]
assert any(t["at_utc"] == "1950-10-28T23:00:00Z" for t in seed), "seed Oct-28 row missing"
assert len(kept) == len(seed) - 1, "expected exactly one seed row overridden"
merged = sorted(kept + cities["tangier-ma"]["overrides"], key=lambda t: t["at_utc"])
for prev, cur in zip(merged, merged[1:]):
    if cur["offset_before_s"] is None:
        continue
    assert prev["offset_after_s"] == cur["offset_before_s"], (
        f"chain break {prev['at_utc']} -> {cur['at_utc']}: "
        f"{prev['offset_after_s']} != {cur['offset_before_s']}"
    )
ov = cities["tangier-ma"]["overrides"]
assert [r["at_utc"] for r in ov] == sorted(r["at_utc"] for r in ov), "overrides not increasing"

with open(cities_path, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=2)
    f.write("\n")
with open(reg_path, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=2)
    f.write("\n")

cities2 = json.load(open(cities_path))
n_after = len(cities2) - (1 if "_note" in cities2 else 0)
assert n_after == 810, f"city count after: {n_after}"
reg2 = json.load(open(reg_path))
assert len(reg2) == 1595, f"registry count changed: {len(reg2)}"
assert len(cities2["tangier-ma"]["overrides"]) == 2

sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata

compile_tzdata.regenerate_attributions(DB)
print("mop-up-178: tangier-ma created, 2 probable rows; 809 -> 810 cities; "
      "1595 sources (1 note enriched); merged chain OK; ATTRIBUTIONS.md regenerated")
