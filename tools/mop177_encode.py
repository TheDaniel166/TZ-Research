"""Mop-up-177 encoder: BLOCKED leg, intentionally a no-op.

The BVPH 1925-completion retry for the Tetuan 1918-1925 question could
not run: BVPH (prensahistorica.mcu.es) returned HTTP 429 site-wide on
2026-11-04, 8:13-8:15 PM EST -- first on the publication-1000483 load
at about 8:13 PM EST, then, after a 60-second pause with no further
requests, on the single retry at about 8:15 PM EST. No 1925 issue list,
no 25 April 1925 no. 8 pp. 41/53, no May/Sep/Oct 1925 issue, and no
1926 dahir text was seen, and nothing from this run may be cited as
checked. This is the fourth BVPH 429 for this bank item on the same
day, and the first after a longer (~6h) interval than the ~3h gaps that
failed at 11:13 AM and 2:19 PM EST, so the limit is not a short-window
burst cap; the next retry should wait until a different day or use a
different holding. No city entry, no rows, no new sources. This script
asserts that state and performs no data writes, so re-running it is
safe.
"""

import json
import os

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

cities = json.load(open(os.path.join(DB, "data", "cities.json")))
n_cities = len(cities) - (1 if "_note" in cities else 0)
assert n_cities == 809, f"unexpected city count: {n_cities}"
assert "tetouan-ma" in cities, "tetouan-ma entry must still exist"
registry = json.load(open(os.path.join(DB, "sources", "registry.json")))
n_sources = len(registry) if isinstance(registry, list) else len(registry.keys())
assert n_sources == 1595, f"unexpected source count: {n_sources}"
print(f"mop-up-177: no-op confirmed ({n_cities} cities, {n_sources} sources, 0 new rows)")
