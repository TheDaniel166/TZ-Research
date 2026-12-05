#!/usr/bin/env python3
"""Mop-up-243 encoder (mop-242 AOF follow-through, 2026-11-13).

Headlines (all primary/PD/facts-only; 2 text-tier passes + 2 parent live-browser
sessions, 6 legs):
  - WESTERN-NIGER BRACKET NARROWED TO (1970-04, 1970-05] — a one-month window.
    Air Almanac 1971 MY-AG (HathiTrust uiug.30112106762435, STANDARD TIMES
    'Corrected to May 1970', p. A-21 seq 277) already lists Niger in List I at
    +1 ('Niger .. .. .. .. 01'), while BNA 1972 ('Corrected to April 1970')
    still names Niger at GMT. The 1970 MY-AG (corrected May 1969) and 1970 S-D
    (corrected Sep 1969) both still show Niger in List II at GMT; 1971 S-D
    (corrected Sep 1970) confirms +1. All four tables read at page-image grade
    from the UIUC copies (HathiTrust Record 000499262). The correction dates
    are per-part (May/Sep 1969, May/Sep 1970 — each ~12 months before the
    part's months), CONFIRMING the per-part lag model and refuting the
    annual-reprint model (the mop-242 premise that the 1970 MY-AG/S-D dates
    'fall inside the window' was wrong — they are May/Sep 1969). Niger is
    named individually in all four tables; no 'W. African Republic(s)' label
    appears anywhere. The seed's Niamey 1960-01-01 +1 instant is now
    contradicted by explicit GMT namings through April 1970 — ten years later.
    Row stays DISPUTED, values unchanged.
  - DAHOMEY BRACKET UNCHANGED (1955-07, 1955-12]: BNA 1958 read FIRSTHAND
    (American printing, HathiTrust uc1.$b524966, first unified volume) —
    STANDARD TIMES table exists, pp. 262-265, but carries NO 'Corrected to'
    phrasing and NO month, only '(including changes notified in 1955)';
    Dahomey listed individually at -01 (= +1 on GMT), single alphabetical
    list, no List I/II split. The December-1955 date is the PREFACE date
    (p. 3, 'December, 1955'), NOT a table correction date — the mop-242
    extrapolation is therefore NOT confirmed by the table itself, and the
    bracket cannot be narrowed to November vs December. BNA 1957 (American,
    uc1.$b524965) has NO standard-times table at all — the table debuted in
    1958, so the correction-date extrapolation series starts at 1958 and the
    1957 volume cannot supply an earlier term. Connaissance des temps 1956 is
    CLOSED as a witness (published September 1954 — cannot witness a late-1955
    change). Ephémérides Nautiques 1956 exists (Bureau des Longitudes, 1955,
    473 pp.) but no digitised copy outside Gallica was found.

This run encodes:
  - 6 new registry sources (Air Almanac 1970 MY-AG/S-D, 1971 MY-AG/S-D;
    American Nautical Almanac 1958 + 1957);
  - 3 city-row note enrichments (niamey-ne 1960 disputed row; porto-novo-bj +
    cotonou-bj 1934 no-op rows) — 0 new override rows (bracket moves only; no
    replacement instant is encodable);
  - 3 followup items worked (mop242-western-niger-narrow-1970,
    mop242-bna-1958-firsthand, mop242-dahomey-french-witnesses) + 2 new
    followup items;
    research_progress.json completed[] + lock clear;
    CHANGELOG 0.284.0; ATTRIBUTIONS.md regenerated; validate.py afterwards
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
assert n_reg_before == 1976, n_reg_before
assert prog["current"] == "mop-up-243", prog["current"]

reg_before = copy.deepcopy(reg)
cities_before = copy.deepcopy(cities)

# ---------------------------------------------------------------- 1. New registry sources
NEW_SOURCES = {
    "src_mop243_air_almanac_1970_myag": {
        "id": "src_mop243_air_almanac_1970_myag",
        "title": "The Air Almanac 1970, May-August part (HathiTrust, UIUC copy, htid uiug.30112106762419)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106762419",
        "license": "Public domain — U.S. government publication (U.S. Naval Observatory / H.M. Nautical Almanac Office)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-243 Pass A (catalogue leg) + parent live-browser leg 1 (07:22-07:34 UTC): htid recovered by Pass A from the record page (outlink 255) via the resolved PageTurner URL in the 403 error detail; VERIFIED in the live browser. STANDARD TIMES table, printed pp. A-20 to A-23 (seq 276-279 of 340 scans), 'Corrected to May 1969', read at page-image grade: Niger in LIST II at GMT (p. A-22, seq 278, named individually, Morocco column). Niger absent from List I (List I has separate 'Nigeria, Republic of .. 01' on A-21). In-text search 'Niger': exactly 1 hit (seq 278). PREMISE CORRECTION: the mop-242 premise that the 1970 MY-AG/S-D correction dates 'fall inside the window' was wrong — the table is corrected ~12 months before the part's months (May 1969, not May 1970). Catalogue: HathiTrust Record 000499262; PD / Full view, UIUC (Google-digitized).",
    },
    "src_mop243_air_almanac_1970_sd": {
        "id": "src_mop243_air_almanac_1970_sd",
        "title": "The Air Almanac 1970, September-December part (HathiTrust, UIUC copy, htid uiug.30112106762401)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106762401",
        "license": "Public domain — U.S. government publication (U.S. Naval Observatory / H.M. Nautical Almanac Office)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-243 Pass A (catalogue leg) + parent live-browser leg 1 (07:22-07:34 UTC): htid recovered by Pass A from the record page (outlink 254); VERIFIED in the live browser. STANDARD TIMES table, printed pp. A-20 to A-23 (seq 276-279 of 342 scans), 'Corrected to September 1969', read at page-image grade: Niger in LIST II at GMT (p. A-22, seq 278, named individually, same wording/footnotes as MY-AG). In-text search 'Niger': exactly 1 hit (seq 278). Same premise correction as the MY-AG part (Sep 1969, not Sep 1970). Catalogue: HathiTrust Record 000499262; PD / Full view, UIUC (Google-digitized).",
    },
    "src_mop243_air_almanac_1971_myag": {
        "id": "src_mop243_air_almanac_1971_myag",
        "title": "The Air Almanac 1971, May-August part (HathiTrust, UIUC copy, htid uiug.30112106762435)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106762435",
        "license": "Public domain — U.S. government publication (U.S. Naval Observatory / H.M. Nautical Almanac Office)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-243 Pass A (catalogue leg) + parent live-browser leg 1 (07:22-07:34 UTC): htid resolved by Pass A from the Bibliographic API JSON (outlink 270); VERIFIED in the live browser. STANDARD TIMES table, printed pp. A-20 to A-23 (seq 276-279 of 340 scans), 'Corrected to May 1970' — a PER-PART correction date, not January 1970 — read at page-image grade. KEY RESULT: Niger in LIST I at +1 (p. A-21, seq 277, named individually: 'Niger .. .. .. .. 01', directly above 'Nigeria, Republic of .. .. .. 01'); Niger ABSENT from List II (p. A-22 Morocco column now 'Morocco* / Principe / Rio de Oro‡', no Niger). In-text search 'Niger': exactly 1 hit (seq 277). NARROWS the western-Niger bracket to (1970-04, 1970-05] (BNA 1972, corrected Apr 1970, still GMT). Confirms the per-part lag model. Catalogue: HathiTrust Record 000499262; PD / Full view, UIUC (Google-digitized).",
    },
    "src_mop243_air_almanac_1971_sd": {
        "id": "src_mop243_air_almanac_1971_sd",
        "title": "The Air Almanac 1971, September-December part (HathiTrust, UIUC copy, htid uiug.30112106762450)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106762450",
        "license": "Public domain — U.S. government publication (U.S. Naval Observatory / H.M. Nautical Almanac Office)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-243 Pass A (catalogue leg) + parent live-browser leg 1 (07:22-07:34 UTC): htid resolved by Pass A from the Bibliographic API JSON (outlink 269); VERIFIED in the live browser. STANDARD TIMES table, printed pp. A-20 to A-23 (seq 276-279 of 342 scans), 'Corrected to September 1970', read at page-image grade: Niger in LIST I at +1 (p. A-21, seq 277, 'Niger .. .. .. .. 01', above 'Nigeria, Republic of .. .. .. 01'); absent from List II (p. A-22, seq 278). Confirms the 1971 MY-AG +1 reading and the Sep 1970 upper bound. In-text search never returned (stuck 'Searching...' ~45 s); table located via the seq 276-279 layout and read directly from the A-21 page image. Catalogue: HathiTrust Record 000499262; PD / Full view, UIUC (Google-digitized).",
    },
    "src_mop243_ana_1958": {
        "id": "src_mop243_ana_1958",
        "title": "The American Nautical Almanac for the Year 1958 (U.S. Naval Observatory; HathiTrust UC copy uc1.$b524966) — STANDARD TIMES table, pp. 262-265",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uc1.%24b524966",
        "license": "Public domain — U.S. government publication (joint H.M. Nautical Almanac Office / U.S. Naval Observatory; first unified volume)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-243 Pass B (catalogue leg) + parent live-browser leg 2 (07:34-07:47 UTC): the American printing of the unified 1958 volume is content-identical to the British edition apart from title pages (Clemence & Sadler 1956; USNO history; IAU Commission 4), so it stands in for the British edition, which is not full-view online (archive.org copy is controlled-lending, all text derivatives private). STANDARD TIMES table EXISTS, printed pp. 262-265 (seq 286-289 of 346 scans), read at page-image grade. Heading: 'The following list shows the standard times adopted in most countries of the world (including changes notified in 1955); the times given are to be applied to Standard Time to give G.M.T.' — NO 'Corrected to' phrasing and NO month in the table; the December-1955 date is the PREFACE date (p. 3, seq 11, 'December, 1955'), so the mop-242 extrapolation is NOT confirmed by the table itself. Dahomey listed individually at '-01' (= +1 on GMT), p. 262 right-hand column; single alphabetical list — NO List I / List II split in this edition. Full-text search 'Dahomey': 1 hit in the whole volume. Contrast: Togoland p. 265 at '00' (G.M.T.). The 1958 table shows Dahomey already at +1 but cannot narrow the (1955-07, 1955-12] bracket to November vs December. Catalogue: HathiTrust Record 006085044; PD / Full view, UC (Google-digitized).",
    },
    "src_mop243_ana_1957": {
        "id": "src_mop243_ana_1957",
        "title": "The American Nautical Almanac for the Year 1957 (U.S. Naval Observatory; HathiTrust UC copy uc1.$b524965) — negative record: no standard-times table",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uc1.%24b524965",
        "license": "Public domain — U.S. government publication",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-243 Pass B (catalogue leg) + parent live-browser leg 2 (07:34-07:47 UTC): read firsthand, HathiTrust UC copy (312 scans, Public Domain, Google-digitized). The STANDARD TIMES table does NOT exist in 1957: full-text searches for 'STANDARD TIMES' and 'Dahomey' both return 'No results found' (the same searches return 6 and 1 hits respectively in the 1958 volume). The pages holding the table in 1958 contain other material in 1957, verified on page images: p. 259 (seq 271) 'STARS 1957 JULY–DECEMBER'; p. 261 (seq 273) 'AZIMUTH OF POLARIS, 1957'; p. 262 (seq 274) 'LATITUDE BY POLARIS, 1957 — FIRST CORRECTION'; p. 263 (seq 275) 'LATITUDE BY POLARIS, 1957 — SECOND/THIRD CORRECTION'. Preface (p. 3, seq 7): arrangement 'the same as in the volume for 1956'; back matter = Explanation, supplementary list of 172 stars, Polaris tables — no Standard Times table. The table therefore DEBUTED in the 1958 volume (first unified volume); the correction-date extrapolation series starts at 1958 and the 1957 volume cannot supply an earlier term. Catalogue: HathiTrust Record 006085044; PD / Full view, UC.",
    },
}
for k, v in NEW_SOURCES.items():
    assert k not in reg, k
    reg[k] = v

# ---------------------------------------------------------------- 2. City-row note enrichments (0 new rows)
def append_note(city_key, at_utc, text):
    rows = cities[city_key]["overrides"]
    row = next(r for r in rows if r["at_utc"] == at_utc)
    assert text not in row["note"]
    row["note"] = row["note"] + " " + text

append_note("niamey-ne", "1960-01-01T00:00:00Z",
    "[Mop-up-243 (2026-11-13): BRACKET NARROWED TO (1970-04, 1970-05] — a one-month window. "
    "Air Almanac 1971 MY-AG (HathiTrust uiug.30112106762435, STANDARD TIMES 'Corrected to May 1970', "
    "List I p. A-21, seq 277) already lists Niger at +1 ('Niger .. .. .. .. 01'), while BNA 1972 "
    "('Corrected to April 1970') still names Niger in List II at GMT. The 1970 MY-AG (corrected May 1969) "
    "and 1970 S-D (corrected Sep 1969) both still show Niger in List II at GMT; 1971 S-D (corrected Sep 1970) "
    "confirms +1 — all four tables read at page-image grade from the UIUC copies "
    "(src_mop243_air_almanac_1970_myag, src_mop243_air_almanac_1970_sd, "
    "src_mop243_air_almanac_1971_myag, src_mop243_air_almanac_1971_sd). PER-PART LAG MODEL CONFIRMED: "
    "correction dates are per-part (May/Sep 1969, May/Sep 1970), refuting the annual-reprint model and "
    "correcting the mop-242 premise that the 1970 MY-AG/S-D dates 'fall inside the window' (they are "
    "May/Sep 1969). Niger is named individually in all four tables; no 'W. African Republic(s)' label "
    "appears anywhere. The seed's 1960-01-01 GMT->+1 instant is now contradicted by explicit GMT namings "
    "through April 1970 — ten years later. CAVEAT: almanac tables can lag reality, so this is not proof "
    "the seed is wrong — the row stays DISPUTED, values unchanged, NO cancellation encoded. Next step: "
    "the JORN instrument itself (BnF print FOL-O3W-149) — the only route to an exact instant now that the "
    "bracket is one month wide.]")

dahomey_text = (
    "[Mop-up-243 (2026-11-13): Dahomey +1 adoption bracket UNCHANGED at (1955-07, 1955-12]. "
    "BNA 1958 read FIRSTHAND (American printing, HathiTrust uc1.$b524966, first unified volume; "
    "src_mop243_ana_1958): STANDARD TIMES table exists, pp. 262-265, but carries NO 'Corrected to' "
    "phrasing and NO month — only '(including changes notified in 1955)'; Dahomey listed individually "
    "at '-01' (= +1 on GMT), single alphabetical list, no List I/II split. The December-1955 date is the "
    "PREFACE date (p. 3, 'December, 1955'), NOT a table correction date — the mop-242 extrapolation is "
    "therefore NOT confirmed by the table itself, and the bracket cannot be narrowed to November vs "
    "December. BNA 1957 (American, uc1.$b524965; src_mop243_ana_1957) has NO standard-times table at all "
    "— the table debuted in 1958, so the correction-date extrapolation series starts at 1958. "
    "Connaissance des temps 1956 is CLOSED as a witness (published September 1954 — cannot witness a "
    "late-1955 change). Ephémérides Nautiques 1956 exists (Bureau des Longitudes, 1955, 473 pp.) but no "
    "digitised copy outside Gallica was found. The adoption instrument itself is still unlocated; BnF "
    "print FOL-LC12-352 (1948-1958) remains the best route to it.]"
)
append_note("porto-novo-bj", "1934-02-26T00:00:00Z", dahomey_text)
append_note("cotonou-bj", "1934-02-26T00:00:00Z", dahomey_text)

# ---------------------------------------------------------------- 3. Registry note append (BNA 1958 restricted-scan record)
old = reg["src_mop242_bna1958_restricted"]["note"]
add = (" [Mop-up-243, 2026-11-13: SUPERSEDED as the route — the American printing of the unified 1958 "
       "volume is full-view on HathiTrust (Record 006085044, UC uc1.$b524966) and was read firsthand in "
       "the parent live-browser leg 2 (src_mop243_ana_1958). The restricted archive.org scan remains "
       "unborrowed; no borrow is needed now.]")
assert add not in old
reg["src_mop242_bna1958_restricted"]["note"] = old + add

# ---------------------------------------------------------------- 4. research_progress.json: followups
fu = prog["followups"]["items"]

def annotate(key, text):
    assert key in fu, key
    assert text not in fu[key].get("detail", "")
    fu[key]["detail"] = fu[key].get("detail", "") + " " + text

fu["mop242-western-niger-narrow-1970"]["status"] = "worked-mop-up-243"
annotate("mop242-western-niger-narrow-1970",
    "[Mop-up-243, 2026-11-13: WORKED. All four Air Almanac parts read at page-image grade in the parent "
    "live-browser leg 1 (07:22-07:34 UTC) from HathiTrust Record 000499262 (UIUC copies). 1970 MY-AG "
    "(uiug.30112106762419, 'Corrected to May 1969') and 1970 S-D (uiug.30112106762401, 'Corrected to "
    "September 1969'): Niger still in List II at GMT. 1971 MY-AG (uiug.30112106762435, 'Corrected to May "
    "1970'): Niger in List I at +1 ('Niger .. .. .. .. 01', p. A-21 seq 277). 1971 S-D "
    "(uiug.30112106762450, 'Corrected to September 1970'): Niger in List I at +1. BRACKET NARROWED to "
    "(1970-04, 1970-05] — a one-month window. PREMISE CORRECTION: the staged expectation that the 1970 "
    "MY-AG/S-D correction dates fall inside the window was wrong; the per-part lag model is confirmed "
    "(correction ~12 months before the part's months). New registry sources src_mop243_air_almanac_"
    "1970_myag, _1970_sd, _1971_myag, _1971_sd. Next: the JORN instrument itself (BnF print FOL-O3W-149) "
    "for the exact instant.]")

fu["mop242-bna-1958-firsthand"]["status"] = "worked-mop-up-243"
annotate("mop242-bna-1958-firsthand",
    "[Mop-up-243, 2026-11-13: WORKED — firsthand read COMPLETED via the American printing (HathiTrust "
    "Record 006085044, UC uc1.$b524966), read at page-image grade in the parent live-browser leg 2 "
    "(07:34-07:47 UTC). STANDARD TIMES table exists, pp. 262-265, but carries NO 'Corrected to' phrasing "
    "and NO month — only '(including changes notified in 1955)'; Dahomey listed individually at '-01' "
    "(= +1 on GMT). The December-1955 date is the PREFACE date, NOT a table correction date — the mop-242 "
    "extrapolation is NOT confirmed by the table itself, so the bracket cannot be narrowed to November vs "
    "December. BNA 1957 (UC uc1.$b524965) has NO standard-times table at all — the table debuted in 1958, "
    "so the extrapolation series starts at 1958. New registry sources src_mop243_ana_1958, "
    "src_mop243_ana_1957. The restricted archive.org scan (src_mop242_bna1958_restricted) needs no borrow "
    "now. Bracket stands at (1955-07, 1955-12].]")

fu["mop242-dahomey-french-witnesses"]["status"] = "worked-mop-up-243"
annotate("mop242-dahomey-french-witnesses",
    "[Mop-up-243, 2026-11-13: WORKED in part. (a) Ephémérides Nautiques 1956: exists (Bureau des "
    "Longitudes, 1955, 473 pp., Gauthier-Villars); no HathiTrust record, no archive.org item, no Google "
    "Books copy found — print/BnF remains the only route (re-staged below). (b) Connaissance des temps "
    "1956: CLOSED as a witness — IAU report (Kahrstedt): 'le volume pour 1956 a paru, en effet, dès "
    "Septembre 1954', so it cannot witness a late-1955 change even if read. (c) Annuaire 1956: still no "
    "non-Gallica digitised copy; BnF print is the remaining route (re-staged below). Bracket stands at "
    "(1955-07, 1955-12].]")

NEW_ITEMS = {
    "mop243-western-niger-jorn-instrument": {
        "status": "open",
        "detail": "[Mop-up-243, 2026-11-13] JORN INSTRUMENT for the western-Niger GMT->+1 move: the bracket is now "
        "(1970-04, 1970-05] — a one-month window — so only the JORN instrument itself gives an exact "
        "instant. Route: BnF print JORN (Journal Officiel de la République du Niger) FOL-O3W-149, "
        "Tolbiac, 1959-1977 (record cb328020893) — the 1970 issues readable on site (human step). "
        "CRL microfilm FOG MF-235 covers 1962-1987 but has no reel-to-year map for the 1970 reels. "
        "Also still open: Air Almanac 1970 MY-AG/S-D parts are done; no further almanac narrowing is "
        "available inside a one-month window."
    },
    "mop243-dahomey-en1956-annuaire1956": {
        "status": "open",
        "detail": "[Mop-up-243, 2026-11-13] FRENCH WITNESSES for the Dahomey +1 bracket (1955-07, 1955-12], "
        "remaining routes only: (a) Ephémérides Nautiques 1956 (Bureau des Longitudes, 1955, 473 pp., "
        "Gauthier-Villars) — establish its cutoff month and whether it carries a standard-times / "
        "'heures légales' table naming Dahomey at all; only a cutoff in Aug-Nov 1955 helps; print/BnF "
        "or a non-Gallica digitised copy (Gallica is the known digitised host — blocked in the text "
        "tier; needs the live browser or a human BnF read). Also check EN 1957 for the same. "
        "(b) Annuaire du Bureau des Longitudes 1956 via BnF print (Tolbiac) once a reader is available. "
        "(c) JO du Dahomey instrument itself, BnF print FOL-LC12-352 (1948-1958, full run). "
        "Connaissance des temps 1956 is CLOSED (published Sep 1954)."
    },
}
for k, v in NEW_ITEMS.items():
    assert k not in fu, k
    fu[k] = v

prog["followups"]["date"] = "2026-11-13"
prog["followups"]["pass"] = "mop-up-243"

# ---------------------------------------------------------------- 5. research_progress.json: complete + clear lock
prog["completed"].append({
    "id": "mop-up-243",
    "date": "2026-11-13",
    "summary": "Mop-up-243 (mop-242 AOF follow-through) via 2 text-tier passes + 2 parent live-browser sessions (6 legs), all primary/PD/facts-only. 819 cities (+0), 1982 sources (+6), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — WESTERN-NIGER BRACKET NARROWED TO (1970-04, 1970-05]: Air Almanac 1971 MY-AG (htid uiug.30112106762435, STANDARD TIMES 'Corrected to May 1970', List I p. A-21 seq 277) already lists Niger at +1 ('Niger .. 01'), while BNA 1972 ('Corrected to April 1970') still names Niger at GMT; 1970 MY-AG (corrected May 1969) and 1970 S-D (corrected Sep 1969) still show Niger at GMT; 1971 S-D (corrected Sep 1970) confirms +1 — all four tables read at page-image grade from the UIUC copies (HathiTrust Record 000499262). Per-part lag model CONFIRMED (correction ~12 months before the part's months), refuting the annual-reprint model and correcting mop-242's premise that the 1970 MY-AG/S-D dates fall inside the window. Niger named individually in all four tables; no 'W. African Republic(s)' label anywhere. The seed's Niamey 1960-01-01 +1 instant is now contradicted by explicit GMT namings through April 1970 — ten years later; the niamey-ne 1960 row stays DISPUTED. HEADLINE — DAHOMEY BRACKET UNCHANGED (1955-07, 1955-12]: BNA 1958 read FIRSTHAND (American printing, HathiTrust uc1.$b524966, first unified volume) — STANDARD TIMES table exists pp. 262-265 but carries NO 'Corrected to' phrasing and NO month, only '(including changes notified in 1955)'; Dahomey listed individually at -01 (= +1 on GMT), single alphabetical list, no List I/II split. The December-1955 date is the PREFACE date, NOT a table correction date — the mop-242 extrapolation is NOT confirmed by the table itself. BNA 1957 (uc1.$b524965) has NO standard-times table at all — the table debuted in 1958, so the extrapolation series starts at 1958. Connaissance des temps 1956 CLOSED as a witness (published September 1954). Ephémérides Nautiques 1956 exists (Bureau des Longitudes, 1955, 473 pp.) but no digitised copy outside Gallica was found. Next legs: JORN instrument (BnF print FOL-O3W-149) for the western-Niger exact instant; EN 1956 / Annuaire 1956 / JO Dahomey print (FOL-LC12-352) for Dahomey."
})
prog["current"] = None
prog["current_started_at"] = None
prog["updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# ---------------------------------------------------------------- 6. Write back + verify counts
json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
json.dump(prog, open(PROG, "w"), indent=1, ensure_ascii=False)

after_sources = len(json.load(open(REG)))
assert after_sources == 1982, after_sources
after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
assert after_keys == 820 and after_cities == 819, (after_keys, after_cities)
assert json.load(open(PROG))["current"] is None
# cities.json must differ ONLY by the 3 note enrichments: verify no override added/removed
before_rows = sum(len(v.get("overrides", [])) for v in cities_before.values() if isinstance(v, dict))
after_rows = sum(len(v.get("overrides", [])) for v in json.load(open(CITIES)).values() if isinstance(v, dict))
assert before_rows == after_rows, (before_rows, after_rows)
print(f"OK: cities 819->{after_cities} (+0), sources {n_reg_before}->{after_sources} (+6), override rows {before_rows}->{after_rows} (+0)")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.284.0] - 2026-11-13

Mop-up-243 (mop-242 AOF follow-through) via 2 text-tier passes + 2 parent live-browser sessions (6 legs), all primary/PD/facts-only. 819 cities (+0), 1982 sources (+6), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — WESTERN-NIGER BRACKET NARROWED TO (1970-04, 1970-05]: Air Almanac 1971 MY-AG (htid uiug.30112106762435, STANDARD TIMES 'Corrected to May 1970', List I p. A-21 seq 277) already lists Niger at +1 ('Niger .. 01'), while BNA 1972 ('Corrected to April 1970') still names Niger at GMT; 1970 MY-AG (corrected May 1969) and 1970 S-D (corrected Sep 1969) still show Niger at GMT; 1971 S-D (corrected Sep 1970) confirms +1 — all four tables read at page-image grade from the UIUC copies (HathiTrust Record 000499262). Per-part lag model CONFIRMED (correction ~12 months before the part's months), refuting the annual-reprint model and correcting mop-242's premise that the 1970 MY-AG/S-D dates fall inside the window. Niger named individually in all four tables; no 'W. African Republic(s)' label anywhere. The seed's Niamey 1960-01-01 +1 instant is now contradicted by explicit GMT namings through April 1970 — ten years later; the niamey-ne 1960 row stays DISPUTED. HEADLINE — DAHOMEY BRACKET UNCHANGED (1955-07, 1955-12]: BNA 1958 read FIRSTHAND (American printing, HathiTrust uc1.$b524966, first unified volume) — STANDARD TIMES table exists pp. 262-265 but carries NO 'Corrected to' phrasing and NO month, only '(including changes notified in 1955)'; Dahomey listed individually at -01 (= +1 on GMT), single alphabetical list, no List I/II split. The December-1955 date is the PREFACE date, NOT a table correction date — the mop-242 extrapolation is NOT confirmed by the table itself. BNA 1957 (uc1.$b524965) has NO standard-times table at all — the table debuted in 1958, so the extrapolation series starts at 1958. Connaissance des temps 1956 CLOSED as a witness (published September 1954). Ephémérides Nautiques 1956 exists (Bureau des Longitudes, 1955, 473 pp.) but no digitised copy outside Gallica was found. Next legs: JORN instrument (BnF print FOL-O3W-149) for the western-Niger exact instant; EN 1956 / Annuaire 1956 / JO Dahomey print (FOL-LC12-352) for Dahomey. Findings: hidden_files/mop243-A-findings.json, mop243-B-findings.json, mop243-browser-legs.json, mop243-browser-legs-2.json; encoder: tools/mop243_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.283.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.284.0 prepended")
