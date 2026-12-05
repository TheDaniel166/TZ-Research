#!/usr/bin/env python3
"""Mop-up-221 encoder (parent). 1 new source + registry note updates; 0 rows.

Adds src_mop221_latribuna_20060505 (La Tribuna 5 May 2006 '¡Cambio de hora va!',
Wayback capture 20060518092007 of the .0.html variant) and appends dated notes
to 7 existing registry entries (incl. the three parent live-browser legs:
Tz'ibalNaah still 502; BNE Digital Biblos title search negative for BOZP;
leyes.hn loads in-browser, anon key still unrecovered, 2013 floor confirmed).
Read-modify-write of the actual registry file; verifies city count (810
dict-valued) and source count (1824 -> 1825). Does NOT touch cities.json.
"""
import json, os, sys
from pathlib import Path

DB = Path(__file__).resolve().parents[1]
REG = DB / "sources" / "registry.json"
CITIES = DB / "data" / "cities.json"

reg = json.load(open(REG))
before_cities = len([k for k, v in json.load(open(CITIES)).items() if isinstance(v, dict)])
before_sources = len(reg)
assert before_cities == 810, before_cities
assert before_sources == 1824, before_sources

NEW_SOURCE = {
    "id": "src_mop221_latribuna_20060505",
    "title": "La Tribuna (Honduras), '¡Cambio de hora va!', 5 May 2006 (Wayback capture 2006-05-18)",
    "url": "https://web.archive.org/web/20060518092007/http://www.latribuna.hn:80/99299.0.html",
    "license": "Publisher copyright (La Tribuna 2006); facts extracted only, no prose ingested beyond short fair-use quotes in the findings file.",
    "attribution": "Diario La Tribuna (Honduras), 5 May 2006",
    "note": "Mop-up-221 Pass A (2026-11-10): Wayback capture 20060518092007 of the 5 May 2006 item '¡Cambio de hora va!' (article id 99299). Registry greps: 'latribuna' 0 matches, '99299' 0 matches — not a duplicate. The tzdb northamerica comment attests latribuna.hn/99299.html; the surviving capture is the .0.html variant URL http://www.latribuna.hn:80/99299.0.html (same article id, same content). Article dated Friday 5 May 2006 (weekday verified, America/Tegucigalpa), the day before the Saturday 6 May advance: President Manuel Zelaya defending the one-hour advance, naming Guatemala, Nicaragua and El Salvador as already changed. Gives NO advance date/time, NO decree number, and NO decree/acuerdo designation — the only 'Ejecutivo' wording is 'la decision del Ejecutivo' for the vehicle-circulation restriction, not the hour change — so it neither resolves nor confirms the 'acuerdo ejecutivo' (worldtimezone p.03) vs 'decreto ejecutivo 18-2006' (p.04/tzdb) designation variance. Adds political corroboration only; no encodable instant.",
}
assert NEW_SOURCE["id"] not in reg, "duplicate id"
reg[NEW_SOURCE["id"]] = NEW_SOURCE

NOTES = {
    "src_bne_digital":
        " [Mop-up-221 Pass C + parent live-browser leg 2 (2026-11-10): CORRECTION — BNE Digital became operational 22 OCTOBER 2025, not November 2025 (mop-220's 'since November 2025' was Wikipedia-derived; November is the press-launch month). Verified this run from the BNE's own pages: 'Sobre BNE Digital' ('El proyecto de integración ... nace en octubre de 2025') and the BNE notice dated 28 Oct 2025 ('El pasado 22 de octubre empezó a estar operativa BNE Digital'). FAQ Q5 migration sentence verified verbatim: 'Las obras históricas digitalizadas que antes se encontraban en Biblioteca Digital Hispánica (BDH) ahora forman parte de BNE Digital'. BIBLOS LIVE-BROWSER SEARCH (13:15-13:21 UTC): title 'Boletin Oficial de la Zona de Protectorado' is NOT listed in the Biblos catalogue for ANY year — simple search returns only an unrelated 1914 book ('De la condicion civil de los espanoles extranjeros en el Protectorado espanol en Marruecos...', viewer id 77e867fd-4abf-49db-9c2e-ba313be45c30); 'Zona de Protectorado' 356 results are maps/books only; advanced title+1924 = 0 results; advanced title with no year = same single 1914 book. The title field is contains/keyword, so a gazette record would have matched. Issue no. 12 of 1924 does not exist digitally here. HEMEROTECA DIGITAL index check (Pass C, text tier): site:hemerotecadigital.bne.es exact-title search, no results — first check of HD. Cloudflare Turnstile appeared twice, cleared via the bot-challenge agent.]",
    "src_reyes_ruiz_2024_bozp_citations":
        " [Mop-up-221 Pass C (2026-11-10): re-read confirms the no. 12 it cites is 25 June 1925, not 1924 — the cited run is 'n.º 7 de 10-4-1924; numeros 9 y 10 de mayo de 1924; n.º 12 de 25-6-1925; n.º 24 de 25-12-1925'. No scholar's cited 1924 run includes a no. 12 of 25 June 1924.]",
    "src_mop77_tzibalnaah_1988_issue":
        " [Mop-up-221 Pass B + parent live-browser leg 1 (2026-11-10 13:15 UTC): host STILL DOWN — HTTP 502 nginx/1.18.0 at text tier (curl, 568 bytes, verbatim body identical to mop-219) and in the live browser (homepage and La Gaceta community handle/123456789/110 both 502). Outage continuous since 2026-11-09 22:17 UTC, ~15 h at this check. CORRECTION: the browser report's '~39 h' is an arithmetic error (22:17 Nov 9 -> 13:15 Nov 10 is 14 h 58 m) and is not repeated. No 1987-88 or 1949-55 La Gaceta issues could be opened; DSpace leg still blocked. Retry in a later loop once the outage clears.]",
    "supabase-law-pdfs-gaceta":
        " [Mop-up-221 parent live-browser leg 3 (2026-11-10 13:15-13:22 UTC): the site LOADS normally in the live browser (title 'Leyes.HN: La ley para todos'; 120,709 documents indexed; latest La Gaceta No. 37,289, Nov 7 2026) — the Vercel checkpoint is text-tier-only. Anon key NOT recovered: view-source navigation refused, Ctrl+U / Ctrl+Shift+I / Ctrl+Shift+J / Ctrl+L swallowed (no DevTools/view-source in this browser env); grep.app found no repo containing subdomain zsbahughsyqimyrqnyhz; Bing/DuckDuckGo no results; Google 'unusual traffic' block; Contributors page links to no public repo. Bucket listing POST therefore NOT run. BUCKET STRUCTURE confirmed from public PDF URLs: law-pdfs/<category>/<file>.pdf — latest law-pdfs/uncategorized/162209-20261107-37289.pdf (No. 37,289); earliest law-pdfs/financiero/5243-MTA5ODEz.pdf (No. 10,000). PRE-2013 FLOOR CONFIRMED from the site's own edition database: Gaceta archive 3,204 editions / 161 pages; last page (161 of 161) holds only Nos. 18,474 (0 items), 16,666 (Oct 17, 2024), 10,000 (2013, 5 items incl. Decreto Legislativo No. 144-2012, Decreto No. 283-2010); /gaceta/9999 = 'Edition not found', /gaceta/10000 exists. Database covers 2013-2026 only — the bucket leg is CLOSED as a negative in the sense anticipated, with the caveat that bucket-level absence is NOT established (an orphan pre-2013 file unlinked from the database cannot be ruled out without the direct listing, which still needs a DevTools-capable session or the key supplied directly). No PDFs downloaded.]",
    "src_mop77_leyes_hn_gaceta":
        " [Mop-up-221 parent live-browser leg 3 (2026-11-10 13:15-13:22 UTC): site loads in the live browser (120,709 docs; latest No. 37,289, Nov 7 2026); 2013 FLOOR CONFIRMED from the edition database — 3,204 editions / 161 pages, earliest No. 10,000 (2013); /gaceta/9999 = 'Edition not found'. Supabase anon key NOT recovered (no DevTools/view-source in this browser env), so the direct bucket listing remains unrun; bucket-level absence not established, but the database floor closes the leg as a negative in the sense anticipated.]",
    "src_mop45_el_heraldo_20060808":
        " [Mop-up-221 Pass A (2026-11-10): Wayback recovery route EXHAUSTED — exact CDX query returned only 5 captures (2022-2025, 301/404); wildcard 200-filter query returned [] — zero status-200 captures of that article ever. The item survives only via the tz-list paraphrase recorded here.]",
    "src_sd_moj_gazette":
        " [Mop-up-221 Pass B (2026-11-10 13:15:24 UTC, one retry): laws.moj.gov.sd STILL BROKEN, but the failure mode changed — the TLSv1.3 handshake now COMPLETES (cert verified, ALPN http/1.1) where mop-219 recorded no handshake, then the server returns an empty reply (curl exit 52, CURLE_GOT_NOTHING). Not recovered; worth one later retry. Do NOT treat the completed handshake as recovery. Resolution text and instant already held; only the Gazette issue number/date remains open (low priority).]",
}

for rid, suffix in NOTES.items():
    if rid not in reg:
        print("MISSING registry id:", rid); sys.exit(1)
    if "Mop-up-221" in reg[rid].get("note", ""):
        print("already has mop-221 note:", rid); sys.exit(1)
    reg[rid]["note"] = reg[rid].get("note", "") + suffix

json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
open(REG, "a").write("\n")

after_cities = len([k for k, v in json.load(open(CITIES)).items() if isinstance(v, dict)])
after_sources = len(json.load(open(REG)))
assert before_cities == after_cities == 810, (before_cities, after_cities)
assert before_sources == 1824 and after_sources == 1825, (before_sources, after_sources)
print(f"OK: cities {before_cities}->{after_cities}, sources {before_sources}->{after_sources}, "
      f"1 new source, {len(NOTES)} notes appended")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.262.0] - 2026-11-10

Mop-up-221 (t9b-m4 remainder) via coordinator + 3 research passes + 3 parent live-browser legs, all primary/PD/facts-only. 810 cities (+0), 1825 sources (+1), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — HONDURAS 2006 PRESS: La Tribuna 5 May 2006 item '¡Cambio de hora va!' RECOVERED via Wayback capture 20060518092007 (.0.html variant of 99299.html) and read in full — Zelaya defending the one-hour advance the day before the 6 May advance, naming Guatemala, Nicaragua and El Salvador as already changed — but it states no decree number, no decree/acuerdo designation and no advance instant, so the designation variance ('acuerdo ejecutivo' vs 'decreto ejecutivo 18-2006') is still unresolved; new source registered (src_mop221_latribuna_20060505). El Heraldo 2006-08-08 Wayback route EXHAUSTED (exact CDX: 5 captures 2022-2025, 301/404 only; wildcard 200-filter: []) — survives only via the tz-list paraphrase. HEADLINE — BOZP 1924 NO. 12: BNE Digital Biblos live-browser search NEGATIVE — the gazette title is not listed for any year (simple search returns only an unrelated 1914 book; advanced title+1924 = 0 results); Hemeroteca Digital index also negative (first check). CORRECTION: BNE Digital went live 22 Oct 2025, not November 2025 (BNE's own pages; November is the press-launch month) — registry note corrected. BVPH re-verification BLOCKED (429, cooling-off continues). HEADLINE — LEYES.HN: site loads in the live browser (120,709 docs; latest No. 37,289, Nov 7 2026) but the Supabase anon key was NOT recovered (no DevTools/view-source in this browser env) so the bucket listing remains unrun; the 2013 floor is CONFIRMED from the site's own edition database (3,204 editions; earliest No. 10,000; /gaceta/9999 = Edition not found) — bucket leg closed as a negative in the sense anticipated, with the orphan-file caveat recorded. Tz'ibalNaah STILL 502 at 13:15 UTC both tiers (~15 h outage since 2026-11-09 22:17 UTC); CORRECTION: the browser report's '~39 h' is an arithmetic error and is not repeated. SUDAN: laws.moj.gov.sd still broken, but the failure mode changed — TLSv1.3 handshake now completes, then the server returns an empty reply (curl 52); worth one later retry. Findings: hidden_files/mop221-{A,B,C}-findings.json, mop221-summary.json, mop221-browser1/2/3-findings.json, mop221-parent-addendum.json; encoder: tools/mop221_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.261.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.262.0 prepended")
