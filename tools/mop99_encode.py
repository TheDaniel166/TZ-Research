"""Mop-up-99 encoder (2026-10-26): Timbuktu zone-mapping adjudication
(bank item mop98-timbuktu-zone-mapping).

RESULT: mapping RETAINED (timbuktu-ml stays on Africa/Bamako); 1 DISPUTED
annotation row restating the seed's Africa/Bamako 1934-02-26 GMT->-01 values
exactly (merged timeline UNCHANGED, NOT a correction), mirroring bamako-ml's
mop-up-98 row. No rows deleted, no values changed, no new sources, no new
cities. No remap: both candidate zones are Shanks-derived with no cited
instrument (backzone labels them 'Mali (southern)' Bamako vs 'Mali
(northern)' Timbuktu, no comment on either); a within-colony north/south
split needs positive evidence, none located. The dispute is colony-wide:
the 1959 American Nautical Almanac (corrected Dec 1956) lists French Sudan
(the single colony containing both Bamako and Timbuktu) at GMT -- via Elz,
tz list 2021-09-29, read firsthand; the Almanac page itself was NOT read
directly this run. Gould 1935 Table 4 re-read firsthand (NIST PDF): French
Guinea -1, Mauritania -1, Dahomey 0, Niger Territory +1 re-confirmed; NO
French Sudan row located in the OCR text layer (garbled columns, so this
is 'not located in OCR', not 'Gould omits French Sudan'). 1960 close: no
separate annotation row, per the mop-up-98 Bamako convention (one
annotation per disputed interval, on the opening row; the close inherits
the dispute). See hidden_files/mop99-findings.json and mop99-summary.json.
"""

import json
import os

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, "data/cities.json")
zones_p = os.path.join(DB, "data/zones.json")
reg_p = os.path.join(DB, "sources/registry.json")

cities = json.load(open(cities_p))
zones = json.load(open(zones_p))
reg = json.load(open(reg_p))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
assert n_keys_before == 809 and n_cities_before == 808, (n_keys_before, n_cities_before)
assert n_reg_before == 1482, n_reg_before
assert "src_iana_2026e" in reg
assert "src_us_nbs_circ406_gould_1935" in reg

# Seed sanity: the row we annotate must match zones.json Africa/Bamako exactly.
bamako_zone = [t for t in zones["Africa/Bamako"]["transitions"]
                if t["at_utc"] == "1934-02-26T00:00:00Z"]
assert len(bamako_zone) == 1, bamako_zone
assert bamako_zone[0]["offset_before_s"] == 0
assert bamako_zone[0]["offset_after_s"] == -3600
assert bamako_zone[0]["abbr_before"] == "GMT"
assert bamako_zone[0]["abbr_after"] == "-01"
# And bamako-ml must already carry its mop-up-98 annotation (the row mirrored).
assert any(r["at_utc"] == "1934-02-26T00:00:00Z" and r["certainty"] == "disputed"
           for r in cities["bamako-ml"]["overrides"])
# timbuktu-ml must currently have no 1934 row (the gap this chunk closes).
assert not any(r["at_utc"] == "1934-02-26T00:00:00Z"
               for r in cities["timbuktu-ml"]["overrides"])
assert cities["timbuktu-ml"]["default_zone"] == "Africa/Bamako"

NOTE = (
    "Mop-up-99 (mop98-timbuktu-zone-mapping), 2026-10-26: DISPUTED annotation "
    "row restating the seed's Africa/Bamako 1934-02-26T00:00:00Z GMT->-01 "
    "values exactly; merged timeline unchanged, NOT a correction. "
    "timbuktu-ml maps to Africa/Bamako, so it silently inherited this "
    "disputed -1 interval (to 1960-06-20) while bamako-ml already carried "
    "the mop-up-98 disputed annotation; this row closes that asymmetry. "
    "ZONE-MAPPING VERDICT: mapping RETAINED, not remapped to backzone "
    "Africa/Timbuktu. tzdata backzone holds a separate 'Mali (northern)' "
    "Africa/Timbuktu zone (LMT -0:12:04 -> GMT 1912, no further rows) beside "
    "'Mali (southern)' Africa/Bamako, but neither zone carries a comment "
    "or citation, so both models are Shanks-derived by the backzone header "
    "convention (pre-1990 default Shanks & Pottenger, 'contains many errors "
    "and cites no sources'); remapping would assert GMT 1934-60 for "
    "northern Mali on a Shanks row with no instrument, against a single "
    "colony (French Sudan) administered as one unit -- a within-colony "
    "north/south split needs positive evidence, none located. The dispute "
    "is colony-wide, not Bamako-only: the 1959 American Nautical Almanac "
    "(corrected to Dec 1956), List II p.264, lists French Sudan at GMT, "
    "as reported by Robert Elz on the tz list 2021-09-29 (message read "
    "firsthand this run; the Almanac page itself was NOT read directly). "
    "Gould 1935 (NBS Circular 406, Table 4; src_us_nbs_circ406_gould_1935), "
    "re-read firsthand this run, gives French Guinea -1, Mauritania -1, "
    "Dahomey 0, Niger Territory +1, but NO French Sudan row was located in "
    "the PDF's OCR text layer (column-garbled, so 'not located in OCR', "
    "not 'Gould omits French Sudan'); Gould therefore neither confirms "
    "nor refutes a French-Sudan -1 in 1935. Current tzdb main file links "
    "Bamako to Africa/Abidjan (GMT from 1912, no -1 interval). The 1960 "
    "close of the interval is NOT separately annotated, per the mop-up-98 "
    "Bamako convention (one annotation per disputed interval, on the "
    "opening row; the close inherits the dispute). "
    "OPEN: 1912 AOF map (Gallica ark btv1b8445596b) band assignment for "
    "Timbuktu vs Bamako (live-browser visual task, see mop99-summary.json); "
    "Gallica Journal officiel du Soudan Feb-Apr 1934 full-text search for "
    "'heure legale' / 'fuseau' (the 1934 instrument itself); Gould Table 4 "
    "page-image confirmation; direct read of the 1959 Almanac p.264; "
    "Whitman text via UCLA copy / ILL."
)

cities["timbuktu-ml"]["overrides"].append({
    "at_utc": "1934-02-26T00:00:00Z",
    "offset_before_s": 0,
    "offset_after_s": -3600,
    "abbr_before": "GMT",
    "abbr_after": "-01",
    "kind": "decree",
    "source": "src_iana_2026e",
    "certainty": "disputed",
    "note": NOTE,
})

# Keep overrides strictly increasing in at_utc.
def _key(r):
    return r["at_utc"]
cities["timbuktu-ml"]["overrides"].sort(key=_key)
ats = [r["at_utc"] for r in cities["timbuktu-ml"]["overrides"]]
assert ats == sorted(ats), ats

json.dump(cities, open(cities_p, "w"), indent=2, ensure_ascii=False)
json.dump(reg, open(reg_p, "w"), indent=2, ensure_ascii=False)

cities2 = json.load(open(cities_p))
n_keys_after = len(cities2)
n_cities_after = sum(1 for v in cities2.values() if isinstance(v, dict))
assert n_keys_after == n_keys_before, (n_keys_before, n_keys_after)
assert n_cities_after == n_cities_before, (n_cities_before, n_cities_after)
print("mop-up-99: timbuktu-ml overrides %d -> %d; keys %d; cities %d; registry %d"
      % (len(cities["timbuktu-ml"]["overrides"]) - 1,
         len(cities["timbuktu-ml"]["overrides"]),
         n_keys_after, n_cities_after, n_reg_before))
