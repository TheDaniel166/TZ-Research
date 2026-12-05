#!/usr/bin/env python3
"""Mop-up-131 supplement encoder (BVPH leg DELIVERED after commit).

Browser task browser-task:60f493ac-9d69-5462-af01-e6257f60a407
(harness-measured 07:15-07:22 UTC 2026-10-30; read-only; no sign-in,
download, or payment) searched the Boletin Oficial de la Zona de
Protectorado Espanol en Marruecos (1918-1956) via BVPH full-text
OCR: "hora legal" 11 page results, "hora oficial" 90, "adelanto de
la hora" 6, "hora de verano" 0.

HEADLINE: the 10 May 1942 dahir (Ano XXX no. 13, p. 5) aligns the
protectorate schedule with "la Nacion Protectora" / "lo establecido
en la Peninsula" and advances the clock on day 2 at 23 hours --
paralleling Madrid 1942-05-02T22:00Z if the protectorate base was
CET. Seasonal advances also attested 1926 (from 17 April, paralleling
Madrid 1926-04-17T23:00Z), 1927, 1928, 1929, 1946 (from 13 April).
The 1940 protectorate decree (16 March, 23 hours) mirrors the
peninsular Orden including a reserved restoration date, so the key
open question is whether the protectorate ever restored in autumn
1940 -- that decides its base offset for 1941-1946. No Tangier- or
Ifni-specific disposition, and no French-Moroccan or Greenwich
adoption, surfaced. No hits before 1926 (1918-1925 gap stands).

ENCODED (notes-only, following the mop-up-129 supplement pattern):
1 new registry source (src_es_bvph_bozp) carrying the leg's
findings, counts, caveats, and the full-text read list. 0 city rows:
snippets pin local dates but not the exact instants (fall-backs,
restoration clauses, base offsets, dahir dates) that overrides
require. Full findings in hidden_files/mop131-supplement.json.
This encoder corrects mop-up-131's "UNDELIVERED at commit" wording
for the leg itself; all other mop-up-131 statements stand.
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
    "id": "src_es_bvph_bozp",
    "title": "Boletin Oficial de la Zona de Protectorado Espanol en Marruecos (1918-1956), Biblioteca Virtual de Prensa Historica",
    "url": "https://prensahistorica.mcu.es/es/publicaciones/numeros_por_mes.do?idPublicacion=1000483",
    "license": "Spanish official bulletin -- edict of government, public domain (BVPH digital copy CC BY 4.0)",
    "attribution": "Biblioteca Virtual de Prensa Historica, Ministerio de Cultura (Spain)",
    "note": (
        "BVPH OCR leg delivered 2026-10-30 (mop-up-131 supplement; "
        "read-only live browser, no sign-in/download/payment; "
        "harness-measured 07:15-07:22 UTC). Publication record: "
        "'Boletin oficial de la zona de Protectorado espanol en "
        "Marruecos' [Madrid: Ministerio de Estado, 1918-1956], "
        "ISSN 1888-8100. Search: BVPH Busqueda page, full-text "
        "checked, each term quoted, bulletin title restricted "
        "(results pages show the bulletin title; 'Pertenece a' "
        "facet contained only this bulletin). Counts as returned "
        "by BVPH OCR (page results, not distinct issues): "
        "'hora legal' 11, 'hora oficial' 90, 'adelanto de la hora' "
        "6, 'hora de verano' 0 ('No hay resultados' -- proves only "
        "that the exact phrase was not OCR-matched). HEADLINE: "
        "10 May 1942, Ano XXX no. 13, p. 5 -- dahir preamble aligns "
        "the protectorate schedule with 'la Nacion Protectora' / "
        "'lo establecido en la Peninsula'; operative advance day 2 "
        "at 23 hours (parallels Madrid 1942-05-02T22:00Z if the base "
        "was CET). Seasonal advances also attested: 1926 from "
        "17 April (parallels Madrid 1926-04-17T23:00Z), 1927, 1928, "
        "1929, 1946 from 13 April; 1943/1944/1945/1949 advance dahirs "
        "repeat the 'Nacion Protectora' preamble. 1940 decree "
        "(20 Mar 1940, Ano XXVIII no. 8, p. 2): advance Saturday "
        "16 March at 23 hours with a reserved restoration date "
        "(Art. 4) -- mirrors the peninsular Orden, so whether the "
        "protectorate ever restored in autumn 1940 is OPEN and "
        "decides its 1941-1946 base offset. 1939 dahir 'MODIFICANDO "
        "LA HORA LEGAL' (10 Apr 1939, no. 10, pp. 2 and 5) content "
        "not snippet-reported -- full-text leg must read it (no "
        "Madrid spring instant exists in 1939). CAVEATS: no hits "
        "before 1926 (record runs from 10 Dec 1918; holdings line "
        "shown from 1925) -- 1918-1925 NOT covered; predecessor "
        "Zona de Influencia title not searched. No Tangier- or "
        "Ifni-specific disposition and no French-Moroccan or "
        "Greenwich adoption surfaced; Tetuan is promulgation "
        "place ('Dado en Tetuan'). OCR imperfect; dahir date vs "
        "issue date for 1942 unpinned (issue 10 May, operative "
        "'dia 2 de los corrientes'). NO CITY ROW cites this source "
        "yet: snippets pin local dates but not exact instants "
        "(fall-backs, restoration clauses, base offsets). "
        "Full-text read list in "
        "hidden_files/mop131-supplement.json."
    ),
}


def main():
    cities = json.load(open(CITIES))
    before = len(cities) - 1  # '_note' key is not a city
    assert before == 808, before

    reg = json.load(open(REGISTRY))
    reg_before = len(reg)
    assert reg_before == 1537, reg_before
    assert "src_es_bvph_bozp" not in reg
    reg["src_es_bvph_bozp"] = NEW_SOURCE
    json.dump(reg, open(REGISTRY, "w"), indent=2, ensure_ascii=False)

    regenerate_attributions(DB)

    after = len(json.load(open(CITIES))) - 1
    assert before == after, (before, after)
    assert len(json.load(open(REGISTRY))) == reg_before + 1
    print(f"cities before={before} after={after} "
          f"registry {reg_before} -> {reg_before + 1} "
          f"(+src_es_bvph_bozp; 0 city rows)")


if __name__ == "__main__":
    main()
