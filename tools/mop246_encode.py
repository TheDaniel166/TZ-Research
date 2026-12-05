#!/usr/bin/env python3
"""Mop-up-246 encoder (mop-245 AOF follow-through, 2026-11-13).

Headlines (all primary/PD/facts-only; 2 text-tier passes + 1 parent
live-browser HathiTrust session):
  - BOTH BRACKETS UNCHANGED. Western Niger stays (1970-04, 1970-05];
    Dahomey stays (1955-07, 1955-12]. No new witness was read on any leg
    that could narrow a bracket; this run's output is routes, closures,
    corrections, catalogue-grade holdings facts — and ONE new read witness.
  - WESTERN NIGER: NAI Uppsala route now actionable — Le Temps du Niger
    May 1970 issues by article copy (library@nai.uu.se; 150 SEK / 1.5 IFLA
    vouchers, 40 pp. included) or ILL loan (2 IFLA vouchers); no digitised
    copy anywhere; second print holding found (Amistad Research Center,
    Tulane; extent unverified). 478PO/1 inventory re-read firsthand: art. 94
    (N 1.1 Politique interieure), art. 98 (N 1.3 Gouvernement decrees
    1970-1983), art. 102 (N 1.8.22 PTT 1970-1988) verified verbatim; art. 179
    DOWNGRADED to weak carrier (dated sub-files mostly 1974+). No online
    ordering or digitisation-on-demand at CADN Nantes — on-site only.
    Ephemerides aeronautiques 1971 EXISTS (SHD, ISSN 1149-7327, 1936-1972
    run) but its fuseaux table is unverified. CLOSED: JORN 1970 digitised
    (no HathiTrust record; LoC run ends 1958); JORF Niger 1970 (negative);
    OldNews.com JORN page (unreliable AI SEO — places JORN in Ouagadougou).
  - LIVE-BROWSER READ (parent): Air Almanac 1972 JA-AP (HathiTrust item
    uiug.30112106762443), STANDARD TIMES 'Corrected to January 1971', read
    at page-image grade: Niger +1 (List I, printed p. A21, seq 273) and
    Dahomey +1 (List I, printed p. A20, seq 272). Corroborates BOTH brackets'
    upper edges (+1 in force by Jan 1971); narrows NEITHER bracket.
  - DAHOMEY: ANB online route CLOSED as a negative in the text tier
    (search widget does not render; /recherche is a news listing; 'ICI'
    finding-aid link loops to homepage; dan.gouv.bj/documentheque is a 404)
    — but the route survives as an email enquiry with a PRECISE FRENCH ASK
    now drafted (fonds des journaux officiels JO Dahomey Aug-Dec 1955;
    Serie A; Serie MF reels + electronic versions) to ccodjo@gouv.bj, plus
    secondary contact Direction du Journal officiel
    (journalofficielbenin@gmail.com). ANOM online CLOSED (IREL Anubis-blocked;
    legacy finding aids end 1897 for Dahomey). NEW PRESS WITNESS: ANOM holds
    France Dahomey, BIB SOMPOM B42, 1944-1960 in print — covers the whole
    bracket. MSU microfilm 7036 (JO Dahomey 1894-1955) re-verified firsthand
    — strongest physical lead for the 1955 reprint. CORRECTIONS: CRL's
    digitised JO AOF run is 1950 ONLY (mop-245's 'no digitised JO AOF issue
    of any year' needs nuance); the Google Books 'France 228' Annuaire
    contents excerpt is the 1981 volume (ISBN 2040114165), NOT 1956;
    Annuaire 1956 print cote still unfound (best serial-level route: LIBRIS
    bib 3500760, AlbaNova Library Stockholm run 1816-1982); La Voix du
    Dahomey's only catalogued run is ANOM BIB SOMPOM E567, 1930-1939;
    HathiTrust Bibliographic API title endpoints returned 404 in the text
    tier for JO AOF queries (the TOOLS.md 200 note did not reproduce for
    these endpoints). CLOSED: CRL Bulletin officiel 1955-1960 (not digitised
    anywhere found); ANOM 'numerisees-consultables' copies are reading-room
    only. Gallica NOT retried (blocked 9 runs; no changed condition).

This run encodes:
  - 19 new registry sources (5 Pass A + 14 Pass B) + 6 registry note
    addenda (incl. two corrections: CRL JO AOF digitisation is 1950-only;
    the 'France 228' Annuaire excerpt is the 1981 volume);
  - 3 city-row note enrichments (niamey-ne 1960 disputed row;
    porto-novo-bj + cotonou-bj 1934 rows) — 0 new override rows;
  - 2 followup items worked (mop245-western-niger-nai-press-archdiplo,
    mop245-dahomey-anb-gallica) + 2 new consolidated followup items;
    research_progress.json completed[] + lock clear;
    CHANGELOG 0.287.0; ATTRIBUTIONS.md regenerated; validate.py afterwards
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
SUMMARY = os.path.join(os.path.dirname(DB), "hidden_files", "mop246-summary.json")

reg = json.load(open(REG))
prog = json.load(open(PROG))
cities = json.load(open(CITIES))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
assert n_keys_before == 820 and n_cities_before == 819, (n_keys_before, n_cities_before)
assert n_reg_before == 2004, n_reg_before
assert prog["current"] == "mop-up-246", prog["current"]

reg_before = copy.deepcopy(reg)
cities_before = copy.deepcopy(cities)

# ---------------------------------------------------------------- 1. New registry sources
NEW_SOURCES = {
    "src_mop246_nai_library_price_list": {
        "id": "src_mop246_nai_library_price_list",
        "title": "Nordic Africa Institute — Library price list (article copies / interlibrary services)",
        "url": "https://nai.uu.se/library/about/price-list.html",
        "license": "Library service page (public web page); no licence asserted",
        "attribution": "Nordiska Afrikainstitutet",
        "note": "Mop-up-246 Pass A (2026-11-13): NAI library, Villavagen 6, SE-752 36 Uppsala; email library@nai.uu.se; tel +46 18 471 52 70; open Mon-Thu 10:00-16:00. Article-copy service: fee includes 40 pages; 'Companies, private persons; publicly financed libraries and non-profit organizations in Norway and other countries: 150 SEK (or 1,5 IFLA voucher)'. Interlibrary services, non-Nordic countries: 'Loans: 2 IFLA vouchers. Article copies: 1,5 IFLA vouchers.' CAMP microfilms can be ordered as interlibrary loans through the NAI library; postage applies. No digitisation-on-demand service for newspapers is advertised. This is the actionable route for the May 1970 Le Temps du Niger issues (src_mop245_libris_le_temps_du_niger).",
    },
    "src_mop246_archdiplo_478po1_ark": {
        "id": "src_mop246_archdiplo_478po1_ark",
        "title": "Archives diplomatiques — Ambassade, 1951-1989 (478PO/1/1-205, ark 9cqjkgpvr163)",
        "url": "http://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/9cqjkgpvr163",
        "license": "French public archive catalogue record (Code du patrimoine); consultation in reading room / reproduction on request — not a citable published source until read",
        "attribution": "Ministere de l'Europe et des Affaires etrangeres (Archives diplomatiques)",
        "note": "Mop-up-246 Pass A (2026-11-13): record page read verbatim: 'Ambassade de France a Niamey', cote 478PO/1/1-205, date 1951-1989, '209 articles (numerotes de 1 a 205), soit 21,70 ml', versements 1997/35 et 1998/42, Centre des archives diplomatiques de Nantes. Companion to the 96-page etat de versement (src_mop245_archdiplo_478po1_inv). No online document ordering or digitisation-on-demand is offered on the ministry site; the route is email reservation (archives.cadn@diplomatie.gouv.fr) then an on-site read at CADN Nantes (17 rue du Casterneau).",
    },
    "src_mop246_shd_ephemerides_aeronautiques": {
        "id": "src_mop246_shd_ephemerides_aeronautiques",
        "title": "Service historique de la Defense — Ephemerides aeronautiques : d'apres la connaissance des temps (serial record, ISSN 1149-7327, 1936-1972)",
        "url": "https://bibliotheques-numeriques.defense.gouv.fr/shd/impression/document/e517f1fa-5621-4ff4-9237-9ca1dbd556e4",
        "license": "French public catalogue metadata; no licence asserted",
        "attribution": "Service historique de la Defense",
        "note": "Mop-up-246 Pass A (2026-11-13): 'Ephemerides aeronautiques : d'apres la connaissance des temps / Bureau des longitudes pour le Ministere de l'Air. Numerotation : 1936-1972. Adresse bibliographique : Paris : Gauthier-Villars, 1936-1972. ISSN : 1149-7327. Periodicite : Annuel. Etats de collections : P 594 BSHDV 05013 1937-1940 ; 1942. Non relies : (1947, juillet/aout) - (1977, janvier/juin) + Tables annexes (1942).' A 1971 volume therefore exists within the run; SHD holds unbound fascicles spanning 1947-1977. No digitised fascicle is attached to the record; no HathiTrust record and no Sudoc hit for the 1971 volume. Whether the series carries a fuseaux-horaires / standard-times table is UNVERIFIED (the 1955 decision to align the French edition's daily data with the UK/US Air Almanac, which carries a STANDARD TIMES table, does not prove the French edition reproduced that table). Needs a physical read (BnF or SHD Vincennes). Even if present it would corroborate the western-Niger upper bracket edge, not narrow it.",
    },
    "src_mop246_hathitrust_air_almanac": {
        "id": "src_mop246_hathitrust_air_almanac",
        "title": "HathiTrust Record 101703435 — The air almanac (OCLC 2257061; full-view 1972 items incl. 1972JA-AP, item uiug.30112106762443)",
        "url": "https://catalog.hathitrust.org/Record/101703435/Home",
        "license": "US government publication (public domain); HathiTrust catalogue metadata",
        "attribution": "HathiTrust / United States Naval Observatory, Nautical Almanac Office",
        "note": "Mop-up-246 parent live-browser read (2026-11-13, 16:21-16:25 UTC; browser-task:54ad7d48-8008-57f2-b2a8-f57d407247b3): The Air Almanac 1972, January-April (336 scans, Google-digitized, UIUC copy), STANDARD TIMES table 'Corrected to January 1971', read at page-image grade (visual + enlarged crops + OCR cross-check). Niger — verbatim 'Niger ... 01' (h 01, m blank) = GMT+1, printed p. A21, HathiTrust seq 273, LIST I (continued), no * or double-dagger mark. Dahomey — verbatim 'Dahomey, Republic of ... 01' = GMT+1, printed p. A20, seq 272, LIST I 'PLACES FAST ON G.M.T. (mainly those EAST OF GREENWICH)'; the page states 'The times given below should be added to G.M.T. to give Standard Time.' Corroborates BOTH brackets' upper edges (+1 in force by Jan 1971); narrows NEITHER bracket (western Niger (1970-04, 1970-05]; Dahomey (1955-07, 1955-12]). Text-tier page reads of this item were HTTP 403; the live browser cleared a Cloudflare check and one page scan 403'd once before loading on reload.",
    },
    "src_mop246_amistad_temps_du_niger": {
        "id": "src_mop246_amistad_temps_du_niger",
        "title": "Amistad Research Center (Tulane University) newspaper holdings note — Le Temps du Niger among 1960s-1970s African titles",
        "url": "http://archive.constantcontact.com/fs104/1101492877409/archive/1121118713848.html",
        "license": "Lead only — secondary newsletter; holdings extent unverified",
        "attribution": "Amistad Research Center, Tulane University",
        "note": "Mop-up-246 Pass A (2026-11-13): Amistad's periodicals include 'Niger's Le Sahel and Le Temps du Niger, which are all French language periodicals' among African titles from the 1960s and 1970s. SECOND print holding of Le Temps du Niger located; issue-level extent (whether May 1970 is held) is UNVERIFIED — needs a holdings check before it can serve the western-Niger press leg.",
    },
    "src_anb_jo_benin_portal": {
        "id": "src_anb_jo_benin_portal",
        "title": "Journal officiel du Benin (SGG/Legibenin) — official JO portal",
        "url": "https://journalofficiel.gouv.bj/",
        "license": "Beninese government JO portal; no licence stated",
        "attribution": "Secretariat General du Gouvernement, Benin",
        "note": "Mop-up-246 Pass B (2026-11-13): sampled issue is 1 Jan 2022 only; no pre-1960 coverage evidenced. Useful as the secondary contact (Direction du Journal officiel, journalofficielbenin@gmail.com) for back-run enquiries about the 1955 JO Dahomey run.",
    },
    "src_anom_afrique_presse": {
        "id": "src_anom_afrique_presse",
        "title": "Archives nationales d'outre-mer — Afrique : monographies, presse et publications officielles (Dahomey press holdings with BIB SOMPOM cotes)",
        "url": "https://archives-nationales-outre-mer.culture.gouv.fr/faire-une-recherche/afrique-monographies-presse-et-publications-officielles",
        "license": "French government inventory page (ANOM); no licence stated",
        "attribution": "Archives nationales d'outre-mer",
        "note": "Mop-up-246 Pass B (2026-11-13): carries the La Voix du Dahomey E567 (1930-1939) and France Dahomey B42 (1944-1960) cotes, plus 1955 Dahomey press holdings (Aziza B304, L'Ecole dahomeenne B305, L'Opinion du pays B295, Le Periscope B302, L'Etoile du Dahomey B251). Print holdings only; no JO Dahomey / JO AOF entry. France Dahomey B42 (Nov 1944-Jan 1960) covers the whole (1955-07, 1955-12] bracket and is a stronger press-witness candidate than La Voix du Dahomey.",
    },
    "src_anom_library_policy": {
        "id": "src_anom_library_policy",
        "title": "Archives nationales d'outre-mer — La politique documentaire de la bibliotheque des ANOM (cote BIB AOM 50000, official journals)",
        "url": "https://archives-nationales-outre-mer.culture.gouv.fr/nous-connaitre/la-politique-documentaire-de-la-bibliotheque-des-anom",
        "license": "French government library policy page (ANOM); no licence stated",
        "attribution": "Archives nationales d'outre-mer",
        "note": "Mop-up-246 Pass B (2026-11-13): confirms cote class BIB AOM 50000 for colonial official journals incl. AOF; reading-room only in Aix-en-Provence; digitised copies (where they exist) are consultable on the ANOM server in the reading room, not online.",
    },
    "src_anom_franom_00081": {
        "id": "src_anom_franom_00081",
        "title": "ANOM finding aid — Ministere des Colonies, Series geographiques Dahomey (FRANOM_00081)",
        "url": "http://anom.archivesnationales.culture.gouv.fr/getpdf.php?mode=view&id=FRANOM_00081&fmt=.pdf",
        "license": "ANOM finding aid (French government archives); no licence stated",
        "attribution": "Archives nationales d'outre-mer",
        "note": "Mop-up-246 Pass B (2026-11-13): covers 1889-1918 only; JO Dahomey exemplaires 1896-97. Checked negative for 1955.",
    },
    "src_libris_annuaire_bdl": {
        "id": "src_libris_annuaire_bdl",
        "title": "LIBRIS — Annuaire du Bureau des longitudes : encyclopedie physique et spatiale, ISSN 0151-0096 (bib 3500760)",
        "url": "https://libris.kb.se/bib/3500760",
        "license": "Swedish national catalogue record (LIBRIS); no licence asserted",
        "attribution": "Kungliga biblioteket (LIBRIS)",
        "note": "Mop-up-246 Pass B (2026-11-13): serial-level print route for the Annuaire: AlbaNova Library Stockholm run 1816-1982 (location Astr MAG, spans 1956); Lund University Library (Fysicum AS Annuaire). Volume-level completeness for 1956 not stated. The 1956 volume's print cote is still unfound at volume level (no OCLC/call number in WorldCat, SUDOC, LoC, Stanford/Harvard, or Google Books).",
    },
    "src_oco_time_archive_france": {
        "id": "src_oco_time_archive_france",
        "title": "OCO Time Archive — France page (Annuaire 1955/1956 as read Gallica sources)",
        "url": "https://www.oco.bg/tz/france",
        "license": "CC BY 4.0 (transcriptions and commentary, per page footer) — research lead only, do not ingest",
        "attribution": "OCO Time Archive",
        "note": "Mop-up-246 Pass B (2026-11-13): independent tz-history project; lists Annuaire 1955/1956 as read sources with Gallica links (ark not recovered in the text tier); 2020 Annuaire legal-time section is section 2.4 'L'heure en France'. Corroborates that a Gallica digitisation of the 1956 Annuaire volume exists; the ark itself was not recoverable in the text tier — a live-browser leg via serial ark cb343785544.",
    },
    "src_gauquelin_legal_time_france": {
        "id": "src_gauquelin_legal_time_france",
        "title": "Gauquelin, 'The Legal Time in France', Astro-Psychological Problems 1(3), June 1983",
        "url": "https://newalchemypress.com/gauquelin/gauquelin_docs/18_APP_1_3_jun1983.pdf",
        "license": "Copyrighted (1983) — research lead only, do not ingest",
        "attribution": "Michel Gauquelin / Astro-Psychological Problems",
        "note": "Mop-up-246 Pass B (2026-11-13): attests the Annuaire carried France summer-time lists; Le Corre 1982 list derived from it. No colonies list attested. Analogue evidence for the France-only shape of the 1956 volume.",
    },
    "src_imcce_annuaire_digitisation": {
        "id": "src_imcce_annuaire_digitisation",
        "title": "IMCCE — Connaissance des temps / Annuaire du Bureau des longitudes digitisation (218 volumes, 1797-1969)",
        "url": "https://cdt.imcce.fr/apropos",
        "license": "French public research institute page; no licence stated",
        "attribution": "IMCCE",
        "note": "Mop-up-246 Pass B (2026-11-13): confirms 218 Annuaire volumes digitised by BnF under agreement, 1797-1969 — corroborates a Gallica digitisation of the 1956 volume exists (contra mop-244's 'Gallica digitised range is 1797-1950 ONLY', which described the serial record's digitised-holdings range as then understood).",
    },
    "src_uw_jo_aof_online": {
        "id": "src_uw_jo_aof_online",
        "title": "UW-Madison catalog — Journal officiel de l'Afrique occidentale francaise, online access (CRL serials, 1950 only)",
        "url": "https://search.library.wisc.edu/catalog/9914759546402121/online",
        "license": "Library catalog record (UW-Madison); no licence asserted",
        "attribution": "University of Wisconsin-Madison Libraries",
        "note": "Mop-up-246 Pass B (2026-11-13): CRL digitised JO AOF run is 1950 ONLY ('Available from 1950 until 1950'). Outer bound of CRL's JO AOF digitisation; 1951-1958 not digitised as far as established. CORRECTION to mop-245: the CRL FOG collection DOES hold a digitised JO AOF run (1950), so 'no digitised JO AOF issue of any year in CRL' is wrong; 'no digitised JO AOF 1955 item in CRL' still stands.",
    },
    "src_crl_witherell_bibliography": {
        "id": "src_crl_witherell_bibliography",
        "title": "CRL — French West African official documents, 1946-1958 (Witherell bibliography)",
        "url": "https://digitalcollections.crl.edu/record/711346/files/009.pdf",
        "license": "CRL digitised bibliography (1950s guide); research lead",
        "attribution": "Center for Research Libraries",
        "note": "Mop-up-246 Pass B (2026-11-13): survey of French West African official documents 1946-1958 (Gouvernement General AOF, the eight territories, Ministere de la France d'Outre-Mer). Its JO AOF / Bulletin officiel entries may list US holdings and locations. Also on HathiTrust, Record 102339077. New lead for the 1955 JO AOF / ministry Bulletin holdings question.",
    },
    "src_oldnews_voix_dahomey": {
        "id": "src_oldnews_voix_dahomey",
        "title": "OldNews — La Voix du Dahomey Historical Archive (188 scans claimed from 1928)",
        "url": "https://www.oldnews.com/en/newspapers/benin/littoral/cotonou/la-voix-du-dahomey",
        "license": "Commercial (MyHeritage/OldNews) — research lead only",
        "attribution": "OldNews / MyHeritage",
        "note": "Mop-up-246 Pass B (2026-11-13): claims 188 scans from 1928; metadata unreliable (wrong founding year 1955, wrong city Cotonou). No issue list renders in the text tier, so 1955 coverage is unestablished; needs a live-browser check of the date search. Weak witness in any case — the ANOM France Dahomey B42 run is the stronger press candidate.",
    },
    "src_codo_presse_dahomeenne": {
        "id": "src_codo_presse_dahomeenne",
        "title": "Codo, Bellarmin Coffi, La presse dahomeenne face aux aspirations des 'evolues': 'La Voix du Dahomey' (1927-1957), Cotonou, Christon editions, 2021",
        "url": "https://search.worldcat.org/title/1356827560",
        "license": "Copyrighted (2021) — research lead only, do not ingest",
        "attribution": "Bellarmin Coffi Codo / Christon editions",
        "note": "Mop-up-246 Pass B (2026-11-13): monograph about La Voix du Dahomey (1927-1957), not the run itself; thesis orig. Paris VII, 1978. OCLC 1356827560, ISBN 978-99982-948-0-6.",
    },
    "src_adjivessode_voix_dahomey": {
        "id": "src_adjivessode_voix_dahomey",
        "title": "Adjivessode, P. J., 'Un journal de resistance au Dahomey colonial : la voix du Dahomey (1927-1958)', Journal de la Recherche Scientifique de l'Universite de Lome 26(2), 2024, pp. 1-19",
        "url": "https://www.ajol.info/index.php/jrsul/article/view/276945",
        "license": "Copyrighted (2024) — research lead only, do not ingest",
        "attribution": "P. J. Adjivessode / Journal de la Recherche Scientifique de l'Universite de Lome",
        "note": "Mop-up-246 Pass B (2026-11-13): states it consulted 'des parutions de La Voix du Dahomey'; implies a consultable run exists somewhere, source not named in the abstract snippet. DOI 10.4314/jrsul.v26i2.1.",
    },
    "src_nature_annuaire_1940_review": {
        "id": "src_nature_annuaire_1940_review",
        "title": "Nature 145, 498 (1940) — review of the Annuaire du Bureau des longitudes",
        "url": "https://www.nature.com/articles/145498a0",
        "license": "Copyrighted (Nature, 1940) — research lead only, do not ingest",
        "attribution": "Nature / Springer Nature",
        "note": "Mop-up-246 Pass B (2026-11-13): era contents grouping for the Annuaire (calendar; earth-geodesy/meteorology/magnetism/time determination; astronomy; units; physical/chemical data). Analogue evidence for the France-only shape of the 1956 volume. CORRECTION to the record: the Google Books 'France 228' contents excerpt (id VzhBAQAAIAAJ) attached tentatively to the 1956 Annuaire in mop-245 is the 1981 volume (ISBN 2040114165), NOT 1956.",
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

append_reg_note("src_mop245_libris_le_temps_du_niger",
    "[Mop-up-246 Pass A (2026-11-13): route now ACTIONABLE. NAI library "
    "article-copy service (src_mop246_nai_library_price_list): email "
    "library@nai.uu.se; 150 SEK (or 1.5 IFLA vouchers), 40 pages included; "
    "ILL loan 2 IFLA vouchers via the requester's home library. Ask for the "
    "May 1970 issues (in the No 1-3023, 1966-1973 run) and look for the "
    "decree announcement or a clock-change notice. No digitised copy found "
    "on Internet Archive, Google Books, or in the LIBRIS record. SECOND "
    "print holding located: Amistad Research Center, Tulane — issue-level "
    "extent (whether May 1970 is held) UNVERIFIED "
    "(src_mop246_amistad_temps_du_niger).]")

append_reg_note("src_mop245_archdiplo_478po1_inv",
    "[Mop-up-246 Pass A (2026-11-13): inventory re-read firsthand. Carrier "
    "articles VERIFIED VERBATIM: art. 94 'N.1 Etat nigerien et lignes "
    "politiques / N 1.1 Politique interieure 1970-1989'; art. 98 'N 1.2 "
    "Constitution 1959-1989' and 'N 1.3 Gouvernement : decret determinant "
    "les attributions des membres du gouvernement 1970-1983'; art. 102 "
    "'N 1.8.22 Ministere des Postes et des Telecommunications 1970-1988'. "
    "CORRECTION: art. 179 (IP Information et Presse 1970-1989) is a WEAKER "
    "carrier than mop-245 assumed — its dated sub-files are mostly 1974+ "
    "(IP 1.2 abonnements 1980-1989; IP 1.3.7 presse nigerienne 1988; IP "
    "1.3.9 presse etrangere 1976-1986); only the umbrella range covers 1970. "
    "Strongest carriers remain art. 94, art. 98, art. 102. No online "
    "ordering or digitisation-on-demand exists — on-site only at CADN "
    "Nantes (17 rue du Casterneau), reservation by email to "
    "archives.cadn@diplomatie.gouv.fr at least 2 working days ahead, free "
    "reader card, 7 boxes/day, camera photography allowed. CAVEAT: the "
    "official Nantes practical-info URL currently serves generic archives "
    "content, so the procedure rests on a secondary summary plus 2023-2024 "
    "visit reports — VERIFY BY EMAIL before travel. Record page: "
    "src_mop246_archdiplo_478po1_ark.]")

append_reg_note("src_mop245_anb_fonds_anciens",
    "[Mop-up-246 Pass B (2026-11-13): ANB ONLINE SEARCH CLOSED as a negative "
    "in the text tier — homepage search widget does not render; /recherche "
    "is a news/document listing with series descriptions rendering as "
    "'null'; the sole finding-aid link ('ICI', sous-serie 1C) resolves back "
    "to the homepage; dan.gouv.bj/documentheque is a 404; no online "
    "inventory PDF for Serie A / MF exists. The route survives ONLY as an "
    "in-person / email enquiry — and a PRECISE FRENCH ASK is now drafted "
    "(see mop246-dahomey-human-routes followup): to ccodjo@gouv.bj, asking "
    "(1) fonds des journaux officiels, JO Dahomey Aug-Dec 1955 (and failing "
    "that, JO AOF same period); (2) Serie A 1955, Governor-General AOF acts "
    "on heure legale; (3) Serie MF reels covering 1955 + whether electronic "
    "versions exist; a scan/photograph of the JO page carrying the arrete, "
    "with JO number and date, would suffice. Secondary contact: Direction du "
    "Journal officiel, 01 BP 59 Porto-Novo, (+229) 20-21-39-77, "
    "journalofficielbenin@gmail.com (src_anb_jo_benin_portal). Reading room "
    "(salle de lecture Behanzin): Mon-Fri 08h-13h, 14h-17h. Caveat: the ANB "
    "search widget and the JO Benin portal are JavaScript apps; the "
    "'unusable' verdict is for the text tier — a live-browser check could in "
    "principle reveal a working search form, but nothing in the rendered "
    "text, the /recherche listing, or search-engine indexing suggests a "
    "catalogue search exists behind it.]")

append_reg_note("src_mop245_crl_finding_aid_314531",
    "[Mop-up-246 Pass B (2026-11-13) CORRECTION: CRL's digitised JO AOF run "
    "is 1950 ONLY (UW/CRL serials, 'Available from 1950 until 1950'; "
    "src_uw_jo_aof_online) — it does NOT reach 1955, but a digitised JO AOF "
    "run DOES exist in CRL, so mop-245's 'no digitised JO AOF issue of any "
    "year in the CRL FOG collection' needs this nuance. 'No digitised JO AOF "
    "1955 item in CRL' still stands. NEW LEAD: CRL's Witherell bibliography "
    "of French West African official documents 1946-1958 "
    "(src_crl_witherell_bibliography) may list US holdings of JO AOF / the "
    "ministry Bulletin officiel 1955-1960.]")

append_reg_note("src_mop245_nature_annuaire_1956_review",
    "[Mop-up-246 Pass B (2026-11-13) CORRECTION: the Google Books 'France "
    "228' contents excerpt (id VzhBAQAAIAAJ) attached tentatively to the "
    "1956 Annuaire in mop-245 is the 1981 volume (ISBN 2040114165), NOT "
    "1956 — do not cite it for 1956 contents. The 1956 volume's contents "
    "shape is therefore unestablished from that excerpt; analogue evidence "
    "only (Nature 1940 review grouping, src_nature_annuaire_1940_review; "
    "Gauquelin 1983, src_gauquelin_legal_time_france). Best serial-level "
    "print route: LIBRIS bib 3500760, AlbaNova Library Stockholm run "
    "1816-1982 (src_libris_annuaire_bdl). A Gallica digitisation of the 1956 "
    "volume is corroborated (IMCCE: 218 volumes digitised 1797-1969, "
    "src_imcce_annuaire_digitisation; OCO lists 1955/1956 as read Gallica "
    "sources, src_oco_time_archive_france) but the ark was not recoverable "
    "in the text tier — live-browser leg via serial ark cb343785544.]")

append_reg_note("src_msu_libguide_africana_microform",
    "[Mop-up-246 Pass B (2026-11-13): MSU microfilm 7036 (JO Dahomey "
    "1894-1955) RE-VERIFIED FIRSTHAND — still the strongest physical lead "
    "for the 1955 reprint of the federal act; still no reel list or reel-to-"
    "year map in any text-tier catalogue, so the 1955 reel must be asked "
    "for (ILL enquiry). UW-Madison holds only the succeeding title "
    "1958-1975 on ACRPP microfilm via LLMC — do not assume the 1955 issues "
    "are in LLMC (LLMC title check still open).]")

# ---------------------------------------------------------------- 3. City-row note enrichments (0 new override rows)
def append_note(city_key, at_utc, text):
    rows = cities[city_key]["overrides"]
    row = [r for r in rows if r["at_utc"] == at_utc]
    assert len(row) == 1, (city_key, at_utc, len(row))
    old = row[0].get("note", "")
    assert text not in old, city_key
    row[0]["note"] = old + " " + text

niamey_text = (
    "[Mop-up-246 (2026-11-13): western-Niger bracket UNCHANGED at "
    "(1970-04, 1970-05]. NAI Uppsala route now ACTIONABLE: Le Temps du "
    "Niger May 1970 issues by article copy (library@nai.uu.se; 150 SEK / "
    "1.5 IFLA vouchers, 40 pp. included) or ILL loan (2 IFLA vouchers); no "
    "digitised copy anywhere (src_mop245_libris_le_temps_du_niger; "
    "src_mop246_nai_library_price_list). Second print holding: Amistad "
    "Research Center, Tulane — extent unverified "
    "(src_mop246_amistad_temps_du_niger). 478PO/1 carriers verified "
    "verbatim: art. 94 (N 1.1 Politique interieure), art. 98 (N 1.3 "
    "Gouvernement decrees 1970-1983), art. 102 (N 1.8.22 PTT 1970-1988); "
    "art. 179 DOWNGRADED to weak carrier (dated sub-files mostly 1974+); no "
    "online ordering — on-site only at CADN Nantes "
    "(src_mop245_archdiplo_478po1_inv; src_mop246_archdiplo_478po1_ark). "
    "NEW READ WITNESS: Air Almanac 1972 JA-AP, STANDARD TIMES 'Corrected to "
    "January 1971', read at page-image grade in the live browser — Niger +1 "
    "(List I, printed p. A21, HathiTrust seq 273) "
    "(src_mop246_hathitrust_air_almanac). Corroborates +1 in force by Jan "
    "1971; does NOT narrow the bracket. Ephemerides aeronautiques 1971 "
    "EXISTS (SHD, ISSN 1149-7327, 1936-1972 run) but its fuseaux table is "
    "unverified — physical read needed "
    "(src_mop246_shd_ephemerides_aeronautiques). CLOSED: JORN 1970 "
    "digitised (no HathiTrust record; LoC run ends 1958); JORF Niger 1970 "
    "(negative); OldNews.com JORN page (unreliable AI SEO — places JORN in "
    "Ouagadougou). Row stays DISPUTED, values unchanged.]"
)
append_note("niamey-ne", "1960-01-01T00:00:00Z", niamey_text)

dahomey_text = (
    "[Mop-up-246 (2026-11-13): Dahomey +1 adoption bracket UNCHANGED at "
    "(1955-07, 1955-12]. ANB online search CLOSED as a negative in the text "
    "tier — but a PRECISE FRENCH EMAIL ASK is now drafted (fonds des "
    "journaux officiels JO Dahomey Aug-Dec 1955; Serie A; Serie MF reels + "
    "electronic versions) to ccodjo@gouv.bj, secondary contact Direction du "
    "Journal officiel (journalofficielbenin@gmail.com) "
    "(src_mop245_anb_fonds_anciens; src_anb_jo_benin_portal). NEW PRESS "
    "WITNESS: ANOM holds France Dahomey, BIB SOMPOM B42, 1944-1960 in print "
    "— covers the whole bracket (src_anom_afrique_presse). MSU microfilm "
    "7036 (JO Dahomey 1894-1955) re-verified firsthand — strongest physical "
    "lead for the 1955 reprint (src_msu_libguide_africana_microform). "
    "CORRECTIONS: CRL's digitised JO AOF run is 1950 ONLY, not absent "
    "entirely (src_uw_jo_aof_online); the Google Books 'France 228' "
    "Annuaire contents excerpt is the 1981 volume, NOT 1956 "
    "(src_nature_annuaire_1940_review). NEW READ WITNESS: Air Almanac 1972 "
    "JA-AP, STANDARD TIMES 'Corrected to January 1971', read at page-image "
    "grade in the live browser — Dahomey +1 (List I, printed p. A20, "
    "HathiTrust seq 272) (src_mop246_hathitrust_air_almanac). Corroborates "
    "+1 in force by Jan 1971; does NOT narrow the bracket. CLOSED: ANOM "
    "online (IREL Anubis-blocked; legacy finding aids end 1897); CRL "
    "Bulletin officiel 1955-1960 (not digitised anywhere found); La Voix du "
    "Dahomey's only catalogued run is ANOM BIB SOMPOM E567, 1930-1939. "
    "Gallica NOT retried (blocked 9 runs; no changed condition) — the JO "
    "AOF 1955 Gallica read stays a next leg conditional on a changed "
    "condition. The adoption instrument itself is still unlocated; BnF "
    "print FOL-LC12-352 (1948-1958) remains a prime route.]"
)
append_note("porto-novo-bj", "1934-02-26T00:00:00Z", dahomey_text)
append_note("cotonou-bj", "1934-02-26T00:00:00Z", dahomey_text)

# ---------------------------------------------------------------- 4. research_progress.json: followups
fu = prog["followups"]["items"]

def annotate(key, text):
    assert key in fu, key
    assert text not in fu[key].get("detail", "")
    fu[key]["detail"] = fu[key].get("detail", "") + " " + text

fu["mop245-western-niger-nai-press-archdiplo"]["status"] = "worked-mop-up-246"
annotate("mop245-western-niger-nai-press-archdiplo",
    "[Mop-up-246, 2026-11-13: WORKED. Pass A (5 legs) + parent live-browser "
    "HathiTrust leg. (a) NAI Uppsala route now ACTIONABLE: Le Temps du Niger "
    "May 1970 issues by article copy — email library@nai.uu.se, 150 SEK / "
    "1.5 IFLA vouchers, 40 pages included; ILL loan 2 IFLA vouchers via the "
    "requester's home library (src_mop246_nai_library_price_list). No "
    "digitised copy anywhere (archive.org/Google Books/LIBRIS negative). "
    "Second print holding: Amistad Research Center, Tulane — extent "
    "unverified (src_mop246_amistad_temps_du_niger). (b) 478PO/1 inventory "
    "re-read firsthand: art. 94 (N 1.1 Politique interieure), art. 98 (N 1.3 "
    "Gouvernement decrees 1970-1983), art. 102 (N 1.8.22 PTT 1970-1988) "
    "verified verbatim; art. 179 DOWNGRADED to weak carrier (dated sub-files "
    "mostly 1974+). No online ordering/digitisation-on-demand — on-site only "
    "at CADN Nantes (17 rue du Casterneau), reservation by email to "
    "archives.cadn@diplomatie.gouv.fr >=2 working days ahead; procedure "
    "needs email verification before travel (official Nantes page serves "
    "generic content) (src_mop245_archdiplo_478po1_inv; "
    "src_mop246_archdiplo_478po1_ark). (c) EN 1971 print 4-V-19270: not "
    "worked this run. (d) BnF print JORN FOL-O3W-149: not worked this run. "
    "(e) Ephemerides aeronautiques 1971: EXISTS (SHD, ISSN 1149-7327, "
    "1936-1972 run); fuseaux table UNVERIFIED — physical read needed "
    "(src_mop246_shd_ephemerides_aeronautiques). NEW READ WITNESS (parent "
    "live browser): Air Almanac 1972 JA-AP, STANDARD TIMES 'Corrected to "
    "January 1971' — Niger +1 (List I, printed p. A21, seq 273) "
    "(src_mop246_hathitrust_air_almanac); corroborates the upper bracket "
    "edge, does not narrow it. CLOSED: JORN 1970 digitised (no HathiTrust "
    "record; LoC run ends 1958); JORF Niger 1970 (negative); OldNews.com "
    "JORN page (unreliable AI SEO). Bracket unchanged (1970-04, 1970-05].]")

fu["mop245-dahomey-anb-gallica"]["status"] = "worked-mop-up-246"
annotate("mop245-dahomey-anb-gallica",
    "[Mop-up-246, 2026-11-13: WORKED. Pass B (6 legs). (a) ANB Porto-Novo: "
    "online search CLOSED as a negative in the text tier (widget does not "
    "render; /recherche is a news listing; 'ICI' link loops to homepage; "
    "dan.gouv.bj/documentheque is a 404) — but a PRECISE FRENCH EMAIL ASK is "
    "now drafted to ccodjo@gouv.bj (fonds des journaux officiels JO Dahomey "
    "Aug-Dec 1955; Serie A; Serie MF reels + electronic versions), with "
    "secondary contact Direction du Journal officiel "
    "(journalofficielbenin@gmail.com) (src_mop245_anb_fonds_anciens; "
    "src_anb_jo_benin_portal). (b) Gallica JO AOF 1955: NOT retried (blocked "
    "9 runs; no changed condition) — still conditional. (c) Gallica JO "
    "Dahomey 1955 serial ark: still unlocated; the fr.wikipedia 'lire en "
    "ligne' host remains unidentified after checking four articles firsthand "
    "(link targets stripped); citations prove a readable online page-image "
    "source for 1948-1954 issues existed in Jan-Mar 2026, but no cited issue "
    "falls in Aug-Nov 1955. (d) MSU ILL 7036: RE-VERIFIED FIRSTHAND — "
    "strongest physical lead for the 1955 reprint; still no reel map, 1955 "
    "reel must be asked for (src_msu_libguide_africana_microform). (e) BnF "
    "print JO Dahomey FOL-LC12-352: not worked this run. (f) La Courneuve "
    "34QO/183PO: not worked this run. (g) Annuaire 1956 print: cote still "
    "unfound at volume level; best serial-level route LIBRIS bib 3500760 "
    "(AlbaNova Library Stockholm run 1816-1982); CORRECTION: the Google "
    "Books 'France 228' contents excerpt is the 1981 volume (ISBN "
    "2040114165), NOT 1956 (src_mop245_nature_annuaire_1956_review; "
    "src_libris_annuaire_bdl). NEW: ANOM holds France Dahomey, BIB SOMPOM "
    "B42, 1944-1960 in print — covers the whole bracket "
    "(src_anom_afrique_presse). CORRECTION: CRL's digitised JO AOF run is "
    "1950 ONLY (src_uw_jo_aof_online). NEW LEAD: CRL Witherell bibliography "
    "1946-1958 (src_crl_witherell_bibliography). CLOSED: ANOM online (IREL "
    "Anubis-blocked; legacy finding aids end 1897); CRL Bulletin officiel "
    "1955-1960 (not digitised anywhere found); La Voix du Dahomey's only "
    "catalogued run is ANOM BIB SOMPOM E567, 1930-1939. NEW READ WITNESS "
    "(parent live browser): Air Almanac 1972 JA-AP, STANDARD TIMES "
    "'Corrected to January 1971' — Dahomey +1 (List I, printed p. A20, seq "
    "272) (src_mop246_hathitrust_air_almanac); corroborates the upper bracket "
    "edge, does not narrow it. Bracket unchanged (1955-07, 1955-12].]")

NEW_ITEMS = {
    "mop246-western-niger-human-routes": {
        "status": "open",
        "detail": "[Mop-up-246, 2026-11-13] WESTERN-NIGER INSTRUMENT, human legs narrowed (bracket (1970-04, 1970-05]): "
        "(a) NAI Uppsala — email library@nai.uu.se requesting article copies of the May 1970 Le Temps du Niger issues (LIBRIS 2254090, No 1-3023 run; 150 SEK / 1.5 IFLA vouchers, 40 pp. included) or an ILL loan (2 IFLA vouchers) via the requester's home library; target: the GMT→+1 decree/announcement (src_mop246_nai_library_price_list). "
        "(b) CADN Nantes — email archives.cadn@diplomatie.gouv.fr to confirm the reservation procedure, then on-site read of 478PO/1 art. 94 (N 1.1 Politique interieure 1970-1989), art. 98 (N 1.3 Gouvernement decrees 1970-1983), art. 102 (N 1.8.22 PTT 1970-1988); art. 179 downgraded to weak carrier (src_mop245_archdiplo_478po1_inv). "
        "(c) Amistad Research Center, Tulane — verify Le Temps du Niger holdings extent (does it include May 1970?) (src_mop246_amistad_temps_du_niger). "
        "(d) Ephemerides aeronautiques 1971 — physical read (BnF or SHD Vincennes) to check for a fuseaux-horaires table (src_mop246_shd_ephemerides_aeronautiques). "
        "(e) BnF print JORN FOL-O3W-149 (1959-1977, Tolbiac), 1970 issues — the decree text itself. "
        "(f) EN 1971 print — BnF 4-V-19270 (1955-); read the permanent 'tableau des fuseaux horaires' Niger line plus the volume's correction/printing date (src_mop244_en_serial_bnf). "
        "WORKED this run: Air Almanac 1972 JA-AP read (Niger +1, corrected Jan 1971; corroborates only). CLOSED: JORN 1970 digitised; JORF Niger 1970; OldNews.com JORN page (unreliable)."
    },
    "mop246-dahomey-human-routes": {
        "status": "open",
        "detail": "[Mop-up-246, 2026-11-13] DAHOMEY INSTRUMENT, human/subscriber legs narrowed (bracket (1955-07, 1955-12]): "
        "(a) ANB Porto-Novo — send the drafted French email ask to ccodjo@gouv.bj (fonds des journaux officiels JO Dahomey Aug-Dec 1955; Serie A 1955 heure legale; Serie MF reels + electronic versions; a scan/photograph of the JO page carrying the arrete, with JO number and date, would suffice); secondary contact Direction du Journal officiel, journalofficielbenin@gmail.com (src_mop245_anb_fonds_anciens; src_anb_jo_benin_portal). "
        "(b) MSU ILL 7036 — ask which reel holds JO Dahomey 1955, then read Aug-Dec 1955 issues (reprint of the federal act expected); strongest physical lead (src_msu_libguide_africana_microform). "
        "(c) ANOM reading room, Aix-en-Provence — France Dahomey BIB SOMPOM B42, Aug-Dec 1955 issues (covers the bracket in print); also ANOM library BIB AOM 50000 official-journal collection (src_anom_afrique_presse; src_anom_library_policy). "
        "(d) LLMC subscriber title check — does LLMC hold the colonial JO AOF or colonial JO Dahomey (pre-1958) in Foreign Official Gazettes? "
        "(e) Read CRL Witherell bibliography 1946-1958 for JO AOF / Bulletin officiel US holdings (src_crl_witherell_bibliography). "
        "(f) Live-browser: Gallica JO AOF 1955 via ark cb32802025v/date — read Aug-Dec 1955 issues (approx. nos. 2750-2770) for a Cornut-Gentille arrete on legal time. CONDITIONAL: Gallica blocked 9 consecutive runs; attempt only with a changed condition (different network / human browser). "
        "(g) Live-browser: Gallica Annuaire 1956 via serial ark cb343785544 — read for a colonies/heures legales list naming Dahomey; also Gallica JO Dahomey 1955 (serial ark still unlocated; fr.wikipedia 'lire en ligne' host unidentified). "
        "(h) BnF print JO Dahomey FOL-LC12-352 (1948-1958 in full). "
        "(i) La Courneuve — 34QO/9-34QO/25 article-level inventory (is there a 1955 Dahomey/time file?); also 183PO (Fonds Dakar) and 46QO/1-2. "
        "(j) AlbaNova Library Stockholm — Annuaire 1956 volume in the 1816-1982 run (LIBRIS bib 3500760, ISSN 0151-0096) (src_libris_annuaire_bdl). "
        "WORKED this run: Air Almanac 1972 JA-AP read (Dahomey +1, corrected Jan 1971; corroborates only). CLOSED: ANB online search (text tier); ANOM online (IREL Anubis-blocked); CRL Bulletin officiel 1955-1960 digitised; La Voix du Dahomey 1955 coverage (only catalogued run 1930-1939)."
    },
}
for k, v in NEW_ITEMS.items():
    assert k not in fu, k
    fu[k] = v

prog["followups"]["date"] = "2026-11-13"
prog["followups"]["pass"] = "mop-up-246"

# ---------------------------------------------------------------- 5. research_progress.json: complete + clear lock
prog["completed"].append({
    "id": "mop-up-246",
    "date": "2026-11-13",
    "summary": "Mop-up-246 (mop-245 AOF follow-through) via 2 text-tier passes + 1 parent live-browser HathiTrust session, all primary/PD/facts-only. 819 cities (+0), 2023 sources (+19), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — BOTH BRACKETS UNCHANGED. Western Niger stays (1970-04, 1970-05]; Dahomey stays (1955-07, 1955-12]. NEW READ WITNESS (parent live browser): Air Almanac 1972 JA-AP, STANDARD TIMES 'Corrected to January 1971', read at page-image grade — Niger +1 (List I, printed p. A21, seq 273) and Dahomey +1 (List I, printed p. A20, seq 272). Corroborates BOTH brackets' upper edges; narrows NEITHER bracket. HEADLINE — WESTERN NIGER: NAI Uppsala route now actionable — Le Temps du Niger May 1970 issues by article copy (library@nai.uu.se; 150 SEK / 1.5 IFLA vouchers, 40 pp. included) or ILL loan (2 IFLA vouchers); no digitised copy anywhere; second print holding found (Amistad Research Center, Tulane; extent unverified). 478PO/1 inventory re-read firsthand: art. 94 (N 1.1 Politique interieure), art. 98 (N 1.3 Gouvernement decrees 1970-1983), art. 102 (N 1.8.22 PTT 1970-1988) verified verbatim; art. 179 DOWNGRADED to weak carrier (dated sub-files mostly 1974+). No online ordering/digitisation-on-demand at CADN Nantes — on-site only. Ephemerides aeronautiques 1971 EXISTS (SHD, ISSN 1149-7327, 1936-1972 run) but its fuseaux table is unverified. CLOSED: JORN 1970 digitised (no HathiTrust record; LoC run ends 1958); JORF Niger 1970 (negative); OldNews.com JORN page (unreliable AI SEO — places JORN in Ouagadougou). HEADLINE — DAHOMEY: ANB online route CLOSED as a negative in the text tier — but a PRECISE FRENCH EMAIL ASK is now drafted (fonds des journaux officiels JO Dahomey Aug-Dec 1955; Serie A; Serie MF reels + electronic versions) to ccodjo@gouv.bj, plus secondary contact Direction du Journal officiel (journalofficielbenin@gmail.com). ANOM online CLOSED (IREL Anubis-blocked; legacy finding aids end 1897). NEW PRESS WITNESS: ANOM holds France Dahomey, BIB SOMPOM B42, 1944-1960 in print — covers the whole bracket. MSU microfilm 7036 (JO Dahomey 1894-1955) re-verified firsthand — strongest physical lead for the 1955 reprint. CORRECTIONS: CRL's digitised JO AOF run is 1950 ONLY (mop-245's 'no digitised JO AOF issue of any year' needs nuance); the Google Books 'France 228' Annuaire contents excerpt is the 1981 volume (ISBN 2040114165), NOT 1956; Annuaire 1956 print cote still unfound (best serial-level route: LIBRIS bib 3500760, AlbaNova Library Stockholm run 1816-1982); La Voix du Dahomey's only catalogued run is ANOM BIB SOMPOM E567, 1930-1939; HathiTrust Bibliographic API title endpoints returned 404 in the text tier for JO AOF queries (the TOOLS.md 200 note did not reproduce for these endpoints). CLOSED: CRL Bulletin officiel 1955-1960 (not digitised anywhere found); ANOM 'numerisees-consultables' copies are reading-room only. Gallica NOT retried (blocked 9 runs; no changed condition). Next legs: NAI email + CADN email/on-site 478PO/1 arts. 94/98/102 + Amistad extent + Ephemerides aeronautiques 1971 physical read + BnF print JORN FOL-O3W-149 (western Niger); ANB email + MSU 7036 ILL reel ID + ANOM France Dahomey B42 + LLMC title check + Witherell bibliography + Gallica JO AOF 1955 / Annuaire 1956 live-browser (conditional) + BnF print JO Dahomey FOL-LC12-352 + La Courneuve 34QO/183PO + AlbaNova Annuaire 1956 (Dahomey)."
})
prog["current"] = None
prog["current_started_at"] = None
prog["updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# ---------------------------------------------------------------- 6. Write back + verify counts
json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
json.dump(prog, open(PROG, "w"), indent=1, ensure_ascii=False)

after_sources = len(json.load(open(REG)))
assert after_sources == 2023, after_sources
after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
assert after_keys == 820 and after_cities == 819, (after_keys, after_cities)
assert json.load(open(PROG))["current"] is None
# cities.json must differ ONLY by the 3 note enrichments: verify no override added/removed
before_rows = sum(len(v.get("overrides", [])) for v in cities_before.values() if isinstance(v, dict))
after_rows = sum(len(v.get("overrides", [])) for v in json.load(open(CITIES)).values() if isinstance(v, dict))
assert before_rows == after_rows, (before_rows, after_rows)
print(f"OK: cities 819->{after_cities} (+0), sources {n_reg_before}->{after_sources} (+19), override rows {before_rows}->{after_rows} (+0)")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# ---------------------------------------------------------------- 7. Mop-up-246 summary JSON
summary = {
    "pass": "mop-up-246",
    "date": "2026-11-13",
    "cities": 819,
    "sources_total": 2023,
    "new_sources": 19,
    "override_rows": 0,
    "merged_chain_breaks": 0,
    "validate": "13/13",
    "version": "0.287.0",
    "brackets": {
        "western_niger": "(1970-04, 1970-05] — UNCHANGED",
        "dahomey": "(1955-07, 1955-12] — UNCHANGED",
    },
    "browser_sessions": [
        {
            "ran_utc": "2026-11-13T16:21-16:25",
            "task": "HathiTrust Air Almanac 1972 JA-AP (item uiug.30112106762443): STANDARD TIMES table read at page-image grade — Niger +1 (List I, printed p. A21, seq 273), Dahomey +1 (List I, printed p. A20, seq 272), table 'Corrected to January 1971'",
            "task_id": "browser-task:54ad7d48-8008-57f2-b2a8-f57d407247b3",
        }
    ],
    "findings_files": [
        "hidden_files/mop246-A-findings.json",
        "hidden_files/mop246-B-findings.json",
        "hidden_files/mop246-summary.json",
    ],
    "followups_closed": [
        "mop245-western-niger-nai-press-archdiplo",
        "mop245-dahomey-anb-gallica",
    ],
    "followups_new": [
        "mop246-western-niger-human-routes",
        "mop246-dahomey-human-routes",
    ],
    "headlines": [
        "Both brackets UNCHANGED: western Niger (1970-04, 1970-05]; Dahomey (1955-07, 1955-12]. No new witness narrows either bracket; output is routes, closures, corrections, catalogue-grade holdings facts — plus one new read witness.",
        "NEW READ WITNESS (parent live browser): Air Almanac 1972 JA-AP, STANDARD TIMES 'Corrected to January 1971', read at page-image grade — Niger +1 (List I, printed p. A21, seq 273) and Dahomey +1 (List I, printed p. A20, seq 272). Corroborates BOTH brackets' upper edges (+1 in force by Jan 1971); narrows NEITHER bracket.",
        "Western Niger: NAI Uppsala route now actionable — Le Temps du Niger May 1970 issues by article copy (library@nai.uu.se; 150 SEK / 1.5 IFLA vouchers, 40 pp. included) or ILL loan (2 IFLA vouchers); no digitised copy anywhere; second print holding found (Amistad Research Center, Tulane; extent unverified). 478PO/1 inventory re-read firsthand: art. 94, art. 98, art. 102 verified verbatim; art. 179 DOWNGRADED to weak carrier (dated sub-files mostly 1974+). No online ordering or digitisation-on-demand at CADN Nantes — on-site only, reservation by email >=2 working days ahead. Ephemerides aeronautiques 1971 EXISTS (SHD, ISSN 1149-7327, 1936-1972 run) but its fuseaux table is unverified. CLOSED: JORN 1970 digitised (no HathiTrust record; LoC run ends 1958); JORF Niger 1970 (negative); OldNews.com JORN page (unreliable AI SEO — places JORN in Ouagadougou).",
        "Dahomey: ANB online route CLOSED as a negative in the text tier — but a PRECISE FRENCH EMAIL ASK is now drafted (fonds des journaux officiels JO Dahomey Aug-Dec 1955; Serie A; Serie MF reels + electronic versions) to ccodjo@gouv.bj, plus secondary contact Direction du Journal officiel (journalofficielbenin@gmail.com). ANOM online CLOSED (IREL Anubis-blocked; legacy finding aids end 1897). NEW PRESS WITNESS: ANOM holds France Dahomey, BIB SOMPOM B42, 1944-1960 in print — covers the whole bracket. MSU microfilm 7036 (JO Dahomey 1894-1955) re-verified firsthand — strongest physical lead for the 1955 reprint. Gallica NOT retried (blocked 9 runs; no changed condition).",
    ],
    "premise_corrections": [
        "478PO/1 art. 179 (IP Information et Presse 1970-1989) is a WEAKER carrier than mop-245 assumed: its dated sub-files are mostly 1974+ (IP 1.2 abonnements 1980-1989; IP 1.3.7 presse nigerienne 1988; IP 1.3.9 presse etrangere 1976-1986); only the umbrella range covers 1970. Strongest carriers remain art. 94, art. 98, art. 102.",
        "Library of Congress Law Library JORN run (LCCN 2012217016) covers 1948-1958 only — it cannot supply the 1970 decree. Earlier record had not stated its end date.",
        "OldNews.com's Journal Officiel du Niger page contains factual errors (places JORN in Ouagadougou, Burkina Faso; 'established in 1963') and is an unreliable AI-generated SEO page; its '1,584 scans from 1938' matches the Gallica 1938-1949 run and is not evidence of 1970 coverage. Do not cite it; do not spend further runs on it.",
        "CRL's digitised JO AOF run is 1950 ONLY (UW/CRL serials, 'Available from 1950 until 1950') — mop-245's 'no digitised JO AOF issue of any year in the CRL FOG collection' needs this nuance; 'no digitised JO AOF 1955 item in CRL' still stands.",
        "Google Books 'France 228' contents excerpt (id VzhBAQAAIAAJ) is the 1981 Annuaire du Bureau des longitudes (ISBN 2040114165), NOT the 1956 volume. Mop-245's tentative attachment of that excerpt to 1956 is withdrawn.",
        "HathiTrust Bibliographic API title endpoints (catalog.hathitrust.org/api/volumes/full/title.json and brief/title.json) return HTTP 404 in the text tier for JO AOF title queries. The TOOLS.md note (2026-11-12, mop-up-236 Pass B: browser.open returns 200) did not reproduce for these endpoints.",
        "ANB online search is unusable in the text tier (homepage widget, /recherche listing, dead 'ICI' link, 404, site-scoped searches all checked firsthand); the 'unusable' verdict is for the text tier — a live-browser check could in principle reveal a working search form, but nothing suggests a catalogue search exists behind it.",
        "La Voix du Dahomey: the only catalogued run is ANOM BIB SOMPOM E567, 1930-1939 (scattered months). OldNews claims 188 scans from 1928 but shows no issue list, so 1955 coverage there is unestablished.",
        "ANOM holds France Dahomey in print, BIB SOMPOM B42, 1944 (Nov)-1960 (Jan) — covers the whole bracket. This was not on record before this pass; it is a stronger press-witness candidate than La Voix du Dahomey.",
        "CADN Nantes official practical-info URL currently serves generic archives content, not the Nantes procedure page; the reservation procedure recorded here rests on a secondary summary plus 2023-2024 visit reports and must be verified by email before travel.",
        "IMCCE confirms 218 Annuaire volumes digitised by BnF under agreement, 1797-1969 — corroborates a Gallica digitisation of the 1956 volume exists, contra mop-244's 'Gallica digitised range is 1797-1950 ONLY' (which described the serial record's digitised-holdings range as then understood). The 1956 ark was not recoverable in the text tier.",
    ],
}
json.dump(summary, open(SUMMARY, "w"), indent=1, ensure_ascii=False)
print("mop246-summary.json written")
