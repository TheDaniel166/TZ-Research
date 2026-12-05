#!/usr/bin/env python3
"""Mop-up-107 encoder (2026-10-27): Sudan 1931 standard-time adoption
(bank item t9b-m4-sudan-1931; priority continuation of mop-up-106).

RESULT: seed instant STILL UNDECIDED, but two mop-up-106 open items
are now CLOSED with primary evidence, and the decisive question is
narrower than before:

- Durham Discover (live, read-only) CLOSES the Almanac-1931 copy
  hunt: the 1931 issue IS held, catalogued as an item of the serial
  record "Sudan almanac" (1885-1971), not a standalone book record --
  which is why mop-up-106's Sudan Archive catalogue-text search
  missed it. Bill Bryson Library, Middle East Documentation Unit,
  Medu 17/1/GEN: holdings summary "1928-31, 1933, 1937-1938,
  1940-42, 1948-57, 1959-67, 1970-71", expanded item list shows
  "Item in place (0 requests), Not loanable" for 1931 (and 1930,
  1938). Palace Green, SudA PK1500 SUD, holds 1928-1933 within
  1885-1956. Discover states digitised coverage 1885-1956.
- Durham IIIF (live, read-only) then READ the 1931 issue itself:
  the collection viewer loads blank, but the trifle manifest
  route works (collection index -> Sudan Archive -> Sudan Printed
  -> Sudan almanac collection -> 1931 manifest
  t1m9593tv50j). P. 21, "Astronomical Calculations": the time in
  all cases is Sudan mean time, i.e. "Eastern Europe" time, 2
  hours fast of Greenwich time; calculation point Khartoum
  15°36'N, 32°32'E. Monthly pages head "Time = Sudan mean time",
  including January 1931 (p. 6) and December 1931 (p. 17). So
  +2 "Sudan mean time" is primary-attested in use by January
  1931 -- consistent with BOTH candidate instants, which it
  therefore does NOT discriminate. NO adoption date, day, or
  hour was found in the pages checked (contents pp. 2-4, 6-7,
  16-17, 20-21, 28-29, 62-63, 94-95); the p. 62 contents entry is
  "Mails, Time Table &c.", not mean time. CAUTION: 32°32'E is
  the calculation point, NOT the time meridian -- do not read
  NBS Circular 399's 30E into the Almanac passage.
- TNA Discovery (live, read-only) RE-VERIFIED all six FO 867
  piece detail pages, including /16, whose page rendered blank
  on mop-up-106's text fetch and is now confirmed live:
  /15 = C1368466 (1929), /16 = C1368467 (1930), /17 = C1368468
  (1931), /18 = C1368469 (1932-1933), /43 = C1368494
  (1930-1932), /44 = C1368495 (1933). New browse-list facts:
  FO 867/14 is ALSO dated 1929, and /24 is dated 1931-1954
  (Darfur-Wadi boundary minutes) -- piece numbers do not map
  to years; the Gazette numbering restarts at /25 (1903).
  Subseries: Council Minutes C35196, Gazettes C35197. No extent
  is shown on any piece or subseries page. All six: not
  digitised, Kew reading room only.
- Durham Discover Gazette: main run "The Sudan gazette"
  (1899-1956, Other title "Sudan Government gazette"),
  Palace Green SudA+ PK1540 SUD and SAD.2/5/3-4, digitised
  01/03/1899 issue 1 to 31/08/1956 issue 897 (IIIF
  t1cq237hr92d, viewer blank in browser; no 1931-specific
  issue range stated, none invented). Legislative supplements
  (1934-1956 / 1935-1955) do NOT cover 1931. Related item:
  SAD.586/5/110r-112, cuttings from the Gazette, Jun 1931 -
  Mar 1932.
- Search-result lead (NOT read): "SUDAN ALMANAC, 1931",
  African World and Cape-Cairo Express, Feb 1931, Vol. 114
  (1476), p. 181 -- a contemporary review, possibly mentioning
  the time change; registered as a lead only.

ENCODED: mop-up-107 addendum appended to the 1930-12-31 rows of
the 5 Sudan/South Sudan cities + 4 new registry sources (Durham
Discover Almanac record, Durham IIIF 1931 Almanac manifest,
Durham Discover Gazette record, African World review lead) +
mop-up-107 note on the existing src_mop105_tna_fo867 entry.
No new rows, no deletions, no value/certainty changes. Seed
instants unchanged.
Next, in order: (1) read the 1930 Almanac's time-basis page
(pre-adoption control: does it say Khartoum mean time?) via
the same trifle manifest route; (2) sweep the remaining
unread 1931 Almanac pages (esp. any notes/changes section and
the p. 62 Mails/Time Table section in full) for an adoption
notice; (3) read the African World Feb 1931 review (p. 181);
(4) FO 867/16-17 inspection (Kew visit, independent
researcher, or TNA page check narrowed to Dec 1930 / Jan
1931 minutes) -- still the decisive step for the hour;
(5) SAD.969/13/28-30 (Hill 1929-1930 revised rule-book
correspondence) as a pre-1931 edition trail.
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
    " Mop-up-107 addendum (2026-10-27): seed instant STILL "
    "UNDECIDED (1930-12-31T21:49:52Z midnight old-LMT vs "
    "1930-12-31T22:00:00Z midnight new-time), but two mop-up-106 "
    "open items are now CLOSED with primary evidence. (1) "
    "Durham Discover (live, read-only) CONFIRMS the 1931 Sudan "
    "Almanac is held: catalogued as an item of the serial "
    "record 'Sudan almanac' (1885-1971), not a standalone book "
    "record -- which is why mop-up-106's Sudan Archive "
    "catalogue-text search missed it. Bill Bryson Library, "
    "Middle East Documentation Unit, Medu 17/1/GEN: holdings "
    "'1928-31, 1933, 1937-1938, 1940-42, 1948-57, 1959-67, "
    "1970-71', expanded item list 'Item in place (0 requests), "
    "Not loanable' for 1931 (and 1930, 1938); Palace Green "
    "SudA PK1500 SUD holds 1928-1933 within 1885-1956; "
    "Discover states digitised coverage 1885-1956. (2) Durham "
    "IIIF then READ the 1931 issue itself (collection viewer "
    "loads blank; trifle manifest route works: collection "
    "index -> Sudan Archive -> Sudan Printed -> Sudan almanac "
    "collection -> 1931 manifest t1m9593tv50j). P. 21, "
    "'Astronomical Calculations': the time in all cases is "
    "Sudan mean time, i.e. 'Eastern Europe' time, 2 hours fast "
    "of Greenwich time; calculation point Khartoum 15°36'N, "
    "32°32'E. Monthly pages head 'Time = Sudan mean time', "
    "including January 1931 (p. 6) and December 1931 (p. 17). "
    "So +2 'Sudan mean time' is primary-attested in use by "
    "January 1931 -- consistent with BOTH candidate instants, "
    "which it therefore does NOT discriminate. NO adoption "
    "date, day, or hour was found in the pages checked "
    "(contents pp. 2-4, 6-7, 16-17, 20-21, 28-29, 62-63, "
    "94-95); the p. 62 contents entry is 'Mails, Time Table "
    "&c.', not mean time. CAUTION: 32°32'E is the calculation "
    "point, NOT the time meridian -- do not read NBS Circular "
    "399's 30E into the Almanac passage. (3) TNA Discovery "
    "(live, read-only) RE-VERIFIED all six FO 867 piece detail "
    "pages, including /16 (C1368467, 1930), whose page rendered "
    "blank on mop-up-106's text fetch: /15 = C1368466 (1929), "
    "/17 = C1368468 (1931), /18 = C1368469 (1932-1933), /43 = "
    "C1368494 (1930-1932), /44 = C1368495 (1933). New "
    "browse-list facts: FO 867/14 is ALSO dated 1929, and /24 "
    "is dated 1931-1954 (Darfur-Wadi boundary minutes) -- "
    "piece numbers do not map to years; Gazette numbering "
    "restarts at /25 (1903). Subseries: Council Minutes "
    "C35196, Gazettes C35197. No extent shown on any piece or "
    "subseries page. All six: not digitised, Kew reading room "
    "only. (4) Durham Discover Gazette: main run 'The Sudan "
    "gazette' (1899-1956, Other title 'Sudan Government "
    "gazette'), Palace Green SudA+ PK1540 SUD and SAD.2/5/3-4, "
    "digitised 01/03/1899 issue 1 to 31/08/1956 issue 897 "
    "(IIIF t1cq237hr92d, viewer blank in browser; no "
    "1931-specific issue range stated, none invented). "
    "Legislative supplements (1934-1956 / 1935-1955) do NOT "
    "cover 1931. Related: SAD.586/5/110r-112, Gazette cuttings, "
    "Jun 1931 - Mar 1932. Search-result lead (NOT read): "
    "'SUDAN ALMANAC, 1931', African World and Cape-Cairo "
    "Express, Feb 1931, Vol. 114 (1476), p. 181. Row stays "
    "estimated; no enquiry, copy request, or form was "
    "submitted by any pass."
)

NEW_SOURCES = {
    "src_mop107_durham_discover_almanac": {
        "id": "src_mop107_durham_discover_almanac",
        "title": "Durham University Library, Discover: 'Sudan almanac' (serial, 1885-1971), incl. the 1931 issue",
        "url": "https://discover.durham.ac.uk/discovery/fulldisplay?docid=alma991003243899707366&context=L&vid=44DUR_INST:VU1&lang=en&search_scope=MyInst_and_CI&adaptor=Local%20Search%20Engine&tab=Everything&query=title,exact,Sudan%20Almanac&offset=0",
        "license": "Durham catalogue record (facts cited; no prose copied)",
        "attribution": "Durham University Library",
        "note": "Mop-up-107 (2026-10-27, live Discover): serial record 'Sudan almanac', JOURNAL, 1885-1971, creators incl. Great Britain, War Office, Intelligence Branch, and Sudan Agency in Cairo, publisher [London]: [H.M.S.O.]. Bill Bryson Library, Middle East Documentation Unit, Medu 17/1/GEN: holdings summary '1928-31, 1933, 1937-1938, 1940-42, 1948-57, 1959-67, 1970-71', expanded item list 'Item in place (0 requests), Not loanable' for 1931 (and 1930, 1938). Palace Green Library, Special Collections, SudA PK1500 SUD: holdings include '1928-1933' and '1935-42' within '1885-1956'. Discover states 'Durham Digital Collections, Available from 1885 until 1956'. There is NO separate standalone 1931 book record; 1931 is an item of this serial record. This CLOSES mop-up-106's '1931 NOT found in indexed Durham catalogue texts' -- that search covered Sudan Archive catalogue texts, not the Discover serial record.",
    },
    "src_mop107_durham_iiif_almanac1931": {
        "id": "src_mop107_durham_iiif_almanac1931",
        "title": "Sudan Almanac 1931 (prepared at the Intelligence Department, War Office), Durham Digital Collections IIIF manifest (SudA PK1500 SUD)",
        "url": "https://iiif.durham.ac.uk/manifests/trifle/32150/t1/m9/59/t1m9593tv50j/manifest",
        "license": "Public domain (UK Crown publication, 1931)",
        "attribution": "Durham University Library, Sudan Archive (digitised copy)",
        "note": "Mop-up-107 (2026-10-27, live IIIF): the collection viewer (collection_view.html?collection=t1c707957654) loads blank, but the trifle manifest route works: manifests/trifle/collection/index -> Sudan Archive (32150/t2c7s75dc36q) -> Sudan Printed (32150/t1c9k41zd484) -> Sudan almanac collection (32150/t1c707957654) -> 1931 manifest above. P. 21, 'Astronomical Calculations': the time in all cases is Sudan mean time, i.e. 'Eastern Europe' time, 2 hours fast of Greenwich time; calculation point Khartoum 15°36'N, 32°32'E. Monthly pages head 'Time = Sudan mean time', incl. January 1931 (p. 6) and December 1931 (p. 17). NO adoption date, day, or hour found in pages checked (contents pp. 2-4, 6-7, 16-17, 20-21, 28-29, 62-63, 94-95); p. 62 contents entry is 'Mails, Time Table &c.'. CAUTION: 32°32'E is the calculation point, NOT the time meridian; the passage names no 30E meridian. Proves +2 in use by January 1931; does NOT discriminate the two candidate instants.",
    },
    "src_mop107_durham_discover_gazette": {
        "id": "src_mop107_durham_discover_gazette",
        "title": "Durham University Library, Discover: 'The Sudan gazette' (serial, 1899-1956; Other title 'Sudan Government gazette')",
        "url": "https://discover.durham.ac.uk/discovery/fulldisplay?docid=alma991005371739707366&context=L&vid=44DUR_INST:VU1&lang=en&search_scope=MyInst_and_CI&adaptor=Local%20Search%20Engine&tab=Everything&query=title,exact,The%20Sudan%20gazette&offset=0",
        "license": "Durham catalogue record (facts cited; no prose copied)",
        "attribution": "Durham University Library",
        "note": "Mop-up-107 (2026-10-27, live Discover): main run 'The Sudan gazette', JOURNAL, Sudan, 1899-1956, publisher Omdurman: Sudan Official Printing P., Other title 'Sudan Government gazette'. Palace Green Library, Special Collections: SudA+ PK1540 SUD and SAD.2/5/3-4, plus a general SAD location. Holdings statement for SudA+ PK1540 SUD begins 'No. 1-4; 6-10; 13-146; 210; 248; 254-318; 320-775; 777-779; 781-792; 794-797' and continues beyond the visible text; Discover gives NO separate year-by-year or 1931-specific issue range, and none is invented here. Digitised: 'Durham Digital Collections, Available from 01/03/1899 issue: 1 until 31/08/1956 issue: 897' (IIIF t1cq237hr92d; viewer loaded blank in browser, so no individual 1931 issue was visually verified inside the viewer). Legislative supplement (1934-1956) and Special legislative supplement (1935-1955) do NOT cover 1931. Related item in the same search: SAD.586/5/110r-112, cuttings from the Sudan Government Gazette, Jun 1931 - Mar 1932.",
    },
    "src_mop107_african_world_review_lead": {
        "id": "src_mop107_african_world_review_lead",
        "title": "'SUDAN ALMANAC, 1931' (review), African World and Cape-Cairo Express, February 1931, Vol. 114 (1476), p. 181",
        "url": "https://discover.durham.ac.uk/discovery/fulldisplay?docid=alma991003243899707366&context=L&vid=44DUR_INST:VU1",
        "license": "Contemporary periodical; search-result lead ONLY -- article NOT read this run",
        "attribution": "Durham University Library, Discover (search result)",
        "note": "Mop-up-107 (2026-10-27): surfaced by the Discover title search 'Sudan Almanac 1931' (its only result), which is NOT the almanac itself but a contemporary magazine review of it. NOT read; do not cite for any time fact. Lead for mop-up-108: the review may mention the 1931 edition's contents, possibly including the time change.",
    },
}

FO867_NOTE_ADDENDUM = (
    " Mop-up-107 addendum (2026-10-27, live Discovery browse): "
    "all six piece detail pages RE-VERIFIED live, including "
    "/16 (C1368467, 1930), whose page rendered blank on "
    "mop-up-106's text fetch: /15 = C1368466 (1929), /17 = "
    "C1368468 (1931), /18 = C1368469 (1932-1933), /43 = "
    "C1368494 (1930-1932), /44 = C1368495 (1933). New "
    "browse-list facts: FO 867/14 is ALSO dated 1929, and /24 "
    "is dated 1931-1954 (Darfur-Wadi boundary minutes) -- "
    "piece numbers do not map to years; Gazette numbering "
    "restarts at /25 (1903). Subseries pages: Council Minutes "
    "C35196, Gazettes C35197. No extent shown on any piece or "
    "subseries page. All six: 'This record has not been "
    "digitised and cannot be downloaded', Kew reading room "
    "only; no copy requested."
)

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
        if "Mop-up-107" not in row["note"]:
            row["note"] += ADDENDUM
        updated.append(key)
    json.dump(cities, open(CITIES, "w"), indent=2, ensure_ascii=False)
    after = len(json.load(open(CITIES))) - 1
    assert before == after, (before, after)

    reg = json.load(open(REGISTRY))
    reg_before = len(reg)
    for k, v in NEW_SOURCES.items():
        assert k not in reg, k
        reg[k] = v
    fo = reg["src_mop105_tna_fo867"]
    if "Mop-up-107" not in fo["note"]:
        fo["note"] += FO867_NOTE_ADDENDUM
    json.dump(reg, open(REGISTRY, "w"), indent=2, ensure_ascii=False)
    assert len(reg) == reg_before + 4
    regenerate_attributions(DB)
    print(f"cities before={before} after={after} rows_updated={updated} "
          f"registry {reg_before}->{len(reg)}")


if __name__ == "__main__":
    main()
