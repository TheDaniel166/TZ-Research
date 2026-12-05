"""Mop-up-170 encoder: BLOCKED leg, intentionally a no-op.

The SGG late-June 1969 retry was blocked (sgg.gov.ma timed out on every
attempt; gazettes.africa mirror unchanged with no issue between No. 2954
and No. 2957). No city entry, no rows, no new sources. This script asserts
that state and performs no data writes, so re-running it is safe.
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
print(f"mop-up-170: no-op confirmed ({n_cities} cities, {n_sources} sources, 0 new rows)")
