"""Mop-up-155 encoder: note-only update to the tetouan-ma 1956-07-01
estimated row recording the BVPH July-1956 OCR negative, the SGG
2300/2301 sommaire result, and the blocked BNE leg. No offsets, instants,
certainty, or city counts change. Read-modify-write on disk only.
Registers 3 new sources (BVPH July 1956 issues; SGG BO 2300; SGG BO 2301)
and regenerates ATTRIBUTIONS.md; prepends CHANGELOG 0.196.0.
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
assert n_reg_before == 1576, n_reg_before

city = cities["tetouan-ma"]
row = [o for o in city["overrides"] if o["at_utc"].startswith("1956-07-01")][0]
assert row["offset_before_s"] == 3600 and row["offset_after_s"] == 0
assert row["certainty"] == "estimated"
assert "Mop-up-155" not in row["note"]
row["note"] += (
    " Mop-up-155 (2 Nov 2026): the decisive renamed-gazette check LANDS, "
    "row UNCHANGED. (A) BVPH renamed title, July 1956 issues OCR-searched "
    "firsthand (live browser 07:14-07:23 UTC; prior 429/Hibernate/500 backend "
    "errors did not recur, apart from one transient timeout opening no. 29, "
    "cured by reload): CORRECTION -- the live 'Ver numeros' link leads to "
    "publication id 1000485, not 1000483 (the id prior runs used). Issues: "
    "no. 27 (6 July, 14 pp.), no. 28 (13 July, 6 pp.), no. 29 (20 July, 12 pp.), "
    "no. 30 (27 July, 10 pp.); each copy searched ('Buscar en el texto', "
    "'Cualquier termino') for hora, legal, cambio, adelanto, retraso, reloj. "
    "No. 27: phrase searches 'hora legal'/'cambio de hora'/'adelanto' all zero; "
    "combined search 4 pages, all non-clock (dietas, cambio de residencia, "
    "transport-service change, exam-answer hour). Nos. 28/29/30: combined search "
    "zero results. CLEAN OCR-SEARCH NEGATIVE for all four July 1956 issues -- "
    "but an OCR-search negative only, not a page-by-page visual reading, so a "
    "differently worded disposition (e.g. 'meridiano', a bare time) is not "
    "excluded; the July list's 'Cambia el titulo de la publicacion.' note after "
    "no. 28 (nos. 29/30 still listed under this publication) leaves a "
    "successor-title question for late-July/August issues. (B) SGG responded "
    "this run: BO 2300 (23 Nov 1956, 23 pp.) and BO 2301 (30 Nov 1956, 26 pp.) "
    "are NOVEMBER issues, so they cannot directly evidence a July reversion; "
    "sommaires (pp. 1-2) inspected visually, neither with an 'heure legale' or "
    "clock-change heading; BO 2301's explicit hour item is a provisional "
    "vehicle-circulation restriction (Saturdays 14h-0h and Sundays), not a clock "
    "change; both sommaires list exam/concours results. The PDFs are scanned "
    "images with no usable text layer in the browser viewer, so body-text "
    "'heure' hits could not be isolated: the SGG 'heure legale' reconciliation "
    "stays partial (sommaire-level plus gazettes.africa OCR-level agree no clock "
    "item; body-level isolation uncompleted). (C) BNE Hemeroteca Digital BLOCKED, "
    "not negative: human-verification page ('Just a moment...'), no title search "
    "for Diario de Africa run, no bypass attempted. No July 1956 gazette issue "
    "and no Diario issue states a Tetouan clock day/hour; this estimated row stands."
)

new_sources = {
    "src_es_bvph_boznm_1956_07": {
        "id": "src_es_bvph_boznm_1956_07",
        "title": "Boletin Oficial de la Zona Norte de Marruecos, July 1956 issues nos. 27-30 (6, 13, 20, 27 July 1956) (Biblioteca Virtual de Prensa Historica, Ministerio de Cultura)",
        "url": "https://prensahistorica.mcu.es/es/publicaciones/numeros_por_mes.do?idPublicacion=1000485",
        "license": "Public domain -- official government gazette.",
        "attribution": "Biblioteca Virtual de Prensa Historica, Ministerio de Cultura (Spain).",
        "note": "Mop-up-155 leg A (live browser 2 Nov 2026): all four July 1956 issues OCR-searched, clean negative for clock dispositions (see tetouan-ma 1956-07-01 note). Issue copies: no. 27 path=1000126920, no. 28 path=1000126921, no. 29 path=1000126922, no. 30 path=1000126923. CORRECTION: live 'Ver numeros' link leads to idPublicacion=1000485, not 1000483 used by prior runs. July list notes 'Cambia el titulo de la publicacion.' after no. 28.",
    },
    "src_ma_sgg_bo_2300_1956": {
        "id": "src_ma_sgg_bo_2300_1956",
        "title": "Bulletin officiel de l'Empire cherifien, no. 2300, 23 November 1956 (SGG official archive, French edition)",
        "url": "https://www.sgg.gov.ma/BO/bo_fr/1956/bo_2300_fr.pdf",
        "license": "Public domain -- official government gazette.",
        "attribution": "Secretariat general du gouvernement (SGG), Bulletin officiel no. 2300 (23 Nov 1956).",
        "note": "Mop-up-155 leg B (live browser): 23 pp., scanned image with no usable text layer; sommaire (pp. 1-2) inspected visually, no 'heure legale' or clock-change heading; includes exam/concours results (p. 1355). November issue: cannot evidence a July reversion.",
    },
    "src_ma_sgg_bo_2301_1956": {
        "id": "src_ma_sgg_bo_2301_1956",
        "title": "Bulletin officiel de l'Empire cherifien, no. 2301, 30 November 1956 (SGG official archive, French edition)",
        "url": "https://www.sgg.gov.ma/BO/bo_fr/1956/bo_2301_fr.pdf",
        "license": "Public domain -- official government gazette.",
        "attribution": "Secretariat general du gouvernement (SGG), Bulletin officiel no. 2301 (30 Nov 1956).",
        "note": "Mop-up-155 leg B (live browser): 26 pp., scanned image with no usable text layer; sommaire (pp. 1-2) inspected visually, no 'heure legale' or clock-change heading; explicit hour item is a provisional vehicle-circulation restriction (Saturdays 14h-0h and Sundays, under-2,000-kg vehicles), not a clock change; includes exam/concours results (p. 1387). November issue: cannot evidence a July reversion.",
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
assert len(json.load(open(reg_path))) == n_reg_before + 3
print("cities %d -> %d; registry %d -> %d; 0 new rows"
      % (n_before, n_after, n_reg_before, len(reg)))

sys.path.insert(0, os.path.join(BASE, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(BASE)
print("ATTRIBUTIONS.md regenerated")

entry = """## [0.196.0] - 2026-11-02

Mop-up-155 (t9b-m4-spanish-protectorate, BVPH renamed-gazette July 1956 + SGG 2300/2301 + BNE Diario de Africa): the tetouan-ma 1956-07-01 estimated +01 -> +00 row is UNCHANGED (instant, offsets, certainty); 809 cities (+0), 1579 sources (+3), 0 new rows, validate 13/13, merged chain unchanged. HEADLINE: the decisive renamed-gazette check lands as a clean negative -- all four July 1956 issues of the northern-zone gazette were OCR-searched and contain no clock disposition, so the July gazette route is now exhausted at OCR level (with stated caveats). (A) BVPH WORKED this run (prior 429/Hibernate/500 backend errors did not recur, apart from one transient timeout opening no. 29, cured by reload): CORRECTION -- the live 'Ver numeros' link leads to publication id 1000485, not 1000483 (the id prior runs used). Issues searched ('Buscar en el texto', terms hora/legal/cambio/adelanto/retraso/reloj): no. 27 (6 July, 14 pp.; phrase searches 'hora legal'/'cambio de hora'/'adelanto' all zero, combined search 4 pages all non-clock -- dietas, cambio de residencia, transport-service change, exam-answer hour); no. 28 (13 July, 6 pp., zero); no. 29 (20 July, 12 pp., zero); no. 30 (27 July, 10 pp., zero). CAVEATS, stated plainly: this is an OCR-search negative, not a page-by-page visual reading, so a differently worded disposition (e.g. 'meridiano', a bare time) is not excluded; and the July list's 'Cambia el titulo de la publicacion.' note after no. 28 (nos. 29/30 still listed under this publication) leaves a successor-title question for late-July/August issues. (B) SGG RESPONDED this run (unlike mop-up-152's timeouts): BO 2300 (23 Nov 1956, 23 pp.) and BO 2301 (30 Nov 1956, 26 pp.) are NOVEMBER issues, so they cannot directly evidence a July reversion; sommaires (pp. 1-2) inspected visually, neither with an 'heure legale' or clock-change heading; BO 2301's explicit hour item is a provisional vehicle-circulation restriction (Saturdays 14h-0h and Sundays), not a clock change; both sommaires list exam/concours results. The PDFs are scanned images with no usable text layer in the browser viewer, so body-text 'heure' hits could not be isolated: the SGG 'heure legale' reconciliation stays partial (sommaire-level plus gazettes.africa OCR-level agree no clock item; body-level isolation uncompleted). (C) BNE Hemeroteca Digital BLOCKED, not negative: human-verification page ('Just a moment...'), no title search for Diario de Africa run, no bypass attempted -- Diario holdings, digitized years, and July-Aug 1956 viewability remain unestablished. Bank item t9b-m4-spanish-protectorate worked, still open (1956 Tetouan day/hour; BVPH successor-title question + differently-worded-disposition check on the July issues; SGG body-level 'heure' isolation for 2300/2301 and full-text OCR of gap issues 2289/2290/2305; BNE Diario de Africa title search once verification passes; Diario via BGAT/Hemeroteca Municipal; Tangier practice test; Ifni tracks; 1918-25 via non-BVPH holdings). No payment, subscription, or sign-in anywhere.
- Findings: hidden_files/mop155-summary.json; encoder: tools/mop155_encode.py.

"""
with open(os.path.join(BASE, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.195.0]"), old[:40]
with open(os.path.join(BASE, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.196.0 prepended")
