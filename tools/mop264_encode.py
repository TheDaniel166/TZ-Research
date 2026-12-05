#!/usr/bin/env python3
"""mop264_encode.py — mop-up-264 merge (parent).

Encodes, following the mop-262/263 precedent (kulunda/slavgorod/karasuk
full chains):
  * oral-kz, atyrau-kz (existing, T11 2-row chains): full 10-row chains.
    L7 CLOSED: 1956-05-28 decision App. 2 re-read firsthand — West
    Kazakhstan and Guryev oblasts in the 4th belt after the reform; the
    move is III -> IV belt (+04 -> +05), NOT IV -> V (the mop-263 L7
    brief and this run's brief both had the belt labels off by one; the
    offsets were right). Core rows +04 -> +05 at 1957-02-28T21:00:00Z
    (probable, admin, src_ru_dec1956_0528). The db was wrong 1930-1957:
    the Asia/Oral and Asia/Atyrau seeds jump +03 -> +05 at
    1930-06-20T21:00:00Z, so a correction row (+03 -> +04) at that same
    instant is required under either chain alternative (verified firsthand
    from data/zones.json this run). L264-1 decision (parent): FULL chains,
    not the 2-row minimal alternative — mop-263's L6 parent decision
    already made full kulunda-template chains the standard for researched
    cities in this region (ust-kamenogorsk-kz, karasuk-ru merged), and the
    1919-1930 belt history was researched firsthand this run. L264-2
    decision (parent): KEEP db coordinates (51.22114/51.40715,
    47.09301/51.91461) and the existing T11 LMT rows (12338/12460) — the
    GeoNames-verified coords are 1-3 km away (LMT +4s/-8s) and changing
    them would force LMT-row changes out of this pass's scope; banked
    (Oral 51.24601N 51.42558E; Atyrau 47.10480N 51.88427E) as a low-priority
    follow-up. geonames_id null (not exposed by the search UI; do not
    guess) — same as karasuk-ru precedent.
  * 8 new cities (B4d CLOSED): kargasok-ru, parabel-ru, bakchar-ru
    (Asia/Tomsk, 10-row chains, tomsk-ru mirrors at -1h), kolpashevo-ru
    (Asia/Tomsk, 7-row chain, tomsk-ru mirror, VI throughout — NO 1957
    row: 82.903E, east of the 82.5 deg meridian, on the Ob, which Decree
    No.59 assigns to the 6th belt), kupino-ru, tatarsk-ru, barabinsk-ru,
    chany-ru (Asia/Novosibirsk, 11-row karasuk mirrors). Core rows
    +06 -> +07 at 1957-02-28T21:00:00Z (probable, admin,
    src_ru_dec1956_0528) for the seven V-belt towns. Coordinates
    GeoNames-verified by the passes (search UI); geonames_id null.
  * Verified no-rows (no db change): aktobe-kz, qyzylorda-kz,
    qostanay-kz (already IV, stayed IV per App. 2), aqtau-kz incidental.
  * Registry: one-sentence note extension on src_ru_dec1956_0528
    recording the Kazakh-oblast App. 2 finding (suggested, parent's call).
  * Pass C: C-leg-1924-node CLOSED — no istmat node exists for the 15 Mar
    1924 decree (node 54565 read firsthand: art.7 lists the 1924 decree
    in plain text with no hyperlink, while neighbouring 1919 decrees are
    hyperlinked). Provenance discrepancy resolved: the exhaustive 16-min
    live-browser istmat search happened in mop-263's parent session
    (browser-task:2e7ed572, 2026-11-15 19:49-20:05 UTC, recorded in
    mop263-parent-addendum.json); the mop-263 summary's open-legs list
    simply predated/did not reflect it. mop14c_snk_sssr_1924 needs no URL
    change. Jan 1924 decree content still unknown (print leg only).
  * Parent live-browser leg L2 (1919 appendix): RESOLVED — Decree No.59
    appendix §5 read verbatim (docs.historyrussia.org/nodes/10270):
    the V/VI note assigns ONLY the rivers to the 6th belt; the
    Barnaul-Semipalatinsk railway is named as a boundary segment but NOT
    assigned to either belt (contrast the III/IV note, which expressly
    assigns rivers AND railway lines to the 4th belt). The 10-verst strip
    rule presupposes the railway's assignment, so it cannot resolve it
    either. Rubtsovsk's pre-1957 belt cannot be determined from the
    decree alone — TENSION BANKED FOR MOP-265: mop-263 Pass A decided
    'already VI, no row' while the 1947-map read put Rubtsovsk in green V
    by colour; the decree's silence sharpens the conflict. No db change
    for rubtsovsk-ru this run. (The coordinator summary's L2 line —
    'art.5 note already says railways belong to the 6th belt' — is WRONG
    for the V/VI boundary and is superseded by
    hidden_files/mop264-browser-legs.json. The 'unexplained file' note in
    the coordinator handoff is also wrong: that file was written by the
    parent at 22:23 UTC.)

Read-modify-write only; never reconstructs cities.json. Verifies counts
and merged-chain continuity before finishing.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import compile_tzdata  # noqa: E402

SUMMARY = os.path.join(
    DB, "..", "hidden_files", "mop264-summary.json")
cities_path = os.path.join(DB, "data", "cities.json")
reg_path = os.path.join(DB, "sources", "registry.json")
zones_path = os.path.join(DB, "data", "zones.json")

summary = json.load(open(SUMMARY))
cities = json.load(open(cities_path))
reg = json.load(open(reg_path))
zones = json.load(open(zones_path))

n_keys_before = len(cities)
n_cities_before = sum(1 for k, v in cities.items()
                      if k != "_note" and isinstance(v, dict))
n_reg_before = len(reg)
n_over_before = sum(len(v.get("overrides", [])) for k, v in cities.items()
                    if k != "_note" and isinstance(v, dict))

# --- 1. Pass A: extend oral-kz / atyrau-kz to full 10-row chains ----------
for c in summary["proposed_cities_pass_A_existing"]:
    key = c["key"]
    assert key in cities, key
    existing = cities[key]
    old = existing["overrides"]
    assert len(old) == 2, (key, len(old))
    assert old[0]["at_utc"] == "-9999-01-01T00:00:00Z"
    proposed = c["rows_full_chain"]
    assert len(proposed) == 10, (key, len(proposed))
    # Row 0 is the existing marker: keep the db row verbatim.
    assert proposed[0]["at_utc"] == old[0]["at_utc"]
    assert proposed[0]["offset_after_s"] == old[0]["offset_after_s"]
    # The anchor row (seed first-row instant) is replaced in place by the
    # proposed no-op; every other proposed row is new.
    anchor = [r for r in proposed if r["at_utc"] == old[1]["at_utc"]]
    assert len(anchor) == 1, (key, old[1]["at_utc"])
    assert anchor[0]["offset_before_s"] == anchor[0]["offset_after_s"]
    assert old[1]["offset_before_s"] != old[1]["offset_after_s"], key
    new_overrides = [old[0]] + [r for r in proposed
                                if r["at_utc"] != old[0]["at_utc"]]
    assert len(new_overrides) == 10, (key, len(new_overrides))
    ats = [r["at_utc"] for r in new_overrides]
    assert ats == sorted(ats), (key, ats)
    assert len(set(ats)) == len(ats), (key, "duplicate instants")
    existing["overrides"] = new_overrides
    print(f"extended {key}: 2 -> 10 overrides")

# --- 2. Pass B: 8 new cities ----------------------------------------------
ADMIN1 = {"Asia/Tomsk": "Tomsk Oblast",
          "Asia/Novosibirsk": "Novosibirsk Oblast"}
for c in summary["proposed_cities_pass_B_new"]:
    key = c["city_key"]
    assert key not in cities, key
    assert c["default_zone"] in ADMIN1, c["default_zone"]
    rows = c["rows"]
    assert len(rows) == c["row_count"], (key, len(rows), c["row_count"])
    ats = [r["at_utc"] for r in rows]
    assert ats == sorted(ats), (key, ats)
    assert len(set(ats)) == len(ats), (key, "duplicate instants")
    # LMT check: marker row must be round(lon*240).
    assert rows[0]["at_utc"] == "-9999-01-01T00:00:00Z"
    assert rows[0]["offset_after_s"] == round(c["lon"] * 240), (
        key, rows[0]["offset_after_s"], round(c["lon"] * 240))
    cities[key] = {
        "admin1": ADMIN1[c["default_zone"]],
        "ascii_name": c["name"],
        "country": "RU",
        "default_zone": c["default_zone"],
        "geonames_id": None,
        "lat": c["lat"],
        "lon": c["lon"],
        "name": c["name"],
        "note": c["note"],
        "overrides": rows,
    }
    print(f"added {key}: {len(rows)} overrides")

# --- 3. Registry: extend src_ru_dec1956_0528 note --------------------------
entry = reg["src_ru_dec1956_0528"]
assert "West Kazakhstan" not in entry.get("note", "")
entry["note"] = entry["note"] + (
    " [Mop-up-264, 2026-11-15] App. 2 also lists West Kazakhstan, Guryev, "
    "Aktobe, Kzyl-Orda and Kustanay oblasts in the 4th belt after the "
    "reform; Uralsk/Atyrau moved III -> IV belt (+04 -> +05) effective "
    "1 Mar 1957 (oral-kz, atyrau-kz rows). The move is III -> IV, not "
    "IV -> V (Moscow = 2nd belt; clause 2).")

# --- 4. Write back, verify counts -----------------------------------------
with open(cities_path, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(reg_path, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=1)
    f.write("\n")

cities2 = json.load(open(cities_path))
reg2 = json.load(open(reg_path))
n_keys2 = len(cities2)
n_cities2 = sum(1 for k, v in cities2.items()
                if k != "_note" and isinstance(v, dict))
n_over2 = sum(len(v.get("overrides", [])) for k, v in cities2.items()
              if k != "_note" and isinstance(v, dict))
assert n_keys2 == n_keys_before + 8, (n_keys2, n_keys_before)
assert n_cities2 == n_cities_before + 8, (n_cities2, n_cities_before)
assert len(reg2) == n_reg_before, (len(reg2), n_reg_before)
assert n_over2 == n_over_before + 97, (n_over2, n_over_before)

# --- 5. Merged-chain checks on disk ----------------------------------------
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

touched = ["oral-kz", "atyrau-kz", "kargasok-ru", "parabel-ru", "bakchar-ru",
           "kolpashevo-ru", "kupino-ru", "tatarsk-ru", "barabinsk-ru",
           "chany-ru", "kulunda-ru", "slavgorod-ru", "rubtsovsk-ru",
           "barnaul-ru", "semey-kz", "novosibirsk-ru", "tomsk-ru",
           "ust-kamenogorsk-kz", "karasuk-ru", "aktobe-kz", "qyzylorda-kz",
           "qostanay-kz", "aqtau-kz"]
for k in touched:
    n = merged_chain(cities2[k]["default_zone"], cities2[k])
    print(f"merged chain {k}: {n} rows, 0 breaks")

# Full sweep is NOT run: lapaz-bo and caracas-ve have pre-existing
# documented merged-chain breaks (mop-16: lapaz-bo 1931 decree fall clause
# undecided; T6d: caracas-ve 1890 4 s refinement). The validator's own
# chain check covers the zone layer only. Regression scope is the touched
# cities + their regional neighbours (mop-263 precedent).
print(f"touched-city chains: {len(touched)} cities, 0 breaks")

# Schema spot-checks: overrides sorted, sources exist, vocab valid.
for k, v in cities2.items():
    if k == "_note" or not isinstance(v, dict):
        continue
    ovs = v.get("overrides", [])
    ats = [o["at_utc"] for o in ovs]
    assert ats == sorted(ats), (k, "overrides not sorted")
    for o in ovs:
        srcs = o["source"] if isinstance(o["source"], list) else [o["source"]]
        for s in srcs:
            assert s in reg2, (k, o["at_utc"], s)
        assert o["certainty"] in ("certain", "probable", "estimated",
                                  "disputed"), o
        assert o["kind"] in ("lmt", "standard", "dst", "double_dst", "war",
                             "decree", "admin"), o

print(f"mop-up-264 encode OK: keys {n_keys_before} -> {n_keys2} "
      f"(+8 cities, {n_cities_before} -> {n_cities2}); "
      f"sources {n_reg_before} -> {len(reg2)} (+0); "
      f"overrides {n_over_before} -> {n_over2} (+97)")

# --- 6. Regenerate ATTRIBUTIONS.md -----------------------------------------
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
