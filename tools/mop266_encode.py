#!/usr/bin/env python3
"""Mop-up-266 encoder (parent-written).

Zero new override rows: all three research passes + both parent live-browser
legs returned negatives / premise corrections only. This encoder performs
note enrichments only, so future runs do not re-sweep closed legs:

1. rubtsovsk-ru core row (1957-02-28T21:00:00Z): record the completed
   Altaiskaya pravda sweep Nos. 40-60 (16 Feb-12 Mar 1957), all negative at
   headline level, closing the last unread pages (No. 59 pp. 1/3, read by the
   parent from the downloaded PDFs).
2. src_ru_dec1919_314 registry note: record the mop-266 verbatim read of the
   24 Jun 1919 rules decree (istmat node/38108) and its important negative
   (trains + telegrams on Moscow time only; no boundary/local-commission
   clause).
3. src_istmat_org_decree59 registry note: record the mop-266 verbatim read of
   Decree No. 59 section 2/3, note to section 5, and the section 5 V/VI
   boundary line (istmat node/35567).

Counts must be unchanged after encoding (833 keys, 832 cities, 5834
overrides, 2099 registry entries).
"""
import json
import sys

CITIES = "data/cities.json"
REGISTRY = "sources/registry.json"


def count_overrides(cities):
    return sum(
        len(v.get("overrides", []))
        for v in cities.values()
        if isinstance(v, dict)
    )


def main():
    with open(CITIES) as f:
        cities = json.load(f)
    with open(REGISTRY) as f:
        registry = json.load(f)

    keys_before = len(cities)
    cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
    overrides_before = count_overrides(cities)
    registry_before = len(registry)

    # --- 1. rubtsovsk-ru core row note ---
    core = [
        o
        for o in cities["rubtsovsk-ru"]["overrides"]
        if o["at_utc"] == "1957-02-28T21:00:00Z"
    ]
    assert len(core) == 1, f"expected 1 core row, got {len(core)}"
    core = core[0]
    addendum = (
        " Mop-up-266 closes the sweep: Altaiskaya pravda Nos. 40-46 "
        "(16-23 Feb 1957) and Nos. 53-60 (3-12 Mar 1957) also carry NO "
        "kraiispolkom time-change announcement (parent live-browser read, "
        "15 issues x 4 pages via the AKUNB IRBIS viewer; No. 59 pp. 1 and 3 "
        "read from the downloaded PDFs after the viewer failed to render "
        "them; 'Tysyachi poteryannykh chasov' in No. 44 is a labour-discipline "
        "article, not a time change). The whole run Nos. 40-60 is now "
        "negative at headline level; do not re-sweep without a new route "
        "(small-print awards lists were not read word for word)."
    )
    assert "Mop-up-266 closes the sweep" not in core["note"]
    core["note"] += addendum

    # --- 2. src_ru_dec1919_314 registry note ---
    r314 = registry["src_ru_dec1919_314"]
    add314 = (
        " [Mop-up-266, 2026-11-16] Verbatim read firsthand via live browser "
        "(istmat.org/node/38108): two clauses only — (1) all trains run on "
        "2nd-belt (Moscow) time; (2) all telegrams timestamped in 2nd-belt "
        "time. IMPORTANT NEGATIVE: no clause about who fixes belt boundaries "
        "for railways/districts and no clause about local commissions — those "
        "provisions are in Decree No. 59 itself (ss. 2/3, note to s. 5). The "
        "rules decree therefore cannot assign the Barnaul-Semipalatinsk "
        "railway a belt."
    )
    assert "Mop-up-266" not in r314["note"]
    r314["note"] += add314

    # --- 3. src_istmat_org_decree59 registry note ---
    d59 = registry["src_istmat_org_decree59"]
    add59 = (
        " [Mop-up-266, 2026-11-16] Parent live-browser verbatim read "
        "(browser-task:b3f61165) of ss. 2/3, note to s. 5, and s. 5 (Altai): "
        "s. 2 vests general direction in the Interdepartmental Commission at "
        "the Main Hydrographic Administration; s. 3 vests local questions in "
        "commissions at the provincial executive committees, per the s. 2 "
        "commission's instructions; note to s. 5 — departures from the "
        "10-verst strip width are set by the s. 3 procedure; s. 5 V/VI "
        "boundary: 'Meridian 82 1/2 gradusa do r. Obi. R. Ob do Barnaula. "
        "Zhel. dor. Barnaul-Semipalatinsk. R. Irtysh do meridiana 82 1/2 "
        "gradusa.' The railway is a boundary segment, not an assignment — "
        "consistent with the mop-264 appendix read."
    )
    assert "Mop-up-266" not in d59["note"]
    d59["note"] += add59

    with open(CITIES, "w") as f:
        json.dump(cities, f, indent=1, ensure_ascii=False)
        f.write("\n")
    with open(REGISTRY, "w") as f:
        json.dump(registry, f, indent=1, ensure_ascii=False)
        f.write("\n")

    # --- verify counts unchanged ---
    with open(CITIES) as f:
        cities2 = json.load(f)
    with open(REGISTRY) as f:
        registry2 = json.load(f)
    assert len(cities2) == keys_before == 833
    assert sum(1 for v in cities2.values() if isinstance(v, dict)) == cities_before == 832
    assert count_overrides(cities2) == overrides_before == 5834
    assert len(registry2) == registry_before == 2099
    print(
        f"mop-266 encode OK: keys {keys_before}, cities {cities_before}, "
        f"overrides {overrides_before}, registry {registry_before} "
        "(all unchanged; 3 note enrichments, 0 rows)"
    )


if __name__ == "__main__":
    sys.exit(main())
