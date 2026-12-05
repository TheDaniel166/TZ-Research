#!/usr/bin/env python3
"""Mop-up-91 merge: registry-note addendum only. NO city-row changes.

All three mop91 passes returned NO-CHANGE verdicts on every instant:
- 1985 fall (seed 1985-09-28T22:00Z vs 1982-rule 1985-09-30T21:00Z) stays
  disputed, neither instant encodable (pass A).
- 1986-1990 seed rows are Shanks-derived per tzdata's own header, no Iraqi
  decision located; no rows proposed (pass A).
- 1991-2007 seed rows unchanged; pass B's blanket 'regrade all disputed'
  is NOT applied as 34 city overrides (most years have no contradicting
  source, only missing primaries; the assessment is recorded in the
  CHANGELOG and the mop-up bank instead). Pass B explicitly forbids
  converting the 2008 abolition annotation into a row.
- 1982-1984 rule instants already correctly encoded; 1984 spring seed
  instant already correct; optional confirmation row declined (pass C).
- 1982 decision number/gazette still unlocated (pass C).

The single data-touch here is a note addendum on the already-cited
src_iq_althawra_1982_dst registry entry, recording pass C's direct OCR
re-reading of Al-Thawra no. 4361. ATTRIBUTIONS.md is regenerated from
the registry (it embeds notes).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB_DIR = os.path.dirname(HERE)
sys.path.insert(0, HERE)

CITIES = os.path.join(DB_DIR, "data", "cities.json")
REGISTRY = os.path.join(DB_DIR, "sources", "registry.json")

with open(CITIES, encoding="utf-8") as f:
    cities = json.load(f)
n_before = len(cities)
bg_before = len(cities["baghdad-iq"]["overrides"])
assert n_before == 809, n_before
assert bg_before == 11, bg_before

with open(REGISTRY, encoding="utf-8") as f:
    reg = json.load(f)
entry = reg["src_iq_althawra_1982_dst"]
addendum = (" [Mop-up-91, pass C: operative clauses re-read directly from the "
            "archive.org OCR of no. 4361 (26/4/1982) -- confirms Council of "
            "Ministers (not RCC), 43rd session, 29/3/1982, Republic-wide "
            "scope, the annual rule (1 Apr to end of Sep), the spring/fall "
            "hour clauses, the 1982 transitional clause, and that no "
            "decision number is printed. The archive.org item holds Jan-Apr "
            "1982 only (nos. 4276-4365); Sep/Oct 1982 issues and the "
            "al-Waqa'i' al-Iraqiyya text remain unlocated.]")
assert "Mop-up-91" not in entry["note"]
entry["note"] = entry["note"] + addendum
with open(REGISTRY, "w", encoding="utf-8") as f:
    json.dump(reg, f, indent=2, ensure_ascii=False)
    f.write("\n")

# Regenerate ATTRIBUTIONS.md from the registry.
from compile_tzdata import regenerate_attributions
regenerate_attributions(DB_DIR)

with open(CITIES, encoding="utf-8") as f:
    cities_after = json.load(f)
assert len(cities_after) == n_before, "city count changed!"
assert len(cities_after["baghdad-iq"]["overrides"]) == bg_before
print("cities unchanged: %d keys, baghdad overrides %d" % (n_before, bg_before))
print("registry note addendum applied to src_iq_althawra_1982_dst")
print("ATTRIBUTIONS.md regenerated")
print("OK")
