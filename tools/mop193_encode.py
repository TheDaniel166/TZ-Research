"""Mop-up-193 encoder (2026-11-07): Spanish Morocco / Tangier / Ceuta remainder.

All primary/PD/facts-only. Coordinator + 3 research passes (A: Tetouan
1956 day/hour; B: Tangier 1917/18; C: Tetouan 1918-25 holdings) + 1 live-
browser leg (Ceuta BOP Cadiz remaining issues). Findings JSON in
hidden_files/mop193-{A,B,C}-findings.json, mop193-summary.json,
mop193-browser-findings.json.

RESULT: 0 new rows (honest negatives throughout) + 2 note updates on
ceuta-es. No new registry sources (all citations use existing
src_es_bop_cadiz_archivo_digital / src_iana_2026e).

- PASS A (Tetouan 1956): honest negative. UN A/C.4/375 re-read firsthand:
  month bracket only, no day, no clock mention -- route exhausted. Rabat
  Bulletin officiel sweep extended negative through no. 2293 (5 Oct 1956),
  except nos. 2289/2290 absent from gazettes.africa (CRL holds 2289,
  record 460095; one page read, no time text). New bracket datum: Tetouan
  arrondissement created by arrete of 17 Sep 1956 (BO no. 2293) --
  administrative absorption ran into September, reinforcing that July is
  a zone-transfer bracket, not a proven clock month. BVPH 429 again
  (3 attempts) -- final 1956 BOZP issues nos. 15-26 remain the decisive
  unsearched source. Best next route: Diario de Africa Jul-Aug 1956,
  digitized by BNE (Sep 2023) but rights-restricted to on-site BNE
  terminals or CC AA conservation-centre terminals. The estimated
  1956-07-01 row in tetouan-ma stands unchanged.
- PASS B (Tangier 1917/18): honest negative + legal-scope resolution.
  BO n. 290 re-read firsthand: the 10 May 1918 dahir covers only the
  "zone francaise" / "territoire du Protectorat de la France au Maroc"
  -- it does NOT apply to Tangier as a matter of law. The 1923 Tangier
  Statute (UN text, read in full) contains no time clause, and Art. 8
  confirms Sherifian instruments did not automatically extend to the
  Zone. French route for 1917 also excluded (no French-Morocco DST in
  1917; BO n. 248 sommaire clean). Spanish route: no evidence -- the IGN
  official history of Spanish legal time contains zero mentions of
  "Marruecos". Only positive hint anywhere is one hedged secondary
  sentence ("Tangier probably had daylight saving... in 1917 and 1918")
  in an unidentified book chapter (NTDL chunk 351) -- lead only. Five
  mutually exclusive candidate patterns tabulated for a future press
  check -- explicitly not proposed rows. Flagged, not actioned:
  Tangier's inherited 1913-10-26 LMT->GMT seed row is itself unverified
  for Tangier (same Protectorat-scope wording) -- a separate question
  for a later pass.
- PASS C (Tetouan 1918-25 + holdings): honest negative, strongest
  physical lead of the chunk. BGAT (Biblioteca General y Archivo de
  Tetuan) holds, per staff member Ahmed Teimi, "la totalidad de la
  coleccion del Boletin Oficial del Protectorado Espanol" -- physical,
  on-site only; no online catalogue/shelfmark surfaced (stated
  honestly). BNE Africa collection holds >2,000 periodical titles
  including protectorate bulletins, but no title-level BOZP record was
  retrievable via web search -- direct catalogo.bne.es search is the
  next step. AGA holds administrative files, not a gazette run (PARES
  fallback identified). CDMH Salamanca: negative and closed (remit
  1936-1978). WorldCat: no record located; CCPB unsearched.
  Cataloguing trap found: the gazette was titled "...Zona de
  Influencia..." until 10 Nov 1918, so the Apr-Oct 1918 DST window sits
  under the old title in every catalogue. BVPH 1925 check NOT done --
  HTTP 429 after 3 attempts (third consecutive run); no. 8 pp. 41/53
  and May/Sep/Oct 1925 remain unchecked. Ifni untouched, no new lead;
  BOE 307/95 refutations stand.
- BROWSER LEG (Ceuta BOP Cadiz): NARROWED, not resolved. All 16 existing
  issues in the three assigned ranges read (65 pp.) + index-flagged
  26 Sep 1919. RD 3 Apr 1918 reproduced (BOP Num. 80, 9 Apr 1918, p. 1);
  RO Circular 11 Apr 1918 + Governor instruction to all province
  mayors to advance public clocks 15 Apr 23:00 (Extraordinario Num. 84,
  13 Apr 1918, p. 5) -- Ceuta never named, but Ceuta's ayuntamiento is
  a province municipality in the BOP, so the order on its face reached
  Ceuta's mayor (inference, not proof of compliance). 1919 return order
  found (Num. 217, 26 Sep 1919, p. 1; 25-hour day 6 Oct); no scope, no
  Ceuta mention; spring 1919 decree never reproduced in the issues
  read. No Ceuta clock notice anywhere in the ranges. Best next route:
  BOP 3-7 Oct 1919 + April 1919 monthly index; Gaceta de Madrid scope
  clauses; Actas del Ayuntamiento de Ceuta.

ENCODING: append a mop-up-193 addendum to each of the two ceuta-es
disputed annotation rows (1918 spring + 1918 fall). No instant, offset,
kind or certainty changes; merged timeline unchanged.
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

ADD_SPRING = (
    " Mop-up-193 (live browser, 2026-11-07 01:16-01:56 UTC, 40m): the "
    "remaining unread BOP Cadiz issues are now read -- 7-14 Apr 1918, "
    "8-14 Apr 1919, 29 Sep-2 Oct 1919, all pages (16 issues, 65 pp.) + "
    "index-flagged 26 Sep 1919 Num. 217. NEW: the RD of 3 Apr 1918 IS "
    "reproduced in the BOP (Num. 80, 9 Apr 1918, p. 1, Gaceta del 4 "
    "Abril): Art. 1 advance 15 Apr 23:00, Art. 2 return 6 Oct, Art. 3 "
    "ministerial execution orders; NO territorial scope stated. NEW: "
    "BOLETIN OFICIAL EXTRAORDINARIO Num. 84, 13 Apr 1918, p. 5 publishes "
    "the RO Circular of 11 Apr 1918 (Gobernacion, Garcia Prieto; Gaceta "
    "del 12 Abril) + Governor (interim Isidoro Villanueva, Cadiz 13 Apr "
    "1918) instructing 'los Sres. Alcaldes de esta provincia' to advance "
    "all public clocks 15 Apr at 23:00; Ceuta is NOT named, but Ceuta's "
    "ayuntamiento appears in the BOP as a province municipality (its "
    "edicts are published there; Ceuta is listed among the municipalities "
    "in the 9 Apr subsistence circular Num. 1139), so the order on its "
    "face reached Ceuta's mayor -- an inference, not proof of compliance. "
    "No Ceuta clock notice in any issue read; the only Ceuta-specific "
    "time item remains the 4 Oct 1918 Hacienda office-hours item. For "
    "1919: the 6 Apr 1919 decree was NOT reproduced in any 8-14 Apr 1919 "
    "issue and no 1919 implementation circular appeared; the return order "
    "was found via the September index (BOP Num. 217, 26 Sep 1919, p. 1, "
    "Ministerio de Abastecimientos RO, Gaceta del 23 Sep: 6 Oct a 25-hour "
    "day, clocks back to 24:00) -- again no scope, no Ceuta mention. The "
    "seed has no 1919 Ceuta rows, so there is nothing to annotate for "
    "1919; the 1919 silence stays unproven either way. Two earlier "
    "readings corrected: the Trasatlantica advertisement reads 'Una "
    "expedicion mensual a Centro America', not 'a Ceuta'; the Gaceta del "
    "1 de Octubre 1918 Fomento railway order did not appear in these "
    "ranges. Access note: archivodigital.dipucadiz.es home returns plain "
    "403; working route is the Diputacion main site + direct PDF URLs "
    "(.../pdf_BOP/YYYY/YYYY_MM_DD.pdf). Ceuta 1918-19 stays UNDECIDED "
    "(narrowed for 1918: ordered province-wide, compliance unproven). "
    "Best next route: BOP 3-7 Oct 1919 issues + April 1919 monthly "
    "index; Gaceta de Madrid texts of both decrees for any scope clause; "
    "Actas del Ayuntamiento de Ceuta, Apr/Oct 1918-19 "
    "(src_es_bop_cadiz_archivo_digital)."
)

ADD_FALL = (
    " Mop-up-193 (live browser, 2026-11-07 01:16-01:56 UTC, 40m): the "
    "remaining unread BOP Cadiz issues are now read -- 7-14 Apr 1918, "
    "8-14 Apr 1919, 29 Sep-2 Oct 1919, all pages (16 issues, 65 pp.) + "
    "index-flagged 26 Sep 1919 Num. 217. The spring leg found the RD of "
    "3 Apr 1918 reproduced (BOP Num. 80, 9 Apr 1918, p. 1; advance 15 Apr "
    "23:00, return 6 Oct, no scope stated) and the Governor's 13 Apr 1918 "
    "extraordinario ordering all province mayors to advance the public "
    "clocks (Num. 84, p. 5) -- Ceuta never named; see the 1918-05-06 row "
    "for the full account. For the return: the 1919 return order was "
    "found via the September index (BOP Num. 217, 26 Sep 1919, p. 1, "
    "Ministerio de Abastecimientos RO, Gaceta del 23 Sep: 6 Oct a 25-hour "
    "day, clocks back to 24:00) -- again no scope, no Ceuta mention. No "
    "Ceuta clock notice in any issue read; the only Ceuta-specific time "
    "item remains the 4 Oct 1918 Hacienda office-hours item. Ceuta "
    "1918-19 stays UNDECIDED (narrowed for 1918: ordered province-wide, "
    "compliance unproven). Best next route: BOP 3-7 Oct 1919 issues + "
    "April 1919 monthly index; Gaceta de Madrid scope clauses; Actas del "
    "Ayuntamiento de Ceuta, Apr/Oct 1918-19 "
    "(src_es_bop_cadiz_archivo_digital)."
)

ceuta = cities["ceuta-es"]
assert len(ceuta["overrides"]) == 4, len(ceuta["overrides"])
spring = next(o for o in ceuta["overrides"]
              if o["at_utc"] == "1918-05-06T23:00:00Z")
fall = next(o for o in ceuta["overrides"]
            if o["at_utc"] == "1918-10-07T22:00:00Z")
assert "Mop-up-193" not in spring["note"]
assert "Mop-up-193" not in fall["note"]
# The mop-up-185 addendum ends with the now-superseded "Remaining unread"
# sentence; keep it as history and append the mop-up-193 addendum.
spring["note"] = spring["note"] + ADD_SPRING
fall["note"] = fall["note"] + ADD_FALL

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

with open(cities_p, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=1)

# Re-verify on disk.
cities2 = json.load(open(cities_p))
assert len(cities2) == n_keys_before, (len(cities2), n_keys_before)
assert sum(1 for v in cities2.values() if isinstance(v, dict)) == n_cities_before
n_over = sum(len(v.get("overrides", [])) for k, v in cities2.items()
             if k != "_note")
assert n_over == n_over_before, (n_over, n_over_before)
assert len(cities2["ceuta-es"]["overrides"]) == 4
assert "Mop-up-193" in cities2["ceuta-es"]["overrides"][2]["note"]
assert "Mop-up-193" in cities2["ceuta-es"]["overrides"][3]["note"]
print("mop-up-193 encode OK: 0 new rows + 2 note updates (ceuta-es 1918 "
      "spring/fall annotation rows); cities %d; sources %d; overrides %d; "
      "Ceuta merged chain %d rows"
      % (len(cities2), len(reg), n_over, chain_ceuta))

# Regenerate ATTRIBUTIONS.md (registry unchanged; expect a no-op diff).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
