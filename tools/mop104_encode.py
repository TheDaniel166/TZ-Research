#!/usr/bin/env python3
"""Mop-up-104 encoder (2026-10-26): Sudan 1931 standard-time notice
(bank item t9b-m4-sudan-1931; priority continuation of mop-up-103).

RESULT: mop-up-103's grouped-notice method limit is now CLOSED, and the
1931 Index / Hill rule book / Whitaker / Almanac / press / holdings
routes all returned honest negatives. No new rows, no deletions, no
value changes, no certainty changes. Three research passes (findings
only, hidden_files/mop104-A/B/C-findings.json) + 1 live-browser session
(Durham Sudan Archive IIIF scans) converged:

- Live browser (parent): grouped Sudan Government Railways notices and
  Sudan Post Office Savings Bank notices in Gazette Nos. 547 (15 Jun
  1931) and 549-554 (15 Jul-15 Dec 1931) were opened individually.
  Subjects are freight/benzine rates, unclaimed-cargo auctions, lost
  deposit books and dormant-account forfeitures -- NO standard-time /
  mean-time / Greenwich / clock-change item in any of them, and no
  separate headed Posts & Telegraphs group exists in these issues.
  No. 546 (15 May 1931) contents tail now fully read (Railways,
  Customs, Boundaries, Savings Bank, estates, trade-marks supplement);
  No. 553 contents top lines legible (not blurred): King's Day 1932,
  Harbours dues, Postal Rules 1931, General Notices incl. Railways and
  Savings Bank. Near misses in No. 553 (harbours 'local time' for night
  pilotage; postal 'time of posting') are procedural phrases, not a
  standard-time rule. The Gazette Nov 1930-Dec 1931 sweep is therefore
  complete not only at contents level but at grouped-notice level.
- Pass A: no standalone 1931 Gazette Index ([1932]) located anywhere
  (Durham/HathiTrust/IA/WorldCat); whether one was ever published is
  unestablished. Sudan Almanac: War Office run includes a 1931 edition
  (no 1932 in that run); no digitised 1931/1932 almanac found, so no
  time statement verified. Whitaker's corrected: 1931/1932 Cumulative
  Book List volumes exist but are HathiTrust 'Limited (search only)',
  not missing holdings; the Reference Catalogue is quadrennial, so no
  1931 issue exists; a UK trade-book index is unlikely to cover
  Khartoum legislation in any case.
- Pass B: Hill rule book SAD.983/9/1 (Sudan Government Railways general
  rule book, Atbara, 1 May 1931, with Hill annotations/inserts) --
  catalogue description mentions no time rules and a full-catalogue
  'standard time' find returned zero matches, but this is a
  catalogue-description negative only: the book is undigitised and
  unread, and 1 May 1931 postdates adoption by ~4 months, so only an
  undated Hill insert could be pre-adoption evidence. It remains the
  single highest-value unread item (Palace Green, appointment + digital
  copies on request). No 1930-31 Civil Secretary circular, Railways or
  P&T order located; neighbouring Hill/Harvey/Boscott/Summerfield
  papers checked, none mentioning time.
- Pass C: Sudan Times conflict -- Stanford's guide claims Sudan Memory
  holds 'Sudan Times 1914-1956', but a press history dates The Sudan
  Times to 1955, and Sudan Memory exposes no newspaper index; the Jan
  1931 press target as framed is suspect until a title record is
  checked (plausible titles: Sudan Herald, Hadarat al-Sudan; no
  Dec 1930-Jan 1931 holdings found for any Khartoum title). TNA
  FO 867/43: series FO 867 verified, piece 43 not found on Discovery;
  its only attestation is a Johnson footnote citing Gazette 546 for a
  boundary matter, which does not prove it is a gazette volume. LLMC:
  no public title list; browsing needs an authenticated session.

ENCODED: mop-up-104 addendum appended to the 1930-12-31 rows of the 5
Sudan/South Sudan cities (khartoum-sd, omdurman-sd, port-sudan-sd,
wad-medani-sd, juba-ss) + extension to the existing
src_durham_sudan_gazette registry note (no new source). The seed
instants stay exactly as they were (estimated); the midnight old-LMT
(21:49:52Z Khartoum) vs midnight new-time (22:00:00Z) choice is STILL
undecided. Next, in order: (1) contents of SAD.983/9/1 (digital-copy
request / search-room inspection); (2) whether a 1931 Gazette Index
exists at all and its shelfmark; (3) Sudan Memory title record
resolving the Sudan Times conflict + Sudan Herald / Hadarat al-Sudan
holdings for Dec 1930-Jan 1931; (4) TNA Discovery exact record for
FO 867/43 + FO 867 piece list c. 1930-31; (5) Sudan Almanac 1931 (War
Office run) copy location + time-section inspection; (6) authenticated
LLMC title browse + CRL FOG Sudan record with years held.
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
    " Mop-up-104 addendum (2026-10-26): mop-up-103's grouped-notice "
    "method limit is now CLOSED. Live-browser check (Durham IIIF) "
    "individually opened the grouped Sudan Government Railways notices "
    "and Sudan Post Office Savings Bank notices in Gazette Nos. 547 "
    "(15 Jun 1931) and 549-554 (15 Jul-15 Dec 1931): subjects are "
    "freight/benzine rates, unclaimed-cargo auctions, lost deposit "
    "books and dormant-account forfeitures -- NO standard-time / "
    "mean-time / Greenwich / clock-change item in any of them, and no "
    "separate headed Posts & Telegraphs group exists in these issues. "
    "No. 546 (15 May 1931) contents tail now fully read; No. 553 "
    "contents top lines legible (not blurred). The Gazette sweep for "
    "Nov 1930-Dec 1931 is therefore complete at grouped-notice level "
    "as well as contents level. Non-gazette routes all returned "
    "honest negatives: no standalone 1931 Gazette Index ([1932]) "
    "located (whether one was ever published is unestablished); Hill "
    "Railways rule book SAD.983/9/1 (Atbara, 1 May 1931) is "
    "catalogue-confirmed but undigitised and unread -- its catalogue "
    "description mentions no time rules, and it postdates adoption by "
    "~4 months, so only an undated Hill insert could be pre-adoption "
    "evidence; it remains the single highest-value unread item. "
    "Whitaker's 1931/1932 volumes are HathiTrust 'Limited (search "
    "only)', not missing holdings, and are unlikely to cover Khartoum "
    "legislation. Sudan Times Jan-1931 framing is suspect (press "
    "history dates the title to 1955 vs Stanford's guide claim of "
    "1914-1956 holdings at Sudan Memory; no newspaper index exposed). "
    "TNA FO 867/43 not found on Discovery (only attestation is a "
    "Johnson footnote citing Gazette 546 for a boundary matter). "
    "LLMC needs an authenticated session. The seed instant (midnight "
    "old-LMT vs midnight new-time) stays undecided."
)

REGISTRY_ADDENDUM = (
    " Mop-up-104 (2026-10-26, live browser): grouped Railways and "
    "Savings Bank notices in Nos. 547 (15 Jun 1931) and 549-554 "
    "(15 Jul-15 Dec 1931) individually opened -- freight/benzine "
    "rates, unclaimed-cargo auctions, lost deposit books, dormant "
    "accounts; NO time item; no headed P&T group in these issues. "
    "No. 546 contents tail fully read; No. 553 contents top legible. "
    "Gazette Nov 1930-Dec 1931 sweep now complete at grouped-notice "
    "level too."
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
        if "Mop-up-104" not in row["note"]:
            row["note"] += ADDENDUM
        updated.append(key)
    json.dump(cities, open(CITIES, "w"), indent=2, ensure_ascii=False)
    after = len(json.load(open(CITIES))) - 1
    assert before == after, (before, after)

    reg = json.load(open(REGISTRY))
    note = reg["src_durham_sudan_gazette"]["note"]
    if "Mop-up-104" not in note:
        reg["src_durham_sudan_gazette"]["note"] = note + REGISTRY_ADDENDUM
    json.dump(reg, open(REGISTRY, "w"), indent=2, ensure_ascii=False)
    regenerate_attributions(DB)
    print(f"cities before={before} after={after} rows_updated={updated}")


if __name__ == "__main__":
    main()
