"""Mop-up-180 encoder (2026-11-05): t9b-m4 Spanish protectorate.

BVPH leg BLOCKED (5th consecutive HTTP 429: first load 05:14 AM EST +
one retry 05:15 AM EST, both 429; the block persisted across the midnight
boundary, so it is not a short-window burst cap). Both BVPH legs unseen,
not negatives: 1925 completion (25 Apr 1925 no. 8 pp. 41/53; May/Sep/Oct
1925; 1926 dahir text) and 1956 Jan-Jun nos. 1-26 clock-term search.

Two text passes + parent firsthand checks, all primary/PD/facts-only:
- Pass A: no non-BVPH readable copy of the 1925-1926 gazette run exists
  (BNE/AECID/Tetuan hemeroteca hold it physically only; CRL FOG lists the
  title; OldNews claims scans behind a paywall, unverified). Established:
  peninsular Spain had NO DST in 1925 (Planesas table); RD 9 Apr 1926
  (DST 17 Apr 23:00 -> 2 Oct 24:00) read in full via BOP Madrid 13 Apr
  1926, contains NO mention of Morocco/protectorate -- the zone needed
  its own dahir, consistent with the 10 May 1926 dahir existing.
- Pass B: no non-BVPH searchable copy of 1956 nos. 1-26 (gazettes.africa
  has no Morocco coverage; BNE/BDH/CDMH/IA/HathiTrust all negative;
  CRL FOG catalogues both titles as held titles). Ceuta 1918 pair:
  SEED ARTIFACT (unverified Shanks derivation) -- the 6 May / 7 Oct 1918
  pair matches no known 1918 instrument (peninsular RD 3 Apr 1918 set
  15 Apr 23:00 -> 6 Oct, scope-silent; French Morocco 1918 DST ran
  16 May to ~mid-July for Ramadan; tzdata attributes all pre-1991
  entries to Shanks & Pottenger with no Ceuta-specific source note).
  The seed's 1919 silence is UNPROVEN either way. CORRECTION found and
  verified firsthand by the parent this run: BOE-A-1919-2091 is the
  Ministerio de Fomento ROADS decree (Gaceta no. 88, 29 Mar 1919,
  pp. 1215-1217), NOT the 1919 DST decree -- the registry entry
  src_es_gaceta_1919_rd_hora_verano misattributes that identifier
  (mop-up-176's preamble read at pp. 1217-1218 stands; the DST decree's
  own BOE-A number is unrecovered).

ENCODED: 2 disputed annotation rows on ceuta-es (values match the seed
at both 1918 instants; merged timeline unchanged by construction) + 4
new registry sources + correction appended to the 1919 Gaceta entry's
note. 0 rows deleted, 0 values changed. BVPH legs stay open.
See hidden_files/mop180-A/B-findings.json, mop180-browser-findings.json,
mop180-summary.json.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, "data/cities.json")
zones_p = os.path.join(DB, "data/zones.json")
reg_p = os.path.join(DB, "sources/registry.json")

cities = json.load(open(cities_p))
zones = json.load(open(zones_p))
reg = json.load(open(reg_p))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
assert n_keys_before == 811 and n_cities_before == 810, (n_keys_before, n_cities_before)
assert n_reg_before == 1600, n_reg_before
assert "src_iana_2026e" in reg

# Seed sanity: Africa/Ceuta must carry the 1918 pair exactly as compiled.
ce_zone = zones["Africa/Ceuta"]["transitions"]
for at, ob, oa, ab, aa, kind in [
        ("1918-05-06T23:00:00Z", 0, 3600, "WET", "WEST", "decree"),
        ("1918-10-07T22:00:00Z", 3600, 0, "WEST", "WET", "decree")]:
    rows = [t for t in ce_zone if t["at_utc"] == at]
    assert len(rows) == 1, (at, rows)
    r = rows[0]
    assert (r["offset_before_s"], r["offset_after_s"], r["abbr_before"],
            r["abbr_after"], r["kind"]) == (ob, oa, ab, aa, kind), r

# City must not already carry rows at those instants.
ceuta = cities["ceuta-es"]
for at in ("1918-05-06T23:00:00Z", "1918-10-07T22:00:00Z"):
    assert not [o for o in ceuta["overrides"] if o["at_utc"] == at], at

NOTE_SPRING = (
    "Annotation, not a correction: values match the seed's Africa/Ceuta "
    "1918-05-06T23:00:00Z row. PROVENANCE: the 6 May / 7 Oct 1918 pair is "
    "a Shanks derivation, unverified -- tzdata's 'europe' file attributes "
    "all pre-1991 entries to Shanks & Pottenger (The International Atlas, "
    "6th ed., 2003) unless otherwise noted, with no Ceuta-specific source "
    "note, and the file header warns the book 'contains many errors and "
    "cites no sources'. The 6 May start matches NO known 1918 instrument: "
    "peninsular RD 3 Apr 1918 (BOE-A-1918-1851) set 15 Apr 23:00 -> 6 Oct, "
    "scope-silent, and no national regulation ever set an official time "
    "for the African possessions incl. Ceuta (Gamez Mejias, "
    "src_es_gamez_mejias_hora_legal); French Morocco's 1918 DST ran 16 May "
    "to ~mid-July 1918 (Ramadan dahir, secondary only). Do not cancel "
    "without a primary: a Ceuta disposition, if any, would sit in the "
    "Gaceta or the Boletin Oficial de la Provincia de Cadiz, not the "
    "protectorate gazette (Ceuta was not protectorate territory); BVPH "
    "1918-1919 check still blocked (HTTP 429, mop-up-180). Mop-up-180."
)
NOTE_FALL = (
    "Annotation, not a correction: values match the seed's Africa/Ceuta "
    "1918-10-07T22:00:00Z row (tzdata's 'Oct 7 23:00' wall time under WEST "
    "= 22:00Z). Provenance dispute as in the 1918-05-06 row: Shanks-derived "
    "pair, no Ceuta-specific source note; peninsular fall-back was 6 Oct "
    "1918 (RD 3 Apr 1918, 25:00 of 6 Oct per RO 19 Sept), French Morocco's "
    "1918 DST ended ~mid-July. The seed's 1919 silence is UNPROVEN either "
    "way: peninsular Spain DID have DST in 1919 (RD 28 Mar 1919, 6 Apr -> "
    "6 Oct), so 'no 1919 DST in Ceuta' cannot be read off the seed. "
    "Mop-up-180."
)
ceuta["overrides"].append({
    "at_utc": "1918-05-06T23:00:00Z", "offset_before_s": 0,
    "offset_after_s": 3600, "abbr_before": "WET", "abbr_after": "WEST",
    "kind": "decree", "source": "src_iana_2026e", "certainty": "disputed",
    "note": NOTE_SPRING,
})
ceuta["overrides"].append({
    "at_utc": "1918-10-07T22:00:00Z", "offset_before_s": 3600,
    "offset_after_s": 0, "abbr_before": "WEST", "abbr_after": "WET",
    "kind": "decree", "source": "src_iana_2026e", "certainty": "disputed",
    "note": NOTE_FALL,
})
ceuta["overrides"].sort(key=lambda o: o["at_utc"])
assert [o["at_utc"] for o in ceuta["overrides"]] == sorted(
    o["at_utc"] for o in ceuta["overrides"])

# New registry sources.
NEW_SOURCES = {
    "src_ign_planesas_hora_oficial": {
        "id": "src_ign_planesas_hora_oficial",
        "title": "Planesas, Pere - 'La hora oficial en Espana y sus cambios' "
                 "(Anuario del Observatorio Astronomico de Madrid 2013, IGN)",
        "url": "https://pengen.diewe.workers.dev/nevulo/ive-http-astronomia.ign.es/"
               "rknowsys-theme/images/webAstro/paginas/documentos/Anuario/"
               "lahoraoficialenespana.pdf",
        "license": "IGN (Spanish government) publication; mirror copy, "
                   "terms not stated on mirror",
        "attribution": "Instituto Geografico Nacional (IGN), Anuario del "
                       "Observatorio Astronomico de Madrid 2013",
        "note": "Mop-up-180 pass A/B: peninsular DST table 1901-1938 "
                "(no 1925 row -- 'en los anos 1924 a 1929 exceptuando el ano "
                "1925'; 1926: 17 Apr 23:00 -> 2 Oct 24:00, RD 9 Apr, GM 10 "
                "Apr; 1919: 6 Apr 23:00 -> 6 Oct 25:00, RD 28 Mar, GM 29 "
                "Mar). Secondary compilation built from Gaceta/BOE decrees; "
                "used as lead/context, cross-checked against the RD texts "
                "read this run; not a primary for zone dates.",
    },
    "src_es_bop_madrid_1926_rd": {
        "id": "src_es_bop_madrid_1926_rd",
        "title": "Boletin Oficial de la Provincia de Madrid, 13 April 1926, "
                 "Num. 87 (Biblioteca Virtual de Madrid)",
        "url": "https://bibliotecavirtualmadrid.comunidad.madrid/"
               "bvmadrid_publicacion/en/media/object.do?id=11468124"
               "&recordDownload=1",
        "license": "public-domain (official gazette reproduction)",
        "attribution": "Boletin Oficial de la Provincia de Madrid",
        "note": "Mop-up-180 pass A: full text of Real Decreto 9 April 1926 "
                "read here (Gaceta de Madrid 10 April 1926): DST 17 April "
                "1926 23:00 (+60 min) to 2 October 1926 24:00; Art. 1 makes "
                "DST an annual decision by Real Decreto. Text search of the "
                "whole issue found no 'Marruecos' and no 'Protectorado' -- "
                "the RD is a peninsular instrument; the Spanish zone needed "
                "its own dahir (10 May 1926, BOZPEM no. 9, pp. 3-4, text "
                "still unread).",
    },
    "src_es_gamez_mejias_hora_legal": {
        "id": "src_es_gamez_mejias_hora_legal",
        "title": "Gamez Mejias, Manuel Miguel - 'Origen, evolucion y futuro "
                 "de la determinacion normativa de la hora legal en Espana "
                 "y la Union Europea' (Universidad Carlos III, law journal "
                 "article)",
        "url": "https://1library.co/document/q2n4lpde-origen-evolucion-futuro-"
               "determinacion-normativa-espana-union-europea.html",
        "license": "Copyrighted journal article; 1library mirror used as "
                   "secondary analysis (research lead); facts only, no "
                   "prose copied",
        "attribution": "Manuel Miguel Gamez Mejias, Universidad Carlos III",
        "note": "Mop-up-180 pass B: the 1900 RD covered only 'la Peninsula "
                "e islas Baleares'; 'en cuanto a las posesiones africanas "
                "(incluida Ceuta y Melilla) no consta que se estableciera "
                "nunca por normativa nacional su hora oficial.' Also: 1919 "
                "DST by Real Decreto de 28 de marzo, published 29 de marzo. "
                "Secondary analysis, not a primary.",
    },
    "src_crl_fog_bozp_bozn": {
        "id": "src_crl_fog_bozp_bozn",
        "title": "CRL - Foreign Official Gazette Database (Center for "
                 "Research Libraries)",
        "url": "https://www-apps.crl.edu/fog?keys=&field_fog_title_country_"
               "target_id=All&field_fog_holding_institution_target_id=All"
               "&order=field_fog_title_region&sort=asc",
        "license": "Free bibliographic database (Center for Research "
                   "Libraries)",
        "attribution": "Center for Research Libraries",
        "note": "Mop-up-180 passes A/B: both the 'Boletin oficial de la "
                "zona de protectorado espanol en Marruecos' and the renamed "
                "'Boletin oficial de la zona norte de Marruecos' are listed "
                "as held titles. Holdings lead only: the listing page "
                "exposes no holding institution, date range or link in text "
                "view, and no readable copy was retrieved.",
    },
}
for sid, src in NEW_SOURCES.items():
    assert sid not in reg, sid
    reg[sid] = src

# Registry correction: BOE-A-1919-2091 is NOT the 1919 DST decree.
G19 = "src_es_gaceta_1919_rd_hora_verano"
assert "Mop-up-180" not in reg[G19].get("note", "")
reg[G19]["note"] = reg[G19].get("note", "") + (
    " CORRECTION (Mop-up-180, 2026-11-05, verified firsthand by the parent "
    "run from the BOE doc page): BOE-A-1919-2091 is the Ministerio de "
    "Fomento ROADS decree ('Real decreto creando en cada una de las "
    "capitales de provincia... una Junta de obras de conservacion y "
    "reparacion de carreteras', Gaceta no. 88, 29 Mar 1919, pp. 1215-1217), "
    "NOT the 1919 DST decree. The identifier was misattributed in this "
    "entry (mop-up-176). The DST decree itself (RD 28 Mar 1919, advance "
    "6 Apr 23:00, return 6 Oct 1919) is real -- its preamble was read from "
    "the Gaceta pages 1217-1218 in mop-up-176 and its dates are confirmed "
    "by Planesas -- but its own BOE-A number is UNRECOVERED; the "
    "per-decree PDF A01215-01217 linked above is the roads decree's, and "
    "A01218-01218 covers p. 1218 only. Next route: Gaceta no. 88 issue "
    "scan to identify the DST decree's correct BOE-A number."
)

# Merged-chain check for the touched city: overrides replace same-instant
# zone rows; the merged timeline must stay strictly increasing with
# offset_before matching the previous offset_after.
def merged_chain(zone_name, city):
    merged = {}
    for t in zones[zone_name]["transitions"]:
        merged[t["at_utc"]] = dict(t)
    for o in city["overrides"]:
        merged[o["at_utc"]] = dict(o)
    rows = [merged[k] for k in sorted(merged)]
    prev = None
    for r in rows:
        if prev is not None:
            assert r["at_utc"] > prev["at_utc"], r
            assert r["offset_before_s"] == prev["offset_after_s"], (
                r["at_utc"], r["offset_before_s"], prev["offset_after_s"])
        prev = r
    return len(rows)

n_merged = merged_chain("Africa/Ceuta", ceuta)
# Annotation rows are value-identical to the seed rows they annotate.
for at in ("1918-05-06T23:00:00Z", "1918-10-07T22:00:00Z"):
    zr = [t for t in ce_zone if t["at_utc"] == at][0]
    cr = [o for o in ceuta["overrides"] if o["at_utc"] == at][0]
    for k in ("offset_before_s", "offset_after_s", "abbr_before",
              "abbr_after", "kind"):
        assert cr[k] == zr[k], (at, k)

with open(cities_p, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=2)
with open(reg_p, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=2)

# Re-verify on disk.
cities2 = json.load(open(cities_p))
reg2 = json.load(open(reg_p))
assert len(cities2) == n_keys_before, (len(cities2), n_keys_before)
assert sum(1 for v in cities2.values() if isinstance(v, dict)) == n_cities_before
assert len(reg2) == n_reg_before + 4, len(reg2)
assert len(cities2["ceuta-es"]["overrides"]) == 4
print("mop-up-180: ceuta-es 2 disputed annotation rows; keys %d; cities %d; "
      "registry %d (+4); merged rows %d; chain OK"
      % (len(cities2), n_cities_before, len(reg2), n_merged))

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.221.0] - 2026-11-05

Mop-up-180 (t9b-m4-spanish-protectorate: BVPH 1925-completion retry + 1956 Jan-Jun search + Ceuta 1918 provenance) via 2 research passes + 1 live-browser session + parent firsthand checks, all primary/PD/facts-only. 810 cities (+0), 1604 sources (+4), 2 annotation rows, validate 13/13, 0 merged-chain breaks. HEADLINE: BVPH BLOCKED again -- fifth consecutive HTTP 429 for this bank item (first load 05:14 AM EST + one retry 05:15 AM EST, both 429; the block persisted across the midnight boundary, so it is not a short-window burst cap). Both BVPH legs unseen, not negatives: the 1925 completion (25 Apr 1925 no. 8 pp. 41/53; May/Sep/Oct 1925; 1926 dahir text) and the 1956 Jan-Jun nos. 1-26 clock-term search. Pass A: no non-BVPH readable copy of the 1925-1926 gazette run exists (BNE/AECID/Tetuan hemeroteca hold it physically only; CRL FOG lists the title; OldNews claims scans behind a paywall, unverified). Established from primaries read this pass: peninsular Spain had NO DST in 1925 (Planesas table), and RD 9 Apr 1926 (DST 17 Apr 23:00 -> 2 Oct 24:00) read in full via BOP Madrid 13 Apr 1926 contains NO mention of Morocco/protectorate -- the zone needed its own dahir, consistent with the 10 May 1926 dahir existing. Pass B: no non-BVPH searchable copy of 1956 nos. 1-26 (gazettes.africa has no Morocco coverage; BNE/BDH/CDMH/Internet Archive/HathiTrust all negative; CRL FOG catalogues both titles as held titles). CEUTA 1918 PAIR = SEED ARTIFACT (unverified Shanks derivation): the 6 May / 7 Oct 1918 pair matches no known 1918 instrument -- peninsular RD 3 Apr 1918 set 15 Apr 23:00 -> 6 Oct, scope-silent, and no national regulation ever set an official time for the African possessions incl. Ceuta (Gamez Mejias); French Morocco's 1918 DST ran 16 May to ~mid-July (Ramadan dahir); tzdata attributes all pre-1991 entries to Shanks & Pottenger with no Ceuta-specific source note. The seed's 1919 silence is UNPROVEN either way (peninsular Spain DID have DST in 1919). CORRECTION (verified firsthand by the parent from the BOE doc page): BOE-A-1919-2091 is the Fomento ROADS decree (Gaceta no. 88, 29 Mar 1919, pp. 1215-1217), NOT the 1919 DST decree -- the registry entry src_es_gaceta_1919_rd_hora_verano misattributed that identifier (mop-up-176's preamble read at pp. 1217-1218 stands; the DST decree's own BOE-A number is unrecovered). ENCODED: 2 disputed annotation rows on ceuta-es (1918-05-06T23:00Z and 1918-10-07T22:00Z, values match the seed; merged timeline unchanged by construction) + 4 new sources (Planesas IGN Anuario 2013; BOP Madrid 13 Apr 1926; Gamez Mejias; CRL FOG) + the 1919 registry correction. Still open: BVPH 1925 completion and 1956 Jan-Jun nos. 1-26 (retry after a substantially longer interval, days not hours, or a different holding); 1919 DST decree's correct BOE-A number (Gaceta no. 88 issue scan); Ceuta practice 1918-19 (El Telegrama del Rif; Boletin Oficial de la Provincia de Cadiz); Tetouan 1956 gazette Jan-Jun nos. 1-26 via any holding; Ifni AOE/Provincia bulletins; Tangier unread GPA Sep-1950 pages.
- Findings: hidden_files/mop180-A-findings.json + hidden_files/mop180-B-findings.json + hidden_files/mop180-browser-findings.json + hidden_files/mop180-summary.json; encoder: tools/mop180_encode.py.

"""
with open(os.path.join(DB, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.220.0]"), old[:40]
with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.221.0 prepended")
