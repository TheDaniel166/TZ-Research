#!/usr/bin/env python3
"""Mop-up-131 encoder (t9b-m4-spanish-protectorate, TEXT LEG).

Text leg (parent firsthand, 2026-10-30):
- Conditional divergence windows computed from the repo zone layer
  (data/zones.json, tzdata seed): Europe/Madrid minus Africa/Casablanca
  offset, 1912-1970. Nonzero windows are exactly the intervals where a
  protectorate following peninsular time would diverge from the seed's
  Africa/Casablanca timeline. Full table in
  hidden_files/mop131-text-findings.json. Live windows for this item:
  Tetouan zone 1918-1956, Tangier 1940-06-14..1945-10-11 (Spanish
  occupation; returned to international status 11 Oct 1945), Ifni
  1918-1956 (BOZP run); Ifni 1956-1969 is a separate BOE question.
- Peninsular side primary-read firsthand: Orden de 7 de marzo de 1940
  sobre adelanto de la hora legal en 60 minutos, BOE num. 68, 8 Mar
  1940, pp. 1675-1676. Art. 1: "El sabado, 16 de marzo, a las
  veintitres horas, sera adelantada la hora legal en sesenta
  minutos." Art. 5 reserves the restoration date. Addressees:
  ministers of all departments; NO territorial-scope clause and NO
  mention of Marruecos/protectorado in the Orden itself. It therefore
  verifies the peninsular instant 1940-03-16T23:00Z (matching the
  Europe/Madrid seed row) but does NOT prove protectorate
  application -- that still needs a BOZP disposition.
- No Tangier/Tetouan/Ifni city entries exist yet (verified: no such
  keys in cities.json), so no rows can be scaffolded without the
  BVPH reading.

BVPH LEG PENDING (mop-up-129 precedent): read-only live-browser
task browser-task:60f493ac-9d69-5462-af01-e6257f60a407 (BVPH OCR
search within the Boletin Oficial de la Zona de Protectorado, terms
"hora legal" / "hora oficial" / "adelanto de la hora" /
"hora de verano") was UNDELIVERED at commit time. If it delivers
after this commit, record it as a mop-up-131 supplement. A plain
text fetch of prensahistorica.mcu.es failed this run (network
error, no HTTP status); that failure alone proves nothing about
BVPH availability in the live browser.

ENCODED: 1 new registry source (src_es_boe_orden_1940_03_07) with
an honest note (peninsular instant certain; protectorate scope
unproven; no city row cites it yet). 0 city rows. Followup
t9b-m4-spanish-protectorate detail updated with this run's
progress; item stays OPEN.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from compile_tzdata import regenerate_attributions  # noqa: E402

CITIES = os.path.join(DB, "data", "cities.json")
REGISTRY = os.path.join(DB, "sources", "registry.json")

NEW_SOURCE = {
    "id": "src_es_boe_orden_1940_03_07",
    "title": "Orden de 7 de marzo de 1940 sobre adelanto de la hora legal en 60 minutos a partir del 16 de los corrientes (BOE num. 68, 8 de marzo de 1940, pp. 1675-1676)",
    "url": "http://www.boe.es/datos/pdfs/BOE/1940/068/A01675-01676.pdf",
    "license": "Spanish official bulletin -- edict of government, public domain",
    "attribution": "Boletin Oficial del Estado",
    "note": (
        "Read firsthand 2026-10-30 (mop-up-131) from the BOE PDF. "
        "Art. 1: 'El sabado, 16 de marzo, a las veintitres horas, "
        "sera adelantada la hora legal en sesenta minutos.' Art. 2 "
        "ties railway adjustment to the Real Orden de 5 de abril de "
        "1918; Art. 5 reserves the restoration date ('Oportunamente "
        "se senalara la fecha en que haya de restablecerse la hora "
        "normal'). Verifies the peninsular instant "
        "1940-03-16T23:00Z (Europe/Madrid seed row) as certain. "
        "SCOPE LIMIT, recorded plainly: the Orden carries no "
        "territorial-scope clause and no mention of Marruecos or "
        "the protectorate, so it does NOT by itself prove "
        "protectorate application -- that needs a Boletin Oficial "
        "de la Zona de Protectorado disposition (BVPH leg pending "
        "at commit; see hidden_files/mop131-text-findings.json). "
        "No city row cites this source yet."
    ),
}


def main():
    cities = json.load(open(CITIES))
    before = len(cities) - 1  # '_note' key is not a city
    assert before == 808, before

    reg = json.load(open(REGISTRY))
    reg_before = len(reg)
    assert reg_before == 1536, reg_before
    assert "src_es_boe_orden_1940_03_07" not in reg
    reg["src_es_boe_orden_1940_03_07"] = NEW_SOURCE
    json.dump(reg, open(REGISTRY, "w"), indent=2, ensure_ascii=False)

    regenerate_attributions(DB)

    after = len(json.load(open(CITIES))) - 1
    assert before == after, (before, after)
    assert len(json.load(open(REGISTRY))) == reg_before + 1
    print(f"cities before={before} after={after} "
          f"registry {reg_before} -> {reg_before + 1} "
          f"(+src_es_boe_orden_1940_03_07; 0 city rows)")


if __name__ == "__main__":
    main()
