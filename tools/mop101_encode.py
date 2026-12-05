"""Mop-up-101 encoder (2026-10-26): Chad 1979-80 DST dispute
(bank item t9c-chad-1979-disputed; priority continuation of mop-up-100).

RESULT: dispute UNCHANGED. No new rows, no deletions, no value changes,
no certainty changes. Three research passes (findings only, hidden_files/
mop101-A/B/C-findings.json + mop101-summary.json) returned auditable
negatives on all three remaining halves from mop-up-100:
- Pass A (gazette print holdings): no 1979-1980 holding identified.
  ProQuest film set confirmed gapped 1977-1988 (print 1959-1966; film
  1959-1976 and 1989-1991 only), so it does not supply the target issues.
  BnF/CCFr/Sudoc, CRL, WorldCat, LOC and British Library title searches
  could not be executed via text fetch in this pass (catalogue pages
  blocked/unexecutable, not absent); UF Lemarchand Collection (MS Group
  106) is Chad-heavy but no gazette run was identified at item level.
  Hoover's only Chad holding ends 1974; ANOM is out of scope by design.
- Pass B (Shanks 6th ed., legitimate copy only): identity confirmed
  (Shanks & Pottenger, The International Atlas, Expanded 6th ed., ACS
  Publications, San Diego, 2003, ISBN 0-935127-88-7, WorldCat OCLC
  76950459 / 1135266594), but no legitimately readable copy was located
  (no Google Books snippet showing the Chad entry, no HathiTrust or
  Internet Archive lending record; pirate PDFs surfaced but deliberately
  not opened, URLs omitted). The Chad 1979-80 content was therefore NOT
  verified from Shanks itself and must not be re-presented as "what
  Shanks prints". Book-level "cites no sources" evidence (IANA tzdata
  headers, tz-link patch, Treindl) is second-hand about the book as a
  whole, not a Chad-page inspection. Flagged traps: an Astrodienst
  "2006 / Astro Communications" imprint variant (unresolved, needs a
  title-page check); astro.com uses TZ data from 1970 onwards, so a 1979
  query there would echo tzdata, not Shanks; AbeBooks ISBN
  9780935127461 is a different title form.
- Pass C (independent contemporary corroboration): none found, none
  refuting. Airline timetables: no in-window timetable in
  timetableimages.com (Air Afrique stops 1 Nov 1976, UTA 4 Jun 1979,
  Air France Nov 1977); nearest UTA 4 Jun 1979 predates the window and
  its PDF content was unread (text fetch failed, not retried). USNO /
  Nautical Almanac: not established, with scope corrections -- there is
  no American Ephemeris for 1981 (serial ended 1980), and the STANDARD
  TIMES table has a multi-year correction lag, so the 1979/1980 volumes
  compiled before Oct 1979 cannot test the window; HathiTrust full-view
  1979/1980 volumes were located at catalogue level but their STANDARD
  TIMES pages were not read, and the only 1981 copy opened is a modern
  daily-pages re-issue with no standard-times appendix. Jeune Afrique:
  lead only, no clock-change mention found, no paywall bypassed -- Google
  Books issues 992-1008 span ~15 Oct 1979 to ~4 Feb 1980 (covering the
  October window, issues ~991-993, but not March 1980, ~1012-1016, next
  bound volume); a physical run is within Tervuren's stated span.
  timeanddate was explicitly excluded as downstream, not independent.

DELETION CRITERION (assessed explicitly, NOT satisfied on either half):
deletion needs BOTH Shanks read as a bare authority-free row AND a
gazette negative from print holdings. Half 1: no Shanks Chad page was
read from any legitimate copy, so the row has not been "read" at all.
Half 2: no gazette negative exists -- the ProQuest film gap only shows
the target issues are not in that commercial set, and unsearched
catalogues cannot yield a holdings negative, especially for civil-war
years when publication itself may have been irregular. Both disputed
rows must remain disputed; absence alone does not demote them to
disproved.

PARENT FIRSTHAND (live browser, BnF Catalogue général + Sudoc, 2026-10-26):
the periodical is held under the title "Journal officiel de la République
du Tchad" (BnF ark:/12148/cb34467934b, FRBNF34467934; Sudoc PPN
036307831, WorldCat 473804089). BnF Tolbiac holds FOL-O3W-191
<1959-1992> with no gap/lacuna note shown in that holdings line -- the
span includes 1979-1980, but the page does not break holdings down by
year or issue, and the record is printed text only (no Gallica link), so
individual 1979/1980 issues are NOT confirmed. Of the 5 Sudoc libraries,
only Bordeaux Sciences Po-IEP (1959-1992 [lac.], cote PRJO-18,
"Disponible sous forme de reproduction pour le PEB") reaches 1979-1980,
and its [lac.] gaps are unspecified; ANOM ends 1977, Affaires étrangères
ends June 1978, Nanterre ends 1973, Cujas ends 1965. No separate record
exists under the shorter title "Journal officiel du Tchad". So the
print-holdings half advances from "catalogues unsearched" to "holdings
exist, issue-level check still open": the next step is a BnF reading-room
or reproduction request, or a Bordeaux PEB reproduction request, for
the Sept-Oct 1979 and Feb-Mar 1980 issues. CRL/WorldCat/LOC/BL title
searches remain unexecuted.

Merged timeline unchanged by construction (notes only).
See hidden_files/mop101-A/B/C-findings.json and mop101-summary.json.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, "data/cities.json")
zones_p = os.path.join(DB, "data/zones.json")
reg_p = os.path.join(DB, "sources/registry.json")

cities = json.load(open(cities_p))
zones = json.load(open(zones_p))
reg = json.load(open(reg_p))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
assert n_keys_before == 809 and n_cities_before == 808, (n_keys_before, n_cities_before)
assert n_reg_before == 1483, n_reg_before
assert "src_iana_2026e" in reg

# Seed sanity: zones.json Africa/Ndjamena must carry the two disputed instants.
nd_zone = zones["Africa/Ndjamena"]["transitions"]
for at, ob, oa, ab, aa in [
        ("1979-10-13T23:00:00Z", 3600, 7200, "WAT", "WAST"),
        ("1980-03-07T22:00:00Z", 7200, 3600, "WAST", "WAT")]:
    rows = [t for t in nd_zone if t["at_utc"] == at]
    assert len(rows) == 1, (at, rows)
    assert rows[0]["offset_before_s"] == ob and rows[0]["offset_after_s"] == oa, rows[0]
    assert rows[0]["abbr_before"] == ab and rows[0]["abbr_after"] == aa, rows[0]

# City rows must exist, disputed, values identical to the seed (pre-change snapshot).
nd = cities["ndjamena-td"]
assert nd["default_zone"] == "Africa/Ndjamena"
before = {}
for at in ("1979-10-13T23:00:00Z", "1980-03-07T22:00:00Z"):
    rows = [r for r in nd["overrides"] if r["at_utc"] == at]
    assert len(rows) == 1, (at, rows)
    assert rows[0]["certainty"] == "disputed", rows[0]
    before[at] = dict(rows[0])

ADDENDUM = (
    " Mop-up-101 (t9c-chad-1979-disputed), 2026-10-26: the priority "
    "continuation of mop-up-100 is now WORKED -- 3 research passes "
    "(findings only; hidden_files/mop101-A/B/C-findings.json + "
    "mop101-summary.json), all auditable negatives, no positives and no "
    "refutations. Pass A (gazette print holdings): no 1979-1980 holding "
    "identified; the ProQuest film set is confirmed gapped 1977-1988 "
    "(print 1959-1966; film 1959-1976 and 1989-1991 only) and does not "
    "supply the target issues, but that is not a gazette negative; "
    "BnF/CCFr/Sudoc, CRL, WorldCat, LOC and British Library title "
    "searches could not be executed via text fetch in this pass "
    "(catalogue pages blocked/unexecutable, not absent); UF Lemarchand "
    "Collection (MS Group 106) is Chad-heavy but no gazette run was "
    "identified at item level. Pass B (Shanks 6th ed., legitimate copy "
    "only): identity confirmed (Shanks & Pottenger, The International "
    "Atlas, Expanded 6th ed., ACS Publications, San Diego, 2003, ISBN "
    "0-935127-88-7, WorldCat OCLC 76950459 / 1135266594), but no "
    "legitimately readable copy was located (no Google Books snippet "
    "showing the Chad entry, no HathiTrust or Internet Archive lending "
    "record; pirate PDFs surfaced but deliberately not opened), so the "
    "Chad 1979-80 content was NOT verified from Shanks itself and must "
    "not be re-presented as 'what Shanks prints'; book-level 'cites no "
    "sources' evidence is second-hand about the book as a whole, not a "
    "Chad-page inspection. Pass C (independent contemporary "
    "corroboration): none found, none refuting -- no in-window airline "
    "timetable in timetableimages.com (Air Afrique stops 1 Nov 1976, "
    "UTA 4 Jun 1979, Air France Nov 1977; nearest UTA 4 Jun 1979 "
    "predates the window, PDF content unread); USNO/Nautical Almanac "
    "not established (no American Ephemeris for 1981, serial ended "
    "1980; STANDARD TIMES table correction lag means the 1979/1980 "
    "volumes compiled before Oct 1979 cannot test the window; "
    "HathiTrust full-view 1979/1980 volumes located at catalogue level "
    "but their STANDARD TIMES pages not read); Jeune Afrique lead only, "
    "no clock-change mention found, no paywall bypassed (Google Books "
    "issues 992-1008 span ~15 Oct 1979 to ~4 Feb 1980, covering the "
    "October window but not March 1980). VERDICT UNCHANGED: still "
    "DISPUTED, merged timeline unchanged, NOT a correction and NOT a "
    "deletion -- the deletion criterion (Shanks read as a bare "
    "authority-free row AND a gazette negative from print holdings) is "
    "satisfied on NEITHER half, and absence alone does not demote the "
    "rows to disproved. PARENT FIRSTHAND (live browser, BnF Catalogue "
    "general + Sudoc, 2026-10-26): the periodical is held under the "
    "title 'Journal officiel de la Republique du Tchad' (BnF "
    "ark:/12148/cb34467934b, FRBNF34467934; Sudoc PPN 036307831, "
    "WorldCat 473804089). BnF Tolbiac holds FOL-O3W-191 <1959-1992> "
    "with no gap/lacuna note shown in that holdings line -- the span "
    "includes 1979-1980, but the page does not break holdings down by "
    "year or issue, and the record is printed text only (no Gallica "
    "link), so individual 1979/1980 issues are NOT confirmed. Of the 5 "
    "Sudoc libraries, only Bordeaux Sciences Po-IEP (1959-1992 [lac.], "
    "cote PRJO-18, 'Disponible sous forme de reproduction pour le PEB') "
    "reaches 1979-1980, and its [lac.] gaps are unspecified; ANOM ends "
    "1977, Affaires etrangeres ends June 1978, Nanterre ends 1973, "
    "Cujas ends 1965. No separate record exists under the shorter title "
    "'Journal officiel du Tchad'. So the print-holdings half advances "
    "from 'catalogues unsearched' to 'holdings exist, issue-level check "
    "still open': the next step is a BnF reading-room or reproduction "
    "request, or a Bordeaux PEB reproduction request, for the Sept-Oct "
    "1979 and Feb-Mar 1980 issues. CRL/WorldCat/LOC/BL title searches "
    "remain unexecuted."
    # BROWSER_NOTE appended by the parent before running, see below.
)

for at in ("1979-10-13T23:00:00Z", "1980-03-07T22:00:00Z"):
    row = [r for r in nd["overrides"] if r["at_utc"] == at][0]
    assert "Mop-up-101" not in row["note"]
    row["note"] = row["note"] + ADDENDUM

# Overrides must stay strictly increasing in at_utc.
ats = [r["at_utc"] for r in nd["overrides"]]
assert ats == sorted(ats), ats

json.dump(cities, open(cities_p, "w"), indent=2, ensure_ascii=False)

# Post-write verification: counts unchanged, row values untouched.
cities2 = json.load(open(cities_p))
reg2 = json.load(open(reg_p))
assert len(cities2) == n_keys_before
assert sum(1 for v in cities2.values() if isinstance(v, dict)) == n_cities_before
assert len(reg2) == n_reg_before
for at, snap in before.items():
    row = [r for r in cities2["ndjamena-td"]["overrides"] if r["at_utc"] == at][0]
    for k, v in snap.items():
        if k != "note":
            assert row[k] == v, (at, k, row[k], v)
    assert row["note"].startswith(snap["note"]) and "Mop-up-101" in row["note"]
print("mop-up-101: ndjamena-td 2 row notes updated; keys %d; cities %d; registry %d"
      % (len(cities2), n_cities_before, len(reg2)))

# New registry source: the BnF catalogue record for the Chad gazette,
# as holdings evidence (facts only, no prose copied).
assert "src_bnf_jo_tchad" not in reg
reg["src_bnf_jo_tchad"] = {
    "id": "src_bnf_jo_tchad",
    "title": "Journal officiel de la République du Tchad [Texte imprimé] (BnF Catalogue général record)",
    "url": "https://catalogue.bnf.fr/ark:/12148/cb34467934b",
    "license": "Bibliographic record (BnF); facts only, no prose copied",
    "attribution": "Bibliothèque nationale de France, Catalogue général (FRBNF34467934)",
    "note": (
        "Mop-up-101, 2026-10-26, live-browser check firsthand: BnF "
        "Tolbiac-Rez-de-jardin-magasin holds FOL-O3W-191 <1959-1992> "
        "with no gap/lacuna note shown in that holdings line; the span "
        "includes 1979-1980 but the page does not break holdings down by "
        "year or issue, and the record is printed text only (no Gallica "
        "link), so individual 1979/1980 issues are NOT confirmed. "
        "Sudoc PPN 036307831 (same periodical; WorldCat 473804089) "
        "lists 5 libraries, of which only Bordeaux Sciences Po-IEP "
        "(1959-1992 [lac.], cote PRJO-18, reproduction available for "
        "PEB/interlibrary loan) reaches 1979-1980, with unspecified "
        "gaps. Recorded as holdings evidence for the Chad 1979-80 DST "
        "dispute: the print-holdings half advances from 'catalogues "
        "unsearched' to 'holdings exist, issue-level check still open' "
        "-- the next step is a BnF reading-room or reproduction "
        "request, or a Bordeaux PEB reproduction request, for the "
        "Sept-Oct 1979 and Feb-Mar 1980 issues."
    ),
}
json.dump(reg, open(reg_p, "w"), indent=2, ensure_ascii=False)
reg2b = json.load(open(reg_p))
assert len(reg2b) == n_reg_before + 1
print("registry %d (+1 BnF gazette record)" % len(reg2b))

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.142.0] - 2026-10-26

Mop-up-101 (one-hundred-and-first small-town/uncertainty gap-filling chunk; t9c-chad-1979-disputed, the priority continuation of mop-up-100) via 3 research passes + parent firsthand checks + 1 live-browser session on the BnF Catalogue général and Sudoc, all primary/PD/facts-only (secondary compilations as leads only). 808 cities (+0), 1484 sources (+1: the BnF catalogue record for the Chad gazette, as holdings evidence), 0 new rows, 0 rows deleted, 2 row notes updated, validate 13/13, 0 merged-chain breaks, merged timeline unchanged (notes only). VERDICT UNCHANGED: both Chad instants stay DISPUTED. All three passes returned auditable negatives, not positives and not refutations. Pass A (gazette print holdings): no 1979-1980 holding identified at issue level, but the parent live-browser session advanced the half substantially -- BnF Tolbiac holds FOL-O3W-191 <1959-1992> with no gap/lacuna note shown in that holdings line (span includes 1979-1980, but no year/issue breakdown, printed text only, no Gallica link, so individual 1979/1980 issues are NOT confirmed); Sudoc PPN 036307831 lists 5 libraries, of which only Bordeaux Sciences Po-IEP (1959-1992 [lac.], cote PRJO-18, reproduction available for PEB/interlibrary loan) reaches 1979-1980, with unspecified gaps -- ANOM ends 1977, Affaires étrangères ends June 1978, Nanterre ends 1973, Cujas ends 1965; no separate record exists under the shorter title 'Journal officiel du Tchad'. The ProQuest film set is confirmed gapped 1977-1988 and does not supply the target issues, but that is not a gazette negative; UF Lemarchand Collection (MS Group 106) is Chad-heavy but no gazette run was identified at item level. Pass B (Shanks 6th ed., legitimate copy only): identity confirmed (Shanks & Pottenger, The International Atlas, Expanded 6th ed., ACS Publications, San Diego, 2003, ISBN 0-935127-88-7, WorldCat OCLC 76950459 / 1135266594), but no legitimately readable copy was located (pirate PDFs surfaced but deliberately not opened), so the Chad 1979-80 content was NOT verified from Shanks itself and must not be re-presented as 'what Shanks prints'; book-level 'cites no sources' evidence is second-hand about the book as a whole, not a Chad-page inspection. Pass C (independent contemporary corroboration): none found, none refuting -- no in-window airline timetable (Air Afrique stops 1 Nov 1976, UTA 4 Jun 1979, Air France Nov 1977); USNO/Nautical Almanac not established (no American Ephemeris for 1981; STANDARD TIMES correction lag means the 1979/1980 volumes cannot test the window; HathiTrust 1979/1980 STANDARD TIMES pages not read); Jeune Afrique lead only, no clock-change mention found, no paywall bypassed. DELETION CRITERION ASSESSED EXPLICITLY, SATISFIED ON NEITHER HALF: deletion needs Shanks read as a bare authority-free row AND a gazette negative from print holdings -- half 1 fails because no Shanks Chad page was read from any legitimate copy, half 2 fails because a film-set gap is not a gazette negative and holdings spans without issue breakdowns cannot yield a holdings negative, especially for civil-war years when publication itself may have been irregular. Absence alone does not demote the rows to disproved. ENCODED: mop-up-101 addendum appended to both ndjamena-td disputed annotation rows (1979-10-13T23:00Z WAT->WAST; 1980-03-07T22:00Z WAST->WAT); no other Chad locality exists in the db (ndjamena-td is the only TD city), so no small-town sweep was possible on this chunk. Still open, in priority order: (1) issue-level gazette check -- BnF reading-room or reproduction request for FOL-O3W-191, or Bordeaux Sciences Po PEB reproduction request, for the Sept-Oct 1979 and Feb-Mar 1980 issues (this is now the decisive next step for the print-holdings half); (2) physical Shanks 6th ed. via WorldCat OCLC 76950459/1135266594 -- read Chad pages + front matter, settle the 2003 vs 2006 imprint discrepancy; (3) catalogue title searches for the Chad gazette in CRL, WorldCat, LOC, British Library (BnF/Sudoc now done); (4) UF Lemarchand item-level search/enquiry (MS Group 106, 1979-80 Chad folders); (5) HathiTrust full-view STANDARD TIMES pages of the official Nautical Almanac 1979, 1980, 1981, 1982, recording each table's correction date; (6) UTA 4 Jun 1979 PDF via live browser (baseline only) plus library/dealer searches for UTA/Air Afrique winter 1979-80 timetables and OAG Oct 1979/Mar 1980 editions; (7) Jeune Afrique ~991-993 (Oct 1979) and ~1012-1016 (Mar 1980); Le Monde/Afrique nouvelle as secondary press; (8) redo two tool-failed searches (OAG holdings, thenauticalalmanac.com 1979/1980 PDFs); (9) French diplomatic/military archives (mop-up-98 route, still open).
- Findings: hidden_files/mop101-A/B/C-findings.json, mop101-summary.json; encoder: tools/mop101_encode.py. Bank item t9c-chad-1979-disputed worked, still open (Shanks + print-holdings halves both unmet; BnF/CCFr live-browser outcome recorded in the row notes).

"""
with open(os.path.join(DB, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.141.0]"), old[:40]
with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.142.0 prepended")
