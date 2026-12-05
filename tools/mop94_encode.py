"""Mop-up-94 encoder (2026-10-25): Alsace 1918 liberation hour, Strasbourg
sub-item (bank item m29-alsace-1918-hour, flagged by mop-up-49).

RESULT: VERIFICATION COMPLETE, 0 new rows, 0 new sources.
The live-browser session (2026-10-25 16:13-16:27 UTC, harness-measured)
read the Gallica page image of Strassburger neueste Nachrichten Nr. 272
(21 Nov 1918), Erstes Blatt, at high zoom (item ark bpt6k9431850k, f1).
The setback clause REALLY prints a setback to 11:05 -- 'auf 11 Uhr' ends
one line, '5 Minuten zurueckgestellt.' begins the next, same clause --
so the mop-49 '55 min, as OCR-read' flag is resolved: it is genuine
print, not an OCR artifact and not the following sentence.

NOT encoded as a sub-hour model, deliberately: a 3600->300 (3300s)
encoding would imply Strasbourg's legal offset became +0:05, which
contradicts French legal time (GMT+0, loi du 9 mars 1911) and would break
the seed chain, and no source explains the 5 minutes. Hypotheses
(municipal clocks 5 min off MEZ; local-application quirk) are recorded
as hypotheses only. The strasbourg-fr row stays 3600->0 at
1918-11-21T11:00:00Z; certainty stays probable because the printed
setback and the legal-time model still differ by 5 minutes, even though
the noon instant itself is now page-image-verified.

CHANGES: strasbourg-fr 1918-11-21 row note gains a mop-up-94 verification
addendum; src_mop49_snn_1918_11_21 registry note gains the item ark and
the verification outcome. ATTRIBUTIONS.md regenerated. No city added or
removed; no offsets changed; merged timeline unchanged.

Findings: hidden_files/mop94-findings.json.
"""

import json, os, sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, 'data/cities.json')
reg_p = os.path.join(DB, 'sources/registry.json')

cities = json.load(open(cities_p))
reg = json.load(open(reg_p))
assert len(cities) == 809, len(cities)
assert len(reg) == 1478, len(reg)

entry = cities['strasbourg-fr']
assert len(entry['overrides']) == 20, len(entry['overrides'])
row = [r for r in entry['overrides'] if r['at_utc'] == '1918-11-21T11:00:00Z']
assert len(row) == 1
row = row[0]
assert row['offset_before_s'] == 3600 and row['offset_after_s'] == 0
assert row['source'] == 'src_mop49_snn_1918_11_21'
assert 'higher-zoom page-image re-verification needed' in row['note']

row['note'] += (
    " 2026-10-25 (mop-up-94) HIGH-ZOOM PAGE-IMAGE VERIFICATION: the "
    "Gallica item (ark bpt6k9431850k, f1, Erstes Blatt, 21 Nov 1918) was "
    "read at high zoom in a live-browser session 16:13-16:27 UTC: the "
    "setback clause REALLY prints 'auf 11 Uhr 5 Minuten "
    "zurueckgestellt' -- 'auf 11 Uhr' ends one line, '5 Minuten "
    "zurueckgestellt.' begins the next, same clause; it is NOT an OCR "
    "artifact and NOT the following sentence (municipal offices, works "
    "and schools). The printed instruction is therefore a 55-minute "
    "setback, noon -> 11:05. The 5-minute residual against a CET->GMT "
    "full-hour change is UNEXPLAINED: municipal clocks running 5 "
    "minutes off MEZ, or a local-application quirk, are hypotheses "
    "only, not evidence. Deliberately NOT encoded as a 3300s/sub-hour "
    "model: a +0:05 after-offset would contradict French legal time "
    "(GMT+0, loi du 9 mars 1911) and break the seed chain, with no "
    "evidence the 11:05 reading persisted as the city's legal offset. "
    "Row kept 3600->0 at 11:00Z; certainty stays probable (the noon "
    "instant is now page-image-verified, but the printed setback and "
    "the legal-time model still differ by 5 minutes). OPEN: any "
    "Strasbourg municipal-clock regulation or contemporary report "
    "explaining the 5 minutes. See hidden_files/mop94-findings.json."
)

reg_entry = reg['src_mop49_snn_1918_11_21']
assert 'higher-zoom page-image re-verification' in reg_entry['note']
reg_entry['note'] += (
    " 2026-10-25 (mop-up-94) HIGH-ZOOM VERIFICATION COMPLETE: Gallica "
    "item ark bpt6k9431850k, f1 (Erstes Blatt, 21 Nov 1918), read at "
    "high zoom in a live-browser session 16:13-16:27 UTC -- the clause "
    "really prints 'auf 11 Uhr 5 Minuten zurueckgestellt' (line break "
    "after '11 Uhr'); not an OCR artifact. The 55-minute setback is "
    "now page-verified but unexplained; no sub-hour model encoded "
    "(see strasbourg-fr 1918-11-21 row note)."
)

def dump(path, obj):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.write('\n')

dump(cities_p, cities)
dump(reg_p, reg)

sys.path.insert(0, os.path.join(DB, 'tools'))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print('ATTRIBUTIONS.md regenerated')

after = json.load(open(cities_p))
after_reg = json.load(open(reg_p))
assert len(after) == 809, len(after)
assert len(after_reg) == 1478, len(after_reg)
assert len(after['strasbourg-fr']['overrides']) == 20
ats = [r['at_utc'] for r in after['strasbourg-fr']['overrides']]
assert ats == sorted(ats), 'strasbourg overrides not strictly increasing'
print('mop94 encode OK: cities 809 -> 809; registry 1478 -> 1478; '
      'strasbourg overrides 20 (note updated); offsets unchanged')
