"""Mop-up-172 encoder: NEGATIVE leg, intentionally a no-op.

The SGG Arabic general-edition late-June 1969 route is now closed at
sommaire/index level: Bulletin Officiel Nos. 2955 (cover 18 June 1969),
2956 (cover 25 June 1969) and 2957 (cover 2 July 1969, first issue after
the 30 June 1969 handover) were read (sommaire in full) and contain no
Ifni legal-time item, and the SGG Arabic sommaire search for June-July
1969 is clean for Ifni and legal-time terms. No city entry, no rows,
no new sources. This script asserts that state and performs no data
writes, so re-running it is safe.
"""

import json
import os

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

cities = json.load(open(os.path.join(DB, "data", "cities.json")))
n_cities = len(cities) - (1 if "_note" in cities else 0)
assert n_cities == 809, f"unexpected city count: {n_cities}"
assert "sidi-ifni-ma" not in cities, "Sidi Ifni must not be added on an unverified seed"
registry = json.load(open(os.path.join(DB, "sources", "registry.json")))
n_sources = len(registry) if isinstance(registry, list) else len(registry.keys())
assert n_sources == 1592, f"unexpected source count: {n_sources}"
print(f"mop-up-172: no-op confirmed ({n_cities} cities, {n_sources} sources, 0 new rows)")
