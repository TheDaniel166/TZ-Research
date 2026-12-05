#!/usr/bin/env python3
"""Mop-up-115 encoder (2026-10-28): Sudan 1931, Almanac bracket to 1921.

Text leg (parent run, firsthand): HMSO military-books price lists on
archive.org attest 'Sudan Almanac. 1910' and 'Sudan Almanac. 1911'
(Intelligence Department, Cairo, 1s.); a Mahdist-state bibliography
attests an Egyptian Army Intelligence Department Sudan Almanac run
1890-1900; Tufts/Johnson bibliography (already on record) lists War
Office Sudan Almanac 1899, 1912, 1921, 1928-31, 1939-40. None of
these proves a digitised copy or a time heading -- leads only. No
new primary instrument surfaced in web search; Google Books 1930
Almanac about-page read (other editions shown: 1951/1958/1959);
its 'View all' editions list fetch failed HTTP 429 and was NOT
retried, so no holdings claim is made from it. No new open copy of
African World 21 Feb 1931 found (Warwick digitisation is the 1926
General Strike run only; Gale NCCO remains 1905-1913 only).

Live-browser leg (read-only, runtime-measured 07:14-07:22 UTC):
- Durham Discover 'Sudan almanac' serial record (1885-1971, HMSO):
  Medu 17/1/GEN + SudA PK1500 SUD; digitised 1885-1956; compilers
  by era (1903-20 Intelligence Dept, Cairo; 1921-42 Sudan Agency,
  Cairo; 1948-55 Sudan Govt PRO, Khartoum; 1957-67 Central, Khartoum;
  1970-71 Ministry of Information & Culture). No separate 1931
  volume record exists -- 1931 sits inside the serial holdings
  range 1928-31.
- Durham IIIF Sudan almanac collection (t1c707957654): 50 digitised
  issues, 1885-1956, INCLUDING pre-1928 issues 1910 (104 items),
  1912 (59), 1921 (64). 1921 issue OPENED: January p.6 headed
  'JANUARY, 1921.-First Month-31 Days.' with the time line
  'Time=Sudan mean time.' The Almanac's +2 basis therefore already
  stood in January 1921 -- a decade before the seed's 1931 year --
  so the Almanac basis cannot date a civil adoption to 1931, nor
  to 1928 (the previous bracket). Same standing caution as ever:
  the Almanac basis is the basis of the tables, not a legal-time
  statement, so this does NOT prove civil adoption by 1921.
  1910/1912 January headings were listed but NOT opened -- the
  precise next Almanac step.
- Durham Discover 'Sudan Government Gazette 1931': NO bound 1931
  volume found in the exact-phrase search. Only 1931-dated hit:
  MacMichael cuttings SAD.586/5/110r-112 (Jun 1931-Mar 1932,
  honours notices, not digitised) -- no time content claimed.
  Broader search (first 10 of 219): legislative supplements
  1934-56 / 1935-55 only, neither covers 1931. Index search
  (6 results): none an index (re-confirms mop-up-108 negative).
  Limits: broader results 11-219 unread; separated-material / CMS
  Home Gazette hits unopened.
- TNA Discovery FO 867/16 (1930) + /17 (1931) RE-VERIFIED: 'This
  record has no title', 'Description available at other catalogue
  level', Open Document, held at Kew, 'not been digitised and
  cannot be downloaded'. No month-level breakdown on either page,
  so Dec 1930 / Jan 1931 minutes context is unconfirmable from
  the catalogue; contents still unread; nothing requested/paid.
- Discover listing note (NOT opened): 'SUDAN ALMANAC, 1931'
  magazine article, African World Feb 1931 Vol.114 (1476) p.181,
  shows 'Get PDF' / 'Read Online' links in the listing only.
  The p.181 text stays UNSIGHTED; listing links do not establish
  open readability (prior finding: ProQuest Reading-Rooms-only).

ENCODED: addendum appended to the 1930-12-31 rows of the 5
Sudan/South Sudan cities; 2 new registry sources (1921 Almanac
IIIF issue; MacMichael cuttings catalogue record). No new rows,
no deletions, no value/certainty changes. Row stays estimated;
instant unchanged for chain continuity.
Still open, in order: (1) FO 867/17 + /16 inspection (Kew / copy
quotation); (2) African World 21 Feb 1931 p. 181 text; (3) 1910 +
1912 Sudan Almanac January headings (digitised, listed, unopened);
(4) 1931 Sudan Almanac remaining pages via the mop-up-107
manifest (carried forward); (5) SAD.969/13/28-30 (low priority).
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
    " Mop-up-115 addendum (2026-10-28): ALMANAC BRACKET EXTENDED "
    "TO JANUARY 1921. Live-browser leg (Durham Discover + IIIF, "
    "read-only, runtime-measured 07:14-07:22 UTC; no sign-in, "
    "payment, enquiry, form, or download): the Durham 'Sudan "
    "almanac' serial record (1885-1971, HMSO; Medu 17/1/GEN + "
    "SudA PK1500 SUD; digitised 1885-1956; compilers by era "
    "1903-20 Intelligence Dept Cairo, 1921-42 Sudan Agency Cairo, "
    "1948-55 Sudan Govt PRO Khartoum, 1957-67 Central Khartoum, "
    "1970-71 Ministry of Information & Culture) carries NO "
    "separate 1931 volume record -- 1931 sits inside the serial "
    "holdings range 1928-31. The IIIF Sudan almanac collection "
    "(t1c707957654) lists 50 digitised issues, 1885-1956, "
    "INCLUDING pre-1928 issues 1910 (104 items), 1912 (59), "
    "1921 (64). The 1921 issue was OPENED: January p.6, headed "
    "'JANUARY, 1921.-First Month-31 Days.', carries the time "
    "line 'Time=Sudan mean time.' The Almanac's +2 basis "
    "therefore already stood in January 1921, a decade before "
    "the seed's 1931 year, so the Almanac basis cannot date a "
    "civil adoption to 1931, nor to 1928 (the previous bracket). "
    "Standing caution unchanged: the Almanac basis is the basis "
    "of the tables, not a legal-time statement, so this does NOT "
    "prove civil adoption by 1921. The 1910 and 1912 January "
    "headings were listed but NOT opened -- the precise next "
    "Almanac step. DURHAM GAZETTE 1931: no bound 1931 volume "
    "found in the exact-phrase Discover search; the only "
    "1931-dated hit is MacMichael cuttings SAD.586/5/110r-112 "
    "(Jun 1931-Mar 1932, honours notices, not digitised) -- no "
    "time content claimed. Broader search (first 10 of 219): "
    "legislative supplements 1934-56 / 1935-55 only, neither "
    "covers 1931. Index search (6 results): none an index "
    "(re-confirms mop-up-108). Limits: broader results 11-219 "
    "unread; separated-material / CMS Home Gazette hits "
    "unopened. TNA FO 867/16 (1930) + /17 (1931) RE-VERIFIED by "
    "live Discovery read: 'This record has no title', "
    "'Description available at other catalogue level', Open "
    "Document, held at Kew, 'not been digitised and cannot be "
    "downloaded'; no month-level breakdown on either page, so "
    "Dec 1930 / Jan 1931 minutes context is unconfirmable from "
    "the catalogue and the contents stay unread; nothing "
    "requested or paid. DISCOVER LISTING NOTE (not opened): "
    "'SUDAN ALMANAC, 1931' magazine article, African World Feb "
    "1931 Vol.114 (1476) p.181, shows 'Get PDF' / 'Read Online' "
    "links in the results listing only; the p.181 text stays "
    "UNSIGHTED, and listing links do not establish open "
    "readability (prior finding: ProQuest Reading-Rooms-only). "
    "TEXT LEG: HMSO price lists attest Sudan Almanac 1910 and "
    "1911 (Intelligence Dept, Cairo); no new primary instrument "
    "surfaced; Google Books editions-list fetch failed HTTP 429 "
    "and was not retried, so no holdings claim is made from it. "
    "Row stays estimated; instant unchanged for chain "
    "continuity. Still open, in order: (1) FO 867/17 + /16 "
    "inspection (Kew / copy quotation); (2) African World 21 "
    "Feb 1931 p. 181 text; (3) 1910 + 1912 Sudan Almanac "
    "January headings (digitised, listed, unopened); (4) 1931 "
    "Sudan Almanac remaining pages via the mop-up-107 manifest "
    "(carried forward); (5) SAD.969/13/28-30 (low priority)."
)

NEW_SOURCES = {
    "src_mop115_durham_iiif_almanac1921": {
        "id": "src_mop115_durham_iiif_almanac1921",
        "title": "Sudan Almanac 1921 (prepared at the Intelligence Department, War Office), Durham Digital Collections IIIF (SudA PK1500 SUD)",
        "url": "https://iiif.durham.ac.uk/collection_view.html?collection=t1c707957654&manifest=t1mxw42n8382&canvas=t1tzs25xm41m",
        "license": "Public domain (UK Crown publication, 1921)",
        "attribution": "Durham University Library, Sudan Archive (digitised copy)",
        "note": "Mop-up-115 (2026-10-28, live IIIF, read-only): January p.6 headed 'JANUARY, 1921.-First Month-31 Days.' with the time line 'Time=Sudan mean time.' Collection t1c707957654 lists 50 issues 1885-1956, including 1910 (104 items), 1912 (59), 1921 (64); the 1910/1912 January headings were listed but NOT opened. Almanac basis only, not a legal-time statement.",
    },
    "src_mop115_durham_macmichael_cuttings": {
        "id": "src_mop115_durham_macmichael_cuttings",
        "title": "Durham University Library, Discover: Cuttings from the Sudan Government Gazette etc., SAD.586/5/110r-112 (MacMichael papers, 1931 Jun - 1932 Mar)",
        "url": "",
        "license": "Durham catalogue record (facts cited; no prose copied)",
        "attribution": "Durham University Library",
        "note": "Mop-up-115 (2026-10-28, live Discover, read-only): MANUSCRIPT, Palace Green Special Collections SAD.586/5/110r-112, 1 copy available, Not loanable; contents are honours notices (MacMichael KCMG, New Year's Honours) plus a Simon letter -- no time content claimed; no digitised/IIIF link listed. Discover docid alma991010530002707366. Recorded as a catalogue observation only.",
    },
}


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
        if "Mop-up-115 addendum" not in row["note"]:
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
    assert len(json.load(open(REGISTRY))) == reg_before + 2

    regenerate_attributions(DB)
    print(f"cities before={before} after={after} rows_updated={updated} "
          f"registry {reg_before}->{reg_before + 2}")


if __name__ == "__main__":
    main()
