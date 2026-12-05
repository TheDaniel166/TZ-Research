#!/usr/bin/env python3
"""mop263_encode.py — mop-up-263 merge (parent).

Encodes, following the mop-262 precedent (kulunda/slavgorod full chains):
  * ust-kamenogorsk-kz (new): full 11-row chain; core mirror row VI->V
    +07->+06 at 1957-02-28T21:00:00Z (probable, admin, src_ru_dec1956_0528).
    L6 decision (parent): FULL chain, not the 5-row minimal alternative —
    the 1919-1930 belt history was researched firsthand this run (decrees
    read; 1924/1930/1957 instants corroborated by the lead-grade Kazakhstan
    timeline), the minimal chain's 1924 instant (18:52:12Z) is Almaty's
    local midnight, not Ust-Kamenogorsk's (true instant 17:00Z), and it
    matches the kulunda/slavgorod precedent for the same instrument. The
    one-city depth deviation from the other 17 KZ cities' T11 2-row chains
    is accepted; backfilling 1919/1921 rows for the other KZ cities is a
    separate later decision (banked, not this run).
  * karasuk-ru (new): full 11-row chain; core row V->VI +06->+07 at
    1957-02-28T21:00:00Z (probable, admin, src_ru_dec1956_0528).
    Coordinates GeoNames-verified by the parent at merge (53d44'22.31"N,
    78d02'37.93"E) — NOT the pass's lead-grade 53.73333N/78.03333E, so the
    LMT is 18731s (+5:12:11), not the proposed 18728s.
  * Registry: src_atlas_sssr_1962_ign (holding record only, cited by no row).
  * Registry fix: mop14c_snk_sssr_1924 — its istmat node-49574 URL is WRONG
    (node 49574 is SZ SSSR 1930 No.18 art.208, an unrelated STO decree,
    verified firsthand mop-263 Pass C). URL re-pointed to the verified text
    host (WorldTimeZone mirror, same as src_ru_dec1924_0315); the true
    istmat node is unlocated — live-browser leg C-leg-1924-node running
    in parallel; if it finds the node the URL will be corrected again.
  * Rubtsovsk: NO ROW (Pass A decided, parent concurs). The 1947
    Krivenyshev map colours the area around Rubtsovsk V, but the town sits
    ON the Barnaul-Semipalatinsk railway line itself, which the Barnaul
    anchor (VI, no 1957 change) and the Semey anchor (V, south end) place
    in VI on the krai side of the Kazakh border; a 10-verst strip is far
    below the 900x620 map's resolution, so the map does not falsify the
    decision. The remaining falsifier (1919 appendix assigning the railway
    explicitly, or the 1962 App. III district list) stays banked (L2/L3).
  * Pass C decrees (1924 art.4, 1930 No.60, 1919 No.314): no db effect;
    rubtsovsk-ru 1924 row corroborated as written; certainty stays
    probable (consistency with barnaul/kulunda/slavgorod 1924 rows).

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

cities_path = os.path.join(DB, "data", "cities.json")
reg_path = os.path.join(DB, "sources", "registry.json")
zones_path = os.path.join(DB, "data", "zones.json")

cities = json.load(open(cities_path))
reg = json.load(open(reg_path))
zones = json.load(open(zones_path))

n_cities_before = len(cities)
n_reg_before = len(reg)
n_over_before = sum(len(v.get("overrides", [])) for k, v in cities.items()
                    if k != "_note" and isinstance(v, dict))
assert "ust-kamenogorsk-kz" not in cities
assert "karasuk-ru" not in cities
assert "src_atlas_sssr_1962_ign" not in reg

# --- 1. ust-kamenogorsk-kz: full 11-row chain (Pass A proposal, verbatim) --
UK = {
    "admin1": "East Kazakhstan Region",
    "ascii_name": "Ust-Kamenogorsk",
    "country": "KZ",
    "default_zone": "Asia/Almaty",
    "geonames_id": None,
    "lat": 49.97143,
    "lon": 82.60586,
    "name": "Ust-Kamenogorsk",
    "note": ("New city (mop-up-263). City, administrative centre of East Kazakhstan "
             "Region, Kazakhstan, on the Irtysh at 82.61E — east of the "
             "Barnaul–Semipalatinsk railway, so VI belt (+07 with decree time) "
             "before 1957; the 1956-05-28 Interdepartmental Commission decision "
             "(App. 2: East Kazakhstan Oblast wholly in the 5th belt) moved it "
             "VI -> V (+07 -> +06) on 1 Mar 1957, the mirror image of the "
             "Kulunda/Slavgorod move. After 1957 it tracks Almaty exactly "
             "(seed DST rows, 1991/1992, 2024 unification). Coordinates "
             "GeoNames-verified 2026-11-15 (49°58′17.15″N, 82°36′21.10″E, seat "
             "of first-order administrative division, pop. 319,067); geonames_id "
             "null (not exposed by the search UI in the text tier; do not guess). "
             "Semey (Semipalatinsk) needs no row — it stayed V (App. 2)."),
    "overrides": [
        {"at_utc": "-9999-01-01T00:00:00Z", "offset_before_s": None,
         "offset_after_s": 19825, "abbr_before": None, "abbr_after": "LMT",
         "kind": "lmt", "source": "src_t11_lmt_longitude", "certainty": "estimated",
         "note": ("T11 longitude-derived LMT backfill: Ust-Kamenogorsk initial state "
                  "+5:30:25 (lon 82.60586E; method round(lon x 240) s). Estimated "
                  "fallback. Coordinates GeoNames-verified 2026-11-15 "
                  "(49d58'17.15\"N, 82d36'21.10\"E, seat of first-order admin "
                  "division, pop. 319,067). GeoNames ID not recorded (not exposed "
                  "by the search UI in the text tier; do not guess).")},
        {"at_utc": "1919-12-09T18:25:00Z", "offset_before_s": 19825,
         "offset_after_s": 25200, "abbr_before": "LMT", "abbr_after": "+07",
         "kind": "lmt", "source": "src_ru_dec1919_59", "certainty": "estimated",
         "note": ("VI belt +1h at the Barnaul Red-takeover instant; mirrors "
                  "barnaul-ru's 1919 row (VI belt +1h = +07). The "
                  "Ust-Kamenogorsk-area takeover date itself is unverified, so "
                  "estimated. Kazakh ASSR was part of the RSFSR until 1936; the "
                  "1919 decree applied RSFSR-wide in principle, but local "
                  "implementation in the Semipalatinsk area during the Civil War "
                  "is unattested. No seed row at this instant (Asia/Almaty has no "
                  "1919 row).")},
        {"at_utc": "1921-02-14T16:00:00Z", "offset_before_s": 25200,
         "offset_after_s": 28800, "abbr_before": "+07", "abbr_after": "+08",
         "kind": "dst", "source": "src_ru_dec1921_63", "certainty": "estimated",
         "note": ("SNK RSFSR No.63 (03.02.1921): +1h at 23:00 night 14->15.02, "
                  "RSFSR-wide by telegraph. at_utc = 23:00 at GMT+7 (VI belt+1h "
                  "base). Local observance unattested; estimated. Mirrors "
                  "barnaul-ru.")},
        {"at_utc": "1921-03-20T15:00:00Z", "offset_before_s": 28800,
         "offset_after_s": 32400, "abbr_before": "+08", "abbr_after": "+09",
         "kind": "dst", "source": "src_ru_dec1921_121", "certainty": "estimated",
         "note": ("SNK RSFSR No.121 (07.03.1921): +1h at 23:00 night 20->21.03, "
                  "RSFSR-wide by telegraph. at_utc = 23:00 at GMT+8. Local "
                  "observance unattested; estimated. Mirrors barnaul-ru.")},
        {"at_utc": "1921-08-31T15:00:00Z", "offset_before_s": 32400,
         "offset_after_s": 28800, "abbr_before": "+09", "abbr_after": "+08",
         "kind": "standard", "source": "src_ru_dec1921_433",
         "certainty": "estimated",
         "note": ("SNK RSFSR No.433 (22.08.1921): -1h at 24:00 31.08, RSFSR-wide "
                  "by telegraph. at_utc = 24:00 at GMT+9. Local observance "
                  "unattested; estimated. Mirrors barnaul-ru.")},
        {"at_utc": "1921-09-30T16:00:00Z", "offset_before_s": 28800,
         "offset_after_s": 25200, "abbr_before": "+08", "abbr_after": "+07",
         "kind": "standard", "source": "src_ru_dec1921_433",
         "certainty": "estimated",
         "note": ("SNK RSFSR No.433 (22.08.1921): -1h at 24:00 30.09, RSFSR-wide "
                  "by telegraph. at_utc = 24:00 at GMT+8. Returns to belt+1h "
                  "base. Local observance unattested; estimated. Mirrors "
                  "barnaul-ru.")},
        {"at_utc": "1924-05-01T17:00:00Z", "offset_before_s": 25200,
         "offset_after_s": 21600, "abbr_before": "+07", "abbr_after": "+06",
         "kind": "decree", "source": "src_ru_dec1924_0315", "certainty": "probable",
         "note": ("SNK SSSR 15.03.1924 art.4: all clocks to zone time at 00:00 "
                  "local 01->02.05.1924. at_utc = 00:00 at GMT+7. Identical to "
                  "barnaul-ru's 1924 row (Barnaul also VI belt). Corroborated at "
                  "lead grade by en.wikipedia 'Time in Kazakhstan': "
                  "Ust-Kamenogorsk +6 (1924).")},
        {"at_utc": "1924-05-01T18:52:12Z", "offset_before_s": 21600,
         "offset_after_s": 21600, "abbr_before": "+06", "abbr_after": "+06",
         "kind": "decree", "source": "src_ru_dec1924_0315", "certainty": "probable",
         "note": ("No-op cancels the seed Asia/Almaty LMT->+05 row at this instant "
                  "(the seed's Almaty-meridian LMT row does not apply to a VI-belt "
                  "city already at +06 after the 17:00Z row). REQUIRED for "
                  "merged-chain continuity: without it the seed row (18468->18000) "
                  "would fire and break the chain. Merge-mechanics row, not a "
                  "historical event.")},
        {"at_utc": "1930-06-20T18:00:00Z", "offset_before_s": 21600,
         "offset_after_s": 25200, "abbr_before": "+06", "abbr_after": "+07",
         "kind": "decree", "source": "src_ru_dec1930_60", "certainty": "probable",
         "note": ("SNK SSSR 16.06.1930 No.60: +1h at 00:00 local 21.06.1930. "
                  "at_utc = 00:00 at GMT+6. Decree time begins: VI belt +1h = "
                  "+07. Corroborated at lead grade by en.wikipedia 'Time in "
                  "Kazakhstan': Ust-Kamenogorsk +7 (1931).")},
        {"at_utc": "1930-06-20T19:00:00Z", "offset_before_s": 25200,
         "offset_after_s": 25200, "abbr_before": "+07", "abbr_after": "+07",
         "kind": "decree", "source": "src_ru_dec1930_60", "certainty": "probable",
         "note": ("No-op cancels the seed's +05->+06 row at this instant (city was "
                  "at +06, not +05); the real decree step is the 18:00Z row above. "
                  "Mirror of the kulunda-ru 1930 pair with the order reversed "
                  "(real step precedes the seed instant here).")},
        {"at_utc": "1957-02-28T21:00:00Z", "offset_before_s": 25200,
         "offset_after_s": 21600, "abbr_before": "+07", "abbr_after": "+06",
         "kind": "admin", "source": "src_ru_dec1956_0528", "certainty": "probable",
         "note": ("[CORE ROW] 1956-05-28 Interdepartmental Commission decision, "
                  "App.2: East Kazakhstan Oblast wholly in the 5th belt; App.1: "
                  "V/VI boundary moved from the Barnaul–Semipalatinsk railway to "
                  "the Kazakh SSR / Altai Krai border. Ust-Kamenogorsk VI -> V "
                  "belt: clocks -1h on 1957-03-01 00:00 MSK (=1957-02-28T21:00Z). "
                  "5th belt + decree time = +6. Mirror of the kulunda-ru/"
                  "slavgorod-ru core row (direction reversed); same instant/source/"
                  "certainty/kind as the tyumen-ru 1957 precedent. Postponed from "
                  "the decision's planned 1 Dec 1956 (2015 blog post, citing the "
                  "1962 calendar App. III). Corroborated at lead grade by "
                  "en.wikipedia 'Time in Kazakhstan': Ust-Kamenogorsk +7 (1931) "
                  "-> +6 (1957); 'eastern districts of the East Kazakhstan Region "
                  "reverted to their standard zone time, effectively canceling "
                  "Decree Time there'.")},
    ],
}
cities["ust-kamenogorsk-kz"] = UK

# --- 2. karasuk-ru: full 11-row chain (Pass B proposal, GeoNames-corrected) --
# GeoNames (parent, 2026-11-15): 53d44'22.31"N, 78d02'37.93"E ->
# lat 53.73953, lon 78.04387, LMT round(78.04387*240) = 18731 (+5:12:11).
KAR = {
    "admin1": "Novosibirsk Oblast",
    "ascii_name": "Karasuk",
    "country": "RU",
    "default_zone": "Asia/Novosibirsk",
    "geonames_id": None,
    "lat": 53.73953,
    "lon": 78.04387,
    "name": "Karasuk",
    "note": ("New city (mop-up-263). Town, admin centre of Karasuksky District, "
             "Novosibirsk Oblast, on the Karasuk river in the north of the Kulunda "
             "steppe, 678 km west of Novosibirsk, ~78.04E — far west of the 1919 "
             "V/VI boundary (82.5 deg meridian - Ob - Barnaul-Semipalatinsk "
             "railway), so V belt (applied MSK+3) until the 28 May 1956 "
             "Interdepartmental Commission decision moved the whole oblast into "
             "the VI belt, effective 1 Mar 1957 (+06 -> +07). After 1957 it "
             "tracks Novosibirsk exactly (seed DST rows, 1993 oblast-wide move "
             "to +06 standard, 2016 return to +07). Coordinates GeoNames-verified "
             "2026-11-15 (53°44′22.31″N, 78°02′37.93″E, seat of second-order "
             "administrative division, pop. 28,589); geonames_id null (not "
             "exposed by the search UI in the text tier; do not guess)."),
    "overrides": [
        {"at_utc": "-9999-01-01T00:00:00Z", "offset_before_s": None,
         "offset_after_s": 18731, "abbr_before": None, "abbr_after": "LMT",
         "kind": "lmt", "source": "src_t11_lmt_longitude", "certainty": "estimated",
         "note": ("T11 longitude-derived LMT backfill: Karasuk initial state "
                  "+5:12:11 (lon 78.04387E; method round(lon x 240) s). Estimated "
                  "fallback. Coordinates GeoNames-verified 2026-11-15 "
                  "(53°44′22.31″N, 78°02′37.93″E, seat of second-order "
                  "administrative division, pop. 28,589). GeoNames ID not recorded "
                  "(not exposed by the search UI in the text tier; do not guess).")},
        {"at_utc": "1919-12-13T22:28:20Z", "offset_before_s": 18731,
         "offset_after_s": 21600, "abbr_before": "LMT", "abbr_after": "+06",
         "kind": "lmt", "source": "src_ru_dec1919_59", "certainty": "estimated",
         "note": ("Belt+1h at the Novosibirsk Red-takeover instant (04:00 local "
                  "14.12.1919, novosibirsk-ru row). Karasuk was V belt under "
                  "Decree No.59 (82.5 deg meridian - Ob - Barnaul-Semipalatinsk "
                  "railway line), so adoption is +06, not +07. Karasuk-area "
                  "takeover date unverified, so estimated. Mirrors novosibirsk-ru "
                  "at -1h.")},
        {"at_utc": "1919-12-14T00:28:20Z", "offset_before_s": 21600,
         "offset_after_s": 21600, "abbr_before": "+06", "abbr_after": "+06",
         "kind": "lmt", "source": "src_mop58_nso_archive100",
         "certainty": "estimated",
         "note": ("No-op neutralizing zone row Asia/Novosibirsk transitions/1 "
                  "(1919-12-14T00:28:20Z LMT->+06) for karasuk-ru: the city "
                  "already adopted +06 at the takeover instant (row above), so no "
                  "clock change occurred here at the zone instant. Mirrors the "
                  "novosibirsk-ru +07->+07 no-op.")},
        {"at_utc": "1921-02-14T17:00:00Z", "offset_before_s": 21600,
         "offset_after_s": 25200, "abbr_before": "+06", "abbr_after": "+07",
         "kind": "dst", "source": "src_ru_dec1921_63", "certainty": "estimated",
         "note": ("SNK RSFSR No.63 (03.02.1921): +1h at 23:00 night 14->15.02, "
                  "RSFSR-wide by telegraph. at_utc = 23:00 at GMT+6. Local "
                  "Siberian observance unattested; estimated. Mirrors "
                  "novosibirsk-ru at -1h / +1h later in UTC.")},
        {"at_utc": "1921-03-20T16:00:00Z", "offset_before_s": 25200,
         "offset_after_s": 28800, "abbr_before": "+07", "abbr_after": "+08",
         "kind": "dst", "source": "src_ru_dec1921_121", "certainty": "estimated",
         "note": ("SNK RSFSR No.121 (07.03.1921): +1h at 23:00 night 20->21.03. "
                  "at_utc = 23:00 at GMT+7. Local observance unattested; "
                  "estimated.")},
        {"at_utc": "1921-08-31T16:00:00Z", "offset_before_s": 28800,
         "offset_after_s": 25200, "abbr_before": "+08", "abbr_after": "+07",
         "kind": "standard", "source": "src_ru_dec1921_433",
         "certainty": "estimated",
         "note": ("SNK RSFSR No.433 (22.08.1921): -1h at 24:00 31.08. at_utc = "
                  "24:00 at GMT+8. Local observance unattested; estimated.")},
        {"at_utc": "1921-09-30T17:00:00Z", "offset_before_s": 25200,
         "offset_after_s": 21600, "abbr_before": "+07", "abbr_after": "+06",
         "kind": "standard", "source": "src_ru_dec1921_433",
         "certainty": "estimated",
         "note": ("SNK RSFSR No.433 (22.08.1921): -1h at 24:00 30.09. at_utc = "
                  "24:00 at GMT+7. Returns to belt+1h base. Local observance "
                  "unattested; estimated.")},
        {"at_utc": "1924-05-01T18:00:00Z", "offset_before_s": 21600,
         "offset_after_s": 18000, "abbr_before": "+06", "abbr_after": "+05",
         "kind": "decree", "source": "src_ru_dec1924_0315", "certainty": "probable",
         "note": ("SNK SSSR 15.03.1924 art.4: all clocks to zone time at 00:00 "
                  "local 01->02.05.1924. at_utc = 00:00 at GMT+6. Identical to "
                  "kulunda-ru's 1924 row (V belt).")},
        {"at_utc": "1930-06-20T18:00:00Z", "offset_before_s": 18000,
         "offset_after_s": 18000, "abbr_before": "+05", "abbr_after": "+05",
         "kind": "decree", "source": "src_ru_dec1930_60", "certainty": "probable",
         "note": ("No-op cancels the seed's +06->+07 row at this instant (Karasuk "
                  "was at +05, not +06); the real decree step is the 19:00Z row "
                  "below. SNK SSSR 16.06.1930 No.60: +1h at 00:00 21.06 local.")},
        {"at_utc": "1930-06-20T19:00:00Z", "offset_before_s": 18000,
         "offset_after_s": 21600, "abbr_before": "+05", "abbr_after": "+06",
         "kind": "decree", "source": "src_ru_dec1930_60", "certainty": "probable",
         "note": ("SNK SSSR 16.06.1930 No.60: +1h at 00:00 local 21.06.1930. "
                  "at_utc = 00:00 at GMT+5. Decree time begins: V belt +1h = +06 "
                  "(MSK+3).")},
        {"at_utc": "1957-02-28T21:00:00Z", "offset_before_s": 21600,
         "offset_after_s": 25200, "abbr_before": "+06", "abbr_after": "+07",
         "kind": "admin", "source": "src_ru_dec1956_0528", "certainty": "probable",
         "note": ("[CORE ROW] 1956-05-28 Interdepartmental Commission decision, "
                  "App.1/2: V/VI boundary moved from the 1919 river/railway line "
                  "(82.5 deg meridian - Ob - Barnaul-Semipalatinsk railway) to "
                  "the administrative borders; whole Novosibirsk oblast in the VI "
                  "belt (App.2 lists Novosibirskaya oblast under the 6th belt). "
                  "Karasuk V -> VI belt: clocks +1h on 1957-03-01 00:00 MSK "
                  "(=1957-02-28T21:00Z). 6th belt + decree time = +07 (MSK+4). "
                  "Postponed from the decision's planned 1 Dec 1956; the 1962 "
                  "'Astronomicheskiy kalendar' App. III states the boundaries "
                  "were changed 01 March 1957. Same instant/source/certainty/kind "
                  "as the kulunda-ru / slavgorod-ru / tyumen-ru 1957 precedent. "
                  "The 1962 Atlas SSSR (GUGK) shows MSK+4 applied in the western "
                  "districts by 1962 (terminus ante quem; map not yet read "
                  "firsthand — leg B4a).")},
    ],
}
cities["karasuk-ru"] = KAR

# --- 3. Registry: IGN holding record (no row cites it) ----------------------
reg["src_atlas_sssr_1962_ign"] = {
    "license": "n/a (bibliographic catalogue record; IGN data policy CC-BY 4.0 compatible)",
    "note": ("Holding record only — the record lists no contents, so it cannot "
             "yet be cited as evidence the atlas holds a time-zone map (that "
             "rests on a Wikipedia citation, lead only). Cited by no row. "
             "Upgrade to a data source only after the map is read (leg B4a, "
             "mop-up-263). Bibliographic identity: [Teplova S.N.], Moscow, 1962, "
             "1 atlas (185 pp.), colour, 40 x 29 cm, call no. NC220, record "
             "C00028812c."),
    "title": ("Atlas SSSR, Moscow, 1962 — IGN (Instituto Geografico Nacional, "
             "Madrid) cartoteca catalogue record"),
    "url": "https://www.ign.es/web/catalogo-cartoteca/resources/html/028812.html",
}

# --- 4. Registry fix: mop14c_snk_sssr_1924 wrong istmat node ---------------
entry = reg["mop14c_snk_sssr_1924"]
assert entry["url"] == "https://istmat.org/node/49574", entry["url"]
entry["url"] = "https://WorldTimeZone.com/dst_news/dst_news_russia-1924-03-15.html"
entry["note"] = (
    "Covers: art.4 — clocks set to zone (belt) time at 00:00 local night "
    "01->02.05.1924, USSR-wide. [CORRECTED 2026-11-15, mop-up-263] The "
    "istmat.org node-49574 URL formerly given here is WRONG: node 49574 is SZ "
    "SSSR 1930 No.18 art.208, an unrelated STO decree on the abolition of the "
    "Committee for Local Transport (verified firsthand, Pass C). The true "
    "istmat node for the 1924 decree is unlocated (leg C-leg-1924-node, "
    "live-browser search running mop-up-263); until it is found the URL here "
    "points at the verified text host (WorldTimeZone transcription, same text "
    "as src_ru_dec1924_0315). Do not cite node 49574 for the 1924 decree."
)

# --- 5. Write back, verify counts -----------------------------------------
with open(cities_path, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(reg_path, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=1)
    f.write("\n")

cities2 = json.load(open(cities_path))
reg2 = json.load(open(reg_path))
n_over2 = sum(len(v.get("overrides", [])) for k, v in cities2.items()
              if k != "_note" and isinstance(v, dict))
assert len(cities2) == n_cities_before + 2, (len(cities2), n_cities_before)
assert len(reg2) == n_reg_before + 1, (len(reg2), n_reg_before)
assert n_over2 == n_over_before + 22, (n_over2, n_over_before)
assert "src_atlas_sssr_1962_ign" in reg2

# --- 6. Merged-chain checks on disk ----------------------------------------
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

for k in ("ust-kamenogorsk-kz", "karasuk-ru", "kulunda-ru", "slavgorod-ru",
          "rubtsovsk-ru", "barnaul-ru", "semey-kz", "novosibirsk-ru"):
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
        assert o["certainty"] in ("certain", "probable", "estimated", "disputed"), o
        assert o["kind"] in ("lmt", "standard", "dst", "double_dst", "war",
                             "decree", "admin"), o

print(f"mop-up-263 encode OK: keys {n_cities_before} -> {len(cities2)} (+2 cities); "
      f"sources {n_reg_before} -> {len(reg2)} (+1); "
      f"overrides {n_over_before} -> {n_over2} (+22)")

# --- 7. Regenerate ATTRIBUTIONS.md -----------------------------------------
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
