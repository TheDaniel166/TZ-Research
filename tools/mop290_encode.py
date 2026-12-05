#!/usr/bin/env python3
"""mop-up-290 encoder: 0 rows proposed by any pass (coordinator + parent).
Verifies counts are unchanged from mop-289 and writes a receipt only.
No writes to db/data/cities.json or db/sources/registry.json."""
import json

BASE = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/"
cities = json.load(open(BASE + "db/data/cities.json"))
registry = json.load(open(BASE + "db/sources/registry.json"))

n_cities = len([k for k in cities if k != "_note"])
n_sources = len(registry)
assert n_cities == 832, n_cities
assert n_sources == 2198, n_sources

receipt = {
    "mop": "mop-up-290",
    "rows_added": 0,
    "cities": n_cities,
    "sources": n_sources,
    "sources_registered": [],
    "registry_notes_amended": [],
    "data_files_touched": [],
}
json.dump(receipt, open(BASE + "hidden_files/mop290-encode-receipt.json", "w"), indent=1)
print("mop-290 encode: 0 rows; cities =", n_cities, "; sources =", n_sources)
