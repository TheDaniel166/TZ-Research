#!/usr/bin/env python3
"""mop51_encode.py — mop-up-51 (m29-azores-dre): Azores 1993 DLR 8/93/A + 9/93/A.

Verbatim primary recovery from dre.pt / diariodarepublica.pt of:
- DLR 8/93/A (DR 72/1993, 2º Suplemento, Série I-A, 26 Mar 1993): SUSPENDED the
  28 Mar 1993 spring-forward under DLR 29/92/A; Azores legal time = UTC for the
  1993 summer period, effective 28 Mar 1993. -> 1993-03-28 row becomes a certain
  no-op (0 -> 0), replacing the seed's spring-forward.
- DLR 9/93/A (DR 164/1993, Série I-A, 15 Jul 1993; signed 16 Jun 1993): regime
  'hora legal nos Açores' = winter UTC−1 / summer UTC, changes at 1h UTC on the
  last Sundays of March (forward) and September (back); revokes 29/92/A. NO
  June-1993 transition. -> delete the disputed 1993-06-17 row (tzdata guess);
  -> 1993-09-26 fall-back row probable -> certain.
- DLR 29/92/A (DR 295/1992, 1º Suplemento, Série I-A, 23 Dec 1992): context only
  (Art. 3 transitional 27 Dec 1992 jump UTC−1 -> UTC; seed instant exact).

Read-modify-write on the on-disk files. Never reconstructs from scratch.
"""
import copy
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB_DIR = os.path.dirname(HERE)
CITIES = os.path.join(DB_DIR, "data", "cities.json")
REG = os.path.join(DB_DIR, "sources", "registry.json")

MARCH28_NOTE = (
    "Re-grades the seed's 'certain' 1993-03-28T01:00:00Z spring-forward row and re-values it "
    "as a NO-OP: Decreto Legislativo Regional n.º 8/93/A (DR n.º 72/1993, 2º Suplemento, Série I-A, "
    "26 Mar 1993) SUSPENDED the 1993 DST period under DLR 29/92/A (Art. 1.º suspends Arts. 1-2 of "
    "29/92/A for 1993; Art. 2.º fixes Azores legal time at UTC for the Mar-Sep 1993 period; "
    "Art. 3.º: effective 28 Mar 1993) — the 28 Mar spring-forward to UTC+1 never happened; the "
    "Azores stayed at UTC. Verbatim text read from dre.pt (mop-up-51). No clock event; encoded as "
    "a certain no-op at the seed's would-be instant per db convention."
)
JUNE17_DELETION_RATIONALE = (
    "DELETED 2026-10-20 (mop-up-51): no June-1993 transition occurred. DLR n.º 9/93/A was "
    "SIGNED 16 Jun 1993 but PUBLISHED 1993-07-15 (DR n.º 164/1993, Série I-A) and is definitional "
    "only (regime da hora legal: winter UTC−1 / summer UTC; changes at 1h UTC last Sun Mar/Sep) — "
    "it orders no June clock change and has no entry-into-force clause. The seed's "
    "1993-06-17T01:00:00Z row was tzdata's 'later that evening' guess. The return to UTC−1 "
    "happened at the 1993-09-26 fall-back. Verbatim text read from dre.pt."
)
SEP26_NOTE = (
    "Upgraded to certain (was probable): Decreto Legislativo Regional n.º 9/93/A (DR n.º 164/1993, "
    "Série I-A, 15 Jul 1993), Art. 2.º verbatim: 'As mudanças de hora efectuar-se-ão adiantando os "
    "relógios sessenta minutos à 1 hora UTC (0 horas do tempo legal) do último domingo de Março e "
    "atrasando-os sessenta minutos à 1 hora UTC (1 hora do tempo legal) do último domingo de "
    "Setembro seguinte' — the 1993-09-26T01:00:00Z seed instant is EXACT (Azores UTC -> UTC−1). "
    "Text read from dre.pt (mop-up-51). 9/93/A also revokes DLR 29/92/A."
)

NEW_SOURCES = {
    "src_mop51_dlr_8_93_a": {
        "title": "Decreto Legislativo Regional n.º 8/93/A (Diário da República n.º 72/1993, 2º Suplemento, Série I-A, 26 Mar 1993)",
        "url": "https://diariodarepublica.pt/dr/detalhe/decreto-legislativo-regional/8-1993-229559",
        "license": "Official government edict (public domain per Código do Direito de Autor Art. 8)",
        "attribution": "Diário da República",
        "note": "Suspends, in 1993, the DST period set by DLR 29/92/A (Art. 1.º); fixes Azores legal time at UTC for the Mar-Sep 1993 period (Art. 2.º); effective 28 Mar 1993 (Art. 3.º). The planned 28 Mar 1993 spring-forward to UTC+1 never happened. Approved Horta 25 Mar, signed Angra 26 Mar 1993. Verbatim text read from dre.pt 2026-10-20 (mop-up-51).",
    },
    "src_mop51_dlr_9_93_a": {
        "title": "Decreto Legislativo Regional n.º 9/93/A — Regime da hora legal nos Açores (Diário da República n.º 164/1993, Série I-A, 15 Jul 1993)",
        "url": "https://diariodarepublica.pt/dr/detalhe/decreto-legislativo-regional/9-1993-389633",
        "license": "Official government edict (public domain per Código do Direito de Autor Art. 8)",
        "attribution": "Diário da República",
        "note": "Redefines Azores legal time: winter UTC−1 / summer UTC; clock changes at 1h UTC on the last Sundays of March (forward, at 0h legal) and September (back, at 1h legal); revokes DLR 29/92/A. Signed 16 Jun 1993, published 15 Jul 1993; NO June-1993 transition; no entry-into-force clause. Verbatim text read from dre.pt 2026-10-20 (mop-up-51).",
    },
    "src_mop51_dlr_29_92_a": {
        "title": "Decreto Legislativo Regional n.º 29/92/A (Diário da República n.º 295/1992, 1º Suplemento, Série I-A, 23 Dec 1992)",
        "url": "https://diariodarepublica.pt/dr/detalhe/decreto-legislativo-regional/29-1992-621553",
        "license": "Official government edict (public domain per Código do Direito de Autor Art. 8)",
        "attribution": "Diário da República",
        "note": "Predecessor Azores regime (winter UTC / summer UTC+1, changes at 1h UTC last Sun Mar/Sep; Art. 3.º transitional: clocks forward 60 min on 27 Dec 1992 at 1h legal — the Azores UTC−1 -> UTC jump, seed instant 1992-12-27T02:00Z exact). Later revoked by DLR 9/93/A. Read from dre.pt 2026-10-20 as context for mop-up-51.",
    },
}


def main():
    with open(CITIES, encoding="utf-8") as f:
        cities = json.load(f)
    with open(REG, encoding="utf-8") as f:
        reg = json.load(f)

    before_city_count = len(cities)
    cities = copy.deepcopy(cities)

    targets = ["ponta-delgada-pt", "horta-pt"]
    changed = 0
    deleted = 0
    for key in targets:
        entry = cities[key]
        ov = entry["overrides"] if isinstance(entry, dict) else None
        if ov is None:
            # cities.json values are objects with 'overrides'; fail loudly otherwise
            raise SystemExit("unexpected city value type for %s" % key)
        new_ov = []
        for o in ov:
            at = o["at_utc"]
            if at == "1993-06-17T01:00:00Z":
                deleted += 1  # the tzdata guess; rationale recorded in findings
                continue
            if at == "1993-03-28T01:00:00Z":
                o = dict(o)
                o["offset_before_s"] = 0
                o["offset_after_s"] = 0
                o["abbr_before"] = "WET"
                o["abbr_after"] = "WET"
                o["kind"] = "dst"
                o["source"] = "src_mop51_dlr_8_93_a"
                o["certainty"] = "certain"
                o["note"] = MARCH28_NOTE
                changed += 1
            elif at == "1993-09-26T01:00:00Z":
                o = dict(o)
                o["source"] = "src_mop51_dlr_9_93_a"
                o["certainty"] = "certain"
                o["note"] = SEP26_NOTE
                changed += 1
            new_ov.append(o)
        entry["overrides"] = new_ov

    after_city_count = len(cities)
    if after_city_count != before_city_count:
        raise SystemExit("CITY COUNT CHANGED %d -> %d; refusing to write"
                         % (before_city_count, after_city_count))
    if changed != 4 or deleted != 2:
        raise SystemExit("unexpected edit tally: changed=%d deleted=%d" % (changed, deleted))

    for sid, sentry in NEW_SOURCES.items():
        if sid in reg:
            raise SystemExit("registry id already exists: %s" % sid)
        reg[sid] = sentry

    with open(CITIES, "w", encoding="utf-8") as f:
        json.dump(cities, f, ensure_ascii=False, indent=2)
        f.write("\n")
    with open(REG, "w", encoding="utf-8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print("cities: %d (unchanged); rows re-valued/upgraded: %d; rows deleted: %d; sources added: %d"
          % (after_city_count, changed, deleted, len(NEW_SOURCES)))
    print("deletion rationale:", JUNE17_DELETION_RATIONALE)


if __name__ == "__main__":
    main()
