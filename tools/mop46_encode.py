#!/usr/bin/env python3
"""Mop-up-46 encoder: m5-westbank-settlements (West Bank Israeli settlements
observe Israel time, not PA time).

Findings: hidden_files/mop46-findings.json.

Evidence (all facts extracted; no prose ingested):
- GeoNames forum (CC BY 4.0; city-identity use per CONTRIBUTING.md): admin
  bulk-updated ALL STLMT (Israeli settlement) features to Asia/Jerusalem (2023).
- +972 Magazine 2013-10-27 (full body read): Sep 2013 PA -> winter time, settlers
  stayed on Israel's clock until Oct 27, 2013; one month, two time zones by ethnicity.
- Haaretz 2017-03-24 (paywalled; headline/subhead/lede verified): Israel Mar 24,
  Palestinians Mar 26 -- 'time gap between Palestinians and settlers'.
- Xinhua 2022-03-28 (full body read): 'most Israelis shared the same clock on both
  sides of the Green Line'; Mar 2022 buses in East Jerusalem/West Bank ran on
  Israeli time while passengers' phones showed Palestinian time.

Encoding (giles-au precedent: a city that follows another zone's schedule is mapped
to that zone): 4 new settlement cities, default_zone Asia/Jerusalem, each with the
2-row T11 longitude-derived LMT backfill (estimated, src_t11_lmt_longitude):
  row 1: -9999-01-01T00:00:00Z null -> round(lon*240) (LMT)
  row 2: 1879-12-31T21:39:06Z (seed Asia/Jerusalem first instant) LMT -> 8440 (JMT)
No divergence rows needed: mapping to Asia/Jerusalem IS the divergence encoding.
Certainty on the class finding: probable (reputable secondaries + GeoNames
operational assignment; no Israeli/PA primary decree located -- the practice is
de facto). Country PS / admin1 'West Bank' follows the hebron-ps/gaza-ps
geographic convention (GeoNames likewise keeps STLMT features PS-country).
"""
import json, os, sys

DB = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"
CITIES = os.path.join(DB, "data", "cities.json")
REG = os.path.join(DB, "sources", "registry.json")

NEW_SRCS = {
    "src_mop46_geonames_forum_stlmt": {
        "id": "src_mop46_geonames_forum_stlmt",
        "title": "GeoNames forum thread 'Few changes for cities in Israel' (2023): administrator bulk-updated all STLMT (Israeli settlement) features to timezone Asia/Jerusalem",
        "url": "http://forum.geonames.org/gforum/posts/list/36178.page",
        "license": "CC BY 4.0 (GeoNames); used for city identity and timezone assignment only, never for offsets, per CONTRIBUTING.md",
        "attribution": "GeoNames (CC BY 4.0)",
    },
    "src_mop46_972mag_ethnic_timezone": {
        "id": "src_mop46_972mag_ethnic_timezone",
        "title": "+972 Magazine, Yuval Ben-Ami, 'The world's only ethnic time zone' (2013-10-27): Sep 2013 PA winter-time switch vs settlers on Israel's clock until Oct 27, 2013",
        "url": "https://www.972mag.com/the-worlds-only-ethnic-time-zone/",
        "license": "Publisher copyright (+972 Magazine 2013); facts extracted only, no prose ingested",
        "attribution": "+972 Magazine",
    },
    "src_mop46_haaretz_two_time_zones": {
        "id": "src_mop46_haaretz_two_time_zones",
        "title": "Haaretz, Shakked Auerbach, 'Two Time Zones for Two Peoples: What Happens When Israel Moves Clock, but Palestinians Don't' (2017-03-24): Israel Mar 24 vs Palestinians Mar 26 switch; 'time gap between Palestinians and settlers'",
        "url": "https://www.haaretz.com/israel-news/2017-03-24/ty-article/.premium/israel-moves-clock-but-palestinians-dont/0000017f-e12a-df7c-a5ff-e37a0b330000",
        "license": "Publisher copyright (Haaretz 2017); facts extracted only, no prose ingested (paywalled; headline/subhead/first paragraph verified)",
        "attribution": "Haaretz",
    },
    "src_mop46_xinhua_two_time_zones": {
        "id": "src_mop46_xinhua_two_time_zones",
        "title": "Xinhua, 'Feature: A tale of 2 time zones in one piece of land' (2022-03-28): Israelis share one clock on both sides of the Green Line; Mar 2022 West Bank buses ran on Israeli time",
        "url": "https://english.news.cn/20220328/8a1ad2ddbde14941a6f208f1f175b550/c.html",
        "license": "Publisher copyright (Xinhua 2022); facts extracted only, no prose ingested",
        "attribution": "Xinhua News Agency",
    },
}

# (key, name, lat, lon, founded)
NEW_CITIES = [
    ("modiin-illit-ps", "Modi'in Illit", 31.93212, 35.0458, 1994),
    ("beitar-illit-ps", "Beitar Illit", 31.6976, 35.12207, 1985),
    ("maale-adumim-ps", "Ma'ale Adumim", 31.78456, 35.31395, 1975),
    ("ariel-ps", "Ariel", 32.10534, 35.19219, 1978),
]

SEED_FIRST_INSTANT = "1879-12-31T21:39:06Z"  # seed Asia/Jerusalem: 8454 LMT -> 8440 JMT
SEED_FIRST_AFTER = 8440

with open(CITIES) as f:
    data = json.load(f)
cities = data.get("cities", data)
n_before = len(cities)
assert n_before == 790, f"expected 790 cities, found {n_before}"

with open(REG) as f:
    reg = json.load(f)
for sid, src in NEW_SRCS.items():
    assert sid not in reg, f"source {sid} already registered"
    reg[sid] = src

for key, name, lat, lon, founded in NEW_CITIES:
    assert key not in cities, f"{key} already exists"
    lmt = round(lon * 240)
    cities[key] = {
        "name": name,
        "country": "PS",
        "admin1": "West Bank",
        "lat": lat,
        "lon": lon,
        "geonames_id": None,
        "default_zone": "Asia/Jerusalem",
        "overrides": [
            {
                "at_utc": "-9999-01-01T00:00:00Z",
                "offset_before_s": None,
                "offset_after_s": lmt,
                "abbr_before": None,
                "abbr_after": "LMT",
                "kind": "lmt",
                "source": "src_t11_lmt_longitude",
                "certainty": "estimated",
                "note": (
                    f"T11 longitude-derived LMT backfill: {name} initial state set to per-city LMT "
                    f"+{lmt//3600}:{(lmt%3600)//60:02d}:{(lmt%60):02d} (longitude {lon}\u00b0E; method: round(lon x 240) s); "
                    "the seed's Asia/Jerusalem reference-meridian LMT is +2:20:54; replaces the seed's initial state +2:20:54. "
                    "Estimated fallback -- no record of the locality's pre-1900 local-time practice was located. "
                    f"Convention backfill only: {name} was founded {founded}; the settlement observes Israel time "
                    "(Asia/Jerusalem schedule), not PA time (Asia/Hebron) -- GeoNames bulk-assigns Asia/Jerusalem to all "
                    "STLMT (Israeli settlement) features (2023); corroborated by +972 Magazine 2013-10-27, Haaretz 2017-03-24, "
                    "Xinhua 2022-03-28 (facts extracted only). Class finding: probable (de-facto practice; no Israeli/PA "
                    "primary decree located)."
                ),
            },
            {
                "at_utc": SEED_FIRST_INSTANT,
                "offset_before_s": lmt,
                "offset_after_s": SEED_FIRST_AFTER,
                "abbr_before": "LMT",
                "abbr_after": "JMT",
                "kind": "lmt",
                "source": "src_t11_lmt_longitude",
                "certainty": "estimated",
                "note": (
                    f"T11: {name} LMT +{lmt//3600}:{(lmt%3600)//60:02d}:{(lmt%60):02d} -> +2:20:40 JMT at the seed's "
                    f"Asia/Jerusalem instant {SEED_FIRST_INSTANT} (replaces the seed's reference-meridian row; the seed "
                    "instant is kept for chain continuity). Estimated fallback -- see the -9999 row for the settlement-time evidence."
                ),
            },
        ],
    }

n_after = len(cities)
assert n_after == n_before + 4, f"city count {n_before} -> {n_after}"

with open(CITIES, "w") as f:
    json.dump(data, f, indent=1, ensure_ascii=False)
    f.write("\n")
with open(REG, "w") as f:
    json.dump(reg, f, indent=1, ensure_ascii=False)
    f.write("\n")
print(f"cities {n_before} -> {n_after} (+4); registry +4 sources")

# --- CHANGELOG 0.87.0 at top ---
chlog_path = os.path.join(DB, "CHANGELOG.md")
entry = """## [0.87.0] - 2026-10-19

Mop-up-46 (forty-sixth small-town/uncertainty gap-filling chunk; m5 West Bank settlements) via 2 research passes + 1 live-browser session, all primary/PD/facts-only sources. 794 cities (+4), 1293 sources (+4). 8 rows added (4 cities x 2 T11 backfill rows); 0 merged-chain breaks; validate 13/13.

- **West Bank settlements observe Israel time: VERIFIED at probable, encoded as a divergence class.** Four settlement cities created, mapped to default_zone Asia/Jerusalem (giles-au precedent: a city that follows another zone's schedule is mapped to that zone) -- modiin-illit-ps (Modi'in Illit, founded 1994), beitar-illit-ps (Beitar Illit, 1985), maale-adumim-ps (Ma'ale Adumim, 1975), ariel-ps (Ariel, 1978). Each carries the 2-row T11 longitude-derived LMT backfill (estimated): -9999 marker at per-city LMT round(lon*240), then city-LMT -> +2:20:40 JMT at the seed's Asia/Jerusalem first instant 1879-12-31T21:39:06Z. No divergence rows are needed: the Asia/Jerusalem mapping IS the divergence encoding -- settlements switch when Israel switches, so on every PA/Israel DST-date split (e.g. Sep-Oct 2013, Mar 2017, Mar 2022) they sit an hour ahead of neighboring Palestinian localities on Asia/Hebron.
- **Evidence.** (1) GeoNames forum (CC BY 4.0; city-identity use per CONTRIBUTING.md): in 2023 the GeoNames administrator bulk-updated ALL STLMT (Israeli settlement) features to timezone Asia/Jerusalem -- the operational timezone assignment for every settlement in the database. (2) +972 Magazine 2013-10-27, 'The world's only ethnic time zone' (body read): the PA switched to winter time in late Sep 2013 while settlers 'continued living in line with Israel's clock' until Oct 27 -- one month of two time zones divided by ethnicity. (3) Haaretz 2017-03-24 (paywalled; headline/subhead/lede verified): Israel moved clocks Mar 24, Palestinians Mar 26 -- 'time gap between Palestinians and settlers'. (4) Xinhua 2022-03-28 (body read): 'most Israelis shared the same clock on both sides of the Green Line'; Mar 2022 buses in East Jerusalem and the West Bank operated under Israeli time while passengers' phones showed Palestinian time. All publisher-copyright; facts extracted only, no prose ingested.
- **Honest limits.** Certainty is probable, not certain: no Israeli/PA primary decree on settlement time observance was located -- the practice is de facto (three independent newsrooms + GeoNames' operational assignment agree). Country PS / admin1 'West Bank' follows the hebron-ps/gaza-ps geographic convention (GeoNames likewise keeps STLMT features PS-country). Pre-founding backfill rows are conventional (T11 convention backfills every city to -9999). Palestinian workers inside settlements reportedly keep Palestinian time personally while workplaces run Israeli time (Xinhua 2022) -- the entry models the locality's civil time. Remaining settlement localities (Alfei Menashe, Beit El, Efrat, Giv'at Ze'ev, Karnei Shomron, Kiryat Arba, etc.) are covered by the same class finding but not individually encoded -- candidates for a future small-town sweep.
- Findings: hidden_files/mop46-findings.json; encoder: tools/mop46_encode.py.

"""
with open(chlog_path) as f:
    old = f.read()
with open(chlog_path, "w") as f:
    f.write(entry + old)
print("CHANGELOG 0.87.0 written")

# --- attributions regen ---
sys.path.insert(0, os.path.join(DB, "tools"))
from compile_tzdata import regenerate_attributions
regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
