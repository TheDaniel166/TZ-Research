#!/usr/bin/env python3
"""Mop-up-167: t9b-m4 Spanish protectorate, Ifni tracks (BOE 1940 scope + JABLE AOE).

Live browser 2026-11-03 19:16-19:23 UTC. Two legs, both NEGATIVE /
UNRESOLVED for the Ifni regime question -- deliberately NO city entry
created and NO rows written (Tangier precedent, mop-up-161: adding
Sidi Ifni on the Africa/Casablanca seed would silently assert a
Spanish-era match the evidence does not establish).

LEG 1 (BOE Orden 7 Mar 1940, BOE 8 Mar 1940 pp. 1675-1676, both pages
read): Art. 1 advances "la hora legal" 60 minutes Sat 16 Mar 1940 at
23:00; preamble speaks of "horario nacional". The order contains NO
territorial scope clause at all: it neither extends to overseas
provinces/territories, nor limits itself to Peninsula + Balearics,
nor mentions the Canary Islands, Ifni, or Spanish West Africa. It
therefore cannot decide whether Ifni's "hora legal" was mainland,
Canary, or Moroccan time. No paywall/sign-in/bot block on BOE.

LEG 2 (JABLE AOE, Sidi Ifni weekly): AOE-only quoted-phrase searches
("cambio de hora", "adelanto de la hora", "hora oficial") for 1949,
1955, 1967 individually and across all years, plus "cambio de hora"
Jun-Jul 1969, plus supplementary single-word "hora" Apr-May 1949 and
"relojes" all years. 1949: NO HITS (50 JABLE issues, so not a missing
year) -- partly replicates mop-up-146-supplement's 1949 windows.
1955: NO HITS (49 issues) -- genuinely new year. 1967: NO HITS but NOT
evidence: JABLE holds ZERO issues for 1967 (and 1966; control search
"Ifni" 1967 also empty). Jun-Jul 1969: NOT CHECKABLE in JABLE --
coverage ends 12/05/1968 (sole 1968 issue), before the 30 Jun 1969
retrocession. Sole "hora oficial" hit in the whole archive,
20/10/1946 p. 4, is a municipal-clock inauguration notice (Radio Sidi
Ifni item), not a clock change, stating no offset. No paywall/sign-in/
bot block on JABLE; the 1967/1969 gaps are coverage gaps, not blocks.

GENUINELY NEW vs prior runs: the JABLE coverage finding itself --
647 copies held of 1,245 published, stated coverage 20/05/1945-
12/05/1968, zero 1966/1967 issues -- which closes the "check 1967 and
1969 in JABLE AOE" route as uncheckable there, and the 1955 negative.
The 1949 negative replicates mop-up-146-supplement and is recorded
as such, not as new evidence.

1 new source (JABLE AOE issues-list/coverage fact); 0 new cities;
0 new rows. Cities 809 (+0), sources 1588 -> 1589.
Read-modify-write only (registry only; cities.json untouched).
"""
import json
import os
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_path = os.path.join(BASE, "data", "cities.json")
reg_path = os.path.join(BASE, "sources", "registry.json")

with open(cities_path, encoding="utf-8") as f:
    cities = json.load(f)
n_before = len(cities) - (1 if "_note" in cities else 0)
assert n_before == 809, n_before
assert "sidi-ifni-ma" not in cities

with open(reg_path, encoding="utf-8") as f:
    reg = json.load(f)
assert len(reg) == 1588, len(reg)
assert "src_es_jable_aoe_coverage" not in reg

reg["src_es_jable_aoe_coverage"] = {
    "id": "src_es_jable_aoe_coverage",
    "title": "JABLE (ULPGC Archivo de Prensa Digital): AOE issues list and coverage",
    "url": "https://jable.ulpgc.es/resultados?a=0000000567&c=3&t=-creation",
    "license": "Archive search interface; reuse terms unverified -- cited for the coverage/search result (negative) only, no content reproduced.",
    "attribution": "JABLE, Biblioteca Universitaria, ULPGC",
    "note": "Mop-up-167 (live browser 2026-11-03 19:16-19:23 UTC): AOE (Sidi Ifni weekly) issues list, newest first: 647 results; newest issue 12/05/1968, then 1965 issues -- a late-1960s gap. Holding page states 1,245 numbers published 15/04/1945-31/12/1968 but only 647 copies held, coverage stated 20/05/1945-12/05/1968. ZERO JABLE issues for 1967 (and 1966; control search 'Ifni' 1967 also empty), so the 1967 spring/autumn clock changes cannot be checked in JABLE AOE at all, and the June-July 1969 retrocession window is likewise uncheckable there (coverage ends before 30 Jun 1969). Quoted-phrase AOE-only searches this run: 'cambio de hora', 'adelanto de la hora', 'hora oficial' for 1949 (no hits, 50 issues held), 1955 (no hits, 49 issues held -- new year vs mop-up-146-supplement), 1967 (no hits, no issues held), all years, and 'cambio de hora' Jun-Jul 1969 (no hits, no issues held); supplementary 'hora' Apr-May 1949 (32 page hits, all unrelated uses) and 'relojes' all years. Sole 'hora oficial' hit in the whole archive, 20/10/1946 p. 4, is a municipal-clock inauguration notice, not a clock change, stating no offset. No paywall, sign-in, or bot block on JABLE; gaps are coverage gaps, not access blocks. FINDING: the Ifni regime question (mainland CET/CEST vs Canary WET/WEST vs Moroccan GMT, 1934-1969) remains unresolved; the JABLE AOE route is now closed for 1967/1969 and negative for 1949/1955 within JABLE OCR. Next routes must lie outside JABLE AOE (other Ifni/Canary/Moroccan official or press sources for 1966-1969)."
}

with open(reg_path, "w", encoding="utf-8") as f:
    json.dump(reg, f, indent=2, ensure_ascii=False)
    f.write("\n")

with open(cities_path, encoding="utf-8") as f:
    cities2 = json.load(f)
n_after = len(cities2) - (1 if "_note" in cities2 else 0)
assert n_after == n_before, (n_before, n_after)
with open(reg_path, encoding="utf-8") as f:
    reg2 = json.load(f)
assert len(reg2) == 1589, len(reg2)
print(f"cities {n_before} -> {n_after}; registry 1588 -> {len(reg2)}; 0 new rows; sidi-ifni-ma deliberately NOT created")

# Regenerate ATTRIBUTIONS.md (attributions only -- no zone recompile).
sys.path.insert(0, os.path.join(BASE, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(BASE)
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.208.0] - 2026-11-03

Mop-up-167 (t9b-m4-spanish-protectorate, Ifni tracks: BOE 1940 scope + JABLE AOE): NO city entry created and NO rows written -- deliberately, on the mop-up-161 Tangier precedent: adding Sidi Ifni on the Africa/Casablanca seed would silently assert a Spanish-era match the evidence does not establish. 809 cities (+0), 1589 sources (+1), 0 new rows, validate 13/13, merged chain unchanged. HEADLINE: both legs of the Ifni regime question come back negative/unresolved, but the run closes two routes for good. LEG 1 (BOE, Orden de 7 de marzo de 1940, BOE 8 Mar 1940 pp. 1675-1676, both pages read): Art. 1 advances 'la hora legal' 60 minutes on Saturday 16 March 1940 at 23:00 and the preamble speaks of 'horario nacional' -- but the order contains NO territorial scope clause at all: it neither extends to overseas provinces/territories, nor limits itself to Peninsula + Balearics, nor mentions the Canary Islands, Ifni, or Spanish West Africa. It therefore cannot decide whether Ifni's 'hora legal' was mainland (CET/CEST +1/+2), Canary (WET/WEST 0/+1), or Moroccan (GMT 0) time; that distinction must come from another legal source. No paywall, sign-in, or bot block on BOE. LEG 2 (JABLE AOE, Sidi Ifni weekly, live browser 19:16-19:23 UTC): quoted-phrase AOE-only searches ('cambio de hora', 'adelanto de la hora', 'hora oficial') for 1949, 1955, 1967 individually and across all years, plus 'cambio de hora' June-July 1969, plus supplementary 'hora' April-May 1949 and 'relojes' all years. 1949: NO HITS (50 JABLE issues held, so not a missing year) -- but this largely REPLICATES mop-up-146-supplement's 1949 windows and is recorded as such. 1955: NO HITS (49 issues held) -- genuinely new year. 1967: NO HITS but NOT evidence -- JABLE holds ZERO issues for 1967 (and 1966; control search 'Ifni' 1967 also empty). June-July 1969: NOT CHECKABLE in JABLE -- coverage ends 12/05/1968 (sole 1968 issue), before the 30 June 1969 retrocession. Holding facts now pinned: 647 copies held of 1,245 numbers published 15/04/1945-31/12/1968, stated coverage 20/05/1945-12/05/1968. The sole 'hora oficial' hit in the whole archive, 20/10/1946 p. 4, is a municipal-clock inauguration notice (Radio Sidi Ifni item), not a clock change, stating no offset and implying none of the three candidate regimes. No paywall, sign-in, or bot block on JABLE; the 1967/1969 gaps are coverage gaps, not access blocks. GENUINELY NEW this run: the JABLE coverage finding (closing the 'check 1967/1969 in JABLE AOE' route as uncheckable there) and the 1955 negative. Bank item t9b-m4-spanish-protectorate worked, still open (Tetouan 1956 exact day/hour; BNE Diario de Africa once verification passes; Tangier GPA page-image confirmation; BVPH no. 39 inquiries; Ifni regime 1934-1969 -- next routes must lie outside JABLE AOE, e.g. other Ifni/Canary/Moroccan official or press sources for 1966-1969; 1918-25 via non-BVPH holdings).
- Findings: hidden_files/mop167-summary.json; encoder: tools/mop167_encode.py.

"""
with open(os.path.join(BASE, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.207.0]"), old[:40]
with open(os.path.join(BASE, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.208.0 prepended")
