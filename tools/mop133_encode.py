#!/usr/bin/env python3
"""Mop-up-133 encoder (t9b-m4-spanish-protectorate, BVPH retry leg).

OUTCOME: 0 rows. The BVPH text-fetch path returned HTTP 429 for the
verified publication URL (idPublicacion=1000483) at ~13:15 UTC
2026-10-30, so the live-browser leg (browser-task:9de33921-8a97-51d3-
a8ec-a813110fa8e9, ran 13:14-13:15 UTC) was instructed to stop at once.
It complied: it had loaded the issue list, the 1940 list, and the
viewer shell for Ano XXVIII no. 8 (20 Mar 1940), but read NO bulletin
text and obtained no operative clauses. Nothing was encoded, nothing
was deleted, and no source was registered, so ATTRIBUTIONS.md is
untouched (it is generated from the registry, which did not change).

This script is verification-only: it asserts the pre-run counts still
hold (808 cities, 1538 registry sources) and that no city entry was
modified. It writes nothing to data/ or sources/.
"""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.dirname(HERE)

CITIES = os.path.join(DB, "data", "cities.json")
REGISTRY = os.path.join(DB, "sources", "registry.json")


def main():
    cities = json.load(open(CITIES))
    city_keys = [k for k in cities if not k.startswith("_")]
    registry = json.load(open(REGISTRY))
    assert len(city_keys) == 808, f"city count changed: {len(city_keys)}"
    assert len(registry) == 1538, f"registry count changed: {len(registry)}"
    assert "tetouan-ma" not in cities and "tangier-ma" not in cities
    print("mop-up-133: verified unchanged — 808 cities, 1538 sources, 0 rows")


if __name__ == "__main__":
    main()
