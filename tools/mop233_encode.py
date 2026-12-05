#!/usr/bin/env python3
"""Mop-up-233 encoder (mop-232 AOF follow-through, 2026-11-12).

Headline: the successor-serial-ark hunt CLOSES as a phantom (parent IMCCE
live-browser leg): the 1951-1969 Annuaire volumes sit under cb343785544
after all; the genuine successor ark cb34350484f is 1970-1976 only.
The Bulletin de colonisation comparée is CLOSED as a JO AOF index route
(reproduces JO AEF only). The Bulletin officiel du Ministère des Colonies
1911 volume IS digitised on HathiTrust, with volume-level hits for
'heure légale', '1077', 'Ponty' and 'Afrique occidentale' — page-level
co-occurrence is the mop-234 live-browser handoff. The Guinea portal
1912 exposure map is COMPLETE for the 250-258 span + Dec-1911 gap
(parent live-browser leg): Nos. 253/254/255/256/257/260 read in full,
all clean negatives; 248/249 confirmed real 404s. Geneanet's JO Niger
title is 6 documents, 1933-1934 only — the 1957-59 leg is CLOSED as a
negative. Gallica blocked a 6th consecutive session. No bracket moved;
no rows proposed.

This run encodes:
  - 9 new registry sources (Bulletin 1911 HathiTrust; JO Guinée 1913
    No. 284; JO Guinée 1914 No. 302; JO Guinée 1912 Nos. 253, 254, 255,
    256, 257, 260);
  - 1 registry correction (src_mop231_imcce_newsletter_106: the
    '1797-1950 only / successor ark for 1951+' framing is superseded);
  - followup annotations + 5 new followup items; research_progress.json
    completed[] + lock clear; CHANGELOG 0.274.0; ATTRIBUTIONS.md
    regenerated; validate.py afterwards (outside this script).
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
assert n_reg_before == 1900, n_reg_before
assert prog["current"] is not None and prog["current"]["id"] == "mop-up-233", prog["current"]

reg_before = copy.deepcopy(reg)
cities_before = copy.deepcopy(cities)

# ---------------------------------------------------------------- 1. New sources
NEW = {
    "src_mop233_bulletin_officiel_min_colonies_1911_hathitrust": {
        "id": "src_mop233_bulletin_officiel_min_colonies_1911_hathitrust",
        "title": "Bulletin officiel du Ministère des Colonies, v.025 yr.1911 (HathiTrust, UC copy)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uc1.a0002855948",
        "license": "public domain (Bulletin officiel du Ministère des Colonies, v.025 yr.1911; French official text, 1911; HathiTrust: Public Domain in the United States, Google-digitized, original from University of California)",
        "attribution": "France. Ministère des colonies. / HathiTrust",
        "note": "Mop-up-233 Pass B (2026-11-12): HathiTrust Record 100184416, item uc1.a0002855948, 2,124 page scans. Full-text search (babel ls) volume-level hits confirmed this pass: 'heure légale' PRESENT, '1077' PRESENT, 'Ponty' PRESENT, 'Afrique occidentale' PRESENT, 'fuseau' ABSENT. Page-level co-occurrence NOT established — babel plaintext endpoint 403 in text tier; live-browser PageTurner 'Search in this text' is the mop-234 handoff (ranked leg 1). Found by the parent live-browser leg (Leg 5): the serial is catalogued under the short title 'Bulletin officiel.' Full-view holdings jump from v.025 yr.1911 to v.028 yr.1914 — NO v.026 yr.1912 or v.027 yr.1913 listed; Internet Archive negative for the title; Gallica uncheckable (Cloudflare-blocked, Ray ID a591bee12dc1453b). CRL physical Carton 1D/3-10 holds the Bulletin from 1910 onward (physical/ILL fallback).",
    },
    "src_mop233_guinee_jo_1913_no284": {
        "id": "src_mop233_guinee_jo_1913_no284",
        "title": "Journal officiel de la Guinée française, 1913, No. 284 (15 Mar 1913) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1913/guinee-jo-1913-284.pdf",
        "license": "public domain (French government official gazette, 1913)",
        "attribution": "République française / Journal officiel de la Guinée française",
        "note": "Mop-up-233 Pass C (2026-11-12): read in full at text-layer grade (32 pp., pdftotext 3,261 lines): zero 'heure légale' / '1077' / 'Greenwich' / 'fuseau'. Negative witness for the 1911 arrêté's later history (no republication/amendment/citation in the 15 Mar 1913 issue). Portal listing date 15/03/1913; sommaire pp. 222-243, acts Feb-Mar 1913.",
    },
    "src_mop233_guinee_jo_1914_no302": {
        "id": "src_mop233_guinee_jo_1914_no302",
        "title": "Journal officiel de la Guinée française, 1914, No. 302 (15 Jan 1914) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1914/guinee-jo-1914-302.pdf",
        "license": "public domain (French government official gazette, 1914)",
        "attribution": "République française / Journal officiel de la Guinée française",
        "note": "Mop-up-233 Pass C (2026-11-12): read in full at text-layer grade (52 pp., pdftotext 4,647 lines): only hit is the distance phrase 'une heure de Dubréka' (line 3368); zero 'heure légale' / '1077' / 'Greenwich' / 'fuseau'. Negative witness (no republication/amendment/citation of Arrêté No. 1077 in the 15 Jan 1914 issue). Portal listing date 15/01/1914; sommaire acts Nov-Dec 1913.",
    },
    "src_mop233_guinee_jo_1912_no253": {
        "id": "src_mop233_guinee_jo_1912_no253",
        "title": "Journal officiel de la Guinée française, Nº 253, 1912 — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-253.pdf",
        "license": "public domain (French colonial official journal, 1912; official text)",
        "attribution": "République française / Journal officiel de la Guinée française",
        "note": "Mop-up-233 parent live-browser leg (2026-11-12): read in full (24 pages, printed pp. 85-108). Clean negative for 'heure légale' and '1077' (near-misses recorded as non-hits: 'cinq heures', 'fêtes légales', 'huit heures du matin', 'à 9 heures du matin'). OPEN FLAG: masthead read as 15 Février 1912, but the geology circular reprinted in No. 254 cites 'Journal officiel de la Guinée française, nº 253, du 13 février 1912' — unresolved, no corrected date asserted.",
    },
    "src_mop233_guinee_jo_1912_no254": {
        "id": "src_mop233_guinee_jo_1912_no254",
        "title": "Journal officiel de la Guinée française, Nº 254, 1912 — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-254.pdf",
        "license": "public domain (French colonial official journal, 1912; official text)",
        "attribution": "République française / Journal officiel de la Guinée française",
        "note": "Mop-up-233 parent live-browser leg (2026-11-12): read in full (20 pages, 1er Mars 1912, printed pp. 109-128). Clean negative for 'heure légale' and '1077' (near-misses: '24 heures', 'à huit heures du matin', 'entre dix heures du soir et cinq heures du matin', 'nº 1114').",
    },
    "src_mop233_guinee_jo_1912_no255": {
        "id": "src_mop233_guinee_jo_1912_no255",
        "title": "Journal officiel de la Guinée française, Nº 255, 1912 — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-255.pdf",
        "license": "public domain (French colonial official journal, 1912; official text)",
        "attribution": "République française / Journal officiel de la Guinée française",
        "note": "Mop-up-233 parent live-browser leg (2026-11-12): read in full (32 pages, 15 Mars 1912, printed pp. 129-160). Ambiguity resolved: loads and renders fully after a slow ~30 s load (not an empty-body file). Clean negative for 'heure légale' and '1077' (near-misses: 'à 15 heures', 'à 9 heures du matin', 'l'heure était venue', 'tout à l'heure', 'l'heureuse initiative').",
    },
    "src_mop233_guinee_jo_1912_no256": {
        "id": "src_mop233_guinee_jo_1912_no256",
        "title": "Journal officiel de la Guinée française, Nº 256, 1912 — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-256.pdf",
        "license": "public domain (French colonial official journal, 1912; official text)",
        "attribution": "République française / Journal officiel de la Guinée française",
        "note": "Mop-up-233 parent live-browser leg (2026-11-12): read in full (32 pages, 1er Avril 1912, printed pp. 161-192). Clean negative for 'heure légale' and '1077' (near-misses: 'heures de cours/classe', 'de 7 heures 1/2 du matin à 11 heures et de 2 heures à 5 heures du soir', '1075' as a land area in m²).",
    },
    "src_mop233_guinee_jo_1912_no257": {
        "id": "src_mop233_guinee_jo_1912_no257",
        "title": "Journal officiel de la Guinée française, Nº 257, 1912 — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-257.pdf",
        "license": "public domain (French colonial official journal, 1912; official text)",
        "attribution": "République française / Journal officiel de la Guinée française",
        "note": "Mop-up-233 parent live-browser leg (2026-11-12): read in full (18 pages, 15 Avril 1912, printed pp. 193-210). Clean negative for 'heure légale' and '1077' (near-misses: 'à huit heures du matin', 'à 9 heures du matin', 'Horaire de la Marche des Courriers postaux').",
    },
    "src_mop233_guinee_jo_1912_no260": {
        "id": "src_mop233_guinee_jo_1912_no260",
        "title": "Journal officiel de la Guinée française, Nº 260, 1912 — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-260.pdf",
        "license": "public domain (French colonial official journal, 1912; official text)",
        "attribution": "République française / Journal officiel de la Guinée française",
        "note": "Mop-up-233 parent live-browser leg (2026-11-12): read in full (40 pages, 1er Juin 1912, printed pp. 283-324; official part ends p. 316, non-official pp. 317-322, advertisements pp. 323-324). Ambiguity resolved: loads and renders fully after a slow ~30 s load (not an empty-body file). Clean negative for 'heure légale' and '1077' (near-misses recorded, incl. mining permit numbers 729-759, none 1077). Patentes errata footnote confirms No. 259 (15 mai 1912, printed pp. 259-265) exists — still unread.",
    },
}
for k, v in NEW.items():
    assert k not in reg, k
    reg[k] = v

# ---------------------------------------------------------------- 2. Registry correction
nl = reg["src_mop231_imcce_newsletter_106"]
nl["title"] = "IMCCE newsletter No. 106 (November 2014), 'Patrimoine' — Annuaire du Bureau des longitudes serial ark cb343785544"
nl["note"] += (" [Mop-up-233 (2026-11-12): CORRECTION — the '1797-1950 only / 1951+ volumes sit under a successor serial ark' framing is SUPERSEDED. "
               "Parent live-browser leg clicked the IMCCE apropos '1797 (premier volume) à 1969' link (https://cdt.imcce.fr/apropos): it resolves to "
               "https://gallica.bnf.fr/ark:/12148/cb343785544/date, and the BnF catalogue record for cb343785544 (ISSN 0373-5117) states numbering "
               "'Année V de l'ère française = 1797 ancien style 1969' with 'Devient' cb34350484f ('Annuaire ... du Bureau des longitudes : encyclopédie "
               "physique et spatiale', Paris: Gauthier-Villars, 1970-1976, ISSN 0151-0096). The newsletter's '1797-1950' is the digitised-holdings range "
               "(NUMP-11581 <1797-1950 inc.>), not the serial's coverage. The 1951-1969 per-year arks sit under cb343785544; the genuine successor ark "
               "cb34350484f covers 1970-1976 only. Gallica date-browse listing itself still unobtained (Cloudflare-blocked, 6th consecutive run).]")

# ---------------------------------------------------------------- 3. Followup annotations + new items
fu = prog["followups"]["items"]

def annotate(key, text):
    assert key in fu, key
    fu[key]["detail"] = fu[key].get("detail", "") + " " + text

annotate("mop223-western-niger-plus1",
         "[Mop-up-233, 2026-11-12: CORRECTION — the bracket in this item's opening line is STALE. The current bracket is (1960-11, ...] (mop-up-227, 2026-11-11): the seed's Niamey 1960-01-01 +1 instant is contradicted by THREE independent post-date almanac witnesses (British Nautical Almanac 1963/1964 eds. corr. Oct 1960/Oct 1961; Air Almanac 1962 corr. Nov 1960). Row stays DISPUTED, values unchanged. New staged leg: Air Almanac 1963 (htid uiug.30112106762211) and 1964 (uiug.30112106762252) live-browser reads could close the bracket (mop233-air-almanac-1948-56-63-64).]")
annotate("mop224-guinea-portal-1912-13",
         "[Mop-up-233, 2026-11-12: 1912 span COMPLETE for 250-258 + 260 (parent live-browser leg): Nos. 253, 254, 255, 256, 257, 260 read in full, all clean negatives for 'heure légale'/'1077'; 255/260 empty-body ambiguities resolved (slow ~30 s loads, full renders); 248/249 re-probed in the browser — real 404s, Dec-1911 gap is real. 1913/1914 mapped in text tier (1913: 22 results, Nos. 279-300; 1914: 24, Nos. 301-324; 1915: 24, Nos. 325-348); Nos. 284 (1913) and 302 (1914) read in full, both negative. Remaining: 1912 Nos. 259 + 261-278 unread; No. 253 date discrepancy (masthead 15 Février 1912 vs 'du 13 février 1912' cited in No. 254) unresolved; SGG year filter works in text tier via GET (?annee=YYYY; pager requires row=<total>). New item mop233-guinea-1912-remainder.]")
annotate("mop226-annuaire-1946-56",
         "[Mop-up-233, 2026-11-12: successor-ark premise RESOLVED — phantom for 1951-1969 (parent IMCCE leg: link lands on cb343785544/date; BnF catalogue cb343785544 runs 1797-1969, 'Devient' cb34350484f 1970-1976 only; newsletter '1797-1950' was the digitised-holdings range). Per-year arks for 1946-1956 and 1962 still NOT found by any non-Gallica route (Pass A, 21 routes: HathiTrust 003548858 enumerated 1977-1998 Limited; IA 0 hits; Google Books API 429 hard stop; WorldCat/Sudoc negative; data.bnf.fr single attempt failed). New facts: Cnum reviews confirm the 1959/1960 editions carry a 'temps légaux' section; the 1957 edition shipped 'avec un Supplément pour l'an 1958' — a plausible explanation for '1958 missing'. Gallica date-browse listing still unobtained (blocked 6th consecutive run).]")
annotate("mop226-gallica-jo-soudan-ark",
         "[Mop-up-233, 2026-11-12: NOT checked — Gallica Cloudflare-blocked a 6th consecutive session (parent leg 2, Ray IDs a591bcbdef1d453b / a591be5b7e9d453b). Do not re-try the same route without a changed condition.]")
annotate("mop226-gallica-dahomey-colonie-date",
         "[Mop-up-233, 2026-11-12: NOT checked — Gallica Cloudflare-blocked a 6th consecutive session (parent leg 2). Do not re-try the same route without a changed condition.]")
annotate("mop226-gallica-niger-territoire-date",
         "[Mop-up-233, 2026-11-12: NOT checked — Gallica Cloudflare-blocked a 6th consecutive session (parent leg 2). Do not re-try the same route without a changed condition.]")
annotate("mop224-jo-niger-1957-59-reading",
         "[Mop-up-233, 2026-11-12: Geneanet leg CLOSED as a negative (parent leg 3): Geneanet's JO du Niger title is 6 documents, 1933-1934 only (BnF FOL-LC12-357, ISSN 17296331); NO 1957/58/59 issues exist there; the second indexed URL is a 404. BnF FOL-O3W-149 + CRL microfilm FOG MF-235 [v.26-28] 1959-1961 remain the print routes (human leg, bookable). LoC dashboard (parent leg 5) confirms LoC holds no 1959-60 JORN issues (digitised row is 2011+ only). Geneanet JO Soudan keyword tests still blocked (anonymous view limit still in force; document viewing is Premium-only).]")
annotate("mop223-jo-aof-republication",
         "[Mop-up-233, 2026-11-12: Bulletin de colonisation comparée CLOSED as a JO AOF index route (Pass B read 20+ pages firsthand: 'COLONIES FRANÇAISES' reproduces JO AEF only, never JO AOF, in Dec 1911/Jan 1912 and Mar 1912 issues). Bulletin officiel du Ministère des Colonies 1911 volume IS digitised (HathiTrust Record 100184416, item uc1.a0002855948, 2,124 scans, PD in the US): volume-level hits for 'heure légale', '1077', 'Ponty', 'Afrique occidentale' ('fuseau' absent) — page-level co-occurrence is the mop-234 live-browser leg (mop233-bulletin-1911-page-search). The 1912 volume (v.026) is missing everywhere digitised (HathiTrust holdings jump 1911 -> 1914 v.028; IA negative; Gallica uncheckable). CRL physical Carton 1D/3-10 holds the Bulletin from 1910 onward (physical/ILL fallback).]")

NEW_FU = {
    "mop233-bulletin-1911-page-search": {
        "status": "open",
        "detail": "[Mop-up-233, 2026-11-12] TOP NEXT LEG for mop-234 (live browser, P1): HathiTrust PageTurner 'Search in this text' on the Bulletin officiel du Ministère des Colonies v.025 yr.1911, item uc1.a0002855948 (https://babel.hathitrust.org/cgi/pt?id=uc1.a0002855948). Volume-level hits for 'heure légale', '1077', 'Ponty', 'Afrique occidentale' are confirmed; the discriminating test is whether the terms co-occur on the same page(s) as a ministerial-approval notice for Arrêté Nº 1077 (22 Sep 1911). Babel plaintext endpoint is 403 in text tier, so this is live-browser only.",
    },
    "mop233-air-almanac-1948-56-63-64": {
        "status": "open",
        "detail": "[Mop-up-233, 2026-11-12] Live-browser legs for mop-234 (P1): Air Almanac STANDARD TIMES tables on HathiTrust Record 000499262 (572 items, all PD; 1947 absent; babel viewer 403 in text tier). 1948 JA-AP htid uiug.30112106761775 (table corr. ~Nov 1946 — could narrow Dahomey (1935, 1956-12] and French-Sudan (1937-04-03, 1956-02-25]); 1956 JA-AP uiug.30112106762005 (table corr. ~Nov 1954 — Dahomey List I +1 would narrow the Dahomey upper bound to ~1954-11); 1963 uiug.30112106762211 (corr. Nov 1961) and 1964 uiug.30112106762252 (corr. Nov 1962) — either could close the western-Niger bracket (1960-11, ...]. Each read must FIRST confirm the four-page STANDARD TIMES table exists in that edition.",
    },
    "mop233-loc-dahomey-1956-58-print": {
        "status": "open",
        "detail": "[Mop-up-233, 2026-11-12] NEW human/ILL leg: LoC Foreign Legal Gazettes ArcGIS dashboard (parent leg 5) lists Journal officiel de la colonie du Dahomey 1928-1941, 1943-1946, 1950-1952, 1956-1958 in PRINT at LoC (LCCN 2012217016). The 1956-1958 print run is a route to the Dahomey +1 adoption instrument (bracket (1935, 1956-12]). Earliest Benin holding in the dashboard is 1928; earliest Niger holding is 1933 (JO 1933-1956 print, LCCN sf80000678). Dashboard itself: https://loc.maps.arcgis.com/apps/dashboards/72089675f5e845f99d8e6c12e892b96a (219 jurisdictions).",
    },
    "mop233-guinea-1912-remainder": {
        "status": "open",
        "detail": "[Mop-up-233, 2026-11-12] JO Guinée 1912 remainder: No. 259 (15 mai 1912, printed pp. 259-265 — existence confirmed via the No. 260 patentes errata footnote) and Nos. 261-278 (Jul-Dec 1912) remain unread on the SGG portal. Also open: No. 253 date discrepancy — masthead 15 Février 1912 vs 'du 13 février 1912' cited in the geology circular reprinted in No. 254. The 1913 run (Nos. 279-300) and 1914 run (Nos. 301-324) are mapped; Nos. 284 and 302 read in full, both negative.",
    },
    "mop233-geneanet-annuaire-snippets": {
        "status": "open",
        "detail": "[Mop-up-233, 2026-11-12] LEAD ONLY: Geneanet Annuaire search snippets ('Eval. 1953' / 'Rec. avril 1965', volume years unidentified, premium-gated) — a weak lead for identifying which Annuaire volumes carry the legal-time list. Premium-gated; not an agent leg without a signed-in session. Van Gent email leg downgraded — his tz-list message shows no published issue list.",
    },
}
for k, v in NEW_FU.items():
    assert k not in fu, k
    fu[k] = v
prog["followups"]["date"] = "2026-11-12"
prog["followups"]["pass"] = "mop-up-233"

# ---------------------------------------------------------------- 4. research_progress.json completed[] + lock clear
prog["completed"].append({
    "id": "mop-up-233",
    "date": "2026-11-12",
    "summary": "Mop-up-233 (mop-232 AOF follow-through) via coordinator + 3 research passes + 5 parent live-browser sessions, all primary/PD/facts-only. 819 cities (+0), 1909 sources (+9), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — SUCCESSOR-ARK HUNT CLOSED AS A PHANTOM (parent leg 1, IMCCE click): the '1797 (premier volume) à 1969' link resolves to https://gallica.bnf.fr/ark:/12148/cb343785544/date; BnF catalogue cb343785544 (ISSN 0373-5117) runs 1797-1969, 'Devient' cb34350484f (1970-1976 only); the 2014 newsletter's '1797-1950' was the digitised-holdings range (NUMP-11581 <1797-1950 inc.>), not serial coverage — the 1951-1969 per-year arks sit under cb343785544 after all; registry note on src_mop231_imcce_newsletter_106 corrected. HEADLINE — BULLETIN 1911 VOLUME FOUND (parent leg 5 + Pass B): Bulletin officiel du Ministère des Colonies v.025 yr.1911 digitised on HathiTrust (Record 100184416, item uc1.a0002855948, 2,124 scans, PD in the US; catalogued under short title 'Bulletin officiel.'); volume-level hits for 'heure légale', '1077', 'Ponty', 'Afrique occidentale' ('fuseau' absent) — page-level co-occurrence is the mop-234 live-browser handoff; the 1912 volume (v.026) is missing everywhere digitised (holdings jump 1911 -> 1914 v.028; IA negative; Gallica uncheckable); CRL physical Carton 1D/3-10 holds the Bulletin from 1910 onward. HEADLINE — GUINEA 1912 MAP COMPLETE (parent leg 4): Nos. 253/254/255/256/257/260 read in full, all clean negatives for 'heure légale'/'1077'; 255/260 empty-body ambiguities resolved (slow ~30 s loads, full renders); 248/249 re-probed — real 404s, Dec-1911 gap is real; No. 253 date discrepancy flagged (masthead 15 Février 1912 vs 'du 13 février 1912' cited in No. 254); No. 259 (15 mai 1912, pp. 259-265) confirmed to exist via the No. 260 errata footnote, still unread. Pass C mapped 1913-15 (22/24/24 results) and read Nos. 284 (1913) + 302 (1914) in full, both negative. HEADLINE — GENEANET JO NIGER CLOSED AS A NEGATIVE (parent leg 3): Geneanet's JO du Niger title is 6 documents, 1933-1934 only (BnF FOL-LC12-357, ISSN 17296331) — no 1957/58/59 issues; keyword tests still blocked (anonymous view limit still in force; document viewing Premium-only). HEADLINE — LoC DASHBOARD READ (parent leg 5): Benin + Niger both in it (219 jurisdictions); earliest Benin 1928, earliest Niger 1933; NEW print route JO de la colonie du Dahomey 1956-1958 (LCCN 2012217016) for the Dahomey +1 instrument. HEADLINE — BULLETIN DE COLONISATION COMPARÉE CLOSED (Pass B, 20+ pages firsthand): reproduces JO AEF only, never JO AOF. HEADLINE — GALLICA BLOCKED AGAIN (parent leg 2, 6th consecutive run; Ray IDs a591bcbdef1d453b / a591be5b7e9d453b): Annuaire 1960/1961 'heure légale' tables + JO Soudan/Dahomey/Niger coverage all unread; do not re-try the same route without a changed condition. CORRECTIONS: (a) mop233-browser-loc-bulletin.json was written malformed (truncated, missing final brace) — repaired by the parent, now parses. (b) The followups bank item mop223-western-niger-plus1 carried a STALE bracket (1956-12, 1960-01-01]; corrected to (1960-11, ...] per mop-227. (c) Pass C recorded a still-pending permission request (approval c4d914f3-d616-4cd0-bba2-fb474df18aa4) at delivery; no route outcome depends on it. Brackets unchanged: Dahomey (1935, 1956-12]; western Niger (1960-11, ...]; French Sudan (1937-04-03, 1956-02-25]. Next legs (mop-234): live browser — HathiTrust PageTurner search on Bulletin 1911 (approval-notice discriminating test); Air Almanac 1948/1956/1963/1964 STANDARD TIMES tables (htids staged); Guinea 1912 remainder (259, 261-278); Gallica retry only on a changed condition; human — BnF reading leg JORN FOL-O3W-149 / CRL JORN microfilm FOG MF-235; LoC print JO Dahomey 1956-58 (LCCN 2012217016); LLMC in-library search; Daniel-only OldNews. Findings: hidden_files/mop233-{A,B,C}-findings.json, mop233-summary.json, mop233-browser-{gallica,imcce,geneanet,loc-bulletin,guinea}.json; encoder: tools/mop233_encode.py.",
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
assert after_sources == 1909, after_sources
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
entry = """## [0.274.0] - 2026-11-12

Mop-up-233 (mop-232 AOF follow-through) via coordinator + 3 research passes + 5 parent live-browser sessions, all primary/PD/facts-only. 819 cities (+0), 1909 sources (+9), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — SUCCESSOR-ARK HUNT CLOSED AS A PHANTOM (parent leg 1, IMCCE click): the '1797 (premier volume) à 1969' link resolves to https://gallica.bnf.fr/ark:/12148/cb343785544/date; BnF catalogue cb343785544 (ISSN 0373-5117) runs 1797-1969, 'Devient' cb34350484f (1970-1976 only); the 2014 newsletter's '1797-1950' was the digitised-holdings range (NUMP-11581 <1797-1950 inc.>), not serial coverage — the 1951-1969 per-year arks sit under cb343785544 after all; registry note on src_mop231_imcce_newsletter_106 corrected. HEADLINE — BULLETIN 1911 VOLUME FOUND (parent leg 5 + Pass B): Bulletin officiel du Ministère des Colonies v.025 yr.1911 digitised on HathiTrust (Record 100184416, item uc1.a0002855948, 2,124 scans, PD in the US; catalogued under short title 'Bulletin officiel.'); volume-level hits for 'heure légale', '1077', 'Ponty', 'Afrique occidentale' ('fuseau' absent) — page-level co-occurrence is the mop-234 live-browser handoff; the 1912 volume (v.026) is missing everywhere digitised (holdings jump 1911 -> 1914 v.028; IA negative; Gallica uncheckable); CRL physical Carton 1D/3-10 holds the Bulletin from 1910 onward. HEADLINE — GUINEA 1912 MAP COMPLETE (parent leg 4): Nos. 253/254/255/256/257/260 read in full, all clean negatives for 'heure légale'/'1077'; 255/260 empty-body ambiguities resolved (slow ~30 s loads, full renders); 248/249 re-probed — real 404s, Dec-1911 gap is real; No. 253 date discrepancy flagged (masthead 15 Février 1912 vs 'du 13 février 1912' cited in No. 254); No. 259 (15 mai 1912, pp. 259-265) confirmed to exist via the No. 260 errata footnote, still unread. Pass C mapped 1913-15 (22/24/24 results) and read Nos. 284 (1913) + 302 (1914) in full, both negative. HEADLINE — GENEANET JO NIGER CLOSED AS A NEGATIVE (parent leg 3): Geneanet's JO du Niger title is 6 documents, 1933-1934 only (BnF FOL-LC12-357, ISSN 17296331) — no 1957/58/59 issues; keyword tests still blocked (anonymous view limit still in force; document viewing Premium-only). HEADLINE — LoC DASHBOARD READ (parent leg 5): Benin + Niger both in it (219 jurisdictions); earliest Benin 1928, earliest Niger 1933; NEW print route JO de la colonie du Dahomey 1956-1958 (LCCN 2012217016) for the Dahomey +1 instrument. HEADLINE — BULLETIN DE COLONISATION COMPARÉE CLOSED (Pass B, 20+ pages firsthand): reproduces JO AEF only, never JO AOF. HEADLINE — GALLICA BLOCKED AGAIN (parent leg 2, 6th consecutive run; Ray IDs a591bcbdef1d453b / a591be5b7e9d453b): Annuaire 1960/1961 'heure légale' tables + JO Soudan/Dahomey/Niger coverage all unread; do not re-try the same route without a changed condition. CORRECTIONS: (a) mop233-browser-loc-bulletin.json was written malformed (truncated, missing final brace) — repaired by the parent, now parses. (b) The followups bank item mop223-western-niger-plus1 carried a STALE bracket (1956-12, 1960-01-01]; corrected to (1960-11, ...] per mop-227. (c) Pass C recorded a still-pending permission request (approval c4d914f3-d616-4cd0-bba2-fb474df18aa4) at delivery; no route outcome depends on it. Brackets unchanged: Dahomey (1935, 1956-12]; western Niger (1960-11, ...]; French Sudan (1937-04-03, 1956-02-25]. Next legs (mop-234): live browser — HathiTrust PageTurner search on Bulletin 1911 (approval-notice discriminating test); Air Almanac 1948/1956/1963/1964 STANDARD TIMES tables (htids staged); Guinea 1912 remainder (259, 261-278); Gallica retry only on a changed condition; human — BnF reading leg JORN FOL-O3W-149 / CRL JORN microfilm FOG MF-235; LoC print JO Dahomey 1956-58 (LCCN 2012217016); LLMC in-library search; Daniel-only OldNews. Findings: hidden_files/mop233-{A,B,C}-findings.json, mop233-summary.json, mop233-browser-{gallica,imcce,geneanet,loc-bulletin,guinea}.json; encoder: tools/mop233_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.273.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.274.0 prepended")
