"""Mop-up-196 encoder (2026-11-07): t9b-m4 remainder, online legs
(continuation of mop-up-195's ranked open list, items 1-6).

All primary/PD/facts-only. Coordinator + 3 research passes + 2
live-browser legs (CEDEJ viewer, 5m; Diputacion de Cadiz archive, 16m).

RESULT: 0 new rows (honest negatives throughout) + note updates
(ceuta-es x1, tunis-tn x1) + 5 new registry sources + 3 registry note
upgrades. Cities 811 (+0); sources 1654 -> 1659.

- PASS A (Gaceta nums. 93-95 + BOP Cadiz Num. 79 hunt, text routes):
  Gaceta num. 93 (3 Apr 1919) CLOSED NEGATIVE -- the last unchecked
  Gaceta in the 31 Mar-3 Apr window, so a 1919 Gobernacion circular is
  now excluded from nums. 88-95. Gaceta num. 94 (4 Apr 1919) holds a NEW
  Instruccion Publica Real orden (Madrid, 2 Apr 1919, Salvatella)
  ordering ministry-dependent centres to adopt the new horario, citing
  RD 28 Mar Art. 3 -- corroborates the 6 Apr 23:00 instant a second
  time but names no locality and justifies no row. Num. 95 negative.
  Num. 79 still unlocated by every catalogue/title route (BNE
  Hemeroteca Digital has NO BOP Cadiz title at all); the Sunday-6-Apr
  ordinary-issue hypothesis weakened (April run published on no Sunday).
  Decree NOT reproduced in the BOP ordinary issues checked (Tarragona
  10 Apr, Zamora 14 Apr via Internet Archive). OCR caveats recorded.
- PASS B (BOZP digitised runs): no 1918/1924 Google Books volume under
  either title (only the known 1913-only TCRXAAAAMAAJ); OldNews BOZP
  span CONFIRMED firsthand 1925-1956, 4,205 scans -- the 1918/1924
  windows are definitively NOT in OldNews, but its search-OCR is
  JS-driven and unreachable by text fetch (zero hits is a route null,
  not evidence of absence). CRL FOG lists the BOZP title; holdings
  detail not retrievable by text fetch. FLAG: Google Books API is
  429-blocked again this run (3 attempts) -- the '429 has cooled'
  premise does NOT hold for the API endpoint; do not retry the API next
  run.
- PASS C (Tunisia / Sudan / Egypt): Tunisia May 22-23 advance report
  now DOUBTFUL, not just unverified -- exact-phrase searches found no
  corroboration, and the only 1943 Tunis tables located show no May
  change (possibly a misread of the 25 April re-advance). JORF Algiers
  run began 10 Jun 1943 (after the alleged advance); the holding
  commandement journal is on neither OldNews nor Gallica (physical-only,
  AN FRAN_IR_001514; F/60MLI/23 boite 26). Positive pin: Senat Rapport
  no 50 (1961-62) cites 'Journal officiel du commandement en chef,
  Alger, 27 mai 1943' -- that issue exists. Sudan: four Arabic
  exact-phrase searches found nothing; NEW LIVE ROUTE -- moj.gov.sd is
  live and publishes Official Gazette PDFs (only Sep-Oct 2026 listed;
  2017 archive depth needs a live-browser leg). Egypt: no 20th-century
  al-Waqa'i' run online anywhere; nearest finding aid is laweg.net
  (109,104 legislations, frozen Mar 2020).
- BROWSER LEG 1 (CEDEJ viewer): viewer STILL systemically blocked
  (fourth consecutive run) -- DocumentFrm.aspx returns an empty
  response for every request, including a nonexistent documentID=1, so
  the failure is not record-specific. Catalogue titles now read in full
  via the Arabic interface (English interface blanks Arabic titles):
  doc 824028 (4 Jul 1984) 'With the beginning of summer time, how much
  electricity did we consume in the fasting month?', subject Energy and
  industry, author Adel Ibrahim, publisher Unknown; doc 11341 (31 Mar
  1984) 'Tomorrow, summer working hours', subject Work, author/publisher
  Unknown. No article text, so the 1984 Ramadan break stays open. Next
  routes: BA DAM/DAF store access, or a direct CEDEJ/BA request for the
  two clippings.
- BROWSER LEG 2 (Diputacion de Cadiz archive): NUM. 79 ANOMALY
  RESOLVED -- the 'Num. 79' on pp. 3-4 of the 5 Apr 1919 PDF is a
  running header inside issue Num. 78, not a separate issue (pp. 1-2
  headed 78, pp. 3-4 headed 79, all dated 5 Apr 1919; the Algeciras tax
  list continues mid-word p. 3 to p. 4). Masthead arithmetic closes
  exactly: 1 Apr = 74; 4 Apr = 77; 5 Apr = 78; 7 Apr = 80; 8 Apr = 81;
  11 Apr = 84; 30 Apr = 98 -- a single number (79) consumed on Sunday
  6 Apr 1919, none on the other Sundays or Holy Thu/Fri; masthead 'Se
  publica todos los dias, excepto los festivos.' The monthly index was
  read in place (pp. 3-4 of the 30 Apr issue, Num. 98): under 'Gobierno
  Civil' it lists verbatim 'Circular acerca del cambio de hora, (B. E.
  num. 78).' and 'R. D. sobre el cambio de hora, 74.' -- the Royal
  Decree is in the 1 Apr issue, p. 1 (verified). The index's other '79'
  citations: 'Matricula industrial, 79 y 80' reconciled (Algeciras list
  on 5 Apr pp. 3-4 + 7 Apr issue); 'Provision en propiedad de plazas de
  Maestros, 77 y 79' NOT located on the 5 Apr pp. 3-4 read -- leaves
  open, but does not prove, a separate 6 Apr publication numbered 79.
  B.E. num. 78 STILL UNLOCATED: no 6 Apr file, no extraordinario file;
  all 6 Apr filename variants 404; archive search '79' /
  'extraordinario' / 'cambio de hora' returns nothing (date filter
  broken -- control search for known-existing 05/04/1919 also returns
  nothing); folder listing 403. NEW LEAD: the April link list is
  INCOMPLETE -- probing unlinked gap days found 1919_04_11.pdf EXISTS
  (Viernes 11 de Abril, Num. 84, 4 pp.) although the volume page never
  links it (it links 10 Apr twice instead); other gaps genuinely absent
  (13, 17, 18, 20, 27 Apr all 404). Best next route: ask the Archivo
  Provincial de Cadiz directly about the April 1919 Boletin
  Extraordinario (B. E. num. 78) -- enquiry needs approval before
  contact. 5 Apr issue read in full, 7 Apr pp. 1-2 read, 1/4/8/11/30
  Apr skimmed: no circular text; Ceuta not named in connection with
  the hour change anywhere found.

ENCODING: 0 new rows. Note updates only (no instant/offset/kind/
certainty changes; merged timelines unchanged):
- ceuta-es 1918-05-06 annotation row: append the Num. 79 resolution +
  Gaceta 93 closure + Gaceta 94 corroboration + B.E. 78 status.
- tunis-tn 1943-03-29 annotation row: append the May-report downgrade
  to doubtful + JORF Algiers start date + commandement-journal pins.
Registry: +5 sources (Gaceta 1919 nums. 93 + 94; moj.gov.sd; laweg.net;
Senat Rapport 50) + note upgrades on src_es_bop_cadiz_archivo_digital,
src_cedej_press_archive, src_gbooks_bozp_1913.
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
assert n_reg_before == 1654, n_reg_before

# ================= Registry: 5 new sources =================
NEW_SOURCES = {
    "src_es_gaceta_1919_93": {
        "id": "src_es_gaceta_1919_93",
        "title": "Gaceta de Madrid núm. 93, 3 April 1919 (BOE Gazeta PDF)",
        "url": "https://www.boe.es/gazeta/dias/1919/04/03/pdfs/GMD-1919-93.pdf",
        "license": "Public domain — Spanish official gazette (facts only; no data ingested).",
        "attribution": "Gaceta de Madrid, 3 April 1919",
        "note": "Mop-up-196 (Pass A, 2026-11-07): read in full (4,066 OCR lines). CLOSED NEGATIVE — the last unchecked Gaceta in the 31 Mar–3 Apr window: no Gobernación circular on the 1919 spring DST change. A 1919 Gobernación circular is now excluded from Gaceta núms. 88–95.",
    },
    "src_es_gaceta_1919_94": {
        "id": "src_es_gaceta_1919_94",
        "title": "Gaceta de Madrid núm. 94, 4 April 1919 (BOE Gazeta PDF) — Instrucción Pública Real orden on the 1919 horario",
        "url": "https://www.boe.es/gazeta/dias/1919/04/04/pdfs/GMD-1919-94.pdf",
        "license": "Public domain — Spanish official gazette (facts only; no data ingested).",
        "attribution": "Gaceta de Madrid, 4 April 1919",
        "note": "Mop-up-196 (Pass A, 2026-11-07): read in full. Holds a NEW Instrucción Pública Real orden (Madrid, 2 Apr 1919, Salvatella) ordering ministry-dependent centres to adopt the new horario, citing RD 28 Mar Art. 3 — corroborates the 6 Apr 23:00 instant a second time, but names no locality and justifies no city row. Operative text reconstructed from interleaved two-column OCR; wording approximate, facts solid.",
    },
    "src_sd_moj_gazette": {
        "id": "src_sd_moj_gazette",
        "title": "Sudan Ministry of Justice — Official Gazette publications (moj.gov.sd)",
        "url": "https://www.moj.gov.sd/",
        "license": "Public-domain government gazette (Sudan); used as a research route only — no 2017 text read yet.",
        "attribution": "Sudan Ministry of Justice",
        "note": "Mop-up-196 (Pass C, 2026-11-07): NEW LIVE ROUTE for Sudan Res. 352/2017 — moj.gov.sd is live and publishes Official Gazette PDFs under 'إصدارات الوزارة' (Ministry publications), e.g. 'الجريدة الرسمية 15 اكتوبر 2026م' (added 27 Oct 2026). Only Sep–Oct 2026 issues are listed on the homepage; whether the 2017 archive is posted needs a live-browser leg. Enquiry routes (MoJ, TPRA, NTC 2017 IANA contacts) need approval before any outward contact.",
    },
    "src_eg_laweg": {
        "id": "src_eg_laweg",
        "title": "laweg.net — Egypt Law & Judiciary Portal (بوابة مصر للقانون والقضاء)",
        "url": "https://www.laweg.net/Default.aspx?action=LegsCates&FIID=1338",
        "license": "Private Bar Association portal; a finding aid only — any hit must be verified against the gazette before it grounds a row.",
        "attribution": "laweg.net",
        "note": "Mop-up-196 (Pass C, 2026-11-07): nearest finding aid for the Egypt 1983/84/89 decisions — claims 109,104 legislations since 1856 in 400,000 Word pages, updates frozen 25 Mar 2020; categories include 'الجريدة الرسمية والوقائع المصرية' (Official Journal and al-Waqa'i' al-Misriyya). Needs a live-browser search; no 20th-century al-Waqa'i' run is online anywhere found.",
    },
    "src_fr_senat_1961_50": {
        "id": "src_fr_senat_1961_50",
        "title": "Sénat, Rapport no 50, session 1961–1962 (cites the Journal officiel du commandement en chef, Alger, 27 mai 1943)",
        "url": "https://www.senat.fr/rap/1961-1962/i1961_1962_0050.pdf",
        "license": "Public domain — French parliamentary document.",
        "attribution": "Sénat, Rapport no 50 (1961–1962)",
        "note": "Mop-up-196 (Pass C, 2026-11-07): cites 'Journal officiel du commandement en chef, Alger, 27 mai 1943' for the ordonnance of 13 May 1943 abrogating the congé d'armistice. Proves late-May 1943 issues of the commandement journal exist and are citable in later official publications; the 27 May 1943 issue is the one to request for any retrospective publication of a late-May time text (AN FRAN_IR_001514; F/60MLI/23 boîte 26).",
    },
}
for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    reg[sid] = entry

# Registry note upgrades.
bop = reg["src_es_bop_cadiz_archivo_digital"]
assert "Mop-up-196" not in bop["note"]
bop["note"] = bop["note"] + (
    " Mop-up-196 (live browser, 2026-11-07 10:14-10:30 UTC, 16m): NUM. 79"
    " ANOMALY RESOLVED — the 'Núm. 79' on pp. 3-4 of the 5 Apr 1919 PDF"
    " is a running header inside issue Núm. 78, not a separate issue"
    " (pp. 1-2 headed 78, pp. 3-4 headed 79, all dated 5 Apr 1919; the"
    " Algeciras tax list continues mid-word p. 3 to p. 4). Masthead"
    " arithmetic closes exactly: 1 Apr = 74; 4 Apr = 77; 5 Apr = 78;"
    " 7 Apr = 80; 8 Apr = 81; 11 Apr = 84; 30 Apr = 98 — a single number"
    " (79) consumed on Sunday 6 Apr 1919, none on the other Sundays or"
    " Holy Thu/Fri; masthead 'Se publica todos los días, excepto los"
    " festivos.' The monthly index was read in place (pp. 3-4 of the 30"
    " Apr issue, Núm. 98): under 'Gobierno Civil' it lists verbatim"
    " 'Circular acerca del cambio de hora, (B. E. núm. 78).' and 'R. D."
    " sobre el cambio de hora, 74.' (the Royal Decree is in the 1 Apr"
    " issue, p. 1, verified). The index's other '79' citations:"
    " 'Matrícula industrial, 79 y 80' reconciled (Algeciras list on 5 Apr"
    " pp. 3-4 + 7 Apr issue); 'Provisión en propiedad de plazas de"
    " Maestros, 77 y 79' NOT located on the 5 Apr pp. 3-4 read — leaves"
    " open, but does not prove, a separate 6 Apr publication numbered 79."
    " B.E. núm. 78 STILL UNLOCATED: no 6 Apr file, no extraordinario"
    " file; all 6 Apr filename variants 404; archive search '79' /"
    " 'extraordinario' / 'cambio de hora' returns nothing (date filter"
    " broken — control search for known-existing 05/04/1919 also returns"
    " nothing); folder listing 403. NEW LEAD: the April link list is"
    " INCOMPLETE — probing unlinked gap days found 1919_04_11.pdf EXISTS"
    " (Viernes 11 de Abril, Núm. 84, 4 pp.) although the volume page"
    " never links it (it links 10 Apr twice instead); other gaps genuinely"
    " absent (13, 17, 18, 20, 27 Apr all 404). Best next route: ask the"
    " Archivo Provincial de Cádiz directly about the April 1919 Boletín"
    " Extraordinario (B. E. núm. 78) — enquiry needs approval before"
    " contact. 5 Apr issue read in full, 7 Apr pp. 1-2 read, 1/4/8/11/30"
    " Apr skimmed: no circular text; Ceuta not named in connection with"
    " the hour change anywhere found."
)

cedej = reg["src_cedej_press_archive"]
assert "Mop-up-196" not in cedej["note"]
cedej["note"] = cedej["note"] + (
    " Mop-up-196 (live browser, 2026-11-07 10:14-10:19 UTC, 5m): viewer"
    " STILL systemically blocked (fourth consecutive run) —"
    " DocumentFrm.aspx returns an empty response for every request,"
    " including a nonexistent documentID=1, so the failure is not"
    " record-specific; other site pages load normally. Catalogue titles"
    " now read in full via the Arabic interface (the English interface"
    " blanks Arabic titles): doc 824028 (4 Jul 1984) 'With the beginning"
    " of summer time, how much electricity did we consume in the fasting"
    " month?', subject Energy and industry, author Adel Ibrahim,"
    " publisher Unknown; doc 11341 (31 Mar 1984) 'Tomorrow, summer"
    " working hours', subject Work, author/publisher Unknown. No article"
    " text, so the 1984 Ramadan break stays open. Next routes: BA DAM/DAF"
    " store access, or a direct CEDEJ/Bibliotheca Alexandrina request for"
    " the two clippings."
)

gbooks = reg["src_gbooks_bozp_1913"]
assert "Mop-up-196" not in gbooks["note"]
gbooks["note"] = gbooks["note"] + (
    " Mop-up-196 (Pass B, 2026-11-07): FLAG — the Google Books API is"
    " 429-blocked again this run (3 attempts, then stopped). The '429 has"
    " cooled' premise does NOT hold for the API endpoint (web search /"
    " live browser still work). Do NOT retry the API next run without a"
    " cooling interval. No 1918 or 1924 BOZP volume found under either"
    " gazette title; OldNews BOZP span confirmed firsthand 1925-1956 /"
    " 4,205 scans, so the 1918/1924 windows are definitively not in"
    " OldNews."
)

# ================= Note updates (0 new rows) =================
ADD_CEUTA = (
    " Mop-up-196 (live browser, 2026-11-07 10:14-10:30 UTC, 16m + Pass A"
    " + Pass B): NUM. 79 ANOMALY RESOLVED — the 'Núm. 79' on pp. 3-4 of"
    " the 5 Apr 1919 PDF is a running header inside issue Núm. 78, not a"
    " separate issue (pp. 1-2 headed 78, pp. 3-4 headed 79, all dated 5"
    " Apr 1919; the Algeciras tax list continues mid-word p. 3 to p. 4)."
    " Masthead arithmetic closes exactly: 1 Apr = 74; 4 Apr = 77; 5 Apr ="
    " 78; 7 Apr = 80; 8 Apr = 81; 11 Apr = 84; 30 Apr = 98 — a single"
    " number (79) consumed on Sunday 6 Apr 1919, none on the other Sundays"
    " or Holy Thu/Fri; masthead 'Se publica todos los días, excepto los"
    " festivos.' The monthly index was read in place (pp. 3-4 of the 30"
    " Apr issue, Núm. 98): under 'Gobierno Civil' it lists verbatim"
    " 'Circular acerca del cambio de hora, (B. E. núm. 78).' and 'R. D."
    " sobre el cambio de hora, 74.' (the Royal Decree is in the 1 Apr"
    " issue, p. 1, verified). The index's other '79' citations:"
    " 'Matrícula industrial, 79 y 80' reconciled; 'Provisión en propiedad"
    " de plazas de Maestros, 77 y 79' NOT located on the 5 Apr pp. 3-4"
    " read — leaves open, but does not prove, a separate 6 Apr"
    " publication numbered 79. B.E. núm. 78 STILL UNLOCATED: no 6 Apr"
    " file, no extraordinario file; all 6 Apr filename variants 404;"
    " archive search returns nothing (date filter broken per control"
    " test); folder listing 403. NEW LEAD: the April link list is"
    " INCOMPLETE — probing unlinked gap days found 1919_04_11.pdf EXISTS"
    " (Viernes 11 de Abril, Núm. 84, 4 pp.) although the volume page"
    " never links it (it links 10 Apr twice instead); other gaps genuinely"
    " absent (13, 17, 18, 20, 27 Apr all 404). Best next route: ask the"
    " Archivo Provincial de Cádiz directly about the April 1919 Boletín"
    " Extraordinario (B. E. núm. 78) — enquiry needs approval before"
    " contact. Pass A: Gaceta núm. 93 (3 Apr 1919) CLOSED NEGATIVE — the"
    " last unchecked Gaceta in the 31 Mar–3 Apr window; a 1919 Gobernación"
    " circular is now excluded from núms. 88–95. Gaceta núm. 94 (4 Apr"
    " 1919) holds a NEW Instrucción Pública Real orden (Madrid, 2 Apr"
    " 1919, Salvatella) ordering ministry-dependent centres to adopt the"
    " new horario, citing RD 28 Mar Art. 3 — corroborates the 6 Apr 23:00"
    " instant a second time but names no locality and justifies no row."
    " Pass B: Google Books API 429-blocked again (3 attempts) — do not"
    " retry the API next run. Ceuta 1918–19 stays UNDECIDED."
    " (src_es_bop_cadiz_archivo_digital, src_es_gaceta_1919_93,"
    " src_es_gaceta_1919_94, src_gbooks_bozp_1913)."
)

ADD_TUNIS = (
    " [Mop-up-196 addendum, 2026-11-07: the May 22–23 advance report is"
    " now DOUBTFUL, not just unverified — exact-phrase searches found no"
    " corroboration, and the only 1943 Tunis tables located show no May"
    " change (29 Mar, 17 Apr, 25 Apr, 4 Oct); the press OCR may have"
    " misread the 25 April re-advance. JORF Algiers began 10 Jun 1943"
    " (Berkeley reprint catalogue), AFTER the alleged advance, so a decree"
    " ordering it would sit in the Journal officiel du commandement en"
    " chef français (11 Feb–30 May 1943), which is on neither OldNews nor"
    " Gallica — physical-only at the Archives nationales (FRAN_IR_001514;"
    " F/60MLI/23 boîte 26 holds photocopies of the Feb–May 1943 texts)."
    " Positive pin: Sénat Rapport no 50 (1961–62) cites 'Journal officiel"
    " du commandement en chef, Alger, 27 mai 1943' — that issue exists and"
    " is the one to request for any retrospective publication of a"
    " late-May time text. No May row is encoded. (src_fr_senat_1961_50,"
    " lead only.)]"
)

ceuta = cities["ceuta-es"]
assert len(ceuta["overrides"]) == 4, len(ceuta["overrides"])
spring = next(o for o in ceuta["overrides"]
              if o["at_utc"] == "1918-05-06T23:00:00Z")
assert "Mop-up-196" not in spring["note"]
spring["note"] = spring["note"] + ADD_CEUTA

tunis = cities["tunis-tn"]
mar29 = next(o for o in tunis["overrides"]
             if o["at_utc"] == "1943-03-29T01:00:00Z")
assert "Mop-up-196" not in mar29["note"]
mar29["note"] = mar29["note"] + ADD_TUNIS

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
chain_tunis = merged_chain("Africa/Tunis", cities["tunis-tn"])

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
assert len(reg2) == n_reg_before + 5, (len(reg2), n_reg_before)
assert "Mop-up-196" in cities2["ceuta-es"]["overrides"][2]["note"]
assert "Mop-up-196" in next(
    o["note"] for o in cities2["tunis-tn"]["overrides"]
    if o["at_utc"] == "1943-03-29T01:00:00Z")
assert "Mop-up-196" in reg2["src_es_bop_cadiz_archivo_digital"]["note"]
assert "Mop-up-196" in reg2["src_cedej_press_archive"]["note"]
assert "Mop-up-196" in reg2["src_gbooks_bozp_1913"]["note"]
for sid in NEW_SOURCES:
    assert sid in reg2, sid
print("mop-up-196 encode OK: 0 new rows + 2 note updates (ceuta-es x1, "
      "tunis-tn x1) + 5 registry sources + 3 registry note upgrades; "
      "cities %d; sources %d; overrides %d; chains Ceuta %d / Tunis %d"
      % (len(cities2), len(reg2), n_over, chain_ceuta, chain_tunis))

# Regenerate ATTRIBUTIONS.md (registry changed by +5 sources).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
