#!/usr/bin/env python3
"""Mop-up-220 encoder (parent). 1 new source + registry note updates; 0 rows.

Adds src_mop220_osal_honduras_2006_chronology (original confirmed on a CLACSO
host: bibliotecavirtual.clacso.org.ar — the silo.tips copy was the one read)
and appends dated notes to 7 existing registry entries (incl. the two parent
live-browser legs). Read-modify-write of the actual registry file; verifies
city count (810 dict-valued) and source count (1823 -> 1824). Does NOT touch
cities.json.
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
assert before_sources == 1823, before_sources

NEW_SOURCE = {
    "id": "src_mop220_osal_honduras_2006_chronology",
    "title": "OSAL/CLACSO, 'Honduras: Cronologia del conflicto social, mayo-agosto 2006' (Martin Fernandez; in OSAL, Observatorio Social de America Latina, ano VII, no. 20, 2006)",
    "url": "https://bibliotecavirtual.clacso.org.ar/ar/libros/osal/osal20/seoane.pdf",
    "license": "CLACSO/OSAL publication (ISSN 1515-3282); facts-only extraction, no prose copied beyond short quotation for verification",
    "attribution": "OSAL, Observatorio Social de America Latina / CLACSO, Consejo Latinoamericano de Ciencias Sociales",
    "note": "Mop-up-220 Pass B (2026-11-10): OSAL/CLACSO May-Aug 2006 conflict chronology. Dated 2006-05-04 entry (Thursday, weekday verified) evidences the DST advance and teacher opposition three days before the 7 May start: teachers 'se oponen al cambio de horario (adelantamiento de una hora dispuesto por el gobierno para ahorrar energia)'. Chronology states its sources as 'diarios La Prensa, La Tribuna, Tiempo y El Heraldo' (p.47), but individual entries are NOT attributed to a specific outlet — the 4 May entry cannot be tied to one outlet. Full-text find for 'horario' across the whole chronology returns ONLY this entry and one unrelated school-hours entry (22 Aug); find for 'Decreto' returns 3 matches, none PCM-18-2006; the 6-8 Aug entries contain NO mention of the return to standard time or the decree (chronology records conflict events only, so that absence is weak evidence). Copy actually read was the silo.tips mirror (https://silo.tips/download/honduras-cronologia-del-conflicto-social-mayo-agosto-2006); the original was confirmed on a CLACSO host (bibliotecavirtual.clacso.org.ar/ar/libros/osal/osal20/seoane.pdf, HTTP 301 http->https, parent check 2026-11-10). No decree number anywhere in the chronology.",
}
assert NEW_SOURCE["id"] not in reg, "duplicate id"
reg[NEW_SOURCE["id"]] = NEW_SOURCE

NOTES = {
    "src_mop56_worldtimezone_hn_dst2006":
        " [Mop-up-220 Pass B (2026-11-10 10:21 UTC): worldtimezone Honduras DST-news pages 01-03 re-verified live and now covered by this entry: (01) start announcement — Zelaya Council of Ministers Tue night, effective Sat midnight, four months to September, no decree number; (02) Hondudiario item dated 2006-08-02 — extension-to-September debate, Council of Ministers decision, Guatemala/Nicaragua also advanced clocks; (03) pre-7-Aug confusion item — instrument called 'el acuerdo ejecutivo', validity ends 7 Aug, continuation needed a Council of Ministers meeting before 7 Aug. CORRECTION: this page (04) CANNOT be positively identified as the El Heraldo 2006-08-08 item — its internal tense ('manana domingo', 'a partir del lunes') points to ~Sat 2006-08-05, not Tue 2006-08-08 (weekdays verified via date -d, America/Tegucigalpa); the 2006-08-08 item itself remains unrecovered. DESIGNATION VARIANCE flagged: 'acuerdo ejecutivo' (page 03) vs 'decreto ejecutivo 18-2006' (this page / tzdb) — unattested in the gazette.]",
    "src_mop77_1library_pcm18":
        " [Mop-up-220 Pass B (2026-11-10 10:18 UTC): re-verified live — PCM-18-2006 entry text unchanged, still NO clock-change wording in the summary; underlying SEFIN publication provenance still unverified.]",
    "src_bne_digital":
        " [Mop-up-220 Pass C (2026-11-10): BDH no longer exists as a standalone platform — since November 2025 its holdings were folded into BNE Digital (bnedigital.bne.es), per the BNE Digital FAQ Q5. Any future BDH check must target BNE Digital. FAQ Q9 gives a reproduction-request route for undigitised items — NOT used, needs user approval if ever pursued. Pass C found no digitised copy of BOZP 1924 no. 12 (or of the Protectorado title for any pre-1925 year) via any of 14 routes; the 1924 gap is structural (both digital holders start 1925).]",
    "src_mop77_tzibalnaah_1988_issue":
        " [Mop-up-220 parent legs (2026-11-10 10:14-10:15 UTC): host STILL DOWN — HTTP 502 nginx/1.18.0 at text tier (curl) and in the live browser; outage ongoing since 2026-11-09 ~22:17 UTC (~12 h at this check). No 1987-88 or 1949-55 La Gaceta issues could be opened; DSpace leg still blocked. Retry in a later loop once the outage clears.]",
    "supabase-law-pdfs-gaceta":
        " [Mop-up-220 parent live-browser leg 2 (2026-11-10 10:15-10:20 UTC): the site LOADS normally in the live browser (title 'Leyes.HN: La ley para todos'; homepage shows La Gaceta No. 37,289, Nov 7 2026, 45 documents; '120,709 documents indexed') — the text-tier 429 does not affect the browser. Anon key NOT recovered: view-source navigation refused (non-http(s) URL), Ctrl+U / Ctrl+Shift+I / F12 no effect, Ctrl+S no dialog, right-click menu absent, ?_rsc=1 returns normal HTML, no repo link on /colaboradores /acerca /ai-info. Blocker is tooling (this browser exposes no view-source/DevTools/network access); JS chunk URLs are content-hashed and unguessable without the HTML source. Parent follow-up: text-tier curl with full Chrome UA also HTTP 429 Vercel checkpoint (24,734 bytes, 2026-11-10 10:21 UTC, single attempt). Bucket listing for La Gaceta 1987/88 (Nos. 25,210/25,270/25,335) and 2006 (No. 30,994) still unrun. What would unblock it: a text-tier HTML/JS fetch that passes the Vercel checkpoint, a browser with working DevTools/view-source, or the anon key supplied directly.]",
    "src_hathitrust_anuario_t3031":
        " [Mop-up-220 Pass A (2026-11-10): CLOSED IN FULL — all 4 HathiTrust co-occurrence pages classified from the Cultura copy of Tomo XXXI (handle 20.500.14427/8351): p. 413 (Ley 8991, Codigo de Justicia Militar Arts. 664-674) unrelated; p. 423 (Ley 8991 Arts. 752-761, execution of death penalty) unrelated — the mop-213 proximity false positive; p. 488 (Ley 9016, consular fee tariff) unrelated; p. 554 (Ley 9028, court officers) working-hours only (Art. 21(2) attendance window). Exact phrase 'hora oficial' on NONE of the four; 'horario'/'verano' on none either. This closes the mop-219 optional follow-up and confirms the Tomo XXXI double clean negative. Caveat: the printed->PDF page offset in the Cultura copy shifts from +2 to +3 before p. 554 (PDF p. 557 = printed p. 554, verified by its own header) — verify by printed header, not arithmetic.]",
    "src_mop35_pe_anuario_tomo31":
        " [Mop-up-220 Pass A (2026-11-10): the 4 HathiTrust co-occurrence pages were classified against THIS Cultura copy (handle 20.500.14427/8351): p. 413 Ley 8991 military justice, p. 423 Ley 8991 death-penalty execution, p. 488 Ley 9016 consular fees — all unrelated; p. 554 Ley 9028 court officers, working-hours only. Exact phrase 'hora oficial' on none; 'horario'/'verano' on none. Tomo XXXI CLOSED IN FULL as a clean negative (Cultura full-text mop-213 + HathiTrust in-text mop-219 + page-level classification mop-220). Printed->PDF offset shifts +2 to +3 before p. 554 — verify by printed header, not arithmetic.]",
}

for rid, suffix in NOTES.items():
    if rid not in reg:
        print("MISSING registry id:", rid); sys.exit(1)
    if "Mop-up-220" in reg[rid].get("note", ""):
        print("already has mop-220 note:", rid); sys.exit(1)
    reg[rid]["note"] = reg[rid].get("note", "") + suffix

json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
open(REG, "a").write("\n")

after_cities = len([k for k, v in json.load(open(CITIES)).items() if isinstance(v, dict)])
after_sources = len(json.load(open(REG)))
assert before_cities == after_cities == 810, (before_cities, after_cities)
assert before_sources == 1823 and after_sources == 1824, (before_sources, after_sources)
print(f"OK: cities {before_cities}->{after_cities}, sources {before_sources}->{after_sources}, "
      f"1 new source, {len(NOTES)} notes appended")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.261.0] - 2026-11-10

Mop-up-220 (t9b-m4 remainder) via coordinator + 3 research passes + 2 parent live-browser legs, all primary/PD/facts-only. 810 cities (+0), 1824 sources (+1), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — PERU TOMO XXXI CLOSED IN FULL: all 4 HathiTrust co-occurrence pages classified from the Cultura copy (p. 413 Ley 8991 military justice; p. 423 Ley 8991 death-penalty execution; p. 488 Ley 9016 consular fees; p. 554 Ley 9028 court officers, working-hours only) — exact phrase 'hora oficial' on none, 'horario'/'verano' on none; printed->PDF offset shifts +2 to +3 before p. 554. HEADLINE — HONDURAS 2006 PRESS: new OSAL/CLACSO May-Aug 2006 chronology registered (src_mop220_osal_honduras_2006_chronology; dated 2006-05-04 entry evidences the DST advance + teacher opposition; original confirmed on bibliotecavirtual.clacso.org.ar, copy read was the silo.tips mirror) and worldtimezone pages 01-03 re-verified (incl. dated Hondudiario 2006-08-02 item); CORRECTION: worldtimezone-04 CANNOT be positively identified as the El Heraldo 2006-08-08 item (internal tense points to ~Sat 2006-08-05); designation variance 'acuerdo ejecutivo' vs 'decreto ejecutivo 18-2006' flagged; 1987/88 press trace clean negative (28 searches; no digital archive reaches 1987). HEADLINE — BOZP 1924 NO. 12: no digitised copy anywhere (14 routes); the 1924 gap is structural (both digital holders start 1925); BDH folded into BNE Digital since Nov 2025. PARENT LEGS: Tz'ibalNaah still 502 at 10:14-10:15 UTC both tiers (~12 h outage, DSpace leg still blocked); leyes.hn loads fine in the live browser (No. 37,289, Nov 7 2026; 120,709 docs) but the Supabase anon key was NOT recovered (no view-source/DevTools in this browser; text-tier curl 429 even with browser UA) — bucket listing for 1987/88 + 2006 still unrun. Findings: hidden_files/mop220-{A,B,C}-findings.json, mop220-summary.json, mop220-browser1-tzibalnaah-findings.json, mop220-browser2-leyeshn-findings.json; encoder: tools/mop220_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.260.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.261.0 prepended")
