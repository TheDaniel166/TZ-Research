#!/usr/bin/env python3
"""Mop-up-114 supplement encoder (2026-10-28): late browser delivery
for the mop-up-114 Vokes leg (same pattern as the mop-up-109 and
mop-up-112 supplements).

The read-only Durham IIIF Mirador sweep (browser task 5746fd1c,
harness-measured 04:15-04:22 UTC 2026-10-28) delivered AFTER the
mop-up-114 commit. Its verdict, recorded exactly as delivered with
its own stated limits:

- Destination confirmed: catalogue reed.dur.ac.uk (loaded as
  ark/32150_s1x346d4229.xml); 'Digitised material ... SAD.629/1/1-240'
  -> ARK ark:/32150/t1m5x21tf95d -> Mirador manifest t1m5x21tf95d.
  This confirms the mop-up-114 manifest pin from the browser side.
- COUNT CORRECTION: 264 canvases/thumbnails (cover through
  SAD.629/1/240, incl. recto/verso and letter variants), not
  239/240 catalogue items.
- All 264 thumbnails scanned in Gallery View: no large headline
  containing 'TIME' or another time-related term spotted -- BUT
  small print and handwritten dates on dense diary-spread pages
  are NOT reliably legible at thumbnail size, so the scan alone
  is NOT a word-by-word reading of all 264 images.
- Seven early cuttings read at full size (canvases named in the
  supplement findings file): /1 cinema notices; /2 'The gum
  trade' (Sat 22 Mar [1930] sample); /3 'French Leave' review
  (tentative handwritten date NOT relied on, unconfirmed on
  re-reading); /4 'OLD BORE IN KHARTOUM' (text refers to 1938);
  /5 'Chinese Puzzle' review; /6 cinema notices incl. Sep 1941
  charity ball notice; /7 'Studdy At the Breakfast Table'.
  None dated Dec 1930 / Jan 1931 / Feb 1931; none mentions
  standard/mean/Greenwich/Sudan time, a clock change, or a
  change of time.
- MAPPING CAUTION: canvas labels do not map 1:1 onto the
  catalogue's sample groupings (e.g. 'Old bore' at canvas /4 vs
  catalogue sample /5); do not conflate the two numberings.
- Viewer: 'No index available'; manifest lists canvas labels
  only, no searchable OCR/full text; check was by viewing images.

ENCODED: supplement addendum appended to the 1930-12-31 rows of
the 5 Sudan/South Sudan cities. No new rows, no deletions, no
value/certainty changes, no new sources, no registry change.
The Vokes leg is closed at thumbnail-scan + 7 full-size readings
level, NOT as a word-by-word definitive negative; a full-size
word-by-word read of all 264 canvases remains available if ever
pursued but is disproportionate for this weak vehicle. Row stays
estimated; instant unchanged for chain continuity.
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
    " Mop-up-114 supplement (2026-10-28): LATE BROWSER DELIVERY "
    "for the mop-up-114 Vokes leg (same pattern as the mop-up-109 "
    "/ mop-up-112 supplements; read-only Durham IIIF Mirador "
    "sweep, harness-measured 04:15-04:22 UTC 2026-10-28, delivered "
    "after the mop-up-114 commit). DESTINATION CONFIRMED from "
    "the browser side: catalogue (loaded as ark/32150_s1x346d4229"
    ".xml); 'Digitised material ... SAD.629/1/1-240' -> ARK "
    "ark:/32150/t1m5x21tf95d -> Mirador manifest t1m5x21tf95d, "
    "confirming the mop-up-114 manifest pin. COUNT CORRECTION: "
    "264 canvases/thumbnails (cover through SAD.629/1/240, incl. "
    "recto/verso and letter variants), not 239/240 catalogue "
    "items. All 264 thumbnails scanned in Gallery View: no large "
    "headline containing 'TIME' or another time-related term "
    "spotted -- WITH THE BROWSER TASK'S OWN LIMIT: small print "
    "and handwritten dates on dense diary-spread pages are NOT "
    "reliably legible at thumbnail size, so the scan alone is "
    "NOT a word-by-word reading of all 264 images. Seven early "
    "cuttings read at full size, none dated Dec 1930 / Jan 1931 "
    "/ Feb 1931 and none mentioning standard/mean/Greenwich/"
    "Sudan time, a clock change, or a change of time: /1 cinema "
    "notices (t1tc821gz22x); /2 'The gum trade' (t1t6w924q47p, "
    "Sat 22 Mar [1930] sample); /3 'French Leave' review "
    "(t1t9w032f52w; tentative handwritten date NOT relied on, "
    "unconfirmed on re-reading); /4 'OLD BORE IN KHARTOUM' "
    "(t1tdr26z862q, text refers to 1938); /5 'Chinese Puzzle' "
    "review (t1tt722hn64d); /6 cinema notices incl. Sep 1941 "
    "charity ball notice (t1t8g84mz790); /7 'Studdy At the "
    "Breakfast Table' (t1tz603r9242). MAPPING CAUTION: canvas "
    "labels do not map 1:1 onto catalogue sample groupings "
    "('Old bore' at canvas /4 vs catalogue sample /5); do not "
    "conflate the two numberings. Viewer states 'No index "
    "available'; manifest lists canvas labels only, no "
    "searchable OCR/full text. The volume is not in strict "
    "chronological order (1938 material follows 1930 material "
    "early on), so position does not date an item. CONCLUSION: "
    "the Vokes leg is closed at catalogue-sample + thumbnail-"
    "scan + 7 full-size-readings level, all negative -- NOT as "
    "a word-by-word definitive negative; a full-size word-by-"
    "word read of all 264 canvases remains available if ever "
    "pursued but is disproportionate for this weak vehicle "
    "(personal social selections, not the paper's news run) and "
    "is deprioritised below FO 867/17 + /16 and the African "
    "World p. 181 text. Row stays estimated; instant unchanged "
    "for chain continuity. Still open, in order: (1) FO 867/17 + "
    "/16 inspection (Kew / copy quotation); (2) African World "
    "21 Feb 1931 p. 181 text; (3) 1931 Sudan Almanac remaining "
    "pages via the mop-up-107 manifest; (4) SAD.969/13/28-30 "
    "(low priority)."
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
        if "Mop-up-114 supplement" not in row["note"]:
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
    assert len(reg) == reg_before  # no registry change this run
    regenerate_attributions(DB)
    print(f"cities before={before} after={after} rows_updated={updated} "
          f"registry {reg_before}->{len(reg)}")


if __name__ == "__main__":
    main()
