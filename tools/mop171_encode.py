"""Mop-up-171 encoder: NEGATIVE leg, intentionally a no-op.

The SGG late-June 1969 route is now closed at translation-edition +
sommaire level: Bulletin Officiel Nos. 2955 (cover 18 June 1969) and
2956 (cover 25 June 1969) were read and contain no Ifni legal-time
item, and the SGG sommaire search for June-July 1969 is clean for
'Ifni' and 'heure légale'. No city entry, no rows, no new sources.
This script asserts that state and performs no data writes, so
re-running it is safe.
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
print(f"mop-up-171: no-op confirmed ({n_cities} cities, {n_sources} sources, 0 new rows)")
