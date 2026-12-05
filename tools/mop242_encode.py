#!/usr/bin/env python3
"""Mop-up-242 encoder (mop-241 AOF follow-through, 2026-11-12/13).

Headlines (all primary/PD/facts-only; 2 text-tier passes + 1 parent live-browser
session, 3 legs):
  - WESTERN-NIGER BRACKET NARROWED TO (1970-04, 1970-09] — a five-month window.
    BNA 1971 ('Corrected to April 1969') and BNA 1972 ('Corrected to April 1970')
    both name 'Niger' EXPLICITLY in List II at GMT (archive.org OCR text layers,
    read verbatim); BNA 1973 ('Corrected to September 1970') lists 'Niger' in List I
    at +1 ('01', p. 263) and drops it from List II. The +1 digit was first inferred
    (OCR column detachment) and then VERIFIED from the enlarged page image in the
    parent live-browser leg (leaf 265/315). Air Almanac 1970 JA-AP (htid
    uiug.30112106762393, 'Corrected to January 1969', p. A-22 seq 278) and 1971 JA-AP
    (htid uiug.30112106762427, 'Corrected to January 1970', p. A-22 seq 274) both name
    Niger in List II at GMT at page-image grade — independent corroboration of the
    BNA 1971/1972 floor witnesses (their correction dates predate the Apr 1970 floor,
    so they corroborate without advancing it). The seed's Niamey 1960-01-01 GMT->+1
    instant is now contradicted by explicit GMT namings through April 1970 — ten
    years later. Row stays DISPUTED, values unchanged.
  - DAHOMEY BRACKET UNCHANGED (1955-07, 1955-12]: no Aug-Nov 1955 witness found.
    ANA 1956 carries NO standard-times table (whole-volume OCR search; contents page
    leaf 6 unreadable in this scan — caveat, not a gap in the negative). JRASC 1956:
    no standard-time list exists (Vol. 50 index + Sep-Oct 1956 issue searched; the
    Smith/Thomson article ran 1932, 1958, 1970 only). Annuaire 1956: no non-Gallica
    digitised copy (archive.org 0 results; HathiTrust 1956 volume would be
    search-only; Gallica not attempted per block). BNA 1957/1958: NO open copy
    reachable in the text tier (archive.org 1958 scan is controlled-lending only;
    HathiTrust serial record number unrecoverable; Google Books API 429).
    PREMISE CORRECTION: mop-240's 'corrected November 1956' was the AIR ALMANAC
    1958 (htid uiug.30112106762062), NOT BNA 1958 — no BNA 1958 correction date was
    ever established. Extrapolating the 1959-1965 BNA correction-date series puts BNA
    1958 at 'Corrected to December 1955', which would only duplicate the existing
    upper bound; only a November 1955 correction date would narrow the bracket, by
    one month at most.

This run encodes:
  - 12 new registry sources (BNA 1969/1970/1971/1972/1973; Air Almanac 1970 + 1971
    JA-AP; ANA 1956; JRASC 1956 index + Sep-Oct issue; BNA 1958 restricted scan;
    tz-list 1959 ANA quotation);
  - 3 registry note appends (Air Almanac 1969 corroborations; Air Almanac 1957
    bracket-stands note; Air Almanac 1958 premise correction);
  - 3 city-row note enrichments (niamey-ne 1960 disputed row; porto-novo-bj +
    cotonou-bj 1934 no-op rows) — 0 new override rows (bracket moves only; no
    replacement instant is encodable);
  - followup annotations (2 bracket items) + 2 items worked + 3 new followup items;
    research_progress.json completed[] + lock clear;
    CHANGELOG 0.283.0; ATTRIBUTIONS.md regenerated; validate.py afterwards
    (outside this script).
"""
import copy
import json
import os
import sys
from datetime import datetime, timezone

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(DB, "sources", "registry.json")
PROG = os.path.join(DB, "research_progress.json")
CITIES = os.path.join(DB, "data", "cities.json")

reg = json.load(open(REG))
prog = json.load(open(PROG))
cities = json.load(open(CITIES))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
assert n_keys_before == 820 and n_cities_before == 819, (n_keys_before, n_cities_before)
assert n_reg_before == 1964, n_reg_before
assert prog["current"] == "mop-up-242", prog["current"]

reg_before = copy.deepcopy(reg)
cities_before = copy.deepcopy(cities)

# ---------------------------------------------------------------- 1. New registry sources
NEW_SOURCES = {
    "src_mop242_bna_1969": {
        "id": "src_mop242_bna_1969",
        "title": "The Nautical Almanac for the year 1969 (STANDARD TIMES, Corrected to April 1967, pp. 262-265)",
        "url": "https://archive.org/download/nautical-almanac_1969/nautical-almanac_1969_djvu.txt",
        "license": "Public domain — joint H.M. Nautical Almanac Office / U.S. Naval Observatory publication; UK Crown copyright expired (50-year term)",
        "attribution": "H.M. Nautical Almanac Office / U.S. Naval Observatory",
        "note": "Mop-up-242 Pass A (2026-11-13): LABEL-ONLY witness ('W. African Republics', List II p. 264). Niger named nowhere; the GMT group is carried by the bare label, no footnote composition. Per the mop235-B convention it does NOT advance the western-Niger floor. Documents the BNA's own revision: between Apr 1967 and Nov 1967 the table switched from the group label to spelled-out countries. Read from the archive.org OCR text layer; no page image consulted in this pass.",
    },
    "src_mop242_bna_1970": {
        "id": "src_mop242_bna_1970",
        "title": "The Nautical Almanac for the year 1970 (STANDARD TIMES, Corrected to November 1967, pp. 262-265)",
        "url": "https://archive.org/download/nautical-almanac_1970/nautical-almanac_1970_djvu.txt",
        "license": "Public domain — joint H.M. Nautical Almanac Office / U.S. Naval Observatory publication; UK Crown copyright expired (50-year term)",
        "attribution": "H.M. Nautical Almanac Office / U.S. Naval Observatory",
        "note": "Mop-up-242 Pass A (2026-11-13): Niger named EXPLICITLY in List II at GMT, p. 264 ('Great Britain? Ivory Coast Niger Sierra Leone Upper Volta'). Corrected Nov 1967 — predates the Jan 1968 floor, so corroboration only. First BNA edition to spell out the former 'W. African Republics' label. Read from the archive.org OCR text layer.",
    },
    "src_mop242_bna_1971": {
        "id": "src_mop242_bna_1971",
        "title": "The Nautical Almanac for the year 1971 (STANDARD TIMES, Corrected to April 1969, pp. 262-265)",
        "url": "https://archive.org/download/nautical-almanac_1971/nautical-almanac_1971_djvu.txt",
        "license": "Public domain — joint H.M. Nautical Almanac Office / U.S. Naval Observatory publication; UK Crown copyright expired (50-year term)",
        "attribution": "H.M. Nautical Almanac Office / U.S. Naval Observatory",
        "note": "Mop-up-242 Pass A (2026-11-13): Niger named EXPLICITLY in List II at GMT, p. 264. ADVANCES the western-Niger bracket floor (1968-01, ...] -> (1969-04, ...]. Read from the archive.org OCR text layer.",
    },
    "src_mop242_bna_1972": {
        "id": "src_mop242_bna_1972",
        "title": "The Nautical Almanac for the year 1972 (STANDARD TIMES, Corrected to April 1970, pp. 262-265)",
        "url": "https://archive.org/download/nautical-almanac_1972/nautical-almanac_1972_djvu.txt",
        "license": "Public domain — joint H.M. Nautical Almanac Office / U.S. Naval Observatory publication; UK Crown copyright expired (50-year term)",
        "attribution": "H.M. Nautical Almanac Office / U.S. Naval Observatory",
        "note": "Mop-up-242 Pass A (2026-11-13): Niger named EXPLICITLY in List II at GMT, p. 264. ADVANCES the western-Niger bracket floor (1969-04, ...] -> (1970-04, ...]. Read from the archive.org OCR text layer.",
    },
    "src_mop242_bna_1973": {
        "id": "src_mop242_bna_1973",
        "title": "The Nautical Almanac for the year 1973 (STANDARD TIMES, Corrected to September 1970, pp. 262-265)",
        "url": "https://archive.org/details/nautical-almanac_1973/page/n265/mode/2up",
        "license": "Public domain — joint H.M. Nautical Almanac Office / U.S. Naval Observatory publication; UK Crown copyright expired (50-year term)",
        "attribution": "H.M. Nautical Almanac Office / U.S. Naval Observatory",
        "note": "Mop-up-242 Pass A (2026-11-13) + parent live-browser leg 1 (04:23-04:28 UTC): Niger in LIST I (p. 263) and ABSENT from List II (p. 264) — the GMT->+1 move. Gives the western-Niger bracket upper bound 1970-09. Pass A read the OCR text layer; the p. 263 OCR detaches the offset-value column from the names column, so the +1 digit was inferred (neighbours Nigeria 01, Dahomey 01). The parent leg VERIFIED the digit at page-image grade: enlarged crop of leaf 265/315 reads 'Nicobar Islands … 05 30' / 'Niger … 01' / 'Nigeria, Republic of … 01' / 'Norfolk Island … 11 30' — Niger's offset is exactly '01' (+1h, no minutes). List II p. 264 (leaf 267/315) read in full from the image; Niger absent.",
    },
    "src_mop242_air_almanac_1970_jaap": {
        "id": "src_mop242_air_almanac_1970_jaap",
        "title": "The Air Almanac 1970, January-April part (HathiTrust, UIUC copy, htid uiug.30112106762393)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106762393",
        "license": "Public domain — U.S. government publication (U.S. Naval Observatory / H.M. Nautical Almanac Office)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-242 Pass A (catalogue leg) + parent live-browser leg 2 (04:23-04:28 UTC): htid recovered by Pass A from the record page (outlink 256) via the resolved PageTurner URL in the 403 error detail (medium-high confidence), VERIFIED in the live browser. STANDARD TIMES table, printed p. A-22 (seq 278 of 340 scans), 'Corrected to January 1969', read at page-image grade: Niger in LIST II at GMT (fourth column: 'Morocco*' / 'Niger' / 'Principe' / 'Rio de Oro'), no offset value (List II = keeping G.M.T.). Niger absent from List I (p. A-21, seq 277: 'Nicobar Islands … 05 30' / 'Nigeria, Republic of … 01' / 'Norfolk Island … 11 30', no Niger between them). Corroborates BNA 1971 (corrected Apr 1969); does not advance the floor (Jan 1969 < Apr 1970). Catalogue: HathiTrust Record 000499262; 340 scans; PD / Full view, UIUC (Google-digitized).",
    },
    "src_mop242_air_almanac_1971_jaap": {
        "id": "src_mop242_air_almanac_1971_jaap",
        "title": "The Air Almanac 1971, January-April part (HathiTrust, UIUC copy, htid uiug.30112106762427)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106762427",
        "license": "Public domain — U.S. government publication (U.S. Naval Observatory / H.M. Nautical Almanac Office)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-242 parent live-browser leg 3 (04:23-04:28 UTC): NEW htid resolved from the record page ('Full view 1971 JA-AP', UIUC; Pass A deliberately did not follow outlink 271 after the PageTurner 403). STANDARD TIMES table, printed p. A-22 (seq 274 of 338 scans), 'Corrected to January 1970', read at page-image grade: Niger in LIST II at GMT (fourth column: 'Morocco*' / 'Niger' / 'Principe' / 'Rio de Oro'). Niger absent from List I (p. A-21, seq 273: 'Nicobar Islands … 05 30' / 'Nigeria, Republic of … 01' / 'Norfolk Island … 11 30', no Niger between them). Corroborates BNA 1972 (corrected Apr 1970); does not advance the floor (Jan 1970 < Apr 1970). Catalogue: HathiTrust Record 000499262; 338 scans; PD / Full view, UIUC (Google-digitized).",
    },
    "src_mop242_ana1956": {
        "id": "src_mop242_ana1956",
        "title": "The American Nautical Almanac for the year 1956 (U.S. Naval Observatory, GPO 1954)",
        "url": "https://archive.org/details/american-nautical-almanac_1956",
        "license": "Public domain (U.S. government publication, GPO 1954)",
        "attribution": "United States Naval Observatory",
        "note": "Mop-up-242 Pass B leg 2 (2026-11-13): NEGATIVE, verified firsthand from an open scan (304 scans). Carries NO standard-times table: whole-volume OCR search (136,573 lines) — 'standard' occurs exactly once ('57 standard stars', p. 249); zero hits for 'Standard Time', 'STANDARD TIMES', 'Dahomey'. Preface: arrangement 'the same as in the volume for 1955'. CAVEAT: the contents page (leaf 6, p. v) yields no OCR text in this scan, so it could not be read verbatim — but the negative does not rest on it (a standard-times table would necessarily contain the words 'Standard Times' somewhere). Closes the ANA leg definitively, confirming mop-234's 1947-56 finding for the 1956 edition firsthand.",
    },
    "src_mop242_jrasc1956_index": {
        "id": "src_mop242_jrasc1956_index",
        "title": "Journal of the Royal Astronomical Society of Canada — Index to Volume 50, 1956",
        "url": "https://archive.org/details/sim_journal-of-the-royal-astronomical-society-of-canada_1956_50_index",
        "license": "Undetermined — research lead only; not used as data",
        "note": "Mop-up-242 Pass B leg 3 (2026-11-13): Index to Volume L, 1956 searched in full (1,694 lines): NO 'Standard Time' entry, no C. C. Smith article. Only 'Time' hit is the Edmonton Centre lecture 'Time-keeping, N. L. Cowin, 226'. Negative evidence only — the Smith/Thomson standard-time article ran 1932, 1958, 1970, never 1956.",
    },
    "src_mop242_jrasc1956_50_5": {
        "id": "src_mop242_jrasc1956_50_5",
        "title": "Journal of the Royal Astronomical Society of Canada, Vol. 50 No. 5, September-October 1956",
        "url": "https://archive.org/details/sim_journal-of-the-royal-astronomical-society-of-canada_september-october-1956_50_5",
        "license": "Undetermined — research lead only; not used as data",
        "note": "Mop-up-242 Pass B leg 3 (2026-11-13): September-October 1956, Vol. 50 No. 5, Whole No. 422, searched in full (6,019 lines): zero hits for 'STANDARD TIMES' or 'Dahomey'; p. 193 is Dean B. McLaughlin, 'A New Theory of the Surface of Mars'. Negative evidence only.",
    },
    "src_mop242_bna1958_restricted": {
        "id": "src_mop242_bna1958_restricted",
        "title": "The Nautical Almanac for the year 1958 (restricted scan)",
        "url": "https://archive.org/details/nauticalalmanac0000vari",
        "license": "Access-restricted (controlled digital lending); not read — listed for provenance only",
        "note": "Mop-up-242 Pass B leg 1 (2026-11-13): archive.org item nauticalalmanac0000vari, 316 scans, ark:/13960/s2593gqdfs9, scanned 2026-04-18. djvu.txt and PDF private (controlled digital lending). NOT read — requires a borrow (human step). Listed so the next pass knows the copy exists; the BNA 1958 correction date is still unestablished firsthand (extrapolated to December 1955 from the 1959-1965 series — inference, not a reading).",
    },
    "src_mop242_tzlist_1959ana": {
        "id": "src_mop242_tzlist_1959ana",
        "title": "tz mailing list: 1959 American Nautical Almanac STANDARD TIMES table (Corrected to December 1956)",
        "url": "https://lists.iana.org/hyperkitty/list/tz@iana.org/message/N7P4ECQ65FYYXPXD62VOC2OOTVKQTFLB/",
        "license": "Mailing-list message (secondary source — research lead only, not a primary reading)",
        "note": "Mop-up-242 Pass B leg 1 (2026-11-13): Robert Elz, tz@iana.org, 2021-09-29, quoting the 1959 American Nautical Almanac STANDARD TIMES table as 'Corrected to December 1956', List II p. 264 (French Sudan at G.M.T.). Supplies the 1959 data point in the BNA correction-date series used for the leg-1 extrapolation (1959 -> Dec 1956; 1960 -> Dec 1957; 1961 -> Dec 1958; 1962 -> Dec 1959; 1963 -> Oct 1960; 1964 -> Oct 1961; 1965 -> Sep 1962). Secondary quotation only — the 1959 table itself was read firsthand in mop-223 (src_american_nautical_almanac_1959).",
    },
}
for k, v in NEW_SOURCES.items():
    assert k not in reg, k
    reg[k] = v

# ---------------------------------------------------------------- 2. Registry note appends (no re-registration)
def append_note(key, text):
    assert key in reg, key
    reg[key]["note"] += text

append_note("src_air_almanac_1969",
    " [Mop-up-242 (2026-11-13): corroborated by the next two JA-AP editions, both read at page-image "
    "grade in the parent live-browser legs — Air Almanac 1970 JA-AP (uiug.30112106762393, 'Corrected to "
    "January 1969', p. A-22 seq 278) and 1971 JA-AP (uiug.30112106762427, 'Corrected to January 1970', "
    "p. A-22 seq 274) both name Niger in List II at GMT. Their correction dates predate the Apr 1970 "
    "floor set by BNA 1972, so they corroborate without advancing it. New registry sources "
    "src_mop242_air_almanac_1970_jaap, src_mop242_air_almanac_1971_jaap.]")

append_note("src_air_almanac_1957",
    " [Mop-up-242 (2026-11-13): the Dahomey +1 bracket STANDS at (1955-07, 1955-12] — the Aug–Nov 1955 "
    "witness hunt found nothing: ANA 1956 carries no standard-times table (src_mop242_ana1956); no "
    "JRASC 1956 standard-time list exists (src_mop242_jrasc1956_index, src_mop242_jrasc1956_50_5); no "
    "non-Gallica digitised Annuaire 1956; BNA 1957/1958 unread in the text tier (src_mop242_bna1958_restricted). "
    "This volume's 'Corrected to December 1955' +1 reading remains the upper bound.]")

append_note("src_air_almanac_1958",
    " [Mop-up-242 Pass B (2026-11-13): PREMISE CORRECTION — mop-240's 'corrected November 1956, not "
    "December as expected' was THIS volume, the Air Almanac 1958 (htid uiug.30112106762062, List I p. A-18 "
    "'Dahomey (French West Africa) ... 01'), NOT the BNA 1958. No BNA 1958 correction date was ever "
    "established by mop-240. Extrapolating the 1959-1965 BNA correction-date series (src_mop242_tzlist_1959ana) "
    "puts BNA 1958 at 'Corrected to December 1955' — inference, not a reading; a firsthand BNA 1958 read "
    "(live-browser HathiTrust or a borrow of the restricted archive.org scan src_mop242_bna1958_restricted) "
    "is still wanted. Only a November 1955 correction date would narrow the Dahomey bracket, by one month "
    "at most.]")

# ---------------------------------------------------------------- 3. City-row note enrichments (0 new override rows)
def find_override(city_key, at_utc):
    city = cities[city_key]
    for o in city["overrides"]:
        if o["at_utc"] == at_utc:
            return o
    raise KeyError((city_key, at_utc))

niamey_1960 = find_override("niamey-ne", "1960-01-01T00:00:00Z")
niamey_1960["note"] += (
    " [Mop-up-242 (2026-11-13): BRACKET NARROWED TO (1970-04, 1970-09] — a five-month window. BNA 1971 "
    "('Corrected to April 1969') and BNA 1972 ('Corrected to April 1970') both name 'Niger' EXPLICITLY in "
    "List II at GMT (archive.org OCR text layers, read verbatim; src_mop242_bna_1971, src_mop242_bna_1972); "
    "BNA 1973 ('Corrected to September 1970') lists 'Niger' in List I at +1 ('01', p. 263) and drops it "
    "from List II — the +1 digit was inferred from the OCR column layout and then VERIFIED from the enlarged "
    "page image in the parent live-browser leg (leaf 265/315; src_mop242_bna_1973). Air Almanac 1970 JA-AP "
    "(uiug.30112106762393, 'Corrected to January 1969', p. A-22 seq 278) and 1971 JA-AP (uiug.30112106762427, "
    "'Corrected to January 1970', p. A-22 seq 274) both name Niger in List II at GMT at page-image grade "
    "(src_mop242_air_almanac_1970_jaap, src_mop242_air_almanac_1971_jaap) — independent corroboration of "
    "the BNA floor witnesses. The seed's 1960-01-01 GMT->+1 instant is now contradicted by explicit GMT "
    "namings through April 1970 — ten years later. BNA 1969 ('Corrected to April 1967') is a label-only "
    "witness ('W. African Republics') and does not advance the floor per the mop235-B convention. CAVEAT: "
    "almanac tables can lag reality, so this is not proof the seed is wrong — the row stays DISPUTED, "
    "values unchanged, NO cancellation encoded. Next narrowing step: Air Almanac 1970 MY-AG and S-D parts "
    "(correction dates fall inside the window); then the JORN instrument itself (BnF print FOL-O3W-149).]"
)

for city_key in ("porto-novo-bj", "cotonou-bj"):
    row = find_override(city_key, "1934-02-26T00:00:00Z")
    row["note"] += (
        " [Mop-up-242 (2026-11-13): Dahomey +1 adoption bracket UNCHANGED at (1955-07, 1955-12] — the "
        "Aug–Nov 1955 witness hunt found nothing: ANA 1956 carries no standard-times table (whole-volume "
        "OCR search; src_mop242_ana1956); no JRASC 1956 standard-time list exists (Vol. 50 index + Sep-Oct "
        "1956 issue searched; the Smith/Thomson article ran 1932, 1958, 1970 only); no non-Gallica digitised "
        "Annuaire 1956 (Gallica not attempted per block); BNA 1957/1958 unread in the text tier (archive.org "
        "1958 scan is controlled-lending only, src_mop242_bna1958_restricted). PREMISE CORRECTION: mop-240's "
        "'corrected November 1956' was the Air Almanac 1958, not BNA 1958 — no BNA 1958 correction date was "
        "ever established. The adoption instrument itself is still unlocated; BnF print FOL-LC12-352 "
        "(1948-1958) remains the best route to it.]"
    )

# ---------------------------------------------------------------- 4. Followup annotations + closes + new items
fu = prog["followups"]["items"]

def annotate(key, text):
    assert key in fu, key
    fu[key]["detail"] = fu[key].get("detail", "") + " " + text

annotate("mop223-dahomey-plus1-adoption",
    "[Mop-up-242, 2026-11-12/13: BRACKET UNCHANGED at (1955-07, 1955-12]. The Aug–Nov 1955 witness hunt "
    "found nothing on any leg: (1) BNA 1957/1958 UNREAD in the text tier — no open copy (archive.org 1958 "
    "scan is controlled-lending only, src_mop242_bna1958_restricted; HathiTrust serial record number "
    "unrecoverable; Google Books API 429). PREMISE CORRECTION: mop-240's 'corrected November 1956' was "
    "the AIR ALMANAC 1958 (htid uiug.30112106762062), NOT BNA 1958 — no BNA 1958 correction date was ever "
    "established. Extrapolating the 1959-1965 BNA series puts BNA 1958 at 'Corrected to December 1955' "
    "(src_mop242_tzlist_1959ana), which would only duplicate the upper bound; only a November 1955 "
    "correction date would narrow the bracket, by one month. (2) ANA 1956 NEGATIVE firsthand — no "
    "standard-times table (whole-volume OCR search; src_mop242_ana1956; contents page leaf 6 unreadable in "
    "this scan, caveat recorded). (3) JRASC 1956 NEGATIVE — no standard-time list exists (Vol. 50 index + "
    "Sep-Oct 1956 issue searched; article ran 1932, 1958, 1970 only). (4) Annuaire 1956 NEGATIVE — no "
    "non-Gallica digitised copy (archive.org 0 results; HathiTrust 1956 volume would be search-only; "
    "Gallica not attempted per block). The adoption instrument is still unlocated; BnF print FOL-LC12-352 "
    "(1948-1958) remains the best route. New items mop242-bna-1958-firsthand, mop242-dahomey-french-witnesses.]")

annotate("mop223-western-niger-plus1",
    "[Mop-up-242, 2026-11-12/13: BRACKET NARROWED TO (1970-04, 1970-09] — a five-month window. BNA 1971 "
    "(STANDARD TIMES 'Corrected to April 1969', List II p. 264) and BNA 1972 ('Corrected to April 1970', "
    "List II p. 264) both name 'Niger' EXPLICITLY at GMT (archive.org OCR text layers, read verbatim; "
    "src_mop242_bna_1971, src_mop242_bna_1972) — the floor advances (1968-01, ...] -> (1969-04, ...] -> "
    "(1970-04, ...]. BNA 1973 ('Corrected to September 1970') lists 'Niger' in List I at +1 ('01', p. 263) "
    "and drops it from List II — the +1 digit was inferred from the OCR column layout and then VERIFIED "
    "from the enlarged page image in the parent live-browser leg (leaf 265/315; src_mop242_bna_1973). "
    "Air Almanac 1970 JA-AP (htid uiug.30112106762393, 'Corrected to January 1969', p. A-22 seq 278) and "
    "1971 JA-AP (htid uiug.30112106762427, 'Corrected to January 1970', p. A-22 seq 274) both name Niger "
    "in List II at GMT at page-image grade — independent corroboration of the BNA floor witnesses (their "
    "correction dates predate the Apr 1970 floor, so they corroborate without advancing it). BNA 1969 "
    "('Corrected to April 1967') is a label-only witness ('W. African Republics') and does not advance "
    "the floor per the mop235-B convention. The seed's Niamey 1960-01-01 +1 instant is now contradicted by "
    "explicit GMT namings through April 1970 — ten years later; the niamey-ne 1960 row stays DISPUTED, "
    "values unchanged (note enriched). Next narrowing step: Air Almanac 1970 MY-AG and S-D parts (new "
    "item mop242-western-niger-narrow-1970); then the JORN instrument itself (BnF print FOL-O3W-149).]")

fu["mop241-air-almanac-1970"]["status"] = "worked-mop-up-242"
annotate("mop241-air-almanac-1970",
    "[Mop-up-242, 2026-11-12/13: WORKED. Air Almanac 1970 JA-AP htid verified in the parent live-browser "
    "leg from the record page: uiug.30112106762393 (Pass A recovered it first from a 403 error detail, "
    "medium-high confidence). STANDARD TIMES table, p. A-22 (seq 278 of 340 scans), 'Corrected to January "
    "1969', read at page-image grade: Niger in List II at GMT. Corroborates BNA 1971 (corrected Apr 1969); "
    "does not advance the floor (Jan 1969 < Apr 1970). BONUS: the 1971 JA-AP htid was also resolved "
    "(uiug.30112106762427; Pass A deliberately did not follow outlink 271) and its table read at page-image "
    "grade — Niger in List II at GMT, 'Corrected to January 1970' (p. A-22, seq 274); corroborates BNA 1972 "
    "(corrected Apr 1970). New registry sources src_mop242_air_almanac_1970_jaap, "
    "src_mop242_air_almanac_1971_jaap. The bracket itself narrowed via the BNA run to (1970-04, 1970-09]; "
    "see mop223-western-niger-plus1.]")

fu["mop241-dahomey-aug-dec-1955"]["status"] = "worked-mop-up-242"
annotate("mop241-dahomey-aug-dec-1955",
    "[Mop-up-242, 2026-11-12/13: WORKED — all four candidate legs run, none narrowed the bracket. (a) BNA "
    "1958: correction date NOT verified firsthand (no open copy in the text tier; restricted archive.org "
    "scan src_mop242_bna1958_restricted; HathiTrust record number unrecoverable) — the leg-1 read itself "
    "is re-staged as mop242-bna-1958-firsthand. (b) ANA 1956: checked firsthand, NO standard-times table "
    "(src_mop242_ana1956) — the 1953/1956 negative pattern is now confirmed for the 1956 edition itself. "
    "(c) Annuaire 1956: no non-Gallica digitised copy found; Gallica-blocked, BnF print is the remaining "
    "route (re-staged as mop242-dahomey-french-witnesses). (d) JRASC 1956: no standard-time list exists "
    "(article ran 1932, 1958, 1970 only). Bracket stands at (1955-07, 1955-12].]")

NEW_ITEMS = {
    "mop242-western-niger-narrow-1970": {
        "status": "open",
        "detail": "[Mop-up-242, 2026-11-12/13] NEXT NARROWING STEP for the western-Niger bracket (1970-04, 1970-09]: "
        "the Air Almanac 1970 May-August and September-December parts (HathiTrust Record 000499262, "
        "outlinks 255 and 254) — their correction dates fall inside the window and either could split it "
        "(expect MY-AG corrected ~May 1970, S-D ~Sep 1970 — read, do not assume). Resolve each htid from "
        "the record page in the live browser (PageTurner 403s in the text tier), then read Niger off the "
        "STANDARD TIMES table (expect pp. A-20 to A-23 by the 1968-1971 pattern — test, do not assume). "
        "Then the JORN instrument itself (BnF print FOL-O3W-149, 1962-63 issues readable on site; CRL "
        "microfilm FOG MF-235 has no reel map for 1962-63) for the actual adoption instant."
    },
    "mop242-bna-1958-firsthand": {
        "status": "open",
        "detail": "[Mop-up-242, 2026-11-12/13] FIRSTHAND BNA 1958 READ (Dahomey leg 1, re-staged): confirm the "
        "'Corrected to' date firsthand and read the Dahomey line. Routes: (a) live-browser HathiTrust read "
        "of the BNA serial (ISSN 0077-619X) — the record number was unrecoverable in the text tier; "
        "(b) borrow the restricted archive.org scan (item nauticalalmanac0000vari, 316 scans, "
        "src_mop242_bna1958_restricted) — a human step. Extrapolation from the 1959-1965 series "
        "(src_mop242_tzlist_1959ana) says 'Corrected to December 1955', which would only duplicate the "
        "existing upper bound; only a November 1955 (or earlier) correction date would narrow the Dahomey "
        "bracket, by one month at most. Expected bracket value nil, but it is the only way to close leg 1 "
        "properly. Also check BNA 1957 (~December 1954, expect GMT) if it surfaces."
    },
    "mop242-dahomey-french-witnesses": {
        "status": "open",
        "detail": "[Mop-up-242, 2026-11-12/13] FRENCH WITNESSES for the Dahomey +1 bracket (1955-07, 1955-12]: "
        "(a) verify whether Ephémérides Nautiques 1956 (Bureau des Longitudes, 473 pp., Gauthier-Villars) "
        "or Connaissance des temps 1956 carries a world time-zone table at all — no archive.org copy of "
        "either (title searches 0 results); would need HathiTrust live-browser or BnF print; (b) Annuaire "
        "1956 via BnF print (Tolbiac) once a reader is available — Gallica (ark cb343785544, 1797-1969) "
        "remains the only known digitised holder and is Cloudflare-blocked; the HathiTrust 1956 volume "
        "would be search-only. If the 1956 Annuaire carries a world time-zone table it would be the "
        "highest-value remaining witness class alongside the JO du Dahomey instrument itself (BnF print "
        "FOL-LC12-352, 1948-1958, not digitised anywhere known)."
    },
}
for k, v in NEW_ITEMS.items():
    assert k not in fu, k
    fu[k] = v

prog["followups"]["date"] = "2026-11-12"
prog["followups"]["pass"] = "mop-up-242"

# ---------------------------------------------------------------- 5. research_progress.json: complete + clear lock
prog["completed"].append({
    "id": "mop-up-242",
    "date": "2026-11-12",
    "summary": "Mop-up-242 (mop-241 AOF follow-through) via 2 text-tier passes + 1 parent live-browser session (3 legs), all primary/PD/facts-only. 819 cities (+0), 1976 sources (+12), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — WESTERN-NIGER BRACKET NARROWED TO (1970-04, 1970-09]: BNA 1971 (corrected Apr 1969) and BNA 1972 (corrected Apr 1970) both name 'Niger' EXPLICITLY in List II at GMT (archive.org OCR, read verbatim); BNA 1973 (corrected Sep 1970) lists Niger in List I at +1 ('01', p. 263) and drops it from List II — the +1 digit page-image-verified in the parent live-browser leg (leaf 265/315). Air Almanac 1970 JA-AP (htid uiug.30112106762393, corrected Jan 1969, p. A-22 seq 278) and 1971 JA-AP (htid uiug.30112106762427, corrected Jan 1970, p. A-22 seq 274) both name Niger in List II at GMT at page-image grade — independent corroboration of the BNA floor witnesses. The seed's Niamey 1960-01-01 +1 instant is now contradicted by explicit GMT namings through April 1970 — ten years later; the niamey-ne 1960 row stays DISPUTED. HEADLINE — DAHOMEY BRACKET UNCHANGED (1955-07, 1955-12]: no Aug–Nov 1955 witness found — ANA 1956 carries no standard-times table (whole-volume OCR search, firsthand negative); no JRASC 1956 standard-time list exists (article ran 1932/1958/1970 only); no non-Gallica digitised Annuaire 1956; BNA 1957/1958 unread in the text tier (1958 scan controlled-lending only). PREMISE CORRECTION: mop-240's 'corrected November 1956' was the Air Almanac 1958, not BNA 1958 — no BNA 1958 correction date was ever established. Next legs: Air Almanac 1970 MY-AG/S-D parts (western Niger); BNA 1958 firsthand read + French witnesses (Ephémérides Nautiques / Connaissance des temps 1956, Annuaire 1956 BnF print) for Dahomey; BnF human print reads (JORN FOL-O3W-149; JO Dahomey FOL-LC12-352)."
})
prog["current"] = None
prog["current_started_at"] = None
prog["updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# ---------------------------------------------------------------- 6. Write back + verify counts
json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
json.dump(prog, open(PROG, "w"), indent=1, ensure_ascii=False)

after_sources = len(json.load(open(REG)))
assert after_sources == 1976, after_sources
after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
assert after_keys == 820 and after_cities == 819, (after_keys, after_cities)
assert json.load(open(PROG))["current"] is None
# cities.json must differ ONLY by the 3 note enrichments: verify no override added/removed
before_rows = sum(len(v.get("overrides", [])) for v in cities_before.values() if isinstance(v, dict))
after_rows = sum(len(v.get("overrides", [])) for v in json.load(open(CITIES)).values() if isinstance(v, dict))
assert before_rows == after_rows, (before_rows, after_rows)
print(f"OK: cities 819->{after_cities} (+0), sources {n_reg_before}->{after_sources} (+12), override rows {before_rows}->{after_rows} (+0)")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.283.0] - 2026-11-12

Mop-up-242 (mop-241 AOF follow-through) via 2 text-tier passes + 1 parent live-browser session (3 legs), all primary/PD/facts-only. 819 cities (+0), 1976 sources (+12), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — WESTERN-NIGER BRACKET NARROWED TO (1970-04, 1970-09]: BNA 1971 (corrected Apr 1969) and BNA 1972 (corrected Apr 1970) both name 'Niger' EXPLICITLY in List II at GMT (archive.org OCR, read verbatim); BNA 1973 (corrected Sep 1970) lists Niger in List I at +1 ('01', p. 263) and drops it from List II — the +1 digit page-image-verified in the parent live-browser leg (leaf 265/315). Air Almanac 1970 JA-AP (htid uiug.30112106762393, corrected Jan 1969, p. A-22 seq 278) and 1971 JA-AP (htid uiug.30112106762427, corrected Jan 1970, p. A-22 seq 274) both name Niger in List II at GMT at page-image grade — independent corroboration of the BNA floor witnesses. The seed's Niamey 1960-01-01 +1 instant is now contradicted by explicit GMT namings through April 1970 — ten years later; the niamey-ne 1960 row stays DISPUTED. HEADLINE — DAHOMEY BRACKET UNCHANGED (1955-07, 1955-12]: no Aug–Nov 1955 witness found — ANA 1956 carries no standard-times table (whole-volume OCR search, firsthand negative); no JRASC 1956 standard-time list exists (article ran 1932/1958/1970 only); no non-Gallica digitised Annuaire 1956; BNA 1957/1958 unread in the text tier (1958 scan controlled-lending only). PREMISE CORRECTION: mop-240's 'corrected November 1956' was the Air Almanac 1958, not BNA 1958 — no BNA 1958 correction date was ever established. Next legs: Air Almanac 1970 MY-AG/S-D parts (western Niger); BNA 1958 firsthand read + French witnesses (Ephémérides Nautiques / Connaissance des temps 1956, Annuaire 1956 BnF print) for Dahomey; BnF human print reads (JORN FOL-O3W-149; JO Dahomey FOL-LC12-352). Findings: hidden_files/mop242-A-findings.json, mop242-B-findings.json, mop242-browser-legs.json; encoder: tools/mop242_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.282.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.283.0 prepended")
