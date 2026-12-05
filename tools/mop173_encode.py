#!/usr/bin/env python3
"""Mop-up-173: t9b-m4 Spanish protectorate, Tetuan 1918-1925 dispositions.

Three research legs, all findings-only (hidden_files/mop173-{A,B,C}-findings.json).
NO new rows written -- deliberately: Tetuan 1918-1925 practice remains
UNDECIDED, and writing peninsular-template rows would assert a regime
the evidence does not establish (same discipline as the mop-up-161
Tangier precedent).

LEG A (peninsular decrees 1918-1925): Spain observed summer time in
only three of the eight years -- 1918 (RD 3 Apr 1918, Gaceta 4 Apr,
advance 15 Apr 23:00, restore 6 Oct), 1919 (RD 28 Mar 1919, Gaceta
29 Mar, advance 6 Apr 23:00, restore 6 Oct), 1924 (RD 7 Apr 1924,
Gaceta 8 Apr, advance 16 Apr 23:00, restore 4 Oct). No peninsular DST
in 1920, 1921, 1922, 1923 or 1925 (1925 an explicit exception inside
the 1924-29 run, per Planesas + the 1926 decree's predecessor list).
CRITICAL LIMIT: none of the three decrees mentions Morocco, the
protectorate, the plazas or the Canaries in its operative text --
they order "la hora legal" through peninsular ministries/civil
governors, and Madrid legislated time territory-by-territory (separate
1922 Canary decree). Scope-silent, not scope-excluding.

LEG B (BVPH early BOZP): publication 1000483 (Madrid, Boletin oficial
de la zona de Protectorado espanol en Marruecos, ISSN 1888-8100) is
the 1926 dahir's gazette, but its BVPH digitization runs 1925-1956
ONLY. 1918-1924 issues exist bibliographically (run from Ano VI no. 23,
10 Dec 1918, the title-change issue) but are NOT in BVPH, and no
separate BVPH publication for the predecessor title (Boletin Oficial
de la Zona de Influencia, from 10 Apr 1913) was found. Within the
digitized run, 1925 is only a PARTIAL negative (10 Apr 1925 no. 7
searched clean; 25 Apr 1925 no. 8 pp. 41/53 unresolved; May/Sep/Oct
1925 unchecked). This leg's own BVPH fetch was rate-limited (HTTP 429,
2026-11-04), so the 1925 completion needs a live-browser retry after
the limit clears. 1918-1924 are BLOCKED/UNCHECKABLE via BVPH, not
clean negatives -- the route forward is physical holdings (AGA, BNE,
CDMH, Tetuan hemeroteca). The 1926 dahir's snippet text shows no
prior-practice language, but its full text has never been read.

LEG C (seed cross-check + press): Africa/Casablanca seed has exactly
ONE row in 1913-1926 (the 1913-10-26 LMT->+00 transition) -- NO 1918
row at all, although the French-zone 1918 DST dahir (BO 290) is
established. So the seed itself omits the French 1918 pair, and Tetuan
needs NO no-op rows against the seed; the question is purely about
positive rows (peninsular-template 1918/1919/1924, French-template
May-Jul 1918 only, or none). Press leg negative with a correction:
Diario de Africa (Tetuan) did not exist until 1 Dec 1945; the era
Tetuan daily was Marruecos, for which no searchable digitization was
confirmed. Also flagged: the Africa/Ceuta seed's 1918 pair (6 May /
7 Oct) does NOT match the peninsular decree dates (15 Apr / 6 Oct)
and has no 1919 pair, so Ceuta seed rows cannot be used naively as a
Tetuan template.

3 new sources (the three firsthand contemporary reprints); 0 new
cities; 0 new rows; 1 note updated (tetouan-ma 1913 row). Cities 809
(+0), sources 1592 -> 1595. Read-modify-write only.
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
assert len(reg) == 1592, len(reg)

new_sources = {
    "src_es_bop_toledo_19180413": {
        "id": "src_es_bop_toledo_19180413",
        "title": "Boletin Oficial Extraordinario de Toledo, 13 April 1918 (reproducing the Ministerio de la Gobernacion circular on Real Decreto 3 April 1918)",
        "url": "https://bibliotecadigital.diputoledo.es/pandora/pdf.raw?query=id:0000033714&page=1&lang=es&view=general",
        "license": "Spanish official bulletin -- edict of government, public domain (Diputacion de Toledo digital library copy)",
        "attribution": "Diputacion Provincial de Toledo, Biblioteca Digital",
        "note": "Mop-up-173 Leg A (firsthand contemporary official reprint): reproduces the Gobernacion circular of 11-12 April 1918 ordering the Real Decreto 3 April 1918 advance -- clocks +60 min on 15 April 1918 at 23:00, restoration 6 October. Operative text only; the Gaceta original's preamble was not read, so no territorial clause beyond the operative article can be excluded from this source alone. Cited for the peninsular 1918 calendar only; it neither includes nor excludes the Spanish protectorate zone, and NO Tetuan row is derived from it.",
    },
    "src_es_bop_zamora_19190405": {
        "id": "src_es_bop_zamora_19190405",
        "title": "Boletin Oficial de Zamora, 5 April 1919 (reproducing the Gobernacion circular on Real Decreto 28 March 1919)",
        "url": "https://archive.org/download/BoletinOficialZamora_19190405/BoletinOficialZamora_19190405_text.pdf",
        "license": "Spanish official bulletin -- edict of government, public domain (Internet Archive copy of the provincial bulletin)",
        "attribution": "Boletin Oficial de la Provincia de Zamora",
        "note": "Mop-up-173 Leg A (firsthand contemporary official reprint): reproduces the Gobernacion telegram/circular citing 'Real decreto del 28, sobre adelanto de hora' (Gaceta 29 March 1919) and stating the advance on 6 April 1919 at 23:00. Cited for the peninsular 1919 calendar only; no territorial clause mentioning the protectorate was found in the material consulted, and NO Tetuan row is derived from it.",
    },
    "src_es_domg_19240409": {
        "id": "src_es_domg_19240409",
        "title": "Diario Oficial del Ministerio de la Guerra, num. 83, 9 April 1924 (reproducing Real Decreto 7 April 1924 'De la Gaceta')",
        "url": "https://bibliotecavirtual.defensa.gob.es/BVMDefensa/es/catalogo_imagenes/grupo.do?path=12641",
        "license": "Spanish official bulletin -- edict of government, public domain (Biblioteca Virtual de Defensa copy)",
        "attribution": "Ministerio de Defensa, Biblioteca Virtual",
        "note": "Mop-up-173 Leg A (firsthand reprint of the Gaceta text): Art. 1 orders the advance of 'la hora legal' by 60 minutes on 16 April 1924 at 23:00; restoration by Real Orden 25 September 1924 (Gaceta 25 September 1924) to the first Saturday of October (4 October). Exposition OCR-garbled in places, articles legible. Cited for the peninsular 1924 calendar only; no protectorate mention in the operative articles read, and NO Tetuan row is derived from it.",
    },
}
for k, v in new_sources.items():
    assert k not in reg, k
    reg[k] = v

with open(reg_path, "w", encoding="utf-8") as f:
    json.dump(reg, f, indent=2, ensure_ascii=False)
    f.write("\n")

# Note-only update on the tetouan-ma 1913 anchor row.
tet = cities["tetouan-ma"]
anchor = None
for row in tet["overrides"]:
    if row["at_utc"] == "1913-10-26T00:30:20Z":
        anchor = row
        break
assert anchor is not None
addendum = (
    " [Mop-up-173, 2026-11-04: Tetuan 1918-1925 practice still UNDECIDED -- "
    "no rows written. Peninsular Spain had DST only in 1918 (RD 3 Apr 1918: "
    "15 Apr 23:00 -> 6 Oct), 1919 (RD 28 Mar 1919: 6 Apr 23:00 -> 6 Oct) and "
    "1924 (RD 7 Apr 1924: 16 Apr 23:00 -> 4 Oct), none in 1920-23 or 1925 "
    "(src_es_planesas_2013 + the three firsthand reprints registered this "
    "run), but none of the three decrees mentions the protectorate in its "
    "operative text, so they neither include nor exclude Tetuan. The "
    "protectorate gazette (BVPH 1000483) is digitized only from 1925 "
    "(src_es_bvph_bozp); 1925 itself is only a partial negative (10 Apr "
    "1925 no. 7 clean; 25 Apr 1925 no. 8 pp. 41/53 and May/Sep/Oct 1925 "
    "unchecked; BVPH rate-limited 2026-11-04), and 1918-1924 are uncheckable "
    "via BVPH -- physical holdings (AGA, BNE, CDMH, Tetuan hemeroteca) are "
    "the remaining route. The Africa/Casablanca seed itself has no 1918 row "
    "(it omits even the French-zone 1918 DST pair), so no no-op rows are "
    "owed against the seed; the question is purely about positive rows. "
    "Era Tetuan daily Marruecos has no confirmed searchable digitization "
    "(Diario de Africa began only 1 Dec 1945).]"
)
assert "Mop-up-173" not in anchor["note"]
anchor["note"] = anchor["note"] + addendum

with open(cities_path, "w", encoding="utf-8") as f:
    json.dump(cities, f, indent=2, ensure_ascii=False)
    f.write("\n")

with open(cities_path, encoding="utf-8") as f:
    cities2 = json.load(f)
n_after = len(cities2) - (1 if "_note" in cities2 else 0)
assert n_after == n_before, (n_before, n_after)
with open(reg_path, encoding="utf-8") as f:
    reg2 = json.load(f)
assert len(reg2) == 1595, len(reg2)
print(f"cities {n_before} -> {n_after}; registry 1592 -> {len(reg2)}; 0 new rows; tetouan-ma 1913 note updated")

# Regenerate ATTRIBUTIONS.md (attributions only -- no zone recompile).
sys.path.insert(0, os.path.join(BASE, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(BASE)
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.214.0] - 2026-11-04

Mop-up-173 (t9b-m4-spanish-protectorate, Tetuan 1918-1925 dispositions): NO rows written -- deliberately, on the mop-up-161 Tangier precedent: Tetuan's 1918-1925 practice is UNDECIDED, and writing peninsular-template rows would assert a regime the evidence does not establish. 809 cities (+0), 1595 sources (+3), 0 new rows, validate 13/13, merged chain unchanged. HEADLINE: the peninsular calendar for 1918-1925 is now pinned from firsthand sources, but it decides nothing about Tetuan, and the gazette route for 1918-1924 is closed as a digitization gap, not a negative. LEG A (peninsular decrees): Spain observed summer time in only three of the eight years -- 1918 (Real Decreto 3 April 1918, Gaceta 4 April, advance 15 April 23:00, restore 6 October; BOP Toledo Extraordinario 13 April 1918 + BOP Girona 14 April 1918 reprints of the Gobernacion circular read firsthand), 1919 (Real Decreto 28 March 1919, Gaceta 29 March, advance 6 April 23:00, restore 6 October; BOP Zamora 5 April 1919 reprint read firsthand), 1924 (Real Decreto 7 April 1924, Gaceta 8 April, advance 16 April 23:00, restore 4 October; Diario Oficial del Ministerio de la Guerra num. 83, 9 April 1924, Arts. 1-3 read firsthand 'De la Gaceta'). No peninsular DST in 1920, 1921, 1922, 1923 or 1925 (1925 an explicit exception inside the 1924-29 run, per Planesas IGN 2013 + the 1926 decree's predecessor list of 1918/1919/1924 only; the 1922 decree is a Canary standard-time decree, not DST). LIMIT, stated plainly: none of the three decrees mentions Morocco, the protectorate, the plazas or the Canaries in its operative text -- they order 'la hora legal' through peninsular ministries and civil governors, and Madrid legislated time territory-by-territory -- so the decrees are scope-silent, not scope-excluding, and no Tetuan row follows from them. LEG B (BVPH early BOZP): publication 1000483 (Madrid, Boletin oficial de la zona de Protectorado espanol en Marruecos, ISSN 1888-8100) is the 1926 dahir's gazette, but its BVPH digitization runs 1925-1956 ONLY; 1918-1924 issues exist bibliographically (run from Ano VI no. 23, 10 Dec 1918, the title-change issue from the 1913 'Zona de Influencia' title) but are NOT in BVPH, and no separate BVPH publication for the predecessor title was found. Within the digitized run, 1925 is only a PARTIAL negative (10 April 1925 no. 7 searched clean; 25 April 1925 no. 8 pp. 41/53 unresolved; May/Sep/Oct 1925 unchecked), and this leg's own BVPH fetch was rate-limited (HTTP 429, 2026-11-04). So 1918-1924 are BLOCKED/UNCHECKABLE via BVPH, not clean negatives; the remaining route is physical holdings (AGA, BNE, CDMH, Tetuan hemeroteca). The 1926 dahir's snippet text shows no prior-practice language, but its full text has never been read. LEG C (seed cross-check + press): the Africa/Casablanca seed has exactly ONE row in 1913-1926 (the 1913-10-26 LMT->+00 transition) and NO 1918 row at all, although the French-zone 1918 DST dahir (BO 290) is established -- so the seed itself omits the French 1918 pair, and Tetuan owes NO no-op rows against the seed; the question is purely about positive rows (peninsular-template 1918/1919/1924, French-template May-July 1918 only, or none). Press leg negative with a correction: Diario de Africa (Tetuan) did not exist until 1 December 1945; the era Tetuan daily was Marruecos, for which no searchable digitization was confirmed. Also flagged, not encoded: the Africa/Ceuta seed's 1918 pair (6 May / 7 Oct) does NOT match the peninsular decree dates (15 April / 6 October) and has no 1919 pair, so Ceuta seed rows cannot be used naively as a Tetuan template. NOTE-ONLY change: tetouan-ma's 1913 anchor-row note now records this status. Bank item t9b-m4-spanish-protectorate worked, still open (Tetuan 1956 exact day/hour; BNE Diario de Africa once verification passes; Tangier GPA page-image confirmation; BVPH no. 39 inquiries; Ifni regime 1934-1969; Tetuan 1918-1925 -- next routes: BVPH 1925 completion via live browser after the 429 clears, then physical holdings for 1918-1924, plus a full-text read of the 1926 dahir).
- Findings: hidden_files/mop173-{A,B,C}-findings.json + hidden_files/mop173-summary.json; encoder: tools/mop173_encode.py.

"""
with open(os.path.join(BASE, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.213.0]"), old[:40]
with open(os.path.join(BASE, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.214.0 prepended")
