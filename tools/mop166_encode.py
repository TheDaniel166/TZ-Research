#!/usr/bin/env python3
"""Mop-up-166: t9b-m4 Spanish protectorate, SGG gap issues full-body read.

Live browser 2026-11-03 16:13-16:40 UTC. Rabat Bulletin Officiel nos.
2289 (7 Sep 1956), 2290 (14 Sep 1956), 2305 (28 Dec 1956) -- the three
issues that 404'd on the gazettes.africa mirror in mop-up-149 and were
therefore never full-text searched -- obtained in full from sgg.gov.ma
and read page by page (95 pp. total), all clean negatives for a
legal-time / clock-change / Tangier / northern-zone time item.

GENUINELY NEW vs prior runs: mop-up-151 had already registered these
three SGG PDFs and run sommaire-level 'heure' searches only; this run
is the first FULL-BODY read, closing the body-level gap. Note-only
update to the tetouan-ma 1956-07-01 estimated row; 0 new sources
(already registered); 0 new rows. Cities 809 (+0), sources 1588 (+0).
Read-modify-write only.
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
for src in ("src_ma_sgg_bo_2289_1956", "src_ma_sgg_bo_2290_1956",
            "src_ma_sgg_bo_2305_1956"):
    assert src in reg, src

city = cities["tetouan-ma"]
row = [o for o in city["overrides"] if o["at_utc"].startswith("1956-07-01")][0]
assert row["offset_before_s"] == 3600 and row["offset_after_s"] == 0
assert row["certainty"] == "estimated"
assert "Mop-up-166" not in row["note"]
row["note"] += (
    " Mop-up-166 (3 Nov 2026, live browser 16:13-16:40 UTC): SGG GAP "
    "ISSUES FULL-BODY READ, worked as a bank item; row UNCHANGED. The "
    "three Rabat Bulletin Officiel issues that 404'd on the "
    "gazettes.africa mirror in mop-up-149 (and were therefore never "
    "full-text searched) were obtained in full from sgg.gov.ma and "
    "read page by page: no. 2289 (masthead 7 September 1956, printed "
    "pp. 1001-1036, 36 pp.), no. 2290 (masthead 14 September 1956, "
    "printed pp. 1037-1076, 40 pp.), no. 2305 (masthead 28 December "
    "1956, printed pp. 1473-1491, 19 pp.). CLEAN NEGATIVE in all "
    "three: no legal-time, clock-change, Tangier-time, or "
    "northern-zone time-extension item. Non-clock hits only: 2289 "
    "p. 1007 hunting hours by sunrise/sunset and p. 1026 Tanger-zone "
    "administrator cessation; 2290 pp. 1038-1039 Dahir 1-56-200 "
    "approving the 5 July 1956 Tanger-zone protocol (no time clause), "
    "p. 1042 zone-nord mehalas pay, p. 1047 Tanger-Fes railway "
    "tariff; 2305 pp. 1474-1476 Dahir 1-56-301 approving the 29 "
    "October 1956 Final Declaration of Tanger (no time clause), "
    "p. 1479 Tribunal regional de Tetouan creation, pp. 1490-1491 "
    "Tanger governor import-certificate services. Terms: heure "
    "legale, heure, avance, retard, changement d'heure, meridien, "
    "Greenwich, Tanger, Tetouan, zone nord. GENUINELY NEW vs "
    "mop-up-151, which had registered these three SGG PDFs and run "
    "sommaire-level 'heure' searches only: this is the first "
    "full-body read of all 95 pages, closing the body-level gap. "
    "CAVEAT: the SGG PDFs are scanned images with no usable text "
    "layer, so this was a visual page-by-page read, not a machine "
    "OCR search. The gazettes.africa 1956 list re-confirmed to jump "
    "2288 to 2291 and end at 2304. No sign-in, payment, or "
    "verification wall on sgg.gov.ma for these PDFs. This estimated "
    "row stands."
)

with open(cities_path, "w", encoding="utf-8") as f:
    json.dump(cities, f, indent=2, ensure_ascii=False)
    f.write("\n")

with open(cities_path, encoding="utf-8") as f:
    cities2 = json.load(f)
n_after = len(cities2) - (1 if "_note" in cities2 else 0)
assert n_after == n_before, (n_before, n_after)
print(f"cities {n_before} -> {n_after}; tetouan-ma 1956 row note-only; 0 new rows/sources")
