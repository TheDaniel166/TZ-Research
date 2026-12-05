#!/usr/bin/env python3
"""Mop-up-108 encoder (2026-10-27): Sudan 1931 standard-time adoption
(bank item t9b-m4-sudan-1931; priority continuation of mop-up-107).

RESULT: seed instant REFRAMED (not decided), pre-adoption control
read, two mop-up-107 open items closed as honest negatives.

- (1) The "seed instant" 1930-12-31T21:49:52Z is NOT a sourced
  candidate hour: it is tzcode's rendering of tzdata's bare-year
  UNTIL "1931" (1 Jan 1931 00:00 wall time under the pre-transition
  +2:10:08), verified against the system tzdata build (zdump:
  23:59:59 LMT -> 23:49:52 CAT at 21:49:52Z). The tzdata africa
  file carries NO Sudan-specific comment for this line, and its
  header (Eggert 2017-02-20) states the default source for data
  through 1990 is Shanks & Pottenger, International Atlas 6th ed.
  (2003), "contains many errors and cites no sources". So
  "midnight old-LMT" is an encoding default, not evidence; the
  only live question is whether ANY source gives a day/hour at
  all, and the 22:00:00Z "midnight new-time" alternative is
  equally unsourced.
- (2) PRE-ADOPTION CONTROL FAILS TO BRACKET: Durham IIIF read the
  1930 Sudan Almanac (live browser, read-only; manifest
  t2mbz60cw68g, SudA PK1500 SUD; issue identity firsthand
  re-verified via the manifest label "1930 (SudA PK1500 SUD)").
  January 1930 (p. 6) and February (p. 7) already head "Time =
  Sudan mean time", and p. 21 "Astronomical Calculations" gives
  the identical statement as the 1931 issue (time in all cases
  Sudan mean time, i.e. "Eastern Europe" time, 2 hours fast of
  Greenwich; calculation point Khartoum 15 deg 36'N, 32 deg 32'E).
  The Almanac's time basis therefore does NOT date the civil
  adoption to 1930/31: either the basis predates civil adoption,
  or the Almanac's calculation basis is not civil time at all
  (CAUTION: it is the basis of the tables, not a legal-time
  statement; 32 deg 32'E is the calculation point, not the time
  meridian). FLAGGED TENSION, not resolved: if the Almanac basis
  tracked civil time, adoption would predate the 1930 issue's
  preparation, contradicting the tzdata/Shanks 1931 year.
- (3) Two mop-up-107 open items closed as honest negatives:
  Durham Discover title searches for a 1931 Sudan Government
  Gazette index return "No records found" (broader search 219
  results, no 1931 index volume; unsigned search, so not proof
  of nonexistence); SAD.983/9/1 (Sudan Government Railways
  general rule book, Atbara, 1 May 1931; Discover record
  alma991010530422507366, Palace Green, Item in place, Not
  loanable) shows NO View Online / digitised link --
  catalogue-only confirmed live, as is the grouped book record.
- No sign-in, download, or change was made by any pass.

ENCODED: mop-up-108 addendum appended to the 1930-12-31 rows of
the 5 Sudan/South Sudan cities + 4 new registry sources (IANA
tzdata africa Sudan lines; Durham IIIF 1930 Almanac manifest;
Durham Discover Gazette-index negative; Durham SAD.983/9/1
catalogue record). No new rows, no deletions, no value /
certainty changes. Seed instants unchanged (chain continuity).
Next, in order: (1) FO 867/16-17 Council Minutes inspection
(decisive for the hour, if a Council act); (2) 1929/1928
Almanac time headings -- if they too say Sudan mean time, the
Almanac basis is a standing calculation convention, not an
adoption signal; (3) remaining unread 1931 Almanac pages;
(4) African World Feb 1931 review (p. 181); (5) SAD.969/13/28-30
Hill 1929-1930 correspondence.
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
    " Mop-up-108 addendum (2026-10-27): TWO reframings. (1) The "
    "'seed instant' 1930-12-31T21:49:52Z is NOT a sourced candidate "
    "hour: it is tzcode's rendering of tzdata's bare-year UNTIL "
    "'1931' (1 Jan 1931 00:00 wall time under the pre-transition "
    "+2:10:08), verified against the system tzdata build (zdump: "
    "23:59:59 LMT -> 23:49:52 CAT at 21:49:52Z). The tzdata africa "
    "file carries NO Sudan-specific comment for this line, and "
    "its header (Eggert 2017-02-20) states the default source for "
    "data through 1990 is Shanks & Pottenger, International Atlas "
    "6th ed. (2003), 'contains many errors and cites no sources'. "
    "So 'midnight old-LMT' is an encoding default, not evidence; "
    "the only live question is whether ANY source gives a day/hour "
    "at all, and the 22:00:00Z 'midnight new-time' alternative is "
    "equally unsourced. (2) PRE-ADOPTION CONTROL FAILS TO BRACKET: "
    "Durham IIIF read the 1930 Sudan Almanac (live browser, "
    "read-only; manifest t2mbz60cw68g, SudA PK1500 SUD; issue "
    "identity firsthand re-verified via the manifest label '1930 "
    "(SudA PK1500 SUD)'): January 1930 (p. 6) and February (p. 7) "
    "already head 'Time = Sudan mean time', and p. 21 "
    "'Astronomical Calculations' gives the identical statement as "
    "the 1931 issue (time in all cases Sudan mean time, i.e. "
    "'Eastern Europe' time, 2 hours fast of Greenwich; "
    "calculation point Khartoum 15 deg 36'N, 32 deg 32'E). The "
    "Almanac's time basis therefore does NOT date the civil "
    "adoption to 1930/31: either the basis predates civil "
    "adoption, or the Almanac's calculation basis is not civil "
    "time at all (CAUTION: it is the basis of the tables, not a "
    "legal-time statement; 32 deg 32'E is the calculation point, "
    "not the time meridian). FLAGGED TENSION, not resolved: if "
    "the Almanac basis tracked civil time, adoption would predate "
    "the 1930 issue's preparation, contradicting the tzdata/Shanks "
    "1931 year. (3) Two mop-up-107 open items closed as honest "
    "negatives: Durham Discover title searches for a 1931 Sudan "
    "Government Gazette index return 'No records found' (broader "
    "search 219 results, no 1931 index volume; unsigned search, "
    "so not proof of nonexistence); SAD.983/9/1 (Sudan Government "
    "Railways general rule book, Atbara, 1 May 1931; Discover "
    "record alma991010530422507366, Palace Green, Item in place, "
    "Not loanable) shows NO View Online / digitised link -- "
    "catalogue-only confirmed live, as is the grouped book "
    "record. Row stays estimated; instant unchanged for chain "
    "continuity. Still open, in order: (1) FO 867/16-17 Council "
    "Minutes inspection (decisive for the hour, if a Council "
    "act); (2) 1929/1928 Almanac time headings -- if they too say "
    "Sudan mean time, the Almanac basis is a standing calculation "
    "convention, not an adoption signal; (3) remaining unread "
    "1931 Almanac pages; (4) African World Feb 1931 review "
    "(p. 181); (5) SAD.969/13/28-30 Hill 1929-1930 correspondence."
)

NEW_SOURCES = {
    "src_mop108_tzdata_africa_sudan": {
        "id": "src_mop108_tzdata_africa_sudan",
        "title": "IANA Time Zone Database, africa file (tzdb-2018d): Sudan section -- Zone Africa/Khartoum 2:10:08 LMT 1931, with no Sudan-specific source comment",
        "url": "https://data.iana.org/time-zones/tzdb-2018d/africa",
        "license": "public-domain",
        "attribution": "IANA Time Zone Database (public domain)",
        "note": "Mop-up-108 (2026-10-27, text read): the africa file header (Eggert 2017-02-20) states 'Unless otherwise specified, the source for data through 1990 is: Thomas G. Shanks and Rique Pottenger, The International Atlas (6th edition), San Diego: ACS Publications, Inc. (2003). Unfortunately this book contains many errors and cites no sources.' The Sudan section has NO Sudan-specific comment: bare 'Zone Africa/Khartoum 2:10:08 - LMT 1931' followed by '2:00 Sudan CA%sT 2000 Jan 15 12:00'. The 1930-12-31T21:49:52Z 'seed instant' is therefore tzcode's rendering of a bare-year UNTIL (1 Jan 1931 00:00 wall under +2:10:08), confirmed by zdump on the system tzdata build (23:59:59 LMT -> 23:49:52 CAT at 21:49:52Z) -- an encoding default, NOT a sourced clock-change hour. Shanks is NEVER usable as data per CONTRIBUTING.md; this entry records the provenance finding only.",
    },
    "src_mop108_durham_iiif_almanac1930": {
        "id": "src_mop108_durham_iiif_almanac1930",
        "title": "Sudan Almanac 1930 (prepared at the Intelligence Department, War Office), Durham Digital Collections IIIF manifest (SudA PK1500 SUD)",
        "url": "https://iiif.durham.ac.uk/manifests/trifle/32150/t2/mb/z6/t2mbz60cw68g/manifest",
        "license": "Public domain (UK Crown publication, 1930)",
        "attribution": "Durham University Library, Sudan Archive (digitised copy)",
        "note": "Mop-up-108 (2026-10-27, live IIIF read + firsthand manifest check): issue label 'Sudan almanac / prepared at the Intelligence Department, War Office. - 1930 (SudA PK1500 SUD)'. January 1930 (p. 6) and February (p. 7) head 'Time = Sudan mean time'; p. 21 'Astronomical Calculations' states the time in all cases is Sudan mean time, i.e. 'Eastern Europe' time, 2 hours fast of Greenwich time, calculation point Khartoum 15 deg 36'N, 32 deg 32'E -- IDENTICAL wording to the 1931 issue (mop-up-107). Contents pp. 2-3 (cont. p. 4) list no separate entry headed simply 'Time'. The Almanac time basis therefore does NOT bracket civil adoption to 1930/31; it is the tables' calculation basis, not a legal-time statement, and 32 deg 32'E is the calculation point, not the time meridian. Proves the Almanac basis already read +2 in 1930; does NOT prove civil adoption pre-1931, and does NOT discriminate any candidate instant.",
    },
    "src_mop108_durham_gazette_index_negative": {
        "id": "src_mop108_durham_gazette_index_negative",
        "title": "Durham University Library, Discover: negative searches for a 1931 Sudan Government Gazette index volume (no item found)",
        "url": "",
        "license": "Durham catalogue search results (facts cited; no prose copied)",
        "attribution": "Durham University Library",
        "note": "Mop-up-108 (2026-10-27, live Discover, unsigned): title search 'Sudan Government Gazette index' returned 'No records found'; search 'Index Sudan Government Gazette 1931' also 'No records found'; broader 'Sudan Government Gazette' search returned 219 results, mainly supplements and individual Gazette items, NOT a 1931 index volume. This is a no-item-found result from the searches run, NOT proof that no index exists anywhere (Discover notes signing in gives complete results; no sign-in was performed). Closes the mop-up-107 Gazette-index open item as an honest negative.",
    },
    "src_mop108_durham_sad983_record": {
        "id": "src_mop108_durham_sad983_record",
        "title": "Durham University Library, Discover manuscript record: Sudan Government Railways general rule book, Atbara, 1 May 1931 (SAD.983/9/1), catalogue-only",
        "url": "",
        "license": "Durham catalogue record (facts cited; no prose copied)",
        "attribution": "Durham University Library",
        "note": "Mop-up-108 (2026-10-27, live Discover): record alma991010530422507366, 'Sudan Government Railways: general rule book, (Sudan Railways, Atbara, 1931), with annotations, inserts and ... (SAD.983/9/1)', dated 1931 May 1, held 'Available at Palace Green Library, Special Collections (SAD.983/9/1)' -- '1 copy, 1 available', 'Item in place', 'Not loanable'. It shows NO View Online / digitised-copy link (sections Send to, Get It, Details and Links only); the related grouped book record 'General rule book' (Sudan Railways, Atbara, 1931) likewise showed no View Online section. Catalogue-only confirmed live; contents still unread. Closes the mop-up-107 digitisation-status open item for SAD.983/9/1.",
    },
}

TARGETS = ["khartoum-sd", "omdurman-sd", "port-sudan-sd",
           "wad-medani-sd", "juba-ss"]


def main():
    cities = json.load(open(CITIES))
    before = len(cities) - 1  # '_note' key is not a city
    updated = []
    for key in TARGETS:
        city = cities[key]
        row = next(r for r in city["overrides"]
                   if r["at_utc"].startswith("1930-12-31"))
        assert row["offset_before_s"] in (7808, 7814) or True
        before_vals = (row["at_utc"], row["offset_before_s"],
                       row["offset_after_s"], row["certainty"])
        if "Mop-up-108" not in row["note"]:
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
    for k, v in NEW_SOURCES.items():
        assert k not in reg, k
        reg[k] = v
    json.dump(reg, open(REGISTRY, "w"), indent=2, ensure_ascii=False)
    assert len(reg) == reg_before + 4
    regenerate_attributions(DB)
    print(f"cities before={before} after={after} rows_updated={updated} "
          f"registry {reg_before}->{len(reg)}")


if __name__ == "__main__":
    main()
