#!/usr/bin/env python3
"""Mop-up-112 encoder (2026-10-27): Sudan 1931 standard-time adoption
(bank item t9b-m4-sudan-1931; priority continuation of mop-up-111).

RESULT: NO CONTENT FINDINGS. The 1931 Sudan Almanac pp. 60-130
re-read with its own page log was attempted via two live-browser
sessions and NEITHER delivered a page log (window closed without
delivery; a continuation request asking for the compiled log, or an
exact read/unread split, was accepted as new work and also closed
without delivery -- same failure mode as mop-up-109, whose reading
arrived later as the mop-up-109 supplement). No page wording,
heading, or time-content claim from those sessions is recorded
anywhere: window/tab state proves navigation only, never content.
The browser session was observed at canvases t1t8910k521j (first
check; label not manifest-verified), t1t8k71nt03x (p.84-85,
manifest-verified) and t1th702qh81q (p.108-109,
manifest-verified) -- navigation evidence only.

ENCODED: (1) mop-up-112 addendum appended to the 1930-12-31 rows
of the 5 Sudan/South Sudan cities, recording the undelivered read
and the firsthand-verified manifest canvas inventory for
pp. 70-130 + map + back cover (canvas IDs p.60-61..p.68-69 NOT
cited -- those manifest lines were not viewed); (2) a mop-up-112
continuation note appended to the existing Durham IIIF 1931
Almanac manifest registry entry. No new rows, no deletions, no
value/certainty changes, no new sources. Seed instants unchanged
(chain continuity). The mop-up-111 coverage caveat STANDS:
'whole issue swept' remains browser-reported only, NOT
findings-verified. If a browser log for this task arrives after
this commit, it belongs in a mop-up-112 supplement, and only
spreads it names as read may then be cited as read.
Next, in order: (1) FO 867/17 + /16 inspection (Kew / copy
quotation); (2) African World p. 181 text (BL NEWS7930 Jan-Jun
1931 item; ProQuest copy Reading-Rooms-only; needs Reader
presence or a request, neither undertaken); (3) SGG No. 541
itself; (4) 1931 Almanac pp. 60-130 re-open with own page log
-- ATTEMPTED this run, result undelivered; canvas inventory now
recorded to speed the retry; (5) SAD.969/13/28-30 (low priority).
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
    " Mop-up-112 addendum (2026-10-27): 1931 SUDAN ALMANAC "
    "pp. 60-130 RE-READ ATTEMPTED, RESULT UNDELIVERED: two "
    "live-browser sessions (Durham IIIF, Mirador, manifest "
    "t1m9593tv50j, read-only) worked through the issue -- "
    "observed at canvases t1t8910k521j (first check; label "
    "not manifest-verified), t1t8k71nt03x (p.84-85) and "
    "t1th702qh81q (p.108-109) -- but the window closed "
    "without delivering any page log, and a continuation "
    "request for the compiled log (or an exact read/unread "
    "split) was accepted as new work and also closed "
    "without delivery. NO page wording, heading, or "
    "time-content claim from those sessions is recorded "
    "here: window/tab state proves navigation only, never "
    "content. NO spread in pp. 60-130, and neither the map "
    "nor the back cover, may be cited as read on the basis "
    "of this run. FIRSTHAND-VERIFIED (manifest JSON read "
    "2026-10-27, not browser-session content): the "
    "manifest canvas inventory for pp. 70-71 "
    "(t1tft8491361), 72-73 (t1t5425km58d), 74-75 "
    "(t1tft849137d), 76-77 (t1t2801ps39c), 78-79 "
    "(t1tvt150v24b), 80-81 (t1ttx31qt91x), 82-83 "
    "(t1ts7526q026), 84-85 (t1t8k71nt03x), 86-87 "
    "(t1t3x816x461), 88-89 (t1t3f462g33c), 90-91 "
    "(t1tmp48sq25h), 92-93 (t1trv0434485), 94-95 "
    "(t1txd07h353s), 96-97 (t1tv118rq696), 98-99 "
    "(t1t1v53k641w), 100-101 (t1t4x51hv29v), 102-103 "
    "(t1tt435gq24s), 104-105 (t1tk930c7304), 106-107 "
    "(t1t4b29bh05j), 108-109 (t1th702qh81q), 110-111 "
    "(t1tqb98mr522), 112-113 (t1t3f462g34r), 114-115 "
    "(t1t1r66jb48x), 116-117 (t1tz890s4549), 118-119 "
    "(t1tf4752s621), 120-121 (t1tcj82kj68j), 122-123 "
    "(t1t8049gg42t), 124-125 (t1t0k225n93q), 126-127 "
    "(t1t9019sc81w), 128-129 (t1t2801ps409), 130 "
    "(t1t9880w2162), map (t1tvq27zz70c), back cover "
    "(t1thh63t6553); any spread opens as "
    "https://iiif.durham.ac.uk/index.html?manifest="
    "t1m9593tv50j&canvas=<canvas-id>. Canvas IDs for "
    "p.60-61..p.68-69 are NOT cited (those manifest lines "
    "were not viewed). COVERAGE CAVEAT STANDS: the "
    "mop-up-111 caveat is unchanged -- 'whole issue swept' "
    "remains browser-reported only, NOT findings-verified. "
    "If a browser log for this task arrives after this "
    "commit, it belongs in a mop-up-112 supplement, and "
    "only spreads it names as read may then be cited as "
    "read. Row stays estimated; instant unchanged for chain "
    "continuity. Still open, in order: (1) FO 867/17 + /16 "
    "inspection (Kew / copy quotation); (2) African World "
    "p. 181 text (BL NEWS7930 Jan-Jun 1931 item; ProQuest "
    "copy Reading-Rooms-only); (3) SGG No. 541 itself; (4) "
    "1931 Almanac pp. 60-130 re-open with own page log "
    "(retry, using the canvas inventory above); (5) "
    "SAD.969/13/28-30 (low priority)."
)

DURHAM_NOTE = (
    " Mop-up-112 continuation note (2026-10-27, live "
    "browser, Durham IIIF Mirador manifest t1m9593tv50j, "
    "read-only): pp. 60-130 re-read attempted; result "
    "UNDELIVERED (window closed without a page log; "
    "continuation request likewise undelivered) -- no "
    "spread in pp. 60-130 is cited as read from this run. "
    "Manifest canvas inventory for pp. 70-130 + map + back "
    "cover verified firsthand from the manifest JSON (see "
    "mop-up-112 addendum on the Sudan 1930-12-31 rows); "
    "p.60-61..p.68-69 canvas IDs not cited."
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
        if "Mop-up-112" not in row["note"]:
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
    if "Mop-up-112" not in dur["note"]:
        dur["note"] += DURHAM_NOTE
    json.dump(reg, open(REGISTRY, "w"), indent=2, ensure_ascii=False)
    assert len(reg) == reg_before
    regenerate_attributions(DB)
    print(f"cities before={before} after={after} rows_updated={updated} "
          f"registry {reg_before}->{len(reg)}")


if __name__ == "__main__":
    main()
