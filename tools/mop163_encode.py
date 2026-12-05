#!/usr/bin/env python3
"""Mop-up-163: t9b-m4 Spanish protectorate, Tangier SGG re-check + GPA
page-image confirmation attempt.

Live browser 2026-11-03 07:13-07:19 UTC, two legs. LEG A (SGG direct
re-check) LOADED at last after two blocked runs: the 1956 Bulletin
Officiel sommaire search is a clean negative for a Tangier clock item
('heure legale'/'heure légale' 0 results; 'heure' 3 results, none about
legal time or Tangier; 'Tanger' 6 results, none about time, none in
2299-2301). LEG B (GPA Tangier Gazette page images) BLOCKED again at
the document viewer (reCAPTCHA/Cloudflare verification failure, black
viewer): all four snippet-classified pages remain UNCONFIRMED, not
corrected, and no content is invented for pages that did not load.
NO Tangier rows written: Tangier is still not added on the
Africa/Casablanca seed, because its offset remains unresolved.
Note-only update to the tetouan-ma 1956-07-01 estimated row.
0 new sources (the SGG sommaire search engine was already registered).
Cities 809 (+0), sources 1588 (+0), 0 new rows. Read-modify-write only.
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
assert n_reg_before == 1588, n_reg_before
assert "src_ma_sgg_sommaires_search" in reg  # SGG search engine already registered

city = cities["tetouan-ma"]
row = [o for o in city["overrides"] if o["at_utc"].startswith("1956-07-01")][0]
assert row["offset_before_s"] == 3600 and row["offset_after_s"] == 0
assert row["certainty"] == "estimated"
assert "Mop-up-163" not in row["note"]
row["note"] += (
    " Mop-up-163 (3 Nov 2026, live browser 07:13-07:19 UTC): TANGIER "
    "SGG RE-CHECK + GPA PAGE-IMAGE CONFIRMATION ATTEMPT, worked as a "
    "bank item; row UNCHANGED and NO Tangier rows written -- Tangier's "
    "offset remains unresolved and Tangier is still not added on the "
    "Africa/Casablanca seed. LEG A (direct sgg.gov.ma re-check) LOADED "
    "at last after two runs blocked by timeouts: the SGG advanced "
    "sommaire search (rechercheSommairesBO, publication dates "
    "01/01/1956-31/12/1956, exact-expression, anywhere) gives a clean "
    "negative for a Tangier clock item -- 'heure legale' 0 results, "
    "'heure légale' 0 results, 'heure' 3 results none about legal "
    "time or Tangier (BO 2301 truck-circulation hours, BO 2300 "
    "Casablanca port overtime, BO 2278 kilowatt-hour price), 'Tanger' "
    "6 results none about time or clocks (Tangier conference protocol, "
    "Tangier court of appeal, Tangier prosecutor items, Tangier zone), "
    "and no 'Tanger' hit falls in BO 2299-2301. CAVEAT: this is a "
    "sommaire (title/summary) search, not a full-text search of the BO "
    "PDFs, so a body-level 'heure' item is not excluded -- the "
    "body-level isolation for 2300/2301 stays open. LEG B (Tangier "
    "Gazette, East View GPA, title search 'clock', 24 results): "
    "SEARCH LOADED but the document viewer stayed black with a "
    "reCAPTCHA validation error / 'Verification failed' Cloudflare "
    "footer, so all four snippet-classified pages are UNDETERMINED on "
    "loaded-page evidence this run -- 1949.10.07 p. 5, 1950.06.16 p. 5, "
    "1950.10.20 p. 4, 1950.10.27 p. 4: previous snippet classifications "
    "are NOT confirmed and NOT corrected, the 1950.10.27 location is "
    "NOT determined, and whether any of the four is a Tangier "
    "clock-change notice remains UNANSWERED on loaded-page evidence. "
    "A blocked image is not treated as a negative, and no content is "
    "invented for pages that did not load. No sign-in, payment, "
    "subscription, proxy, mirror, or verification-wall workaround on "
    "either leg. NEXT: GPA page-image confirmation (third attempt) "
    "once the viewer is stable; SGG body-level 'heure' isolation for "
    "2300/2301; Tangier zone bulletin / BGAT holdings. This estimated "
    "row stands."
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

entry = """## [0.204.0] - 2026-11-03

Mop-up-163 (t9b-m4-spanish-protectorate, Tangier SGG re-check + GPA page-image confirmation attempt): the tetouan-ma 1956-07-01 estimated +01 -> +00 row is UNCHANGED (instant, offsets, certainty; note only); 809 cities (+0), 1588 sources (+0), 0 new rows, validate 13/13, merged chain unchanged. HEADLINE: the direct SGG re-check finally loaded after two runs blocked by timeouts, and it is a clean sommaire-level negative for a Tangier clock item -- but the Tangier Gazette page-image confirmation was blocked again, so Tangier is still deliberately NOT added to the database on the Africa/Casablanca seed, its offset remaining unresolved. Live browser 07:13-07:19 UTC. LEG A (sgg.gov.ma, advanced sommaire search rechercheSommairesBO, publication dates 01/01/1956-31/12/1956, exact expression, anywhere): 'heure legale' 0 results, 'heure légale' 0 results, 'heure' 3 results none about legal time or Tangier (BO 2301 truck-circulation hours, BO 2300 Casablanca port overtime, BO 2278 kilowatt-hour price), 'Tanger' 6 results none about time or clocks (Tangier conference protocol, Tangier court of appeal, Tangier prosecutor items, Tangier zone) and none falling in BO 2299-2301. CAVEAT, stated plainly: this is a sommaire (title/summary) search, not a full-text search of the BO PDFs, so a body-level 'heure' item is not excluded and the body-level isolation for 2300/2301 stays open. LEG B (Tangier Gazette, East View GPA MENA open access, title search 'clock', 24 results, all four target pages present in the result list): SEARCH LOADED but the document viewer stayed black with a reCAPTCHA validation error and a 'Verification failed' Cloudflare footer, so all four pages (1949.10.07 p. 5, 1950.06.16 p. 5, 1950.10.20 p. 4, 1950.10.27 p. 4) are UNDETERMINED on loaded-page evidence -- the previous snippet classifications are neither confirmed nor corrected, the 1950.10.27 location is not determined, and whether any of the four is a Tangier clock-change notice remains unanswered on loaded-page evidence; a blocked image is not treated as a negative and no content is invented for pages that did not load. No sign-in, payment, subscription, proxy, mirror, or verification-wall workaround on either leg. Bank item t9b-m4-spanish-protectorate worked, still open (Tangier: GPA page-image confirmation, third attempt, once the viewer is stable; SGG body-level 'heure' isolation for 2300/2301 and full-text OCR of gap issues 2289/2290/2305; Tangier zone bulletin / BGAT holdings; Tetouan 1956 exact day/hour; BVPH no. 39 inquiries only; BNE Diario de Africa once verification passes; Ifni tracks; 1918-25 via non-BVPH holdings). No payment, subscription, or sign-in anywhere.
- Findings: hidden_files/mop163-summary.json; encoder: tools/mop163_encode.py.

"""
with open(os.path.join(BASE, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.203.0]"), old[:40]
with open(os.path.join(BASE, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.204.0 prepended")
