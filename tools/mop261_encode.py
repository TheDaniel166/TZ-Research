#!/usr/bin/env python3
"""Mop-up-261 encoder (2026-11-15).

0 new override rows (all three m14 Siberia/Far East follow-ups negative on
primaries; proposed rows are all 'keep'). 2 new registry sources.
No city edits. Read-modify-write; counts verified before/after.
"""
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db/tools")
import compile_tzdata  # noqa: E402

DB = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"
cities_path = DB + "/data/cities.json"
reg_path = DB + "/sources/registry.json"

with open(cities_path, encoding="utf-8") as f:
    cities = json.load(f)
with open(reg_path, encoding="utf-8") as f:
    reg = json.load(f)

n_cities_before = len(cities)
n_reg_before = len(reg)

# --- 1. New registry sources -------------------------------------------
new_sources = {
    "src_air_almanac_1957_sd": {
        "id": "src_air_almanac_1957_sd",
        "title": "The Air Almanac for the Year 1957, September-December (HathiTrust uiug.30112106762070)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106762070",
        "license": "Public domain (US government work; US Naval Observatory / US GPO)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-261 parent live-browser leg (2026-11-15 13:15-13:24 UTC, browser-task:4c12d9e2-976a-5978-82d3-bdd01244ce63): STANDARD TIMES table, pp. A18-A21, scans 266-269 of 312, 'STANDARD TIMES (Corrected to August 1956)'. Dahomey in List I at +1, p. A18: 'Dahomey (French West Africa) ... 01' -- later corroboration that +1 was in force by Aug 1956; Dahomey bracket (1955-07, 1955-12] unchanged (Aug 1956 is after the bracket end). French Sudan and Niger appear ONLY inside the List II 'French West Africa' GMT group footnote (p. A20, footnote 1 verbatim: 'Comprises: French Guinea, Ivory Coast, Mauritania, Niger, Senegal, French Sudan and Upper Volta; for Dahomey see List I.') -- coarse federation-level grouping; cannot witness individual colony offsets, no narrowing per the Circular 496 caution. Other List II footnotes on p. A20 ('* Summer time may be kept in these countries.' / '‡ G.M.T. is in general use throughout the year, but the legal standard time differs from G.M.T.') do not apply to French West Africa. Nigeria List I '... 01' (p. A19) is a different place. Record 000499262 found via the HathiTrust catalogue (the Bibliographic API recordnumber form 404s for this record, as mop-234 documented for others); htid uiug.30112106762070, UIUC copy, Public Domain, Google-digitized. Read at page-image grade (enlarged crops verified the Dahomey line and the List II/footnote block; viewer OCR used only as cross-check).",
    },
    "src_mop261_tzlist_altai_2012": {
        "id": "src_mop261_tzlist_altai_2012",
        "title": "IANA tz mailing list -- Olson, 'Revised proposed changes: past Altai/Tomsk time zone shifts' (5 May 2012)",
        "url": "https://lists.iana.org/hyperkitty/list/tz@iana.org/thread/JVIPPPNRFWPW25LDNRZLZHXVEFPRSRMF/?sort=date",
        "license": "Public domain (IANA tz mailing list; file header states public domain)",
        "attribution": "IANA Time Zone Database mailing list",
        "note": "Mop-up-261 Pass A (2026-11-15): attests the EXISTENCE, number, date and title of Altai Krai Legislative Assembly Resolution No.35 of 3 March 1995 ('On Transferring Altai Krai to the Fifth Time Zone') -- mentioned in State Assembly-El Kurultai of the Altai Republic Resolution No.8-11 of 6 April 1995 (Dmitry V. Levin contribution, 3 May 2012). The resolution TEXT itself is still not located (general web search exhausted; live-browser Garant/cntd legs and the print 'Sbornik zakonodatelstva Altaiskogo kraya' 1995 remain). The thread also carries the 04:00-local claim, which tzdata tags '# wikipedia.ru'; current ru.wikipedia gives date only and timeanddate (lead only) gives midnight, matching the seed instant 1995-05-27T16:00:00Z -- the seed instant is KEPT, 04:00 is NOT adopted. This source attests existence only, not the hour.",
    },
}
for k, v in new_sources.items():
    assert k not in reg, f"registry id already exists: {k}"
    reg[k] = v

# --- 2. Write back, verify counts ---------------------------------------
with open(reg_path, "w", encoding="utf-8") as f:
    json.dump(reg, f, indent=1, ensure_ascii=False)
    f.write("\n")

with open(cities_path, encoding="utf-8") as f:
    cities2 = json.load(f)
with open(reg_path, encoding="utf-8") as f:
    reg2 = json.load(f)
assert len(cities2) == n_cities_before, f"city count changed {n_cities_before} -> {len(cities2)}"
assert len(reg2) == n_reg_before + 2, f"registry count {n_reg_before} -> {len(reg2)}"
print(f"OK: cities {n_cities_before} (unchanged, not rewritten), registry {n_reg_before} -> {len(reg2)} (+2)")

# --- 3. Regenerate ATTRIBUTIONS.md --------------------------------------
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
