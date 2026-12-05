"""Mop-up-174 encoder: BLOCKED leg, intentionally a no-op.

The BVPH 1925-completion leg for the Tetuan 1918-1925 question could not
run: BVPH (prensahistorica.mcu.es) returned HTTP 429 site-wide on
2026-11-04, 11:13-11:15 AM EST -- first on the publication-1000483 query,
then, after a 60-second pause with no further requests, on the BVPH
homepage as well. No 1925 issue list, no 25 April 1925 no. 8 pp. 41/53,
no May/Sep/Oct 1925 issue, and no 1926 dahir text was seen, and nothing
from this run may be cited as checked. No city entry, no rows, no new
sources. This script asserts that state and performs no data writes, so
re-running it is safe.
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
print(f"mop-up-174: no-op confirmed ({n_cities} cities, {n_sources} sources, 0 new rows)")
