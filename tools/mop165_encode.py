#!/usr/bin/env python3
"""Mop-up-165: t9b-m4 Spanish protectorate, BVPH July 1956 re-check.

Live browser 2026-11-03 13:13-13:20 UTC. BVPH publication 1000485,
'Boletin oficial de la zona norte de Marruecos' (Tetuan), July 1956
issues nos. 27-30: SUMARIO visual read + seven-term in-document search,
all clean negatives (details in hidden_files/mop165-summary.json).

MERGE NOTE (honest): at merge this leg was found to largely replicate
mop-up-155 (July OCR search) and mop-up-156 (meridiano/Greenwich
re-search). The genuinely new element is the visual SUMARIO read per
issue, which mop-up-155 had explicitly not done. Note-only update to
the tetouan-ma 1956-07-01 estimated row; 0 new sources; 0 new rows.
Cities 809 (+0), sources 1588 (+0). Read-modify-write only.
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_path = os.path.join(BASE, "data", "cities.json")
reg_path = os.path.join(BASE, "sources", "registry.json")

with open(cities_path, encoding="utf-8") as f:
    cities = json.load(f)
n_before = len(cities) - (1 if "_note" in cities else 0)
assert n_before == 809, n_before

with open(reg_path, encoding="utf-8") as f:
    reg = json.load(f)
assert len(reg) == 1588, len(reg)
assert "src_es_bvph_boznm_1956_07" in reg

city = cities["tetouan-ma"]
row = [o for o in city["overrides"] if o["at_utc"].startswith("1956-07-01")][0]
assert row["offset_before_s"] == 3600 and row["offset_after_s"] == 0
assert row["certainty"] == "estimated"
assert "Mop-up-165" not in row["note"]
row["note"] += (
    " Mop-up-165 (3 Nov 2026, live browser 13:13-13:20 UTC): BVPH JULY "
    "1956 RE-CHECK, worked as a bank item; row UNCHANGED. MERGE NOTE: "
    "this leg largely REPLICATES mop-up-155 (July OCR search) and "
    "mop-up-156 (meridiano/Greenwich re-search) -- it was dispatched "
    "without re-reading those summaries first, and future chunks must "
    "check mop155-158 before re-dispatching any 1956 BVPH leg. Its "
    "genuinely new element is a visual read of each July issue's "
    "SUMARIO (scan p. 2), which mop-up-155 explicitly had not done "
    "(OCR only). BVPH publication 1000485, 'Boletin oficial de la "
    "zona norte de Marruecos' (Tetuan): no. 27 (6 July, 14 pp., path "
    "1000126920) hora 1 hit, scan p. 12, an examination-duration "
    "snippet only, rest zero; no. 28 (13 July, 6 pp., path 1000126921) "
    "all seven terms zero (one transient viewer timeout during the "
    "meridiano search resolved on re-observation to 'No se han "
    "obtenido resultados'); no. 29 (20 July, 12 pp., path 1000126922) "
    "all zero; no. 30 (27 July, 10 pp., path 1000126923) all zero. "
    "Terms: hora, reloj, adelanto, retraso, meridiano, Greenwich, "
    "horario. CLEAN NEGATIVE: no legal-time, clock-advance/retard, "
    "time-zone-change, Tetouan-time, or Moroccan-time-extension item "
    "in any July 1956 issue, and no SUMARIO heading about legal time "
    "in any issue -- confirming the mop-up-155/156 negatives. CAVEAT: "
    "negatives rest on BVPH in-document OCR search plus SUMARIO "
    "visual reads; OCR misreadings cannot be entirely excluded. No "
    "sign-in, payment, subscription, or verification wall. This "
    "estimated row stands."
)

with open(cities_path, "w", encoding="utf-8") as f:
    json.dump(cities, f, indent=2, ensure_ascii=False)
    f.write("\n")

with open(cities_path, encoding="utf-8") as f:
    cities2 = json.load(f)
n_after = len(cities2) - (1 if "_note" in cities2 else 0)
assert n_after == n_before, (n_before, n_after)
print(f"cities {n_before} -> {n_after}; tetouan-ma 1956 row note-only; 0 new rows/sources")
