"""Mop-up-159 encoder: note-only update to the tetouan-ma 1956-07-01
estimated row recording the BNE Hemeroteca Digital Diario de Africa
retry (blocked, third time) and the BVPH no. 39 print-holdings search
(no copy of no. 39 found anywhere checked).
No offsets, instants, certainty, or city counts change.
Read-modify-write on disk only. Registers 3 new sources
(BNE Hemeroteca access-block record; BNE catalogue record for the
northern-zone gazette; CCBAE/CDMH holdings record) and regenerates
ATTRIBUTIONS.md; prepends CHANGELOG 0.200.0.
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
assert n_reg_before == 1582, n_reg_before

city = cities["tetouan-ma"]
row = [o for o in city["overrides"] if o["at_utc"].startswith("1956-07-01")][0]
assert row["offset_before_s"] == 3600 and row["offset_after_s"] == 0
assert row["certainty"] == "estimated"
assert "Mop-up-159" not in row["note"]
row["note"] += (
    " Mop-up-159 (2 Nov 2026): two legs, no clock disposition anywhere, "
    "row UNCHANGED. (A) BNE Hemeroteca Digital Diario de Africa title "
    "search BLOCKED, not negative -- third consecutive block: live "
    "browser 19:15-19:19 UTC opened the Hemeroteca Digital advanced "
    "search and immediately met the Cloudflare-style 'Verificacion de "
    "Seguridad' page, which did not pass during the attempt, so no "
    "TITLES search was run and no Diario de Africa title record, "
    "digitized years/holdings, July-September 1956 viewability, or "
    "clock-term search could be verified; no sign-in, payment, "
    "subscription, or bypass attempted. (B) BVPH no. 39 (expected 28 "
    "Sep 1956) print holdings elsewhere: NO COPY OF NO. 39 FOUND in "
    "any catalogue checked -- 'no copy found', NOT 'issue never "
    "printed'. BNE catalogue: 'Imperio Cherifiano' 0 records (the "
    "post-April 1956 catalogue title differs); 'Boletin Oficial de "
    "la zona norte de Marruecos' 2 records -- the 1956- Tetuan "
    "weekly beginning 'N. 15 (13 abr. 1956)-', ISSN 1888-1955, OCLC "
    "776694988, Sede Central Sala de Prensa y Revistas Z/1153, "
    "holdings stated only at year level '1956-1957', so it cannot "
    "confirm or exclude no. 39 specifically and shows no digitized "
    "copy link; plus the 1918-1956 predecessor, also Z/1153. CCBAE "
    "record BAB20120022737 is the strongest negative: the Centro "
    "Documental de la Memoria Historica (Salamanca) print copy, "
    "signatura BOL-00148, explicitly comprises 'ano 44:n.15 "
    "(1956:abr.13) - 44:38 (1956:sept.21), ano 44:n.40 (1956:oct.5) - "
    "44:52 (1956:dic.28)' -- jumping no. 38 to no. 40 exactly "
    "mirroring the BVPH gap, room-only consultation; its second "
    "CDMH entry (SI,3246) is a digital reproduction linking to the "
    "BVPH copy, not an independent print copy of no. 39. WorldCat "
    "title search BLOCKED by a 'Verify you are human' dialog, not "
    "bypassed, so no WorldCat holdings were retrieved; the ISSN "
    "Portal page for ISSN 1888-1955 likewise bot-checked, not "
    "bypassed. Biblioteca General y Archivo de Tetuan: no findable "
    "online catalogue located (the Cervantes Tetouan library is a "
    "different institution, not counted), so its holdings remain "
    "unchecked online. Web searches for the exact title + September "
    "1956 and for no. 39 / 28 September found no separate digitized "
    "or print copy of no. 39 in the first pages reviewed. NEXT "
    "CHECKS (none assumed): an issue-level inquiry to BNE about "
    "Z/1153 (whether no. 39 is physically present despite the "
    "year-level record); a direct inquiry to the Biblioteca General "
    "y Archivo de Tetuan / Moroccan national collections; and "
    "whether no. 40 contains a correction, contents note, or "
    "reference explaining a skipped or unissued no. 39. This "
    "estimated row stands."
)

new_sources = {
    "src_es_bne_heme_diario_africa_blocked": {
        "id": "src_es_bne_heme_diario_africa_blocked",
        "title": "Biblioteca Nacional de Espana, Hemeroteca Digital, advanced search (Diario de Africa title search, blocked)",
        "url": "https://hemerotecadigital.bne.es/hd/es/advanced_search",
        "license": "other (research lead; access blocked, no content ingested)",
        "attribution": "Biblioteca Nacional de Espana, Hemeroteca Digital.",
        "note": "Mop-up-159 (live browser 2 Nov 2026, 19:15-19:19 UTC): third consecutive Cloudflare-style 'Verificacion de Seguridad' block on this leg (twice before, plus this retry); the TITLES search for Diario de Africa was not run, so no title record, digitized years, or July-September 1956 viewability is established. No sign-in, payment, subscription, or bypass attempted. Blocked, not negative.",
    },
    "src_es_bne_cat_boznm_1956": {
        "id": "src_es_bne_cat_boznm_1956",
        "title": "Biblioteca Nacional de Espana catalogue record: Boletin oficial de la zona norte de Marruecos, 1956-, Tetuan (ISSN 1888-1955, OCLC 776694988, Z/1153)",
        "url": "https://catalogo.bne.es",
        "license": "catalog record; facts extracted only",
        "attribution": "Biblioteca Nacional de Espana catalogue.",
        "note": "Mop-up-159 (live browser 2 Nov 2026): title search 'Imperio Cherifiano' 0 records; 'Boletin Oficial de la zona norte de Marruecos' returns the 1956- Tetuan weekly beginning 'N. 15 (13 abr. 1956)-', Sede Central Sala de Prensa y Revistas Z/1153, holdings stated only at year level '1956-1957' -- cannot confirm or exclude issue no. 39 (expected 28 Sep 1956) specifically; no digitized copy link shown. Predecessor 'Boletin oficial de la zona de Protectorado Espanol en Marruecos' 1918-1956, also Z/1153.",
    },
    "src_es_ccbae_boznm_1956_holdings": {
        "id": "src_es_ccbae_boznm_1956_holdings",
        "title": "Catalogo Colectivo de la Red de Bibliotecas de los Archivos Estatales (CCBAE) record BAB20120022737: Boletin oficial de la zona norte de Marruecos, 1956 holdings (Centro Documental de la Memoria Historica, Salamanca)",
        "url": "https://www.mcu.es/ccbae/es/consulta/registro.do?control=BAB20120022737",
        "license": "catalog record; facts extracted only",
        "attribution": "Ministerio de Cultura (Spain), Catalogo Colectivo de la Red de Bibliotecas de los Archivos Estatales.",
        "note": "Mop-up-159 (live browser 2 Nov 2026): CDMH print copy signatura BOL-00148 explicitly comprises 'ano 44:n.15 (1956:abr.13) - 44:38 (1956:sept.21), ano 44:n.40 (1956:oct.5) - 44:52 (1956:dic.28)' -- jumps no. 38 (21 Sep 1956) to no. 40 (5 Oct 1956), exactly mirroring the BVPH gap; room-only consultation. Second CDMH entry signatura SI,3246 is a digital reproduction linking to the BVPH copy, not an independent print copy of no. 39. Strongest negative for a separate no. 39 copy; 'no copy found', not 'issue never printed'.",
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

entry = """## [0.200.0] - 2026-11-02

Mop-up-159 (t9b-m4-spanish-protectorate, BNE Diario de Africa retry + BVPH no. 39 holdings search): the tetouan-ma 1956-07-01 estimated +01 -> +00 row is UNCHANGED (instant, offsets, certainty; note only); 809 cities (+0), 1585 sources (+3), 0 new rows, validate 13/13, merged chain unchanged. HEADLINE: no copy of the missing gazette issue no. 39 (expected 28 Sep 1956) was found anywhere checked, and the strongest holding mirrors the BVPH gap exactly -- but 'no copy found' is not 'issue never printed'. Live browser 19:15-19:19 UTC. LEG A BLOCKED, not negative: BNE Hemeroteca Digital advanced search immediately met the Cloudflare-style 'Verificacion de Seguridad' page, which did not pass (third consecutive block for this leg); no TITLES search for Diario de Africa was run, so its title record, digitized years, and July-September 1956 viewability remain unverified; no sign-in, payment, subscription, or bypass attempted. LEG B: BNE catalogue -- 'Imperio Cherifiano' 0 records, while 'Boletin Oficial de la zona norte de Marruecos' gives the 1956- Tetuan weekly from 'N. 15 (13 abr. 1956)-', ISSN 1888-1955, OCLC 776694988, Z/1153, holdings only at year level '1956-1957' (cannot confirm or exclude no. 39 specifically, no digitized link), plus the 1918-1956 predecessor, also Z/1153. CCBAE record BAB20120022737: the Centro Documental de la Memoria Historica (Salamanca) print copy BOL-00148 explicitly runs 'n.15 (1956:abr.13) - 44:38 (1956:sept.21), n.40 (1956:oct.5) - 44:52 (1956:dic.28)' -- no. 38 to no. 40, room-only; its second entry (SI,3246) is a digital reproduction of the BVPH copy, not an independent no. 39. WorldCat title search blocked by a human-verification dialog (not bypassed, no holdings retrieved); ISSN Portal likewise bot-checked. Biblioteca General y Archivo de Tetuan: no findable online catalogue located (Cervantes Tetouan is a different institution, not counted), holdings unchecked online. Web searches found no separate digitized or print copy of no. 39. NEXT CHECKS (not assumed): issue-level inquiry to BNE about Z/1153; direct inquiry to BGAT / Moroccan national collections; whether no. 40 explains a skipped or unissued no. 39. Bank item t9b-m4-spanish-protectorate worked, still open (1956 Tetouan day/hour; no. 39 inquiries; SGG body-level 'heure' isolation for 2300/2301 and full-text OCR of gap issues 2289/2290/2305; BNE Diario de Africa once verification passes; Diario via BGAT/Hemeroteca Municipal; Tangier practice test; Ifni tracks; 1918-25 via non-BVPH holdings). No payment, subscription, or sign-in anywhere.
- Findings: hidden_files/mop159-summary.json; encoder: tools/mop159_encode.py.

"""
with open(os.path.join(BASE, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.199.0]"), old[:40]
with open(os.path.join(BASE, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.200.0 prepended")
