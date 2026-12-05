#!/usr/bin/env python3
"""Mop-up-236 encoder (mop-235 AOF follow-through, 2026-11-12).

Headline: BNA 1963/64/65 page-image confirmed (label verdict corroborated
at image grade); American Ephemeris CLOSED as a negative (no table);
CRL retry: rec. 234607 + rec. 869630 have NO Items section (structural);
6-reel entry origin traced to the ProQuest catalog (p. 86); new human
routes: BnF JORN print FOL-O3W-149 (1959-1977) and BnF JO Dahomey print
FOL-LC12-352 (1948-1958). Gallica blocked 8th run.

- BNA 1963/64/65 page images (parent live-browser leg, 10:15-10:19 UTC):
  12/12 leaves from archive.org page images. Headers confirmed (Oct 1960 /
  Oct 1961 / Sept 1962). Dahomey List I +1 in all three ('Dahomey (French
  West Africa)' 1963/64; 'Dahomey, Republic of' 1965). 1963/64 List II
  'French W. Africa' + footnote 3 verbatim ('Comprises : Ivory Coast,
  Niger, Senegal, French Sudan and Upper Volta; for Dahomey see List I.')
  — Niger named. 1965 List II 'W. African Repub.', NO footnote marker,
  NO composition footnote anywhere in the table; companion renamings
  'Togo Republic', 'Central African Republic', 'Dahomey, Republic of'.
  Nigeria +1 and Liberia -00:44:30 in all three. LEAF-MAP CORRECTION:
  n265-n268 holds for 1965 ONLY; 1963/64 are off by TWO leaves (leaf n265
  = printed p.260 EXPLANATION, so p.262=n267, p.263=n268, p.264=n269,
  p.265=n270). FOOTNOTE-MARKER CORRECTION: 1963/64 marker is superscript
  3, not '*' as mop-235 Pass B transcribed from OCR. 'EXACT SLOT'
  QUALIFIED: 'W. African Repub.' succeeds by List II membership/content,
  not cell position (alphabetical W vs F); the slot language holds for
  Togo Republic only. Guinea Republic / Mauritania were already separate
  List II entries in 1963/64 (continuities, not 1965 innovations).
- American Ephemeris 1963/64/65 (parent live-browser leg, 10:25-10:29
  UTC): NEGATIVE. No STANDARD TIMES or equivalent table in any year
  (contents pp. v read in full; 'Niger' 0 results, 'Dahomey' 0 results in
  all three; 'Standard Time' hits are generic explanation text). The
  candidate is CLOSED. The 1964/65 title pages also show the work is a
  joint USNO / H.M. Nautical Almanac Office publication, so it would not
  have been a fully independent witness in any case.
- CRL retry (parent live-browser leg, 10:15-10:22 UTC): rec. 234607
  (République, MF-2519) and rec. 869630 (JORN, FOG MF-235) have NO Items
  section — structural, not a load failure (MARCXML has no 852/866 or
  item fields on either). Reel count NOT STATED for either filming; JORN
  reel-to-year mapping stays unknown. Searches found NO CRL record
  matching the '1958 & 1961-1970, 6 reels' set (reel counts actually in
  the family: 15 / 11 / 5). WorldCat fallback: OCLC 551681740 shows NO
  libraries; OCLC 556248186 shows 9 editions in 41 libraries incl. CRL
  (full holdings behind sign-in). New detail: rec. 234607 'Latest issue
  consuilted: 27e année, no 1 (Jan. 1, 1970)' (typo as displayed); the
  MF-2519 r.19/1967 item row suggests MF-2519 reels are numbered across
  the title family.
- 6-reel entry origin (Pass B + Pass C): it is a ProQuest catalog listing
  (French & Francophone Studies Catalog, p. 86) — 'Journal Officiel 1958
  & 1961-1970 Porto-Nova, Benin ... 6 reels 35mm', a third Benin offering
  distinct from the 23-reel Dahomey set and the 'République du Dahomey
  1963-1969, 6 reels' entry. Identity vs CRL MF-2519 STILL UNRESOLVED
  (leading hypothesis: same filming; end dates differ 1968 vs 1970;
  ProQuest lists them as separate purchasable items — do not merge). The
  ProQuest '1963-1969, 6 reels' entry's span exactly matches CRL 234607's
  filmed span (Dec 1, 1963-Nov 1969) — a probable-but-unverified
  identification. DUPLICATE CAUGHT: the ProQuest catalog was already
  registered as src_mop228_proquest_french_studies_catalog (mop-228) —
  Pass C's proposed source is not re-registered; a note is appended.
- ProQuest 23-reel coverage (Pass C): verbatim from the original catalog
  PDF — 1894-1937, 1942, 1945-1950 & 1953-1955, supplements 1953-1956,
  23 reels; NO reel-to-year map; MSU '1946 = reels 20-21' stays
  unverified; main run ends 1955, so a 1956 adoption would NOT be in
  this set.
- BnF routes (Passes B + C, SRU API): JO Dahomey print FOL-LC12-352
  covers 1948-1958 IN FULL (cb42355727g) — the entire Dahomey +1 bracket
  is readable on BnF print; digitised NUMP-2377 exists, span unstated
  (prior record: 1951-1953 only). JO Colonie print/microfilm FOL-LC12-352
  1894-1948 (cb328020595, already registered as
  src_bnf_jo_dahomey_colonie_title — note appended, not duplicated).
  JORN print FOL-O3W-149 1959-1977; 1996-2001 (cb328020893, already
  registered as src_mop231_bnf_catalogue_jorn — note appended) — the
  whole western-Niger window on BnF print. République print FOL-O3W-152
  1959-1975 + THIRD microfilm MICR D-10042 1959-1970 (lac.), reel count
  unstated (cb34467929r, NEW) — a human counting its reels is the
  cheapest 6-reel identity test. Imprint conflict: BnF dates the Niamey
  imprint from 1959, LoC from 1963 (Porto-Novo earliest).
- LoC BIBFRAME (Pass B): OCLC 551681740 and 556248186 have NO LoC
  instance at all (the MF-2519 and FOG MF-235 filmings are CRL/WorldCat-
  only records). NYPL JORN film = 21 reels (OCLC 4346379, instance
  11220859) — the only reel count for any JORN filming. LoC JORN film
  (OCLC 58651958): no count. Predecessor JO du Niger ACRPP film
  (1932-1958) held by LoC — not JORN. OCLC 11559308 CORRECTION: it IS a
  genuine WorldCat gazette record; the id.loc.gov instance 11559308 is
  an unrelated Magritte photograph (namespace collision).
- LoC LCCN 2012217016 (Pass C, MARCXML): the record is the FULL 1948-1958
  run, NOT 1956-58 only — correction to prior framing. KQJ1.5 .B46, 1
  shelf copy, Law Library; no 866 field, so bound-holdings completeness
  for 1956-58 unverified. (Folded into the existing
  src_mop235_loc_dahomey_colonie_236048088 note, not a new source.)
- MSU (Pass C): folio.in00001205025 bot-blocked (403); LibGuides line
  re-verified ('7036 Microfilm (1894-1955)', no reel list); NO Niger
  entry on the LibGuide page (negative). (The LibGuide page was already
  registered as src_msu_libguide_africana_microform — note appended.)
- HathiTrust: 0-record negative re-confirmed for OCLC 551681740,
  556248186, 11559308 (Pass B) and for the four JO Dahomey OCLCs + LCCN
  2012217016 (Pass C). METHOD CHANGE: the Bibliographic API via curl now
  returns HTTP 403 Cloudflare (new since mop-235-C); browser.open on the
  same URLs returns HTTP 200 — use browser.open for this API from now
  on (recorded in TOOLS.md).
- DUPLICATES CAUGHT THIS RUN (not re-registered, notes appended
  instead): ProQuest catalog (src_mop228_proquest_french_studies_catalog);
  Annuaire serial ark cb343785544 (src_mop229_annuaire_bdl_gallica_serial);
  BnF JORN cb328020893 (src_mop231_bnf_catalogue_jorn); LoC JORN print
  instance 11736316 (src_mop231_loc_catalog_jorn); BnF colonie cb328020595
  (src_bnf_jo_dahomey_colonie_title); MSU LibGuide
  (src_msu_libguide_africana_microform); LoC République microfilm 11231607
  (already registered mop-235-C, re-verified, no action).

This run encodes:
  - 9 new registry sources (3 American Ephemeris 1963/64/65; BnF JO
    Dahomey 1948-58 cb42355727g; BnF République cb34467929r; 3 LoC
    JORN/JO-Niger instances; WorldCat CRL film records);
  - 13 registry note appends (BNA 1963/64/65; ProQuest catalog; LoC
    Dahomey colonie; Annuaire serial; ProQuest microfilm; CRL FOG
    catalog; LoC République microfilm/print/NYPL; BnF colonie title; MSU
    LibGuide; BnF JORN; LoC JORN);
  - followup annotations + 7 new followup items; 4 followup items marked
    worked-mop-up-236; research_progress.json completed[] + lock clear;
    CHANGELOG 0.277.0; ATTRIBUTIONS.md regenerated; validate.py afterwards
    (outside this script).
"""
import copy
import json
import os
import sys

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
assert n_reg_before == 1940, n_reg_before
assert prog["current"] == "mop-up-236", prog["current"]

reg_before = copy.deepcopy(reg)
cities_before = copy.deepcopy(cities)

PD_USNO = "Public domain (US government work; US Naval Observatory)"
ATTR_USNO_HT = "United States Naval Observatory / HathiTrust"
PD_GAZ_BNF = "Public domain (official gazette); BnF catalogue metadata"
ATTR_BNF = "Bibliothèque nationale de France"
PD_GAZ_LOC = "Public domain (official gazette); LoC BIBFRAME metadata"
ATTR_LOC = "Library of Congress"

# ---------------------------------------------------------------- 1. New sources
NEW = {
    "src_american_ephemeris_1963": {
        "id": "src_american_ephemeris_1963",
        "title": "The American Ephemeris and Nautical Almanac for the Year 1963 (HathiTrust uiug.30112085276779)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112085276779",
        "license": PD_USNO,
        "attribution": ATTR_USNO_HT,
        "note": "Mop-up-236 Pass A staged (2026-11-12, text tier): HathiTrust Record 000679311 (OCLC 1695606, ISSN 0065-8189); UIUC item verified Full view / pd via the Bibliographic API. Parent live-browser leg (2026-11-12 10:25-10:29 UTC) read the contents p. v (scan 9) in full + HathiTrust 'Search in This Text': NO STANDARD TIMES or equivalent country/time-zone table exists in this volume — 'Niger' 0 results, 'Dahomey' 0 results, 'French' 0 results; 'Standard Time' hits (7) are generic Explanation / sunrise-and-sunset text only. CANDIDATE CLOSED AS A NEGATIVE for the 'W. African Republic' label question. Michigan backup htid mdp.39015017143812 not needed (UIUC item loaded). 536 scans, 'Public Domain, Google-digitized.'",
    },
    "src_american_ephemeris_1964": {
        "id": "src_american_ephemeris_1964",
        "title": "The American Ephemeris and Nautical Almanac for the Year 1964 (HathiTrust uiug.30112085276787)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112085276787",
        "license": PD_USNO,
        "attribution": ATTR_USNO_HT,
        "note": "Mop-up-236 Pass A staged (2026-11-12): HathiTrust Record 000679311; UIUC item Full view / pd. Parent live-browser leg (2026-11-12 10:25-10:29 UTC): contents p. v (scan 9) read in full — NO standard-times / time-zone section. Full-text searches: 'Niger' 0 results, 'Dahomey' 0 results; 'Standard Time' hits (9) are generic Explanation text only (pp. 475-478, 513-517). CANDIDATE CLOSED AS A NEGATIVE for the label question. Title page: 'This work is issued in London by Her Majesty's Stationery Office under the title The Astronomical Ephemeris' / prepared jointly by the USNO Nautical Almanac Office and H.M. Nautical Almanac Office — so it would NOT have been a fully independent witness in any case. Michigan backup mdp.39015017143820 not needed. 536 scans.",
    },
    "src_american_ephemeris_1965": {
        "id": "src_american_ephemeris_1965",
        "title": "The American Ephemeris and Nautical Almanac for the Year 1965 (HathiTrust uiug.30112085276795)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112085276795",
        "license": PD_USNO,
        "attribution": ATTR_USNO_HT,
        "note": "Mop-up-236 Pass A staged (2026-11-12): HathiTrust Record 000679311; UIUC item Full view / pd. Parent live-browser leg (2026-11-12 10:25-10:29 UTC): contents p. v (scan 9) read in full — NO standard-times / time-zone section. Full-text searches: 'Niger' 0 results, 'Dahomey' 0 results; 'Standard Time' hits (8) are generic Explanation text only (pp. 478-480, 502-504, 513-514). CANDIDATE CLOSED AS A NEGATIVE for the label question. Same London/joint-preparation imprint as 1964. Michigan backup mdp.39015017143838 not needed. 536 scans.",
    },
    "src_mop236_bnf_jo_dahomey_1948_1958": {
        "id": "src_mop236_bnf_jo_dahomey_1948_1958",
        "title": "Journal officiel du Dahomey (1948-1958) — BnF catalogue record cb42355727g",
        "url": "https://catalogue.bnf.fr/ark:/12148/cb42355727g",
        "license": PD_GAZ_BNF,
        "attribution": ATTR_BNF,
        "note": "LEAD ONLY — bibliographic verification for the Dahomey +1 instrument route (Mop-up-236 Pass C, 2026-11-12, BnF catalogue SRU API + catalogue page). 5 exemplaires: print FOL-LC12-352 <1948-1958> (Tolbiac, Rez-de-jardin, magasin) — covers the ENTIRE Dahomey +1 bracket (1954-12, 1956-12] on BnF print, including a 1956 adoption; microfilm MFILM FOL-LC12-352 <1948-1955>; digitised part NUMP-2377 ('Consulter en ligne', Gallica date-browse https://gallica.bnf.fr/ark:/12148/cb42355727g/date — span NOT stated on the catalogue page, not fetched; prior record says JO Dahomey 1951-1953 only digitised — to verify). 1957 print is FOL-O3W-152 (linked notice); 1958 microfilm is MICR D-10042 ('Reproduction sous conditions'). BEST NEXT LEG (human): reserve FOL-LC12-352 and read the 1955-1956 issues. No data ingested.",
    },
    "src_mop236_bnf_jo_republique_dahomey_cb34467929r": {
        "id": "src_mop236_bnf_jo_republique_dahomey_cb34467929r",
        "title": "Journal officiel de la République du Dahomey (1959-1975) — BnF catalogue record cb34467929r",
        "url": "https://catalogue.bnf.fr/ark:/12148/cb34467929r",
        "license": PD_GAZ_BNF,
        "attribution": ATTR_BNF,
        "note": "LEAD ONLY — bibliographic verification (Mop-up-236 Pass B, 2026-11-12, BnF catalogue SRU API, full UNIMARC). Print FOL-O3W-152: 1959-1975. Microfilm MICR D-10042: '|1959-1970 (lac.)' — a THIRD filming of the République title (besides LoC Photoduplication Service, no count, and NYPL, 11 reels); reel count UNSTATED. Its span (1959-1970) sits between CRL MF-2519 holdings (1958-1968) and the ProQuest generic entry (1958 & 1961-1970) — identity with either is UNPROVEN. CHEAPEST TEST of the 6-reel-entry identity: a human at BnF counting MICR D-10042's reels (6 would be suggestive, anything else refuting). Continued by 'Journal officiel de la République populaire du Bénin' (field 440). Publisher: Porto-Novo, DY, [s.n.], 1959-1975. FRBNF344679290000002. No data ingested.",
    },
    "src_mop236_loc_jorn_nypl_21reel": {
        "id": "src_mop236_loc_jorn_nypl_21reel",
        "title": "Journal officiel de la République du Niger — NYPL microfilm, LoC BIBFRAME instance 11220859 (21 reels)",
        "url": "https://id.loc.gov/resources/instances/11220859",
        "license": PD_GAZ_LOC,
        "attribution": ATTR_LOC,
        "note": "LEAD ONLY — bibliographic verification (Mop-up-236 Pass B, 2026-11-12, id.loc.gov BIBFRAME). 'Microfilm. New York, New York Public Library, [19--]. 21 microfilm reels ; 35 mm.' — the ONLY reel count recovered for ANY JORN filming. LCCN 78645698, OCLC ocm04346379, LoC class Microfilm LL-02127KRG. No reel-to-year mapping in the record. No data ingested.",
    },
    "src_mop236_loc_jorn_loc_film": {
        "id": "src_mop236_loc_jorn_loc_film",
        "title": "Journal officiel de la République du Niger — LoC microfilm, BIBFRAME instance 13913782",
        "url": "https://id.loc.gov/resources/instances/13913782",
        "license": PD_GAZ_LOC,
        "attribution": ATTR_LOC,
        "note": "LEAD ONLY — bibliographic verification (Mop-up-236 Pass B, 2026-11-12, id.loc.gov BIBFRAME). LoC Microfilm Preservation Program / Photoduplication Service film; repro note states 'microfilm reels' with NO count. LCCN 2005217031, OCLC ocm58651958, class Microfilm LL-02127. No data ingested.",
    },
    "src_mop236_loc_jo_niger_acrpp": {
        "id": "src_mop236_loc_jo_niger_acrpp",
        "title": "Journal officiel du Niger (1932-1958) — ACRPP microfilm, LoC BIBFRAME instance 15483326",
        "url": "https://id.loc.gov/resources/instances/15483326",
        "license": PD_GAZ_LOC,
        "attribution": ATTR_LOC,
        "note": "LEAD ONLY — bibliographic verification (Mop-up-236 Pass B, 2026-11-12, id.loc.gov BIBFRAME). Predecessor title (1932-1958) filmed by A.C.R.P.P., Paris, 1969-<1972>; no reel count. Shows LoC DOES hold an ACRPP filming — but of the predecessor title, NOT of JORN (the ACRPP 1971 JORN filming has no LoC instance; OCLC 556248186 resolves only in WorldCat). Desc. based on: No. 80 (Jan. 20, 1938); latest consulted No. 103 (Dec. 20, 1939); began 1932, ceased 1958. LCCN 2008239062, OCLC 12322238. No data ingested.",
    },
    "src_mop236_worldcat_crl_film_records": {
        "id": "src_mop236_worldcat_crl_film_records",
        "title": "WorldCat title pages for OCLC 551681740, 556248186, 11559308 (CRL film records)",
        "url": "https://search.worldcat.org/title/551681740",
        "license": "catalog record; facts extracted only",
        "attribution": "WorldCat",
        "note": "LEAD ONLY — bibliographic verification (Mop-up-236 Pass B, 2026-11-12, text tier; parent live-browser leg for the holdings views). Title pages render title/format/date/publisher only; holdings and reel data NOT exposed in text tier (JS-rendered). OCLC 551681740 = République title, [Porto-Novo], 19uu; OCLC 556248186 = JORN, Impr. officielle du Dahomey, Porto-Novo, 195u; OCLC 11559308 = 'Journal officiel de la colonie du Dahomey et dépendances', Porto-Novo, 18uu. Live-browser fallback: OCLC 551681740 'Unable to find libraries on WorldCat with this item' (no holdings); OCLC 556248186 '9 editions in 41 libraries' incl. CRL (full holdings behind a WorldCat sign-in prompt). CORRECTION: OCLC 11559308 IS a genuine WorldCat gazette record — the id.loc.gov instance 11559308 is an unrelated Magritte photograph (a namespace collision between OCLC numbers and LoC instance IDs, not the gazette). No data ingested.",
    },
}
for k, v in NEW.items():
    assert k not in reg, k
    reg[k] = v

# ---------------------------------------------------------------- 2. Registry note appends
def append_note(key, text):
    assert key in reg, key
    reg[key]["note"] += text

append_note("src_nautical_almanac_1963",
    " [Mop-up-236 parent live-browser page-image leg (2026-11-12 10:15-10:19 UTC): PAGE-IMAGE CONFIRMED from the Internet Archive "
    "BookReader (12/12 leaves across the three editions, no failures). 1963: header 'STANDARD TIMES (Corrected to October 1960)'; "
    "Dahomey (French West Africa) List I p. 262 '... 01' (+1); List II 'French W. Africa' with superscript 3; footnote 3 verbatim "
    "'Comprises : Ivory Coast, Niger, Senegal, French Sudan and Upper Volta; for Dahomey see List I.' (Niger named, second in the "
    "list; space before the colon as printed). CORRECTIONS: (a) the footnote marker is superscript 3, NOT '*' as mop-235 Pass B "
    "transcribed from OCR (the 1960-62 editions used footnote 2; the marker numbering changed); (b) LEAF MAP: for 1963 the table is "
    "on leaves n267-n270 (p.262=n267, p.263=n268, p.264=n269, p.265=n270) — leaf n265 is printed p.260 (EXPLANATION) — NOT n265-n268 "
    "as the 1960-62 correction assumed. Nigeria List I p. 263 '... 01' (+1); Liberia List III p. 265 '00 44 30' (-00:44:30). "
    "Togoland (Fr.) is List II ONLY (it does NOT appear in List I on p.263). French Sudan / Mali never a separate entry.]")
append_note("src_nautical_almanac_1964",
    " [Mop-up-236 parent live-browser page-image leg (2026-11-12 10:15-10:19 UTC): re-confirmed from the page images (leaves "
    "n267-n270 — LEAF-MAP CORRECTION vs the n265-n268 mapping assumed from the 1960-62 editions; leaf n265 is printed p.260 "
    "EXPLANATION). 1964: header 'STANDARD TIMES (Corrected to October 1961)'; Dahomey (French West Africa) List I '... 01' (+1), "
    "identical to 1963; List II 'French W. Africa' + footnote 3 verbatim, identical to 1963 (Niger named). The old label is still in "
    "place in this edition — with BNA 1965 (Sept 1962) this dates the label change to (1961-10, 1962-09]. Nigeria List I '... 01'; "
    "Liberia List III '00 44 30'. Togoland (Fr.) List II only.]")
append_note("src_nautical_almanac_1965",
    " [Mop-up-236 parent live-browser page-image leg (2026-11-12 10:15-10:19 UTC): PAGE-IMAGE CONFIRMED from the Internet Archive "
    "BookReader (leaves n265-n268, as expected — the n265-n268 leaf map holds for 1965 only). 1965: header 'STANDARD TIMES (Corrected "
    "to September 1962)'. CORROBORATING WITNESS for the 'W. African Republic' label, now at image grade: List II 'W. African Repub.' "
    "(GMT) with NO footnote marker of any kind; the 'Comprises' footnote is ABSENT from the whole table (pp. 262-265 all read; the only "
    "List II footnotes in 1965 are *, ‡ and ¹, on summer time). 'Dahomey, Republic of' List I '... 01' (+1); 'Togo Republic' List II "
    "(same List II slot as Togoland (Fr.)); 'Central African Republic ... 01' List I (replacing 'French Equatorial Africa²', whose "
    "footnote is also gone). QUALIFICATION: 'W. African Repub.' is NOT in the same List II cell as 'French W. Africa' — the old entry "
    "stood alphabetically under F, the new one alphabetically last under W; the succession is by List II membership/content, not cell "
    "position, so the mop-235 'exact slot' wording is corrected (it holds for Togo Republic, not for the W. African Repub. entry). "
    "Guinea Republic and Mauritania were ALREADY separate List II entries in 1963/64 — continuities, not 1965 innovations. Niger, "
    "Senegal, Ivory Coast, Upper Volta and French Sudan are named NOWHERE in the 1965 table (all subsumed under the new label, if the "
    "label is the group successor, exactly paralleling Air Almanac 1964). Nigeria List I '... 01'; Liberia List III '00 44 30'.]")
append_note("src_mop228_proquest_french_studies_catalog",
    " [Mop-up-236 Pass C (2026-11-12): the ORIGINAL ProQuest catalog PDF now located and read verbatim "
    "(https://prod-about.proquest.com/globalassets/proquest/files/excel-files/french_studies_catalog.pdf, p. 86; Yumpu mirror "
    "agrees): 'Journal officiel du Dahomey* / 1894-1937, 1942, 1945-1950 & 1953-1955 / Benin / Includes Supplements 1953-1956 / 23 "
    "reels 35mm'. Same page also lists 'Journal Officiel / 1958 & 1961-1970 / Porto-Nova, Benin / Also available Dec. 1975-Dec. 1982 "
    "on 5 reels 35mm / 6 reels 35mm' and 'Journal officiel de la République du Dahomey* / 1963 - 1969 / Benin / 6 reels 35mm'. "
    "Coverage gaps in the 23-reel set: 1938-1941, 1943-1944, 1951-1952, and the 1956 main run (supplements only to 1956) — an adoption "
    "instrument dated in 1956 would NOT be in this set's main run. NO reel-by-reel list anywhere in the catalog entry, so 1946 = "
    "reels 20-21 stays unverified. CRL CROSS-CHECK (parent live-browser leg, 2026-11-12): CRL's corresponding film is 15 reels "
    "(rec. 942596, ACRPP 1969), holdings Aug 1894-1928 + 1949-Dec 1 1958 — ProQuest's 23 reels vs CRL's 15 reels is unresolved; the "
    "two sets are different filmings (do not conflate). The ProQuest '1963-1969, 6 reels' entry's span exactly matches CRL rec. 234607's "
    "filmed span (Dec 1, 1963-Nov 1969) — a probable-but-unverified identification for the République filming's reel count.]")
append_note("src_mop235_loc_dahomey_colonie_236048088",
    " [Mop-up-236 Pass C (2026-11-12): full MARCXML retrieved "
    "(https://lccn.loc.gov/2012217016/marcxml). CORRECTION: the record is the FULL 1948-1958 run — 'Issues for 1948-1958 have title: "
    "Journal officiel du Dahomey', semimonthly, Porto-Novo, ending '69. année, no 30 (3. déc. 1958)' — NOT 1956-58 only as prior notes "
    "framed it. Call number KQJ1.5 .B46, Law Library, 1 shelf copy (925: 'Acquire 1 shelf copy, LL policy default'); format print "
    "(v. ; 33 cm); no microform or digitised version on this record. NO 866 holdings field is present, so bound-holdings completeness "
    "for 1956-1958 CANNOT be confirmed from the record alone — a human consult in the Law Library reading room is the route. Continued "
    "by Journal officiel de la Republique du Dahomey (DLC) 77647306. search.catalog.loc.gov and guides.loc.gov both returned 403 in "
    "text tier (attempted once each, not retried). HathiTrust Bibliographic API: 0 records for LCCN 2012217016 (re-confirmed).]")
append_note("src_mop229_annuaire_bdl_gallica_serial",
    " [Mop-up-236 Pass A (2026-11-12): staged for the 1963/64/65 issues as the fully-independent third-witness candidate (French "
    "Bureau des Longitudes, Paris, Gauthier-Villars — no UK/US almanac-office involvement). BnF catalogue SRU (default schema; "
    "recordSchema=unimarc is rejected) returns the serial record cb343785544 ('Annuaire pour l'an …', 1796-1969, ISSN 0373-5117) with "
    "a Gallica /date link — digitisation confirmed at catalogue level; year-level coverage for 1963/64/65 NOT verifiable in text tier. "
    "SCOPE WARNING (IANA tz-list lead, Rob van Gent 2025-07-21): post-WWII Annuaire time-zone coverage is 'much reduced and limited "
    "to France and its colonies only' — Niger and Dahomey were independent from 1960, so the 1963-65 volumes may NOT list them at all; "
    "the leg must first establish whether West African states are covered, and a confirmed absence closes the candidate as a negative. "
    "Parent live-browser leg (2026-11-12 10:25-10:29 UTC): Gallica /date page BLOCKED on the single permitted attempt (Cloudflare Ray "
    "ID a594db5cee6e3498, 8th consecutive Gallica block) — year-level digitisation still unknown. The 1960/1961 per-year arks "
    "(src_annuaire_bdl_1960_1961) and the 1962 contents confirmation (src_mop231_cnum_annuaire_1962, 'temps legaux et fuseaux "
    "horaires' section) exist; no 1963-65 per-year arks found.]")
append_note("src_dahomey_jo_microfilm",
    " [Mop-up-236 Pass C + parent live-browser CRL leg (2026-11-12): ProQuest 23-reel coverage nailed down verbatim from the original "
    "catalog PDF (p. 86): 1894-1937, 1942, 1945-1950 & 1953-1955, supplements 1953-1956, 23 reels — but NO reel-to-year map, so MSU "
    "'1946 = reels 20-21' stays unverified and the ProQuest set must NOT be recorded as covering 1956 (main run ends 1955). CRL "
    "cross-check: CRL's film is 15 reels (rec. 942596), holdings Aug 1894-1928 + 1949-Dec 1 1958 — the two sets are different filmings. "
    "The 'Journal Officiel 1958 & 1961-1970, 6 reels' entry's origin is traced: it is a ProQuest catalog listing (p. 86), NOT a CRL "
    "record — CRL has no such record (searched). Its identity vs CRL MF-2519 (rec. 234607) is still unresolved; the ProQuest "
    "'1963-1969, 6 reels' entry is a candidate for the same filming (span match Dec 1, 1963-Nov 1969), unverified. See "
    "src_mop228_proquest_french_studies_catalog note.]")
append_note("src_mop232_crl_catalog_fog",
    " [Mop-up-236 parent live-browser leg (2026-11-12 10:15-10:22 UTC): rec. 234607 (République, MF-2519, holdings Dec 4 1958-Dec 15 "
    "1968) and rec. 869630 (JORN, FOG MF-235 [v.26-28] 1959-1961; v.29-54 1962-1987) RETRIED — BOTH confirmed to have NO Items section: "
    "the absence is STRUCTURAL, not a load failure (MARCXML has no 852/866 or item fields on either; pages show only Details / Browse "
    "Subjects / Statistics). NO reel count for either filming; JORN reel-to-year mapping stays unknown. Searches found NO CRL record "
    "matching the '1958 & 1961-1970, 6 reels' set (Title + '6 microfilm reels': 0 records; '1961-1970': only the Togo record 1318334). "
    "Reel counts actually in the Dahomey/Benin family at CRL: 15 (942596), 11 (375452, NYPL), 5 (1445023, NYPL). WorldCat fallback: "
    "OCLC 551681740 'Unable to find libraries on WorldCat with this item'; OCLC 556248186 '9 editions in 41 libraries' incl. CRL "
    "(full holdings behind sign-in). New detail: rec. 234607 shows 'Latest issue consuilted: 27e année, no 1 (Jan. 1, 1970)' (typo as "
    "displayed); the MF-2519 r.19/1967 item row on rec. 942596 suggests MF-2519 reels are numbered across the title family.]")
append_note("src_mop235_loc_dahomey_rep_microfilm_5962875",
    " [Mop-up-236 Pass B (2026-11-12): re-extracted verbatim from id.loc.gov BIBFRAME instance 11231607 — repro note gives NO reel "
    "count ('Microfilm. Washington, D.C. : Library of Congress, Photoduplication Service. microfilm reels ; 35 mm.'); desc. based on "
    "73. année, no 1 (1. janv. 1962); provision 19XX/1975. The ProQuest catalog's 'Journal officiel de la République du Dahomey* / "
    "1963 - 1969 / Benin / 6 reels 35mm' entry (p. 86) is a CANDIDATE for the same filming as CRL rec. 234607 (MF-2519, filmed Dec 1, "
    "1963-Nov 1969 — an exact span match) — unverified; do not merge on this evidence. This LoC film (OCLC 5962875) is a separate "
    "filming from the NYPL 11-reel film (OCLC 4590694) and from CRL MF-2519.]")
append_note("src_mop235_loc_dahomey_rep_print_2479508",
    " [Mop-up-236 Pass B (2026-11-12): re-extracted verbatim from id.loc.gov BIBFRAME instance 11201719 — print, 18 volumes, '69. "
    "année, no 31-86. année, no 26; 6 déc. 1958-15 nov. 1975'; 'Also issued on microfilm.' The ProQuest generic entry 'Journal Officiel "
    "/ 1958 & 1961-1970 / Porto-Nova / 6 reels' (p. 86) remains of unresolved identity vs this print run and vs CRL MF-2519 — do not "
    "merge on this evidence. See src_mop228_proquest_french_studies_catalog note.]")
append_note("src_mop235_loc_dahomey_rep_nypl_4590694",
    " [Mop-up-236 Pass B (2026-11-12): re-extracted verbatim from id.loc.gov BIBFRAME instance 11201322 — NYPL microfilm, 11 reels, "
    "1962-1978. This is the FOG MF-165 filming (CRL rec. 375452, holdings v.80-86 no. 26 1969-Nov 15 1975). It is a DIFFERENT set from "
    "both ProQuest 6-reel entries ('1963-1969, 6 reels' and the generic '1958 & 1961-1970, 6 reels') — different reel counts and spans; "
    "do not conflate.]")
append_note("src_bnf_jo_dahomey_colonie_title",
    " [Mop-up-236 Pass C (2026-11-12): holdings extracted from the catalogue page (BnF SRU + HTML): 3 exemplaires — digitised part "
    "NUMP-20366 ('Consulter en ligne', span unstated, not fetched); microfilm MFILM FOL-LC12-352 <1894-1948>; print FOL-LC12-352 "
    "<1894-1948> (Tolbiac, Rez-de-jardin, magasin). BnF print AND microfilm therefore cover 1894-1948 in full — the 1946 window is "
    "on BnF print too, a second route besides the ProQuest set. Title drops 'et dépendances' (WorldCat OCLC 11559308 includes it); same "
    "serial or title variant — NOT proven identical, do not merge.]")
append_note("src_msu_libguide_africana_microform",
    " [Mop-up-236 Pass C (2026-11-12): re-read in full via the c.php URL (crawled 2026-11-12 10:18 UTC) — Benin entry unchanged: "
    "'Dahomey. Journal officiel de la Republique du Dahomey. 7036 Microfilm (1894-1955)'. NO reel count and NO reel list on that page. "
    "NO Niger entry anywhere on the page — MSU's Africana microform periodical list holds no JORN film (negative). MSU folio record "
    "folio.in00001205025 bot-blocked (HTTP 403, 'The catalog is currently unavailable') — reel list still unknown. Note: MSU record "
    "7036's span (1894-1955) matches the ProQuest 23-reel set's span, but MSU-set = ProQuest-set is unproven.]")
append_note("src_mop231_bnf_catalogue_jorn",
    " [Mop-up-236 Pass B (2026-11-12): re-verified via BnF catalogue SRU (full UNIMARC, marcxchange) — record cb328020893, FRBNF32802089, "
    "ISSN 1729-6358 (matches CRL rec. 869630 exactly — same serial confirmed). Holdings field 955: '1959-1977 ; 1996-2001'; frequency "
    "history field 326: 'Mensuel 1959-novembre 1960; hebdomadaire décembre 1960-1961; bimensuel 1962-'. Shelfmark FOL-O3W-149, Tolbiac - "
    "Rez de Jardin - Droit, économie, politique - Magasin. PRINT holdings 1959-1977 cover the ENTIRE western-Niger bracket window "
    "(1962-01, ...] — a human at BnF can read the 1962-1963 issues directly for the GMT->+1 instrument (new best route; the CRL FOG "
    "MF-235 reel mapping is still unknown). NO microfilm holding on this record, NO digitised (856) link. IMPRINT CONFLICT: BnF field "
    "210 says 'Niamey, Imprimerie générale du Niger, 1959-' while LoC instance 11736316 dates the Niamey imprint from 1963 and WorldCat "
    "OCLC 556248186 gives the Porto-Novo imprint — early issues were printed in Porto-Novo; the exact imprint-change year is unresolved "
    "between the records (1959 vs 1963).]")
append_note("src_mop231_loc_catalog_jorn",
    " [Mop-up-236 Pass B (2026-11-12): LoC BIBFRAME instance 11736316 verified (LCCN sn 89028605, OCLC ocm20709075) — JORN PRINT "
    "record. Desc. based on: 26e année, no 1 (1er janv. 1959); title from caption; latest consulted 71. année, no 1 (1er janv. 2004). "
    "Instance note: 'Published: Niamey : Impr. générale du Niger, 1963-<1964>; Niamey : Impr. nationale du Niger, <1987>- ; for "
    "<1995-2006>: Direction du Journal officiel.' Imprint moved Porto-Novo -> Niamey; LoC dates the Niamey imprint from 1963, BnF from "
    "1959 (see src_mop231_bnf_catalogue_jorn note) — unresolved. Bound holdings start at année 28:no.27 (1961-07-08) per the earlier "
    "live-browser read, so LoC holds no 1959-60 issues; BnF print FOL-O3W-149 (1959-1977) is the fuller route.]")

# ---------------------------------------------------------------- 3. Followup annotations + new items
fu = prog["followups"]["items"]

def annotate(key, text):
    assert key in fu, key
    fu[key]["detail"] = fu[key].get("detail", "") + " " + text

annotate("mop235-bna-636465-page-image",
    "[Mop-up-236, 2026-11-12: WORKED — all 12 page images read visually in the live browser (10:15-10:19 UTC), no failures. "
    "CONFIRMED: headers Oct 1960 / Oct 1961 / Sept 1962; Dahomey List I +1 in all three ('Dahomey (French West Africa)' 1963/64; "
    "'Dahomey, Republic of' 1965); 1963/64 List II 'French W. Africa' + footnote 3 verbatim ('Comprises : Ivory Coast, Niger, Senegal, "
    "French Sudan and Upper Volta; for Dahomey see List I.' — Niger named); 1965 List II 'W. African Repub.' with NO footnote marker and "
    "NO composition footnote anywhere in the table; companion renamings 'Togo Republic', 'Central African Republic', 'Dahomey, Republic "
    "of'; Nigeria +1 and Liberia -00:44:30 in all three. LEAF-MAP CORRECTION: n265-n268 holds for 1965 ONLY — 1963/64 are off by TWO "
    "leaves (leaf n265 = printed p.260 EXPLANATION, so p.262=n267, p.263=n268, p.264=n269, p.265=n270). FOOTNOTE-MARKER CORRECTION: 1963/64 "
    "marker is superscript 3, not '*' as mop-235 Pass B transcribed from OCR. 'EXACT SLOT' QUALIFIED: 'W. African Repub.' succeeds by "
    "List II membership/content, not cell position (alphabetical W vs F); the slot language holds for Togo Republic only. Guinea Republic / "
    "Mauritania were already separate List II entries in 1963/64 (continuities). Label verdict corroborated at image grade; label-change "
    "window stays (1961-10, 1962-09]. See src_nautical_almanac_1963/1964/1965 notes.]")
annotate("mop235-label-third-witness",
    "[Mop-up-236, 2026-11-12: WORKED, two of three candidates resolved. AMERICAN EPHEMERIS CLOSED AS A NEGATIVE (parent live-browser leg, "
    "10:25-10:29 UTC): the 1963/64/65 volumes contain NO standard-times table at all (contents pp. v read in full; 'Niger' 0 results, "
    "'Dahomey' 0 results in all three; 'Standard Time' hits are generic explanation text) — the IANA tz-list lead does not hold for the "
    "1963-65 volumes as printed. The 1964/65 title pages also show the work is a joint USNO / H.M. Nautical Almanac Office publication, "
    "so it would NOT have been a fully independent witness in any case. New sources src_american_ephemeris_1963/1964/1965 (notes carry "
    "the negative). ANNUAIRE STILL OPEN: Gallica /date page BLOCKED on the single permitted attempt (Cloudflare Ray ID a594db5cee6e3498, "
    "8th consecutive Gallica block) — year-level digitisation of the 1963/64/65 issues still unknown; scope warning stands (post-WWII "
    "coverage 'limited to France and its colonies only' — Niger/Dahomey may not appear at all). WHITAKER'S 1965 still human-borrow-only "
    "(new item mop236-whitakers-1965-borrow). The label verdict itself stands on the three joint-programme witnesses (BNA 1965, Air "
    "Almanac 1964, Air Almanac 1965).]")
annotate("mop235-jorn-reel-mapping",
    "[Mop-up-236, 2026-11-12: PARTIALLY WORKED — the reel mapping itself is STILL UNKNOWN (no reel count for the ACRPP 1971 / FOG MF-235 "
    "filming from any route: CRL rec. 869630 has NO Items section — structural, confirmed by the parent live-browser leg; OCLC 556248186 "
    "has NO LoC instance; WorldCat shows '9 editions in 41 libraries' incl. CRL but no reel data). NEW HUMAN ROUTE (Pass B, BnF SRU): "
    "BnF holds JORN in PRINT 1959-1977; 1996-2001, FOL-O3W-149, Tolbiac (record cb328020893, already registered as "
    "src_mop231_bnf_catalogue_jorn) — the 1962-1963 issues can be read directly for the GMT->+1 instrument, bypassing the reel question. "
    "OTHER JORN FILMINGS: NYPL 21 reels (OCLC 4346379, instance 11220859 — the only reel count for any JORN filming); LoC Microfilm "
    "Preservation Program film, no count (OCLC 58651958). The predecessor JO du Niger ACRPP film (1932-1958) is held by LoC — not JORN. "
    "New sources src_mop236_loc_jorn_nypl_21reel, src_mop236_loc_jorn_loc_film, src_mop236_loc_jo_niger_acrpp. Bracket unchanged "
    "(1962-01, ...].]")
annotate("mop235-crl-republique-reel-count",
    "[Mop-up-236, 2026-11-12: PARTIALLY WORKED — the CRL reel count is STILL UNKNOWN (rec. 234607 has NO Items section — structural, "
    "confirmed by the parent live-browser leg and by MARCXML; the 533 gives no reel number). 6-REEL ENTRY ORIGIN TRACED (Passes B + C): "
    "it is a ProQuest catalog listing (French & Francophone Studies Catalog, p. 86) — 'Journal Officiel 1958 & 1961-1970 Porto-Nova, "
    "Benin ... 6 reels 35mm', a third Benin offering distinct from the 23-reel Dahomey set and the 'République du Dahomey 1963-1969, 6 "
    "reels' entry; CRL has NO such record (searched). Identity vs CRL MF-2519 still unresolved (leading hypothesis: same filming; end "
    "dates differ 1968 vs 1970; ProQuest lists them as separate purchasable items — do not merge). The ProQuest '1963-1969, 6 reels' "
    "entry's span exactly matches CRL 234607's filmed span (Dec 1, 1963-Nov 1969) — a probable-but-unverified identification. THIRD "
    "FILMING FOUND (Pass B): BnF microfilm MICR D-10042, 1959-1970 (lac.), reel count unstated (record cb34467929r) — a human counting "
    "its reels is the cheapest identity test (new item mop236-micr-d-10042-reel-count). The ProQuest catalog was already registered as "
    "src_mop228_proquest_french_studies_catalog (mop-228) — Pass C's proposed source was a duplicate, not re-registered. New source "
    "src_mop236_bnf_jo_republique_dahomey_cb34467929r.]")
annotate("mop223-western-niger-plus1",
    "[Mop-up-236, 2026-11-12: Bracket UNCHANGED (1962-01, ...]. NEW HUMAN ROUTE: BnF holds JORN in PRINT 1959-1977 (FOL-O3W-149, "
    "Tolbiac) — the 1962-1963 issues can be read directly for the GMT->+1 instrument (see mop235-jorn-reel-mapping annotation). BNA "
    "1963/64/65 page images re-confirm Niger at GMT as of Oct 1960 / Oct 1961 / Sept 1962 (1963/64 via the footnote-3 group; 1965 via "
    "the established 'W. African Repub.' label). The 1964 Air Almanac witnesses Niger at GMT as of Jan 1963 via the group label; the 1965 "
    "Air Almanac as of Dec 1963. All later than the Jan-1962 lower bound, so no bracket move. niamey-ne 1960 row stays DISPUTED. CRL FOG "
    "MF-235 reel mapping still unknown; WorldCat shows 41 libraries hold JORN editions (ILL route).]")
annotate("mop223-dahomey-plus1-adoption",
    "[Mop-up-236, 2026-11-12: Bracket UNCHANGED (1954-12, 1956-12]. NEW BEST ROUTE: BnF print FOL-LC12-352 covers JO Dahomey 1948-1958 "
    "IN FULL (record cb42355727g) — the entire bracket is readable on BnF print at Tolbiac, including a 1956 adoption (new item "
    "mop236-bnf-fol-lc12-352-read). The ProQuest 23-reel set's main run ends 1955 (supplements to 1956), so it is NOT the route for a "
    "1956 adoption; its coverage is now nailed down verbatim (1894-1937, 1942, 1945-1950 & 1953-1955) with NO reel-to-year map, so MSU "
    "'1946 = reels 20-21' stays unverified. Digitised NUMP-2377 exists, span unstated (prior record: 1951-1953 only — Gallica date-browse "
    "check staged as item mop236-gallica-nump-2377-span). LoC record LCCN 2012217016 corrected: it is the FULL 1948-1958 run (KQJ1.5 "
    ".B46, 1 shelf copy, Law Library), not 1956-58 only; bound-holdings completeness for 1956-58 unverified (no 866 field). BNA 1963/64/65 "
    "page images re-confirm Dahomey +1 as corrected to Oct 1960 / Oct 1961 / Sept 1962 — later confirmations only, inside the bracket.]")
annotate("mop224-dahomey-reel-mapping",
    "[Mop-up-236, 2026-11-12: ProQuest 23-reel coverage nailed down verbatim from the original catalog PDF (p. 86): 1894-1937, 1942, "
    "1945-1950 & 1953-1955, supplements 1953-1956, 23 reels — but NO reel-to-year map exists in the catalog, so MSU '1946 = reels 20-21' "
    "stays unverified (it remains an arithmetic estimate: 54 year-volumes / 23 reels, 1946 the 47th volume). The ProQuest set and the CRL "
    "15-reel MF-2519 set are DIFFERENT filmings (do not conflate). The MSU folio record (folio.in00001205025) is bot-blocked (403) and "
    "its reel list is still unknown; the LibGuides line ('7036 Microfilm (1894-1955)') was re-verified with no reel list. BnF print "
    "FOL-LC12-352 (1894-1948) + microfilm (1894-1948) is a second route for the 1946 window. See src_mop228_proquest_french_studies_catalog "
    "note.]")
annotate("mop234-crl-fog-catalog-leg",
    "[Mop-up-236, 2026-11-12: RETRY DONE (parent live-browser leg, 10:15-10:22 UTC) — rec. 234607 and rec. 869630 BOTH confirmed to have "
    "NO Items section, and the absence is STRUCTURAL (MARCXML has no 852/866 or item fields on either record; pages show only Details / "
    "Browse Subjects / Statistics). The CRL route for reel counts is exhausted at the catalogue level; only the physical film (ILL / "
    "reading room) or a reel guide can settle it. Searches confirmed no CRL record matches the '1958 & 1961-1970, 6 reels' set. New "
    "details: rec. 234607 'Latest issue consuilted: 27e année, no 1 (Jan. 1, 1970)' (typo as displayed); MF-2519 r.19/1967 item row suggests "
    "MF-2519 reels are numbered across the title family. See src_mop232_crl_catalog_fog note.]")

fu["mop235-bna-636465-page-image"]["status"] = "worked-mop-up-236"
fu["mop235-label-third-witness"]["status"] = "worked-mop-up-236"
fu["mop235-jorn-reel-mapping"]["status"] = "worked-mop-up-236"
fu["mop235-crl-republique-reel-count"]["status"] = "worked-mop-up-236"

NEW_FU = {
    "mop236-whitakers-1965-borrow": {
        "status": "open",
        "detail": "[Mop-up-236, 2026-11-12] Whitaker's Almanack 1965 — human-borrow-only leg (archive.org item whitakersalmanac0000jose_i3l4 is "
        "access-restricted, djvu.txt download HTTP 401). Borrow the 1965 volume (J. Whitaker & Sons Ltd) and turn to the STANDARD TIME table "
        "(pp. 142-143 in the 1961 edition; confirm the 1965 pagination from the contents/index). The 1961 series check is done firsthand "
        "(Mop-up-236 Pass A): the table exists, Dahomey is at +1 (Mid-European group), several West African states are at GMT by name — "
        "but NIGER IS NOT NAMED in it (nor Senegal, Upper Volta, French Sudan). The 1965 reader must report Niger presence-or-absence "
        "explicitly (absence is a finding, not a failure), the exact Dahomey/Togo wording, and whether any group label for the former French "
        "West Africa appears. Whitaker's is fully independent (commercial British almanac) — the cleanest third witness if it names the label.",
    },
    "mop236-annuaire-gallica-1963-65": {
        "status": "open",
        "detail": "[Mop-up-236, 2026-11-12] Annuaire du Bureau des Longitudes 1963/64/65 via Gallica /date (ark cb343785544/date) — retry only on a "
        "changed condition. BLOCKED 8th consecutive run (Cloudflare Ray ID a594db5cee6e3498, 2026-11-12 10:25-10:29 UTC, single permitted "
        "attempt, no retry). Year-level digitisation of the 1963/64/65 issues is still unknown. FIRST establish whether West African states "
        "are covered at all post-1960 (IANA-list scope warning: post-WWII coverage 'limited to France and its colonies only'); a confirmed "
        "absence of West Africa coverage closes the candidate as a negative for this label question. The 1962 edition is confirmed to carry a "
        "'temps legaux et fuseaux horaires' section (src_mop231_cnum_annuaire_1962); the 1960/1961 per-year arks are known "
        "(src_annuaire_bdl_1960_1961); no 1963-65 per-year arks found. Fully independent witness if it names the label.",
    },
    "mop236-bnf-jorn-print-read": {
        "status": "open",
        "detail": "[Mop-up-236, 2026-11-12] BnF HUMAN leg (highest value for the western-Niger bracket): JORN print FOL-O3W-149, Tolbiac, "
        "holdings 1959-1977; 1996-2001 (record cb328020893, ISSN 1729-6358 — same serial as CRL FOG MF-235, confirmed). Read the 1962-1963 "
        "issues for the GMT->+1 instrument (bracket (1962-01, ...]). Frequency: monthly 1959-Nov 1960, weekly Dec 1960-1961, twice-monthly "
        "1962-. Imprint note: BnF dates the Niamey imprint from 1959, LoC from 1963 (Porto-Novo earliest) — unresolved. LoC print "
        "(KSZ1.5 .N54) bound holdings start 1961-07-08, so LoC holds no 1959-60 issues; BnF is the fuller route.",
    },
    "mop236-bnf-fol-lc12-352-read": {
        "status": "open",
        "detail": "[Mop-up-236, 2026-11-12] BnF HUMAN leg (best route for the Dahomey +1 bracket): JO Dahomey print FOL-LC12-352, Tolbiac, "
        "1948-1958 in full (record cb42355727g) — reserve and read the 1955-1956 issues for the +1 adoption instrument. It is the only "
        "route verified this run that covers the full (1954-12, 1956-12] bracket including a 1956 adoption; the ProQuest set's main run ends "
        "1955 (supplements to 1956). The same call number on microfilm (MFILM FOL-LC12-352) covers 1948-1955 only. The 1946 window is also "
        "on this call number for 1894-1948 (record cb328020595).",
    },
    "mop236-gallica-nump-2377-span": {
        "status": "open",
        "detail": "[Mop-up-236, 2026-11-12] Gallica date-browse check for NUMP-2377 (JO Dahomey digitised part, record cb42355727g): open "
        "https://gallica.bnf.fr/ark:/12148/cb42355727g/date and record which years are actually digitised. Prior record says Gallica holds JO du "
        "Dahomey 1951-1953 only — if 1955-1956 is digitised, the +1 instrument may be readable without a reading-room visit. Same for "
        "NUMP-20366 (1894-1948 record cb328020595) for the 1946 window. Gallica is Cloudflare-blocked 8 runs running; this is a new Gallica "
        "URL (not the blocked map ark), so one live-browser attempt is legitimate — record the Ray ID and stop if blocked.",
    },
    "mop236-micr-d-10042-reel-count": {
        "status": "open",
        "detail": "[Mop-up-236, 2026-11-12] BnF HUMAN leg (cheapest test of the 6-reel-entry identity): count the reels of République microfilm "
        "MICR D-10042 (1959-1970, lac.), Tolbiac (record cb34467929r) and check its reel labels. 6 reels would be suggestive of identity "
        "with the ProQuest generic entry ('Journal Officiel 1958 & 1961-1970, 6 reels') or the ProQuest '1963-1969, 6 reels' entry; any other "
        "count refutes it. Its span (1959-1970) sits between CRL MF-2519 holdings (1958-1968) and the ProQuest generic span (1958 & 1961-1970).",
    },
    "mop236-nypl-yumpu-93": {
        "status": "open",
        "detail": "[Mop-up-236, 2026-11-12] Two small live-browser legs, both blocked/timed-out in text tier (do not re-attempt in text tier). (1) "
        "NYPL research catalog: find the bibs for the JORN 21-reel film (OCLC 4346379) and the République 11-reel film (OCLC 4590694) and "
        "record their 'Library has' enumeration — NYPL sometimes lists reel-level holdings. (2) ProQuest catalog p. 93 (Yumpu /93, HTTP 403 "
        "in text tier): open the Yumpu doc at /93 (catalog pp. 92-93) and check whether a Niger / JORN entry exists and what reel count it "
        "carries (pp. 88-91 verified this run contain NO Niger entry).",
    },
}
for k, v in NEW_FU.items():
    assert k not in fu, k
    fu[k] = v
prog["followups"]["date"] = "2026-11-12"
prog["followups"]["pass"] = "mop-up-236"

# ---------------------------------------------------------------- 4. research_progress.json completed[] + lock clear
prog["completed"].append({
    "id": "mop-up-236",
    "date": "2026-11-12",
    "summary": "Mop-up-236 (mop-235 AOF follow-through) via coordinator + 3 research passes + 3 parent live-browser sessions, all primary/PD/facts-only. 819 cities (+0), 1949 sources (+9), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — BNA 1963/64/65 PAGE-IMAGE CONFIRMED (12/12 leaves): label verdict corroborated at image grade — 1963/64 'French W. Africa' + footnote 3 naming Niger; 1965 'W. African Repub.' un-footnoted, 'Comprises' footnote GONE, with 'Dahomey, Republic of' +1, 'Togo Republic', 'Central African Republic'. LEAF-MAP CORRECTION: n265-n268 holds for 1965 only; 1963/64 off by two leaves (p.262=n267). FOOTNOTE-MARKER CORRECTION: 1963/64 marker is superscript 3, not '*'. 'EXACT SLOT' QUALIFIED: succession is by List II membership, not cell position. HEADLINE — AMERICAN EPHEMERIS CLOSED AS A NEGATIVE: no standard-times table in 1963/64/65 (contents + zero-result full-text searches); also a joint USNO/H.M. publication, not fully independent. HEADLINE — CRL RETRY: rec. 234607 + rec. 869630 have NO Items section (structural — MARCXML has no 852/866 fields); reel counts still unknown. HEADLINE — 6-REEL ENTRY ORIGIN TRACED to the ProQuest catalog (p. 86); identity vs CRL MF-2519 still unresolved (ProQuest '1963-1969, 6 reels' span exactly matches CRL 234607's filmed span — probable-but-unverified). HEADLINE — NEW HUMAN ROUTES: BnF JORN print 1959-1977 (FOL-O3W-149) and BnF JO Dahomey print 1948-1958 (FOL-LC12-352) cover the full open windows; BnF third République microfilm MICR D-10042 (1959-1970, lac.) found. ProQuest 23-reel coverage nailed down verbatim (1894-1937, 1942, 1945-1950 & 1953-1955; no reel map; MSU '1946 = reels 20-21' unverified). NYPL JORN film = 21 reels (only JORN reel count anywhere). LoC LCCN 2012217016 corrected: full 1948-1958 run, not 1956-58 only. OCLC 11559308 correction (genuine WorldCat record; id.loc.gov instance 11559308 is a Magritte photograph — namespace collision). HathiTrust Bibliographic API via curl now 403 (use browser.open). Gallica blocked 8th run (Ray ID a594db5cee6e3498). DUPLICATES CAUGHT: ProQuest catalog, Annuaire serial, BnF JORN, LoC JORN print, BnF colonie cb328020595, MSU LibGuide, LoC 11231607 — notes appended, not re-registered. Brackets unchanged: Dahomey (1954-12, 1956-12]; western Niger (1962-01, ...]; French Sudan (1937-04-03, 1956-02-25]. Next legs (mop-237): Whitaker's 1965 borrow; Annuaire Gallica retry on a changed condition; BnF JORN print read (FOL-O3W-149, 1962-63); BnF FOL-LC12-352 read (1955-56); Gallica NUMP-2377 span check; MICR D-10042 reel count; NYPL + ProQuest p. 93. Findings: hidden_files/mop236-{A,B,C}-findings.json, mop236-browser-{bna,crl,ae-annuaire}.json; encoder: tools/mop236_encode.py.",
})
prog["current"] = None
if "current_started_at" in prog:
    del prog["current_started_at"]

# ---------------------------------------------------------------- 5. Write back (cities untouched — assert no diff)
assert cities == cities_before, "cities.json changed unexpectedly"
assert reg != reg_before
json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
open(REG, "a").write("\n")
json.dump(prog, open(PROG, "w"), indent=1, ensure_ascii=False)
open(PROG, "a").write("\n")

after_sources = len(json.load(open(REG)))
assert after_sources == 1949, after_sources
after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
assert after_keys == 820 and after_cities == 819, (after_keys, after_cities)
print(f"OK: cities 819->{after_cities} (+0), sources {n_reg_before}->{after_sources} (+9)")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.277.0] - 2026-11-12

Mop-up-236 (mop-235 AOF follow-through) via coordinator + 3 research passes + 3 parent live-browser sessions, all primary/PD/facts-only. 819 cities (+0), 1949 sources (+9), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — BNA 1963/64/65 PAGE-IMAGE CONFIRMED (12/12 leaves, no failures): the 'W. African Republic' label verdict is corroborated at image grade — 1963/64 List II 'French W. Africa' + footnote 3 verbatim ('Comprises : Ivory Coast, Niger, Senegal, French Sudan and Upper Volta; for Dahomey see List I.' — Niger named); 1965 List II 'W. African Repub.' with NO footnote marker and NO composition footnote anywhere in the table, alongside 'Dahomey, Republic of' List I +1, 'Togo Republic' and 'Central African Republic'. Headers confirmed (Oct 1960 / Oct 1961 / Sept 1962); Nigeria +1 and Liberia -00:44:30 in all three. LEAF-MAP CORRECTION: n265-n268 holds for 1965 ONLY — 1963/64 are off by two leaves (leaf n265 is printed p.260 EXPLANATION, so p.262=n267, p.263=n268, p.264=n269, p.265=n270). FOOTNOTE-MARKER CORRECTION: the 1963/64 marker is superscript 3, not '*' as mop-235 Pass B transcribed from OCR. 'EXACT SLOT' QUALIFIED: 'W. African Repub.' succeeds by List II membership/content, not cell position (alphabetical W vs F); the slot language holds for Togo Republic only. Guinea Republic / Mauritania were already separate List II entries in 1963/64 (continuities, not 1965 innovations). HEADLINE — AMERICAN EPHEMERIS CLOSED AS A NEGATIVE: The American Ephemeris and Nautical Almanac 1963/64/65 contain NO standard-times table at all (contents pages read in full; 'Niger' 0 results, 'Dahomey' 0 results in all three volumes; 'Standard Time' hits are generic explanation text) — the IANA tz-list lead does not hold for the 1963-65 volumes as printed. The 1964/65 title pages also show the work is a joint USNO / H.M. Nautical Almanac Office publication, so it would not have been a fully independent witness in any case. HEADLINE — CRL RETRY: rec. 234607 (République, MF-2519) and rec. 869630 (JORN, FOG MF-235) BOTH confirmed to have NO Items section — structural, not a load failure (MARCXML has no 852/866 or item fields on either). NO reel count for either filming; JORN reel-to-year mapping stays unknown. No CRL record matches the '1958 & 1961-1970, 6 reels' set. WorldCat fallback: OCLC 551681740 shows NO libraries; OCLC 556248186 shows 9 editions in 41 libraries incl. CRL (full holdings behind sign-in). HEADLINE — 6-REEL ENTRY ORIGIN TRACED to the ProQuest French & Francophone Studies Catalog (p. 86): 'Journal Officiel 1958 & 1961-1970 Porto-Nova, Benin ... 6 reels 35mm', a third Benin offering distinct from the 23-reel Dahomey set and the 'République du Dahomey 1963-1969, 6 reels' entry. Identity vs CRL MF-2519 still unresolved (leading hypothesis: same filming; end dates differ 1968 vs 1970; ProQuest lists them as separate purchasable items — do not merge). The ProQuest '1963-1969, 6 reels' entry's span exactly matches CRL 234607's filmed span (Dec 1, 1963-Nov 1969) — a probable-but-unverified identification. HEADLINE — NEW HUMAN ROUTES: BnF holds JORN in PRINT 1959-1977 (FOL-O3W-149, Tolbiac, record cb328020893) — the 1962-1963 issues can be read directly for the western-Niger GMT->+1 instrument, bypassing the reel question; and JO Dahomey print FOL-LC12-352 covers 1948-1958 IN FULL (record cb42355727g) — the entire Dahomey +1 bracket is readable on BnF print, including a 1956 adoption (the ProQuest main run ends 1955). A THIRD République microfilm was found: BnF MICR D-10042, 1959-1970 (lac.), reel count unstated (record cb34467929r) — a human counting its reels is the cheapest 6-reel identity test. ProQuest 23-reel coverage nailed down verbatim from the original catalog PDF (1894-1937, 1942, 1945-1950 & 1953-1955, supplements 1953-1956, 23 reels; NO reel-to-year map — MSU '1946 = reels 20-21' stays unverified). NYPL JORN film = 21 reels (OCLC 4346379) — the only reel count for any JORN filming. LoC LCCN 2012217016 CORRECTED: the record is the FULL 1948-1958 run (KQJ1.5 .B46, 1 shelf copy, Law Library), not 1956-58 only; bound-holdings completeness for 1956-58 unverified (no 866 field). OCLC 11559308 CORRECTION: it IS a genuine WorldCat gazette record — the id.loc.gov instance 11559308 is an unrelated Magritte photograph (namespace collision). HathiTrust Bibliographic API via curl now returns HTTP 403 Cloudflare (new since mop-235-C) — use browser.open for this API from now on. Gallica blocked 8th consecutive run (Ray ID a594db5cee6e3498, Annuaire /date page). DUPLICATES CAUGHT (notes appended, not re-registered): ProQuest catalog (src_mop228_proquest_french_studies_catalog), Annuaire serial ark (src_mop229_annuaire_bdl_gallica_serial), BnF JORN (src_mop231_bnf_catalogue_jorn), LoC JORN print (src_mop231_loc_catalog_jorn), BnF colonie cb328020595 (src_bnf_jo_dahomey_colonie_title), MSU LibGuide (src_msu_libguide_africana_microform), LoC République microfilm 11231607 (already registered mop-235-C). Brackets unchanged: Dahomey (1954-12, 1956-12]; western Niger (1962-01, ...]; French Sudan (1937-04-03, 1956-02-25]. Next legs (mop-237): Whitaker's Almanack 1965 human borrow; Annuaire Gallica retry only on a changed condition; BnF JORN print read (FOL-O3W-149, 1962-63); BnF FOL-LC12-352 read (1955-56); Gallica NUMP-2377 digitised-span check; MICR D-10042 reel count; NYPL bibs + ProQuest catalog p. 93 JORN check. Findings: hidden_files/mop236-{A,B,C}-findings.json, mop236-browser-{bna,crl,ae-annuaire}.json; encoder: tools/mop236_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.276.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.277.0 prepended")
