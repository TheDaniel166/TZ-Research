"""Mop-up-194 encoder (2026-11-07): Spanish Morocco / Tangier / Ceuta remainder,
online legs (continuation of mop-up-193's ranked open list, items 5-8).

All primary/PD/facts-only. Coordinator + 3 research passes + 1 live-browser
leg (37m).

RESULT: 0 new rows (honest negatives throughout) + 3 note updates
(tangier-ma, ceuta-es x2, tetouan-ma) + 2 new registry sources + 1 registry
note upgrade. Cities 810 (+0); sources 1650 -> 1652.

- PASS A (BOZP 1918-24 catalogue holdings): honest negative on shelfmarks.
  BNE Catalogo General unreachable (network/DNS); CCPB OPAC unreachable;
  WorldCat loads only the empty JS shell (inconclusive, needs live browser);
  PARES newly HTTP 429 (blocked-provider list now: BVPH + PARES -- do not
  retry either next run); BNRM catalogue JS-driven, no record retrievable;
  Internet Archive negative under both titles (numFound 0); HathiTrust no
  record surfaced. NEW LEAD: a Google Books full-view scan of the gazette
  under its OLD title exists (id TCRXAAAAMAAJ), contents spanning the 1912
  convention to at least 1931/32 -- first digitised copy of pre-1925 BOZP
  content found anywhere; within-volume search + Books API hit Google HTTP
  429, needs one careful live-browser session after the block cools. NEW:
  exact 1918/1924 issue numbers identified from the bibliography of
  Genesis del Ensanche de Tetuan (Sevilla, 2024): 1918 n. 5 (10 Mar),
  n. 11 (10 Jun), n. 18 (25 Sep); 1924 n. 7 (10 Apr), n. 9-10 (May),
  n. 12 -- the precise issues to pull for the DST windows. Title-change
  date discrepancy flagged: Arques (1954) says December 1918, no. 10;
  Wikipedia (lead only) says 10 Nov 1918 -- the gazette itself must
  arbitrate; neither date encoded.
- PASS B (Tangier 1913 seed row): honest negative + scope question ANSWERED.
  BO n. 55, 14 Nov 1913, pp. 487-488 read firsthand: Art. 1 fixes legal
  time only "sur le territoire du Protectorat de la France au Maroc" --
  French-Protectorate-only, the same title-vs-article trap as the 1918
  dahir. Tangier was outside the French Protectorate in Oct 1913
  (Convention of 27 Nov 1912, Art. 7), so the dahir did NOT apply to
  Tangier as a matter of law. The seed's 1913-10-26T00:30:20Z instant is a
  tzdata midnight-LMT convention (the dahir states no effective hour; it
  was promulgated 6 Nov 1913) and its -1820 s before-offset is
  Casablanca's LMT, not Tangier's (~-1393 s). NO correction row: a no-op
  would assert Tangier stayed on LMT and would cascade into the 1939
  seed rows, and Tangier may already have been on GMT de facto. Earliest
  positive Tangier evidence remains 1950; adoption window 1913-1950.
  Next routes: Al-Moghreb Al-Aksa Oct-Nov 1913 / 1923-25 (Readex);
  Kew FO 371 / FO 1111; Quai d'Orsay Maroc series.
- PASS C (BOE num. 219 p. 5144): RESOLVED from the BOE text read
  firsthand. Cessation decree dated 4 Aug 1956 (San Sebastian), published
  BOE num. 219, 6 Aug 1956, p. 5144 (BOE-A-1956-11046); "8 Aug 1956"
  appears in NO BOE issue of 5-8 Aug 1956 and in no Gazeta "Garcia
  Valino" hit for Jul-Sep 1956 -- the Wikipedia Alta Comisaria article's
  "8 de agosto" is unsupported by its own cited primary (likely editor
  error, possibly confusion with BOE num. 221, the 8 August issue). Use
  decree 4 Aug / publication 6 Aug, never 8 Aug. BONUS bracket datum:
  transfer-delegation decree of 22 Jun 1956 (BOE num. 183, 1 Jul 1956,
  pp. 4339-4340, BOE-A-1956-9309) names the Government Delegation
  (president Jose Maria Bermejo y Gomez) to carry out the transfer in
  Tetouan; no date, no clock. Bracket now: delegation named 22 Jun 1956
  -> transfer during July 1956 (A/C.4/375) -> functions extinguished by
  4 Aug 1956. BOE nums. 218/220/221 + Jul-Aug 1956 "Marruecos" Gazeta
  search: no legal-time order found (Gazeta search is approximate per
  BOE's own notice -- full-issue reads are the reliable check).
- BROWSER LEG (CRL Rabat BO 2289/2290 + BOP Cadiz Oct 1919 + ABC/LV
  stretch): CRL gap CLOSED. No. 2289 (7 Sep 1956, record 460095, 36
  files, pp. 1001-1036) and no. 2290 (14 Sep 1956, record 460096
  confirmed, 40 files): sommaires read in full, viewer full-text search
  "No matches were found" for "heure", "Tetouan", "horaire", "legale"
  in both issues. No. 2290's sommaire includes the Acte de Tanger /
  Protocole du 2 juillet 1956. Correction: the cadi-tribunals text at
  p. 1003 is image 003, not file 023. Rabat BO 1956 now covered nos.
  2280-2293 with no legal-time text anywhere. BOP Cadiz 3-7 Oct 1919
  read (16 pp.; 5 Oct no issue, Sunday) -- no return circular, no
  extraordinario, no Ceuta clock item. NEW: the April 1919 monthly index
  (BOP Num. 98, 30 Apr 1919, pp. 3-4) lists under Gobierno Civil:
  "Circular acerca del cambio de hora, (B. E. num. 78)" -- a Boletin
  Extraordinario, not ordinary Num. 78 (5 Apr 1919, checked, no time
  text); the extraordinario file could not be located from the dated-PDF
  pattern (folder listing 403) -- the single most important remaining
  Ceuta item. NEW: both Gaceta decrees read in full -- RD 3 Apr 1918
  (Gaceta num. 94, 4 Apr 1918, p. 26, BOE-A-1918-1851) and RD 28 Mar
  1919 (Gaceta num. 88, 29 Mar 1919, pp. 1217-1218, BOE-A-1919-2092;
  signed 28 Mar, published 29 Mar -- 6 Apr is the operative advance
  date, not the decree date); NEITHER contains any territorial-scope
  clause. ABC stretch negative ("cambio de hora" Jul-Aug 1956: 0
  results; ABC Sevilla 18 Jul 1956 p. 40 paywalled, unread). La
  Vanguardia 18 Jul 1956 "Tetuan"/"cambio de hora": 0 results (249/199
  page-level hits for the full Jul-Aug window not individually opened).

ENCODING: 0 new rows. Note updates only (no instant/offset/kind/certainty
changes; merged timelines unchanged):
- tangier-ma 1950-10-28 row: append the 1913 scope finding.
- ceuta-es 1918-05-06 + 1918-10-07 annotation rows: append the browser-leg
  findings (Gaceta texts, B.E. num. 78 pointer, BOP 3-7 Oct 1919 negative).
- tetouan-ma 1956-07-01 row: append the CRL 2289/2290 negative + BOE
  bracket data (delegation decree, cessation-date resolution, ABC/LV
  negatives).
Registry: +2 sources (BO n. 55; 22 Jun 1956 delegation decree) + note
upgrade on the Garcia Valino cessation source (firsthand PDF verification).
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
assert n_reg_before == 1650, n_reg_before

# ================= Registry: 2 new sources =================
NEW_SOURCES = {
    "src_ma_bo_1913_n55_heure_legale": {
        "id": "src_ma_bo_1913_n55_heure_legale",
        "title": "Bulletin Officiel du Protectorat de la République Française au Maroc, n° 55, 14 novembre 1913, pp. 487–488 — Dahir du 26 octobre 1913 (25 Kaada 1331) relatif à l'heure légale",
        "url": "https://archive.gazettes.africa/archive/ma/1913/ma-bulletin-officiel-dated-1913-11-14-no-55.pdf",
        "license": "Public domain — Moroccan official gazette (edict of government).",
        "attribution": "Bulletin Officiel du Protectorat de la République Française au Maroc",
        "note": "Mop-up-194 (Pass B): read firsthand. Art. 1 fixes legal time only 'sur le territoire du Protectorat de la France au Maroc' — French-Protectorate-only, so the dahir did NOT apply to Tangier (outside the French Protectorate, Convention of 27 Nov 1912, Art. 7). The 1913-10-26 seed row for Tangier is therefore unverified; no correction row encoded (no instrument shows what time Tangier kept). Dated Rabat 25 Kaada 1331 (26 Oct 1913), promulgated by Lyautey 6 Nov 1913; the dahir states no effective hour — the seed's 1913-10-26T00:30:20Z instant is a tzdata midnight-LMT convention.",
    },
    "src_es_boe_decreto_1956_06_22_delegacion_transferencia": {
        "id": "src_es_boe_decreto_1956_06_22_delegacion_transferencia",
        "title": "Decreto de 22 de junio de 1956 por el que se crea la Delegación del Gobierno para el traspaso de poderes en Tetuán (BOE núm. 183, 1 de julio de 1956, pp. 4339–4340)",
        "url": "https://www.boe.es/buscar/doc.php?id=BOE-A-1956-9309",
        "license": "Public domain — official government gazette.",
        "attribution": "Boletín Oficial del Estado (Spain)",
        "note": "Mop-up-194 (Pass C): read firsthand. Names the Government Delegation (president José María Bermejo y Gómez) to carry out the transfer of powers in Tetouan, per the Additional Protocol to the 7 April 1956 joint declaration and the Madrid meetings of 11–13 June 1956. Sets no transfer date and mentions no clock. Bracket datum only for the Tetouan 1956 reversion.",
    },
}
for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    reg[sid] = entry

# Registry note upgrade: Garcia Valino cessation source (registered mop-153;
# its note said the decree PDF had NOT been opened -- now it has).
gv = reg["src_es_boe_decreto_1956_08_04_garcia_valino_cese"]
assert "Mop-up-194" not in gv["note"]
gv["note"] = gv["note"] + (
    " Mop-up-194 (Pass C): decree PDF now read firsthand "
    "(BOE-1956-219.pdf, p. 5144); verbatim text confirms decree date 4 Aug "
    "1956 (San Sebastián) and publication 6 Aug 1956. '8 Aug 1956' appears "
    "in no BOE issue of 5–8 Aug 1956 and in no Gazeta 'García Valiño' hit "
    "across Jul–Sep 1956 — the Wikipedia Alta Comisaría article's '8 de "
    "agosto' is unsupported by its own cited primary (likely editor error, "
    "possibly confusion with BOE núm. 221, the 8 August issue). Use decree "
    "4 Aug / publication 6 Aug, never 8 Aug. Preamble confirms the High "
    "Commissioner's functions were already extinguished by the handover of "
    "services by 4 Aug 1956."
)

# ================= Note updates (0 new rows) =================
ADD_TANGIER = (
    " Mop-up-194 (Pass B, 2026-11-07): the 1913-10-26 seed row is now "
    "confirmed UNVERIFIED for Tangier as a matter of law. The instrument "
    "behind it, the dahir of 26 Oct 1913 (BO n. 55, 14 Nov 1913, pp. "
    "487-488), reads in Art. 1: 'L'heure légale sur le territoire du "
    "Protectorat de la France au Maroc, est l'heure du temps moyen du "
    "méridien de Greenwich' — French-Protectorate-only, the same "
    "title-vs-article trap as the 1918 dahir; Tangier was outside the "
    "French Protectorate in Oct 1913 (Convention of 27 Nov 1912, Art. 7). "
    "No Sherifian or Spanish instrument extending GMT to Tangier in 1913 "
    "was found. No correction row is encoded: a no-op would assert "
    "Tangier stayed on its longitude-derived LMT (-1393 s) and would "
    "cascade into the 1939 seed rows, and Tangier may already have been "
    "on GMT de facto (port, telegraph, Gibraltar). Earliest positive "
    "Tangier evidence remains 1950 (this row's Gazette source); adoption "
    "window 1913-1950. Next routes: Al-Moghreb Al-Aksa Oct-Nov 1913 and "
    "1923-25 (Readex, institutional leg); Kew FO 371 / FO 1111; Quai "
    "d'Orsay Maroc series (src_ma_bo_1913_n55_heure_legale)."
)

ADD_CEUTA_SPRING = (
    " Mop-up-194 (live browser, 2026-11-07 04:16-04:53 UTC, 37m): BOP "
    "Cadiz 3-7 Oct 1919 read (Num. 226, 224, 228, 226; 5 Oct no issue, "
    "Sunday; 16 pp.) — no return circular, no extraordinario, no Ceuta "
    "clock item; the only Gobierno Civil items are Circular 3810 (Juntas "
    "de Subsistencias) and Circular 3785 (1920 budgets). NEW: the April "
    "1919 monthly index (BOP Num. 98, 30 Apr 1919, pp. 3-4) lists under "
    "Gobierno Civil: 'Circular acerca del cambio de hora, (B. E. núm. "
    "78)' — a Boletín Extraordinario, not the ordinary Num. 78 (5 Apr "
    "1919, checked, no time text); ordinary issues 7-9 Apr 1919 (Num. "
    "80-82) also contain no time circular, so the extraordinario file "
    "could not be located from the dated-PDF pattern (folder listing "
    "403). NEW: both Gaceta decrees read in full — RD 3 Apr 1918 "
    "(Gaceta num. 94, 4 Apr 1918, p. 26, BOE-A-1918-1851) and RD 28 Mar "
    "1919 (Gaceta num. 88, 29 Mar 1919, pp. 1217-1218, BOE-A-1919-2092; "
    "signed 28 Mar, published 29 Mar — 6 Apr is the operative advance "
    "date, not the decree date); NEITHER contains any territorial-scope "
    "clause (no mention of Ceuta, Morocco, the colonies, the Peninsula "
    "or any territorial limitation). Ceuta 1918-19 stays UNDECIDED "
    "(narrowed: decrees scope-silent, province-wide order for 1918, "
    "compliance unproven). Best next route: locate and read the BOP "
    "Cadiz Boletín Extraordinario cited as '(B. E. núm. 78)' via the "
    "Diputación archive's own search interface; Actas del Ayuntamiento "
    "de Ceuta, Apr/Oct 1918-19 (src_es_gaceta_1918_rd_hora_verano, "
    "src_es_gaceta_1919_rd_hora_verano, src_es_bop_cadiz_archivo_digital)."
)

ADD_CEUTA_FALL = (
    " Mop-up-194 (live browser, 2026-11-07 04:16-04:53 UTC, 37m): BOP "
    "Cadiz 3-7 Oct 1919 read (16 pp.; 5 Oct no issue, Sunday) — no "
    "return circular, no extraordinario, no Ceuta clock item. NEW: both "
    "Gaceta decrees read in full — RD 3 Apr 1918 (Gaceta num. 94, 4 Apr "
    "1918, p. 26, BOE-A-1918-1851) and RD 28 Mar 1919 (Gaceta num. 88, "
    "29 Mar 1919, pp. 1217-1218, BOE-A-1919-2092); NEITHER contains any "
    "territorial-scope clause. NEW: the April 1919 monthly index (BOP "
    "Num. 98, 30 Apr 1919, pp. 3-4) lists 'Circular acerca del cambio "
    "de hora, (B. E. núm. 78)' — a Boletín Extraordinario not yet "
    "located (folder listing 403). See the 1918-05-06 row for the full "
    "account. Ceuta 1918-19 stays UNDECIDED. Best next route: the B. E. "
    "núm. 78 extraordinario; Actas del Ayuntamiento de Ceuta, Apr/Oct "
    "1918-19 (src_es_gaceta_1918_rd_hora_verano, "
    "src_es_gaceta_1919_rd_hora_verano, src_es_bop_cadiz_archivo_digital)."
)

ADD_TETOUAN = (
    " Mop-up-194 (live browser, 2026-11-07 04:16-04:53 UTC): the Rabat-BO "
    "gap is now CLOSED — CRL records 460095 (no. 2289, 7 Sep 1956, 36 "
    "files, pp. 1001-1036) and 460096 (no. 2290, 14 Sep 1956, 40 files) "
    "read in full: sommaires read, viewer full-text search 'No matches "
    "were found' for 'heure', 'Tetouan', 'horaire', 'légale' in both "
    "issues; no. 2290's sommaire includes the Acte de Tanger / Protocole "
    "du 2 juillet 1956. Correction: the cadi-tribunals text at p. 1003 "
    "is image 003, not file 023. Rabat BO 1956 is now covered nos. "
    "2280-2293 with no legal-time text anywhere "
    "(src_crl_rabat_bo_1956). NEW bracket data (Pass C, BOE texts read "
    "firsthand): the transfer-delegation decree of 22 Jun 1956 (BOE num. "
    "183, 1 Jul 1956, pp. 4339-4340, BOE-A-1956-9309) names the "
    "Government Delegation (president José María Bermejo y Gómez) to "
    "carry out the transfer in Tetouan; it sets no transfer date and "
    "mentions no clock. The García Valiño cessation decree is dated 4 "
    "Aug 1956, published BOE num. 219, 6 Aug 1956, p. 5144 "
    "(BOE-A-1956-11046); its preamble states the High Commissioner's "
    "functions were already extinguished by the handover of services. "
    "The '8 Aug 1956' date in the Wikipedia Alta Comisaría article "
    "appears in NO BOE issue of 5-8 Aug 1956 and in no Gazeta 'García "
    "Valiño' hit for Jul-Sep 1956 — treat as an editor error; use "
    "decree 4 Aug / publication 6 Aug, never 8 Aug. Bracket now: "
    "delegation named 22 Jun 1956 -> transfer during July 1956 "
    "(A/C.4/375) -> functions extinguished by 4 Aug 1956. The "
    "1956-07-01 estimated reversion row stays estimated; the ABC/La "
    "Vanguardia press check this run was also negative (ABC 'cambio de "
    "hora' Jul-Aug 1956: 0 results; ABC Sevilla 18 Jul 1956 p. 40 "
    "paywalled, unread; La Vanguardia 18 Jul 1956 'Tetuán'/'cambio de "
    "hora': 0 results). Remaining routes: Diario de África Jul-Aug 1956 "
    "on-site at BNE (best); BGAT Tetouan on-site/email enquiry for the "
    "1918-24 BOZP run; BVPH retry once the 429 clears (do NOT retry in "
    "the next run — third consecutive run rate-limited); Google Books "
    "full-view scan of the gazette under its old title (id TCRXAAAAMAAJ, "
    "found mop-194 Pass A) via one careful live-browser session after "
    "the Google 429 cools; PARES is now also 429 (do not retry next "
    "run) (src_es_boe_decreto_1956_06_22_delegacion_transferencia, "
    "src_es_boe_decreto_1956_08_04_garcia_valino_cese)."
)

tangier = cities["tangier-ma"]
assert len(tangier["overrides"]) == 2, len(tangier["overrides"])
t_row = next(o for o in tangier["overrides"]
             if o["at_utc"] == "1950-10-28T23:00:00Z")
assert "Mop-up-194" not in t_row["note"]
t_row["note"] = t_row["note"] + ADD_TANGIER

ceuta = cities["ceuta-es"]
assert len(ceuta["overrides"]) == 4, len(ceuta["overrides"])
spring = next(o for o in ceuta["overrides"]
              if o["at_utc"] == "1918-05-06T23:00:00Z")
fall = next(o for o in ceuta["overrides"]
            if o["at_utc"] == "1918-10-07T22:00:00Z")
assert "Mop-up-194" not in spring["note"]
assert "Mop-up-194" not in fall["note"]
spring["note"] = spring["note"] + ADD_CEUTA_SPRING
fall["note"] = fall["note"] + ADD_CEUTA_FALL

tetouan = cities["tetouan-ma"]
assert len(tetouan["overrides"]) == 34, len(tetouan["overrides"])
t56 = next(o for o in tetouan["overrides"]
           if o["at_utc"] == "1956-07-01T00:00:00Z")
assert "Mop-up-194" not in t56["note"]
t56["note"] = t56["note"] + ADD_TETOUAN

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


chain_tangier = merged_chain("Africa/Casablanca", cities["tangier-ma"])
chain_ceuta = merged_chain("Africa/Ceuta", cities["ceuta-es"])
chain_tetouan = merged_chain("Africa/Casablanca", cities["tetouan-ma"])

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
assert "Mop-up-194" in cities2["tangier-ma"]["overrides"][0]["note"]
assert "Mop-up-194" in cities2["ceuta-es"]["overrides"][2]["note"]
assert "Mop-up-194" in cities2["ceuta-es"]["overrides"][3]["note"]
assert "Mop-up-194" in cities2["tetouan-ma"]["overrides"][
    [o["at_utc"] for o in cities2["tetouan-ma"]["overrides"]].index(
        "1956-07-01T00:00:00Z")]["note"]
assert "Mop-up-194" in reg2["src_es_boe_decreto_1956_08_04_garcia_valino_cese"]["note"]
print("mop-up-194 encode OK: 0 new rows + 3 note updates (tangier-ma, "
      "ceuta-es x2, tetouan-ma) + 2 registry sources; cities %d; sources %d; "
      "overrides %d; chains Tangier %d / Ceuta %d / Tetouan %d"
      % (len(cities2), len(reg2), n_over, chain_tangier, chain_ceuta,
         chain_tetouan))

# Regenerate ATTRIBUTIONS.md (registry changed by +2 sources).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
