#!/usr/bin/env python3
"""Mop-up-114 encoder (2026-10-28): Sudan 1931, Vokes cuttings leg (text leg only).

Text leg (parent run, firsthand):
- Durham Vokes catalogue read firsthand: SAD.629/1/1-239 (1929 Nov 16 -
  1942 Mar 24) is a Letts 1932 diary/scrapbook of Sudan Herald cuttings
  and Vokes 'El Tham' features plus 'Studdy' articles; sampled entries
  are overwhelmingly social/entertainment; NO sampled entry is dated
  Dec 1930 / Jan 1931 / Feb 1931 and none mentions standard/mean/
  Greenwich time or a clock change (catalogue-level negative only --
  samples are explicitly samples, not a full inventory).
- Digitised route RESOLVED: the catalogue's 'Digitised material ...
  SAD.629/1/1-240' line resolves to Durham IIIF manifest t1m5x21tf95d
  (label 'Newspaper articles etc. by V. Vokes - SAD.629/1/1-240',
  metadata Published 1929 Nov 16 - 1942 Mar 24, CC BY-NC-ND 4.0),
  canvases cover + SAD.629/1/1 .. /240 (final canvas t1tf7623r23k);
  the full volume is openly viewable in Mirador. Manifest carries
  images only, no OCR text layer, so content search needs visual
  page reading.
- Sudan Herald founding year 1911 READ firsthand from a secondary
  source (SUSTech thesis s.1.11.1: 'In 1911 Sudan Herald was
  established'); Musa (Almubadara Dec 2024) agrees at snippet level
  only (PDF bot-walled) and adds Sudan Times 1955 (snippet only),
  corroborating mop-up-105's dissolution of the Sudan Times conflict
  (early 1906/1907/1919 items at Sudan Memory are a distinct earlier
  paper; no Dec 1930-Jan 1931 Sudan Times issue exists to search).
  Sudan Memory press route stays closed (mop-up-105).
- REPRIORITISATION: the Vokes volume drops below FO 867/17 + /16 and
  the African World p. 181 text: it is a personal selection of social
  cuttings, not the paper's news run, and its catalogue samples
  contain no 1930-31 dated item at all.

Live-browser leg: a read-only Mirador sweep of manifest t1m5x21tf95d
was dispatched (browser-task:5746fd1c-6ee2-5f20-a186-c210d461a544)
and was observed progressing canvas by canvas (SAD.629/1/1, then
/3) but had NOT delivered a compiled page log at commit time. Its
log, when delivered, belongs to a mop-up-114 supplement (precedent:
mop-up-109 / mop-up-112 supplements); NO canvas is cited as read
in this encoding.

ENCODED: addendum appended to the 1930-12-31 rows of the 5
Sudan/South Sudan cities. No new rows, no deletions, no
value/certainty changes, no new sources, no registry change.
Row stays estimated; instant unchanged for chain continuity.
Still open, in order: (1) FO 867/17 + /16 inspection (Kew / copy
quotation); (2) African World 21 Feb 1931 p. 181 text; (3) Vokes
full visual sweep (manifest pinned this run; deprioritised);
(4) 1931 Sudan Almanac remaining pages via the mop-up-107 manifest
(carried forward); (5) SAD.969/13/28-30 (low priority).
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
    " Mop-up-114 addendum (2026-10-28): VOKES CUTTINGS LEG, TEXT "
    "LEG ONLY -- no canvas cited as read. Durham Vokes catalogue "
    "read firsthand (reed.dur.ac.uk, Vokes catalogue; collections "
    "PDF Sep 2024, ark s1x346d4229): SAD.629/1/1-239 (1929 Nov 16 - "
    "1942 Mar 24) is a Letts Indian and Colonial Rough Diary, 1932, "
    "mainly containing Sudan Herald cuttings and Vokes 'El Tham' "
    "features plus 'Studdy' articles, cinema notices, Gaiety "
    "Theatre dramatics, 'Round Town' / 'Notes of the Week' "
    "snippets, letters and invitations. The catalogue's sampled "
    "entries are overwhelmingly social/entertainment; NO sampled "
    "entry is dated Dec 1930, Jan 1931 or Feb 1931, and none "
    "mentions standard time, mean time, Greenwich time, a clock "
    "change, or a time basis (catalogue-level negative only -- "
    "samples are explicitly samples, not a full inventory; sample "
    "groups skip 158-169 without explanation). DIGITISED ROUTE "
    "RESOLVED: the catalogue's 'Digitised material ... "
    "SAD.629/1/1-240' line resolves to Durham IIIF manifest "
    "t1m5x21tf95d (label 'Newspaper articles etc. by V. Vokes - "
    "SAD.629/1/1-240'; metadata Published 1929 Nov 16 - 1942 Mar "
    "24; CC BY-NC-ND 4.0; canvases cover + SAD.629/1/1 "
    "(t1tc821gz22x) through SAD.629/1/240 (t1tf7623r23k, final "
    "canvas); Mirador at iiif.durham.ac.uk/index.html?"
    "manifest=t1m5x21tf95d). The full volume IS openly digitised; "
    "the manifest carries images only, no OCR text layer, so "
    "content search requires visual page reading. A read-only "
    "Mirador sweep was dispatched (browser task 5746fd1c) and "
    "observed progressing canvas by canvas (SAD.629/1/1, then /3) "
    "but had NOT delivered a compiled page log at commit time; "
    "its log, when delivered, belongs to a mop-up-114 supplement "
    "(precedent: mop-up-109 / mop-up-112 supplements), and no "
    "canvas may be cited as read until that log names it. PRESS "
    "HISTORY: Sudan Herald founding year 1911 READ firsthand "
    "from a secondary source (SUSTech thesis s.1.11.1: 'In 1911 "
    "Sudan Herald was established'); the Herald therefore existed "
    "in Jan 1931, but the Vokes volume is Vokes' own selected "
    "social cuttings, NOT a run of the paper, so it is a weak "
    "vehicle for an official notice in any case. Musa (Almubadara "
    "Dec 2024) agrees on 1911 at snippet level only (PDF "
    "bot-walled) and dates the Sudan Times to 1955 (snippet "
    "only), corroborating mop-up-105's dissolution (early Sudan "
    "Times items 1906/1907/1919 at Sudan Memory are a distinct "
    "earlier paper; no Dec 1930-Jan 1931 Sudan Times issue "
    "exists to search); the Sudan Memory press route stays "
    "closed. REPRIORITISATION: the Vokes volume drops below "
    "FO 867/17 + /16 and the African World p. 181 text in the "
    "open list (weak vehicle; no 1930-31 sampled item). Row "
    "stays estimated; instant unchanged for chain continuity. "
    "Still open, in order: (1) FO 867/17 + /16 inspection (Kew / "
    "copy quotation); (2) African World 21 Feb 1931 p. 181 text; "
    "(3) Vokes full visual sweep (manifest pinned this run; "
    "deprioritised); (4) 1931 Sudan Almanac remaining pages via "
    "the mop-up-107 manifest; (5) SAD.969/13/28-30 (low priority)."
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
        if "Mop-up-114 addendum" not in row["note"]:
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
