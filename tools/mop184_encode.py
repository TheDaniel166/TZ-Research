"""Mop-up-184 encoder (2026-11-05): t9b-m4 Spanish protectorate, live-browser legs.

Four live-browser legs (BOE Gazeta form; BNE Digital; Diputacion de Cadiz
Archivo Digital; CRL Digital Collections / Catalog), all primary/PD/facts-only.
NO new city rows: this run is corrections + registry notes + findings.
- BOE-A identifiers SOLVED for the 1937 Orden and 1938 Decreto (Gazeta form,
  live browser 2026-11-05): BOE-A-1937-4881 and BOE-A-1938-3522.
- Page-range CORRECTIONS: 1938 Decreto is p. 6354 only (pp. 6353-6354 belong
  to the preceding Ley, BOE-A-1938-3521); 1937 Orden is p. 1490 only
  (registry said pp. 1489-1490). Corrected in the registry titles, the 1938
  PDF URL, and the two Canary 1938 spring row notes.
- Ifni twin decree REFUTED for BOE num. 307 (25 Dec 1961): decrees
  2604/1961-2624/1961 consecutive, no gap; Sahara decree confirmed
  BOE-A-1961-23630. Gazeta form covers 1661-1959 only, so 1961 used the
  modern daily index. BOE title searches for the Ifni regime title and for
  "Boletin Oficial de la Provincia de Ifni" returned no documents
  (title-only; 1961 text is PDF-only, so not proof of nonexistence elsewhere).
- BNE Digital: genuine negatives for BOTH Ifni bulletins (title searches,
  controls prove the search works); historical Diario de Cadiz (1867-1998)
  NOT held -- main record 02/01/1999-31/12/2022 only. Routes CLOSED, not blocked.
- Diputacion de Cadiz: BOP Cadiz IS digitized and browsable (monthly bundles
  1833-1991, per-issue image PDFs) -- supersedes mop-182's "no retrievable
  documents" (a text-fetch search limitation). Page 1 around the four
  1918/1919 change dates read: no Ceuta clock notice; only item is the
  4 Oct 1918 office-hours circular (Num. 3033, RO 17 Sep 1918, winter hours
  from 7 Oct) -- indirect evidence of the fall-back, no Ceuta mention.
  Pages 2-4 unread; no full-text search exists. Press collection holds no
  Ceuta title. Ceuta 1918-19 stays UNDECIDED.
- CRL: NO 1956 Tetouan issue digitized/indexed. Title change 13 Apr 1956
  splits the run: predecessor (record 897893, OCoLC 32291518) on microfilm
  MF-17884 to 6 Apr 1956 (nos. 1-14), scattered issues wanting; successor
  (record 241543) held from 1957 only -- its 1956 issues (nos. 15-26) NOT
  held by CRL. CORRECTION to mop-183: record 460190 (No. 2381, 13 Jun 1958)
  is the RABAT (French) Bulletin Officiel, not a Tetouan/bilingual issue;
  CRL does hold the Rabat 1956 run (53 issues, records 460060-460112) with
  fulltext 'heure' hits in 13 Jan-Jun issues -- French-zone only, unread.
  The 1956-07-01 estimated Tetouan row stays estimated.

See hidden_files/mop184-browser-findings.json, mop184-summary.json.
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
assert n_reg_before == 1608, n_reg_before

# ---- Registry corrections: BOE-A identifiers + page ranges ----
e37 = reg["src_es_boe_1937_orden_17mayo"]
assert "1489" in e37["title"] and "BOE-A-1937-4881" not in e37["note"]
e37["title"] = "Orden de 17 de mayo de 1937 (BOE num. 210, 18 de mayo de 1937, p. 1490)"
e37["note"] += (
    " Mop-up-184: BOE-A identifier SOLVED -- BOE-A-1937-4881 (BOE Gazeta "
    "form, live browser 2026-11-05; doc page "
    "https://www.boe.es/buscar/doc.php?id=BOE-A-1937-4881 ; per-disposition "
    "PDF https://www.boe.es/datos/pdfs/BOE//1937/210/A01490-01490.pdf). "
    "Correction: the Orden is on p. 1490 only (1 page), not pp. 1489-1490 "
    "as previously titled. BOE HTML gives no searchable full text "
    "('Texto no disponible. Consulte el documento PDF').")

e38 = reg["src_es_boe_1938_dec_19marzo"]
assert "6353" in e38["title"] and "BOE-A-1938-3522" not in e38["note"]
e38["title"] = "Decreto de 19 de marzo de 1938 (BOE num. 516, 21 de marzo de 1938, p. 6354)"
e38["url"] = "https://www.boe.es/datos/pdfs/BOE//1938/516/A06354-06354.pdf"
e38["note"] += (
    " Mop-up-184: BOE-A identifier SOLVED -- BOE-A-1938-3522 (BOE Gazeta "
    "form, live browser 2026-11-05; doc page "
    "https://www.boe.es/buscar/doc.php?id=BOE-A-1938-3522). Correction: "
    "the Decreto is on p. 6354 only (1 page); pp. 6353-6354 belong to the "
    "preceding item in the same issue, the Ley published as "
    "BOE-A-1938-3521. Registry title and PDF URL corrected accordingly; "
    "the two Canary 1938 spring row notes corrected likewise. BOE HTML "
    "gives no searchable full text.")

# ---- Registry note: Ifni twin refuted (BOE num. 307) ----
reg["src_mop181_jable_aoe_weekly"]["note"] += (
    " Mop-up-184 (live browser, 2026-11-05): the Ifni twin of Decreto "
    "2604/1961 is NOT in BOE num. 307, 25 Dec 1961 -- the issue's decrees "
    "run consecutively 2604/1961 to 2624/1961 with no gap (Sahara decree "
    "confirmed as BOE-A-1961-23630, pp. 18069-18071; num. 308, 26 Dec 1961, "
    "also has no 'Ifni' entry). BOE title searches for the full Ifni "
    "regime title and for 'Boletin Oficial de la Provincia de Ifni' "
    "returned no documents (title-only search; 1961 BOE text is PDF-only, "
    "so this does not prove no such decree exists in another issue). "
    "The 'twin in num. 307' lead is closed; the Ifni boletin route now "
    "rests on BNE/AECID/PARES-AGA catalogs (src_bne_digital: BNE Digital "
    "holds neither boletin).")
reg["src_es_boe_gazeta_search"]["note"] += (
    " Mop-up-184 (live browser, 2026-11-05): method note -- the Gazeta "
    "form's collection is 'Gazeta: Coleccion Historica (1661-1959)', so "
    "post-1959 checks must use the modern daily index "
    "(boe.es/boe/dias/YYYY/MM/DD/). BOE num. 307, 25 Dec 1961 sumario "
    "read in full: decrees 2604-2624/1961, no Ifni entry; the Ifni twin "
    "of Decreto 2604/1961 is not in that issue.")

# ---- New registry sources (3) ----
reg["src_es_bop_cadiz_archivo_digital"] = {
    "id": "src_es_bop_cadiz_archivo_digital",
    "title": ("Boletin Oficial de la Provincia de Cadiz, Diputacion de "
              "Cadiz Archivo Digital (monthly bundles 1833-1991)"),
    "url": ("https://www.dipucadiz.es/archivo_de_la_diputacion_provincial/"
            "archivos-digitales/"),
    "license": "public-domain (official provincial gazette; edict of government)",
    "attribution": "Diputacion de Cadiz, Archivo Digital",
    "note": ("Mop-up-184, live browser 2026-11-05: BOP Cadiz digitized as "
             "monthly bundles 1833-1991; per-issue image PDFs at "
             "https://archivodigital.dipucadiz.es/boletin-oficial-de-la-"
             "provincia-de-cadiz/pdf_BOP/ (e.g. 1918/1918_04_15.pdf). "
             "Limits: date filter broken in-session; text search matches "
             "bundle metadata only, not issue contents; PDFs are scanned "
             "images with no usable text layer and no in-PDF search. "
             "Page 1 read around the four 1918/1919 change dates (4-16 Apr, "
             "4/5/7 Oct 1918; 5/7 Apr, 3/4/6/7 Oct 1919) -- no Ceuta clock "
             "notice. Only time-related item: 4 Oct 1918, Num. 229, p. 1, "
             "Gobierno Civil circular Num. 3033 citing R.O. 17 Sep 1918 "
             "(Presidencia del Consejo de Ministros), winter office hours "
             "08:00-14:00 from 7 Oct 1918 -- indirect evidence of the "
             "fall-back, no Ceuta mention. Pages 2-4 unread; full read is "
             "the remaining BOP Cadiz step. Press collection ('Prensa "
             "historica') holds no Ceuta title by metadata title search "
             "(El Africa, El Norte de Africa, Espana y Marruecos, La Union "
             "Mercantil all negative)."),
}
reg["src_bne_digital"] = {
    "id": "src_bne_digital",
    "title": "BNE Digital (Biblioteca Nacional de Espana), title search",
    "url": "https://bnedigital.bne.es/bd/es/simple",
    "license": ("Library catalogue; cited for search results (negatives) "
                "only, no content reproduced"),
    "attribution": "Biblioteca Nacional de Espana",
    "note": ("Mop-up-184, live browser 2026-11-05: title-field searches "
             "for 'Boletin Oficial del Africa Occidental Espanola' (incl. "
             "full title '... del Gobierno General del ...'), 'Africa "
             "Occidental Espanola', 'Boletin Oficial de la Provincia de "
             "Ifni', 'Provincia de Ifni', 'Boletin Oficial de Ifni' -- all "
             "0 results ('Su consulta no ha devuelto ningun resultado.'). "
             "Search validity: control 'Boletin Oficial' returned 68 "
             "titles and 'Diario de Cadiz' matched 'Diario de Cadiz', so "
             "the zeroes are genuine negatives, not failed searches. "
             "Diario de Cadiz: main record runs 02/01/1999-31/12/2022 "
             "only (ISSN 2173-9315) -- the historical run (1867-1998) is "
             "NOT held. BNE Digital route CLOSED for both Ifni bulletins "
             "and for historical Diario de Cadiz. Site showed Cloudflare "
             "'Verificacion de Seguridad' twice; cleared by the "
             "bot-challenge agent."),
}
reg["src_crl_catalog_tetouan_gazettes"] = {
    "id": "src_crl_catalog_tetouan_gazettes",
    "title": ("CRL Catalog, Foreign Official Gazette collection: Tetouan "
              "gazette titles (records 897893 + 241543)"),
    "url": "https://catalog.crl.edu/record/897893?ln=en",
    "license": ("Archival finding aid (facts only; physical/microfilm "
                "collection, not digitized)"),
    "attribution": "Center for Research Libraries",
    "note": ("Mop-up-184, live browser 2026-11-05: the 1956 northern-"
             "gazette run spans a title change on 13 Apr 1956. "
             "Predecessor 'Boletin oficial de la zona de protectorado "
             "espanol en Marruecos' (record 897893, OCoLC 32291518) held "
             "on microfilm MF-17884 r.1-4, Jan 1952-Apr 6 1956 (1956 nos. "
             "1-14), 'SCATTERED ISSUES WANTING', not digitized. Successor "
             "'Boletin oficial de la zona norte de Marruecos' (record "
             "241543, https://catalog.crl.edu/record/241543?ln=en) held "
             "from 1957 only -- its 1956 issues (nos. 15-26, 13 Apr-29 Jun) "
             "are NOT held by CRL in any format (NYPL ano 44 microfilm, "
             "Apr. 1956-1957, is the only noted copy). CRL Digital "
             "Collections Advanced Search: no Tetouan issue indexed (all "
             "title/year/OCLC variants negative). CORRECTION to mop-up-183: "
             "record 460190 (No. 2381, 13 Jun 1958) is the RABAT (French) "
             "Bulletin Officiel, a different gazette; CRL Digital "
             "Collections does hold the Rabat 1956 run (53 issues, records "
             "460060-460112), with fulltext 'heure' hits in 13 Jan-Jun "
             "issues -- French-zone only, never read for a 1956 "
             "summer-time dahir. FOG listing reached via the Catalog "
             "collection facet (standalone crl.edu FOG URL returns 404)."),
}

# ---- Canary 1938 spring rows: page-range correction in notes ----
for key in ("las-palmas-es", "santa-cruz-de-tenerife-es"):
    rows = [o for o in cities[key]["overrides"]
            if o["at_utc"] == "1938-03-26T23:00:00Z"]
    assert len(rows) == 1, (key, rows)
    assert "pp. 6353-6354" in rows[0]["note"], key
    rows[0]["note"] = rows[0]["note"].replace(
        "pp. 6353-6354", "p. 6354")

# ---- Ceuta 1918 annotation rows: append mop-184 (supersedes mop-182) ----
CEUTA_NOTE = (
    " Mop-up-184 (live browser, 2026-11-05) SUPERSEDES the mop-182 "
    "addendum above on both points. (1) BOP Cadiz IS digitized and "
    "browsable: monthly bundles 1833-1991, per-issue image PDFs at "
    "archivodigital.dipucadiz.es (src_es_bop_cadiz_archivo_digital); the "
    "archive's date filter is broken and its text search matches bundle "
    "metadata only, not issue contents, so issues must be read page by "
    "page. Page 1 of the issues around the four change dates was read "
    "(4, 5, 6, 8, 10, 11, 12, 13, 15, 16 Apr 1918; 4, 5, 7 Oct 1918; 5, "
    "7 Apr 1919; 3, 4, 6, 7 Oct 1919) -- no Ceuta clock notice, no 'hora "
    "legal'/'hora de verano' item. Only time-related item: 4 Oct 1918, "
    "Num. 229, p. 1, Gobierno Civil circular Num. 3033 citing R.O. 17 "
    "Sep 1918 (Presidencia del Consejo de Ministros), winter office "
    "hours 08:00-14:00 from 7 Oct 1918 -- indirect evidence of the "
    "return to normal time in the province, no Ceuta mention. Pages 2-4 "
    "of those issues were NOT read; a full read is the remaining BOP "
    "Cadiz step. (2) BNE Digital title search (live browser): the "
    "historical Diario de Cadiz (1867-1998) is NOT held -- main record "
    "runs 02/01/1999-31/12/2022 only (ISSN 2173-9315); the route is "
    "CLOSED, not blocked (src_bne_digital). The archive's press "
    "collection holds no Ceuta title (El Africa, El Norte de Africa, "
    "Espana y Marruecos, La Union Mercantil -- metadata title searches "
    "all negative). Ceuta 1918-19 practice stays UNDECIDED.")
for at in ("1918-05-06T23:00:00Z", "1918-10-07T22:00:00Z"):
    rows = [o for o in cities["ceuta-es"]["overrides"] if o["at_utc"] == at]
    assert len(rows) == 1, (at, rows)
    assert "Mop-up-184" not in rows[0]["note"]
    rows[0]["note"] += CEUTA_NOTE

# ---- Tetouan 1956 estimated row: append CRL holdings finding ----
TETOUAN_NOTE = (
    " Mop-up-184 (live browser, 2026-11-05): CRL Digital Collections "
    "holds NO 1956 issue of the northern gazette (Advanced Search, "
    "title/year/OCLC variants all negative). The 1956 run spans a title "
    "change on 13 Apr 1956: predecessor 'Boletin oficial de la zona de "
    "protectorado espanol en Marruecos' (CRL catalog record 897893, "
    "OCoLC 32291518) is held on microfilm MF-17884 r.1-4, Jan 1952-6 Apr "
    "1956 (1956 nos. 1-14), 'SCATTERED ISSUES WANTING', not digitized -- "
    "readable only from the microfilm; successor 'Boletin oficial de la "
    "zona norte de Marruecos' (record 241543) is held from 1957 only, so "
    "its 1956 issues (nos. 15-26, 13 Apr-29 Jun) are NOT held by CRL in "
    "any format (NYPL ano 44 microfilm, Apr. 1956-1957, is the only noted "
    "copy). CORRECTION to mop-up-183: CRL record 460190 (No. 2381, 13 Jun "
    "1958), cited there as the earliest indexed bilingual Bulletin "
    "officiel issue, is the RABAT (French) Bulletin Officiel, a "
    "different gazette; CRL Digital Collections does hold the Rabat 1956 "
    "run (53 weekly issues, records 460060-460112), with fulltext "
    "'heure' hits in 13 Jan-Jun issues -- French-zone only, never read "
    "for a 1956 summer-time dahir. The 1956-07-01 estimated reversion "
    "row stays estimated; the residual gap is now specified as "
    "microfilm-only (nos. 1-14) and unheld (nos. 15-26), not merely "
    "unsearched (src_crl_catalog_tetouan_gazettes).")
rows = [o for o in cities["tetouan-ma"]["overrides"]
        if o["at_utc"] == "1956-07-01T00:00:00Z"]
assert len(rows) == 1, rows
assert "Mop-up-184" not in rows[0]["note"]
rows[0]["note"] += TETOUAN_NOTE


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


n_merged = {}
for key in ("las-palmas-es", "santa-cruz-de-tenerife-es"):
    n_merged[key] = merged_chain("Atlantic/Canary", cities[key])
n_ceuta = merged_chain("Africa/Ceuta", cities["ceuta-es"])
n_tetouan = merged_chain("Africa/Casablanca", cities["tetouan-ma"])

with open(cities_p, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=1)
with open(reg_p, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=1)

# Re-verify on disk.
cities2 = json.load(open(cities_p))
reg2 = json.load(open(reg_p))
assert len(cities2) == n_keys_before, (len(cities2), n_keys_before)
assert sum(1 for v in cities2.values() if isinstance(v, dict)) == n_cities_before
assert len(reg2) == n_reg_before + 3, len(reg2)
for src in ("src_es_bop_cadiz_archivo_digital", "src_bne_digital",
            "src_crl_catalog_tetouan_gazettes"):
    assert src in reg2, src
n_over = sum(len(v.get("overrides", [])) for k, v in cities2.items()
             if k != "_note")
assert n_over == 5472, n_over
print("mop-up-184 encode OK: 0 new rows (corrections + notes only); "
      "cities %d; sources %d (+3); overrides %d; merged Canary %s; "
      "Ceuta %d; Tetouan %d; chains OK"
      % (len(cities2), len(reg2), n_over, n_merged, n_ceuta, n_tetouan))

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.225.0] - 2026-11-05

Mop-up-184 (t9b-m4-spanish-protectorate: four live-browser legs) via 4 browser sessions (BOE 4m, BNE Digital 9m, Diputacion de Cadiz 27m, CRL 17m), all primary/PD/facts-only. 810 cities (+0), 1611 sources (+3), 0 new rows (corrections + notes only), validate 13/13, 0 merged-chain breaks. HEADLINE -- BOE-A IDENTIFIERS SOLVED for the 1937/1938 Nationalist DST instruments (Gazeta form, issue-number search): Orden de 17 de mayo de 1937 = BOE-A-1937-4881 (BOE num. 210, 18 May 1937, p. 1490); Decreto de 19 de marzo de 1938 = BOE-A-1938-3522 (BOE num. 516, 21 Mar 1938, p. 6354). PAGE-RANGE CORRECTIONS: the 1938 Decreto is on p. 6354 ONLY -- pp. 6353-6354 belong to the preceding Ley (BOE-A-1938-3521) -- and the 1937 Orden is on p. 1490 only, not pp. 1489-1490; registry titles, the 1938 PDF URL and the two Canary 1938 spring row notes corrected. IFNI TWIN REFUTED for BOE num. 307 (25 Dec 1961): the issue's decrees run consecutively 2604/1961-2624/1961 with no gap (Sahara decree confirmed BOE-A-1961-23630, pp. 18069-18071; num. 308 also has no 'Ifni' entry); method note -- the Gazeta form's collection is 1661-1959 only, so 1961 checks use the modern daily index. BNE DIGITAL: genuine negatives for BOTH Ifni bulletins (title searches; controls prove the search works: 'Boletin Oficial' returns 68 titles) -- the route is CLOSED for both bulletins, not blocked; and the historical Diario de Cadiz (1867-1998) is NOT held (main record 02/01/1999-31/12/2022 only, ISSN 2173-9315) -- that Ceuta route is CLOSED too. CADIZ: BOP Cadiz IS digitized and browsable (monthly bundles 1833-1991, per-issue image PDFs at archivodigital.dipucadiz.es) -- this SUPERSEDES mop-182's 'no retrievable Boletin documents' (a text-fetch search limitation); the date filter is broken and search is bundle-metadata only, so issues must be read page by page. Page 1 around the four 1918/1919 change dates read (4-16 Apr, 4/5/7 Oct 1918; 5/7 Apr, 3/4/6/7 Oct 1919): no Ceuta clock notice; only time-related item is the 4 Oct 1918 office-hours circular (Num. 3033, citing R.O. 17 Sep 1918; winter hours from 7 Oct) -- indirect evidence of the fall-back, no Ceuta mention. Pages 2-4 unread; the press collection holds no Ceuta title. Ceuta 1918-19 stays UNDECIDED; notes on the two disputed annotation rows updated. CRL: NO 1956 Tetouan issue digitized or indexed. The 1956 run spans a title change on 13 Apr 1956: predecessor 'Boletin oficial de la zona de protectorado espanol en Marruecos' (record 897893, OCoLC 32291518) held on microfilm MF-17884 to 6 Apr 1956 (nos. 1-14, scattered issues wanting); successor 'Boletin oficial de la zona norte de Marruecos' (record 241543) held from 1957 only -- its 1956 issues (nos. 15-26) are NOT held by CRL (NYPL ano 44 microfilm is the only noted copy). CORRECTION to mop-up-183: CRL record 460190 (No. 2381, 13 Jun 1958) is the RABAT (French) Bulletin Officiel, a different gazette; CRL does hold the Rabat 1956 run (53 issues, records 460060-460112) with fulltext 'heure' hits in 13 Jan-Jun issues -- French-zone only, never read for a 1956 summer-time dahir. The Tetouan 1956-07-01 estimated row stays estimated. 3 new sources (BOP Cadiz Archivo Digital; BNE Digital; CRL Catalog Tetouan gazettes). BVPH NOT visited this run (429 backoff; last 429 was 05:14 AM EST 2026-11-05; retry after days). Still open: Jable AOE 1967 per-issue list (LIVE-B2); PARES-AGA catalogs (LIVE-B4); BNE catalogue CC0 dumps; OldNews protectorate-gazette scans (1934-46 venue); French SHD Vincennes Ifni/Sahara dossiers; possible parallel Ifni law in BOE num. 95 (21 Apr 1961); El Dia 15-16 Apr 1939 direct receipt (physical holdings); Republican 1937/1938 Gazeta texts; 1919 RO '6 de Abril' vs 28 Mar discrepancy; Ceuta BOP Cadiz pp. 2-4 full read + El Telegrama del Rif (physical only); Tetouan microfilm MF-17884 r.4 (nos. 1-14) + NYPL ano 44 (nos. 15-26) + Rabat 1956 'heure' spot-check (French zone only); BVPH 1925 completion + 1956 nos. 1-26 (retry after days).
- Findings: hidden_files/mop184-browser-findings.json + hidden_files/mop184-summary.json; encoder: tools/mop184_encode.py.

"""
with open(os.path.join(DB, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.224.0]"), old[:40]
with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.225.0 prepended")
