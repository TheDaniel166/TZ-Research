"""Mop-up-190 encoder (2026-11-06): t9b-m4 North Africa remainder --
Morocco 1918 (pass A), Tunisia 1911/1943/1945/modern (pass B),
Sudan Res. 352/2017 (pass C). 3 research passes, all primary/PD/facts-only.

HEADLINES
- MOROCCO 1918 (Pass A): CONFIRMED and already encoded -- both operative
  articles re-read firsthand from the BO PDFs (dahir 10 May 1918, BO n. 290
  pp. 489-490: +60 min from the night of 15-16 May at midnight =
  1918-05-16T00:00:00Z; repeal dahir 8 July 1918, BO n. 299 p. 673: return
  night of 14-15 July at midnight = 1918-07-14T23:00:00Z). Both match the
  existing casablanca-ma rows exactly. 1916/1917/1919 are probable negatives
  (one BO issue per year spot-checked, corroborated by histories stating
  1918 was the first Moroccan summer time). Tangier 1917/18 unresolved
  (hedged NTDL sentence only, no dates/instrument) -- no row. 0 rows.
- TUNISIA (Pass B): 1911 adoption date now DISPUTED -- Gould, NBS Circular
  406 (1935) Table 1 lists Tunisia 12 April 1911 vs the seed's 11 Mar 1911
  (Shanks/Howse; africa file cites no primary). Caveat: Gould's table gives
  decree dates (France/Algeria 9 Mar = law date, switch 11 Mar), so 12 Apr
  may be the Beylical decree date with unknown effective instant -- do NOT
  move the zone transition. 1943 double-flip UNVERIFIED (Shanks-only; rules
  entered tzdb silently in 2014b, no citation; metropolitan 1943 was a
  single season; Tunis under Axis occupation until 7 May 1943). 1945 end
  still unresolved (metropolitan decret 45-1819 text-verified via JORF
  transcription, 16 Sep 1945 03:00 local, but its articles carry no
  Algeria/Tunisia clause; existing disputed annotation stands). Modern
  decrees: seed 2005-2008 instants corroborated exactly vs contemporary
  press/agency record; 2009 abolition confirmed (TAP communique, Ramadan
  reason); no JORT decree number found anywhere (communiques, not gazetted).
  ENCODED: 2 disputed annotation rows on tunis-tn restating seed instants
  (merged timeline unchanged): 1911-03-10T23:50:39Z (PMT->CET) and
  1943-04-17T00:00:00Z (CEST->CET). PARENT CORRECTION: the pass proposed
  kind "dst" for the 1943 fall-back; corrected to "standard" to match the
  seed row and the existing 1945 annotation convention.
- SUDAN 2017 (Pass C): seed instant 2017-10-31T21:00:00Z now TRIPLE-WITNESSED
  -- koorasudan.net 30 Oct 2017 (read firsthand: return "as of midnight
  tomorrow Tuesday", clocks back 60 min; published Mon 30 Oct, so midnight
  end of Tue 31 Oct = 00:00 1 Nov local (+3) = 21:00Z), NTC's Atyya 1 Nov
  2017 01:35 ("the change was applied successfully", via the tz list), and
  timeanddate 19 Oct 2017 (lead only). Seed instant stands; no city row
  (transition already in the seed at zone level, nationwide per NTC).
  Resolution 352/2017 text STILL UNLOCATED: its number has exactly one
  public attestation anywhere (Wikipedia's bare citation; no URL/gazette
  number/date); Eggert asked for a citation before tzdb 2017c and none was
  ever supplied -- the release went ahead on NTC officials' emails alone.
  Makuria holds statutes only, no cabinet resolutions. 1972-85 DST rule: no
  primary evidence (1985 cutoff is Shanks-derived per the Dec 1995 tz
  thread). Microsoft KB misstates the change date as 11 Nov 2017
  (conflation error, recorded). 0 rows.

Small towns: none in any pass -- no documented sub-zone divergence
(Morocco dahir protectorate-wide; Tunisia national; Sudan national).

See hidden_files/mop190-A-findings.json, mop190-B-findings.json,
mop190-C-findings.json, mop190-summary.json.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, "data/cities.json")
zones_p = os.path.join(DB, "data/zones.json")
reg_p = os.path.join(DB, "sources/registry.json")
findings_p = os.path.join(DB, "..", "hidden_files", "mop190-B-findings.json")

cities = json.load(open(cities_p))
zones = json.load(open(zones_p))
reg = json.load(open(reg_p))
find_b = json.load(open(findings_p))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
n_over_before = sum(len(v.get("overrides", [])) for k, v in cities.items()
                    if k != "_note")

assert "tunis-tn" in cities
assert cities["tunis-tn"]["default_zone"] == "Africa/Tunis"

# ================= New registry sources (only the two cited by rows) ====
# All other pass sources stay documented in the findings files, per the
# zero-orphan-source convention (mop-up-189).
NEW_SOURCES = {}
for s in find_b["sources"]:
    if s["id"] in ("src_mop190_gould_nbs_circ406", "src_mop190_tzdb_africa"):
        NEW_SOURCES[s["id"]] = s
assert len(NEW_SOURCES) == 2, NEW_SOURCES.keys()
NEW_SOURCES["src_mop190_gould_nbs_circ406"]["attribution"] = (
    "Ralph E. Gould, U.S. National Bureau of Standards Circular 406 (1935)."
)
NEW_SOURCES["src_mop190_tzdb_africa"]["attribution"] = (
    "IANA Time Zone Database (public domain)."
)
for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    reg[sid] = entry

# ================= Rows (verbatim from pass B, one parent correction) =====
rows = [dict(r) for r in find_b["city_rows_proposed"]]
assert len(rows) == 2
# Parent correction: the 1943-04-17 fall-back was proposed with kind "dst";
# the seed row and the existing 1945 annotation both use kind "standard"
# for fall-backs. Correct so the annotation restates the seed exactly.
for r in rows:
    if r["at_utc"] == "1943-04-17T00:00:00Z":
        assert r["kind"] == "dst", r
        r["kind"] = "standard"
        r["note"] += (
            " [Parent correction, mop-up-190: kind corrected dst -> standard "
            "to match the seed row and the 1945 annotation convention for "
            "fall-backs.]"
        )

# Verify each proposed row restates the seed transition exactly.
seed = {t["at_utc"]: t for t in zones["Africa/Tunis"]["transitions"]}
for r in rows:
    s = seed[r["at_utc"]]
    assert (r["offset_before_s"], r["offset_after_s"]) == (
        s["offset_before_s"], s["offset_after_s"]), r
    assert (r["abbr_before"], r["abbr_after"]) == (
        s["abbr_before"], s["abbr_after"]), r
    assert r["kind"] == s["kind"], (r, s)
    assert r["certainty"] == "disputed", r

ovs = cities["tunis-tn"]["overrides"]
for r in rows:
    assert all(o["at_utc"] != r["at_utc"] for o in ovs), r["at_utc"]
    ovs.append(r)
ovs.sort(key=lambda o: o["at_utc"])
n_new_rows = len(rows)

# ================= Validation =================
for k, v in cities.items():
    if not isinstance(v, dict):
        continue
    ovs2 = v.get("overrides", [])
    ats = [o["at_utc"] for o in ovs2]
    assert len(ats) == len(set(ats)), (k, "duplicate at_utc")
    assert ats == sorted(ats), (k, "overrides not sorted")
    for o in ovs2:
        srcs = o["source"] if isinstance(o["source"], list) else [o["source"]]
        for s in srcs:
            assert s in reg, (k, o["at_utc"], s)
        assert o["certainty"] in ("certain", "probable", "estimated",
                                  "disputed"), o
        assert o["kind"] in ("lmt", "standard", "dst", "double_dst", "war",
                             "decree", "admin"), o

def merged_chain(zone_name, city):
    merged = {}
    for t in zones[zone_name]["transitions"]:
        merged[t["at_utc"]] = dict(t)
    for o in city["overrides"]:
        merged[o["at_utc"]] = dict(o)
    rows_sorted = [merged[k] for k in sorted(merged)]
    prev = None
    for r in rows_sorted:
        if prev is not None:
            assert r["at_utc"] > prev["at_utc"], r
            assert r["offset_before_s"] == prev["offset_after_s"], (
                r["at_utc"], r["offset_before_s"], prev["offset_after_s"])
        prev = r
    return len(rows_sorted)

chain_len = merged_chain("Africa/Tunis", cities["tunis-tn"])

with open(cities_p, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=1)
with open(reg_p, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=1)

# Re-verify on disk.
cities2 = json.load(open(cities_p))
reg2 = json.load(open(reg_p))
assert len(cities2) == n_keys_before, (len(cities2), n_keys_before)
assert sum(1 for v in cities2.values() if isinstance(v, dict)) == n_cities_before
assert len(reg2) == n_reg_before + 2, len(reg2)
for sid in NEW_SOURCES:
    assert sid in reg2, sid
n_over = sum(len(v.get("overrides", [])) for k, v in cities2.items()
             if k != "_note")
assert n_over == n_over_before + n_new_rows, (n_over, n_over_before, n_new_rows)
assert n_new_rows == 2, n_new_rows
print("mop-up-190 encode OK: %d new rows; cities %d; sources %d (+2); "
      "overrides %d; Tunis merged chain %d rows"
      % (n_new_rows, len(cities2), len(reg2), n_over, chain_len))

# Regenerate ATTRIBUTIONS.md (attributions only -- no zone recompile).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
