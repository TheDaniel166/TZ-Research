#!/usr/bin/env python3
"""Mop-up-164: t9b-m4 Spanish protectorate, SGG body-level 'heure'
isolation for Bulletin Officiel nos. 2300 and 2301 (1956).

Live browser 2026-11-03 10:14-10:39 UTC. Both full PDFs on sgg.gov.ma
(French translation edition) were read page by page. RESULT: clean
negative -- no legal-time, clock-advance/retard, Tangier-time, or
time-zone-change item in the body of either issue. The 2301
truck-circulation-hours sommaire hit is confirmed in the body as a
temporary petrol-saving circulation restriction, not a legal-time
change; the 2300 items are museum opening hours and exam timings only.
CAVEATS: the PDFs are scanned images with no usable text layer, so
this was a visual page-by-page read (2300: 23 pp.; 2301: 26 pp.), not a
machine OCR search -- a tiny incidental mention inside dense body text
could in principle have been missed visually, but no heading, sommaire
entry, or body item about legal time or Tangier time was seen.
DISCREPANCY: the 2300 Casablanca-port-overtime sommaire hit from
mop-up-163 was NOT reproduced in the French translation PDF actually
opened (neither its sommaire pp. 1339-1340 nor its body pp. 1341-1361
contains such an item); it may belong to a different edition/part or
to the search index. This does not affect the legal-time conclusion
(overtime hours are not a clock-change disposition), but the port item
itself is unverified in this PDF. Masthead-vs-listing date notes: BO
2300 masthead 23 Nov 1956 vs SGG listing 22 Nov; BO 2301 masthead 30 Nov
1956 vs listing 29 Nov.
NO Tangier rows written: Tangier is still not added on the
Africa/Casablanca seed, because its offset remains unresolved.
Note-only update to the tetouan-ma 1956-07-01 estimated row.
0 new sources (both BO PDFs were already registered).
Cities 809 (+0), sources 1588 (+0), 0 new rows. Read-modify-write only.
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
n_reg_before = len(reg)
assert n_reg_before == 1588, n_reg_before
assert "src_ma_sgg_bo_2300_1956" in reg
assert "src_ma_sgg_bo_2301_1956" in reg

city = cities["tetouan-ma"]
row = [o for o in city["overrides"] if o["at_utc"].startswith("1956-07-01")][0]
assert row["offset_before_s"] == 3600 and row["offset_after_s"] == 0
assert row["certainty"] == "estimated"
assert "Mop-up-164" not in row["note"]
row["note"] += (
    " Mop-up-164 (3 Nov 2026, live browser 10:14-10:39 UTC): SGG "
    "BODY-LEVEL 'heure' ISOLATION FOR BO 2300/2301, worked as a bank "
    "item; row UNCHANGED and NO Tangier rows written -- Tangier's "
    "offset remains unresolved and Tangier is still not added on the "
    "Africa/Casablanca seed. Both full PDFs on sgg.gov.ma (French "
    "translation edition) were read page by page: BO 2300 (masthead "
    "23 Nov 1956, BO pp. 1339-1361, 23 pp.) and BO 2301 (masthead "
    "30 Nov 1956, BO pp. 1363-1388, 26 pp.). CLEAN NEGATIVE: no "
    "legal-time, clock-advance/retard, Tangier-time, or time-zone-"
    "change item in either body. BO 2300 hour items are museum "
    "opening hours and police-exam timings only; BO 2301 hour items "
    "are the temporary petrol-saving truck-circulation restrictions "
    "(the mop-up-163 sommaire hit, confirmed in the body as "
    "circulation hours, not legal time) plus agriculture-exam "
    "timings; 'Tanger' in 2301 occurs only in geographic, non-time "
    "contexts. CAVEAT: the PDFs are scanned images with no usable "
    "text layer, so this was a visual page-by-page read, not a "
    "machine OCR search -- a tiny incidental mention inside dense "
    "body text could in principle have been missed visually, but no "
    "heading, sommaire entry, or body item about legal time or "
    "Tangier time was seen. DISCREPANCY FLAGGED: the BO 2300 "
    "Casablanca-port-overtime sommaire hit from mop-up-163 was NOT "
    "reproduced in the French translation PDF actually opened "
    "(neither sommaire pp. 1339-1340 nor body pp. 1341-1361 contains "
    "such an item); it may belong to a different edition/part or to "
    "the search index, and the port item itself is unverified in "
    "this PDF -- this does not affect the legal-time conclusion, "
    "since overtime hours are not a clock-change disposition. "
    "Masthead-vs-listing date notes: BO 2300 masthead 23 Nov 1956 "
    "vs SGG listing 22 Nov; BO 2301 masthead 30 Nov 1956 vs listing "
    "29 Nov. No sign-in, payment, subscription, proxy, or mirror. "
    "NEXT: GPA page-image confirmation (third attempt) once the "
    "viewer is stable; full-text OCR of gap issues 2289/2290/2305; "
    "Tangier zone bulletin / BGAT holdings; Tetouan 1956 exact "
    "day/hour; BVPH no. 39 inquiries only; BNE Diario de Africa "
    "once verification passes; Ifni tracks; 1918-25 via non-BVPH "
    "holdings. This estimated row stands."
)

with open(cities_path, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=1)
    f.write("\n")

cities2 = json.load(open(cities_path))
n_after = len(cities2) - (1 if "_note" in cities2 else 0)
assert n_after == n_before, (n_before, n_after)
assert len(json.load(open(reg_path))) == n_reg_before
print("cities %d -> %d; registry %d -> %d; 0 new rows"
      % (n_before, n_after, n_reg_before, n_reg_before))

entry = """## [0.205.0] - 2026-11-03

Mop-up-164 (t9b-m4-spanish-protectorate, SGG body-level 'heure' isolation for BO 2300/2301): the tetouan-ma 1956-07-01 estimated +01 -> +00 row is UNCHANGED (instant, offsets, certainty; note only); 809 cities (+0), 1588 sources (+0), 0 new rows, validate 13/13, merged chain unchanged. HEADLINE: the body-level check left open by mop-up-163 now lands as a clean negative -- neither late-November 1956 Bulletin Officiel issue contains a legal-time, clock-change, or Tangier-time item, so the SGG 2300/2301 leg is closed and Tangier is still deliberately NOT added to the database on the Africa/Casablanca seed, its offset remaining unresolved. Live browser 10:14-10:39 UTC, both full PDFs on sgg.gov.ma (French translation edition) read page by page. BO 2300 (masthead 23 Nov 1956, BO pp. 1339-1361, 23 pp.): hour items are museum opening hours and police-exam timings only; no legal-time, meridian, Greenwich, or Tangier-time item. BO 2301 (masthead 30 Nov 1956, BO pp. 1363-1388, 26 pp.): the mop-up-163 truck-circulation-hours sommaire hit is confirmed in the body as a temporary petrol-saving circulation restriction (Saturdays/Sundays), not a legal-time change, with a companion petrol-vehicle restriction and agriculture-exam timings; 'Tanger' occurs only in geographic, non-time contexts. CAVEATS, stated plainly: the PDFs are scanned images with no usable text layer, so this was a visual page-by-page read, not a machine OCR search -- a tiny incidental mention inside dense body text could in principle have been missed visually, but no heading, sommaire entry, or body item about legal time or Tangier time was seen. DISCREPANCY FLAGGED: the BO 2300 Casablanca-port-overtime sommaire hit from mop-up-163 was NOT reproduced in the French translation PDF actually opened (neither sommaire pp. 1339-1340 nor body pp. 1341-1361 contains such an item); it may belong to a different edition/part or to the search index, and the port item itself is unverified in this PDF -- this does not affect the legal-time conclusion, since overtime hours are not a clock-change disposition. Masthead-vs-listing date notes: BO 2300 masthead 23 Nov 1956 vs SGG listing 22 Nov; BO 2301 masthead 30 Nov 1956 vs listing 29 Nov. No sign-in, payment, subscription, proxy, or mirror anywhere. Bank item t9b-m4-spanish-protectorate worked, still open (Tangier: GPA page-image confirmation, third attempt, once the viewer is stable; SGG full-text OCR of gap issues 2289/2290/2305; Tangier zone bulletin / BGAT holdings; Tetouan 1956 exact day/hour; BVPH no. 39 inquiries only; BNE Diario de Africa once verification passes; Ifni tracks; 1918-25 via non-BVPH holdings).
- Findings: hidden_files/mop164-summary.json; encoder: tools/mop164_encode.py.

"""
with open(os.path.join(BASE, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.204.0]"), old[:40]
with open(os.path.join(BASE, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.205.0 prepended")
