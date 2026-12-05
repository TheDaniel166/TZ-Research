#!/usr/bin/env python3
"""Mop-up-149: t9b-m4-spanish-protectorate, 1956 Tetouan reversion re-route.

No row changes: no clock disposition was found on any of the three legs
(Rabat BO post-2286, BOE transfer instruments, July-Sept 1956 press).
Note-only update to the tetouan-ma 1956 estimated row, plus a framing
correction: the northern gazette was RENAMED, not ceased, in April 1956
(BVPH holds Boletin Oficial de la Zona Norte de Marruecos no. 17,
27 Apr 1956), so the July 1956 issues under the renamed title — not the
BOZP title — are the decisive next check.
"""
import json
import sys

BASE = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"
cities_path = f"{BASE}/data/cities.json"
reg_path = f"{BASE}/sources/registry.json"
zones_path = f"{BASE}/data/zones.json"

cities = json.load(open(cities_path))
reg = json.load(open(reg_path))
n_before = len(cities) - (1 if "_note" in cities else 0)
n_reg_before = len(reg)
tet = cities["tetouan-ma"]
n_tet_before = len(tet["overrides"])
row = [o for o in tet["overrides"] if o["at_utc"].startswith("1956-07-01")][0]
assert row["certainty"] == "estimated" and row["offset_before_s"] == 3600

ADDENDUM = (
    " Mop-up-149 (1 Nov 2026): three legs, no clock disposition anywhere, "
    "row UNCHANGED. (A) Rabat Bulletin officiel AFTER no. 2286 full-text "
    "searched via gazettes.africa OCR (heure / Tetouan / Tanger / zone nord): "
    "nos. 2287-2288, 2291-2304 (24 Aug-21 Dec 1956) and 2306-2309 (4-25 Jan "
    "1957) all negative — the Rabat-BO route is now exhausted through no. "
    "2309 except three archive gaps (nos. 2289, 2290, 2305: gazettes.africa "
    "404s, issues exist in print per rectificatifs) and no. 2299 bis "
    "(military-justice-code hors-serie, contents-identified only, subject "
    "matter excludes a clock disposition). (B) BOE transfer instruments: no "
    "BOE-published decree/order/agreement/ley transferring the northern "
    "zone Apr-Sep 1956 was found, and none of the instruments checked "
    "contains any time clause — the 7 Apr 1956 Declaration + Additional "
    "Protocol (full text read, UNTS vol. 1339 No. 22464) deliberately left "
    "the transfer to modalities agreed in common, and the Decreto de 21 de "
    "agosto de 1956 (BOE num. 263, 19 Sep 1956, p. 6031) is a Madrid-side "
    "renaming for the REMAINING territories, not a northern transfer "
    "instrument (text via reproduction; BOE scan not directly opened). "
    "(C) Press July-Sep 1956: no Tetouan clock report found; the CEPC "
    "Cronica del mundo arabe (5 Sep 1956, read in full) puts the Tetuan "
    "transfer 'during the month of July' after two commissions, with NO "
    "exact day and NO clock mention, while Iberica (15 July 1956) shows "
    "the commissions still prospective at 15 July — so 1 July specifically "
    "is NOT supported, and the transfer was staged (municipal handover "
    "in August 1956 per REALA 1962; a Comision de Traspasos still issuing "
    "dispositions 12 Aug 1956). ABC hemeroteca was NOT searched "
    "issue-by-issue (text fetch policy-blocked here, not a proven ABC "
    "paywall); La Vanguardia hemeroteca is subscription-gated; Diario de "
    "Africa (Tetuan daily 1945-1962) identified as the on-the-spot daily "
    "but no searchable July-Sep 1956 copy located. FRAMING CORRECTION: "
    "the 'BOZP ceased 6 Apr 1956' framing is WRONG — the gazette was "
    "renamed, not ceased. BVPH holds 'Boletin Oficial de la Zona Norte "
    "de Marruecos' no. 17, 27 Apr 1956 (citation via article footnote; "
    "the BVPH item page itself was not opened, HTTP 429, not retried), "
    "and the rename dates (13 Apr / 13 July 1956) rest on a single "
    "Arabic-Wikipedia-derived text mirrored by noor-book.com, NOT "
    "independently verified. The decisive next check is therefore the "
    "July 1956 issues under the RENAMED title in BVPH (holdings range "
    "and OCR searchability still unestablished), not a BOZP-title search "
    "and not the Madrid BOE. This estimated row stands."
)
assert "Mop-up-149" not in row["note"]
row["note"] = row["note"] + ADDENDUM

NEW_SOURCES = [
    ("src_ma_bo_1956_post2286",
     "Bulletin Officiel de l'Empire cherifien, nos. 2287-2304 and 2306-2309 (24 Aug 1956 - 25 Jan 1957)",
     "https://archive.gazettes.africa/archive/ma/1956/ma-bulletin-officiel-dated-1956-08-24-no-2287.pdf",
     "Mop-up-149 leg A: 20 issues full-text searched firsthand via gazettes.africa OCR (heure / Tetouan / Tanger / zone nord) — all negative for a northern-zone time disposition or extension of Moroccan legal time to the north. Gaps NOT searched: nos. 2289 (7 Sep), 2290 (14 Sep), 2305 (28 Dec) 1956 (gazettes.africa 404s) and no. 2299 bis (contents-identified only)."),
    ("src_un_ts_1339_22464_1956",
     "Joint Hispano-Moroccan Declaration with Additional Protocol, signed Madrid 7 April 1956 (UN Treaty Series vol. 1339, No. 22464)",
     "https://e85ty3xsocd.exactdn.com/uploads/2021/06/22113217/Convenio-Esp-Marr_1956_es.pdf",
     "Mop-up-149 leg B: Declaration (4 articles) + Protocol (6 articles) read in full — Protocol art. 2 leaves transfer to modalities agreed in common; NO date, NO staged timetable, NO time/clock clause anywhere. The Declaration was not BOE-published (registered with the UN only in 1983), so no BOE time clause should be expected from this route."),
    ("src_es_boe_decreto_1956_08_21",
     "Decreto de 21 de agosto de 1956 (Presidencia del Gobierno), cambio de denominacion de la Direccion General de Marruecos y Colonias (BOE num. 263, 19 Sep 1956, p. 6031)",
     "https://boe.es/gazeta/dias/1956/10/31/pdfs/A06895-06934.pdf",
     "Mop-up-149 leg B: arts. 1-3 read via a Sept-Oct 1956 legal-texts reproduction (BOE Gazeta scan for num. 263 NOT directly opened; BOE reference corroborated by Revista Aportes 2018 fn. 42 and others) — Madrid-side renaming for the REMAINING Spanish territories (Guinea, Ifni, Sahara, northern plazas), post-dating the July transfer; NO time clause. URL registered is the Oct 1956 BOE monthly index citing the Sept 1956 Orden, not the decree scan itself."),
    ("src_es_cepc_cronica_arabe_1956q3",
     "Cronica del mundo arabe, third-quarter 1956 chronicle, dated 5 September 1956 (Centro de Estudios Politicos y Constitucionales)",
     "https://www.cepc.gob.es/sites/default/files/2021-12/32385cao035097.pdf",
     "Mop-up-149 leg C: read in full; 'hora' hits only the substring in 'ahora', 'reloj' zero. Transfer effected in Tetuan 'during the month of July' 1956 after two transfer commissions; High Commissioner post suppressed in August. Month precision only — NO exact day, NO clock mention."),
    ("src_es_iberica_19560715",
     "Iberica por la libertad, vol. 4, nos. 7-8, 15 July 1956, 'Resumen de noticias: Las negociaciones hispano-marroquies' (Biblioteca Virtual Miguel de Cervantes)",
     "https://www.cervantesvirtual.com/portales/maria_jose_alonso_seoane/obra-visor/volumen-4-n-7--8-15-de-julio-de-1956/html/dcda28a2-2dc6-11e2-b417-000475f5bda5_2.html",
     "Mop-up-149 legs B/C: contemporary report of the 11 June 1956 Madrid talks — after three days the communique agreed only to send commissions to Tetuan 'in the coming weeks'; at 15 July the transfer commissions had not yet done their work. NO clock mention. Facts only; no long quotation used."),
    ("src_es_bvph_boznm_1956_04_27",
     "Boletin Oficial de la Zona Norte de Marruecos, no. 17, 27 April 1956 (Biblioteca Virtual de Prensa Historica, Ministerio de Cultura)",
     "https://prensahistorica.mcu.es/es/catalogo_imagenes/grupo.do?path=2000608709",
     "Mop-up-149 leg B supplement: single-issue citation via an article footnote — proves the northern gazette was publishing 27 Apr 1956 under the RENAMED title, correcting the 'BOZP ceased 6 Apr 1956' framing to 'renamed, not ceased'. The BVPH item page itself was NOT opened (HTTP 429, not retried); holdings range and July 1956 digitisation/OCR status are NOT established by this entry. Rename dates 13 Apr / 13 July 1956 rest on a single Arabic-Wikipedia-derived text (mirrored by noor-book.com), not independently verified."),
]
for sid, title, url, note in NEW_SOURCES:
    assert sid not in reg, sid
    reg[sid] = {
        "id": sid,
        "title": title,
        "url": url,
        "license": "Public domain — official government gazette / UN document / historical periodical (facts only).",
        "attribution": "See title; digitized by archive.gazettes.africa / UN / Cervantes Virtual / BVPH as applicable.",
        "note": note,
    }

# Merged-chain check for tetouan-ma vs the Africa/Casablanca seed.
zones = json.load(open(zones_path))
seed = zones["Africa/Casablanca"]["transitions"]
merged = {t["at_utc"]: t for t in seed}
for r in tet["overrides"]:
    merged[r["at_utc"]] = r
seq = [merged[k] for k in sorted(merged)]
for prev, cur in zip(seq, seq[1:]):
    if prev["offset_after_s"] != cur["offset_before_s"]:
        raise AssertionError(
            "merged chain break at %s: before %r, prev after %r"
            % (cur["at_utc"], cur["offset_before_s"], prev["offset_after_s"]))
print("merged chain OK over %d merged rows" % len(seq))

with open(cities_path, "w", encoding="utf-8") as f:
    json.dump(cities, f, indent=2, ensure_ascii=False)
    f.write("\n")
with open(reg_path, "w", encoding="utf-8") as f:
    json.dump(reg, f, indent=2, ensure_ascii=False)
    f.write("\n")
sys.path.insert(0, f"{BASE}/tools")
from compile_tzdata import regenerate_attributions
regenerate_attributions(BASE)

cities2 = json.load(open(cities_path))
n_after = len(cities2) - (1 if "_note" in cities2 else 0)
assert n_after == n_before, (n_before, n_after)
assert len(cities2["tetouan-ma"]["overrides"]) == n_tet_before
assert len(json.load(open(reg_path))) == n_reg_before + 6
print("cities: %d -> %d; tetouan overrides: %d; sources: %d -> %d"
      % (n_before, n_after, n_tet_before, n_reg_before, n_reg_before + 6))
print("mop-up-149: encode OK")
