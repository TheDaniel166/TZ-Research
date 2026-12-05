"""Mop-up-212 encoder (2026-11-09): t9b-m4 remainder (Honduras decree
texts + Peru decree texts + BOZP/OCLC catalogue loose ends).

Coordinator + 3 text-research passes + 6 live-browser legs run by the
parent (Tz'ibalNaah DSpace; BNE MARCXML; ADLP 'hora' search; OCLC
436642705 holder catalogues; CRL Tomo XXXI quoted 'hora oficial';
CRL Tomo XXIX 'relojes' click-through).

RESULT: 0 rows (no decree text, number, or date located for any target
window). 810 cities (+0); sources 1793 -> 1802 (+9 new); registry note
appends x8; city note appends x4 (tegucigalpa-hn, lima-pe, tangier-ma,
tetouan-ma); validate 13/13; 0 merged-chain breaks (no rows changed).

HEADLINES:
- COLOMBIA CORRECTION: CRL record 820903 is NOT Peru — it is
  COLOMBIA's 'Memoria del Ministro de Relaciones Exteriores al
  Congreso de 1935' (Imprenta Nacional, Bogota). The essay 'El
  adelanto de los relojes' (pp. 457-459) is signed Julio Garzon
  Nieto, Bogota, 11 June 1935, argues AGAINST DST for Colombia, and
  cites Colombia Ley 91 de 1914 (-5h, 75W). The mop-211 reading of
  this as Peruvian negative-context evidence is FALSIFIED; the
  registry entry src_crl_memoria_rree_relojes is retitled and its
  attribution/note corrected here.
- PERU 'relojes' 1937 CLOSED: the Tomo XXIX hit is Ley No. 8513
  (4 Mar 1937), a Hacienda law imposing a 5% tax on jewelry-shop
  sales — 'relojes' is merchandise ('relojes de oro y platino',
  'relojes de bolsillo o de pulsera'), not a time law. Found via
  HathiTrust in-text search (item mdp.35112102882208), verified on
  CRL scan 56.
- ADLP CLEAN NEGATIVE: title search on the current ADLP app finds
  no Ley/Decreto Ley about official time — the 'DST ordered as a
  Ley' hypothesis (m16a-1) is CLOSED; DL 20230 (1973, 'horario de
  verano para la Selva') verified in full as a summer WORK schedule,
  not a clock change (guard recorded).
- BOZP HOLDINGS PINNED: Hemeroteca Municipal de Madrid holds 1924
  ONLY no. 20 (25 Oct) — no. 12 NOT held; MAPA holds only 1950-1956
  — 1924 NOT held; MPT Biblioteca Central holds 1918-1945 at range
  level, no issue list (signatura R. 1197) — the only remaining
  candidate of the three. AECID (4H-1262) remains the confirmed
  physical route to 1924 no. 12.
- ISSN RESOLVED: BNE HD full-text title list (CC0) assigns
  1888-8097 to the Influencia title (10/04/1913-25/12/1918);
  9943-4334 appears nowhere in the list; the Protectorado title
  (1888-8100) has no HD full-text entry (print-only).
BLOCKED: BNE MARCXML Cloudflare 521 twice more this morning (Rays
a57c10442af39675 10:16:43 UTC, a57c17c86f5b9675 10:21:50 UTC; outage
now ~5h50m); Tz'ibalNaah DSpace 504 to at least 10:25 UTC (~3h) —
Honduras 1987 browse + 11-issue 1949-55 check unrun; BVPH 429
cooling-off continues (not retried); Cultura repository discovery
index returns zero for every query today (Tomo XXXI handle
unlocated; /8016 disproved — it is a Ruraq Maki catalog).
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
    "src_bne_hd_titlelist_fulltext": {
        "id": "src_bne_hd_titlelist_fulltext",
        "title": "Hemeroteca Digital, Biblioteca Nacional de España — Izenburu-zerrenda / Title list (full text)",
        "url": "https://hemerotecadigital.bne.es/hd/eu/fulltext",
        "license": "CC0 (BNE catalogue data; per BNE Catálogo General page: 'Los datos del Catálogo se encuentran bajo la licencia CC0, por lo que su uso es gratuito y no requiere autorización previa.')",
        "attribution": "Biblioteca Nacional de España.",
        "note": (
            "Mop-up-212 Pass C (2026-11-09): BNE HD title list (10,584 "
            "lines, crawled 2026-08-09) lists the Influencia title under "
            "ISSN 1888-8097 with date span 10/04/1913-25/12/1918 and a "
            "full-text zip — confirming HD's ISSN assignment and the "
            "title's exact HD coverage. ISSN 9943-4334 (Mora) does not "
            "occur anywhere in the list. ISSN 1888-8100 (Protectorado "
            "successor title) has no HD full-text entry at all — "
            "consistent with the Protectorado title being print-only at "
            "BNE. NOT to be confused with the still-down MARCXML dump "
            "(bne-catalogo-prensa-revistas-marcxml)."
        ),
    },
    "src_adlp_portal": {
        "id": "src_adlp_portal",
        "title": "Archivo Digital de la Legislación del Perú (ADLP) — Congreso de la República, portal de búsqueda",
        "url": "https://leyes.congreso.gob.pe/",
        "license": "Public access; official legal texts of the Congreso de la República (government edicts)",
        "attribution": "Congreso de la República del Perú.",
        "note": (
            "Mop-up-212 Pass B (2026-11-09): ADLP homepage fetched; "
            "scope is norms with rank/force of law from 1904 (Leyes, "
            "Resoluciones Legislativas, Decretos Leyes, Leyes "
            "Regionales, Decretos Legislativos, Decretos de Urgencia, "
            "Decretos Supremos Extraordinarios). Ordinary Decretos "
            "Supremos are NOT in ADLP. Keyword text search exists ('el "
            "texto a buscar') but is a form POST ('Consultar' button) — "
            "no text-fetchable GET route; Google-indexed ADLP content "
            "surfaced no 'hora' law pages. A 'hora' keyword search here "
            "tests ONLY the 'DST ordered as a Ley/Decreto Ley' "
            "hypothesis. Boletín Oficial de Normas Legales (El Peruano) "
            "in ADLP starts 1996."
        ),
    },
    "src_adlp_user_guide": {
        "id": "src_adlp_user_guide",
        "title": "Archivo Digital de la Legislación del Perú — Guía del Usuario (Congreso de la República)",
        "url": "https://leyes.congreso.gob.pe/documentos/Guia-Usuario.pdf",
        "license": "Public access; official guide of the Congreso de la República",
        "attribution": "Congreso de la República del Perú.",
        "note": (
            "Mop-up-212 Pass B (2026-11-09): 400-line guide fetched in "
            "full. Documents the ADLP search forms (date range, norm "
            "range, or text search + 'Consultar'), the norm types "
            "covered (incl. Decretos Supremos by delegation of Ley "
            "17044 and under art. 211 inc. 20 of the 1979 Constitution "
            "/ Decretos Supremos Extraordinarios), and that the "
            "Boletín Oficial de Normas Legales starts in 1996 and that "
            "El Peruano has published normas legales in a detachable "
            "booklet since December 1980."
        ),
    },
    "src_cu_gaceta_oficial_1963_dst_ufdc": {
        "id": "src_cu_gaceta_oficial_1963_dst_ufdc",
        "title": "Decreto Presidencial No. 3324, 29 May 1963 (Cuba, Gaceta Oficial No. 101) — Hora de Verano — UFDC scan",
        "url": "https://ufdcimages.uflib.ufl.edu/AA/00/06/37/76/00017/00272.txt",
        "license": "Public access via UFDC (University of Florida Digital Collections); Cuban Gaceta Oficial (government edict)",
        "attribution": "University of Florida Digital Collections.",
        "note": (
            "CUBA — NOT Peru. Mop-up-212 Pass B (2026-11-09): DST for "
            "all Cuba from 31 May 1963 at 22:00 (advance 1h from the "
            "75W official hour) until 1 Oct 1963 at 01:00, 'a propuesta "
            "del Ministro de las Fuerzas Armadas Revolucionarias'. "
            "Confirmed as Cuba by Granma (DST resumed 1963, then "
            "regular except 1970) and Habana Radio (Cuba official hour "
            "= 75W since Decreto Presidencial 1345, 22 Jun 1925). "
            "DISAMBIGUATION: a 75W DST decree that must not be mistaken "
            "for a Peruvian one. Cuba scope; for a future Cuba pass."
        ),
    },
    "src_datosperu_elperuano": {
        "id": "src_datosperu_elperuano",
        "title": "Datos Perú — Normas legales de El Peruano (mirror with per-page OCR text)",
        "url": "https://www.datosperu.org/directorio-de-normas-legales-del-peru-2000-diciembre-08-12-2000-pagina-3.php",
        "license": "Private mirror of Diario Oficial El Peruano norms (official gazette texts are government edicts); site reuse terms unverified — venue record / research lead",
        "attribution": "Datos Perú.",
        "note": (
            "Mop-up-212 Pass B (2026-11-09): earliest issue surfaced is "
            "2000-12-08; coverage starts ~2000. No 1983-84 issue exists "
            "on the site (all '1983'/'1984' hits are monetary-correction "
            "table rows inside 2012-2020 issues). Clean negative for "
            "the Peru 1983-84 window."
        ),
    },
    "src_hemeroteca_madrid_bozp_opac": {
        "id": "src_hemeroteca_madrid_bozp_opac",
        "title": "Hemeroteca Municipal de Madrid (Ayuntamiento de Madrid) — AbsysNet OPAC record for the Boletín Oficial de la Zona de Protectorado (ISSN 1888-8100, OCLC 436642705)",
        "url": "https://www.madrid.es/portales/munimadrid/es/Inicio/Listado-de-Gestiones-y-Tramites/Hemeroteca-Municipal/?vgnextfmt=default&vgnextoid=b8c9ba1b6bd7d010VgnVCM1000000b205a0aRCRD&vgnextchannel=a17ab50a716d7010VgnVCM100000dc0ca8c0RCRD&idCapitulo=4232091",
        "license": "Public library catalogue (Ayuntamiento de Madrid); holdings facts only",
        "attribution": "Hemeroteca Municipal de Madrid.",
        "note": (
            "Mop-up-212 browser4 (live browser, 2026-11-09 10:16-10:28 "
            "UTC): AbsysNet OPAC record 2 of 3, ISSN 1888-8100. "
            "Holdings verbatim — 'Colecciones: 1918,(1919-1920),"
            "(1922-1924),(1928),1929-1933,(1934),1935,(1936),"
            "(1944-1947),1948,(1949-1951),1952-1954,1955,1956'. "
            "'Existencias: Hemeroteca Municipal de Madrid: ... 1924,"
            "Año 12 (n.20,25 oct.)' — the full issue list runs 1918 "
            "Año 6 (n.23, 10 dic.-n.24, 25 dic.) through 1956 Año 44 "
            "(n.1, 6 en.-n.14, 6 abr.), and for 1924 it lists ONLY "
            "no. 20, 25 October. 2 copies, Depósito General, signatura "
            "857-859/5, 'No prestable', 'Disponible'. So 1924 is "
            "covered at year level, but no. 12 is NOT held. The "
            "record's 'Fechas de públicación: Año VI, n. 23 (10 dic. "
            "1923)-año XLIV, n. 14 (6 abr. 1956)' conflicts with its "
            "own 1918 Existencias entry and with the MPT record (1918 "
            "start); the issue-level Existencias list is the reliable "
            "statement. OPAC URLs are session-based (record viewed at "
            "bibliotecasespecializadas.madrid.es/cgi-bin/hemeroteca/ "
            "OFzszHvWj2mTnDFQc2EHIqopAnD/NT14); the URL above is the "
            "stable Hemeroteca page. Secondary context: the Hemeroteca "
            "holds dispersed funds of the Hemeroteca de Tetuán (founded "
            "1939), rich in Protectorado press (UNED Aldaba article)."
        ),
    },
    "src_mpt_bozp_opac": {
        "id": "src_mpt_bozp_opac",
        "title": "Biblioteca Central, Ministerio de Política Territorial y Memoria Democrática — AbsysNet OPAC record for the Boletín Oficial de la Zona de Protectorado (OCLC 436642705, ID C00003446c)",
        "url": "https://mptmd.gob.es/portal/ministerio/biblioteca-documentacion/biblioteca/catalogo",
        "license": "Public library catalogue (Ministerio de Política Territorial y Memoria Democrática); holdings facts only",
        "attribution": "Biblioteca Central, Ministerio de Política Territorial y Memoria Democrática.",
        "note": (
            "Mop-up-212 browser4 (live browser, 2026-11-09 10:16-10:28 "
            "UTC): AbsysNet OPAC record 2 of 3, ID C00003446c, 035 "
            "'$a(OCoLC)436642705', 245 'Boletín oficial de la zona del "
            "protectorado español en Marruecos', 260 'Madrid: "
            "Ministerio de Estado, 1918-1956', 300 '64 v ; 22 cm', 362 "
            "'Año 6, n.23 (dic. 1918) - n.14 (abr. 1956)'. Holdings "
            "verbatim (COLECCIONES tab): Existencias table "
            "'Bibliotdeparta | Biblioteca departamental | Única "
            "(Último número recibido: )' and below it 'Contiene: "
            "1918-1945'. The Documento view's 'Contiene: 1918-1956' is "
            "the bibliographic run, not the holdings range. Ejemplares: "
            "1 copy, 'BIBLIOTECA CENTRAL', 'EXCLUIDO PRÉSTAMO', "
            "signatura R. 1197, 'Disponible'. No issue-level list is "
            "given, so whether 1924 no. 12 is present cannot be "
            "determined from the catalogue — MPT is the only remaining "
            "candidate of the three OCLC-holder libraries checked this "
            "run; confirming no. 12 needs an on-site check of the bound "
            "1924 volume (R. 1197) or an enquiry to the library. OPAC "
            "URL is session-based (absysnet.mpt.es/cgi-absys/opac/ "
            "OlgnYduaODxjHkl0y8gJNdEz2Hk?ACC=101); the URL above is the "
            "stable catalogue entry page. BIBLESPAGE (AGE collective "
            "catalogue, incl. this library) presented a Cloudflare "
            "'Verify you are human' check; not cleared, not needed — "
            "the library's own OPAC answered directly."
        ),
    },
    "src_mapa_bozp_opac": {
        "id": "src_mapa_bozp_opac",
        "title": "Biblioteca de Agricultura, Pesca y Alimentación (MAPA) — AbsysNet OPAC record for the Boletín Oficial de la Zona de Protectorado (OCLC 436642705, ID C00095957c)",
        "url": "https://www.mapa.gob.es/es/ministerio/publicaciones-archivo-biblioteca/biblioteca/",
        "license": "Public library catalogue (Ministerio de Agricultura, Pesca y Alimentación); holdings facts only",
        "attribution": "Biblioteca de Agricultura, Pesca y Alimentación (MAPA).",
        "note": (
            "Mop-up-212 browser4 (live browser, 2026-11-09 10:16-10:28 "
            "UTC): AbsysNet OPAC record 1 of 2, ID C00095957c, 035 "
            "'$a(OCoLC)436642705'. Holdings verbatim (MARC 852): "
            "'$aMaBAA $bMaBAA $cSilo $p1121441 $jRS-0187 $zAG "
            "(1950-1953)1954-1956'; 952: '$aMaBAA $cSilo $jRS-0187 "
            "$p1121441 $qDETERIORADO $zAG (1950-1953)1954-1956'. 1 copy, "
            "Silo, 'Prestable Sala', signatura RS-0187, 'Disponible', "
            "barcode 1121441. 1924 NOT held. The second record found is "
            "the variant title 'Boletín oficial de la zona norte de "
            "Marruecos' (C00095958c, OCoLC 1391950610), holdings '$zAG "
            "1956-1957' — also no 1924. OPAC URL is session-based "
            "(servicio.mapa.gob.es/cgi-bin/opac/ "
            "OcAUX5PprNYxsRcfDanw3ft9esR?ACC=101); the URL above is the "
            "stable library entry page."
        ),
    },
    "src_issn_portal_bozp_1888_8100": {
        "id": "src_issn_portal_bozp_1888_8100",
        "title": "ISSN Portal — ISSN 1888-8100, Boletín oficial de la zona de protectorado español en Marruecos",
        "url": "https://portal.issn.org/resource/ISSN/1888-8100",
        "license": "ISSN Portal (public catalogue data)",
        "attribution": "ISSN International Centre.",
        "note": (
            "Mop-up-212 browser4 (live browser, 2026-11-09): confirms "
            "the title, publisher Ministerio de Estado, and the "
            "1918-1956 run for ISSN 1888-8100. Cross-check for the "
            "BOZP catalogue work; does not itself settle holdings."
        ),
    },
}

for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    assert entry["title"] and entry["url"] and entry["license"], sid
    reg[sid] = entry

# ================= Correction: CRL 820903 is Colombia, not Peru =================
CORR = reg["src_crl_memoria_rree_relojes"]
assert CORR["title"].startswith("Memoria del Ministro de Relaciones Exteriores (Peru)"), CORR["title"]
CORR["title"] = (
    "Memoria del Ministro de Relaciones Exteriores al Congreso de 1935 "
    "(Colombia), 'El adelanto de los relojes', pp. 457-459 — CRL scan, "
    "record 820903"
)
CORR["attribution"] = "Colombia, Ministerio de Relaciones Exteriores (via CRL)"
CORR["note"] = (
    "CORRECTION (mop-up-212, 2026-11-09): this volume is COLOMBIA, "
    "not Peru — title page (CRL scans 00000002-00000003) reads "
    "'REPUBLICA DE COLOMBIA — MEMORIA DEL MINISTRO DE RELACIONES "
    "EXTERIORES AL CONGRESO DE 1935 — IMPRENTA NACIONAL — BOGOTA'. "
    "The essay 'El adelanto de los relojes' (printed pp. 457-459, "
    "scans 00000475-00000477) is signed 'Julio Garzón Nieto, Bogotá, "
    "junio 11 de 1935' and argues AGAINST DST for Colombia on "
    "equatorial-latitude grounds ('Atrasar o adelantar aquí los "
    "relojes, es obrar contra la naturaleza'; 'el turmequé y la "
    "chicha'). It cites Colombia's Ley 91 de 1914 adopting the -5h "
    "(75W) zone ('El huso que le correspondió a Colombia es el "
    "meridiano de setenta y cinco grados al Oeste de Greenwich, o "
    "sea, el de cinco horas completas, que apenas difiere, para "
    "Bogotá, en tres minutos, cuarenta segundos y medio con la hora "
    "media local'). The mop-211 note ('Peruvian official essay ... "
    "implying Peru had none', 'Negative-context evidence for the "
    "pre-1938 period') is FALSIFIED — 'Aquí' in the essay is "
    "Colombia. DO NOT cite this source for Peru. It is Colombia "
    "DST-negative evidence (1935) and a dated primary citation for "
    "Colombia Ley 91 de 1914; Colombia scope, future pass."
)

# ================= Registry note appends =================
def append_reg(sid, text):
    assert sid in reg, sid
    # Guard against double-appending to a pre-existing entry; new entries
    # added this run already carry "Mop-up-212" in their own note.
    if sid not in NEW_SOURCES:
        assert "Mop-up-212" not in reg[sid].get("note", ""), sid
    reg[sid]["note"] = (reg[sid].get("note", "") + text).strip()

append_reg("src_anuario_1939_crl",
    " [Mop-up-212 Pass B (text research, 2026-11-09): per-page PDF text "
    "fetch CONFIRMED working for this record (files/100.pdf = Ley 8867, "
    "30 Mar 1939; files/134.pdf = Ley 8886, 27 Apr 1939 — both read, no "
    "'hora oficial'). Exact 'hora oficial' NOT located in the CRL copy "
    "across five search formulations; the Cultura 856 MB bitstream is "
    "unfetchable at the text tier (empty response, 2026-11-09, not "
    "retried) and its item page/handle was not surfaced by search. Most "
    "likely explanation of the mop35 match: DSpace UNQUOTED search "
    "matching 'hora' + 'oficial' separately in the volume (both words "
    "occur constantly), or a CRL-vs-Cultura OCR difference. Live-browser "
    "leg (mop-212 browser5, 2026-11-09 10:32-10:43 UTC): CRL in-item "
    "search is NON-FUNCTIONAL — control search for 'Ley' returns the "
    "identical 'No matches were found', so the zero is NOT evidence the "
    "phrase is absent. Cultura discovery index returns zero for EVERY "
    "query today (title browse, OpenSearch, OAI-PMH all empty even for "
    "the known 1938 item) — also artifact, not evidence. Adjacency "
    "DISPROVED: handle /8016 is 'Ruraq Maki - Hecho a mano / 13 al 22 "
    "de diciembre 2013', not Tomo XXXI; /8017 is also Ruraq Maki; /8013 "
    "does not exist; /8015 verified as Tomo XXX (1938). The 1939 item's "
    "handle remains unlocated. The 2026-10-18 unquoted match stands "
    "unreproduced as a quoted match, but also unrefuted.]")

append_reg("src_anuario_1937_crl",
    " [Mop-up-212 Pass B (text research, 2026-11-09): per-page PDF text "
    "fetch CONFIRMED working (files/001.pdf = title page 'TOMO XXIX, "
    "Año 1937'; files/196.pdf = NUMERICAL index page, laws 8539-8546 "
    "with text pp. 99-105 — the volume has a numerical index before the "
    "alphabetical index). 'relojes' hit NOT located by text routes (four "
    "search formulations; the 'conservación de los relojes' query "
    "surfaced only the 1909 Ley 1065 page, so the 1937 hit is probably "
    "NOT a repeat of the 1909 relojero line). CRL full-text search "
    "(mop-211 browser4) places the hit in the main text; H/R index "
    "sections are negative. RESOLVED by live browser (mop-212 browser6, "
    "2026-11-09 10:32-10:48 UTC): the hit is Ley No. 8513, 4 March 1937 "
    "(scan 56, printed p. 56; numerical index scan 193 confirms the "
    "placement) — a Hacienda law imposing a 5% tax on sales in jewelry "
    "shops. 'relojes' occurs twice, as merchandise: Considerando, "
    "'relojes de oro y platino'; Art. 1, 'relojes de bolsillo o de "
    "pulsera de oro, platino o plata' (hyphenated 'relo- / jes' across "
    "the line break). NOT a time law. Found via HathiTrust in-text "
    "search (item mdp.35112102882208, t. 28/29, 1935/1937, Michigan "
    "copy, 'Limited — search only'), verified on CRL scan 56 at high "
    "zoom. The 1937 'relojes' question is CLOSED. The 'relojes' hit in "
    "the 1946 volume is separate work.]")

append_reg("src_mop35_pe_anuario_tomo31",
    " [Mop-up-212 Pass B (text research, 2026-11-09): the alleged 'hora "
    "oficial' match in Tomo XXXI (1939) remains UNLOCATED. The Cultura "
    "856 MB bitstream is unfetchable at the text tier (empty response "
    "2026-11-09) and the item page/handle was not surfaced by search. "
    "Most likely the 2026-10-18 match was a DSpace UNQUOTED search "
    "matching 'hora' + 'oficial' separately (both words occur constantly "
    "in the volume), or a CRL-vs-Cultura OCR difference. Needs a QUOTED "
    "'hora oficial' re-search on the Cultura item via live browser "
    "before it can be treated as a real phrase occurrence. CRL "
    "exact-phrase search is negative for 1939 (mop-211 browser4). "
    "Live-browser leg (mop-212 browser5, 2026-11-09 10:32-10:43 UTC): "
    "quoted search could NOT be run — Cultura discovery index returns "
    "zero for every query today (artifact, not evidence); the 1939 "
    "item's handle remains unlocated and /8016 was disproved (Ruraq "
    "Maki catalog, not Tomo XXXI).]")

append_reg("src_mop35_pe_bnp_hemeroteca",
    " [Mop-up-212 Pass B (text research, 2026-11-09): BNP Biblioteca "
    "Digital portal is https://bibliotecadigital.bnp.gob.pe/"
    "portal-bnp-web/#/ (DSpace, 70,000+ documents). Its El Peruano "
    "digitization covers 1826-1868 (Patrimonio Cultural, RVM 055-2019) "
    "and 1901-1921 volumes (RVM 307-2025); NO 1983-84 El Peruano issue "
    "surfaced there. The most complete El Peruano run is Editora Perú's "
    "CENDOC (physical). The 1983-84 window therefore still needs the "
    "physical BNP Sala de Hemeroteca / Editora Perú CENDOC. ADLP's "
    "Boletín Oficial starts 1996 and El Peruano's electronic edition "
    "covers legislation only from 1 Jan 2006.]")

append_reg("bne-catalogo-prensa-revistas-marcxml",
    " [Mop-up-212 browser2 (live browser, 2026-11-09 10:16-10:22 UTC): "
    "host STILL DOWN — Cloudflare Error 521 'Web server is down' on "
    "both checks: first load 10:16:43 UTC, Ray a57c10442af39675; retry "
    "after a 5-minute wait, reload 10:21:50 UTC, Ray a57c17c86f5b9675. "
    "Third consecutive failure this morning (mop-210 ~04:32 UTC Ray "
    "a57a18a6a8da8f51; mop-211 07:16 UTC Ray a57b08aaddcb98d7); the "
    "outage has now persisted at least ~5h50m. No file downloaded, no "
    "grep run. The MARCXML grep is now only a cross-check, not the sole "
    "route: Pass C resolved the Influencia-title ISSN question "
    "independently via the BNE HD title list (src_bne_hd_titlelist_"
    "fulltext) — ISSN 1888-8097 confirmed, 9943-4334 absent. Do NOT "
    "retry by curl/text fetch (403, do-not-retry); live-browser retry "
    "only after host recovery.]")

append_reg("src_mop67_tzibalnaah_coverage",
    " [Mop-up-212 (2026-11-09): Tz'ibalNaah host STILL DOWN — plain "
    "'504 Gateway Time-out' on every live-browser check (~10:18, "
    "10:23, 10:24-10:25 UTC), extending the outage first seen ~07:30 "
    "UTC to at least ~10:25 UTC, roughly 3 hours; text-fetch tier "
    "agrees (home page fetch failed, bare root timed out ~10:16 UTC; "
    "cached PDFs serve stale copies only). No La Gaceta community "
    "browse, no May/Sept 1987-88 issue checks, no 11-issue 1949-55 "
    "check could run. FAOLEX holds NO PCM-18-2006 record (two searches; "
    "FAOLEX does host Honduran gazette PDFs, so the absence is "
    "meaningful but not conclusive). Decree designation/date/gazette "
    "confirmed from a secondary compilation (1library.co mirror, "
    "license unverifiable, lead only): 'Decreto Ejecutivo No. "
    "PCM-18-2006 del 2 de mayo de 2006, Gaceta No. 30,994 del 6 de "
    "mayo de 2006 — Declarar de interés nacional el uso racional de "
    "la energía' — the summary mentions NO clock change, so whether "
    "the decree text contains the DST measure is still unattested. "
    "Secondary DST sites conflict on the 2006 dates (6 vs 7 May start) "
    "— flagged, not ingested. November 2006 repeat-change float CLOSED "
    "as unverified press float (one press search, nothing found). "
    "Retry the host after a longer interval.]")

append_reg("src_adlp_portal",
    " [Mop-up-212 browser3 (live browser, 2026-11-09 10:16-10:24 UTC): "
    "CLEAN NEGATIVE — no Ley or Decreto Ley about official time, "
    "summer time, or clock changes exists in ADLP under title search. "
    "The old starting URL https://www.congreso.gob.pe/Docs/ADLP/ "
    "returns 404; the current ADLP is the 'adlp-visor' app "
    "(https://wb2server.congreso.gob.pe/adlp-visor/#/legislacion1904, "
    "no login wall). Search is TITLE-ONLY (substring match). Results: "
    "'hora' 41 hits, 'horario' 14, 'relojes' 0, 'verano' 7 — all "
    "working-hours/overtime, school-fare hours, 'Hora de la Educación "
    "Familiar', a 09:50 minute of silence, a local holiday's hours, "
    "summer WORK schedules, or substring false positives ('Melchora', "
    "'Horacio'). Closest candidate verified in full: Decreto Ley 20230 "
    "(28/11/1973, 'SE ESTABLECE NUEVO HORARIO DE VERANO PARA REGIÓN "
    "DE LA SELVA') sets a summer WORK schedule for government workers "
    "in the Selva, effective 1 Jan 1974 — NOT a clock change. Same for "
    "DL 17372, Ley 9049, Ley 8156, Ley 7686: all working-hours "
    "measures, do not misread as DST. Target windows 1908, 1937-40, "
    "1983-84 all negative. Caveats: ADLP's date filter appears broken "
    "(not relied on); title-only search means a differently-titled law "
    "could escape; ordinary Decretos Supremos are outside ADLP scope. "
    "This CLOSES the 'DST ordered as a Ley/Decreto Ley' hypothesis "
    "(m16a-1); the decrees themselves remain findable only in El "
    "Peruano (BNP, physical).]")

append_reg("src_rebiun_bozp_protectorado_1026611563",
    " [Mop-up-212 browser4 (live browser, 2026-11-09): REBIUN searched "
    "for the Protectorado title — its centres filter listed only AECI, "
    "ICV, UCLM and UCM, and its serial record listed only CSIC "
    "(1943-1954) and Universidad Pontificia Comillas (1950-1956); none "
    "of the three OCLC-holder libraries checked this run (Hemeroteca "
    "Municipal de Madrid, MPT, MAPA) is a REBIUN member. WorldCat OCLC "
    "1026611563 third library: closed-minor (Pass C, 2026-11-09) — no "
    "genuinely new text route appeared (HathiTrust negative; KVK/Jisc/"
    "SUDOC/Google Books not re-run, negative in mop-211).]")

# ================= City note appends =================
def append_city(city_id, text):
    c = cities[city_id]
    assert "Mop-up-212" not in c.get("note", ""), city_id
    c["note"] = (c.get("note", "") + text).strip()

append_city("tegucigalpa-hn",
    " [Mop-up-212 (2026-11-09): Tz'ibalNaah DSpace host still down — "
    "HTTP 504 on every check to at least 10:25 UTC (~3h outage); the "
    "May/Sept 1987-88 La Gaceta browse and the 11-issue 1949-55 'hora "
    "oficial' check could not run. FAOLEX holds no PCM-18-2006 record. "
    "Decree designation/date/gazette confirmed from a secondary "
    "compilation only (lead-only): Decreto Ejecutivo PCM-18-2006, 2 May "
    "2006, La Gaceta No. 30,994 of 6 May 2006, 'uso racional de la "
    "energía' — the summary mentions no clock change, so the DST "
    "measure in the decree text is still unattested. Secondary sites "
    "conflict on the 2006 start (6 vs 7 May). November 2006 "
    "repeat-change float CLOSED as unverified press float.]")

append_city("lima-pe",
    " [Mop-up-212 (2026-11-09): ADLP title search is a CLEAN NEGATIVE "
    "— no Ley/Decreto Ley about official time exists (m16a-1: the 'DST "
    "ordered as a Ley' hypothesis is CLOSED); DL 20230 (1973) verified "
    "as a summer WORK schedule, not a clock change. Tomo XXIX (1937) "
    "'relojes' hit CLOSED: Ley No. 8513 (4 Mar 1937), a 5% jewelry-sales "
    "tax — 'relojes' is merchandise, not a time law. Tomo XXXI (1939) "
    "'hora oficial' match still unlocated: quoted search could not be "
    "run (Cultura discovery index broken today; handle /8016 disproved). "
    "Peru 1983-84 decree: clean negative on all fresh digital angles, "
    "and the seed has NO 1983-84 row (America/Lima jumps 1940-03-24 to "
    "1986-01-01) — a hypothesis, not a row awaiting text. BNP Digital "
    "El Peruano covers only 1826-1868 and 1901-1921; CENDOC (physical) "
    "holds the most complete run.]")

append_city("tangier-ma",
    " [Mop-up-212 (2026-11-09): BOZP 1924 no. 12 — holdings now pinned "
    "at THREE more libraries (live-browser OPAC reads): Hemeroteca "
    "Municipal de Madrid holds 1924 ONLY as no. 20 (25 Oct) — no. 12 "
    "NOT held (signatura 857-859/5); MAPA holds only 1950-1956 — 1924 "
    "NOT held (RS-0187); MPT Biblioteca Central holds 1918-1945 at "
    "range level with no issue list (signatura R. 1197) — the only "
    "remaining candidate of the three, needs an on-site check or "
    "enquiry. AECID (4H-1262) remains the confirmed physical route. "
    "BNE MARCXML still down (Cloudflare 521 twice more this morning, "
    "Rays a57c10442af39675 and a57c17c86f5b9675; outage ~5h50m).]")

append_city("tetouan-ma",
    " [Mop-up-212 (2026-11-09): BOZP 1924 no. 12 still unfound — "
    "holdings pinned at three more libraries (live-browser OPAC reads): "
    "Hemeroteca Municipal de Madrid holds 1924 ONLY as no. 20 (25 Oct) "
    "— no. 12 NOT held; MAPA holds only 1950-1956 — 1924 NOT held; MPT "
    "Biblioteca Central holds 1918-1945 at range level, no issue list "
    "(R. 1197) — the only remaining candidate, needs an on-site check "
    "or enquiry. AECID (4H-1262) remains the confirmed physical route.]")

# ================= Followups updates =================
def append_followup(fid, text):
    it = prog["followups"]["items"][fid]
    it["status"] = "worked-mop-up-212"
    it["detail"] = (it.get("detail", "") + text).strip()

append_followup("t9b-m4-spanish-protectorate",
    " [Mop-up-212, 2026-11-09: OCLC 436642705 holders RESOLVED at "
    "catalogue level (live browser): Hemeroteca Municipal de Madrid — "
    "1924 holds ONLY no. 20 (25 Oct), no. 12 NOT held (AbsysNet OPAC, "
    "signatura 857-859/5); MAPA — only 1950-1956, 1924 NOT held "
    "(RS-0187); MPT Biblioteca Central — 1918-1945 at range level, no "
    "issue list (R. 1197), the only remaining candidate of the three, "
    "needs an on-site check or enquiry. REBIUN centres: only AECI, ICV, "
    "UCLM, UCM; serial record CSIC 1943-1954, Comillas 1950-1956. ISSN "
    "Portal confirms 1888-8100 (Ministerio de Estado, 1918-1956). BNE "
    "HD title list (CC0) resolves the Influencia ISSN: 1888-8097 "
    "(10/04/1913-25/12/1918); 9943-4334 nowhere in the list; 1888-8100 "
    "has no HD full-text entry (print-only). BNE MARCXML still down "
    "(521 twice more this morning; outage ~5h50m) — grep now only a "
    "cross-check. OCLC 1026611563 third library closed-minor. BVPH 429 "
    "cooling-off continues (not retried). 1924 no. 12 still "
    "individually unconfirmed anywhere; AECID (4H-1262) remains the "
    "confirmed physical route.]")

append_followup("m45-hn-2006-decree-text",
    " [Mop-up-212, 2026-11-09: FAOLEX searched, NO PCM-18-2006 record "
    "found (two searches; FAOLEX does host Honduran gazette PDFs, so "
    "the absence is meaningful but not conclusive). Decree designation/"
    "date/gazette confirmed from a secondary compilation (1library.co "
    "mirror of a Honduran 2006 budget-matters document, license "
    "unverifiable, lead only): 'Decreto Ejecutivo No. PCM-18-2006 del "
    "2 de mayo de 2006, Gaceta No. 30,994 del 6 de mayo de 2006 — "
    "Declarar de interés nacional el uso racional de la energía'. The "
    "summary mentions NO clock change, so whether the decree text "
    "contains the DST measure is still unattested. Secondary DST sites "
    "conflict on the 2006 start (6 vs 7 May). Decree text still missing; "
    "physical leg only (ENAG Hemeroteca / Archivo Nacional / Secretaría "
    "de Gobernación; La Gaceta No. 30,994). Also try FAOLEX native "
    "search again with the PCM-18-2006 designation.]")

append_followup("m45-hn-1987-88-base",
    " [Mop-up-212, 2026-11-09: Tz'ibalNaah DSpace host STILL DOWN — "
    "HTTP 504 on every check to at least 10:25 UTC (~3h outage, first "
    "seen ~07:30 UTC); text-fetch tier agrees (home page fetch failed, "
    "bare root timed out). The May/Sept 1987-88 La Gaceta browse could "
    "not run; episodes remain unattested (NOT a tested negative). 1987 "
    "press: web-search negative only (La Tribuna / El Tiempo / La "
    "Prensa 1987 archives not indexed). November 2006 repeat-change "
    "float CLOSED as unverified press float (one press search, nothing "
    "found). Retry the host after a longer interval.]")

append_followup("m45-hn-return-to-minus6",
    " [Mop-up-212, 2026-11-09: the 11 known 1949-55 La Gaceta issues "
    "remain UNREAD — exact bitstream URLs not surfaced by search, and "
    "the Tz'ibalNaah host was down all morning (504 to at least 10:25 "
    "UTC), so no issue could be checked. Items: 1949-01-26/4195, "
    "1950-02-21/5719, 1950-03-13/3961, 1950-05-05/4794, 1950-05-24/"
    "4795, 1950-10-16/4274, 1953-02-20/6623, 1955-01-26/7448, "
    "1955-05-11/1441, 1955-05-27/4564, 1955-12-19/717. Retry via live "
    "browser once the host recovers.]")

append_followup("m16a-1",
    " [Mop-up-212, 2026-11-09: ADLP 'hora' keyword search CLOSED the "
    "'DST ordered as a Ley/Decreto Ley' hypothesis — live-browser title "
    "search on the current ADLP app (wb2server.congreso.gob.pe/"
    "adlp-visor/#/legislacion1904; old /Docs/ADLP/ URL 404s) returned a "
    "clean negative: 'hora' 41 hits, 'horario' 14, 'relojes' 0, 'verano' "
    "7 — all working-hours/vacation measures or substring false "
    "positives. Closest candidate DL 20230 (28/11/1973, 'horario de "
    "verano para la Selva') verified in full as a summer WORK schedule, "
    "not a clock change (guard recorded; same for DL 17372, Ley 9049, "
    "Ley 8156, Ley 7686). Target windows 1908, 1937-40, 1983-84 all "
    "negative. Caveats: ADLP date filter broken (not relied on); search "
    "is title-only, so a differently-titled law could escape; ordinary "
    "Decretos Supremos are outside ADLP scope. ADLP portal + user guide "
    "registered (src_adlp_portal, src_adlp_user_guide). The decrees "
    "themselves remain findable only in El Peruano (BNP, physical).]")

append_followup("m16a-2",
    " [Mop-up-212, 2026-11-09: BNP Biblioteca Digital El Peruano "
    "coverage pinned: 1826-1868 (Patrimonio Cultural, RVM 055-2019) "
    "and 1901-1921 volumes (RVM 307-2025); NO 1983-84 issue surfaced. "
    "The most complete El Peruano run is Editora Perú's CENDOC "
    "(physical). ADLP's Boletín Oficial starts 1996 and El Peruano's "
    "electronic edition covers legislation only from 1 Jan 2006 — "
    "neither helps 1983-84. All six windows (Jul-Aug 1908; Dec 1937; "
    "Mar/Aug 1938; Mar/Sep 1939; Mar 1940; Dec 1983-Apr 1984) remain "
    "physical-only at BNP Sala de Hemeroteca / Editora Perú CENDOC.]")

append_followup("m16a-4",
    " [Mop-up-212, 2026-11-09: Tomo XXIX (1937) 'relojes' hit CLOSED — "
    "it is Ley No. 8513 (4 Mar 1937), a 5% jewelry-sales tax (CRL scan "
    "56; found via HathiTrust in-text search, item mdp.35112102882208). "
    "'relojes' is merchandise, not a time law. Tomo XXXI (1939) 'hora "
    "oficial' match still unlocated: quoted search could not be run — "
    "CRL in-item search non-functional (control 'Ley' also zero) and "
    "the Cultura repository discovery index returns zero for every "
    "query today (artifact, not evidence); handle /8016 disproved "
    "(Ruraq Maki catalog, not Tomo XXXI); the 1939 item's handle "
    "remains unlocated. The 2026-10-18 unquoted match stands "
    "unreproduced as a quoted match, but also unrefuted. Next: find the "
    "Tomo XXXI handle and re-run the quoted search once the Cultura "
    "index is restored; the 1946 'relojes' hit is separate work.]")

# ================= Progress update =================
assert prog.get("current") == "mop-up-212", prog.get("current")
prog["completed"].append({
    "id": "mop-up-212",
    "date": "2026-11-09",
    "summary": (
        "Mop-up-212 (t9b-m4 remainder + Honduras + Peru decree texts) "
        "via coordinator + 3 research passes + 6 live-browser legs, all "
        "primary/PD/facts-only. 810 cities (+0), 1802 sources (+9), 0 "
        "new rows, validate 13/13, 0 merged-chain breaks. HEADLINES: "
        "CRL 820903 is COLOMBIA, not Peru — 'Memoria ... al Congreso de "
        "1935' (Garzón Nieto, Bogotá, 11 Jun 1935, anti-DST; cites Ley "
        "91 de 1914) — mop-211's Peruvian reading FALSIFIED, registry "
        "entry corrected. Peru 1937 'relojes' CLOSED: Ley 8513 (4 Mar "
        "1937), 5% jewelry-sales tax, 'relojes' as merchandise. ADLP "
        "clean negative CLOSES the 'DST as a Ley' hypothesis (m16a-1); "
        "DL 20230 (1973) verified as summer WORK schedule, not DST. "
        "BOZP holdings pinned: Hemeroteca Madrid 1924 only no. 20 "
        "(no. 12 NOT held); MAPA only 1950-1956; MPT 1918-1945 range, "
        "no issue list (R. 1197, only remaining candidate). ISSN "
        "resolved: Influencia = 1888-8097 (BNE HD list, CC0); "
        "9943-4334 nowhere; 1888-8100 no HD entry. BLOCKED: BNE "
        "MARCXML 521 twice more (outage ~5h50m); Tz'ibalNaah 504 to "
        "10:25 UTC (~3h); Cultura index broken (Tomo XXXI handle "
        "unlocated, /8016 disproved). CHANGELOG 0.253.0."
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
print("progress: mop-up-212 completed, lock cleared")
