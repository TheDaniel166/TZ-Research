#!/usr/bin/env python3
"""Mop-up-134 encoder: VERIFICATION ONLY. No data writes.

The BVPH live-browser leg (browser-task:af922324-945f-55fb-9b80-d3702325c10c)
was dispatched but its result message had not arrived in this run at commit
time, so no bulletin text was received and no rows may be encoded. This
script only verifies that cities.json / registry.json are unchanged and
that the validator passes.
"""
import json
import subprocess
import sys

BASE = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"

cities = json.load(open(f"{BASE}/data/cities.json"))
registry = json.load(open(f"{BASE}/sources/registry.json"))
n_cities = len(cities) - (1 if "_note" in cities else 0)
n_sources = len(registry)
print(f"cities: {n_cities} (expected 808)")
print(f"sources: {n_sources} (expected 1538)")
assert n_cities == 808, n_cities
assert n_sources == 1538, n_sources

out = subprocess.run(
    ["python3", "tools/validate.py"], cwd=BASE,
    capture_output=True, text=True, check=True)
assert "13/13 checks passed" in out.stdout, out.stdout[-500:]
print("validate: 13/13 checks passed")
print("mop-up-134: 0 rows, 0 deleted, merged timeline unchanged")
sys.exit(0)
