#!/usr/bin/env python3
"""Mop-up-241 encoder (mop-240 AOF follow-through, 2026-11-12/13).

Headlines (all primary/PD/facts-only; 4 parent live-browser legs + 2 text-tier passes):
  - DAHOMEY BRACKET NARROWED TWICE, now (1955-07, 1955-12] — a five-month window.
    Air Almanac 1956 May-Aug (uiug.30112106762013, 'Corrected to March 1955') still
    shows Dahomey at GMT (List II 'French West Africa' footnote); Air Almanac 1956
    Sep-Dec (uiug.30112106762039, 'Corrected to July 1955') likewise. Both htids
    verified from the resolved PageTurner URLs; both tables pp. A-18 to A-21.
  - WESTERN-NIGER FLOOR ADVANCES (1962-01, ...] -> (1968-01, ...]: Air Almanac 1969
    JA-AP (uiug.30112106762369, 'Corrected to January 1968') names 'Niger' EXPLICITLY
    in List II at GMT (p. A-22, scan 274) — the first explicit naming since the 1963
    edition (corrected Jan 1962). The 'W. African Republic' label is gone; states are
    listed individually. The seed's Niamey 1960-01-01 +1 instant is now contradicted
    by an explicit naming seven years later; the niamey-ne 1960 row stays DISPUTED.
  - 1968 JA-AP (uiug.30112106762336, 'Corrected to January 1967') is a label-only
    witness: 'W. African Republic' SINGULAR (back from 1967's plural 'Republics'),
    no composition stated — does not advance the floor per the mop235-B convention.
    Table sits on pp. A-20 to A-23 in the 1968/1969 volumes (A-18/A-19 are Symbols
    and Abbreviations), scans 272-275.
  - LIBERIA CLOSED: BNA 1962 Liberia IS present at -00:44:30, leaf n268 (NOT n269 —
    the bank item was off by one; n269 is star charts), printed p. 265, List III
    (continued). The 1962 OCR absence was pure OCR loss (djvu line 65959
    '00 44 30 eru By fe)'). Liberia -00:44:30 now stable across 1960 (OCR), 1962
    (certain, page image), 1967 (certain, page image).
  - FLOOR CONVENTION (mop240-western-niger-floor-convention): stands, and it is
    exactly what advanced the floor — the new floor rests on an EXPLICIT naming,
    not a label witness.

This run encodes:
  - 4 new registry sources (Air Almanac 1956 MY-AU / 1956 S-D / 1968 / 1969);
  - 4 registry note appends (BNA 1962 Liberia correction; Air Almanac 1956/1957
    bracket notes; Air Almanac 1967 label-history note);
  - 3 city-row note enrichments (niamey-ne 1960 disputed row; porto-novo-bj +
    cotonou-bj 1934 no-op rows) — 0 new override rows (bracket moves only; no
    replacement instant is encodable);
  - followup annotations (2 bracket items) + 3 items worked + 1 closed + 2 new
    followup items; research_progress.json completed[] + lock clear;
    CHANGELOG 0.282.0; ATTRIBUTIONS.md regenerated; validate.py afterwards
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
assert n_reg_before == 1960, n_reg_before
assert prog["current"] == "mop-up-241", prog["current"]

reg_before = copy.deepcopy(reg)
cities_before = copy.deepcopy(cities)

# ---------------------------------------------------------------- 1. New registry sources
NEW_SOURCES = {
    "src_air_almanac_1956_my_ag": {
        "id": "src_air_almanac_1956_my_ag",
        "title": "The Air Almanac for the Year 1956, May-August (HathiTrust uiug.30112106762013)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106762013",
        "license": "Public domain (US government work; US Naval Observatory / US GPO)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-241 parent live-browser leg (2026-11-13 01:27-01:39 UTC): STANDARD TIMES table, Appendix pp. A-18 to A-21, scans 268-271 of 312, 'Corrected to March 1955' (read verbatim — NOT April 1955 as the mop-240 item guessed). DAHOMEY STILL AT GMT: no List I entry; List II p. A-20 'French West Africa\u00b9', footnote \u00b9 verbatim: 'Comprises : Dahomey, French Guinea, Ivory Coast, Mauritania, Niger, Senegal, French Sudan and Upper Volta.' (space before the colon as printed). CONSEQUENCE: Dahomey +1 adoption bracket lower bound moves Dec 1954 -> Mar 1955 (superseded within this run by the Sep-Dec part, Jul 1955). Niger/French Sudan GMT as of Mar 1955 (consistent with their brackets; no change). htid verified from the resolved PageTurner URL (mop241-A recovered it first from a 403 error detail; medium-high confidence then, verified now). Catalogue: HathiTrust Record 000499262, OCLC 2257061; 312 scans; PD / Full view, UIUC (Google-digitized).",
    },
    "src_air_almanac_1956_s_d": {
        "id": "src_air_almanac_1956_s_d",
        "title": "The Air Almanac for the Year 1956, September-December (HathiTrust uiug.30112106762039)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106762039",
        "license": "Public domain (US government work; US Naval Observatory / US GPO)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-241 parent live-browser leg (2026-11-13 01:27-01:39 UTC): STANDARD TIMES table, Appendix pp. A-18 to A-21, scans 268-271 of 314, 'Corrected to July 1955' (read verbatim — NOT August 1955 as the mop-240 item guessed). DAHOMEY STILL AT GMT, identical to the May-Aug part: no List I entry; List II p. A-20 'French West Africa\u00b9', same footnote \u00b9 verbatim ('Comprises : Dahomey, French Guinea, Ivory Coast, Mauritania, Niger, Senegal, French Sudan and Upper Volta.'). CONSEQUENCE: Dahomey +1 adoption bracket NARROWS to (1955-07, 1955-12] — a five-month window. Niger/French Sudan GMT as of Jul 1955 (consistent; no change). htid verified from the resolved PageTurner URL (mop241-A recovered it first; verified now). Catalogue: HathiTrust Record 000499262, OCLC 2257061; 314 scans; PD / Full view, UIUC.",
    },
    "src_air_almanac_1968": {
        "id": "src_air_almanac_1968",
        "title": "The Air Almanac for the Year 1968, January-April (HathiTrust uiug.30112106762336)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106762336",
        "license": "Public domain (US government work; US Naval Observatory / US GPO)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-241 parent live-browser leg (2026-11-13 01:27-01:39 UTC): STANDARD TIMES table, Appendix pp. A-20 to A-23, scans 272-275 of 338 — NOT A-18 to A-21 (pp. A-18/A-19 in this volume are 'SYMBOLS AND ABBREVIATIONS'); 'Corrected to January 1967' (read verbatim). List II p. A-22: 'W. African Republic' SINGULAR — back from the 1967 edition's plural 'W. African Republics' — no superscript, no composition footnote; the List II footnotes on the page are only '* Summer time may be kept in these countries.', '\u2021 G.M.T. is in general use throughout the year, but the legal standard time differs from G.M.T.', and '\u00b9 Summer time, one hour in advance of G.M.T., is kept from April 21st 02h till October 6th 02h G.M.T. (Summer Time Act, 1925)'. 'Niger' is NOT named anywhere in the STANDARD TIMES table as read. List I (pp. A-20-A-21): 'Nigeria, Republic of ... 01' and 'Dahomey Republic ... 01', no Niger entry. CONSEQUENCE: label-only witness; per the mop235-B convention the western-Niger bracket floor does NOT advance on it (stays at the last explicit naming, Jan 1962 — superseded within this run by the 1969 edition, Jan 1968). htid captured from the resolved PageTurner URL (mop241-A could not determine it in the text tier). Catalogue: HathiTrust Record 000499262, OCLC 2257061; 338 scans; PD / Full view, UIUC.",
    },
    "src_air_almanac_1969": {
        "id": "src_air_almanac_1969",
        "title": "The Air Almanac for the Year 1969, January-April (HathiTrust uiug.30112106762369)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106762369",
        "license": "Public domain (US government work; US Naval Observatory / US GPO)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-241 parent live-browser leg (2026-11-13 01:27-01:39 UTC): STANDARD TIMES table, Appendix pp. A-20 to A-23, scans 272-275 of 338, 'Corrected to January 1968' (read verbatim). NIGER NAMED EXPLICITLY IN LIST II AT GMT: List II p. A-22, scan 274, entry simply 'Niger', no offset and no superscript/footnote marker. The 'W. African Republic' group label is GONE; the West African states are now listed individually in List II, including 'Guinea Republic', 'Ivory Coast', 'Mali', 'Niger', 'Togo Republic', 'Upper Volta'. List II footnote \u00b9 on the page ('Legislation has been introduced to adopt a Standard Time one hour fast on G.M.T. as from 1968 October 27; see List I.') attaches to Ireland (Northern), Great Britain and the Channel Islands, NOT to Niger. List I: 'Nigeria, Republic of ... 01' and 'Dahomey, Republic of ... 01', no Niger entry. CONSEQUENCE: western-Niger bracket floor ADVANCES (1962-01, ...] -> (1968-01, ...] — the first explicit naming of Niger at GMT since the 1963 edition (corrected Jan 1962). The seed's Niamey 1960-01-01 +1 instant is now contradicted by an explicit naming seven years later; the niamey-ne 1960 row stays DISPUTED, values unchanged. htid captured from the resolved PageTurner URL (mop241-A could not determine it in the text tier). Catalogue: HathiTrust Record 000499262, OCLC 2257061; 338 scans; PD / Full view, UIUC.",
    },
}
for k, v in NEW_SOURCES.items():
    assert k not in reg, k
    reg[k] = v

# ---------------------------------------------------------------- 2. Registry note appends (no re-registration)
def append_note(key, text):
    assert key in reg, key
    reg[key]["note"] += text

append_note("src_nautical_almanac_1962",
    " [Mop-up-241 Pass B (2026-11-12): LIBERIA QUESTION CLOSED — PRESENT. Page-image read "
    "(archive.org leaf images n267/n268/n269, /tmp/mop241B/): leaf n268, printed p. 265, LIST III "
    "(continued) — 'Liberia ... ... ... 00 44 30', no footnote marker. The 1962 OCR absence was PURE "
    "OCR LOSS: the row survives in the djvu text as line 65959 '00 44 30 eru By fe)' (name destroyed; "
    "neighbour line 65958 likewise garbled). LEAF CORRECTION: the bank item's 'leaf 269' is OFF BY ONE — "
    "Liberia is on leaf n268; leaf n269 is printed p. 266 (Star Charts), no STANDARD TIMES table on it. "
    "The mop-235 mapping (printed pp. 262-265 = leaves n265-n268) is confirmed. Liberia -00:44:30 is now "
    "stable across 1960 (OCR, probable), 1962 (certain, page image) and 1967 (certain, page image). "
    "Findings: hidden_files/mop241-B-findings.json.]")

append_note("src_air_almanac_1956",
    " [Mop-up-241 (2026-11-12/13): the Dahomey +1 bracket narrowed twice more off this volume's lower "
    "bound — Air Almanac 1956 May-Aug (uiug.30112106762013, 'Corrected to March 1955') and Sep-Dec "
    "(uiug.30112106762039, 'Corrected to July 1955') both still show Dahomey at GMT (List II 'French West "
    "Africa' footnote), so the bracket is now (1955-07, 1955-12]. New registry sources "
    "src_air_almanac_1956_my_ag and src_air_almanac_1956_s_d.]")

append_note("src_air_almanac_1957",
    " [Mop-up-241 (2026-11-12/13): the Dahomey +1 bracket is now (1955-07, 1955-12] — the lower bound "
    "moved from Dec 1954 to Jul 1955 via the 1956 May-Aug ('Corrected to March 1955') and Sep-Dec "
    "('Corrected to July 1955') parts, both still Dahomey-at-GMT; this volume's 'Corrected to December "
    "1955' +1 reading stands as the upper bound. New registry sources src_air_almanac_1956_my_ag and "
    "src_air_almanac_1956_s_d.]")

append_note("src_air_almanac_1967",
    " [Mop-up-241 (2026-11-12/13): label history extended — the 1968 JA-AP (uiug.30112106762336, "
    "'Corrected to January 1967') reverts the label to SINGULAR 'W. African Republic' (no composition "
    "stated), and the 1969 JA-AP (uiug.30112106762369, 'Corrected to January 1968') drops the label "
    "entirely and names 'Niger' explicitly in List II at GMT — the first explicit naming since the 1963 "
    "edition (corrected Jan 1962). Western-Niger bracket floor therefore ADVANCES to (1968-01, ...] on the "
    "explicit naming (the mop235-B convention stands: label witnesses never advance the floor). The "
    "niamey-ne 1960 row stays DISPUTED. New registry sources src_air_almanac_1968 and "
    "src_air_almanac_1969. Label sequence so far: 1966 singular, 1967 plural, 1968 singular, 1969 gone.]")

# ---------------------------------------------------------------- 3. City-row note enrichments (0 new override rows)
def find_override(city_key, at_utc):
    city = cities[city_key]
    for o in city["overrides"]:
        if o["at_utc"] == at_utc:
            return o
    raise KeyError((city_key, at_utc))

niamey_1960 = find_override("niamey-ne", "1960-01-01T00:00:00Z")
niamey_1960["note"] += (
    " [Mop-up-241 (2026-11-13): Air Almanac 1969 JA-AP (HathiTrust uiug.30112106762369, STANDARD TIMES "
    "'Corrected to January 1968', List II p. A-22, scan 274) names 'Niger' EXPLICITLY at GMT — the first "
    "explicit naming since the 1963 edition (corrected Jan 1962). The western-Niger bracket floor therefore "
    "ADVANCES (1962-01, ...] -> (1968-01, ...]. The seed's 1960-01-01 GMT->+1 instant is now contradicted by "
    "an explicit naming seven years later; the 1968 JA-AP (uiug.30112106762336, corrected Jan 1967) is a "
    "label-only witness ('W. African Republic', singular, no composition) and does not advance the floor "
    "per the mop235-B convention. Row stays DISPUTED, values unchanged.]"
)

for city_key in ("porto-novo-bj", "cotonou-bj"):
    row = find_override(city_key, "1934-02-26T00:00:00Z")
    row["note"] += (
        " [Mop-up-241 (2026-11-13): Dahomey +1 adoption bracket now (1955-07, 1955-12] — Air Almanac 1956 "
        "Sep-Dec (uiug.30112106762039, 'Corrected to July 1955') still shows Dahomey at GMT (List II "
        "'French West Africa' footnote); Air Almanac 1957 JA-AP ('Corrected to December 1955') already "
        "lists Dahomey in List I at +1. The adoption instrument itself is still unlocated; BnF print "
        "FOL-LC12-352 (1948-1958) remains the best route to it.]"
    )

# ---------------------------------------------------------------- 4. Followup annotations + closes + new items
fu = prog["followups"]["items"]

def annotate(key, text):
    assert key in fu, key
    fu[key]["detail"] = fu[key].get("detail", "") + " " + text

annotate("mop223-dahomey-plus1-adoption",
    "[Mop-up-241, 2026-11-12/13: BRACKET NARROWED TWICE — (1954-12, 1955-12] -> (1955-07, 1955-12]. "
    "Air Almanac 1956 May-Aug (HathiTrust uiug.30112106762013, STANDARD TIMES 'Corrected to March 1955', "
    "pp. A-18 to A-21, scans 268-271 of 312) still shows Dahomey at GMT (List II 'French West Africa' "
    "footnote, verbatim 'Comprises : Dahomey, French Guinea, Ivory Coast, Mauritania, Niger, Senegal, "
    "French Sudan and Upper Volta.'); Air Almanac 1956 Sep-Dec (uiug.30112106762039, 'Corrected to July "
    "1955', pp. A-18 to A-21, scans 268-271 of 314) reads identically. Both htids verified from the "
    "resolved PageTurner URLs (mop241-A recovered them first from 403 error details). The 1957 JA-AP "
    "('Corrected to December 1955') +1 reading stands as the upper bound. The window is now five months "
    "(Jul–Dec 1955). The adoption instrument itself is still unlocated. Next narrowing step: a source "
    "with a correction date in Aug–Nov 1955 (new item mop241-dahomey-aug-dec-1955). BnF print FOL-LC12-352 "
    "(1948-1958) remains the best route to the instrument. New registry sources src_air_almanac_1956_my_ag, "
    "src_air_almanac_1956_s_d.]")

annotate("mop223-western-niger-plus1",
    "[Mop-up-241, 2026-11-12/13: BRACKET FLOOR ADVANCES — (1962-01, ...] -> (1968-01, ...]. Air Almanac "
    "1969 JA-AP (HathiTrust uiug.30112106762369, STANDARD TIMES 'Corrected to January 1968', pp. A-20 to "
    "A-23, scans 272-275 of 338) names 'Niger' EXPLICITLY in List II at GMT (p. A-22, scan 274, bare entry, "
    "no marker); the 'W. African Republic' label is gone and the states are listed individually (Guinea "
    "Republic, Ivory Coast, Mali, Niger, Togo Republic, Upper Volta). This is the first explicit naming of "
    "Niger at GMT since the 1963 edition (corrected Jan 1962), so the floor advances per the mop235-B "
    "convention. The 1968 JA-AP (uiug.30112106762336, 'Corrected to January 1967', pp. A-20 to A-23, scans "
    "272-275) is a label-only witness — 'W. African Republic' SINGULAR (back from 1967's plural "
    "'Republics'), no composition stated — and does NOT advance the floor. Note the table moved to "
    "pp. A-20 to A-23 in the 1968/1969 volumes (A-18/A-19 are Symbols and Abbreviations). The seed's Niamey "
    "1960-01-01 +1 instant is now contradicted by an explicit naming seven years later; the niamey-ne 1960 "
    "row stays DISPUTED, values unchanged (note enriched). Next narrowing step: Air Almanac 1970 JA-AP "
    "(new item mop241-air-almanac-1970). New registry sources src_air_almanac_1968, src_air_almanac_1969.]")

fu["mop240-air-almanac-1956-later-parts"]["status"] = "worked-mop-up-241"
annotate("mop240-air-almanac-1956-later-parts",
    "[Mop-up-241, 2026-11-12/13: WORKED. Both htids catalogued by mop241-A (MY-AU uiug.30112106762013, "
    "S-D uiug.30112106762039 — recovered from 403 error details, medium-high confidence) and VERIFIED in "
    "the parent live-browser legs from the resolved PageTurner URLs. MY-AU 'Corrected to March 1955' "
    "(not April as guessed); S-D 'Corrected to July 1955' (not August as guessed). Both tables present "
    "(pp. A-18 to A-21, scans 268-271); both still show Dahomey at GMT. Dahomey bracket narrows to "
    "(1955-07, 1955-12]. New registry sources src_air_almanac_1956_my_ag, src_air_almanac_1956_s_d.]")

fu["mop240-air-almanac-1968-69"]["status"] = "worked-mop-up-241"
annotate("mop240-air-almanac-1968-69",
    "[Mop-up-241, 2026-11-12/13: WORKED. htids resolved in the parent live-browser legs from the record "
    "page (1968 JA-AP uiug.30112106762336; 1969 JA-AP uiug.30112106762369 — mop241-A could not determine "
    "them in the text tier; the Bibliographic API fetch failed and was not retried). 1968 ('Corrected to "
    "January 1967'): label-only 'W. African Republic' (singular), Niger named nowhere — no floor move. "
    "1969 ('Corrected to January 1968'): 'Niger' named EXPLICITLY in List II at GMT — floor advances to "
    "(1968-01, ...]. Both tables on pp. A-20 to A-23, scans 272-275. New registry sources "
    "src_air_almanac_1968, src_air_almanac_1969.]")

fu["mop240-bna-1962-leaf269-liberia"]["status"] = "closed-mop-up-241"
annotate("mop240-bna-1962-leaf269-liberia",
    "[Mop-up-241 Pass B, 2026-11-12: CLOSED — PRESENT. Page-image read (archive.org leaf images n267/n268/"
    "n269): leaf n268, printed p. 265, LIST III (continued), 'Liberia ... ... ... 00 44 30', no footnote "
    "marker. The 1962 OCR absence was pure OCR loss (djvu line 65959 '00 44 30 eru By fe)'). LEAF "
    "CORRECTION: the bank item's 'leaf 269' is OFF BY ONE — Liberia is on leaf n268; leaf n269 is printed "
    "p. 266 (Star Charts). Cite leaf n268, not 269. Liberia -00:44:30 is now stable across 1960 (OCR), 1962 "
    "(certain, page image) and 1967 (certain, page image). Note appended to src_nautical_almanac_1962. "
    "Findings: hidden_files/mop241-B-findings.json. No live-browser work was needed.]")

fu["mop240-western-niger-floor-convention"]["status"] = "worked-mop-up-241"
annotate("mop240-western-niger-floor-convention",
    "[Mop-up-241, 2026-11-12/13: WORKED — the convention is now APPLIED, and it is exactly what advanced "
    "the floor: the new (1968-01, ...] floor rests on the 1969 JA-AP's EXPLICIT naming of Niger at GMT, "
    "not on a label witness. The 1968 JA-AP's singular 'W. African Republic' (no composition) did NOT "
    "advance the floor, per the rule. Label sequence so far: 1966 singular, 1967 plural ('Republics'), "
    "1968 singular, 1969 label gone. The mop241-A Pass C recommendation (keep the floor at Jan 1962, do "
    "not advance on label witnesses) is superseded by the new explicit naming — the rule itself stands. "
    "The floor question as posed is answered; the bracket itself continues under mop223-western-niger-plus1.]")

NEW_ITEMS = {
    "mop241-air-almanac-1970": {
        "status": "open",
        "detail": "[Mop-up-241, 2026-11-12/13] NEXT NARROWING STEP for the western-Niger bracket (1968-01, ...]: "
        "the Air Almanac 1970 January-April part (HathiTrust Record 000499262). Catalogue its htid first "
        "(the 1968/1969 htids were uiug.30112106762336 / uiug.30112106762369 — do NOT interpolate; resolve "
        "from the record page in the live browser), then read its STANDARD TIMES table (expect pp. A-20 to "
        "A-23 by the 1968/1969 pattern — test, do not assume): if it still names Niger in List II at GMT, "
        "the floor advances to its correction date (~Jan 1969 by pattern — read, do not assume); if Niger "
        "appears in List I at +1, the bracket gains an upper bound. BNA 1968/1969/1970 (archive.org) are "
        "alternate witnesses. Text tier is Cloudflare-403 for PageTurner/PDF — live browser only."
    },
    "mop241-dahomey-aug-dec-1955": {
        "status": "open",
        "detail": "[Mop-up-241, 2026-11-12/13] NEXT NARROWING STEP for the Dahomey +1 bracket (1955-07, 1955-12]: "
        "a source with a correction date in Aug–Nov 1955. Candidates, in order: (a) BNA 1958 — verify its "
        "correction date first (BNA pattern: 1960 -> Dec 1957, 1961 -> Dec 1958, 1962 -> Dec 1959, so 1958 "
        "-> ~Dec 1955, which would only confirm the upper bound, not narrow it — check anyway, the pattern "
        "has slipped before); (b) The American Nautical Almanac 1956 (HathiTrust Record 006085044) — does "
        "it carry a standard-times table at all? (1947/1950/1953/1956 negative pattern suggests no, but the "
        "1956 edition itself was never checked — the 1953/1956 negative in src_american_nautical_almanac_"
        "1953_1956_ia may be a different year pairing); (c) Annuaire du Bureau des Longitudes 1956 — "
        "Gallica-blocked (policy); human leg only; (d) JRASC 1956 standard-times table (the JRASC tables "
        "were used for 1957/1958; check whether a 1956 table exists and its correction date). If no "
        "Aug–Nov 1955 witness exists, the bracket stands at (1955-07, 1955-12] until the BnF print "
        "instrument leg (JO Dahomey FOL-LC12-352, 1948-1958) is done."
    },
}
for k, v in NEW_ITEMS.items():
    assert k not in fu, k
    fu[k] = v

prog["followups"]["date"] = "2026-11-12"
prog["followups"]["pass"] = "mop-up-241"

# ---------------------------------------------------------------- 5. research_progress.json: complete + clear lock
prog["completed"].append({
    "id": "mop-up-241",
    "date": "2026-11-12",
    "summary": "Mop-up-241 (mop-240 AOF follow-through) via coordinator + 2 text-tier passes + 1 parent live-browser session (4 legs), all primary/PD/facts-only. 819 cities (+0), 1964 sources (+4), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — DAHOMEY BRACKET NARROWED TWICE to (1955-07, 1955-12]: Air Almanac 1956 May-Aug (uiug.30112106762013, 'Corrected to March 1955') and Sep-Dec (uiug.30112106762039, 'Corrected to July 1955') both still show Dahomey at GMT (List II 'French West Africa' footnote, verbatim); the 1957 JA-AP ('Corrected to December 1955') +1 reading stands as the upper bound — a five-month window now. HEADLINE — WESTERN-NIGER FLOOR ADVANCES (1962-01, ...] -> (1968-01, ...]: Air Almanac 1969 JA-AP (uiug.30112106762369, 'Corrected to January 1968') names 'Niger' EXPLICITLY in List II at GMT (p. A-22, scan 274); the 'W. African Republic' label is gone, states listed individually. The 1968 JA-AP (uiug.30112106762336, 'Corrected to January 1967') is a label-only witness ('W. African Republic' singular again, no composition) and does not advance the floor per the mop235-B convention. The seed's Niamey 1960-01-01 +1 instant is now contradicted by an explicit naming seven years later; the niamey-ne 1960 row stays DISPUTED. HEADLINE — LIBERIA CLOSED: BNA 1962 Liberia IS present at -00:44:30, leaf n268 (bank item's 'leaf 269' was off by one), printed p. 265, List III — the 1962 OCR absence was pure OCR loss; stable across 1960/1962/1967. Table pagination note: 1968/1969 tables sit on pp. A-20 to A-23 (A-18/A-19 are Symbols and Abbreviations). Next legs: Air Almanac 1970 JA-AP (western Niger); an Aug–Nov 1955 witness for Dahomey (BNA 1958 correction-date check, ANA 1956, Annuaire 1956, JRASC 1956); BnF human print reads (JORN FOL-O3W-149, 1962-63; JO Dahomey FOL-LC12-352, 1955-56)."
})
prog["current"] = None
prog.pop("current_started_at", None)
prog["updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# ---------------------------------------------------------------- 6. Write back + verify counts
json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
json.dump(prog, open(PROG, "w"), indent=1, ensure_ascii=False)

after_sources = len(json.load(open(REG)))
assert after_sources == 1964, after_sources
after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
assert after_keys == 820 and after_cities == 819, (after_keys, after_cities)
assert json.load(open(PROG))["current"] is None
# cities.json must differ ONLY by the 3 note enrichments: verify no override added/removed
before_rows = sum(len(v.get("overrides", [])) for v in cities_before.values() if isinstance(v, dict))
after_rows = sum(len(v.get("overrides", [])) for v in json.load(open(CITIES)).values() if isinstance(v, dict))
assert before_rows == after_rows, (before_rows, after_rows)
print(f"OK: cities 819->{after_cities} (+0), sources {n_reg_before}->{after_sources} (+4), override rows {before_rows}->{after_rows} (+0)")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.282.0] - 2026-11-12

Mop-up-241 (mop-240 AOF follow-through) via coordinator + 2 text-tier passes + 1 parent live-browser session (4 legs), all primary/PD/facts-only. 819 cities (+0), 1964 sources (+4), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — DAHOMEY BRACKET NARROWED TWICE to (1955-07, 1955-12]: Air Almanac 1956 May-Aug (uiug.30112106762013, 'Corrected to March 1955') and Sep-Dec (uiug.30112106762039, 'Corrected to July 1955') both still show Dahomey at GMT (List II 'French West Africa' footnote, verbatim); the 1957 JA-AP ('Corrected to December 1955') +1 reading stands as the upper bound — a five-month window now. HEADLINE — WESTERN-NIGER FLOOR ADVANCES (1962-01, ...] -> (1968-01, ...]: Air Almanac 1969 JA-AP (uiug.30112106762369, 'Corrected to January 1968') names 'Niger' EXPLICITLY in List II at GMT (p. A-22, scan 274); the 'W. African Republic' label is gone, states listed individually. The 1968 JA-AP (uiug.30112106762336, 'Corrected to January 1967') is a label-only witness ('W. African Republic' singular again, no composition) and does not advance the floor per the mop235-B convention. The seed's Niamey 1960-01-01 +1 instant is now contradicted by an explicit naming seven years later; the niamey-ne 1960 row stays DISPUTED. HEADLINE — LIBERIA CLOSED: BNA 1962 Liberia IS present at -00:44:30, leaf n268 (bank item's 'leaf 269' was off by one), printed p. 265, List III — the 1962 OCR absence was pure OCR loss; stable across 1960/1962/1967. Table pagination note: 1968/1969 tables sit on pp. A-20 to A-23 (A-18/A-19 are Symbols and Abbreviations). Next legs: Air Almanac 1970 JA-AP (western Niger); an Aug–Nov 1955 witness for Dahomey (BNA 1958 correction-date check, ANA 1956, Annuaire 1956, JRASC 1956); BnF human print reads (JORN FOL-O3W-149, 1962-63; JO Dahomey FOL-LC12-352, 1955-56). Findings: hidden_files/mop241-A-findings.json, mop241-B-findings.json, mop241-browser-legs.json; encoder: tools/mop241_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.281.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.282.0 prepended")
