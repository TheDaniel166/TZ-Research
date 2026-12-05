#!/usr/bin/env python3
"""Mop-up-144 (t9b-m4-spanish-protectorate, French-zone 1945-46 reversion).

Resolves the cross-lead banked in mop-up-143: secondary histories
(o-maroc / life-in-morocco, leads only) claimed the French-zone
17 Nov 1945 reversion was cancelled the same day and Morocco kept
+01 until September 1946. Both halves are now primary-verified in
the Bulletin Officiel du Protectorat francais au Maroc (Rabat),
read firsthand from the archive.gazettes.africa OCR texts:

- BO no. 1724, 9 Nov 1945, p. 782: dahir of 22 Sep 1945 (15 chaoual
  1364) fixing the reversion of the 1913 legal time for the night
  of 17-18 Nov 1945 (OCR reads 3h local; the hour is moot because
  the dahir never took effect -- see below).
- BO no. 1730, 21 Dec 1945, p. 910: dahir of 17 Nov 1945 (11 hija
  1364) abrogating the 22 Sep 1945 dahir, promulgated Rabat the
  same day (L. Marchal). The planned reversion therefore never
  happened; the seed's 1945-11-17T23:00Z +01 -> +00 row is wrong
  for the French zone and is cancelled with a no-op.
- BO no. 1770, 27 Sep 1946, p. 873: dahir of 20 Sep 1946 (24 chaoual
  1365) restoring the 1913 legal time in the night of 29-30 Sep
  1946 at 1h (advanced time) -- at the +01 offset that is
  1946-09-30T00:00:00Z, +01 -> +00. This is the real end of the
  wartime +01, ten months after the seed's date.

Consequence for the mop-up-139 Tangier scaffold: the scaffold
assumed Tangier (if it followed the protectorate track) would
rejoin the seed at the 1945-11-17 row. That row is now known to
be wrong for French Morocco itself, and Tangier from 11 Oct 1945
was under the restored 1924 statute regime (BO no. 1721, 19 Oct
1945, dahir of 22 Sep 1945 on the Zone's administration -- a
lead registered here, no row cites it), not French-zone law.
So the Tangier exit step is NOT re-derived here; tangier-ma
stays uncreated and the scaffold's exit assumption is flagged
stale in the findings file.

Small towns: the three dahirs apply to the whole French zone
("territoire de la zone francaise"), so no sub-zone divergence
is documented for any smaller French-zone locality; no new
city entries this run. The only Africa/Casablanca cities are
casablanca-ma (changed here) and tetouan-ma (already cancels
the 1945 seed row on the peninsular track; untouched).
"""
import json
import sys

BASE = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"

NEW = {
    "src_ma_bo_1945_1724": {
        "id": "src_ma_bo_1945_1724",
        "title": "Bulletin Officiel du Protectorat francais au Maroc, n° 1724, 9 novembre 1945, p. 782 — Dahir du 22 septembre 1945 (15 chaoual 1364) fixant la date du rétablissement de l'heure normale",
        "url": "https://archive.gazettes.africa/archive/ma/1945/ma-bulletin-officiel-dated-1945-11-09-no-1724.pdf",
        "license": "Public domain — official government gazette (French Protectorate of Morocco); a dahir is an edict of government.",
        "attribution": "Bulletin Officiel du Protectorat francais au Maroc (Rabat); digitized by archive.gazettes.africa",
        "note": "Mop-up-144: operative article read firsthand from the gazettes.africa OCR text this run. The dahir fixes the reversion of the 1913 legal time for the night of 17-18 Nov 1945 (OCR reads 3h local). It never took effect: it was abrogated 17 Nov 1945 (see src_ma_bo_1945_1730). The hour reading is therefore recorded but immaterial to the timeline; the no-op cancelling the seed's 1945-11-17 row sits at the seed instant, not at the abrogated dahir's planned hour.",
    },
    "src_ma_bo_1945_1730": {
        "id": "src_ma_bo_1945_1730",
        "title": "Bulletin Officiel du Protectorat francais au Maroc, n° 1730, 21 décembre 1945, p. 910 — Dahir du 17 novembre 1945 (11 hija 1364) abrogeant le dahir du 22 septembre 1945 fixant la date du rétablissement de l'heure normale",
        "url": "https://archive.gazettes.africa/archive/ma/1945/ma-bulletin-officiel-dated-1945-12-21-no-1730.pdf",
        "license": "Public domain — official government gazette (French Protectorate of Morocco); a dahir is an edict of government.",
        "attribution": "Bulletin Officiel du Protectorat francais au Maroc (Rabat); digitized by archive.gazettes.africa",
        "note": "Mop-up-144: operative article read firsthand from the gazettes.africa OCR text this run (sommaire p. 910 and body text agree on the title and dates; the body OCR's '14 chaoual' for the abrogated dahir is a misread -- BO no. 1724 and the sommaire give 15 chaoual 1364). The dahir abrogates the 22 Sep 1945 reversion dahir on 17 Nov 1945 itself, the day the reversion was due, so the seed's 1945-11-17 +01 -> +00 row never took effect. Cross-checked against the o-maroc blog's facsimile image of the same dahir (lead only, not cited): dates and operative clause agree verbatim in substance.",
    },
    "src_ma_bo_1946_1770": {
        "id": "src_ma_bo_1946_1770",
        "title": "Bulletin Officiel du Protectorat francais au Maroc, n° 1770, 27 septembre 1946, p. 873 — Dahir du 20 septembre 1946 (24 chaoual 1365) fixant la date du rétablissement de l'heure normale",
        "url": "https://archive.gazettes.africa/archive/ma/1946/ma-bulletin-officiel-dated-1946-09-27-no-1770.pdf",
        "license": "Public domain — official government gazette (French Protectorate of Morocco); a dahir is an edict of government.",
        "attribution": "Bulletin Officiel du Protectorat francais au Maroc (Rabat); digitized by archive.gazettes.africa",
        "note": "Mop-up-144: operative article read firsthand from the gazettes.africa OCR text this run. The 1913 legal time (GMT) is restored in the night of 29-30 Sep 1946 at 1h (advanced time); at the +01 wartime offset that is 1946-09-30T00:00:00Z, +01 -> +00. This is the real end of the French zone's wartime +01, ten months after the seed's 1945-11-17 row.",
    },
    "src_ma_bo_1945_1721_tangier": {
        "id": "src_ma_bo_1945_1721_tangier",
        "title": "Bulletin Officiel du Protectorat francais au Maroc, n° 1721, 19 octobre 1945 — Dahir du 22 septembre 1945 portant organisation de l'administration de la zone de Tanger",
        "url": "https://archive.gazettes.africa/archive/ma/1945/ma-bulletin-officiel-dated-1945-10-19-no-1721.pdf",
        "license": "Public domain — official government gazette (French Protectorate of Morocco); a dahir is an edict of government.",
        "attribution": "Bulletin Officiel du Protectorat francais au Maroc (Rabat); digitized by archive.gazettes.africa",
        "note": "Mop-up-144, LEAD ONLY for the Tangier thread (no city row cites it): found while sweeping BO issues for the 1945 time dahirs. Article 1 puts the Tangier Zone, from 11 Oct 1945 and provisionally, under the 1924 dahirs and subsequent texts -- i.e. the restored international statute regime, not French-zone law. It is not a Tangier time disposition: it says nothing about clocks, so it does not settle Tangier's post-Oct-1945 offset, but it does stale the mop-up-139 scaffold's assumption that Tangier rejoins the Africa/Casablanca seed at the (now disproven) 1945-11-17 row. Tangier's exit step must be re-derived from the Zone's own enactments, still unlocated.",
    },
}


def row(at, before, after, ab, aa, kind, source, cert, note):
    return {"at_utc": at, "offset_before_s": before, "offset_after_s": after,
            "abbr_before": ab, "abbr_after": aa, "kind": kind,
            "source": source, "certainty": cert, "note": note}


def main():
    cities_path = f"{BASE}/data/cities.json"
    reg_path = f"{BASE}/sources/registry.json"
    zones_path = f"{BASE}/data/zones.json"
    cities = json.load(open(cities_path))
    n_before = len(cities) - (1 if "_note" in cities else 0)
    cas = cities["casablanca-ma"]
    n_cas_before = len(cas["overrides"])
    reg = json.load(open(reg_path))
    n_reg_before = len(reg)
    assert n_before == 809, n_before
    assert n_cas_before == 4, n_cas_before
    assert n_reg_before == 1547, n_reg_before
    for k, v in NEW.items():
        assert k not in reg, k
        reg[k] = v

    cas["overrides"].append(row(
        "1945-11-17T23:00:00Z", 3600, 3600, "+01", "+01", "standard",
        "src_ma_bo_1945_1730", "certain",
        "No-op cancelling the seed's 1945-11-17 +01 -> +00 row: the reversion "
        "never happened. The dahir of 22 Sep 1945 (BO no. 1724, 9 Nov 1945, "
        "p. 782) had fixed the restoration of the 1913 legal time for the "
        "night of 17-18 Nov 1945, but the dahir of 17 Nov 1945 (BO no. 1730, "
        "21 Dec 1945, p. 910) abrogated it that same day, before it took "
        "effect, so French Morocco stayed on +01. Confirmed by the 20 Sep "
        "1946 dahir (BO no. 1770, p. 873), which is the instrument that "
        "actually restored the 1913 time, in Sep 1946. The abrogated dahir's "
        "planned hour (OCR reads 3h local) is moot and is not encoded."))
    cas["overrides"].append(row(
        "1946-09-30T00:00:00Z", 3600, 0, "+01", "+00", "standard",
        "src_ma_bo_1946_1770", "certain",
        "Real end of the French zone's wartime +01. Dahir of 20 Sep 1946 "
        "(24 chaoual 1365), BO no. 1770, 27 Sep 1946, p. 873: the legal time "
        "fixed by article 1 of the dahir of 26 Oct 1913 is restored in the "
        "night of 29-30 Sep 1946 at 1h (advanced time); at the +01 offset "
        "that is 1946-09-30T00:00:00Z. Ten months later than the seed's "
        "1945-11-17 row, which never took effect (see the 1945-11-17 "
        "no-op)."))

    # Merged-chain check for casablanca-ma vs the Africa/Casablanca seed.
    zones = json.load(open(zones_path))
    seed = zones["Africa/Casablanca"]["transitions"]
    merged = {t["at_utc"]: t for t in seed}
    for r in cas["overrides"]:
        merged[r["at_utc"]] = r
    seq = [merged[k] for k in sorted(merged)]
    for prev, cur in zip(seq, seq[1:]):
        if prev["offset_after_s"] != cur["offset_before_s"]:
            raise AssertionError(
                "merged chain break at %s: before %r, prev after %r"
                % (cur["at_utc"], cur["offset_before_s"],
                   prev["offset_after_s"]))
    print("merged chain OK over %d merged rows" % len(seq))

    with open(cities_path, "w", encoding="utf-8") as f:
        json.dump(cities, f, indent=2, ensure_ascii=False)
        f.write("\n")
    with open(reg_path, "w", encoding="utf-8") as f:
        json.dump(reg, f, indent=2, ensure_ascii=False)
        f.write("\n")
    sys.path.insert(0, f"{BASE}/tools")
    from compile_tzdata import regenerate_attributions
    regenerate_attributions(BASE)
    cities2 = json.load(open(cities_path))
    n_after = len(cities2) - (1 if "_note" in cities2 else 0)
    assert n_after == n_before, (n_before, n_after)
    assert len(cities2["casablanca-ma"]["overrides"]) == n_cas_before + 2
    assert len(json.load(open(reg_path))) == n_reg_before + 4
    print("cities: %d -> %d; casablanca overrides: %d -> %d; sources: %d -> %d"
          % (n_before, n_after, n_cas_before,
             len(cities2["casablanca-ma"]["overrides"]),
             n_reg_before, len(json.load(open(reg_path)))))


if __name__ == "__main__":
    main()
