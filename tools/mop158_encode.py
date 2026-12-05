"""Mop-up-158 encoder: note-only update to the tetouan-ma 1956-07-01
estimated row recording the BVPH November-December 1956 OCR search.
No offsets, instants, certainty, or city counts change.
Read-modify-write on disk only. Registers 1 new source
(BVPH November-December 1956 issues) and regenerates ATTRIBUTIONS.md;
prepends CHANGELOG 0.199.0.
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
assert n_reg_before == 1581, n_reg_before

city = cities["tetouan-ma"]
row = [o for o in city["overrides"] if o["at_utc"].startswith("1956-07-01")][0]
assert row["offset_before_s"] == 3600 and row["offset_after_s"] == 0
assert row["certainty"] == "estimated"
assert "Mop-up-158" not in row["note"]
row["note"] += (
    " Mop-up-158 (2 Nov 2026): BVPH November-December 1956 OCR search LANDS, "
    "row UNCHANGED. Live browser 16:13-16:25 UTC, publication 1000485, "
    "'Imperio Cherifiano : Boletin Oficial (de la zona norte de Marruecos)'. "
    "METHOD NOTE: the per-issue viewer 'Buscar en el texto' failed for "
    "no. 44 (repeated Hibernate session error, incl. one ERR_EMPTY_RESPONSE "
    "on reload), so the search ran through the site's Advanced Search on "
    "the same OCR index (Texto = term, Titulo = gazette title, Fecha "
    "01/11/1956-31/12/1956); counts are distinct result pages as that "
    "search reports them, and hit classifications are from search "
    "snippets, not page-level inspection (the viewer could not be opened "
    "for that). Issues checked -- every issue BVPH lists for "
    "November-December 1956, each searched (hora/legal/cambio/meridiano/"
    "Greenwich/atraso/adelanto/reloj, plus both-words 'hora oficial' and "
    "'hora legal'; exact-phrase 'hora oficial' and 'hora legal' both 0 "
    "pages across the whole Nov-Dec range): no. 44 (2 Nov, 28 pp.) hora "
    "5 pp. (tender opening/deadline times, exam times/durations), legal "
    "3 pp. ('capacidad legal para contratar'), cambio 1 p. ('cambio de "
    "bolsa libre'), hora+legal 2 pp. (same tender pages, words separate), "
    "rest 0; no. 45 (9 Nov, 24 pp.) all zero; no. 46 (16 Nov, 32 pp.) hora "
    "4 pp. (exam times/durations), legal 2 pp. ('capacidad legal para "
    "contratar'), cambio 1 p. ('cambio de bolsa libre'), rest 0; no. 47 "
    "(23 Nov, 16 pp.) all zero; no. 48 (30 Nov, 24 pp.) hora 1 p. (exam "
    "9:00, 22 Dec) and legal 1 p. ('capacidad legal para contratar'), "
    "hora+oficial 1 p. (words separate), rest 0; no. 49 (7 Dec, 20 pp.) "
    "hora 1 p. (exam 10:00, 12 Jan 1957), rest 0; no. 50 (14 Dec, 28 pp.) "
    "hora 3 pp. (Junta public act 9:00; exam 12:00; exam duration 3h), "
    "legal 2 pp. ('Intervencion Economico-Legal' service name; "
    "'capacidad legal para contratar'), hora+oficial 2 pp. (words "
    "separate), rest 0; no. 51 (21 Dec, 20 pp.) hora 1 p. (exam duration "
    "2h; also the hora+oficial both-words hit, words separate), rest 0; "
    "no. 52 (28 Dec, 28 pp., listing note 'Incluye suplemento', no "
    "separate supplement entry) all zero. NO clock-reversion "
    "disposition, meridian, or Greenwich item in any checked "
    "November-December issue (220 pages total). NO. 39 RE-CONFIRMED "
    "ABSENT: the September listing shows (3) issues only (nos. 36-38), "
    "October (4), so the expected 28 Sep 1956 no. 39 is still unchecked "
    "on BVPH and its print existence elsewhere is unestablished. CAVEAT, "
    "stated plainly: this remains an OCR-search negative, not a "
    "page-by-page visual reading, so a disposition worded with none of "
    "the searched terms (e.g. a bare time) is not excluded. The 1956 "
    "BVPH gazette route is now exhausted at OCR level for July through "
    "December except for the unlisted no. 39; this estimated row stands."
)

new_sources = {
    "src_es_bvph_boznm_1956_11_12": {
        "id": "src_es_bvph_boznm_1956_11_12",
        "title": "Imperio Cherifiano: Boletin Oficial (de la zona norte de Marruecos), November-December 1956 issues nos. 44-52 (2, 9, 16, 23, 30 November; 7, 14, 21, 28 December 1956) (Biblioteca Virtual de Prensa Historica, Ministerio de Cultura)",
        "url": "https://prensahistorica.mcu.es/es/publicaciones/numeros_por_mes.do?idPublicacion=1000485",
        "license": "Public domain -- official government gazette.",
        "attribution": "Biblioteca Virtual de Prensa Historica, Ministerio de Cultura (Spain).",
        "note": "Mop-up-158 (live browser 2 Nov 2026, 16:13-16:25 UTC): November-December 1956 issues OCR-searched via Advanced Search on the site OCR index (per-issue viewer search failed for no. 44 with a Hibernate session error), no clock item (see tetouan-ma 1956-07-01 note). Exact-phrase 'hora oficial'/'hora legal' 0 pages across Nov-Dec. No. 52 incl. supplement per listing note, no separate supplement entry. No. 39 (expected 28 Sep 1956) re-confirmed absent from the listing.",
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

entry = """## [0.199.0] - 2026-11-02

Mop-up-158 (t9b-m4-spanish-protectorate, BVPH November-December 1956 OCR search): the tetouan-ma 1956-07-01 estimated +01 -> +00 row is UNCHANGED (instant, offsets, certainty; note only); 809 cities (+0), 1582 sources (+1), 0 new rows, validate 13/13, merged chain unchanged. HEADLINE: the 1956 BVPH gazette route is now exhausted at OCR level for July through December -- all nine November-December issues searched with no clock item, and the missing no. 39 is re-confirmed absent from the listing rather than searched. Live BVPH 16:13-16:25 UTC, publication 1000485: METHOD NOTE -- the per-issue viewer 'Buscar en el texto' failed for no. 44 (repeated Hibernate session error, incl. one ERR_EMPTY_RESPONSE on reload), so the search ran through the site's Advanced Search on the same OCR index (Texto = term, Titulo = gazette title, Fecha 01/11/1956-31/12/1956); counts are distinct result pages from that search and classifications are from search snippets, not page-level inspection. No. 44 (2 Nov, 28 pp.) hora 5 pp. (tender opening/deadline times, exam times/durations), legal 3 pp. ('capacidad legal para contratar'), cambio 1 p. ('cambio de bolsa libre'), hora+legal 2 pp. (same tender pages, words separate); no. 45 (9 Nov, 24 pp.) all zero; no. 46 (16 Nov, 32 pp.) hora 4 pp. (exam times/durations), legal 2 pp. ('capacidad legal para contratar'), cambio 1 p. ('cambio de bolsa libre'); no. 47 (23 Nov, 16 pp.) all zero; no. 48 (30 Nov, 24 pp.) hora 1 p. (exam 9:00, 22 Dec), legal 1 p. ('capacidad legal para contratar'), hora+oficial 1 p. (words separate); no. 49 (7 Dec, 20 pp.) hora 1 p. (exam 10:00, 12 Jan 1957); no. 50 (14 Dec, 28 pp.) hora 3 pp. (Junta public act 9:00; exam 12:00; exam duration 3h), legal 2 pp. ('Intervencion Economico-Legal' service name; 'capacidad legal para contratar'), hora+oficial 2 pp. (words separate); no. 51 (21 Dec, 20 pp.) hora 1 p. (exam duration 2h; also the hora+oficial both-words hit, words separate); no. 52 (28 Dec, 28 pp., listing note 'Incluye suplemento', no separate supplement entry) all zero. Exact-phrase 'hora oficial' and 'hora legal' both 0 pages across the whole Nov-Dec range; meridiano/Greenwich/atraso/adelanto/reloj zero throughout. 220 pages total, no clock-reversion disposition, meridian, or Greenwich item. NO. 39 RE-CONFIRMED: the September listing shows (3) issues only (nos. 36-38), October (4), so the expected 28 Sep 1956 no. 39 remains unchecked on BVPH and its print existence elsewhere unestablished -- it joins the open list, it does not count as searched. CAVEAT, stated plainly: an OCR-search negative, not a page-by-page visual reading -- a disposition worded with none of the searched terms (e.g. a bare time) is not excluded. Bank item t9b-m4-spanish-protectorate worked, still open (1956 Tetouan day/hour; BVPH-missing no. 39 print holdings; SGG body-level 'heure' isolation for 2300/2301 and full-text OCR of gap issues 2289/2290/2305; BNE Diario de Africa title search once verification passes; Diario via BGAT/Hemeroteca Municipal; Tangier practice test; Ifni tracks; 1918-25 via non-BVPH holdings). No payment, subscription, or sign-in anywhere.
- Findings: hidden_files/mop158-summary.json; encoder: tools/mop158_encode.py.

"""
with open(os.path.join(BASE, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.198.0]"), old[:40]
with open(os.path.join(BASE, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.199.0 prepended")
