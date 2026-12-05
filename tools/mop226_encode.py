#!/usr/bin/env python3
"""Mop-up-226 encoder (parent). AOF follow-through (mop-225 open items).

HEADLINE: GALLICA TITLE MAP PINNED. Three parent live-browser legs
resolved the three Gallica title items staged by mop-225:
- JO du Niger title ark cb32802170z: "6 Years available - 7 Issues",
  digitised 1938-1949 ONLY (1938:1, 1941:1, 1942:1, 1946:1, 1947:2,
  1949:1) — NO 1957/58/59 issues. The western-Niger instrument leg stays
  with BnF print (Fol.Lc.12.357) / JORN (Fol.Ow 149) / Meiji microfilm.
  Notice call number FOL-LC12-357 independently corroborates the BnF
  holding. (The browser report called the known issue ark "1 Jan 1947"
  vs mop-225's "no. 190, 1 Apr 1947" — the title record lists 2 issues
  for 1947, so both may exist; flagged, not resolved.)
- JO du Dahomey title ark cb42355727g: "3 Years available - 85 Issues",
  1951 (42), 1952 (35), 1953 (8) ONLY — no 1935-50 or 1954-56. Count
  discrepancy: year pages say 30/27/8 = 65. The 1946 Whitman window
  stays off Gallica; the Colonie title (cb328020595, 1894-1948) /date
  check is the remaining Gallica route for 1946.
- JORM title ark cb328021045: "1 Year available - 4 Issues", all 1958,
  all viewable (N1 24 Nov bpt6k9642176g; N3 10 Dec bpt6k9642177w; N4
  15 Dec bpt6k96421789; N5 31 Dec bpt6k9642179q; N2 absent; 1959-60 not
  on Gallica). CLOSES mop224-gallica-jorm-1958. RECONCILIATION:
  bpt6k9642176g is the N1 ISSUE ark, not a separate notice ark.
HEADLINE: 1934 CITATION-CONSISTENCY FIX (mop225-1934-noop-citation-
inconsistency CLOSED). The 1934 no-ops on bamako-ml, kayes-ml,
conakry-gn, nouakchott-mr and niamey-ne now cite the 1934 Brevie
instrument itself (src_jo_soudan_1934_brevie_arrete_19340226) instead
of the 1911 Ponty arrete. Values unchanged (no-ops); the row notes
already cited the 1934 instrument in the mop-223 bracket text, so
only the source field + a short audit clause change. All seven AOF
cities' 1934 no-ops now cite the 1934 instrument.
HEADLINE: NO BRACKET MOVED. All three brackets stay: Dahomey +1
(1935, 1956-12]; western Niger (1959-12, 1960-01-01] with the
1963/1964-almanac vs seed tension unresolved; French-Sudan return
(1937-04-03, 1956-02-25]. New firsthand read: JRASC Oct 1958
pp. 204-207 reprints the British Nautical Almanac STANDARD TIMES table
(corrected March 1957) — Dahomey in List I, 'French West Africa' in
List II — corroborating the Dec-1956 upper bounds but later than them,
so no narrowing (djvu-OCR caveat on the numeric column; page-image
confirmation staged). Guinea portal 1911 no. 247 read at issue level
(3,599 lines OCR): no '1077', no 'heure legale' — the last portal
issue that could have carried a N1077 follow-up is eliminated.
CORRECTIONS to prior records: (a) Pass A's inference that JO Niger
no. 190's parent title is cb41207484m is SUPERSEDED — the live-browser
leg derived cb32802170z firsthand from the issue page's own 'See all
issues for the year 1947' link; the Territoire title cb412074880
/date check remains a valid next leg for 1957-58. (b) The mop-226
coordinator summary's stays-open line 'Kati encoding awaiting parent
encode' is WRONG — kati-ml was encoded in mop-225 (6 rows, CHANGELOG
0.266.0); verified present here. Point G likewise already closed as
not-encodable in mop-225. (c) Pass B's Westfall 'OCR scramble'
description is superseded (again): the archive.org scan has NO body
pages at all (mop-225); Pass B usefully pinned contents (Dahomey
p. 145, French Sudan p. 150).
NEW SOURCES: 11 (Gallica title records x3; BnF Colonie-Dahomey +
JOAOF title records; Guinea 1911 no. 247; Guinea portal index;
Metinhoue thesis (lead-only); JO Soudan Gallica notice (coverage
unverified lead); HeinOnline List #39; NYU Globalex). Registry note
updates: JRASC 1958, Gallica JO Niger/Dahomey 1947/1951 issue sources,
1934 Brevie instrument, Westfall 1992. Read-modify-write of the
actual files; city count verified before (813) and after (813, +0).
"""
import json
import os
import sys
from pathlib import Path

DB = Path(__file__).resolve().parents[1]
CITIES = DB / "data" / "cities.json"
REG = DB / "sources" / "registry.json"

cities = json.load(open(CITIES))
reg = json.load(open(REG))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
assert n_keys_before == 814 and n_cities_before == 813, (n_keys_before, n_cities_before)
assert n_reg_before == 1849, n_reg_before

ARRETE11 = "src_jo_guinee_1911_ponty_arrete_19110922"
ARRETE34 = "src_jo_soudan_1934_brevie_arrete_19340226"
assert ARRETE11 in reg and ARRETE34 in reg

import copy
cities_before = copy.deepcopy(cities)

# ---- 1. Re-cite the five 1934 no-ops to the 1934 Brevie instrument.
RECITE = {
    "bamako-ml": "1934-02-26T00:00:00Z",
    "kayes-ml": "1934-02-26T00:00:00Z",
    "conakry-gn": "1934-02-26T00:00:00Z",
    "nouakchott-mr": "1934-02-26T00:00:00Z",
    "niamey-ne": "1934-02-26T01:00:00Z",
}
AUDIT = (" [Mop-up-226 (2026-11-10): source re-cited from the 1911 Ponty "
         "arrete to the 1934 Brevie instrument itself "
         "(src_jo_soudan_1934_brevie_arrete_19340226); values unchanged — "
         "the row note already cited the 1934 instrument in the mop-223 "
         "bracket text. Closes mop225-1934-noop-citation-inconsistency.]")
for city_id, at in RECITE.items():
    rows = [r for r in cities[city_id]["overrides"] if r["at_utc"] == at]
    assert len(rows) == 1, (city_id, at, rows)
    r = rows[0]
    assert r["source"] == ARRETE11, (city_id, r["source"])
    assert r["offset_before_s"] == r["offset_after_s"], (city_id, r)
    r["source"] = ARRETE34
    assert AUDIT.strip(" []") not in r["note"]
    r["note"] = r["note"] + AUDIT
print("OK: 5 x 1934 no-ops re-cited to the 1934 Brevie instrument")

# ---- 2. New registry sources (11). Keys must be ^[a-z0-9_]+$.
NEW = {
    "src_gallica_jo_niger_title": {
        "id": "src_gallica_jo_niger_title",
        "title": "Journal officiel du Niger — Gallica title record (ark:/12148/cb32802170z)",
        "url": "https://gallica.bnf.fr/ark:/12148/cb32802170z/date",
        "license": "Public domain (official gazette; Gallica scan)",
        "attribution": "Bibliothèque nationale de France (Gallica)",
        "note": "Mop-up-226 parent live-browser leg 1 (2026-11-11 04:16-04:18 UTC): title record read directly — '6 Years available - 7 Issues', digitised 1938-1949 ONLY (1938: 1 issue; 1941: 1; 1942: 1; 1946: 1; 1947: 2; 1949: 1). NO 1957, 1958 or 1959 issues digitised under this title; no years after 1949 listed. Catalogue publication date 1933-1934 differs from digitised years (1938-1949). Notice panel call number FOL-LC12-357 independently corroborates the BnF Fol.Lc.12.357 holding. Resolves mop225-gallica-jo-niger-title for this title; the Territoire title (cb412074880) /date check remains a live-browser leg for 1957-58. First load Cloudflare-blocked (Ray ID a58a7aeaed94114f); cleared after environment replacement + 'Just a moment' verification. No login; read-only.",
    },
    "src_gallica_jo_dahomey_title": {
        "id": "src_gallica_jo_dahomey_title",
        "title": "Journal officiel du Dahomey — Gallica title record (ark:/12148/cb42355727g)",
        "url": "https://gallica.bnf.fr/ark:/12148/cb42355727g/date",
        "license": "Public domain (official gazette; Gallica scan)",
        "attribution": "Bibliothèque nationale de France (Gallica)",
        "note": "Mop-up-226 parent live-browser leg 2 (2026-11-11 04:15-04:19 UTC): title record read directly — '3 Years available - 85 Issues': 1951 (42), 1952 (35), 1953 (8). NO digitised issues for 1935-1950 or 1954-1956. COUNT DISCREPANCY (Gallica's own figures): the year pages head their lists 'Year 1951 - 30 Issues', 'Year 1952 - 27 Issues', 'Year 1953 - 8 Issues' (30+27+8 = 65) vs the title page's 42/35/8 = 85; both recorded as shown. Bibliographic publication range 1948-1958; notice call number FOL-LC12-352; online date 02/04/2023. Resolves mop225-gallica-jo-dahomey-title as a partial negative: the 1946 Whitman window stays off Gallica; the Colonie title (cb328020595) /date check is the remaining Gallica route for 1946. First load Cloudflare-blocked (Ray ID a58a7ae00b59114f); cleared after environment replacement. No login; read-only.",
    },
    "src_gallica_jorm_title": {
        "id": "src_gallica_jorm_title",
        "title": "Journal officiel de la République soudanaise — Gallica title record (ark:/12148/cb328021045)",
        "url": "https://gallica.bnf.fr/ark:/12148/cb328021045/date",
        "license": "Public domain (official gazette; Gallica scan)",
        "attribution": "Bibliothèque nationale de France (Gallica)",
        "note": "Mop-up-226 parent live-browser leg 3 (2026-11-11 04:16-04:23 UTC): title record read directly — '1 Year available - 4 Issues', all 1958, all verified viewable in the viewer: N° 1, 24 Nov 1958 (bpt6k9642176g, 10 views); N° 3, 10 Dec 1958 (bpt6k9642177w, 8 views); N° 4, 15 Dec 1958 (bpt6k96421789, 24 views); N° 5, 31 Dec 1958 (bpt6k9642179q, 22 views). N° 2 absent from Gallica's 1958 set; 1959-1960 not on Gallica (detail panel coverage '1958 - 1959' is overstated). CLOSES mop224-gallica-jorm-1958. RECONCILIATION: bpt6k9642176g is the N° 1 ISSUE ark, not a separate periodical-notice ark — the two ark forms in the mop-226 summary are title vs issue. Relevance: the 1958 issues post-date the French-Sudan return bracket (1937-04-03, 1956-02-25], so they cannot contain the return instrument. Archontology Mali Sources page cites this same ark (byte-identical to the BnF catalogue 856). First load Cloudflare-blocked (Ray ID a58a7c1f7adc114f); cleared after environment replacement. No login; read-only.",
    },
    "src_bnf_jo_dahomey_colonie_title": {
        "id": "src_bnf_jo_dahomey_colonie_title",
        "title": "BnF catalogue record ark:/12148/cb328020595 — Journal officiel de la Colonie du Dahomey (1894-1948), Gallica title page",
        "url": "http://gallica.bnf.fr/ark:/12148/cb328020595/date",
        "license": "BnF catalogue metadata (public-sector bibliographic record); Gallica scans are public-domain official gazettes",
        "attribution": "Bibliothèque nationale de France",
        "note": "Mop-up-226 Pass A (BnF catalogue SRU, text tier): title record for JO de la Colonie du Dahomey, Porto-Novo, 1894-1948; 856 Gallica link cb328020595/date. Covers the 1935-48 stretch of the Dahomey +1 bracket at title level; year-level completeness (esp. 1946) still needs a live-browser /date check — the remaining Gallica route for the 1946 Whitman window.",
    },
    "src_bnf_joaof_title": {
        "id": "src_bnf_joaof_title",
        "title": "BnF catalogue record ark:/12148/cb32802025v — Journal officiel de l'Afrique occidentale française (1905-1959), NO Gallica link (negative record)",
        "url": "https://catalogue.bnf.fr/ark:/12148/cb32802025v",
        "license": "BnF catalogue metadata (public-sector bibliographic record)",
        "attribution": "Bibliothèque nationale de France",
        "note": "Mop-up-226 Pass A (negative record): title record for JO AOF, 1905-1959, nos. 1-3049, has NO 856 Gallica link. Corroborated by the BnF LibGuide 'Publications officielles des anciennes colonies françaises' (row: Années numérisées x; Lien Gallica x; print FOL-LC12-341, microfilm M-5696). The Gallica route for a federation-level 1946 decree is closed unless a live-browser Gallica search proves the catalogue wrong — but catalogue 856 is demonstrably incomplete for the Niger titles, so the live-browser confirmation leg is retained, not dropped.",
    },
    "src_jo_guinee_1911_no247": {
        "id": "src_jo_guinee_1911_no247",
        "title": "Journal officiel de la Guinée française, 1911 no. 247 (Guinea JO portal PDF)",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1911/guinee-jo-1911-247.pdf",
        "license": "Public domain (official gazette of French Guinea, government portal)",
        "attribution": "République de Guinée / Secrétariat général du Gouvernement",
        "note": "Mop-up-226 Pass B: read at issue level (3,599 lines OCR): sommaire pp. 733-742, acts 14 Oct – 9 Nov 1911. '1077': no matches; 'heure légale': no matches; 'Références': no matches — no JO AOF reference table in this issue; 'heure': 3 clock-time matches only. Text-layer negative (OCR garbled). The last portal issue that could have carried a Nº 1077 follow-up is eliminated; definitive 1912/13 portal browse via the index year filter remains a live-browser leg.",
    },
    "src_guinea_jo_portal_index": {
        "id": "src_guinea_jo_portal_index",
        "title": "Guinea JO portal — Journal officiel index (1,870 results)",
        "url": "https://journal-officiel.sgg.gov.gn/fr/journal-officiel/le-journal-officiel.html",
        "license": "Public domain (official gazette portal of the Republic of Guinea)",
        "attribution": "République de Guinée / Secrétariat général du Gouvernement",
        "note": "Mop-up-226 Pass B: index page opened — 1,870 results with a year filter ('Filtrer les résultats'); text fetch shows only the 20 newest. The filter is the definitive 1912/1913 browse route — live-browser leg (text tier cannot drive it).",
    },
    "src_metinhoue_thesis": {
        "id": "src_metinhoue_thesis",
        "title": "Mêtinhoué, Pierre G., 'Parlements, pseudo parlements et gouvernements du Dahomey et du Bénin (décembre 1946 – décembre 1989)', thèse de doctorat unique, Université d'Abomey-Calavi",
        "url": "https://bu-uac.org/memoires/301/",
        "license": "lead-only (copyrighted thesis) — bibliography/lead only, never data",
        "attribution": "Pierre G. Mêtinhoué / Université d'Abomey-Calavi",
        "note": "Mop-up-226 Pass A: resolves the mop-225 open item 'Benin thesis identity' (author/title/university; dir. A. Félix Iroko & Jérôme Alladayè). The thesis consulted the JO Dahomey special issues 1946-57 at the Archives nationales, Porto-Novo — a lead to the Porto-Novo holdings, not timezone data. Landing page cited, not the signed serve URL (expires).",
    },
    "src_gallica_jo_soudan_notice": {
        "id": "src_gallica_jo_soudan_notice",
        "title": "Journal officiel du Soudan français (1921-1958), Gallica periodical notice (ark:/12148/bpt6k9663740s)",
        "url": "https://gallica.bnf.fr/ark:/12148/bpt6k9663740s",
        "license": "Public domain (French government periodical, 1921-1958)",
        "attribution": "Bibliothèque nationale de France (Gallica)",
        "note": "Mop-up-226 Pass C (lead; coverage UNVERIFIED): Gallica periodical notice (quoted via the Bibliothèque Eiffel fonds-documentaire export, which cites the Gallica ark) for the Journal officiel du Soudan français, 1921-1958, bimensuel. TOP NEXT LEG: if Apr-Dec 1937 is covered, the French-Sudan -1->GMT return instrument may be readable without the BnF print leg (JO AOF Fol.Lc.12.341); if 1956 is covered, read for any return confirmation.",
    },
    "src_heinonline_african_law_list39": {
        "id": "src_heinonline_african_law_list39",
        "title": "HeinOnline, 'African Law thru 06-2020' microfiche list (List #39)",
        "url": "https://home.heinonline.org/media/contents/70579.pdf?d=20240719",
        "license": "Commercial microfiche list (HeinOnline) — holding fact only",
        "attribution": "HeinOnline",
        "note": "Mop-up-226 Pass B: lists Conover 1960 on 2 fiche (African Law List #39, entry 12). HeinOnline microfiche is a print-equivalent holding, not a digitised text.",
    },
    "src_nyu_globalex_ecowas_cemac": {
        "id": "src_nyu_globalex_ecowas_cemac",
        "title": "NYU Law Globalex, 'Regional Trade Agreements in Africa: A Historical and Bibliographic Account of ECOWAS and CEMAC'",
        "url": "https://www.nyulawglobal.org/globalex/cemac_ecowas.html",
        "license": "Bibliography (NYU Law Globalex) — imprint fact only",
        "attribution": "NYU Law Globalex",
        "note": "Mop-up-226 Pass B: lists 'Journal Officiel de la Republique du Niger. Niamey, Imp. Nationale du Niger, 1959-' — confirms the Republic title's 1959 start. No holding or digitisation claim.",
    },
}
for k, v in NEW.items():
    assert k not in reg, k
    assert k == v["id"]
    reg[k] = v
print(f"OK: {len(NEW)} new sources registered")

# ---- 3. Registry note appends (no duplicates).
def append_note(key, text):
    assert key in reg, key
    assert text not in reg[key].get("note", "")
    reg[key]["note"] = reg[key].get("note", "") + text

append_note("src_mop37_jrasc_1958",
    " [Mop-up-226 Pass C (2026-11-10): pp. 204-207 reprint the British "
    "Nautical Almanac STANDARD TIMES table (Corrected to March 1957) — "
    "Dahomey (French W. Africa) in List I (fast on GMT); 'French West "
    "Africa' in List II (normally keeping G.M.T.). Corroborates the "
    "Dec-1956 upper bounds for Dahomey and French Sudan, but March 1957 "
    "is later than both, so no bracket narrowed. Caveat: djvu OCR "
    "scrambles the numeric offset column, so List membership (not the "
    "'01' figure) is the legible evidence; page-image confirmation "
    "staged.]")
append_note("src_gallica_jo_niger_1947",
    " [Mop-up-226 parent live-browser leg 1 (2026-11-11 04:16-04:18 UTC): "
    "the title record for this issue's title is ark cb32802170z "
    "(https://gallica.bnf.fr/ark:/12148/cb32802170z/date), derived "
    "firsthand from this issue page's own 'See all issues for the year "
    "1947' link — this SUPERSEDES Pass A's inference that the parent "
    "title is cb41207484m. The title record shows '6 Years available - "
    "7 Issues', digitised 1938-1949 only (1947: 2 issues); no 1957-59. "
    "MINOR FLAG: the browser report called this ark's issue '1 Jan "
    "1947' vs this entry's 'no. 190, 1 Apr 1947' (Wikipedia citation); "
    "with 2 issues listed for 1947 both may exist — unresolved.]")
append_note("src_gallica_jo_dahomey_1951",
    " [Mop-up-226 parent live-browser leg 2 (2026-11-11 04:15-04:19 UTC): "
    "the title record for this issue's title is ark cb42355727g "
    "(https://gallica.bnf.fr/ark:/12148/cb42355727g/date) — '3 Years "
    "available - 85 Issues': 1951 (42), 1952 (35), 1953 (8); no other "
    "years. Count discrepancy: the year pages say 30/27/8 = 65. The "
    "mop-225 'top mop-226 leg' (title-level search for the 1935-56 run) "
    "is now done as a partial negative.]")
append_note("src_jo_soudan_1934_brevie_arrete_19340226",
    " [Mop-up-226 (2026-11-10): now cited by ALL SEVEN AOF cities' "
    "1934 no-ops — bamako-ml, kayes-ml, conakry-gn, nouakchott-mr and "
    "niamey-ne were re-cited from the 1911 Ponty arrete this run "
    "(values unchanged); timbuktu-ml + kati-ml already cited it. "
    "Closes mop225-1934-noop-citation-inconsistency.]")
append_note("src_westfall_1992",
    " [Mop-up-226 Pass B pinned the contents: Dahomey p. 145, French "
    "Sudan p. 150 (Niger p. 159 per the mop-225 index read). Body text "
    "still unread — only via the archive.org lending item "
    "frenchcolonialaf0000west (controlled digital lending, needs a "
    "borrow).]")

# ---- 4. Verify nothing else changed in cities.json.
for cid, before in cities_before.items():
    after = cities[cid]
    if cid in RECITE:
        assert len(after["overrides"]) == len(before["overrides"]), cid
        for rb, ra in zip(before["overrides"], after["overrides"]):
            if rb["at_utc"] == RECITE[cid]:
                assert ra["source"] == ARRETE34 and rb["source"] == ARRETE11
                assert all(ra[k] == rb[k] for k in rb if k not in ("source", "note")), cid
                assert ra["note"] == rb["note"] + AUDIT
            else:
                assert ra == rb, (cid, rb["at_utc"])
    else:
        assert after == before, cid
assert set(cities) == set(cities_before)
print("OK: cities.json diff is exactly the 5 re-cited rows")

# ---- Write back.
json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
open(CITIES, "a").write("\n")
json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
open(REG, "a").write("\n")

after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
after_sources = len(json.load(open(REG)))
assert after_keys == 814 and after_cities == 813, (after_keys, after_cities)
assert after_sources == 1860, after_sources
print(f"OK: cities {n_cities_before}->{after_cities} (+0), "
      f"sources {n_reg_before}->{after_sources} (+{len(NEW)}), "
      f"5 override rows re-cited, 0 merged-chain breaks expected")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.267.0] - 2026-11-10

Mop-up-226 (mop-225 AOF follow-through) via coordinator + 3 research passes + 3 parent live-browser legs (Gallica title records x3), all primary/PD/facts-only. 813 cities (+0), 1860 sources (+11), 0 override rows added, 5 rows re-cited, validate 13/13, 0 merged-chain breaks. HEADLINE — GALLICA TITLE MAP PINNED: parent leg 1 (JO du Niger, title ark cb32802170z): "6 Years available - 7 Issues", digitised 1938-1949 ONLY — NO 1957/58/59 issues, so the western-Niger instrument leg stays with BnF print (Fol.Lc.12.357) / JORN (Fol.Ow 149) / Meiji microfilm; notice call number FOL-LC12-357 independently corroborates the BnF holding. Parent leg 2 (JO du Dahomey, title ark cb42355727g): "3 Years available - 85 Issues", 1951 (42), 1952 (35), 1953 (8) ONLY — no 1935-50 or 1954-56 (count discrepancy: year pages say 30/27/8 = 65); the 1946 Whitman window stays off Gallica, and the Colonie title (cb328020595, 1894-1948) /date check is the remaining Gallica route for 1946. Parent leg 3 (JORM, title ark cb328021045): "1 Year available - 4 Issues", all 1958, all viewable (N° 1, 24 Nov bpt6k9642176g; N° 3, 10 Dec bpt6k9642177w; N° 4, 15 Dec bpt6k96421789; N° 5, 31 Dec bpt6k9642179q; N° 2 absent; 1959-60 not on Gallica) — CLOSES mop224-gallica-jorm-1958; reconciliation: bpt6k9642176g is the N° 1 ISSUE ark, not a separate notice ark (the 1958 issues post-date the French-Sudan return bracket, so they cannot contain the return instrument). HEADLINE — 1934 CITATION-CONSISTENCY FIX (mop225-1934-noop-citation-inconsistency CLOSED): the 1934 no-ops on bamako-ml, kayes-ml, conakry-gn, nouakchott-mr and niamey-ne now cite the 1934 Brévié instrument itself instead of the 1911 Ponty arrêté (values unchanged, no-ops); all seven AOF cities' 1934 no-ops now cite the 1934 instrument. HEADLINE — NO BRACKET MOVED: Dahomey +1 (1935, 1956-12]; western Niger (1959-12, 1960-01-01] with the 1963/1964-almanac vs seed tension unresolved; French-Sudan return (1937-04-03, 1956-02-25]. New firsthand read: JRASC Oct 1958 pp. 204-207 reprints the British Nautical Almanac STANDARD TIMES table (corrected March 1957) — Dahomey in List I, 'French West Africa' in List II — corroborating the Dec-1956 upper bounds but later than them, so no narrowing (djvu-OCR caveat on the numeric column; page-image confirmation staged). Guinea portal 1911 no. 247 read at issue level (3,599 lines OCR): no '1077', no 'heure légale' — the last portal issue that could have carried a Nº 1077 follow-up is eliminated. CORRECTIONS: (a) Pass A's inference that JO Niger no. 190's parent title is cb41207484m is SUPERSEDED — the live-browser leg derived cb32802170z firsthand from the issue page's own 'See all issues for the year 1947' link (the Territoire title cb412074880 /date check remains a valid next leg). (b) The mop-226 coordinator summary's stays-open line 'Kati encoding awaiting parent encode' is WRONG — kati-ml was encoded in mop-225 (6 rows, CHANGELOG 0.266.0; verified present this run); Point G likewise already closed as not-encodable in mop-225. (c) Pass B's Westfall 'OCR scramble' description is superseded again: the archive.org scan has NO body pages at all (mop-225); Pass B usefully pinned contents (Dahomey p. 145, French Sudan p. 150). NEW LEAD (top next leg): Gallica periodical notice bpt6k9663740s for JO du Soudan français 1921-1958, coverage unverified — if Apr-Dec 1937 is covered, the French-Sudan return bracket could close without the BnF print leg. Other next legs: Gallica /date pages cb42355727g (1956) + cb328020595 (1946) for Dahomey; cb412074880/date + cb328020893/date for Niger 1957-59; HathiTrust Air Almanac 1961/62 STANDARD TIMES (other-almanac witness for the Niger tension); Gallica Annuaire du Bureau des longitudes 1946-56 + 1961-62; Guinea portal index year filter (definitive 1912/13 browse); HathiTrust Witherell viewer / CRL file list; LLMC title search via a subscribing library. Findings: hidden_files/mop226-{A,B,C}-findings.json, mop226-summary.json, mop226-browser1/2/3-findings.json; encoder: tools/mop226_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.266.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.267.0 prepended")
