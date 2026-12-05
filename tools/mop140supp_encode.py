#!/usr/bin/env python3
"""Mop-up-140 supplement encoder (t9b-m4-spanish-protectorate).

Applies the late BVPH live-browser leg delivery for mop-up-140
(browser-task:13ac9932-b14f-577b-a9fe-c4481c788a7b, harness-measured
10:13-10:18 UTC 2026-10-31, 4m; NO 429, no session error, no sign-in,
download, payment, mirror or proxy; page images viewed, not OCR
snippets, for both main targets).

Changes to tetouan-ma (Africa/Casablanca), all paraphrased, no dahir
prose copied:
- 1946 restoration: snippet reading CONFIRMED by a viewed page
  image, probable->certain, instant unchanged. Dahir dated
  18 Sep 1946 (Hijri date as printed, with its Gregorian
  correspondence), promulgated at Tetouan by Alto Comisario Varela;
  BOZP Ano XXXIV no. 39, 27 Sep 1946, viewer pp. 5-6 of 30
  (printed p. 1106 by sequence: the following viewer page is
  printed p. 1107). Operative effect paraphrased: 28 Sep is a
  25-hour day; at 1h on 29 Sep the clocks go back to midnight
  beginning 29 Sep; at the +02 summer offset that is
  1946-09-28T23:00:00Z, matching the peninsular seed instant.
- 1949 restoration: snippet reading CONFIRMED by a viewed page
  image, probable->certain, instant unchanged. Dahir dated
  20 Sep 1949 (Hijri date as printed, with its Gregorian
  correspondence), promulgated at Tetouan by Alto Comisario Varela;
  BOZP Ano XXXVII no. 38, 23 Sep 1949, viewer p. 6 of 32,
  printed p. 989. Operative effect paraphrased: 1 Oct is a
  25-hour legal day; at 1h on 2 Oct the clocks go back to
  midnight beginning 2 Oct; at the +02 summer offset that is
  1949-10-01T23:00:00Z, matching the peninsular seed instant.
- 1938/1939 restoration hours: NOT upgraded. The leg's bounded
  check of the 1938 issue did not surface the dahir page and the
  1939 dahir was not pursued further; the leg does NOT claim the
  hours are absent from the full text, only that they remain
  unstated on this session's evidence. Rows unchanged.
"""
import json

BASE = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"
BVPH = "src_es_bvph_bozp"


def main():
    cities_path = f"{BASE}/data/cities.json"
    cities = json.load(open(cities_path))
    n_before = len(cities)
    tet = cities["tetouan-ma"]
    rows = {r["at_utc"]: r for r in tet["overrides"]}

    r = rows["1946-09-28T23:00:00Z"]
    r["source"] = BVPH
    r["certainty"] = "certain"
    r["note"] = ("Protectorate restoration, dahir-cited (mop-up-138 "
                 "snippet reading CONFIRMED by the mop-up-140 leg, "
                 "page image viewed): dahir 18 Sep 1946, promulgated "
                 "at Tetouan by Alto Comisario Varela, BOZP Ano XXXIV "
                 "no. 39, 27 Sep 1946, viewer pp. 5-6 of 30 (printed "
                 "p. 1106 by sequence; the following viewer page is "
                 "printed p. 1107) -- 28 Sep is a 25-hour day, the "
                 "change occurring when clocks mark 1h on 29 Sep, "
                 "put back to midnight beginning 29 Sep; at the +02 "
                 "summer offset that is 1946-09-28T23:00:00Z, "
                 "matching the peninsular seed instant.")

    r = rows["1949-10-01T23:00:00Z"]
    r["source"] = BVPH
    r["certainty"] = "certain"
    r["note"] = ("Protectorate restoration, dahir-cited (mop-up-138 "
                 "snippet reading CONFIRMED by the mop-up-140 leg, "
                 "page image viewed): dahir 20 Sep 1949, promulgated "
                 "at Tetouan by Alto Comisario Varela, BOZP Ano XXXVII "
                 "no. 38, 23 Sep 1949, viewer p. 6 of 32, printed "
                 "p. 989 -- 1 Oct is a 25-hour legal day, the change "
                 "occurring when clocks mark 1h on 2 Oct, put back to "
                 "midnight beginning 2 Oct; at the +02 summer offset "
                 "that is 1949-10-01T23:00:00Z, matching the "
                 "peninsular seed instant.")

    with open(cities_path, "w", encoding="utf-8") as f:
        json.dump(cities, f, indent=2, ensure_ascii=False)
    after = json.load(open(cities_path))
    assert len(after) == n_before, (n_before, len(after))
    ats = [x["at_utc"] for x in after["tetouan-ma"]["overrides"]]
    assert ats == sorted(ats), "tetouan overrides out of order"
    print(f"tetouan-ma: {len(ats)} rows, cities {n_before} unchanged")


if __name__ == "__main__":
    main()
