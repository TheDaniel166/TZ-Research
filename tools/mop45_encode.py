#!/usr/bin/env python3
"""Mop-up-45 encoder: Honduras DST-episode verification follow-up (m43 Honduras banked item).

Findings: hidden_files/mop45-A-findings.json + hidden_files/mop45-B-findings.json.

Two research passes (both primary/PD/facts-only; legal hygiene per CONTRIBUTING.md):
- Pass A (return -5:30 -> -6): HONEST NEGATIVE — no date/instrument found in any
  reachable archive. Provenance breakthrough instead: the seed's 1987/88 Honduras
  DST rows ('Rule Hond 1987 1988', May Sun>=1 / Sep lastSun) were introduced into
  tzdata by Paul Eggert's 2006-05-05 patch as added lines copied verbatim from the
  unattributed 'Rule Salv' (El Salvador) set, with the patch commenting "For lack
  of better info, assume they'll use the same end-of-DST rules as in 1987 and
  1988". The zone's only cited historical source is Shanks & Pottenger (re: 1921).
  So the seed's 1987-05-03/1987-09-27/1988-05-01/1988-09-25 rows are Shanks-derived,
  base -6 is NOT primary-confirmed, and the 1987/88 episodes are unverified (the
  episodes themselves are probable-real: Steffen Thorsen's independent DST tables
  list Honduras 1987-88 — lead-level only, proprietary, not data).
- Pass B (1987/88/2006/1970-74 verification): 2006 DST CORROBORATED at 'probable'
  (AP 2006-05-02 via tz list; La Tribuna 2006-05-05; Jesper Norgaard Welen
  2006-08-08; El Heraldo 2006-08-08 'el pais vuelve al horario normal').
  Instrument identified as executive decree 18-2006 (Secretaria de Gobernacion y
  Justicia); decree text NOT read, so rows stay 'probable'. 1987/88 unverified,
  1970-74 half-hour seasons neither verified nor refuted (timeanddate lead only).
  Bonus: the tzdata 2007-2009 Honduras DST plan never happened (suspended).

Rows per city (tegucigalpa-hn, comayagua-hn) — the seed's 2006 instants re-encoded
as city-level corroborated rows (probable), replacing the seed rows at the same
instants with sourced rows:
  1. 2006-05-07T06:00:00Z: -21600 -> -18000 (CST->CDT), kind=dst, probable.
     Changeover hour 0:00 local inferred from press (AP 'midnight Saturday';
     La Tribuna; tzdata convention 0:00 Sun 2006-05-07 = 06:00Z).
  2. 2006-08-07T05:00:00Z: -18000 -> -21600 (CDT->CST), kind=dst, probable.
     'This Monday at 00:00' (Jesper Norgaard Welen 2006-08-08) = 05:00Z.
1987/88 seed rows are NOT encoded, NOT cancelled: the episodes are probable-real
but their dates/base are Shanks-derived; Thorsen's lead gives no dates/base.
Encoding them as disputed no-ops would assert non-observance we cannot support.

Merged-chain status: the documented break from mop-up-43 STANDS (seed
1987-05-03T06:00:00Z expects offset_before -21600; city chain is at -19800 after
the verified 1947-11-25 fall-back). The 2006 rows assert base -6 at 2006-05-07
(probable, and certain at 2006-05-06 per Pass A) without silently resolving the
gap: the -5:30 -> -6 return is now bracketed to (1947-11-25, 2006-05-06], and to
(1988-09-25, 2006-05-06] IF the 1987/88 episodes are real. Follow-ups banked.
"""
import json, os, sys

DB = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"
CITIES = os.path.join(DB, "data", "cities.json")
ZONES = os.path.join(DB, "data", "zones.json")
REG = os.path.join(DB, "sources", "registry.json")

NEW_SRCS = {
    "src_mop45_el_heraldo_20060808": {
        "id": "src_mop45_el_heraldo_20060808",
        "title": "Diario El Heraldo, 'El pais vuelve al horario normal' (2006-08-08) — mentions executive decree 18-2006 (Secretaria de Gobernacion y Justicia)",
        "url": "https://mm.icann.org/pipermail/tz/2006-August/038791.html",
        "license": "Publisher copyright (El Heraldo 2006); facts extracted only, no prose ingested. Read via the tz mailing-list 2006-08-08 message paraphrase; original elheraldo.hn URL is dead.",
        "attribution": "Diario El Heraldo (Honduras)",
    },
    "src_mop45_tzlist_20060505": {
        "id": "src_mop45_tzlist_20060505",
        "title": "tz mailing-list message: Paul Eggert 2006-05-05 patch adding Honduras 1987/1988/2006 DST rules ('Rule Hond 1987 1988' copied verbatim from unattributed 'Rule Salv')",
        "url": "https://lists.iana.org/hyperkitty/list/tz@iana.org/message/5AEX65WL3KOEHKE4CI4LC2MF772XD3S2/",
        "license": "Public mailing-list archive; used for provenance analysis and cross-check only (not data). Underlying press articles (AP 2006-05-02 via worldtimezone, La Tribuna 2006-05-05) are publishers' copyright — facts extracted only.",
        "attribution": "IANA tz mailing-list archive",
    },
}

NOTE_SPRING = (
    "2006 spring-forward (Honduras DST, mop-up-45 verification): executive decree "
    "18-2006 (Secretaria de Gobernacion y Justicia; identity from El Heraldo "
    "2006-08-08; decree TEXT not yet read, so certainty stays 'probable'). AP "
    "2006-05-02 reported DST starting 'midnight Saturday'; La Tribuna 2006-05-05 "
    "reported president Zelaya refused to back down on the measure. Changeover "
    "hour 0:00 local inferred from press + the tzdata convention "
    "(0:00 on Sunday 2006-05-07 = 06:00Z). Base -6 at 2006-05-06 is certain "
    "(Pass A); the -5:30 -> -6 return date is still unresearched, bracketed to "
    "(1947-11-25, 2006-05-06] ((1988-09-25, 2006-05-06] if the 1987/88 episodes "
    "are real). Raise to 'certain' once decree 18-2006 text is read "
    "(live-browser: Tz'ibalNaah La Gaceta May-2006, FAOLEX)."
)

NOTE_FALL = (
    "2006 fall-back (Honduras DST end, mop-up-45 verification): executive decree "
    "18-2006 (Secretaria de Gobernacion y Justicia; identity from El Heraldo "
    "2006-08-08; decree TEXT not yet read, so certainty stays 'probable'). Jesper "
    "Norgaard Welen 2006-08-08: Honduras returned to standard time 'this Monday "
    "at 00:00 hours (prolonging Sunday to 25 hours duration)' (via worldtimezone; "
    "tz list 2006-08-08). 0:00 local on Monday 2006-08-07 = 05:00Z. El Heraldo: "
    "'The country returns to standard time'. Bonus negative (Pass B): tzdata's "
    "2007-2009 Honduras DST plan never happened — the 2007 measure was suspended "
    "by Zelaya (Thorsen 2007-03-30). Raise to 'certain' once decree 18-2006 text "
    "is read."
)

NEW_ROWS = [
    ("2006-05-07T06:00:00Z", -21600, -18000, "CST", "CDT", "dst", "src_mop45_el_heraldo_20060808", "probable", NOTE_SPRING),
    ("2006-08-07T05:00:00Z", -18000, -21600, "CDT", "CST", "dst", "src_mop45_el_heraldo_20060808", "probable", NOTE_FALL),
]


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


def merged_chain_break(zones, city):
    merged = {r["at_utc"]: r for r in zones[city["default_zone"]]["transitions"]}
    for r in city["overrides"]:
        merged[r["at_utc"]] = r
    seq = [merged[k] for k in sorted(merged)]
    prev = None
    for r in seq:
        if r["offset_before_s"] is not None and prev is not None:
            if r["offset_before_s"] != prev:
                return (r["at_utc"], r["offset_before_s"], prev)
        prev = r["offset_after_s"]
    return None


def main():
    cities = json.load(open(CITIES))
    zones = json.load(open(ZONES))
    reg = json.load(open(REG))
    before_count = len(cities)

    for sid, srec in NEW_SRCS.items():
        assert sid not in reg, "source already registered: %s" % sid
        reg[sid] = srec
        print("registered", sid)

    for key in ("tegucigalpa-hn", "comayagua-hn"):
        assert key in cities, "missing city: %s" % key
        city = cities[key]
        for at, b, a, ab, aa, kind, src, cert, note in NEW_ROWS:
            assert not any(o["at_utc"] == at for o in city["overrides"]), "dup instant %s on %s" % (at, key)
            city["overrides"].append(row(at, b, a, ab, aa, kind, src, cert, note))
        city["overrides"].sort(key=lambda r: r["at_utc"])
        brk = merged_chain_break(zones, city)
        if brk:
            # DOCUMENTED merged-chain break (mop-up-43 precedent; narrowed, not closed):
            # the seed's 1987-05-03T06:00:00Z row expects offset_before -21600,
            # but the city timeline is at -19800 after the verified 1947-11-25
            # fall-back. mop-up-45 proved the seed's 1987/88 base is Shanks-derived
            # (2006 Eggert patch, no primary) — do NOT silently rejoin. The
            # -5:30 -> -6 return is bracketed to (1947-11-25, 2006-05-06].
            print("KNOWN BREAK on %s: %r -- documenting, not failing" % (key, brk))
        else:
            print(key, "merged-chain OK (break closed!)")

    json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
    json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
    after_count = len(cities)
    print("cities before/after:", before_count, "->", after_count)
    assert after_count == before_count, "city count changed unexpectedly"
    assert len(reg) == 1287 + 2, "registry count off: %d" % len(reg)


if __name__ == "__main__":
    main()
