#!/usr/bin/env python3
"""Mop-up-106 encoder (2026-10-27): Sudan 1931 standard-time adoption
(bank item t9b-m4-sudan-1931; priority continuation of mop-up-105).

RESULT: seed instant STILL UNDECIDED, but the FO 867 piece list is now
COMPLETE and the Durham/Almanac routes are narrowed to named items.
Three research passes (findings only, hidden_files/mop106-A/B/C-
findings.json) + 1 live-browser session (TNA Discovery, read-only,
no sign-in/payment/contact):

- TNA Discovery live browse (2026-10-27): FO 867 series (C8166,
  Anglo-Egyptian Sudan, 1903-1971, 104 files/volumes) piece list
  COMPLETE for the six pieces in scope. Council Minutes
  subseries: /15 = C1368466 (1929), /16 = C1368467 (1930),
  /17 = C1368468 (1931, confirmed), /18 = C1368469 (1932-1933).
  Gazettes subseries: /43 = C1368494 (1930-1932, confirmed),
  /44 = C1368495 (1933). Piece-level heading is "This record has
  no title" with "Description available at other catalogue level"
  for all six -- titles live at subseries level only. NONE is
  digitised ("This record has not been digitised and cannot be
  downloaded"); access is Kew reading room (advance order +
  reader's ticket) or a copy quotation. This CONFIRMS pass A's
  carried-forward /16 identification with a live C-number
  (C1368467); pass A itself could not re-verify Discovery detail
  pages by text fetch (empty/HTTP 202). The decisive unread
  vehicles remain /16 (Dec 1930 minutes) and /17 (Jan 1931
  minutes), if the adoption was a Council act.
- Durham catalogue (pass B): SAD.983/9/1 FOUND in full -- Sudan
  Government Railways general rule book (Sudan Railways, Atbara,
  1931), with annotations, inserts and additions by Hill
  (GB-0033-SAD.983/9/1), not digitised. It postdates the undecided
  instant and its catalogue description states NO time content,
  so it is at best post-adoption evidence (unless an insert is
  earlier). Sudan Almanac 1930 and 1938 confirmed via the Porter
  papers (separated printed material, no SAD shelfmark; integrated
  into Durham printed collections / Discover); 1931 NOT found in
  indexed Durham catalogue texts (honest negative). No bound
  1931 Gazette volume, issue range, shelfmark, or 1931 index
  surfaced. No enquiry, copy request, or form submitted.
- Almanac copy hunt (pass C): Tufts attestation confirmed verbatim
  (Johnson, Southern Sudan Boundaries Background Paper, 27 Aug
  2007: War Office Sudan Almanac series incl. 1928-31) but it
  names no library or shelfmark. Strongest lead, NOT a confirmed
  copy: Sudan Studies No. 13 (Jan 1993) states Palace Green holds
  Almanac copies 1885 to 1970-71, with early citations only in
  older sheaf catalogues, not the computer database. No 1931
  record found via public web search in WorldCat, LC, BL, SOAS,
  SOLO, or iDiscover (interactive searches remain open leads,
  not proof of non-holding). Residual evidence: NBS Circular 399
  (15 Sep 1932) confirms post-adoption +2:00 (30E meridian) but
  its Remarks column is blank, so it cannot discriminate the two
  candidate instants.

ENCODED: mop-up-106 addendum appended to the 1930-12-31 rows of
the 5 Sudan/South Sudan cities + 4 new registry sources (Durham
Hill rule book, NBS Circular 399, Johnson/Tufts attestation,
Sudan Studies 13) + mop-up-106 note appended to the existing
src_mop105_tna_fo867 registry entry (piece list now complete).
No new rows, no deletions, no value/certainty changes. Seed
instants unchanged.
Next, in order: (1) interactive Durham Discover search for
"Sudan Almanac 1931" / "Sudan Government Gazette 1931" (shelfmarks
+ digitised links); (2) Durham enquiry (draft questions only:
SAD.983/9/1 time content; bound 1931 Gazette volume/index;
Almanac 1931 holding); (3) FO 867/16-17 inspection (Kew visit,
independent researcher, or TNA page check narrowed to Dec 1930 /
Jan 1931 minutes); (4) SAD.969/13/28-30 (Hill 1929-1930 revised
rule-book correspondence) as a pre-1931 edition trail.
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
    " Mop-up-106 addendum (2026-10-27): seed instant STILL "
    "UNDECIDED (1930-12-31T21:49:52Z midnight old-LMT vs "
    "1930-12-31T22:00:00Z midnight new-time), but the TNA FO 867 "
    "piece list is now COMPLETE (live Discovery browse, "
    "read-only). Council Minutes subseries: /15 = C1368466 "
    "(1929), /16 = C1368467 (1930), /17 = C1368468 (1931, "
    "confirmed), /18 = C1368469 (1932-1933). Gazettes "
    "subseries: /43 = C1368494 (1930-1932, confirmed), /44 = "
    "C1368495 (1933). Piece-level heading is 'This record has "
    "no title' with 'Description available at other catalogue "
    "level' for all six -- titles live at subseries level only. "
    "NONE is digitised ('This record has not been digitised "
    "and cannot be downloaded'); access is Kew reading room "
    "(advance order + reader's ticket) or a copy quotation. "
    "This confirms pass A's carried-forward /16 identification "
    "with a live C-number (C1368467); pass A itself could not "
    "re-verify Discovery detail pages by text fetch. The "
    "decisive unread vehicles remain /16 (Dec 1930 minutes) "
    "and /17 (Jan 1931 minutes), if the adoption was a Council "
    "act. Durham: SAD.983/9/1 FOUND in full -- Sudan Government "
    "Railways general rule book (Sudan Railways, Atbara, 1931), "
    "with annotations, inserts and additions by Hill "
    "(GB-0033-SAD.983/9/1), not digitised; it postdates the "
    "undecided instant and its catalogue description states NO "
    "time content, so it is at best post-adoption evidence. "
    "Sudan Almanac 1930 and 1938 confirmed via the Porter "
    "papers (separated printed material, no SAD shelfmark); "
    "1931 NOT found in indexed Durham catalogue texts. No bound "
    "1931 Gazette volume, issue range, shelfmark, or 1931 index "
    "surfaced. Almanac 1931 copy hunt: Tufts attestation "
    "confirmed verbatim (Johnson 2007: War Office Sudan Almanac "
    "series incl. 1928-31) but names no library or shelfmark; "
    "strongest lead, NOT a confirmed copy, is Sudan Studies "
    "No. 13 (Jan 1993): Palace Green holds Almanac copies 1885 "
    "to 1970-71, early citations only in older sheaf catalogues. "
    "NBS Circular 399 (15 Sep 1932) confirms post-adoption "
    "+2:00 (30E meridian) but its Remarks column is blank, so "
    "it cannot discriminate the two candidate instants. Row "
    "stays estimated; no enquiry, copy request, or form was "
    "submitted by any pass."
)

NEW_SOURCES = {
    "src_mop106_durham_hill_rulebook": {
        "id": "src_mop106_durham_hill_rulebook",
        "title": "Durham University Library, Catalogue of the papers of R.L. Hill: SAD.983/9/1, Sudan Government Railways general rule book (Sudan Railways, Atbara, 1931), with annotations, inserts and additions by Hill",
        "url": "https://collections.durham.ac.uk/schmit/ark:/32150/s13r074t98s.pdf",
        "license": "Durham catalogue text (facts cited); item itself unpublished archival material, not digitised",
        "attribution": "Durham University Library, Archives and Special Collections",
        "note": "Mop-up-106 (2026-10-27): catalogue entry read in full -- 'Sudan Government Railways: general rule book, (Sudan Railways, Atbara, 1931), with annotations, inserts and additions by Hill' (GB-0033-SAD.983/9/1; section 14 Printed material of the Hill collection). Catalogue description gives NO time, standard-time or timetable content, NO chapter/page detail, and NO digitisation link. Dated 1 May 1931, after the undecided 1930-12-31 adoption instant: at best post-adoption evidence unless an insert/addition is earlier. Search-room inspection at Barker Research Library, Palace Green, by appointment; digital-copy purchase via enquiry only; nothing submitted.",
    },
    "src_mop106_nbs_circular399": {
        "id": "src_mop106_nbs_circular399",
        "title": "U.S. National Bureau of Standards Circular 399, Standard Time Throughout the World (issued 15 September 1932), Table 2, Sudan row",
        "url": "https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular399.pdf",
        "license": "Public domain (US government work)",
        "attribution": "National Bureau of Standards",
        "note": "Mop-up-106 (2026-10-27): Sudan row confirms the post-adoption state only -- standard meridian 30E, 2 hours fast of Greenwich (Washington noon = 7 p.m. Sudan time). Remarks column for Sudan is BLANK (no adoption date, unlike e.g. Turkey/Spain rows), so the circular cannot discriminate the two candidate instants (1930-12-31T21:49:52Z vs 1930-12-31T22:00:00Z). No Khartoum city entry appears.",
    },
    "src_mop106_johnson_tufts_almanac": {
        "id": "src_mop106_johnson_tufts_almanac",
        "title": "Douglas H. Johnson, Southern Sudan Boundaries: Background Paper (27 August 2007), Sources Consulted (a) -- War Office Sudan Almanac series attestation",
        "url": "https://dl.tufts.edu/downloads/rb68xq10d?filename=s4655s91f.pdf",
        "license": "Bibliography entry only (licence not stated on the PDF); research lead only, not a holding and not data",
        "attribution": "Tufts University Digital Collections (host)",
        "note": "Mop-up-106 (2026-10-27): verbatim -- 'War Office, Sudan Almanac (London: HMSO), 1899, 1912, 1921, 1928-31, 1939-40'. Attests that 1928-31 editions existed and were consulted for that report; names no library, shelfmark, or copy, and does not state where Johnson consulted them. Do NOT cite as a 1931 holding.",
    },
    "src_mop106_sudan_studies_13": {
        "id": "src_mop106_sudan_studies_13",
        "title": "Sharkey, 'Beyond the Sudan Archive', Sudan Studies No. 13 (January 1993), pp. 10-19 -- Palace Green Almanac run statement",
        "url": "https://dev.sssuk.org/sites/default/files/sudanStudies/SS13.pdf",
        "license": "CC BY-NC-ND 3.0 Unported (as printed in the issue); general lead only, not a catalogue entry",
        "attribution": "Sudan Studies Society of the UK",
        "note": "Mop-up-106 (2026-10-27): 'Copies of the Sudan Almanac from 1885 up to 1970-71 are also housed here' (Palace Green), with the warning that 'Citations for Palace Green Library's early books are generally not yet available on the library computer database' and precise references live in older sheaf catalogues for rare Oriental Books. A 1931 volume falls inside the attested run dates, but this pass did NOT verify that the 1931 volume itself survives in that run, nor its shelfmark. Strongest copy lead, NOT a confirmed copy.",
    },
}

FO867_NOTE_ADDENDUM = (
    " Mop-up-106 addendum (2026-10-27, live Discovery browse): "
    "FO 867 piece list now COMPLETE for the six pieces in scope. "
    "Council Minutes subseries (browse C35196): /15 = C1368466 "
    "(1929), /16 = C1368467 (1930), /17 = C1368468 (1931), /18 = "
    "C1368469 (1932-1933). Gazettes subseries (browse C35197): "
    "/43 = C1368494 (1930-1932), /44 = C1368495 (1933). All six "
    "pieces: heading 'This record has no title', description "
    "'Description available at other catalogue level', Held by "
    "The National Archives, Kew, Legal status Public Record(s), "
    "Closure status Open Document, Open Description, and 'This "
    "record has not been digitised and cannot be downloaded' -- "
    "access via Kew advance order + reader's ticket or a copy "
    "quotation; no copy requested. Series browse: "
    "discovery.nationalarchives.gov.uk/browse/r/h/C8166."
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
        if "Mop-up-106" not in row["note"]:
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
    if "Mop-up-106" not in fo["note"]:
        fo["note"] += FO867_NOTE_ADDENDUM
    json.dump(reg, open(REGISTRY, "w"), indent=2, ensure_ascii=False)
    assert len(reg) == reg_before + 4
    regenerate_attributions(DB)
    print(f"cities before={before} after={after} rows_updated={updated} "
          f"registry {reg_before}->{len(reg)}")


if __name__ == "__main__":
    main()
