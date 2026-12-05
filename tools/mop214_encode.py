"""Mop-up-214 encoder (2026-11-09): t9b-m4 remainder (BOZP 1924 no. 12
holdings; Honduras decree texts m45-hn-1987-88-base / m45-hn-return-to-minus6 /
m45-hn-2006-decree-text; Peru decree texts m16a-1 / m16a-2 / m16a-4).

Coordinator + 3 text-research passes + 4 live-browser legs run by the
parent (Sudan moj.gov.sd; Tz'ibalNaah recovery + Honduras browse; ENAG
Gaceta Digital; BIBLESPAGE BOZP/MPT/AECID), all primary/PD/facts-only.

RESULT: 0 rows. 810 cities (+0); sources 1811 -> 1815 (+4 new);
registry note appends x11; city note appends x4 (tegucigalpa-hn,
lima-pe, tangier-ma, tetouan-ma); validate 13/13; 0 merged-chain
breaks (no rows changed).

HEADLINES:
- BOZP 1924 no. 12: NOT individually listed anywhere. BIBLESPAGE
  (WorldCat Discovery, ISSN 1888-8100, OCLC 436642705) + MPT OPAC +
  AECID catalogue read live: MPT Biblioteca Central (R. 1197) holds
  1918-1945 with NO enumeration (bibliographic run 1918-1956 vs
  holdings ending 1945 — discrepancy recorded); AECID Biblioteca
  Islamica (Revistas 4H-1262, separate record OCLC 1026611563, ISSN
  9943-4342) shows Fondos 1923-1924 COMPLETE (unparenthesised) and
  1924 does NOT appear in the Faltan missing-issues list — so 1924 is
  shown held in full, but issue no. 12 is never individually named.
  AECID is now the STRONGEST physical route; MPT second. Next step is
  an on-site check or enquiry (approval needed). MPT email surfaced:
  bibliodoc.sgt@correo.gob.es + second phone 91 273 45 19 (recorded
  only, no enquiry sent). BNE SPARQL closed DEFINITIVELY (403 AND
  BNE's own docs: the RDF corpus excludes serials).
- HONDURAS: Tz'ibalNaah RECOVERED (loaded normally 16:16 UTC after the
  07:30-13:58 UTC 504 outage). 1987/88 DST episodes remain unattested
  because the repository holds NO issues in the May-Sep window at all
  (1987: only No. 25406, 1987-12-18; 1988: only No. 25657,
  1988-10-17) — holdings gap, not a refutation. 1949-55: all 11 issues
  confirmed; first-page contents of the four May issues checked, no
  time item (image-only scans, metadata-only search — limitation
  recorded). IIJ Indice Tomo IV (2006-2014) mined in full text (82,867
  lines): PCM-18-2006 AND PCM-14/15/17-2006 all absent — weak
  negative, early-2006 PCM coverage is partial; only hits for gazette
  No. 30,994 are the FEHG gymnastics statutes. ENAG Gaceta Digital
  covers 2011-2026 ONLY (earliest issue 3 Jan 2011, No. 32,406) —
  PCM-18-2006 and all 1987/88 issues predate it; site search for
  PCM-18-2006 / 30994 / horario de verano negative. IIJ Tomos I
  (1877-1984) and II (1985-1995) downloads failed at text tier —
  1987/88 and 1948-55 index searches UNTESTED, not negative.
- PERU: CRL 708364 verified as Tomo XXXII (1940) via title page (scan
  001); Ley 9049 guard confirmed FROM the record itself (index scan
  494 + text scans 012-013 — summer working hours Jan-Mar, NOT DST).
  1946 alphabetical-index R-section read in full (CRL 708354 scans
  596-601): NO 'Relojes' headword — HathiTrust t.38 in-text search is
  now the only remaining route for the 1946 hit. IRA 'El Peruano'
  lead corrected to DEAD (the IRA digitised title is the 1811-1812
  paper, not the Diario Oficial). BNP/CENDOC: El Peruano run 1825-1945
  digitised + legally certified (118,282 pp.) but NO public
  consultation platform found; Dec 1983-Apr 1984 is outside both the
  digitisation and the patrimony process — physical leg only.
- SUDAN: moj.gov.sd re-verified (live browser 16:16-16:20 UTC) — full
  Gazette archive /files/index/28 still lacks 2017 AND 2016 (jumps
  Jan 2018 straight to Feb 2015); files genuinely work (Jan 2018 PDF
  downloaded, 1.7 MB). Resolution 352/2017 not locatable there; next
  route laws.moj.gov.sd (untested).
NOT REGISTERED (with reason): crl-adlp-1940-t32 (duplicate — CRL
708364 already registered as src_anuario_1940_crl; note-appended
instead); faolex-hon-gazette-pdfs (licence unverified); bnp-fenix-
2022-hemeroteca-san-borja (licence unverified, holdings ref only);
src_sd_moj_gazette_archive / src_hn_tzibalnaah_gaceta (duplicates —
existing entries cover both; note-appended instead). BVPH 429
cooling-off continues (not retried); BNE MARCXML curl 403 persists.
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
    "hathitrust-adlp-008903550": {
        "id": "hathitrust-adlp-008903550",
        "title": "HathiTrust Catalog Record 008903550 — Anuario de la legislación peruana (Peru, Ministerio de Gobierno y Policía), Edición oficial",
        "url": "https://catalog.hathitrust.org/Record/008903550",
        "license": "Public domain (pre-1929 vols. full view; 1930+ vols. search-only, University of Michigan scans)",
        "attribution": "HathiTrust (University of Michigan)",
        "note": (
            "Mop-up-214 Pass C (2026-11-09): catalog-level record for "
            "the Anuario run. Item-level ids: t.32 1940 (item id to be "
            "read off the live-browser click, catalog outlink 29); "
            "t.38 1946 = mdp.35112102882257 (registered as "
            "src_hathitrust_anuario_t38); t.30/31 1938/1939 = "
            "mdp.35112102882216 (registered as "
            "src_hathitrust_anuario_t3031). Remaining live-browser leg: "
            "HathiTrust t.38 in-text search for 'relojes' (the 1946 "
            "alphabetical-index R-section, CRL 708354 scans 596-601, "
            "has NO 'Relojes' headword — see src_anuario_1946_crl)."
        ),
    },
    "congreso-archivo-digital-legislacion": {
        "id": "congreso-archivo-digital-legislacion",
        "title": "Archivo Digital de la Legislación en el Perú (Congreso de la República)",
        "url": "https://www.leyes.congreso.gob.pe",
        "license": "Public domain — official Peruvian legislation (government edict)",
        "attribution": "Congreso de la República del Perú",
        "note": (
            "Mop-up-214 Pass C (2026-11-09): Congreso archive of "
            "Peruvian legislation with individual-law PDFs (e.g. Ley "
            "9049 PDF linked from "
            "https://www.deperu.com/legislacion/ley-9049-pdf.html). The "
            "secondary aggregator deperu.com is NOT proposed as a "
            "source — only the Congreso archive itself. Ley 9049 "
            "guard: summer working hours Jan-Mar, NOT DST (confirmed "
            "from the Anuario Tomo XXXII record itself, CRL 708364)."
        ),
    },
    "unah-iij-indice-gaceta-tomo-iv": {
        "id": "unah-iij-indice-gaceta-tomo-iv",
        "title": "Índice clasificado por materias de leyes, decretos, reglamentos y acuerdos publicados en el Diario Oficial La Gaceta, Tomo IV Vol. I (2006-2014)",
        "url": "https://drive.google.com/uc?export=download&id=1LudTt9Lg6K1jnTG95XV9VhYcNnbICmSb",
        "license": "Copyright (c) Editorial Universitaria, Universidad Nacional Autónoma de Honduras, 2016 — 'Todos los derechos reservados' (all rights reserved, stated in PDF). Consult-only finding aid; gazette numbers/titles cited as facts, no text reproduced",
        "attribution": "Universidad Nacional Autónoma de Honduras, Instituto de Investigación Jurídica",
        "note": (
            "Mop-up-214 Pass B (2026-11-09): the UNAH IIJ Indice is "
            "NOT a searchable index at text tier — it is static Google "
            "Drive PDFs (9 tomes; landing page registered as "
            "src_mop213_iij_indice_gaceta). Tomo IV (2006-2014) was "
            "mined in full text via its Drive direct-download URL "
            "(82,867 lines): PCM-18-2006 absent, as are PCM-14/15/17-"
            "2006; the only hits for gazette No. 30,994 are the FEHG "
            "gymnastics federation statutes; PCM-28-2006 appears only "
            "as a later reform reference — early-2006 PCM coverage is "
            "partial, so this is a WEAK negative, not proof of "
            "non-existence. IIJ Tomo II (1985-1995, Drive file "
            "12Lc2jUD3KAe80NfGEpiH1k-J1gR7Y28q) download timed out "
            "16:18 UTC and Tomo I (1877-1984, file "
            "1SXvhY6LtHl8bmFIybWTXB9rVg7vRQVOe) failed with an empty "
            "response 16:20 UTC — NOT retried at text tier; the "
            "1987/88 and 1948-55 index searches are UNTESTED, not "
            "negative. Live-browser leg: IIJ Tomos I/II via Google "
            "Drive viewer."
        ),
    },
    "enag-gaceta-digital": {
        "id": "enag-gaceta-digital",
        "title": "ENAG Gaceta Digital (Empresa Nacional de Artes Gráficas, official gazette publisher)",
        "url": "https://enag.gob.hn/index.php/gaceta-digital",
        "license": "Official Honduran government publisher site (ENAG); reuse terms not stated — verify before reuse; archive 2011-2026 only, negative evidence for pre-2011 targets",
        "attribution": "Empresa Nacional de Artes Gráficas (Honduras)",
        "note": (
            "Mop-up-214 parent live-browser leg (2026-11-09 16:32-16:34 "
            "UTC): ENAG Gaceta Digital covers 2011-2026 ONLY (16 year "
            "categories; 2026: 4 docs; 2025: 282; 2024: 300; 2023: 294; "
            "2022: 290; 2021: 291; 2020: 300; 2019: 303; 2018: 300; "
            "2017: 298; 2016: 300; 2015: 301; 2014: 305; 2013: 296; "
            "2012: 300; 2011: 259). Earliest issue: 3 January 2011, "
            "No. 32,406 (file 20110103-32406.pdf). La Gaceta No. "
            "30,994 (2006) / PCM-18-2006 NOT FOUND — site search for "
            "'PCM-18-2006' returned only fuzzy/token matches from "
            "2011-2026 (PCM-18-2014, PCM-016-2015, PCM-018-2017); "
            "searching '30994' returned explicit 'No se encontraron "
            "documentos'. May/September 1987 and 1988 issues NOT "
            "FOUND — no 1987 or 1988 year category exists. 'horario de "
            "verano' search: 1 result only (2 Apr 2014, No. 33,395, "
            "unrelated); 'hora oficial' / 'adelanto de hora' false "
            "token matches only. The page does NOT link out to a "
            "Congreso gazette portal; the 'Convenio de Cooperación "
            "Interinstitucional' page is only a news item (8 May 2026) "
            "about a Congreso-ENAG agreement, no outbound portal URL. "
            "PCM-18-2006 and any 1987/88 'horario de verano' "
            "instrument must be sought in another archive (Congreso "
            "Nacional gazette portal if one exists, or a physical/"
            "scanned collection)."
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
    if sid not in NEW_SOURCES:
        assert "Mop-up-214" not in reg[sid].get("note", ""), sid
    reg[sid]["note"] = (reg[sid].get("note", "") + text).strip()

append_reg("src_mpt_bozp_opac",
    " [Mop-up-214 Pass A (text, 2026-11-09): BNE datos.bne.es SPARQL "
    "is closed as a BOZP route DEFINITIVELY — not only by the 403 but "
    "by BNE's own documentation: the RDF corpus covers 'almost all "
    "the catalogue (except serials and items)', so it could never "
    "have carried serial holdings. MPT Biblioteca Central now HAS a "
    "listed email — bibliodoc.sgt@correo.gob.es (plus a second phone, "
    "91 273 45 19) — superseding mop-213's 'NO email'. Recorded only; "
    "no enquiry sent. Parent live-browser leg — BIBLESPAGE (2026-11-09 "
    "16:30-16:49 UTC): ISSN 1888-8100 search returned exactly 1 "
    "result (OCLC 436642705); BIBLESPAGE holdings list shows only 2 "
    "libraries (MPT; Ministerio de Agricultura, Pesca y "
    "Alimentación). MPT local OPAC (absysNET, "
    "https://ssweb.seap.minhap.es/bibliotecas/opac/O7038/ID9567b9e4?"
    "ACC=161): EJEMPLARES(1) 'BIBLIOTECA CENTRAL — EXCLUIDO PRÉSTAMO "
    "— Signatura R. 1197 — Disponible'; COLECCIONES 'Contiene: "
    "1918-1945' (bibliographic run 1918-1956 vs holdings ending 1945 "
    "— discrepancy recorded); MARC view has no 866/863 holdings "
    "field. NO individual years or issues listed; 1924 falls inside "
    "1918-1945 but no 1924 issue is individually listed. Frequency "
    "note 'Quincenal (1918-1932), decenal (1933-jul 1945), semanal "
    "(jul. 1945-1956)' is consistent with a twice-monthly no. 12 "
    "around late June 1924, but no catalogue gives an issue date. "
    "AECID (4H-1262) is now the STRONGEST physical route — see "
    "src_aecid_bozp_holdings.]")

append_reg("src_aecid_bozp_holdings",
    " [Mop-up-214 parent live-browser leg — BIBLESPAGE (2026-11-09 "
    "16:30-16:49 UTC): separate record OCLC 1026611563, ISSN "
    "9943-4342 (not 1888-8100), same title, 'Año 6, n. 23 (10 dic. "
    "1918)-n. 14 (6 abr. 1956)'. Summary holdings verbatim: "
    "'Biblioteca AECID has Fondos: 1918-1919(1920)1921(1922)1923-1924"
    "(1925)1926(1927-1934)1935(1936),1938(1939)1940(1941-1947)1948-"
    "1949(1950-1952)1953-1955(1956-1957)' — '2 Available at 1 "
    "Location'. Availability detail, Biblioteca Islámica, verbatim: "
    "shelving 'Revistas-Consulta en sala', call number '4H-1262', "
    "status 'Available'. Second copy 'Monografs.-Consulta en sala', "
    "call 'H-AGR 22', no volume/issue info. Missing-issues note "
    "(4H-1262) verbatim: 'Faltan: 1920: n. 1-7,10-13,24-25; 1930: n. "
    "2,8,13,16,22; 1931: n. 4,10,18,21-25; 1932: n.2-3,5-6; 1933: n. "
    "30; 1934: n. 10-11,21-22,30,33; 1936: n.3,14,18,20-36; 1939: "
    "n.24; 1941: n. 35; 1942: n.1-3,12,24,27-30; 1943: n.22; 1944: "
    "n.12,36; 1945: n.1-2,6-7,9-10,12-15,17,19-20,22,25-33,35-37,39-"
    "40,42-43; 1946: n.4,15,29,37,44; 1947: n.1,5,7-8,17,24,26-27,32,"
    "34-40,42-46,51; 1950: n.1-3,6-7,9-11,14-21,23-26,28-33,35-40,42-"
    "52; 1951: n.1-22,25-28,30-34,37-39,45,48,50,52; 1952: n.47; "
    "1956: n.26,43; 1957: n.24,40-41,43,45,48-52.' 1924 does NOT "
    "appear in the Faltan list and '1923-1924' is unparenthesised "
    "(complete years; parenthesised years are the incomplete ones) — "
    "so 1924 is shown held in FULL at AECID, but issue no. 12 is "
    "never individually named. Holdings search for '1924' returned "
    "'1 Found' (same 4H-1262 row), confirming 1924 is covered but "
    "adding no issue detail. AECID is now the STRONGEST physical "
    "route for 1924 no. 12; MPT (R. 1197) second. Next step is an "
    "on-site check or enquiry (approval needed).]")

append_reg("src_mop213_iij_indice_gaceta",
    " [Mop-up-214 Pass B (2026-11-09): the IIJ Indice is NOT a "
    "searchable index at text tier — it is static Google Drive PDFs "
    "(9 tomes mapped with file IDs for Tomos I/II/III/IV/IX). Tomo IV "
    "(2006-2014) was mined in full text (82,867 lines): PCM-18-2006 "
    "AND PCM-14/15/17-2006 are all absent, and the only hits for "
    "gazette No. 30,994 are the FEHG gymnastics federation statutes — "
    "so the index's early-2006 PCM coverage is partial and absence "
    "there is a weak negative, not proof of non-existence. Tomo II "
    "(1985-1995) download timed out 16:18 UTC and Tomo I (1877-1984) "
    "failed with an empty response 16:20 UTC — NOT retried at text "
    "tier; the 1987/88 and 1948-55 index searches are UNTESTED, not "
    "negative. Registered Tomo IV PDF as "
    "unah-iij-indice-gaceta-tomo-iv. Live-browser leg: IIJ Tomos I/II "
    "via Google Drive viewer.]")

append_reg("src_mop77_1library_pcm18",
    " [Mop-up-214 (2026-11-09): PCM-18-2006 absent from IIJ Indice "
    "Tomo IV (2006-2014, mined in full text — weak negative, early-"
    "2006 PCM coverage partial; see unah-iij-indice-gaceta-tomo-iv) "
    "and from FAOLEX/site index (mop-213 third confirmation stands; "
    "FAOLEX native JS search UI still untested — live-browser leg). "
    "ENAG Gaceta Digital (registered as enag-gaceta-digital) covers "
    "2011-2026 ONLY — PCM-18-2006 (No. 30,994, 6 May 2006) predates "
    "it; site search negative. Decree text still unlocated; remaining "
    "routes: FAOLEX native UI, IIJ Tomo IV re-check via Drive viewer, "
    "Congreso Nacional gazette portal (if one exists), physical/"
    "scanned collection.]")

append_reg("src_mop77_tzibalnaah_1988_issue",
    " [Mop-up-214 parent live-browser leg (2026-11-09 16:15-16:24 "
    "UTC): Tz'ibalNaah host RECOVERED — loaded normally at 16:16 UTC "
    "after the 07:30-13:58 UTC 504 outage; La Gaceta community "
    "(14,218 items) and scanned PDFs open normally. 1988 dateIssued "
    "filter returns exactly this one issue (No. 25657, 1988-10-17); "
    "1987 likewise exactly one (No. 25406, 1987-12-18) — NO May-Sep "
    "issues in either year, so the 1987/88 DST episodes remain "
    "unattested in this repository (holdings gap, not a refutation). "
    "Re-download of 19881017.pdf is now possible (not done this run).]")

append_reg("src_mop67_tzibalnaah_coverage",
    " [Mop-up-214 parent live-browser leg (2026-11-09 16:15-16:24 "
    "UTC): host RECOVERED — https://tzibalnaah.unah.edu.hn/ loaded "
    "normally 16:16 UTC (outage ~07:30-13:58 UTC cleared); La Gaceta "
    "community https://tzibalnaah.unah.edu.hn/handle/123456789/110 "
    "lists 14,218 items; item pages and scanned PDFs opened normally "
    "through 16:24 UTC. 1987/88: dateIssued filters return exactly 1 "
    "issue per year (1987: No. 25406, 1987-12-18; 1988: No. 25657, "
    "1988-10-17), both outside May-Sep; community searches "
    "'horario de verano' / 'adelanto de la hora' / 'hora de verano' / "
    "'verano' / 'horario' all no results — holdings gap, NOT a "
    "positive finding that no decree existed. 1949-1955: all 11 issues "
    "confirmed (1949 x1 No. 18716; 1950 x5 Nos. 14053/14086/14094/"
    "14119/(14226); 1951 x0; 1952 x0; 1953 x1 No. 14927; 1954 x0; 1955 "
    "x4 Nos. 15503/(15588)/15602/15772); 'hora' search 10 hits, none "
    "from 1949-1955 or 1987-1988; first-page/CONTENIDO of the four May "
    "issues (1950-05-05, 1950-05-24, 1955-05-11, 1955-05-27) visually "
    "checked — no time/clock/DST item. LIMITATION: the PDFs are "
    "scanned images with no usable full-text search in DSpace, so the "
    "negative keyword searches are not conclusive for interior pages; "
    "only first-page contents of the four May issues were visually "
    "inspected.]")

append_reg("src_anuario_1946_crl",
    " [Mop-up-214 Pass C (2026-11-09): the 1946 'relojes' "
    "alphabetical-index route is EXHAUSTED — R-section read in full "
    "(scans 596-601; P/Q boundary 595-596): entries run Relaciones "
    "Exteriores (597-598) straight into Renta (598); NO 'Relojes' "
    "headword. If a 1946 relojes law exists it is indexed under "
    "another headword (e.g. Impuestos, as in 1937) or the lead is not "
    "a 1946 Anuario law. HathiTrust t.38 full-text search "
    "(mdp.35112102882257; catalog record registered as "
    "hathitrust-adlp-008903550) is now the only remaining route for "
    "the 1946 hit.]")

append_reg("src_mop35_pe_anuario_tomo31",
    " [Mop-up-214 Pass C (2026-11-09): CRL 708364 IS Tomo XXXII "
    "(1940) — title page scan 001 reads 'ANUARIO DE LA LEGISLACION "
    "PERUANA (EDICION OFICIAL) / Año 1940 / Legislaturas de 1939 y "
    "1940'; record sequence 708363-708366 = Tomos XXXI-XXXIV. The Ley "
    "9049 guard is now confirmed FROM the record itself (alphabetical "
    "index scan 494: 'Horario de Verano.—Concediendo ese goce a todos "
    "los empleados públicos y particulares.—Ley Nº 9049 … 12'; text "
    "scans 012-013; Art. 4º summer working hours Jan-Mar for Lima/"
    "Callao/coast employees; given 25 Jan 1940, promulgated 13 Feb "
    "1940, Manuel Prado). Summer working hours, NOT DST. See also "
    "src_anuario_1940_crl.]")

append_reg("src_anuario_1937_crl",
    " [Mop-up-214 Pass C (2026-11-09): the 1946 R-section is exhausted "
    "(CRL 708354 scans 596-601, no 'Relojes' headword — see "
    "src_anuario_1946_crl); HathiTrust t.38 in-text search is the "
    "only remaining route for the 1946 hit. The IRA 'El Peruano "
    "(desde 1839)' lead is DEAD — the IRA digitised title is the "
    "1811-1812 El Peruano, not the Diario Oficial. Do not cite IRA "
    "for the 1908/1937-40/1983-84 windows. The 1937 hit stays CLOSED "
    "(Ley 8513, jewelry tax).]")

append_reg("src_anuario_1940_crl",
    " [Mop-up-214 Pass C (2026-11-09): title page VERIFIED (scan 001: "
    "'ANUARIO DE LA LEGISLACION PERUANA (EDICION OFICIAL) / Año 1940 "
    "/ Legislaturas de 1939 y 1940'); record sequence 708363-708366 = "
    "Tomos XXXI-XXXIV. The Ley 9049 guard is now confirmed FROM the "
    "record itself (alphabetical index scan 494 + text scans 012-013; "
    "Art. 4º summer working hours Jan-Mar for Lima/Callao/coast "
    "employees; given 25 Jan 1940, promulgated 13 Feb 1940, Manuel "
    "Prado) — summer working hours, NOT DST. Pass C's proposed "
    "duplicate id crl-adlp-1940-t32 was NOT registered (this entry "
    "already covers CRL 708364).]")

append_reg("src_moj_sd_gazette_download_centre",
    " [Mop-up-214 parent live-browser leg (2026-11-09 16:16-16:20 "
    "UTC): INDEPENDENT RE-VERIFICATION — the archive at "
    "https://moj.gov.sd/files/index/28 still has NO 2017 or 2016 "
    "entry (list jumps from Jan 2018 straight to Feb 2015; ~40 "
    "entries on one page, no pagination). The files genuinely work "
    "(Jan 2018 Gazette, 1.71 MB, downloaded — https://moj.gov.sd/"
    "files/download/92), so the missing 2017 issues are a catalog "
    "gap, not broken links. Site search for '352' returned one "
    "result only: an unrelated Dec 2017 news post about Bar-exam "
    "applications. Documents section (/files/index/27) lists 2017 "
    "ministerial decisions (e.g. Decisions 17, 18, 71/2017; "
    "Presidential Decision 2/2017) but no Decision 352 and no "
    "time-change item. Resolution 352/2017 NOT locatable here; next "
    "route laws.moj.gov.sd (linked in the moj.gov.sd footer, "
    "untested).]")

# ================= City note appends =================
def append_city(city_id, text):
    c = cities[city_id]
    assert "Mop-up-214" not in c.get("note", ""), city_id
    c["note"] = (c.get("note", "") + text).strip()

append_city("tegucigalpa-hn",
    " [Mop-up-214 (2026-11-09): Tz'ibalNaah host RECOVERED (loaded "
    "normally 16:16 UTC after the 07:30-13:58 UTC 504 outage) — but "
    "the 1987/88 DST episodes remain unattested: the repository holds "
    "NO issues in the May-Sep window at all (1987: only No. 25406, "
    "1987-12-18; 1988: only No. 25657, 1988-10-17) — holdings gap, "
    "not a refutation. 1949-55: all 11 issues confirmed; first-page "
    "contents of the four May issues checked, no time item (image-only "
    "scans, metadata-only search). IIJ Indice Tomo IV (2006-2014) "
    "mined in full text: PCM-18-2006 AND PCM-14/15/17-2006 all absent "
    "— weak negative, early-2006 PCM coverage partial. ENAG Gaceta "
    "Digital covers 2011-2026 ONLY — PCM-18-2006 and all 1987/88 "
    "issues predate it. Remaining routes: FAOLEX native UI, IIJ Tomos "
    "I/II via Drive viewer, Congreso gazette portal (if one exists), "
    "physical/scanned collection.]")

append_city("lima-pe",
    " [Mop-up-214 (2026-11-09): CRL 708364 verified as Tomo XXXII "
    "(1940) via title page; Ley 9049 guard confirmed FROM the record "
    "itself (summer working hours Jan-Mar, NOT DST). 1946 "
    "alphabetical-index R-section read in full (CRL 708354 scans "
    "596-601): NO 'Relojes' headword — HathiTrust t.38 in-text search "
    "is now the only remaining route for the 1946 hit. IRA 'El "
    "Peruano' lead corrected to DEAD (1811-1812 paper, not the Diario "
    "Oficial). BNP/CENDOC: El Peruano run 1825-1945 digitised + "
    "legally certified (118,282 pp., 2010-2015) but NO public "
    "consultation platform found; Dec 1983-Apr 1984 is outside both "
    "the digitisation and the patrimony process — physical leg only.]")

append_city("tangier-ma",
    " [Mop-up-214 (2026-11-09): BIBLESPAGE leg (ISSN 1888-8100, OCLC "
    "436642705) — MPT Biblioteca Central (R. 1197) holds 1918-1945 "
    "with NO enumeration (bibliographic run 1918-1956 vs holdings "
    "ending 1945); AECID Biblioteca Islámica (Revistas 4H-1262, "
    "OCLC 1026611563, ISSN 9943-4342) shows Fondos 1923-1924 COMPLETE "
    "and 1924 does NOT appear in the Faltan missing-issues list — so "
    "1924 is shown held in full, but issue no. 12 is never "
    "individually named. AECID is now the STRONGEST physical route; "
    "MPT second. Next step is an on-site check or enquiry (approval "
    "needed). MPT email now known: bibliodoc.sgt@correo.gob.es (+ "
    "second phone 91 273 45 19), recorded only. BNE SPARQL closed "
    "definitively (RDF corpus excludes serials).]")

append_city("tetouan-ma",
    " [Mop-up-214 (2026-11-09): BIBLESPAGE leg (ISSN 1888-8100, OCLC "
    "436642705) — MPT Biblioteca Central (R. 1197) holds 1918-1945 "
    "with NO enumeration (bibliographic run 1918-1956 vs holdings "
    "ending 1945); AECID Biblioteca Islámica (Revistas 4H-1262, "
    "OCLC 1026611563, ISSN 9943-4342) shows Fondos 1923-1924 COMPLETE "
    "and 1924 does NOT appear in the Faltan missing-issues list — so "
    "1924 is shown held in full, but issue no. 12 is never "
    "individually named. AECID is now the STRONGEST physical route; "
    "MPT second. Next step is an on-site check or enquiry (approval "
    "needed). MPT email now known: bibliodoc.sgt@correo.gob.es (+ "
    "second phone 91 273 45 19), recorded only. BNE SPARQL closed "
    "definitively (RDF corpus excludes serials).]")

# ================= Followups updates =================
def append_followup(fid, text):
    it = prog["followups"]["items"][fid]
    assert it["status"] != "worked-mop-up-214", fid
    it["status"] = "worked-mop-up-214"
    it["detail"] = (it.get("detail", "") + text).strip()

append_followup("t9b-m4-spanish-protectorate",
    " [Mop-up-214, 2026-11-09: BIBLESPAGE leg (live browser, "
    "16:30-16:49 UTC) — ISSN 1888-8100 search returns exactly 1 "
    "result (OCLC 436642705); only 2 BIBLESPAGE libraries hold it "
    "(MPT; Ministerio de Agricultura). MPT OPAC: R. 1197 holds "
    "1918-1945, NO enumeration (bibliographic run 1918-1956 vs "
    "holdings ending 1945); AECID 4H-1262 (OCLC 1026611563, ISSN "
    "9943-4342) shows Fondos 1923-1924 COMPLETE, 1924 absent from "
    "the Faltan list — 1924 shown held in full, but no. 12 never "
    "individually named. AECID now the STRONGEST physical route; MPT "
    "second. MPT email bibliodoc.sgt@correo.gob.es + second phone 91 "
    "273 45 19 recorded (no enquiry sent). BNE SPARQL closed "
    "DEFINITIVELY (RDF corpus excludes serials per BNE docs). 1924 "
    "no. 12 still individually unconfirmed anywhere; next step is an "
    "on-site check or enquiry (approval needed). BVPH 429 cooling-off "
    "continues (not retried).]")

append_followup("m45-hn-2006-decree-text",
    " [Mop-up-214, 2026-11-09: IIJ Indice Tomo IV (2006-2014) mined "
    "in full text (82,867 lines) — PCM-18-2006 AND PCM-14/15/17-2006 "
    "all absent; only hits for gazette No. 30,994 are the FEHG "
    "gymnastics statutes — WEAK negative (early-2006 PCM coverage "
    "partial). ENAG Gaceta Digital (live browser, 16:32-16:34 UTC) "
    "covers 2011-2026 ONLY (earliest issue 3 Jan 2011, No. 32,406) — "
    "No. 30,994 predates it; site search for 'PCM-18-2006'/'30994' "
    "negative; registered as enag-gaceta-digital. FAOLEX native (JS) "
    "search UI still untested. Decree text still unlocated; remaining "
    "routes: FAOLEX native UI, IIJ Tomo IV re-check via Drive viewer, "
    "Congreso Nacional gazette portal (if one exists), physical/"
    "scanned collection.]")

append_followup("m45-hn-1987-88-base",
    " [Mop-up-214, 2026-11-09: Tz'ibalNaah host RECOVERED (loaded "
    "normally 16:16 UTC after the 07:30-13:58 UTC 504 outage) — the "
    "May/Sept 1987-88 browse RAN and found a HOLDINGS GAP: the "
    "repository holds exactly 1 issue per year (1987: No. 25406, "
    "1987-12-18; 1988: No. 25657, 1988-10-17), both outside May-Sep; "
    "community searches 'horario de verano'/'adelanto de la hora'/"
    "'hora de verano'/'verano'/'horario' all no results. The 1987/88 "
    "DST episodes remain unattested (Wikipedia-mirror lead only: "
    "May-Sept both years). IIJ Indice Tomos I (1877-1984) and II "
    "(1985-1995) downloads FAILED at text tier (timeout/empty "
    "response 16:18-16:20 UTC, not retried) — the 1987/88 index "
    "searches are UNTESTED, not negative. ENAG Gaceta Digital covers "
    "2011-2026 only — no 1987/88 issues. Remaining routes: IIJ Tomos "
    "I/II via Drive viewer (live browser), Google Books 1987/88 "
    "editions (none found at text tier), Erandique press search, "
    "physical/scanned collection.]")

append_followup("m45-hn-return-to-minus6",
    " [Mop-up-214, 2026-11-09: the 11 known 1949-55 La Gaceta issues "
    "are now CONFIRMED present and partially checked — Tz'ibalNaah "
    "host recovered 16:16 UTC; dateIssued filters: 1949 x1 (No. "
    "18716, 1949-01-26), 1950 x5 (Nos. 14053/14086/14094/14119/"
    "(14226)), 1951 x0, 1952 x0, 1953 x1 (No. 14927, 1953-02-20), "
    "1954 x0, 1955 x4 (Nos. 15503/(15588)/15602/15772). Community "
    "search 'hora' 10 hits, none from 1949-1955; first-page/CONTENIDO "
    "of the four May issues (1950-05-05, 1950-05-24, 1955-05-11, "
    "1955-05-27) visually checked — no time/clock/DST item. "
    "LIMITATION: image-only scans, metadata-only search; interior "
    "pages not fully read. IIJ Tomo I (1877-1984) download failed at "
    "text tier — the 1948-55 index search is UNTESTED. Bracket "
    "(1947-11-25, 2006-05-06] stands.]")

append_followup("m16a-1",
    " [Mop-up-214, 2026-11-09: no change to the CLOSED status (ADLP "
    "clean negative, mop-212). Supporting: CRL 708364 verified as "
    "Tomo XXXII (1940) via title page (scan 001) and the Ley 9049 "
    "guard confirmed FROM the record itself — summer working hours "
    "Jan-Mar, NOT DST (see m16a-2). The decrees themselves (if any) "
    "remain findable only in El Peruano (BNP, physical).]")

append_followup("m16a-2",
    " [Mop-up-214, 2026-11-09: CRL 708364 VERIFIED as Tomo XXXII "
    "(1940) via title page (scan 001: 'ANUARIO DE LA LEGISLACION "
    "PERUANA (EDICION OFICIAL) / Año 1940 / Legislaturas de 1939 y "
    "1940'; record sequence 708363-708366 = Tomos XXXI-XXXIV). The "
    "Ley 9049 guard is now confirmed FROM the record itself "
    "(alphabetical index scan 494 + text scans 012-013; Art. 4º "
    "summer working hours Jan-Mar for Lima/Callao/coast employees; "
    "given 25 Jan 1940, promulgated 13 Feb 1940, Manuel Prado) — "
    "summer working hours, NOT DST. All six El Peruano windows "
    "(Jul-Aug 1908; Dec 1937; Mar/Aug 1938; Mar/Sep 1939; Mar 1940; "
    "Dec 1983-Apr 1984) remain physical-only at BNP Sala de "
    "Hemeroteca / Editora Perú CENDOC — CENDOC digitised + legally "
    "certified the El Peruano run 1825-1945 (118,282 pp., 2010-2015) "
    "but NO public consultation platform was found; Dec 1983-Apr "
    "1984 is outside both the digitisation and the patrimony process. "
    "The IRA 'El Peruano' lead is DEAD (1811-1812 paper).]")

append_followup("m16a-4",
    " [Mop-up-214, 2026-11-09: the 1946 'relojes' alphabetical-index "
    "route is EXHAUSTED — R-section read in full (CRL 708354 scans "
    "596-601; P/Q boundary 595-596): entries run Relaciones "
    "Exteriores (597-598) straight into Renta (598); NO 'Relojes' "
    "headword. If a 1946 relojes law exists it is indexed under "
    "another headword (e.g. Impuestos, as in 1937) or the lead is not "
    "a 1946 Anuario law. HathiTrust t.38 full-text search "
    "(mdp.35112102882257; catalog record registered as "
    "hathitrust-adlp-008903550) is now the only remaining route for "
    "the 1946 hit. The 1937 hit stays CLOSED (Ley 8513, jewelry "
    "tax).]")

prog["followups"]["date"] = "2026-11-09"
prog["followups"]["pass"] = "mop-up-214"

# ================= Progress update =================
assert prog.get("current") == "mop-up-214", prog.get("current")
prog["completed"].append({
    "id": "mop-up-214",
    "date": "2026-11-09",
    "summary": (
        "Mop-up-214 (t9b-m4 remainder + Honduras + Peru decree texts) "
        "via coordinator + 3 research passes + 4 live-browser legs, "
        "all primary/PD/facts-only. 810 cities (+0), 1815 sources "
        "(+4), 0 new rows, validate 13/13, 0 merged-chain breaks. "
        "HEADLINES: BOZP 1924 no. 12 NOT individually listed anywhere "
        "— BIBLESPAGE (ISSN 1888-8100, OCLC 436642705): MPT R. 1197 "
        "holds 1918-1945 with no enumeration; AECID 4H-1262 (OCLC "
        "1026611563, ISSN 9943-4342) shows 1923-1924 COMPLETE with no "
        "missing 1924 issues — AECID now the STRONGEST physical "
        "route; MPT email bibliodoc.sgt@correo.gob.es recorded; BNE "
        "SPARQL closed definitively (RDF excludes serials). HONDURAS: "
        "Tz'ibalNaah RECOVERED (16:16 UTC) — 1987/88 DST unattested "
        "because the repository holds NO May-Sep issues (1987: only "
        "No. 25406, 1987-12-18; 1988: only No. 25657, 1988-10-17) — "
        "holdings gap; 1949-55 11 issues confirmed, May-issue contents "
        "checked, no time item (image-only limitation). IIJ Tomo IV "
        "mined: PCM-18-2006 absent (weak negative). ENAG Gaceta "
        "Digital covers 2011-2026 ONLY — PCM-18-2006 and 1987/88 "
        "predate it. PERU: CRL 708364 = Tomo XXXII (1940) verified via "
        "title page; Ley 9049 guard confirmed from the record (summer "
        "working hours, NOT DST); 1946 R-section read in full, no "
        "'Relojes' headword — HathiTrust t.38 is the only remaining "
        "route; IRA El Peruano lead DEAD (1811-1812 paper). SUDAN: "
        "moj.gov.sd re-verified — still no 2017/2016 Gazette issues; "
        "next route laws.moj.gov.sd. CHANGELOG 0.255.0."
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
print("progress: mop-up-214 completed, lock cleared")
