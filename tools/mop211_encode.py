"""Mop-up-211 encoder (2026-11-09): t9b-m4 item 7 (REBIUN/Alma/WorldCat
loose ends) + Honduras decree texts (m45) + Peru decree texts (m16a).

Coordinator + 3 text-research passes + 4 live-browser legs run by the
parent (BNE MARCXML; Alma/WorldCat; Honduras DSpace; Peru CRL).

RESULT: 0 rows (no decree text, number, or date located for any target
window). 810 cities (+0); sources 1787 -> 1793 (+6 new); registry note
appends x9; city note appends x3 (tangier-ma, tegucigalpa-hn, lima-pe);
validate 13/13; 0 merged-chain breaks (no rows changed).

HEADLINE: BOZP 1924 confirmed at RANGE level at TWO more libraries —
Biblioteca de Catalunya (Alma 991015739019706706, 'Fons a la BC:
7,1918-17,1929') and BNE Z/1153 (Alma 991059307869708606, 'Existencias:
1918-1956'); issue no. 12 (~25 June 1924) still not individually
confirmed anywhere; AECID (4H-1262) remains the confirmed physical
route. UPO Alma DNS failure cleared (eureka.upo.es); both UPO docids
are duplicate records for the same 1913-1918 Influencia holding. UCM
holds only the Influencia title, 1913 (1914 n.29).
Peru Ley 9049 (1940) identified as summer WORKING HOURS, not a clock
advance — guard against future misreading as DST.
CRL record correction: the 1937 Anuario is record 708361, NOT 710935
(a Chilean bulletin); src_anuario_1937_crl is registered against the
correct record.
Bank correction: PUCP Instituto Riva-Agüero holds only the 1811-1812
'El Peruano', not the Diario Oficial — BNP Sala de Hemeroteca is the
only confirmed physical venue for the El Peruano windows.
BLOCKED: BNE MARCXML Cloudflare Error 521 twice this morning (origin
host down, not a transient blip); Tz'ibalNaah DSpace HTTP 504 (host
down) — the Honduras 1987 browse could not run; BVPH 429 cooling-off
continues (not retried this run).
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
    "src_gbooks_bozp_1913_0xkv": {
        "id": "src_gbooks_bozp_1913_0xkv",
        "title": "Boletín oficial de la Zona de Influencia Española en Marruecos (1913) — Google Books full-view scan, volume 0XkvAAAAIAAJ",
        "url": "https://books.google.com/books?id=0XkvAAAAIAAJ",
        "license": "Google Books scan of a 1913 public-domain volume; facts extracted only (no data ingestion).",
        "attribution": "Google Books (scan).",
        "note": (
            "Third distinct Google Books scan of the 1913 Influencia "
            "volume surfaced by search 2026-11-09 (126 pages), distinct "
            "from registered TCRXAAAAMAAJ (src_gbooks_bozp_1913) and "
            "Princeton PrxMAAAAYAAJ noted there; registry grep confirms "
            "0XkvAAAAIAAJ was absent. Low value: 1913-only, Influencia "
            "title ended 1918, no 1924 relevance — registered only so "
            "it is not re-discovered. No Protectorado volume was found "
            "on Google Books. (Mop-up-211 Pass A.)"
        ),
    },
    "src_mop211_thorsen_dst_map_2000": {
        "id": "src_mop211_thorsen_dst_map_2000",
        "title": "Steffen Thorsen / WorldTimeZone.com — Daylight Saving Time of the World by country in 2000 (map table), Honduras row",
        "url": "https://www.worldtimezone.com/daylight-saving-time-map-2000.html",
        "license": "Proprietary compilation (worldtimezone.com / Steffen Thorsen); RESEARCH LEAD ONLY — facts extracted only, no data ingested. Page states map 'may not be used or reproduced without permission or credit to WorldTimeZone.com'.",
        "attribution": "Steffen Thorsen / WorldTimeZone.com.",
        "note": (
            "Mop-up-211 (2026-11-09): re-fetched verbatim. Honduras "
            "row: 'Honduras: Tegucigalpa | 1987 | 2000-No | +1:00 | "
            "DST in 1987-1988, 2006 | No'. Corroborates existence of "
            "1987-88 +1:00 episodes only; gives no dates, no base "
            "offset, no decree. The 1990 map (same site) carries the "
            "identical Honduras row and was also re-fetched verbatim "
            "2026-11-09."
        ),
    },
    "src_anuario_1940_crl": {
        "id": "src_anuario_1940_crl",
        "title": "Anuario de la Legislación Peruana, Tomo XXXII (1940) — CRL scan",
        "url": "https://digitalcollections.crl.edu/record/708364",
        "license": "CRL digital collections (public access, OCR'd per-page PDFs)",
        "attribution": "Center for Research Libraries",
        "note": (
            "CORRECTS the mop35 note on src_mop35_pe_anuario_tomo31: "
            "'No Tomo XXXII (1940) exists' applies to the Ministerio "
            "de Cultura collection (Tomos I-XXXI) only — CRL holds "
            "Tomo XXXII as record 708364 (531 scans; Ley 9080, 24 Apr "
            "1940, verified from surfaced pages). [Mop-up-211 browser4 "
            "(live browser, 2026-11-09): Ley 9049 found — alphabetical "
            "index scan 494, p. LXXII: 'Horario de Verano — Concediendo "
            "ese goce a todos los empleados públicos y particulares — "
            "Ley Nº 9049'; law text printed pp. 12-13: summer WORKING "
            "HOURS (January, February, March) for public/private "
            "employees of Lima, Callao and other coastal cities "
            "(Art. 4), with a three-and-a-half-hour midday interval "
            "(Art. 5); Congress, Lima, 10 February 1940; promulgated "
            "13 February 1940 by Manuel Prado. NOT a clock advance — "
            "no advancing of clocks in Articles 1-10 as read. Do not "
            "mistake Ley 9049 for DST. No 'Hora' or 'Hora oficial' "
            "entry in the 1940 H section (scans 493-495, pp. "
            "LXXI-LXXIII). The March-dated law on printed p. 26 is "
            "unrelated Ley Nº 9069 (Sociedad de Beneficencia Pública "
            "de Yauyos). Relevant to the Mar 1940 Peru window.]"
        ),
    },
    "src_anuario_1939_crl": {
        "id": "src_anuario_1939_crl",
        "title": "Anuario de la Legislación Peruana, Tomo XXXI (1939) — CRL scan",
        "url": "https://digitalcollections.crl.edu/record/708363",
        "license": "CRL digital collections (public access, OCR'd per-page PDFs)",
        "attribution": "Center for Research Libraries",
        "note": (
            "Accessible alternative to the Cultura repository copy "
            "(src_mop35_pe_anuario_tomo31). [Mop-up-211 browser4 (live "
            "browser, 2026-11-09): the alleged 'hora oficial' match "
            "was NOT verified in the CRL copy — alphabetical H section "
            "(scans 659-662, index pp. LXXVI-LXXIX) read in full: no "
            "'Hora', 'Hora oficial' or 'Horario'; A section (scans "
            "620-622, pp. XXXVII-XXXIX) has no 'Adelanto'. CRL "
            "full-text search confirms the negative: exact 'hora "
            "oficial' matches only the 1909 Anuario (record 708358), "
            "not 1939; 'relojes' occurs only in the 1946, 1937 and "
            "1909 Anuarios; exact 'adelanto de los relojes' matches "
            "no Anuario at all. The Ministerio de Cultura match could "
            "not be located to a page or decree number — most likely "
            "a CRL OCR difference or a passing mention not indexed. "
            "Next step is per-page PDF text extraction, not the live "
            "viewer. Relevant to the Mar/Sep 1939 Peru windows.]"
        ),
    },
    "src_anuario_1937_crl": {
        "id": "src_anuario_1937_crl",
        "title": "Anuario de la Legislación Peruana, Tomo XXIX (1937) — CRL scan",
        "url": "https://digitalcollections.crl.edu/record/708361",
        "license": "CRL digital collections (public access, OCR'd per-page PDFs)",
        "attribution": "Center for Research Libraries",
        "note": (
            "Accessible alternative to the Cultura repository copy "
            "(src_anuario_1937_cultura). RECORD CORRECTION (mop-211 "
            "browser4, 2026-11-09): CRL record 710935 is NOT the 1937 "
            "Anuario — it is 'Boletin de leyes y decretos del "
            "gobierno', Chile, 1938, Book 107 (Nov/Dec 1938). The "
            "correct Anuario Tomo XXIX (1937) is CRL record 708361, "
            "Book 29, 225 scans; this entry's URL points at 708361. "
            "Live-browser read of the 708361 alphabetical index (H "
            "section scans 214-215, pp. XXV-XXVI; R section scans "
            "222-223, pp. XXXIII-XXXIV): no 'Hora', 'Horario', "
            "'Adelanto' or 'Relojes' entry. CRL full-text search "
            "shows 'relojes' DOES occur somewhere in the 1937 main "
            "text (one of only three Anuario volumes containing it); "
            "exact page not located in this leg. Relevant to the Dec "
            "1937 Peru window. Earlier notes citing record 710935 for "
            "the 1937 Anuario (incl. the mop-211 Pass C proposal) are "
            "superseded by this correction."
        ),
    },
    "src_crl_memoria_rree_relojes": {
        "id": "src_crl_memoria_rree_relojes",
        "title": "Memoria del Ministro de Relaciones Exteriores (Peru), 'El adelanto de los relojes', p.457 — CRL scan, record 820903",
        "url": "https://digitalcollections.crl.edu/record/820903/files/00000475.pdf",
        "license": "CRL digital collections (public access)",
        "attribution": "Peru, Ministerio de Relaciones Exteriores (via CRL)",
        "note": (
            "YEAR UNIDENTIFIED (post-1923; text cites the 1923 French "
            "DST amendment, so the Memoria is 1923 or later). "
            "Peruvian official essay describing French DST (in force "
            "since 1916) and implying Peru had none ('Aquí donde no "
            "existen esos problemas del obrero...'). Negative-context "
            "evidence for the pre-1938 period, not a decree text. "
            "Volume year needs identification via the CRL record page "
            "(live browser) or WorldCat before this is cited as dated "
            "evidence. Added 2026-11-09 (mop211-C)."
        ),
    },
}

for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    assert entry["title"] and entry["url"] and entry["license"], sid
    reg[sid] = entry

# ================= City note appends =================
def append_city(city_id, text):
    c = cities[city_id]
    assert "Mop-up-211" not in c.get("note", ""), city_id
    c["note"] = (c.get("note", "") + text).strip()

append_city("tangier-ma", (
    " [Mop-up-211 (2026-11-09): BOZP 1924 no. 12 — two MORE physical "
    "routes confirmed at RANGE level by live-browser Alma reads: "
    "Biblioteca de Catalunya, Protectorado title (Alma "
    "991015739019706706), 'Fons a la BC: 7,1918-17,1929' (includes "
    "1924); BNE, Protectorado title (Alma 991059307869708606, Z/1153), "
    "'Existencias: 1918-1956' (includes 1924; ISSN 1888-8100 "
    "confirmed, against Mora's 9943-4342). Neither is issue-level, so "
    "no. 12 (~25 June 1924) is still not individually confirmed at "
    "either library; AECID (4H-1262, Fondos '1923-1924' unbracketed) "
    "remains the confirmed route. UPO Alma links now resolve "
    "(eureka.upo.es; the mop-210 DNS failure cleared) — both docids "
    "are duplicate records for the same 1913-1918 Influencia holding. "
    "UCM holds only the Influencia title, 1913 (1914 n.29), call "
    "FSPP0076 — no 1924. BVPH was NOT retried this run (HTTP 429, "
    "fifth consecutive run; weeks-long cooling-off). BNE MARCXML: "
    "live-browser retry hit Cloudflare Error 521 again (Ray "
    "a57b08aaddcb98d7, 07:16 UTC) — second 521 this morning; the BNE "
    "origin host was down all morning.]"
))
append_city("tegucigalpa-hn", (
    " [Mop-up-211 (2026-11-09): Honduras 2006 DST decree full text "
    "(PCM-18-2006) still unlocated: Tz'ibalNaah holds no May/June "
    "2006 La Gaceta issues (mop67 audit stands; 20060828.pdf OCR "
    "re-read, no 18-2006); target issue is La Gaceta No. 30,994 "
    "(2006-05-06) — physical Hemeroteca/ENAG leg needed. 1987/88 DST "
    "episodes still unattested: Thorsen's tables (re-fetched verbatim, "
    "lead only) corroborate 1987-88 +1:00 episodes but give no dates, "
    "base, or decree; La Gaceta No. 25,406 (1987-12-18) read clean; "
    "numbering brackets recovered (May 1987 approx. Nos. 25,210-25,235; "
    "Sept approx. 25,310-25,335). Tz'ibalNaah DSpace host was DOWN "
    "during this run's live-browser leg (504 Gateway Time-out, "
    "02:32-02:46 EST, incl. the known-readable 1987-12-18 PDF) — the "
    "1987 browse could not run; retry after host recovery. El Heraldo "
    "Aug-2006 also floats a repeat change from November 2006 + a "
    "Central American ministers' meeting — unverified press float, no "
    "decree.]"
))
append_city("lima-pe", (
    " [Mop-up-211 (2026-11-09): Peru — Ley 9049 (1940) is summer "
    "WORKING HOURS, not a clock advance: 'Establécese el horario de "
    "verano durante los meses de enero, febrero y marzo, para los "
    "empleados públicos y particulares de Lima, Callao y demás "
    "ciudades de la Costa' (Congress 10 Feb 1940, promulgated 13 Feb "
    "1940 by Prado); do not mistake it for DST. Anuario "
    "index/full-text negatives this run: 1939 'hora oficial' match "
    "NOT verified in the CRL copy (H section read in full; full-text "
    "'hora oficial' matches only the 1909 Anuario); 1938 (Tomo XXX) "
    "no 'Hora'/'Horario'/'Adelanto', full-text finds neither 'relojes' "
    "nor 'horario'; 1937 (Tomo XXIX, CRL record 708361 — record "
    "710935 cited in earlier notes is a Chilean bulletin, not the "
    "Anuario) index negative, though 'relojes' occurs somewhere in "
    "the main text (page unlocated). Caveat: Anuario indexes list "
    "Leyes only — a Decreto Supremo changing the clocks would not "
    "appear. The decrees themselves remain findable only in El "
    "Peruano (BNP Sala de Hemeroteca, physical, in-room only; PUCP "
    "IRA holds only the 1811-1812 paper, not the Diario Oficial).]"
))

# ================= Registry note appends =================
def append_reg(sid, text):
    assert sid in reg, sid
    assert "Mop-up-211" not in reg[sid].get("note", ""), sid
    reg[sid]["note"] = reg[sid].get("note", "") + text

append_reg("src_rebiun_bozp_influencia_1026619615", (
    " [Mop-up-211 Pass A (text, 2026-11-09): BC Alma link 1 (docid "
    "991015738719706706) text fetch FAILED with HTTP 403 access denied "
    "on the exact URL "
    "https://explora.bnc.cat/discovery/fulldisplay?docid="
    "alma991015738719706706&vid=34CSUC_BC:VU1&lang=ca&offset=0&context=U "
    "(vid 34CSUC_BC:VU1 now pinned). Link 2 (docid 991015739019706706) "
    "was NOT attempted by text fetch — the same endpoint denied access "
    "on the sibling link minutes earlier. UCM WorldCat Discovery link "
    "(https://ucm.on.worldcat.org/search?queryString=no:436626650) "
    "fresh text-fetch attempt also failed ('page had no extractable "
    "content', no HTTP status), same as mop-210. UPO Alma links: no "
    "fetchable URL exposed — the text-fetchable REBIUN record-1 page "
    "renders no holdings links at all ('No hay coincidencias'), so the "
    "Alma URLs could not be recovered by text routes; mop-210 DNS "
    "failure (ERR_NAME_NOT_RESOLVED on upos.almacloud.org) stands. "
    "Pattern: Alma Primo VE fulldisplay pages 403 to the text-fetch "
    "crawler on both hosts tried this run (explora.bnc.cat, "
    "catalogo.bne.es). Parent live-browser leg (2026-11-09 07:30-07:38 "
    "UTC): ALL FIVE Alma/Discovery targets read live. UPO links now "
    "resolve (eureka.upo.es; the DNS failure did NOT recur) — both "
    "docids (991001765109704989, 991001987867304989) are duplicate "
    "print/online records for the same holding: Influencia title, "
    "'Existencias: 1913-1918.', Hemeroteca, REVISTA DE DEPÓSITO SIN "
    "SIGNATURA, 'Disponible en línea (Cobertura: 1913-1918)'. BC "
    "Alma 991015738719706706 (Influencia): 'Fons a la BC: "
    "1,1913-4,1916/6,1918', 03_Dipòsit General, 325.3(46)Bol 8º. UCM "
    "WorldCat Discovery retry SUCCEEDED after an environment "
    "replacement (Turnstile cleared on the fresh browser): UCM holds "
    "the Influencia title only — Biblioteca de Ciencias Políticas y "
    "Sociología, Revistas, call FSPP0076, 'Fondos: 1913(1914 n.29)', "
    "Donación Fundación Sur, Hemeroteca Mayor, ISSN 1888-8097 — no "
    "1924 Protectorado holding. 'Other Libraries Worldwide (3 "
    "Libraries)' was shown but not expanded.]"
))
append_reg("src_bne_catalogo_bozp_protectorado", (
    " [Mop-up-211 Pass A (text, 2026-11-09): BNE Alma catalogue record "
    "text fetch FAILED with HTTP 403 access denied on "
    "https://catalogo.bne.es/discovery/fulldisplay?docid="
    "alma991059307869708606&context=L&vid=34BNE_INST:CATALOGO&lang=es "
    "(not repeated). Targeted searches for catalogue holdings "
    "statements for the other OCLC 436642705 libraries (Hemeroteca "
    "Municipal de Madrid, CSIC, Ministerio de Política Territorial, "
    "MAPA) surfaced none; CSIC 1943-44-only finding stands "
    "uncontradicted. Parent live-browser leg (2026-11-09 07:30-07:38 "
    "UTC): BNE Alma record READ — Protectorado title, 'Madrid : "
    "Ministerio de Estado, 1918-1956', 'Año 6, n. 23 (10 dic. "
    "1918)-n. 14 (6 abr. 1956)', ISSN 1888-8100 (CONFIRMED against "
    "Mora's 9943-4342), OCLC (OCoLC)436642705; holdings 'Sede Central "
    "(Paseo de Recoletos)', 'Disponible, Sala de Prensa y Revistas; "
    "Z/1153', 'Existencias: 1918-1956' — 1924 IS covered at RANGE "
    "level (supersedes the text pass's 'NOT confirmed'). No "
    "issue-level list is shown, so issue no. 12 (~25 June 1924) is "
    "NOT individually confirmed at BNE. Notes: 'Los n.23-24 de 1918 "
    "están encuadernados con los n.1-22 de 1918 del título anterior, "
    "signatura ZR/888'; binding errors 1942/1948/1953; indices exist "
    "for 1925, 1930, 1933-1939, 1942, 1944, 1950-1952 (no 1924 "
    "index). BNE is now the second range-confirmed 1924 route "
    "(with BC); AECID (4H-1262) remains the only confirmed physical "
    "route to the issue itself.]"
))
append_reg("src_rebiun_bozp_protectorado_1026611563", (
    " [Mop-up-211 Pass A (text, 2026-11-09): WorldCat title page for "
    "OCLC 1026611563 re-fetched (crawled 07:20 UTC) — 4-line extraction "
    "only (title/format/publisher), no libraries list, no ISSN. OCLC "
    "help states the full holdings list requires the logged-in 'All "
    "Libraries' tab, so the third library ('2 editions in 3 "
    "libraries', only AECID and MITES named) cannot be extracted by "
    "text routes. KVK, Jisc Library Hub Discover, SUDOC and Google "
    "Books searches surfaced no record naming a third library — honest "
    "negative; live hypothesis is that the third library sits in the "
    "second edition cluster, invisible without login. Minor loose end: "
    "not needed for the 1924 question (AECID covers 1924; MITES closed "
    "for 1924). Parent live-browser leg (2026-11-09 07:30-07:38 UTC): "
    "BC Alma 991015739019706706 (reached via REBIUN record 2's second "
    "link — this is the PROTECTORADO successor title, not the "
    "Influencia title): 'Boletín oficial de la zona de Protectorado "
    "Español en Marruecos', 'Madrid : Ministerio de Estado, "
    "1918-[1956]', 'Fons a la BC: 7,1918-17,1929', 03_Dipòsit General, "
    "325.3(46)Bol 8º; numeration 'Año 6, no. 23 (10 dic. 1918)-', "
    "'Acaba: no. 14 (6 abr. 1956)'. 1924 IS covered at RANGE level — "
    "Biblioteca de Catalunya is now a second range-confirmed 1924 "
    "route (with BNE Z/1153); issue no. 12 is not individually "
    "confirmed there either.]"
))
append_reg("src_mop67_tzibalnaah_coverage", (
    " [Mop-up-211 (text-fetch pass, 2026-11-09): re-fetched "
    "20060828.pdf OCR text; SUMARIO re-confirmed (Decretos "
    "60/71/76/77/79/84/85-2006, Acuerdo 793-2006; no 18-2006); "
    "full-text find for 'hora' gives only 2 incidental hits. Filename "
    "searches for 20060503-20060506 PDFs returned no Tz'ibalNaah hits. "
    "DSpace discover query for the decree timed out at the fetch tier "
    "(no HTTP status, not retried). Target issue for the next attempt: "
    "La Gaceta No. 30,994 (2006-05-06); decree designation PCM-18-2006 "
    "(per mop77). Parent live-browser leg (2026-11-09 07:30-07:46 "
    "UTC): Tz'ibalNaah DSpace host DOWN — plain '504 Gateway "
    "Time-out' on the home page, the bare host root, and the "
    "known-readable 1987-12-18 PDF; retried after 60s and again after "
    "a further 5-minute wait, 504 persisted throughout (first attempt "
    "02:32 EST, last check 02:46 EST). Server-side gateway/backend "
    "outage, not a bot check, sign-in wall, or bad URL. The Honduras "
    "1987/88 browse could not run; retry once the host recovers.]"
))
append_reg("src_mop56_worldtimezone_hn_dst2006", (
    " [Mop-up-211 (2026-11-09): El Heraldo Aug-2006 article re-fetched "
    "verbatim via this page; it also floats a repeat clock change "
    "from November 2006 and a November Central American Gobernación "
    "ministers' meeting to homologate the hour (Sauceda Calix) — "
    "unverified press float, no decree, no November change in any "
    "compilation.]"
))
append_reg("src_mop35_pe_anuario_tomo31", (
    " [Mop-up-211 Pass C: CRL also holds the Anuario run past Tomo "
    "XXXI — Tomo XXXII (1940) is CRL record 708364 (new source "
    "src_anuario_1940_crl, 2026-11-09). The 'No Tomo XXXII (1940) "
    "exists' statement in this note applies to the Ministerio de "
    "Cultura collection only. Parent live-browser leg (2026-11-09 "
    "07:30-08:03 UTC): the alleged 'hora oficial' match was NOT "
    "verified in the CRL copy of Tomo XXXI (record 708363, 706 scans) "
    "— alphabetical H section (scans 659-662, index pp. LXXVI-LXXIX) "
    "read in full, no 'Hora', 'Hora oficial' or 'Horario'; A section "
    "(scans 620-622) no 'Adelanto'. CRL full-text search confirms the "
    "negative: exact 'hora oficial' matches only the 1909 Anuario "
    "(record 708358), not 1939. The Cultura match could not be "
    "located to a page or decree number — most likely a CRL OCR "
    "difference or a passing mention not indexed. Next step is "
    "per-page PDF text extraction, not the live viewer.]"
))
append_reg("src_anuario_1908_crl", (
    " [Mop-up-211 Pass C: Tomo III p.152 (Ley Nº 1065, 1 Mar 1909, "
    "budget law) funds 'un relojero, encargado de la fijación de la "
    "hora oficial y conservación de los relojes de las oficinas de "
    "correos y telégrafos' — earliest Anuario evidence of a state "
    "official-time function; no 1908 time-adoption law located in "
    "the volume's surfaced pages (2026-11-09). Anuario prints Leyes "
    "only, so a 1908 Decreto Supremo would not be there anyway.]"
))
append_reg("src_mop35_pe_bnp_hemeroteca", (
    " [Mop-up-211 Pass C: BNP OPAC http://opac.bnp.gob.pe returned "
    "HTTP 404 on 2026-11-09; current catalogue route is the gob.pe "
    "Catálogo Colectivo service page "
    "(https://www.gob.pe/23675-consultar-catalogo-colectivo-de-la-"
    "biblioteca-nacional-del-peru). BNP Sala de Hemeroteca (San Borja, "
    "Av. De la Poesía 160; Centro de Lima, Av. Abancay cdra 4) holds "
    "periodicals 18th c.-present for in-room consultation only; all "
    "target windows (1908, 1937-40, 1983-84) are Fondo Moderno (1900+, "
    "general-user registration + DNI). No per-window issue-level "
    "holding confirmation obtainable online. CORRECTION: PUCP "
    "Instituto Riva-Agüero does NOT hold Diario Oficial El Peruano — "
    "its 'El Peruano' is the independence-era paper (Lima, 1811), 6 "
    "Sep 1811-9 Jun 1812 (PUCP open-data hdl:20.500.12534/VKSDOL). BNP "
    "is the only confirmed physical venue; Editora Perú holds El "
    "Peruano only 1826-Jun 1868.]"
))
append_reg("bne-catalogo-prensa-revistas-marcxml", (
    " [Mop-up-211 (parent live-browser leg, 2026-11-09 07:16:46 UTC): "
    "second Cloudflare Error 521 'Web server is down' on the task URL "
    "(Ray ID a57b08aaddcb98d7), ~3h after mop-210's 521 (Ray "
    "a57a18a6a8da8f51, ~04:32 UTC) — the BNE origin host was down all "
    "morning, not a transient blip. No file downloaded, no MARCXML "
    "records searched; the ISSN discrepancy (Mora 2012: "
    "9943-4334/9943-4342 vs BNE Hemeroteca Digital: 1888-8097/1888-8100) "
    "remains unsettled by this source (but see src_bne_catalogo_bozp_"
    "protectorado: the live-browser Alma read confirms ISSN 1888-8100 "
    "for the Protectorado title). Do NOT retry either URL by curl/text "
    "fetch (403, do-not-retry); live-browser retry only after the BNE "
    "host recovers.]"
))

# ================= Followup-bank updates =================
FU = prog["followups"]["items"]

def append_followup(key, addendum):
    assert key in FU, key
    FU[key]["detail"] = FU[key].get("detail", "") + addendum
    FU[key]["status"] = "worked-mop-up-211"

append_followup("t9b-m4-spanish-protectorate",
    " [Mop-up-211, 2026-11-09: BOZP 1924 — BC (Alma "
    "991015739019706706, 'Fons a la BC: 7,1918-17,1929') and BNE "
    "(Z/1153, 'Existencias: 1918-1956') both confirm 1924 at RANGE "
    "level; issue no. 12 still not individually confirmed anywhere. "
    "AECID (4H-1262) remains the confirmed physical route. BNE "
    "MARCXML: second Cloudflare 521 this morning (Ray "
    "a57b08aaddcb98d7) — host down; retry only after recovery. BVPH "
    "not retried (429 cooling-off). UPO Alma DNS failure cleared "
    "(eureka.upo.es); both UPO docids are duplicate records for the "
    "same 1913-1918 holding. UCM: Influencia only, 1913 (1914 n.29).]")
append_followup("m45-hn-2006-decree-text",
    " [Mop-up-211, 2026-11-09: 2006 text still unlocated; Tz'ibalNaah "
    "holds no May/June 2006 issues; target La Gaceta No. 30,994 "
    "(2006-05-06), PCM-18-2006 — physical leg (ENAG Hemeroteca / "
    "Archivo Nacional / Secretaría de Gobernación) now the route. "
    "FAOLEX route still untried with the PCM-18-2006 designation. El "
    "Heraldo Nov-2006 repeat-change float noted, unverified.]")
append_followup("m45-hn-1987-88-base",
    " [Mop-up-211, 2026-11-09: Thorsen 1990/2000 tables re-fetched "
    "verbatim (lead only, identical rows — episodes corroborated, no "
    "dates/base/decree). La Gaceta No. 25,406 (1987-12-18) read clean. "
    "Numbering brackets recovered: May 1987 approx. Nos. 25,210-25,235; "
    "Sept approx. 25,310-25,335. Tz'ibalNaah DSpace host DOWN (504, "
    "02:32-02:46 EST) — the live-browser browse of the May/Sept 1987 "
    "issues could not run; retry after host recovery.]")
append_followup("m45-hn-return-to-minus6",
    " [Mop-up-211, 2026-11-09: two 1949-55 Tz'ibalNaah PDF fetches "
    "timed out at text-fetch tier (1950-05-05 item 4794; 1955-05-11 "
    "item 1441 — outcome unknown); live-browser retry of the 11 known "
    "1949-55 issues is now ALSO blocked by the host outage (504, "
    "02:32-02:46 EST) — retry after recovery. Bracket (1947-11-25, "
    "2006-05-06] unchanged.]")
append_followup("m16a-1",
    " [Mop-up-211, 2026-11-09: ADLP honest negative, scope-established "
    "— ordinary Decretos Supremos are NOT in ADLP (Leyes/Decretos "
    "Leyes only; search form ASP.NET POST-only, text fetch cannot use "
    "it). SPIJ out (connection resets; pre-1982 Decretos Supremos "
    "outside coverage). Next: El Peruano physical hemeroteca (BNP, "
    "only confirmed venue) or ADLP live-browser keyword search "
    "('hora') to close the 'DST ordered as a Ley' hypothesis.]")
append_followup("m16a-2",
    " [Mop-up-211, 2026-11-09: CORRECTION — PUCP Instituto "
    "Riva-Agüero does NOT hold Diario Oficial El Peruano: its 'El "
    "Peruano' is the independence-era paper (Lima, 1811), 6 Sep "
    "1811-9 Jun 1812 (PUCP open-data hdl:20.500.12534/VKSDOL). BNP "
    "Sala de Hemeroteca (San Borja, Av. De la Poesía 160; Centro de "
    "Lima, Av. Abancay cdra 4) is the ONLY confirmed physical venue; "
    "Editora Perú holds El Peruano only 1826-Jun 1868. BNP OPAC "
    "http://opac.bnp.gob.pe is 404 (2026-11-09); current catalogue "
    "route is the gob.pe Catálogo Colectivo service page. All six "
    "windows are Fondo Moderno (1900+, general-user registration + "
    "DNI), in-room only.]")
append_followup("m16a-4",
    " [Mop-up-211, 2026-11-09: WORKED via live browser (CRL Universal "
    "Viewer). Tomo XXXII (1940, record 708364) index: Ley 9049 "
    "'Horario de Verano' — summer WORKING HOURS (Jan-Mar, "
    "Lima/Callao/coast), NOT a clock advance; no 'Hora' entry. Tomo "
    "XXXI (1939, 708363): alleged 'hora oficial' match NOT verified "
    "(H section read in full; full-text 'hora oficial' matches only "
    "the 1909 Anuario). Tomo XXX (1938, 708362): index + full-text "
    "negative. Tomo XXIX (1937): RECORD CORRECTION — 710935 is a "
    "Chilean bulletin, not the Anuario; correct record is 708361 "
    "(Book 29, 225 scans); index negative, 'relojes' occurs in main "
    "text, page unlocated. Caveat: indexes list Leyes only — a "
    "Decreto Supremo would not appear. Next: per-page PDF text "
    "extraction for the 1939 match and the 1937 'relojes' hit.]")

# ================= Progress update =================
assert prog.get("current") == "mop-up-211", prog.get("current")
prog["completed"].append({
    "id": "mop-up-211",
    "date": "2026-11-09",
    "summary": (
        "Mop-up-211 (t9b-m4 item 7 + Honduras + Peru decree texts) via "
        "coordinator + 3 research passes + 4 live-browser legs, all "
        "primary/PD/facts-only. 810 cities (+0), 1793 sources (+6), 0 "
        "new rows, validate 13/13, 0 merged-chain breaks. HEADLINE: "
        "BOZP 1924 confirmed at range level at TWO more libraries — BC "
        "('Fons a la BC: 7,1918-17,1929') and BNE Z/1153 ('Existencias: "
        "1918-1956'); issue no. 12 still not individually confirmed; "
        "AECID remains the confirmed route. Peru Ley 9049 (1940) "
        "identified as summer working hours, NOT DST — guard against "
        "future misreading. CRL record correction: 1937 Anuario is "
        "record 708361, not 710935 (Chilean bulletin). Bank correction: "
        "PUCP IRA holds only the 1811-1812 'El Peruano', not the Diario "
        "Oficial — BNP is the only venue. Blocked: BNE MARCXML "
        "Cloudflare 521 twice this morning (host down); Tz'ibalNaah "
        "DSpace 504 (host down) — Honduras 1987 browse unrun; BVPH 429 "
        "cooling-off continues. CHANGELOG 0.252.0."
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
print("progress: mop-up-211 completed, lock cleared")
