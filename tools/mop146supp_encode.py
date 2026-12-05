#!/usr/bin/env python3
"""Mop-up-146 supplement: reconcile the delivered JABLE live-browser leg.

Two registry actions, no city changes:
1. CORRECT src_es_jable_aoe_holding: the URL registered in mop-up-146
   (buscar?id=0009755624) currently opens a different title ('Insel
   magazin', 2020-2026), not AOE. Point it at the AOE title page found
   via the Publications list, https://jable.ulpgc.es/aoe, and record the
   correction in its note.
2. REGISTER src_es_jable_aoe_search (buscar?id=0000000567) with the
   36-search negative: AOE-only full-text search, six windows
   (Mar-May 1946, Aug-Oct 1946, Mar-May 1949, Sep-Oct 1949, Apr-Jun 1956,
   Mar-Apr 1958) x six terms (quoted 'hora legal', 'hora oficial',
   'cambio de hora' = 0 in every window; 'adelanto', 'retraso', 'reloj'
   hits all false positives, paraphrased in the findings file — no AOE
   wording reproduced). AOE is open-access (no restriction marker, no
   sign-in/paywall); JABLE holds 647 of 1,245 numbers (15 Apr 1945 -
   31 Dec 1968), so the negative is bounded by coverage + OCR.
"""
import json
import sys

BASE = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"
cities_path = f"{BASE}/data/cities.json"
reg_path = f"{BASE}/sources/registry.json"

cities = json.load(open(cities_path))
reg = json.load(open(reg_path))
n_before = len(cities) - (1 if "_note" in cities else 0)
n_reg_before = len(reg)
assert len(cities["tetouan-ma"]["overrides"]) == 34

hold = reg["src_es_jable_aoe_holding"]
assert hold["url"] == "https://jable.ulpgc.es/buscar?id=0009755624", hold["url"]
hold["url"] = "https://jable.ulpgc.es/aoe"
hold["title"] = "JABLE (ULPGC Archivo de Prensa Digital): AOE title page"
hold["note"] = (
    "Mop-up-146 leg A: holding confirmed firsthand (title list opened 2026-11-01). "
    "CORRECTION (mop-up-146 supplement, live-browser leg 04:22-04:31 UTC 2026-11-01): "
    "the URL originally registered here (buscar?id=0009755624) currently opens a different "
    "title ('Insel magazin', 2020-2026), not AOE, so this entry is re-pointed at the AOE "
    "title page found via the Publications list, https://jable.ulpgc.es/aoe. AOE is a "
    "magazine, not a gazette — any future notice found in it is corroboration only, never "
    "an instrument. AOE appears OPEN-access (no 'Acceso restringido' marker or locked icon, "
    "unlike neighbouring restricted titles; searches returned OCR snippets with no sign-in "
    "or paywall), resolving the mop-up-146 open-access question. JABLE's AOE page states "
    "647 exemplares / 7,323 pages held, out of 1,245 numbers published 15 April 1945 - "
    "31 December 1968."
)

assert "src_es_jable_aoe_search" not in reg
reg["src_es_jable_aoe_search"] = {
    "id": "src_es_jable_aoe_search",
    "title": "JABLE (ULPGC Archivo de Prensa Digital): AOE-only full-text search",
    "url": "https://jable.ulpgc.es/buscar?id=0000000567",
    "license": "Archive search interface; reuse terms unverified — cited for the search result (negative) only, no content reproduced.",
    "attribution": "JABLE, Biblioteca Universitaria, ULPGC",
    "note": (
        "Mop-up-146 supplement (live-browser leg, 04:22-04:31 UTC 2026-11-01): AOE-only "
        "full-text search, one term at a time, in six windows (1 Mar-31 May 1946; 15 Aug-15 "
        "Oct 1946; 15 Mar-15 May 1949; 15 Sep-31 Oct 1949; 1 Apr-30 Jun 1956; 1 Mar-30 Apr "
        "1958) x six terms = 36 searches. Quoted 'hora legal', 'hora oficial' and 'cambio "
        "de hora' returned ZERO results in every window (unquoted multi-word search behaves "
        "as OR and is not used). 'adelanto'/'retraso'/'reloj' hits were all false positives "
        "(sports context, donated chronometer, tower-clock installation, damaged object, "
        "story title, Fez clock, wristwatch, progress/welfare and poetic phrases — "
        "paraphrased, no AOE wording reproduced). FINDING: no genuine clock-change notice "
        "for Ifni, and no statement of peninsular, Canary or Moroccan time, in any searched "
        "window. SCOPE: negative within these windows and JABLE's OCR only — a notice could "
        "exist outside them, under different wording, on a mis-OCR'd page, or in one of the "
        "~598 numbers JABLE does not hold. The AOE route as scoped here needs no re-dispatch."
    ),
}

with open(reg_path, "w", encoding="utf-8") as f:
    json.dump(reg, f, indent=2, ensure_ascii=False)
    f.write("\n")
sys.path.insert(0, f"{BASE}/tools")
from compile_tzdata import regenerate_attributions
regenerate_attributions(BASE)

cities2 = json.load(open(cities_path))
n_after = len(cities2) - (1 if "_note" in cities2 else 0)
assert n_after == n_before, (n_before, n_after)
assert len(json.load(open(reg_path))) == n_reg_before + 1
print("cities: %d -> %d (unchanged); sources: %d -> %d (1 corrected, 1 added)"
      % (n_before, n_after, n_reg_before, n_reg_before + 1))
print("mop-up-146 supplement: encode OK")
