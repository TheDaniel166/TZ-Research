"""Mop-up-157 encoder: note-only update to the tetouan-ma 1956-07-01
estimated row recording the BVPH September-October 1956 OCR search.
No offsets, instants, certainty, or city counts change.
Read-modify-write on disk only. Registers 1 new source
(BVPH September-October 1956 issues) and regenerates ATTRIBUTIONS.md;
prepends CHANGELOG 0.198.0.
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
assert n_reg_before == 1580, n_reg_before

city = cities["tetouan-ma"]
row = [o for o in city["overrides"] if o["at_utc"].startswith("1956-07-01")][0]
assert row["offset_before_s"] == 3600 and row["offset_after_s"] == 0
assert row["certainty"] == "estimated"
assert "Mop-up-157" not in row["note"]
row["note"] += (
    " Mop-up-157 (2 Nov 2026): BVPH September-October 1956 OCR search LANDS, "
    "row UNCHANGED. Live browser 13:14-13:35 UTC, publication 1000485, "
    "'Imperio Cherifiano : Boletin Oficial (de la zona norte de Marruecos)'. "
    "Issues checked -- every issue BVPH lists for September-October 1956, "
    "each OCR-searched (hora/legal/cambio/meridiano/Greenwich/atraso/adelanto/"
    "reloj, plus both-words 'hora oficial' and 'hora legal'; counts are "
    "distinct result pages as the site reports them): no. 36 (7 Sep, 18 pp.) "
    "all zero; no. 37 (14 Sep, 20 pp., incl. supplement) all zero (five terms "
    "observed zero before a transient viewer crash, the rest completed after "
    "reload, all zero); no. 38 (21 Sep, 10 pp.) hora 1 p. (p. 8 maritime "
    "summons, appearance on a working day/hour -- not clock-related), rest 0; "
    "no. 40 (5 Oct, 20 pp.) all zero; no. 41 (12 Oct, 12 pp.) all zero; "
    "no. 42 (19 Oct, 26 pp., incl. supplement) hora 2 pp. (p. 4 exam notice; "
    "p. 24 tender window and office hours -- both not clock-related) and "
    "legal 1 p. (p. 24 tender-form legal representative; the 'hora legal' "
    "both-words hit is that same page, the words occurring separately, not "
    "a time order), rest 0; no. 43 (26 Oct, 18 pp., incl. supplement) all "
    "zero. NO clock-reversion disposition, meridian, or Greenwich item in "
    "any checked September-October issue. NEW GAP, NOT A ZERO: BVPH's 1956 "
    "listing has NO no. 39 -- it goes no. 38 (21 Sep) directly to no. 40 "
    "(5 Oct), September counted as (3), October as (4) -- so the expected "
    "28 Sep 1956 issue no. 39 could not be checked on BVPH, and whether a "
    "print no. 39 exists elsewhere is unestablished. Year-end listing "
    "confirmed: November nos. 44-48 (2/9/16/23/30 Nov), December nos. 49-52 "
    "(7/14/21/28 Dec, no. 52 incl. supplement). Transient BVPH backend "
    "errors (listing-load error; no. 36 copy Hibernate session error, copy "
    "id 1000126929; no. 37 viewer crash) all recovered on reload/retry; no "
    "sign-in, payment, subscription, or verification wall. CAVEAT, stated "
    "plainly: this remains an OCR-search negative, not a page-by-page "
    "visual reading, so a disposition worded with none of the searched "
    "terms (e.g. a bare time) is not excluded. The September-October "
    "gazette route is now exhausted at OCR level except for the unlisted "
    "no. 39; this estimated row stands."
)

new_sources = {
    "src_es_bvph_boznm_1956_09_10": {
        "id": "src_es_bvph_boznm_1956_09_10",
        "title": "Imperio Cherifiano: Boletin Oficial (de la zona norte de Marruecos), September-October 1956 issues nos. 36-38 and 40-43 (7, 14, 21 September; 5, 12, 19, 26 October 1956) (Biblioteca Virtual de Prensa Historica, Ministerio de Cultura)",
        "url": "https://prensahistorica.mcu.es/es/publicaciones/numeros_por_mes.do?idPublicacion=1000485",
        "license": "Public domain -- official government gazette.",
        "attribution": "Biblioteca Virtual de Prensa Historica, Ministerio de Cultura (Spain).",
        "note": "Mop-up-157 (live browser 2 Nov 2026): September-October 1956 issues OCR-searched, no clock item (see tetouan-ma 1956-07-01 note). BVPH listing has NO no. 39 (expected 28 Sep 1956); nos. 36-38 and 40-43 checked, nos. 37/42/43 incl. supplements. No. 36 copy id 1000126929 (seen in a transient error message, recovered on retry); other issue copies accessed via the publication listing, copy ids not recorded this run. Year-end listing confirmed: November nos. 44-48, December nos. 49-52 (no. 52 incl. supplement).",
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

entry = """## [0.198.0] - 2026-11-02

Mop-up-157 (t9b-m4-spanish-protectorate, BVPH September-October 1956 OCR search): the tetouan-ma 1956-07-01 estimated +01 -> +00 row is UNCHANGED (instant, offsets, certainty; note only); 809 cities (+0), 1581 sources (+1), 0 new rows, validate 13/13, merged chain unchanged. HEADLINE: the September-October 1956 gazette route is now exhausted at OCR level, with one new gap rather than a zero -- BVPH's listing contains no issue no. 39 (expected 28 Sep 1956). Live BVPH 13:14-13:35 UTC, publication 1000485: no. 36 (7 Sep) all zero; no. 37 (14 Sep, incl. supplement) all zero; no. 38 (21 Sep) hora 1 p. only (maritime summons, non-clock); no. 40 (5 Oct) all zero; no. 41 (12 Oct) all zero; no. 42 (19 Oct, incl. supplement) hora 2 pp. (exam notice; tender window/office hours) and legal 1 p. (tender-form legal representative; the both-words 'hora legal' hit is that same page, words occurring separately), none clock-related; no. 43 (26 Oct, incl. supplement) all zero. Terms per issue: hora/legal/cambio/meridiano/Greenwich/atraso/adelanto/reloj plus both-words 'hora oficial'/'hora legal'; counts are distinct result pages. No clock-reversion disposition, meridian, or Greenwich item in any checked issue. The listing jumps no. 38 directly to no. 40 (September counted (3), October (4)), so no. 39 is unchecked on BVPH and its print existence elsewhere is unestablished -- it joins the open list, it does not count as searched. Year-end listing confirmed for the next chunk: November nos. 44-48 (2/9/16/23/30 Nov), December nos. 49-52 (7/14/21/28 Dec, no. 52 incl. supplement). Transient BVPH backend errors (listing-load error; no. 36 Hibernate session error; no. 37 viewer crash) all recovered on reload/retry; no sign-in, payment, subscription, or verification wall. CAVEAT, stated plainly: an OCR-search negative, not a page-by-page visual reading -- a disposition worded with none of the searched terms (e.g. a bare time) is not excluded. Bank item t9b-m4-spanish-protectorate worked, still open (1956 Tetouan day/hour; BVPH November-December nos. 44-52; BVPH-missing no. 39 print holdings; SGG body-level 'heure' isolation for 2300/2301 and full-text OCR of gap issues 2289/2290/2305; BNE Diario de Africa title search once verification passes; Diario via BGAT/Hemeroteca Municipal; Tangier practice test; Ifni tracks; 1918-25 via non-BVPH holdings). No payment, subscription, or sign-in anywhere.
- Findings: hidden_files/mop157-summary.json; encoder: tools/mop157_encode.py.

"""
with open(os.path.join(BASE, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.197.0]"), old[:40]
with open(os.path.join(BASE, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.198.0 prepended")
