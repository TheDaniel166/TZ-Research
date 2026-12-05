#!/usr/bin/env python3
"""Mop-up-235 encoder (mop-234 AOF follow-through, 2026-11-12).

Headline: 'W. African Republic' label ESTABLISHED; BNA 1960/61/62
page-image confirmed; CRL Dahomey/JORN film verified live; 1912 AOF
time-zone map found digitised (BnF catalogue record).

- Label question (mop234-air-almanac-1964-wafrican-republic): ESTABLISHED
  per the two-publication rule. BNA 1965 (table corrected Sept 1962)
  uses 'W. African Repub.' in List II (GMT) in the exact slot 'French W.
  Africa' held in BNA 1963/64, with identical companion renamings
  (Dahomey Republic +1, Togo Republic, Central African Republic) --
  corroborating Air Almanac 1964 (corrected Jan 1963). Air Almanac 1965
  (corrected Dec 1963, read firsthand from HathiTrust page images this
  run, pp. A-20 to A-23, scans 270-273) is a THIRD witness: 'W. African
  Republic' List II GMT, Dahomey Republic +1, Niger named nowhere in the
  volume. Consequence: the 1964 Air Almanac DOES witness Niger at GMT as
  of Jan 1963 via the group label (mop-234's 'NOT a GMT witness by name'
  caution is superseded as a matter of label identification -- the volume
  affirms it via the label, not by name). NO bracket moves: western Niger
  stays (1962-01, ...] (1963 Air Almanac already names Niger at GMT as
  of Jan 1962); Dahomey stays (1954-12, 1956-12]. Caveat: all three
  witnesses come from the joint UK/US almanac programme, so the
  corroboration is within one programme, not from unrelated publishers.
- BNA 1960/61/62 page-image confirmation (mop234-bna-1960-61-62-page-
  image): all 12 leaves read visually. LEAF-MAP CORRECTION: the table is
  on leaves n265-n268 (p.262=n265, p.263=n266, p.264=n267, p.265=n268),
  NOT n266-n269 as Pass A mapped from djvu.xml. Dahomey +1 confirmed in
  all three ('Dahomey (French West Africa) ... 01'); footnote 2 verbatim
  in all three (1960 with French Guinea; 1961/62 without -- 'Guinea
  Republic' separate); Nigeria +1 recovered in all three (OCR loss);
  Liberia -00:44:30 in all three (1962 line IS present -- OCR loss, not
  omission). Correction dates confirmed: Dec 1957 / Dec 1958 / Dec 1959.
- CRL Catalog live-browser verification (mop234-crl-fog-catalog-leg):
  DONE. JO Dahomey MF-2519 reel mapping r.1-r.15 confirmed with record
  URLs (rec. 671574 r.1-r.10 1894-1928; rec. 1101065 r.11-r.15 1949/1953/
  1954-55/1953-56/1958; rec. 942596 15-reel ACRPP 1969 film, holdings
  Aug 1894-1928 + 1949-Dec 1 1958). République title: rec. 234607
  (MF-2519, holdings Dec 4 1958-Dec 15 1968, NO reel count, NO Items
  section) + rec. 375452 (FOG MF-165, NYPL 11 reels, holdings v.80-86
  no.26 1969-Nov 15 1975). JORN CONFIRMED: rec. 869630, FOG MF-235
  [v.26-28] 1959-1961; v.29-54 1962-1987, no reel count, no Items.
  CROSS-CHECK: ProQuest '23 reels' claim NOT confirmed by CRL -- CRL's
  film is 15 reels with neither 1929-1937, 1942 nor 1945-1950 holdings;
  the adjacent 'Journal Officiel 1958 & 1961-1970, 6 reels' entry has NO
  separate CRL record. Anomalous single item MF-2519 r.19 '1967'
  attached to rec. 942596 (holdings end Dec 1 1958) -- apparent
  mis-attachment, reported as catalogued.
- 1912 AOF time-zone map (mop234-jo-guinee-1912-map-ad): FOUND digitised.
  BnF catalogue record cb40674720g (SRU API, text tier): 'Carte des
  fuseaux horaires de l'Afrique occidentale française', Paris, Service
  géographique des colonies, [1912], 1:6,000,000, 1 sheet 60x44 cm,
  call nos. GE D-6686 / GE SH 19 PF 1 QUATER DIV 29 P 107 D, Gallica
  ark btv1b8445596b ('Document numérisé', IFN-8445596). CORRECTION: the
  map IMAGE was already read twice (mop-99 live-browser visual read +
  mop-222 second independent read, both confirming the ten city bands;
  encoded in mop-222, CHANGELOG 0.263.0) -- this run's contribution is
  the catalogue record + digitisation status, not a new reading. Gallica
  live-browser view attempted this run and BLOCKED (7th consecutive run;
  Cloudflare Ray ID a594111e0e09bf72, 2026-11-12 08:11 UTC) -- do not
  re-try without a changed condition.
- Pass C text tier: CRL Catalog behind AWS WAF JS challenge (HTTP 202)
  -- superseded by the parent live-browser leg, which passed the
  challenge. SUDOC SRU timed out (no PPN for the map). Four JO Dahomey
  OCLCs recovered via id.loc.gov BIBFRAME (236048088; 5962875; 4590694;
  2479508); HathiTrust 0 records for all four (confirmed negative).
  BnF SRU API (catalogue.bnf.fr/api/SRU) WORKS in text tier -- reusable.
- CORRECTIONS: (a) Pass C's brackets_unchanged carries the STALE
  western-Niger bracket (1960-11, ...]; the current bracket is
  (1962-01, ...] per mop-234 -- read the annotations, not Pass C's
  bracket list. (b) Pass A leaf map n266-n269 is off by one; the table
  is on leaves n265-n268 (browser leg). (c) The mop-234 staged Air
  Almanac 1965 table location (pp. A-18 to A-21) is wrong for the 1965
  volume: the table is on pp. A-20 to A-23 (scans 270-273); header
  'Corrected to December 1963', NOT January 1964. (d) The UArk CRL FOG
  scope blog Pass C proposed is already registered
  (src_mop230_uark_crl_gazettes) -- no duplicate. (e) Pass B's HathiTrust
  403 for Air Almanac 1965 is superseded: the live browser read the
  Cornell copy (coo.31924066181482) in full.
- Pending permission request approval 5e082ffc-47a2-4099-96ec-c2865e8a55f6
  (requested 2026-11-12 07:21 UTC, during Pass C; command unavailable in
  the record) still awaits a decision; no route outcome in this run
  depends on it.

This run encodes:
  - 8 new registry sources (BNA 1960; Air Almanac 1965; 1912 AOF map
    BnF catalogue + Gallica records; 4 LoC BIBFRAME instances, lead-only);
  - 8 registry note appends (BNA 1961/1962/1963/1964/1965; Air Almanac
    1964; ProQuest Dahomey microfilm; CRL FOG catalog);
  - followup annotations + 5 new followup items; 4 followup items marked
    worked-mop-up-235; research_progress.json completed[] + lock clear;
    CHANGELOG 0.276.0; ATTRIBUTIONS.md regenerated; validate.py afterwards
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
assert n_reg_before == 1932, n_reg_before
assert prog["current"] == "mop-up-235", prog["current"]

reg_before = copy.deepcopy(reg)
cities_before = copy.deepcopy(cities)

PD_BNA = "Public domain (U.S./U.K. government publication; joint USNO/HMSO edition)"
ATTR_BNA = "The Nautical Almanac (U.S. Naval Observatory / H.M. Nautical Almanac Office)"
PD_AIR = "Public domain (US government work; US Naval Observatory / US GPO)"
ATTR_AIR = "United States Naval Observatory / HathiTrust"
PD_MAP = "Public domain (1912 French government map)"
PD_LOC = "Public domain (official gazette); LoC BIBFRAME metadata"

# ---------------------------------------------------------------- 1. New sources
NEW = {
    "src_nautical_almanac_1960": {
        "id": "src_nautical_almanac_1960",
        "title": "The Nautical Almanac for the Year 1960, STANDARD TIMES (Corrected to December 1957), pp. 262-265",
        "url": "https://archive.org/details/nautical-almanac_1960",
        "license": PD_BNA,
        "attribution": ATTR_BNA,
        "note": "Mop-up-235 Pass A (2026-11-12, text tier) + parent live-browser page-image leg (2026-11-12 07:24-07:27 UTC): STANDARD TIMES table, printed pp. 262-265, 'Corrected to December 1957'. PAGE-IMAGE CONFIRMED: Dahomey (French West Africa) List I '... 01' (+1); List II 'French West Africa' with superscript 2; footnote 2 verbatim 'Comprises : French Guinea, Ivory Coast, Mauritania, Niger, Senegal, French Sudan and Upper Volta; for Dahomey see List I.' (Niger at GMT via the group); Togoland (French) List II GMT; Nigeria List I '... 01' (+1, recovers OCR loss); Liberia List III '00 44 30' (-00:44:30, OCR 'CO 44 30' = misread '00'). LEAF-MAP CORRECTION: the table is on leaves n265-n268 (p.262=n265, p.263=n266, p.264=n267, p.265=n268), NOT n266-n269 as Pass A mapped from djvu.xml. Consistent with the Dahomey bracket (1954-12, 1956-12] and the western-Niger bracket (1962-01, ...]; no bracket move.",
    },
    "src_air_almanac_1965": {
        "id": "src_air_almanac_1965",
        "title": "The Air Almanac for the Year 1965, January-April (HathiTrust coo.31924066181482)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=coo.31924066181482",
        "license": PD_AIR,
        "attribution": ATTR_AIR,
        "note": "Mop-up-235 parent live-browser leg (2026-11-12 07:26-07:32 UTC): STANDARD TIMES table, Appendix pp. A-20 to A-23 (scans 270-273) -- NOT pp. A-18 to A-21 as staged (A-18/A-19 are Symbols and Abbreviations; p. A-17 section 18 states 'Standard Times (pages A20-A23)'). Header 'STANDARD TIMES (Corrected to December 1963)' (NOT January 1964 as expected). THIRD WITNESS for the 'W. African Republic' label: List II p. A-22 'W. African Republic' (GMT, no footnote marker, no composition footnote), exactly as in the 1964 volume; Dahomey Republic List I p. A-20 '... 01' (+1); Guinea Republic, Mauritania, Togo Republic, Morocco List II GMT. NIGER NOT NAMED ANYWHERE IN THE VOLUME (full-text search 'Niger' = 'No results found'; N section p. A-21 runs Nicaragua -> Niue Island, no Niger nor Nigeria). Via the established label the volume witnesses Niger at GMT as of Dec 1963; no bracket moves (western Niger stays (1962-01, ...]). Catalogue: HathiTrust Record 000499262, OCLC 2257061; 336 scans; PD / Full view, Cornell (Google-digitized). A brief Cloudflare check on arrival cleared on its own.",
    },
    "src_mop235_aof_map_bnf_cb40674720g": {
        "id": "src_mop235_aof_map_bnf_cb40674720g",
        "title": "Carte des fuseaux horaires de l'Afrique occidentale française — BnF catalogue record cb40674720g",
        "url": "https://catalogue.bnf.fr/ark:/12148/cb40674720g",
        "license": PD_MAP + "; BnF catalogue metadata",
        "attribution": "Bibliothèque nationale de France",
        "note": "Mop-up-235 Pass C (2026-11-12): recovered via the BnF catalogue SRU API (catalogue.bnf.fr/api/SRU -- works in text tier; the HTML catalogue was domain-policy-blocked in mop-234-C). Title verbatim (field 200): 'Carte des fuseaux horaires de l'Afrique occidentale française [Document cartographique]'. Imprint (field 210): Paris, Service géographique des colonies, [1912]. Scale 1:6,000,000; 1 sheet, 60 x 44 cm. Call nos.: GE D-6686; GE SH 19 PF 1 QUATER DIV 29 P 107 D (Service hydrographique portfolio 1 QUATER, division 29, item 107 D -- Sénégambie et régions occidentales de l'Afrique). Subject: Afrique Occidentale Française (1895-1958). FRBNF406747200000005; IFN-8445596 ('Document numérisé'); field 856 Gallica link btv1b8445596b. This IS the map advertised in the JO Guinée 1912 back pages ('Prix 1 franc; par la poste, recommandé: 1 fr. 20'). NOTE: the map IMAGE was already read twice (mop-99 live-browser visual read + mop-222 second independent read, ten city bands; encoded mop-222, CHANGELOG 0.263.0) -- this run's contribution is the catalogue record + digitisation status, not a new reading. Gallica live-browser view attempted this run and BLOCKED (7th consecutive run; Cloudflare Ray ID a594111e0e09bf72, 2026-11-12 08:11 UTC).",
    },
    "src_mop235_aof_map_gallica_btv1b8445596b": {
        "id": "src_mop235_aof_map_gallica_btv1b8445596b",
        "title": "Carte des fuseaux horaires de l'Afrique occidentale française — Gallica digitised copy btv1b8445596b",
        "url": "https://gallica.bnf.fr/ark:/12148/btv1b8445596b",
        "license": PD_MAP + "; Gallica digitisation",
        "attribution": "Bibliothèque nationale de France / Gallica",
        "note": "LEAD ONLY — catalogue-grade evidence (BnF record cb40674720g field 856 + 'Document numérisé' holding IFN-8445596). The Gallica viewer was NOT reached this run (Cloudflare block, 7th consecutive run, Ray ID a594111e0e09bf72, 2026-11-12 08:11 UTC); the image, legend and zone boundaries were NOT re-read this run. The map image itself was already read in mop-99/mop-222 (ten city bands; see src_mop235_aof_map_bnf_cb40674720g note). Not mirrored on Wikimedia Commons (Commons API search for btv1b8445596b: 0 hits). SUDOC PPN not obtained (SUDOC SRU timed out in text tier).",
    },
    "src_mop235_loc_dahomey_colonie_236048088": {
        "id": "src_mop235_loc_dahomey_colonie_236048088",
        "title": "Journal officiel de la colonie du Dahomey — LoC BIBFRAME instance 17248444 (LCCN 2012217016, OCLC 236048088)",
        "url": "https://id.loc.gov/resources/instances/17248444",
        "license": PD_LOC,
        "attribution": "Library of Congress",
        "note": "LEAD ONLY — bibliographic verification for the CRL leg (Mop-up-235 Pass C, 2026-11-12, via id.loc.gov BIBFRAME). Extent 'v.'; provision 19XX/1958; 'Has special numbers and supplements.'; 'Description based on: 39. année, no 2 (15 janv. 1928); title from caption.' Publisher: Imprimerie, Porto-Novo, -1958. HathiTrust Bibliographic API: 0 records for this OCLC (confirmed negative -- no digitised copy). WorldCat title page corroborates title/format/publisher; holdings not exposed in text tier. No data ingested.",
    },
    "src_mop235_loc_dahomey_rep_microfilm_5962875": {
        "id": "src_mop235_loc_dahomey_rep_microfilm_5962875",
        "title": "Journal officiel de la République du Dahomey — LoC microfilm instance 11231607 (LCCN 79647260, OCLC 5962875)",
        "url": "https://id.loc.gov/resources/instances/11231607",
        "license": PD_LOC,
        "attribution": "Library of Congress",
        "note": "LEAD ONLY — bibliographic verification for the CRL leg (Mop-up-235 Pass C, 2026-11-12). 'Microfilm. Washington, D.C. : Library of Congress, Photoduplication Service. microfilm reels ; 35 mm.'; 'Description based on: 73. année, no 1 (1. janv. 1962).'; provision 19XX/1975. HathiTrust: 0 records (confirmed negative). Candidate for the adjacent 'Journal Officiel 1958 & 1961-1970 Porto-Novo, 6 reels' set -- UNVERIFIED; do not merge on this evidence. No data ingested.",
    },
    "src_mop235_loc_dahomey_rep_nypl_4590694": {
        "id": "src_mop235_loc_dahomey_rep_nypl_4590694",
        "title": "Journal officiel de la République du Dahomey — NYPL microfilm instance 11201322 (LCCN 76645279, OCLC 4590694)",
        "url": "https://id.loc.gov/resources/instances/11201322",
        "license": PD_LOC,
        "attribution": "Library of Congress",
        "note": "LEAD ONLY — bibliographic verification for the CRL leg (Mop-up-235 Pass C, 2026-11-12). 'Microfilm. New York : New York Public Library, 1962-1978. 11 microfilm reels ; 35 mm.'; provision 19XX/197X. This is the FOG MF-165 filming (CRL rec. 375452, holdings v.80-86 no. 26 1969-Nov 15 1975). HathiTrust: 0 records (confirmed negative). No data ingested.",
    },
    "src_mop235_loc_dahomey_rep_print_2479508": {
        "id": "src_mop235_loc_dahomey_rep_print_2479508",
        "title": "Journal officiel de la République du Dahomey — print instance 11201719 (LCCN 76645747, OCLC 2479508)",
        "url": "https://id.loc.gov/resources/instances/11201719",
        "license": PD_LOC,
        "attribution": "Library of Congress",
        "note": "LEAD ONLY — bibliographic verification for the CRL leg (Mop-up-235 Pass C, 2026-11-12). Print, 18 volumes; '69. année, no 31-86. année, no 26; 6 déc. 1958-15 nov. 1975.'; 'Also issued on microfilm.'; provision 1958/1975. Candidate for the adjacent 'Journal Officiel 1958 & 1961-1970 Porto-Novo, 6 reels' set -- UNVERIFIED; do not merge on this evidence. HathiTrust: 0 records (confirmed negative). No data ingested.",
    },
}
for k, v in NEW.items():
    assert k not in reg, k
    reg[k] = v

# ---------------------------------------------------------------- 2. Registry note appends
def append_note(key, text):
    assert key in reg, key
    reg[key]["note"] += text

append_note("src_nautical_almanac_1961",
    " [Mop-up-235 parent live-browser page-image leg (2026-11-12 07:24-07:27 UTC): PAGE-IMAGE CONFIRMED from the "
    "Internet Archive BookReader (12/12 leaves across the three editions, no failures). 1961: Dahomey (French West Africa) "
    "List I p. 262 '... 01' (+1); List II 'French W. Africa' with superscript 2; footnote 2 verbatim 'Comprises : Ivory Coast, "
    "Mauritania, Niger, Senegal, French Sudan and Upper Volta; for Dahomey see List I.' (French Guinea dropped -- 'Guinea Republic' "
    "a separate List II entry); Nigeria List I p. 263 '... 01' (+1, recovers OCR loss); Liberia List III p. 265 '00 44 30' "
    "(-00:44:30, recovers lost OCR offset). LEAF-MAP CORRECTION: the table is on leaves n265-n268 (p.262=n265, p.263=n266, "
    "p.264=n267, p.265=n268), NOT n266-n269 as Pass A mapped from djvu.xml. Header confirmed 'STANDARD TIMES (Corrected to "
    "December 1958)'.]")
append_note("src_nautical_almanac_1962",
    " [Mop-up-235 parent live-browser page-image leg (2026-11-12 07:24-07:27 UTC): re-confirmed from the page images (leaves "
    "n265-n268 -- LEAF-MAP CORRECTION vs the n266-n269 mapping in Pass A and vs the 'leaves 265/315 p. 262 and 267/315 p. 264' "
    "in this note's earlier text, which used the BookReader's 315-leaf count). 1962: Dahomey List I '... 01'; footnote 2 verbatim "
    "identical to 1961; Nigeria List I p. 263 '... 01' (+1, recovers OCR loss); Liberia List III p. 265 '00 44 30' (-00:44:30) -- "
    "the Liberia line IS present on the printed page (between 'Leeward Islands ... 04' and 'Louisiana, U.S.A. ... 06'; p. 265 "
    "column heads explicitly h, m, s), so its absence from the OCR is an OCR loss, NOT a genuine omission from the 1962 edition. "
    "Header confirmed 'STANDARD TIMES (Corrected to December 1959)'. NOTE: this entry's earlier bracket text '(1959-12, "
    "1960-01-01]' is STALE -- the western-Niger bracket moved to (1962-01, ...] in mop-234 (Air Almanac 1963, corrected Jan 1962, "
    "names Niger explicitly at GMT); read the followup annotations, not this note's bracket line.]")
append_note("src_nautical_almanac_1963",
    " [Mop-up-235 Pass B (2026-11-12): table re-read from the archive.org djvu text layer (NOT page-image confirmed -- staged "
    "for a later leg, item mop235-bna-636465-page-image). Header '262 STANDARD TIMES (Corrected to October 1960)'; List II "
    "'French W. Africa' + 'Comprises' footnote naming Niger (1 standalone 'Niger' hit volume-wide, excluding 'Nigeria'); Dahomey "
    "(French West Africa) List I +1. The old label is still in place in this edition -- the label change to 'W. African Repub.' "
    "falls between the Oct 1961 (BNA 1964) and Sept 1962 (BNA 1965) corrections.]")
append_note("src_nautical_almanac_1964",
    " [Mop-up-235 Pass B (2026-11-12): table re-read from the archive.org djvu text layer (NOT page-image confirmed -- staged "
    "for a later leg, item mop235-bna-636465-page-image). Header '264 STANDARD TIMES (Corrected to October 1961)'; List II "
    "'French W. Africa' + 'Comprises' footnote naming Niger, as in 1963. Label change NOT yet adopted in this table (correction "
    "Oct 1961) -- with BNA 1965 (Sept 1962) this dates the label change to (1961-10, 1962-09].]")
append_note("src_nautical_almanac_1965",
    " [Mop-up-235 Pass B (2026-11-12): table re-read from the archive.org djvu text layer (NOT page-image confirmed -- staged "
    "for a later leg, item mop235-bna-636465-page-image). Header '262 STANDARD TIMES (Corrected to September 1962)'. CORROBORATING "
    "WITNESS for the 'W. African Republic' label: List II 'W. African Repub.' (GMT) in the exact slot 'French W. Africa' held in "
    "BNA 1963/1964, with the same companion renamings as Air Almanac 1964 (Dahomey, Republic of +1; Togo Republic; Central African "
    "Republic); the 'Comprises' footnote is gone (0 hits volume-wide for it, and 0 standalone 'Niger' hits -- only 'Nigeria'). "
    "CAVEAT: BNA and the Air Almanac are both joint UK/US almanac-office products, so this is corroboration within one programme, "
    "not from unrelated publishers. A fully independent third witness (Whitaker's, Annuaire du Bureau des Longitudes) is still open "
    "(item mop235-label-third-witness).]")
append_note("src_air_almanac_1964",
    " [Mop-up-235 Pass B + parent live-browser leg (2026-11-12): LABEL QUESTION RESOLVED -- 'W. African Republic' is ESTABLISHED "
    "as the successor label for the former 'French W. Africa' STANDARD TIMES group (two-publication rule: BNA 1965, table corrected "
    "Sept 1962, uses 'W. African Repub.' in the exact List II slot with identical companion renamings; Air Almanac 1965, corrected "
    "Dec 1963, is a third witness with the same label). CONSEQUENCE: this volume DOES witness Niger at GMT as of January 1963 via "
    "the group label -- the 'NOT a GMT witness by name' caution in this note's earlier text is superseded as a matter of label "
    "identification (the volume affirms it via the label, not by name). NO bracket moves: western Niger stays (1962-01, ...] (the "
    "1963 Air Almanac already names Niger explicitly at GMT as of Jan 1962). Caveat: all three witnesses are joint UK/US almanac-"
    "office products; a fully independent third witness is still open (item mop235-label-third-witness).]")
append_note("src_dahomey_jo_microfilm",
    " [Mop-up-235 parent live-browser CRL leg (2026-11-12 07:15-07:25 UTC): CRL Catalog direct verification (catalog.crl.edu, "
    "records 942596/671574/1101065/234607/375452). CROSS-CHECK: the ProQuest '23 reels' span is NOT confirmed by CRL -- CRL's "
    "corresponding film is 15 reels (rec. 942596, ACRPP 1969), holdings Aug 1894-1928 + 1949-Dec 1 1958, with item years 1894-1928 "
    "and 1949/1953/1954-55/1953-56/1958 only; CRL shows neither the 1929-1937, 1942 nor 1945-1950 years nor a 23-reel count. Reel-to-"
    "year mapping for the CRL set: r.1 1894-1900, r.2 1901-1905, r.3 1906-1909, r.4 1910-1912, r.5 1913-1914, r.6 1915-1917, r.7 "
    "1918-1920, r.8 1921-1924, r.9 1925, r.10 1926-1928 (rec. 671574); r.11 1949, r.12 1953, r.13 1954-1955, r.14 1953-1956, r.15 "
    "1958 (rec. 1101065; r.13/r.14 overlap as catalogued). The République title: rec. 234607 (MF-2519, holdings Dec 4 1958-Dec 15 "
    "1968, filmed Dec 1 1963-Nov 1969, NO reel count, NO Items section) and rec. 375452 (FOG MF-165, NYPL 11 reels, holdings "
    "v.80-86 no. 26 1969-Nov 15 1975). The adjacent 'Journal Officiel 1958 & 1961-1970 Porto-Novo, 6 reels' entry has NO separate "
    "CRL record. Anomalous single item MF-2519 r.19 '1967' attached to rec. 942596 (holdings end Dec 1 1958) -- apparent "
    "mis-attachment, reported as catalogued. No CRL record shows an online/digital copy link; all items are physical microfilm "
    "'On Shelf' at CRL Main Library.]")
append_note("src_mop232_crl_catalog_fog",
    " [Mop-up-235 parent live-browser leg (2026-11-12 07:15-07:25 UTC): record-level verification (the text-tier WAF block "
    "Pass C hit does not affect the live browser). Dahomey records: 942596 (colonie, MF-2519, 15 reels ACRPP 1969, holdings Aug "
    "1894-1928 + 1949-Dec 1 1958); 671574 (colonie brief bib, items r.1-r.10 1894-1928); 1101065 (colonie 1948-58, items r.11-r.15, "
    "note 'film includes annexes 1953-1955'); 234607 (République, MF-2519, holdings Dec 4 1958-Dec 15 1968, no reel count, no "
    "Items); 375452 (République, FOG MF-165, NYPL 11 reels, holdings v.80-86 no. 26 1969-Nov 15 1975); 485921 (République brief-bib "
    "orders record, no call number). JORN CONFIRMED: rec. 869630, FOG MF-235 [v.26-28] 1959-1961; v.29-54 1962-1987; ISSN "
    "1729-6358; imprint 'Porto-Novo : Impr. officielle du Dahomey'; frequency Semimonthly Jan 15 1962-, Monthly Jan 1959-Nov 1960, "
    "Weekly Dec 1960-Dec 1961; no reel count, no Items section. ProQuest '23 reels' NOT confirmed by CRL (see "
    "src_dahomey_jo_microfilm note).]")

# ---------------------------------------------------------------- 3. Followup annotations + new items
fu = prog["followups"]["items"]

def annotate(key, text):
    assert key in fu, key
    fu[key]["detail"] = fu[key].get("detail", "") + " " + text

annotate("mop234-bna-1960-61-62-page-image",
    "[Mop-up-235, 2026-11-12: WORKED — all 12 page images read visually in the live browser (07:24-07:27 UTC), no failures. "
    "LEAF-MAP CORRECTION: table on leaves n265-n268 (p.262=n265, p.263=n266, p.264=n267, p.265=n268), NOT n266-n269 as Pass A "
    "mapped from djvu.xml. CONFIRMED: Dahomey +1 in all three editions (List I p. 262 'Dahomey (French West Africa) ... 01'; OCR "
    "'ol'/'OI'/'oI' = misread '01'); footnote 2 verbatim in all three (1960 WITH French Guinea; 1961/62 WITHOUT -- 'Guinea Republic' "
    "separate List II entry); Nigeria +1 in all three (p. 263, recovers OCR loss); Liberia -00:44:30 in all three (p. 265 '00 44 30'; "
    "the 1962 Liberia line IS present on the printed page -- OCR loss, not omission). Headers confirmed: Dec 1957 / Dec 1958 / Dec "
    "1959. Consistent with all three brackets; no bracket moves. New source src_nautical_almanac_1960 registered; 1961/1962 notes "
    "appended.]")
annotate("mop234-air-almanac-1964-wafrican-republic",
    "[Mop-up-235, 2026-11-12: WORKED — label ESTABLISHED per the two-publication rule (Pass B + parent live-browser leg). BNA 1965 "
    "(table corrected Sept 1962) uses 'W. African Repub.' in List II (GMT) in the exact slot 'French W. Africa' held in BNA 1963/64, "
    "with identical companion renamings (Dahomey Republic +1, Togo Republic, Central African Republic) -- corroborating Air Almanac "
    "1964 (corrected Jan 1963). Air Almanac 1965 (corrected Dec 1963, read firsthand from HathiTrust page images, pp. A-20 to A-23, "
    "scans 270-273, Cornell coo.31924066181482) is a THIRD witness with the same label; Niger named nowhere in the volume (full-text "
    "search 'Niger' = 'No results found'). CONSEQUENCE: the 1964 Air Almanac DOES witness Niger at GMT as of Jan 1963 via the group "
    "label -- mop-234's 'NOT a GMT witness by name' caution is superseded as a matter of label identification (affirmed via the label, "
    "not by name). NO bracket moves: western Niger stays (1962-01, ...]; Dahomey stays (1954-12, 1956-12]. CAVEAT: all three witnesses "
    "are joint UK/US almanac-office products -- corroboration within one programme, not from unrelated publishers (new item "
    "mop235-label-third-witness). Label-change window: (1961-10, 1962-09] (BNA 1964 corr. Oct 1961 old label; BNA 1965 corr. Sept 1962 "
    "new label).]")
annotate("mop234-jo-guinee-1912-map-ad",
    "[Mop-up-235, 2026-11-12: WORKED — the map SURVIVES and IS DIGITISED (Pass C, BnF catalogue SRU API, text tier). BnF record "
    "cb40674720g: 'Carte des fuseaux horaires de l'Afrique occidentale française', Paris, Service géographique des colonies, [1912], "
    "1:6,000,000, 1 sheet 60x44 cm, call nos. GE D-6686 / GE SH 19 PF 1 QUATER DIV 29 P 107 D, Gallica ark btv1b8445596b ('Document "
    "numérisé', IFN-8445596). CORRECTION: the map IMAGE was already read twice -- mop-99 live-browser visual read (ten city bands) "
    "and mop-222 second independent read (all ten bands confirmed; encoded mop-222, CHANGELOG 0.263.0) -- this run's contribution is "
    "the catalogue record + digitisation status, not a new reading. Gallica live-browser view attempted this run and BLOCKED (7th "
    "consecutive run; Cloudflare Ray ID a594111e0e09bf72, 2026-11-12 08:11 UTC); do not re-try without a changed condition. SUDOC PPN "
    "not obtained (SRU timed out). Not mirrored on Wikimedia Commons. New sources src_mop235_aof_map_bnf_cb40674720g + "
    "src_mop235_aof_map_gallica_btv1b8445596b (latter LEAD ONLY).]")
annotate("mop234-crl-fog-catalog-leg",
    "[Mop-up-235, 2026-11-12: WORKED — CRL Catalog verified in the live browser (07:15-07:25 UTC; catalog.crl.edu passed the AWS WAF "
    "challenge that blocks the text tier). Dahomey: rec. 942596 (colonie, MF-2519, 15-reel ACRPP 1969 film, holdings Aug 1894-1928 + "
    "1949-Dec 1 1958); rec. 671574 (items r.1-r.10, 1894-1928); rec. 1101065 (items r.11-r.15: 1949/1953/1954-55/1953-56/1958; r.13/r.14 "
    "overlap as catalogued); rec. 234607 (République, MF-2519, holdings Dec 4 1958-Dec 15 1968, NO reel count, NO Items section); rec. "
    "375452 (République, FOG MF-165, NYPL 11 reels, holdings 1969-Nov 15 1975); rec. 485921 (brief-bib orders record only). JORN "
    "CONFIRMED: rec. 869630, FOG MF-235 [v.26-28] 1959-1961; v.29-54 1962-1987; no reel count, no Items. ProQuest '23 reels' NOT confirmed "
    "by CRL (15 reels; neither 1929-1937, 1942 nor 1945-1950 holdings); adjacent '1958 & 1961-1970, 6 reels' entry has NO separate CRL "
    "record. Anomalous item MF-2519 r.19 '1967' on rec. 942596 (holdings end Dec 1 1958). No CRL record shows an online/digital copy "
    "link -- all physical microfilm 'On Shelf' at CRL Main Library. See src_mop232_crl_catalog_fog + src_dahomey_jo_microfilm notes.]")
annotate("mop224-dahomey-reel-mapping",
    "[Mop-up-235, 2026-11-12: CRL leg DONE (parent live-browser leg): the CRL set's reel mapping IS now known (MF-2519 r.1-r.15, see "
    "src_dahomey_jo_microfilm note) -- but CRL's set is NOT MSU's set, and the ProQuest 23-reel count vs CRL's 15 reels is unresolved "
    "(CRL shows neither 1929-1937, 1942 nor 1945-1950), so MSU's 1946 = reels 20-21 mapping stays unverifiable. Only the film itself "
    "can settle it. The adjacent '1958 & 1961-1970, 6 reels' entry has no separate CRL record; two LoC-side candidates (OCLC 5962875 "
    "LoC Photoduplication microfilm, desc. based on 1962; OCLC 2479508 print 1958-1975 'Also issued on microfilm') are unverified as "
    "the same filming -- do not merge on this evidence (src_mop235_loc_dahomey_rep_microfilm_5962875, "
    "src_mop235_loc_dahomey_rep_print_2479508, lead-only).]")
annotate("mop223-western-niger-plus1",
    "[Mop-up-235, 2026-11-12: Bracket UNCHANGED (1962-01, ...]. The 1964 Air Almanac now witnesses Niger at GMT as of Jan 1963 VIA "
    "THE GROUP LABEL ('W. African Republic' established as the successor label for the former French W. Africa group -- see "
    "mop234-air-almanac-1964-wafrican-republic annotation); the 1965 Air Almanac (corrected Dec 1963) is a third witness via the same "
    "label. Both are later than the Jan-1962 lower bound, so neither moves the bracket. BNA 1960/61/62 page images re-confirm Niger at "
    "GMT as of Dec 1957/58/59 via the footnote-2 group. CORRECTION: Pass C's brackets_unchanged list this run carries the STALE "
    "(1960-11, ...] bracket -- the current bracket is (1962-01, ...] per mop-234; read the annotations, not Pass C's bracket list. "
    "niamey-ne 1960 row stays DISPUTED. JORN print route confirmed at CRL (FOG MF-235 [v.26-28] 1959-1961, rec. 869630) -- but no reel "
    "count and no reel-to-year mapping in the catalogue; the reel leg is a human/ILL step (new item mop235-jorn-reel-mapping).]")
annotate("mop223-dahomey-plus1-adoption",
    "[Mop-up-235, 2026-11-12: Bracket UNCHANGED (1954-12, 1956-12]. BNA 1960/1961/1962 STANDARD TIMES tables now PAGE-IMAGE CONFIRMED "
    "(parent live-browser leg): Dahomey List I '... 01' (+1) as corrected to Dec 1957/58/59 -- later confirmations only, inside the "
    "bracket. CRL JO Dahomey film verified (MF-2519 r.1-r.15; holdings Aug 1894-1928 + 1949-Dec 1 1958) -- the film route for the "
    "1946/1954-56 window exists at CRL (ILL) but the CRL set holds NO 1929-1948 years, so the 1946 window is NOT on the CRL film; "
    "the ProQuest 23-reel set (which claims 1945-1950) is the route for 1946, and its reel mapping stays unverified. LoC print JO "
    "Dahomey 1956-58 (LCCN 2012217016, OCLC 236048088) confirmed as a bibliographic record; HathiTrust holds no digitised copy.]")
annotate("mop99-1912-map-bands",
    "[Mop-up-235, 2026-11-12: catalogue record now found for the map read in mop-99/mop-222 (BnF cb40674720g; Gallica btv1b8445596b; "
    "see mop234-jo-guinee-1912-map-ad annotation). The mop-234 map-ad item duplicated this leg without citing it -- the map image "
    "itself was already read twice and encoded in mop-222; no new reading this run (Gallica blocked 7th run).]")

fu["mop234-bna-1960-61-62-page-image"]["status"] = "worked-mop-up-235"
fu["mop234-air-almanac-1964-wafrican-republic"]["status"] = "worked-mop-up-235"
fu["mop234-jo-guinee-1912-map-ad"]["status"] = "worked-mop-up-235"
fu["mop234-crl-fog-catalog-leg"]["status"] = "worked-mop-up-235"

NEW_FU = {
    "mop235-bna-636465-page-image": {
        "status": "open",
        "detail": "[Mop-up-235, 2026-11-12] NEW live-browser leg: page-image confirmation of the BNA 1963/1964/1965 STANDARD TIMES tables "
        "(archive.org items nautical-almanac_1963/1964/1965; table pp. 262-265, same layout as 1960-62). Pass B read all three at OCR "
        "grade only. Confirm from the images: the 'French W. Africa' + 'Comprises' footnote in 1963 (corr. Oct 1960) and 1964 (corr. Oct "
        "1961), and the 'W. African Repub.' List II entry + 'Dahomey, Republic of' List I +1 in 1965 (corr. Sept 1962) -- the label-change "
        "slot. Also verify the leaf map (expect n265-n268 by the 1960-62 correction, NOT n266-n269) and the correction-date headers. The "
        "1965 read is the label verdict's corroborating witness, so its image confirmation carries the most weight.",
    },
    "mop235-label-third-witness": {
        "status": "open",
        "detail": "[Mop-up-235, 2026-11-12] Fully INDEPENDENT third witness for the 'W. African Republic' label still open: all three current "
        "witnesses (BNA 1965, Air Almanac 1964, Air Almanac 1965) are joint UK/US almanac-office products. Candidates: Whitaker's Almanack "
        "1965 (archive.org item whitakersalmanac0000jose_i3l4 is access-restricted -- human borrow); Annuaire du Bureau des Longitudes "
        "1963/64/65 via Gallica (live-browser route; Gallica blocked 7th run, retry only on a changed condition); American Ephemeris and "
        "Nautical Almanac 1963-65 via HathiTrust (live-browser route; not on archive.org). Worth one leg if the label verdict is ever "
        "challenged; not needed for the brackets.",
    },
    "mop235-jorn-reel-mapping": {
        "status": "open",
        "detail": "[Mop-up-235, 2026-11-12] JORN reel-to-year mapping: CRL record 869630 confirms FOG MF-235 [v.26-28] 1959-1961; v.29-54 "
        "1962-1987 (ACRPP 1971 microfilm) but gives NO reel count and exposes NO Items section, so which reel holds 1959, 1960, 1961 "
        "is still unknown. Human/ILL leg: CRL physical microfilm (Main Library) or a WorldCat holdings view for OCLC 556248186 showing "
        "CRL's local call number. The 1959-61 JORN volumes are the direct route for the western-Niger GMT->+1 instrument (bracket "
        "(1962-01, ...]). BnF FOL-O3W-149 remains the parallel print route.",
    },
    "mop235-crl-republique-reel-count": {
        "status": "open",
        "detail": "[Mop-up-235, 2026-11-12] CRL record 234607 (JO de la République du Dahomey, MF-2519, holdings Dec 4 1958-Dec 15 1968, filmed "
        "Dec 1 1963-Nov 1969) exposes NO Items section and NO reel count, so the ProQuest '1963-1969, 6 reels' count is still unconfirmed "
        "against CRL, and the adjacent 'Journal Officiel 1958 & 1961-1970 Porto-Novo, 6 reels' entry has no separate CRL record at all. "
        "Two LoC-side candidates exist (OCLC 5962875 LoC Photoduplication microfilm; OCLC 2479508 print 1958-1975 'Also issued on "
        "microfilm') -- unverified as the same filming; do not merge on this evidence. Resolution needs the CRL film itself or a "
        "ProQuest contents list.",
    },
    "mop235-gallica-map-image": {
        "status": "open",
        "detail": "[Mop-up-235, 2026-11-12] Gallica BLOCKED 7th consecutive run (Cloudflare, Ray ID a594111e0e09bf72, 2026-11-12 08:11 UTC) on "
        "the exact ark btv1b8445596b (1912 AOF time-zone map). The map image was already read twice (mop-99, mop-222), so a fresh view "
        "would only re-confirm; retry only on a changed condition (e.g. a different network, a Gallica IIIF endpoint, or a human browser). "
        "Do NOT re-try the same live-browser route. If reached, transcribe the legend/cartouche from the sheet and check the mop-99/222 "
        "band readings against a third view.",
    },
}
for k, v in NEW_FU.items():
    assert k not in fu, k
    fu[k] = v
prog["followups"]["date"] = "2026-11-12"
prog["followups"]["pass"] = "mop-up-235"

# ---------------------------------------------------------------- 4. research_progress.json completed[] + lock clear
prog["completed"].append({
    "id": "mop-up-235",
    "date": "2026-11-12",
    "summary": "Mop-up-235 (mop-234 AOF follow-through) via coordinator + 3 research passes + 4 parent live-browser sessions, all primary/PD/facts-only. 819 cities (+0), 1940 sources (+8), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — 'W. AFRICAN REPUBLIC' LABEL ESTABLISHED: BNA 1965 (corrected Sept 1962) uses 'W. African Repub.' in List II (GMT) in the exact slot 'French W. Africa' held in BNA 1963/64, with identical companion renamings (Dahomey Republic +1, Togo Republic, Central African Republic); Air Almanac 1965 (corrected Dec 1963, read firsthand from HathiTrust page images, pp. A-20 to A-23) is a third witness with the same label. Consequence: the 1964 Air Almanac DOES witness Niger at GMT as of Jan 1963 via the group label (mop-234's 'not a GMT witness by name' caution superseded as label identification); NO bracket moves -- western Niger stays (1962-01, ...], Dahomey stays (1954-12, 1956-12]. Caveat: all three witnesses are joint UK/US almanac-office products. HEADLINE — BNA 1960/61/62 PAGE-IMAGE CONFIRMED (12/12 leaves): Dahomey +1 in all three; footnote 2 verbatim (1960 with French Guinea; 1961/62 without); Nigeria +1 and Liberia -00:44:30 recovered (1962 Liberia line present -- OCR loss, not omission). LEAF-MAP CORRECTION: table on leaves n265-n268, not n266-n269. HEADLINE — CRL FILM VERIFIED LIVE: JO Dahomey MF-2519 reel mapping r.1-r.15 confirmed with record URLs; JORN FOG MF-235 [v.26-28] 1959-1961 confirmed (rec. 869630); ProQuest '23 reels' NOT confirmed by CRL (15 reels; neither 1929-1937, 1942 nor 1945-1950 holdings); adjacent 6-reel entry has no separate CRL record. HEADLINE — 1912 AOF MAP FOUND DIGITISED: BnF cb40674720g, Gallica btv1b8445596b (catalogue-grade; image already read in mop-99/222). Gallica blocked 7th run (Ray ID a594111e0e09bf72). CORRECTIONS: Pass C's stale (1960-11, ...] bracket; Pass A's off-by-one leaf map; staged Air Almanac 1965 table location (A-20 to A-23, not A-18 to A-21) and correction date (Dec 1963, not Jan 1964); UArk blog proposal is a duplicate of src_mop230_uark_crl_gazettes. Brackets unchanged: Dahomey (1954-12, 1956-12]; western Niger (1962-01, ...]; French Sudan (1937-04-03, 1956-02-25]. Next legs (mop-236): BNA 1963/64/65 page-image confirmation; independent third label witness (Whitaker's/Annuaire/American Ephemeris); JORN reel mapping (human/ILL); CRL République reel count; Gallica map image only on a changed condition; human -- BnF JORN FOL-O3W-149 / CRL JORN microfilm FOG MF-235; LoC print JO Dahomey 1956-58 (LCCN 2012217016); LLMC in-library search; Daniel-only OldNews. Findings: hidden_files/mop235-{A,B,C}-findings.json, mop235-browser-{bna,airalmanac1965,crl,gallica}.json; encoder: tools/mop235_encode.py.",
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
assert after_sources == 1940, after_sources
after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
assert after_keys == 820 and after_cities == 819, (after_keys, after_cities)
print(f"OK: cities 819->{after_cities} (+0), sources {n_reg_before}->{after_sources} (+8)")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.276.0] - 2026-11-12

Mop-up-235 (mop-234 AOF follow-through) via coordinator + 3 research passes + 4 parent live-browser sessions, all primary/PD/facts-only. 819 cities (+0), 1940 sources (+8), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — 'W. AFRICAN REPUBLIC' LABEL ESTABLISHED: BNA 1965 (corrected Sept 1962) uses 'W. African Repub.' in List II (GMT) in the exact slot 'French W. Africa' held in BNA 1963/64, with identical companion renamings (Dahomey Republic +1, Togo Republic, Central African Republic); Air Almanac 1965 (corrected Dec 1963, read firsthand from HathiTrust page images, pp. A-20 to A-23, scans 270-273, Cornell coo.31924066181482) is a third witness with the same label. Consequence: the 1964 Air Almanac DOES witness Niger at GMT as of Jan 1963 via the group label (mop-234's 'not a GMT witness by name' caution superseded as label identification); NO bracket moves — western Niger stays (1962-01, ...], Dahomey stays (1954-12, 1956-12]. Caveat: all three witnesses are joint UK/US almanac-office products, so the corroboration is within one programme, not from unrelated publishers. HEADLINE — BNA 1960/61/62 PAGE-IMAGE CONFIRMED (12/12 leaves, no failures): Dahomey +1 in all three editions; footnote 2 verbatim (1960 with French Guinea; 1961/62 without, 'Guinea Republic' separate); Nigeria +1 and Liberia -00:44:30 recovered from the images (1962 Liberia line IS present — OCR loss, not omission). LEAF-MAP CORRECTION: the table is on leaves n265-n268 (p.262=n265, p.263=n266, p.264=n267, p.265=n268), NOT n266-n269 as Pass A mapped from djvu.xml. HEADLINE — CRL FILM VERIFIED LIVE (catalog.crl.edu, 07:15-07:25 UTC): JO Dahomey MF-2519 reel mapping r.1-r.15 confirmed with record URLs (rec. 671574 r.1-r.10 1894-1928; rec. 1101065 r.11-r.15 1949/1953/1954-55/1953-56/1958; rec. 942596 15-reel ACRPP 1969 film); République title rec. 234607 (MF-2519, holdings Dec 4 1958-Dec 15 1968, NO reel count, NO Items section) + rec. 375452 (FOG MF-165, NYPL 11 reels, holdings 1969-Nov 15 1975); JORN CONFIRMED rec. 869630, FOG MF-235 [v.26-28] 1959-1961; v.29-54 1962-1987, no reel count, no Items. ProQuest '23 reels' NOT confirmed by CRL (15 reels; neither 1929-1937, 1942 nor 1945-1950 holdings); adjacent 'Journal Officiel 1958 & 1961-1970, 6 reels' entry has NO separate CRL record. HEADLINE — 1912 AOF TIME-ZONE MAP FOUND DIGITISED: BnF catalogue record cb40674720g (SRU API, text tier) — 'Carte des fuseaux horaires de l'Afrique occidentale française', Paris, Service géographique des colonies, [1912], 1:6,000,000, 1 sheet 60x44 cm, call nos. GE D-6686 / GE SH 19 PF 1 QUATER DIV 29 P 107 D, Gallica ark btv1b8445596b ('Document numérisé', IFN-8445596). CORRECTION: the map IMAGE was already read twice (mop-99 live-browser visual read + mop-222 second independent read, ten city bands; encoded mop-222, CHANGELOG 0.263.0) — this run's contribution is the catalogue record + digitisation status, not a new reading. Gallica live-browser view attempted this run and BLOCKED (7th consecutive run; Cloudflare Ray ID a594111e0e09bf72, 2026-11-12 08:11 UTC) — do not re-try without a changed condition. CORRECTIONS: (a) Pass C's brackets_unchanged carries the STALE western-Niger bracket (1960-11, ...]; current is (1962-01, ...] per mop-234. (b) Pass A leaf map off by one (n265-n268, not n266-n269). (c) Staged Air Almanac 1965 table location wrong (pp. A-20 to A-23, not A-18 to A-21) and correction date Dec 1963, not Jan 1964. (d) UArk CRL FOG scope blog proposal is a duplicate of src_mop230_uark_crl_gazettes. (e) Pass B's HathiTrust 403 for Air Almanac 1965 superseded — live browser read the Cornell copy in full. Pending permission request approval 5e082ffc-47a2-4099-96ec-c2865e8a55f6 (requested 2026-11-12 07:21 UTC, during Pass C; command unavailable in the record) still awaits a decision; no route outcome in this run depends on it. Brackets unchanged: Dahomey (1954-12, 1956-12]; western Niger (1962-01, ...]; French Sudan (1937-04-03, 1956-02-25]. Next legs (mop-236): BNA 1963/64/65 page-image confirmation (archive.org); independent third label witness (Whitaker's Almanack 1965 human borrow / Annuaire du Bureau des Longitudes 1963-65 via Gallica / American Ephemeris 1963-65 via HathiTrust); JORN reel mapping (human/ILL, CRL FOG MF-235); CRL République reel count (rec. 234607); Gallica map image only on a changed condition; human — BnF JORN FOL-O3W-149 / CRL JORN microfilm FOG MF-235; LoC print JO Dahomey 1956-58 (LCCN 2012217016); LLMC in-library search; Daniel-only OldNews. Findings: hidden_files/mop235-{A,B,C}-findings.json, mop235-browser-{bna,airalmanac1965,crl,gallica}.json; encoder: tools/mop235_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.275.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.276.0 prepended")
