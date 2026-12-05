#!/usr/bin/env python3
"""Mop-up-97: Chihuahua-state 2001 adjudication (decree vs Explicacion).

Outcome: decree model RETAINED (not withdrawn). Law side strengthened by
SCJN CC 5/2001; practice side leans seed model but on second-hand evidence
only, so practice is NOT established. Consequence: no model-dependent 2001
row may stay 'certain' -> demote chihuahua's 4 certain 2001 rows to probable,
enrich all 12 chihuahua/ciudad-juarez 2001 row notes, register 2 sources.
0 new rows, 0 rows deleted. Read-modify-write only; city count must not drop.
"""
import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(rel):
    with open(os.path.join(DB, rel), encoding="utf-8") as f:
        return json.load(f)


def dump(rel, obj):
    with open(os.path.join(DB, rel), "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.write("\n")


cities = load("data/cities.json")
reg = load("sources/registry.json")
before_cities = len(cities)
before_sources = len(reg)

# --- new sources (both PD-MX government edicts/records) ---
new_sources = {
    "src_scjn_cc_5_2001": {
        "id": "src_scjn_cc_5_2001",
        "title": "Controversia Constitucional 5/2001, Considerando Decimo (DOF 2001-09-19)",
        "url": "https://dof.gob.mx/nota_detalle_popup.php?codigo=761091",
        "license": "PD-MX (edict of government)",
        "attribution": "Suprema Corte de Justicia de la Nacion / Diario Oficial de la Federacion (public domain, edict of government)",
        "note": "Mop-up-97: the Court's exception list for the 2001-09-30 75->90 change is BC, BCS, Nayarit and Sonora only -- Chihuahua is NOT excepted, i.e. the Court reads Chihuahua as a decree-model (Primera -6/-5) changer. Invalidity DF-only, prospective from 02:00 on 2001-09-30, so the Fox decree remained the law in force for Chihuahua through the May-Sep DST period.",
    },
    "src_camara_dictamen_horario_20011230": {
        "id": "src_camara_dictamen_horario_20011230",
        "title": "Sesion extraordinaria LVIII Legislatura, 30 de diciembre de 2001: dictamen del decreto de horario estacional (Cronica Parlamentaria)",
        "url": "https://cronica.diputados.gob.mx/Estenografia/LVIII/2do/2extra1/dic/20011230.html",
        "license": "PD-MX (edict of government)",
        "attribution": "Camara de Diputados, Cronica Parlamentaria (public domain, edict of government)",
        "note": "Mop-up-97, read firsthand: the 30 Dec 2001 dictamen proposes 'Primero: Estados de Baja California Sur, Chihuahua, Nayarit y Sinaloa, sujetos al meridiano 105 por ubicacion y 90 por horario estacional' -- i.e. Chihuahua at -7 base / -6 DST, the seed model, matching the Explicacion grouping. PROSPECTIVE (it accompanies the new Ley del Sistema de Horario regime, in force 2001-12-30); corroborates the legislature's understanding, not Feb-Sep 2001 practice.",
    },
}
for sid, src in new_sources.items():
    assert sid not in reg, f"source already exists: {sid}"
    reg[sid] = src

ADJ = (
    " Mop-up-97 adjudication (2026-10-26, 3 research passes): decree model RETAINED, "
    "not withdrawn. Law side strengthened: SCJN CC 5/2001 (DOF 2001-09-19, Cons. Decimo) "
    "excepts only BC/BCS/Nayarit/Sonora from the 2001-09-30 75->90 change, reading Chihuahua "
    "as a decree-model changer; invalidity DF-only. Practice side leans seed model but on "
    "SECOND-HAND evidence only (Norgaard/Eggert tz-list reports Mar-Apr 2001: America/Chihuahua "
    "held -7, no Apr-1 change; CONAE Feb-2001 page reported as showing Chihuahua on US rules) "
    "plus negative evidence (no Dec-30 change report found); no Chihuahua newspaper item located "
    "for any 2001 date, so practice is NOT established. Explicacion characterized as a stale "
    "carryover of the 1997 decree grouping (BCS/Chihuahua/Nayarit/Sinaloa), non-normative. "
    "Sister-state test non-discriminating (all other states identical under both models). "
    "Certainty therefore capped at probable for every model-dependent row. Open: Chihuahua press "
    "Feb/May/Sep/Dec 2001; CONAE Feb-2001 page via web archive; alleged DOF 2001-02-02 fe de "
    "erratas (secondary attestation only, unretrieved)."
)

demoted = 0
enriched = 0
for city in ("chihuahua", "ciudad-juarez"):
    entry = cities[city]
    for o in entry.get("overrides", []):
        if "2001" not in o.get("at_utc", ""):
            continue
        if o.get("certainty") == "certain":
            o["certainty"] = "probable"
            demoted += 1
        note = o.get("note", "")
        if "Mop-up-97 adjudication" not in note:
            o["note"] = note + ADJ
            enriched += 1

print("demoted certain->probable:", demoted)
print("notes enriched:", enriched)
assert demoted == 4, demoted
assert enriched == 12, enriched

dump("sources/registry.json", reg)
dump("data/cities.json", cities)

cities2 = load("data/cities.json")
reg2 = load("sources/registry.json")
print("cities before/after:", before_cities, len(cities2))
print("sources before/after:", before_sources, len(reg2))
assert len(cities2) == before_cities, "CITY COUNT CHANGED"
assert len(reg2) == before_sources + 2

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile)
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata

compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry
entry = """## [0.138.0] - 2026-10-26

Mop-up-97 (ninety-seventh small-town/uncertainty gap-filling chunk; Chihuahua-state 2001 adjudication, the open contradiction from mop-up-96) via coordinator + 3 research passes + parent firsthand verification, all primary/PD/facts-only. 809 cities (+0), 1481 sources (+2), 0 new rows, 0 rows deleted, validate 13/13, 0 merged-chain breaks. VERDICT: the decree model is RETAINED, not withdrawn — but no model-dependent 2001 row may stay certain. Law side strengthened: SCJN Controversia Constitucional 5/2001 (DOF 2001-09-19, Considerando Decimo) excepts only Baja California, Baja California Sur, Nayarit and Sonora from the 2001-09-30 75°→90° change — Chihuahua is NOT excepted, i.e. the Court itself reads Chihuahua as a decree-model (Primera −6/−5) changer, and the invalidity was DF-only and prospective from 02:00 on 30 Sep 2001, so the Fox decree remained the law in force for Chihuahua through the whole May–Sep DST period. Practice side leans the seed model but on SECOND-HAND evidence only: Norgaard/Eggert tz-list reports (Mar–Apr 2001) that America/Chihuahua held −7 with no Apr-1 change, and the CONAE Feb-2001 page reported as showing Chihuahua still on US rules — the mailing list is a research lead, not a primary — plus negative evidence (no Dec-30 change report found anywhere); no Chihuahua newspaper item was located for any 2001 date, so practice is NOT established. Explicación characterized as a stale carryover of the 1997 decree grouping (BCS/Chihuahua/Nayarit/Sinaloa), non-normative and descriptive. Sister-state comparison test is non-discriminating by construction (every state except Chihuahua predicts identical 2001 clocks under both models). Parent firsthand: the Cámara's 30 Dec 2001 dictamen groups Chihuahua with BCS/Nayarit/Sinaloa at meridian 105 base / 90 DST (prospective, post-Ley framing — corroborates the legislature's understanding, not Feb–Sep practice); no DOF 2001-02-02 fe de erratas surfaced in open search. ENCODED: 4 certainty demotions certain→probable (chihuahua 2001-05-06 spring, 2001-05-06 no-op, 2001-09-30 fall, 2001-09-30 no-op) + adjudication note appended to all 12 chihuahua/ciudad-juarez 2001 rows; 2 new PD-MX sources (SCJN CC 5/2001; Cámara dictamen 2001-12-30). Still open: Chihuahua press Feb/May/Sep/Dec 2001 (El Heraldo/El Diario behind paywall-or-no-archive; El Paso Times 2001 behind newspapers.com/ProQuest, not accessed); CONAE Feb-2001 page via web archive (live-browser lead); alleged DOF 2001-02-02 fe de erratas (secondary attestation only, unretrieved — if real and it moves Chihuahua, it settles the legal question outright).
- Findings: hidden_files/mop97-A/B/C-findings.json, mop97-summary.json; encoder: tools/mop97_encode.py. Bank item T6a-Chihuahua-2001-adjudication worked, still open as a practice question.

"""
with open(os.path.join(DB, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG prepended")
