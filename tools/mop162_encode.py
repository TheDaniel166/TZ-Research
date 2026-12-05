#!/usr/bin/env python3
"""Mop-up-162: t9b-m4 Spanish protectorate, Tangier practice-test follow-up.

Live browser 2026-11-03 04:16-04:36 UTC, two legs. LEG A classified all
five GPA 'clock' candidate pages left unverified by mop-up-161: no
Tangier clock-change notice among them (one car dashboard clock, one
tower clock, one antique clock, one UK church put-back notice, one
same-wording put-back notice with location not visible in the snippet).
LEG B (direct sgg.gov.ma re-check) BLOCKED by timeouts, not negative.
NO Tangier rows written: Tangier is still not added on the
Africa/Casablanca seed, because its offset remains unresolved. Note-only
update to the tetouan-ma 1956-07-01 estimated row. Registers 1 new
source and regenerates ATTRIBUTIONS.md; prepends CHANGELOG 0.203.0.
Cities 809 (+0), sources 1587 (+1), 0 new rows. Read-modify-write only.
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
assert n_reg_before == 1587, n_reg_before

city = cities["tetouan-ma"]
row = [o for o in city["overrides"] if o["at_utc"].startswith("1956-07-01")][0]
assert row["offset_before_s"] == 3600 and row["offset_after_s"] == 0
assert row["certainty"] == "estimated"
assert "Mop-up-162" not in row["note"]
row["note"] += (
    " Mop-up-162 (3 Nov 2026, live browser 04:16-04:36 UTC): TANGIER "
    "PRACTICE-TEST FOLLOW-UP, worked as a bank item; row UNCHANGED and "
    "NO Tangier rows written -- the five-page check found no Tangier "
    "clock-change notice and the SGG re-check was blocked, so Tangier's "
    "offset remains unresolved and Tangier is still not added on the "
    "Africa/Casablanca seed. LEG A (Tangier Gazette, East View GPA "
    "MENA open access, title search 'clock', 24 results): all five "
    "mop-up-161 candidate pages classified -- 1949.09.30 p. 3, NOT a "
    "clock-change notice (a motor car's dashboard/instrument clock), "
    "verified from the fully loaded page image and page text; "
    "1949.10.07 p. 5, NOT a clock-change notice (the clock tower at "
    "Britain's Houses of Parliament); 1950.06.16 p. 5, NOT a "
    "clock-change notice (an exhibited antique sedan-chair clock dated "
    "1750); 1950.10.20 p. 4, a clock-change notice but NOT a Tangier "
    "change (St John's Church, Cwmbach, clock put back an hour from 5 "
    "November); 1950.10.27 p. 4, a clock-change notice in the same "
    "put-back wording, location not visible in the snippet, so "
    "unattributed to any place and not evidence of a Tangier change. "
    "EVIDENCE CAVEAT: only the 1949.09.30 page was verified from a "
    "fully loaded page image; the other four classifications rest on "
    "the site's own in-document search snippet for that page (one "
    "result per page), because the viewer image stayed blank/black "
    "during repeated reCAPTCHA/Cloudflare verification failures "
    "(browser environment replaced once; the 1949.09.30 page then "
    "loaded). A blocked image is not treated as a negative. LEG B "
    "(direct sgg.gov.ma re-check): BLOCKED, not negative -- "
    "www.sgg.gov.ma timed out three times and sgg.gov.ma (no www) "
    "gave a DNS lookup failure once, so the 1956 Bulletin Officiel "
    "sommaire search for 'Tanger'/'heure legale'/'heure' could not be "
    "run. No sign-in, payment, subscription, proxy, mirror, or "
    "verification-wall workaround on either leg. NEXT: full page-image "
    "confirmation for the four snippet-classified pages once GPA page "
    "opening is stable; direct SGG re-check; Tangier zone bulletin / "
    "BGAT holdings for a Tangier clock instrument. This estimated row "
    "stands."
)

new_sources = {
    "src_gpa_tangier_gazette_1949_1950_clock_pages": {
        "id": "src_gpa_tangier_gazette_1949_1950_clock_pages",
        "title": "East View Global Press Archive, Middle Eastern and North African Newspapers (open access): Tangier gazette and al-moghreb al-aksa, verbatim classification of the five 'clock' candidate pages (1949.09.30 p. 3, 1949.10.07 p. 5, 1950.06.16 p. 5, 1950.10.20 p. 4, 1950.10.27 p. 4)",
        "url": "https://gpa.eastview.com/crl/mena/newspapers/tgma",
        "license": "newspaper (copyrighted); used as evidence of fact / search counts only; no article text ingested",
        "attribution": "Tangier Gazette, via East View Global Press Archive / Center for Research Libraries.",
        "note": "Mop-up-162 (live browser 3 Nov 2026, 04:16-04:36 UTC): all five mop-up-161 candidate pages classified -- 1949.09.30 p. 3 car dashboard clock (full page image verified); 1949.10.07 p. 5 tower clock; 1950.06.16 p. 5 antique sedan-chair clock dated 1750; 1950.10.20 p. 4 UK church put-back notice (Cwmbach, from 5 November); 1950.10.27 p. 4 same-wording put-back notice, location not visible in snippet, unattributed. No Tangier clock-change notice among the five. Evidence caveat: four classifications rest on the site's in-document search snippet per page, not a loaded page image, after repeated verification failures. No sign-in, payment, subscription, or verification-wall workaround.",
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
assert len(json.load(open(reg_path))) == n_reg_before + 1
print("cities %d -> %d; registry %d -> %d; 0 new rows"
      % (n_before, n_after, n_reg_before, len(reg)))

sys.path.insert(0, os.path.join(BASE, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(BASE)
print("ATTRIBUTIONS.md regenerated")

entry = """## [0.203.0] - 2026-11-03

Mop-up-162 (t9b-m4-spanish-protectorate, Tangier practice-test follow-up): the tetouan-ma 1956-07-01 estimated +01 -> +00 row is UNCHANGED (instant, offsets, certainty; note only); 809 cities (+0), 1588 sources (+1), 0 new rows, validate 13/13, merged chain unchanged. HEADLINE: the five Tangier Gazette 'clock' candidate pages left unverified by mop-up-161 are now all classified and none is a Tangier clock-change notice, but Tangier is still deliberately NOT added to the database on the Africa/Casablanca seed -- its offset remains unresolved, and the direct SGG re-check was blocked again. Live browser 04:16-04:36 UTC. LEG A (East View GPA MENA open access, Tangier Gazette title search 'clock', 24 results): 1949.09.30 p. 3 is a motor car's dashboard/instrument clock, verified from the fully loaded page image and page text; 1949.10.07 p. 5 is the clock tower at Britain's Houses of Parliament; 1950.06.16 p. 5 is an exhibited antique sedan-chair clock dated 1750; 1950.10.20 p. 4 is a clock-change notice but for St John's Church, Cwmbach (clock put back an hour from 5 November), not Tangier; 1950.10.27 p. 4 carries the same put-back wording with the location not visible in the snippet, so it is unattributed to any place and is not evidence of a Tangier change. EVIDENCE CAVEAT, stated plainly: only the 1949.09.30 page was verified from a loaded page image; the other four classifications rest on the site's own in-document search snippet for that page, because the viewer image stayed blank/black during repeated reCAPTCHA/Cloudflare verification failures (browser environment replaced once; the 1949.09.30 page then loaded). A blocked image is not treated as a negative, and full page-image confirmation for the four snippet-classified pages remains open. LEG B (direct sgg.gov.ma re-check): BLOCKED, not negative -- www.sgg.gov.ma timed out three times and sgg.gov.ma (no www) gave a DNS lookup failure once, so the 1956 Bulletin Officiel sommaire search for 'Tanger'/'heure legale'/'heure' could not be run; this is the second run in a row the SGG re-check has been blocked by timeouts. No sign-in, payment, subscription, proxy, mirror, or verification-wall workaround on either leg. Bank item t9b-m4-spanish-protectorate worked, still open (Tangier: page-image confirmation for the four snippet pages; direct SGG re-check; Tangier zone bulletin / BGAT holdings; Tetouan 1956 exact day/hour; BVPH no. 39 inquiries only; SGG body-level 'heure' isolation for 2300/2301 and full-text OCR of gap issues 2289/2290/2305; BNE Diario de Africa once verification passes; Ifni tracks; 1918-25 via non-BVPH holdings). No payment, subscription, or sign-in anywhere.
- Findings: hidden_files/mop162-summary.json; encoder: tools/mop162_encode.py.

"""
with open(os.path.join(BASE, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.202.0]"), old[:40]
with open(os.path.join(BASE, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.203.0 prepended")
