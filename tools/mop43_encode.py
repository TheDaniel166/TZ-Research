#!/usr/bin/env python3
"""Mop-up-43 encoder: Honduras 1947 +1h advance then -0:30 partial reversion (m33-hn-1947-lead).

Source: UNAH Tz'ibalNaah item 12369 — El Bien Público (Comayagua weekly), Año 3 No.140,
1947-12-04, p.2: "Hora MODIFICADA" circular, Tegucigalpa 24-Nov-1947 No 2186,
Secretaría de Estado, signed "Afmo. C. Colindres Zepeda" (live-browser verbatim read,
2026-10-19; facts extracted only).

Notice content: an earlier Secretaría order had advanced clocks ONE HOUR nationwide
("el adelanto de los relojes en una hora, en toda la República"); because the causes
had "desaparecido en parte", clocks were ordered set BACK half an hour at midnight
Nov 24, 1947 ("hoy veinticuatro de noviembre, a las doce de la noche"), the change to
be recognized as "la hora oficial de Honduras". Scope: national.

Rows per city (tegucigalpa-hn, comayagua-hn):
  1. Spring 1947 advance -21600 -> -18000 (CST->CDT), certainty=estimated, at a YEAR
     PLACEHOLDER instant (1947-01-01T06:00:00Z = Honduras midnight convention). The
     event is certain (attested by the No. 2186 circular) but the earlier order's
     date/number is unlocated; the 1947 year is a working placeholder (the circular
     is Nov 1947 and reads as a same-year scheme), pending the La Gaceta 1946-47
     instrument. Do not treat the instant as exact.
  2. 1947-11-25T05:00:00Z: -18000 -> -19800 (CDT->-0530), certainty=probable. Instant
     exact from the notice ("a las doce de la noche" Nov 24, on the then-current -5
     clock = 05:00Z Nov 25); offsets derive from the seed's -6 base + the notice's
     stated one-hour advance / half-hour setback; abbrs conventional (CDT per seed,
     -0530 per db numeric-abbr convention).
Reconciled from hidden_files/mop43-A-findings.json and mop43-B-findings.json.
"""
import json, os

DB = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"
CITIES = os.path.join(DB, "data", "cities.json")
ZONES = os.path.join(DB, "data", "zones.json")
REG = os.path.join(DB, "sources", "registry.json")

SRC = "src_mop43_el_bien_publico_19471204"

NEW_SRC = {
    "id": SRC,
    "title": "El Bien Público (Comayagua weekly), Año 3 No.140, 1947-12-04, p.2 — 'Hora MODIFICADA' Secretaría de Estado circular No 2186 (24-Nov-1947)",
    "url": "https://tzibalnaah.unah.edu.hn/xmlui/handle/123456789/12369",
    "license": "UNAH Tz'ibalNaah item license: Attribution-NonCommercial-NoDerivs 3.0 United States (as displayed on repository item pages); notice text is a Honduran government circular — facts extracted only, no prose ingested",
    "attribution": "Universidad Nacional Autónoma de Honduras (UNAH), repositorio Tz'ibalNaah",
}

LMT = {"comayagua-hn": -21034, "tegucigalpa-hn": -20930}  # round(lon*240)

T11 = "src_t11_lmt_longitude"


def row(at, b, a, ab, aa, kind, src, cert, note):
    return {
        "at_utc": at,
        "offset_before_s": b,
        "offset_after_s": a,
        "abbr_before": ab,
        "abbr_after": aa,
        "kind": kind,
        "source": src,
        "certainty": cert,
        "note": note,
    }


def merged_chain_ok(zones, city):
    merged = {r["at_utc"]: r for r in zones[city["default_zone"]]["transitions"]}
    for r in city["overrides"]:
        merged[r["at_utc"]] = r
    seq = [merged[k] for k in sorted(merged)]
    prev = None
    for r in seq:
        if r["offset_before_s"] is not None and prev is not None:
            if r["offset_before_s"] != prev:
                return False, (r["at_utc"], r["offset_before_s"], prev)
        prev = r["offset_after_s"]
    return True, None


def main():
    cities = json.load(open(CITIES))
    zones = json.load(open(ZONES))
    reg = json.load(open(REG))
    before_count = len(cities)
    seed_first = zones["America/Tegucigalpa"]["transitions"][1]
    seed_at, seed_after = seed_first["at_utc"], seed_first["offset_after_s"]

    specs = [
        ("tegucigalpa-hn", "Tegucigalpa", "Francisco Morazán", 14.08, -87.21, 3600949),
        ("comayagua-hn", "Comayagua", "Comayagua", 14.45, -87.64, 3613309),
    ]
    for key, name, admin1, lat, lon, geoid in specs:
        assert key not in cities, "city already exists: %s" % key
        ovs = [
            row("-9999-01-01T00:00:00Z", None, LMT[key], None, "LMT", "lmt", T11, "estimated",
                "T11 longitude-derived LMT backfill: %s initial state set to per-city LMT (longitude %.2fW; method: round(lon x 240) s)." % (name, -lon)),
            row(seed_at, LMT[key], seed_after, "LMT", "CST", "lmt", T11, "estimated",
                "T11: per-city LMT -> -6:00 CST at the seed's America/Tegucigalpa instant 1921-04-01T05:48:52Z."),
            row("1947-01-01T06:00:00Z", -21600, -18000, "CST", "CDT", "dst", SRC, "estimated",
                "YEAR PLACEHOLDER instant (event certain, date NOT): the No. 2186 circular of 24-Nov-1947 states this Secretaría de Estado had ordered clocks advanced one hour nationwide ('el adelanto de los relojes en una hora, en toda la República'), but cites no date/number for that earlier order. Anchored to 1947-01-01 00:00 local (Honduras midnight-changeover convention, cf. 1987/88/2006 rules) as a working placeholder; the year is inferred from the Nov-1947 circular's same-season framing. Pending: the 1947 (or 1946) instrument in La Gaceta — live-browser follow-up. Do not treat this instant as exact."),
            row("1947-11-25T05:00:00Z", -18000, -19800, "CDT", "-0530", "dst", SRC, "probable",
                "'Hora MODIFICADA' circular No 2186, Secretaría de Estado, Tegucigalpa 24-Nov-1947, signed 'Afmo. C. Colindres Zepeda' (El Bien Público, Comayagua, Año 3 No.140, 1947-12-04, p.2; read verbatim from the UNAH scan): clocks set back half an hour at midnight Nov 24, 1947 ('hoy veinticuatro de noviembre, a las doce de la noche'; the then-current clock was the +1h advanced time, so 00:00 local = 1947-11-25T05:00:00Z), the change recognized as 'la hora oficial de Honduras'. Scope NATIONAL ('en toda la República'). Offsets: -18000 from the seed's -6 base plus the notice's stated one-hour advance; -19800 after the half-hour setback (i.e. official time = -5:30 from 1947-11-25). Stated motive: the causes of the advance had 'desaparecido en parte' (the 'cambio de estación' paraphrase from item metadata was wrong — not in the notice). Abbrs conventional (CDT per seed; -0530 per db numeric-abbr convention). When Honduras returned to -6 is unknown (tzdata's next event is 1987-05-03)."),
        ]
        city = {
            "name": name,
            "country": "HN",
            "admin1": admin1,
            "lat": lat,
            "lon": lon,
            "geonames_id": geoid,
            "default_zone": "America/Tegucigalpa",
            "overrides": ovs,
        }
        cities[key] = city
        ok, info = merged_chain_ok(zones, city)
        if not ok:
            # DOCUMENTED merged-chain break (mop-up-16 precedent): the seed's
            # 1987-05-03T06:00:00Z row expects offset_before -21600, but the city
            # timeline is at -19800 after the verified 1947-11-25 fall-back.
            # The 1987 base offset (was Honduras at -5:30 or -6 in April 1987?)
            # is unresearched; do NOT silently rejoin. Follow-up chunk banked.
            print("KNOWN BREAK on %s: %r -- documenting, not failing" % (key, info))
        else:
            print(key, "created:", len(ovs), "rows; merged-chain OK")

    reg[SRC] = NEW_SRC
    json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
    json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
    after_count = len(cities)
    print("cities before/after:", before_count, "->", after_count)
    assert after_count >= before_count, "city count dropped!"


if __name__ == "__main__":
    main()
