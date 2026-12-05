"""Mop-up-176 encoder: Gaceta preambles leg (Tetuan 1918-1925), no rows.

The residual question from mop-up-173 was whether the ORIGINAL Gaceta
de Madrid preambles of the 1918, 1919 and 1924 summer-time decrees
contain a territorial clause that the operative articles lack. A live
BOE Gazeta leg on 2026-11-04 read all three preambles in full from the
original scanned pages. Finding, uniformly negative: no preamble and
no operative article in any of the three decrees contains a
territorial-scope clause. None mentions Peninsula, Balearic Islands,
Canary Islands, Morocco, the Spanish Protectorate in Morocco,
possessions, colonies or territories. The only geographic wording is
general (1918: Spain / our country; 1919: international communications
and national economic interests; 1924: Spanish timetable / national
economy). This closes the preamble leg; it decides nothing about
Tetuan practice, and NO Tetuan row is derived from these decrees.

This script therefore writes no city rows. It only enriches the three
already-registered Gaceta entries with the preamble finding (and fills
the 1924 entry's empty URL with its BOE-A per-decree PDF), then
regenerates ATTRIBUTIONS.md. Cities count must stay 809 and the
registry count must stay 1595.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

cities_path = os.path.join(DB, "data", "cities.json")
reg_path = os.path.join(DB, "sources", "registry.json")

cities = json.load(open(cities_path))
n_cities = len(cities) - (1 if "_note" in cities else 0)
assert n_cities == 809, f"unexpected city count: {n_cities}"
assert "tetouan-ma" in cities, "tetouan-ma entry must still exist"

reg = json.load(open(reg_path))
assert len(reg) == 1595, f"unexpected source count: {len(reg)}"

ADDENDA = {
    "src_es_gaceta_1918_rd_hora_verano": (
        " Mop-up-176 (2026-11-04, live BOE Gazeta leg): the full "
        "EXPOSICION preamble was read from the original Gaceta page "
        "(BOE-A-1918-1851, p. 26; note BOE-A-1918-1850 is the p. 25 issue "
        "summary, not the decree). Per-decree PDF: "
        "https://www.boe.es/datos/pdfs/BOE//1918/094/A00026-00026.pdf "
        "Preamble + articles contain NO territorial-scope clause: no "
        "mention of Peninsula, Balearics, Canaries, Morocco, the "
        "Protectorate, possessions, colonies or territories; only "
        "general wording (Spain / our country). Scope-silent, not "
        "scope-excluding; no Tetuan row follows."
    ),
    "src_es_gaceta_1919_rd_hora_verano": (
        " Mop-up-176 (2026-11-04, live BOE Gazeta leg): the full "
        "EXPOSICION preamble was read from the original Gaceta pages "
        "(BOE-A-1919-2091, pp. 1217-1218). Per-decree PDFs: "
        "https://www.boe.es/datos/pdfs/BOE//1919/088/A01215-01217.pdf and "
        "https://www.boe.es/datos/pdfs/BOE//1919/088/A01218-01218.pdf "
        "Preamble + articles contain NO territorial wording at all "
        "(only international communications and national economic "
        "interests, in general terms). Heading in the text is "
        "Ministerio de Abastecimientos, though the BOE search summary "
        "lists Fomento. Scope-silent; no Tetuan row follows."
    ),
    "src_es_gaceta_1924_rd_hora_verano": (
        " Mop-up-176 (2026-11-04, live BOE Gazeta leg): the full "
        "EXPOSICION preamble was read from the original Gaceta page "
        "(BOE-A-1924-3745, p. 178). Per-decree PDF: "
        "https://www.boe.es/datos/pdfs/BOE//1924/099/A00178-00178.pdf "
        "Preamble + articles contain NO territorial-scope clause: no "
        "mention of Peninsula, Balearics, Canaries, Morocco, the "
        "Protectorate, possessions, colonies or territories; only "
        "general wording (Spanish timetable / national economy). "
        "Scope-silent; no Tetuan row follows."
    ),
}

for key, addendum in ADDENDA.items():
    assert key in reg, f"missing registry entry {key}"
    assert "Mop-up-176" not in reg[key].get("note", ""), f"{key} already updated"
    reg[key]["note"] = reg[key].get("note", "") + addendum

reg["src_es_gaceta_1924_rd_hora_verano"]["url"] = (
    "https://www.boe.es/datos/pdfs/BOE//1924/099/A00178-00178.pdf"
)

with open(reg_path, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=2)
    f.write("\n")

reg2 = json.load(open(reg_path))
assert len(reg2) == 1595, f"registry count changed: {len(reg2)}"
cities2 = json.load(open(cities_path))
assert len(cities2) - (1 if "_note" in cities2 else 0) == 809

sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata

compile_tzdata.regenerate_attributions(DB)
print("mop-up-176: 0 new rows; 809 cities; 1595 sources (3 notes enriched, 1924 URL filled); ATTRIBUTIONS.md regenerated")
