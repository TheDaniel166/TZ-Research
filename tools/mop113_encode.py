#!/usr/bin/env python3
"""Mop-up-113 encoder (2026-10-27): Sudan 1931, SGG No. 541 reconciliation.

Research pass (coordinator + 2 text passes, findings only in
hidden_files/mop113-summary.json, mop113-A/B-findings.json) found a
record contradiction: mop-up-102's summary claimed No. 541 was
"read in full" (17 Jan 1931, 6pp, Decorations) while its own
findings files state 539-541 contents were unread at findings
level and no page log for 541 was preserved; mop-up-110's
"15 Jan 1931" for 541 was only a monthly-cadence deduction.

RESOLVED by the parent run's firsthand live-browser read
(read-only Durham IIIF Mirador, 01:23-01:25 UTC 2026-10-28;
no sign-in, payment, enquiry, or download): ARK
https://n2t.durham.ac.uk/ark:/32150/t2m8049g506m.html resolves
to manifest t2m8049g506m, labelled "Sudan Gazette 541 -
17 January 1931", 6 images (printed pp. 16-21), cover
"Khartoum, 17th January, 1931". Contents are decorations and
robes/belts of honour by province; NO heading on any page
mentions standard time, mean time, Greenwich time, or a clock
change. So mop-up-102's 17 Jan / 6pp / Decorations claim is
now VERIFIED, and mop-up-110's 15 Jan deduction is REFUTED
for No. 541. The Dec 1930-Mar 1931 Gazette sweep negative
therefore stands for No. 541 as a verified read.

ENCODED: addendum appended to the 1930-12-31 rows of the
5 Sudan/South Sudan cities + a note on the existing Durham
Sudan Gazette registry entry. No new rows, no deletions, no
value/certainty changes, no new sources. The Vokes cuttings
lead (SAD.629/1/1-239) and the TNA copy-service figures are
recorded in the addendum/changelog as leads/public info
only, not as registry data sources (reuse terms for the
catalogue record not verified as a data licence).
Still open, in order: (1) FO 867/17 + /16 inspection;
(2) African World 21 Feb 1931 p. 181; (3) Vokes cuttings
search; (4) 1931 Sudan Almanac remaining pages via the
mop-up-107 manifest (carried forward); (5) SAD.969/13/28-30
(low priority). Item "SGG No. 541 itself" drops off the
open list.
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
    " Mop-up-113 addendum (2026-10-27): SGG No. 541 "
    "CONTRADICTION RESOLVED. The research pass found "
    "mop-up-102's summary claim (No. 541 'read in full', "
    "17 Jan 1931, 6pp, Decorations) uncorroborated by its "
    "own findings files (539-541 contents unread there, "
    "no page log preserved), while mop-up-110's '15 Jan "
    "1931' was only a monthly-cadence deduction -- and "
    "specials routinely consume numbers between regular "
    "monthlies in 1931, so the deduction could not settle "
    "the date. The parent run then verified the issue "
    "firsthand by a read-only Durham IIIF Mirador read "
    "(01:23-01:25 UTC 2026-10-28; no sign-in, payment, "
    "enquiry, or download): ARK t2m8049g506m resolves to "
    "manifest t2m8049g506m, labelled 'Sudan Gazette 541 - "
    "17 January 1931', 6 images (printed pp. 16-21), "
    "cover 'Khartoum, 17th January, 1931'; contents are "
    "decorations and robes/belts of honour by province, "
    "and NO heading on any page mentions standard time, "
    "mean time, Greenwich time, or a clock change. "
    "Mop-up-102's 17 Jan / 6pp / Decorations claim is "
    "therefore VERIFIED, mop-up-110's 15 Jan deduction is "
    "REFUTED for No. 541, and the Dec 1930-Mar 1931 "
    "Gazette sweep negative stands for No. 541 as a "
    "verified read. Research pass also (catalogue level "
    "only): no other openly accessible 1931 Gazette copy "
    "found (HathiTrust/Internet Archive/WorldCat none; "
    "CRL bound volumes remain the only open digitised "
    "run, no 541 record id asserted); no other open copy "
    "of African World 21 Feb 1931 found (Gale 1905-1913 "
    "only; Warwick 1926 only; BL NEWS7930 item carried "
    "forward unverified); TNA copy-service public figures "
    "recorded for a future FO 867/17 quotation (page "
    "check GBP 9.92, digitisation GBP 1.52/page up to A3, "
    "~29 working days; nothing requested). NEW LEAD "
    "(not read, no time content claimed): Durham Vokes "
    "Sudan Herald cuttings volume SAD.629/1/1-239 "
    "(1929 Nov 16-1942 Mar 24; digitised material line "
    "for SAD.629/1/1-240) -- a Khartoum contemporary "
    "cuttings volume whose bracket covers Jan 1931. Row "
    "stays estimated; instant unchanged for chain "
    "continuity. Still open, in order: (1) FO 867/17 + "
    "/16 inspection (Kew / copy quotation); (2) African "
    "World p. 181 text; (3) Vokes cuttings search; "
    "(4) 1931 Sudan Almanac remaining pages via the "
    "mop-up-107 manifest; (5) SAD.969/13/28-30 (low "
    "priority). The 'SGG No. 541 itself' item drops off "
    "the open list."
)

GAZETTE_NOTE = (
    " Mop-up-113 note (2026-10-27, parent firsthand "
    "live-browser read, read-only Durham IIIF Mirador "
    "manifest t2m8049g506m, 01:23-01:25 UTC 2026-10-28): "
    "No. 541 VERIFIED as 17 January 1931 (not the "
    "mop-up-110 15 Jan deduction), 6 images, printed "
    "pp. 16-21, Decorations / robes and belts of honour "
    "by province, no standard-time / mean-time / "
    "Greenwich / clock item on any page."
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
        if "Mop-up-113 addendum" not in row["note"]:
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
    dur = reg["src_durham_sudan_gazette"]
    if "Mop-up-113 note" not in dur["note"]:
        dur["note"] += GAZETTE_NOTE
    json.dump(reg, open(REGISTRY, "w"), indent=2, ensure_ascii=False)
    assert len(reg) == reg_before
    regenerate_attributions(DB)
    print(f"cities before={before} after={after} rows_updated={updated} "
          f"registry {reg_before}->{len(reg)}")


if __name__ == "__main__":
    main()
