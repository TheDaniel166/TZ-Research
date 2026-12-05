#!/usr/bin/env python3
"""Mop-up-111 encoder (2026-10-27): Sudan 1931 standard-time adoption
(bank item t9b-m4-sudan-1931; priority continuation of mop-up-110).

RESULT: two open items advanced, none closed outright. No sourced
hour/date for the +2 switch is found, so no transition row changes.

- (1) 1931 SUDAN ALMANAC REMAINING PAGES (live browser, Durham
  IIIF, read-only): the continuation inspected the previously
  unread spreads pp. 8-9, 10-11, 12-13, 14-15, 18-19, 22-23,
  24-25, 26-27, 30-31, 32-33, 34-35, 36-37, 38-39, 40-41, 42-43,
  44-45, 46-47, 48-49, 50-51, 52-53, 54-55, 56-57, 58-59. NO
  adoption notice found anywhere in them: no passage states
  an adoption date, day, or hour for Sudan mean time (+2:00),
  a change of time basis, or a standard-time/Greenwich-time
  statement beyond the two items already on record (p. 21
  'Astronomical Calculations' statement; monthly-page header
  'Time = Sudan mean time.', observed again on pp. 8-9,
  10-11, 12-13, 14-15, 18-19). No separate preface or
  notes/changes section exists (front matter = title page
  p. 1, Contents pp. 2-4, Government Holidays p. 5). The
  p. 62 contents entry 'Mails, Time Table &c.' is realised
  as Mail Services from mid-p. 62, Rates of Postage from
  p. 63, Telegraph Rates through p. 69 (List of Sudan Post
  and Telegraph Offices pp. 59-62); p. 62 cross-refers 'For
  days of the week, &c., see Mail Time Table.' No separate,
  self-contained Mail Time Table with clock times, and no
  adoption/Greenwich/standard-time/clock-basis statement,
  was found within pp. 62-69. Incidental clock items
  (road-travel durations, fares, back-cover TIME SCALE,
  veterinary/health hours, timetable titles) are not
  time-basis statements. p. 41's Greenwich/Khartoum entries
  are geographic coordinates only.
  COVERAGE CAVEAT: the browser report attributes pp. 60-61,
  62-85, 86-130, map and covers to 'earlier runs', but no
  prior findings file documents those ranges (mop-up-107
  documents only contents pp. 2-4, pp. 6-7, 16-17, 20-21,
  28-29, 62-63, 94-95). 'Whole issue swept' is therefore
  recorded as browser-reported only, NOT findings-verified;
  a future pass should re-open pp. 60-130 with its own
  page log.
- (2) AFRICAN WORLD 21 FEB 1931 ISSUE LOCATED (not read):
  British Library catalogue record ALMA 990139038790109251,
  'The African World and Cape-Cairo Express.', Newspaper,
  'Published 1902 - 1946', shelfmark NEWS7930, 'Physical
  Collections Stored at Boston Spa - Yorkshire (Delivery
  time: London 48hrs, Boston Spa 48hrs)'. Item-level
  holdings for 1931: '(1931:Jan. - 1931:Jun.)' and
  '(1931:Jul. - 1931:Dec.)', both 'Item on shelf' -- the
  21 Feb 1931 issue (Vol. 114, No. 1476) falls in the
  January-June 1931 item. Record's Links section: 'No
  links are available for this record'. A digitised copy
  EXISTS via ProQuest 'Colonial Legacies: Empire &
  Commonwealth Periodicals' (full-text availability
  15/11/1902 vol. 1 iss. 1 to 30/03/1946 vol. 172) but is
  'Content only available in our Reading Rooms' --
  Registered Readers on BL Reading Room computers only.
  No sign-in, reading-room request, or payment was made.
  The p. 181 review text remains UNSIGHTED. WorldCat
  supplementary check (title 1119842122, same 1902-1946
  journal record) lists no libraries ('Unable to find
  libraries on WorldCat with this item', 'Location not
  available'); its 1905-1913 eBook records are the Gale
  NCCO digitised run, which does not cover 1931.
  One WorldCat bot-challenge detour (Cloudflare checkbox
  reset twice, environment replaced, then cleared on the
  new route) did not affect the findings; nothing was
  bypassed, and no sign-in or payment was made.

ENCODED: mop-up-111 addendum appended to the 1930-12-31 rows
of the 5 Sudan/South Sudan cities + 2 new registry sources
(BL catalogue NEWS7930; ProQuest Colonial Legacies
availability) + a mop-up-111 note appended to the existing
Durham IIIF 1931 Almanac manifest entry. No new rows, no
deletions, no value/certainty changes. Seed instants
unchanged (chain continuity).
Next, in order: (1) FO 867/17 + /16 inspection (Kew / copy
quotation); (2) African World p. 181 text -- now precisely
located (BL NEWS7930 Jan-Jun 1931 item; ProQuest copy
Reading-Rooms-only): needs BL Reader presence or a
reading-room/copy request, neither undertaken; (3) SGG
No. 541 itself (date still to verify from the issue);
(4) future pass re-opening 1931 Almanac pp. 60-130 with
its own page log; (5) SAD.969/13/28-30 (low priority).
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
    " Mop-up-111 addendum (2026-10-27): (1) 1931 SUDAN "
    "ALMANAC REMAINING PAGES (live browser, Durham IIIF, "
    "read-only): the continuation inspected the previously "
    "unread spreads pp. 8-9, 10-11, 12-13, 14-15, 18-19, "
    "22-23, 24-25, 26-27, 30-31, 32-33, 34-35, 36-37, 38-39, "
    "40-41, 42-43, 44-45, 46-47, 48-49, 50-51, 52-53, 54-55, "
    "56-57, 58-59. NO adoption notice found: no passage "
    "states an adoption date, day, or hour for Sudan mean "
    "time (+2:00), a change of time basis, or a "
    "standard-time/Greenwich-time statement beyond the "
    "two items already on record (p. 21 'Astronomical "
    "Calculations' statement; monthly-page header 'Time = "
    "Sudan mean time.', observed again on pp. 8-9, 10-11, "
    "12-13, 14-15, 18-19). No separate preface or "
    "notes/changes section exists. The p. 62 contents "
    "entry 'Mails, Time Table &c.' is realised as Mail "
    "Services from mid-p. 62, Rates of Postage from "
    "p. 63, Telegraph Rates through p. 69 (offices list "
    "pp. 59-62); p. 62 cross-refers 'For days of the "
    "week, &c., see Mail Time Table.' No separate "
    "self-contained Mail Time Table with clock times, "
    "and no adoption/Greenwich/standard-time/clock-basis "
    "statement, was found within pp. 62-69. COVERAGE "
    "CAVEAT: the browser report attributes pp. 60-61, "
    "62-85, 86-130, map and covers to 'earlier runs', "
    "but no prior findings file documents those ranges "
    "(mop-up-107 documents only pp. 2-4, 6-7, 16-17, "
    "20-21, 28-29, 62-63, 94-95) -- 'whole issue swept' "
    "is browser-reported only, NOT findings-verified; "
    "a future pass should re-open pp. 60-130 with its "
    "own page log. (2) AFRICAN WORLD 21 FEB 1931 ISSUE "
    "LOCATED (not read): British Library catalogue "
    "ALMA 990139038790109251, 'The African World and "
    "Cape-Cairo Express.', Newspaper, 'Published 1902 - "
    "1946', shelfmark NEWS7930, Boston Spa; 1931 items "
    "'(1931:Jan. - 1931:Jun.)' and '(1931:Jul. - "
    "1931:Dec.)', both 'Item on shelf' -- the 21 Feb "
    "1931 issue (Vol. 114, No. 1476) falls in the "
    "January-June 1931 item; 'No links are available "
    "for this record'. A digitised copy EXISTS via "
    "ProQuest 'Colonial Legacies: Empire & Commonwealth "
    "Periodicals' (15/11/1902-30/03/1946) but is "
    "'Content only available in our Reading Rooms' "
    "(BL Registered Readers on Reading Room computers "
    "only); no sign-in, reading-room request, or payment "
    "was made. The p. 181 review text remains UNSIGHTED. "
    "WorldCat (title 1119842122) lists no libraries for "
    "the 1902-1946 record; its 1905-1913 eBooks are the "
    "Gale NCCO run, which does not cover 1931. Row "
    "stays estimated; instant unchanged for chain "
    "continuity. Still open, in order: (1) FO 867/17 + "
    "/16 inspection (Kew / copy quotation); (2) "
    "African World p. 181 text (BL NEWS7930 Jan-Jun "
    "1931 item; ProQuest copy Reading-Rooms-only; "
    "needs Reader presence or a request, neither "
    "undertaken); (3) SGG No. 541 itself; (4) 1931 "
    "Almanac pp. 60-130 re-open with own page log; "
    "(5) SAD.969/13/28-30 (low priority)."
)

DURHAM_NOTE = (
    " Mop-up-111 continuation note (2026-10-27, live "
    "browser, Durham IIIF viewer "
    "https://iiif.durham.ac.uk/index.html?manifest="
    "t1m9593tv50j, read-only): previously unread spreads "
    "pp. 8-9 through 58-59 inspected (see mop-up-111 "
    "addendum on the Sudan 1930-12-31 rows); no adoption "
    "notice found. COVERAGE CAVEAT: the browser report "
    "attributes pp. 60-61, 62-85, 86-130, map and covers "
    "to 'earlier runs', but no prior findings file "
    "documents those ranges -- 'whole issue swept' is "
    "browser-reported only, NOT findings-verified."
)

NEW_SOURCES = {
    "src_mop111_bl_african_world_news7930": {
        "id": "src_mop111_bl_african_world_news7930",
        "title": "British Library catalogue: The African World and Cape-Cairo Express. (newspaper, 1902-1946), shelfmark NEWS7930",
        "url": "https://catalogue.bl.uk",
        "license": "BL catalogue record (facts cited; no prose copied)",
        "attribution": "British Library (catalogue)",
        "note": "Mop-up-111 (2026-10-27, live catalogue read, read-only; no sign-in, request, or payment): record ALMA 990139038790109251, 'The African World and Cape-Cairo Express.', Newspaper, 'Published 1902 - 1946', 'Check holdings Physical Collections Stored at Boston Spa - Yorkshire (Delivery time: London 48hrs, Boston Spa 48hrs) (NEWS7930)'. Item-level holdings filtered to 1931 show two items, both 'Item on shelf': '(1931:Jan. - 1931:Jun.)' and '(1931:Jul. - 1931:Dec.)' -- the 21 February 1931 issue (Vol. 114, No. 1476) falls in the January-June 1931 item. Links section states verbatim: 'No links are available for this record'. This LOCATES the review's issue; the p. 181 review text itself was NOT read here.",
    },
    "src_mop111_bl_proquest_colonial_legacies": {
        "id": "src_mop111_bl_proquest_colonial_legacies",
        "title": "ProQuest, Colonial Legacies: Empire & Commonwealth Periodicals -- full-text availability for The African World and Cape-Cairo Express (via British Library)",
        "url": "https://www.proquest.com",
        "license": "Availability metadata only (facts cited; no content accessed or copied)",
        "attribution": "ProQuest (via British Library)",
        "note": "Mop-up-111 (2026-10-27, availability record read, read-only; no sign-in or payment): 'Full text availability: Available from 15/11/1902 volume: 1 issue: 1 until 30/03/1946 volume: 172' and 'Content only available in our Reading Rooms' -- 'Registered Readers can access this resource using the computers provided in our Reading Rooms.' The digitised run therefore covers February 1931, but it is NOT freely readable online; access requires British Library Reader presence/sign-in, neither undertaken. Cited only for availability, never for article content.",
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
        if "Mop-up-111" not in row["note"]:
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
    dur = reg["src_mop107_durham_iiif_almanac1931"]
    if "Mop-up-111" not in dur["note"]:
        dur["note"] += DURHAM_NOTE
    json.dump(reg, open(REGISTRY, "w"), indent=2, ensure_ascii=False)
    assert len(reg) == reg_before + 2
    regenerate_attributions(DB)
    print(f"cities before={before} after={after} rows_updated={updated} "
          f"registry {reg_before}->{len(reg)}")


if __name__ == "__main__":
    main()
