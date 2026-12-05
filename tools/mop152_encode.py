#!/usr/bin/env python3
"""Mop-up-152: t9b-m4-spanish-protectorate, SGG 'heure legale' hits in
Rabat BO nos. 2300/2301 vs mop-up-149's gazettes.africa OCR negatives.

Outcome: RECONCILIATION NOT ACHIEVED -- but the question is now sharper,
and the naive explanation is weakened. No row changes; the tetouan-ma
1956-07-01 estimated +01 -> +00 row is UNCHANGED (instant, offsets,
certainty); only its note is extended, and one registry entry is added
(BO 2278, the third SGG hit, checked firsthand this run).

- Leg A (live browser, SGG): BLOCKED. sgg.gov.ma timed out on every
  attempt (www + bare domain + /Accueil.aspx + /Legislation.aspx),
  22:16-22:33 UTC 1 Nov 2026, ERR_TIMED_OUT; other sites loaded normally,
  so the failure is specific to sgg.gov.ma from this browser. No
  item-level SGG result for no. 2300 or no. 2301 was obtained, and no
  (a)/(b)/(c) classification of the hits is possible from this run.
  Same failure mode as the mop-up-136 supplement (sgg.gov.ma timeouts).
  A text-fetch attempt on https://www.sgg.gov.ma/ also failed
  (unresolvable). No payment, subscription, or sign-in anywhere.
- Leg B (parent firsthand, gazettes.africa OCR): all three SGG
  full-year-1956 'heure legale' hits re-checked phrase-exact, with
  complete 'heure'/'legale' enumerations:
  * no. 2278 (22 Jun 1956): phrase 'heure legale' 0 hits; 'legale'
    only in masthead boilerplate (publicite reglementaire, legale et
    judiciaire; Annonces legales; annonces judiciaires et legales);
    'heure' 7 hits total, all kilowattheure pricing and an overtime
    allowance -- no clock item.
  * no. 2300 (23 Nov 1956): phrase 0; 'legale' masthead only; 'heure'
    7 hits total: Casablanca port overtime indemnity, opening hours,
    exam durations -- no clock item. Confirms mop-up-149.
  * no. 2301 (30 Nov 1956): phrase 0; 'heure' 7 hits total: Suez-crisis
    weekend driving-ban hours (Saturdays 14h to 0h) and exam durations
    -- no clock item. Confirms mop-up-149.
  SELECTIVITY FINDING (new, and it matters): a naive token-AND
  explanation of the SGG hits ('legale' in the masthead + 'heure(s)'
  somewhere in the issue) does NOT fit, because the masthead boilerplate
  is in EVERY issue and unrelated 'heures' items (exam durations,
  overtime) are common across 1956 issues -- yet the SGG full-year
  search returned ONLY 2278, 2300, 2301, while e.g. nos. 2291/2293/2296/
  2299 also contain both tokens and did not hit. The SGG index must
  therefore be matching something issue-specific in exactly these three
  issues -- candidates: SGG's own OCR layer differing from
  gazettes.africa's, a metadata/sommaire field, or a bundled document
  version -- and that can only be distinguished by direct SGG
  inspection once the site responds. The hits must NOT be waved away as
  token co-occurrence, and nothing in them supports or undermines the
  tetouan-ma estimated row either way.
"""
import json
import os
import sys

BASE = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"
cities_path = f"{BASE}/data/cities.json"
reg_path = f"{BASE}/sources/registry.json"
zones_path = f"{BASE}/data/zones.json"

cities = json.load(open(cities_path))
reg = json.load(open(reg_path))
n_before = len(cities) - (1 if "_note" in cities else 0)
n_reg_before = len(reg)
tet = cities["tetouan-ma"]
row = [o for o in tet["overrides"] if o["at_utc"].startswith("1956-07-01")][0]
assert row["certainty"] == "estimated" and row["offset_before_s"] == 3600
assert "Mop-up-152" not in row["note"]

ADDENDUM = (
    " Mop-up-152 (1 Nov 2026): SGG 'heure legale' reconciliation leg, "
    "NOT reconciled -- row UNCHANGED. (A) SGG live-browser leg BLOCKED: "
    "sgg.gov.ma timed out on every attempt 22:16-22:33 UTC (www + bare "
    "domain + /Accueil.aspx + /Legislation.aspx, ERR_TIMED_OUT; other "
    "sites loaded normally), and a text fetch of the homepage also "
    "failed -- no item-level SGG result for BO no. 2300 (23 Nov 1956) or "
    "no. 2301 (30 Nov 1956), so no classification of the hits is possible "
    "this run; same failure mode as mop-up-136. (B) Gazettes.africa OCR "
    "re-checked firsthand, phrase-exact, complete enumerations: no. 2278 "
    "(22 Jun 1956, the third SGG hit) -- 'heure legale' 0, 'legale' "
    "masthead boilerplate only, 'heure' 7 hits all kilowattheure pricing "
    "and overtime allowance, no clock item; no. 2300 -- phrase 0, 'heure' "
    "7 hits (Casablanca port overtime, opening hours, exam durations), "
    "no clock item, confirming mop-up-149; no. 2301 -- phrase 0, 'heure' "
    "7 hits (Suez driving-ban hours Sat 14h-0h, exam durations), no clock "
    "item, confirming mop-up-149. SELECTIVITY FINDING: naive token-AND "
    "('legale' masthead + 'heure' somewhere) does NOT explain the SGG "
    "hits, since the masthead is in every issue and unrelated 'heures' "
    "are common, yet only 2278/2300/2301 hit for 1956 while e.g. "
    "2291/2293/2296/2299 (also both tokens) did not -- the SGG index must "
    "match something issue-specific in exactly these three issues (its "
    "own OCR layer, a metadata field, or a bundled document version), "
    "distinguishable only by direct SGG inspection once the site "
    "responds. The hits are therefore neither waved away nor treated as "
    "evidence for or against this row. Next: retry SGG search for "
    "'heure legale' and inspect the 2278/2300/2301 hits directly. No "
    "payment, subscription, or sign-in anywhere. This estimated row stands."
)
row["note"] = row["note"] + ADDENDUM

NEW_SOURCES = [
    ("src_ma_bo_1956_2278",
     "Bulletin Officiel de l'Empire cherifien, n\u00b0 2278, 22 juin 1956",
     "https://archive.gazettes.africa/archive/ma/1956/ma-bulletin-officiel-dated-1956-06-22-no-2278.pdf",
     "Mop-up-152 leg B (parent firsthand, gazettes.africa OCR): the third "
     "SGG full-year-1956 'heure legale' hit, checked phrase-exact -- "
     "'heure legale' 0 hits; 'legale' only in masthead boilerplate; "
     "'heure' 7 hits total (kilowattheure pricing, overtime allowance); "
     "no clock disposition, no northern-zone time item.",
     "Public domain \u2014 official government gazette.",
     "Bulletin Officiel de l'Empire cherifien (Rabat); digitized by archive.gazettes.africa"),
]
for sid, title, url, note, lic, attr in NEW_SOURCES:
    assert sid not in reg, sid
    reg[sid] = {
        "id": sid,
        "title": title,
        "url": url,
        "license": lic,
        "attribution": attr,
        "note": note,
    }

# Annotate the existing SGG search-engine entry with the blocked retry.
sgg = reg["src_ma_sgg_sommaires_search"]
assert "Mop-up-152" not in sgg["note"]
sgg["note"] = sgg["note"] + (
    " Mop-up-152 (1 Nov 2026): retry BLOCKED -- sgg.gov.ma timed out on "
    "every live-browser attempt 22:16-22:33 UTC (homepage, bare domain, "
    "/Accueil.aspx, /Legislation.aspx) and on text fetch; the "
    "'heure legale' hits in nos. 2278/2300/2301 could not be inspected "
    "at item level, so the reconciliation vs mop-up-149 stays open."
)

# Merged-chain check for tetouan-ma vs the Africa/Casablanca seed.
zones = json.load(open(zones_path))
seed = zones["Africa/Casablanca"]["transitions"]
merged = {t["at_utc"]: t for t in seed}
for r in tet["overrides"]:
    merged[r["at_utc"]] = r
seq = [merged[k] for k in sorted(merged)]
for prev, cur in zip(seq, seq[1:]):
    if prev["offset_after_s"] != cur["offset_before_s"]:
        raise AssertionError(
            "merged chain break at %s: before %r, prev after %r"
            % (cur["at_utc"], cur["offset_before_s"], prev["offset_after_s"]))

with open(cities_path, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=2)
    f.write("\n")
with open(reg_path, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=2)
    f.write("\n")

cities2 = json.load(open(cities_path))
n_after = len(cities2) - (1 if "_note" in cities2 else 0)
assert n_after == n_before, (n_before, n_after)
print("cities %d -> %d; registry %d -> %d; 0 new rows; merged chain OK"
      % (n_before, n_after, n_reg_before, len(reg)))

# Regenerate ATTRIBUTIONS.md (attributions only -- no zone recompile).
sys.path.insert(0, os.path.join(BASE, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(BASE)
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.193.0] - 2026-11-01

Mop-up-152 (t9b-m4-spanish-protectorate, SGG 'heure legale' hits in Rabat BO nos. 2300/2301 vs mop-up-149): the tetouan-ma 1956-07-01 estimated +01 -> +00 row is UNCHANGED (instant, offsets, certainty); 809 cities (+0), 1575 sources (+1), 0 new rows, validate 13/13, merged chain unchanged. HEADLINE: reconciliation NOT achieved, but the question is now sharper -- the naive token-co-occurrence explanation is WEAKENED by a selectivity finding. (A) SGG leg BLOCKED, not negative: sgg.gov.ma timed out on every live-browser attempt 22:16-22:33 UTC 1 Nov 2026 (homepage, bare domain, /Accueil.aspx, /Legislation.aspx, ERR_TIMED_OUT; other sites loaded normally) and a text fetch of the homepage also failed -- no item-level SGG result for no. 2300 (23 Nov 1956) or no. 2301 (30 Nov 1956) was obtained, so no classification of the hits is possible this run; same failure mode as the mop-up-136 supplement. (B) Gazettes.africa OCR re-checked firsthand, phrase-exact, with complete 'heure'/'legale' enumerations for all three SGG full-year-1956 hits: no. 2278 (22 Jun 1956) -- 'heure legale' 0, 'legale' masthead boilerplate only, 'heure' 7 hits all kilowattheure pricing and overtime allowance, no clock item; no. 2300 -- phrase 0, 'heure' 7 hits (Casablanca port overtime indemnity, opening hours, exam durations), no clock item, confirming mop-up-149; no. 2301 -- phrase 0, 'heure' 7 hits (Suez-crisis weekend driving-ban hours Sat 14h-0h, exam durations), no clock item, confirming mop-up-149. SELECTIVITY FINDING: token-AND ('legale' in the masthead + 'heure' somewhere) cannot explain the SGG hits, because the masthead boilerplate is in every issue and unrelated 'heures' items are common across 1956 issues, yet only 2278/2300/2301 hit while e.g. nos. 2291/2293/2296/2299 (which also contain both tokens) did not -- the SGG index must match something issue-specific in exactly these three issues (its own OCR layer, a metadata/sommaire field, or a bundled document version), distinguishable only by direct SGG inspection once the site responds. The hits are therefore neither waved away as co-occurrence nor treated as evidence for or against the Tetouan row. Bank item t9b-m4-spanish-protectorate worked, still open (1956 Tetouan day/hour; SGG 'heure legale' item-level inspection for 2278/2300/2301 after the site responds; BVPH renamed-title July 1956 issues after 429 clears; SGG gap-issue full-text OCR; BOE 263 scan; Garcia Valino cese decree; Diario de Africa via BGAT/Hemeroteca Municipal; Tangier practice test; Ifni tracks; 1918-25 via non-BVPH holdings). No payment, subscription, or sign-in anywhere.
- Findings: hidden_files/mop152-summary.json; encoder: tools/mop152_encode.py.

"""
with open(os.path.join(BASE, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.192.0]"), old[:40]
with open(os.path.join(BASE, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.193.0 prepended")
