#!/usr/bin/env python3
"""Mop-up-56 encoder: Honduras cluster
(m43-hn-1947-spring-instrument, m45-hn-2006-decree-text,
 m45-hn-1970-74-halfhour, m45-hn-return-to-minus6).

- Registers src_mop56_worldtimezone_hn_dst2006 (worldtimezone.com DST news
  page quoting Diario El Heraldo, Aug 2006 + tz-list corroboration).
- tegucigalpa-hn + comayagua-hn 2006 DST pair rows (x4): probable -> certain;
  decree number + midnight transition hours now corroborated by three
  independent contemporary sources (El Heraldo Aug 2006 quote of the
  viceminister; AP 2006-05-02 via tz-list; tz-list 2006-08-11 + Welen);
  decree TEXT itself still unread (caveat kept in notes).
- 1947-01-01 placeholder rows (x2, estimated): note enriched with the
  circular-2186 re-read (back-reference wording; issuing authority identified:
  Secretaria de Estado de Gobernacion, Justicia y Sanidad, Cecilio Colindres
  Zepeda); the spring instrument's number/date/hour remain unlocated after an
  exhaustive pass -- placeholder stands.
- 1947-11-25 rows (x2, probable): note enriched, midnight-hour consistency
  re-verified; instants unchanged.
- 1970-74 half-hour seasons: NOT encoded (primary refutation -- five La Gaceta
  issues bracketing the alleged instants contain no decrees; IANA tz / tz-list
  / press all silent; timeanddate's irregular weekdays suspect). No rows.
- return-to--6: honest negative; bracket (1947-11-25, 2006-05-06] stands.

Read-modify-write only. Verifies city-key count before/after.
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from compile_tzdata import regenerate_attributions  # noqa: E402

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CITIES = os.path.join(DB, "data", "cities.json")
REG = os.path.join(DB, "sources", "registry.json")

cities = json.load(open(CITIES, encoding="utf-8"))
reg = json.load(open(REG, encoding="utf-8"))
n_cities_before = len([k for k in cities if not k.startswith("_")])
n_reg_before = len(reg)

# --- new source ------------------------------------------------------------
reg["src_mop56_worldtimezone_hn_dst2006"] = {
    "id": "src_mop56_worldtimezone_hn_dst2006",
    "title": "worldtimezone.com 'DST News - Honduras Daylight Saving Time news' (quoting Diario El Heraldo, early Aug 2006; with tz-list 2006-05/2006-08 corroboration)",
    "url": "http://www.worldtimezone.com/dst_news/dst_news_honduras04.html",
    "license": "facts-only extraction; page license unknown",
    "attribution": "Diario El Heraldo (Honduras), Aug 2006, via worldtimezone.com DST news archive",
    "note": (
        "Quotes Honduras viceminister of Gobernacion Lorenzo Sauceda Calix on the 2006 DST "
        "end: clocks set back 'a partir de las doce de la noche de mañana domingo' / "
        "'a partir del 7 de agosto a las cero horas', measure running '6 May-7 Aug 2006' "
        "under 'decreto ejecutivo 18-2006' (Secretaria de Gobernacion y Justicia). "
        "Midnight start corroborated by the tz mailing list (Eggert 2006-05-05 quoting the "
        "2006-05-02 AP item: DST starting 'midnight Saturday'); midnight end corroborated "
        "by tz-list 2006-08-11 (Eggert: 'Honduras stopped observing DST on Monday at 00:00') "
        "and Jesper Norgaard Welen 2006-08-08 ('returned from DST to standard time this "
        "Monday at 00:00 hours, prolonging Sunday to 25 hours duration' via worldtimezone). "
        "The decree's full text (articles, La Gaceta publication date) remains unread; "
        "La Gaceta May-June 2006 issues exist on UNAH Tz'ibalNaah but need live-browser "
        "navigation. Secondary republication used as corroboration of contemporary press "
        "facts only; no prose copied."
    ),
}

# --- 2006 rows: probable -> certain ------------------------------------------
ROWS_2006 = {
    "2006-05-07T06:00:00Z": (
        "2006 spring-forward lifted to CERTAIN 2026-10-20 (mop-up-56): decree number "
        "CONFIRMED -- viceminister of Gobernacion Lorenzo Sauceda Calix: 'le damos "
        "cumplimiento al decreto ejecutivo 18-2006' (Diario El Heraldo, early Aug 2006, "
        "via src_mop56_worldtimezone_hn_dst2006); midnight transition corroborated by "
        "AP 2006-05-02 ('DST starting midnight Saturday' via tz-list 2006-05-05). "
        "National scope (same instant both cities). CAVEAT: the decree's full text is "
        "still unread; rows encode dates/offsets/decree attribution as certain, not "
        "the articles."
    ),
    "2006-08-07T05:00:00Z": (
        "2006 fall-back lifted to CERTAIN 2026-10-20 (mop-up-56): measure ran 6 May-7 Aug "
        "2006 per the El Heraldo quote; midnight end corroborated by tz-list 2006-08-11 "
        "(Eggert) and Jesper Norgaard Welen 2006-08-08 ('Monday at 00:00 hours, "
        "prolonging Sunday to 25 hours duration') (src_mop56_worldtimezone_hn_dst2006). "
        "CAVEAT: decree full text unread (see spring row)."
    ),
}

changed_2006 = 0
for city_key in ("tegucigalpa-hn", "comayagua-hn"):
    for row in cities[city_key]["overrides"]:
        if row["at_utc"] in ROWS_2006:
            assert row["certainty"] == "probable", (city_key, row)
            row["certainty"] = "certain"
            row["source"] = "src_mop56_worldtimezone_hn_dst2006"
            row["note"] = row["note"] + " " + ROWS_2006[row["at_utc"]]
            changed_2006 += 1
assert changed_2006 == 4, changed_2006

# --- 1947 rows: note enrichments ---------------------------------------------
PLACEHOLDER_SUFFIX = (
    " Mop-up-56 (2026-10-20): the circular's full text was re-read verbatim from "
    "El Bien Publico No.140 p.2 -- 'Habiendo desaparecido en parte las causas por las "
    "cuales esta Secretaria de Estado ordeno el adelanto de los relojes en una hora, "
    "en toda la Republica' -- proving the spring advance was ordered by the "
    "Secretaria de Estado (Gobernacion, Justicia y Sanidad, under Cecilio Colindres "
    "Zepeda). Its number/date/hour remain UNLOCATED after an exhaustive pass (all six "
    "1947 El Bien Publico issues OCR-searched in UNAH Tz'ibalNaah; La Gaceta 1947 only "
    "two issues there; web/archive.org/HathiTrust negative; NYPL physical holdings "
    "not reachable). Placeholder stands."
)
NOV25_SUFFIX = (
    " Mop-up-56 (2026-10-20): midnight-hour reading re-verified against the verbatim "
    "circular text ('hoy veinticuatro de noviembre, a las doce de la noche' -> local "
    "midnight = 1947-11-25T05:00Z); instant unchanged."
)

changed_1947 = 0
for city_key in ("tegucigalpa-hn", "comayagua-hn"):
    for row in cities[city_key]["overrides"]:
        if row["at_utc"] == "1947-01-01T06:00:00Z":
            assert row["certainty"] == "estimated", (city_key, row)
            assert PLACEHOLDER_SUFFIX not in row["note"]
            row["note"] = row["note"] + PLACEHOLDER_SUFFIX
            changed_1947 += 1
        elif row["at_utc"] == "1947-11-25T05:00:00Z":
            assert row["certainty"] == "probable", (city_key, row)
            assert NOV25_SUFFIX not in row["note"]
            row["note"] = row["note"] + NOV25_SUFFIX
            changed_1947 += 1
assert changed_1947 == 4, changed_1947

# --- verify + write -----------------------------------------------------------
n_cities_after = len([k for k in cities if not k.startswith("_")])
assert n_cities_after == n_cities_before, (n_cities_before, n_cities_after)
print(f"cities: {n_cities_before} -> {n_cities_after}; "
      f"sources: {n_reg_before} -> {len(reg)}")
print(f"2006 rows probable->certain: 4; 1947 note enrichments: 4; new rows: 0")

json.dump(reg, open(REG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(REG, "a", encoding="utf-8").write("\n")
json.dump(cities, open(CITIES, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(CITIES, "a", encoding="utf-8").write("\n")
regenerate_attributions(DB)
print("wrote registry + cities; ATTRIBUTIONS.md regenerated")
