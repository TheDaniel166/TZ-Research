"""Mop-up-213 encoder (2026-11-09): t9b-m4 remainder (Honduras decree
texts + Peru decree texts + BOZP/OCLC catalogue loose ends).

Coordinator + 3 text-research passes + 5 live-browser legs run by the
parent (Tz'ibalNaah DSpace; Cultura repository migration/index; BNE
MARCXML host; Cultura Tomo XXXI item page; Cultura Tomo XXX item page)
+ parent OAI-PMH harvest + parent full-volume text searches of the
Tomo XXX (1938) and Tomo XXXI (1939) PDFs.

RESULT: 0 rows. 810 cities (+0); sources 1802 -> 1811 (+9 new);
registry note appends x9; city note appends x4 (tegucigalpa-hn,
lima-pe, tangier-ma, tetouan-ma); validate 13/13; 0 merged-chain
breaks (no rows changed).

HEADLINES:
- PERU TOMO XXXI HANDLE RESOLVED + 1939 CLEAN NEGATIVE: the Cultura
  repository MIGRATED (old repositorio.cultura.pe dead; new
  repositorio.cultura.gob.pe, DSpace 9.1, handle prefix 20.500.14427;
  discovery/Solr index completely empty post-migration, but OAI-PMH
  holds all 6,209 records). Parent full OAI harvest (63 batches)
  found ALL 31 'Anuario' records are 'Anuario de la Legislacion
  Peruana' Tomos I-XXXI — there is NO 'Anuario de la Biblioteca
  Nacional' in the repository (work-identity correction). Tomo XXXI
  (1939) handle = 20.500.14427/8351 (item e651e139-b3bf-4387-9f27-
  b7ced6776ea0; bitstream ad60603d-5fc0-49e7-b764-6cb9951246cd;
  856.64 MB OCRed PDF, CC BY 4.0). Parent downloaded it and searched
  the whole 709-page text layer: 'hora oficial' 0 hits (exact and
  80-char proximity), 'verano'/'horario'/'Greenwich'/'meridiano'/
  'relojes' all 0 — the 2026-10-18 unquoted 'hora oficial' match is
  NOT reproduced in the Cultura copy (December 1939 pages now sampled).
- PERU TOMO XXX (1938) CLEAN NEGATIVE (probable-grade): handle
  20.500.14427/8015 (item d61c3b51-59d0-4442-a979-b93f092912e3;
  'TOMO 30.pdf', 533.38 MB). The item page's /server/api/ bitstream
  link is stale (serves the SPA shell; its UUID 404s on /backend/api/)
  — the working UUID came from the REST bundles endpoint (ORIGINAL
  bundle 402ddc94-9a9e-41c7-9736-a4444f8eee25); the DSpace TEXT-bundle
  extraction is truncated at exactly 100,000 chars (ends mid-March
  1938). Full-volume search: 0 'hora oficial'/'verano'/'horario'/
  'Greenwich'/'meridiano'/'relojes'; body OCR is badly garbled (the
  word 'hora' never survives), so the load-bearing evidence is the
  indexes — alphabetical H-section runs Herencia-Hogar-Hospital-
  Hoteles-Huanuco-Huaraz with NO 'Hora' entry, and the numerical
  index has no 'hor' line. 1946 volume (Tomo XXXVIII): CRL 708354
  identified + index mapped (Pass B); 'relojes' page still unlocated;
  HathiTrust t.38 in-text search is the remaining route. The 1940
  volume (Tomo XXXII) is NOT in the Cultura repository.
- BNE MARCXML HOST RECOVERED: no 521 at 13:15-13:31 UTC; CKAN dataset
  + MARC/XML URL captured (resource 78a0af19-301a-4ea4-a483-e2259117e552;
  size unpublished, CKAN records 0). Grep NOT obtained (file too large
  for the browser; parent curl HEAD still 403, CF-RAY
  a57d2e493e9c838d-SEA — curl do-not-retry stands). ISSN set confirmed
  INDEPENDENTLY via datos.bne.es linked-data edition records:
  Protectorado 1888-8100/9943-4342 (1918-1956, reg.
  991059307869708606), Influencia 1888-8097/9943-4334 (1913-1918, reg.
  991059200879708606). OCLC 436642705 not shown on those pages.
- HONDURAS STILL BLOCKED: Tz'ibalNaah DSpace still HTTP 504 at
  13:58 UTC — outage >=6.5h (first seen ~07:30 UTC); homepage, /xmlui
  and item handles all 504. 1987/88 DST browse + 11-issue 1949-55
  check UNRUN. Window narrowed to May-Sept in BOTH 1987 and 1988
  (Wikipedia-mirror lead, lead only). NEW route: UNAH IIJ 'Indice de
  La Gaceta' (1877-2024). FAOLEX: third confirmation of NO PCM-18-2006
  record (native JS UI still untested); PCM-18-2006 now bracketed by
  neighbours PCM-14/15/17. MPT Biblioteca Central enquiry routes
  pinned (c/ Santa Engracia 7, Madrid; tel. 91 273 57 47; no email);
  Hacienda Biblioteca Central is a DIFFERENT library (guard recorded).
BLOCKED: Tz'ibalNaah 504 (>=6.5h); BVPH 429 cooling-off continues
(not retried); Cultura GetRecord broken (idDoesNotExist — ListRecords
works, GetRecord does not); BNE MARCXML curl 403 persists.
"""
import importlib.util
import json
import os

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CITIES = os.path.join(DB, "data", "cities.json")
REG = os.path.join(DB, "sources", "registry.json")
PROG = os.path.join(DB, "research_progress.json")

cities = json.load(open(CITIES, encoding="utf-8"))
reg = json.load(open(REG, encoding="utf-8"))
prog = json.load(open(PROG, encoding="utf-8"))
n_cities_before = len(cities)
n_reg_before = len(reg)

# ================= New registry sources =================
NEW_SOURCES = {
    "src_mop213_iij_indice_gaceta": {
        "id": "src_mop213_iij_indice_gaceta",
        "title": "UNAH Instituto de Investigación Jurídica — Índice de La Gaceta (Honduran legal-norms index, 1877-2024)",
        "url": "https://investigacionjuridica.unah.edu.hn/investigacion/indice-de-la-gaceta-iij/",
        "license": "Index/lead only: documentary index of Honduran legal norms; never data",
        "attribution": "Universidad Nacional Autónoma de Honduras, Instituto de Investigación Jurídica (Facultad de Ciencias Jurídicas)",
        "note": (
            "Mop-up-213 Pass A (2026-11-09): NEW route found by text "
            "search. The 'Índice de La Gaceta' is a documentary index of "
            "Honduran legal norms published in Diario Oficial La Gaceta, "
            "organised by subject area, claiming coverage 1877-2024 "
            "('la base de datos más confiable de la normativa legal del "
            "país desde 1877 hasta 2024'; tomes cover 1877-1895, "
            "1895-1973, 1974-1985, 1985-1995, 1996-2005, updated to "
            "2019-2020). Interactive 'Consultar índice' search — not "
            "operable by text fetch; live-browser leg to search "
            "PCM-18-2006 / 'uso racional de la energía' 2006 and 1987 "
            "'horario de verano' / 'adelanto de hora' instruments."
        ),
    },
    "src_anuario_1946_crl": {
        "id": "src_anuario_1946_crl",
        "title": "Anuario de la Legislación Peruana, Tomo XXXVIII (1946) — CRL scan",
        "url": "https://digitalcollections.crl.edu/record/708354",
        "license": "CRL digital collections (public access, OCR'd per-page PDFs)",
        "attribution": "Center for Research Libraries",
        "note": (
            "Mop-up-213 Pass B (2026-11-09): CRL record 708354 = Anuario "
            "de la Legislación Peruana, Tomo XXXVIII (1946). Verified by "
            "main-text laws: Ley Nº 10233 (files/016, municipal "
            "elections before end of Q1 1946); Ley Nº 10590 (files/370, "
            "8 June 1946); Leys Nº 10610-10611 (files/390, 13/23 June "
            "1946, J. L. Bustamante). Corroborated by Google Books "
            "Volumen 38 (1946), id Y9wqAQAAMAAJ. Title-page OCR "
            "(files/001) is unreadable; identification rests on law "
            "dates/numbers. Numerical index scans ~436-469 (scan 450: "
            "Leys 10482-10488, text pp. 246-248; scan 466 p. XLIV: Res. "
            "Leg. 10616, Leys 10617-10623, text pp. 396-403). "
            "Alphabetical index from scan ~467 (A scan 470 p. XLVIII; D "
            "scan 510; L scan 550; O scan 568 p. CXLVI; P scans 580 p. "
            "CLVIII, 585, 590 p. CLXVIII; R-section estimated scans "
            "~592-600, NOT read this pass). CRL full-text search "
            "(mop-211 browser4) says 'relojes' occurs in this volume; "
            "the exact page/law was NOT located by text routes this "
            "pass (search formulations + 7 sampled index pages negative "
            "for 'relojes'). Live-browser leg: HathiTrust in-text "
            "search on item mdp.35112102882257."
        ),
    },
    "src_hathitrust_anuario_t3031": {
        "id": "src_hathitrust_anuario_t3031",
        "title": "Anuario de la legislación peruana, t. 30/31 (1938/1939) — HathiTrust (Michigan, Limited — search only)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=mdp.35112102882216",
        "license": "HathiTrust (public-domain-era serial; this item is Limited — search only; page images US access only)",
        "attribution": "HathiTrust (University of Michigan)",
        "note": (
            "Mop-up-213 Pass B (2026-11-09): HathiTrust catalog record "
            "008903550, item 'Limited (search only) t. 30/31 1938/1939', "
            "University of Michigan. In-text-search route for the Tomo "
            "XXXI (1939) 'hora oficial' question — the same 'Search in "
            "this text' method that located the 1937 'relojes' hit "
            "(mop-212 browser6, item mdp.35112102882208, t.28/29). "
            "Text-tier fetch of the babel URL returns HTTP 403 "
            "(2026-11-09, not retried); live browser required. NOTE "
            "added by parent encoder: the Cultura-copy full-volume "
            "text searches this run already returned clean negatives "
            "for BOTH 1938 and 1939 (see src_mop35_pe_anuario_tomo31 "
            "and src_mop213_anuario_1938_cultura), so this HathiTrust "
            "route is now a cross-check, not the primary route. Verify "
            "any hit on the CRL copy, record 708363 per-page PDFs (scan "
            "number = printed page number for main text)."
        ),
    },
    "src_hathitrust_anuario_t38": {
        "id": "src_hathitrust_anuario_t38",
        "title": "Anuario de la legislación peruana, t. 38 (1946) — HathiTrust (Michigan, Limited — search only)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=mdp.35112102882257",
        "license": "HathiTrust (public-domain-era serial; this item is Limited — search only; page images US access only)",
        "attribution": "HathiTrust (University of Michigan)",
        "note": (
            "Mop-up-213 Pass B (2026-11-09): HathiTrust catalog record "
            "008903550, item 'Limited (search only) t. 38 1946', "
            "University of Michigan. In-text-search route for the 1946 "
            "Anuario 'relojes' hit (CRL full-text search, mop-211 "
            "browser4, says the word occurs in the 1946 volume). "
            "Text-tier fetch of the babel URL returns HTTP 403 "
            "(2026-11-09, not retried); live browser required (the "
            "equivalent check cleared in the live browser for the "
            "t.28/29 item in mop-212 browser6). Corroborated as the "
            "1946 volume by Google Books edition UOM35112102882257. "
            "Verify any hit on the CRL copy, record 708354 per-page "
            "PDFs (scan number = printed page number for main text)."
        ),
    },
    "src_googlebooks_anuario_1946": {
        "id": "src_googlebooks_anuario_1946",
        "title": "Anuario de la legislación peruana, Volumen 38 (1946) — Google Books (limited preview)",
        "url": "https://books.google.com.uy/books?id=Y9wqAQAAMAAJ&hl=es&source=gbs_navlinks_s",
        "license": "Google Books (limited preview; no full text available at the text tier)",
        "attribution": "Google Books",
        "note": (
            "Mop-up-213 Pass B (2026-11-09): Google Books 'Anuario de "
            "la legislación peruana, Volumen 38', Imprenta de 'La "
            "Revista', 1946 — limited preview ('Vista previa del "
            "libro'). Common-terms list has no 'relojes'. "
            "Editions-listing fetch ('Ver todo') failed HTTP 429 "
            "(rate-limited, 2026-11-09, not retried). Catalog "
            "corroboration only for CRL record 708354 = Tomo XXXVIII "
            "(1946); NOT a reliable text route."
        ),
    },
    "src_cl_ley8522_1946": {
        "id": "src_cl_ley8522_1946",
        "title": "Chile, Ley N.o 8,522, 27 Aug 1946 (hora oficial + horario de verano/invierno) — BCN session record, 15 Apr 1947",
        "url": "https://obtienearchivo.bcn.cl:443/obtienearchivo?id=recursoslegales%2F10221.3%2F64154%2F1%2FC19470415_47.pdf",
        "license": "Biblioteca del Congreso Nacional de Chile (public access to session records); Chilean law (government edict)",
        "attribution": "Biblioteca del Congreso Nacional de Chile",
        "note": (
            "CHILE — NOT Peru. Mop-up-213 Pass B (2026-11-09, incidental "
            "find): Ley N.o 8,522, 27 Aug 1946, established the official "
            "hour for all Chile, fixing summer and winter time per time "
            "zones 20 and 19 respectively ('estableció la hora oficial "
            "para toda la República, fijando el horario de verano y el "
            "de invierno, de acuerdo con los usos horarios números 20 y "
            "19, respectivamente'). Its repeal was debated in the "
            "Cámara de Diputados, Sesión 47.a Extraordinaria, 15 Apr "
            "1947, after the 31 Mar 1947 one-hour retard produced "
            "'inconvenientes de todo orden'; debated again 27 May 1947. "
            "Chile scope; for a future Chile pass."
        ),
    },
    "src_mop213_cultura_oai_harvest": {
        "id": "src_mop213_cultura_oai_harvest",
        "title": "Repositorio Institucional del Ministerio de Cultura (Peru) — OAI-PMH ListRecords harvest, DSpace 9.1 (migrated 2026)",
        "url": "https://repositorio.cultura.gob.pe/backend/oai/request?verb=ListRecords&metadataPrefix=oai_dc",
        "license": "CC BY 4.0 (repository content); OAI metadata freely harvestable",
        "attribution": "Ministerio de Cultura, Peru",
        "note": (
            "Mop-up-213 parent (2026-11-09): the Cultura repository "
            "MIGRATED — old domain https://repositorio.cultura.pe/ is "
            "dead (plain Apache 404); live repository is "
            "https://repositorio.cultura.gob.pe/ (DSpace 9.1, React "
            "front end); backend at /backend; new handle prefix "
            "20.500.14427 (replaces 20.500.12534); OAI Identify gives "
            "earliestDatestamp 2015-12-04. Discovery/Solr index is "
            "completely EMPTY post-migration (site UI, browse-by-title, "
            "discover API and REST communities/collections all return "
            "totalElements 0; home-page Top-10 UUIDs do not exist in "
            "the new backend — stale statistics). OAI-PMH holds all "
            "6,209 records: parent harvested the full feed (63 batches "
            "of 100 via resumptionToken, 2026-11-09; saved as "
            "hidden_files/mop213-oai-records.json). OAI GetRecord is "
            "BROKEN in this installation (idDoesNotExist for a listed "
            "identifier, both identifier forms, oai_dc/dim/mets) — "
            "ListRecords works, GetRecord does not. OAI set filtering "
            "is broken too (ListRecords with set= returns noRecordsMatch "
            "even for sets present in the feed). BNP's own repository "
            "https://repositoriodigital.bnp.gob.pe/ serves only a bare "
            "Apache Tomcat 9.0.75 welcome page."
        ),
    },
    "src_mop213_anuario_1938_cultura": {
        "id": "src_mop213_anuario_1938_cultura",
        "title": "Anuario de la Legislación Peruana, Tomo XXX (1938) — Cultura repository (Ministerio de Cultura, Peru)",
        "url": "https://hdl.handle.net/20.500.14427/8015",
        "license": "CC BY 4.0",
        "attribution": "Ministerio de Cultura, Peru",
        "note": (
            "Mop-up-213 parent (2026-11-09): item page "
            "https://repositorio.cultura.gob.pe/item/d61c3b51-59d0-4442-"
            "a979-b93f092912e3 (Tomo XXX, 1938; Ministerio de Gobierno y "
            "Policía; openAccess). Single file 'TOMO 30.pdf', 533.38 MB, "
            "350 pages. WARNING — the item page's file link is STALE: "
            "its /server/api/ bitstream URL (UUID 9d1a58d0-ea94-466a-"
            "8bc1-6c31e0c06e4b) serves the SPA shell (765 bytes HTML) "
            "and 404s on /backend/api/ — the /server/api/ path is not "
            "routed to the backend on this host. The working bitstream "
            "UUID came from the REST bundles endpoint (ORIGINAL bundle "
            "402ddc94-9a9e-41c7-9736-a4444f8eee25). The DSpace TEXT-bundle "
            "extraction (f6f7eed3-0fc0-4bf7-b7f6-97b73a32c588, 100,865 "
            "bytes) is TRUNCATED at exactly 100,000 chars (ends "
            "mid-March 1938) — do not use as full-volume text. "
            "FULL-VOLUME TEXT SEARCH (parent, 2026-11-09, pdftotext "
            "-layout on the downloaded PDF): 'hora oficial' 0 hits "
            "(exact and 80-char proximity), 'verano'/'horario'/"
            "'Greenwich'/'meridiano'/'relojes' all 0; the 2 'adelanto' "
            "hits are non-time ('adelantos científicos', 'adelantos de "
            "sueldos'). Body-text OCR is badly garbled (the word 'hora' "
            "itself never survives), so the load-bearing evidence is "
            "the indexes: the alphabetical index H-section runs "
            "Herencia-Hogar-Hospital-Hoteles-Huanuco-Huaraz with NO "
            "'Hora' entry, and the numerical index has no 'hor' line "
            "(only 'horno crema'). CLEAN NEGATIVE for 1938, "
            "probable-grade. Text extraction saved as "
            "hidden_files/mop213-tomo31-text/anuario30b.txt."
        ),
    },
    "src_mop213_datos_bne_bozp_editions": {
        "id": "src_mop213_datos_bne_bozp_editions",
        "title": "datos.bne.es — linked-data edition records for the Boletín Oficial de la Zona de Protectorado / Influencia (ISSN confirmation)",
        "url": "https://datos.bne.es/edicion/Mise0000147944.html",
        "license": "CC0 (BNE catalogue data)",
        "attribution": "Biblioteca Nacional de España",
        "note": (
            "Mop-up-213 browser3 (live browser, 2026-11-09 13:15-13:31 "
            "UTC): a datos.bne.es search for 'Boletín Oficial de la "
            "Zona de Protectorado' returned 6 results; the two linked "
            "edition records confirm the ISSN set independently of the "
            "MARCXML dump: (a) Protectorado title, "
            "https://datos.bne.es/edicion/Mise0000147944.html — "
            "'Boletín oficial de la zona de Protectorado Español en "
            "Marruecos', Tetuán ; Madrid, Ministerio de Estado, "
            "1918-1956, ISSN 1888-8100 and 9943-4342, 'Año 6, n. 23 (10 "
            "dic. 1918)-n. 14 (6 abr. 1956)', Semanal, registro 001 "
            "991059307869708606, 'Continuación de: Boletín oficial de "
            "la zona de influencia española en Marruecos'; (b) "
            "Influencia title, https://datos.bne.es/edicion/"
            "Mise0000035926.html — Madrid, [s.n.], 1913-1918, ISSN "
            "1888-8097 and 9943-4334, 'Año 1, n. 1 (10 abr. 1913)-año "
            "6, n. 22 (25 nov. 1918)', Bimensual, registro 001 "
            "991059200879708606. OCLC 436642705 was NOT shown on either "
            "record page, so it is not verified there. These are "
            "linked-data records, NOT the MARC/XML dump records."
        ),
    },
}

for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    assert entry["title"] and entry["url"] and entry["license"], sid
    reg[sid] = entry

# ================= Registry note appends =================
def append_reg(sid, text):
    assert sid in reg, sid
    # Guard against double-appending to a pre-existing entry; new entries
    # added this run already carry "Mop-up-213" in their own note.
    if sid not in NEW_SOURCES:
        assert "Mop-up-213" not in reg[sid].get("note", ""), sid
    reg[sid]["note"] = (reg[sid].get("note", "") + text).strip()

append_reg("src_mop67_tzibalnaah_coverage",
    " [Mop-up-213 (2026-11-09): Tz'ibalNaah host STILL DOWN — "
    "text-pass home-page fetch timed out ~13:16 UTC (outage >5.5h), "
    "and the live-browser leg (2026-11-09 13:15-13:58 UTC) found plain "
    "'504 Gateway Time-out' on every check (homepage 13:17, item "
    "4195 13:19, /xmlui 13:21, homepage 13:34, /xmlui item 4195 13:46, "
    "homepage 13:58) — outage now >=6.5h from ~07:30 UTC, host/gateway-"
    "level, not path-specific. No May/Sept 1987-88 enumeration and no "
    "11-issue 1949-55 check could run. New lead narrowing the 1987/88 "
    "window: es-academic Wikipedia mirror, Honduras section — DST 'en "
    "1987 y 1988 desde mayo a septiembre de aquellos años', UTC-6 to "
    "UTC-5 (lead only, unattested at primary level). NEW route: UNAH "
    "IIJ 'Índice de La Gaceta' (1877-2024), registered as "
    "src_mop213_iij_indice_gaceta.]")

append_reg("src_mop77_1library_pcm18",
    " [Mop-up-213 (2026-11-09): re-confirmed from the same listing, "
    "now with neighbours bracketing it — PCM-14-2006 (6 Apr 2006, "
    "Gaceta No. 30,933 of 5 May 2006), PCM-15-2006 (19 Apr 2006), "
    "PCM-17-2006 (24 Apr 2006, Gaceta No. 31,006 of 20 May 2006) — "
    "strengthening the lead-level identification of PCM-18-2006 (2 May "
    "2006, Gaceta No. 30,994 of 6 May 2006, 'uso racional de la "
    "energía'). The summary still mentions NO clock change; decree "
    "text still unlocated. FAOLEX text/index searches (third "
    "confirmation) hold NO PCM-18-2006 record and no No. 30,994 PDF, "
    "though FAOLEX does host other 2006 Honduran gazette PDFs "
    "(hon69617 No. 30,953 2006-03-15; hon156638 No. 30,917 2006-02-01; "
    "hon91941 No. 30,929 2006-02-15; hon69410 2006-08-26; hon69397 May "
    "2006) — coverage partial, so absence is meaningful but not "
    "conclusive. FAOLEX native (JS) search UI still untested — "
    "live-browser leg.]")

append_reg("src_mop77_tzibalnaah_1988_issue",
    " [Mop-up-213 (2026-11-09): web searches for '19881017' / "
    "'25,657' surfaced no new URL for this issue; re-download retry "
    "still pending host recovery (host still 504 at 13:58 UTC, outage "
    ">=6.5h).]")

append_reg("src_mop77_azcona_erandique",
    " [Mop-up-213 (2026-11-09): Erandique confirmed live — 20,000+ "
    "digitized Honduran newspapers/magazines, searchable by fuente "
    "and fecha, with a new economic/social-history section (Banco "
    "Central reports from 1950). General web search for May/Sept 1987 "
    "La Tribuna / El Tiempo / La Prensa clock-change items returned "
    "nothing; the site needs a live-browser search. La Tribuna founded "
    "9 Dec 1976, Tegucigalpa, so 1987 coverage exists in principle. "
    "NEW parallel route: UNAH IIJ 'Índice de La Gaceta' (1877-2024), "
    "registered as src_mop213_iij_indice_gaceta.]")

append_reg("src_anuario_1939_crl",
    " [Mop-up-213 (2026-11-09): RESOLVED at the Cultura copy — the "
    "Tomo XXXI handle is 20.500.14427/8351 (item e651e139-b3bf-4387-"
    "9f27-b7ced6776ea0; 856.64 MB OCRed PDF, CC BY 4.0; see "
    "src_mop35_pe_anuario_tomo31). Parent downloaded the PDF and "
    "searched the whole 709-page text layer: 'hora oficial' 0 hits "
    "(exact and 80-char proximity), 'verano'/'horario'/'Greenwich'/"
    "'meridiano'/'relojes' all 0 — CLEAN NEGATIVE for 1939, including "
    "the December 1939 pages (~pp. 450-570) previously unsampled. The "
    "2026-10-18 unquoted 'hora oficial' match is NOT reproduced in "
    "the Cultura copy (most likely an unquoted-search artifact). This "
    "CRL copy (708363) remains the cross-check route; CRL numerical "
    "index ~scans 600-620 (scan 605 fetched: Leys 8961-8967). "
    "HathiTrust t.30/31 in-text-search item registered as "
    "src_hathitrust_anuario_t3031 (now a cross-check only).]")

append_reg("src_mop35_pe_anuario_tomo31",
    " [Mop-up-213 (2026-11-09): MIGRATION + HANDLE + FULL-VOLUME "
    "SEARCH. The repository MIGRATED: old https://repositorio.cultura."
    "pe/ is dead (Apache 404); live repository is "
    "https://repositorio.cultura.gob.pe/ (DSpace 9.1, React front end), "
    "backend at /backend, new handle prefix 20.500.14427 (replaces "
    "20.500.12534). Discovery/Solr index is completely EMPTY "
    "post-migration (UI, browse, discover API and REST all return "
    "totalElements 0), but OAI-PMH holds all 6,209 records — parent "
    "harvested the full feed (63 batches; hidden_files/"
    "mop213-oai-records.json). WORK-IDENTITY CORRECTION: all 31 "
    "'Anuario' records in the feed are 'Anuario de la Legislación "
    "Peruana' Tomos I-XXXI; there is NO 'Anuario de la Biblioteca "
    "Nacional' in the repository. Tomo XXXI (1939) handle = "
    "20.500.14427/8351 (item e651e139-b3bf-4387-9f27-b7ced6776ea0; "
    "bitstream ad60603d-5fc0-49e7-b764-6cb9951246cd; 856.64 MB OCRed "
    "PDF). Parent downloaded the PDF and searched the whole 709-page "
    "text layer (pdftotext -layout; extraction saved as "
    "hidden_files/mop213-tomo31-text/anuario31.txt): 'hora oficial' 0 "
    "hits (exact and 80-char proximity), 'verano'/'horario'/'Greenwich'/"
    "'meridiano'/'relojes' all 0; the 86 'hora' hits are all "
    "procedural ('veinticuatro horas', 'a la hora designada'). CLEAN "
    "NEGATIVE for 1939, including the December 1939 pages. "
    "CORRECTION to this entry's note: the 2026-10-18 claim that a "
    "full-text index search found 'hora oficial' MATCHING in Tomo "
    "XXXI is NOT reproduced by a full-volume search of this same PDF "
    "— treat it as an unquoted-search artifact unless the CRL copy "
    "(708363) shows otherwise. The 2026-10-18 'no hits' claims for "
    "Tomos XXIX (1937) and XXX (1938) stand, corroborated for 1938 "
    "by the parent's full-volume search (see "
    "src_mop213_anuario_1938_cultura). OAI GetRecord is broken "
    "(idDoesNotExist); use ListRecords. No Tomo XXXII (1940) exists in "
    "this repository (collection = Tomos I-XXXI).]")

append_reg("src_anuario_1937_crl",
    " [Mop-up-213 Pass B (2026-11-09): the 1946 'relojes' hit is "
    "separate work from the CLOSED 1937 hit (Ley 8513, jewelry tax). "
    "CRL record for the 1946 volume IDENTIFIED: 708354 = Tomo XXXVIII "
    "(1946) — verified by Ley 10233 (files/016), Ley 10590 "
    "(files/370), Leys 10610-10611 (files/390, June 1946, J. L. "
    "Bustamante); corroborated by Google Books Volumen 38 (id "
    "Y9wqAQAAMAAJ); registered as src_anuario_1946_crl. Index mapped: "
    "numerical index scans ~436-469 (scan 450: Leys 10482-10488; scan "
    "466 p. XLIV: Res. Leg. 10616, Leys 10617-10623); alphabetical "
    "index from scan ~467 (A 470; D 510; L 550; O 568; P 580-590; "
    "R-section estimated scans ~592-600, NOT read). Exact 'relojes' "
    "page/law NOT located by text routes (search formulations + 7 "
    "sampled index pages negative). Live-browser leg: HathiTrust "
    "in-text search on item mdp.35112102882257 (registered as "
    "src_hathitrust_anuario_t38).]")

append_reg("src_mpt_bozp_opac",
    " [Mop-up-213 Pass C (text, 2026-11-09): enquiry routes pinned — "
    "Biblioteca Central, Ministerio de Política Territorial y Memoria "
    "Democrática, c/ Santa Engracia, 7, Madrid, tel. 91 273 57 47 "
    "(Red Bibliotecas directory). No library email address surfaced in "
    "text search. No issue-level list exists in the AbsysNet record, so "
    "1924 no. 12 still needs either a phone enquiry or an onsite check "
    "of the bound 1924 volume (R. 1197). CORRECTION: the Ministerio de "
    "Hacienda Biblioteca Central (c/ Alcalá, 9; "
    "biblioteca.central@hacienda.gob.es; new Absys cloud OPAC from "
    "2026-11-03) is a DIFFERENT library and must not be used as MPT "
    "contact; it is not among the pinned OCLC 436642705 holders. "
    "Parent BNE update (live browser, 2026-11-09 13:15-13:31 UTC): the "
    "BNE open-data hosts have RECOVERED (no Cloudflare 521); the "
    "'Prensa y revistas' MARC/XML URL is captured "
    "(resource 78a0af19-301a-4ea4-a483-e2259117e552) but the grep was "
    "NOT obtained (file too large for the browser; parent curl HEAD "
    "still 403, CF-RAY a57d2e493e9c838d-SEA — curl do-not-retry stands). "
    "The ISSN set is instead confirmed via datos.bne.es linked-data "
    "edition records (registered as "
    "src_mop213_datos_bne_bozp_editions): Protectorado 1888-8100/"
    "9943-4342 (1918-1956), Influencia 1888-8097/9943-4334 "
    "(1913-1918).]")

append_reg("bne-catalogo-prensa-revistas-marcxml",
    " [Mop-up-213 browser3 (live browser, 2026-11-09 13:15-13:31 UTC): "
    "hosts RECOVERED — no Cloudflare Error 521, no error page, no Ray "
    "ID on any host checked (datos.bne.es, the CKAN dataset page, "
    "www.bne.es all respond normally; banner 'Fecha de actualización "
    "de datos: 17/06/2026'). Dataset 'Catálogo bibliográfico. Prensa y "
    "revistas' (metadata id 57bf1c96-d3bd-4058-b85a-0d9b4bc6eb59; "
    "created 2023-04-14; last revision 2025-03-13; page shows CCZero, "
    "CKAN API records license_id CC-BY-4.0). MARC/XML resource "
    "78a0af19-301a-4ea4-a483-e2259117e552 (format XML, UTF-8, "
    "created/modified 2025-03-05); exact file URL "
    "https://www.bne.es/media/datosgob/catalogo-bibliografico/seriadas/"
    "seriadas-MARCXML.xml (redirects to .../sites/default/files/redBNE/"
    "datosgob/catalogo-bibliografico/seriadas/seriadas-MARCXML.xml); "
    "file size NOT published (CKAN records 0 bytes, i.e. unrecorded, "
    "not empty). Download/grep NOT obtained: two browser download "
    "attempts returned outcome unknown and the file streamed in the "
    "browser instead; two tabs loading the URL for >10 min never "
    "rendered (renderer_probe_timeout) — the file is too large for the "
    "browser. Parent curl HEAD (2026-11-09 13:31:58 UTC) still returns "
    "HTTP 403 (Cloudflare, CF-RAY a57d2e493e9c838d-SEA) — curl/text-fetch "
    "do-not-retry stands. ISSN set confirmed independently via "
    "datos.bne.es edition records (src_mop213_datos_bne_bozp_editions). "
    "The MARCXML grep remains a cross-check only.]")

# ================= City note appends =================
def append_city(city_id, text):
    c = cities[city_id]
    assert "Mop-up-213" not in c.get("note", ""), city_id
    c["note"] = (c.get("note", "") + text).strip()

append_city("tegucigalpa-hn",
    " [Mop-up-213 (2026-11-09): Tz'ibalNaah DSpace host still down — "
    "HTTP 504 on every live-browser check to 13:58 UTC (outage >=6.5h "
    "from ~07:30 UTC); the May/Sept 1987-88 La Gaceta browse and the "
    "11-issue 1949-55 check could not run. 1987/88 DST window narrowed "
    "to May-September in BOTH years (Wikipedia-mirror lead, lead only). "
    "FAOLEX: third confirmation of NO PCM-18-2006 record (native JS "
    "search UI still untested); PCM-18-2006 now bracketed by neighbours "
    "PCM-14/15/17. NEW route: UNAH IIJ 'Índice de La Gaceta' "
    "(1877-2024), registered as src_mop213_iij_indice_gaceta. Erandique "
    "confirmed live (20,000+ digitized Honduran papers).]")

append_city("lima-pe",
    " [Mop-up-213 (2026-11-09): Peru Anuario volumes 1938 AND 1939 "
    "searched in full and CLEAN (no DST/time-standard law). Tomo XXXI "
    "(1939) handle identified (20.500.14427/8351); the 856 MB Cultura "
    "PDF's whole 709-page text layer has zero 'hora oficial' — the "
    "2026-10-18 unquoted match is not reproduced. Tomo XXX (1938) "
    "handle 20.500.14427/8015; full-volume search clean (probable-grade "
    "— body OCR garbled; indexes carry the verdict: no 'Hora' entry in "
    "the alphabetical index). Work-identity correction: the volumes "
    "are the 'Anuario de la Legislación Peruana', not a Biblioteca "
    "Nacional yearbook. The Cultura repository MIGRATED (new domain "
    "repositorio.cultura.gob.pe, DSpace 9.1, prefix 20.500.14427; "
    "discovery index empty; OAI-PMH holds all 6,209 records). 1946 "
    "volume identified as CRL 708354 = Tomo XXXVIII, index mapped; "
    "'relojes' page still unlocated (HathiTrust t.38 in-text search is "
    "the remaining route). The 1940 volume (Tomo XXXII) is NOT in the "
    "Cultura repository.]")

append_city("tangier-ma",
    " [Mop-up-213 (2026-11-09): BNE open-data hosts RECOVERED "
    "(no 521 at 13:15-13:31 UTC); MARC/XML URL captured but the grep "
    "was not obtained (file too large for the browser; curl still 403). "
    "ISSN set confirmed via datos.bne.es edition records: Protectorado "
    "1888-8100/9943-4342 (1918-1956), Influencia 1888-8097/9943-4334 "
    "(1913-1918). MPT Biblioteca Central enquiry routes pinned (c/ "
    "Santa Engracia 7, Madrid; tel. 91 273 57 47; no email) — 1924 no. "
    "12 still needs a phone enquiry or an onsite check of the bound "
    "1924 volume (R. 1197). AECID (4H-1262) remains the confirmed "
    "physical route.]")

append_city("tetouan-ma",
    " [Mop-up-213 (2026-11-09): BNE hosts recovered; MARC/XML grep not "
    "obtained (too large for the browser; curl 403). ISSN set confirmed "
    "via datos.bne.es: Protectorado 1888-8100/9943-4342, Influencia "
    "1888-8097/9943-4334. MPT enquiry routes pinned (Santa Engracia 7, "
    "Madrid; 91 273 57 47; no email); 1924 no. 12 still needs a phone "
    "enquiry or onsite check (R. 1197). AECID (4H-1262) remains the "
    "confirmed physical route.]")

# ================= Followups updates =================
def append_followup(fid, text):
    it = prog["followups"]["items"][fid]
    it["status"] = "worked-mop-up-213"
    it["detail"] = (it.get("detail", "") + text).strip()

append_followup("t9b-m4-spanish-protectorate",
    " [Mop-up-213, 2026-11-09: MPT Biblioteca Central enquiry routes "
    "PINNED (c/ Santa Engracia 7, Madrid; tel. 91 273 57 47; no email; "
    "R. 1197) — 1924 no. 12 still needs a phone enquiry or an onsite "
    "check. Hacienda Biblioteca Central is a DIFFERENT library (guard: "
    "do not use its contacts for MPT). BNE open-data hosts RECOVERED "
    "(live browser 13:15-13:31 UTC, no 521); MARC/XML URL captured "
    "(resource 78a0af19-301a-4ea4-a483-e2259117e552) but the grep was NOT "
    "obtained (file too large for the browser; curl HEAD still 403, "
    "CF-RAY a57d2e493e9c838d-SEA). ISSN set confirmed via datos.bne.es "
    "linked-data edition records (Protectorado 1888-8100/9943-4342, "
    "1918-1956, reg. 991059307869708606; Influencia 1888-8097/9943-4334, "
    "1913-1918, reg. 991059200879708606). BVPH 429 cooling-off "
    "continues (not retried). 1924 no. 12 still individually "
    "unconfirmed anywhere; AECID (4H-1262) remains the confirmed "
    "physical route.]")

append_followup("m45-hn-2006-decree-text",
    " [Mop-up-213, 2026-11-09: FAOLEX text/index searches — THIRD "
    "confirmation of NO PCM-18-2006 record and no No. 30,994 PDF "
    "(FAOLEX does host other 2006 Honduran gazette PDFs, so coverage "
    "is partial and the absence is meaningful but not conclusive). "
    "Native (JS) FAOLEX search UI still untested — live-browser leg. "
    "PCM-18-2006 now bracketed by neighbours PCM-14/15/17 in the same "
    "listing (PCM-14: 6 Apr 2006, Gaceta No. 30,933 of 5 May 2006; "
    "PCM-17: 24 Apr 2006, Gaceta No. 31,006 of 20 May 2006). NEW route: "
    "UNAH IIJ 'Índice de La Gaceta' (1877-2024), registered as "
    "src_mop213_iij_indice_gaceta — live-browser search for PCM-18-2006 "
    "/ 'uso racional de la energía' 2006. Decree text still missing; "
    "physical leg only (ENAG Hemeroteca / Archivo Nacional / Secretaría "
    "de Gobernación; La Gaceta No. 30,994).]")

append_followup("m45-hn-1987-88-base",
    " [Mop-up-213, 2026-11-09: Tz'ibalNaah DSpace host STILL DOWN — "
    "HTTP 504 on every live-browser check to 13:58 UTC (outage >=6.5h "
    "from ~07:30 UTC); the May/Sept 1987-88 La Gaceta browse could not "
    "run (NOT a tested negative). Window NARROWED to May-September in "
    "BOTH 1987 and 1988 (es-academic Wikipedia-mirror lead: DST 'en "
    "1987 y 1988 desde mayo a septiembre de aquellos años', UTC-6 to "
    "UTC-5 — lead only, unattested at primary level). 1987 press: "
    "general web search negative only; Erandique confirmed live "
    "(20,000+ papers, searchable by fuente/fecha) and the NEW UNAH IIJ "
    "'Índice de La Gaceta' are the live-browser routes now. Retry the "
    "host after a longer interval.]")

append_followup("m45-hn-return-to-minus6",
    " [Mop-up-213, 2026-11-09: the 11 known 1949-55 La Gaceta issues "
    "remain UNREAD — the Tz'ibalNaah host was down all morning (504 to "
    "13:58 UTC, >=6.5h), so no issue could be checked (text tier timed "
    "out ~13:16 UTC; live browser 504 on homepage, /xmlui and item "
    "handles). Items: 1949-01-26/4195, 1950-02-21/5719, 1950-03-13/"
    "3961, 1950-05-05/4794, 1950-05-24/4795, 1950-10-16/4274, "
    "1953-02-20/6623, 1955-01-26/7448, 1955-05-11/1441, 1955-05-27/"
    "4564, 1955-12-19/717. Retry via live browser once the host "
    "recovers. Bracket (1947-11-25, 2006-05-06] stands.]")

append_followup("m16a-1",
    " [Mop-up-213, 2026-11-09: no change to the CLOSED status (ADLP "
    "clean negative, mop-212). Supporting: the Anuario de la "
    "Legislación Peruana volumes for 1938 and 1939 were searched in "
    "full this run and contain NO time law at all (see m16a-2), so no "
    "Ley ordered a clock change in either year. The decrees themselves "
    "(if any) remain findable only in El Peruano (BNP, physical).]")

append_followup("m16a-2",
    " [Mop-up-213, 2026-11-09: Anuario volumes 1938 + 1939 searched "
    "IN FULL via the Cultura repository (migrated: "
    "repositorio.cultura.gob.pe, DSpace 9.1, prefix 20.500.14427; "
    "discovery index empty; OAI-PMH holds all 6,209 records — full "
    "harvest done, hidden_files/mop213-oai-records.json). Tomo XXXI "
    "(1939) handle = 20.500.14427/8351; Tomo XXX (1938) handle = "
    "20.500.14427/8015. Both PDFs downloaded and text-searched: 1939 "
    "CLEAN (709 pp., 'hora oficial' 0, incl. December 1939 pages); "
    "1938 CLEAN probable-grade (350 pp., 0 'hora oficial'; body OCR "
    "garbled, indexes carry the verdict — no 'Hora' entry in the "
    "alphabetical index). WORK-IDENTITY CORRECTION: the volumes are "
    "the 'Anuario de la Legislación Peruana', not a Biblioteca "
    "Nacional yearbook; the repository holds Tomos I-XXXI only, so "
    "Tomo XXXII (1940) is NOT there. The 2026-10-18 unquoted 'hora "
    "oficial' match is NOT reproduced in the Cultura copy of Tomo "
    "XXXI. All six El Peruano windows (Jul-Aug 1908; Dec 1937; Mar/Aug "
    "1938; Mar/Sep 1939; Mar 1940; Dec 1983-Apr 1984) remain "
    "physical-only at BNP Sala de Hemeroteca / Editora Perú CENDOC.]")

append_followup("m16a-4",
    " [Mop-up-213, 2026-11-09: 1946 volume IDENTIFIED — CRL record "
    "708354 = Tomo XXXVIII (1946), verified by Ley 10233 / Ley 10590 / "
    "Leys 10610-10611 (June 1946, J. L. Bustamante); corroborated by "
    "Google Books Volumen 38 (Y9wqAQAAMAAJ); registered as "
    "src_anuario_1946_crl. Index mapped: numerical scans ~436-469; "
    "alphabetical from ~467 (A 470; D 510; L 550; O 568; P 580-590; "
    "R-section estimated scans ~592-600, NOT read). Exact 'relojes' "
    "page/law NOT located by text routes. Next: HathiTrust in-text "
    "search on item mdp.35112102882257 (registered as "
    "src_hathitrust_anuario_t38; text tier 403, live browser only), "
    "verify on CRL 708354 per-page PDFs; fallback read the 1946 "
    "alphabetical-index R-section (CRL scans ~592-600). The 1937 hit "
    "stays CLOSED (Ley 8513, jewelry tax).]")

prog["followups"]["date"] = "2026-11-09"
prog["followups"]["pass"] = "mop-up-213"

# ================= Progress update =================
assert prog.get("current") == "mop-up-213", prog.get("current")
prog["completed"].append({
    "id": "mop-up-213",
    "date": "2026-11-09",
    "summary": (
        "Mop-up-213 (t9b-m4 remainder + Honduras + Peru decree texts) "
        "via coordinator + 3 research passes + 5 live-browser legs + "
        "parent OAI harvest + parent full-volume text searches, all "
        "primary/PD/facts-only. 810 cities (+0), 1811 sources (+9), 0 "
        "new rows, validate 13/13, 0 merged-chain breaks. HEADLINES: "
        "Cultura repository MIGRATED (repositorio.cultura.gob.pe, "
        "DSpace 9.1, prefix 20.500.14427; old domain dead; Solr index "
        "empty; OAI holds 6,209 records — full harvest done); work "
        "identity corrected (all 31 Anuario records are 'Anuario de la "
        "Legislación Peruana', Tomos I-XXXI; no Biblioteca Nacional "
        "yearbook). Tomo XXXI (1939) handle 20.500.14427/8351 + Tomo "
        "XXX (1938) handle 20.500.14427/8015 identified; both PDFs "
        "downloaded and text-searched in full — CLEAN NEGATIVES for "
        "1938 and 1939 (no 'hora oficial'/DST law); the 2026-10-18 "
        "unquoted match is NOT reproduced in the Cultura copy. 1946 "
        "volume identified (CRL 708354 = Tomo XXXVIII, index mapped); "
        "'relojes' page still unlocated. BNE hosts RECOVERED (no 521); "
        "MARC/XML URL captured but grep not obtained (too large for "
        "browser; curl still 403); ISSN set confirmed via datos.bne.es "
        "edition records. Honduras still blocked: Tz'ibalNaah 504 at "
        "13:58 UTC (outage >=6.5h); 1987/88 window narrowed to "
        "May-Sept both years (lead only); NEW UNAH IIJ Indice route; "
        "FAOLEX third confirmation of no PCM-18-2006; MPT phone pinned "
        "(91 273 57 47). CHANGELOG 0.254.0."
    ),
})
prog["current"] = None
prog.pop("current_started_at", None)
prog["updated"] = "2026-11-09"

# ================= Write back =================
assert len(cities) == n_cities_before, (len(cities), n_cities_before)
assert len(reg) == n_reg_before + len(NEW_SOURCES), (len(reg), n_reg_before)
with open(CITIES, "w", encoding="utf-8") as f:
    json.dump(cities, f, indent=1, ensure_ascii=False)
    f.write("\n")
with open(REG, "w", encoding="utf-8") as f:
    json.dump(reg, f, indent=1, ensure_ascii=False)
    f.write("\n")
with open(PROG, "w", encoding="utf-8") as f:
    json.dump(prog, f, indent=1, ensure_ascii=False)
    f.write("\n")

# Regenerate ATTRIBUTIONS.md from the registry (generated file, do not hand-edit).
spec = importlib.util.spec_from_file_location(
    "compile_tzdata", os.path.join(DB, "tools", "compile_tzdata.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
mod.regenerate_attributions(DB)

print("cities:", n_cities_before, "->", len(cities))
print("sources:", n_reg_before, "->", len(reg), "(+", len(NEW_SOURCES), "new)")
print("progress: mop-up-213 completed, lock cleared")
