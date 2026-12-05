#!/usr/bin/env python3
"""Mop-up-161: t9b-m4 Spanish protectorate, Tangier practice test.

Live browser 2026-11-03 01:22-01:38 UTC, two legs, no clock item for
Tangier found in either, and NO Tangier rows written: the test did not
resolve Tangier's offset, so Tangier is deliberately NOT added as a city
on the Africa/Casablanca seed (that would silently assert a match the
evidence does not establish). Note-only update to the tetouan-ma
1956-07-01 estimated row, recording the test and its open ends.
Registers 2 new sources and regenerates ATTRIBUTIONS.md; prepends
CHANGELOG 0.202.0. Cities 809 (+0), sources 1585 (+2), 0 new rows.
Read-modify-write on disk only.
"""
import json
import os
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_path = os.path.join(BASE, "data", "cities.json")
reg_path = os.path.join(BASE, "sources", "registry.json")

with open(cities_path, encoding="utf-8") as f:
    cities = json.load(f)
n_before = len(cities) - (1 if "_note" in cities else 0)
assert n_before == 809, n_before

with open(reg_path, encoding="utf-8") as f:
    reg = json.load(f)
n_reg_before = len(reg)
assert n_reg_before == 1585, n_reg_before

city = cities["tetouan-ma"]
row = [o for o in city["overrides"] if o["at_utc"].startswith("1956-07-01")][0]
assert row["offset_before_s"] == 3600 and row["offset_after_s"] == 0
assert row["certainty"] == "estimated"
assert "Mop-up-161" not in row["note"]
row["note"] += (
    " Mop-up-161 (3 Nov 2026, live browser 01:22-01:38 UTC): TANGIER "
    "PRACTICE TEST, worked as a bank item; row UNCHANGED and NO "
    "Tangier rows written -- the test did not resolve Tangier's offset, "
    "so Tangier is not added on the Africa/Casablanca seed. LEG A "
    "(Moroccan Bulletin Officiel 1956): Gazettes.Africa mirror of the "
    "1956 run, Nos. 2254-2304 (4 Jan-28 Dec 1956), full-text searched "
    "'heure' (22 docs, all meeting/office/opening hours), 'avance' "
    "(20 docs, promotions/loans, not clocks), 'Tanger' (20 docs, courts/"
    "subscriptions/budgets/police, no clock item), 'meridien' (12 docs, "
    "all 'La Meridienne' company names), 'Greenwich' (0), 'heure "
    "legale' (0), 'heure d'ete' (0), 'hora' (0), 'retard' (7 docs, "
    "delays, not clocks) -- CLEAN for a Tangier clock item as indexed; "
    "July issues Nos. 2280-2283 and Oct-Nov Nos. 2292-2300 covered. "
    "CAVEAT: sgg.gov.ma itself timed out twice and was NOT checked "
    "directly (blocked, not negative), and OCR-missed items are "
    "unexcluded. LEG B (Tangier Gazette, East View GPA MENA open "
    "access, title 'Tangier gazette and al-moghreb al-aksa', run "
    "1949.05.27-1950.12.29, 82 issues, 633 pp.): title searches "
    "'clock' 24 results, 'clocks' 9, 'Greenwich' 3, exact-phrase "
    "'summer time' 0, exact-phrase 'standard time' 0 -- no "
    "phrase-level clock-change notice found. NOT a clean negative: "
    "verbatim context of the five single-word 'clock' candidate pages "
    "near the target dates (1949.09.30 p. 3, 1949.10.07 p. 5, "
    "1950.06.16 p. 5, 1950.10.20 p. 4, 1950.10.27 p. 4) was NOT verified "
    "-- page images loaded blank after repeated reCAPTCHA/Cloudflare "
    "verification alerts (environment replaced once; search then "
    "worked but page opening re-triggered the alert). Also the run "
    "starts 27 May 1949, so the 30 Apr 1949 Spanish advance is "
    "untestable in this run (earlier run ends 1940), and notices "
    "phrased without clock/clocks/Greenwich/summer time/standard time "
    "are unchecked. No sign-in, payment, subscription, or bypass "
    "attempted on either leg. NEXT: verbatim read of the five "
    "'clock' candidate pages once GPA page opening is stable; "
    "direct sgg.gov.ma re-check; Tangier zone bulletin / BGAT "
    "holdings for a Tangier clock instrument. This estimated row stands."
)

new_sources = {
    "src_ma_gazettes_africa_bo_1956_tangier_search": {
        "id": "src_ma_gazettes_africa_bo_1956_tangier_search",
        "title": "Gazettes.Africa mirror, Morocco Gazettes 1956: Bulletin Officiel, Nos. 2254-2304 (4 Jan-28 Dec 1956), full-text search for a Tangier clock item",
        "url": "https://gazettes.africa/gazettes/ma/1956",
        "license": "Public domain -- official government gazette; digitized by archive.gazettes.africa",
        "attribution": "Bulletin Officiel de l'Empire cherifien (Rabat); digitized by archive.gazettes.africa.",
        "note": "Mop-up-161 (live browser 3 Nov 2026, 01:22-01:38 UTC): full-year 1956 Bulletin Officiel run searched 'heure' (22 docs, all non-clock), 'avance' (20, non-clock), 'Tanger' (20, non-clock), 'meridien' (12, company names), 'Greenwich' (0), 'heure legale' (0), 'heure d'ete' (0), 'hora' (0), 'retard' (7, delays) -- clean for a Tangier clock item as indexed. sgg.gov.ma itself timed out twice (blocked, not negative); OCR-missed items unexcluded. No sign-in, payment, or bypass attempted.",
    },
    "src_gpa_tangier_gazette_1949_1950": {
        "id": "src_gpa_tangier_gazette_1949_1950",
        "title": "East View Global Press Archive, Middle Eastern and North African Newspapers (open access): Tangier gazette and al-moghreb al-aksa, run 1949.05.27-1950.12.29 (82 issues, 633 pages), title search for clock-change notices",
        "url": "https://gpa.eastview.com/crl/mena/newspapers/tgma",
        "license": "newspaper (copyrighted); used as evidence of fact / search counts only; no article text ingested",
        "attribution": "Tangier Gazette, via East View Global Press Archive / Center for Research Libraries.",
        "note": "Mop-up-161 (live browser 3 Nov 2026, 01:22-01:38 UTC): title searches 'clock' 24 results, 'clocks' 9, 'Greenwich' 3, exact-phrase 'summer time' 0, exact-phrase 'standard time' 0 -- no phrase-level clock-change notice found. Verbatim context of five 'clock' candidate pages (1949.09.30 p. 3, 1949.10.07 p. 5, 1950.06.16 p. 5, 1950.10.20 p. 4, 1950.10.27 p. 4) NOT verified: repeated reCAPTCHA/Cloudflare alerts, blank page images (environment replaced once). Run starts 27 May 1949, so the 30 Apr 1949 advance is untestable here. No sign-in, payment, subscription, or bypass attempted.",
    },
}
for k, v in new_sources.items():
    assert k not in reg, k
    reg[k] = v

with open(cities_path, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(reg_path, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=2)
    f.write("\n")

cities2 = json.load(open(cities_path))
n_after = len(cities2) - (1 if "_note" in cities2 else 0)
assert n_after == n_before, (n_before, n_after)
assert len(json.load(open(reg_path))) == n_reg_before + 2
print("cities %d -> %d; registry %d -> %d; 0 new rows"
      % (n_before, n_after, n_reg_before, len(reg)))

sys.path.insert(0, os.path.join(BASE, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(BASE)
print("ATTRIBUTIONS.md regenerated")

entry = """## [0.202.0] - 2026-11-03

Mop-up-161 (t9b-m4-spanish-protectorate, Tangier practice test): the tetouan-ma 1956-07-01 estimated +01 -> +00 row is UNCHANGED (instant, offsets, certainty; note only); 809 cities (+0), 1587 sources (+2), 0 new rows, validate 13/13, merged chain unchanged. HEADLINE: no clock item for Tangier was found in either leg, but Tangier is deliberately NOT added to the database on the Africa/Casablanca seed -- the test did not resolve its offset, and adding it would silently assert a match the evidence does not establish. Live browser 01:22-01:38 UTC. LEG A (Moroccan Bulletin Officiel 1956): Gazettes.Africa mirror of the full 1956 run, Nos. 2254-2304, full-text searched 'heure' (22 docs, all meeting/office/opening hours), 'avance' (20, non-clock), 'Tanger' (20, courts/subscriptions/budgets/police, no clock item), 'meridien' (12, 'La Meridienne' company names), 'Greenwich' (0), 'heure legale' (0), 'heure d'ete' (0), 'hora' (0), 'retard' (7, delays) -- clean for a Tangier clock item as indexed, July Nos. 2280-2283 and Oct-Nov Nos. 2292-2300 covered; sgg.gov.ma itself timed out twice and was not checked directly (blocked, not negative), OCR-missed items unexcluded. LEG B (Tangier Gazette, East View GPA MENA open access, run 1949.05.27-1950.12.29, 82 issues, 633 pp.): title searches 'clock' 24, 'clocks' 9, 'Greenwich' 3, exact-phrase 'summer time' 0, 'standard time' 0 -- no phrase-level clock-change notice, but NOT a clean negative: verbatim context of five 'clock' candidate pages near the target dates (1949.09.30 p. 3, 1949.10.07 p. 5, 1950.06.16 p. 5, 1950.10.20 p. 4, 1950.10.27 p. 4) was not verified -- repeated reCAPTCHA/Cloudflare alerts and blank page images (browser environment replaced once; search then worked, page opening re-triggered the alert); the run starts 27 May 1949, so the 30 Apr 1949 advance is untestable in this run, and notices phrased without those search terms are unchecked. No sign-in, payment, subscription, or bypass attempted on either leg. Bank item t9b-m4-spanish-protectorate worked, still open (1956 Tetouan day/hour; no. 39 inquiries only -- BNE issue-level check of Z/1153, BGAT / Moroccan national collections; SGG body-level 'heure' isolation for 2300/2301 and full-text OCR of gap issues 2289/2290/2305; BNE Diario de Africa once verification passes; Tangier practice test -- five GPA 'clock' pages + direct SGG re-check + Tangier zone bulletin; Ifni tracks; 1918-25 via non-BVPH holdings). No payment, subscription, or sign-in anywhere.
- Findings: hidden_files/mop161-summary.json; encoder: tools/mop161_encode.py.

"""
with open(os.path.join(BASE, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.201.0]"), old[:40]
with open(os.path.join(BASE, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.202.0 prepended")
