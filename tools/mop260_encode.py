#!/usr/bin/env python3
"""Mop-up-260 encoder (2026-11-15).

0 new override rows (no bracket moved). 3 new registry sources.
Note-only updates: bamako-ml 1960 disputed row; cotonou-bj + porto-novo-bj
1934 no-op rows; registry notes on src_whitman_wtd_biblio and
src_mop232_msu_catalog_folio.
Read-modify-write; city-key count verified before/after.
"""
import json
import sys

DB = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"
cities_path = DB + "/data/cities.json"
reg_path = DB + "/sources/registry.json"

with open(cities_path, encoding="utf-8") as f:
    cities = json.load(f)
with open(reg_path, encoding="utf-8") as f:
    reg = json.load(f)

n_cities_before = len(cities)
n_reg_before = len(reg)

# --- 1. New registry sources -------------------------------------------
new_sources = {
    "src_air_almanac_1957_myag": {
        "id": "src_air_almanac_1957_myag",
        "title": "The Air Almanac for the Year 1957, May-August (HathiTrust uiug.30112106762054)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106762054",
        "license": "Public domain (US government work; US Naval Observatory / US GPO)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-260 parent live-browser legs (2026-11-15 10:14-10:23 UTC): STANDARD TIMES table, Appendix pp. A-18 to A-21, seq 274-277 (located via contents list seq 320, 'A18-A21 Standard times'), 'STANDARD TIMES (Corrected to March 1956)'. Dahomey in List I at +1, p. A-18: 'Dahomey (French West Africa) ... 01' -- later corroboration that +1 was in force by Mar 1956; Dahomey bracket (1955-07, 1955-12] unchanged. French Sudan and Niger appear ONLY inside the List II 'French West Africa' GMT group entry (p. A-20, footnote 1 verbatim: 'Comprises: French Guinea, Ivory Coast, Mauritania, Niger, Senegal, French Sudan and Upper Volta.') -- coarse federation-level grouping; cannot resolve the western -1 pocket (cf. NBS Circular 496 (1950): western French Sudan still -1 in 1950). No bracket effect for either territory. Nigeria List I '... 01' (p. A-19); 'Sudan, Republic of ... 02' (List I, p. A-19); Togoland (French) List II (GMT). In-text search 'Sudan' returned 'No results found' despite the legible footnote -- OCR/search-index gap; findings rest on visual reading of the page image, verified by enlarged view. PD / Full view, UIUC (Google-digitized).",
    },
    "src_mop260_loc_jo_soudan_microfilm": {
        "id": "src_mop260_loc_jo_soudan_microfilm",
        "title": "Library of Congress catalogue -- Journal officiel du Soudan francais (microfilm, KST1.5 .F74)",
        "url": "https://search.catalog.loc.gov/instances/5161e207-c717-5f2f-ab6a-ad23bffdc100",
        "license": "Library of Congress catalogue record (public catalog metadata)",
        "attribution": "Library of Congress",
        "note": "Mop-up-260 parent live-browser leg (2026-11-15 10:13-10:19 UTC): microfilm record LCCN 79648486, OCoLC 5932405, call KST1.5 .F74, 'Microfilm LL-02116 KRG', 18 volumes, semimonthly, Law Library Reading Room (Madison, LM242), cabinet C12 behind C-600 ranges. Holdings (condensed): no.374-no.524 (1922-01-01 to 1928-04-01) ... no.1204-no.1206 (1953-01-01 to 1953-02-01), no.1208-no.1284 (1953-02-15 to 1955-05-15), no.1286-no.1402 (1955-06-01 to 1958-11-24); volume items no.1303-no.1334 (1956), no.1335-no.1367 (1957), no.1368-no.1402 (1958 Jan.-Nov. 24). Jan-Feb 1956 issues ARE held, by inference from the continuous gap-free range no.1286-no.1402 and the 1956 volume -- a concrete reading-room/copy-request route for the French Sudan -1->GMT return instrument. CORRECTS the Conover 331 description as carried in earlier runs: the microfilm has a gap 1942-09-01 to 1953-01-01 (no 1943-1952), and 1953-1958 is continuous, NOT scattered; Jan-Oct 1958 is inside the 1955-1958 range. Print record (LCCN 2013217467, KST1.5 .M35) holds only 1950-1952; no 1956 print issues listed.",
    },
    "src_mop260_ucla_whitman_wtd": {
        "id": "src_mop260_ucla_whitman_wtd",
        "title": "UCLA Library catalogue -- Whitman, 'World Time Differences' (World time differences : standard and zone times throughout the world...)",
        "url": "https://search.library.ucla.edu/discovery/fulldisplay?docid=alma9935827143606533&context=L&vid=01UCS_LAL:UCLA&lang=en",
        "license": "UCLA Library catalogue record (public catalog metadata)",
        "attribution": "UCLA Library",
        "note": "Mop-up-260 parent live-browser leg (2026-11-15 10:13-10:19 UTC): SECOND known holding of Whitman's pamphlet worldwide, refuting the BL-only premise. Author 'Whitman, Edward William.'; title 'World time differences : standard and zone times throughout the world (with dates of adoption in so far as can be ascertained) ; dates of British, continental and other summer times ; illustrations off horoscope calculations.' [catalogue spelling 'off']; London: Whitman Pub. Co., <1965>; 66 pages; subjects Time -- Conversion tables, astrology; OCLC (OCoLC)221621650; MMS ID 9935827143606533; Former System Number 3582714-ucladb. Availability: 'Available at SLF-South (QB209 .W592w [Barcode:A0009379751])'. Matches the BL record X.619/1159, [1965], 66 pp. exactly, and corroborates Eggert's c. 1993 UCLA sighting. The Dahomey '1946' claim itself remains unverified (contents unread); the staged ILL draft (BL whole-item loan first, UCLA second) is unchanged, NOTHING SENT. BnF catalogue searched the same leg: exact-phrase 'World Time Differences' 0 notices -- NEGATIVE.",
    },
}
for k, v in new_sources.items():
    assert k not in reg, f"registry id already exists: {k}"
    reg[k] = v

# --- 2. Registry note updates ------------------------------------------
reg["src_whitman_wtd_biblio"]["note"] += (
    " [Mop-up-260 (2026-11-15): CORRECTION -- the pamphlet IS now located: UCLA Library holds a copy "
    "(UC Library Search, MMS 9935827143606533, OCLC 221621650, SLF-South QB209 .W592w, 'Available'), "
    "found firsthand in the live-browser catalogue leg; see src_mop260_ucla_whitman_wtd. This corroborates "
    "Eggert's c. 1993 UCLA sighting and refutes the BL-only premise (BL X.619/1159 remains the other holding). "
    "BnF catalogue: exact-phrase search 0 notices (negative). The '1946' Dahomey claim itself remains unverified "
    "-- contents unread; the staged ILL draft (BL whole-item loan first, UCLA second) is unchanged, NOTHING SENT.]"
)
reg["src_mop232_msu_catalog_folio"]["note"] += (
    " [Mop-up-260 (2026-11-15): record re-read in the live browser (catalog.lib.msu.edu; two "
    "'Verifying you are human...' checks cleared automatically, no login wall): same record, same aggregate "
    "'(1894-1955)' span, STILL no reel list (no 863/866, no '23 reels' count) -- which reel(s) cover Aug-Dec 1955 "
    "cannot be determined from the catalogue. The reel-mapping leg stays closed as a catalogue question; the draft "
    "email to Erik Ponder (ponderer@msu.edu) remains the route, DRAFT ONLY, needs Daniel's approval.]"
)

# --- 3. City note updates (no offset/instant changes) -------------------
BAMAKO_ADD = (
    " [Mop-up-260 (2026-11-15): BNA 1958 re-read FIRSTHAND at page-image grade (HathiTrust uc1.$b524966, "
    "STANDARD TIMES pp. 262-265, seq 286-289; src_mop243_ana_1958), independently confirming mop-259's read: "
    "French Sudan is ABSENT from the table entirely -- no individual row, no 'French West Africa' group entry "
    "(in-text search 'Sudan': exactly 1 hit, 'Sudan, Republic of --02', p. 264) -- so it cannot witness the return "
    "either way; bracket stays (1937-04-03, 1956-02-25]. Air Almanac 1957 MY-AG (HathiTrust uiug.30112106762054, "
    "'Corrected to March 1956'; src_air_almanac_1957_myag) names French Sudan only inside the List II 'French West "
    "Africa' GMT group footnote -- coarse federation-level grouping, no narrowing per the Circular 496 caution. "
    "LoC ROUTE UPDATE: JO du Soudan microfilm (LCCN 79648486, call KST1.5 .F74, Law Library) holds a continuous "
    "1953-1958 run (nos. 1286-1402, 1955-06-01 to 1958-11-24), including the 1956 volume (nos. 1303-1334) -- Jan-Feb "
    "1956 issues ARE held, contrary to the Conover-331 'scattered 1956' description; a reading-room/copy request is "
    "now a concrete route for the return instrument (src_mop260_loc_jo_soudan_microfilm).]"
)
DAHOMEY_ADD = (
    " [Mop-up-260 (2026-11-15): Air Almanac 1957 MY-AG (HathiTrust uiug.30112106762054, STANDARD TIMES "
    "'Corrected to March 1956'; src_air_almanac_1957_myag) lists 'Dahomey (French West Africa) ... 01' in List I, "
    "p. A18 -- later corroboration that +1 was in force by Mar 1956; bracket (1955-07, 1955-12] unchanged. WHITMAN "
    "UPDATE: the pamphlet is now LOCATED -- a second holding at UCLA Library, SLF-South (QB209 .W592w, OCLC 221621650, "
    "MMS 9935827143606533), found in the live-browser catalogue leg, corroborating Eggert's c. 1993 sighting; the "
    "'1946' claim itself remains unverified (contents unread). BnF catalogue: exact-phrase search 0 notices (negative). "
    "The staged ILL draft (BL whole-item loan first, UCLA second) is unchanged, NOTHING SENT. MSU 7036 reel map still "
    "not findable: the MSU catalogue record (folio.in00001205025) was re-read in the live browser this run and still "
    "gives only the aggregate '(1894-1955)' span with no reel list; the draft email to Erik Ponder remains unsent, "
    "needs Daniel's approval.]"
)

def append_note(city_key, at_utc, text):
    rows = [r for r in cities[city_key]["overrides"] if r["at_utc"] == at_utc]
    assert len(rows) == 1, f"{city_key} {at_utc}: found {len(rows)} rows"
    assert "Mop-up-260" not in rows[0]["note"], f"{city_key} {at_utc}: already has mop-260 note"
    rows[0]["note"] += text

append_note("bamako-ml", "1960-06-20T01:00:00Z", BAMAKO_ADD)
append_note("cotonou-bj", "1934-02-26T00:00:00Z", DAHOMEY_ADD)
append_note("porto-novo-bj", "1934-02-26T00:00:00Z", DAHOMEY_ADD)

# --- 4. Write back, verify counts ---------------------------------------
with open(cities_path, "w", encoding="utf-8") as f:
    json.dump(cities, f, indent=1, ensure_ascii=False)
    f.write("\n")
with open(reg_path, "w", encoding="utf-8") as f:
    json.dump(reg, f, indent=1, ensure_ascii=False)
    f.write("\n")

with open(cities_path, encoding="utf-8") as f:
    cities2 = json.load(f)
with open(reg_path, encoding="utf-8") as f:
    reg2 = json.load(f)
assert len(cities2) == n_cities_before, f"city count changed {n_cities_before} -> {len(cities2)}"
assert len(reg2) == n_reg_before + 3, f"registry count {n_reg_before} -> {len(reg2)}"
print(f"OK: cities {n_cities_before} (unchanged), registry {n_reg_before} -> {len(reg2)} (+3)")
print("Rows touched (notes only): bamako-ml 1960-06-20, cotonou-bj 1934-02-26, porto-novo-bj 1934-02-26")
