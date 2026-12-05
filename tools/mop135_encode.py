#!/usr/bin/env python3
"""Mop-up-135 encoder (t9b-m4-spanish-protectorate, encoding pass).

Creates tetouan-ma on Africa/Casablanca with the protectorate legal-time
timeline read from the Boletin Oficial de la Zona de Protectorado Espanol
en Marruecos (BVPH full texts, mop-up-134 supplement) plus the July-1956
reversion bracket from Spain's 1958 UN communication (A/C.4/375).

Design decisions (all documented in row notes):
- Base offsets pinned from the zone layer, not from the dahirs (no dahir
  states a numeric base): pre-1940 base +00 (Casablanca seed flat +00);
  from the 1940 Decreto Visirial onward base +01 (peninsular CET track),
  because the 1940 Art. 4 restoration was never exercised (mop-up-134
  BVPH-bulletin negative for Sep-Dec 1940) and every 1942-49 advance day
  matches the peninsular advance day exactly.
- 1926-29 pairs and the 1938/1939 pairs are encoded on DAHIR dates, not
  Madrid seed dates: 1938 has no Madrid-style double advance (single
  26 Mar advance; the 1938 double-DST question is unestablished, not
  encoded), and 1939 is a protectorate-only pair (no peninsular spring
  instant exists in 1939).
- 1942-49 restorations: NO protectorate autumn dahir was located, so the
  restoration instants are taken from the Europe/Madrid seed and marked
  PROBABLE with the inference stated. Encoding the advances without
  restorations would accumulate phantom hours; encoding them with
  peninsular-inferred restorations is the honest middle path, flagged.
- 1956 reversion: ESTIMATED at the start of July 1956 (transfer month
  per A/C.4/375); exact day/hour unlocated. The +01 -> +00 step follows
  from unification with independent Morocco's +00 time.
- Tangier (1940-45 occupation) and Ifni: NO scope-specific disposition
  was located, so no entries are created for them; they stay flagged.
- 1918-1925 protectorate dispositions: unlocated (predecessor title not
  found on BVPH); Tetouan inherits the seed (+00) for those years.
"""
import json
import subprocess
import sys

BASE = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"
BVPH = "src_es_bvph_bozp"
IANA = "src_iana_2026e"
UN = "src_un_a_c4_375_1958"
T11 = "src_t11_lmt_longitude"


def row(at, before, after, ab, aa, kind, source, cert, note):
    return {"at_utc": at, "offset_before_s": before, "offset_after_s": after,
            "abbr_before": ab, "abbr_after": aa, "kind": kind,
            "source": source, "certainty": cert, "note": note}


def pair(year, dahir, issue, adv_local, adv_utc, rest_local, rest_utc,
         rest_cert, rest_note_extra):
    return [
        row(adv_utc, 0, 3600, "+00", "+01", "dst", BVPH, "certain",
            "Protectorate DST advance: dahir %s (BOZP %s), clocks +60 min %s "
            "local (base +00, so %s). Diverges from the Africa/Casablanca "
            "seed, which has no DST row in %d."
            % (dahir, issue, adv_local, adv_utc, year)),
        row(rest_utc, 3600, 0, "+01", "+00", "standard", BVPH, rest_cert,
            "Protectorate DST restoration: same dahir, clocks back %s local. %s"
            % (rest_local, rest_note_extra)),
    ]


def main():
    cities_path = f"{BASE}/data/cities.json"
    cities = json.load(open(cities_path))
    registry = json.load(open(f"{BASE}/sources/registry.json"))
    zones = json.load(open(f"{BASE}/data/zones.json"))
    n_before = len(cities) - (1 if "_note" in cities else 0)
    assert "tetouan-ma" not in cities, "tetouan-ma already exists"
    assert BVPH in registry and IANA in registry

    if UN not in registry:
        registry[UN] = {
            "id": UN,
            "title": "Spain, communication to the UN Secretary-General on "
                      "non-self-governing territories (A/C.4/375, 13 June 1958)",
            "url": "https://digitallibrary.un.org/record/3858087/files/"
                   "A_C.4_375-ES.pdf",
            "license": "United Nations official document; facts extracted, "
                       "no prose copied",
            "attribution": "United Nations",
            "note": "Mop-up-135: the Spanish communication of 14 Apr 1958 states "
                    "the northern zone of the former Spanish Protectorate was "
                    "transferred to Moroccan administration 'during the month "
                    "of July 1956', and that the Declaration of Madrid of "
                    "7 Apr 1956 ended the protectorate legally. Used only for "
                    "the July-1956 bracket of the tetouan-ma reversion row; "
                    "the exact day/hour of the clock change remain unlocated.",
        }
        print("registry: +1 source", UN)
    n_reg_before = 1538

    ovs = []
    # T11-style backfill (Tetouan 35.567N, 5.367W -> LMT round(-5.367*240) = -1288s).
    ovs.append(row("-9999-01-01T00:00:00Z", None, -1288, None, "LMT", "lmt",
                   T11, "estimated",
                   "T11 longitude-derived LMT backfill: Tetouan initial state "
                   "set to per-city LMT -0:21:28 (longitude 5.367W; method: "
                   "round(lon x 240) s); replaces the seed's Africa/Casablanca "
                   "reference-meridian LMT -0:30:20. Estimated fallback -- no "
                   "record of Tetouan's pre-1913 local-time practice was "
                   "located."))
    ovs.append(row("1913-10-26T00:30:20Z", -1288, 0, "LMT", "+00", "lmt",
                   T11, "estimated",
                   "T11: Tetouan LMT -0:21:28 -> +00:00 at the seed's "
                   "Africa/Casablanca instant 1913-10-26T00:30:20Z (replaces "
                   "the seed's reference-meridian row; the seed instant is "
                   "kept for chain continuity)."))
    # 1926-1929 complete dahir pairs (advance/restoration hours both stated).
    ovs += pair(1926, "14 Apr 1926", "Ano XIV no. 9, 10 May 1926, pp. 3-4",
                "Sat 17 Apr at 23h", "1926-04-17T23:00:00Z",
                "Sat 2 Oct at 24h", "1926-10-02T23:00:00Z", "certain",
                "Restoration hour stated (24h DST = 23:00Z).")
    ovs += pair(1927, "26 Mar 1927", "Ano XV no. 7, 10 Apr 1927, pp. 17-18",
                "Sat 9 Apr at 23h", "1927-04-09T23:00:00Z",
                "1 Oct at 24h", "1927-10-01T23:00:00Z", "certain",
                "Restoration hour stated (24h DST = 23:00Z).")
    ovs += pair(1928, "20 Mar 1928", "Ano XVI no. 7, 10 Apr 1928, pp. 25-26",
                "14 Apr at 24h", "1928-04-15T00:00:00Z",
                "6 Oct at 24h", "1928-10-06T23:00:00Z", "certain",
                "Advance at 24h = end of 14 Apr, i.e. 00:00Z 15 Apr; "
                "restoration 24h DST = 23:00Z 6 Oct. Both hours stated.")
    ovs += pair(1929, "17 Apr 1929", "Ano XVII no. 8, 25 Apr 1929, pp. 15-16",
                "20 Apr at 24h", "1929-04-21T00:00:00Z",
                "6 Oct at 24h", "1929-10-06T23:00:00Z", "certain",
                "Advance at 24h = end of 20 Apr, i.e. 00:00Z 21 Apr; "
                "restoration 24h DST = 23:00Z 6 Oct. Both hours stated.")
    # 1938 protectorate-only pair (NOT Madrid's Apr 2 / Apr 30 double step).
    ovs += [
        row("1938-03-26T23:00:00Z", 0, 3600, "+00", "+01", "dst", BVPH,
            "certain",
            "Protectorate advance: dahir 23 Mar 1938 (BOZP Ano XXVI no. 9, "
            "31 Mar 1938, pp. 16-17), 26 Mar at 23h local (base +00). "
            "Protectorate-only schedule: this single advance is encoded, "
            "NOT Madrid's 2 Apr advance or 30 Apr double-DST step, which "
            "have no protectorate attestation (mop-up-134)."),
        row("1938-10-01T23:00:00Z", 3600, 0, "+01", "+00", "standard", BVPH,
            "probable",
            "Protectorate restoration: same dahir, 1 Oct, HOUR NOT STATED in "
            "the text read. Encoded at the 24h-pattern instant (23:00Z) by "
            "analogy with the 1926-29 restorations; if the hour surfaces, "
            "correct this row."),
    ]
    # 1939 protectorate-only pair + seed-row cancels inside the episode.
    ovs += [
        row("1939-04-15T23:00:00Z", 0, 3600, "+00", "+01", "dst", BVPH,
            "certain",
            "Protectorate advance: dahir 5 Apr 1939 (BOZP Ano XXVII no. 10, "
            "10 Apr 1939, p. 5), 15 Apr at 23h local (base +00). "
            "Protectorate-only pair: no peninsular spring instant exists "
            "in 1939."),
        row("1939-09-12T00:00:00Z", 3600, 3600, "+01", "+01", "dst", BVPH,
            "probable",
            "No-op cancelling the seed's 1939-09-12 +00 -> +01 row: Tetouan "
            "was already on +01 since 15 Apr, so the French-zone wartime "
            "advance did not occur there."),
        row("1939-10-07T23:00:00Z", 3600, 0, "+01", "+00", "standard", BVPH,
            "probable",
            "Protectorate restoration: same dahir, 7 Oct, HOUR NOT STATED in "
            "the text read. Encoded at the 24h-pattern instant (23:00Z) by "
            "analogy with the 1926-29 restorations; if the hour surfaces, "
            "correct this row."),
        row("1939-11-18T23:00:00Z", 0, 0, "+00", "+00", "standard", BVPH,
            "probable",
            "No-op cancelling the seed's 1939-11-18 +01 -> +00 row: Tetouan "
            "was already back on +00 since 7 Oct."),
        row("1940-02-25T00:00:00Z", 0, 0, "+00", "+00", "dst", BVPH,
            "probable",
            "No-op cancelling the seed's 1940-02-25 +00 -> +01 row: the "
            "French-zone advance did not apply to the Spanish protectorate, "
            "which was still on +00 until the 16 Mar Decreto Visirial."),
        row("1940-03-16T23:00:00Z", 0, 3600, "+00", "+01", "decree", BVPH,
            "certain",
            "Protectorate advance: Decreto Visirial 13 Mar 1940 (BOZP "
            "Ano XXVIII no. 8, 20 Mar 1940, p. 2), Sat 16 Mar at 23h local "
            "(base +00, so 23:00Z), mirroring the peninsular Orden of "
            "7 Mar 1940. Art. 4 reserved a restoration date that was never "
            "set: no restoration dahir was found in Sep-Dec 1940 BVPH "
            "searches (mop-up-134), so this is treated as the permanent "
            "shift to +01 on the peninsular CET track."),
    ]
    # 1942-1949: advances certain from dahirs; restorations probable,
    # peninsular-seed-inferred (no protectorate autumn dahir located).
    advs = [
        (1942, "1 May 1942", "Ano XXX no. 13, 10 May 1942, p. 5",
         "1942-05-02T22:00:00Z", "1942-08-31T23:00:00Z",
         "Preamble expressly aligns the zone with the Nacion Protectora / "
         "lo establecido en la Peninsula."),
        (1943, "27 Mar 1943", "Ano XXXI no. 10, 10 Apr 1943, p. 21",
         "1943-04-17T22:00:00Z", "1943-10-02T23:00:00Z", ""),
        (1944, "28 Mar 1944", "Ano XXXII no. 11, 20 Apr 1944, p. 63",
         "1944-04-15T22:00:00Z", "1944-09-30T23:00:00Z", ""),
        (1945, "31 Mar 1945", "Ano XXXIII no. 10, 10 Apr 1945, p. 5",
         "1945-04-14T22:00:00Z", "1945-09-29T23:00:00Z", ""),
        (1946, "3 Apr 1946", "Ano XXXIV no. 14, 5 Apr 1946, p. 5",
         "1946-04-13T22:00:00Z", "1946-09-28T23:00:00Z", ""),
        (1949, "27 Apr 1949", "Ano XXXVII no. 17, 29 Apr 1949, pp. 12-13",
         "1949-04-30T22:00:00Z", "1949-10-01T23:00:00Z", ""),
    ]
    for year, dahir, issue, adv_utc, rest_utc, extra in advs:
        adv_day = adv_utc[8:10]
        ovs.append(row(adv_utc, 3600, 7200, "+01", "+02", "dst", BVPH,
                       "certain",
                       "Protectorate DST advance: dahir %s (BOZP %s), clocks "
                       "+60 min at 23h local (base +01 CET, so 22:00Z). %s "
                       "Advance day matches the peninsular advance day "
                       "exactly."
                       % (dahir, issue, extra)))
        ovs.append(row(rest_utc, 7200, 3600, "+02", "+01", "standard", IANA,
                       "probable",
                       "Restoration INFERRED, not dahir-read: no protectorate "
                       "autumn dahir for %d was located in the BVPH texts "
                       "read. Instant taken from the Europe/Madrid seed "
                       "(peninsular restoration), inferred because the "
                       "advance dahirs align the protectorate schedule with "
                       "the Peninsula and every advance day matches the "
                       "peninsular advance day. If a protectorate autumn "
                       "dahir with a different date surfaces, correct this "
                       "row." % year))
    # Seed-row cancels while Tetouan stays on the +01 CET track, then the
    # July-1956 reversion to Moroccan +00.
    ovs += [
        row("1945-11-17T23:00:00Z", 3600, 3600, "+01", "+01", "standard",
            BVPH, "probable",
            "No-op cancelling the seed's 1945-11-17 +01 -> +00 row: Tetouan "
            "stayed on +01 (peninsular CET track) after the Sep 1945 "
            "restoration to +01."),
        row("1950-06-11T00:00:00Z", 3600, 3600, "+01", "+01", "dst", BVPH,
            "probable",
            "No-op cancelling the seed's 1950-06-11 +00 -> +01 row: Tetouan "
            "was already on +01."),
        row("1950-10-28T23:00:00Z", 3600, 3600, "+01", "+01", "standard",
            BVPH, "probable",
            "No-op cancelling the seed's 1950-10-28 +01 -> +00 row: Tetouan "
            "stayed on +01 until the 1956 transfer."),
        row("1956-07-01T00:00:00Z", 3600, 0, "+01", "+00", "admin", UN,
            "estimated",
            "Reversion to Moroccan +00 on unification: the Declaration of "
            "Madrid (7 Apr 1956) ended the protectorate legally, and the "
            "northern zone was transferred to Moroccan administration "
            "during July 1956 (A/C.4/375). No day/hour instrument for the "
            "clock change was located, so this is encoded as ESTIMATED at "
            "the start of July 1956; the +01 -> +00 step follows from "
            "unification with independent Morocco's +00 time "
            "(Africa/Casablanca seed flat +00 1950-1967). Pin the exact "
            "day/hour from a July 1956 Moroccan Bulletin officiel or "
            "northern-zone order if one surfaces."),
    ]

    # Strictly increasing: sort chronologically (the 1945-11-17 seed-row
    # cancel is built after the 1942-49 pairs for readability).
    ovs.sort(key=lambda r: r["at_utc"])
    ats = [r["at_utc"] for r in ovs]
    assert ats == sorted(ats) and len(set(ats)) == len(ats), "override order"
    # Every override source registered.
    for r in ovs:
        assert r["source"] in registry, r["source"]
    # Merged-chain continuity vs the Africa/Casablanca seed.
    merged = {t["at_utc"]: t
              for t in zones["Africa/Casablanca"]["transitions"]}
    for r in ovs:
        merged[r["at_utc"]] = r
    seq = [merged[k] for k in sorted(merged)]
    prev = None
    for t in seq:
        if prev is not None and t["offset_before_s"] != prev:
            raise AssertionError("merged chain break at %s: before %r, "
                                 "prev after %r" % (t["at_utc"],
                                                    t["offset_before_s"],
                                                    prev))
        prev = t["offset_after_s"]
    print("merged chain OK over %d merged rows" % len(seq))

    cities["tetouan-ma"] = {
        "name": "Tetouan",
        "country": "Morocco",
        "admin1": "Tanger-Tetouan-Al Hoceima",
        "lat": 35.567,
        "lon": -5.367,
        "geonames_id": None,
        "default_zone": "Africa/Casablanca",
        "overrides": ovs,
    }
    with open(cities_path, "w", encoding="utf-8") as f:
        json.dump(cities, f, indent=2, ensure_ascii=False)
        f.write("\n")
    with open(f"{BASE}/sources/registry.json", "w",
              encoding="utf-8") as f:
        json.dump(registry, f, indent=2, ensure_ascii=False)
        f.write("\n")

    # Regenerate ATTRIBUTIONS.md from the registry (same generator the
    # project uses; never hand-edited).
    sys.path.insert(0, f"{BASE}/tools")
    from compile_tzdata import regenerate_attributions
    regenerate_attributions(BASE)

    cities2 = json.load(open(cities_path))
    n_after = len(cities2) - (1 if "_note" in cities2 else 0)
    reg2 = json.load(open(f"{BASE}/sources/registry.json"))
    assert n_after == n_before + 1, (n_before, n_after)
    assert len(reg2) == n_reg_before + 1, len(reg2)
    assert len(cities2["tetouan-ma"]["overrides"]) == len(ovs)
    print("cities: %d -> %d (+1 tetouan-ma)" % (n_before, n_after))
    print("sources: %d -> %d (+1 %s)" % (n_reg_before, len(reg2), UN))
    print("tetouan-ma rows: %d" % len(ovs))
    print("mop-up-135: encode OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
