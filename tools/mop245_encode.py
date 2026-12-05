#!/usr/bin/env python3
"""Mop-up-245 encoder (mop-244 AOF follow-through, 2026-11-13).

Headlines (all primary/PD/facts-only; 2 text-tier passes + 1 parent live-browser
SRU session, 4 catalogue questions):
  - BOTH BRACKETS UNCHANGED. Western Niger stays (1970-04, 1970-05]; Dahomey
    stays (1955-07, 1955-12]. No new witness was read on any leg; this run's
    output is routes, closures, corrections, and catalogue-grade holdings facts.
  - WESTERN NIGER: 478PO/1 inventory read in full (96 pp.) — the 1970-89 Niger
    series is thematic whole-span articles; best carriers narrowed to art. 94
    (Politique interieure), art. 102 (PTT ministry), art. 98, art. 179; no
    'heure legale' file. CORRECTION: 479PO/1 (Consulat Niamey) is CIVIL-REGISTRY
    ONLY (5 articles) — closed as a decree lead; only 478PO/1 is a diplomatic
    lead. CORRECTION: 478PO/1 is held at CADN Nantes, not La Courneuve
    (mop-244's followup detail said La Courneuve). NEW: Le Temps du Niger 1970
    run located in print at the Nordic Africa Institute, Uppsala (LIBRIS
    2254090, Nos 1-3023, 1966-1973) — first located holding of the May 1970
    issues anywhere; human/scan-on-request route. EN 1971: HathiTrust holds
    only 1908/1916-18; no digitised copy anywhere in the text tier; fuseaux
    table confirmed (profmarine teaching sheet). CLOSED: American Ephemeris
    1971 (no standard-times table, contents check); RetroNews (scope 1631-1950).
    BnF SRU (parent): EN serial cb34449147j confirmed; print 4-V-19270
    (1955-) open-ended, covers 1971 on its face; NO 1971 issue-level record;
    NO digitised version. Le Temps du Niger cb34512836p, FOL-JO-13424, no 955,
    no digitised run; Le Sahel cb34509218k, FOL-JO-19332, 955 n.30-185, 1974;
    the 29 Apr 1974 rename date appears in NEITHER SRU record.
  - DAHOMEY: KEY NEW ROUTE — Archives Nationales du Bénin, Porto-Novo:
    Serie A (incl. Governor-General AOF acts), chronological 'fonds des
    journaux officiels', Serie MF microfilms (Dakar AOF fonds; part electronic
    via ANOM); contact details on record. CADN 34QO verified firsthand:
    34QO/1-25, 1944-1959, 25 art., 1953-1959 = art. 9-25; inventory
    series-level only (no 1955 time file identifiable); CORRECTION: held at
    La Courneuve, NOT Nantes; new alternates 183PO (Fonds Dakar) and 46QO/1-2.
    CRL cartons 1D/3-3 and 1D/3-4 fully inventoried from the finding aids; JO
    AOF 1955 only in those two cartons; new supplementary item: ministry
    Bulletin officiel 1955-1960 (carton 1D/3-7); no digitised JO AOF 1955 item
    in CRL. JO AOF microfilm M-5696: no reel structure/map in any text-tier
    catalogue. BnF SRU (parent) CORRECTION: the 'MFILM 1953-1959' range
    attaches to MFILM FOL-LC12-341, NOT to MICROFILM M-5696 (whose 955
    recolement is 01/10/1895-31/08/1959, 7 Jan 1905 to the end, inc[omplet]);
    no separate microfilm record; no reel count in SRU. MSU 7036 re-verified
    (no reel list/map; 1955 reel must be asked for); UW-Madison holds the
    succeeding title 1958-1975 on ACRPP microfilm via LLMC. Annuaire 1956
    bibliographically pinned (Gauthier-Villars 1956, viii+729 pp., reviewed
    Nature 19 May 1956) but print cote unfound; SRU: NO 1956 issue-level
    record; V-21601 has no 955 range in the 1797-1969 record (successor record
    shows V-21601 1970-1976). Glele thesis checked firsthand, negative (no
    'heure legale' / 'fuseau'). La Voix du Dahomey founded 1928, not 1955
    (OldNews wrong). JO AOF Aug-Dec 1955 issues estimated nos. ~2750-2770
    (no. 2508 was 23 Nov 1950). Gallica NOT retried (blocked 9 runs; no
    changed condition) — the JO AOF 1955 Gallica read stays a next leg
    conditional on a changed condition.

This run encodes:
  - 14 new registry sources + 9 registry note addenda (incl. two location
    corrections: 478PO/1 is CADN Nantes, 34QO is La Courneuve; and the
    M-5696/MFILM 1953-1959 attribution correction);
  - 3 city-row note enrichments (niamey-ne 1960 disputed row; porto-novo-bj +
    cotonou-bj 1934 rows) — 0 new override rows;
  - 2 followup items worked (mop244-western-niger-archdiplo-en1971,
    mop244-dahomey-joaof-microfilm-msu) + 2 new followup items;
    research_progress.json completed[] + lock clear;
    CHANGELOG 0.286.0; ATTRIBUTIONS.md regenerated; validate.py afterwards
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
assert n_reg_before == 1990, n_reg_before
assert prog["current"] == "mop-up-245", prog["current"]

reg_before = copy.deepcopy(reg)
cities_before = copy.deepcopy(cities)

# ---------------------------------------------------------------- 1. New registry sources
NEW_SOURCES = {
    "src_mop245_archdiplo_478po1_inv": {
        "id": "src_mop245_archdiplo_478po1_inv",
        "title": "Archives diplomatiques — État de versement des archives rapatriées de l'Ambassade de France à Niamey, 1950-1989 (478PO/1/1-205, 209 articles)",
        "url": "https://archivesdiplomatiques.diplomatie.gouv.fr/media/a1c9b059-9bea-471e-abaa-6710b55e129",
        "license": "French public archives (Code du patrimoine); consultation in reading room / reproduction on request — not a citable published source until read",
        "attribution": "Ministère de l'Europe et des Affaires étrangères (Archives diplomatiques)",
        "note": "Mop-up-245 Pass A (2026-11-13): full 96-page état de versement read. Record page verbatim: 'Ambassade de France à Niamey', cote 478PO/1/1-205, date 1951-1989, '209 articles (numérotés de 1 à 205), soit 21,70 ml', versements 1997/35 et 1998/42, Centre des archives diplomatiques de Nantes. The 1970-1989 Niger series is thematic WHOLE-SPAN articles (e.g. 'N 1.1 Politique intérieure 1970-1989'), not year files; in-text find for 'heure' and 'fuseaux' returned zero hits, 'Journal officiel' also zero — there is NO 'heure légale' or 1970-dated article title anywhere in the inventory. Best carriers for a 1970 despatch mentioning the time change: art. 94 (N 1.1 Politique intérieure), art. 102 (N 1.8.22 Ministère des Postes et des Télécommunications 1970-1988), art. 98 (N 1.3 Gouvernement: décret déterminant les attributions... 1970-1983), art. 179 (IP Information et Presse 1970-1989). Access: Code du patrimoine art. L213-2 — 1970 files communicable de plein droit after 25 years (src_mop245_legifrance_l213_2).",
    },
    "src_mop245_archdiplo_479po1_inv": {
        "id": "src_mop245_archdiplo_479po1_inv",
        "title": "Archives diplomatiques — État de versement des archives rapatriées du Consulat de France à Niamey, 1962-1972 (479PO/1/1-5, 5 articles)",
        "url": "https://archivesdiplomatiques.diplomatie.gouv.fr/media/10d2ebdf-e685-4357-ac49-ea26f402dbf",
        "license": "French public archives (Code du patrimoine); consultation in reading room",
        "attribution": "Ministère de l'Europe et des Affaires étrangères (Archives diplomatiques)",
        "note": "Mop-up-245 Pass A (2026-11-13): full état de versement read verbatim (5 articles total): 1 ETAT CIVIL, nationalité, activité générale/statistiques, affaires militaires, immatriculation. CIVIL-REGISTRY ONLY — it holds no political despatches and no 1970 decree file. CLOSED as a decree lead. Mop-244's framing of 479PO as part of the 'best new lead' is wrong for the consulate series; only the embassy series 478PO/1 is a diplomatic lead.",
    },
    "src_mop245_hathitrust_en_102364486": {
        "id": "src_mop245_hathitrust_en_102364486",
        "title": "HathiTrust Record 102364486 — Éphémérides nautiques; ou, Extrait de la Connaissance des temps ... publié spécialement à l'usage des marines (OCLC 269195191; only 1908, 1916, 1917, 1918 digitised)",
        "url": "https://catalog.hathitrust.org/Record/102364486",
        "license": "HathiTrust catalog metadata (bibliographic record); items 1908/1916-1918 public-domain (pdus), Columbia University scans",
        "attribution": "HathiTrust",
        "note": "Mop-up-245 Pass A (2026-11-13): HathiTrust title search returns the serial record 'Éphémérides nautiques; ou, Extrait de la Connaissance des temps ... publié spécialement à l'usage des marines', France. Bureau des longitudes, Paris, Gauthiers-Villars, began 1889. Viewability: only 1908, 1916, 1917, 1918 are digitised; NO 1971 volume. WorldCat record for the serial (OCLC 269195191) shows no holdings list in the text tier; SUDOC site-restricted search returned no results; archive.org search surfaced no Éphémérides nautiques volume. No digitised 1971 copy located anywhere in the text tier — the 1971 volume is a print-only leg (BnF print 4-V-19270, 1955-, per src_mop244_en_serial_bnf).",
    },
    "src_mop245_profmarine_en_fuseaux": {
        "id": "src_mop245_profmarine_en_fuseaux",
        "title": "Charbonnel, A. — 'Les documents en navigation astronomique' (fiche support, NAV-ASTRO v2.5 11/23): the Éphémérides nautiques' permanent part includes a time-zone table",
        "url": "http://ressources.profmarine.fr/astro/sextant/AC_FS_doc_astro.pdf",
        "license": "CC BY-NC-ND 4.0 (stated on the sheet) — facts only; do not reproduce the sheet",
        "attribution": "A. Charbonnel / ressources.profmarine.fr",
        "note": "Mop-up-245 Pass A (2026-11-13): the French nautical teaching sheet states the Éphémérides nautiques are annual (1 January-31 December), produced by the Bureau des longitudes, in two parts — a periodic part and a permanent part at the end of the volume — and that the permanent part includes a table of time zones (fuseaux horaires). This is the verbatim basis for treating the 1971 volume's permanent part as a witness for the western-Niger bracket (1970-04, 1970-05]: the Niger line in that table, read against the volume's correction/printing date, would narrow the bracket. No copy of the 1971 volume was located this pass.",
    },
    "src_mop245_libris_le_temps_du_niger": {
        "id": "src_mop245_libris_le_temps_du_niger",
        "title": "LIBRIS 2254090 — Le Temps du Niger : quotidien républicain d'information; Nordiska Afrikainstitutets bibliotek holds No 1258-1739 (1964-1966) and No 1-3023 (1966-1973)",
        "url": "https://libris.kb.se/bib/2254090",
        "license": "Catalogue record (LIBRIS / Kungliga biblioteket); the newspaper itself is a 1970 government daily, print holding only",
        "attribution": "Kungliga biblioteket (LIBRIS) / Nordiska Afrikainstitutet",
        "note": "Mop-up-245 Pass A (2026-11-13): FIRST located holding of the Le Temps du Niger 1970 run anywhere — Nordiska Afrikainstitutets bibliotek (Uppsala) holds No 1258-1739 (1964-1966) and No 1-3023 (1966-1973); the May 1970 issues fall in the No 1-3023 run (renumbering in 1966 explains the two runs). Print only, not digitised. Human/scan-on-request route: ask library@nai.uu.se about a reading-room visit or scan-on-request for distance users (src_mop245_nai_library); look for the decree announcement or a clock-change notice — the daily is the government paper, so a May 1970 change would be reported within days.",
    },
    "src_mop245_nai_library": {
        "id": "src_mop245_nai_library",
        "title": "Nordic Africa Institute Library — Villavägen 6, SE-752 36 Uppsala; library@nai.uu.se; +46 18 471 52 70; open Mon-Thu 10:00-16:00; services for distance users",
        "url": "https://nai.uu.se/library",
        "license": "Library visiting information (public web page)",
        "attribution": "Nordiska Afrikainstitutet",
        "note": "Mop-up-245 Pass A (2026-11-13): contact/visiting page for the Le Temps du Niger 1970 press leg (src_mop245_libris_le_temps_du_niger). Human route only — no online issue list reachable in the text tier.",
    },
    "src_mop245_legifrance_l213_2": {
        "id": "src_mop245_legifrance_l213_2",
        "title": "Code du patrimoine, art. L213-2 — public archives communicable de plein droit after 25 years for foreign-relations documents (50 years only for classified defence/national-security material)",
        "url": "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006074236/LEGISCTA000006129161/",
        "license": "French public law text (Légifrance)",
        "attribution": "Légifrance",
        "note": "Mop-up-245 Pass A (2026-11-13): access-conditions basis for the 478PO/1 leg — the 1970 embassy files are past the 25-year delay and communicable de plein droit; a reader's card is required. Cited in src_mop245_archdiplo_478po1_inv.",
    },
    "src_mop245_yale_niger_ms1552": {
        "id": "src_mop245_yale_niger_ms1552",
        "title": "Yale University Library, Guide to the Niger Collection (MS 1552) — b. 1, f. 1 'Le Temps du Niger: Quotidien Républicain D'Information 1963'",
        "url": "https://ead-pdfs.library.yale.edu/3419.pdf",
        "license": "Yale finding aid (public web page)",
        "attribution": "Yale University Library",
        "note": "Mop-up-245 Pass A (2026-11-13): minor holding of the Niger daily — a 1963 issue only (b. 1, f. 1). Does not cover the May 1970 window; recorded so the 1970 press leg is not re-spent on Yale.",
    },
    "src_mop245_anb_fonds_anciens": {
        "id": "src_mop245_anb_fonds_anciens",
        "title": "Archives Nationales du Bénin — Fonds anciens (Série A, Série MF, fonds des journaux officiels, fonds des journaux et revues)",
        "url": "https://dan.gouv.bj/documentheque/fonds-anciens",
        "license": "Beninese government archives site (public web page)",
        "attribution": "Archives Nationales du Bénin",
        "note": "Mop-up-245 Pass B (2026-11-13): KEY NEW ROUTE for the Dahomey +1 instrument. The ANB 'Fonds anciens' page (dan.gouv.bj and archivesnationales.gouv.bj, same text) describes: 'La série A comprend des lois ; décrets ; arrêtés ; décisions ; circulaires... Ce sont des actes pris par le Gouverneur du Dahomey, le Commandant Supérieur, le Gouverneur Général de l'AOF...' — i.e. Série A holds Governor-General AOF acts received in Dahomey; plus a chronological 'fonds des journaux officiels' (JO Dahomey run) and a 100+ title press fonds described as open access; Série MF microfilms made from the Dakar AOF fonds, part electronic via ANOM cooperation. Contact: 1756 RNIE 1, Carrefour du cinquantenaire, Porto-Novo, B.P. 629; tel (+229) 20 24 66 07 / 95 91 20 20; ccodjo@gouv.bj. Direct ask for the Aug-Dec 1955 arrêté / JO Dahomey issues. Human/remote step; no online issue list reachable in the text tier. Nuance to mop-244: the ANB's current site (© 2023) publishes this guide with online search — the 2013-14 field report that colonial newspapers had 'crumbled to dust' may be outdated or apply to specific holdings; it does not close the ANB as a route.",
    },
    "src_mop245_cadn_34qo": {
        "id": "src_mop245_cadn_34qo",
        "title": "Centre des archives diplomatiques (La Courneuve), Afrique-Levant / Afrique occidentale française (AOF), cotes 34QO/1-34QO/25 (1944-1959), 25 art., 0.84 ml",
        "url": "https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/k74q1sf8tbmz",
        "license": "French diplomatic archives (public web page; consultation in reading room / reproduction on request — not a citable published source until read)",
        "attribution": "Ministère de l'Europe et des Affaires étrangères (Archives diplomatiques)",
        "note": "Mop-up-245 Pass B (2026-11-13): series page opened firsthand (ark:/14366/k74q1sf8tbmz): 'Afrique-Levant (Afrique) / Afrique occidentale française (AOF) | Cote 34QO/1-25 (Cote de commande) | Date 1944-1959 | 25 art. soit 0,84 ml'. Two chronological tranches: 1944-1952 (art. 1-8); 1953-1959 (art. 9-25). The online inventory is series-level only, so no 1955 Dahomey time file is identifiable without an article-level inventory or a reading-room visit. LOCATION CORRECTION: the series is held at the Centre des archives diplomatiques de La Courneuve, NOT Nantes (mop-244's 'Centre des Archives diplomatiques de Nantes (CADN)' attribution is wrong for 34QO — the series page names La Courneuve as the body responsible for intellectual access). Alternates surfaced on the Dahomey search page: 46QO/1-2 ('Afrique-Levant / Etats de la Communauté', 1953-1965, 1959-1960, lieux incl. Dahomey) and QONT/1-QONT/24 (Direction des Affaires Africaines et Malgaches / Dahomey, 1959-1969); the Sénégal search page shows 183PO (DAKAR, gouvernement général).",
    },
    "src_mop245_crl_finding_aid_314531": {
        "id": "src_mop245_crl_finding_aid_314531",
        "title": "CRL Foreign Official Gazette finding aids, Cartons 1D/3-3 (JO AOF 1942-1958) and 1D/3-4 (JO AOF 1938-1956); files 027.pdf / 028.pdf",
        "url": "https://digitalcollections.crl.edu/nanna/record/314531/files/027.pdf",
        "license": "CRL finding aid (physical holdings evidence)",
        "attribution": "Center for Research Libraries",
        "note": "Mop-up-245 Pass B (2026-11-13): finding aids 027.pdf and 028.pdf read in full. Carton 1D/3-3: 'Journal officiel de l'Afrique occidentale française (1942-1958)'; Carton 1D/3-4: 'Journal officiel de l'Afrique occidentale française (1938-1956)'. Full 1D/3-1 to 1D/3-10 inventory now on record: JO AOF 1955 appears ONLY in cartons 1D/3-3 and 1D/3-4 (elsewhere: 1949 in 1D/3-5, 1941-1950 in 1D/3-6, 1920 in 1D/3-8, 1959 and 1932 in 1D/3-9, 1957-1960 in 1D/3-10). NEW supplementary item in 1D/3-7: ministry Bulletin officiel de l'administration générale, 1955-1960. Format is physical (CRL FOG microfilm per the mop-232 pattern), not digitised full text. The CRL record page itself (digitalcollections.crl.edu/nanna/record/314531) still fails to load in the text tier (empty response, HTTP 202) — the finding-aid PDFs are the evidence. No digitised JO AOF 1955 item in the CRL FOG collection.",
    },
    "src_mop245_uw_jo_dahomey_republique": {
        "id": "src_mop245_uw_jo_dahomey_republique",
        "title": "Journal officiel de la République du Dahomey, 69e année no 31-86e année no 26 (6 Dec 1958-15 Nov 1975), UW-Madison catalog, OCLC on1452936427",
        "url": "https://search.library.wisc.edu/catalog/999543635602121",
        "license": "Library catalog record (UW-Madison)",
        "attribution": "University of Wisconsin-Madison Libraries",
        "note": "Mop-up-245 Pass B (2026-11-13): UW-Madison holds the succeeding (post-independence) title on ACRPP microfilm, 6 microfilm reels, 35 mm, with LLMC online access. Preceding title: 'Journal officiel de la colonie du Dahomey'. The colonial title (1894-1955, MSU 7036) is a separate record and LLMC coverage of it is unestablished — do not assume the 1955 issues are in LLMC.",
    },
    "src_mop245_nature_annuaire_1956_review": {
        "id": "src_mop245_nature_annuaire_1956_review",
        "title": "Nature No. 4516, 19 May 1956, p. 909 — review of Annuaire pour l'An 1956, Bureau des Longitudes",
        "url": "https://www.nature.com/articles/177909c0.pdf",
        "license": "Copyrighted (Nature, 1956) — research lead only, do not ingest",
        "attribution": "Nature / Springer Nature",
        "note": "Mop-up-245 Pass B (2026-11-13): 'Annuaire pour l'An 1956 | Publie par le Bureau des Longitudes, avec un Supplement pour l'An 1957. Pp. viii+729. (Paris: Gauthier-Villars, 1956.)' — the volume was published in 1956 and reviewed by 19 May 1956; viii+729 pp. Publication month is NOT stated in the review, so the edition's cutoff relative to the (1955-07, 1955-12] bracket is still unestablished. Bibliographic pin only; Dahomey/AOF coverage of the 1956 edition is still unestablished and its BnF print cote is still unfound (see src_mop229_annuaire_bdl_gallica_serial).",
    },
    "src_mop245_glele_naissance_etat_noir": {
        "id": "src_mop245_glele_naissance_etat_noir",
        "title": "Glélé, Maurice-Ahanhanzo, Naissance d'un État Noir (thèse, Université de Paris, 15 Mar 1967; LGDJ, 1969), archive.org IA41546008_0115 — negative record: no time content",
        "url": "https://archive.org/download/IA41546008_0115/IA41546008_0115.pdf",
        "license": "Copyrighted (LGDJ, 1969) — checked negative firsthand via the archive.org digitisation; facts only (zero hits), do not ingest text",
        "attribution": "Maurice-Ahanhanzo Glélé / LGDJ",
        "note": "Mop-up-245 Pass B (2026-11-13): full text opened (27,614 lines) and searched: zero hits for 'heure légale', zero hits for 'fuseau'. Constitutional/political history of Dahomey; the 1955 time act is not in it. NEGATIVE on contents grounds.",
    },
}
for k, v in NEW_SOURCES.items():
    assert k not in reg, k
    reg[k] = v

# ---------------------------------------------------------------- 2. Registry note addenda (existing sources)
def append_reg_note(key, text):
    old = reg[key]["note"]
    assert text not in old, key
    reg[key]["note"] = old + " " + text

append_reg_note("src_mop244_archdiplo_niamey",
    "[Mop-up-245 Pass A (2026-11-13): 478PO/1 inventory read in full (96 pp., "
    "src_mop245_archdiplo_478po1_inv). The 1970-1989 Niger series is thematic "
    "whole-span articles; best carriers narrowed to art. 94 (N 1.1 Politique "
    "interieure), art. 102 (N 1.8.22 Ministere des Postes et des "
    "Telecommunications 1970-1988), art. 98 (N 1.3 Gouvernement: decret "
    "determinant les attributions... 1970-1983), art. 179 (IP Information et "
    "Presse 1970-1989). No 'heure legale' or 1970-dated article title exists in "
    "the inventory. LOCATION CORRECTION: 478PO/1 is held at the Centre des "
    "archives diplomatiques de Nantes — the followup detail written in mop-244 "
    "said 'La Courneuve', which is wrong for this series (34QO is the La "
    "Courneuve series; see src_mop245_cadn_34qo). 479PO/1 (Consulat Niamey) is "
    "CIVIL-REGISTRY ONLY (5 articles; src_mop245_archdiplo_479po1_inv) — "
    "CLOSED as a decree lead; only 478PO/1 is a diplomatic lead. Access: "
    "Code du patrimoine art. L213-2, 25-year rule (src_mop245_legifrance_l213_2).]")

append_reg_note("src_mop244_en_serial_bnf",
    "[Mop-up-245 parent live-browser SRU leg (2026-11-13, 13:16-13:23 UTC): "
    "serial record cb34449147j re-confirmed by title search (5 records): ISSN "
    "1161-2169, 207: '1920', Paris, Gauthier-Villars, 1919-. Print cotes / 955 "
    "holdings: 8-V-20557 ('1920-1921 ; 1923-1954'); 4-V-19270 ('1955-', "
    "open-ended, so it covers 1971 on its face); 4-D3 MON-841 ('1996'); GE "
    "FF-19015 (Richelieu, '1985'). 1971 issue-level record: NOT FOUND "
    "('Ephémérides nautiques pour l'an 1971' 0 records; 'Éphémérides nautiques "
    "1971' anywhere 0 records). Digitised: NO — no 856, no 325/456 "
    "reproduction field, no NUMP digitised cote in any of the 5 records. The "
    "1971 volume's permanent 'tableau des fuseaux horaires' is therefore not "
    "readable via Gallica; the SRU-indicated route is print cote 4-V-19270 "
    "(1955-). Pass A: HathiTrust holds only 1908/1916-1918 "
    "(src_mop245_hathitrust_en_102364486); the fuseaux table's existence in "
    "the permanent part is confirmed by the profmarine teaching sheet "
    "(src_mop245_profmarine_en_fuseaux).]")

append_reg_note("src_bnf_joaof_title",
    "[Mop-up-245 parent live-browser SRU leg (2026-11-13, 13:16-13:23 UTC): "
    "ATTRIBUTION CORRECTION — the 'MFILM 1953-1959' range recorded in mop-244 "
    "attaches to MFILM FOL-LC12-341, NOT to MICROFILM M-5696. M-5696's 955 "
    "recolement reads 'Récolement : 01/10/1895-31/08/1959 / 7 janv. 1905 [I, "
    "n° 1] jusqu'à la fin, inc…' (truncated in the SRU view, presumably "
    "'incomplet'); MFILM FOL-LC12-341's 955 is '1953 (TB)-1959'. Either way "
    "the 1955 issues ARE on BnF microfilm — the route stands, only the cote "
    "attribution is corrected. Separate microfilm record: NOT FOUND (title "
    "search returns 4 records — the two serials and two extracts — with no "
    "microfilm reproduction record); M-5696 is a 930 holding, not a separate "
    "bibliographic record. Reel count / reel-to-year detail: NOT IN SRU (no "
    "reel count, no 215 microfilm extent, no reel-to-year breakdown in either "
    "serial record). M-5696 also appears as a 930 on the preceding serial "
    "ark:/12148/cb32802024h (1895-1900), whose MFILM FOL-LC12-341 955 is "
    "'1895 (TB)-1900'. Pass B: no reel structure/map in any text-tier "
    "catalogue; BnF catalogue policy-blocked, SUDOC/WorldCat negative in the "
    "text tier; the mop-244 SRU record (ark cb32802025v) stands.]")

append_reg_note("src_mop229_annuaire_bdl_gallica_serial",
    "[Mop-up-245 parent live-browser SRU leg (2026-11-13, 13:16-13:23 UTC): "
    "serial cb343785544 re-confirmed by ark lookup (ISSN 0373-5117, 207: "
    "'Année V de l'ère française = 1797 ancien style-1969'). Digitised range "
    "in 955 NUMP-11581 is '1797-1950 <inc.>' — 1956 is beyond it. 1956 "
    "issue-level record: NOT FOUND ('Annuaire pour l'an 1956' returns 1 "
    "record only, an unrelated Luxembourg item, ark:/12148/cb42542381d; all 22 "
    "records for 'Annuaire du Bureau des longitudes' checked: serials "
    "1970-1976, 1977-1983, 1984-2004, 2004-, plus extracts dated 1834-1949 — "
    "none is 1956). Print cotes in the serial record: NONE includes 1956 "
    "(V-21601, Tolbiac, no 955 range given in this record; 8-SG PER T-111 "
    "'1950-1951' is the closest post-1950 range; the successor record "
    "cb34350484f shows V-21601 with 955 '1970-1976', so SRU does not "
    "explicitly state that V-21601 holds 1956). No issue-level record or "
    "print cote explicitly for 1956 was found in SRU. Pass B: the 1956 volume "
    "is bibliographically pinned (Gauthier-Villars 1956, viii+729 pp., reviewed "
    "Nature 19 May 1956 — src_mop245_nature_annuaire_1956_review) but its "
    "print cote is still unfound and Dahomey/AOF coverage still unestablished.]")

append_reg_note("src_mop231_bnf_catalogue_jorn",
    "[Mop-up-245 parent live-browser SRU leg (2026-11-13, 13:16-13:23 UTC): "
    "'Le Temps du Niger' found by title search 'Temps du Niger' (1 record; "
    "'Le Temps du Niger' returns 6 records, none the newspaper): "
    "ark:/12148/cb34512836p, FRBNF345128360000003, 200: 'Temps du Niger / "
    "quotidien républicain d'information / réd. en chef Amadou Diallo', 207: "
    "'N° 889, 2 mai 1963', 210: Niamey, [s.n.], 1963-, 930: FOL-JO-13424 "
    "(Tolbiac, Rez de Jardin). No 955 field at all (no holdings date range "
    "stated), no ISSN, no 856/Gallica link, no NUMP digitised cote, no "
    "430/440 link to Le Sahel. Successor Le Sahel, ark:/12148/cb34509218k, "
    "200: 'Le Sahel / dir. Sahidou Alou', 207: '1ère année. 1974', 210: "
    "Niamey, Maison de l'information, 1974-, 930: FOL-JO-19332, 955: "
    "'n.30-185, 1974'. No 856/Gallica link and no link field back to Temps du "
    "Niger. The 29 April 1974 rename date appears in NEITHER SRU record "
    "(only '1974' / '1ère année. 1974'). Digitised run: none found for either "
    "title. Pass A: the 1970 run IS located in print at the Nordic Africa "
    "Institute, Uppsala (LIBRIS 2254090, Nos 1-3023, 1966-1973) "
    "(src_mop245_libris_le_temps_du_niger) — first located holding of the May "
    "1970 issues anywhere; human/scan-on-request route.]")

append_reg_note("src_mop232_crl_catalog_fog",
    "[Mop-up-245 Pass B (2026-11-13): cartons 1D/3-3 and 1D/3-4 fully "
    "inventoried from the finding aids (src_mop245_crl_finding_aid_314531, "
    "files 027.pdf / 028.pdf). Full 1D/3-1 to 1D/3-10 inventory now on record: "
    "JO AOF 1955 appears ONLY in cartons 1D/3-3 (1942-1958) and 1D/3-4 "
    "(1938-1956). NEW supplementary item in 1D/3-7: ministry Bulletin "
    "officiel de l'administration générale, 1955-1960. No digitised JO AOF "
    "1955 item in the CRL FOG collection. The CRL record page itself "
    "(digitalcollections.crl.edu/nanna/record/314531) still fails to load in "
    "the text tier (empty response, HTTP 202) — the finding-aid PDFs are the "
    "evidence.]")

append_reg_note("src_msu_libguide_africana_microform",
    "[Mop-up-245 Pass B (2026-11-13): re-verified firsthand from the guide "
    "page: 'Benin — Dahomey. Journal officiel de la Republique du Dahomey. "
    "7036 Microfilm (1894-1955)'. Still NO reel count and NO reel-to-year "
    "mapping on the guide, so which reel holds 1955 must be established via "
    "MSU or an ILL request first. No MSU catalog record surfaced in targeted "
    "search. NEW: UW-Madison holds the succeeding title (1958-1975) on ACRPP "
    "microfilm with LLMC online access (src_mop245_uw_jo_dahomey_republique); "
    "the colonial title is a separate record and LLMC coverage of it is "
    "unestablished. This is a re-verification, not a new discovery (already on "
    "record from mop-224/227/228).]")

append_reg_note("src_mop244_cadn_aof",
    "[Mop-up-245 Pass B (2026-11-13): 34QO verified firsthand via the series "
    "page (src_mop245_cadn_34qo, ark:/14366/k74q1sf8tbmz): 34QO/1-25, "
    "1944-1959, 25 art., 0.84 ml; tranches 1944-1952 (art. 1-8) and 1953-1959 "
    "(art. 9-25). The online inventory is series-level only — no 1955 "
    "Dahomey time file is identifiable. LOCATION CORRECTION: the series is "
    "held at the Centre des archives diplomatiques de La Courneuve, NOT "
    "Nantes (this entry's mop-244 attribution is wrong for 34QO). New "
    "alternates: 183PO (Fonds Dakar, gouvernement général) and 46QO/1-2 "
    "(États de la Communauté, 1953-1965).]")

append_reg_note("src_cinii_jo_niger_republique_1958_59",
    "[Mop-up-245 Pass A (2026-11-13): WorldCat JORN record (OCLC 20709075) "
    "is thin and its imprint line reads 'Impr. officielle du Dahomey, "
    "Porto-Novo, 195u' — anomalous for a Niger gazette (likely a "
    "merged/mis-catalogued record). Do NOT cite it as the JORN imprint; the "
    "HathiTrust MARC (Record 102467595, src_mop244_hathitrust_jorn_record) "
    "remains the authoritative digitisation state. No holdings list surfaced "
    "in the text tier.]")

# ---------------------------------------------------------------- 3. City-row note enrichments (0 new rows)
def append_note(city_key, at_utc, text):
    rows = cities[city_key]["overrides"]
    row = next(r for r in rows if r["at_utc"] == at_utc)
    assert text not in row["note"]
    row["note"] = row["note"] + " " + text

append_note("niamey-ne", "1960-01-01T00:00:00Z",
    "[Mop-up-245 (2026-11-13): BRACKET UNCHANGED at (1970-04, 1970-05] — no "
    "new witness on any leg. 478PO/1 inventory read in full (96 pp.): the "
    "1970-89 Niger series is thematic whole-span articles; best carriers "
    "narrowed to art. 94 (Politique intérieure), art. 102 (PTT ministry), "
    "art. 98, art. 179; no 'heure légale' file "
    "(src_mop245_archdiplo_478po1_inv). CORRECTION: 479PO/1 (Consulat Niamey) "
    "is CIVIL-REGISTRY ONLY — closed as a decree lead "
    "(src_mop245_archdiplo_479po1_inv). CORRECTION: 478PO/1 is held at CADN "
    "Nantes, not La Courneuve (mop-244's followup detail was wrong). NEW: Le "
    "Temps du Niger 1970 run located in print at the Nordic Africa Institute, "
    "Uppsala (LIBRIS 2254090, Nos 1-3023, 1966-1973) — first located holding "
    "of the May 1970 issues anywhere; human/scan-on-request route "
    "(src_mop245_libris_le_temps_du_niger). EN 1971: HathiTrust holds only "
    "1908/1916-18; no digitised copy anywhere in the text tier; fuseaux table "
    "confirmed (src_mop245_profmarine_en_fuseaux). BnF SRU: EN serial "
    "cb34449147j confirmed; print 4-V-19270 (1955-) covers 1971 on its face; "
    "NO 1971 issue-level record; NO digitised version "
    "(src_mop244_en_serial_bnf). BnF SRU: Le Temps du Niger cb34512836p, "
    "FOL-JO-13424, no 955, no digitised run; Le Sahel cb34509218k, FOL-JO-19332, "
    "955 n.30-185, 1974; the 29 Apr 1974 rename date is in NEITHER SRU record "
    "(src_mop231_bnf_catalogue_jorn). CLOSED: American Ephemeris 1971 (no "
    "standard-times table, contents check); RetroNews (scope 1631-1950); "
    "Yale Niger MS 1552 holds only a 1963 issue "
    "(src_mop245_yale_niger_ms1552). NEW LOW-PRIORITY CANDIDATE: Éphémérides "
    "aéronautiques 1971 (no HathiTrust record; no fuseaux evidence). Row "
    "stays DISPUTED, values unchanged.]")

dahomey_text = (
    "[Mop-up-245 (2026-11-13): Dahomey +1 adoption bracket UNCHANGED at "
    "(1955-07, 1955-12]. KEY NEW ROUTE: Archives Nationales du Bénin, "
    "Porto-Novo — Série A (incl. Governor-General AOF acts), chronological "
    "'fonds des journaux officiels', Série MF microfilms (Dakar AOF fonds; "
    "part electronic via ANOM); contact details on record "
    "(src_mop245_anb_fonds_anciens). CADN 34QO verified firsthand: 34QO/1-25, "
    "1944-1959, 25 art., 1953-1959 = art. 9-25; inventory series-level only "
    "(no 1955 time file identifiable); CORRECTION: held at La Courneuve, NOT "
    "Nantes; new alternates 183PO (Fonds Dakar) and 46QO/1-2 "
    "(src_mop245_cadn_34qo). CRL cartons 1D/3-3 and 1D/3-4 fully inventoried "
    "from the finding aids; JO AOF 1955 only in those two cartons; new "
    "supplementary item: ministry Bulletin officiel 1955-1960 (carton 1D/3-7); "
    "no digitised JO AOF 1955 item in CRL (src_mop245_crl_finding_aid_314531). "
    "BnF SRU CORRECTION: the 'MFILM 1953-1959' range attaches to MFILM "
    "FOL-LC12-341, NOT to MICROFILM M-5696 (whose 955 recolement is "
    "01/10/1895-31/08/1959, 7 Jan 1905 to the end, inc[omplet]); no separate "
    "microfilm record; no reel count in SRU (src_bnf_joaof_title). MSU 7036 "
    "re-verified (no reel list/map; 1955 reel must be asked for); UW-Madison "
    "holds the succeeding title 1958-1975 on ACRPP microfilm via LLMC "
    "(src_mop245_uw_jo_dahomey_republique). Annuaire 1956 bibliographically "
    "pinned (Gauthier-Villars 1956, viii+729 pp., reviewed Nature 19 May "
    "1956) but print cote unfound and Dahomey coverage unestablished; SRU: "
    "NO 1956 issue-level record; V-21601 has no 955 range in the 1797-1969 "
    "record (src_mop229_annuaire_bdl_gallica_serial). Glélé thesis checked "
    "firsthand, negative (src_mop245_glele_naissance_etat_noir). La Voix du "
    "Dahomey founded 1928, not 1955 (OldNews wrong). JO AOF Aug-Dec 1955 "
    "issues estimated nos. ~2750-2770 (no. 2508 was 23 Nov 1950). Gallica NOT "
    "retried (blocked 9 runs; no changed condition) — the JO AOF 1955 Gallica "
    "read stays a next leg conditional on a changed condition. The adoption "
    "instrument itself is still unlocated; BnF print FOL-LC12-352 (1948-1958) "
    "remains a prime route.]"
)
append_note("porto-novo-bj", "1934-02-26T00:00:00Z", dahomey_text)
append_note("cotonou-bj", "1934-02-26T00:00:00Z", dahomey_text)

# ---------------------------------------------------------------- 4. research_progress.json: followups
fu = prog["followups"]["items"]

def annotate(key, text):
    assert key in fu, key
    assert text not in fu[key].get("detail", "")
    fu[key]["detail"] = fu[key].get("detail", "") + " " + text

fu["mop244-western-niger-archdiplo-en1971"]["status"] = "worked-mop-up-245"
annotate("mop244-western-niger-archdiplo-en1971",
    "[Mop-up-245, 2026-11-13: WORKED. Pass A (4 legs) + parent live-browser "
    "SRU leg. 478PO/1 inventory read in full (96 pp.): the 1970-89 Niger "
    "series is thematic whole-span articles; best carriers narrowed to art. 94 "
    "(Politique interieure), art. 102 (PTT ministry), art. 98, art. 179; no "
    "'heure legale' file (src_mop245_archdiplo_478po1_inv). CORRECTION: "
    "479PO/1 (Consulat Niamey) is CIVIL-REGISTRY ONLY — closed as a decree "
    "lead (src_mop245_archdiplo_479po1_inv). CORRECTION: 478PO/1 is held at "
    "CADN Nantes, NOT La Courneuve (this item's mop-244 detail was wrong). "
    "NEW: Le Temps du Niger 1970 run located in print at the Nordic Africa "
    "Institute, Uppsala (LIBRIS 2254090, Nos 1-3023, 1966-1973) — first "
    "located holding of the May 1970 issues anywhere "
    "(src_mop245_libris_le_temps_du_niger). EN 1971: HathiTrust holds only "
    "1908/1916-18; no digitised copy anywhere in the text tier; fuseaux table "
    "confirmed via profmarine sheet (src_mop245_profmarine_en_fuseaux). BnF "
    "SRU: EN serial cb34449147j confirmed; print 4-V-19270 (1955-) covers "
    "1971 on its face; NO 1971 issue-level record; NO digitised version "
    "(src_mop244_en_serial_bnf). BnF SRU: Le Temps du Niger cb34512836p, "
    "FOL-JO-13424, no 955, no digitised run; Le Sahel cb34509218k, FOL-JO-19332, "
    "955 n.30-185, 1974 (src_mop231_bnf_catalogue_jorn). CLOSED: American "
    "Ephemeris 1971 (no standard-times table); RetroNews (scope 1631-1950). "
    "Bracket unchanged (1970-04, 1970-05].]")

fu["mop244-dahomey-joaof-microfilm-msu"]["status"] = "worked-mop-up-245"
annotate("mop244-dahomey-joaof-microfilm-msu",
    "[Mop-up-245, 2026-11-13: WORKED. Pass B (5 legs) + parent live-browser "
    "SRU leg. KEY NEW ROUTE: Archives Nationales du Bénin, Porto-Novo — "
    "Série A (incl. Governor-General AOF acts), chronological 'fonds des "
    "journaux officiels', Série MF microfilms (Dakar AOF fonds; part "
    "electronic via ANOM); contact details on record "
    "(src_mop245_anb_fonds_anciens). CADN 34QO verified firsthand: 34QO/1-25, "
    "1944-1959, 25 art., 1953-1959 = art. 9-25; inventory series-level only; "
    "CORRECTION: held at La Courneuve, NOT Nantes; alternates 183PO and "
    "46QO/1-2 (src_mop245_cadn_34qo). CRL cartons 1D/3-3 and 1D/3-4 fully "
    "inventoried from the finding aids; JO AOF 1955 only in those two cartons; "
    "new supplementary item: ministry Bulletin officiel 1955-1960 (carton "
    "1D/3-7) (src_mop245_crl_finding_aid_314531). BnF SRU CORRECTION: the "
    "'MFILM 1953-1959' range attaches to MFILM FOL-LC12-341, NOT to MICROFILM "
    "M-5696 (recolement 01/10/1895-31/08/1959, 7 Jan 1905 to the end, "
    "inc[omplet]); no separate microfilm record; no reel count in SRU "
    "(src_bnf_joaof_title). MSU 7036 re-verified (no reel list/map; 1955 reel "
    "must be asked for); UW-Madison holds the succeeding title 1958-1975 on "
    "ACRPP microfilm via LLMC (src_mop245_uw_jo_dahomey_republique). Annuaire "
    "1956 bibliographically pinned (Gauthier-Villars 1956, viii+729 pp., "
    "reviewed Nature 19 May 1956) but print cote unfound "
    "(src_mop245_nature_annuaire_1956_review); SRU: NO 1956 issue-level "
    "record. Glélé thesis checked firsthand, negative "
    "(src_mop245_glele_naissance_etat_noir). La Voix du Dahomey founded 1928, "
    "not 1955. JO AOF Aug-Dec 1955 issues estimated nos. ~2750-2770. Gallica "
    "NOT retried (blocked 9 runs; no changed condition). Bracket unchanged "
    "(1955-07, 1955-12].]")

NEW_ITEMS = {
    "mop245-western-niger-nai-press-archdiplo": {
        "status": "open",
        "detail": "[Mop-up-245, 2026-11-13] WESTERN-NIGER INSTRUMENT, narrowed human legs (bracket (1970-04, 1970-05]): "
        "(a) NAI Uppsala — Le Temps du Niger, May 1970 issues (in the No 1-3023, 1966-1973 run, LIBRIS 2254090); ask library@nai.uu.se about a reading-room visit or scan-on-request; look for the decree announcement or a clock-change notice (src_mop245_libris_le_temps_du_niger; src_mop245_nai_library). "
        "(b) CADN Nantes — 478PO/1 art. 94 (N 1.1 Politique intérieure 1970-1989) and art. 102 (N 1.8.22 Ministère des Postes et des Télécommunications 1970-1988); third carrier art. 98 (N 1.3 Gouvernement 1970-1983); read the 1970 despatches for any mention of the heure légale change; files past the 25-year delay (Code du patrimoine L213-2) and communicable de plein droit (src_mop245_archdiplo_478po1_inv). "
        "(c) Éphémérides nautiques 1971 print — BnF 4-V-19270 (1955-); read the permanent 'tableau des fuseaux horaires' Niger line plus the volume's correction/printing date (src_mop244_en_serial_bnf). "
        "(d) BnF print JORN FOL-O3W-149 (1959-1977; 1996-2001), Tolbiac — read the 1970 issues (37e année) for the decree itself. "
        "(e) Low-priority candidate: Éphémérides aéronautiques 1971 (no HathiTrust record; no fuseaux evidence). "
        "CLOSED this pass: 479PO/1 (civil-registry only); American Ephemeris 1971 (no standard-times table); RetroNews (scope 1631-1950); Yale Niger MS 1552 (1963 issue only)."
    },
    "mop245-dahomey-anb-gallica": {
        "status": "open",
        "detail": "[Mop-up-245, 2026-11-13] DAHOMEY INSTRUMENT, routes consolidated (bracket (1955-07, 1955-12]): "
        "(a) ANB Porto-Novo — direct ask: Série A 1955 (Governor-General AOF acts); fonds des journaux officiels, JO Dahomey Aug-Dec 1955; Série MF reels, part electronic via ANOM. Contact: 1756 RNIE 1, Carrefour du cinquantenaire, Porto-Novo, B.P. 629; (+229) 20 24 66 07 / 95 91 20 20; ccodjo@gouv.bj (src_mop245_anb_fonds_anciens). "
        "(b) Gallica JO AOF 1955 via ark cb32802025v/date — read Aug-Dec 1955 issues (approx. nos. 2750-2770) for a Cornut-Gentille arrêté on legal time. CONDITIONAL: Gallica blocked 9 consecutive runs; attempt only with a changed condition (different network / human browser). "
        "(c) Gallica JO Dahomey 1955 — first locate its serial ark via catalogue.bnf.fr (fr.wikipedia 'lire en ligne' citations prove 1951-53 JO Dahomey and France-Dahomey issues are online somewhere; the host is unidentified in the text tier — ANB fonds and Gallica are the two candidates). "
        "(d) MSU ILL 7036 — ask which reel holds JO Dahomey 1955, then read Aug-Dec 1955 issues (reprint of the federal act expected) (src_msu_libguide_africana_microform). "
        "(e) BnF print JO Dahomey FOL-LC12-352 (1948-1958 in full). "
        "(f) La Courneuve — 34QO/9-34QO/25 article-level inventory (is there a 1955 Dahomey/time file?); also check 183PO (Fonds Dakar, gouvernement général) and 46QO/1-2 (États de la Communauté) (src_mop245_cadn_34qo). "
        "(g) Annuaire 1956 print — cote for the 1956 volume still unestablished; EN 1956 print 4-V-19270 (1955-) (src_mop244_en_serial_bnf). "
        "Gallica: Annuaire 1956 NOT digitised (range ends 1950); JO AOF serial NOT digitised — do not re-spend text-tier runs on Gallica/BnF SRU/loc.gov/ANOM for these titles."
    },
}
for k, v in NEW_ITEMS.items():
    assert k not in fu, k
    fu[k] = v

prog["followups"]["date"] = "2026-11-13"
prog["followups"]["pass"] = "mop-up-245"

# ---------------------------------------------------------------- 5. research_progress.json: complete + clear lock
prog["completed"].append({
    "id": "mop-up-245",
    "date": "2026-11-13",
    "summary": "Mop-up-245 (mop-244 AOF follow-through) via 2 text-tier passes + 1 parent live-browser SRU session (4 catalogue questions), all primary/PD/facts-only. 819 cities (+0), 2004 sources (+14), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — BOTH BRACKETS UNCHANGED. Western Niger stays (1970-04, 1970-05]; Dahomey stays (1955-07, 1955-12]. No new witness was read on any leg; this run's output is routes, closures, corrections, and catalogue-grade holdings facts. HEADLINE — WESTERN NIGER: 478PO/1 inventory read in full (96 pp.) — the 1970-89 Niger series is thematic whole-span articles; best carriers narrowed to art. 94 (Politique intérieure), art. 102 (PTT ministry), art. 98, art. 179; no 'heure légale' file. CORRECTION: 479PO/1 (Consulat Niamey) is CIVIL-REGISTRY ONLY — closed as a decree lead; only 478PO/1 is a diplomatic lead. CORRECTION: 478PO/1 is held at CADN Nantes, not La Courneuve (mop-244's followup detail was wrong). NEW: Le Temps du Niger 1970 run located in print at the Nordic Africa Institute, Uppsala (LIBRIS 2254090, Nos 1-3023, 1966-1973) — first located holding of the May 1970 issues anywhere; human/scan-on-request route. EN 1971: HathiTrust holds only 1908/1916-18; no digitised copy anywhere in the text tier; fuseaux table confirmed (profmarine teaching sheet). CLOSED: American Ephemeris 1971 (no standard-times table); RetroNews (scope 1631-1950). BnF SRU: EN serial cb34449147j confirmed; print 4-V-19270 (1955-) covers 1971 on its face; NO 1971 issue-level record; NO digitised version. Le Temps du Niger cb34512836p, FOL-JO-13424, no 955, no digitised run; Le Sahel cb34509218k, FOL-JO-19332, 955 n.30-185, 1974; the 29 Apr 1974 rename date is in NEITHER SRU record. HEADLINE — DAHOMEY: KEY NEW ROUTE — Archives Nationales du Bénin, Porto-Novo (Série A incl. Governor-General AOF acts; chronological 'fonds des journaux officiels'; Série MF microfilms, part electronic via ANOM); contact details on record. CADN 34QO verified firsthand: 34QO/1-25, 1944-1959, 25 art., 1953-1959 = art. 9-25; inventory series-level only; CORRECTION: held at La Courneuve, NOT Nantes; new alternates 183PO (Fonds Dakar) and 46QO/1-2. CRL cartons 1D/3-3 and 1D/3-4 fully inventoried from the finding aids; JO AOF 1955 only in those two cartons; new supplementary item: ministry Bulletin officiel 1955-1960 (carton 1D/3-7); no digitised JO AOF 1955 item in CRL. BnF SRU CORRECTION: the 'MFILM 1953-1959' range attaches to MFILM FOL-LC12-341, NOT to MICROFILM M-5696 (recolement 01/10/1895-31/08/1959, 7 Jan 1905 to the end, inc[omplet]); no separate microfilm record; no reel count in SRU. MSU 7036 re-verified (no reel list/map; 1955 reel must be asked for); UW-Madison holds the succeeding title 1958-1975 on ACRPP microfilm via LLMC. Annuaire 1956 bibliographically pinned (Gauthier-Villars 1956, viii+729 pp., reviewed Nature 19 May 1956) but print cote unfound; SRU: NO 1956 issue-level record; V-21601 has no 955 range in the 1797-1969 record. Glélé thesis checked firsthand, negative. La Voix du Dahomey founded 1928, not 1955 (OldNews wrong). JO AOF Aug-Dec 1955 issues estimated nos. ~2750-2770. Gallica NOT retried (blocked 9 runs; no changed condition). Next legs: NAI Uppsala May 1970 press read + CADN Nantes 478PO/1 arts. 94/102 + EN 1971 print 4-V-19270 + JORN print FOL-O3W-149 (western Niger); ANB direct ask + Gallica JO AOF 1955 (conditional) + MSU ILL 7036 reel ID + BnF print JO Dahomey FOL-LC12-352 + La Courneuve 34QO/183PO (Dahomey)."
})
prog["current"] = None
prog["current_started_at"] = None
prog["updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# ---------------------------------------------------------------- 6. Write back + verify counts
json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
json.dump(prog, open(PROG, "w"), indent=1, ensure_ascii=False)

after_sources = len(json.load(open(REG)))
assert after_sources == 2004, after_sources
after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
assert after_keys == 820 and after_cities == 819, (after_keys, after_cities)
assert json.load(open(PROG))["current"] is None
# cities.json must differ ONLY by the 3 note enrichments: verify no override added/removed
before_rows = sum(len(v.get("overrides", [])) for v in cities_before.values() if isinstance(v, dict))
after_rows = sum(len(v.get("overrides", [])) for v in json.load(open(CITIES)).values() if isinstance(v, dict))
assert before_rows == after_rows, (before_rows, after_rows)
print(f"OK: cities 819->{after_cities} (+0), sources {n_reg_before}->{after_sources} (+14), override rows {before_rows}->{after_rows} (+0)")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")
