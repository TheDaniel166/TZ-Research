"""Mop-up-96 encoder (2026-10-25): T6a Ciudad Juarez 2001 zone.

BANK ITEM: "Ciudad Juarez 2001 zone" (T6a Mexico, still open from mop-up-18).
QUESTION: did Ciudad Juarez follow Chihuahua state into the Fox decree's
Primera zona (-6 base, -5 DST) in 2001, or stay on Mountain time (-7 base)?

RESEARCH (2 passes + parent firsthand verification):
- Pass A (decree texts): Fox decree DOF 2001-02-01 read in full; Ley del
  Sistema de Horario DOF 2001-12-29 read in full. Art. 1: Primera = all
  national territory EXCEPT Segunda (BCS, Nayarit, Sinaloa), Tercera (Baja
  California), Cuarta (Sonora). Chihuahua is in none of the excepted zones,
  so the whole state, including the municipality of Juarez (never named
  separately; no border exception, no municipality list, no "frontera"
  mention anywhere in the decree), falls in Primera: -6 base (Art. 3,
  meridian 90), -5 DST first Sunday of May to last Sunday of September
  (Art. 2, meridian 75), changes at 02:00 local (Art. 4).
- Pass B (seed + observance): seed America/Ciudad_Juarez 2001 = seed
  America/Chihuahua 2001 (2001-05-06T09:00Z -7->-6; 2001-09-30T08:00Z
  -6->-7); no Feb/Dec base rows; no US-schedule rows. Mountain/El Paso
  hypothesis REJECTED: no 2001 instrument or report puts Juarez on US DST
  dates (Apr 1 / Oct 28, 2001); the northern-border US-schedule exception
  was created only in January 2010 (DOF 2010-01-06). SCJN invalidation
  (controversias 5/2001, 8/2001) applied to the Distrito Federal only.
  No Juarez-specific 2001 observance evidence (El Diario de Juarez,
  El Paso Times, business/rail/airline notices) was located.
- PARENT FIRSTHAND VERIFICATION (2026-10-25): the DOF decree text was
  re-read directly (Art. 1-4 as above). The Federal Executive's own
  "Explicacion del Decreto publicado en el DOF el 1 de febrero de 2001",
  in the Senate's "Documentos relativos al horario de verano" compilation,
  was ALSO read directly -- and it CONTRADICTS the decree's Art. 1 zone
  list for Chihuahua: it groups "Baja California Sur, Chihuahua, Nayarit
  y Sinaloa, que siempre tendran una hora de diferencia (mas temprano)
  que la Ciudad de Mexico", and its "Mapas para el ano 2001" show
  Chihuahua at 11:00 whenever DF is at 12:00 in every season -- i.e. the
  SEED model (-7 base, -6 DST May-Sep), not the Primera model (-6/-5).
  The decree text is law; the Explicacion is the Executive's own
  contemporaneous implementation guide (practice evidence). The two
  cannot both describe Chihuahua's 2001 clocks.

ADJUDICATION FOR JUAREZ (this chunk only):
- Under BOTH models, Juarez = Chihuahua state: no source differentiates
  Juarez from the state in 2001, under either the decree text or the
  Explicacion (both treat "Chihuahua" as a single unit).
- Encoding NOTHING for Juarez would assert a phantom divergence: the
  database would claim Juarez (-7/-6, seed) differed from Chihuahua City
  (-6/-5, already encoded in mop-up-18) in 2001 -- an assertion with ZERO
  supporting evidence, contradicted by every source's state-unit
  treatment.
- Therefore Juarez MIRRORS the six encoded chihuahua-city 2001 rows.
  Certainty is capped at PROBABLE for all six (not the certain used for
  Chihuahua City's DST rows): the decree-text basis is certain as law,
  but the state-level text-vs-Explicacion contradiction is unresolved
  and no Juarez-specific observance evidence exists. The contradiction
  is flagged in every row note.
- NOT adjudicated here: the state-level contradiction itself. If the
  Explicacion model is established as Chihuahua practice, these Juarez
  rows AND the mop-up-18 chihuahua-city Primera rows must be withdrawn
  together. That is the flagged follow-up (contemporary Chihuahua
  newspapers, CONAE archive, Feb-2001 implementation notices); it must
  not be decided by deleting rows in this chunk on the strength of an
  explanatory guide that contradicts operative decree text.

ENCODED: 6 rows on ciudad-juarez (mirror of chihuahua-city rows).
NEW SOURCE: src_mx_senado_horario_verano_2001 (Senate compilation;
Explicacion + 2001 maps read firsthand by the parent).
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
zones = load("data/zones.json")

before_cities = len(cities)
before_reg = len(reg)
print("cities keys before:", before_cities, "sources before:", before_reg)
assert before_cities == 809, before_cities
assert before_reg == 1478, before_reg
assert "src_mx_dof_2001_fox" in reg
assert "src_mx_ley_sistema_horario_2001" in reg
assert "src_mx_senado_horario_verano_2001" not in reg

entry = cities["ciudad-juarez"]
assert entry["default_zone"] == "America/Ciudad_Juarez"
assert len(entry["overrides"]) == 2, len(entry["overrides"])
assert entry["overrides"][-1]["at_utc"] == "1922-01-01T07:00:00Z"

# Seed sanity: Juarez 2001 rows are exactly the two Mountain-rule rows.
seed_juarez = zones["America/Ciudad_Juarez"]["transitions"]
seed_2001 = [t for t in seed_juarez if t["at_utc"].startswith("2001-")]
assert [t["at_utc"] for t in seed_2001] == [
    "2001-05-06T09:00:00Z",
    "2001-09-30T08:00:00Z",
], seed_2001

FLAG_SHORT = (
    " STATE-LEVEL CONTRADICTION (firsthand-verified 2026-10-25, see the "
    "2001-02-02 row note): the Federal Executive's own Explicacion of this "
    "decree (Senate compilation, src_mx_senado_horario_verano_2001) groups "
    "Chihuahua with BCS/Nayarit/Sinaloa as always one hour behind Mexico "
    "City, and its 2001 maps show Chihuahua at -7/-6 (the seed model), "
    "contradicting the decree's Art. 1 Primera assignment (-6/-5). No "
    "source excepts Juarez from the state treatment under either model; "
    "no Juarez-specific 2001 observance evidence was located. If the "
    "Explicacion model is established as practice, this row and the "
    "mop-up-18 chihuahua-city Primera rows must be withdrawn together "
    "(flagged follow-up, not adjudicated here)."
)
FLAG_FULL = (
    " STATE-LEVEL CONTRADICTION, firsthand-verified by the parent "
    "2026-10-25: the Federal Executive's own 'Explicacion del Decreto "
    "publicado en el Diario Oficial de la Federacion el 1 de febrero de "
    "2001', reproduced in the Senate's 'Documentos relativos al horario "
    "de verano' compilation (src_mx_senado_horario_verano_2001), states "
    "'Baja California Sur, Chihuahua, Nayarit y Sinaloa, que siempre "
    "tendran una hora de diferencia (mas temprano) que la Ciudad de "
    "Mexico', and its 'Mapas para el ano 2001' show Chihuahua at 11:00 "
    "whenever the D.F. is at 12:00 in every season -- winter (D.F. -6, "
    "Chihuahua -7), Apr 1-May 5 (D.F. -6, Chihuahua -7), May 6-Sep 29 "
    "(D.F. -5, Chihuahua -6), Sep 30-Oct 27 (D.F. -6, Chihuahua -7) -- "
    "i.e. the SEED model (-7 base, -6 DST), directly contradicting the "
    "decree's Art. 1 zone list, under which Chihuahua (in none of the "
    "excepted Segunda/Tercera/Cuarta zones) is Primera (-6 base, -5 "
    "DST). The decree text is law; the Explicacion is the Executive's "
    "own contemporaneous implementation guide (practice evidence). "
    "Neither document differentiates Juarez from Chihuahua state, and "
    "no Juarez-specific 2001 observance evidence (El Diario de Juarez, "
    "El Paso Times, business/rail/airline notices) was located in either "
    "pass. Encoding nothing for Juarez would assert a phantom "
    "Juarez-vs-Chihuahua-City divergence with zero supporting evidence, "
    "so Juarez mirrors the encoded chihuahua-city rows. If the "
    "Explicacion model is established as Chihuahua practice, this row "
    "and the mop-up-18 chihuahua-city Primera rows must be withdrawn "
    "together; that state-level adjudication is the flagged follow-up "
    "(contemporary Chihuahua newspapers, CONAE archive, Feb-2001 "
    "implementation notices) and is NOT decided in this chunk."
)

rows = [
    {
        "at_utc": "2001-02-02T07:00:00Z",
        "offset_before_s": -25200,
        "offset_after_s": -21600,
        "abbr_before": "MST",
        "abbr_after": "CST",
        "kind": "decree",
        "source": "src_mx_dof_2001_fox",
        "certainty": "probable",
        "note": (
            "Mop-up-96 (T6a Ciudad Juarez 2001 zone), 2026-10-25: mirror "
            "of the encoded chihuahua-city row. Fox decree (DOF "
            "2001-02-01), Art. 1: Primera comprises all national "
            "territory except Segunda (Baja California Sur, Nayarit, "
            "Sinaloa), Tercera (Baja California) and Cuarta (Sonora); "
            "Chihuahua is in none of the excepted zones, so the whole "
            "state including the municipality of Juarez (never named "
            "separately; no border exception anywhere in the decree) "
            "falls in Primera. Art. 3: Primera outside DST = meridian "
            "90 (-6). Transitorio Primero: in force the day after "
            "publication = 2001-02-02; hour not stated in the decree, "
            "inferred 00:00 local (-7) as in the chihuahua-city row. "
            "Certainty capped at probable: the boundary hour is "
            "inferred, the state-level decree-vs-Explicacion "
            "contradiction is unresolved, and no Juarez-specific "
            "observance evidence exists." + FLAG_FULL
        ),
    },
    {
        "at_utc": "2001-05-06T08:00:00Z",
        "offset_before_s": -21600,
        "offset_after_s": -18000,
        "abbr_before": "CST",
        "abbr_after": "CDT",
        "kind": "dst",
        "source": "src_mx_dof_2001_fox",
        "certainty": "probable",
        "note": (
            "Mop-up-96: mirror of the encoded chihuahua-city row. Fox "
            "decree (DOF 2001-02-01), Arts. 2 + 4: Primera, first Sunday "
            "of May 2001 (May 6) at 02:00 local (meridian 90) -> "
            "meridian 75 (-5). Abbreviations are conventional labels; "
            "the decree names meridians only. Certainty probable, not "
            "certain as in the chihuahua-city row, because of the "
            "unresolved state-level contradiction (see the 2001-02-02 "
            "row note) and the absence of Juarez-specific observance "
            "evidence." + FLAG_SHORT
        ),
    },
    {
        "at_utc": "2001-05-06T09:00:00Z",
        "offset_before_s": -18000,
        "offset_after_s": -18000,
        "abbr_before": "CDT",
        "abbr_after": "CDT",
        "kind": "dst",
        "source": "src_mx_dof_2001_fox",
        "certainty": "probable",
        "note": (
            "Mop-up-96: no-op cancelling the seed's 2001-05-06T09:00:00Z "
            "-7->-6 MST->MDT row at this instant. The seed row assumes "
            "a -7 base; under the Primera reading Juarez was already "
            "at -6 base, so the real spring-forward is the 08:00Z row "
            "above. Probable: shares the Primera model's unresolved "
            "state-level contradiction (see the 2001-02-02 row note)."
            + FLAG_SHORT
        ),
    },
    {
        "at_utc": "2001-09-30T07:00:00Z",
        "offset_before_s": -18000,
        "offset_after_s": -21600,
        "abbr_before": "CDT",
        "abbr_after": "CST",
        "kind": "standard",
        "source": "src_mx_dof_2001_fox",
        "certainty": "probable",
        "note": (
            "Mop-up-96: mirror of the encoded chihuahua-city row. Fox "
            "decree (DOF 2001-02-01), Arts. 2 + 4: Primera, last Sunday "
            "of September 2001 (Sep 30) at 02:00 local (meridian 75) -> "
            "meridian 90 (-6). Certainty probable for the same reasons "
            "as the 2001-05-06 row (see the 2001-02-02 row note)."
            + FLAG_SHORT
        ),
    },
    {
        "at_utc": "2001-09-30T08:00:00Z",
        "offset_before_s": -21600,
        "offset_after_s": -21600,
        "abbr_before": "CST",
        "abbr_after": "CST",
        "kind": "standard",
        "source": "src_mx_dof_2001_fox",
        "certainty": "probable",
        "note": (
            "Mop-up-96: no-op cancelling the seed's 2001-09-30T08:00:00Z "
            "-6->-7 MDT->MST row at this instant. Superseded by the "
            "07:00Z fall-back above. Probable: shares the Primera "
            "model's unresolved state-level contradiction (see the "
            "2001-02-02 row note)." + FLAG_SHORT
        ),
    },
    {
        "at_utc": "2001-12-30T06:00:00Z",
        "offset_before_s": -21600,
        "offset_after_s": -25200,
        "abbr_before": "CST",
        "abbr_after": "MST",
        "kind": "decree",
        "source": "src_mx_ley_sistema_horario_2001",
        "certainty": "probable",
        "note": (
            "Mop-up-96: mirror of the encoded chihuahua-city row. Ley "
            "del Sistema de Horario (DOF 2001-12-29), Art. 3: Chihuahua "
            "in Zona Pacifico (meridian 105, -7); the only "
            "municipality-level exception named is Bahia de Banderas "
            "(Nayarit); Juarez is not named and no border exception "
            "appears in the law. Transitorio Primero: in force the day "
            "after publication = 2001-12-30; hour not stated, inferred "
            "00:00 local (-6) as in the chihuahua-city row. Returns "
            "Juarez to -7 base; the seed's 2002+ rows (-7 base, Mexico "
            "rules) then apply unchanged. Probable: hour inferred, "
            "and the Primera interval it closes carries the unresolved "
            "state-level contradiction (see the 2001-02-02 row note)."
            + FLAG_SHORT
        ),
    },
]

entry["overrides"].extend(rows)

# Merged-chain check for ciudad-juarez: seed rows + overrides, override
# replaces same-instant seed row; every offset_before must equal the
# previous entry's offset_after.
merged = {}
for t in seed_juarez:
    merged[t["at_utc"]] = (t["offset_before_s"], t["offset_after_s"])
for r in entry["overrides"]:
    merged[r["at_utc"]] = (r["offset_before_s"], r["offset_after_s"])
prev_after = None
for at in sorted(merged):
    b, a = merged[at]
    if b is not None and prev_after is not None:
        assert b == prev_after, (at, b, prev_after)
    if a is not None:
        prev_after = a
print("ciudad-juarez merged chain: continuous, 0 breaks")

# New registry source: Senate compilation (Explicacion + 2001 maps).
reg["src_mx_senado_horario_verano_2001"] = {
    "id": "src_mx_senado_horario_verano_2001",
    "title": "Documentos relativos al horario de verano (Instituto de Investigaciones Legislativas del Senado de la Republica)",
    "url": "http://bibliodigitalibd.senado.gob.mx/bitstream/handle/123456789/1733/Horario_Verano.pdf?sequence=1&",
    "license": "PD-MX (government publication)",
    "attribution": "Instituto de Investigaciones Legislativas del Senado de la Republica (public domain, government publication)",
    "note": (
        "Senate compilation of Federal Executive / DF DST decrees 1996-2001 "
        "plus the Federal Executive's 'Explicacion del Decreto publicado en "
        "el DOF el 1 de febrero de 2001' and its 'Mapas para el ano 2001'. "
        "Explicacion groups 'Baja California Sur, Chihuahua, Nayarit y "
        "Sinaloa, que siempre tendran una hora de diferencia (mas temprano) "
        "que la Ciudad de Mexico'; the 2001 maps show Chihuahua at 11:00 "
        "whenever the D.F. is at 12:00 in every season (-7/-6, the seed "
        "model), DIRECTLY CONTRADICTING the decree's Art. 1 Primera "
        "assignment for Chihuahua (-6/-5). Read firsthand by the parent "
        "2026-10-25 (Explicacion + maps section). Cited in mop-up-96 "
        "Juarez row notes as the practice-side evidence of the unresolved "
        "state-level contradiction; it does NOT differentiate Juarez from "
        "Chihuahua state."
    ),
}

dump("data/cities.json", cities)
dump("sources/registry.json", reg)

cities2 = load("data/cities.json")
reg2 = load("sources/registry.json")
print("cities keys after:", len(cities2), "sources after:", len(reg2))
assert len(cities2) == 809
assert len(reg2) == 1479
assert len(cities2["ciudad-juarez"]["overrides"]) == 8

sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata

compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
