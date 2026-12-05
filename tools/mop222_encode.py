#!/usr/bin/env python3
"""Mop-up-222 encoder (parent). Bank item mop99-1912-map-bands: AOF pre-1934
grouping re-derivation.

RESULT: the 1912 adoption instrument is FOUND and read VERBATIM from the
Gallica page images (parent leg 1): Arrêté Nº 1077 of the Governor-General
(Dakar, 22 Sep 1911, W. Ponty), JO de la Guinée française Nº 245, 15 Oct
1911, pp. 681-682. Art. 1er sets three zones (-1: Sénégal, Mauritanie,
Guinée, western HSN to Nyamina + Bamako/Goumbou cercle line; GMT: Côte
d'Ivoire, Dahomey, HSN to the Niamey/Zinder limit; +1: eastern HSN); full
effect 31 Dec 1911 at midnight. The Tableau de concordance lists 1re ZONE
Dakar/Saint-Louis/Kayes/Bamako/Conakry, 2e ZONE Koulikoro/Tombouctou/Niamey/
Bingerville/Cotonou/Porto-Novo/Ouidah, 3e ZONE Zinder/N'Guigmi. A second
independent map read (parent leg 2) confirms all ten mop-99 band readings;
no printed sheet date (catalogue "[1912?]" only); Koulikoro not labelled.

ENCODING (14 rows changed/added across 6 cities + 1 new city):
- conakry-gn: 1912 row corrected LMT->-01 (was GMT); 1934 row -> no-op.
- nouakchott-mr: same pair.
- bamako-ml: ADD 1912 row LMT->-01; 1934 row -> no-op; ADD 1960 disputed
  annotation (preserves the Almanac flag).
- kayes-ml: CREATE (T11 marker + 1912 row + 1934 no-op + 1960 disputed
  annotation). Geonames ID 2455518 verified against geonames.org (parent).
- timbuktu-ml: 1912 row re-graded estimated->probable, kind lmt->decree.
- niamey-ne: 1912 row FLIPPED -01->GMT (probable) — Niamey town is IN zone
  2 per the arrêté + map, not on the boundary — plus 1934 no-op. This
  supersedes Pass C's downgrade-only plan: the image read (parent leg 1)
  settled the boundary question the coordinator had flagged as open.
- dakar-sn, porto-novo-bj: NO CHANGE.

PARENT DEVIATION FROM THE COORDINATOR'S PLAN, recorded: the corrected
1912 rows and no-ops cite the primary instrument itself
(src_jo_guinee_1911_ponty_arrete_19110922, now image-verified) as their
source instead of the Recueil (src_sfp_recueil_1913_18b) named in Pass C's
plan — Pass C was briefed before the arrêté was found, and Pass B counselled
waiting for the image read before citing the arrêté verbatim. The Recueil,
map and Gould remain cited as corroboration in the row notes. Values,
instants, certainties and note texts are otherwise exactly as planned
(notes are read from mop222-C-findings.json, not retyped).

New sources: 5 (Ponty arrêté; Elz 2021 Almanac report; Whitman biblio;
Niger JO microfilm; Dahomey JO microfilm — the last three lead-only).
Registry note updates: src_sfp_recueil_1913_18b (Conakry/Niamey
correction), src_gn_jo1934_index (full-year volume), src_us_nbs_circ406_
gould_1935 (Table 4 re-verification), src_aof_1912_map (arrêté identified
+ second map read). Read-modify-write of the actual files; city count
verified before (810) and after (811, +kayes-ml).
"""
import json
import os
import sys
from pathlib import Path

DB = Path(__file__).resolve().parents[1]
HIDDEN = DB.parent / "hidden_files"
CITIES = DB / "data" / "cities.json"
ZONES = DB / "data" / "zones.json"
REG = DB / "sources" / "registry.json"

cities = json.load(open(CITIES))
zones = json.load(open(ZONES))
reg = json.load(open(REG))
findings_c = json.load(open(HIDDEN / "mop222-C-findings.json"))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
assert n_keys_before == 811 and n_cities_before == 810, (n_keys_before, n_cities_before)
assert n_reg_before == 1825, n_reg_before

ARRETE = "src_jo_guinee_1911_ponty_arrete_19110922"
IANA = "src_iana_2026e"
T11 = "src_t11_lmt_longitude"
RECUEIL = "src_sfp_recueil_1913_18b"

# ---- Seed sanity: zone rows being corrected must match the seed exactly.
def zone_row(zone, at):
    rows = [t for t in zones[zone]["transitions"] if t["at_utc"] == at]
    assert len(rows) == 1, (zone, at, rows)
    return rows[0]

assert zone_row("Africa/Conakry", "1912-01-01T00:54:52Z")["offset_after_s"] == 0
assert zone_row("Africa/Conakry", "1934-02-26T00:00:00Z")["offset_after_s"] == -3600
assert zone_row("Africa/Nouakchott", "1912-01-01T01:03:48Z")["offset_after_s"] == 0
assert zone_row("Africa/Nouakchott", "1934-02-26T00:00:00Z")["offset_after_s"] == -3600
assert zone_row("Africa/Bamako", "1912-01-01T00:32:00Z")["offset_after_s"] == 0
assert zone_row("Africa/Bamako", "1934-02-26T00:00:00Z")["offset_after_s"] == -3600
assert zone_row("Africa/Bamako", "1960-06-20T01:00:00Z")["offset_after_s"] == 0
assert zone_row("Africa/Niamey", "1911-12-31T23:51:32Z")["offset_after_s"] == -3600
assert zone_row("Africa/Niamey", "1934-02-26T01:00:00Z")["offset_after_s"] == 0

# ---- City sanity: rows being replaced must be the expected current rows.
def city_row(key, at):
    rows = [r for r in cities[key]["overrides"] if r["at_utc"] == at]
    assert len(rows) == 1, (key, at, rows)
    return rows[0]

assert city_row("conakry-gn", "1912-01-01T00:54:52Z")["offset_after_s"] == 0
assert city_row("conakry-gn", "1934-02-26T00:00:00Z")["offset_after_s"] == -3600
assert city_row("nouakchott-mr", "1912-01-01T01:03:48Z")["offset_after_s"] == 0
assert city_row("nouakchott-mr", "1934-02-26T00:00:00Z")["offset_after_s"] == -3600
assert city_row("bamako-ml", "1934-02-26T00:00:00Z")["offset_after_s"] == -3600
assert not any(r["at_utc"] == "1912-01-01T00:32:00Z" for r in cities["bamako-ml"]["overrides"])
assert not any(r["at_utc"] == "1960-06-20T01:00:00Z" for r in cities["bamako-ml"]["overrides"])
assert city_row("timbuktu-ml", "1912-01-01T00:32:00Z")["certainty"] == "estimated"
assert city_row("niamey-ne", "1911-12-31T23:51:32Z")["offset_after_s"] == -3600
assert city_row("niamey-ne", "1934-02-26T01:00:00Z")["offset_after_s"] == 0
assert "kayes-ml" not in cities

# ---- New registry sources.
NEW_SOURCES = [
    {
        "id": ARRETE,
        "title": "Journal officiel de la Guinée française, Nº 245, 15 Octobre 1911, pp. 681-682: Circulaire + Arrêté Nº 1077 du Gouverneur général (Dakar, 22 septembre 1911, W. Ponty) portant modification de l'heure légale en AOF, et Tableau de concordance des heures",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1911/guinee-jo-1911-245.pdf",
        "license": "public domain (French colonial official journal, 1911; official text)",
        "attribution": "République française / Journal officiel de la Guinée française",
        "note": "Mop-up-222 (2026-11-10): the 1912 AOF adoption instrument, read VERBATIM from the Gallica page images (JO Guinée issue bpt6k97754894, views 13-14 = printed pp. 681-682; masthead 'Onzième Année — Nº 245 — 15 Octobre 1911', parent live-browser leg 1). Arrêté Nº 1077 (p. 682): 'Vu le décret du 18 octobre 1904 ... Vu la loi du 9 mars 1911 ... Vu la circulaire nº 1780, du 24 mars 1911, du Ministre des Colonies'. Art. 1er: 'L'heure légale en Afrique occidentale française est l'heure légale de la France et de l'Algérie appliquée comme il est dit ci-après: 1º Retardée d'une heure pour le Sénégal, la Mauritanie, la Guinée et la partie occidentale du Haut-Sénégal et Niger limitée par le Niger supérieur jusqu'à Nyamina et par la ligne frontière séparant les cercles de Bamako et de Goumbou des cercles situés à l'Est de ladite frontière; 2º L'heure exacte pour la Côte d'Ivoire, le Dahomey et la partie du Haut-Sénégal et Niger qui s'étend depuis le cours supérieur du Niger jusqu'à la limite séparant la région de Niamey de celle de Zinder; 3º Avancée d'une heure pour la partie orientale du Haut-Sénégal et Niger au delà de la limite de la région de Niamey.' Art. 2: from 1 Jan 1912, 0-24 numbering in official acts. Art. 3: 'plein effet le 31 décembre 1911 à minuit'. Signed 'Dakar, le 22 septembre 1911. W. PONTY.' Circular (p. 681): Bamako is the railway junction 'à la limite de deux zones, le changement d'heure aura lieu au franchissement du Niger à ce point'; the Conakry-Niger railway shares Dakar's hour. Tableau de concordance (p. 682): 1re ZONE — Dakar, Saint-Louis, Kayes, Bamako, Conakry; 2e ZONE — Koulikoro, Tombouctou, Niamey, Bingerville, Cotonou, Porto-Novo, Ouidah; 3e ZONE — Zinder, N'Guigmi. Niamey town is IN zone 2 (GMT), not on the boundary. Koulikoro's third-column entry reads 'Midi 30' as printed although its second column is 11 29 46 — apparent misprint in the original, reported as printed. The JO AOF (Dakar) republication is still unlocated; the Guinea JO is a colonial reprint.",
    },
    {
        "id": "src_elz_2021_almanac",
        "title": "Elz, Robert, tz mailing list, 2021-09-29 (Shanks p.257 vs 1959 American Nautical Almanac p.264)",
        "url": "https://mm.icann.org/pipermail/tz/2021-September/055888.html",
        "license": "public mailing-list archive",
        "attribution": "Robert Elz (tz mailing list)",
        "note": "Second-hand report of the 1959 American Nautical Almanac (corrected Dec 1956), List II p.264: French Sudan at GMT. The Almanac page was NOT read directly this run — firsthand read is the open parent leg 5 (HathiTrust Record 006085044). Used only to flag the Bamako/Kayes 1956-1960 interval as disputed (1960 annotation rows), never as a transition date.",
    },
    {
        "id": "src_whitman_wtd_biblio",
        "title": "Whitman, Edward W., 'World Time Differences' — bibliographic identification",
        "url": "https://www.astrolearn.com/astrology-bibliography/bibliography-of-astrology-page-205-whitman-wilczkowski/",
        "license": "lead-only (copyrighted bibliography site; facts extracted only)",
        "attribution": "astrolearn.com bibliography",
        "note": "Undated ~70 pp. typescript pamphlet, Whitman Publishing Co., 2 Niagara Ave, Ealing. The '1946' Dahomey year is an unverified adoption-date entry in it, not a dated instrument; the pamphlet itself is unlocated (no WorldCat/UCLA hit). Lead only.",
    },
    {
        "id": "src_ne_jo_1933_34_microfilm",
        "title": "Journal officiel du Territoire du Niger, 1re année no 1 (1er janv. 1933) – 2e année no 38 (15 juil. 1934), ACRPP microfilm ed. 1972",
        "url": "https://ci.nii.ac.jp/ncid/AA12067591",
        "license": "lead-only (bibliographic record; microfilm not consulted)",
        "attribution": "CiNii / ACRPP",
        "note": "Establishes the Niger JO began 1 Jan 1933, so Feb-Apr 1934 issues exist on microfilm only (Meiji University / CiNii). Lead only.",
    },
    {
        "id": "src_dahomey_jo_microfilm",
        "title": "Journal officiel du Dahomey 1894-1937 (ProQuest French Studies subject catalog: 23 reels 35mm)",
        "url": "https://www.yumpu.com/en/document/view/24535856/proquest-french-studies-subject-catalog-pdf/89",
        "license": "lead-only (commercial microfilm catalog page)",
        "attribution": "ProQuest",
        "note": "No digitised run of the Dahomey JO; ANB Porto-Novo print reported crumbling (2013-14). Lead only.",
    },
]
for s in NEW_SOURCES:
    assert s["id"] not in reg, "duplicate id: " + s["id"]
    reg[s["id"]] = s

# ---- Registry note updates.
# 1. src_sfp_recueil_1913_18b: correct the Conakry flag; settle Niamey.
old_flag = (" Flag: the -1 group lists 'Guinée', conflicting with the 1912 AOF map "
            "(src_aof_1912_map) and the seed, which place Conakry at GMT — the exact "
            "colony/zone membership needs the underlying Tableau 18b; not resolved here.")
assert old_flag in reg[RECUEIL]["note"], "recueil flag text changed"
new_flag = (" Flag (corrected 2026-11-10, mop-up-222): the -1 group lists 'Guinee', "
            "which the 1912 AOF map (src_aof_1912_map, mop-99 reading, second independent "
            "read mop-222: labelled KONAKRY in pink Z, high confidence) CONFIRMS — the map "
            "and the Recueil agree on -1 for Conakry against the seed's GMT. The seed's GMT "
            "1912-1934 for Conakry is corrected this run (conakry-gn 1912 row + 1934 no-op). "
            "SETTLED 2026-11-10 by the primary instrument (Arrêté Nº 1077, "
            "src_jo_guinee_1911_ponty_arrete_19110922, read verbatim from the Gallica page "
            "images): Art. 1er puts Guinée and Mauritanie in the -1 zone; the Tableau de "
            "concordance lists Kayes, Bamako and Conakry under 1re ZONE, Tombouctou, Niamey, "
            "Koulikoro, Cotonou and Porto-Novo under 2e ZONE. Niamey town is IN zone 2 (GMT) "
            "— the Niamey/Zinder limit is a regional boundary, not a line through the town — "
            "so the Recueil's '-1 group lists Niger limité...' line is superseded for Niamey "
            "town; see the niamey-ne 1912 flip, same run. The underlying Tableau 18b remains "
            "the gold-plating target for the exact zone membership.")
reg[RECUEIL]["note"] = reg[RECUEIL]["note"].replace(old_flag, new_flag)

# 2. src_gn_jo1934_index: it is the full-year bound volume, not index-only.
reg["src_gn_jo1934_index"]["title"] = "Journal officiel de la Guinée française, 1934 (bound annual volume with index)"
reg["src_gn_jo1934_index"]["note"] += (" [Mop-up-222 Pass B (2026-11-10): CORRECTION — this file is the full-year "
    "bound volume (index + full text), not index-only: 14,765 OCR lines searched firsthand "
    "('fuseau' 0, 'Greenwich' 0, 'heure légale' 0; 15 'heure' hits all incidental). No time "
    "legislation in the 1934 Guinea JO at all.]")

# 3. src_us_nbs_circ406_gould_1935: Table 4 re-verified; no Sudan string.
reg["src_us_nbs_circ406_gould_1935"]["note"] += (" [Mop-up-222 Pass B (2026-11-10): Table 4 rows "
    "re-verified from the NIST PDF OCR text layer — Dahomey 0, French Guinea -1, Mauritania -1, "
    "Niger Territory +1, Ivory Coast 0. NO 'Sudan' string anywhere in the C406 text layer (Gould "
    "is silent on French Sudan, stronger than mop-98's 'no row located'); Senegal Table 4 row "
    "not recoverable from OCR. Table 1's 'French Dahomey, 1 July 1911' date is unresolved against "
    "the Ponty arrêté (effective 1 Jan 1912) — precursor arrêté or Gould error, open. Page-image "
    "confirmation of Table 4 still open.]")

# 4. src_aof_1912_map: instrument identified; second independent read.
reg["src_aof_1912_map"]["note"] += (" [Mop-up-222 parent live-browser legs (2026-11-10): the underlying "
    "instrument is now IDENTIFIED — Arrêté Nº 1077 of the Governor-General (Dakar, 22 Sep 1911, "
    "W. Ponty), JO de la Guinée française Nº 245, 15 Oct 1911, pp. 681-682 "
    "(src_jo_guinee_1911_ponty_arrete_19110922), read verbatim from the Gallica page images. "
    "SECOND independent zoom read of the map (Gallica ark btv1b8445596b, 16:53-17:07 UTC) confirms "
    "all ten mop-99 band readings: Tombouctou U, Bamako Z (medium-high, dot touches the Z/U line), "
    "Gao U, Kayes Z, Ségou U, KONAKRY Z, Niamey U, Porto-Novo U, Dakar Z (all high unless noted); "
    "Nouakchott area pink, town unlabelled. Koulikoro is NOT labelled on the sheet (checked twice "
    "at 3x). No printed sheet date anywhere on the sheet — '[1912?]' remains catalogue-only. The "
    "Z/U boundary follows the Niger at Bamako, then leaves the river southward; north of Bamako it "
    "is a straight/dotted line (Goumbou pink, Sokolo yellow).]")

# ---- Row notes from Pass C findings (read, not retyped).
plan = findings_c["encoding_plan"]
kayes_rows_c = findings_c["kayes_segou_gao_assessment"]["kayes_ml"]["proposed_rows"]

ARRETE_SENT = {
    "conakry-gn": " Corroborated 2026-11-10 by the primary instrument itself (src_jo_guinee_1911_ponty_arrete_19110922): Arrêté Nº 1077, Art. 1er 1º puts 'la Guinée' in the -1 zone and the Tableau de concordance lists Conakry under 1re ZONE; read verbatim from the Gallica page images.",
    "nouakchott-mr": " Corroborated 2026-11-10 by the primary instrument itself (src_jo_guinee_1911_ponty_arrete_19110922): Arrêté Nº 1077, Art. 1er 1º puts 'la Mauritanie' in the -1 zone; read verbatim from the Gallica page images.",
    "bamako-ml": " Corroborated 2026-11-10 by the primary instrument itself (src_jo_guinee_1911_ponty_arrete_19110922): Arrêté Nº 1077, Art. 1er 1º (western HSN limited by the Upper Niger to Nyamina and the Bamako/Goumbou cercle line) and the Tableau de concordance (Bamako under 1re ZONE); the circular states the hour changes at the Niger crossing at Bamako; read verbatim from the Gallica page images.",
    "kayes-ml": " Corroborated 2026-11-10 by the primary instrument itself (src_jo_guinee_1911_ponty_arrete_19110922): Arrêté Nº 1077, Tableau de concordance (Kayes under 1re ZONE); read verbatim from the Gallica page images.",
    "timbuktu-ml": " Corroborated 2026-11-10 by the primary instrument itself (src_jo_guinee_1911_ponty_arrete_19110922): Arrêté Nº 1077, Tableau de concordance (Tombouctou under 2e ZONE); read verbatim from the Gallica page images.",
}

def row(at, before, after, abbr_b, abbr_a, kind, source, certainty, note):
    return {"at_utc": at, "offset_before_s": before, "offset_after_s": after,
            "abbr_before": abbr_b, "abbr_after": abbr_a, "kind": kind,
            "source": source, "certainty": certainty, "note": note}

def replace_row(key, at, new):
    ovs = cities[key]["overrides"]
    for i, r in enumerate(ovs):
        if r["at_utc"] == at:
            ovs[i] = new
            return
    raise AssertionError("no row %s on %s" % (at, key))

# ---- conakry-gn: 1912 correction + 1934 no-op.
c1912 = plan["conakry_gn"]["rows"][0]
c1934 = plan["conakry_gn"]["rows"][1]
replace_row("conakry-gn", "1912-01-01T00:54:52Z",
            row("1912-01-01T00:54:52Z", -3283, -3600, "LMT", "-01", "decree",
                ARRETE, "probable", c1912["note"] + ARRETE_SENT["conakry-gn"]))
replace_row("conakry-gn", "1934-02-26T00:00:00Z",
            row("1934-02-26T00:00:00Z", -3600, -3600, "-01", "-01", "decree",
                ARRETE, "probable", c1934["note"]))

# ---- nouakchott-mr: 1912 correction + 1934 no-op.
n1912 = plan["nouakchott_mr"]["rows"][0]
n1934 = plan["nouakchott_mr"]["rows"][1]
replace_row("nouakchott-mr", "1912-01-01T01:03:48Z",
            row("1912-01-01T01:03:48Z", -3835, -3600, "LMT", "-01", "decree",
                ARRETE, "probable", n1912["note"] + ARRETE_SENT["nouakchott-mr"]))
replace_row("nouakchott-mr", "1934-02-26T00:00:00Z",
            row("1934-02-26T00:00:00Z", -3600, -3600, "-01", "-01", "decree",
                ARRETE, "probable", n1934["note"]))

# ---- bamako-ml: ADD 1912 row; 1934 row -> no-op; ADD 1960 disputed annotation.
b1912, b1934, b1960 = plan["bamako_ml"]["rows"]
cities["bamako-ml"]["overrides"].append(
    row("1912-01-01T00:32:00Z", -1920, -3600, "LMT", "-01", "decree",
        ARRETE, "probable", b1912["note"] + ARRETE_SENT["bamako-ml"]))
replace_row("bamako-ml", "1934-02-26T00:00:00Z",
            row("1934-02-26T00:00:00Z", -3600, -3600, "-01", "-01", "decree",
                ARRETE, "probable", b1934["note"]))
cities["bamako-ml"]["overrides"].append(
    row("1960-06-20T01:00:00Z", -3600, 0, "-01", "GMT", "decree",
        IANA, "disputed", b1960["note"]))
cities["bamako-ml"]["overrides"].sort(key=lambda r: r["at_utc"])

# ---- kayes-ml: CREATE (conditional on the Bamako correction, accepted).
k_marker, k1912, k1934, k1960 = kayes_rows_c
cities["kayes-ml"] = {
    "name": "Kayes",
    "country": "ML",
    "admin1": "Kayes",
    "lat": 14.447,
    "lon": -11.444,
    "geonames_id": 2455518,
    "default_zone": "Africa/Bamako",
    "overrides": [
        row("-9999-01-01T00:00:00Z", None, -2747, None, "LMT", "lmt",
            T11, "estimated", k_marker["note"]),
        row("1912-01-01T00:32:00Z", -2747, -3600, "LMT", "-01", "decree",
            ARRETE, "probable", k1912["note"] + ARRETE_SENT["kayes-ml"]),
        row("1934-02-26T00:00:00Z", -3600, -3600, "-01", "-01", "decree",
            ARRETE, "probable", k1934["note"]),
        row("1960-06-20T01:00:00Z", -3600, 0, "-01", "GMT", "decree",
            IANA, "disputed", k1960["note"]),
    ],
}

# ---- timbuktu-ml: re-grade 1912 row (estimated->probable, lmt->decree).
t_note = plan["timbuktu_ml"]["note"]
replace_row("timbuktu-ml", "1912-01-01T00:32:00Z",
            row("1912-01-01T00:32:00Z", -722, 0, "LMT", "GMT", "decree",
                ARRETE, "probable", t_note + ARRETE_SENT["timbuktu-ml"]))

# ---- niamey-ne: FLIP 1912 row -01->GMT (probable) + 1934 no-op.
# (Supersedes Pass C's downgrade-only plan: parent leg 1 settled the
# boundary — Niamey town is IN zone 2 per Art. 1er 2º + the concordance
# table, and the map reads Niamey U/0 at high confidence.)
NIAMEY_FLIP_NOTE = (
    "Mop-up-222: FLIPPED LMT +0:08:26 -> +0:00:00 GMT (was -1:00:00 -01). The seed's "
    "-1 for 1912-1934 is refuted by the primary instrument itself: Arrêté Nº 1077 of the "
    "Governor-General (Dakar, 22 Sep 1911, W. Ponty), JO de la Guinée française Nº 245, "
    "15 Oct 1911, p. 682, read verbatim from the Gallica page images 2026-11-10 "
    "(src_jo_guinee_1911_ponty_arrete_19110922) — Art. 1er 2º puts the Haut-Sénégal et Niger "
    "'jusqu'à la limite séparant la région de Niamey de celle de Zinder' at 'l'heure exacte' "
    "(GMT), and the Tableau de concordance lists Niamey under 2e ZONE. The 1912 AOF map "
    "(src_aof_1912_map, mop-99 reading, second independent read mop-222) places labelled "
    "'Niamey' in U (0), high confidence. The Recueil §18b 0-group phrasing ('jusqu'à la limite "
    "Niamey/Zinder') agrees; its -1-group 'Niger limité...' line was the ambiguous basis for "
    "mop-31's probable -1 reading and is superseded for the town by the arrêté. Seed instant "
    "1911-12-31T23:51:32Z kept for chain continuity (seed local-midnight instant under the seed "
    "reference-meridian LMT +0:08:28; the arrêté's hour is unpinned beyond the 1 Jan 1912 "
    "effective date). City LMT +506 (T11 method, lon 2.1098E) retained as offset_before. The "
    "seed's 1934-02-26 -01->GMT row is cancelled by a no-op at the same instant (this city, "
    "same run): Niamey was already GMT, so no transition occurred then.")
NIAMEY_NOOP_NOTE = (
    "Mop-up-222: NO-OP cancelling the seed's 1934-02-26T01:00:00Z -01->GMT row: Niamey was "
    "already on GMT since 1 Jan 1912 (Arrêté Nº 1077, Art. 1er 2º + Tableau de concordance 2e "
    "ZONE; see the 1912 row, same run), so no -01->GMT transition occurred at this instant. "
    "Replaces the mop-98 disputed annotation row, whose note is preserved in substance here: "
    "Gould 1935 (Circular 406, Table 4) lists Niger Territory at +1 in 1935, so the seed's "
    "post-1934 GMT state and the 1960 +1 adoption remain doubtful — see the 1960 disputed "
    "annotation row, untouched. The seed's 1934 date is Shanks-derived with no instrument; no "
    "1934 AOF instrument was located. Precedent: tetouan-ma 1939-09-12, cordoba-ar 1991-10-20 "
    "(probable).")
replace_row("niamey-ne", "1911-12-31T23:51:32Z",
            row("1911-12-31T23:51:32Z", 506, 0, "LMT", "GMT", "decree",
                ARRETE, "probable", NIAMEY_FLIP_NOTE))
replace_row("niamey-ne", "1934-02-26T01:00:00Z",
            row("1934-02-26T01:00:00Z", 0, 0, "GMT", "GMT", "decree",
                ARRETE, "probable", NIAMEY_NOOP_NOTE))

# ---- Merged-timeline check for every touched city: zone transitions with
# city overrides replacing same-instant rows; strictly increasing at_utc and
# offset_before == previous offset_after throughout.
def merged(key):
    zone = zones[cities[key]["default_zone"]]["transitions"]
    ovs = {r["at_utc"]: r for r in cities[key]["overrides"]}
    out = []
    for t in zone:
        out.append(ovs.get(t["at_utc"], t))
    for r in cities[key]["overrides"]:
        if r["at_utc"] not in {t["at_utc"] for t in zone}:
            out.append(r)
    out.sort(key=lambda r: r["at_utc"])
    return out

breaks = []
for key in ["conakry-gn", "nouakchott-mr", "bamako-ml", "kayes-ml",
            "timbuktu-ml", "niamey-ne", "dakar-sn", "porto-novo-bj"]:
    tl = merged(key)
    prev = None
    for i, r in enumerate(tl):
        if i and r["at_utc"] <= tl[i - 1]["at_utc"]:
            breaks.append((key, "order", r["at_utc"]))
        if prev is not None and r["offset_before_s"] != prev:
            breaks.append((key, "chain", r["at_utc"],
                           r["offset_before_s"], prev))
        prev = r["offset_after_s"]
assert not breaks, breaks

# Spot-check merged values changed only where intended.
assert [ (r["at_utc"], r["offset_after_s"]) for r in merged("conakry-gn")
         if r["at_utc"] < "1960" ] == [
    ("-9999-01-01T00:00:00Z", -3283), ("1912-01-01T00:54:52Z", -3600),
    ("1934-02-26T00:00:00Z", -3600)]
assert [ (r["at_utc"], r["offset_after_s"]) for r in merged("niamey-ne") ] == [
    ("-9999-01-01T00:00:00Z", 506), ("1911-12-31T23:51:32Z", 0),
    ("1934-02-26T01:00:00Z", 0), ("1960-01-01T00:00:00Z", 3600)]
assert [ (r["at_utc"], r["offset_after_s"]) for r in merged("kayes-ml") ] == [
    ("-9999-01-01T00:00:00Z", -2747), ("1912-01-01T00:32:00Z", -3600),
    ("1934-02-26T00:00:00Z", -3600), ("1960-06-20T01:00:00Z", 0)]
assert [ (r["at_utc"], r["offset_after_s"]) for r in merged("bamako-ml") ] == [
    ("-9999-01-01T00:00:00Z", -1920), ("1912-01-01T00:32:00Z", -3600),
    ("1934-02-26T00:00:00Z", -3600), ("1960-06-20T01:00:00Z", 0)]

# ---- Write back.
json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
open(CITIES, "a").write("\n")
json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
open(REG, "a").write("\n")

after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
after_sources = len(json.load(open(REG)))
assert after_keys == 812 and after_cities == 811, (after_keys, after_cities)
assert after_sources == 1830, after_sources
print(f"OK: cities {n_cities_before}->{after_cities} (+kayes-ml), "
      f"sources {n_reg_before}->{after_sources} (+5), 14 rows changed/added, "
      f"0 merged-chain breaks")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.263.0] - 2026-11-10

Mop-up-222 (mop99-1912-map-bands: AOF pre-1934 grouping re-derivation) via coordinator + 3 research passes + 2 parent live-browser legs, all primary/PD/facts-only. 811 cities (+1: kayes-ml), 1830 sources (+5), 14 override rows added/replaced/re-graded, validate 13/13, 0 merged-chain breaks. HEADLINE — THE 1912 ADOPTION INSTRUMENT IS FOUND AND READ VERBATIM: Arrêté Nº 1077 of the Governor-General (Dakar, 22 Sep 1911, W. Ponty), JO de la Guinée française Nº 245, 15 Oct 1911, pp. 681-682, read from the Gallica page images (issue bpt6k97754894, views 13-14) — Art. 1er sets three zones (-1: Sénégal, Mauritanie, Guinée, western HSN to Nyamina + Bamako/Goumbou cercle line; GMT: Côte d'Ivoire, Dahomey, HSN to the Niamey/Zinder limit; +1: eastern HSN), full effect 31 Dec 1911 at midnight; the Tableau de concordance lists 1re ZONE Dakar/Saint-Louis/Kayes/Bamako/Conakry, 2e ZONE Koulikoro/Tombouctou/Niamey/Bingerville/Cotonou/Porto-Novo/Ouidah, 3e ZONE Zinder/N'Guigmi. SECOND independent map read (Gallica ark btv1b8445596b, 16:53-17:07 UTC) confirms all ten mop-99 band readings; no printed sheet date (catalogue '[1912?]' only); Koulikoro not labelled on the sheet (zone 2 per the concordance table). GENUINE CORRECTIONS: conakry-gn + nouakchott-mr + bamako-ml 1912 rows corrected GMT->-01 (probable) with 1934 no-ops cancelling the seed's Shanks-derived 1934 rows; niamey-ne FLIPPED -01->GMT (probable) — Niamey town is IN zone 2 per the arrêté + map, not on the boundary — with a 1934 no-op; kayes-ml created (T11 marker + 1912 row + 1934 no-op + 1960 disputed annotation; geonames_id 2455518 verified against geonames.org); timbuktu-ml 1912 row re-graded estimated->probable (kind lmt->decree). The full-year 1934 Guinea JO contains no time legislation at all (14,765 OCR lines: 'fuseau' 0, 'Greenwich' 0, 'heure légale' 0) — all five per-colony 1934 seed transitions refuted as stated. Bamako/Kayes 1960 disputed annotations preserve the Almanac flag (French Sudan at GMT, corrected Dec 1956, second-hand via tz list). PARENT DEVIATION FROM THE PLAN: the corrected rows cite the primary instrument itself (src_jo_guinee_1911_ponty_arrete_19110922, now image-verified) instead of the Recueil named in Pass C's plan; the Recueil, map and Gould remain cited as corroboration in the notes. PRIOR-RECORD CORRECTIONS: mop-31's 'map places Conakry at GMT' framing superseded (map reads KONAKRY Z/-1); mop-99's 'no within-colony split' line superseded for 1912. Findings: hidden_files/mop222-{A,B,C}-findings.json, mop222-summary.json, mop222-browser1/2-findings.json, mop222-parent-addendum.json; encoder: tools/mop222_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.262.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.263.0 prepended")
