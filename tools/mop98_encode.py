"""Mop-up-98 encoder (2026-10-26): AOF 1934 + Chad 1979-80 disputed seed rows
(bank items t9c-guinea-1934-disputed, t9c-chad-1979-disputed).

RESULT: no primary instrument located for either item; 9 DISPUTED annotation
rows restating seed values exactly (merged timelines UNCHANGED, NOT
corrections), on 8 cities. No rows deleted, no values changed.

AOF 1934 (2 research passes + parent firsthand tzdata-cache verification):
- The single 1934-02-26 "restructuring" (Conakry/Bamako/Nouakchott GMT->-1,
  Niamey -1->GMT, Porto-Novo GMT->+1) is Shanks-derived: tzdata's backzone
  file carries the rows with no comment/citation (Porto-Novo excepted: the
  Whitman 1946 note), and the backzone header states the pre-1990 default
  source is Shanks & Pottenger (2003), "contains many errors and cites no
  sources". No 1934 AOF instrument was located (per-colony JOs were not
  searched issue-by-issue).
- Gould (US NBS Circular 406, 1935, Table 4, public domain) is the best
  near-contemporary snapshot: French Guinea -1, Mauritania -1 (endpoints
  consistent with the seed's post-1934 offsets, but NOT proof of the
  1934-02-26 date or the pre-1934 offsets); Dahomey 0 and Niger Territory
  +1 in 1935 (CONTRADICTING the seed's post-1934 states of +1 and 0).
  Caveat carried in every AOF note: this run's Gould readings rest on the
  PDF's OCR text layer (merged rows); page-image confirmation is open.
  Whitman's "1946" for Porto-Novo exists only as a one-line tzdb-comment
  paraphrase (book undated, UCLA copy, not located); direction consistent
  with Gould (later than 1934), year unverified.
- Niamey additionally gets a 1960 annotation row: Gould 1935 already shows
  Niger Territory at +1, so the seed's 1960 adoption (0->+1) is doubtful
  as stated; the whole pre-1960 Niamey history is now treated as disputed.
- Cotonou mirrors Porto-Novo (same seed zone). Timbuktu NOT annotated:
  timbuktu-ml maps to Africa/Bamako while backzone holds a separate,
  no-1934 Africa/Timbuktu zone -- a zone-mapping question flagged for the
  bank, not silently remapped here (the north/south Mali split is itself
  Shanks-derived).

Chad 1979-80 (1 research pass + parent verification):
- Africa/Ndjamena seed rows (1979-10-13T23:00Z +1->+2; 1980-03-07T22:00Z
  +2->+1) carry zero tzdata comments; the africa header's pre-1990 default
  is Shanks & Pottenger. No Chadian instrument, gazette text, press report,
  or independent secondary was located; every secondary repeating the dates
  is tzdata-derived. The Oct-forward/Mar-back pattern is a southern-
  hemisphere DST schedule at 12.11N -- suspicion of a Shanks hemisphere /
  transcription error, NOT a refutation (a GUNT winter advance cannot be
  excluded). MERGER CORRECTION to pass B: its instant_2 local reading
  misprints the fall-back year as 1979; the correct reading is
  1980-03-08 00:00 WAST -> 1980-03-07 23:00 WAT.
- Priority open route: the new Journal officiel portal journalofficiel.td
  (launched 14 May 2026, archives claimed 1958-present) -- not searched
  in this run (text search returned no portal hits; live-browser search
  of the portal is the next step).

All annotation rows cite src_iana_2026e (the seed source whose values are
annotated, per the mop-up-93 Andorra precedent). The Gould source is
registered (new) because the row notes cite it as evidence.
"""

import json
import os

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
assert n_reg_before == 1481, n_reg_before
assert "src_iana_2026e" in reg

# ---- new registry source (Gould 1935, PD) ----
GOULD_KEY = "src_us_nbs_circ406_gould_1935"
if GOULD_KEY not in reg:
    reg[GOULD_KEY] = {
        "title": "Gould, Ralph E., 'Standard Time Throughout the World', U.S. National Bureau of Standards Circular 406 (March 1935), Table 4",
        "url": "https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular406.pdf",
        "license": "public-domain (U.S. Government work)",
        "attribution": "U.S. National Bureau of Standards (public domain)",
        "note": "Near-contemporary (1935) snapshot compilation, NOT a primary instrument: Table 4 gives 1935 offsets (Dahomey 0; French Guinea -1; Mauritania -1; Niger Territory +1). Mop-up-98 readings rest on the PDF's OCR text layer (merged rows); page-image confirmation is still open. Used in mop-up-98 only to dispute / endpoint-check seed rows, never as a transition date.",
    }

AOF_OPEN = ("OPEN: visual inspection of the 1912 AOF time-zone map "
             "(Gallica ark btv1b8445596b) band assignment per city; Gallica "
             "full-text search of the per-colony JOs (Guinee, Soudan, Dahomey, "
             "Niger, Mauritanie) Feb-Apr 1934 for 'heure legale' / 'fuseau'; "
             "Gould Table 4 page-image confirmation (this run's readings rest "
             "on the OCR text layer); Whitman 'World Time Differences' text via "
             "UCLA copy / interlibrary loan.")
CHAD_OPEN = ("OPEN (priority): search the Journal officiel portal "
             "journalofficiel.td (launched 14 May 2026, archives claimed "
             "1958-present) for Sept-Oct 1979 and Feb-Mar 1980 issues; read "
             "the Shanks 6th ed. Chad entry verbatim; Jeune Afrique Oct 1979 "
             "and Mar 1980.")

def row(at, before, after, abbr_b, abbr_a, kind, note):
    return {
        "at_utc": at,
        "offset_before_s": before,
        "offset_after_s": after,
        "abbr_before": abbr_b,
        "abbr_after": abbr_a,
        "kind": kind,
        "source": "src_iana_2026e",
        "certainty": "disputed",
        "note": note,
    }

ROWS = {
    "conakry-gn": [
        row("1934-02-26T00:00:00Z", 0, -3600, "GMT", "-01", "decree",
            "Mop-up-98 (t9c-guinea-1934-disputed), 2026-10-26: DISPUTED "
            "annotation row restating the seed's Africa/Conakry "
            "1934-02-26T00:00:00Z GMT->-01 values exactly; merged timeline "
            "unchanged, NOT a correction. The instant is Shanks-derived: "
            "tzdata backzone carries the row with no comment/citation, and "
            "its header states the pre-1990 default source is Shanks & "
            "Pottenger (2003), 'contains many errors and cites no sources'. "
            "No 1934 AOF instrument was located (per-colony JOs not searched "
            "issue-by-issue). Endpoint consistent with Gould 1935 (Circular "
            "406, Table 4; src_us_nbs_circ406_gould_1935), which lists French "
            "Guinea at -1 in 1935 -- that does NOT prove the 1934-02-26 date "
            "or the pre-1934 GMT offset. Current tzdb main file links Conakry "
            "to Africa/Abidjan (GMT from 1912, no -1 interval), i.e. present "
            "tzdb disagrees with the seed entirely. " + AOF_OPEN),
    ],
    "bamako-ml": [
        row("1934-02-26T00:00:00Z", 0, -3600, "GMT", "-01", "decree",
            "Mop-up-98 (t9c-guinea-1934-disputed), 2026-10-26: DISPUTED "
            "annotation row restating the seed's Africa/Bamako "
            "1934-02-26T00:00:00Z GMT->-01 values exactly; merged timeline "
            "unchanged, NOT a correction. The instant is Shanks-derived "
            "(tzdata backzone, no comment/citation; pre-1990 default Shanks & "
            "Pottenger, 'contains many errors and cites no sources'). No 1934 "
            "AOF instrument was located. The -1 interval the row opens "
            "(to 1960-06-20 in Shanks) is CONTRADICTED for 1956: the 1959 "
            "American Nautical Almanac (corrected to Dec 1956) lists French "
            "Sudan at GMT, as reported on the tz list 2021-09-29 (second-hand; "
            "the Almanac page was not read directly this run). No clean "
            "French-Sudan row was parsed from Gould 1935 Table 4 this run. "
            "Current tzdb main file links Bamako to Africa/Abidjan (GMT from "
            "1912, no -1 interval). " + AOF_OPEN),
    ],
    "nouakchott-mr": [
        row("1934-02-26T00:00:00Z", 0, -3600, "GMT", "-01", "decree",
            "Mop-up-98 (t9c-guinea-1934-disputed), 2026-10-26: DISPUTED "
            "annotation row restating the seed's Africa/Nouakchott "
            "1934-02-26T00:00:00Z GMT->-01 values exactly; merged timeline "
            "unchanged, NOT a correction. The instant is Shanks-derived "
            "(tzdata backzone, no comment/citation; pre-1990 default Shanks & "
            "Pottenger, 'contains many errors and cites no sources'). No 1934 "
            "AOF instrument was located. Endpoint consistent with Gould 1935 "
            "(Circular 406, Table 4; src_us_nbs_circ406_gould_1935), which "
            "lists Mauritania at -1 in 1935 -- that does NOT prove the "
            "1934-02-26 date or the pre-1934 GMT offset. Current tzdb main "
            "file links Nouakchott to Africa/Abidjan (GMT from 1912, no -1 "
            "interval). " + AOF_OPEN),
    ],
    "niamey-ne": [
        row("1934-02-26T01:00:00Z", -3600, 0, "-01", "GMT", "decree",
            "Mop-up-98 (t9c-guinea-1934-disputed), 2026-10-26: DISPUTED "
            "annotation row restating the seed's Africa/Niamey "
            "1934-02-26T01:00:00Z -01->GMT values exactly; merged timeline "
            "unchanged, NOT a correction -- and the seed's post-1934 state is "
            "REFUTED AS STATED (with the OCR caveat below): Gould 1935 "
            "(Circular 406, Table 4; src_us_nbs_circ406_gould_1935) lists "
            "Niger Territory at +1 in 1935, contradicting the seed's 0 until "
            "1960 (barring an undocumented 1934-35 reversal, for which no "
            "source was found). No replacement instant is encodable from a "
            "snapshot, so the row is annotated, not deleted or corrected. The "
            "tz list (2010) already doubted this zone ('might just be a "
            "typo'); Shanks is the sole source for the claimed -1 interval "
            "1912-1934. Caveat: this run's Gould readings rest on the PDF's "
            "OCR text layer (merged rows); page-image confirmation is open. "
            "See also the 1960 annotation row on this city: the whole "
            "pre-1960 Niamey history is now treated as disputed. " + AOF_OPEN),
        row("1960-01-01T00:00:00Z", 0, 3600, "GMT", "WAT", "decree",
            "Mop-up-98 (t9c-guinea-1934-disputed), 2026-10-26: DISPUTED "
            "annotation row restating the seed's Africa/Niamey "
            "1960-01-01T00:00:00Z GMT->WAT values exactly; merged timeline "
            "unchanged, NOT a correction. Doubtful as stated because Gould "
            "1935 (Circular 406, Table 4; src_us_nbs_circ406_gould_1935) "
            "already shows Niger Territory at +1 in 1935, so a 1960 adoption "
            "is implausible; the true +1 adoption date is unknown. "
            + AOF_OPEN),
    ],
    "porto-novo-bj": [
        row("1934-02-26T00:00:00Z", 0, 3600, "GMT", "WAT", "decree",
            "Mop-up-98 (t9c-guinea-1934-disputed), 2026-10-26: DISPUTED "
            "annotation row restating the seed's Africa/Porto-Novo "
            "1934-02-26T00:00:00Z GMT->WAT values exactly; merged timeline "
            "unchanged, NOT a correction -- and the seed's post-1934 state is "
            "REFUTED AS STATED (with the OCR caveat below): Gould 1935 "
            "(Circular 406, Table 4; src_us_nbs_circ406_gould_1935) lists "
            "Dahomey at GMT (0) in 1935, so the +1 adoption happened AFTER "
            "1935. No replacement instant is encodable from a snapshot. "
            "Whitman's '1946' exists only as a one-line tzdb backzone-comment "
            "paraphrase ('Whitman says they switched to 1:00 in 1946, not "
            "1934; go with Shanks & Pottenger'); the book is undated (UCLA "
            "copy) and was not located this run, so the year 1946 is "
            "unverified although its direction (later than 1934) matches "
            "Gould. Caveat: this run's Gould readings rest on the PDF's OCR "
            "text layer (merged rows); page-image confirmation is open. "
            + AOF_OPEN),
    ],
    "cotonou-bj": [
        row("1934-02-26T00:00:00Z", 0, 3600, "GMT", "WAT", "decree",
            "Mop-up-98 (t9c-guinea-1934-disputed), 2026-10-26: DISPUTED "
            "annotation row restating the seed's Africa/Porto-Novo "
            "1934-02-26T00:00:00Z GMT->WAT values exactly (Cotonou shares "
            "Porto-Novo's seed zone); merged timeline unchanged, NOT a "
            "correction -- and the seed's post-1934 state is REFUTED AS "
            "STATED (with the OCR caveat below): Gould 1935 (Circular 406, "
            "Table 4; src_us_nbs_circ406_gould_1935) lists Dahomey at GMT (0) "
            "in 1935, so the +1 adoption happened AFTER 1935. No replacement "
            "instant is encodable from a snapshot. Whitman's '1946' exists "
            "only as a one-line tzdb backzone-comment paraphrase; the book "
            "was not located this run, so the year is unverified although "
            "its direction matches Gould. Caveat: Gould readings rest on the "
            "PDF's OCR text layer (merged rows); page-image confirmation is "
            "open. " + AOF_OPEN),
    ],
    "ndjamena-td": [
        row("1979-10-13T23:00:00Z", 3600, 7200, "WAT", "WAST", "dst",
            "Mop-up-98 (t9c-chad-1979-disputed), 2026-10-26: DISPUTED "
            "annotation row restating the seed's Africa/Ndjamena "
            "1979-10-13T23:00:00Z WAT->WAST values exactly (local: 1979-10-14 "
            "00:00 WAT -> 01:00 WAST); merged timeline unchanged, NOT a "
            "correction. The seed's Africa/Ndjamena entry carries zero "
            "tzdata comments, and the africa header's pre-1990 default is "
            "Shanks & Pottenger, 'contains many errors and cites no sources'. "
            "No Chadian instrument, gazette text, press report, or "
            "independent secondary was located; every secondary repeating "
            "the date is tzdata-derived. PATTERN ANOMALY: forward in October, "
            "back in March is a southern-hemisphere DST schedule, but "
            "N'Djamena is at 12.11N -- suspicion of a Shanks hemisphere / "
            "transcription error, NOT a refutation (a GUNT winter advance "
            "cannot be excluded). " + CHAD_OPEN),
        row("1980-03-07T22:00:00Z", 7200, 3600, "WAST", "WAT", "dst",
            "Mop-up-98 (t9c-chad-1979-disputed), 2026-10-26: DISPUTED "
            "annotation row restating the seed's Africa/Ndjamena "
            "1980-03-07T22:00:00Z WAST->WAT values exactly (local: 1980-03-08 "
            "00:00 WAST -> 1980-03-07 23:00 WAT); merged timeline unchanged, "
            "NOT a correction. Same evidentiary position as the October "
            "1979 row: zero tzdata comments, Shanks-default provenance, no "
            "primary or independent secondary located. The March 1980 "
            "fighting resumption in N'Djamena (secondary chronology only) "
            "makes an orderly nationwide clock decree that week less likely "
            "but not impossible; the two instants stand or fall together. "
            + CHAD_OPEN),
    ],
}

# ---- pre-checks: seed rows match, override counts as expected, chain holds ----
EXPECTED_COUNTS = {
    "conakry-gn": 2, "bamako-ml": 0, "nouakchott-mr": 2, "niamey-ne": 2,
    "porto-novo-bj": 2, "cotonou-bj": 2, "ndjamena-td": 2,
}
for key, rows in ROWS.items():
    entry = cities[key]
    assert len(entry["overrides"]) == EXPECTED_COUNTS[key], (key, len(entry["overrides"]))
    zone_rows = {t["at_utc"]: t for t in zones[entry["default_zone"]]["transitions"]}
    for r in rows:
        seed = zone_rows.get(r["at_utc"])
        assert seed is not None, (key, r["at_utc"], "no such seed row")
        assert (seed["offset_before_s"], seed["offset_after_s"]) == (r["offset_before_s"], r["offset_after_s"]), (key, r["at_utc"], seed)
        assert (seed["abbr_before"], seed["abbr_after"]) == (r["abbr_before"], r["abbr_after"]), (key, r["at_utc"], seed)

# Chain check on the merged timeline with annotation rows REPLACING seed
# rows at the same instant (annotation semantics): effective offset sequence
# must be identical to the seed's, and strictly increasing throughout.
for key, rows in ROWS.items():
    entry = cities[key]
    zt = zones[entry["default_zone"]]["transitions"]
    # Seed rows, then existing overrides, then new rows: last-wins per
    # instant models override semantics (an override at a seed instant
    # replaces that seed row; T11 rows at distinct instants just join).
    full = [(t["at_utc"], t["offset_before_s"], t["offset_after_s"]) for t in zt]
    full += [(r["at_utc"], r["offset_before_s"], r["offset_after_s"]) for r in entry["overrides"]]
    full += [(r["at_utc"], r["offset_before_s"], r["offset_after_s"]) for r in rows]
    # Replace seed entries at annotation instants, then sort and check chain.
    by_at = {}
    for at, b, a in full:
        by_at[at] = (b, a)  # annotation rows come last, so they win
    seq = sorted(by_at.items())
    ats = [a for a, _ in seq]
    assert ats == sorted(set(ats)), (key, "duplicate/non-increasing instants")
    prev_after = None
    for at, (b, a) in seq:
        if prev_after is not None and b is not None:
            assert b == prev_after, (key, at, "chain break", b, prev_after)
        prev_after = a

for key, rows in ROWS.items():
    cities[key]["overrides"].extend(rows)
    cities[key]["overrides"].sort(key=lambda r: r["at_utc"])

json.dump(cities, open(cities_p, "w"), indent=2, ensure_ascii=False)
open(cities_p, "a").write("\n")
json.dump(reg, open(reg_p, "w"), indent=2, ensure_ascii=False)
open(reg_p, "a").write("\n")

after = json.load(open(cities_p))
after_reg = json.load(open(reg_p))
assert len(after) == n_keys_before, (len(after), n_keys_before)
assert sum(1 for v in after.values() if isinstance(v, dict)) == n_cities_before
assert len(after_reg) == n_reg_before + 1, (len(after_reg), n_reg_before)
for key, rows in ROWS.items():
    assert len(after[key]["overrides"]) == EXPECTED_COUNTS[key] + len(rows), key
print("mop98 encode OK: keys", n_keys_before, "->", len(after),
      "; registry", n_reg_before, "->", len(after_reg),
      "; rows added:", sum(len(v) for v in ROWS.values()),
      "; cities touched:", len(ROWS))
