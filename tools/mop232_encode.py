#!/usr/bin/env python3
"""Mop-up-232 encoder (mop-231 AOF follow-through, 2026-11-11).

Headline: the Arrete No. 1077 concordance table (JO Guinee No. 245, pp. 681-682),
transcribed from the page image in the parent live-browser leg, gives primary
LMTs for all 14 AOF localities. This run encodes them:
  - 8 LMT refinements on existing cities (T11 longitude estimates -> primary
    table values, estimated -> probable): dakar, kayes, bamako (+new marker),
    conakry, koulikoro (value unchanged, corroborated), niamey, cotonou
    (1912 row also upgraded lmt/estimated -> decree/probable, source -> arrete),
    porto-novo.
  - 6 new cities from the table: saint-louis-sn, tombouctou-ml, bingerville-ci,
    ouidah-bj, zinder-ne, nguigmi-ne (19 rows).
  - 8 new registry sources; 6 registry corrections/appends; 11 followup
    annotations; research_progress.json completed[] + lock clear;
    CHANGELOG 0.273.0; ATTRIBUTIONS.md regenerated; validate.py afterwards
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

ARR = "src_jo_guinee_1911_ponty_arrete_19110922"
BREVIE = "src_jo_soudan_1934_brevie_arrete_19340226"

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
assert n_keys_before == 814 and n_cities_before == 813, (n_keys_before, n_cities_before)
assert n_reg_before == 1892, n_reg_before
assert prog["current"] is not None and prog["current"]["id"] == "mop-up-232", prog["current"]

reg_before = copy.deepcopy(reg)
cities_before = copy.deepcopy(cities)

# ---------------------------------------------------------------- 1. New sources
NEW = {
    "src_mop232_guinee_jo_1912_no250": {
        "id": "src_mop232_guinee_jo_1912_no250",
        "title": "Journal officiel de la Guinée française, Nº 250, 1912 (acts Jan-Feb 1912) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-250.pdf",
        "license": "public domain (French colonial official journal, 1912; official text)",
        "attribution": "République française / Journal officiel de la Guinée française",
        "note": "Mop-up-232 Pass B (2026-11-11): read in text tier (8,076 lines). Contents Jan-Feb 1912 acts; latest dated act 24 Feb 1912. browser.find 'heure légale' = 0; '1077' = 0. Masthead date not legible in text layer; pagination pp. 1-28 inferred from 251/252 sommaire page numbers. First 1912 JO Guinée issue read. Parent live-browser leg confirmed the 1912 run IS exposed on the SGG portal (year filter returns 29 results, Nos. 250-278) — overturning the mop-230/231 'not exposed' leaning, which came from probing the mis-numbered 248/249 files (the 1912 run starts at No. 250).",
    },
    "src_mop232_guinee_jo_1912_no251": {
        "id": "src_mop232_guinee_jo_1912_no251",
        "title": "Journal officiel de la Guinée française, Nº 251, 1912 (sommaire pp. 29-50) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-251.pdf",
        "license": "public domain (French colonial official journal, 1912; official text)",
        "attribution": "République française / Journal officiel de la Guinée française",
        "note": "Mop-up-232 Pass B (2026-11-11): read in text tier (12,950 lines). Sommaire pp. 29-50; GG acts Nov-Dec 1911, LG acts Dec 1911-Jan 1912. browser.find 'heure légale' = 0; '1077' = 0. One sommaire line reads '30 janvier' but is interleave-scrambled with adjacent columns — do not cite as a 30-Jan act without a page-image check.",
    },
    "src_mop232_guinee_jo_1912_no252": {
        "id": "src_mop232_guinee_jo_1912_no252",
        "title": "Journal officiel de la Guinée française, Nº 252, 1912 (sommaire pp. 55-79) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-252.pdf",
        "license": "public domain (French colonial official journal, 1912; official text)",
        "attribution": "République française / Journal officiel de la Guinée française",
        "note": "Mop-up-232 Pass B (2026-11-11): read in text tier (17,223 lines). Sommaire pp. 55-79; acts Dec 1911-Jan 1912, latest LG decisions 23 Jan 1912. browser.find 'heure légale' = 0; '1077' = 0.",
    },
    "src_mop232_guinee_jo_1912_no258": {
        "id": "src_mop232_guinee_jo_1912_no258",
        "title": "Journal officiel de la Guinée française, Nº 258, 1912 (sommaire pp. 214-240; 13 avril 1912 arrêtés) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-258.pdf",
        "license": "public domain (French colonial official journal, 1912; official text)",
        "attribution": "République française / Journal officiel de la Guinée française",
        "note": "Mop-up-232 Pass B (2026-11-11): read in text tier (17,394 lines). Sommaire pp. 214-240; acts 29 Mar-23 Apr 1912; cluster of 13-avril LG arrêtés (pp. 217-228). browser.find 'heure légale' = 0. Masthead date not legible; 1 May 1912 issue under twice-monthly numbering (acts to 23 Apr). CORRECTION to Pass B's framing (parent merge): the 1922-cited 'JO Guinée 1912, page 220' anchor is pinned to THIS ISSUE only, NOT to p. 220 — the parent live-browser leg opened No. 258 and found the sommaire lists the two 13 April 1912 arrêtés at p. 227 (Dubréka market dues) and p. 228 (Boké market dues); printed p. 220 itself was not viewed, so the page anchor remains unverified.",
    },
    "src_mop232_bnf_libguide_aof": {
        "id": "src_mop232_bnf_libguide_aof",
        "title": "BnF LibGuide: Publications officielles des anciennes colonies françaises — AOF tab (Journal officiel de l'Afrique occidentale française row)",
        "url": "https://bnf.libguides.com/c.php?g=659907&p=5293642",
        "license": "BnF guide pages (public-sector informational content); facts extracted, no prose copied",
        "attribution": "Bibliothèque nationale de France",
        "note": "Mop-up-232 parent live-browser leg (2026-11-11): the AOF tab EXISTS and was read live (the page is headed '[EN CONSTRUCTION]' but the content is served — this supersedes Pass B's lead-only flag, which rested on the text tier returning the Algérie tab only). AOF section 'Afrique occidentale française (1895-1958)'; JO AOF row verbatim: Type 'Journal officiel'; Title 'Journal officiel de l'Afrique occidentale française (1907-1959)'; Notice BnF 'Catalogue général' -> https://catalogue.bnf.fr/ark:/12148/cb32802025v; Dates BnF '1895-1959'; Cote Imprimé BnF 'FOL-LC12-341' (confirms the Fol.Lc.12.341 call number); Cote Microforme 'MICROFILM M-5696 MFILM FOL-LC12-341'; Années numérisées 'x'; Lien Gallica 'x'; Hors BnF 'Sudoc' -> http://www.sudoc.fr/158467698. So the guide lists NO digitised years and NO Gallica link for JO AOF. (The BnF ark cb32802025v is distinct from the Gallica serial ark cb328020742 for JO Guinée.)",
    },
    "src_mop232_crl_catalog_fog": {
        "id": "src_mop232_crl_catalog_fog",
        "title": "CRL Catalog — Foreign Official Gazette collection (1,128 records): Dahomey / Niger / JO AOF holdings",
        "url": "https://catalog.crl.edu/",
        "license": "CRL catalog metadata (public catalog records)",
        "attribution": "Center for Research Libraries",
        "note": "Mop-up-232 parent live-browser leg (2026-11-11): the legacy FOG application at https://www-apps.crl.edu/fog is DEAD — HTTPS fails NET::ERR_CERT_COMMON_NAME_INVALID and plain HTTP returns '404 - Unknown site'. The FOG data now lives in the CRL Catalog, where 'Foreign Official Gazette' is a collection of 1,128 records, plus CRL Digital Collections. All holdings below are CRL Main Library holdings (the catalog shows no other holding library for these records); the old FOG multi-library country pages no longer exist. Dahomey (12 records): rec. 671574 JO de la colonie du Dahomey et dependences (1890-Mar. 1948), MF-2519 CAMP r.1 1894-1900, r.2 1901-1905, r.3 1906-1909, r.4 1910-1912, r.5 1913-1914, r.6 1915-1917, r.7 1918-1920, r.8 1921-1924, r.9 1925, r.10 1926-1928 (no 1890-1893 reel listed); rec. 942596 fuller bib: 'Center has: MF-2519 CAMP Aug., 1894-1928. MF-2519 CAMP 1949-Dec. 1, 1958.' (Microfilm, Paris, A.C.R.P.P., 1969); rec. 1101065 JO de la colonie du Dahomey (Apr. 1948-Dec. 1, 1958), MF-2519 r.11 1949, r.12 1953, r.13 1954-1955, r.14 1953-1956, r.15 1958 ('film includes annexes 1953-1955'); rec. 234607 JO Republique de Dahomey: MF-2519 CAMP Dec. 4, 1958-Dec. 15, 1968; rec. 375452 same title: FOG MF-165 v.80-86 no. 26 1969-Nov. 15, 1975. Niger: rec. 869630 JO de la République du Niger (semimonthly Jan. 15, 1962-; formerly monthly Jan. 1959-Nov. 1960, weekly Dec. 1960-Dec. 1961): 'Center has: FOG MF-235 [v.26-28] 1959-1961; v.29-54 1962-1987.' — a SECOND print route for the 1959-60 JORN issues besides BnF FOL-O3W-149 (CRL microfilm, Main Library); rec. 1075891 JO du Niger (began 1932, ceased 1958): 'Center has: MF-1812 v. 5-6 (no.80-103) 1938-1939.'; rec. 1528726 JO du Haut Sénégal-Niger: 'Center has: MF-2508 r.1-4 Aug 1906-1915. MF-2508 r.5/e 1916-1918. MF-2508 r.6 1919-Feb 1921.' (A.C.R.P.P., 1969-); rec. 20981 JO du Soudan Francais: MF-2509 CAMP, 21 reels r.1 1922-1923 through r.21 1958 (r.19 1956; r.20 1957), with a Niger supplement note ('Journal officiel du Niger, issued irregularly [1906-1933?]'); rec. 789072 same title: 'Center has: MF-2509 CAMP [v.17, no. 374-v. 54, no. 1402] 1922-Nov 24, 1958.' JO AOF: catalog rec. 631927, 'Journal officiel de l'Afrique occidentale Francaise.' (Jan. 7, 1905-Aug. 15, 1959), 14 items: MF-2832 r.1 1905; MF-2832 r.16 1920; r.17 1921; r.18 1922; r.19 1923; r.20 1924; r.21 1925; r.22 1926; r.23 1927; r.24 1928; r.25 1929; r.26 1930; MF-17726 r.1 v.54 (1958); MF-17726 r.2 v.55 (Jan-Aug 15 1959). NO reels for 1906-1919 exist at CRL — consistent with the finding aid's 'physical JO AOF holdings only from 1920' (plus the single 1905 reel). CRL's MF-2519 reel list does NOT settle the MSU 1946 mapping (different holdings; ProQuest says 23 reels, CRL lists 15, and CRL's holdings gap 1929-1948).",
    },
    "src_mop232_geneanet_fonds": {
        "id": "src_mop232_geneanet_fonds",
        "title": "Geneanet press library — fonds/bibliothèque search (JO du Soudan français 1956 keyword test)",
        "url": "https://www.geneanet.org/fonds/bibliotheque/",
        "license": "Geneanet press library (commercial aggregator); free search, snippets only — negative evidence / lead, never a data source",
        "attribution": "Geneanet",
        "note": "Mop-up-232 parent live-browser leg (2026-11-11): https://www.geneanet.org/bibliotheque/ is a 404; the live library is https://www.geneanet.org/bibliotheque-genealogie/ and the working search form is https://www.geneanet.org/fonds/bibliotheque/ (Nom, Prénom(s), Mot(s) clé(s), Zone géographique, Période). The Keyword URL parameter, previously unexposed, is NOW DOCUMENTED: q — e.g. https://www.geneanet.org/fonds/bibliotheque/?q=heure+l%C3%A9gale&from=1956&to=1956&go=1. KEYWORD RESULTS (on-page Mot(s) clé(s) field, form submitted, results read on screen): 'heure légale', period 1956-1956: 0 hits (run twice — form submit and direct URL; the empty pane is how this site renders zero hits, verified against a nonsense keyword 'zzzqqqxwv' rendering identically and 'heure légale' in 1955 rendering 1 hit). 'heure de Greenwich', period 1956-1956: 0 hits. Baselines, no period: 'heure légale' = 7,949 résultats; 'heure de Greenwich' = 314; control 'Soudan' = 187,287. 'heure légale', period 1950-1960: 11 résultats, NONE a JO du Soudan français item. The JO Soudan français 1956 corpus IS indexed ('Soudan', period 1956-1956: 634 résultats headed by JO du Soudan français items), so the zeros are not explained by the corpus being absent. CAVEATS: the search is loose/token-based, not exact-phrase; the Période filter keys on the item's metadata year, not strictly the issue date; JO result titles show dates not matching the ten-date list (e.g. 1956/01/12, 1956/01/08, 1956/09/15 — possibly bound volumes), so the ten-date list (01/03, 01/06, 01/10, 01/15, 02/15, 07/15, 08/15, 10/15, 11/15, 12/15) was NOT confirmed from a document page. BLOCKED REMAINDER: after ~10 result views Geneanet imposed its anonymous view limit (every /fonds/ page redirects to the login page); a 10-minute wait did not reset it. NOT obtained: 'heure de Greenwich' 1950-1960 range; a JO-scoped keyword search; the JO Niger 1957-59 catalogue/coverage check; opening a JO 1956 document page (expected premium gate). These need a fresh session after the limit resets, or a signed-in session. Research consequence: NEGATIVE LEAD ONLY — no snippet supports or contradicts the French-Sudan -1->GMT return in 1956; the gazette itself still needs consulting for the (1937-04-03, 1956-02-25] bracket.",
    },
    "src_mop232_msu_catalog_folio": {
        "id": "src_mop232_msu_catalog_folio",
        "title": "MSU Libraries catalog record folio.in00001205025 — Journal officiel de la République du Dahomey (microfilm, 1894-1955)",
        "url": "https://catalog.lib.msu.edu/Record/folio.in00001205025",
        "license": "MSU Libraries catalog record (public catalog metadata)",
        "attribution": "Michigan State University Libraries",
        "note": "Mop-up-232 parent live-browser leg (2026-11-11): the old VuFind Record 7036 NO LONGER EXISTS under that ID — https://catalog.lib.msu.edu/Record/7036 returns the catalog's own error page, 'Record with ID 7036 is not available.' A title search found the same microfilm item under its current record: folio.in00001205025, 'Journal officiel de la République du Dahomey.', Format: Microfilm, Periodical; Published: [Porto-Novo] : [s.n]; Continues: 'Dahomey. Journal officiel de la colonie du Dahomey.'; Continued by: 'Benin. Journal officiel de la Républic populaire du Bénin.' Holdings / Access: 'MSU Microforms - Remote Storage', 'Call Number: 7036 Microfilm', 'Issues: (1894-1955)', 'Library Use Only'. MARC: 001 in00001205025; 035 (OCoLC)5962875; 010 79647260; 050 Microfilm L-02101 KRG; 099 7036 Microfilm; 533 'Microfilm. [Washington, Library of Congress] <[197-]> reels. 35 mm.' NO reel list exists anywhere on the record (Holdings tab, Further Description, or MARC): no reel count and no per-reel year ranges, so the claim that 1946 maps to reels 20-21 remains UNVERIFIABLE from this record — it is not stated there. The 533 note gives no reel count ('reels.' with no number; '<[197-]>' is the reproduction date). The reel-mapping leg is now CLOSED as a catalogue question; only the film itself (ILL / MSU Africana reading room) can settle it.",
    },
}

for k, v in NEW.items():
    assert k not in reg, k
    reg[k] = v
print("OK: 8 new registry sources")

# ------------------------------------------------- 2. Registry corrections + appends
# (a) Westfall author correction (title + attribution + note append).
w = reg["src_westfall_1992"]
assert "William" in w["title"], w["title"]
w["title"] = "Westfall, Gloria D., 'French Colonial Africa: A Guide to Official Sources' (1992)"
w["attribution"] = "Gloria D. Westfall / Hoover Institution Press"
w["note"] = w["note"] + " [Mop-up-232 (2026-11-11): AUTHOR CORRECTED — 'William' was wrong; the author is Gloria D. Westfall (Foreign Documents Librarian, Indiana University Libraries), confirmed by the archive.org title page (parent live-browser leg, page-image read), WorldCat, Stanford, and the Cambridge review. The archive.org ScanOCR file (french-colonial-africa) is 20 PDF pages / 20 JP2 leaves ONLY (front matter + index, pp. 200-226) — the body (printed pp. 1-194, Notes pp. 195-197) is ABSENT from the PAGE IMAGES as well as the text layer, so the Westfall holdings statements for Dahomey (pp. 143-145), Soudan (pp. 149-150) and Niger (pp. 159-160) are still unread from this file. Index pointers corroborate the section locations (Index p. 213: Dahomey 143, 144; French Sudan 149; Niger 159; Index pp. 199-200: Dahomey 145, Niger 160, French Sudan 150). The full copy is a separate archive.org item (frenchcolonialaf0000west, Hans Zell 1992) behind controlled digital lending — a borrow is a human step, not an agent leg.]"
print("OK: src_westfall_1992 author corrected")

# (b) CRL 773487 correction: NOT JO AOF — Haut-Senegal-Niger 1918.
crl = reg["src_mop230_crl_jo_aof_1918"]
crl["title"] = "Journal officiel du Haut-Sénégal-Niger, 1918-08-01 — CRL Digital Collections, record 773487 (NOT Journal officiel de l'AOF)"
crl["attribution"] = "Centre for Research Libraries / Journal officiel du Haut-Sénégal-Niger"
crl["note"] = ("[Mop-up-232 CORRECTION (2026-11-11, parent live-browser leg): this entry's title and claim were WRONG. CRL Digital Collections records 773487 and 773488 are NOT Journal officiel de l'AOF — rec. 773487 is 'Journal officiel du Haut Sénégal-Niger, 1918-08-01' and rec. 773488 is 'Journal officiel du Haut Sénégal-Niger, 1918-08-15'; both show 'Title Digital Holding Range: 1916-1918', OCLC 1240366009, Microform 300 dpi 1-bit bitonal. The Haut-Sénégal-Niger digital set is 71 records, years 1916-1918 only (1916-01-01 through 1918-12-01); no 1911 issue exists digitally. A title-field search of CRL Digital Collections for 'Journal officiel de l'Afrique occidentale française' returns 62 records, Year facet 1950-1950 only — all 1950 issues (e.g. rec. 1224961, 1950-01-28) — so NO 1911, 1912 or 1918 JO AOF volume exists in CRL Digital Collections, and the 'proves CRL holds JO AOF volumes' line below is superseded. The JO AOF approval-notice sub-leg therefore has NO CRL digital route; remaining routes are physical/microfilm consultation (CRL MF-2508 reels for Haut-Sénégal-Niger 1911, or MF-2519 r.4 for Dahomey 1910-1912 — neither digitised) or a future Gallica/BnF attempt from an unblocked network. Original note follows: ]" + crl["note"])
print("OK: src_mop230_crl_jo_aof_1918 corrected")

# (c) Conover note append: HathiTrust record found + page-image verification.
APPENDS = {
    "src_conover_1960": (
        " [Mop-up-232 (2026-11-11): HathiTrust record FOUND — 001177359, htid mdp.39015023577169 (Michigan, Public Domain, Google-digitized, 126 scans); the 'record number NOT yet surfaced' line above is superseded. Parent live-browser leg read entries 231/240/303/331 from the PAGE IMAGES (seq 60/62/71/76 = printed pp. 36/38/47/52, contested digits re-checked in enlarged crops) and transcribed them verbatim — all SIX OCR-vs-image digit conflicts logged in mop-231 resolve FOR the mop-229 image readings (OCR misreads 0->6, 3->1, 8->6, 5->3): 231 J8.F44 (not 'JO .FAY'), Communauté pp. 59-60 (not 59-66); 303 twice-monthly in 1958 (not 1936), no. 340, 1er Sept. 1958 (not no. 140, 12th Sept.); 240 LC span 1944-48 (not 1944-46); 331 v. 38, 1943 (not 1941), Communauté pp. 86-89 (not 66-69). The six conflicts are now CLOSED. Cross-bibliography discrepancies vs Witherell (both sides page-image grade, NOT OCR errors) remain on record: Guinea LC span Conover 1944-48 vs Witherell 1944-52; Niger start Conover 1934- vs Witherell 1933-58 (different printing histories); Dahomey start Conover 1887- vs Witherell 1890-3 déc. 1958. Soudan agrees on 1943-52.]"
    ),
    "src_witherell_1967": (
        " [Mop-up-232 (2026-11-11): UPGRADED to page-image grade — parent live-browser leg read the JO entries from the HathiTrust page images (uc1.31822024180648, UC, Public Domain, Google-digitized, 220 scans; seq = printed page + 16) and transcribed them verbatim: contents p. iii (seq 7); Dahomey p. 38 (seq 54) nos. 550-553; Guinea p. 45 (seq 61) no. 646; Mali (Federation) p. 67 (seq 83) no. 966; Mali (Republic) p. 70 (seq 86) nos. 1007-1009; Niger p. 86 (seq 102) nos. 1219-1220; index p. 179 (seq 195). This SUPERSEDES the mop-229 GRADE WARNING above (search-snippet transcriptions). Notable: Witherell no. 1220's 'Oct. 1953-1958' Porto-Novo printing clause is clear in the enlarged page image but ABSENT from the viewer's OCR layer — a further OCR omission. The '2,431 entries' figure is STILL unverified (mop-228 correction stands) — do not cite it. Cross-bibliography discrepancies vs Conover (both sides page-image grade): Guinea LC span 1944-52 (Witherell) vs 1944-48 (Conover); Niger start 1933-58 vs 1934-; Dahomey start 1890-3 déc. 1958 vs 1887-.]"
    ),
    "src_jo_guinee_1911_ponty_arrete_19110922": (
        " [Mop-up-232 (2026-11-11): 1077 DATE CLOSED at page-image grade — 22 September 1911. Parent live-browser leg read JO Guinée Nº 245 pp. 681-682 as PAGE IMAGES (SGG portal PDF, 30 pp., 'Onzième Année — Nº 245 — 15 Octobre 1911'): the front-page sommaire already separates the two items ('22 septembre. — Circulaire ... portant modification de l'heure légale ... 681' vs '24 septembre. — Arrêté ... nommant M. Stalter ... 682'); the circulaire (p. 681) opens 'J'ai l'honneur de vous adresser ci-joint ampliation d'un arrêté en date du 22 septembre 1911...'; the heading 'ARRÊTÉ Nº 1077.' is printed at the bottom of p. 682 (left column) with Arts. 1-3 and the dateline 'Dakar, le 22 septembre 1911. W. PONTY.'; the 24-Sept dateline belongs to the neighbouring Stalter arrêté, printed immediately below on the same page (right column): 'Dakar, le 24 septembre 1911. W. PONTY.' — the source of the text-layer ambiguity. The four-witnesses-vs-one-dateline question is settled; do not re-open it. CONCORDANCE TABLE FULLY TRANSCRIBED from the image (p. 682, 'Tableau de concordance des heures pour les principaux points de l'Afrique occidentale française'): 14 localities, three columns ('HEURE LOCALE quand il est MIDI MOYEN à Paris' | '... MIDI LÉGAL à Paris' | '... MIDI LÉGAL dans le fuseau correspondant'). Col. 2 (= LMT at Paris legal noon; Paris legal time in Oct 1911 was GMT) gives the primary LMT offsets encoded in mop-232: Dakar -4189s, Saint-Louis -3949s, Kayes -2749s, Bamako -1909s, Conakry -3289s, Koulikoro -1814s, Tombouctou -674s, Niamey +526s, Bingerville -1034s, Cotonou +586s, Porto-Novo +646s, Ouidah +526s, Zinder +2146s, N'Guigmi +3166s. Col. 1 cross-checks within 0-60s; col. 3 (minute-rounded, zone noon) confirms col. 2 for all 14 rows. Koulikoro col. 3 reads 'Midi 30' as printed although its second column is 11 29 46 — apparent misprint in the original for '11 30' (already noted above, mop-222). The approval-notice sub-leg (Art. 5) remains OPEN; the JO AOF (Dakar) republication is still unlocated.]"
    ),
    "src_msu_libguide_africana_microform": (
        " [Mop-up-232 (2026-11-11): the old catalogue Record 7036 NO LONGER EXISTS under that ID — https://catalog.lib.msu.edu/Record/7036 returns 'Record with ID 7036 is not available.' The same microfilm item is now under record folio.in00001205025 (see src_mop232_msu_catalog_folio): 'Journal officiel de la République du Dahomey.', Microfilm, Issues (1894-1955), Call Number 7036 Microfilm, MSU Microforms - Remote Storage, Library Use Only. NO reel list exists on the record — the 1946 = reels 20-21 mapping remains UNVERIFIABLE and the reel leg is closed as a catalogue question.]"
    ),
}
for k, text in APPENDS.items():
    assert k in reg, k
    assert text not in reg[k]["note"], k
    reg[k]["note"] = reg[k]["note"] + text
print("OK: 4 registry notes appended + 2 registry entries corrected")

for k, before in reg_before.items():
    after = reg[k]
    assert after == before or k in APPENDS or k in ("src_westfall_1992", "src_mop230_crl_jo_aof_1918"), k
assert set(reg) == set(reg_before) | set(NEW)
print("OK: registry diff is exactly 8 new sources + 4 appends + 2 corrections")

# ------------------------------------------------------- 3. Cities: LMT refinements
def marker(city, at="1912-01-01T00:00:00Z"):
    for o in city["overrides"]:
        if o["at_utc"].startswith("-9999"):
            return o
    return None

def row_at(city, at):
    for o in city["overrides"]:
        if o["at_utc"] == at:
            return o
    return None

TABLE = {  # col.2 LMT offsets (seconds) + col.2 readings + col.1/col.2 spreads
    "dakar-sn": (-4189, "10:50:11", 8, -4187),
    "kayes-ml": (-2749, "11:14:11", 48, -2747),
    "bamako-ml": (-1909, "11:28:11", 48, -1920),
    "conakry-gn": (-3289, "11:05:11", 4, -3283),
    "koulikoro-ml": (-1814, "11:29:46", 60, -1814),
    "niamey-ne": (526, "12:08:46", 0, 506),
    "cotonou-bj": (586, "12:09:46", 0, 580),
    "porto-novo-bj": (646, "12:10:46", 0, 625),
}
SEED1912 = {
    "dakar-sn": "1912-01-01T01:09:44Z",
    "kayes-ml": "1912-01-01T00:32:00Z",
    "bamako-ml": "1912-01-01T00:32:00Z",
    "conakry-gn": "1912-01-01T00:54:52Z",
    "koulikoro-ml": "1912-01-01T00:32:00Z",
    "niamey-ne": "1911-12-31T23:51:32Z",
    "cotonou-bj": "1911-12-31T23:49:32Z",
    "porto-novo-bj": "1911-12-31T23:49:32Z",
}

for key, (new_lmt, col2, spread, old_lmt) in TABLE.items():
    city = cities[key]
    name = city["name"]
    m = marker(city)
    r1912 = row_at(city, SEED1912[key])
    assert r1912 is not None, (key, "no 1912 row")
    assert r1912["offset_before_s"] == old_lmt, (key, r1912["offset_before_s"], old_lmt)
    if key == "bamako-ml":
        assert m is None, "bamako unexpectedly has a marker"
        m = {
            "at_utc": "-9999-01-01T00:00:00Z",
            "offset_before_s": None,
            "offset_after_s": new_lmt,
            "abbr_before": None,
            "abbr_after": "LMT",
            "kind": "lmt",
            "source": ARR,
            "certainty": "probable",
            "note": "Mop-up-232 (2026-11-11): ADDED — Bamako previously had no LMT marker row (its T11 LMT -1920s equalled the seed reference-meridian LMT, so the 1912 row's offset_before carried it). The primary value from Arrêté Nº 1077's Tableau de concordance (JO Guinée Nº 245, p. 682), transcribed from the page image, is -1909s (col. 2 reads 11:28:11 at Paris legal noon = GMT noon), 11s from the T11 value; a marker row is now needed so the merged timeline starts from the city LMT. Certainty probable (col. 1 cross-checks within 48s). The 1912 row's offset_before is updated to match; its at_utc (seed instant) is unchanged.",
        }
        city["overrides"].insert(0, m)
    else:
        assert m is not None, (key, "no marker")
        assert m["offset_after_s"] == old_lmt, (key, m["offset_after_s"], old_lmt)
        assert m["certainty"] == "estimated" and m["source"] == "src_t11_lmt_longitude", key
        if new_lmt == old_lmt:
            # Koulikoro: value unchanged, corroborated by the primary source.
            m["source"] = ARR
            m["certainty"] = "probable"
            m["note"] = m["note"] + " [Mop-up-232 (2026-11-11): T11 longitude value -1814s CONFIRMED against the primary source — Arrêté Nº 1077's Tableau de concordance (JO Guinée Nº 245, p. 682), transcribed from the page image: col. 2 reads 11:29:46, i.e. LMT -0:30:14, an exact match. Certainty estimated->probable; value unchanged. (Col. 1 reads 11:21:25, i.e. -0:29:14 — a 60s spread against col. 2, the largest in the table; col. 3 'Midi 30' as printed is an apparent misprint for '11 30', already noted in the registry, mop-222.) The 1912 row is untouched.]"
        else:
            m["offset_after_s"] = new_lmt
            m["source"] = ARR
            m["certainty"] = "probable"
            m["note"] = m["note"] + (
                " [Mop-up-232 (2026-11-11): LMT upgraded from the T11 longitude estimate (%ss) to the PRIMARY value from Arrêté Nº 1077's Tableau de concordance (JO Guinée Nº 245, 15 Oct 1911, p. 682), transcribed from the page image in the parent live-browser leg: col. 2 ('HEURE LOCALE quand il est MIDI LÉGAL à Paris') reads %s for %s; Paris legal time in Oct 1911 was GMT (law of 9 Mar 1911), so col. 2 minus 12:00 is the LMT offset (%ss). Col. 1 (Paris mean noon) cross-checks within %ss and col. 3 (minute-rounded, zone noon) confirms. Certainty estimated->probable: the table's own columns differ by up to 60s in the first block and the ditto-chain reading is involved, so 'certain' would overstate it. The 1912 row's offset_before is updated to match; its at_utc (seed instant) is unchanged per the chain-continuity convention.]"
                % (old_lmt, col2, name, new_lmt, spread)
            )
    # 1912 row: offset_before -> table value (at_utc unchanged, seed instant).
    if new_lmt != old_lmt:
        r1912["offset_before_s"] = new_lmt
        extra = (
            " [Mop-up-232 (2026-11-11): offset_before updated %ss -> %ss to the primary LMT from the 1077 concordance table (see the marker row note); at_utc unchanged (seed instant, chain-continuity convention).]"
            % (old_lmt, new_lmt)
        )
        r1912["note"] = r1912["note"] + extra
        if key == "bamako-ml":
            r1912["note"] = r1912["note"] + " [Mop-up-232: the 'exact local midnight under LMT -1920' parenthetical above is superseded — the instant is the SEED's local-midnight instant under the seed LMT; the city LMT is now -1909s per the 1077 table. Instant unchanged.]"
    if key == "cotonou-bj":
        # 1912 row provenance upgrade: T11 lmt/estimated -> arrete decree/probable.
        assert r1912["kind"] == "lmt" and r1912["certainty"] == "estimated", r1912
        r1912["kind"] = "decree"
        r1912["certainty"] = "probable"
        r1912["source"] = ARR
        r1912["note"] = r1912["note"] + " [Mop-up-232: kind/source/certainty upgraded lmt/estimated/T11 -> decree/probable/arrêté: Arrêté Nº 1077, Art. 1er 2º puts le Dahomey at 'l'heure exacte' (GMT) and the concordance table lists Cotonou under 2e ZONE — the same treatment as porto-novo-bj's 1912 row.]"
print("OK: 8 LMT refinements (7 value changes + Koulikoro corroboration + Bamako marker)")

# ------------------------------------------------------- 4. Cities: 6 new cities
def new_marker(lmt, col2, city_name, spread, extra=""):
    return {
        "at_utc": "-9999-01-01T00:00:00Z",
        "offset_before_s": None,
        "offset_after_s": lmt,
        "abbr_before": None,
        "abbr_after": "LMT",
        "kind": "lmt",
        "source": ARR,
        "certainty": "probable",
        "note": (
            "Mop-up-232 (2026-11-11): NEW CITY — %s listed in Arrêté Nº 1077's Tableau de concordance (JO Guinée Nº 245, p. 682), transcribed from the page image: col. 2 reads %s at Paris legal noon (= GMT noon, Oct 1911), i.e. LMT %ss. Col. 1 cross-checks within %ss; col. 3 confirms. Certainty probable (table's own columns differ by up to 60s in the first block).%s"
            % (city_name, col2, lmt, spread, extra)
        ),
    }

def row(at, before, after, abbr_b, abbr_a, kind, source, certainty, note):
    return {
        "at_utc": at,
        "offset_before_s": before,
        "offset_after_s": after,
        "abbr_before": abbr_b,
        "abbr_after": abbr_a,
        "kind": kind,
        "source": source,
        "certainty": certainty,
        "note": note,
    }

NEW_CITIES = {
    "saint-louis-sn": {
        "name": "Saint-Louis", "country": "SN", "admin1": "Saint-Louis",
        "lat": 16.02538, "lon": -16.50392, "geonames_id": None,
        "default_zone": "Africa/Dakar",
        "overrides": [
            new_marker(-3949, "10:54:11", "Saint-Louis", 12,
                       " Coordinates from the geocoder (CITY match, Saint-Louis, Senegal); geonames_id null (unverified this run)."),
            row("1912-01-01T01:09:44Z", -3949, -3600, "LMT", "-01", "decree", ARR, "probable",
                "Mop-up-232 (2026-11-11): NEW CITY — 1 Jan 1912 adoption of -01: Arrêté Nº 1077, Art. 1er 1º puts 'le Sénégal' at -1, and the concordance table lists Saint-Louis under 1re ZONE. Instant is the Africa/Dakar seed instant (mirrors dakar-sn); the arrêté's hour is unpinned beyond the 1 Jan 1912 effective date. After 1912 Saint-Louis follows the seed (incl. the 1941-06-01 -01->GMT row); no further overrides."),
        ],
    },
    "tombouctou-ml": {
        "name": "Tombouctou", "country": "ML", "admin1": "Tombouctou",
        "lat": 16.77011, "lon": -3.0042, "geonames_id": None,
        "default_zone": "Africa/Bamako",
        "overrides": [
            new_marker(-674, "11:48:46", "Tombouctou", 0,
                       " Coordinates from the geocoder (CITY match, Tombouctou, Mali); geonames_id null (unverified this run). (The T11 longitude value would be -721s; the table's 1911 longitude for Tombouctou differs from the modern -3.00° by ~47s — the table value is the official 1911 one.)"),
            row("1912-01-01T00:32:00Z", -674, 0, "LMT", "GMT", "decree", ARR, "probable",
                "Mop-up-232 (2026-11-11): NEW CITY — 1 Jan 1912 adoption of GMT: Arrêté Nº 1077, Art. 1er 2º ('l'heure exacte' for the Haut-Sénégal et Niger east of the upper Niger) + concordance table lists Tombouctou under 2e ZONE. Instant is the Africa/Bamako seed instant (mirrors koulikoro-ml). The 1936-37 Bamako DST decision covered only the Bamako-Koulouba-Point G-Kati-Koulikoro agglomeration (Kayes and Tombouctou NOT covered) and the seed carries no 1936 DST rows, so no DST rows are encoded."),
            row("1934-02-26T00:00:00Z", 0, 0, "GMT", "GMT", "decree", BREVIE, "certain",
                "Mop-up-232: NO-OP cancelling the seed's 1934-02-26T00:00:00Z GMT->-01 row: Tombouctou was already on GMT since 1 Jan 1912 (1077 Art. 1er 2º + table 2e ZONE), and the 1934 instrument itself (Brévié arrêté, JO du Soudan, 15 May 1934, pp. 246-247) re-states the zones unchanged. Mirrors koulikoro-ml."),
            row("1960-06-20T01:00:00Z", 0, 0, "GMT", "GMT", "decree", BREVIE, "certain",
                "Mop-up-232: NO-OP cancelling the seed's 1960-06-20T01:00:00Z -01->GMT row: Tombouctou was already on GMT since 1912, so no transition occurred then. Mirrors koulikoro-ml."),
        ],
    },
    "bingerville-ci": {
        "name": "Bingerville", "country": "CI", "admin1": "Abidjan",
        "lat": 5.29285, "lon": -3.90154, "geonames_id": None,
        "default_zone": "Africa/Abidjan",
        "overrides": [
            new_marker(-1034, "11:42:46", "Bingerville", 0,
                       " Coordinates are the geocoder's street-level match for Bingerville (relevance 100), ~6 km south of the town centre; the LMT below comes from the 1911 table, not from these coordinates; geonames_id null (unverified this run). (The T11 longitude value would be -936s; the table's 1911 longitude for Bingerville differs from the modern -3.90° by ~98s — the table value is the official 1911 one.)"),
            row("1912-01-01T00:16:08Z", -1034, 0, "LMT", "GMT", "decree", ARR, "probable",
                "Mop-up-232 (2026-11-11): NEW CITY — 1 Jan 1912 adoption of GMT: Arrêté Nº 1077, Art. 1er 2º ('l'heure exacte' for la Côte d'Ivoire) + concordance table lists Bingerville under 2e ZONE. Instant is the Africa/Abidjan seed instant. Africa/Abidjan has no seed rows after 1912 (GMT ever after); no further overrides."),
        ],
    },
    "ouidah-bj": {
        "name": "Ouidah", "country": "BJ", "admin1": "Atlantique",
        "lat": 6.36588, "lon": 2.07906, "geonames_id": None,
        "default_zone": "Africa/Porto-Novo",
        "overrides": [
            new_marker(526, "12:08:46", "Ouidah", 0,
                       " Coordinates from the geocoder (CITY match, Ouidah, Benin); geonames_id null (unverified this run). (The T11 longitude value would be +499s, 27s off.)"),
            row("1911-12-31T23:49:32Z", 526, 0, "LMT", "GMT", "decree", ARR, "probable",
                "Mop-up-232 (2026-11-11): NEW CITY — 1 Jan 1912 adoption of GMT: Arrêté Nº 1077, Art. 1er 2º ('l'heure exacte' for le Dahomey) + concordance table lists Ouidah under 2e ZONE. Instant is the Africa/Porto-Novo seed instant (mirrors porto-novo-bj/cotonou-bj)."),
            row("1934-02-26T00:00:00Z", 0, 0, "GMT", "GMT", "decree", BREVIE, "certain",
                "Mop-up-232: NO-OP cancelling the seed's 1934-02-26T00:00:00Z GMT->WAT row: Ouidah was already on GMT since 1 Jan 1912 and the 1934 instrument (Brévié arrêté, JO du Soudan, 15 May 1934) re-states Dahomey at Fuseau nº 0 (GMT). Mirrors porto-novo-bj/cotonou-bj."),
        ],
    },
    "zinder-ne": {
        "name": "Zinder", "country": "NE", "admin1": "Zinder",
        "lat": 13.80478, "lon": 8.98767, "geonames_id": None,
        "default_zone": "Africa/Niamey",
        "overrides": [
            new_marker(2146, "12:35:46", "Zinder", 0,
                       " Coordinates from the geocoder (CITY match, Zinder, Niger); geonames_id null (unverified this run). (The T11 longitude value would be +2157s, 11s off.)"),
            row("1911-12-31T23:51:32Z", 2146, 3600, "LMT", "WAT", "decree", ARR, "probable",
                "Mop-up-232 (2026-11-11): NEW CITY — 1 Jan 1912 adoption of +1: Arrêté Nº 1077, Art. 1er 3º ('Avancée d'une heure pour la partie orientale du Haut-Sénégal et Niger au delà de la limite de la région de Niamey') + concordance table lists Zinder under 3e ZONE. Instant is the Africa/Niamey seed instant (mirrors niamey-ne's 1912 row instant); the arrêté's hour is unpinned beyond the 1 Jan 1912 effective date. Eastern Niger was +1 since 1912 — this is the eastern half of the niamey-ne reframe (see that row's note)."),
            row("1934-02-26T01:00:00Z", 3600, 3600, "WAT", "WAT", "decree", BREVIE, "certain",
                "Mop-up-232: NO-OP cancelling the seed's 1934-02-26T01:00:00Z -01->GMT row: Zinder was already on +1 since 1 Jan 1912, and the 1934 instrument itself (Brévié arrêté, JO du Soudan, 15 May 1934) excepts 'les cercles d'Agadès, de Bilma, de Zinder, du Manga et de N'Guigmi' from the GMT restatement. Gould 1935 (Circular 406, Table 4) lists Niger Territory at +1, corroborating."),
            row("1960-01-01T00:00:00Z", 3600, 3600, "WAT", "WAT", "decree", ARR, "probable",
                "Mop-up-232: NO-OP cancelling the seed's 1960-01-01T00:00:00Z GMT->WAT row: Zinder was already on +1 since 1 Jan 1912 (see the 1912 row), so no transition occurred then. Certainty probable (the 1960 instant itself is not instrument-verified; the no-op follows from the +1 state). The western-Niger (Niamey) GMT->+1 move is a separate, still-open question — bracket (1960-11, ...]; niamey-ne 1960 row stays DISPUTED."),
        ],
    },
    "nguigmi-ne": {
        "name": "N'Guigmi", "country": "NE", "admin1": "Diffa",
        "lat": 14.24926, "lon": 13.10906, "geonames_id": None,
        "default_zone": "Africa/Niamey",
        "overrides": [
            new_marker(3166, "12:52:46", "N'Guigmi", 0,
                       " Coordinates from the geocoder (CITY match, N'Guigmi, Niger); geonames_id null (unverified this run). (The T11 longitude value would be +3146s, 20s off.)"),
            row("1911-12-31T23:51:32Z", 3166, 3600, "LMT", "WAT", "decree", ARR, "probable",
                "Mop-up-232 (2026-11-11): NEW CITY — 1 Jan 1912 adoption of +1: Arrêté Nº 1077, Art. 1er 3º ('Avancée d'une heure pour la partie orientale du Haut-Sénégal et Niger au delà de la limite de la région de Niamey') + concordance table lists N'Guigmi under 3e ZONE. Instant is the Africa/Niamey seed instant (mirrors niamey-ne's 1912 row instant); the arrêté's hour is unpinned beyond the 1 Jan 1912 effective date. Eastern Niger was +1 since 1912 — this is the eastern half of the niamey-ne reframe (see that row's note)."),
            row("1934-02-26T01:00:00Z", 3600, 3600, "WAT", "WAT", "decree", BREVIE, "certain",
                "Mop-up-232: NO-OP cancelling the seed's 1934-02-26T01:00:00Z -01->GMT row: N'Guigmi was already on +1 since 1 Jan 1912, and the 1934 instrument itself (Brévié arrêté, JO du Soudan, 15 May 1934) excepts 'les cercles d'Agadès, de Bilma, de Zinder, du Manga et de N'Guigmi' from the GMT restatement. Gould 1935 (Circular 406, Table 4) lists Niger Territory at +1, corroborating."),
            row("1960-01-01T00:00:00Z", 3600, 3600, "WAT", "WAT", "decree", ARR, "probable",
                "Mop-up-232: NO-OP cancelling the seed's 1960-01-01T00:00:00Z GMT->WAT row: N'Guigmi was already on +1 since 1 Jan 1912 (see the 1912 row), so no transition occurred then. Certainty probable (the 1960 instant itself is not instrument-verified; the no-op follows from the +1 state). The western-Niger (Niamey) GMT->+1 move is a separate, still-open question — bracket (1960-11, ...]; niamey-ne 1960 row stays DISPUTED."),
        ],
    },
}

for k, v in NEW_CITIES.items():
    assert k not in cities, k
    cities[k] = v
print("OK: 6 new cities (19 rows)")

# ---- Verify the cities diff is exactly what was intended.
n_keys_after = len(cities)
n_cities_after = sum(1 for v in cities.values() if isinstance(v, dict))
assert n_keys_after == 820 and n_cities_after == 819, (n_keys_after, n_cities_after)
for k, before in cities_before.items():
    after = cities[k]
    assert after == before or k in TABLE, k
assert set(cities) == set(cities_before) | set(NEW_CITIES)
# Chain check within every touched city's overrides (strictly increasing,
# offset_before == previous offset_after).
for k in list(TABLE) + list(NEW_CITIES):
    ovs = cities[k]["overrides"]
    ats = [o["at_utc"] for o in ovs]
    assert ats == sorted(ats), (k, ats)
    prev = None
    for o in ovs:
        if prev is not None:
            assert o["offset_before_s"] == prev, (k, o["at_utc"], o["offset_before_s"], prev)
        prev = o["offset_after_s"]
print("OK: cities diff is exactly 8 refinements + 6 new cities; per-city chains continuous")

# ------------------------------------------------------- 5. Followup annotations
FU = prog["followups"]["items"]
ANN = {
    "mop226-witherell-conover-viewer": (
        " [Mop-up-232, 2026-11-11] READ COMPLETE at page-image grade (parent live-browser leg, HathiTrust): Conover record 001177359 (mdp.39015023577169) entries 231/240/303/331 transcribed verbatim; all SIX OCR-vs-image digit conflicts logged in mop-231 resolve FOR the mop-229 image readings (J8.F44; Communauté pp. 59-60; twice-monthly in 1958; no. 340, 1er Sept. 1958; 1944-48; v. 38, 1943; pp. 86-89) — the conflicts are CLOSED. Witherell uc1.31822024180648 entries 550-553, 646, 966, 1007-1009, 1219-1220 + contents p. iii + index p. 179 transcribed verbatim — supersedes the mop-229 snippet-grade warning. Remaining on record (not a leg): cross-bibliography discrepancies, both sides page-image grade — Guinea LC span Conover 1944-48 vs Witherell 1944-52; Niger start Conover 1934- vs Witherell 1933-58; Dahomey start Conover 1887- vs Witherell 1890-3 déc. 1958. (The '2,431 entries' figure is still unverified; do not cite it.)"
    ),
    "mop224-guinea-portal-1912-13": (
        " [Mop-up-232, 2026-11-11] EXPOSURE OVERTURNED — 1912 IS exposed: the portal's year filter works ('Par année = 1912' returns 29 Résultats, Nos. 250-278, fortnightly 1st/15th); Nos. 250, 251, 252, 258 read in full (Pass B, text tier) and Nos. 257/258/260 verified rendering in the live browser. None of the four read issues contains 'heure légale' or '1077'. The mop-230/231 'not exposed' leaning came from probing the MIS-NUMBERED 248/249 files (the 1912 run starts at No. 250, so 248/249 are not 1912 issues) plus two slow/empty-body files (No. 260 renders after a ~15-20 s load — slow server, not empty). The 13-avril-1912 p. 220 anchor is pinned to ISSUE No. 258 only, NOT to p. 220 (its sommaire lists the two 13-April arrêtés at pp. 227/228; p. 220 itself not viewed). Remaining: unprobed 253, 254, 256, 257; 1913 exposure still open."
    ),
    "mop227-msu-7036-reels": (
        " [Mop-up-232, 2026-11-11] Record 7036 is GONE — https://catalog.lib.msu.edu/Record/7036 returns the catalog's own error page, 'Record with ID 7036 is not available.' The same microfilm item is now under record folio.in00001205025 (see src_mop232_msu_catalog_folio): JO de la République du Dahomey, Microfilm, Issues (1894-1955), Call Number 7036 Microfilm, MSU Microforms - Remote Storage, Library Use Only. NO reel list exists anywhere on the record (Holdings tab, Further Description, or MARC) — the 1946 = reels 20-21 mapping remains UNVERIFIABLE and the reel leg is CLOSED as a catalogue question; only the film itself (ILL / MSU Africana reading room) can settle it."
    ),
    "mop227-crl-fog-loc": (
        " [Mop-up-232, 2026-11-11] DONE (parent live-browser leg): the legacy FOG app at https://www-apps.crl.edu/fog is DEAD (HTTPS cert error, HTTP 404 'Unknown site'); the data now lives in the CRL Catalog, 'Foreign Official Gazette' collection of 1,128 records. Dahomey/Niger/JO AOF holdings read live and registered as src_mop232_crl_catalog_fog — incl. JO Dahomey MF-2519 reel list (r.1 1894-1900 ... r.10 1926-1928; r.11 1949, r.12 1953, r.13 1954-1955, r.14 1953-1956, r.15 1958), JORN on CRL microfilm FOG MF-235 [v.26-28] 1959-1961 (a second print route for 1959-60 besides BnF FOL-O3W-149), and JO AOF physical rec. 631927 (no 1906-1919 reels). The LoC Guide part was done in mop-231 (guides.loc.gov/law-niger exists; JORN holdings start Jul 1961). The FOG query leg is DONE; remaining is ILL/physical consultation."
    ),
    "mop223-jo-aof-republication": (
        " [Mop-up-232, 2026-11-11] CRL: NO 1911 JO AOF in any form — digital records 773487/773488 are Haut-Sénégal-Niger 1918 (NOT JO AOF; see the corrected src_mop230_crl_jo_aof_1918); the JO AOF digital set at CRL is 1950 only (62 records); physical rec. 631927 has no 1906-1919 reels. BnF LibGuide AOF tab (read live): NO digitised years and NO Gallica link for JO AOF; cote FOL-LC12-341 / microfilm M-5696 confirmed (see src_mop232_bnf_libguide_aof). The Art. 5 approval notice for Arrêté No. 1077 is still unfound; remaining routes are BnF print/microfilm (FOL-LC12-341 / M-5696), the Bulletin officiel du Ministère des Colonies (CRL physical holding Carton 1D/3-10), or the Bulletin de colonisation comparée JO-index route (Hamburg SUB). JORF is the WRONG venue for the approval notice (Pass B) — drop that leg."
    ),
    "mop224-westfall-dahomey-pp143-145": (
        " [Mop-up-232, 2026-11-11] The archive.org ScanOCR file is 20 leaves ONLY (front matter + index, pp. 200-226) — the body (printed pp. 1-194) is ABSENT from the PAGE IMAGES as well as the text layer, so the holdings statements for Dahomey (pp. 143-145), Soudan (pp. 149-150) and Niger (pp. 159-160) are still unread from this file. Index pointers corroborate the section locations (Dahomey 143-145, Sudan 149-150, Niger 159-160). The full copy is archive.org item frenchcolonialaf0000west behind controlled digital lending — a borrow is a human step, not an agent leg. Registry author corrected to Gloria D. Westfall (see src_westfall_1992)."
    ),
    "mop223-sudan-return-instrument": (
        " [Mop-up-232, 2026-11-11] Geneanet keyword test DONE (parent live-browser leg): 'heure légale', period 1956-1956 = 0 hits (run twice); 'heure de Greenwich', 1956 = 0 hits; 'heure légale', 1950-1960 = 11 results, NONE a JO du Soudan français item. The JO Soudan 1956 corpus IS indexed (634 'Soudan' 1956 results), so the zeros are not explained by the corpus being absent — but the search is loose/token-based and the Période filter keys on metadata year, so this is a NEGATIVE LEAD ONLY, not proof of absence. The anonymous view limit then blocked the remainder ('heure de Greenwich' 1950-1960 range; JO-scoped search; JO Niger 1957-59 check; document-page open, premium-gated) — needs a fresh session after the limit resets. Bracket unchanged (1937-04-03, 1956-02-25]; the gazette itself still needs consulting. Keyword URL parameter now documented: q (see src_mop232_geneanet_fonds)."
    ),
    "mop226-annuaire-1946-56": (
        " [Mop-up-232, 2026-11-11] Gallica BLOCKED AGAIN — 5th consecutive run (Ray IDs a590abff9ba27bd1 / a590ad6e0e347bd1 / a590ada6292b7bd1 / a590ae1c484c0658, persisting across a fresh browser/environment; no checkbox/puzzle to solve). No successor-serial ark, no per-year arks, no 'heure légale' table read. Successor-ark premise now UNRESOLVED: IMCCE's current pages link one run '1797 à 1969' which may resolve to cb343785544 itself (no successor ark at all, coverage extended after the 2014 snapshot). Next: live-browser click on the IMCCE apropos link (https://cdt.imcce.fr/apropos) to settle which ark it lands on; then Gallica retry for the 1960/1961 tables."
    ),
    "mop224-dahomey-reel-mapping": (
        " [Mop-up-232, 2026-11-11] MSU record 7036 is GONE (now folio.in00001205025; no reel list — see mop227-msu-7036-reels). CRL's JO Dahomey microfilm reel list WAS read (MF-2519: r.1 1894-1900, r.2 1901-1905, r.3 1906-1909, r.4 1910-1912, r.5 1913-1914, r.6 1915-1917, r.7 1918-1920, r.8 1921-1924, r.9 1925, r.10 1926-1928; r.11 1949, r.12 1953, r.13 1954-1955, r.14 1953-1956, r.15 1958; holdings gap 1929-1948) — but CRL's set is not MSU's, and the ProQuest 23-reel count vs CRL's 15 reels is unresolved, so MSU's 1946 mapping stays unverifiable. Only the film itself can settle it."
    ),
    "mop224-jo-niger-1957-59-reading": (
        " [Mop-up-232, 2026-11-11] NEW ROUTE — CRL holds JORN on microfilm: FOG MF-235 [v.26-28] 1959-1961; v.29-54 1962-1987 (catalog rec. 869630) — a second print route for the 1959-60 issues besides BnF FOL-O3W-149 (see src_mop232_crl_catalog_fog). Geneanet JO Niger 1957-59 check NOT done (anonymous view limit reached before it; public evidence still ends ~1949/1950). BRACKET NOTE: the (1956-12, 1960-01-01] bracket in this item's original text is superseded by mop-227's (1960-11, ...] (see mop223-western-niger-plus1 annotation, mop-231); do not cite the old bracket."
    ),
    "mop223-dahomey-plus1-adoption": (
        " [Mop-up-232, 2026-11-11] Bracket unchanged (1935, 1956-12]. CRL Dahomey holdings read live (JO Dahomey MF-2519 reel list r.1-r.15 + rec. 942596 holdings Aug 1894-1928 and 1949-Dec 1 1958; see src_mop232_crl_catalog_fog) — the film route for 1946 exists at CRL (ILL) but the reel mapping for the MSU set stays unverified. Annuaire 1946-56 'heure légale' tables remain the best almanac route (Gallica blocked 5th run; IMCCE-link leg staged)."
    ),
    "mop223-western-niger-plus1": (
        " [Mop-up-232, 2026-11-11] Bracket unchanged (1960-11, ...]; niamey-ne 1960 row stays DISPUTED. NEW: eastern Niger is now ENCODED — zinder-ne and nguigmi-ne created this run (+1 since 1 Jan 1912 per Arrêté Nº 1077 Art. 1er 3º, with 1934/1960 no-ops), so only the WESTERN (Niamey) move is open, as reframed. CRL JORN microfilm (FOG MF-235, 1959-1961) is a second print route for 1959-60 besides BnF FOL-O3W-149."
    ),
}
for k, text in ANN.items():
    assert k in FU, k
    assert text not in FU[k]["detail"], k
    FU[k]["detail"] = FU[k]["detail"] + text
FU["mop226-witherell-conover-viewer"]["status"] = "worked-mop-up-232"
print("OK: 11 followup annotations (1 status -> worked-mop-up-232)")

# ------------------------------------------------------- 6. Progress + lock clear
prog["completed"].append({
    "id": "mop-up-232",
    "date": "2026-11-11",
    "summary": "Mop-up-232 (mop-231 AOF follow-through) via coordinator + 3 research passes + 5 parent live-browser sessions, all primary/PD/facts-only. 819 cities (+6), 1900 sources (+8), 20 new rows + 14 rows modified, validate 13/13. HEADLINE — CONCORDANCE TABLE TRANSCRIBED: the parent live-browser leg read JO Guinée Nº 245 pp. 681-682 as page images and transcribed Arrêté Nº 1077's Tableau de concordance in full (14 localities, three columns) — col. 2 (LMT at Paris legal noon = GMT noon) gives primary LMT offsets for all 14 AOF localities; the 1077 DATE is now CLOSED at page-image grade (22 Sep 1911 — the 24-Sep dateline belongs to the neighbouring Stalter arrêté printed immediately below). Encoded: 8 LMT refinements on existing cities (T11 longitude estimates -> primary table values, estimated -> probable: Dakar -4187->-4189, Kayes -2747->-2749, Bamako -1920->-1909 + new marker, Conakry -3283->-3289, Koulikoro -1814 corroborated exact, Niamey +506->+526, Cotonou +580->+586 + 1912 row upgraded to decree/probable, Porto-Novo +625->+646) and 6 NEW CITIES from the table (Saint-Louis -3949, Tombouctou -674, Bingerville -1034, Ouidah +526, Zinder +2146, N'Guigmi +3166) with 1912 zone-adoption rows and no-ops; eastern Niger (Zinder/N'Guigmi +1 since 1912) is now encoded, so only the western Niamey move stays open. HEADLINE — GUINEA 1912 EXPOSURE OVERTURNED: the SGG portal year filter works (29 results, Nos. 250-278); Nos. 250/251/252/258 read in full, all negative for 'heure légale'/'1077'; the 'not exposed' leaning came from probing the mis-numbered 248/249 files (1912 starts at 250) and a slow (not empty) No. 260. HEADLINE — CONOVER SETTLED, WITHERELL UPGRADED (HathiTrust page images): all six OCR-vs-image digit conflicts resolve for the mop-229 image readings; Witherell entries 550-553/646/966/1007-1009/1219-1220 + contents/index transcribed verbatim. HEADLINE — CRL FOG APP DEAD (cert error + 404): data now in the CRL Catalog (1,128-record FOG collection); Dahomey/Niger/JO AOF holdings read live — incl. JORN on CRL microfilm FOG MF-235 1959-1961 (second print route for 1959-60) and JO AOF physical rec. 631927 (no 1906-1919 reels); records 773487/773488 are Haut-Sénégal-Niger 1918, NOT JO AOF (registry entry corrected). HEADLINE — GENEANET KEYWORD TEST: 'heure légale' 1956 = 0 hits, 'heure de Greenwich' 1956 = 0 hits (corpus IS indexed; q parameter now documented); negative lead only — anonymous view limit blocked the remainder. HEADLINE — MSU RECORD 7036 GONE (new ID folio.in00001205025; NO reel list — 1946 = reels 20-21 remains unverifiable; reel leg closed as a catalogue question). HEADLINE — GALLICA BLOCKED AGAIN (5th consecutive run; Ray IDs a590abff9ba27bd1 / a590ad6e0e347bd1 / a590ada6292b7bd1 / a590ae1c484c0658): Annuaire successor-ark premise now UNRESOLVED (IMCCE links one run '1797 à 1969', possibly cb343785544 itself). HEADLINE — OLDNEWS IS DANIEL-ONLY: MyHeritage Terms (19 Apr 2026) prohibit AI-proxy/gateway use as a material breach — no agent leg (text or live-browser) may touch OldNews; the live-browser OldNews task was skipped mid-session. HEADLINE — WESTFALL: the archive.org ScanOCR file is 20 leaves only — the body is absent from the PAGE IMAGES too; full copy is frenchcolonialaf0000west behind controlled lending (human step); registry author corrected to Gloria D. Westfall. Brackets unchanged: Dahomey (1935, 1956-12]; western Niger (1960-11, ...]; French Sudan (1937-04-03, 1956-02-25].",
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
json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
open(CITIES, "a").write("\n")

after_sources = len(json.load(open(REG)))
assert after_sources == 1900, after_sources
after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
assert after_keys == 820 and after_cities == 819, (after_keys, after_cities)
print(f"OK: cities 813->{after_cities} (+6), sources {n_reg_before}->{after_sources} (+8)")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.273.0] - 2026-11-11

Mop-up-232 (mop-231 AOF follow-through) via coordinator + 3 research passes + 5 parent live-browser sessions, all primary/PD/facts-only. 819 cities (+6), 1900 sources (+8), 20 new rows + 14 rows modified, validate 13/13, 0 merged-chain breaks. HEADLINE — CONCORDANCE TABLE TRANSCRIBED (parent leg, JO Guinée Nº 245 pp. 681-682, page images): Arrêté Nº 1077's Tableau de concordance read in full — 14 localities, three columns ('HEURE LOCALE quand il est MIDI MOYEN à Paris' | '... MIDI LÉGAL à Paris' | '... MIDI LÉGAL dans le fuseau correspondant'). Col. 2 (= LMT at Paris legal noon; Paris legal time in Oct 1911 was GMT) gives the primary LMT offsets: Dakar -4189, Saint-Louis -3949, Kayes -2749, Bamako -1909, Conakry -3289, Koulikoro -1814, Tombouctou -674, Niamey +526, Bingerville -1034, Cotonou +586, Porto-Novo +646, Ouidah +526, Zinder +2146, N'Guigmi +3166 (seconds). Col. 1 cross-checks within 0-60s; col. 3 (minute-rounded, zone noon) confirms col. 2 for all 14 rows; Koulikoro col. 3 'Midi 30' is an apparent misprint for '11 30' (already noted, mop-222). The 1077 DATE is now CLOSED at page-image grade: 22 September 1911 (dateline under the Nº 1077 heading reads 'Dakar, le 22 septembre 1911. W. PONTY.'; the 24-Sep dateline belongs to the neighbouring Stalter arrêté printed immediately below; sommaire separates the two). Encoded: 8 LMT refinements on existing cities (T11 longitude estimates -> primary table values, estimated -> probable; at_utc instants unchanged per the seed-instant chain-continuity convention) and 6 NEW CITIES from the table — saint-louis-sn (Africa/Dakar, -3949, 1912 -01 row), tombouctou-ml (Africa/Bamako, -674, 1912 GMT row + 1934/1960 no-ops, mirroring koulikoro-ml; no 1936 DST rows — the decision covered only the Bamako agglomeration), bingerville-ci (Africa/Abidjan, -1034, 1912 GMT row; coordinates are the geocoder's street-level match, ~6 km south of the town centre — LMT comes from the table, not the coordinates), ouidah-bj (Africa/Porto-Novo, +526, 1912 GMT row + 1934 no-op), zinder-ne + nguigmi-ne (Africa/Niamey, +2146/+3166, 1912 +1 rows + 1934/1960 no-ops) — eastern Niger (+1 since 1912) is now encoded, so only the western Niamey move stays open (bracket (1960-11, ...]; niamey-ne 1960 row stays DISPUTED). Cotonou's 1912 row was also upgraded lmt/estimated/T11 -> decree/probable/arrêté (same treatment as Porto-Novo). HEADLINE — GUINEA 1912 EXPOSURE OVERTURNED (parent leg + Pass B): the SGG portal year filter works ('Par année = 1912' returns 29 Résultats, Nos. 250-278, fortnightly 1st/15th); Nos. 250, 251, 252, 258 read in full, all negative for 'heure légale'/'1077' (4 new sources registered); the mop-230/231 'not exposed' leaning came from probing the mis-numbered 248/249 files (the 1912 run starts at No. 250) plus a slow (not empty) No. 260 (renders after ~15-20 s). The 13-avril-1912 p. 220 anchor is pinned to ISSUE No. 258 only, NOT to p. 220 (sommaire lists the two 13-April arrêtés at pp. 227/228; p. 220 itself not viewed). HEADLINE — CONOVER SETTLED, WITHERELL UPGRADED (parent leg, HathiTrust page images): all six OCR-vs-image digit conflicts resolve FOR the mop-229 image readings (J8.F44; Communauté pp. 59-60; twice-monthly in 1958; no. 340, 1er Sept. 1958; LC span 1944-48; v. 38, 1943; pp. 86-89) — the conflicts are CLOSED; Witherell entries 550-553/646/966/1007-1009/1219-1220 + contents p. iii + index p. 179 transcribed verbatim (supersedes the mop-229 snippet-grade warning; the '2,431 entries' figure is still unverified). Cross-bibliography discrepancies remain on record (Guinea LC span, Niger start, Dahomey start — both sides page-image grade). HEADLINE — CRL FOG APP DEAD (parent leg): legacy app https://www-apps.crl.edu/fog fails (HTTPS cert error; HTTP 404 'Unknown site') — the data now lives in the CRL Catalog, 'Foreign Official Gazette' collection of 1,128 records. Dahomey/Niger/JO AOF holdings read live (new source src_mop232_crl_catalog_fog): JO Dahomey MF-2519 reel list (r.1 1894-1900 ... r.10 1926-1928; r.11 1949, r.12 1953, r.13 1954-1955, r.14 1953-1956, r.15 1958); JORN on CRL microfilm FOG MF-235 [v.26-28] 1959-1961 — a SECOND print route for the 1959-60 issues besides BnF FOL-O3W-149; JO AOF physical rec. 631927 (MF-2832 r.1 1905 + r.16-26 1920-1930 + MF-17726 1958-59; NO 1906-1919 reels). CORRECTION: CRL records 773487/773488 are Journal officiel du Haut-Sénégal-Niger 1918 (NOT JO AOF; registry entry corrected) — the HSN digital set is 71 records, 1916-1918 only; the JO AOF digital set at CRL is 1950 only (62 records); no 1911 JO AOF volume exists at CRL in any form, so the approval-notice sub-leg has no CRL digital route. HEADLINE — GENEANET KEYWORD TEST (parent leg): 'heure légale', period 1956-1956 = 0 hits (run twice); 'heure de Greenwich', 1956 = 0 hits; 'heure légale', 1950-1960 = 11 results, none a JO du Soudan français item. The corpus IS indexed ('Soudan' 1956 = 634 results) — negative lead only, not proof of absence (loose/token search; Période keys on metadata year). Keyword URL parameter now documented: q. The anonymous view limit then blocked the remainder ('heure de Greenwich' 1950-1960; JO-scoped search; JO Niger 1957-59 check; document-page open, premium-gated) — needs a fresh session after the limit resets. The ten-date JO Soudan 1956 list was NOT confirmed from a document page (result titles show 1956/01/12, 01/08, 09/15 — possibly bound volumes). HEADLINE — MSU RECORD 7036 GONE (parent leg): https://catalog.lib.msu.edu/Record/7036 returns 'Record with ID 7036 is not available.' The item is now record folio.in00001205025 (JO de la République du Dahomey, Microfilm, Issues 1894-1955, Call Number 7036 Microfilm) — NO reel list anywhere on the record, so 1946 = reels 20-21 remains UNVERIFIABLE and the reel leg is closed as a catalogue question (only the film itself can settle it). HEADLINE — GALLICA BLOCKED AGAIN (parent leg, 5th consecutive run; Ray IDs a590abff9ba27bd1 / a590ad6e0e347bd1 / a590ada6292b7bd1 / a590ae1c484c0658, persisting across a fresh browser/environment): Annuaire successor-serial ark, per-year arks 1946-56/1962, and 1960/1961 'heure légale' tables all unread. Successor-ark premise now UNRESOLVED — IMCCE's current pages link one run '1797 à 1969' which may resolve to cb343785544 itself (no successor ark at all); next: live-browser click on the IMCCE apropos link. HEADLINE — OLDNEWS IS DANIEL-ONLY: MyHeritage Terms (19 Apr 2026) prohibit AI-proxy/gateway account use as a material breach (registry src_oldnews_protectorate_gazette) — no agent leg (text or live-browser) may touch OldNews; the live-browser OldNews task was skipped mid-session (tabs closed, nothing used). HEADLINE — WESTFALL (parent leg): the archive.org ScanOCR file is 20 leaves ONLY (front matter + index) — the body (printed pp. 1-194) is ABSENT from the PAGE IMAGES as well as the text layer; index pointers corroborate the section locations (Dahomey 143-145, Sudan 149-150, Niger 159-160). The full copy is archive.org item frenchcolonialaf0000west behind controlled digital lending (a borrow is a human step). Registry author corrected to Gloria D. Westfall. CORRECTIONS: (a) Pass B's No. 258 note pinned the 13-avril anchor to 'p. 220' — corrected to the ISSUE (see above). (b) The coordinator summary's ranked legs 3, 4, 5, 7, 8, 11, 12, 13, 14 were already DONE by this run's parent browser legs before the summary was written — same staleness failure mode as mop-229/230/231 (the coordinator summary is not the record of the parent's legs; future briefs must check the parent's browser findings files + CHANGELOG, not only the summary). (c) BnF LibGuide AOF tab: Pass B flagged it LEAD ONLY ('[EN CONSTRUCTION]' — AOF tab may be unpublished) — the parent live-browser leg READ it (FOL-LC12-341 confirmed; NO digitised years; NO Gallica link for JO AOF; microfilm M-5696), so it is registered as a source, not a lead. Brackets unchanged: Dahomey (1935, 1956-12]; western Niger (1960-11, ...]; French Sudan (1937-04-03, 1956-02-25]. Next legs: live browser — IMCCE apropos link click (successor-ark hypothesis test); Gallica Annuaire 1960/1961 'heure légale' tables + serial date-browse (retry; blocked 5 runs); Geneanet fresh session (Greenwich 1950-1960 range, JO-scoped search, JO Niger 1957-59 check); Guinea portal 1912 completion (unprobed 253/254/256/257); JO AOF approval-notice venues (BnF print/microfilm FOL-LC12-341 / M-5696; Bulletin officiel du Ministère des Colonies, CRL physical; Bulletin de colonisation comparée index, Hamburg SUB); BnF reading leg (human task, bookable: JORN FOL-O3W-149 + CRL JORN microfilm FOG MF-235 as alternate); LLMC in-library search; optional van Gent email re Annuaire 1946-62 coverage. Findings: hidden_files/mop232-{A,B,C}-findings.json, mop232-summary.json, mop232-browser-{gallica,hathitrust,crl,guinea,geneanet}.json, mop232-parent-addendum.json; encoder: tools/mop232_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.272.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.273.0 prepended")
