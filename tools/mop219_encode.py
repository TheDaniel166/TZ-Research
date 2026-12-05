#!/usr/bin/env python3
"""Mop-up-219 encoder (parent). Registry note updates only; 0 rows, 0 new sources.

Appends dated notes to existing registry entries. Read-modify-write of the
actual registry file; verifies city count (810) and source count (1823)
unchanged afterwards. Does NOT touch cities.json.
"""
import json, sys
from pathlib import Path

DB = Path(__file__).resolve().parents[1]
REG = DB / "sources" / "registry.json"
CITIES = DB / "data" / "cities.json"

reg = json.load(open(REG))
before_cities = len([k for k, v in json.load(open(CITIES)).items() if isinstance(v, dict)])
before_sources = len(reg)

NOTES = {
    "google-books-la-gaceta-honduras":
        " [Mop-up-219 Pass A (2026-11-10 07:16-07:17 UTC): 4 text-tier searches surfaced NO other full-view La Gaceta year volume beyond 1948/1954 covering Jun-Dec 1948 or Jan-Sep 1954 — weak negative only; the 1984 full-view edition does not cover the target windows; 1948/1954 volume IDs still unrecovered at text tier (closed leg, not re-attempted). The mop-218 live-browser Search-inside leg for the 1948/1954 volumes is CLOSED (bounded negative; bracket (1947-11-25, 1987-05-03] stands).]",
    "supabase-law-pdfs-gaceta":
        " [Mop-up-219 Pass A (2026-11-10 07:16:43 UTC): text-tier curl to https://leyes.hn/ still HTTP 429 Vercel checkpoint (24,738 bytes, X-Vercel-Mitigated: challenge); anon key NOT recovered, no chunk fetched, no retry; live-browser DevTools leg or unblocked environment still required.]",
    "src_mop77_tzibalnaah_1988_issue":
        " [Mop-up-219 Pass A (2026-11-10 07:16:42-43 UTC): host STILL DOWN — HTTP 502 nginx/1.18.0 on homepage and /server/api. CORRECTION to mop-218: the '~30 h' outage duration is WITHDRAWN as an arithmetic error — the current outage began 2026-11-09 22:17 UTC (after the host loaded normally at 16:16 UTC that day, mop-214), so it was ~6 h at mop-218's 04:18 UTC check and ~9 h at this check. Retry in a later loop once the outage clears.]",
    "src_hathitrust_anuario_t3031":
        " [Mop-up-219 live-browser leg browser2 (2026-11-10 07:15-07:17 UTC): RESOLVED as a double clean negative with the Cultura copy — in-text search on mdp.35112102882216: exact-phrase 'hora oficial' 0 hits, 'horario de verano' 0 hits; unquoted 'hora oficial' gives 4 pages (#769 p. 413, #779 p. 423, #844 p. 488, #910 p. 554) as word co-occurrence only, no snippets (Limited search-only access). The 2026-10-18 unquoted match is explained as co-occurrence, not a phrase. Optional low-value follow-up: classify the 4 pages in the Cultura copy of Tomo XXXI (handle 20.500.14427/8351).]",
    "src_googlebooks_anuario_1946":
        " [Mop-up-219 Pass B (2026-11-10 ~07:16 UTC): 'relojes' snippet retry again HTTP 429 (one permitted retry; tool made 3 attempts, retry_exhausted) — exact law title/wording on pp. 253-254 still unreadable; tax closure stands. Standing alternative route: CRL record 708354 per-page PDFs (src_anuario_1946_crl).]",
    "src_archive_org_fo413_morocco":
        " [Mop-up-219 live-browser leg browser1 (2026-11-10 07:15-07:16 UTC): RESOLVED as a catalogue question — TNA's own Discovery catalogue DOES describe FO 413/80 as Part 67 ('Further Correspondence Part LXVII', Jul-Dec 1930, record C1368143, https://discovery.nationalarchives.gov.uk/details/r/C1368143), and it is NOT digitised ('This record has not been digitised and cannot be downloaded'). The mop-216 attribution was correct; the archive.org file named FO_413_80 (contents Part 68, Jan-Jun 1931) is a mislabelled scan and FO_413_81 duplicates it, so no Part 67 file exists in that item. What stays open is only the CONTENTS: Part 67 ('Greenwich'/Tangier time, Jul-Dec 1930) is unread anywhere — Kew viewing / TNA copy request is the only route (needs approval, no enquiry sent).]",
    "src_sd_moj_gazette":
        " [Mop-up-219 Pass C (2026-11-10 07:16:20-22 UTC): re-verified blocked — HTTPS curl 52 empty reply, HTTP cPanel default-page stub only; identical to mop-216/217/218. Resolution 352/2017 gazette issue/date still open, low priority.]",
    "src_anuario_1939_crl":
        " [Mop-up-219 Pass B (2026-11-10): CRL record 708343 is NOT a second Tomo XXXI scan — its p. 39 prints 1920 laws (Ley 4198, Leguia, Dec 1920); the '39' in its search title is an OCR/index artifact. CRL Tomo XXXI remains record 708363 only.]",
    "src_mop213_anuario_1938_cultura":
        " [Mop-up-219 Pass B (2026-11-10 07:17:15 UTC): Cultura full discover-search listing verified the repository holds Anuario de la Legislación Peruana Tomos I-XXXI only (1907-1939, collection handle 20.500.14427/8976) — NO Tomo XXXII (1940, confirms mop-213) and NO Tomo XXXVIII (1946, newly verified).]",
}

for rid, suffix in NOTES.items():
    if rid not in reg:
        print("MISSING registry id:", rid); sys.exit(1)
    if "Mop-up-219" in reg[rid].get("note", ""):
        print("already has mop-219 note:", rid); sys.exit(1)
    reg[rid]["note"] = reg[rid].get("note", "") + suffix

json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
open(REG, "a").write("\n")

after_cities = len([k for k, v in json.load(open(CITIES)).items() if isinstance(v, dict)])
after_sources = len(json.load(open(REG)))
assert before_cities == after_cities == 810, (before_cities, after_cities)
assert before_sources == after_sources == 1823, (before_sources, after_sources)
print(f"OK: cities {before_cities}->{after_cities}, sources {before_sources}->{after_sources}, "
      f"{len(NOTES)} notes appended")
