#!/usr/bin/env python3
"""Mop-up-110 encoder (2026-10-27): Sudan 1931 standard-time adoption
(bank item t9b-m4-sudan-1931; priority continuation of mop-up-109).

RESULT: the FO 867 Council Minutes lead graduates from unverified
to catalogue-confirmed, and the African World citation is
rehabilitated -- but no sourced hour/date for the +2 switch is
found, so no transition row changes.

- (1) FO 867/16-17 CONFIRMED BY LIVE DISCOVERY READ (read-only;
  no enquiry, copy order, or form submitted): FO 867/16 =
  Governor-General's Council Minutes of proceedings, covering
  dates 1930; FO 867/17 = same subseries, 1931; both "Open
  Document, Open Description", Public Record(s), held at Kew,
  and "not been digitised and cannot be downloaded". The
  decisive inspection is now precisely targeted: read /17
  (1931) and /16 (late 1930) at Kew or by copy quotation for
  any standard-time minute. Neighbouring pieces: /14 and /15
  are 1929 Council Minutes; /18 is 1932-1933. FO 867/43 =
  "Sudan: Government Gazettes", 1930-1932, also Open and not
  digitised -- an alternative inspection copy for SGG No. 541.
- (2) SGG No. 541 STILL UNLOCATED: no catalogue record,
  contents listing, or PDF surfaced (CRL, Durham, Sudan
  Memory, general search). DATE DEDUCTION (not a fact):
  cross-references give No. 543 = 15 Mar 1931, No. 544 =
  15 Apr 1931, No. 546 = 15 May 1931, No. 556 = 15 Jan 1932,
  so monthly cadence implies No. 541 = 15 Jan 1931, NOT the
  mop-up-4 note's 17 Jan -- verify from the issue itself
  before citing any date. Nos. 539/540 are the two numbers
  between No. 538 (15 Dec 1930) and 541 and may be
  supplements/special issues; a time notice could sit in one
  of them. CRL records are bound volumes (record 556342
  covers both No. 549 and No. 649), so future passes must
  search CRL by title/date and then find the file within the
  volume -- never guess a record ID from neighbouring numbers.
- (3) AFRICAN WORLD CITATION REHABILITATED (supersedes the
  mop-up-109 downgrade as to the citation's existence/date,
  NOT as to its content): the London weekly The African World
  and Cape-Cairo Express ran 1902-1944 (Lindner, Leiden UP
  2025, open-access); its Saturday weekly cadence, 13-issue
  volumes, and six cited issue/date/volume anchors project
  No. 1476 / Vol. 114 to Saturday 21 February 1931 exactly.
  The "1905-1913" range in library guides is Gale NCCO's
  DIGITISED coverage only, not the run (1921 and 1926 issues
  independently attested). The 21 Feb 1931 issue itself,
  its p. 181, and the review's subject remain UNSIGHTED.
- (4) SAD.969/13/28-30 DEPRIORITISED: Durham catalogue
  re-read firsthand -- the letters concern PUBLICATION of a
  revised General Rule Book (correspondence with the
  Controller of Stores = printing/distribution logistics),
  state no time content, and bracket Feb 1929-Jul 1930,
  predating the seed instant. Not digitised (no digitised-
  material link in the catalogue). If ever pursued, target
  the revised Rule Book itself, not these letters.
- (5) 1931 SUDAN ALMANAC MANIFEST NOT IDENTIFIED: no 1931
  issue, manifest, or Durham catalogue entry surfaced by
  public web search -- a search negative only, since
  Durham Discover is not web-indexed for this title.
  (Mop-up-107 already established Durham holds the 1931
  issue: serial record 'Sudan almanac', manifest
  t1m9593tv50j.) The live check should use that Discover
  route, not web search, and read its own canvas sequence
  (January spread, notes statement, whole-volume check for
  an 'Astronomical Calculations' heading, possible
  January 1932 section). PROVENANCE FLAG: the 1930 Almanac
  manifest id t2mbz60cw68g carried in recent briefs appears
  in NO prior findings file (it is documented only at
  changelog level, CHANGELOG 0.148.0, mop-up-108).
- (6) TZDATA FRAMING RE-VERIFIED FIRSTHAND (tzdata 2024b
  africa file, OpenJDK mirror): no Sudan comment on the
  1931 change; the zone line is the bare
  '2:10:08 - LMT 1931'; the file header assigns otherwise-
  unspecified pre-1991 data to Shanks (6th ed.), which the
  header itself warns "contains many errors and cites no
  sources". The seed hour stays a tzcode rendering artefact.

ENCODED: mop-up-110 addendum appended to the 1930-12-31 rows
of the 5 Sudan/South Sudan cities + 4 new registry sources
(FO 867/16, FO 867/17, FO 867/43, Lindner African World
chapter) + a mop-up-110 correction note appended to the
existing African World review-lead entry. No new rows, no
deletions, no value/certainty changes. Seed instants
unchanged (chain continuity).
Next, in order: (1) FO 867/17 (1931) + /16 (1930) Council
Minutes inspection at Kew / by copy quotation -- the
decisive read, now precisely targeted; (2) locate and read
SGG No. 541 itself (CRL title/date search, then the file
within its bound volume; Durham catalogue second route),
verifying its cover date and checking Nos. 539/540 if 541
has no time notice; (3) locate the 21 Feb 1931 African
World issue (No. 1476, Vol. 114) and read p. 181; (4)
1931 Sudan Almanac remaining pages via the mop-up-107
Discover manifest route (t1m9593tv50j) -- NOT a fresh
holding search: mop-up-107 already established the
holding; mop-up-110's web-search negative does not
overturn it; (5) SAD.969/13/28-30 inspection
only if the above fail (low priority).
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
    " Mop-up-110 addendum (2026-10-27): (1) FO 867/16-17 "
    "COUNCIL MINUTES CONFIRMED BY LIVE DISCOVERY READ "
    "(read-only; no enquiry, copy order, or form submitted): "
    "FO 867/16 = Governor-General's Council Minutes of "
    "proceedings, 1930; FO 867/17 = same subseries, 1931; "
    "both 'Open Document, Open Description', Public "
    "Record(s), held at Kew, 'not been digitised and cannot "
    "be downloaded' -- inspection is by Kew visit or copy "
    "quotation, neither requested. The decisive read is now "
    "precisely targeted: /17 (1931) and /16 (late 1930) for "
    "any standard-time minute. FO 867/43 = 'Sudan: "
    "Government Gazettes', 1930-1932, also Open and not "
    "digitised -- an alternative inspection copy for SGG "
    "No. 541. (2) SGG No. 541 STILL UNLOCATED (no catalogue "
    "record, contents listing, or PDF surfaced); DATE "
    "DEDUCTION, NOT A FACT: No. 543 = 15 Mar 1931, No. 544 "
    "= 15 Apr 1931, No. 546 = 15 May 1931, No. 556 = "
    "15 Jan 1932 imply No. 541 = 15 Jan 1931 by monthly "
    "cadence, NOT the mop-up-4 note's 17 Jan -- verify "
    "from the issue itself before citing any date. "
    "Nos. 539/540 (between No. 538, 15 Dec 1930, and 541) "
    "may be supplements; CRL records are bound volumes "
    "(556342 covers Nos. 549 and 649), so search CRL by "
    "title/date, never guess a record ID. (3) AFRICAN "
    "WORLD CITATION REHABILITATED (supersedes the "
    "mop-up-109 downgrade as to existence/date, NOT "
    "content): The African World and Cape-Cairo Express ran "
    "1902-1944 (Lindner, Leiden UP 2025); Saturday weekly "
    "cadence + 13-issue volumes + six cited anchors project "
    "No. 1476 / Vol. 114 to Saturday 21 February 1931 "
    "exactly; '1905-1913' is Gale NCCO digitised coverage "
    "only. The 21 Feb 1931 issue, its p. 181, and the "
    "review's subject remain UNSIGHTED. (4) "
    "SAD.969/13/28-30 DEPRIORITISED: publication-logistics "
    "letters (Controller of Stores), no time content "
    "stated, bracket Feb 1929-Jul 1930 predates the seed "
    "instant, not digitised; target the Rule Book itself "
    "if ever pursued. (5) 1931 SUDAN ALMANAC MANIFEST NOT "
    "IDENTIFIED (search negative only -- Discover is not "
    "web-indexed for this title); PROVENANCE FLAG: the "
    "1930 manifest id t2mbz60cw68g carried in recent "
    "briefs appears in NO prior findings file (it is "
    "documented only at changelog level, CHANGELOG "
    "0.148.0, mop-up-108). (6) TZDATA FRAMING "
    "RE-VERIFIED "
    "FIRSTHAND (tzdata 2024b africa file): no Sudan "
    "comment on the 1931 change; bare '2:10:08 - LMT "
    "1931'; header defaults pre-1991 data to Shanks "
    "('many errors, cites no sources'). Row stays "
    "estimated; instant unchanged for chain continuity. "
    "Still open, in order: (1) FO 867/17 + /16 inspection "
    "(Kew / copy quotation); (2) SGG No. 541 itself "
    "(CRL title/date search; then Nos. 539/540); "
    "(3) African World 21 Feb 1931 issue, p. 181; "
    "(4) 1931 Sudan Almanac remaining pages via the "
    "mop-up-107 Discover manifest route (t1m9593tv50j); "
    "(5) SAD.969/13/28-30 (low priority)."
)

AFRICAN_WORLD_NOTE = (
    " Mop-up-110 correction (2026-10-27): the mop-up-109 "
    "downgrade is SUPERSEDED as to the citation's "
    "existence/date (NOT as to its content). The "
    "periodical is The African World and Cape-Cairo "
    "Express, London weekly, 1902-1944 (Lindner, Leiden "
    "UP 2025, open-access); Saturday weekly cadence + "
    "13-issue volumes + six cited issue/date/volume "
    "anchors project No. 1476 / Vol. 114 to Saturday "
    "21 February 1931 exactly, so 'Feb 1931, Vol. 114 "
    "(1476), p. 181' is internally exact. The '1905-1913' "
    "range is Gale NCCO digitised coverage only (1921 "
    "and 1926 issues independently attested). The issue "
    "itself, its p. 181, and the review's subject remain "
    "UNSIGHTED -- do not cite it for any time fact until "
    "read."
)

NEW_SOURCES = {
    "src_mop110_tna_fo867_16": {
        "id": "src_mop110_tna_fo867_16",
        "title": "The National Archives (UK), Discovery: FO 867/16, Anglo-Egyptian Sudan, Governor-General's Council Minutes of proceedings, 1930",
        "url": "https://discovery.nationalarchives.gov.uk/details/r/C1368467",
        "license": "TNA catalogue record (facts cited; no prose copied)",
        "attribution": "The National Archives, Kew (Discovery catalogue)",
        "note": "Mop-up-110 (2026-10-27, live Discovery read, read-only; no enquiry, copy order, or form submitted): record title 'This record has no title'; covering dates '1930'; description 'Description available at other catalogue level'; 'Open Document, Open Description'; Legal status Public Record(s); held by The National Archives, Kew; 'This record has not been digitised and cannot be downloaded' -- inspection by Kew visit (reader's ticket, advance order) or copy quotation, neither requested. Search-result context places it under the subseries 'Governor-General's Council Minutes of proceedings'. The 1930 Council Minutes volume: read it (with /17) for any late-1930 standard-time minute.",
    },
    "src_mop110_tna_fo867_17": {
        "id": "src_mop110_tna_fo867_17",
        "title": "The National Archives (UK), Discovery: FO 867/17, Anglo-Egyptian Sudan, Governor-General's Council Minutes of proceedings, 1931",
        "url": "https://discovery.nationalarchives.gov.uk/details/r/C1368468",
        "license": "TNA catalogue record (facts cited; no prose copied)",
        "attribution": "The National Archives, Kew (Discovery catalogue)",
        "note": "Mop-up-110 (2026-10-27, live Discovery read, read-only; no enquiry, copy order, or form submitted): record title 'This record has no title'; covering dates '1931'; description 'Description available at other catalogue level'; 'Open Document, Open Description'; Legal status Public Record(s); held by The National Archives, Kew; 'This record has not been digitised and cannot be downloaded' -- inspection by Kew visit (reader's ticket, advance order) or copy quotation, neither requested. Search-result context places it under the subseries 'Governor-General's Council Minutes of proceedings'. The 1931 Council Minutes volume: THE decisive inspection target for a 1931 standard-time minute, if the adoption was a Council act.",
    },
    "src_mop110_tna_fo867_43": {
        "id": "src_mop110_tna_fo867_43",
        "title": "The National Archives (UK), Discovery: FO 867/43, Sudan: Government Gazettes, 1930-1932",
        "url": "https://discovery.nationalarchives.gov.uk/details/r/C1368494",
        "license": "TNA catalogue record (facts cited; no prose copied)",
        "attribution": "The National Archives, Kew (Discovery catalogue)",
        "note": "Mop-up-110 (2026-10-27, live Discovery read via the FO 867 browse listing): 'Sudan: Government Gazettes', 1930-1932, description 'Description available at other catalogue level'; 'Open Document, Open Description'; 'has not been digitised and cannot be downloaded' -- inspection by Kew visit or copy quotation, neither requested. Alternative inspection copy for Sudan Government Gazette No. 541 (Jan 1931) alongside the CRL/Durham copies; not a Jan-1931-only volume. The FO 867 series record (C8166) describes the series as 'records relating to the administration of Anglo-Egyptian Sudan', comprising Governor-General's Committee minutes, Darfur-Wadi boundary papers, and Sudan Government Gazettes from 1903 (104 files and volumes).",
    },
    "src_mop110_lindner_african_world": {
        "id": "src_mop110_lindner_african_world",
        "title": "Ulrike Lindner, chapter on The African World and Cape-Cairo Express, in Knowledge in Modern Transimperial History (Leiden University Press, 2025), open-access edition",
        "url": "https://library.ncdsmil.edu.gh/ncds-ebooks/111761.pdf",
        "license": "Open-access edition, CC BY-NC-ND 4.0 (secondary scholarly source; research lead only, no prose copied)",
        "attribution": "Leiden University Press (open-access chapter)",
        "note": "Mop-up-110 (2026-10-27, chapter read firsthand): The African World and Cape-Cairo Express was a London weekly illustrated newspaper, founded/chief-edited by Leo Weinthal, begun 1902, run stated 1902-1944; 'one volume comprised twelve to thirteen issues in three months'; first-anniversary editorial 14 Nov 1903. Six cited issue/date/volume anchors (14 Nov 1903 No. 53 Vol. 5; 6 Feb 1904 No. 65 Vol. 5; 12 Aug 1905 No. 144 Vol. 12; 10 Feb 1906 No. 170 Vol. 14; 24 Feb 1906 No. 172 Vol. 14; 21 Nov 1908 No. 315 Vol. 25) are all Saturdays, all consistent with a strict weekly cadence and 13-issue volumes (No. 65 to No. 172 = exactly 107 issues over exactly 107 weeks; No. 1 back-calculates to 15 Nov 1902), projecting No. 1476 / Vol. 114 to Saturday 21 February 1931 exactly. Used ONLY to rehabilitate the Feb 1931 review citation's existence/date; the 21 Feb 1931 issue, its p. 181, and the review's subject remain unsighted. Gale NCCO's '1905-1913' span is digitised coverage only, not the run.",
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
        if "Mop-up-110" not in row["note"]:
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
    aw = reg["src_mop107_african_world_review_lead"]
    if "Mop-up-110" not in aw["note"]:
        aw["note"] += AFRICAN_WORLD_NOTE
    json.dump(reg, open(REGISTRY, "w"), indent=2, ensure_ascii=False)
    assert len(reg) == reg_before + 4
    regenerate_attributions(DB)
    print(f"cities before={before} after={after} rows_updated={updated} "
          f"registry {reg_before}->{len(reg)}")


if __name__ == "__main__":
    main()
