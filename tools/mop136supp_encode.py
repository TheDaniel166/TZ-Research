#!/usr/bin/env python3
"""Mop-up-136 supplement encoder (late live-browser leg C delivery).

NOTE-ONLY: leg C (22:18-22:38 UTC, 20m, outcome failed/blocked) delivered
no clock text. Both primary routes were blocked by site errors:
- sgg.gov.ma repeatedly timed out (ERR_TIMED_OUT ~22:21/22:26/22:30 UTC;
  no 429 observed) -- no SGG issue can be reported from the official site.
- BVPH publication record id=1000483 repeatedly returned a Hibernate
  session-connection backend error -- the last 1956 BOZP issue, its date,
  and any closing/transfer disposition could not be determined.

Partial value recorded: the leg inspected the SOMMAIRES (contents pp. 1-2)
of Rabat BO nos. 2280 (6 July), 2281 (13 July), 2282 (20 July), 2283
(27 July) 1956 and no. 2284 (3 Aug) via gazettes.africa copies, finding
no entry on legal time/clocks/Tetouan time/northern-zone extension.
Scope limit, stated plainly: sommaire-only, not a full-text OCR search
of every page, and not a substitute for an SGG check. This closes leg B's
open check for nos. 2280-2282 at sommaire level only; full-text search
of 2280-2282 and the final BOZP issues remain open (retry SGG/BVPH when
their backends respond).

Read-modify-write only; instant, offsets, certainty untouched.
"""
import json
import sys

BASE = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"


def main():
    cities_path = f"{BASE}/data/cities.json"
    cities = json.load(open(cities_path))
    n_before = len(cities) - (1 if "_note" in cities else 0)
    registry = json.load(open(f"{BASE}/sources/registry.json"))
    n_reg_before = len(registry)

    tet = cities["tetouan-ma"]
    rows = tet["overrides"]
    target = [r for r in rows if r["at_utc"] == "1956-07-01T00:00:00Z"]
    assert len(target) == 1, len(target)
    row = target[0]
    assert row["offset_before_s"] == 3600 and row["offset_after_s"] == 0
    assert row["certainty"] == "estimated"
    row["note"] = row["note"] + (
        " Mop-up-136 supplement (late live-browser leg, 22:18-22:38 "
        "UTC, outcome failed/blocked, no clock text): sgg.gov.ma "
        "repeatedly timed out (no 429), so no SGG issue can be "
        "reported from the official site; BVPH (idPublicacion="
        "1000483) returned a backend session error, so the last "
        "1956 BOZP issue and any closing disposition remain "
        "undetermined. Partial result: the leg inspected the "
        "SOMMAIRES of Rabat BO nos. 2280 (6 July), 2281 (13 July), "
        "2282 (20 July), 2283 (27 July) 1956 and no. 2284 (3 Aug) "
        "via gazettes.africa copies and found no entry on legal "
        "time, clocks, Tetouan time, or northern-zone extension -- "
        "sommaire-level only, not a full-text search and not a "
        "substitute for an SGG check, so full-text search of "
        "2280-2282 and the final BOZP issues stay open (retry "
        "SGG/BVPH when their backends respond)."
    )

    with open(cities_path, "w", encoding="utf-8") as f:
        json.dump(cities, f, indent=2, ensure_ascii=False)
        f.write("\n")

    cities2 = json.load(open(cities_path))
    n_after = len(cities2) - (1 if "_note" in cities2 else 0)
    reg2 = json.load(open(f"{BASE}/sources/registry.json"))
    assert n_after == n_before, (n_before, n_after)
    assert len(reg2) == n_reg_before, len(reg2)
    assert len(cities2["tetouan-ma"]["overrides"]) == len(rows)
    print("cities: %d -> %d (note-only, 0 rows)" % (n_before, n_after))
    print("sources: %d -> %d (unchanged)" % (n_reg_before, len(reg2)))
    print("mop-up-136-supplement: encode OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
