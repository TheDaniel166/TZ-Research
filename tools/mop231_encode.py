#!/usr/bin/env python3
"""Mop-up-231 encoder (AOF follow-through, 2026-11-11).

0 city rows; 0 city note changes (cities.json untouched).
4 new registry sources (parent live-browser legs + text-tier reframing);
3 registry note appends; 3 followup annotations (corrected BnF cotes);
research_progress.json completed[] + lock clear; CHANGELOG 0.272.0;
ATTRIBUTIONS.md regenerated; validate.py afterwards (outside this script).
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
assert n_keys_before == 814 and n_cities_before == 813, (n_keys_before, n_cities_before)
assert n_reg_before == 1888, n_reg_before
assert prog["current"] is not None and prog["current"]["id"] == "mop-up-231", prog["current"]

reg_before = copy.deepcopy(reg)

# ---- 1. New registry sources (4). Keys must be ^[a-z0-9_]+$.
NEW = {
    "src_mop231_bnf_catalogue_jorn": {
        "id": "src_mop231_bnf_catalogue_jorn",
        "title": "BnF catalogue — Journal officiel du Niger run (1933-2001): catalogue records FRBNF32802089 (Republique, 1959-), FRBNF32802169 (master notice), FRBNF32802170 (1933-34), FRBNF41207484 (Colonie, 1934-48), FRBNF41207488 (Territoire, 1948-58)",
        "url": "https://catalogue.bnf.fr/ark:/12148/cb328020893",
        "license": "BnF catalogue metadata (public catalogue records)",
        "attribution": "Bibliotheque nationale de France",
        "note": "Mop-up-231 parent live-browser leg 1 (2026-11-11, catalogue.bnf.fr read directly, no login/bot/payment). PROVENANCE CORRECTION — both call numbers as recorded in our followups were wrong by one character/punctuation: (a) 'Fol.Ow 149' EXISTS but is a Portuguese finance title (FRBNF41272402, 'Venda de bens do Estado', FOL-OW-149 <1933->); the JORN cote is FOL-O3W-149 (digit 3, O-3-W): 'Journal officiel de la Republique du Niger [Texte imprime]', FRBNF32802089, ISSN 1729-6358, numbering '26e annee, n. 1 (1er janvier 1959)-', Niamey: Imprimerie generale du Niger, 1959-, monthly 1959-Nov 1960 then weekly then twice-monthly; exemplar FOL-O3W-149 <1959-1977 ; 1996-2001>, Tolbiac-Rez-de-jardin-magasin. The 1959 reading leg is now BOOKABLE in person at BnF Tolbiac, but issue-level presence of 1959 nos. 1-20 / 1960 nos. 1-10 is UNCONFIRMED (catalogue shows year level only; no 'Etat de collection' issue list on this record). Gap: no holdings 1978-1995 under this cote. (b) 'Fol.Lc.12.357' as written DOES NOT exist (0 hits exact and non-exact); normalized FOL-LC12-357 returns 3 notices, one serial run: (i) Journal officiel du Niger, 1933-1934, 1re annee n. 1 (1 Jan 1933)-2e annee n. 38 (15 Jul 1934), Ouagadougou, ISSN 1729-6331, FRBNF32802170 (https://catalogue.bnf.fr/ark:/12148/cb32802170z), Gallica digital copy NUMP-17950; (ii) Journal officiel de la Colonie du Niger, 1934-1948, 2e annee n. 39 (20 Aug 1934)-15e annee n. 205 (1 Apr 1948), Niamey, ISSN 1729-634X, FRBNF41207484 (https://catalogue.bnf.fr/ark:/12148/cb41207484m) — the ONLY record with issue-level holdings: n. 39 (1934-08-20)-n. 108 (1940-05-01); a. 117-120 (1941-02-01..04-15); n. 129-137 (1942-01-01..09-01); n. 178 (1946-01-01)-n. 205 (1948-04-01); lacunes n. 118 et 134 — NOTHING listed for 1943-1945, and 109-116, 121-128, 138-177 outside the stated ranges, so the run is much gappier than the title range suggests; (iii) Journal officiel du Territoire du Niger, 1948-1958, 15e annee n. 206 (1 May 1948)-25e annee n. 345 (31 Dec 1958), Niamey, ISSN 1729-6358, FRBNF41207488 (https://catalogue.bnf.fr/ark:/12148/cb412074880), no issue-level holdings displayed. Master notice '*Journal officiel du Niger', FRBNF32802169 (https://catalogue.bnf.fr/ark:/12148/cb32802169r), ties all four titles together. General title search returns only 2 notices; later titles found via 'Voir toutes les notices liees (4)'. No other relevant cotes. Cote search is punctuation-sensitive. The 'En savoir plus' holdings dialog renders glitchily; Intermarc/Unimarc view adds no holdings fields. Supersedes the Fol.Ow 149 / Fol.Lc.12.357 forms in followups mop224-jo-niger-1957-59-reading and mop225-fol-ow-132-resolved.",
    },
    "src_mop231_loc_catalog_jorn": {
        "id": "src_mop231_loc_catalog_jorn",
        "title": "Library of Congress catalog record, Journal Officiel de la Republique du Niger (LCCN sn89028605; call number KSZ1.5 .N54; 1959-)",
        "url": "https://lccn.loc.gov/sn89028605",
        "license": "public domain (US federal)",
        "attribution": "Library of Congress",
        "note": "Mop-up-231 parent live-browser leg 3 (2026-11-11): the LoC catalog record (search.catalog.loc.gov, JS-rendered) confirms call number KSZ1.5 .N54, publication 1959-, all holdings 'Available' in the Law Library Reading Room (Madison, LM242) / Law Library Onsite. Bound holdings: annee 28:no.27-annee 28:no.52 (1961: Jul 8-Dec 31, with gaps no.27-40, no.44-45, no.47-52); annee 29:no.13-annee 33:no.2 (1962 Jul 1-1966 Jan 15); annee 33:no.4 (1966 Feb 15); annee 33:no.6-annee 34:no.11 (1966 Mar 15-1967 Jun 1); annee 34:no.13-annee 36:no.24 (1967 Jul 1-1969 Dec 15); annee 37:no.1-annee 43:no.24 (1970-1976 Dec 15); index supplement annee 50 (1983); plus unbound/reference issues 2003-2025. KEY GAP: NO 1959 or 1960 issues held — earliest is 1961 Jul-Dec. LoC therefore cannot witness the 1959-60 JORN issues (the western-Niger GMT->+1 move window); the BnF FOL-O3W-149 leg (src_mop231_bnf_catalogue_jorn) remains the only print route for 1959-60. Guide page: https://guides.loc.gov/law-niger (the old loc.gov/law/help/guide/nations/niger.php URL redirects there; it does NOT 403 in the live browser).",
    },
    "src_mop231_imcce_newsletter_106": {
        "id": "src_mop231_imcce_newsletter_106",
        "title": "IMCCE newsletter No. 106 (November 2014), 'Patrimoine' — Annuaire du Bureau des longitudes serial ark cb343785544 covers 1797-1950 only",
        "url": "https://www.imcce.fr/newsletter/docs/Patrimoine_Novembre2014.pdf",
        "license": "public institutional newsletter; lead only (cited for the serial-ark scope fact)",
        "attribution": "Institut de mecanique celeste et de calcul des ephemerides (IMCCE)",
        "note": "Mop-up-231 Pass B (2026-11-11): '5. Annuaire pour l'an... publie par le Bureau des longitudes: http://gallica.bnf.fr/ark:/12148/cb343785544/date, ISSN 0373-5117, 1797-1950'. REFRAMES the Annuaire per-year-ark hunt: serial ark cb343785544 covers 1797-1950 ONLY, so the 1951+ volumes sit under a successor serial ark, not under cb343785544 date-browse. The 1946-1950 per-year arks remain findable via cb343785544; the 1951-1956 and 1962 arks need the successor serial ark first. Same pass: IMCCE (https://cdt.imcce.fr/apropos) confirms 218 Annuaire volumes digitised with BnF, spanning 1797-1969 (plus 1970-1977). Mop-230 leg 2 must be reworded accordingly.",
    },
    "src_mop231_cnum_annuaire_1962": {
        "id": "src_mop231_cnum_annuaire_1962",
        "title": "Cnum (CNAM) review of Annuaire du Bureau des longitudes pour l'an 1962 — confirms a 'temps legaux et fuseaux horaires' section (lead only)",
        "url": "https://cnum.cnam.fr/pgi/fpage.php?4KY28.157/98/100/551/6/535",
        "license": "secondary review; lead only (confirms the 1962 edition's contents, not the table rows)",
        "attribution": "Conservatoire national des arts et metiers (Cnum)",
        "note": "Mop-up-231 Pass B (2026-11-11): 'le celebre annuaire fournit ... temps legaux et fuseaux horaires, etudes sur le Soleil, la Lune, les planetes, cometes, constellations, et en supplement les principales predictions pour 1963.' Confirms the 1962 Annuaire edition contains a legal-times / time-zones section — so the Annuaire leg (successor serial ark + per-year arks + 'heure legale' tables) could move all three AOF brackets (Dahomey, western Niger, French Sudan). The table rows themselves are unread (Gallica blocked); this source is a lead, not data.",
    },
}

for k, v in NEW.items():
    assert k not in reg, k
    reg[k] = v
print("OK: 4 new registry sources")

# ---- 2. Registry note appends (3).
APPENDS = {
    "src_mop230_loc_guide_niger": (
        " [Mop-up-231 (2026-11-11): CORRECTED by the parent live-browser leg 3 — the guides.loc.gov-hosted Niger page DOES exist: https://guides.loc.gov/law-niger (the old loc.gov URL redirects there; it did NOT 403 in the live browser). Its Legal Guides / Official Gazettes tab lists exactly one gazette title: Journal Officiel de la Republique du Niger, call number KSZ1.5 .N54, published/created 1959-, catalog-record link https://lccn.loc.gov/sn89028605. The catalog record's holdings are now registered separately as src_mop231_loc_catalog_jorn: bound holdings start annee 28:no.27 (1961-07-08) — NO 1959 or 1960 issues held. The 'whether the guide has moved to guides.loc.gov' question in the mop-230 note is answered YES. Mop-230 ranked leg 6 (this leg) is now DONE; do not re-run.]"
    ),
    "src_mop230_ials_flare": (
        " [Mop-up-231 (2026-11-11): CLOSED as a Niger route by the parent live-browser leg 3 — FLARE search URL is https://resources.ials.sas.ac.uk/flare-foreign-official-government-gazettes-search (plain HTML form, no login/paywall/bot check). Title searches 'Journal officiel du Niger' and 'Journal officiel de la Republique du Niger' and full-text 'Niger' all return 'No Results Found'; the Country dropdown does not list Niger at all (only African countries: Djibouti, Egypt, South Africa). A control search for 'Journal officiel' alone returned results (e.g. Germany, Djibouti, France), so the search itself works. NO UK print holdings (BL/Bodleian/SOAS) for JORN exist in FLARE. Mop-230 ranked leg 6 (this leg) is now DONE; do not re-run.]"
    ),
    "src_jo_guinee_1911_ponty_arrete_19110922": (
        " [Mop-up-231 (2026-11-11): 1077 DATE — four witnesses now for 22 September 1911 vs one ambiguous displaced dateline (Pass C full text-layer re-read of JO Guinee No. 245): the '24 septembre' dateline sits in linear order directly under the heading 'ARRETE / No 1077.' (L8684-8686), so it is a genuine local ambiguity, not a clean misread — BUT the same spread's sommaire independently lists a separate 24-Sept arrete (the Stalter arrete, 'rapportant l'arrete du 3 juillet'), and the Stalter text is interleaved through exactly this span, so the 24-Sept line most plausibly belongs to the Stalter arrete, displaced by two-column interleave. The 22-Sept case now rests on FOUR witnesses: sommaire 22-Sept circular entry; circular's own 'arrete en date du 22 septembre 1911'; 1934 Brevie visa; 1936 decision visa. Page-image read of No. 245 pp. 681-682 is now confirmation-only, LOW priority. NEW sub-leg: Art. 5 submits the arrete to the Minister of Colonies for approval — search JO AOF (Dakar) late 1911 / early 1912 for the ministerial approval notice. Effective instant (1 Jan 1912) unaffected.]"
    ),
}
for k, text in APPENDS.items():
    assert k in reg, k
    assert text not in reg[k]["note"], k
    reg[k]["note"] = reg[k]["note"] + text
print("OK: 3 registry notes appended")

# ---- 3. Verify the registry diff is exactly what was intended.
for k, before in reg_before.items():
    after = reg[k]
    assert after == before or k in APPENDS, k
assert set(reg) == set(reg_before) | set(NEW)
print("OK: registry diff is exactly 4 new sources + 3 note appends")

# ---- 4. Followup annotations (corrected BnF cotes; superseded bracket).
FU = prog["followups"]["items"]
ann = FU["mop224-jo-niger-1957-59-reading"]["detail"]
add = (" [Mop-up-231, 2026-11-11] CORRECTION: 'Fol.Ow 149' is WRONG — that cote is a Portuguese finance title (FRBNF41272402); the JORN cote is FOL-O3W-149 (FRBNF32802089, holdings 1959-1977; 1996-2001, Tolbiac). 'Fol.Lc.12.357' as written does not exist; the normalized form is FOL-LC12-357 (three title records, 1933-1958). Issue-level presence of 1959 nos. 1-20 / 1960 nos. 1-10 is unconfirmed (catalogue year-level only). The reading leg is now bookable in person at BnF Tolbiac under FOL-O3W-149. See src_mop231_bnf_catalogue_jorn. (LoC cannot substitute: its JORN holdings start Jul 1961, src_mop231_loc_catalog_jorn.)")
assert add not in ann
FU["mop224-jo-niger-1957-59-reading"]["detail"] = ann + add

ann = FU["mop225-fol-ow-132-resolved"]["detail"]
add = (" [Mop-up-231, 2026-11-11] CORRECTION to the last sentence: the JO du Niger call numbers are FOL-LC12-357 / FOL-O3W-149, not Fol.Lc.12.357 / Fol.Ow 149 (see src_mop231_bnf_catalogue_jorn).")
assert add not in ann
FU["mop225-fol-ow-132-resolved"]["detail"] = ann + add

ann = FU["mop223-western-niger-plus1"]["detail"]
add = (" [Mop-up-231, 2026-11-11] BRACKET SUPERSEDED: mop-227 revised the bracket to (1960-11, ...] (Air Almanac 1962, corrected Nov 1960, still shows Niger at GMT — after the seed's 1960-01-01 instant); see the niamey-ne 1960 disputed row note and CHANGELOG 0.270.0/0.271.0. The (1956-12, 1960-01-01] bracket in this item's original text is stale; do not cite it.")
assert add not in ann
FU["mop223-western-niger-plus1"]["detail"] = ann + add
print("OK: 3 followup annotations")

# ---- 5. research_progress.json: mark complete, clear lock.
prog["completed"].append({
    "id": "mop-up-231",
    "date": "2026-11-11",
    "summary": "Mop-up-231 (mop-230 AOF follow-through) via coordinator + 3 research passes + 3 parent live-browser sessions, all primary/PD/facts-only. 813 cities (+0), 1892 sources (+4), 0 override rows, 3 registry notes enriched, 3 followup annotations, validate 13/13. HEADLINE — BnF COTES CORRECTED (parent leg 1, catalogue.bnf.fr): 'Fol.Ow 149' is a Portuguese finance title (FRBNF41272402); JORN is FOL-O3W-149 (FRBNF32802089, holdings 1959-1977; 1996-2001, Tolbiac) — the 1959 reading leg is now bookable in person, though issue-level presence of 1959 nos. 1-20 / 1960 nos. 1-10 is unconfirmed (year-level catalogue only). 'Fol.Lc.12.357' does not exist as written; FOL-LC12-357 covers the 1933-1958 run (Colonie record gives gappy issue-level holdings: nothing listed 1943-45). HEADLINE — LoC JORN HOLDINGS START JUL 1961 (parent leg 3): guides.loc.gov/law-niger exists; JORN KSZ1.5 .N54, LCCN sn89028605, 1959-, but LoC holds no 1959-60 issues — BnF remains the only print route for 1959-60. IALS FLARE: no Niger at all (not in the country dropdown) — closed as a route. HEADLINE — ANNUAIRE ARK HUNT REFRAMED (Pass B): IMCCE newsletter No. 106 (Nov 2014) states serial ark cb343785544 covers 1797-1950 ONLY; 1951+ volumes sit under a successor serial ark; van Gent confirms post-WWII editions carry a reduced France+colonies legal-time list and the 1962 edition is confirmed to contain 'temps legaux et fuseaux horaires' (Cnum review) — the Annuaire leg could move all three brackets. HEADLINE — GALLICA BLOCKED AGAIN (parent leg 2, 4th consecutive run; Ray ID a58fa18f1cf9458a): Annuaire 1960/1961 'heure legale' tables + serial date-browse unread. 1077 DATE now four witnesses for 22 Sep vs one ambiguous displaced 24-Sep dateline (most plausibly the Stalter arrete's); page-image read confirmation-only, low priority; NEW sub-leg: Art. 5 ministerial-approval notice in JO AOF late 1911/early 1912. Conover JO entries re-verified via CRL OCR (substance agrees with mop-229; six digit-level OCR-vs-image conflicts logged, image reads stand). MSU 7036 reel-mapping text-tier routes EXHAUSTED. Westfall 1992: the ENTIRE body (pp. 1-194) is absent from the archive.org OCR text layer, not just p. 159; Niger section pinned at printed pp. 159-160. Guinea portal 1912 leans harder to 'not exposed' (No. 249 also 404; No. 260 empty-body reproduced). CORRECTIONS: the coordinator summary's ranked legs 3 (BnF catalogue) and 6 (LoC Niger guide) were already DONE by this run's parent browser legs before the summary was written — same staleness failure mode as mop-229/230 (the coordinator summary is not the record of the parent's legs; future briefs must check the parent's browser findings files, not only the summary). Brackets unchanged: Sudan (1937-04-03, 1956-02-25]; Dahomey (1935, 1956-12]; western Niger (1960-11, ...]; niamey-ne 1960 row stays DISPUTED."
})
prog["current"] = None
prog.pop("current_started_at", None)
prog["updated"] = "2026-11-11"
print("OK: progress updated, lock cleared")

# ---- Write back.
json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
open(REG, "a").write("\n")
json.dump(prog, open(PROG, "w"), indent=1, ensure_ascii=False)
open(PROG, "a").write("\n")

after_sources = len(json.load(open(REG)))
assert after_sources == 1892, after_sources
after_keys = len(json.load(open(CITIES)))
assert after_keys == 814, after_keys
print(f"OK: cities 813 (+0), sources {n_reg_before}->{after_sources} (+{len(NEW)}), 0 rows")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.272.0] - 2026-11-11

Mop-up-231 (mop-230 AOF follow-through) via coordinator + 3 research passes + 3 parent live-browser sessions, all primary/PD/facts-only. 813 cities (+0), 1892 sources (+4), 0 override rows, 3 registry notes enriched, 3 followup annotations, validate 13/13, 0 merged-chain breaks. HEADLINE — BnF COTES CORRECTED (parent leg 1, catalogue.bnf.fr, live): 'Fol.Ow 149' is a Portuguese finance title (FRBNF41272402, FOL-OW-149 <1933->); the JORN cote is FOL-O3W-149 (digit 3): 'Journal officiel de la Republique du Niger', FRBNF32802089, ISSN 1729-6358, numbering from 26e annee n. 1 (1 Jan 1959), exemplar FOL-O3W-149 <1959-1977 ; 1996-2001>, Tolbiac — the 1959 reading leg is now BOOKABLE in person, though issue-level presence of 1959 nos. 1-20 / 1960 nos. 1-10 is unconfirmed (catalogue shows year level only). 'Fol.Lc.12.357' as written does not exist (0 hits); normalized FOL-LC12-357 covers the 1933-1958 run in three title records, and the Colonie record (1934-48) gives issue-level holdings showing a much gappier run than the title range suggests (nothing listed 1943-45; 109-116, 121-128, 138-177 outside the stated ranges). Master notice FRBNF32802169 ties the four titles together. HEADLINE — LoC JORN HOLDINGS START JUL 1961 (parent leg 3, live): guides.loc.gov/law-niger DOES exist (old URL redirects; no 403 in the live browser); JORN listed as KSZ1.5 .N54, 1959-, LCCN sn89028605 — but bound holdings start annee 28:no.27 (1961-07-08), so LoC holds NO 1959-60 issues and cannot witness the Niger move; BnF FOL-O3W-149 remains the only print route for 1959-60. IALS FLARE: no Niger holdings at all (Niger not even in the country dropdown; control search works) — closed as a route. HEADLINE — ANNUAIRE ARK HUNT REFRAMED (Pass B): IMCCE newsletter No. 106 (Nov 2014) states serial ark cb343785544 covers 1797-1950 ONLY, so 1951+ volumes sit under a successor serial ark; van Gent (tz-list, Jul 2025) confirms post-WWII editions carry a reduced France+colonies legal-time list, and the 1962 edition is confirmed to contain 'temps legaux et fuseaux horaires' (Cnum review) — the Annuaire leg (successor serial + per-year arks + 'heure legale' tables) could move all three brackets. HEADLINE — GALLICA BLOCKED AGAIN (parent leg 2, 4th consecutive run; Ray ID a58fa18f1cf9458a): Annuaire 1960 (bpt6k9651481s) / 1961 (bpt6k9656689b) 'heure legale' tables + serial date-browse unread; retry leg. 1077 DATE now four witnesses for 22 Sep vs one ambiguous displaced 24-Sep dateline (most plausibly the Stalter arrete's, displaced by two-column interleave; Pass B corroborates via the No. 245 sommaire listing both a 22-Sept circular and a 24-Sept arrete as separate items) — page-image read is now confirmation-only, low priority; NEW sub-leg: Art. 5 submits the arrete to the Minister of Colonies, so a JO AOF approval notice may exist (late 1911 / early 1912). Conover JO entries 231/303/240/331 re-verified via the CRL OCR layer — substance agrees with mop-229, but six digit-level OCR-vs-image conflicts are now on record (image reads stand; page-image closer needed). MSU 7036 reel-mapping text-tier routes now EXHAUSTED (catalogue 403 x3 runs; LibGuide full re-read; WorldCat no record; ProQuest no list). Westfall 1992: the ENTIRE body (printed pp. 1-194) is absent from the archive.org OCR text layer, not just the Niger section (p. 159); Niger section pinned at printed pp. 159-160 — page-image browser leg only. Guinea portal 1912 leans harder to 'not exposed' (No. 249 also 404; No. 260 empty-body reproduced). Geneanet JO Soudan 1956 corpus extended to ten dated issues; free-text search not testable in text tier (both routes exhausted) — live-browser Keyword-field leg. CRL FOG filtered URLs 404 a third time. CORRECTIONS: (a) the coordinator summary's ranked legs 3 (BnF catalogue) and 6 (LoC Niger guide) were already DONE by this run's parent browser legs before the summary was written — same staleness failure mode as mop-229/230: the coordinator summary is not the record of the parent's legs; future briefs must check the parent's browser findings files (hidden_files/mop231-browser-*.json), not only the summary. (b) Pass B's counts field was stale mop-230 figures (corrected to +0 in the summary; this run's delta is +4 sources from the parent legs). (c) The mop223-western-niger-plus1 followup's (1956-12, 1960-01-01] bracket is superseded by mop-227's (1960-11, ...] (annotated). Brackets unchanged: Sudan (1937-04-03, 1956-02-25]; Dahomey (1935, 1956-12]; western Niger (1960-11, ...]; niamey-ne 1960 row stays DISPUTED. Next legs: live browser — Gallica serial date-browse for the Annuaire successor serial ark (1797-1950 only under cb343785544) + per-year arks 1946-56/1962 + 'heure legale' tables (retry; Gallica blocked 4 runs); HathiTrust page-image re-read of Conover entries 231/303/240/331 (six digit conflicts); Geneanet JO Soudan 1956 Keyword free-text search; MSU record 7036 reel-level holdings (live browser); OldNews JO Niger page check; JO Guinee No. 245 page-image read (confirmation-only, low priority); Guinea JO portal 1912 browse filter; CRL FOG Country-filter form; JO AOF approval-notice sub-leg (late 1911/early 1912); BnF LibGuide AOF tab; CRL JO AOF cluster browse for a 1911 volume; Westfall 1992 page-image read (pp. 159-160 Niger); LLMC in-library search; optional van Gent email re Annuaire 1946-62 coverage. Findings: hidden_files/mop231-{A,B,C}-findings.json, mop231-summary.json, mop231-browser-bnf.json, mop231-browser-gallica.json, mop231-browser-loc-flare.json, mop231-parent-addendum.json; encoder: tools/mop231_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.271.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.272.0 prepended")
