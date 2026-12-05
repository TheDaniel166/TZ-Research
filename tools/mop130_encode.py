#!/usr/bin/env python3
"""Mop-up-130 encoder (m29-netherlands-delpher: 1934 header flag RESOLVED).

Live-browser leg (browser-task:75bc7b0b-86be-5d63-8965-b7299ba9af4b;
read-only, Delpher Tijdschriften only, no sign-in/download/payment):
opened the exact scan
https://www.delpher.nl/nl/tijdschriften/view?coll=dts&identifier=MMKB10:001238001:00345
(Staatsblad 1934, p. 345, no. 81) and examined the page image at up to
306% zoom. Delpher's OCR "Tekst" panel could not be opened through the
controls exposed in that browser view, so the conclusion rests on the
page image itself, as requested, checked at multiple zoom levels.

FINDING (Outcome A): BOTH citations read 236, and they agree:
- Header: "(N°. 81.) BESLUIT van den 27sten Februari 1934, tot
  vervroeging in 1934 van den wettelijken tijd, bedoeld in artikel 1
  der wet van 23 Juli 1908 (Staatsblad n°. 236)."
- Operative: "te bepalen, dat in 1934 de vervroeging met één uur van
  den wettelijken tijd, bedoeld in artikel 1 der wet van 23 Juli 1908
  (Staatsblad n°. 236), zal aanvangen den vijftienden Mei, en zal
  eindigen den zevenden October."
The mop-up-129 supplement's report of 296 in both places was a MISREAD,
not an original misprint: at whole-page size the small italic 3 can
look like a 9; at 306% zoom the middle digit in both citations clearly
matches the 3 in "23 Juli" and differs from the closed-loop 9 in
"1908" and "1934". Operative dates re-confirmed: 15 May / 7 Oct 1934.

Text-leg corroboration (firsthand, this run): the 1908 wet is
Staatsblad n°. 236 in every other instrument's citation practice --
the three framework wets already in the registry
(src_mop63_nl_wet_1916_172, _1917_286, _1918_165) and the
mop-up-129 supplement Delpher reads of KB 1932/83 and KB 1938/380.

ENCODED: src_mop129_nl_kb_1934_81 note rewritten (flag WITHDRAWN as a
misread; verbatim header + operative sentences recorded; 236 confirmed
at image level). 0 city rows (dates unaffected; national instrument).
Bank item m29-netherlands-delpher CLOSED: the four mop63 scans are read
and the only remaining flag is resolved.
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

NEW_NOTE = (
    "Read 2026-10-30 (mop-up-129 supplement) VERBATIM from the "
    "Delpher scan. KB dated 27 Feb 1934 ('s-Gravenhage), issued "
    "6 Mar 1934. Operative dates: 15 May-7 Oct 1934, confirming "
    "zone 1934-05-15T01:40:28Z / 1934-10-07T01:40:28Z. Certain on "
    "dates. Resolves a mop63 honest negative. [Mop-up-130, "
    "2026-10-30] 1934 HEADER FLAG RESOLVED as a misread, NOT a "
    "misprint: a fresh image-level read of the same scan at up to "
    "306% zoom (live browser, read-only; OCR panel unavailable) "
    "reads 'Staatsblad n°. 236' in BOTH the header and the "
    "operative sentence, agreeing with the 1932/1938 KBs and the "
    "1916/1917/1918 framework wets. The supplement's '296' came "
    "from the small italic 3 resembling a 9 at whole-page size; "
    "at zoom the digit matches the 3 in '23 Juli' and differs "
    "from the closed-loop 9 in '1908'/'1934'. Verbatim header: "
    "'(N°. 81.) BESLUIT van den 27sten Februari 1934, tot "
    "vervroeging in 1934 van den wettelijken tijd, bedoeld in "
    "artikel 1 der wet van 23 Juli 1908 (Staatsblad n°. 236).' "
    "Verbatim operative: 'te bepalen, dat in 1934 de vervroeging "
    "met één uur van den wettelijken tijd, bedoeld in artikel 1 "
    "der wet van 23 Juli 1908 (Staatsblad n°. 236), zal aanvangen "
    "den vijftienden Mei, en zal eindigen den zevenden October.' "
    "Bank item m29-netherlands-delpher CLOSED."
)


def main():
    cities = json.load(open(CITIES))
    before = len(cities) - 1  # '_note' key is not a city
    assert before == 808, before

    reg = json.load(open(REGISTRY))
    reg_before = len(reg)
    assert reg_before == 1536, reg_before
    entry = reg["src_mop129_nl_kb_1934_81"]
    assert "FLAGGED" in entry["note"], entry["note"][:200]
    entry["note"] = NEW_NOTE
    json.dump(reg, open(REGISTRY, "w"), indent=2, ensure_ascii=False)

    regenerate_attributions(DB)

    after = len(json.load(open(CITIES))) - 1
    assert before == after, (before, after)
    assert len(json.load(open(REGISTRY))) == reg_before
    print(f"cities before={before} after={after} "
          f"registry unchanged at {reg_before} "
          f"(note-only change on src_mop129_nl_kb_1934_81)")


if __name__ == "__main__":
    main()
