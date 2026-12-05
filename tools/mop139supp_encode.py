#!/usr/bin/env python3
"""Mop-up-139 supplement encoder (t9b-m4-spanish-protectorate).

Applies the late BVPH live-browser leg delivery for mop-up-139
(browser-task:8ad094da-f9bd-5bf3-81a2-9fbbe82a5aae, harness-measured
07:16-07:43 UTC 2026-10-31, 27m; NO 429, no session error, no sign-in,
download, payment, mirror or proxy; page images viewed, not OCR
snippets, except where noted).

Changes to tetouan-ma (Africa/Casablanca), all paraphrased, no dahir
prose copied:
- 1942 restoration: RESOLVED. The leg located the autumn dahir the
  mop-up-138 search missed (qualified negative now closed): dahir
  31 Aug 1942 (Orgaz), BOZP Ano XXX no. 24, 31 Aug 1942, printed
  p. 793, viewer p. 79 -- legal time retarded 60 minutes on 1 Sep
  1942 at 01:00 local, which at the +02 summer offset is
  1942-08-31T23:00:00Z, exactly the previously inferred instant.
  Row upgraded probable->certain, source IANA->BVPH, note rewritten.
- 1943/1944/1945 restorations: instants UNCHANGED (all already match
  the dahir readings), certainty probable->certain, notes rewritten
  with the viewed-page citations. 1945 instrument date CORRECTED:
  14 Sep 1945 (Varela), not 11 Aug 1945 as the mop-up-138 snippet
  reading had it; BOZP Ano XXXIII no. 30, 21 Sep 1945, printed
  p. 760, viewer p. 17.
- Spring advances 1942/1943/1944/1945: instants and certainty
  (certain) unchanged; notes corrected to distinguish printed vs
  viewer pagination -- 1942 viewer p. 5 (printed folio unrecorded),
  1943 printed p. 324 / viewer p. 21, 1944 printed p. 412 /
  viewer p. 63, 1945 viewer p. 5 with printed p. 272 per the
  December 1945 annual index (index also confirms the 31 Mar 1945
  instrument date).
- 1946/1949 restorations NOT re-verified by this leg (its scope was
  1942-1945); they stay probable.

Tangier: NO rows. The leg found no Tangier-specific clock order, no
extension of the protectorate dahirs to Tangier, and no
withdrawal-time order in BOZP: the Jan 1941 incorporation ordenanza
(BOZP Ano XXIX no. 2, 20 Jan 1941, printed p. 14, read in full) has
no clock provision on the page read, and the Feb 1941 special
economic/monetary regime for Tangier (Ano XXIX no. 4, viewer
pp. 5-6) likewise has no clock provision and must not be presented
as proving a separate clock regime. The Oct-Dec 1945 BOZP
'Tanger' search (40 pages) found only administrative items. The
eight 1942-45 dahirs are scoped by title to the protectorate zone
only, so whether they legally covered Tangier after its January
1941 incorporation is still NOT established -- the scaffold's
conditional stands, and tangier-ma is still not created.
Refinement to mop-up-139: incorporation is evidenced by the Jan
1941 BOZP ordenanza; the secondary 'Nov 1940 annexation law'
claim remains unverified.
Ifni: NO rows. Per-source negatives only: BVPH catalogue title
search 'Ifni' = zero records; BOZP 'Ifni' + 'cambio de hora'
1934-1969 = zero results; BOZP 'Ifni' 1934-1969 = 132 pages of
administrative/personnel items, no time items. BVPH-wide searches
are token-scattered newspaper noise and not probative. An Ifni
bulletin under a title not containing 'Ifni' would not be caught,
so this is not proof no Ifni time rule existed anywhere.
"""
import json
import sys

BASE = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"
BVPH = "src_es_bvph_bozp"


def main():
    cities_path = f"{BASE}/data/cities.json"
    cities = json.load(open(cities_path))
    n_before = len(cities)
    tet = cities["tetouan-ma"]
    rows = {r["at_utc"]: r for r in tet["overrides"]}

    def set_row(at, cert, note):
        r = rows[at]
        r["source"] = BVPH
        r["certainty"] = cert
        r["note"] = note

    set_row("1942-08-31T23:00:00Z", "certain",
            "Protectorate restoration, dahir-cited (mop-up-139 leg, "
            "page image viewed): dahir 31 Aug 1942 (Alto Comisario "
            "Orgaz), BOZP Ano XXX no. 24, 31 Aug 1942, printed p. 793, "
            "viewer p. 79 -- legal time retarded 60 minutes on 1 Sep "
            "1942 at 01:00 local; at the +02 summer offset that is "
            "1942-08-31T23:00:00Z, matching the peninsular seed "
            "instant. This CLOSES the mop-up-138 qualified negative: "
            "the autumn dahir exists and the previously inferred row "
            "stands at the same instant, now certain.")
    set_row("1943-10-01T23:00:00Z", "certain",
            "Protectorate restoration, dahir-cited (mop-up-138 "
            "snippet reading CONFIRMED by the mop-up-139 leg, page "
            "image viewed): dahir 18 Sep 1943 (Orgaz), BOZP Ano XXXI "
            "no. 27, 30 Sep 1943, viewer p. 7 (printed folio not "
            "legibly recorded) -- legal time retarded 60 minutes on "
            "2 Oct at 01:00 local; at the +02 summer offset that is "
            "1943-10-01T23:00:00Z. GENUINE DIVERGENCE from the "
            "peninsula: the Europe/Madrid seed restores a day later "
            "(1943-10-02T23:00:00Z).")
    set_row("1944-09-30T23:00:00Z", "certain",
            "Protectorate restoration, dahir-cited (mop-up-138 "
            "snippet reading CONFIRMED by the mop-up-139 leg, page "
            "image viewed): dahir 15 Sep 1944 (Orgaz), BOZP Ano XXXII "
            "no. 27, 30 Sep 1944, viewer p. 5 (printed folio not "
            "legibly recorded) -- the legal 30 Sep lasted 25 hours, "
            "clocks marking 01:00 on 1 Oct put back to midnight "
            "beginning 1 Oct; at the +02 summer offset that is "
            "1944-09-30T23:00:00Z, matching the peninsular seed "
            "instant.")
    set_row("1945-09-29T23:00:00Z", "certain",
            "Protectorate restoration, dahir-cited (mop-up-138 "
            "snippet reading CONFIRMED and CORRECTED by the "
            "mop-up-139 leg, page image viewed): dahir 14 Sep 1945 "
            "(Alto Comisario Varela; the mop-up-138 '11 Aug 1945' "
            "instrument date was a snippet misread), BOZP Ano XXXIII "
            "no. 30, 21 Sep 1945, printed p. 760, viewer p. 17 -- "
            "the legal 29 Sep lasted 25 hours, clocks marking 01:00 "
            "on 30 Sep put back to midnight beginning 30 Sep; at "
            "the +02 summer offset that is 1945-09-29T23:00:00Z, "
            "matching the peninsular seed instant.")

    # Spring-advance note pagination corrections (instants/certainty unchanged).
    r = rows["1942-05-02T22:00:00Z"]
    r["note"] = ("Protectorate DST advance: dahir 1 May 1942 (BOZP "
                 "Ano XXX no. 13, 10 May 1942, viewer p. 5; printed "
                 "folio not legibly recorded), clocks +60 min at "
                 "23h local (base +01 CET, so 22:00Z). Preamble "
                 "expressly aligns the zone with the Nacion "
                 "Protectora / lo establecido en la Peninsula. "
                 "Advance day matches the peninsular advance day "
                 "exactly. Pagination corrected by the mop-up-139 "
                 "leg (previously cited as printed p. 5).")
    r = rows["1943-04-17T22:00:00Z"]
    r["note"] = ("Protectorate DST advance: dahir 27 Mar 1943 (BOZP "
                 "Ano XXXI no. 10, 10 Apr 1943, printed p. 324, "
                 "viewer p. 21), clocks +60 min at 23h local (base "
                 "+01 CET, so 22:00Z). Advance day matches the "
                 "peninsular advance day exactly. Pagination "
                 "corrected by the mop-up-139 leg (previously "
                 "cited as p. 21, which is the viewer page).")
    r = rows["1944-04-15T22:00:00Z"]
    r["note"] = ("Protectorate DST advance: dahir 28 Mar 1944 (BOZP "
                 "Ano XXXII no. 11, 20 Apr 1944, printed p. 412, "
                 "viewer p. 63), clocks +60 min at 23h local (base "
                 "+01 CET, so 22:00Z). Advance day matches the "
                 "peninsular advance day exactly. Pagination "
                 "corrected by the mop-up-139 leg (previously "
                 "cited as p. 63, which is the viewer page).")
    r = rows["1945-04-14T22:00:00Z"]
    r["note"] = ("Protectorate DST advance: dahir 31 Mar 1945 (BOZP "
                 "Ano XXXIII no. 10, 10 Apr 1945, viewer p. 5; "
                 "printed p. 272 per the December 1945 annual "
                 "index, BOZP Ano XXXIII no. 44, 28 Dec 1945, "
                 "which also confirms the 31 Mar instrument "
                 "date), clocks +60 min at 23h local (base +01 "
                 "CET, so 22:00Z). Advance day matches the "
                 "peninsular advance day exactly. Pagination "
                 "confirmed by the mop-up-139 leg.")

    with open(cities_path, "w", encoding="utf-8") as f:
        json.dump(cities, f, indent=2, ensure_ascii=False)
    after = json.load(open(cities_path))
    assert len(after) == n_before, (n_before, len(after))
    # overrides strictly increasing
    ats = [x["at_utc"] for x in after["tetouan-ma"]["overrides"]]
    assert ats == sorted(ats), "tetouan overrides out of order"
    print(f"tetouan-ma: {len(ats)} rows, cities {n_before} unchanged")


if __name__ == "__main__":
    main()
