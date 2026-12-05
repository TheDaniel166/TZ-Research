#!/usr/bin/env python3
"""Mop-up-240 encoder (mop-239 AOF follow-through, 2026-11-12).

Headline: DAHOMEY BRACKET NARROWED to (1954-12, 1955-12]. The Air Almanac
1957, STANDARD TIMES corrected to December 1955, already lists Dahomey in
List I at +1 (page-image grade, parent live-browser leg); the 1958 edition
(corrected November 1956, not December as expected) confirms it, and JRASC
Oct 1958 (corrected March 1957) now has its Dahomey '01' confirmed from the
page image (ADS PDF). The adoption instrument itself is still unlocated, but
the window is now one year.

LLMC title 62507 CLOSED as a route for both target windows: the digitised
run is 1973-1975 ONLY (3 items, 3,366 pages) despite the serial span
1958-1975 — no 1954-56, no 1963-69 — and the 'Open Access' banner is
misleading (opening an item returns 'Institutional purchase required').

Western Niger: NO narrowing. Air Almanac 1966 (corrected January 1965, not
December 1964) and 1967 (corrected December 1965) still show 'W. African
Republic(s)' in List II at GMT, Niger named nowhere; BNA 1967 (corrected
September 1964) shows the same label. Per the mop235-B convention the
bracket stays (1962-01, ...]; the latest label-based GMT floor is now
December 1965. The 1967 edition pluralises the label to 'W. African
Republics'.

American Nautical Almanac negative extended to 1947 and 1950 (no
standard-times table in either — firsthand, HathiTrust Record 006085044).
Gallica blocked a 9th consecutive live-browser run (Ray IDs
a598e9b91fb450b2, a598e9fd2c1a50b2 IIIF, a598ea417e1850b2 Annuaire) — JO
Soudan pp. 771/773 still unread at page-image grade. OldNews holds no 1956
JO Soudan issues at all (1 Mar / 15 Mar / year-only 1956 all 'No results
were found'). catalogue.bnf.fr is now policy-blocked in the text tier too
(Pass B, single attempt) — BnF catalogue checks are live-browser-only.

This run encodes:
  - 6 new registry sources (Air Almanac 1957/1958/1966/1967; Nautical
    Almanac 1967; American Nautical Almanac 1947/1950 negative);
  - 4 registry note appends (JRASC 1958 page-image verification; LLMC
    62507 in-LLMC coverage; ANA 1953/1956 pointer; JO Soudan 1956-09-15
    Gallica block);
  - 0 city override rows (bracket narrowing only; no replacement instant
    is encodable);
  - followup annotations (3 bracket items) + 3 items closed + 1 narrowed
    + 4 new followup items; research_progress.json completed[] + lock
    clear; CHANGELOG 0.281.0; ATTRIBUTIONS.md regenerated; validate.py
    afterwards (outside this script).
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
assert n_reg_before == 1954, n_reg_before
assert isinstance(prog["current"], dict) and prog["current"].get("id") == "mop-up-240", prog["current"]

reg_before = copy.deepcopy(reg)
cities_before = copy.deepcopy(cities)

# ---------------------------------------------------------------- 1. New registry sources
NEW_SOURCES = {
    "src_air_almanac_1957": {
        "id": "src_air_almanac_1957",
        "title": "The Air Almanac for the Year 1957, January-April (HathiTrust uiug.30112106762021)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106762021",
        "license": "Public domain (US government work; US Naval Observatory / US GPO)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-240 parent live-browser leg (2026-11-12 22:18-22:43 UTC): STANDARD TIMES table, Appendix pp. A-18 to A-21, scans 266-269, 'Corrected to December 1955'. DAHOMEY +1 ALREADY: List I p. A-18 'Dahomey ... 01' (wording just 'Dahomey', no '(French West Africa)', no 'Republic'; neighbours Czechoslovakia 01 above, Denmark 01 below, Japan 09 in the right column). List II p. A-20 footnote 1 verbatim: 'Comprises: French Guinea, Ivory Coast, Mauritania, Niger, Senegal, French Sudan and Upper Volta.' — Dahomey is NOT named in it; it has moved to List I. 'Niger' has exactly 1 hit in the whole volume (that footnote); 'Niamey' 0 hits. CONSEQUENCE: Dahomey +1 adoption bracket NARROWS from (1954-12, 1956-12] to (1954-12, 1955-12]. Niger/French Sudan GMT as of Dec 1955 (consistent with their brackets; no change). Catalogue: HathiTrust Record 000499262, OCLC 2257061; 304 scans; PD / Full view, UIUC (Google-digitized). Cornell alternate coo.31924066174743.",
    },
    "src_air_almanac_1958": {
        "id": "src_air_almanac_1958",
        "title": "The Air Almanac for the Year 1958, January-April (HathiTrust uiug.30112106762062)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106762062",
        "license": "Public domain (US government work; US Naval Observatory / US GPO)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-240 parent live-browser leg (2026-11-12 22:18-22:43 UTC): STANDARD TIMES table, Appendix pp. A-18 to A-21, scans 264-267, 'Corrected to November 1956' — NOT December 1956 as expected (correction dates must be read, never assumed). List I p. A-18 'Dahomey (French West Africa) ... 01'; List II p. A-20 footnote 2 verbatim: 'Comprises: French Guinea, Ivory Coast, Mauritania, Niger, Senegal, French Sudan and Upper Volta; for Dahomey see List I.' Confirms the Dahomey +1 reading of the 1957 edition. 'Niger' 1 hit (that footnote only); 'Niamey' 0 hits. Catalogue: HathiTrust Record 000499262, OCLC 2257061; 310 scans; PD / Full view, UIUC. Cornell alternate coo.31924066174602.",
    },
    "src_air_almanac_1966": {
        "id": "src_air_almanac_1966",
        "title": "The Air Almanac for the Year 1966, January-April (HathiTrust uiug.30112106762302)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106762302",
        "license": "Public domain (US government work; US Naval Observatory / US GPO)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-240 parent live-browser leg (2026-11-12 22:18-22:43 UTC): STANDARD TIMES table, Appendix pp. A-20 to A-23, scans 272-275, 'Corrected to January 1965' — NOT December 1964 as expected. List II p. A-22: 'W. African Republic' (singular) still in List II at GMT, alongside Guinea Republic, Mauritania, Togo Republic, Morocco. 'Niger' — 'No results found for Niger' (whole-word search; control 'Nigeria' returned 1 hit, scan 273 p. A-21 'Nigeria ... 01', so the index works); 'Niamey' 0 hits. No separate Niger entry in List I at +1 (List I pp. A-20-A-21 read from the images). List I p. A-20 Dahomey wording 'Dahomey Republic ... 01'. Western-Niger bracket does NOT narrow (stays (1962-01, ...] per the mop235-B convention); latest label-based GMT floor at the time of reading: January 1965 (superseded within this run by the 1967 edition, December 1965). Catalogue: HathiTrust Record 000499262, OCLC 2257061; 338 scans; PD / Full view, UIUC. Cornell alternate coo.31924066181565.",
    },
    "src_air_almanac_1967": {
        "id": "src_air_almanac_1967",
        "title": "The Air Almanac for the Year 1967, January-April (HathiTrust coo.31924066181417)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=coo.31924066181417",
        "license": "Public domain (US government work; US Naval Observatory / US GPO)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-240 parent live-browser leg (2026-11-12 22:18-22:43 UTC): STANDARD TIMES table, Appendix pp. A-20 to A-23, scans 268-271, 'Corrected to December 1965' (as expected). List II p. A-22: the entry has CHANGED to the plural 'W. African Republics', still in List II at GMT, alongside Guinea Republic, Mauritania, Togo Republic, Morocco. 'Niger' — 'No results found for Niger'; 'Niamey' 0 hits. No separate Niger entry in List I (List I pp. A-20-A-21 read from the images; 'Nigeria, Republic of ... 01' p. A-21 only). List I p. A-20 Dahomey 'Dahomey Republic ... 01'. Western-Niger bracket does NOT narrow; the latest label-based GMT floor is now December 1965 (per the mop235-B convention the bracket floor stays at the last explicit naming, Jan 1962). Note: the Cornell item's in-text search is very slow (~30 s per search; the first Dahomey search never completed) — the table was located by direct scan navigation by analogy with 1966. Catalogue: HathiTrust Record 000499262, OCLC 2257061; 334 scans; PD / Full view, Cornell. No UIUC Jan-Apr item exists for 1967 (UIUC holds only 1967 S-D and MY-AG).",
    },
    "src_nautical_almanac_1967": {
        "id": "src_nautical_almanac_1967",
        "title": "The Nautical Almanac 1967 (US Naval Observatory, Washington; archive.org nautical-almanac_1967)",
        "url": "https://archive.org/details/nautical-almanac_1967",
        "license": "Public domain (US government publication; joint US Naval Observatory / HM Nautical Almanac Office)",
        "attribution": "United States Naval Observatory / Internet Archive",
        "note": "Mop-up-240 Pass A (2026-11-12): STANDARD TIMES table pp. 262-265, header 'Corrected to September 1964' on all four pages, read at page-image grade (archive.org page images n265-n268; OCR used for locating only). LEAF MAP: p.262=n265, p.263=n266, p.264=n267, p.265=n268 — ONE LEAF EARLIER than the 1960-62 mapping (mop235); verify printed page numbers per edition. List I p. 262: 'Dahomey, Republic of ... 01' (+1). List II p. 264: 'W. African Repub.' at GMT, no footnote marker, no composition footnote — the FOURTH witness for the established successor label (Air Almanac 1964, BNA 1965, Air Almanac 1965) and the latest GMT floor yet observed at the time (Sept 1964; superseded within this run by Air Almanac 1967, Dec 1965). Other renamings observed (pp. 262-264): Cameroun Republic, Central African Republic, Chad, Congo Republic (+1, List I); Togo Republic, Guinea Republic (GMT, List II). Bonus: p. 263 'Nigeria, Republic of ... 01'; p. 265 'Liberia ... 00 44 30' (-00:44:30, present — supports the OCR-loss explanation for its 1962 absence; the BNA 1962 leaf-269 page-image check is still open). 318 images, unrestricted; 1965 imprint on title page.",
    },
    "src_american_nautical_almanac_1947_1950": {
        "id": "src_american_nautical_almanac_1947_1950",
        "title": "The American Nautical Almanac 1947 and 1950 (HathiTrust Record 006085044) — negative record: no standard-times table",
        "url": "https://catalog.hathitrust.org/Record/006085044",
        "license": "Public domain (US government work; US GPO)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-240 parent live-browser leg (2026-11-12 22:18-22:43 UTC): the negative already established for 1953 and 1956 (src_american_nautical_almanac_1953_1956_ia) EXTENDS to 1947 and 1950. 1947 (OSU osu.32435058863234, 338 scans): Table of Contents scan 11 (printed p. v) lists Symbols and Abbreviations, Sidereal Time, Ephemeris of the Sun/Moon, Phases, Eclipses, Sunrise and Sunset, Moonrise and Moonset, Twilight, Azimuth of Polaris, Correction Tables A-F, On the Arrangement and Use of the American Nautical Almanac, General Index — no standard-time entry; Explanation p. 301 (scan 315) 'TIME … Three kinds of time are used in the nautical almanac, viz., true solar time, mean solar time, and sidereal time.'; General Index pp. 309-310 (scans 323-324) has no 'Standard Time' entry; full-text search 'standard time' = 53 results, all the Sunrise and Sunset conversion instruction ('To obtain the standard time at any station, increase the local time four minutes for each degree the station is west of the standard meridian…'), not a table by place. 1950 (UC uc1.$b524958, 304 scans): full-text search 'standard time' = 'No results found for standard time'; single-word 'standard' = 'No results found for standard'; spot scans checked (p. 2 staff list; p. 287 correction table; scan 299 star chart). CLOSES mop227-ana-1947-1950. HathiTrust Record 006085044: 'The American nautical almanac for the year ...', Washington, D.C. : Bureau of Navigation : 1879-1957, 78 volumes.",
    },
}
for k, v in NEW_SOURCES.items():
    assert k not in reg, k
    reg[k] = v

# ---------------------------------------------------------------- 2. Registry note appends (no re-registration)
def append_note(key, text):
    assert key in reg, key
    reg[key]["note"] += text

append_note("src_mop37_jrasc_1958",
    " [Mop-up-240 parent live-browser leg (2026-11-12): PAGE-IMAGE VERIFIED — ADS PDF "
    "https://articles.adsabs.harvard.edu/pdf/1958JRASC..52..193S (33 PDF pages; printed pp. 204-207 = "
    "PDF pp. 13-16), read as page images, NOT from the djvu text layer. Table heading, printed p. 204: "
    "'STANDARD TIMES (Corrected to March 1957)'. List I p. 204: 'Dahomey (French W. Africa) 01' — offset "
    "01h 00m, neighbours Czechoslovakia 01 above, Denmark 01 below. The '01' figure is now CONFIRMED at "
    "image grade (the mop-226 caveat is lifted). List II, foot of printed p. 206: 'French West Africa' as "
    "a bare entry — NO composition footnote for it anywhere on pp. 204-207. No standalone Niger row in List "
    "I on pp. 204-206 (read from the images, A-W); the only Nigeria-related entry is 'Nigeria 01' on p. "
    "205. List III begins on printed p. 207. ROUTE NOTE: the ADS full-text URL redirects to a blank SciX "
    "Scan Explorer page (https://scixplorer.org/scan/manifest/1958JRASC..52..193S, no content); use the ADS "
    "PDF URL. CLOSES mop226-jrasc-page-image and mop240-jrasc-page-image-live-browser.]")

append_note("src_llmc_jo_dahomey_1958_75",
    " [Mop-up-240 parent live-browser leg (2026-11-12): IN-LLMC COVERAGE CHECK DONE — "
    "discover.llmc.com/62507 loaded (redirected to ?a=p&p=set&set=62507&sp=set|62507). Title page: "
    "'1958-75, Journal Officiel de la République du Dahomey'; description: 'Published bi-monthly by the "
    "government of the Republic of Dahomey in Porto Novo, Benin. Published in French. (At time of writeup, "
    "available issues are from 1973, 1974 and 1975.)' Metadata: 'Earliest year 1958', 'Latest year 1958', "
    "'TOTAL ITEMS 3', 'TOTAL PAGES 3,366'. Items listed (the whole digitised run): '1973 no. 1-24 (1 "
    "janvier-15 decembre)', '1974 no. 1-27 (1 janvier-15 decembre)', '1975 no. 1-26 (1 janvier-15 "
    "decembre)'. NO 1954-1956 and NO 1963-1969 volumes are listed. The title page carries an 'Open Access' "
    "banner ('accessible to the general public, no login required'), but opening the 1973 item returns "
    "'Institutional purchase required' / 'Sorry, you do not have access to this item.' — the banner is "
    "misleading; do not re-test without a subscribing-library session. CLOSES mop238-llmc-dahomey-coverage "
    "(both halves): the 1954-1956 adoption instrument cannot be in this title at all (Republic title "
    "starts 6 Dec 1958, Pass C decisive negative), and the 1963-1969 issues are simply not digitised. The "
    "colonial JO du Dahomey LLMC question has no catalogue evidence anywhere (Pass C searches) and stays "
    "open as narrowed item mop240-llmc-in-system-check. No login was attempted.]")

append_note("src_american_nautical_almanac_1953_1956_ia",
    " [Mop-up-240 (2026-11-12): the negative now extends to 1947 and 1950 as well — see new source "
    "src_american_nautical_almanac_1947_1950 (HathiTrust Record 006085044, firsthand live-browser reads). "
    "CLOSES mop227-ana-1947-1950. IA also holds 1951/1954/1955 (not text-searched).]")

append_note("src_mop239_jo_soudan_1956_09_15",
    " [Mop-up-240 parent live-browser leg (2026-11-12): page-image read ATTEMPTED and Cloudflare-blocked — "
    "9th consecutive live-browser Gallica block. Viewer: Ray ID a598e9b91fb450b2; changed-condition IIIF "
    "direct image (https://gallica.bnf.fr/iiif/ark:/12148/bpt6k96496237/f781/full/max/0/default.jpg) also "
    "blocked, Ray ID a598e9fd2c1a50b2. The two P&T concours decisions, their dates/numbers, and the '[dans "
    "tous les centres]' tail remain unverified at page-image grade. Item "
    "mop239-jo-soudan-1956-09-15-page-image stays open; retry only on a changed condition. Gallica is "
    "policy-blocked in the text tier as well; catalogue.bnf.fr is now policy-blocked in the text tier too "
    "(mop-240 Pass B, single attempt) — BnF catalogue checks are live-browser-only.]")

# ---------------------------------------------------------------- 3. Followup annotations + closes + new items
fu = prog["followups"]["items"]

def annotate(key, text):
    assert key in fu, key
    fu[key]["detail"] = fu[key].get("detail", "") + " " + text

annotate("mop223-dahomey-plus1-adoption",
    "[Mop-up-240, 2026-11-12: BRACKET NARROWED (1954-12, 1956-12] -> (1954-12, 1955-12]. The Air Almanac "
    "1957, STANDARD TIMES 'Corrected to December 1955', already lists Dahomey in List I at +1 — read at "
    "PAGE-IMAGE grade in the live browser (HathiTrust uiug.30112106762021, pp. A-18 to A-21, scans 266-269; "
    "List I p. A-18 'Dahomey ... 01'; List II footnote names Niger, French Sudan etc. at GMT with Dahomey "
    "NOT in it). Confirmed by the 1958 edition (corrected November 1956, List I 'Dahomey (French West "
    "Africa) ... 01'; List II footnote adds '; for Dahomey see List I.') and by JRASC Oct 1958 (corrected "
    "March 1957; Dahomey (French W. Africa) 01 confirmed from the ADS PDF page image). New registry sources "
    "src_air_almanac_1957, src_air_almanac_1958 (and the JRASC page-image note on src_mop37_jrasc_1958). "
    "The adoption instrument itself is still unlocated; the window is now one year. Next narrowing step: "
    "Air Almanac 1956 May-Aug / Sep-Dec parts, which carry later 1955 correction dates (new item "
    "mop240-air-almanac-1956-later-parts). BnF print FOL-LC12-352 (1948-1958) remains the best route to the "
    "instrument; LLMC title 62507 is CLOSED as a route (digitised run is 1973-1975 only).]")

annotate("mop223-western-niger-plus1",
    "[Mop-up-240, 2026-11-12: BRACKET UNCHANGED (1962-01, ...] per the mop235-B convention. Air Almanac "
    "1966 ('Corrected to January 1965', not December 1964 as expected) still lists 'W. African Republic' "
    "(singular) in List II at GMT, Niger named nowhere (whole-word search 0 hits; control 'Nigeria' works); "
    "Air Almanac 1967 ('Corrected to December 1965') pluralises the label to 'W. African Republics', still "
    "List II GMT, Niger/Niamey 0 hits, no Niger row in List I. BNA 1967 (corrected September 1964) shows "
    "the same label ('W. African Repub.', List II GMT, no footnote). Latest label-based GMT floor is now "
    "December 1965; if the merge pass ever revises the convention to advance the floor on label witnesses, "
    "the floor would move to 1964-09 (BNA 1967) or 1965-12 (Air Almanac 1967) — recorded as new item "
    "mop240-western-niger-floor-convention. Next narrowing step: Air Almanac 1968/1969 (new item "
    "mop240-air-almanac-1968-69). New registry sources src_air_almanac_1966, src_air_almanac_1967, "
    "src_nautical_almanac_1967.]")

annotate("mop239-jo-soudan-1956-09-15-page-image",
    "[Mop-up-240, 2026-11-12: ATTEMPTED in the live browser and Cloudflare-blocked — 9th consecutive "
    "live-browser Gallica block. Viewer Ray ID a598e9b91fb450b2; changed-condition IIIF direct image "
    "(f781) also blocked, Ray ID a598e9fd2c1a50b2. The two P&T concours decisions, their dates/numbers, and "
    "the '[dans tous les centres]' tail remain unverified at page-image grade. Retry only on a changed "
    "condition (different network, IIIF endpoint already tried, or human browser).]")

annotate("mop239-annuaire-1955-56-gallica",
    "[Mop-up-240, 2026-11-12: ATTEMPTED in the live browser and Cloudflare-blocked (serial /date page, "
    "Ray ID a598ea417e1850b2). Whether per-year arks exist for the 1955 and 1956 editions, and whether they "
    "carry a legal-time table, is still unchecked. Pass B this run: NO non-Gallica copy of the 1955/1956 "
    "Annuaire exists anywhere checked (HathiTrust 1977+ only, all search-only; archive.org 0 hits; Google "
    "Books 1981 only; Cnum reviews only; IMCCE digitisation IS Gallica; OCO read 1955/56 on Gallica, "
    "France-only). Van Gent's issue-by-issue list STILL NOT PUBLISHED (latest 22 July 2025).]")

annotate("mop239-jo-soudan-1713p",
    "[Mop-up-240, 2026-11-12: NOT LOCATED. Pass B found no non-Gallica copy anywhere (exact-phrase search, "
    "archive.org, HathiTrust search, Mali DNAM portal — physical only). OldNews sub-lead is now DEAD: the "
    "parent live-browser probe found NO 1956 issues in OldNews's JO Soudan search index (1 Mar 1956, 15 Mar "
    "1956, and year-only 1956 all 'No results were found'), despite the title page's '9,011 scans' claim. "
    "Geneanet sub-lead still open: Geneanet indexes JO Soudan 1956 issues (Jan, Feb, Jul-Dec seen in "
    "snippets) but the March 1956 issues (1956/03/01, 1956/03/15) never surfaced and viewing is "
    "Premium-only — a Daniel-side check. catalogue.bnf.fr is now policy-blocked in the text tier (Pass B, "
    "single attempt) — BnF catalogue checks are live-browser-only.]")

fu["mop238-llmc-dahomey-coverage"]["status"] = "closed-mop-up-240"
annotate("mop238-llmc-dahomey-coverage",
    "[Mop-up-240, 2026-11-12: CLOSED. Pass C (catalogue metadata): the Republic title starts 6 Dec 1958, "
    "so the 1954-1956 Dahomey +1 adoption instrument CANNOT be in LLMC title 62507 at all — decisive "
    "negative for the window half. Parent live-browser leg: the digitised run is 1973, 1974, 1975 ONLY (3 "
    "items, 3,366 pages); no 1963-1969 volumes are listed — the 1963-1969 half is closed as a negative too. "
    "The 'Open Access' banner is misleading (item open returns 'Institutional purchase required'). No "
    "login was attempted. The colonial-title LLMC question carries forward as narrowed item "
    "mop240-llmc-in-system-check.]")

fu["mop227-ana-1947-1950"]["status"] = "closed-mop-up-240"
annotate("mop227-ana-1947-1950",
    "[Mop-up-240, 2026-11-12: CLOSED. Parent live-browser leg read both volumes firsthand (HathiTrust "
    "Record 006085044): 1947 (OSU osu.32435058863234, 338 scans) — contents p. v, Explanation p. 301, "
    "General Index pp. 309-310 all checked, no standard-times table ('standard time' search hits are only "
    "the Sunrise/Sunset conversion instruction); 1950 (UC uc1.$b524958, 304 scans) — 'No results found for "
    "standard time' and 'No results found for standard'. The negative established for 1953/1956 now "
    "extends to 1947/1950. New registry source src_american_nautical_almanac_1947_1950.]")

fu["mop226-jrasc-page-image"]["status"] = "worked-mop-up-240"
annotate("mop226-jrasc-page-image",
    "[Mop-up-240, 2026-11-12: WORKED — page image read in the live browser (ADS PDF "
    "https://articles.adsabs.harvard.edu/pdf/1958JRASC..52..193S; printed pp. 204-207 = PDF pp. 13-16). "
    "Heading 'STANDARD TIMES (Corrected to March 1957)'; List I p. 204 'Dahomey (French W. Africa) 01' "
    "confirmed from the image (the mop-226 caveat is lifted); List II p. 206 'French West Africa' bare, "
    "NO composition footnote anywhere on pp. 204-207; no standalone Niger row in List I; 'Nigeria 01' p. "
    "205 only. Route note: the ADS full-text URL redirects to a blank SciX page; use the ADS PDF URL. "
    "Note appended to src_mop37_jrasc_1958.]")

NEW_ITEMS = {
    "mop240-llmc-in-system-check": {
        "status": "open",
        "detail": "[Mop-up-240 Pass C, 2026-11-12] LLMC in-system check via a subscribing library, NARROWED by the "
        "mop-240 parent live-browser leg: (a) ANSWERED — the digitised JO République du Dahomey run (title "
        "62507) is 1973, 1974, 1975 ONLY (3 items, 3,366 pages); the 1963-1969 completeness question is "
        "closed as a negative. (b) OPEN: does LLMC hold the colonial JO du Dahomey title (1894-1955 / "
        "1948-1958) under any title number? No catalogue evidence anywhere (Pass C searches: UW-Madison, "
        "WorldCat, Stanford SearchWorks all negative; UW is the only catalogue linking title 62507 and gives "
        "no volume breakdown); only an in-LLMC title search via a subscribing library can settle it."
    },
    "mop240-jrasc-page-image-live-browser": {
        "status": "closed-mop-up-240",
        "detail": "[Mop-up-240 Pass C, 2026-11-12] Live-browser leg: ADS scanned article 1958JRASC..52..193S "
        "(articles.adsabs.harvard.edu) or archive.org BookReader for "
        "sim_journal-of-the-royal-astronomical-society-of-canada_1958-10_52_5 — read printed pp. 204-207 as "
        "page images and transcribe the Dahomey row's numeric offset, the List II 'French West Africa' "
        "entry, and confirm the March 1957 correction date. ADS returns HTTP 405 in the text tier on both "
        "classic and UI hosts; archive.org text tier is text-layer-only. The '01' figure for Dahomey must "
        "not be asserted until this read is done. [Mop-up-240, 2026-11-12: CLOSED — page image read in the "
        "live browser this run (ADS PDF https://articles.adsabs.harvard.edu/pdf/1958JRASC..52..193S; printed "
        "pp. 204-207 = PDF pp. 13-16). Heading 'STANDARD TIMES (Corrected to March 1957)'; List I p. 204 "
        "'Dahomey (French W. Africa) 01' confirmed from the image; List II p. 206 'French West Africa' bare, "
        "NO composition footnote anywhere on pp. 204-207; no standalone Niger row in List I; 'Nigeria 01' p. "
        "205 only. Route note: the ADS full-text URL redirects to a blank SciX page; use the ADS PDF URL. "
        "Note appended to src_mop37_jrasc_1958.]"
    },
    "mop240-air-almanac-1956-later-parts": {
        "status": "open",
        "detail": "[Mop-up-240, 2026-11-12] NEXT NARROWING STEP for the Dahomey +1 bracket (1954-12, 1955-12]: the "
        "Air Almanac 1956 May-Aug and Sep-Dec parts (HathiTrust Record 000499262) carry later 1955 correction "
        "dates than the Jan-Apr part (corrected Dec 1954, Dahomey GMT). Catalogue the MY-AU / SE-DE htids "
        "first, then read their STANDARD TIMES tables in the live browser: if either part already shows "
        "Dahomey in List I at +1, the bracket's upper bound moves to that part's correction date (Apr 1955 "
        "or Aug 1955 by pattern — read, do not assume). If both still show Dahomey at GMT, the bracket "
        "narrows from below instead. Text tier is Cloudflare-403 for PageTurner/PDF — live browser only."
    },
    "mop240-air-almanac-1968-69": {
        "status": "open",
        "detail": "[Mop-up-240, 2026-11-12] NEXT NARROWING STEP for the western-Niger bracket (1962-01, ...]: the "
        "Air Almanac 1968 and 1969 (HathiTrust Record 000499262). The 1967 edition (corrected Dec 1965) "
        "still shows 'W. African Republics' in List II at GMT with Niger named nowhere. Catalogue the htids "
        "first, then read the STANDARD TIMES tables in the live browser: if the label disappears or a "
        "separate Niger entry appears in List I at +1, the bracket narrows to that edition's correction "
        "date. Read correction dates verbatim (1966 was corrected January 1965, not December 1964). Text "
        "tier is Cloudflare-403 for PageTurner/PDF — live browser only."
    },
    "mop240-bna-1962-leaf269-liberia": {
        "status": "open",
        "detail": "[Mop-up-240, 2026-11-12] PAGE-IMAGE CHECK: BNA 1962, leaf 269 — is the Liberia line present on "
        "the page image (OCR loss) or genuinely absent from the 1962 edition? Liberia is confirmed present "
        "at -00:44:30 in 1960 (probable, OCR) and 1967 (certain, page image, src_nautical_almanac_1967); the "
        "1962-edition absence (mop235: string absent from the entire 1962 OCR) remains unresolved. Check "
        "mop235-B/mop236-B first — neither mentions Liberia (grep: 0 hits). archive.org Nautical Almanac "
        "1962 item, leaf 269 page image."
    },
    "mop240-western-niger-floor-convention": {
        "status": "open",
        "detail": "[Mop-up-240, 2026-11-12] CONVENTION QUESTION FOR THE MERGE PASS (no data action): the mop235-B "
        "rule keeps the western-Niger bracket floor at the last EXPLICIT naming (1963 Air Almanac, corrected "
        "Jan 1962, names Niger in the GMT group) and does not advance the floor on label witnesses. "
        "Label-based GMT witnesses now extend to December 1965 (Air Almanac 1967, 'W. African Republics', "
        "List II GMT; BNA 1967 corrected Sept 1964, 'W. African Repub.'). If the merge pass ever revises the "
        "rule to advance the floor on label witnesses, the floor would move to 1964-09 (BNA 1967) or 1965-12 "
        "(Air Almanac 1967). The 1967 pluralisation ('Republics') is a small datum for the label history."
    },
}
for k, v in NEW_ITEMS.items():
    assert k not in fu, k
    fu[k] = v

prog["followups"]["date"] = "2026-11-12"
prog["followups"]["pass"] = "mop-up-240"

# ---------------------------------------------------------------- 4. research_progress.json: complete + clear lock
prog["completed"].append({
    "id": "mop-up-240",
    "date": "2026-11-12",
    "summary": "Mop-up-240 (mop-239 AOF follow-through) via coordinator + 3 research passes + 1 parent live-browser session (8 legs), all primary/PD/facts-only. 819 cities (+0), 1960 sources (+6), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — DAHOMEY BRACKET NARROWED to (1954-12, 1955-12]: Air Almanac 1957, STANDARD TIMES 'Corrected to December 1955', already lists Dahomey in List I at +1 (page-image grade, live browser; List II footnote names Niger/French Sudan etc. at GMT with Dahomey NOT in it); confirmed by the 1958 edition (corrected November 1956, not December as expected) and JRASC Oct 1958 (corrected March 1957, Dahomey '01' confirmed from the ADS PDF page image). The adoption instrument itself is still unlocated. HEADLINE — LLMC 62507 CLOSED as a route for both target windows: the digitised run is 1973-1975 ONLY (3 items, 3,366 pages) despite the serial span 1958-1975; no 1954-56, no 1963-69; the 'Open Access' banner is misleading (item open returns 'Institutional purchase required'). HEADLINE — WESTERN NIGER NO NARROWING: Air Almanac 1966 (corrected January 1965, not December 1964) and 1967 (corrected December 1965) still show 'W. African Republic(s)' in List II at GMT, Niger named nowhere; BNA 1967 (corrected September 1964) shows the same label — latest label-based GMT floor now Dec 1965, bracket stays (1962-01, ...] per the mop235-B convention; 1967 pluralises the label. HEADLINE — ANA NEGATIVE EXTENDED to 1947 and 1950 (no standard-times table in either, firsthand). HEADLINE — GALLICA BLOCKED a 9th consecutive live-browser run (Ray IDs a598e9b91fb450b2, a598e9fd2c1a50b2 IIIF, a598ea417e1850b2 Annuaire) — JO Soudan pp. 771/773 still unread at page-image grade; catalogue.bnf.fr is now policy-blocked in the text tier too (Pass B). HEADLINE — OLDNEWS DEAD for 1956: no JO Soudan 1956 issues in its search index (1 Mar / 15 Mar / year-only 1956 all 'No results were found'). BNA 1967 read at page-image grade (Pass A): Dahomey Republic +1, W. African Repub. GMT, Nigeria +1, Liberia -00:44:30 (present — supports OCR-loss for 1962). Pass B all negative (arrete 1713 P. unlocated outside Gallica; no non-Gallica Annuaire 1955/56; van Gent list still unpublished; ANOM has no JO AOF entry). Brackets: Dahomey (1954-12, 1955-12]; western Niger (1962-01, ...]; French Sudan (1937-04-03, 1956-02-25]."
})
prog["current"] = None
prog.pop("current_started_at", None)
prog["updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# ---------------------------------------------------------------- 5. Write back + verify counts
json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
json.dump(prog, open(PROG, "w"), indent=1, ensure_ascii=False)

after_sources = len(json.load(open(REG)))
assert after_sources == 1960, after_sources
after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
assert after_keys == 820 and after_cities == 819, (after_keys, after_cities)
assert json.load(open(PROG))["current"] is None
assert cities_before == json.load(open(CITIES)), "cities.json must be unchanged this run"
print(f"OK: cities 819->{after_cities} (+0), sources {n_reg_before}->{after_sources} (+6)")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.281.0] - 2026-11-12

Mop-up-240 (mop-239 AOF follow-through) via coordinator + 3 research passes + 1 parent live-browser session (8 legs), all primary/PD/facts-only. 819 cities (+0), 1960 sources (+6), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — DAHOMEY BRACKET NARROWED to (1954-12, 1955-12]: Air Almanac 1957, STANDARD TIMES 'Corrected to December 1955', already lists Dahomey in List I at +1 (page-image grade, live browser; List II footnote names Niger, French Sudan etc. at GMT with Dahomey NOT in it); confirmed by the 1958 edition (corrected November 1956, not December as expected) and JRASC Oct 1958 (corrected March 1957, Dahomey '01' confirmed from the ADS PDF page image). The adoption instrument itself is still unlocated. HEADLINE — LLMC 62507 CLOSED as a route for both target windows: the digitised run is 1973-1975 ONLY (3 items, 3,366 pages) despite the serial span 1958-1975; no 1954-56, no 1963-69; the 'Open Access' banner is misleading (item open returns 'Institutional purchase required'). HEADLINE — WESTERN NIGER NO NARROWING: Air Almanac 1966 (corrected January 1965, not December 1964) and 1967 (corrected December 1965) still show 'W. African Republic(s)' in List II at GMT, Niger named nowhere; BNA 1967 (corrected September 1964) shows the same label — latest label-based GMT floor now Dec 1965, bracket stays (1962-01, ...] per the mop235-B convention; 1967 pluralises the label. HEADLINE — ANA NEGATIVE EXTENDED to 1947 and 1950 (no standard-times table in either, firsthand). HEADLINE — GALLICA BLOCKED a 9th consecutive live-browser run (Ray IDs a598e9b91fb450b2, a598e9fd2c1a50b2 IIIF, a598ea417e1850b2 Annuaire) — JO Soudan pp. 771/773 still unread at page-image grade; catalogue.bnf.fr is now policy-blocked in the text tier too (Pass B). HEADLINE — OLDNEWS DEAD for 1956: no JO Soudan 1956 issues in its search index (1 Mar / 15 Mar / year-only 1956 all 'No results were found'). BNA 1967 read at page-image grade (Pass A): Dahomey Republic +1, W. African Repub. GMT, Nigeria +1, Liberia -00:44:30 (present — supports OCR-loss for 1962). Pass B all negative (arrete 1713 P. unlocated outside Gallica; no non-Gallica Annuaire 1955/56; van Gent list still unpublished; ANOM has no JO AOF entry). Brackets: Dahomey (1954-12, 1955-12]; western Niger (1962-01, ...]; French Sudan (1937-04-03, 1956-02-25]. Next legs (mop-241): Air Almanac 1956 May-Aug / Sep-Dec parts (Dahomey bracket); Air Almanac 1968/1969 (western Niger); BNA 1962 leaf 269 Liberia page-image check; BNA 1966 print/human route; CRL human enquiry for FOG MF-235 reel guide; BnF human print reads (JORN FOL-O3W-149, 1962-63; JO Dahomey FOL-LC12-352, 1955-56); Whitaker 1965 human borrow; LoC print JO Dahomey 1956-58; Daniel-side Geneanet Premium 'heure legale' search in JO Soudan 1937-1956. Findings: hidden_files/mop240-{A,B,C}-findings.json, mop240-summary.json, mop240-browser-legs.json; encoder: tools/mop240_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.280.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.281.0 prepended")
