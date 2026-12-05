#!/usr/bin/env python3
"""mop265_encode.py — mop-up-265 merge (parent).

Rubtsovsk pre-1957 belt: FLIP TO V (probable).

Evidence (see hidden_files/mop265-summary.json + mop265-{A,B,C}-findings.json):
  * Two independent V-probable verdicts (maps + textual) against ZERO sources
    for VI. The current VI chain rested on mop-263 Pass A's premise that the
    Barnaul-Semipalatinsk railway was assigned to the 6th belt; mop-264's
    verbatim read of Decree No.59 appendix §5 refuted it (the NOTE assigns
    ONLY the rivers to the 6th belt; the railway is an unassigned boundary
    segment; the 10-verst strip rule is circular).
  * 1947 Atlas of the Officer (official General Staff) map colours the
    Rubtsovsk AREA green V (mop-263 live-browser read, carried; text tier
    returns GIF dimensions only — NOT independently re-verified this run).
    Caveat recorded in the core-row note: area-level only, the 10-verst
    strip is sub-pixel, so the map cannot certify the town-on-the-line
    assignment — hence probable, not certain.
  * 1956 decision App.1/App.2 (read verbatim, Passes B and C): boundary
    moved off the railway onto the Kazakh SSR / Altai Krai border; whole
    Altai Krai VI after reform. Krivenyshev 1956 commentary (read firsthand
    by the parent this run, worldtimezone 1956 map page): "Novosibirsk
    Oblast and Altai Krai (Barnaul) (time zone V) ... moved into ... VI
    (UTC+7, MSK+4)".
  * Parent live-browser leg L265-1 (Altaiskaya pravda No.50/51, 28 Feb /
    1 Mar 1957): result recorded in hidden_files/mop265-browser-legs.json
    and reflected in the core-row certainty below (see CORE_CERTAINTY).
  * L265-1 resolution (coordinator, accepted by parent): Barnaul stays VI
    — it sits on the Ob, which the decree's §5 note assigns to VI, and
    Barnaul/Rubtsovsk sit on DIFFERENT boundary segments (Ob river,
    explicitly VI, vs railway, unassigned). A V Rubtsovsk next to a VI
    Barnaul is coherent. barnaul-ru and novosibirsk-ru need NO change.
    This reasoning is recorded in the core-row note.

Encoding: 12-row kulunda-template V-rebuild for rubtsovsk-ru (Passes A
and B agree exactly on all 12 rows). Rows 1-10 are new/re-based; the two
1995 rows are carried over UNCHANGED (full mop-82 notes preserved — the
summary's stub notes are not used). Discrepancies resolved per the
summary: follow A/B on the +1h UTC shift of the re-based 1921/1924
instants (Pass C's "unchanged" is an error); 1921-08-31 kind is
"standard" (karasuk/tomsk convention), not kulunda's "dst".
LMT corrected 20100 -> 19492 (81.21685E x 240 = 19492.04; the old 20100
is the Barnaul-meridian seed value, not Rubtsovsk's longitude LMT).

Registry: registers src_ru_map1947_krivenyshev (Pass A proposal,
facts-only, proprietary digitisation) for row-note citation.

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

# Set by the parent from the browser-leg outcome: "probable" (default) or
# "certain" if Altaiskaya pravda names Rubtsovsk in the 1 Mar 1957 change.
CORE_CERTAINTY = os.environ.get("MOP265_CORE_CERTAINTY", "probable")
assert CORE_CERTAINTY in ("probable", "certain"), CORE_CERTAINTY

cities_path = os.path.join(DB, "data", "cities.json")
reg_path = os.path.join(DB, "sources", "registry.json")

with open(cities_path) as f:
    cities = json.load(f)
with open(reg_path) as f:
    reg = json.load(f)

n_keys_before = len(cities)
n_cities_before = sum(1 for k, v in cities.items()
                      if k != "_note" and isinstance(v, dict))
n_over_before = sum(len(v.get("overrides", [])) for k, v in cities.items()
                    if k != "_note" and isinstance(v, dict))
n_reg_before = len(reg)

RUB = cities["rubtsovsk-ru"]
old = RUB["overrides"]
assert len(old) == 8, len(old)
old_1995 = [o for o in old if o["at_utc"].startswith("1995-")]
assert len(old_1995) == 2, old_1995
# The 1995 rows are carried over byte-identical (full mop-82 notes).
assert old_1995[0]["offset_before_s"] == 28800
assert old_1995[0]["offset_after_s"] == 28800
assert old_1995[1]["offset_before_s"] == 28800
assert old_1995[1]["offset_after_s"] == 25200

L265_1 = (" L265-1: Barnaul stays VI — it sits on the Ob, which the decree's "
          "§5 note assigns to the 6th belt; Barnaul and Rubtsovsk sit on "
          "different boundary segments (Ob river, explicitly VI, vs railway, "
          "unassigned), so a V Rubtsovsk next to a VI Barnaul is coherent.")

NEW_ROWS = [
    {"at_utc": "-9999-01-01T00:00:00Z", "offset_before_s": None,
     "offset_after_s": 19492, "abbr_before": None, "abbr_after": "LMT",
     "kind": "lmt", "source": "src_t11_lmt_longitude", "certainty": "estimated",
     "note": "Longitude-derived LMT backfill: lon 81.21685E x 240 = 19492.04, "
             "round 19492 (+5:24:52). The current chain's 20100 is the "
             "Barnaul-meridian seed value, not Rubtsovsk's longitude LMT — "
             "corrected in this rebuild (kulunda precedent)."},
    {"at_utc": "1919-12-09T18:25:00Z", "offset_before_s": 19492,
     "offset_after_s": 21600, "abbr_before": "LMT", "abbr_after": "+06",
     "kind": "lmt", "source": "src_ru_dec1919_59", "certainty": "estimated",
     "note": "V belt +1h at the Barnaul Red-takeover instant (template "
             "instant, as kulunda-ru). Replaces the seed Asia/Barnaul row at "
             "the same instant."},
    {"at_utc": "1921-02-14T17:00:00Z", "offset_before_s": 21600,
     "offset_after_s": 25200, "abbr_before": "+06", "abbr_after": "+07",
     "kind": "dst", "source": "src_ru_dec1921_63", "certainty": "estimated",
     "note": "SNK RSFSR No.63 (03.02.1921): +1h at 23:00 night 14->15.02. "
             "at_utc = 23:00 at GMT+6. Mirrors kulunda-ru; local observance "
             "unattested."},
    {"at_utc": "1921-03-20T16:00:00Z", "offset_before_s": 25200,
     "offset_after_s": 28800, "abbr_before": "+07", "abbr_after": "+08",
     "kind": "dst", "source": "src_ru_dec1921_121", "certainty": "estimated",
     "note": "SNK RSFSR No.121 (07.03.1921): +1h at 23:00 night 20->21.03. "
             "at_utc = 23:00 at GMT+7. Mirrors kulunda-ru."},
    {"at_utc": "1921-08-31T16:00:00Z", "offset_before_s": 28800,
     "offset_after_s": 25200, "abbr_before": "+08", "abbr_after": "+07",
     "kind": "standard", "source": "src_ru_dec1921_433",
     "certainty": "estimated",
     "note": "SNK RSFSR No.433 (22.08.1921): -1h at 24:00 31.08. "
             "at_utc = 24:00 at GMT+8. Kind follows the karasuk-ru/tomsk-ru "
             "convention (standard); kulunda-ru/slavgorod-ru use 'dst' here, "
             "a pre-existing inconsistency — do not copy it."},
    {"at_utc": "1921-09-30T17:00:00Z", "offset_before_s": 25200,
     "offset_after_s": 21600, "abbr_before": "+07", "abbr_after": "+06",
     "kind": "standard", "source": "src_ru_dec1921_433",
     "certainty": "estimated",
     "note": "SNK RSFSR No.433 (22.08.1921): -1h at 24:00 30.09. "
             "at_utc = 24:00 at GMT+7. Returns to belt+1h base. Mirrors "
             "kulunda-ru."},
    {"at_utc": "1924-05-01T18:00:00Z", "offset_before_s": 21600,
     "offset_after_s": 18000, "abbr_before": "+06", "abbr_after": "+05",
     "kind": "decree", "source": "src_ru_dec1924_0315", "certainty": "probable",
     "note": "SNK SSSR 15.03.1924 art.4: all clocks to zone time at 00:00 "
             "local 01->02.05.1924. at_utc = 00:00 at GMT+6 (V belt+1h base). "
             "Mirrors kulunda-ru."},
    {"at_utc": "1930-06-20T18:00:00Z", "offset_before_s": 18000,
     "offset_after_s": 18000, "abbr_before": "+05", "abbr_after": "+05",
     "kind": "decree", "source": "src_ru_dec1930_60", "certainty": "probable",
     "note": "No-op cancels the seed Asia/Barnaul +06->+07 row at this "
             "instant (city was at +05, not +06 after the 1924 row). "
             "Merge-mechanics row, not a historical event. Mirrors "
             "kulunda-ru."},
    {"at_utc": "1930-06-20T19:00:00Z", "offset_before_s": 18000,
     "offset_after_s": 21600, "abbr_before": "+05", "abbr_after": "+06",
     "kind": "decree", "source": "src_ru_dec1930_60", "certainty": "probable",
     "note": "SNK SSSR 16.06.1930 No.60: +1h at 00:00 local 21.06.1930. "
             "at_utc = 00:00 at GMT+5. Decree time begins: V belt +1h = +06. "
             "Mirrors kulunda-ru."},
    {"at_utc": "1957-02-28T21:00:00Z", "offset_before_s": 21600,
     "offset_after_s": 25200, "abbr_before": "+06", "abbr_after": "+07",
     "kind": "admin", "source": "src_ru_dec1956_0528",
     "certainty": CORE_CERTAINTY,
     "note": "[CORE ROW] 1956-05-28 Interdepartmental Commission decision, "
             "App.1/2: V/VI boundary moved from the Barnaul-Semipalatinsk "
             "railway to the Kazakh SSR / Altai Krai border; whole of Altai "
             "Krai in the VI belt. Rubtsovsk V -> VI: clocks +1h on "
             "1957-03-01 00:00 MSK (=1957-02-28T21:00Z). 6th belt + decree "
             "time = +7. Same instant/source/kind as kulunda-ru/slavgorod-ru "
             "core rows. Postponed from the decision's planned 1 Dec 1956 "
             "(Astronomicheskiy kalendar 1962 App. III pp.752-753, via "
             "Nepriyatel 2015 post). Map corroboration (probable, not "
             "certification): 1947 Atlas of the Officer plate colours the "
             "Rubtsovsk area green V; Krivenyshev 1956 commentary calls "
             "Altai Krai (Barnaul) belt V pre-reform. Altaiskaya pravda "
             "Nos. 47-52 (24 Feb-2 Mar 1957) carry NO kraiispolkom "
             "time-change announcement (live-browser read, mop-265, 24 "
             "pages visually inspected; a small unboxed item cannot be "
             "absolutely excluded) — the change was not announced in that "
             "paper, so the hour rests on the 1956 decision + AK 1962 "
             "postponement record, not on a Rubtsovsk press notice." + L265_1},
]

RUB["overrides"] = NEW_ROWS + old_1995

# --- Registry: optional 1947-map source (Pass A proposal, facts-only) ------
if "src_ru_map1947_krivenyshev" not in reg:
    reg["src_ru_map1947_krivenyshev"] = {
        "id": "src_ru_map1947_krivenyshev",
        "title": "Krivenyshev digitisation of the 1947 time-zone map "
                 "(Atlas of the Officer, General Staff, Moscow, 1947)",
        "url": "https://www.worldtimezone.com/dst_news/"
               "dst_news_russia-map-1947.html",
        "license": "Proprietary digitisation (worldtimezone.com asserts "
                   "copyright, reproduction requires written permission); "
                   "facts extracted only, no data ingested — same treatment "
                   "as src_mop211_thorsen_dst_map_2000. Underlying 1947 "
                   "Soviet official atlas: public-domain act-adjacent work "
                   "cited for facts only.",
        "attribution": "Alexander Krivenyshev / WorldTimeZone.com "
                       "(digitisation); underlying plate: Atlas of the "
                       "Officer, General Staff of the Armed Forces of the "
                       "USSR, Military Topographic Directorate, Moscow, "
                       "1947 (official publication)",
        "note": "OPTIONAL registration, for citing the map in row notes only. "
                "The map is corroboration for the Rubtsovsk AREA being V in "
                "1947 (green wedge, carried live-browser read mop-263); it "
                "cannot certify the town-on-the-line assignment (900x620, "
                "~13 km/px, no railway lines drawn, 10-verst strip "
                "sub-pixel). Do NOT cite as the source of any offset row — "
                "the 1957 core row cites src_ru_dec1956_0528.",
    }
    print("registered src_ru_map1947_krivenyshev")
else:
    print("src_ru_map1947_krivenyshev already registered")

with open(cities_path, "w") as f:
    json.dump(cities, f, indent=1, ensure_ascii=False)
    f.write("\n")
with open(reg_path, "w") as f:
    json.dump(reg, f, indent=1, ensure_ascii=False)
    f.write("\n")

# --- Verify on disk ---------------------------------------------------------
with open(cities_path) as f:
    cities2 = json.load(f)
with open(reg_path) as f:
    reg2 = json.load(f)
with open(os.path.join(DB, "data", "zones.json")) as f:
    zones = json.load(f)

n_keys2 = len(cities2)
n_cities2 = sum(1 for k, v in cities2.items()
                if k != "_note" and isinstance(v, dict))
n_over2 = sum(len(v.get("overrides", [])) for k, v in cities2.items()
              if k != "_note" and isinstance(v, dict))
assert n_keys2 == n_keys_before, (n_keys2, n_keys_before)
assert n_cities2 == n_cities_before, (n_cities2, n_cities_before)
assert len(reg2) == n_reg_before + 1, (len(reg2), n_reg_before)
assert n_over2 == n_over_before + 4, (n_over2, n_over_before)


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


touched = ["rubtsovsk-ru", "barnaul-ru", "kulunda-ru", "slavgorod-ru",
           "karasuk-ru", "novosibirsk-ru", "tomsk-ru", "ust-kamenogorsk-kz",
           "semey-kz"]
for k in touched:
    n = merged_chain(cities2[k]["default_zone"], cities2[k])
    print(f"merged chain {k}: {n} rows, 0 breaks")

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

print(f"mop-up-265 encode OK: keys {n_keys_before} -> {n_keys2} (+0 cities); "
      f"sources {n_reg_before} -> {len(reg2)} (+1); "
      f"overrides {n_over_before} -> {n_over2} (+4 net: 8 -> 12 rows on "
      f"rubtsovsk-ru); core-row certainty {CORE_CERTAINTY}")

# --- Regenerate ATTRIBUTIONS.md -------------------------------------------
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
