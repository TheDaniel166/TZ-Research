"""Mop-up-175 encoder: BLOCKED leg, intentionally a no-op.

The BVPH 1925-completion retry for the Tetuan 1918-1925 question could
not run: BVPH (prensahistorica.mcu.es) returned HTTP 429 site-wide on
2026-11-04, 2:18-2:22 PM EST -- first on the homepage load at about
2:19 PM EST, then, after a 60-second pause with no further requests,
on the single homepage retry at about 2:21 PM EST. No 1925 issue list,
no 25 April 1925 no. 8 pp. 41/53, no May/Sep/Oct 1925 issue, and no
1926 dahir text was seen, and nothing from this run may be cited as
checked. This is the third BVPH 429 for this bank item on the same
day; the short-window retry strategy has now failed twice, so the
next retry should wait a longer interval. No city entry, no rows, no
new sources. This script asserts that state and performs no data
writes, so re-running it is safe.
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
print(f"mop-up-175: no-op confirmed ({n_cities} cities, {n_sources} sources, 0 new rows)")
