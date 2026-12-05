#!/usr/bin/env python3
"""Mop-up-138 supplement encoder (t9b-m4-spanish-protectorate).

Applies the late BVPH live-browser leg delivery for mop-up-138
(browser-task:43040ef8, harness-measured 04:14-06:50 UTC 2026-10-31;
no 429, but the BVPH page viewer failed on every attempt, so all
findings rest on BVPH OCR search-result snippets, not full-page reads).

Changes to tetouan-ma (Africa/Casablanca), all paraphrased, no dahir
prose copied:
- 1943: the peninsular-inferred restoration at 1943-10-02T23:00Z is
  REPLACED by 1943-10-01T23:00Z. The dahir of 18 Sep 1943 (BOZP Ano XXXI
  no. 27, 30 Sep 1943, digital p. 7) puts the legal hour back 60 minutes
  on 2 Oct at 1h local; at the +02 summer offset that is 23:00Z on
  1 Oct -- a genuine one-day divergence from the Europe/Madrid seed,
  which restores on 1943-10-02T23:00Z. The Africa/Casablanca seed has no
  row at either instant, so no seed-row no-op is needed: the old
  city-level row is simply moved. The 1h reading is the pre-change
  summer-time reading, as in the explicit 1944-49 clauses.
- 1944/1945/1946/1949: dahir instants EQUAL the peninsular-inferred
  instants (1h summer-time local = 23:00Z the previous day), so those
  rows stay at the same instant with source changed from src_iana_2026e
  to src_es_bvph_bozp and notes rewritten with the dahir citations.
  Certainty stays probable (not certain) because the evidence is
  OCR snippets, not full-page reads.
- 1942: NO row change. The leg's Sep-Nov 1942 search found no autumn
  restoration dahir, but the negative is qualified (one search variant
  errored without returning results), and deleting the row would break
  the chain into the 1943 advance. The row note is updated to record
  the qualified negative.
- 1938/1939: NO row change. The leg re-confirmed the 1 Oct 1938 and
  7 Oct 1939 restoration dates with no hour stated, matching the
  existing rows and notes.
- 1947/1948: NO rows exist and the leg found no seasonal pair; nothing
  to change. Recorded in the findings file only.
"""
import json
import sys

BASE = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"
BVPH = "src_es_bvph_bozp"
IANA = "src_iana_2026e"

SNIPPET_CAVEAT = ("Evidence grade: BVPH OCR search-result snippet "
                  "(the site's page viewer failed, so the full page was "
                  "not read); certainty kept probable pending a "
                  "full-page read.")


def row(at, before, after, ab, aa, kind, source, cert, note):
    return {"at_utc": at, "offset_before_s": before, "offset_after_s": after,
            "abbr_before": ab, "abbr_after": aa, "kind": kind,
            "source": source, "certainty": cert, "note": note}


def main():
    cities_path = f"{BASE}/data/cities.json"
    cities = json.load(open(cities_path))
    registry = json.load(open(f"{BASE}/sources/registry.json"))
    zones = json.load(open(f"{BASE}/data/zones.json"))
    n_before = len(cities)
    assert BVPH in registry and IANA in registry
    tet = cities["tetouan-ma"]
    ovs = tet["overrides"]
    assert len(ovs) == 34, len(ovs)
    by_at = {r["at_utc"]: r for r in ovs}
    for at in ("1942-08-31T23:00:00Z", "1943-10-02T23:00:00Z",
               "1944-09-30T23:00:00Z", "1945-09-29T23:00:00Z",
               "1946-09-28T23:00:00Z", "1949-10-01T23:00:00Z"):
        assert at in by_at, at
        assert by_at[at]["source"] == IANA, (at, by_at[at]["source"])
        assert by_at[at]["offset_before_s"] == 7200
        assert by_at[at]["offset_after_s"] == 3600

    # 1942: note-only update recording the qualified negative.
    by_at["1942-08-31T23:00:00Z"]["note"] = (
        "Restoration INFERRED, not dahir-read: no protectorate autumn "
        "dahir for 1942 was located in the BVPH texts read. Instant taken "
        "from the Europe/Madrid seed (peninsular restoration), inferred "
        "because the advance dahirs align the protectorate schedule with "
        "the Peninsula and every advance day matches the peninsular "
        "advance day. Mop-up-138 BVPH search (Sep-Nov 1942, title-filtered) "
        "likewise found no autumn restoration dahir, but the negative is "
        "QUALIFIED: one search variant errored without returning results, "
        "so it cannot rule out a dahir under that wording. Row retained "
        "unchanged: the peninsular inference stands, and deleting it would "
        "break the chain into the 1943 advance (which assumes a +01 base). "
        "A full-page read of the Sep-Nov 1942 issues, or a re-check of the "
        "errored variant once the site error clears, could still overturn "
        "this row.")

    # 1943: replace the inferred row with the dahir row, 24h earlier.
    ovs.remove(by_at["1943-10-02T23:00:00Z"])
    ovs.append(row(
        "1943-10-01T23:00:00Z", 7200, 3600, "+02", "+01", "standard",
        BVPH, "probable",
        "Protectorate restoration, dahir-cited (mop-up-138): dahir 18 Sep "
        "1943 (BOZP Ano XXXI no. 27, 30 Sep 1943, digital p. 7) puts the "
        "legal hour back 60 minutes on 2 Oct at 1h local; at the +02 "
        "summer offset that is 1943-10-01T23:00:00Z. GENUINE DIVERGENCE "
        "from the peninsula: the Europe/Madrid seed restores a day later "
        "(1943-10-02T23:00:00Z), so the previous peninsular-inferred row "
        "at that instant is replaced by this row (the Africa/Casablanca "
        "seed has no row at either instant, so no seed-row no-op is "
        "needed). The 1h reading is the pre-change summer-time reading, "
        "as in the explicit 1944-49 clauses. " + SNIPPET_CAVEAT))

    # 1944/1945/1946/1949: dahir instant == inferred instant; re-source
    # in place with dahir citations.
    dahir_notes = {
        "1944-09-30T23:00:00Z": (
            "Protectorate restoration, dahir-cited (mop-up-138): dahir 15 "
            "Sep 1944 (BOZP Ano XXXII no. 27, 30 Sep 1944, digital p. 5) "
            "provides that when clocks mark 1h on 1 Oct they are put back "
            "to midnight beginning 1 Oct; at the +02 summer offset that "
            "is 1944-09-30T23:00:00Z, matching the peninsular seed instant. "
            + SNIPPET_CAVEAT),
        "1945-09-29T23:00:00Z": (
            "Protectorate restoration, dahir-cited (mop-up-138): dahir 11 "
            "Aug 1945, promulgated at Tetouan by the Alto Comisario "
            "Varela (BOZP Ano XXXIII no. 30, 21 Sep 1945, digital p. 17) "
            "makes 29 Sep a 25-hour legal day, the change occurring when "
            "clocks mark 1h on 30 Sep, put back to midnight beginning "
            "30 Sep; at the +02 summer offset that is "
            "1945-09-29T23:00:00Z, matching the peninsular seed instant. "
            + SNIPPET_CAVEAT),
        "1946-09-28T23:00:00Z": (
            "Protectorate restoration, dahir-cited (mop-up-138): dahir 18 "
            "Sep 1946, promulgated at Tetouan by the Alto Comisario "
            "Varela (BOZP Ano XXXIV no. 39, 27 Sep 1946, digital p. 5) "
            "makes 28 Sep a 25-hour day, the change occurring when clocks "
            "mark 1h on 29 Sep, put back to midnight beginning 29 Sep; at "
            "the +02 summer offset that is 1946-09-28T23:00:00Z, matching "
            "the peninsular seed instant. " + SNIPPET_CAVEAT),
        "1949-10-01T23:00:00Z": (
            "Protectorate restoration, dahir-cited (mop-up-138): dahir 20 "
            "Sep 1949 (BOZP Ano XXXVII no. 38, 23 Sep 1949, digital p. 6) "
            "makes 1 Oct a 25-hour legal day, the change occurring when "
            "clocks mark 1h on 2 Oct, put back to midnight beginning "
            "2 Oct; at the +02 summer offset that is "
            "1949-10-01T23:00:00Z, matching the peninsular seed instant. "
            + SNIPPET_CAVEAT),
    }
    for at, note in dahir_notes.items():
        r = by_at[at]
        r["source"] = BVPH
        r["note"] = note
        assert r["certainty"] == "probable"

    ovs.sort(key=lambda r: r["at_utc"])
    ats = [r["at_utc"] for r in ovs]
    assert ats == sorted(ats) and len(set(ats)) == len(ats), "order"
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

    with open(cities_path, "w", encoding="utf-8") as f:
        json.dump(cities, f, indent=2, ensure_ascii=False)
        f.write("\n")
    cities2 = json.load(open(cities_path))
    assert len(cities2) == n_before, (len(cities2), n_before)
    assert len(cities2["tetouan-ma"]["overrides"]) == 34
    print("cities: %d -> %d (+0)" % (n_before, len(cities2)))
    print("tetouan-ma rows: 34 (1 moved, 4 re-sourced, 1 note-only)")
    print("mop-up-138-supplement: encode OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
