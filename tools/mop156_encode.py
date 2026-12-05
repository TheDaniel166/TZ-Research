"""Mop-up-156 encoder: note-only update to the tetouan-ma 1956-07-01
estimated row recording the BVPH successor-title resolution and the
differently-worded July re-search plus the August 1956 OCR search.
No offsets, instants, certainty, or city counts change.
Read-modify-write on disk only. Registers 1 new source
(BVPH August 1956 issues under the successor title) and regenerates
ATTRIBUTIONS.md; prepends CHANGELOG 0.197.0.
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

with open(reg_path, encoding="utf-8") as f:
    reg = json.load(f)
n_reg_before = len(reg)
assert n_reg_before == 1579, n_reg_before

city = cities["tetouan-ma"]
row = [o for o in city["overrides"] if o["at_utc"].startswith("1956-07-01")][0]
assert row["offset_before_s"] == 3600 and row["offset_after_s"] == 0
assert row["certainty"] == "estimated"
assert "Mop-up-156" not in row["note"]
row["note"] += (
    " Mop-up-156 (2 Nov 2026): BVPH successor-title question CLOSED and "
    "differently-worded July check LANDS, row UNCHANGED. (A) Successor title "
    "resolved from the live BVPH publication record (idPublicacion=1000485, "
    "registro 1007418): 'Boletin oficial de la zona norte de Marruecos' "
    "(Tetuan, Año XLIV, nos. 15-52, 28 Dec 1956) changes title from no. 28 "
    "(13 July 1956) to 'Imperio Cherifiano : Boletin Oficial (de la zona "
    "norte de Marruecos)' -- record note verbatim: 'A partir del año XLIV, "
    "n. 28 (13 jul. 1956) el título es: Imperio Cherifiano : Boletín Oficial "
    "(de la zona norte de Marruecos)'. NO separate BVPH publication id: a "
    "catalog title search for 'Imperio Cherifiano' returns no records, so "
    "nos. 28-52 (13 July-28 Dec 1956) sit inside the same publication 1000485. "
    "Nos. 29/30 BELONG TO THE NEW TITLE, verified visually: no. 28 p. 1 "
    "masthead already reads 'IMPERIO CHERIFIANO / BOLETIN OFICIAL / (DE LA "
    "ZONA NORTE DE MARRUECOS) / Tetuán 13 de Julio de 1956', and no. 34 "
    "(24 Aug) p. 1 carries the same masthead. (B) Differently-worded July "
    "re-search, live browser 10:15-10:24 UTC, no backend error or verification "
    "wall: July nos. 27-30 ALL ZERO for 'meridiano', 'Greenwich', 'atraso' "
    "and 'hora oficial' in each issue (counts are distinct result pages as "
    "the site reports them; 0 = 'No se han obtenido resultados'). "
    "'hora oficial' was searched with 'Cualquier termino' unchecked (both "
    "words required); since mop-up-155 already found 'hora' = 0 in all July "
    "issues, a July 'hora oficial' hit was impossible in any case. (C) "
    "August 1956 issues under the new title OCR-searched (hora/legal/cambio/"
    "meridiano/Greenwich): no. 31 (3 Aug, 18 pp.) hora 1 p. (p. 12 tender "
    "notice, proposals to 21 Aug at 12 noon -- not clock-related), rest 0; "
    "no. 32 (10 Aug, 12 pp.) hora 1 p. (p. 3 customs office hours -- not "
    "clock-related), rest 0; no. 33 (17 Aug, 10 pp.) all 0; no. 34 (24 Aug, "
    "8 pp.) all 0; no. 35 (31 Aug, 22 pp.) hora 2 pp. (pp. 17-18 tender-board "
    "announcement) and legal 2 pp. (pp. 4, 19 budget/contract wording) -- "
    "none clock-related; cambio/meridiano/Greenwich 0 throughout August. "
    "BOTTOM LINE: no clock-reversion disposition, 'hora oficial', meridian "
    "or Greenwich item found by OCR in any July or August 1956 issue. "
    "CAVEAT, stated plainly: this remains an OCR-search negative, not a "
    "page-by-page visual reading, so a disposition worded with none of the "
    "searched terms (e.g. a bare time) is not excluded. The July-August "
    "gazette route is now exhausted at OCR level; this estimated row stands."
)

new_sources = {
    "src_es_bvph_boznm_1956_08": {
        "id": "src_es_bvph_boznm_1956_08",
        "title": "Imperio Cherifiano: Boletin Oficial (de la zona norte de Marruecos), August 1956 issues nos. 31-35 (3, 10, 17, 24, 31 August 1956) (Biblioteca Virtual de Prensa Historica, Ministerio de Cultura)",
        "url": "https://prensahistorica.mcu.es/es/publicaciones/numeros_por_mes.do?idPublicacion=1000485",
        "license": "Public domain -- official government gazette.",
        "attribution": "Biblioteca Virtual de Prensa Historica, Ministerio de Cultura (Spain).",
        "note": "Mop-up-156 (live browser 2 Nov 2026): successor title resolved -- from Año XLIV no. 28 (13 July 1956) the title is 'Imperio Cherifiano : Boletín Oficial (de la zona norte de Marruecos)', same BVPH publication 1000485 (registro 1007418), nos. 28-52; nos. 29/30 belong to the new title (no. 28 p. 1 masthead verified visually). August issues OCR-searched, no clock item (see tetouan-ma 1956-07-01 note). Issue copies: no. 31 path=1000126924, no. 32 path=1000126925, no. 33 path=1000126926, no. 34 path=1000126927, no. 35 path=1000126928. July nos. 27-30 re-searched this run for meridiano/Greenwich/atraso/hora oficial, all zero.",
    },
}
for k, v in new_sources.items():
    assert k not in reg, k
    reg[k] = v

with open(cities_path, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=2)
    f.write("\n")
with open(reg_path, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=2)
    f.write("\n")

cities2 = json.load(open(cities_path))
n_after = len(cities2) - (1 if "_note" in cities2 else 0)
assert n_after == n_before, (n_before, n_after)
assert len(json.load(open(reg_path))) == n_reg_before + 1
print("cities %d -> %d; registry %d -> %d; 0 new rows"
      % (n_before, n_after, n_reg_before, len(reg)))

sys.path.insert(0, os.path.join(BASE, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(BASE)
print("ATTRIBUTIONS.md regenerated")

entry = """## [0.197.0] - 2026-11-02

Mop-up-156 (t9b-m4-spanish-protectorate, BVPH successor-title resolution + differently-worded July re-search + August 1956 OCR search): the tetouan-ma 1956-07-01 estimated +01 -> +00 row is UNCHANGED (instant, offsets, certainty; note only); 809 cities (+0), 1580 sources (+1), 0 new rows, validate 13/13, merged chain unchanged. HEADLINE: two mop-up-155 open items are CLOSED -- the successor-title question is resolved and the differently-worded-disposition check lands clean, so the July-August 1956 gazette route is now exhausted at OCR level. (A) Successor title, live BVPH 10:15-10:24 UTC, no backend error or verification wall: publication 1000485 (registro 1007418), 'Boletin oficial de la zona norte de Marruecos' (Tetuan, Año XLIV, nos. 15-52), changes title from no. 28 (13 July 1956) to 'Imperio Cherifiano : Boletin Oficial (de la zona norte de Marruecos)'; NO separate BVPH publication id (catalog title search for 'Imperio Cherifiano' returns no records), so nos. 28-52 sit inside the same publication. Nos. 29/30 belong to the new title, verified visually from the no. 28 p. 1 masthead ('IMPERIO CHERIFIANO / BOLETIN OFICIAL / (DE LA ZONA NORTE DE MARRUECOS) / Tetuán 13 de Julio de 1956') and the no. 34 (24 Aug) p. 1 masthead. (B) July nos. 27-30 re-searched with the missed-wording terms 'meridiano', 'Greenwich', 'atraso', 'hora oficial': ALL ZERO in every issue (counts are distinct result pages; 'hora oficial' searched with both words required, and a July hit was impossible in any case since mop-up-155 found 'hora' = 0 throughout July). (C) August 1956 issues under the new title OCR-searched (hora/legal/cambio/meridiano/Greenwich): no. 31 (3 Aug) hora 1 p. (tender deadline, not clock-related); no. 32 (10 Aug) hora 1 p. (customs office hours, not clock-related); nos. 33/34 all zero; no. 35 (31 Aug) hora 2 pp. (tender-board announcement) and legal 2 pp. (budget/contract wording), none clock-related; cambio/meridiano/Greenwich zero throughout August. CAVEAT, stated plainly: an OCR-search negative, not a page-by-page visual reading -- a disposition worded with none of the searched terms (e.g. a bare time) is not excluded. Bank item t9b-m4-spanish-protectorate worked, still open (1956 Tetouan day/hour; SGG body-level 'heure' isolation for 2300/2301 and full-text OCR of gap issues 2289/2290/2305; BNE Diario de Africa title search once verification passes; Diario via BGAT/Hemeroteca Municipal; Tangier practice test; Ifni tracks; 1918-25 via non-BVPH holdings). No payment, subscription, or sign-in anywhere.
- Findings: hidden_files/mop156-summary.json; encoder: tools/mop156_encode.py.

"""
with open(os.path.join(BASE, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.196.0]"), old[:40]
with open(os.path.join(BASE, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.197.0 prepended")
