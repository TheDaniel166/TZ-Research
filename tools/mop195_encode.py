"""Mop-up-195 encoder (2026-11-07): t9b-m4 remainder, online legs
(continuation of mop-up-194's ranked open list, items 1-2, plus Egypt /
Sudan / Tunisia remainder items queued by mop-up-192).

All primary/PD/facts-only. 3 research passes + 2 live-browser legs
(Google Books TCRXAAAAMAAJ, 2m; BOP Cadiz Diputacion archive, 20m).

RESULT: 0 new rows (honest negatives throughout) + note updates
(ceuta-es x1, Egypt 1983/1989 rows x14) + 2 new registry sources + 1
registry note upgrade. Cities 811 (+0); sources 1652 -> 1654.

- BROWSER LEG 1 (Google Books TCRXAAAAMAAJ): resolved WITHOUT any rate
  limit (the mop-194 Google 429 has cooled). CORRECTS mop-194's premise:
  the volume is the Boletin oficial de la Zona de Influencia Espanola en
  Marruecos, 1913 ONLY (with one 1912 item: Convenio hispano-frances 27
  Nov 1912, p. 1; RD 27 Feb 1913, p. 53; RD 3 Apr 1913, p. 73; Congreso
  speeches 6 May 1913, p. 85; Senado speeches 15 May 1913, p. 97). No
  1918/1919/1924 material, so the decisive issues could not be checked
  here. Within-volume searches: 'hora legal' 0 hits; 'adelanto' 1 hit
  (p. 93, a FINANCIAL advance in a customs/debt speech, not a time
  change); 'hora oficial' 2 single-word occurrences (p. 79), not a
  legal-time disposition. The 1918/1924 issues need different Google
  Books volume IDs, not yet identified.
- BROWSER LEG 2 (BOP Cadiz Diputacion archive): B.E. num. 78 NOT found;
  the circular's operative text NOT read. The archive's own search
  interface (dipucadiz.es > Archivo Provincial > Archivo Digital) works
  on title text, not dates or article text; date-only searches return
  'No hay documentacion' even for 2024; unfiltered BOP search timed out
  (504). April 1919 monthly volume mapped: 24 PDF links (23 unique
  days; 10 Apr listed twice), NO index file and NO extraordinario file;
  folder listing 403; 1919_04_06.pdf 404. Issues read in full: 5 Apr
  (Num. 78), 7 Apr (Num. 80), 8 Apr (Num. 81); p. 1 of 3, 4, 9, 30 Apr
  -- none contains the circular. NEW LEAD -- Num. 79 anomaly: numbering
  jumps Num. 78 (5 Apr) to Num. 80 (7 Apr), and p. 4 of the 5 Apr PDF is
  headed 'Num. 79' although p. 1 says 78; Num. 79 is unaccounted for and
  may be a Sunday 6 Apr issue, possibly the extraordinario (unverified;
  no filename guessed). Governor that week: Jose Beno Gonzalez.
- PASS A (B.E. 78 text routes + catalogue title searches): honest
  negative on the headline item. Diputacion search interface exposes no
  search URL/index in a text fetch; web search indexes no
  archivodigital.dipucadiz.es PDFs; Wayback CDX 403 (not retried). NEW
  firsthand reads: the 1919 Fomento railway order (Gaceta num. 91, 1 Apr
  1919, p. 7) -- 'A las veintitres horas del dia 6 de Abril se
  adelantaran sesenta minutos todos los relojes del servicio de
  ferrocarriles' (railways only, scope-silent); Gaceta nums. 91-92 hold
  no Gobernacion circular; num. 93 (3 Apr) still unchecked. Girona BOP
  10 Apr 1919: no 'hora legal' hit -- confirms the 1919 circular went
  in the extraordinario, not the ordinary issue, as in 1918. IGN's
  official history (Planesas 2013, read in full for 1918-19) lists NO
  1919 Gobernacion note and states the peninsular rule applies 'para la
  peninsula y archipielago balear (como es habitual, no se citan
  explicitamente Ceuta y Melilla)' -- secondary (lead only), but it
  reframes the scope question: absence of a Ceuta name in B.E. 78 would
  not by itself prove exclusion. DISCREPANCY FLAGGED, NOT ACTIONED: the
  seed's ceuta-es 1918-05-06 row (Shanks-derived, disputed) conflicts
  with B.E. 84 (13 Apr 1918), which ordered all provincial mayors to
  advance clocks on 15 Apr. BNE/CCPB failed again with network errors
  (second consecutive run); WorldCat/HathiTrust JS-shell inconclusive;
  Internet Archive numFound 0. NEW ROUTES: OldNews hosts BOZP scans
  from 1925 (4,205 scans -- not the 1918-24 window, useful for 1926+);
  CRL Foreign Official Gazette Database lists the BOZP title.
- PASS B (Egypt 1984 break + OCO phantom summers + 1983/1989): honest
  negative. 1984 Ramadan break STILL OPEN (largest unresolved item,
  unchanged): CEDEJ catalogue re-verified live -- exactly 2 hits in 1984
  (4 Jul 1984 doc 824028; 31 Mar 1984 doc 11341); viewer still blocked
  (frame/toolbar only, no article text). No digitised 1984 Egyptian
  Gazette exists (archive.org holds only 1904-1908); Al-Ahram digital
  archive holds no 1983/84/89 issues. OCO phantom summers corroborated
  at statute level but NOT closed: manshurat union is exactly the same
  11 acts -- nothing else covers 1976-81 or 1985-87 -- but the
  Cabinet-decision series was never searched and Decree-Law 113/1945's
  delegation is unrepealed on the record; existing probable no-op rows
  stand. OCO GRADE ASSESSMENT (new): OCO contradicts itself and
  documents it (README 'A' vs 'should be B'; live page drifted from the
  Zenodo snapshot; 'Agrees' list vs README 'STAY B'); OCO grades must
  never ground a row alone. 1983/1989 instruments STILL UNLOCATED;
  provenance pinned -- both dates and the 1:00/3:00 hours entered tzdb
  from Shanks (Eggert's Oct 1997 tz-list message adopted the hours 'to
  agree with Shanks'; the 1998h diff shows both rules pre-existing).
- PASS C (Sudan 352/2017 + Tunisia 1943 May advance + BOE num. 217):
  all three negative with receipts. Sudan Res. 352/2017 still unlocated
  -- Wayback wildcard CDX retry now HTTP 403 (was 504/429); SUNA live
  site also 403; Arabic exact-phrase search zero; Wikipedia's bare
  citation remains the sole public attestation. Tunisia 1943 May advance
  -- no decree text/number anywhere; NEW PIN: the holding gazette series
  is the Journal officiel du commandement en chef francais (11 Feb-30
  May 1943, AN inventory FRAN_IR_001514) -- JORF Alger only began 10 Jun
  1943; that series is not on Legifrance, and Gallica is policy-blocked
  for text fetch here. BOE num. 217 (4 Aug 1956) RESOLVED, reachable and
  negative: correct Gazeta pattern established
  (boe.es/gazeta/dias/1956/08/04/pdfs/BOE-1956-217.pdf); full issue read
  (pp. 5111-5126 + Anexo unico) -- 'Marruecos' only in addressee lines,
  'Tetuan' 0 hits, 'Valino' 0 hits; consistent with the cessation decree
  being in num. 219 (6 Aug).

ENCODING: 0 new rows. Note updates only (no instant/offset/kind/
certainty changes; merged timelines unchanged):
- ceuta-es 1918-05-06 annotation row: append the B.E. 78 hunt outcome
  (archive mapped, Num. 79 anomaly, IGN reframing, Gaceta 93 unchecked).
- Egypt 1983-07-11 + 1989-05-05 rows x 7 cities: append the Shanks
  provenance pin + the OCO-grade assessment.
Registry: +2 sources (Google Books 1913 BOZP volume; CEDEJ press
archive catalogue) + note upgrade on src_es_bop_cadiz_archivo_digital.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, "data/cities.json")
reg_p = os.path.join(DB, "sources/registry.json")
zones_p = os.path.join(DB, "data/zones.json")

cities = json.load(open(cities_p, encoding="utf-8"))
reg = json.load(open(reg_p, encoding="utf-8"))
zones = json.load(open(zones_p, encoding="utf-8"))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
n_over_before = sum(len(v.get("overrides", [])) for k, v in cities.items()
                    if k != "_note")
assert n_keys_before == 811, n_keys_before
assert n_cities_before == 810, n_cities_before
assert n_reg_before == 1652, n_reg_before

# ================= Registry: 2 new sources =================
NEW_SOURCES = {
    "src_gbooks_bozp_1913": {
        "id": "src_gbooks_bozp_1913",
        "title": "Boletín oficial de la Zona de Influencia Española en Marruecos (1913) — Google Books full-view scan, volume TCRXAAAAMAAJ",
        "url": "https://books.google.com/books?id=TCRXAAAAMAAJ",
        "license": "Public domain — 1913 official gazette scan (facts only; no data ingested).",
        "attribution": "Boletín oficial de la Zona de Influencia Española en Marruecos (1913)",
        "note": "Mop-up-195 (live browser, 2026-11-07): volume resolved without rate limit. Covers 1913 ONLY (with one 1912 item: Convenio hispano-francés 27 Nov 1912, p. 1; RD 27 Feb 1913, p. 53; RD 3 Apr 1913, p. 73; Congreso speeches 6 May 1913, p. 85; Senado speeches 15 May 1913, p. 97). Within-volume searches: 'hora legal' 0 hits; 'adelanto' 1 hit (p. 93, a FINANCIAL advance in a customs/debt speech, not a time change); 'hora oficial' 2 single-word occurrences (p. 79), not a legal-time disposition. CORRECTS mop-up-194's premise: this is NOT a pre-1925 BOZP content scan for the 1918/1924 DST windows — the 1918 and 1924 issues need different Google Books volume IDs, not yet identified.",
    },
    "src_cedej_press_archive": {
        "id": "src_cedej_press_archive",
        "title": "CEDEJ Egyptian Press Archive — catalogue/search pages (Bibliotheca Alexandrina)",
        "url": "https://cedej.bibalex.org/Results.aspx?SearchType=Advanced&lang=en&all=%D8%A7%D9%84%D8%AA%D9%88%D9%82%D9%8A%D8%AA_%D8%A7%D9%84%D8%B5%D9%8A%D9%81%D9%8A&date=1984",
        "license": "Catalogue metadata used as a research lead only; article texts not openly licensed and not read or ingested.",
        "attribution": "CEDEJ / Bibliotheca Alexandrina",
        "note": "Mop-up-195 (Pass B): catalogue re-verified live — exactly 2 hits for 'التوقيت الصيفي' in 1984: 4 Jul 1984 (Adel Ibrahim, electricity in the fasting month, doc 824028) and 31 Mar 1984 (summer working hours, doc 11341); 'تأخير الساعة' 1984 = 0; 'الصيام' 1984 = 35 results, only the 4 Jul article summer-time related. The DocumentFrm article viewer still fails systemically (ERR_EMPTY_RESPONSE incl. a 2004 control; text fetch returns the viewer frame/toolbar only, no article text) — the 1984 Ramadan-break article texts remain unread. Next: live-browser CEDEJ viewer leg for docs 824028/11341. No digitised 1984 Egyptian Gazette exists (archive.org holds only 1904–1908); Al-Ahram digital archive holds no 1983/84/89 issues.",
    },
}
for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    reg[sid] = entry

# Registry note upgrade: BOP Cadiz archive source (registered mop-184;
# April 1919 volume now mapped; Num. 79 anomaly found).
bop = reg["src_es_bop_cadiz_archivo_digital"]
assert "Mop-up-195" not in bop["note"]
bop["note"] = bop["note"] + (
    " Mop-up-195 (live browser, 2026-11-07 07:16-07:37 UTC, 20m + Pass A):"
    " the archive's own search interface (dipucadiz.es > Archivo Provincial"
    " > Archivo Digital) works on title text, not dates or article text —"
    " date-only searches return 'No hay documentación para los filtros"
    " seleccionados' even for 2024; unfiltered BOP search timed out (504);"
    " the Diputación main-site search is broken ('cambio de hora' gives"
    " 404). April 1919 monthly volume mapped: record 'Boletín Oficial de"
    " la Provincial de Cádiz', ABRIL 1919, 24 PDF links (23 unique days;"
    " 10 Apr listed twice) under .../pdf_BOP/1919/1919_04_DD.pdf; NO index"
    " file and NO extraordinario file among them; 1919 folder listing 403;"
    " 1919_04_06.pdf 404. Issues read in full (scanned images, no text"
    " layer): 5 Apr (Núm. 78), 7 Apr (Núm. 80), 8 Apr (Núm. 81); p. 1 of"
    " 3, 4, 9, 30 Apr — none contains the 'Circular acerca del cambio de"
    " hora'. NEW LEAD — Núm. 79 anomaly: numbering jumps Núm. 78 (5 Apr)"
    " to Núm. 80 (7 Apr), and p. 4 of the 5 Apr PDF is headed 'Núm. 79'"
    " although p. 1 says 78; Núm. 79 is unaccounted for and may be a Sunday"
    " 6 Apr issue, possibly the extraordinario (unverified; no filename"
    " guessed). Governor in the regular issues that week: José Beno"
    " González. Pass A: the 1919 Fomento railway order (Gaceta núm. 91, 1"
    " Apr 1919, p. 7) read verbatim — clocks forward 6 Apr 23:00, railways"
    " only; Gaceta núms. 91–92 hold no Gobernación circular; núm. 93"
    " (3 Apr) still unchecked. B.E. núm. 78 still unlocated."
)

# ================= Note updates (0 new rows) =================
ADD_CEUTA = (
    " Mop-up-195 (live browser, 2026-11-07 07:16-07:37 UTC, 20m + Pass A):"
    " B.E. núm. 78 hunted through the Diputación archive's OWN search"
    " interface — the April 1919 monthly volume is now mapped: record"
    " 'Boletín Oficial de la Provincial de Cádiz', ABRIL 1919, 24 daily-"
    " issue PDFs (1, 2, 3, 4, 5, 7, 8, 9, 10, 12, 14, 15, 16, 19, 21, 22,"
    " 23, 24, 25, 26, 28, 29, 30 Apr) under archivodigital.dipucadiz.es/"
    "boletin-oficial-de-la-provincia-de-cadiz/pdf_BOP/1919/1919_04_DD.pdf;"
    " NO index file and NO extraordinario file among them; folder listing"
    " 403; 1919_04_06.pdf 404. Text searches 'cambio de hora' / 'Indice' /"
    " 'Extraordinario' in the BOP collection: no documentation. Issues read"
    " in full (scanned images, no text layer): 5 Apr (Núm. 78), 7 Apr"
    " (Núm. 80), 8 Apr (Núm. 81); p. 1 of 3, 4, 9, 30 Apr — none contains"
    " the circular. NEW LEAD — Núm. 79 anomaly: numbering jumps from Núm."
    " 78 (5 Apr) to Núm. 80 (7 Apr), and p. 4 of the 5 Apr PDF is headed"
    " 'Núm. 79' although p. 1 says 78; Núm. 79 is unaccounted for and may"
    " be a Sunday 6 Apr issue, possibly the extraordinario (unverified; no"
    " filename guessed). Pass A: the 1919 Fomento railway order (Gaceta"
    " núm. 91, 1 Apr 1919, p. 7) read verbatim — 'A las veintitrés horas"
    " del día 6 de Abril se adelantarán sesenta minutos todos los relojes"
    " del servicio de ferrocarriles' (railways only, scope-silent); Gaceta"
    " núms. 91–92 hold no Gobernación circular; núm. 93 (3 Apr) still"
    " unchecked. IGN's official history (Planesas 2013, read in full for"
    " 1918–19) lists NO 1919 Gobernación note and states the peninsular"
    " rule applies 'para la península y archipiélago balear (como es"
    " habitual, no se citan explícitamente Ceuta y Melilla)' — secondary"
    " (lead only), but it reframes the scope question: absence of a Ceuta"
    " name in B.E. 78 would not by itself prove exclusion. Pass A flags"
    " (not actioned): this seed 1918-05-06 row conflicts with B.E. 84 (13"
    " Apr 1918), which ordered all provincial mayors to advance clocks on"
    " 15 Apr — the same inference shape as the 1919 B.E. 78 question."
    " Google Books TCRXAAAAMAAJ resolved (live browser, no rate limit): it"
    " is the 1913-only BOZP volume, 'hora legal' 0 hits — the 1918/1924"
    " issues need different volume IDs, not yet identified. Ceuta 1918–19"
    " stays UNDECIDED. Best next route: the Núm. 79 anomaly + Gaceta núm."
    " 93 (3 Apr 1919); Actas del Ayuntamiento de Ceuta, Apr/Oct 1918–19;"
    " OldNews BOZP scans (1925+, 4,205 scans — not the 1918–24 window);"
    " CRL Foreign Official Gazette Database title listing"
    " (src_es_bop_cadiz_archivo_digital, src_gbooks_bozp_1913)."
)

ADD_EGYPT = (
    " [Mop-up-195 addendum, 2026-11-07: provenance pinned — the seed"
    " instant and its 1:00/3:00 hours entered tzdb from Shanks: Eggert's"
    " Oct 1997 tz-list message adopted the hours 'to agree with Shanks',"
    " and the 1998h diff shows both rules pre-existing. No press"
    " announcement found in English/Arabic search; instrument still"
    " unlocated. OCO's grades on this era are internally inconsistent"
    " (README 'A' vs 'should be B'; live page drifted from the Zenodo"
    " snapshot) and must never ground a row alone (src-eg-oco-2026, lead"
    " only).]"
)

ceuta = cities["ceuta-es"]
assert len(ceuta["overrides"]) == 4, len(ceuta["overrides"])
spring = next(o for o in ceuta["overrides"]
              if o["at_utc"] == "1918-05-06T23:00:00Z")
assert "Mop-up-195" not in spring["note"]
spring["note"] = spring["note"] + ADD_CEUTA

EGYPT_CITIES = ["cairo-eg", "alexandria-eg", "giza-eg", "luxor-eg",
                "aswan-eg", "port-said-eg", "suez-eg"]
n_egypt = 0
for city_id in EGYPT_CITIES:
    city = cities[city_id]
    for inst in ("1983-07-11T23:00:00Z", "1989-05-05T23:00:00Z"):
        row = next(o for o in city["overrides"] if o["at_utc"] == inst)
        assert "Mop-up-195" not in row["note"], (city_id, inst)
        row["note"] = row["note"] + ADD_EGYPT
        n_egypt += 1
assert n_egypt == 14, n_egypt

# ================= Validation =================
for k, v in cities.items():
    if not isinstance(v, dict):
        continue
    ovs2 = v.get("overrides", [])
    ats = [o["at_utc"] for o in ovs2]
    assert len(ats) == len(set(ats)), (k, "duplicate at_utc")
    assert ats == sorted(ats), (k, "overrides not sorted")
    for o in ovs2:
        srcs = o["source"] if isinstance(o["source"], list) else [o["source"]]
        for s in srcs:
            assert s in reg, (k, o["at_utc"], s)
        assert o["certainty"] in ("certain", "probable", "estimated",
                                  "disputed"), o
        assert o["kind"] in ("lmt", "standard", "dst", "double_dst", "war",
                             "decree", "admin"), o


def merged_chain(zone_name, city):
    merged = {}
    for t in zones[zone_name]["transitions"]:
        merged[t["at_utc"]] = dict(t)
    for o in city["overrides"]:
        merged[o["at_utc"]] = dict(o)
    rows_sorted = [merged[k] for k in sorted(merged)]
    prev = None
    for r in rows_sorted:
        if prev is not None:
            assert r["at_utc"] > prev["at_utc"], r
            assert r["offset_before_s"] == prev["offset_after_s"], (
                r["at_utc"], r["offset_before_s"], prev["offset_after_s"])
        prev = r
    return len(rows_sorted)


chain_ceuta = merged_chain("Africa/Ceuta", cities["ceuta-es"])
chain_cairo = merged_chain("Africa/Cairo", cities["cairo-eg"])

with open(cities_p, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=1)
with open(reg_p, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=1)

# Re-verify on disk.
cities2 = json.load(open(cities_p))
reg2 = json.load(open(reg_p))
assert len(cities2) == n_keys_before, (len(cities2), n_keys_before)
assert sum(1 for v in cities2.values() if isinstance(v, dict)) == n_cities_before
n_over = sum(len(v.get("overrides", [])) for k, v in cities2.items()
             if k != "_note")
assert n_over == n_over_before, (n_over, n_over_before)
assert len(reg2) == n_reg_before + 2, (len(reg2), n_reg_before)
assert "Mop-up-195" in cities2["ceuta-es"]["overrides"][2]["note"]
assert "Mop-up-195" in cities2["cairo-eg"]["overrides"][
    [o["at_utc"] for o in cities2["cairo-eg"]["overrides"]].index(
        "1983-07-11T23:00:00Z")]["note"]
assert "Mop-up-195" in cities2["cairo-eg"]["overrides"][
    [o["at_utc"] for o in cities2["cairo-eg"]["overrides"]].index(
        "1989-05-05T23:00:00Z")]["note"]
assert "Mop-up-195" in reg2["src_es_bop_cadiz_archivo_digital"]["note"]
assert "src_gbooks_bozp_1913" in reg2
assert "src_cedej_press_archive" in reg2
print("mop-up-195 encode OK: 0 new rows + %d note updates (ceuta-es x1, "
      "Egypt 1983/1989 x14) + 2 registry sources + 1 registry note "
      "upgrade; cities %d; sources %d; overrides %d; chains Ceuta %d / "
      "Cairo %d" % (1 + n_egypt, len(cities2), len(reg2), n_over,
                     chain_ceuta, chain_cairo))

# Regenerate ATTRIBUTIONS.md (registry changed by +2 sources).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
