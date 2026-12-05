#!/usr/bin/env python3
"""Mop-up-105 encoder (2026-10-26): Sudan 1931 standard-time notice
(bank item t9b-m4-sudan-1931; priority continuation of mop-up-104).

RESULT: seed instant STILL UNDECIDED, but two mop-up-104 open items are
CLOSED, one with a correction. Three research passes (findings only,
hidden_files/mop105-A/B/C-findings.json) + 1 live-browser session
(TNA Discovery + Sudan Memory, read-only, no sign-in/payment/contact):

- TNA FO 867/43 EXISTS -- mop-up-104's "not found on Discovery" was a
  search failure, not an absence. Discovery detail C1368494: Sudan:
  Government Gazettes, 1930-1932, Open Document, not digitised (Kew
  reading room or request-a-copy). This corrects pass B's inference
  that Johnson cited a boundary dossier: Gazette No. 546 (15 May 1931,
  boundary notice p. 115, attested by Johnson note 6, the Southern
  Sudan Boundaries paper, and CRL cross-citations) sits inside /43's
  span. BUT /43 adds no new gazette content: its issues were already
  swept via Durham/CRL Nov 1930-Dec 1931 at contents and grouped-notice
  level. The newly identified unread primary vehicle is FO 867/16
  (Governor-General's Council Minutes, 1930) and FO 867/17 (same, 1931),
  also not digitised -- if the adoption was a Council act rather than
  a gazetted notice. FO 867/63 is a 1939-1950 Index only, so no 1931
  index piece exists at TNA. Discovery exact-phrase "standard time" +
  Sudan, 1930-1931: 0 records (weak negative only; catalogue
  descriptions are subseries-level).
- Sudan Memory press route CLOSED: all 7 newspapers-collection pages
  inspected live (185 items). Sudan Times items are only No. 301
  (11 Oct 1906, banner), No. 414 (2 Dec 1907), No. 1556 (26 Mar 1919),
  and a separate low-numbered 1956 run (No. 67, 3 Jan 1956 to No. 334,
  20 Dec 1956). NO Dec 1930-Jan 1931 issue; early run does not extend
  past 26 Mar 1919 in this listing. Sudan Herald: site search "No
  results found"; Hadarat al-Sudan: exact-phrase and "Hadarat" alone
  "No results found" (unquoted 9,084 is OR-matching). No labelled OCR
  full-text search exists (title/issue browsing + metadata facets
  only; issue viewer shows scanned image + metadata only). The Sudan
  Times dating conflict dissolves: the early paper (by 1906 to at
  least Mar 1919) is distinct from the 1955 paper; Stanford's
  "1914-1956" endpoints match other titles on the same mixed first
  page. Titles publishing across the window but with no digitised
  window issue anywhere: Sudan Herald/Daily Herald (Durham cuttings
  leave Dec 1930-Jan 1931 as a gap), Hadarat al-Sudan (Durham holds
  one complete copy, 12 Aug 1933, only), Al-Sudan (1903-1941).
- Pass C: CRL public per-issue records opened (record/556342 for
  1931-07-15; record/556350 for 1932-01-15 No. 556, OCLC 915628762);
  Title Digital Holding Range "Mar 7, 1899-1908; Feb 6, 1912;
  1914-June 15, 1986; 1987" -- and CRL's description states it is
  based on LLMC Digital, so CRL and LLMC are the same digitisation
  stream, not independent holdings. OCR caution confirmed live: the
  No. 549 July 1931 issue is indexed as "No. 649, 15th Juty, 1931".
  LLMC has no public Sudan title list (front door HTTP 403 on text
  fetch; browse inside subscription). Sudan Almanac 1931: attested
  only by the Tufts bibliography run list (War Office, HMSO, 1899,
  1912, 1921, 1928-31, 1939-40); no copy, shelfmark, or digitised
  copy located; Durham holds 1930 and 1938 only (no shelfmark
  stated); War Office vs Survey Department lineage unresolved. A
  Gazette Index volume exists for at least 1914, but no 1931 index
  was located; evidence leans to no separate annual index.

ENCODED: mop-up-105 addendum appended to the 1930-12-31 rows of the 5
Sudan/South Sudan cities + 3 new registry sources (TNA FO 867,
Sudan Memory newspapers, CRL Sudan Gazette). No new rows, no
deletions, no value/certainty changes. Seed instants unchanged.
Next, in order: (1) FO 867/16-17 Council Minutes inspection (Kew
reading room or copy request); (2) SAD.983/9/1 Hill rule book
contents; (3) one Durham enquiry (Almanac 1931 holding + shelfmark;
bound 1931 Gazette volume index question).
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
    " Mop-up-105 addendum (2026-10-26): two mop-up-104 open items "
    "CLOSED, one with a correction. (1) TNA FO 867/43 EXISTS -- "
    "mop-up-104's 'not found on Discovery' was a search failure, "
    "not an absence. Discovery (C1368494): Sudan: Government "
    "Gazettes, 1930-1932, Open Document, NOT digitised (Kew "
    "reading room or request-a-copy). This corrects the inference "
    "that Johnson cited a boundary dossier: Gazette No. 546 "
    "(15 May 1931, boundary notice p. 115) sits inside /43's span. "
    "But /43 adds no new gazette content: its issues were already "
    "swept via Durham/CRL Nov 1930-Dec 1931 at contents and "
    "grouped-notice level. The newly identified unread primary "
    "vehicle is FO 867/16 (Governor-General's Council Minutes, "
    "1930) and FO 867/17 (same, 1931), also not digitised -- if "
    "the adoption was a Council act rather than a gazetted notice. "
    "FO 867/63 is a 1939-1950 Index only, so no 1931 index piece "
    "exists at TNA. Discovery exact-phrase 'standard time' + "
    "Sudan, 1930-1931: 0 records (weak negative only; catalogue "
    "descriptions are subseries-level). (2) Sudan Memory press "
    "route CLOSED: all 7 newspapers-collection pages inspected "
    "live (185 items). Sudan Times items are only No. 301 "
    "(11 Oct 1906), No. 414 (2 Dec 1907), No. 1556 (26 Mar 1919), "
    "and a separate low-numbered 1956 run (No. 67, 3 Jan 1956 to "
    "No. 334, 20 Dec 1956). NO Dec 1930-Jan 1931 issue; early run "
    "does not extend past 26 Mar 1919 in this listing. Sudan "
    "Herald: site search 'No results found'; Hadarat al-Sudan: "
    "exact-phrase and 'Hadarat' alone 'No results found'. No "
    "labelled OCR full-text search (title/issue browsing + "
    "metadata facets only). The Sudan Times dating conflict "
    "dissolves: the early paper is distinct from the 1955 paper; "
    "Stanford's '1914-1956' endpoints match other titles on the "
    "same mixed first page. (3) CRL public per-issue records "
    "opened (1931-07-15; 1932-01-15 No. 556, OCLC 915628762); "
    "holding range 'Mar 7, 1899-1908; Feb 6, 1912; 1914-June 15, "
    "1986; 1987' -- CRL's description is based on LLMC Digital, "
    "so CRL and LLMC are the same digitisation stream, not "
    "independent holdings. OCR caution confirmed live: No. 549 "
    "July 1931 is indexed as 'No. 649, 15th Juty, 1931'. LLMC has "
    "no public Sudan title list. Sudan Almanac 1931 attested "
    "only by the Tufts bibliography run list; no copy, shelfmark, "
    "or digitised copy located; Durham holds 1930 and 1938 only. "
    "A Gazette Index volume exists for at least 1914, but no "
    "1931 index was located. The seed instant (midnight old-LMT "
    "vs midnight new-time) stays undecided."
)

NEW_SOURCES = {
    "src_mop105_tna_fo867": {
        "id": "src_mop105_tna_fo867",
        "title": "The National Archives (UK), Discovery: FO 867, Anglo-Egyptian Sudan (1903-1971), incl. FO 867/43 Sudan: Government Gazettes 1930-1932 and FO 867/16-17 Governor-General's Council Minutes 1930/1931",
        "url": "https://discovery.nationalarchives.gov.uk/details/r/C8166",
        "license": "Public records catalogue (facts cited; no prose copied)",
        "attribution": "The National Archives, Kew",
        "note": "Mop-up-105 (2026-10-26, live browser): series FO 867 verified (104 files/volumes; minutes of Governor-General's Committee, Darfur-Wadi boundary papers, Sudan Government Gazettes from 1903). FO 867/43 (details/r/C1368494) = Sudan: Government Gazettes, 1930-1932, Open Document, NOT digitised (Kew reading room or request-a-copy); detail page heading 'This record has no title' (title only at subseries level). FO 867/16 = Council Minutes 1930; FO 867/17 = Council Minutes 1931 (details/r/C1368468, also not digitised). FO 867/63 = 1939-1950 Index only. Discovery exact-phrase 'standard time' + Sudan, 1930-1931: 0 records. Corrects mop-up-104: /43 was not absent from Discovery.",
    },
    "src_mop105_sudanmemory_newspapers": {
        "id": "src_mop105_sudanmemory_newspapers",
        "title": "Sudan Memory, Newspapers collection (National Records Office, Khartoum digitisation)",
        "url": "https://sudanmemory.org/collections/national-record-office/newspapers/",
        "license": "Public-domain newspapers (1906-1956 issues); facts cited, no prose copied",
        "attribution": "Sudan Memory / National Records Office, Khartoum",
        "note": "Mop-up-105 (2026-10-26, live browser): all 7 collection pages inspected (185 items). Sudan Times items: No. 301 (11 Oct 1906), No. 414 (2 Dec 1907), No. 1556 (26 Mar 1919), plus a separate low-numbered 1956 run (No. 67, 3 Jan 1956 to No. 334, 20 Dec 1956). NO Dec 1930-Jan 1931 issue; early run does not extend past 26 Mar 1919 in this listing. Sudan Herald: site search 'No results found'; Hadarat al-Sudan: exact-phrase and 'Hadarat' alone 'No results found'. No labelled OCR full-text search (title/issue browsing + metadata facets only; issue viewer shows scanned image + metadata only). Press route at Sudan Memory CLOSED.",
    },
    "src_mop105_crl_sudan_gazette": {
        "id": "src_mop105_crl_sudan_gazette",
        "title": "Center for Research Libraries Digital Collections: Sudan Government Gazette (per-issue records; OCLC 915628762)",
        "url": "https://digitalcollections.crl.edu/record/556342",
        "license": "Public-domain government gazette; facts cited, no prose copied",
        "attribution": "Center for Research Libraries",
        "note": "Mop-up-105 (2026-10-26): public per-issue records opened (record/556342 for 1931-07-15; record/556350 for 1932-01-15 No. 556). Title Digital Holding Range: 'Mar 7, 1899-1908; Feb 6, 1912; 1914-June 15, 1986; 1987.' CRL description states it is based on LLMC Digital (viewed 4 Aug 2015) -- CRL and LLMC are the same digitisation stream, not independent holdings. OCR caution confirmed live: the No. 549 July 1931 issue is indexed as 'No. 649, 15th Juty, 1931'; search CRL by record ID/date, never by OCR number alone.",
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
        if "Mop-up-105" not in row["note"]:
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
    json.dump(reg, open(REGISTRY, "w"), indent=2, ensure_ascii=False)
    assert len(reg) == reg_before + 3
    regenerate_attributions(DB)
    print(f"cities before={before} after={after} rows_updated={updated} "
          f"registry {reg_before}->{len(reg)}")


if __name__ == "__main__":
    main()
