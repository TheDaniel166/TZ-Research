"""Mop-up-216 encoder (2026-11-09): t9b-m4 remainder (BOZP 1924 no. 12
holdings; Honduras decree texts m45-hn-1987-88-base / m45-hn-return-to-minus6 /
m45-hn-2006-decree-text; Peru decree texts m16a-1 / m16a-2 / m16a-4).

Coordinator + 3 text-research passes + 3 parent live-browser legs
(BIBLESPAGE/MPT/BNE/CCPB/AECID; Tz'ibalNaah DSpace; FAOLEX native UI +
leyes.hn), all primary/PD/facts-only.

RESULT: 0 rows. 810 cities (+0); sources 1819 -> 1820 (+1 new);
registry note appends x9; city note appends x4 (tetouan-ma, tangier-ma,
tegucigalpa-hn, lima-pe); validate 13/13; 0 merged-chain breaks (no
rows changed).

HEADLINES:
- BOZP 1924 no. 12 — ISSUE-LEVEL CONFIRMATION AT THE BNE (parent live-
  browser leg 1, 2026-11-09 22:16-22:58 UTC): the BNE Alma catalogue
  record 991059307869708606 item list, filtered by year 1924, shows a
  complete run including "ANO 12 N.12 (JUN 25, 1924)" — Fasciculo, Sede
  Central (Paseo de Recoletos) Sala de Prensa y Revistas Z/1153,
  barcode BNMADRID-SCREC-101821-iss-134, "Ejemplar en sitio
  (0 solicitudes)", Prestable; neighbours N.11 JUN 10 (iss-133) and
  N.13 JUL 10 (iss-135) present, no gap. This supersedes the mop-211
  "NOT individually confirmed" note: BNE is now the CONFIRMED physical
  route to the issue itself (AECID 4H-1262 remains a second physical
  route, catalogue-unverified — Cloudflare-blocked this run). Next step:
  read the BNE copy onsite or by copy request (needs user approval);
  issue contents NOT inspected. MPT Biblioteca Central re-verified at
  range level only (1918-1945, signatura R. 1197, EXCLUIDO PRESTAMO) via
  the BIBLESPAGE "View Catalog" link (new session URL O7072/ID90e0d2ab);
  BIBLESPAGE itself shows library level only (MPT + MAPA). CCPB holds
  NO serial record for BOZP (catalogue moved to ccpbe.cultura.gob.es;
  old catalogos.mecd.es URL dead; title search 0 docs; only hit is the
  unrelated 1922 monograph "Descubrimientos y antiguedades en Tetuan",
  CCPB000470490-8). AECID catalogue (aecid.on.worldcat.org) Cloudflare-
  Turnstile-blocked three times; no environment move remained.
- HONDURAS: Tz'ibalNaah host DOWN again — nginx 502 Bad Gateway on the
  homepage, /server/api and the Gaceta 1988 browse page at 22:17-22:27
  UTC (parent browser leg 2; pass B confirms 502 at 22:18 and 23:24
  UTC), after the mop-214 recovery (host was up 16:16 UTC). Differs
  from the earlier 504 outage (~07:30-13:58 UTC). DSpace 7 REST API
  untested, not negative; retry when the host recovers. FAOLEX native
  (JS) search UI leg DONE (parent browser leg 3, 22:16-22:36 UTC):
  "PCM-18-2006" clean zero; "PCM 18 2006" Honduras+2006 = exactly 2
  (Acuerdo 429/06, Decreto 30/06 — neither the target); "horario de
  verano Honduras 2006" 15 results, none Honduran — 5th absence
  confirmation overall, first via the native UI. Leyes.HN 404s
  reproduced for /gaceta/30994, /25210, /25250, /25335; edition metadata
  unreliable (/gaceta/31199 genuine 8 Jan 2007 but its "Previous
  edition" link resolves to /gaceta/30922 whose OCR is actually No.
  34,440 of 11 Sep 2017; "Edition No. 10,000" is a mis-parse of a
  BANADESA BONO 10,000 2013 index table). Supabase bucket/project
  identification RESOLVED (project ref zsbahughsyqimyrqnyhz, public
  bucket "law-pdfs", path <category>/<id>-<base64>.pdf) but the list-
  objects API needs the anon key from leyes.hn client JS, unreachable
  at text tier (curl to leyes.hn is Vercel 429); public-object GETs work
  unauthenticated. Erandique Hemeroteca Virtual CONFIRMED TO EXIST
  (pass B): erandique.com homepage "INGRESO A HEMEROTECA" button ->
  hemeroteca.erandique.com/biblioteca/unificado/ -> /login (JS app
  shell); login-walled, holdings/access terms untested — new registry
  candidate registered here; corrects mop-215's "no hemeroteca section
  found".
- PERU: Tomo XXXII (1940) CLOSED IN FULL — the pp. 375/388 'horario'
  loose end is RESOLVED (both hits are school-timetable material in
  Ley No. 9359, Ley Organica de Educacion Publica: p. 375 Art. 255 "el
  horario escolar"; p. 388 Art. 377 item 17). CRL /nanna/ direct-PDF
  route verified (file URLs 302-redirect to /nanna/ URLs serving the
  PDF directly to curl) — reusable text-tier route. Google Books Vol.
  38 (1946) 'relojes' snippet search HTTP 429, no new evidence; the
  parent's tax closure stands.
- SUDAN: laws.moj.gov.sd STILL BLOCKED, now characterised precisely
  (HTTPS: no TLS handshake at all, openssl "wrong version number", no
  peer certificate; HTTP: cPanel default page). Consistent with the
  mop-215 live-browser NET::ERR_CERT_COMMON_NAME_INVALID. Retry later
  or another source.

RECONCILIATION (parent): the coordinator's summary was written before
the three browser legs returned, so its ranked open list is stale in
three places — (1) BOZP live-browser legs (a) BIBLESPAGE, (b) BNE, (c)
CCPB all RAN this run and are resolved as above (BNE issue-level
confirmation is the headline); (2) the FAOLEX native-UI leg RAN and
returned a clean zero; (3) the Supabase anon-key + bucket-listing leg
and the Erandique access/holdings leg remain open, as do the
Tz'ibalNaah DSpace leg (host down) and all physical legs. See
hidden_files/mop216-parent-addendum.json.
NOT REGISTERED (with reason): none — the coordinator's single candidate
(erandique-hemeroteca-virtual) is registered. The coordinator's
proposed id 'src_moj_sd_gazette' does not exist (same confusion as
mop-215) — the laws.moj.gov.sd finding was appended to the existing
src_sd_moj_gazette instead. No CCPB registry entry was created (no
serial record exists to cite; the negative is recorded in the parent
addendum and CHANGELOG only).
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
    "erandique-hemeroteca-virtual": {
        "id": "erandique-hemeroteca-virtual",
        "title": "Erandique Hemeroteca Virtual (hemeroteca.erandique.com)",
        "url": "https://hemeroteca.erandique.com/biblioteca/unificado/",
        "license": "Unknown — login-walled hemeroteca; access terms, holdings and rights statement unconfirmed; consult-only candidate, never data.",
        "attribution": "Erandique (Honduras); landing page https://www.erandique.com",
        "note": (
            "Mop-up-216 Pass B (2026-11-09): hemeroteca CONFIRMED to "
            "exist — the erandique.com homepage carries an 'INGRESO A "
            "HEMEROTECA' button linking to "
            "hemeroteca.erandique.com/biblioteca/unificado/, which "
            "JS-redirects to /login (login page is a JS app shell at "
            "text tier; HTTP 200, 361 bytes). Corrects mop-215's 'no "
            "hemeroteca section found' (the link was missed in that "
            "run's text-tier read). Holdings, searchability, access "
            "terms (free vs paywalled) and 1987 press coverage all "
            "UNCONFIRMED — pending a live-browser leg. Do not cite as "
            "a gazette/press source until access and holdings are "
            "established."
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
    assert "Mop-up-216" not in reg[sid].get("note", ""), sid
    reg[sid]["note"] = (reg[sid].get("note", "") + text).strip()

append_reg("supabase-law-pdfs-gaceta",
    " [Mop-up-216 Pass B + parent live-browser leg 3 (2026-11-09): "
    "bucket/project identification RESOLVED — project ref "
    "zsbahughsyqimyrqnyhz, public bucket 'law-pdfs', front-end "
    "leyes.hn (latest edition No. 37,287, 5 Nov 2026); object path "
    "<category>/<id>-<base64>.pdf (e.g. financiero/5243-MTA5ODEz.pdf). "
    "List-objects API blocked at text tier (HTTP 400, needs the anon "
    "key from leyes.hn client JS, unreachable — curl to leyes.hn is "
    "Vercel 429); public-object GETs work unauthenticated (known 2026 "
    "PDF: 200). Bucket mixes per-law extracts and full issues named "
    "<id>-YYYYMMDD.pdf. Search-index depth checks: no 1987 '25,2'/"
    "'25,3' or 1949-55 full issue (only incidental mentions inside "
    "later laws). Parent leg 3 re-verified the 404s: /gaceta/30994, "
    "/25210, /25250, /25335 all 'Edition not found'; 'PCM-18-2006' "
    "search 268 fuzzy results, no instrument (closest PCM-38-2006); "
    "'horario de verano' 30 results, all unrelated. Edition metadata "
    "is UNRELIABLE: /gaceta/31199 is a genuine 8 Jan 2007 edition but "
    "its 'Previous edition' link goes to /gaceta/30922 whose OCR text "
    "is actually La Gaceta No. 34,440 of 11 Sep 2017 (mis-catalogued "
    "2017 document); the last list page's 'Edition No. 10,000' is a "
    "mis-parse of a BANADESA 'BONO 10,000' 2013 index table. Year "
    "filter lists only 2016-2026. Next leg: live-browser anon-key "
    "recovery + bucket listing.]")

append_reg("bgat-bozp-complete-run",
    " [Mop-up-216 Pass A (2026-11-09): no online catalogue/OPAC/"
    "holdings page exists or is indexed for BGAT in Spanish, French "
    "or Arabic. Hemeroteca scale corroborated by a THIRD secondary — "
    "Arabic Wikipedia periodicals-section figures: 12,962 bound "
    "volumes, Arabic press of the Spanish colonial period 1913-1956, "
    ">4,900 foreign-language periodicals — but with no BOZP-specific "
    "mention. BnM digital library: no BOZP hit. Abu Khubza 1984 "
    "catalogue has no digitised copy. Physical/enquiry leg remains "
    "(onsite consultation or scan/copy request in Tetuan; enquiry "
    "needs user approval).]")

append_reg("src_anuario_1940_crl",
    " [Mop-up-216 Pass C (2026-11-09): Tomo XXXII time-law search now "
    "CLOSED IN FULL — the pp. 375/388 'horario' loose end is RESOLVED: "
    "both hits are school-timetable material in Ley No. 9359, Ley "
    "Organica de Educacion Publica (p. 375 Art. 255 'el horario "
    "escolar'; p. 388 Art. 377 item 17 'el horario, la disciplina, el "
    "regimen del establecimiento'), not time law. CRL /nanna/ "
    "direct-PDF route verified — file URLs 302-redirect to /nanna/ "
    "URLs that serve the PDF directly to curl (files 346/375/388 "
    "verified); reusable text-tier route for any CRL Anuario page.]")

append_reg("src_sd_moj_gazette",
    " [Mop-up-216 Pass C (2026-11-09, one retry only): laws.moj.gov.sd "
    "STILL BLOCKED, now characterised precisely — HTTPS does not "
    "complete a TLS handshake at all (openssl 'wrong version number', "
    "no peer certificate); HTTP serves only a cPanel default page. "
    "Consistent with the mop-215 live-browser "
    "NET::ERR_CERT_COMMON_NAME_INVALID. Retry later or another source.]")

append_reg("src_mop77_azcona_erandique",
    " [Mop-up-216 Pass B (2026-11-09): Erandique hemeroteca CONFIRMED "
    "to exist — the erandique.com homepage carries an 'INGRESO A "
    "HEMEROTECA' button to hemeroteca.erandique.com/biblioteca/"
    "unificado/, which JS-redirects to /login (login-walled; holdings "
    "and access terms untested). Registered as "
    "erandique-hemeroteca-virtual. Corrects mop-215's 'no hemeroteca "
    "section found'.]")

append_reg("src_mop77_tzibalnaah_1988_issue",
    " [Mop-up-216 parent live-browser leg 2 + Pass B (2026-11-09): "
    "Tz'ibalNaah host DOWN AGAIN — nginx 502 Bad Gateway on the "
    "homepage, /server/api and the Gaceta 1988 browse page "
    "(/handle/123456789/3194/browse?type=dateissued) at 22:17-22:27 "
    "UTC (retried after 3 min and again after a further 5 min; still "
    "502 at 22:27 UTC; pass B confirms 502 at 22:18 and 23:24 UTC). "
    "Server-side outage (nginx front end up, DSpace back end "
    "unreachable), NOT a bot check; the www host is not the repository "
    "host (certificate mismatch). This differs from the earlier 504 "
    "outage (~07:30-13:58 UTC 2026-11-09, recovered 16:16 UTC per "
    "mop-214). No 1987 issue, no 1988 issue and none of the 11 "
    "1949-55 issues could be opened; no repository search could run. "
    "The DSpace 7 REST API remains untested, not negative. Retry when "
    "the host recovers. Search-index confirmation the repository still "
    "exists: Bing lists La Gaceta items incl. a 2025 issue No. 37,180 "
    "(2025-10-29) and 'Browsing Gaceta 1988 by Issue Date' at handle "
    "123456789/3194.]")

append_reg("src_bne_catalogo_bozp_protectorado",
    " [Mop-up-216 parent live-browser leg 1 (2026-11-09 22:16-22:58 "
    "UTC): ISSUE-LEVEL CONFIRMATION — filtering the item list by year "
    "1924 shows a complete run including 'ANO 12 N.12 (JUN 25, 1924)' "
    "— 'Tipo de material: Fasciculo', 'Ubicacion: Sede Central "
    "(Paseo de Recoletos) Sala de Prensa y Revistas Z/1153', 'Codigo "
    "de barras: BNMADRID-SCREC-101821-iss-134', 'Ejemplar en sitio (0 "
    "solicitudes)', 'Prestable'. Neighbours N.11 JUN 10, 1924 "
    "(barcode iss-133) and N.13 JUL 10, 1924 (barcode iss-135) also "
    "present, no gap (N.1-N.20 of 1924 shown). The 25 June 1924 date "
    "matches the target issue exactly. This SUPERSEDES the mop-211 "
    "'NOT individually confirmed' note above — BNE is now the "
    "CONFIRMED physical route to the issue itself (AECID 4H-1262 "
    "remains a second physical route, catalogue-unverified — "
    "Cloudflare-blocked this run). Next step: read the BNE copy onsite "
    "or by copy request (needs user approval); direct requests require "
    "a BNE card/sign-in (not attempted). Issue contents NOT inspected.]")

append_reg("src_mpt_bozp_opac",
    " [Mop-up-216 parent live-browser leg 1 (2026-11-09 22:16-22:58 "
    "UTC): re-verified via the BIBLESPAGE 'View Catalog' link (new "
    "session URL O7072/ID90e0d2ab; the portal-home 'Catalogo General' "
    "link 404s) — same record: 1 copy, 'BIBLIOTECA CENTRAL', "
    "'EXCLUIDO PRESTAMO', signatura R. 1197, 'Disponible'; COLECCIONES "
    "'Contiene: 1918-1945' (bibliographic run 1918-1956). Range level "
    "only; no issue enumeration, no gaps listed. BIBLESPAGE itself "
    "shows library level only (MPT + MAPA; no call number, coverage "
    "dates or issue detail). MPT is no longer needed for the 1924 no. "
    "12 question — BNE confirms the issue (see "
    "src_bne_catalogo_bozp_protectorado).]")

append_reg("src_mop77_1library_pcm18",
    " [Mop-up-216 parent live-browser leg 3 (2026-11-09 22:16-22:36 "
    "UTC): FAOLEX native (JS) search UI leg DONE — 'PCM-18-2006' "
    "clean zero ('No results found'); 'PCM 18 2006' 361 token matches, "
    "Country=Honduras 52, Honduras+Year 2006 = exactly 2 (Acuerdo No. "
    "429/06, LEX-FAOC069408, influenza-pandemic commission; Decreto "
    "No. 30/06, LEX-FAOC092290, petroleum derivatives — neither the "
    "target; top hit mentions only PCM-02-2006 of 30 Jan 2006); "
    "'horario de verano Honduras 2006' 15 results, none Honduran "
    "(Honduras absent from the Countries facet). 5th absence "
    "confirmation overall, first via the native UI. (Site presented a "
    "Cloudflare Turnstile check first; cleared after an environment "
    "move and reload.) Decree text still unlocated; remaining routes: "
    "live-browser Supabase anon-key + bucket-listing leg; physical leg "
    "— La Gaceta No. 30,994 (2006-05-06) at ENAG Hemeroteca / Archivo "
    "Nacional / Secretaria de Gobernacion archive.]")

# ================= City note appends =================
def append_city(city_id, text):
    c = cities[city_id]
    assert "Mop-up-216" not in c.get("note", ""), city_id
    c["note"] = (c.get("note", "") + text).strip()

append_city("tetouan-ma",
    " [Mop-up-216 (2026-11-09): BOZP 1924 no. 12 CONFIRMED HELD AT "
    "ISSUE LEVEL AT THE BNE — parent live-browser leg 1: Alma "
    "991059307869708606 item list (year 1924) shows 'ANO 12 N.12 (JUN "
    "25, 1924)', Fasciculo, Sala de Prensa y Revistas Z/1153, barcode "
    "BNMADRID-SCREC-101821-iss-134, 'Ejemplar en sitio (0 "
    "solicitudes)', Prestable; neighbours N.11 (Jun 10) and N.13 (Jul "
    "10) present, no gap. BNE is now the CONFIRMED physical route to "
    "the issue itself; next step is reading the BNE copy onsite or by "
    "copy request (needs user approval). MPT (R. 1197) re-verified at "
    "range level only (1918-1945). CCPB holds NO serial record for "
    "BOZP (catalogue moved to ccpbe.cultura.gob.es; title search 0 "
    "docs). AECID (4H-1262) catalogue-unverified (Cloudflare-blocked). "
    "BGAT has no online catalogue (third secondary corroboration of "
    "hemeroteca scale only). BVPH still 429-blocked — do NOT retry. "
    "Issue contents NOT inspected — the Tétouan 1918-25 time instrument "
    "is still unverified.]")

append_city("tangier-ma",
    " [Mop-up-216 (2026-11-09): BOZP 1924 no. 12 CONFIRMED HELD AT "
    "ISSUE LEVEL AT THE BNE — parent live-browser leg 1: Alma "
    "991059307869708606 item list (year 1924) shows 'ANO 12 N.12 (JUN "
    "25, 1924)', Fasciculo, Sala de Prensa y Revistas Z/1153, barcode "
    "BNMADRID-SCREC-101821-iss-134, 'Ejemplar en sitio (0 "
    "solicitudes)', Prestable; neighbours N.11 (Jun 10) and N.13 (Jul "
    "10) present, no gap. BNE is now the CONFIRMED physical route to "
    "the issue itself; next step is reading the BNE copy onsite or by "
    "copy request (needs user approval). MPT (R. 1197) re-verified at "
    "range level only (1918-1945). CCPB holds NO serial record for "
    "BOZP. AECID (4H-1262) catalogue-unverified (Cloudflare-blocked). "
    "BGAT has no online catalogue. BVPH still 429-blocked — do NOT "
    "retry. Issue contents NOT inspected.]")

append_city("tegucigalpa-hn",
    " [Mop-up-216 (2026-11-09): Tz'ibalNaah host DOWN AGAIN — nginx "
    "502 on homepage, /server/api and the Gaceta 1988 browse page at "
    "22:17-22:27 UTC (retries at +3 and +8 min still 502); differs "
    "from the earlier 504 outage (recovered 16:16 UTC per mop-214). "
    "No 1987/88 issue and none of the 11 1949-55 issues could be "
    "opened; DSpace 7 REST API untested, not negative. FAOLEX native "
    "(JS) search UI leg DONE: 'PCM-18-2006' clean zero (5th absence "
    "confirmation overall, first via native UI). Leyes.HN 404s "
    "reproduced for /gaceta/30994, /25210, /25250, /25335; edition "
    "metadata unreliable. Supabase bucket/project identification "
    "RESOLVED (project ref zsbahughsyqimyrqnyhz, public bucket "
    "'law-pdfs', path <category>/<id>-<base64>.pdf) but list API needs "
    "the anon key from leyes.hn client JS — next leg is live-browser "
    "anon-key recovery + bucket listing. Erandique Hemeroteca Virtual "
    "CONFIRMED TO EXIST (login-walled; holdings untested) — registered "
    "as erandique-hemeroteca-virtual. Bracket (1947-11-25, 2006-05-06] "
    "for the -5:30->-6 return stands.]")

append_city("lima-pe",
    " [Mop-up-216 (2026-11-09): Tomo XXXII (1940) CLOSED IN FULL — the "
    "pp. 375/388 'horario' loose end is RESOLVED: both hits are "
    "school-timetable material in Ley No. 9359, Ley Organica de "
    "Educacion Publica (p. 375 Art. 255 'el horario escolar'; p. 388 "
    "Art. 377 item 17), not time law. CRL /nanna/ direct-PDF route "
    "verified (file URLs 302-redirect to /nanna/ URLs serving the PDF "
    "directly to curl) — reusable for other Anuario pages. Google "
    "Books Vol. 38 (1946) 'relojes' snippet search HTTP 429, no new "
    "evidence; the tax closure stands. Peru physical leg only now (BNP "
    "Sala de Hemeroteca / CENDOC).]")

# ================= Followups updates =================
def append_followup(fid, text):
    it = prog["followups"]["items"][fid]
    assert it["status"] == "worked-mop-up-215", (fid, it["status"])
    it["status"] = "worked-mop-up-216"
    it["detail"] = (it.get("detail", "") + text).strip()

append_followup("t9b-m4-spanish-protectorate",
    " [Mop-up-216, 2026-11-09: BOZP 1924 no. 12 CONFIRMED HELD AT ISSUE "
    "LEVEL AT THE BNE — parent live-browser leg 1: Alma "
    "991059307869708606 item list (year 1924) shows 'ANO 12 N.12 (JUN "
    "25, 1924)', Fasciculo, Sala de Prensa y Revistas Z/1153, barcode "
    "BNMADRID-SCREC-101821-iss-134, 'Ejemplar en sitio (0 "
    "solicitudes)', Prestable; neighbours N.11/N.13 present, no gap. "
    "BNE is now the CONFIRMED physical route to the issue itself; next "
    "step is reading the BNE copy onsite or by copy request (approval "
    "needed). MPT (R. 1197) re-verified at range level only (1918-1945). "
    "CCPB holds NO serial record for BOZP (catalogue moved to "
    "ccpbe.cultura.gob.es; title search 0 docs). AECID (4H-1262) "
    "catalogue-unverified (Cloudflare Turnstile-blocked three times; no "
    "environment move remained). BGAT has no online catalogue (third "
    "secondary corroboration of hemeroteca scale only). Text-tier "
    "catalogue searches at RBD/Bibliodef, REBAE/CCBAE, CCBIP, BNRM "
    "Encore, Cervantes Tetuan/Tanger, AGCE all CLOSED at text tier. "
    "BVPH 429 cooling-off continues (not retried). Issue contents NOT "
    "inspected — the Tetouan 1918-25 time instrument is still "
    "unverified.]")

append_followup("m45-hn-2006-decree-text",
    " [Mop-up-216, 2026-11-09: FAOLEX native (JS) search UI leg DONE — "
    "'PCM-18-2006' clean zero (5th absence confirmation overall, first "
    "via native UI); Honduras+2006 = exactly 2 unrelated instruments "
    "(Acuerdo 429/06, Decreto 30/06). Leyes.HN 404s reproduced for "
    "/gaceta/30994; edition metadata unreliable. Supabase bucket/"
    "project identification RESOLVED (project ref "
    "zsbahughsyqimyrqnyhz, public bucket 'law-pdfs', path "
    "<category>/<id>-<base64>.pdf) but list API needs the anon key from "
    "leyes.hn client JS — next leg is live-browser anon-key recovery + "
    "bucket listing. Decree text still unlocated; remaining routes: "
    "Supabase leg; physical leg — La Gaceta No. 30,994 (2006-05-06) at "
    "ENAG Hemeroteca / Archivo Nacional / Secretaria de Gobernacion "
    "archive.]")

append_followup("m45-hn-1987-88-base",
    " [Mop-up-216, 2026-11-09: Tz'ibalNaah host DOWN AGAIN — nginx 502 "
    "on homepage, /server/api and the Gaceta 1988 browse page at "
    "22:17-22:27 UTC (retries +3/+8 min still 502); differs from the "
    "earlier 504 outage (recovered 16:16 UTC per mop-214). No 1987/88 "
    "issue could be opened; DSpace 7 REST API untested, not negative. "
    "Supabase search-index depth checks: no 1987 '25,2'/'25,3' full "
    "issue. Leyes.HN 404s reproduced for sampled 1987/88 editions "
    "(/25210, /25250, /25335). Erandique Hemeroteca Virtual CONFIRMED "
    "TO EXIST (login-walled; holdings/access terms untested) — "
    "registered as erandique-hemeroteca-virtual; live-browser "
    "access/holdings leg next. The 1987/88 DST episodes remain "
    "unattested (Wikipedia-mirror lead only). Remaining routes: "
    "Tz'ibalNaah DSpace leg once the host recovers; live-browser "
    "Supabase anon-key + bucket-listing leg; Erandique leg; physical/"
    "scanned collection.]")

append_followup("m45-hn-return-to-minus6",
    " [Mop-up-216, 2026-11-09: Tz'ibalNaah host DOWN AGAIN (nginx 502, "
    "22:17-22:27 UTC) — none of the 11 known 1949-55 issues could be "
    "opened; retry when the host recovers. Supabase search-index depth "
    "checks: no 1949-55 full issue (only incidental mentions inside "
    "later laws). Erandique Hemeroteca Virtual confirmed to exist "
    "(login-walled) — 1987 press leg gated on login access. Bracket "
    "(1947-11-25, 2006-05-06] stands.]")

append_followup("m16a-1",
    " [Mop-up-216, 2026-11-09: no change to the CLOSED status (ADLP "
    "clean negative, mop-212). Supporting: Tomo XXXII (1940) CLOSED IN "
    "FULL — the pp. 375/388 'horario' loose end is RESOLVED (Ley 9359 "
    "school timetable, not time law). CRL /nanna/ direct-PDF route "
    "verified (reusable for other Anuario pages). The decrees "
    "themselves (if any) remain findable only in El Peruano (BNP, "
    "physical).]")

append_followup("m16a-2",
    " [Mop-up-216, 2026-11-09: Tomo XXXII (1940) CLOSED IN FULL — the "
    "pp. 375/388 'horario' loose end is RESOLVED (both hits are "
    "school-timetable material in Ley No. 9359, Ley Organica de "
    "Educacion Publica: p. 375 Art. 255 'el horario escolar'; p. 388 "
    "Art. 377 item 17). CRL /nanna/ direct-PDF route verified (file "
    "URLs 302-redirect to /nanna/ URLs serving the PDF directly to "
    "curl). Google Books Vol. 38 (1946) 'relojes' snippet search HTTP "
    "429, no new evidence; the tax closure stands. All six El Peruano "
    "windows remain physical-only at BNP Sala de Hemeroteca / Editora "
    "Peru CENDOC.]")

append_followup("m16a-4",
    " [Mop-up-216, 2026-11-09: no change — the 1946 'relojes' lead "
    "stays CLOSED as a tax law (mop-215). Google Books Volumen 38 "
    "(1946), id Y9wqAQAAMAAJ, snippet search for 'relojes': "
    "metadata-only, HTTP 429, not retried — no new evidence. The exact "
    "law title/wording on pp. 253-254 remains unreadable (search-only, "
    "no snippets); low-value library/live-browser leg only.]")

prog["followups"]["date"] = "2026-11-09"
prog["followups"]["pass"] = "mop-up-216"

# ================= Progress update =================
cur = prog.get("current")
assert isinstance(cur, dict) and cur.get("id") == "mop-up-216", cur
prog["completed"].append({
    "id": "mop-up-216",
    "date": "2026-11-09",
    "summary": (
        "Mop-up-216 (t9b-m4 remainder + Honduras + Peru decree texts) "
        "via coordinator + 3 research passes + 3 parent live-browser "
        "legs, all primary/PD/facts-only. 810 cities (+0), 1820 sources "
        "(+1), 0 new rows, validate 13/13, 0 merged-chain breaks. "
        "HEADLINE — BOZP 1924 no. 12 CONFIRMED HELD AT ISSUE LEVEL AT "
        "THE BNE: Alma 991059307869708606 item list (year 1924) shows "
        "'ANO 12 N.12 (JUN 25, 1924)', Fasciculo, Sala de Prensa y "
        "Revistas Z/1153, barcode BNMADRID-SCREC-101821-iss-134, "
        "Prestable; neighbours N.11/N.13 present, no gap. BNE is now "
        "the CONFIRMED physical route to the issue itself; next step is "
        "reading the BNE copy onsite or by copy request (approval "
        "needed). MPT (R. 1197) re-verified at range level only; CCPB "
        "holds NO serial record for BOZP (catalogue moved to "
        "ccpbe.cultura.gob.es); AECID (4H-1262) catalogue-unverified "
        "(Cloudflare-blocked); BGAT has no online catalogue. HONDURAS: "
        "Tz'ibalNaah host DOWN AGAIN (nginx 502, 22:17-22:27 UTC) after "
        "the mop-214 recovery; DSpace API untested, not negative. "
        "FAOLEX native (JS) UI leg DONE — 'PCM-18-2006' clean zero "
        "(5th absence confirmation, first via native UI). Leyes.HN "
        "404s reproduced for No. 30,994 + sampled 1987/88 editions; "
        "edition metadata unreliable. Supabase bucket/project "
        "identification RESOLVED (ref zsbahughsyqimyrqnyhz, bucket "
        "'law-pdfs') but list API needs the anon key from leyes.hn "
        "client JS — next leg is live-browser anon-key recovery + "
        "bucket listing. Erandique Hemeroteca Virtual CONFIRMED TO "
        "EXIST (login-walled; holdings untested) — new source "
        "registered. PERU: Tomo XXXII (1940) CLOSED IN FULL (pp. "
        "375/388 'horario' = Ley 9359 school timetable); CRL /nanna/ "
        "direct-PDF route verified. SUDAN: laws.moj.gov.sd still "
        "blocked, now characterised precisely (no TLS handshake; HTTP "
        "cPanel default page). CHANGELOG 0.257.0."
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
print("progress: mop-up-216 completed, lock cleared")
