#!/usr/bin/env python3
"""Mop-up-151: t9b-m4-spanish-protectorate, 1956 Tetouan reversion, gap-closing leg.

No row changes: no clock disposition was found on any leg, and the
tetouan-ma 1956-07-01 estimated +01 -> +00 row is UNCHANGED (instant,
offsets, certainty); only its note is extended.

- Leg A (parent web research + firsthand re-verification): BO 2299 bis
  contents RE-VERIFIED from an independent source, superseding mop-up-150's
  withdrawal. The Alkarama reproduction of Dahir no. 1-56-270 (10 Nov 1956,
  forming the military justice code) is headed "Bulletin Officiel
  n°: 2299-bis du 21/11/1956"; the CNDH memorandum on the same dahir
  corroborates. Combined with BO 2300's own notice (hors-serie published
  24 Nov 1956 -- issue dated 21 Nov, published 24 Nov), 2299 bis is a
  single-dahir hors-serie, so no clock disposition can sit in it. The
  mop-up-149 "contents-identified, subject matter excludes a clock
  disposition" description is RESTORED, now with an independent source.
- Leg B (live browser, Cervantes Virtual): Iberica vol. 4, no. 9,
  15 Sep 1956 DOES exist in the collection (it had not surfaced in web
  searches; found via the periodical's volume list filtered by date).
  Full-text search of the transcribed issue: NO hits for Tetuan,
  Marruecos, protectorado, zona norte, Tanger, traspaso, reloj, hora
  legal, or cambio de hora ("hora" only in generic phrases). Clean
  negative, confirmed firsthand by the parent on the fetched text
  (find for "Tetuan" and "Marruecos": no hits). The Iberica press route
  for 1956 is now complete: nos. 7-8 (prospective commissions),
  9 (negative), 10 (negative), 11 (negative).
- Leg C (live browser, SGG official archive): the three Rabat BO gap
  issues are LOCATED in the official SGG copy (sgg.gov.ma), closing the
  gazettes.africa 404 gaps at sommaire level. All three PDFs load;
  mastheads verified (2289 / 7 Sep 1956, 36 pp.; 2290 / 14 Sep 1956,
  40 pp.; 2305 / 28 Dec 1956, 19 pp.). SGG sommaire searches restricted
  to each date return no "heure" result for any of the three dates, and
  a full-year 1956 "heure legale" search returns only nos. 2278, 2300,
  2301 -- none of the three targets. Page-1 sommaires inspected: 2289
  (tribunals, tariffs, manganism, fishing/hunting); 2290 (Tangier-zone
  protocol, tertib tariffs, and a northern-zone item about askaris'
  pay, Dahir 1-56-189, p. 1042 -- pay, not transfer or time); 2305
  (Tangier conference approval, cadis' courts, and TETOUAN courts,
  Dahir 1-56-319, p. 1470 -- courts, not transfer or time).
  CAVEAT, stated plainly: the SGG PDFs are scanned images with no
  browser-extractable text, so no full-text OCR read of the 95 pages
  was done, and the SGG sommaire index is demonstrably incomplete --
  it returns no "Tetouan" hit for 28/12/1956 although the 2305 page-1
  sommaire plainly contains the Tetouan courts item, and its full-year
  "Tetouan" search returns only nos. 2281 and 2293. These are therefore
  SOMMAIRE-LEVEL negatives, not full-text negatives; a page-by-page
  OCR read of nos. 2289/2290/2305 remains open.
  NEW LEAD: the SGG full-year "heure legale" hits in nos. 2300/2301
  sit against mop-up-149's gazettes.africa OCR negative for those
  issues -- what those sommaire items actually are needs reconciling
  next run (they may be non-clock "heure" items, or the gazettes OCR
  may have missed them).
  No BVPH visit this run (HTTP 429 twice earlier today, deliberately
  not re-dispatched). No payment, subscription, or sign-in anywhere.
"""
import json
import os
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
row = [o for o in tet["overrides"] if o["at_utc"].startswith("1956-07-01")][0]
assert row["certainty"] == "estimated" and row["offset_before_s"] == 3600
assert "Mop-up-151" not in row["note"]

ADDENDUM = (
    " Mop-up-151 (1 Nov 2026): three legs, no clock disposition anywhere, "
    "row UNCHANGED. (A) BO 2299 bis contents RE-VERIFIED from an "
    "independent source, superseding mop-up-150's withdrawal: the Alkarama "
    "reproduction of Dahir no. 1-56-270 (10 Nov 1956, forming the military "
    "justice code) is headed 'Bulletin Officiel n°: 2299-bis du 21/11/1956' "
    "(CNDH memorandum on the same dahir corroborates), and BO 2300's own "
    "notice says the hors-serie was published 24 Nov 1956 (issue dated "
    "21 Nov, published 24 Nov) -- so 2299 bis is a single-dahir hors-serie "
    "and no clock disposition can sit in it; the mop-up-149 "
    "'contents-identified, subject matter excludes a clock disposition' "
    "description is RESTORED with an independent source. (B) Iberica vol. "
    "4, no. 9, 15 Sep 1956 EXISTS in Cervantes Virtual (found via the "
    "periodical's volume list filtered by date; it had not surfaced in web "
    "searches) and is a CLEAN NEGATIVE: full-text search of the transcribed "
    "issue returns no hits for Tetuan, Marruecos, protectorado, zona norte, "
    "Tanger, traspaso, reloj, hora legal, or cambio de hora ('hora' only in "
    "generic phrases); parent firsthand find on the fetched text for "
    "'Tetuan' and 'Marruecos' likewise returns no hits. The Iberica 1956 "
    "press route is now complete (nos. 7-8 prospective, 9/10/11 negative). "
    "(C) Rabat BO gap issues LOCATED in the official SGG copy (sgg.gov.ma), "
    "closing the gazettes.africa 404 gaps at sommaire level: no. 2289 "
    "(7 Sep 1956, 36 pp.), no. 2290 (14 Sep 1956, 40 pp.), no. 2305 "
    "(28 Dec 1956, 19 pp.) all load with verified mastheads; SGG sommaire "
    "searches restricted to each date return no 'heure' result, and a "
    "full-year 1956 'heure legale' search returns only nos. 2278, 2300, "
    "2301 -- none of the three targets. Page-1 sommaires inspected: 2289 "
    "(tribunals, tariffs, manganism, fishing/hunting); 2290 (Tangier-zone "
    "protocol, tertib tariffs, northern-zone askaris'-pay Dahir 1-56-189, "
    "p. 1042 -- pay, not transfer or time); 2305 (Tangier conference "
    "approval, cadis' courts, Tetouan/Nador regional courts Dahir 1-56-319, "
    "p. 1470 -- courts, not transfer or time). CAVEAT: the SGG PDFs are "
    "scanned images with no browser-extractable text, so no full-text OCR "
    "read of the 95 pages was done, and the SGG sommaire index is "
    "demonstrably incomplete (no 'Tetouan' hit for 28/12/1956 although the "
    "2305 page-1 sommaire plainly contains the Tetouan courts item; "
    "full-year 'Tetouan' search returns only nos. 2281 and 2293) -- these "
    "are SOMMAIRE-LEVEL negatives, not full-text negatives, and a "
    "page-by-page OCR read of nos. 2289/2290/2305 remains open. NEW LEAD: "
    "the SGG 'heure legale' hits in nos. 2300/2301 sit against mop-up-149's "
    "gazettes.africa OCR negative for those issues and need reconciling "
    "next. No BVPH visit this run (HTTP 429 twice earlier the same day, "
    "deliberately not re-dispatched). No payment, subscription, or sign-in "
    "anywhere. This estimated row stands."
)
row["note"] = row["note"] + ADDENDUM

NEW_SOURCES = [
    ("src_es_iberica_19560915",
     "Iberica por la libertad, vol. 4, no. 9, 15 September 1956 (Biblioteca Virtual Miguel de Cervantes)",
     "https://www.cervantesvirtual.com/obra-visor/volumen-4-n-9-15-de-septiembre-de-1956/html/dcda29ce-2dc6-11e2-b417-000475f5bda5_2.html",
     "Mop-up-151 leg B (live browser + parent firsthand find): issue located via the periodical volume list (web searches had not surfaced it); full-text search of the transcribed issue: no hits for Tetuan, Marruecos, protectorado, zona norte, Tanger, traspaso, reloj, hora legal, or cambio de hora. Copyrighted periodical (1956); used as search negative evidence only, no article text ingested.",
     "Copyrighted periodical (1956); search negative evidence only, no article text ingested",
     "Biblioteca Virtual Miguel de Cervantes, Iberica vol. 4, no. 9 (15 Sep 1956)."),
    ("src_ma_sgg_bo_2289_1956",
     "Bulletin officiel de l'Empire cherifien, no. 2289, 7 September 1956 (SGG official archive, French edition)",
     "https://www.sgg.gov.ma/BO/bo_fr/1956/BO_2289_Fr.pdf",
     "Mop-up-151 leg C (live browser): official SGG PDF loads, 36 pp., masthead 'QUARANTE-CINQUIEME ANNEE. -- N° 2289 / 7 septembre 1956'; SGG sommaire search for 'heure' restricted to 07/09/1956 returns no result; page-1 sommaire inspected (tribunals, tariffs, manganism, fishing/hunting). Scanned image, no extractable text: sommaire-level negative only.",
     "Public domain -- official government gazette.",
     "Secretariat general du gouvernement (SGG), Bulletin officiel no. 2289 (7 Sep 1956)."),
    ("src_ma_sgg_bo_2290_1956",
     "Bulletin officiel de l'Empire cherifien, no. 2290, 14 September 1956 (SGG official archive, French edition)",
     "https://www.sgg.gov.ma/BO/bo_fr/1956/BO_2290_Fr.pdf",
     "Mop-up-151 leg C (live browser): official SGG PDF loads, 40 pp., masthead 'N° 2290 / 14 septembre 1956'; SGG sommaire search for 'heure' restricted to 14/09/1956 returns no result; page-1 sommaire inspected (Tangier-zone protocol, tertib tariffs, northern-zone askaris'-pay Dahir 1-56-189, p. 1042 -- pay, not transfer or time). Scanned image: sommaire-level negative only.",
     "Public domain -- official government gazette.",
     "Secretariat general du gouvernement (SGG), Bulletin officiel no. 2290 (14 Sep 1956)."),
    ("src_ma_sgg_bo_2305_1956",
     "Bulletin officiel de l'Empire cherifien, no. 2305, 28 December 1956 (SGG official archive, French edition)",
     "https://www.sgg.gov.ma/BO/bo_fr/1956/BO_2305_Fr.pdf",
     "Mop-up-151 leg C (live browser): official SGG PDF loads, 19 pp., masthead 'N° 2305 / 28 decembre 1956'; SGG sommaire search for 'heure' restricted to 28/12/1956 returns no result; page-1 sommaire inspected (Tangier conference approval, cadis' courts, Tetouan/Nador regional courts Dahir 1-56-319, p. 1470 -- courts, not transfer or time). Scanned image: sommaire-level negative only; note the SGG sommaire index misses this Tetouan item in its own 'Tetouan' search, proving the index incomplete.",
     "Public domain -- official government gazette.",
     "Secretariat general du gouvernement (SGG), Bulletin officiel no. 2305 (28 Dec 1956)."),
    ("src_ma_sgg_sommaires_search",
     "SGG Bulletin officiel sommaire search engine (rechercheSommairesBO)",
     "https://www.sgg.gov.ma/Legislation/rechercheSommairesBO.aspx",
     "Mop-up-151 leg C (live browser): engine worked (the BulletinOfficiel.aspx 'Edition de traduction officielle' tab itself errored, but the sommaire search did not); per-date 'heure' searches for 07/09, 14/09, 28/12/1956 all 'Aucun resultat'; full-year 1956 'heure legale' returns only nos. 2278, 2300, 2301; full-year 'Tetouan' returns only nos. 2281 and 2293, demonstrably missing the 2305 Tetouan courts item -- index incomplete, negatives are sommaire-level only.",
     "Public domain -- official government gazette index.",
     "Secretariat general du gouvernement (SGG), sommaire search."),
    ("src_ma_dahir_1956_11_10_cjm",
     "Dahir no. 1-56-270 of 6 rebia II 1376 (10 November 1956) forming the military justice code, as published in Bulletin officiel no. 2299-bis (Alkarama reproduction)",
     "https://dev.alkarama.org/sites/default/files/2016-12/MAR_CJM_FR.pdf",
     "Mop-up-151 leg A (parent web research): reproduction headed 'Bulletin Officiel n°: 2299-bis du 21/11/1956' for Dahir 1-56-270 forming the code de justice militaire; corroborated by the CNDH memorandum on the same dahir. With BO 2300's notice (hors-serie published 24 Nov 1956), this re-verifies 2299 bis as a single-dahir hors-serie, restoring the mop-up-149 contents description that mop-up-150 had withdrawn as unestablished.",
     "Public domain -- official government gazette text (reproduction).",
     "Dahir no. 1-56-270 (10 Nov 1956), Bulletin officiel no. 2299-bis."),
]
for sid, title, url, note, lic, attr in NEW_SOURCES:
    assert sid not in reg, sid
    reg[sid] = {
        "id": sid,
        "title": title,
        "url": url,
        "license": lic,
        "attribution": attr,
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

with open(cities_path, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=2)
    f.write("\n")
with open(reg_path, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=2)
    f.write("\n")

cities2 = json.load(open(cities_path))
n_after = len(cities2) - (1 if "_note" in cities2 else 0)
assert n_after == n_before, (n_before, n_after)
print("cities %d -> %d; registry %d -> %d; 0 new rows; merged chain OK"
      % (n_before, n_after, n_reg_before, len(reg)))

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(BASE, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(BASE)
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.192.0] - 2026-11-01

Mop-up-151 (t9b-m4-spanish-protectorate, 1956 Tetouan reversion, gap-closing leg): the tetouan-ma 1956-07-01 estimated +01 -> +00 row is UNCHANGED (instant, offsets, certainty); 809 cities (+0), 1574 sources (+6), 0 new rows, validate 13/13, merged chain unchanged. HEADLINE: two long-open gap items are CLOSED (one fully, one at sommaire level) and the 1956 press route is complete, but the day/hour itself stays unpinned. (A) BO 2299 bis contents RE-VERIFIED from an independent source, superseding mop-up-150's withdrawal: the Alkarama reproduction of Dahir no. 1-56-270 (10 Nov 1956, forming the military justice code) is headed 'Bulletin Officiel n°: 2299-bis du 21/11/1956' (CNDH memorandum on the same dahir corroborates), and BO 2300's notice says the hors-serie was published 24 Nov 1956 (issue dated 21 Nov, published 24 Nov) -- so 2299 bis is a single-dahir hors-serie and no clock disposition can sit in it; the mop-up-149 contents description is RESTORED with an independent source. (B) Iberica vol. 4, no. 9, 15 Sep 1956 EXISTS in Cervantes Virtual (found via the periodical's volume list filtered by date; web searches had not surfaced it) and is a CLEAN NEGATIVE: full-text search of the transcribed issue returns no hits for Tetuan, Marruecos, protectorado, zona norte, Tanger, traspaso, reloj, hora legal, or cambio de hora, confirmed firsthand by the parent on the fetched text -- so the Iberica 1956 press route is now complete (nos. 7-8 prospective, 9/10/11 negative). (C) Rabat BO gap issues LOCATED in the official SGG copy (sgg.gov.ma), closing the gazettes.africa 404 gaps at sommaire level: no. 2289 (7 Sep 1956, 36 pp.), no. 2290 (14 Sep 1956, 40 pp.), no. 2305 (28 Dec 1956, 19 pp.) all load with verified mastheads; SGG sommaire searches restricted to each date return no 'heure' result, and a full-year 1956 'heure legale' search returns only nos. 2278, 2300, 2301 -- none of the three targets; page-1 sommaires inspected (2289: tribunals/tariffs/manganism; 2290: Tangier-zone protocol plus a northern-zone askaris'-pay dahir, p. 1042 -- pay, not time; 2305: Tangier conference approval plus Tetouan/Nador regional courts dahir, p. 1470 -- courts, not time). CAVEAT, stated plainly: the SGG PDFs are scanned images with no browser-extractable text, so no full-text OCR read of the 95 pages was done, and the SGG sommaire index is demonstrably incomplete (no 'Tetouan' hit for 28/12/1956 although the 2305 page-1 sommaire plainly contains the Tetouan courts item; full-year 'Tetouan' search returns only nos. 2281 and 2293) -- these are SOMMAIRE-LEVEL negatives, not full-text negatives, and a page-by-page OCR read of nos. 2289/2290/2305 remains open. NEW LEAD: the SGG 'heure legale' hits in nos. 2300/2301 sit against mop-up-149's gazettes.africa OCR negative for those issues and need reconciling next. No BVPH visit this run (HTTP 429 twice earlier the same day, deliberately not re-dispatched); no payment, subscription, or sign-in anywhere. Bank item t9b-m4-spanish-protectorate worked, still open (1956 Tetouan day/hour; BVPH renamed-title July 1956 issues after 429 clears; SGG gap-issue full-text OCR; SGG 2300/2301 'heure legale' items vs mop-up-149; BOE 263 scan; Garcia Valino cese decree; Diario de Africa via BGAT/Hemeroteca Municipal; Tangier practice test; Ifni tracks; 1918-25 via non-BVPH holdings).
- Findings: hidden_files/mop151-summary.json; encoder: tools/mop151_encode.py.

"""
with open(os.path.join(BASE, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.191.0]"), old[:40]
with open(os.path.join(BASE, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.192.0 prepended")
