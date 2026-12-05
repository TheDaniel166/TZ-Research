"""Mop-up-215 encoder (2026-11-09): t9b-m4 remainder (BOZP 1924 no. 12
holdings; Honduras decree texts m45-hn-1987-88-base / m45-hn-return-to-minus6 /
m45-hn-2006-decree-text; Peru decree texts m16a-1 / m16a-2 / m16a-4).

Coordinator + 3 text-research passes + 4 parent live-browser legs
(HathiTrust t.38; HathiTrust t.32; Sudan laws.moj.gov.sd; Supabase/
Leyes.HN depth leg) + 1 parent direct CRL scan read (Ley 9049 dates),
all primary/PD/facts-only.

RESULT: 0 rows. 810 cities (+0); sources 1815 -> 1819 (+4 new);
registry note appends x11; city note appends x4 (tegucigalpa-hn,
lima-pe, tangier-ma, tetouan-ma); validate 13/13; 0 merged-chain
breaks (no rows changed).

HEADLINES:
- HONDURAS: IIJ Indice Tomos I (1877-1984) and II (1985-1995) — the
  Drive downloads that FAILED in mop-214 both succeeded on a single
  curl retry and were mined in full text: Tomo II (18,834 lines,
  born-digital) has NO 1987/88 DST instrument (searched-and-absent
  at index level; the May-Sep 1987 window IS covered by cited index
  entries Nos. 25,210-25,335, which strengthens the negative); Tomo I
  (36,778 lines, OCR scan) has NO 1948-55 'hora oficial' instrument
  (searched-and-absent with an OCR caveat). Both verdicts are
  index-level, not gazette-level proof. FAOLEX index re-check: PCM-18-
  2006 zero (4th confirmation). Leyes.HN depth leg (live browser):
  the public Supabase 'law-pdfs' bucket's front-end is Leyes.HN
  (leyes.hn, 'La ley para todos', Made in Utila, Bay Islands;
  120,609 docs claimed, 3,201 La Gaceta editions); No. 30,994 (2006)
  and May-Sep 1987/88 issues (Nos. 25,210/25,270/25,335) all return
  'Edition not found' — absent from its index (caveat: the edition
  index is sparse/imperfect, so this is absence-as-indexed, not
  absolute proof). 'horario de verano' search: 30 results, all
  unrelated; 'PCM-18-2006': no instrument (closest PCM-38-2006).
  ENAG Gaceta Digital CLOSED for 2006 and 1987/88 (2011-2026 only,
  parent mop-214 leg). Remaining: FAOLEX native UI, Tz'ibalNaah
  live-browser DSpace leg, physical leg.
- PERU: 1946 'relojes' CLOSED as tax — HathiTrust t.38
  (mdp.35112102882257, live browser): 'relojes' 2 hits (pp. 253-254)
  + 'impuestos' 57 hits + 'platino' 1 hit, matching the 1937 Ley 8513
  jewelry-tax pattern; 'hora oficial'/'horario de verano' 0 hits in
  the whole volume. Exact law title/wording unreadable (search-only,
  no snippets). Tomo XXXII (1940) CLOSED for the time-law search at
  page level — HathiTrust t.32 item ID RECOVERED (mdp.35112102890516,
  544 scans, via catalog 008903550 outlink 29): 'hora oficial' 0,
  'relojes' 0, 'horario de verano' 4 pages all on p. 12-13 + index
  (Ley 9049 only). Ley 9049 DATE CORRECTION from the primary scans
  (CRL 708364 files/012-013, read directly by the parent): given by
  Congress 2 Feb 1940, promulgated 13 Feb 1940 by Prado — mop-214's
  'given 25 Jan 1940' was the PREVIOUS law's closing date on scan 012
  misattributed to 9049, and mop-211's '10 Feb 1940' is likewise
  wrong. Guard stands: Art. 4 is summer WORKING HOURS (Jan-Mar,
  Lima/Callao/coast employees), NOT a clock change. BNP digital
  library CLOSED as a route — DSpace 7 REST API census: El Peruano
  only 1839 (80 items); no newspaper issue at all dated 1983/1984.
  Cultura: Tomo XXXII absence re-confirmed; Tomo XXXVIII has no
  handle (collection ends at Tomo XXXI). Peru physical leg only now.
- BOZP 1924 no. 12: NEW top physical route — BGAT (Biblioteca General
  y Archivos de Tetuán), reported by two secondary sources to hold
  the COMPLETE BOZP run in its hemeroteca (opened 1939); onsite/
  enquiry leg needs user approval. AECID (4H-1262) remains the
  confirmed physical route; MPT (R. 1197) second. New live-OPAC legs
  identified: CCPB, Red de Bibliotecas de Defensa, REBAE/CCBAE,
  CCBIP, BNRM Encore, Cervantes Tetuán/Tánger, Archivo General de
  Ceuta. BNE Alma permalink undiscoverable at text tier (3rd
  confirmation). BVPH still 429-blocked — do NOT retry.
- SUDAN: laws.moj.gov.sd UNREACHABLE at both tiers (text-tier 403;
  live-browser certificate error NET::ERR_CERT_COMMON_NAME_INVALID).
  moj.gov.sd download centre re-verified: 43 files, no 2017/2016
  entry. Resolution 352/2017 gazette issue/date still open (low
  priority); text/instant already held.
NOT REGISTERED (with reason): none — all 4 coordinator candidates
registered (bgat + 2 IIJ tomes + Leyes.HN/Supabase mirror). The
coordinator's proposed id 'src_moj_sd_gazette' does not exist — the
laws.moj.gov.sd finding was appended to the existing
src_sd_moj_gazette instead.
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
    "bgat-bozp-complete-run": {
        "id": "bgat-bozp-complete-run",
        "title": "Biblioteca General y Archivos de Tetuán (BGAT) — Hemeroteca holds the complete Boletín Oficial del Protectorado Español run",
        "url": "https://1library.co/es/article/biblioteca-general-archivo-tetuan-papel-conservacion-difusion.12647996",
        "license": "Holding attestation only (secondary sources); no gazette text ingested. The Teimi article is read via a 1library.co mirror copy — verify against the original publication before citing.",
        "attribution": "Ahmed Teimi, Técnico en la Dirección Regional de Cultura, Región Tánger-Tetuán (article 'La Biblioteca General y Archivo de Tetuán y su papel en la conservación y difusión de la documentación del Protectorado'); corroborated by H. Hantout Seidel, 'Biblioteca General de Tetuán' (blog, 2011).",
        "note": (
            "Mop-up-215 Pass A (2026-11-09): the BGAT hemeroteca "
            "(inaugurated 1939) is reported to conserve 'la totalidad "
            "de la colección del Boletín Oficial del Protectorado "
            "Español' (Spanish and Arabic editions) — the second "
            "complete-run holder attested after AECID. BGAT is the "
            "Tetuán branch of the Bibliothèque Nationale du Royaume "
            "du Maroc (founded as Biblioteca General y Archivos 1924; "
            "renamed BNRM 2003). No online catalogue entry for the "
            "BOZP title found at text tier (BNRM Encore search "
            "negative); physical/enquiry leg needed. A 1984 catalogue "
            "of the Tetuán branch by Muhammad Abu Khubza is cited in "
            "the BNRM history."
        ),
    },
    "unah-iij-indice-gaceta-tomo-i": {
        "id": "unah-iij-indice-gaceta-tomo-i",
        "title": "Índice clasificado por materias de leyes, decretos, reglamentos y acuerdos publicados en el Diario Oficial La Gaceta, Tomo I (1877-1984)",
        "url": "https://drive.google.com/uc?export=download&id=1SXvhY6LtHl8bmFIybWTXB9rVg7vRQVOe",
        "license": "All rights reserved (Editorial Universitaria UNAH; same series treatment as Tomo IV) — consult-only finding aid; no rights statement in the extracted text of this tome; gazette numbers/titles cited as facts, no text reproduced",
        "attribution": "Universidad Nacional Autónoma de Honduras, Instituto de Investigación Jurídica",
        "note": (
            "Mop-up-215 Pass B (2026-11-09): the IIJ Indice Tomo I "
            "download that FAILED in mop-214 (empty response) "
            "succeeded on a single curl retry and was mined in full "
            "text (36,778 lines, 823 pp., OCR scan): NO 1948-55 'hora "
            "oficial' instrument — searched-and-absent at index level "
            "with an OCR caveat (scan with visible OCR noise; a 'hora "
            "oficial' entry could in principle be OCR-mangled); "
            "1949-55 entries present (gazette Nos. ~13,767-15,724). "
            "No HORA subject heading. Landing page registered as "
            "src_mop213_iij_indice_gaceta."
        ),
    },
    "unah-iij-indice-gaceta-tomo-ii": {
        "id": "unah-iij-indice-gaceta-tomo-ii",
        "title": "Índice clasificado por materias de leyes, decretos, reglamentos y acuerdos publicados en el Diario Oficial La Gaceta, Tomo II (1985-1995)",
        "url": "https://drive.google.com/uc?export=download&id=12Lc2jUD3KAe80NfGEpiH1k-J1gR7Y28q",
        "license": "All rights reserved (Editorial Universitaria UNAH; same series treatment as Tomo IV) — consult-only finding aid; no rights statement in the extracted text of this tome; gazette numbers/titles cited as facts, no text reproduced",
        "attribution": "Universidad Nacional Autónoma de Honduras, Instituto de Investigación Jurídica",
        "note": (
            "Mop-up-215 Pass B (2026-11-09): the IIJ Indice Tomo II "
            "download that FAILED in mop-214 (timeout 16:18 UTC) "
            "succeeded on a single curl retry and was mined in full "
            "text (18,834 lines, 487 pp., born-digital clean text): "
            "NO 1987/88 DST instrument — 'horario de verano'/'hora "
            "oficial'/'hora de verano'/'adelanto'/'verano' all 0; "
            "'hora' only 2 unrelated hits; no HORA subject heading. "
            "Coverage confirmed: the index cites 1987 gazette Nos. "
            "25,210-25,335 across May-Sep and 1988 Nos. 25,5xx-25,6xx, "
            "so the May-Sep 1987 window IS covered by cited entries — "
            "this strengthens the negative. Searched-and-absent at "
            "index level, not gazette-level proof. Landing page "
            "registered as src_mop213_iij_indice_gaceta."
        ),
    },
    "supabase-law-pdfs-gaceta": {
        "id": "supabase-law-pdfs-gaceta",
        "title": "Leyes.HN (leyes.hn) — La Gaceta mirror via public Supabase bucket 'law-pdfs'",
        "url": "https://leyes.hn/",
        "license": "Unknown — third-party mirror (Leyes.HN, Utila, Bay Islands, Honduras; no named owner or rights statement found); underlying texts are Honduran official gazette issues. Consult-only; never data.",
        "attribution": "Leyes.HN ('La ley para todos'; footer '© 2026 Leyes.HN — Made in Utila, Bay Islands, Honduras')",
        "note": (
            "Mop-up-215 parent live-browser depth leg (2026-11-09 "
            "19:37-19:43 UTC): the public Supabase bucket "
            "zsbahughsyqimyrqnyhz.supabase.co/storage/v1/object/"
            "public/law-pdfs/ is served by the Leyes.HN front-end "
            "(leyes.hn/gaceta/37258 'View PDF' links exactly to the "
            "bucket file 160365-20260929-37258.pdf; same pattern at "
            "/gaceta/37287). Site claims 120,609 documents indexed, "
            "3,201 La Gaceta editions. La Gaceta No. 30,994 (6 May "
            "2006) NOT reachable — leyes.hn/gaceta/30994 returns "
            "'Edition not found'; site search '30994' (82 results) "
            "only substring hits (e.g. 'Aviso No. 30994-2018'). "
            "May-Sep 1987/88 issues /25210, /25270, /25335 all "
            "'Edition not found'. 'horario de verano' search (30 "
            "results) all unrelated (curfews, alcohol hours, "
            "night-work vests); 'PCM-18-2006' (268 tokenized results) "
            "no instrument (closest PCM-38-2006). Bucket root not "
            "listable (400 InvalidKey); no file URLs guessed. CAVEAT: "
            "the Leyes.HN edition index is sparse/imperfect (3,201 "
            "editions spanning Nos. 10,000-37,287; lowest entry "
            "'Edition No. 10,000' is actually a 2013 BONO 10,000 "
            "issue) — the 404s prove absence from this front-end as "
            "indexed, not absolute proof no file exists in the bucket. "
            "Depth leg exhausted at front-end level."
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
    assert "Mop-up-215" not in reg[sid].get("note", ""), sid
    reg[sid]["note"] = (reg[sid].get("note", "") + text).strip()

append_reg("src_sd_moj_gazette",
    " [Mop-up-215 Pass A + parent live-browser leg (2026-11-09): "
    "laws.moj.gov.sd is UNREACHABLE at both tiers — text tier HTTP "
    "403 with zero indexed pages; live browser (19:17 UTC) hit a "
    "certificate error (NET::ERR_CERT_COMMON_NAME_INVALID) on "
    "https://laws.moj.gov.sd/ and blank chrome-error pages on http:// "
    "(redirects to the same broken HTTPS endpoint). Site never "
    "loaded; no search for Resolution 352/2017 possible. The "
    "moj.gov.sd download centre was re-verified this run: 43 files, "
    "gap 15 Jan 2018 straight to 15 Feb 2015 — NO 2017/2016 entry. "
    "Resolution text and instant already held since mop-199; only the "
    "Gazette issue number/date remains open (low priority). Retry "
    "laws.moj.gov.sd later (certificate may be fixed) or another "
    "source; do NOT re-run Durham/MoJ/IANA/SUNA text searches.]")

append_reg("src_moj_sd_gazette_download_centre",
    " [Mop-up-215 Pass A (2026-11-09): re-verified — still 43 files, "
    "15 Oct 2026 back to 15 Feb 2015; NO 2017 issue listed (nearest "
    "15 Jan 2018 / 15 Feb 2015). laws.moj.gov.sd (the other MoJ site) "
    "is unreachable at both tiers (text 403; live-browser certificate "
    "error) — see src_sd_moj_gazette.]")

append_reg("src_mop213_iij_indice_gaceta",
    " [Mop-up-215 Pass B (2026-11-09): Tomos I and II now mined in "
    "full — the downloads that failed in mop-214 both succeeded on a "
    "single curl retry. Tomo II (1985-1995, 18,834 lines): 1987/88 "
    "DST instrument searched-and-absent at index level (May-Sep 1987 "
    "window covered by cited entries Nos. 25,210-25,335). Tomo I "
    "(1877-1984, 36,778 lines): 1948-55 'hora oficial' instrument "
    "searched-and-absent at index level with an OCR caveat. Both "
    "verdicts are index-level, not gazette-level proof. Registered "
    "as unah-iij-indice-gaceta-tomo-i and "
    "unah-iij-indice-gaceta-tomo-ii. ENAG Gaceta Digital is CLOSED "
    "for 2006 and 1987/88 (2011-2026 only, parent mop-214 leg) — do "
    "not re-run ENAG for these targets. Remaining routes: FAOLEX "
    "native UI, Tz'ibalNaah live-browser DSpace leg, physical leg.]")

append_reg("src_mop77_1library_pcm18",
    " [Mop-up-215 Pass B + parent live-browser leg (2026-11-09): "
    "PCM-18-2006 absent from FAOLEX index (4th confirmation) and "
    "absent from IIJ Indice Tomo IV (mop-214, weak negative). NEW "
    "route checked and exhausted at front-end level: the Leyes.HN "
    "mirror (public Supabase 'law-pdfs' bucket; registered as "
    "supabase-law-pdfs-gaceta) does NOT hold La Gaceta No. 30,994 — "
    "leyes.hn/gaceta/30994 returns 'Edition not found'; site search "
    "'30994' only substring hits; 'PCM-18-2006' search no instrument "
    "(closest PCM-38-2006). Caveat: the Leyes.HN edition index is "
    "sparse/imperfect, so this is absence-as-indexed, not absolute "
    "proof. Decree text still unlocated; remaining routes: FAOLEX "
    "native (JS) search UI — live-browser leg; physical leg — La "
    "Gaceta No. 30,994 (2006-05-06) at ENAG Hemeroteca / Archivo "
    "Nacional / Secretaría de Gobernación archive.]")

append_reg("src_mop77_tzibalnaah_1988_issue",
    " [Mop-up-215 Pass B (2026-11-09): search engines DO index "
    "Tz'ibalNaah PDFs — No. 25,657 (17 Oct 1988) surfaced — but no "
    "1987 issue and no 'horario de verano' hit surfaced; the May-Sep "
    "1987/88 gazette issues themselves still need the live-browser "
    "DSpace leg (the repository holds no May-Sep issues in either "
    "year per mop-214, so this is a holdings-gap question, not a "
    "search question). IIJ Indice Tomo II (1985-1995) mined in full "
    "this run: 1987/88 DST searched-and-absent at index level (see "
    "unah-iij-indice-gaceta-tomo-ii).]")

append_reg("src_anuario_1946_crl",
    " [Mop-up-215 parent live-browser leg (2026-11-09 19:16-19:19 "
    "UTC): the 1946 'relojes' lead is CLOSED as a time law — "
    "HathiTrust t.38 (mdp.35112102882257, 'Limited - search only', "
    "414 scans): 'relojes' 2 hits (pp. 253-254) + 'impuestos' 57 hits "
    "(incl. p. 253) + 'platino' 1 hit (p. 254, 3 terms) — the same "
    "vocabulary pattern as the 1937 Ley 8513 jewelry-sales tax "
    "('relojes de oro y platino'); 'hora oficial' and 'horario de "
    "verano' 0 hits in the whole volume. Probable-grade tax law; the "
    "exact law title/wording on pp. 253-254 is unreadable from this "
    "item (search-only, no snippets) — would need a library copy or "
    "another source to name it. Optional parallel leg: Google Books "
    "Volumen 38 (1946), id Y9wqAQAAMAAJ, snippet search for "
    "'relojes'. The alphabetical-index R-section stays exhausted "
    "(scans 596-601, no 'Relojes' headword).]")

append_reg("src_mop35_pe_anuario_tomo31",
    " [Mop-up-215 Pass C (2026-11-09): Cultura Tomo XXXII (1940) "
    "absence re-confirmed; Tomo XXXVIII (1946) has NO Cultura handle "
    "— the collection ends at Tomo XXXI. BNP digital library census "
    "(DSpace 7 REST API): El Peruano only 1839 (80 items); no "
    "target-year issue; no newspaper issue at all dated 1983/1984 — "
    "the live-browser BNP leg is CLOSED. CORRECTION to the mop-214 "
    "note above: Ley 9049 was given by Congress 2 Feb 1940, NOT 25 "
    "Jan 1940 — the 'veinticinco días del mes de enero' on CRL "
    "708364 scan 012 closes the PREVIOUS law and was misattributed "
    "to 9049 (parent direct read of scans 012-013, 2026-11-09); "
    "promulgated 13 Feb 1940 by Prado. See src_anuario_1940_crl.]")

append_reg("src_anuario_1940_crl",
    " [Mop-up-215 parent legs (2026-11-09): HathiTrust t.32 item ID "
    "RECOVERED — mdp.35112102890516 (544 scans, via catalog 008903550 "
    "outlink 29); in-text search: 'hora oficial' 0, 'relojes' 0, "
    "'horario de verano' 4 pages all on p. 12-13 + index (Ley 9049 "
    "only) — NO separate DST provision. Tomo XXXII CLOSED for the "
    "time-law search at page level (minor loose end: 'horario' hits "
    "on pp. 375/388 not pursued — likely work-schedule material). "
    "DATE CORRECTION to the mop-214 note above: Ley 9049 was given "
    "by Congress 2 Feb 1940 and promulgated 13 Feb 1940 (parent "
    "direct read of CRL scans 012-013, 2026-11-09: scan 013 'Dada en "
    "la Sala de Sesiones del Congreso, en Lima, a los dos días del "
    "mes de febrero de mil novecientos cuarenta' and 'Dado en la Casa "
    "de Gobierno, en Lima, a los trece días del mes de febrero de mil "
    "novecientos cuarenta. MANUEL PRADO'). The mop-214 'given 25 Jan "
    "1940' is WRONG — the 'veinticinco días del mes de enero' on "
    "scan 012 closes the PREVIOUS law (signatures E. Montagne / "
    "Carlos Sayán Alvarez); mop-211's '10 Feb 1940' is likewise "
    "wrong. The guard stands: Art. 4 is summer WORKING HOURS "
    "(Jan-Mar, Lima/Callao/coast employees), NOT a clock change.]")

append_reg("src_mop35_pe_bnp_hemeroteca",
    " [Mop-up-215 Pass C (2026-11-09): BNP digital library upgraded "
    "from weak to STRONG negative via the DSpace 7 REST API "
    "(n1bibliotecadigital.bnp.gob.pe/server/api — note: the API lives "
    "on the n1 host; this entry cites an n2 collection URL, parallel "
    "front-ends of the same repository): full census of 2,387 "
    "Periódico-type hits for 'El Peruano' — exactly 80 items titled "
    "'El Peruano', ALL issued 1839; per-window: 1908 only 'Minerva "
    "peruana' (1808); 1937 only 'El Comercio' 24 Oct 1937; 1938/1940/"
    "1983/1984 zero; 1939 only 'El Vijía de Tumbes' (1839). The "
    "repository holds NO newspaper issue at all dated 1983 or 1984. "
    "Live-browser BNP digital search leg CLOSED — do not spend one. "
    "Physical leg only now (BNP Sala de Hemeroteca, San Borja / "
    "CENDOC).]")

append_reg("hathitrust-adlp-008903550",
    " [Mop-up-215 parent live-browser legs (2026-11-09): item IDs now "
    "known — t.32 (1940) = mdp.35112102890516 (544 scans, via "
    "catalog outlink 29); t.38 (1946) = mdp.35112102882257 (414 "
    "scans). t.32 in-text search: 'hora oficial' 0, 'relojes' 0, "
    "'horario de verano' 4 pages (p. 12-13 + index, Ley 9049 only) — "
    "CLOSED at page level. t.38 in-text search: 'relojes' 2 hits "
    "(pp. 253-254) + 'impuestos' + 'platino' — tax/merchandise, NOT "
    "a time law; 'hora oficial'/'horario de verano' 0 in the whole "
    "volume — CLOSED. Both items 'Limited - search only' (page "
    "numbers + match counts, no snippets).]")

append_reg("src_hathitrust_anuario_t38",
    " [Mop-up-215 parent live-browser leg (2026-11-09 19:16-19:19 "
    "UTC): in-text search run — 'relojes' 2 hits (scan 259 = p. 253, "
    "1 term; scan 260 = p. 254, 1 term); 'reloj' 0; 'hora oficial' 0; "
    "'horario de verano' 0; 'impuestos' 57 hits (incl. p. 253); "
    "'platino' 1 hit (scan 260 = p. 254, 3 terms). The 1946 "
    "'relojes' hit is a tax/merchandise law (same pattern as 1937 "
    "Ley 8513), NOT a time law. Exact law title/wording on pp. "
    "253-254 unreadable (search-only, no snippets).]")

# ================= City note appends =================
def append_city(city_id, text):
    c = cities[city_id]
    assert "Mop-up-215" not in c.get("note", ""), city_id
    c["note"] = (c.get("note", "") + text).strip()

append_city("tegucigalpa-hn",
    " [Mop-up-215 (2026-11-09): IIJ Indice Tomos I (1877-1984) and II "
    "(1985-1995) mined in full text after the mop-214 download "
    "failures cleared on retry — Tomo II: NO 1987/88 DST instrument "
    "(searched-and-absent at index level; May-Sep 1987 window covered "
    "by cited entries Nos. 25,210-25,335); Tomo I: NO 1948-55 'hora "
    "oficial' instrument (searched-and-absent, OCR caveat). Leyes.HN "
    "depth leg (live browser): the Supabase 'law-pdfs' mirror's "
    "front-end is Leyes.HN (leyes.hn); No. 30,994 (2006) and May-Sep "
    "1987/88 issues all 'Edition not found' — absent from its index "
    "(sparse-index caveat). ENAG Gaceta Digital CLOSED for 2006 and "
    "1987/88 (2011-2026 only). Remaining routes: FAOLEX native UI, "
    "Tz'ibalNaah live-browser DSpace leg, physical leg. Bracket "
    "(1947-11-25, 2006-05-06] for the -5:30->-6 return stands.]")

append_city("lima-pe",
    " [Mop-up-215 (2026-11-09): 1946 'relojes' CLOSED as tax — "
    "HathiTrust t.38 (mdp.35112102882257): 'relojes' pp. 253-254 + "
    "'impuestos' + 'platino' (1937 Ley 8513 pattern); 'hora oficial'/"
    "'horario de verano' 0 in the whole volume. Tomo XXXII (1940) "
    "CLOSED at page level — HathiTrust t.32 item ID recovered "
    "(mdp.35112102890516): 'hora oficial'/'relojes' 0; 'horario de "
    "verano' only p. 12-13 + index (Ley 9049). Ley 9049 DATE "
    "CORRECTION (CRL scans 012-013 read directly): given by Congress "
    "2 Feb 1940, promulgated 13 Feb 1940 by Prado — mop-214's '25 Jan "
    "1940' was the previous law's closing date; mop-211's '10 Feb "
    "1940' also wrong. Guard stands: summer working hours, NOT DST. "
    "BNP digital library CLOSED as a route (DSpace census: El Peruano "
    "only 1839; no 1983/84 newspaper at all). Peru physical leg only "
    "now (BNP Sala de Hemeroteca / CENDOC).]")

append_city("tangier-ma",
    " [Mop-up-215 (2026-11-09): NEW top physical route for BOZP 1924 "
    "no. 12 — BGAT (Biblioteca General y Archivos de Tetuán), "
    "reported by two secondary sources to hold the COMPLETE BOZP run "
    "in its hemeroteca (opened 1939); onsite consultation or "
    "scan/copy request in Tetuán (enquiry needs user approval). AECID "
    "(4H-1262) remains the confirmed physical route; MPT (R. 1197) "
    "second. New live-OPAC legs identified: CCPB, Red de Bibliotecas "
    "de Defensa, REBAE/CCBAE, CCBIP, BNRM Encore, Cervantes "
    "Tetuán/Tánger, Archivo General de Ceuta. BNE Alma permalink "
    "undiscoverable at text tier (3rd confirmation). BVPH still "
    "429-blocked — do NOT retry.]")

append_city("tetouan-ma",
    " [Mop-up-215 (2026-11-09): NEW top physical route for BOZP 1924 "
    "no. 12 — BGAT (Biblioteca General y Archivos de Tetuán), "
    "reported by two secondary sources to hold the COMPLETE BOZP run "
    "in its hemeroteca (opened 1939); onsite consultation or "
    "scan/copy request in Tetuán (enquiry needs user approval). AECID "
    "(4H-1262) remains the confirmed physical route; MPT (R. 1197) "
    "second. New live-OPAC legs identified: CCPB, Red de Bibliotecas "
    "de Defensa, REBAE/CCBAE, CCBIP, BNRM Encore, Cervantes "
    "Tetuán/Tánger, Archivo General de Ceuta. BNE Alma permalink "
    "undiscoverable at text tier (3rd confirmation). BVPH still "
    "429-blocked — do NOT retry.]")

# ================= Followups updates =================
def append_followup(fid, text):
    it = prog["followups"]["items"][fid]
    assert it["status"] != "worked-mop-up-215", fid
    it["status"] = "worked-mop-up-215"
    it["detail"] = (it.get("detail", "") + text).strip()

append_followup("t9b-m4-spanish-protectorate",
    " [Mop-up-215, 2026-11-09: NEW top physical route — BGAT "
    "(Biblioteca General y Archivos de Tetuán), reported by two "
    "secondary sources to hold the COMPLETE BOZP run in its hemeroteca "
    "(opened 1939); registered as bgat-bozp-complete-run. AECID "
    "(4H-1262) remains the confirmed physical route; MPT (R. 1197) "
    "second. New live-OPAC legs identified: CCPB (text fetch failed, "
    "network error), Red de Bibliotecas de Defensa, REBAE/CCBAE, "
    "CCBIP, BNRM Encore, Cervantes Tetuán/Tánger, Archivo General de "
    "Ceuta, plus the mop-214 set (BIBLESPAGE done; REBIUN, CCUC, "
    "CSIC, SUDOC, KVK, Jisc, WorldCat OCLC 1026611563, ISSN Portal). "
    "BNE Alma permalink undiscoverable at text tier (3rd confirmation). "
    "BVPH 429 cooling-off continues (not retried). 1924 no. 12 still "
    "individually unconfirmed anywhere; next step is an on-site check "
    "or enquiry (approval needed).]")

append_followup("m45-hn-2006-decree-text",
    " [Mop-up-215, 2026-11-09: PCM-18-2006 absent from FAOLEX index "
    "(4th confirmation) and from IIJ Indice Tomo IV (mop-214, weak "
    "negative). NEW route checked and exhausted at front-end level: "
    "the Leyes.HN mirror (public Supabase 'law-pdfs' bucket; "
    "registered as supabase-law-pdfs-gaceta) does NOT hold La Gaceta "
    "No. 30,994 — leyes.hn/gaceta/30994 returns 'Edition not found'; "
    "site search '30994' only substring hits; 'PCM-18-2006' search no "
    "instrument (closest PCM-38-2006). Caveat: the Leyes.HN edition "
    "index is sparse/imperfect, so this is absence-as-indexed. ENAG "
    "Gaceta Digital CLOSED for 2006 (2011-2026 only). Decree text "
    "still unlocated; remaining routes: FAOLEX native (JS) search UI "
    "— live-browser leg; physical leg — La Gaceta No. 30,994 "
    "(2006-05-06) at ENAG Hemeroteca / Archivo Nacional / Secretaría "
    "de Gobernación archive.]")

append_followup("m45-hn-1987-88-base",
    " [Mop-up-215, 2026-11-09: IIJ Indice Tomo II (1985-1995) mined "
    "in full text after the mop-214 download failure cleared on a "
    "single curl retry (18,834 lines, born-digital): NO 1987/88 DST "
    "instrument — 'horario de verano'/'hora oficial'/'hora de verano'/"
    "'adelanto'/'verano' all 0; the May-Sep 1987 window IS covered by "
    "cited index entries (Nos. 25,210-25,335), which strengthens the "
    "negative. Searched-and-absent at INDEX level, not gazette-level "
    "proof. Leyes.HN depth leg (live browser): May-Sep 1987/88 "
    "issues (Nos. 25,210/25,270/25,335) all 'Edition not found' — "
    "absent from its index (sparse-index caveat). ENAG Gaceta Digital "
    "CLOSED for 1987/88 (2011-2026 only). The 1987/88 DST episodes "
    "remain unattested (Wikipedia-mirror lead only). Remaining routes: "
    "Tz'ibalNaah live-browser DSpace leg (repository holds no May-Sep "
    "issues in either year per mop-214 — holdings gap), Erandique "
    "Hemeroteca Virtual navigation leg, physical/scanned collection.]")

append_followup("m45-hn-return-to-minus6",
    " [Mop-up-215, 2026-11-09: IIJ Indice Tomo I (1877-1984) mined "
    "in full text after the mop-214 download failure cleared on a "
    "single curl retry (36,778 lines, OCR scan): NO 1948-55 'hora "
    "oficial' instrument — searched-and-absent at index level WITH an "
    "OCR caveat (visible OCR noise; an entry could in principle be "
    "OCR-mangled). 1949-55 entries present (gazette Nos. "
    "~13,767-15,724). The 11 known 1949-55 Tz'ibalNaah issues were "
    "confirmed in mop-214 (first-page contents of the four May issues "
    "checked, no time item; image-only limitation). Remaining routes: "
    "the 11 issues via live browser (interior pages), Google Books "
    "1948/1954 full-view editions, Supabase/Leyes.HN depth leg for "
    "1948-55 (untested for those years). Bracket (1947-11-25, "
    "2006-05-06] stands.]")

append_followup("m16a-1",
    " [Mop-up-215, 2026-11-09: no change to the CLOSED status (ADLP "
    "clean negative, mop-212). Supporting: Ley 9049 dates CORRECTED "
    "against the primary scans (CRL 708364 files/012-013, read "
    "directly): given by Congress 2 Feb 1940, promulgated 13 Feb 1940 "
    "— mop-214's '25 Jan 1940' was the previous law's closing date "
    "misattributed to 9049; mop-211's '10 Feb 1940' also wrong. The "
    "guard (summer working hours, NOT DST) is unaffected. The decrees "
    "themselves (if any) remain findable only in El Peruano (BNP, "
    "physical).]")

append_followup("m16a-2",
    " [Mop-up-215, 2026-11-09: Tomo XXXII (1940) CLOSED for the "
    "time-law search at page level — HathiTrust t.32 item ID recovered "
    "(mdp.35112102890516, 544 scans, via catalog 008903550 outlink "
    "29): 'hora oficial' 0, 'relojes' 0, 'horario de verano' 4 pages "
    "all on p. 12-13 + index (Ley 9049 only); NO separate DST "
    "provision. Minor loose end: 'horario' hits on pp. 375/388 not "
    "pursued (likely work-schedule material). Ley 9049 DATE CORRECTION "
    "from the primary scans (CRL 708364 files/012-013, read directly "
    "by the parent): given by Congress 2 Feb 1940, promulgated 13 Feb "
    "1940 by Prado — mop-214's 'given 25 Jan 1940' was the PREVIOUS "
    "law's closing date on scan 012; mop-211's '10 Feb 1940' also "
    "wrong. Guard stands: Art. 4 summer working hours Jan-Mar, NOT "
    "DST. BNP digital library CLOSED as a route (DSpace census: El "
    "Peruano only 1839; no newspaper issue at all dated 1983/1984). "
    "All six El Peruano windows remain physical-only at BNP Sala de "
    "Hemeroteca / Editora Perú CENDOC.]")

append_followup("m16a-4",
    " [Mop-up-215, 2026-11-09: the 1946 'relojes' lead is CLOSED as a "
    "time law — HathiTrust t.38 in-text search (mdp.35112102882257, "
    "live browser, 19:16-19:19 UTC): 'relojes' 2 hits (pp. 253-254) + "
    "'impuestos' 57 hits + 'platino' 1 hit, matching the 1937 Ley "
    "8513 jewelry-tax pattern; 'hora oficial'/'horario de verano' 0 "
    "hits in the whole volume. Probable-grade tax law; the exact law "
    "title/wording on pp. 253-254 is unreadable (search-only, no "
    "snippets) — would need a library copy or another source to name "
    "it. Optional parallel leg: Google Books Volumen 38 (1946), id "
    "Y9wqAQAAMAAJ, snippet search for 'relojes'. The 1937 hit stays "
    "CLOSED (Ley 8513, jewelry tax).]")

prog["followups"]["date"] = "2026-11-09"
prog["followups"]["pass"] = "mop-up-215"

# ================= Progress update =================
cur = prog.get("current")
assert isinstance(cur, dict) and cur.get("id") == "mop-up-215", cur
prog["completed"].append({
    "id": "mop-up-215",
    "date": "2026-11-09",
    "summary": (
        "Mop-up-215 (t9b-m4 remainder + Honduras + Peru decree texts) "
        "via coordinator + 3 research passes + 4 parent live-browser "
        "legs + 1 parent direct CRL scan read, all primary/PD/facts-"
        "only. 810 cities (+0), 1819 sources (+4), 0 new rows, "
        "validate 13/13, 0 merged-chain breaks. HEADLINES: Honduras "
        "IIJ Tomos I/II mined in full after mop-214 download failures "
        "cleared on retry — Tomo II: NO 1987/88 DST (searched-and-"
        "absent, May-Sep 1987 window covered by cited entries); Tomo "
        "I: NO 1948-55 hora oficial (searched-and-absent, OCR caveat). "
        "Leyes.HN depth leg: Supabase 'law-pdfs' front-end identified "
        "(leyes.hn); No. 30,994 and May-Sep 1987/88 issues all "
        "'Edition not found' (sparse-index caveat). ENAG CLOSED for "
        "2006/1987-88 (2011-2026 only). PERU: 1946 'relojes' CLOSED as "
        "tax (HathiTrust t.38 pp. 253-254, impuestos+platino pattern); "
        "Tomo XXXII CLOSED at page level (t.32 item ID mdp."
        "35112102890516 recovered); Ley 9049 DATE CORRECTED (given 2 "
        "Feb 1940, promulgated 13 Feb 1940 — mop-214's '25 Jan' was "
        "the previous law's date); BNP digital CLOSED (DSpace census: "
        "El Peruano only 1839; no 1983/84 newspaper at all). BOZP "
        "1924 no. 12: NEW top physical route BGAT Tetuán (complete "
        "run reported); AECID still confirmed. SUDAN: laws.moj.gov.sd "
        "unreachable at both tiers (text 403; live-browser cert "
        "error); Res. 352/2017 gazette issue/date still open (low "
        "priority). CHANGELOG 0.256.0."
    ),
})
prog["current"] = None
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
print("progress: mop-up-215 completed, lock cleared")
