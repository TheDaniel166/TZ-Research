"""Mop-up-179 (t9b-m4-spanish-protectorate: Tangier GPA follow-through,
Tetouan 1956, Ifni scoping).

No new city entries, no new override rows. Changes are note enrichments
plus 5 new registry sources:

- tangier-ma 1950-11-04 row note: Cwmbach co-existence RESOLVED (the
  In Memoriam item for Commander Evan Thomas, funeral at St John's
  Church, Cwmbach, sits immediately above the "Time." put-back item in
  the same TANGIER NOTES column on 1950.10.20 p. 4) + full mop-up-179
  GPA leg summary (1949 negative, spring-1950 no announcement,
  post-Nov-1950 no further notice, unread pages listed).
- tetouan-ma 1956-07-01 estimated row note: Pass A five-angle negative
  appended (no exact instant; keep row unchanged).
- Registry: +5 sources (Yabiladi Morocco DST history; BNE Hemeroteca
  scope; BNE Africa collection; BOE 1958 AOE decree, read firsthand;
  IHYCM Ifni 1969). The 1947 Orden (art. 13 scope rule) is NOT
  registered: its BOE-A id was not located (placeholder URL flagged by
  Pass B); it stays a lead in hidden_files/mop179-B-findings.json.

City count must stay 810; registry count must go 1595 -> 1600.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_path = os.path.join(DB, "data", "cities.json")
reg_path = os.path.join(DB, "sources", "registry.json")
zones_path = os.path.join(DB, "data", "zones.json")

cities = json.load(open(cities_path))
n_before = len(cities) - (1 if "_note" in cities else 0)
assert n_before == 810, f"unexpected city count: {n_before}"
assert "ifni-ma" not in cities, "ifni-ma must not exist (Pass B honest negative)"

reg = json.load(open(reg_path))
assert len(reg) == 1595, f"unexpected source count: {len(reg)}"

# --- 1. tangier-ma: update the 1950-11-04 fallback row note ---------------
tangier = cities["tangier-ma"]
assert len(tangier["overrides"]) == 2
fb = tangier["overrides"][1]
assert fb["at_utc"] == "1950-11-04T23:00:00Z"
old_tail = (
    " A Cwmbach church item elsewhere on the 20 October page is not"
    " excluded. Tangier's 1949 regime, spring 1950 advance date, and"
    " post-November-1950 track are unverified; outside these two rows"
    " the entry follows the Africa/Casablanca seed by inheritance, not"
    " by verification."
)
assert old_tail in fb["note"], "tangier fallback note tail changed unexpectedly"
new_tail = (
    " Mop-up-179 (live GPA browser leg, 2026-11-05, 02:14-02:37 AM EST):"
    " the Cwmbach co-existence question is RESOLVED -- the same TANGIER"
    " NOTES column on 1950.10.20 p. 4 carries, immediately above the"
    " 'Time.' put-back item, an In Memoriam for Commander Evan Thomas"
    " (funeral at St John's Church, Cwmbach, 16 September); mop-up-162's"
    " snippet reading had conflated the two adjacent items. The same leg"
    " searched the whole GPA run (clock/clocks/daylight/Greenwich/'put"
    " back'/'put forward'/retard/'summer time'/advance/time) and read the"
    " candidate pages: no clock/time change notice in the 1949 issues"
    " (the run starts 27 May 1949, so spring 1949 before that date is"
    " untestable); no announcement of the seed's 1950-06-11 advance"
    " (TANGIER NOTES pages 1950.05.26/06.09/06.16 p. 4 read, no clock"
    " wording); no further civil clock notice in Nov-Dec 1950 (the 10"
    " Nov issue does not repeat the 5 Nov put-back; no 'clock' hits in"
    " the 3/24 Nov or 1/15/22/29 Dec issues). These are negatives from"
    " the newspaper, not verifications of the seed instants: the seed's"
    " 1950-06-11 advance stays unverified for Tangier. Unread (viewer"
    " blocked by reCAPTCHA at the end of the leg): 1950.09.15 p. 2 and"
    " 1950.09.22 p. 2 (the only pages containing both 'advance' and"
    " 'clock'), 1950.10.13 p. 4, 1950.12.08 p. 6, 1949.12.09 p. 6,"
    " 1949.12.16 pp. 4/9, 1950.07.14 p. 3. Outside these two rows the"
    " entry follows the Africa/Casablanca seed by inheritance, not by"
    " verification."
)
fb["note"] = fb["note"].replace(old_tail, new_tail)

# --- 2. tetouan-ma: append Pass A note to the 1956-07-01 row ------------
tetouan = cities["tetouan-ma"]
row56 = [r for r in tetouan["overrides"] if r["at_utc"] == "1956-07-01T00:00:00Z"]
assert len(row56) == 1, "1956 row missing"
row56 = row56[0]
assert "Mop-up-179" not in row56["note"], "already updated"
row56["note"] += (
    " Mop-up-179 (5 Nov 2026, research pass A): no exact instant found"
    " after checking all five angles. Morocco had NO 1956 summer-time"
    " dahir (IANA Morocco rules 1950 then 1967; Rabat BO 1956 full-year"
    " 'heure d'ete'/'heure legale' 0 in gazettes.africa OCR and SGG"
    " sommaire search), so this is not Morocco's 1956 fall-back."
    " Peninsular Spain had NO DST 1950-1973 (Europe/Madrid seed:"
    " 1949-10-01 -> 1974-04-13), so no spring-1956 advance and no"
    " peninsular fall-back. The transfer was staged July-August 1956"
    " (talks opened 4 July; commissions still prospective 15 July; last"
    " troops left in August; Garcia Valino cese decree 4 Aug 1956, BOE 6"
    " Aug) with no time clause in any transfer instrument, so no single"
    " clock-change day can be derived from it. The northern gazette"
    " July-Dec 1956 (BVPH OCR) and Rabat BO 1956 (full-year OCR +"
    " full-body reads of nos. 2289/2290/2300/2301/2305) contain no clock"
    " disposition. The most likely truth is that no published"
    " clock-change instrument ever existed and the reversion was an"
    " unrecorded administrative consequence of the transfer. Diario de"
    " Africa (Tetouan daily, 1945-1962) remains the only on-the-spot"
    " source; no searchable July-Sep 1956 copy located, BNE Hemeroteca"
    " title search blocked 3x by verification wall, and the BNE scope"
    " statement (press to 'almost mid-20th century') makes digitization"
    " unlikely. Residual gaps: northern gazette Jan-Jun 1956 nos. 1-26"
    " never clock-term searched (spring-1956 protectorate-only advance"
    " not formally excluded, cf. 1939 precedent); SGG spring-1956"
    " body-level visual read never done (scanned images, no text layer);"
    " 1957 gazette issues unchecked for a late change."
)

# --- 3. Registry: 5 new sources -----------------------------------------
NEW_SOURCES = {
    "src_ma_yabiladi_dst_history_2026": {
        "id": "src_ma_yabiladi_dst_history_2026",
        "title": "Yabiladi (via Maghress): 'El GMT+1 de Marruecos, un siglo de cambios de horario y un debate lejos de cerrarse', 30 Mar 2026",
        "url": "https://www.maghress.com/fr/yabiladi/191331",
        "license": "Copyrighted press; research lead / facts only, no prose copied",
        "attribution": "Yabiladi / Maghress",
        "note": "Mop-up-179 pass A: secondary corroboration that Morocco's DST episodes were 1950 then 1967, with no 1956 summer-time episode; also confirms the 26 Oct 1913 dahir (GMT as legal time) and the 1945-46 return to GMT. Lead only, not a data source.",
    },
    "src_es_bne_hemeroteca_scope": {
        "id": "src_es_bne_hemeroteca_scope",
        "title": "Biblioteca Nacional de Espana: Hemeroteca Digital service description",
        "url": "https://www.bne.es/es/catalogos/hemeroteca-digital",
        "license": "Spanish public-sector web page; facts only",
        "attribution": "Biblioteca Nacional de Espana",
        "note": "Mop-up-179 pass A: digitized press covers 'desde sus inicios hasta casi mediados del siglo XX' (from its beginnings to almost mid-20th century), bearing on whether Diario de Africa (1945-1962) is likely digitized; its presence in the Hemeroteca title list remains unverified (title search blocked 3x by verification wall).",
    },
    "src_es_bne_africa_collection": {
        "id": "src_es_bne_africa_collection",
        "title": "Biblioteca Nacional de Espana: Coleccion Africa (Tomas Garcia Figueras donation)",
        "url": "https://www.bne.es/es/colecciones/africa",
        "license": "Spanish public-sector web page; facts only",
        "attribution": "Biblioteca Nacional de Espana",
        "note": "Mop-up-179 pass A/B: print-holdings lead -- 2000+ periodical titles on the Spanish protectorate in Morocco, Sala de Prensa y Revistas; route for Diario de Africa July-Sep 1956 print issues.",
    },
    "src_es_boe_decreto_1958_01_10_aoe": {
        "id": "src_es_boe_decreto_1958_01_10_aoe",
        "title": "Decreto de 10 de enero de 1958 por el que se reorganiza el Gobierno General del Africa Occidental Espanola (BOE num. 12, 14 Jan 1958, p. 87)",
        "url": "https://www.boe.es/buscar/doc.php?id=BOE-A-1958-733",
        "license": "Spanish official bulletin -- edict of government, public domain",
        "attribution": "Boletin Oficial del Estado",
        "note": "Mop-up-179 pass B: read firsthand (doc page + PDF). Ifni and Sahara Espanol become two provinces; Governor-General resident in Sidi Ifni; military command under the Captain-General of the Canaries. No time provision in the decree.",
    },
    "src_es_ihycm_ifni_1969": {
        "id": "src_es_ihycm_ifni_1969",
        "title": "Instituto de Historia y Cultura Militar (Spanish Army), Jornadas 'En el 50 Aniversario de la retrocesion de Ifni' (8-9 May 2019)",
        "url": "https://ejercito.defensa.gob.es/en/unidades/Madrid/ihycm/Noticias/2019/20190508-jornadas-ifni-ihycm.html?__locale=en",
        "license": "Spanish government page; facts extracted",
        "attribution": "Instituto de Historia y Cultura Militar, Spanish Army",
        "note": "Mop-up-179 pass B: 30 Jun 1969 powers signed over at Sidi Ifni town hall; Spanish flag lowered for the last time at 12:55. Local-clock reading; offset unknown, so it does not pin Ifni's offset.",
    },
}
for sid, src in NEW_SOURCES.items():
    assert sid not in reg, f"source already registered: {sid}"
    reg[sid] = src

# --- 4. Enrich the GPA clock-pages registry note -------------------------
GPA = "src_gpa_tangier_gazette_1949_1950_clock_pages"
assert GPA in reg, "missing GPA registry entry"
assert "Mop-up-179" not in reg[GPA].get("note", ""), "already updated"
reg[GPA]["note"] = reg[GPA].get("note", "") + (
    " Mop-up-179 (live browser 2026-11-05, 02:14-02:37 AM EST):"
    " follow-through leg searched the whole run (clock 24 hits, clocks 9,"
    " daylight 5, Greenwich 3, 'put back' 3, 'put forward' 4, retard 4,"
    " 'summer time' 0, advance 43, time 314) with date-filtered searches"
    " and read the candidate pages. 1949: no clock/time change notice"
    " (run starts 27 May 1949, spring 1949 untestable). Spring 1950: no"
    " announcement of the seed's 1950-06-11 advance (TANGIER NOTES pp."
    " 1950.05.26/06.09/06.16 p. 4 read). Post-Nov-1950: no further civil"
    " clock notice (10 Nov issue does not repeat the 5 Nov put-back; no"
    " 'clock' hits 3/24 Nov or 1/15/22/29 Dec). Cwmbach co-existence"
    " CONFIRMED: 1950.10.20 p. 4 TANGIER NOTES column carries the In"
    " Memoriam (Cdr Evan Thomas, funeral St John's Church, Cwmbach, 16"
    " Sep) immediately above the 'Time.' put-back item. Unread (viewer"
    " blocked by reCAPTCHA at the end of the leg): 1950.09.15 p. 2 and"
    " 1950.09.22 p. 2 (only pages with both 'advance' and 'clock'),"
    " 1950.10.13 p. 4, 1950.12.08 p. 6, 1949.12.09 p. 6, 1949.12.16"
    " pp. 4/9, 1950.07.14 p. 3; 'time' (314 hits) not read page by page."
)

# --- Merged-chain check for both touched cities --------------------------
zones = json.load(open(zones_path))
for city_key in ("tangier-ma", "tetouan-ma"):
    city = cities[city_key]
    seed = zones[city["default_zone"]]["transitions"]
    overridden = {r["at_utc"] for r in city["overrides"]}
    kept = [t for t in seed if t["at_utc"] not in overridden]
    merged = sorted(kept + city["overrides"], key=lambda t: t["at_utc"])
    for prev, cur in zip(merged, merged[1:]):
        if cur["offset_before_s"] is None:
            continue
        assert prev["offset_after_s"] == cur["offset_before_s"], (
            f"chain break {city_key} {prev['at_utc']} -> {cur['at_utc']}: "
            f"{prev['offset_after_s']} != {cur['offset_before_s']}"
        )
    ov = city["overrides"]
    assert [r["at_utc"] for r in ov] == sorted(r["at_utc"] for r in ov), (
        f"{city_key} overrides not increasing"
    )

with open(cities_path, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=2)
    f.write("\n")
with open(reg_path, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=2)
    f.write("\n")

cities2 = json.load(open(cities_path))
n_after = len(cities2) - (1 if "_note" in cities2 else 0)
assert n_after == 810, f"city count after: {n_after}"
reg2 = json.load(open(reg_path))
assert len(reg2) == 1600, f"registry count after: {len(reg2)}"
assert len(cities2["tangier-ma"]["overrides"]) == 2
assert len(cities2["tetouan-ma"]["overrides"]) == 34

sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata

compile_tzdata.regenerate_attributions(DB)
print("mop-up-179: 0 new rows; 2 note enrichments (tangier-ma fallback row,"
      " tetouan-ma 1956 row); 810 cities; 1595 -> 1600 sources; merged"
      " chains OK; ATTRIBUTIONS.md regenerated")
