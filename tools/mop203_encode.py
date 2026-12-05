"""Mop-up-203 encoder (2026-11-08): t9b-m4 remainder, online legs
(continuation of mop-up-202's ranked open list).

Coordinator (parent) + 3 research passes (text) + 4 live-browser legs
(BVPH, LA County Law OPAC, HathiTrust babel 1929 pt.4, BNRM Encore).

RESULT: 0 new rows; 0 certainty changes; 812 keys (810 cities, +0);
sources 1704 -> 1729 (+25); registry note appends x6; city note
appends x2 (ceuta-es 1918-05-06, khartoum-sd 2017-10-31) + new
city-level note on tangier-ma; validate 13/13; 0 merged-chain breaks.

HEADLINE -- BVPH 429, FOURTH CONSECUTIVE RUN: the single permitted
retry (live browser, 2026-11-08 07:16 UTC) returned HTTP 429 again
on numeros_por_mes.do?idPublicacion=1000483&anyo=1918. The 429
window is evidently longer than ~3 hours (previous 429 was 04:16
UTC the same day), or the block is IP/persistent rather than a
short window. Do NOT retry BVPH next run; leave a days-long gap
and/or try from a different network.

HEADLINE -- BNRM HOLDS THE TANGIER BULLETIN (PHYSICAL ONLY):
live-browser leg found the BNRM Encore catalogue
(encore.bnrm.ma) working and searchable: Bulletin officiel de la
zone de Tanger, French edition N°24 (1 Jan 1928)-N°551 (15 May
1956), Spanish edition N°278 (15 Nov 1945)-N°513 (31 Dec 1954),
plus a French special supplement N°27 (Jan 1951)-N°43 (Apr 1955),
all under call no. J-8-708, physical-only ('En magasin', 'Non
depouillee'), no digitised full text. The BnM digital-library
portal hostname (bnm.bnrm.ma:86) does NOT resolve (DNS, not the
:86 port) and Kitab likewise — digitised availability via BnM
remains unverified. KEY GAP: catalogued coverage starts 1928
(French) / 1945 (Spanish) — the 1913-27 window, where the GMT
question is sharpest, is NOT covered by BNRM's holdings as
catalogued. The Bulletin is a physical-only venue (Rabat, on-site)
unless another digitised run surfaces.

HEADLINE -- FO 413 GMT GAP CLOSED + FO_413_94 RESOLVED: the
'GMT' term for vols 50-59 is now searched (21 hits, all OCR
fragments — agreement, suggested, grateful, telegram, Algeciras,
Agadir, Gottingen, organisation... — zero genuine 'GMT'); vols
50-59 are now searched on all seven terms and negative, so the
systematic FO 413 pass is complete. FO_413_94's part number is
RESOLVED and BOTH prior guesses were wrong: the title page reads
'FURTHER CORRESPONDENCE RESPECTING MOROCCO ALGERIA AND TUNISIA —
PART 1 — January to December 1952' (SECRET, 18924). The post-war
Morocco-only series (Parts 1-5, 1947-51) was superseded in 1952 by
a combined series restarting at Part 1 — not mop-201's 'Part 82',
not mop-202's hypothesised 'Part 6'. The volume contains a
Chapter III 'International Zone of Tangier' (1952 items) — outside
the window, but a post-1950 lead.

HEADLINE -- HATHITRUST 1929 PT.4 NEGATIVE: the FO 413 index
volume (record 102205611, Minnesota, 428 scans) opened in full
view in babel; all 8 in-reader searches run. Tangier: 27 hits
(police, port, administration, laws, consular) — none about legal
time. 'Time (Summer Time)' p. 1563 lists the US + Netherlands,
France, Great Britain, Belgium, Spain, Portugal — NO Tangier /
Morocco entry. Greenwich / daylight / clock / heure / GMT: zero.
The babel full-view route is confirmed working in the live browser.

HEADLINE -- SUDAN 352/2017: PILPG CLOSED + WORLDCAT DOWNGRADE:
PILPG's Sudan Key Documents page lists exactly 7 items, none a
gazette; the July 2021 translation (No. 1917) is the ONLY PILPG
Gazette translation in existence — a one-off, not a series. LOC
catalogue record LCCN 2004204786: lccn.loc.gov 403 to text fetch.
WorldCat 1368702619 DOWNGRADED: UC Berkeley's lawcat record 189285
(read in full) describes the same LLMC-Digital serial — 'Latest
issue consulted: No. 1412 (5th January 1987)' — so the '1986-
ejournal' record most plausibly describes that serial (description
based on 1986 issues), NOT a continuing 2017 run; mop-202's 'most
likely 2017 carrier' assessment should be treated as probably
wrong. Two NEW anchors (no arithmetic, no number inferred):
Gazette No. 1690 = December 2002 (FAOLEX reproduction of the
Forests Act gazette annex) and supplement issue 1982 = October
2026 (news-reported, The Sudanist, 1 Nov 2026 — secondary, not
masthead-verified). Gazettes.Africa: homepage opened (159,320
gazettes) but the country list is JS-driven — Sudan's presence
unestablished. Online text research on this item is near-exhausted;
remaining routes are all non-text (LOC ask-a-librarian, PILPG
holdings enquiry — needs Daniel's approval, Gazettes.Africa
live-browser check, MOJ itself).

HEADLINE -- B.E. 78: PHONE RESOLVED, EMAIL VERIFIED, DRAFT READY:
the AHP Cadiz phone discrepancy is resolved in favour of
956 203 351 (Junta page lists 956203351 + 956203357; 956203351 is
Nuria Pilar Lloret's, the contact for the enquiry address; the
Interior directory's 95 626 09 01 appears nowhere on the archive's
own current page — stale). The email
informacion.ahp.ca.ccul@juntadeandalucia.es is now VERIFIED in
plaintext on that page, discharging mop-198's 'verify before
sending' caveat. The draft enquiry is finalised and ready to send
on Daniel's approval — NOTHING SENT. The decree citation was
verified firsthand from BOE-A-1919-2092 (RD 28 Mar 1919, Gaceta
num. 88, 29 Mar 1919; advance 6 Apr 23:00 by 60 min; return 6
Oct). CCPP Fondos MARC: exact download URLs NOT recovered (text
extractor strips hrefs; BNElab page 403s) — licence confirmed CC0;
a live-browser leg must capture the four link targets from the BNE
descarga page. NYPL scan procedure documented (free Scan & Deliver
<=50 pp for cardholders vs $100 premium complete-book scan; single
BOZP-issue fit uncertain — needs Ask NYPL clarification after
Daniel's go-ahead). 1924 BOZP no. 12 STILL UNPINNED: Reyes Ruiz
2024 read in full (1,339-line PDF) — 1924 nos. 7, 9-10, 13 cited,
no no. 12 anywhere; '25 June 1924' is inference only. LA County
Law OPAC STILL unreachable (ERR_CONNECTION_RESET / blank page) —
retry later or contact the library (213.785.2516 /
reference@lalawlibrary.org — a contact, needs approval).

ENCODING:
- Registry: +25 sources (Pass A 9, Pass B 11, Pass C 4, browser
  leg 4 BNRM 1). NOT re-registered: src_bne_ccpp_descarga,
  src_oldnews_bozp (already present); src_reyes_ruiz_2024_ensanche
  (same work as src_reyes_ruiz_2024_bozp_citations — note append
  on the existing entry instead).
- Registry note appends: src_es_bvph_bozp,
  src_archive_org_fo413_morocco, src_hathitrust_fo_index_102205611,
  src_reyes_ruiz_2024_bozp_citations,
  src_pilpg_sudan_gazette_2021_07, src_lccn_sudan_gazette_2004204786.
- City note appends: ceuta-es 1918-05-06; khartoum-sd 2017-10-31;
  new city-level note on tangier-ma (BNRM holdings + FO 413
  pass completion).
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, "data/cities.json")
reg_p = os.path.join(DB, "sources/registry.json")
zones_p = os.path.join(DB, "data/zones.json")

cities = json.load(open(cities_p, encoding="utf-8"))
reg = json.load(open(reg_p, encoding="utf-8"))
zones = json.load(open(zones_p, encoding="utf-8"))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
n_over_before = sum(len(v.get("overrides", [])) for k, v in cities.items()
                    if k != "_note")
assert n_keys_before == 811, n_keys_before
assert n_cities_before == 810, n_cities_before
assert n_reg_before == 1704, n_reg_before
print("pre-run: keys %d cities %d sources %d overrides %d"
      % (n_keys_before, n_cities_before, n_reg_before, n_over_before))

# ================= Registry: 25 new sources =================
NEW_SOURCES = {
    # --- Pass A (Tangier GMT window) ---
    "tna-fo174-series": {
        "id": "tna-fo174-series",
        "title": "TNA FO 174 — Consulate and Legation, Tangier, and Embassy, Rabat, Morocco: General Correspondence, 1785-1973",
        "url": "https://beta.nationalarchives.gov.uk/catalogue/id/C7488/",
        "license": "Crown copyright, Open Government Licence (catalogue description)",
        "attribution": "The National Archives (UK)",
        "note": (
            "Mop-up-203 Pass A (2026-11-08): series-level description"
            " only. FO 174 IS the Tangier series (409 files/volumes)"
            " — with NO correspondence for 1935-1941, a serious gap"
            " covering the Spanish takeover years. Piece pages still"
            " need the live-browser leg (beta catalogue search 403s"
            " to text fetch)."
        ),
    },
    "tna-fo1111-series": {
        "id": "tna-fo1111-series",
        "title": "TNA FO 1111 — Foreign Office: Card Indexes to Correspondence from 1906 to 1920",
        "url": "https://beta.nationalarchives.gov.uk/catalogue/id/C8410/",
        "license": "Crown copyright, Open Government Licence (catalogue description)",
        "attribution": "The National Archives (UK)",
        "note": (
            "Mop-up-203 Pass A (2026-11-08): confirms digital copies"
            " downloadable. FO 1111 is only the card index to FO"
            " correspondence 1906-1920; pieces 112-113 are finding"
            " aids to FO 371 Morocco Code 28, not Tangier"
            " correspondence. Piece pages need the live-browser leg."
        ),
    },
    "tna-fo-correspondence-guide": {
        "id": "tna-fo-correspondence-guide",
        "title": "TNA research guide — Foreign Office and Foreign and Commonwealth Office records from 1782",
        "url": "https://www.nationalarchives.gov.uk/help-with-your-research/research-guides/foreign-commonwealth-correspondence-and-records-from-1782",
        "license": "Crown copyright, Open Government Licence",
        "attribution": "The National Archives (UK)",
        "note": (
            "Mop-up-203 Pass A (2026-11-08): states FO 1111"
            " (1906-1920) and FO 409 (1920-1951) indexes are"
            " online/downloadable; defines FO 409 as the 1920-1951"
            " correspondence index (index books, 4 volumes per year;"
            " pieces 39/1 and 43/1 'Letter M' are index-book pieces)."
        ),
    },
    "cadn-675po-tanger": {
        "id": "cadn-675po-tanger",
        "title": "CADN 675PO — Consulat et légation de France à Tanger (1767-1965), finding aid",
        "url": "http://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/g5ltqwjmns2k",
        "license": "French government publication (finding aid); reuse terms not stated on page — record as research lead, verify before ingesting any text",
        "attribution": "Archives diplomatiques, Ministère de l'Europe et des Affaires étrangères (France)",
        "note": (
            "Mop-up-203 Pass A (2026-11-08): finding-aid lead. Series"
            " D (1886-1961) is pre-WWII dossiers plus 'chronos de la"
            " correspondance du poste (1929-1958)' — chronological"
            " correspondence files, not a subject file on legal time."
            " The fetched ark page exposes no item-level D inventory"
            " link in text; the inventory PDF needs a live-browser"
            " click. Closure claim of mop-199/mop-200 verified, not"
            " re-done."
        ),
    },
    "sgg-bulletin-officiel": {
        "id": "sgg-bulletin-officiel",
        "title": "SGG — Bulletins Officiels (Secrétariat Général du Gouvernement, Maroc)",
        "url": "http://www.sgg.gov.ma/BulletinOfficiel.aspx",
        "license": "Moroccan government official publication; reuse terms not stated on page — record as research lead, verify before ingesting any text",
        "attribution": "Secrétariat Général du Gouvernement, Royaume du Maroc",
        "note": (
            "Mop-up-203 Pass A (2026-11-08): venue lead. Fetched page"
            " shows only the 6 modern editions; no historical archive"
            " or search exposed in text. The o-maroc.com guide asserts"
            " the Moroccan official journals are 'intégralement"
            " numérisés' on sgg.gov.ma with full-text search, three"
            " versions incl. Tanger (FR+ES+AR), with a cover image of"
            " the Tanger edition — unverified by direct fetch. No"
            " digitised run of the zone's own gazette found anywhere"
            " via text search (exact-phrase Spanish search: zero"
            " results). Strongest remaining primary venue; needs a"
            " live-browser leg."
        ),
    },
    "frus-1940-tangier": {
        "id": "frus-1940-tangier",
        "title": "FRUS 1940 vol. III — Telegram 692: decree-law of 23 Nov 1940 establishing the juridical regime of the Zone of Tangier",
        "url": "https://history.state.gov/historicaldocuments/frus1940v03/d729",
        "license": "Public domain (US federal government publication)",
        "attribution": "Office of the Historian, U.S. Department of State",
        "note": (
            "Mop-up-203 Pass A (2026-11-08): establishes that during"
            " the Spanish occupation Tangier legal notices were"
            " published in the Spanish-zone Boletín Oficial (1 Dec"
            " 1940 issue)."
        ),
    },
    "o-maroc-genealogy-guide": {
        "id": "o-maroc-genealogy-guide",
        "title": "o-maroc.com — Retrouver ses ancêtres au Maroc (guide to Moroccan official journals)",
        "url": "https://o-maroc.com/ancetres-genealogie-maroc",
        "license": "UNVERIFIED — third-party guide; research lead ONLY, not a data source",
        "attribution": "o-maroc.com",
        "note": (
            "Mop-up-203 Pass A (2026-11-08): lead only. Asserts the"
            " SGG digitised run (three versions incl. Tanger FR+ES+AR)"
            " and shows a Tanger-edition cover image; do not ingest"
            " its text as data."
        ),
    },
    "archive-gazettes-africa-ma": {
        "id": "archive-gazettes-africa-ma",
        "title": "archive.gazettes.africa — Morocco Bulletin Officiel collection (French zone 1923-1948; bilingual 1958-1962)",
        "url": "https://archive.gazettes.africa/archive/ma/1941/ma-bulletin-officiel-dated-1941-12-12-no-1520.pdf",
        "license": "Public domain (official gazettes, pre-1963 issues)",
        "attribution": "Gazettes.Africa / Laws.Africa",
        "note": (
            "Mop-up-203 Pass A (2026-11-08): holds French-zone BO"
            " 1923-1948 and post-1956 bilingual BO (successor, not"
            " the zone gazette); no pre-1956 Tangier edition found"
            " there."
        ),
    },
    "hampshire-fo-registers-guide": {
        "id": "hampshire-fo-registers-guide",
        "title": "Hampshire (2012) — Foreign Office registers, indexes and dockets: an illustrated guide and explanation",
        "url": "https://www.academia.edu/37458674/Guide_to_British_Foreign_Office_registers_indexes_and_dockets",
        "license": "UNVERIFIED — academic guide on academia.edu; research lead ONLY, not a data source",
        "attribution": "Hampshire (author); academia.edu",
        "note": (
            "Mop-up-203 Pass A (2026-11-08): lead only. Defines FO"
            " 409 as index books (type 1: 1920-1949; types 2/3:"
            " 1950+), 4 volumes per year."
        ),
    },
    # --- Pass B (Sudan 352/2017) ---
    "src_pilpg_sudan_key_documents": {
        "id": "src_pilpg_sudan_key_documents",
        "title": "PILPG — Sudan Key Documents (programme page)",
        "url": "https://www.publicinternationallawandpolicygroup.org/sudan-key-documents",
        "license": "unknown — PILPG website content; facts only, no text ingested",
        "attribution": "Public International Law & Policy Group (PILPG)",
        "note": (
            "Mop-up-203 Pass B (2026-11-08): NEGATIVE evidence —"
            " PILPG's Sudan Key Documents page (opened firsthand)"
            " lists exactly 7 items (2019 Charter, Juba Agreement,"
            " 2022 Transitional Constitution, Framework Agreement,"
            " Draft Final Political Agreement, Revolutionary Charter,"
            " Jeddah Declaration) — none a gazette. Across four"
            " search variants, the July 2021 translation (No. 1917)"
            " is the only PILPG Gazette translation in existence: a"
            " one-off source document, not a series. No gazette"
            " series exists on PILPG's public sites. Only remaining"
            " PILPG route is a direct holdings enquiry, which needs"
            " Daniel's approval."
        ),
    },
    "src_berkeley_lawcat_sudan_gazette_llmc": {
        "id": "src_berkeley_lawcat_sudan_gazette_llmc",
        "title": "UC Berkeley Law Library catalogue — al-Ghazitah al-Sudaniyah = The Sudan gazette (LLMC-Digital)",
        "url": "https://lawcat.berkeley.edu/record/189285?ln=en",
        "license": "unknown — library catalogue metadata; facts only",
        "attribution": "UC Berkeley Law Library",
        "note": (
            "Mop-up-203 Pass B (2026-11-08): LLMC-Digital serial"
            " record read in full. Description based on No. 1388 (15"
            " Mar 1986); 'Latest issue consulted: No. 1412 (5th"
            " January 1987)'. Main run ends 1987. This DOWNGRADEs"
            " mop-202's '1986- ejournal record (WorldCat 1368702619)"
            " most likely 2017 carrier' assessment: the record most"
            " plausibly describes this serial, NOT a continuing 2017"
            " run. No holding-library catalogue exposes 2017"
            " issue-level coverage."
        ),
    },
    "src_faolex_sudan_forests_act_2002": {
        "id": "src_faolex_sudan_forests_act_2002",
        "title": "FAOLEX — Forests and Renewable Natural Resources Act 2002 (Sudan), gazette annex No. 1690",
        "url": "https://faolex.fao.org/docs/pdf/sud48812.pdf",
        "license": "unknown — FAO-hosted reproduction of a Sudan government gazette annex; facts only, short citation quoted",
        "attribution": "Food and Agriculture Organization of the United Nations (FAO)",
        "note": (
            "Mop-up-203 Pass B (2026-11-08): NEW ANCHOR —"
            " 'Legislative annex to the Sudan Gazette No. 1690 dated"
            " December 2002'. A real issue-number/date data point"
            " (not arithmetic); no number is inferred from it."
        ),
    },
    "src_sudanist_gazette_1982_2026": {
        "id": "src_sudanist_gazette_1982_2026",
        "title": "The Sudanist — New Laws Put Journalists in Sudan at Greater Risk (1 Nov 2026)",
        "url": "https://thesudanist.com/new-laws-put-journalists-in-sudan-at-greater-risk/",
        "license": "unknown — news reporting; facts only, short quote",
        "attribution": "The Sudanist",
        "note": (
            "Mop-up-203 Pass B (2026-11-08): news-reported anchor"
            " (SECONDARY, not masthead-verified): 'Published in"
            " Official Gazette supplement issue 1982', Oct 2026"
            " decree. A data point only; no number inferred from it."
        ),
    },
    "src_gazettes_africa_homepage": {
        "id": "src_gazettes_africa_homepage",
        "title": "Gazettes.Africa — homepage (Laws.Africa / AfricanLII)",
        "url": "https://gazettes.africa",
        "license": "unknown — project homepage; facts only",
        "attribution": "Laws.Africa / AfricanLII",
        "note": (
            "Mop-up-203 Pass B (2026-11-08): homepage opened:"
            " 'The largest digital collection of free African"
            " Gazettes. 159,320 gazettes and growing daily.' The"
            " country list is JS-driven and invisible to text fetch;"
            " Sudan's presence among the jurisdictions is"
            " unestablished. Live-browser leg needed (IALS notes"
            " access involves a self-created account)."
        ),
    },
    "src_durham_sudan_archive_gazettes_guide": {
        "id": "src_durham_sudan_archive_gazettes_guide",
        "title": "Durham University — Sudan Archive: Government Gazettes (guide)",
        "url": "https://libguides.durham.ac.uk/asc-sudan-archive/gazettes",
        "license": "unknown — library guide; facts only",
        "attribution": "Durham University Library",
        "note": (
            "Mop-up-203 Pass B (2026-11-08): guide page content"
            " JS-gated; holdings end 1975 per Sudan Studies No. 13"
            " (Jan 1993). Cannot contain the 2017 issue."
        ),
    },
    "src_jurisiti_sudan_legislation_2026": {
        "id": "src_jurisiti_sudan_legislation_2026",
        "title": "Jurisiti Africa — Sudan legislation & official legal sources",
        "url": "https://www.jurisiti.africa/sudan-legislation.html",
        "license": "unknown — legal index; facts only",
        "attribution": "Jurisiti Africa",
        "note": (
            "Mop-up-203 Pass B (2026-11-08): updated 1 Nov 2026."
            " 'Ministry of Justice legal publications and Gazette"
            " collection' links to moj.gov.sd (closed route). The"
            " Oct 2026 Jurisiti Sudan page re-points its 'Gazette"
            " collection' at the same closed MOJ site. No separate"
            " URL, no issue list."
        ),
    },
    "src_lights_2004_sudan_gazette_lc": {
        "id": "src_lights_2004_sudan_gazette_lc",
        "title": "Law Library Lights, Spring 2004 — Brief Guide for Researching Middle Eastern Law (Sudan section)",
        "url": "https://llsdc.memberclicks.net/assets/LLL/47/47-3.pdf",
        "license": "unknown — professional journal (Law Librarians' Society of Washington DC); facts only, short quote",
        "attribution": "Law Librarians' Society of Washington, D.C.",
        "note": (
            "Mop-up-203 Pass B (2026-11-08): Spring 2004, vol. 47"
            " no. 3: 'LC has some issues of the Gazette.' Only"
            " general corroboration of LOC print holdings; no"
            " issue-level detail."
        ),
    },
    "src_crl_fog_database": {
        "id": "src_crl_fog_database",
        "title": "CRL — Foreign Official Gazette Database (FOG)",
        "url": "https://www-apps.crl.edu/fog?keys=&field_fog_title_country_target_id=All&field_fog_holding_institution_target_id=All&order=field_fog_title_region&sort=asc",
        "license": "unknown — CRL database; facts only",
        "attribution": "Center for Research Libraries",
        "note": (
            "Mop-up-203 Pass B (2026-11-08): front page opened; no"
            " 'Sudan' match in the extracted paginated first page —"
            " inconclusive, not a negative. Note the mop-197/198"
            " closure: www-apps.crl.edu previously returned a cert"
            " error and CRL's own page says the union database is"
            " retired to partner catalogues — the front page opening"
            " this run does not reopen FOG as a holdings route."
        ),
    },
    "src_iana_tz_oct2017_sudan": {
        "id": "src_iana_tz_oct2017_sudan",
        "title": "IANA tz mailing list, October 2017 — Sudan time zone change thread",
        "url": "https://lists.iana.org/hyperkitty/list/tz@iana.org/2017/10/?page=2",
        "license": "public-domain — IANA mailing list archive; facts only",
        "attribution": "IANA Time Zone Database mailing list",
        "note": (
            "Mop-up-203 Pass B (2026-11-08): the Oct 2017 thread"
            " shows Eggert explicitly asking for a"
            " government-publication/newspaper citation for the"
            " change and getting none — the gazette citation was"
            " missing from the start."
        ),
    },
    "src_umich_govdocs_gazettes_dead": {
        "id": "src_umich_govdocs_gazettes_dead",
        "title": "University of Michigan Library — Government Information (former Government Gazettes Online directory URL)",
        "url": "http://www.lib.umich.edu/govdocs/gazettes/index.htm",
        "license": "unknown — library page; facts only",
        "attribution": "University of Michigan Library",
        "note": (
            "Mop-up-203 Pass B (2026-11-08): old gazettes-directory"
            " URL now redirects to a generic Government Information"
            " page; directory dead."
        ),
    },
    # --- Pass C (BOZP + B.E. 78) ---
    "src_bnelab_ccpp": {
        "id": "src_bnelab_ccpp",
        "title": "BNElab — Catálogo Colectivo de Publicaciones Periódicas (dataset page)",
        "url": "https://bnelab.bne.es/dato/catalogo-colectivo-de-publicaciones-periodicas/",
        "license": "CC0 (BNE data, per the descarga page licence statement)",
        "attribution": "Biblioteca Nacional de España",
        "note": (
            "Mop-up-203 Pass C (2026-11-08): BNElab dataset page for"
            " the CCPP — search/visualisation tool + depurated XLSX"
            " table. Page itself 403s the text fetcher (not repeated);"
            " content confirmed via the BNElab RSS feed. CCPP MARC"
            " downloads are CC0; exact file URLs not recovered by"
            " text fetch — a live-browser leg must copy them from the"
            " BNE descarga page."
        ),
    },
    "src_ahp_cadiz_junta_page": {
        "id": "src_ahp_cadiz_junta_page",
        "title": "Junta de Andalucía — Archivo Histórico Provincial de Cádiz, 'Ven al Archivo' (contact page)",
        "url": "https://www.juntadeandalucia.es/organismos/culturapatrimoniohistoricoydeporte/areas/cultura/archivos/archivos-consejeria/archivo-historico-provincial-cadiz/ahpca-ven.html",
        "license": "Junta de Andalucía public page; contact details only, not data.",
        "attribution": "Junta de Andalucía",
        "note": (
            "Mop-up-203 Pass C (2026-11-08): the archive's own"
            " current official page confirms the enquiry email"
            " informacion.ahp.ca.ccul@juntadeandalucia.es in"
            " plaintext and lists phone 956 203 351 (resolving the"
            " 956 203 351 vs 95 626 09 01 discrepancy in favour of"
            " 956 203 351; 956203351 is Nuria Pilar Lloret's, the"
            " contact for the enquiry address; the Interior"
            " directory's 95 626 09 01 appears nowhere on the"
            " archive's own current page — stale). This discharges"
            " mop-198's 'verify before sending' caveat; the draft"
            " enquiry is finalised and ready to send on Daniel's"
            " approval — NOTHING SENT."
        ),
    },
    "src_aecid_catalogue_faq": {
        "id": "src_aecid_catalogue_faq",
        "title": "AECID — Preguntas frecuentes (Biblioteca): online catalogue link",
        "url": "https://www.aecid.es/en/preguntas-frecuentes-biblioteca",
        "license": "AECID public page; catalogue-access information only.",
        "attribution": "Agencia Española de Cooperación Internacional para el Desarrollo (AECID)",
        "note": (
            "Mop-up-203 Pass C (2026-11-08): establishes that the"
            " AECID library catalogue is a WorldCat Discovery"
            " instance (aecid.on.worldcat.org) and records on-site /"
            " ILL / reprography terms. Both AECID and MITES catalogues"
            " are JS-driven and expose nothing to text fetch; browser"
            " legs needed for the BOZP title searches."
        ),
    },
    "src_nypl_request_materials": {
        "id": "src_nypl_request_materials",
        "title": "NYPL — How to Request Research Library Materials; Book and Manuscript Scanning",
        "url": "https://qa-www.nypl.org/help/request-research-materials",
        "license": "NYPL public help pages; procedure only, not data.",
        "attribution": "The New York Public Library",
        "note": (
            "Mop-up-203 Pass C (2026-11-08): scan-request procedure"
            " for BOZP v.6 (1918) / v.12 (1924), record b12482785"
            " (offsite, General Research Division; fetched page shows"
            " v.32-44 only — v.6/v.12 rest on mop-200 browser leg 1)."
            " Free Scan & Deliver: cardholders, single"
            " article/chapter, <=50 pages for public-domain works, 48"
            " hrs (off-site) / up to 2 weeks, max 5/week, entire"
            " works rejected, specific citation required. Premium"
            " Book/Manuscript Scanning: complete-book scans only, $100"
            " up to 100 pages + $1/page, 12-15 weeks, 250-capture"
            " cap/3 months, via PDF order form to"
            " permissions@nypl.org. Fit for single BOZP issues is"
            " uncertain (a bound volume may count as the 'work') —"
            " needs an Ask NYPL clarification after Daniel's go-ahead."
            " NO request made."
        ),
    },
    # --- Browser leg 4 (BNRM Encore) ---
    "src_bnrm_encore_tanger_bulletin": {
        "id": "src_bnrm_encore_tanger_bulletin",
        "title": "BNRM Encore catalogue — Bulletin officiel de la zone de Tanger (French + Spanish editions)",
        "url": "https://encore.bnrm.ma/iii/encore/search/C__SBulletin%20officiel%20de%20la%20zone%20de%20Tanger__Orightresult__U?lang=frf&suite=def",
        "license": "BNRM catalogue metadata (bibliographic records); facts only, no gazette text ingested",
        "attribution": "Bibliothèque nationale du Royaume du Maroc",
        "note": (
            "Mop-up-203 browser leg 4 (live browser, 2026-11-08"
            " 07:16-07:17 UTC): BNRM Encore catalogue CONFIRMS"
            " physical holdings of the Tangier Bulletin under call"
            " no. J-8-708: (1) 'Bulletin officiel de la zone de"
            " Tanger' b1374116, dates (6/09/1938)-(588/1957) as"
            " displayed, 'Don / Non dépouillée'; (2) French edition"
            " b1369745, Empire Chérifien, N°24 (1 Jan 1928)-N°551 (15"
            " May 1956); (3) French special supplement b1369779,"
            " J-8-708 (E), N°27 (Jan 1951)-N°43 (Apr 1955); (4)"
            " Spanish edition b1369778, J-8-708 (A), N°278 (15 Nov"
            " 1945)-N°513 (31 Dec 1954). All '[Texte imprimé]', 'En"
            " magasin', 'Non dépouillée' — PHYSICAL ONLY, no"
            " digitised full text. The BnM digital-library portal"
            " (bnm.bnrm.ma:86) does NOT resolve (DNS, not the :86"
            " port) and Kitab likewise — digitised availability via"
            " BnM remains unverified. KEY GAP: catalogued coverage"
            " starts 1928 (French) / 1945 (Spanish) — the 1913-27"
            " window is NOT covered by BNRM's holdings as"
            " catalogued. Physical-only venue (Rabat, on-site)."
        ),
    },
}
for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    assert sid.replace("_", "").replace("-", "").isalnum() and sid == sid.lower(), sid
    reg[sid] = entry

# ================= Registry note appends =================
def _upgrade(sid, marker, text):
    e = reg[sid]
    assert marker not in e.get("note", ""), sid
    e["note"] = e.get("note", "") + text

_upgrade("src_es_bvph_bozp", "Mop-up-203", (
    " Mop-up-203 browser leg 1 (live browser, 2026-11-08 07:16 UTC):"
    " FOURTH consecutive BVPH 429 — HTTP 429 'Too Many Requests' on"
    " the single permitted attempt to"
    " numeros_por_mes.do?idPublicacion=1000483&anyo=1918. No 1918"
    " issue data; the conditional 1924 list was not attempted. The"
    " previous 429 was 04:16 UTC the same day, so the 429 window is"
    " evidently longer than ~3 hours, or the block is IP/persistent"
    " rather than a short window. Do NOT retry BVPH next run; leave"
    " a days-long gap and/or try from a different network."
))

_upgrade("src_archive_org_fo413_morocco", "Mop-up-203", (
    " Mop-up-203 Pass A (2026-11-08): (1) GMT TERM CLOSED — vols"
    " FO_413_50-59 searched for 'GMT' (fresh session, no 429): 21"
    " substring hits, every one an OCR fragment (agreement,"
    " suggested, grateful, telegram x2, congratulated, Algeciras,"
    " Agadir, dignite x2, augment, Gottingen, organisation, a"
    " surname, two unresolvable fragments) — ZERO genuine 'GMT'."
    " Per-volume: 50: 0, 51: 0, 52: 1, 53: 0, 54: 9, 55: 3, 56: 1,"
    " 57: 2, 58: 4, 59: 1. Vols 50-59 are now searched on all seven"
    " terms and negative; the systematic FO 413 pass is COMPLETE."
    " (2) FO_413_94 RESOLVED — title page reads 'FURTHER"
    " CORRESPONDENCE RESPECTING MOROCCO ALGERIA AND TUNISIA — PART"
    " 1 — January to December 1952' (SECRET, 18924). The post-war"
    " Morocco-only series (Parts 1-5, 1947-1951, FO_413_89-93) was"
    " superseded in 1952 by a combined series restarting at Part 1."
    " This CORRECTS mop-202's hypothesis ('Part 6, 1952') and"
    " mop-201's 'Part 82' — BOTH were wrong. The volume contains a"
    " Chapter III 'International Zone of Tangier' (1952 items) —"
    " outside the window, but a post-1950 lead. (3) TNA series"
    " verified: FO 174 is the Tangier series (no correspondence"
    " 1935-1941); FO 1111 is only the 1906-1920 card index; FO 409"
    " is the 1920-1951 index books. Piece/download pages go through"
    " the beta catalogue search (403 to text fetch) — live-browser"
    " leg still needed."
))

_upgrade("src_hathitrust_fo_index_102205611", "Mop-up-203", (
    " Mop-up-203 browser leg 3 (live browser, 2026-11-08 07:15-07:21"
    " UTC): the 1929 pt.4 volume OPENED in full view in babel"
    " (umn.31951d02154609c, 428 scans) — the babel full-view route"
    " is confirmed working in the live browser. All 8 in-reader"
    " searches run: Tangier 27 hits (police, port, administration,"
    " laws, consular — none about legal time); 'Time (Summer Time)'"
    " p. 1563 lists the US + Netherlands, France, Great Britain,"
    " Belgium, Spain, Portugal — NO Tangier/Morocco entry;"
    " Greenwich / daylight / clock / heure / GMT / Tangiers: zero."
    " NEGATIVE for the Tangier GMT window. FO-index search for"
    " other years (pts. 1-3, 1928/1930) remains untested."
))

_upgrade("src_reyes_ruiz_2024_bozp_citations", "Mop-up-203", (
    " Mop-up-203 Pass C (2026-11-08): the publisher PDF was read in"
    " full (1,339 lines; all 14 '1924' matches checked). The"
    " complete BOZP list cites 1924 nos. 7 (10-4), 9-10 (May) and"
    " 13 (July) — NO no. 12 anywhere. 1924 no. 12 STILL UNPINNED;"
    " '25 June 1924' (from the twice-monthly 10th/25th rhythm, no."
    " 13 in July) is inference, not a citation. Quirk noted: Reyes"
    " Ruiz lists 'n.º 13 de 10-7-1927' twice. (The same work is NOT"
    " re-registered as src_reyes_ruiz_2024_ensanche — this entry"
    " already holds it.)"
))

_upgrade("src_pilpg_sudan_gazette_2021_07", "Mop-up-203", (
    " Mop-up-203 Pass B (2026-11-08): PILPG CLOSED as a series —"
    " the Sudan Key Documents page lists exactly 7 items, none a"
    " gazette, and the July 2021 translation is the ONLY PILPG"
    " Gazette translation in existence (a one-off source document,"
    " not a series). Only remaining PILPG route is a direct holdings"
    " enquiry, which needs Daniel's approval."
))

_upgrade("src_lccn_sudan_gazette_2004204786", "Mop-up-203", (
    " Mop-up-203 Pass B (2026-11-08): lccn.loc.gov/2004204786"
    " returned HTTP 403 to text fetch (not repeated). Corroboration"
    " only: the 2004 Law Librarians' Society guide says 'LC has some"
    " issues of the Gazette.' Live-browser leg (catalog.loc.gov)"
    " still open; ask-a-librarian is the follow-on if LOC holds 2017"
    " print."
))

# ================= City note appends =================
# --- ceuta-es: 1918-05-06 row ---
ceuta = cities["ceuta-es"]
row = next(o for o in ceuta["overrides"]
           if o["at_utc"] == "1918-05-06T23:00:00Z")
assert row["certainty"] == "disputed", row["certainty"]
assert "Mop-up-203" not in row["note"]
row["note"] += (
    " Mop-up-203 (2026-11-08): BVPH live-browser leg returned HTTP"
    " 429 on the single permitted attempt (07:16 UTC) — FOURTH"
    " consecutive BVPH 429 (mop-199/200/202/203); no 1918/1924 issue"
    " data. Do NOT retry BVPH next run — leave a days-long gap"
    " and/or try from a different network. B.E. 78: the AHP Cadiz"
    " phone discrepancy is RESOLVED in favour of 956 203 351 and"
    " the enquiry email is VERIFIED in plaintext on the Junta page;"
    " the draft enquiry is finalised and ready to send on Daniel's"
    " approval — NOTHING SENT. The decree citation was verified"
    " firsthand from BOE-A-1919-2092 (RD 28 Mar 1919; advance 6 Apr"
    " 23:00 by 60 min; return 6 Oct). CCPP Fondos MARC: exact"
    " download URLs NOT recovered (text extractor strips hrefs;"
    " BNElab page 403s) — licence confirmed CC0; a live-browser leg"
    " must capture the four link targets from the BNE descarga page."
    " AECID/MITES catalogues are JS-driven (browser legs needed for"
    " the BOZP title searches). 1924 BOZP no. 12 STILL UNPINNED"
    " (Reyes Ruiz read in full — no no. 12 anywhere; '25 June 1924'"
    " is inference only). NYPL scan procedure documented (free Scan"
    " & Deliver <=50 pp vs $100 premium complete-book scan; single"
    " BOZP-issue fit uncertain). LA County Law OPAC STILL unreachable"
    " (ERR_CONNECTION_RESET / blank page) — retry later or contact"
    " the library (a contact, needs approval). Ceuta 1918-19 stays"
    " UNDECIDED. (src_es_bvph_bozp, src_ahp_cadiz_junta_page,"
    " src_aecid_catalogue_faq, src_nypl_request_materials,"
    " src_bnelab_ccpp, src_reyes_ruiz_2024_bozp_citations.)"
)

# --- khartoum-sd: 2017-10-31 row ---
kh = cities["khartoum-sd"]
krow = next(o for o in kh["overrides"]
            if o["at_utc"] == "2017-10-31T21:00:00Z")
assert krow["certainty"] == "certain", krow["certainty"]
assert "Mop-up-203" not in krow["note"]
krow["note"] += (
    " Mop-up-203 (2026-11-08): Gazette issue number STILL"
    " unrecovered. PILPG CLOSED: its Sudan Key Documents page lists"
    " exactly 7 items, none a gazette — the July 2021 translation is"
    " the only PILPG Gazette translation in existence (one-off, not a"
    " series); only a holdings enquiry remains (needs Daniel's"
    " approval). LOC catalogue record LCCN 2004204786: lccn.loc.gov"
    " 403 to text fetch (live-browser leg still open). WorldCat"
    " 1368702619 DOWNGRADED: UC Berkeley lawcat record 189285 shows"
    " the LLMC-Digital serial's latest issue consulted was No. 1412"
    " (5 Jan 1987) — the '1986- ejournal' record most plausibly"
    " describes that serial, NOT a continuing 2017 run; mop-202's"
    " 'most likely 2017 carrier' assessment is probably wrong. Two"
    " NEW anchors (no arithmetic, no number inferred): Gazette No."
    " 1690 = December 2002 (FAOLEX reproduction of the Forests Act"
    " gazette annex) and supplement issue 1982 = October 2026"
    " (news-reported, The Sudanist, 1 Nov 2026 — secondary, not"
    " masthead-verified). Gazettes.Africa: homepage opened (159,320"
    " gazettes) but the country list is JS-driven — Sudan's presence"
    " unestablished (live-browser leg needed). HathiTrust has no"
    " Gazette record; Internet Archive and Google Books negative;"
    " Durham holdings end 1975; U Michigan gazettes directory dead;"
    " the Oct 2017 IANA thread shows Eggert asking for a gazette"
    " citation and getting none. Online text research on this item is"
    " near-exhausted; remaining routes are all non-text (LOC"
    " ask-a-librarian, PILPG holdings enquiry, Gazettes.Africa"
    " live-browser check, MOJ itself). The ~No. 1770 arithmetic"
    " pointer stays do-not-cite. (src_pilpg_sudan_key_documents,"
    " src_berkeley_lawcat_sudan_gazette_llmc,"
    " src_faolex_sudan_forests_act_2002, src_sudanist_gazette_1982_2026,"
    " src_gazettes_africa_homepage, src_iana_tz_oct2017_sudan.)"
)

# --- tangier-ma: new city-level note (BNRM holdings + FO 413 pass) ---
tg = cities["tangier-ma"]
assert tg.get("note") is None, tg.get("note")
tg["note"] = (
    "Mop-up-203 (2026-11-08): BNRM Encore catalogue CONFIRMS"
    " physical holdings of the zone's own gazette, Bulletin officiel"
    " de la zone de Tanger, under call no. J-8-708 — French edition"
    " N°24 (1 Jan 1928)-N°551 (15 May 1956), Spanish edition N°278"
    " (15 Nov 1945)-N°513 (31 Dec 1954), plus a French special"
    " supplement N°27 (Jan 1951)-N°43 (Apr 1955); all 'En magasin',"
    " 'Non dépouillée', PHYSICAL ONLY, no digitised full text. The"
    " BnM digital-library portal hostname (bnm.bnrm.ma:86) does not"
    " resolve (DNS) and Kitab likewise — digitised availability via"
    " BnM unverified. KEY GAP: catalogued coverage starts 1928"
    " (French) / 1945 (Spanish) — the 1913-27 window is NOT covered"
    " by BNRM's holdings as catalogued. FO 413 systematic pass now"
    " COMPLETE: vols 50-93 searched on all seven terms"
    " (Greenwic/daylight/summer/clock/heure d/GMT) — ALL NEGATIVE"
    " for Tangier time evidence; HathiTrust 1929 pt.4 index also"
    " negative (no Tangier/Morocco entry under 'Time (Summer"
    " Time)'). Strongest remaining primary venue: the SGG-digitised"
    " Bulletin Officiel, Tanger edition (needs a live-browser leg;"
    " the SGG page fetched shows only the 6 modern editions)."
    " (src_bnrm_encore_tanger_bulletin,"
    " src_archive_org_fo413_morocco,"
    " src_hathitrust_fo_index_102205611, sgg-bulletin-officiel.)"
)

# ================= Validation =================
for k, v in cities.items():
    if not isinstance(v, dict):
        continue
    ovs2 = v.get("overrides", [])
    ats = [o["at_utc"] for o in ovs2]
    assert len(ats) == len(set(ats)), (k, "duplicate at_utc")
    assert ats == sorted(ats), (k, "overrides not sorted")
    for o in ovs2:
        srcs = o["source"] if isinstance(o["source"], list) else [o["source"]]
        for s in srcs:
            assert s in reg, (k, o["at_utc"], s)
        assert o["certainty"] in ("certain", "probable", "estimated",
                                  "disputed"), o
        assert o["kind"] in ("lmt", "standard", "dst", "double_dst", "war",
                             "decree", "admin"), o


def merged_chain(zone_name, city):
    merged = {}
    for t in zones[zone_name]["transitions"]:
        merged[t["at_utc"]] = dict(t)
    for o in city["overrides"]:
        merged[o["at_utc"]] = dict(o)
    rows_sorted = [merged[k] for k in sorted(merged)]
    prev = None
    for r in rows_sorted:
        if prev is not None:
            assert r["at_utc"] > prev["at_utc"], r
            assert r["offset_before_s"] == prev["offset_after_s"], (
                zone_name, r["at_utc"], r["offset_before_s"],
                prev["offset_after_s"])
        prev = r
    return len(rows_sorted)


chain_ceuta = merged_chain("Africa/Ceuta", cities["ceuta-es"])
chain_kh = merged_chain("Africa/Khartoum", cities["khartoum-sd"])
chain_tg = merged_chain("Africa/Casablanca", cities["tangier-ma"])

with open(cities_p, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=1)
with open(reg_p, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=1)

# Re-verify on disk.
cities2 = json.load(open(cities_p))
reg2 = json.load(open(reg_p))
assert len(cities2) == n_keys_before, (len(cities2), n_keys_before)
assert sum(1 for v in cities2.values() if isinstance(v, dict)) == n_cities_before
n_over = sum(len(v.get("overrides", [])) for k, v in cities2.items()
             if k != "_note")
assert n_over == n_over_before, (n_over, n_over_before)
assert len(reg2) == n_reg_before + 25, (len(reg2), n_reg_before)
for sid in NEW_SOURCES:
    assert sid in reg2, sid
    e = reg2[sid]
    assert e["title"] and e["url"] and e["license"], sid
for sid in ("src_es_bvph_bozp", "src_archive_org_fo413_morocco",
            "src_hathitrust_fo_index_102205611",
            "src_reyes_ruiz_2024_bozp_citations",
            "src_pilpg_sudan_gazette_2021_07",
            "src_lccn_sudan_gazette_2004204786"):
    assert "Mop-up-203" in reg2[sid]["note"], sid
c2 = cities2["ceuta-es"]
r2 = next(o for o in c2["overrides"]
          if o["at_utc"] == "1918-05-06T23:00:00Z")
assert "Mop-up-203" in r2["note"]
k2 = cities2["khartoum-sd"]
kr2 = next(o for o in k2["overrides"]
           if o["at_utc"] == "2017-10-31T21:00:00Z")
assert "Mop-up-203" in kr2["note"]
assert cities2["tangier-ma"].get("note", "").startswith("Mop-up-203")
print("mop-up-203 encode OK: 0 new rows; 0 certainty changes; +25 sources;"
      " 6 registry note appends; 2 city-row note appends (ceuta-es"
      " 1918-05-06, khartoum-sd 2017-10-31) + tangier-ma city note;"
      " cities %d; sources %d; overrides %d; chains Ceuta %d, Khartoum"
      " %d, Tangier %d"
      % (len(cities2), len(reg2), n_over, chain_ceuta, chain_kh, chain_tg))

# Regenerate ATTRIBUTIONS.md (registry changed by +25 sources).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
