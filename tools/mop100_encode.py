"""Mop-up-100 encoder (2026-10-26): Chad 1979-80 DST dispute
(bank item t9c-chad-1979-disputed; priority next step from mop-up-98).

RESULT: gazette route CLOSED for now, dispute UNCHANGED. No new rows,
no deletions, no value changes, no certainty changes. The two existing
ndjamena-td disputed annotation rows (mop-up-98) each gain a mop-up-100
addendum recording that journalofficiel.td was checked firsthand via
live browser on 2026-10-26 and returns ZERO issues for 1979 and for 1980
in both the ordinary and special archives (advanced text search for
keywords 1979 / 1980 also 0 results); the site attributes gaps generally
to the troubles period and lack of secure archiving, without saying
whether 1979-80 issues were never published, lost, or not yet digitized.
No independent corroboration was found anywhere else this run either
(2 research passes + parent firsthand checks): tzdata's Africa/Ndjamena
entry carries zero comments; Shanks's Chad entry could not be read
(bibliographic identity confirmed, 6th ed. 2003, but no readable copy
surfaced); neighbours run no matching schedule (Sudan ran the opposite
Apr-Oct +3 schedule; Cameroon/CAR/Congo/Nigeria no DST in 1979; Libya
flat +2); ProQuest's Chad gazette microfilm run gaps 1977-1988, so it
does not supply the target issues either. Deletion is NOT justified:
per pass B, removal needs Shanks read as a bare authority-free row AND
a gazette negative from print holdings; only the portal half is done.
One new registry source (the portal itself, as negative evidence).
Merged timeline unchanged by construction (notes only).
See hidden_files/mop100-A/B-findings.json and mop100-summary.json.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, "data/cities.json")
zones_p = os.path.join(DB, "data/zones.json")
reg_p = os.path.join(DB, "sources/registry.json")

cities = json.load(open(cities_p))
zones = json.load(open(zones_p))
reg = json.load(open(reg_p))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
assert n_keys_before == 809 and n_cities_before == 808, (n_keys_before, n_cities_before)
assert n_reg_before == 1482, n_reg_before
assert "src_iana_2026e" in reg
assert "src_td_journal_officiel_portal" not in reg

# Seed sanity: zones.json Africa/Ndjamena must carry the two disputed instants.
nd_zone = zones["Africa/Ndjamena"]["transitions"]
for at, ob, oa, ab, aa in [
        ("1979-10-13T23:00:00Z", 3600, 7200, "WAT", "WAST"),
        ("1980-03-07T22:00:00Z", 7200, 3600, "WAST", "WAT")]:
    rows = [t for t in nd_zone if t["at_utc"] == at]
    assert len(rows) == 1, (at, rows)
    assert rows[0]["offset_before_s"] == ob and rows[0]["offset_after_s"] == oa, rows[0]
    assert rows[0]["abbr_before"] == ab and rows[0]["abbr_after"] == aa, rows[0]

# City rows must exist, disputed, values identical to the seed (pre-change snapshot).
nd = cities["ndjamena-td"]
assert nd["default_zone"] == "Africa/Ndjamena"
before = {}
for at in ("1979-10-13T23:00:00Z", "1980-03-07T22:00:00Z"):
    rows = [r for r in nd["overrides"] if r["at_utc"] == at]
    assert len(rows) == 1, (at, rows)
    assert rows[0]["certainty"] == "disputed", rows[0]
    before[at] = dict(rows[0])

ADDENDUM = (
    " Mop-up-100 (t9c-chad-1979-disputed), 2026-10-26: the priority next "
    "step from mop-up-98 is now WORKED -- journalofficiel.td checked "
    "firsthand via live browser (src_td_journal_officiel_portal): the "
    "ordinary-issue archive AND the special-issue archive both return 0 "
    "results for 1979 and for 1980, and the advanced text search returns "
    "0 results for keywords 1979 and 1980. The site's presentation page "
    "says available issues run 1958-present and attributes gaps generally "
    "to the troubles period and lack of secure archiving; it does NOT say "
    "whether 1979-80 issues were never published, lost, or not yet "
    "digitized. So no 1979/1980 gazette issue exists to check on that "
    "portal -- the gazette route is closed until print holdings are "
    "consulted. No independent corroboration was found anywhere else "
    "this run either (2 research passes): tzdata's Africa/Ndjamena entry "
    "carries zero comments; Shanks's Chad entry could not be read "
    "(bibliographic identity confirmed, 6th ed. 2003, but no readable "
    "copy surfaced); neighbours run no matching schedule (Sudan ran the "
    "opposite Apr-Oct +3 schedule; Cameroon/CAR/Congo/Nigeria no DST in "
    "1979; Libya flat +2); the ProQuest Chad gazette microfilm run gaps "
    "1977-1988, so it does not supply the target issues either. VERDICT "
    "UNCHANGED: still DISPUTED, merged timeline unchanged, NOT a "
    "correction and NOT a deletion -- deletion would need Shanks read "
    "as a bare authority-free row AND a gazette negative from print "
    "holdings, and only the portal half is done. Still open: Shanks "
    "Chad entry via a library copy; Chad gazette print holdings (BnF / "
    "CCFr catalogue, CRL, University of Florida Lemarchand Collection); "
    "a 1979-80 airline timetable or USNO almanac entry for N'Djamena."
)

for at in ("1979-10-13T23:00:00Z", "1980-03-07T22:00:00Z"):
    row = [r for r in nd["overrides"] if r["at_utc"] == at][0]
    assert "Mop-up-100" not in row["note"]
    row["note"] = row["note"] + ADDENDUM

# Overrides must stay strictly increasing in at_utc.
ats = [r["at_utc"] for r in nd["overrides"]]
assert ats == sorted(ats), ats

# New registry source: the portal itself, as negative evidence.
reg["src_td_journal_officiel_portal"] = {
    "id": "src_td_journal_officiel_portal",
    "title": "Journal officiel de la République du Tchad (portal)",
    "url": "https://journalofficiel.td/",
    "license": "Government publication (Chad); reuse terms not stated on site — facts only, no prose copied",
    "attribution": "République du Tchad, Secrétariat général du Gouvernement",
    "note": (
        "Mop-up-100, 2026-10-26, live-browser check firsthand: portal "
        "launched 14 May 2026; presentation page states available issues "
        "run 1958-present, gaps explained by the troubles period and lack "
        "of secure archiving. Ordinary archive "
        "(https://journalofficiel.td/fr/journal-officiel/ordinaire) and "
        "special archive (/fr/journal-officiel/special) both return 0 "
        "results for 1979 and for 1980; advanced text search "
        "(/fr/recherche/resultats?keywords=1979 and =1980) returns 0 "
        "results. No 1979/1980 issue title, number, date, or document "
        "link is listed anywhere on the portal. Recorded as negative "
        "evidence for the Chad 1979-80 DST dispute: the gazette route "
        "is closed on this portal until print holdings are consulted. "
        "The portal does not distinguish never-published from lost from "
        "not-yet-digitized for 1979-80 specifically."
    ),
}

json.dump(cities, open(cities_p, "w"), indent=2, ensure_ascii=False)
json.dump(reg, open(reg_p, "w"), indent=2, ensure_ascii=False)

# Post-write verification: counts unchanged, row values untouched.
cities2 = json.load(open(cities_p))
reg2 = json.load(open(reg_p))
assert len(cities2) == n_keys_before
assert sum(1 for v in cities2.values() if isinstance(v, dict)) == n_cities_before
assert len(reg2) == n_reg_before + 1
for at, snap in before.items():
    row = [r for r in cities2["ndjamena-td"]["overrides"] if r["at_utc"] == at][0]
    for k, v in snap.items():
        if k != "note":
            assert row[k] == v, (at, k, row[k], v)
    assert row["note"].startswith(snap["note"]) and "Mop-up-100" in row["note"]
print("mop-up-100: ndjamena-td 2 row notes updated; keys %d; cities %d; registry %d"
      % (len(cities2), n_cities_before, len(reg2)))

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.141.0] - 2026-10-26

Mop-up-100 (one-hundredth small-town/uncertainty gap-filling chunk; t9c-chad-1979-disputed, the priority next step from mop-up-98) via 2 research passes + parent firsthand checks + 1 live-browser session on journalofficiel.td, all primary/PD/facts-only (secondary compilations as leads only). 808 cities (+0), 1483 sources (+1: the Chad Journal officiel portal, as negative evidence), 0 new rows, 0 rows deleted, 2 row notes updated, validate 13/13, 0 merged-chain breaks, merged timeline unchanged (notes only). VERDICT UNCHANGED: both Chad instants stay DISPUTED. GAZETTE ROUTE CLOSED ON THE PORTAL: journalofficiel.td (launched 14 May 2026; presentation page claims available issues 1958-present, gaps attributed to the troubles period and lack of secure archiving) returns 0 results for 1979 and for 1980 in BOTH the ordinary-issue archive and the special-issue archive, and its advanced text search returns 0 results for keywords 1979 and 1980 -- no 1979/1980 issue title, number, date, or document link is listed anywhere on the portal, so there is nothing to check there; the portal does not distinguish never-published from lost from not-yet-digitized for 1979-80 specifically. NO INDEPENDENT CORROBORATION ANYWHERE ELSE EITHER: tzdata's Africa/Ndjamena entry carries zero comments (its zones.json 'certain' is a compiler default, not evidence); Shanks's Chad entry could not be read (bibliographic identity confirmed -- 6th ed. 2003 -- but no readable copy surfaced, so what Shanks prints, and whether it cites any authority, is still unknown); neighbours run no matching schedule (Sudan ran the opposite Apr-Oct +3 schedule, i.e. Chad's claimed +2 window is precisely Sudan's standard months; Cameroon/CAR/Congo/Nigeria had no DST in 1979; Libya was flat +2); the ProQuest Chad gazette microfilm run gaps 1977-1988, so it does not supply the target issues either. NOT a deletion: per the pass-B criterion, removal needs Shanks read as a bare authority-free row AND a gazette negative from print holdings, and only the portal half is done. ENCODED: mop-up-100 addendum appended to both ndjamena-td disputed annotation rows (1979-10-13T23:00Z WAT->WAST; 1980-03-07T22:00Z WAST->WAT); no other Chad locality exists in the db (ndjamena-td is the only TD city), so no small-town sweep was possible on this chunk. Still open: Shanks Chad entry via a library copy; Chad gazette print holdings (BnF/CCFr catalogue, CRL, University of Florida Lemarchand Collection); a 1979-80 airline timetable or USNO almanac entry for N'Djamena.
- Findings: hidden_files/mop100-A/B-findings.json, mop100-summary.json; encoder: tools/mop100_encode.py. Bank item t9c-chad-1979-disputed worked, still open (gazette-portal half closed; Shanks + print-holdings halves open).

"""
with open(os.path.join(DB, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.140.0]"), old[:40]
with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.141.0 prepended")
