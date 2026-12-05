#!/usr/bin/env python3
"""Mop-up-145: note-only update to the tetouan-ma 1956 estimated row.

Closes the mop-up-136 open item (Rabat BO nos. 2280-2282 full-text search)
as a negative, adds the no. 2285 (10 Aug 1956) gap-fill negative, and records
the failed BVPH final-BOZP leg. No instant, offset, or certainty changes.
"""
import json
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
n_tet_before = len(tet["overrides"])
row = [o for o in tet["overrides"] if o["at_utc"].startswith("1956-07-01")][0]
assert row["certainty"] == "estimated" and row["offset_before_s"] == 3600

ADDENDUM = (
    " Mop-up-145 (1 Nov 2026): Rabat BO nos. 2280 (6 July), 2281 (13 July), "
    "2282 (20 July) and 2285 (10 Aug) 1956 full-text searched firsthand via "
    "gazettes.africa OCR (heure / heure légale / Tétouan): 2280 hits only exam "
    "durations, 2281 zero heure hits, 2282/2285 port-tariff hours only — no "
    "time disposition, no Tétouan mention, no northern-zone extension. The "
    "2280-2282 open item from mop-up-136 is now CLOSED as a negative, and "
    "2285 is likewise negative, so the Rabat-BO route through no. 2286 is "
    "exhausted. The final 1956 BOZP issues remain the decisive unsearched "
    "source: the BVPH live-browser leg this run failed on a BVPH backend "
    "error (01:19 UTC 1 Nov 2026), so the 1956 day/hour stays unpinned and "
    "this estimated row stands."
)
assert "Mop-up-145" not in row["note"]
row["note"] = row["note"] + ADDENDUM

NEW_SOURCES = [
    ("src_ma_bo_1956_2280", "Bulletin Officiel du Protectorat francais au Maroc, n° 2280, 6 juillet 1956",
     "https://archive.gazettes.africa/archive/ma/1956/ma-bulletin-officiel-dated-1956-07-06-no-2280.pdf",
     "Mop-up-145: full-text searched firsthand (heure / Tétouan) — negative: 'heure' hits are exam durations only; no time disposition, no northern-zone extension."),
    ("src_ma_bo_1956_2281", "Bulletin Officiel du Protectorat francais au Maroc, n° 2281, 13 juillet 1956",
     "https://archive.gazettes.africa/archive/ma/1956/ma-bulletin-officiel-dated-1956-07-13-no-2281.pdf",
     "Mop-up-145: full-text searched firsthand — negative: zero 'heure' hits; the single 'Tétouan' hit is a road route (Meknès-Tétouan, route principale n° 28)."),
    ("src_ma_bo_1956_2282", "Bulletin Officiel du Protectorat francais au Maroc, n° 2282, 20 juillet 1956",
     "https://archive.gazettes.africa/archive/ma/1956/ma-bulletin-officiel-dated-1956-07-20-no-2282.pdf",
     "Mop-up-145: full-text searched firsthand — negative: 146 'heure' hits, all port tariffs; no 'heure légale', no 'Tétouan'."),
    ("src_ma_bo_1956_2285", "Bulletin Officiel du Protectorat francais au Maroc, n° 2285, 10 aout 1956",
     "https://archive.gazettes.africa/archive/ma/1956/ma-bulletin-officiel-dated-1956-08-10-no-2285.pdf",
     "Mop-up-145: full-text searched firsthand (gap-fill; mop-up-136 had covered 2283/2284/2286) — negative: zero hits for 'heure légale' and 'Tétouan'."),
]
for sid, title, url, note in NEW_SOURCES:
    assert sid not in reg, sid
    reg[sid] = {
        "id": sid,
        "title": title,
        "url": url,
        "license": "Public domain — official government gazette (French Protectorate of Morocco).",
        "attribution": "Bulletin Officiel du Protectorat francais au Maroc (Rabat); digitized by archive.gazettes.africa",
        "note": note,
    }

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
print("merged chain OK over %d merged rows" % len(seq))

with open(cities_path, "w", encoding="utf-8") as f:
    json.dump(cities, f, indent=2, ensure_ascii=False)
    f.write("\n")
with open(reg_path, "w", encoding="utf-8") as f:
    json.dump(reg, f, indent=2, ensure_ascii=False)
    f.write("\n")
sys.path.insert(0, f"{BASE}/tools")
from compile_tzdata import regenerate_attributions
regenerate_attributions(BASE)

cities2 = json.load(open(cities_path))
n_after = len(cities2) - (1 if "_note" in cities2 else 0)
assert n_after == n_before, (n_before, n_after)
assert len(cities2["tetouan-ma"]["overrides"]) == n_tet_before
assert len(json.load(open(reg_path))) == n_reg_before + 4
print("cities: %d -> %d; tetouan overrides: %d; sources: %d -> %d"
      % (n_before, n_after, n_tet_before, n_reg_before, n_reg_before + 4))
print("mop-up-145: encode OK")
