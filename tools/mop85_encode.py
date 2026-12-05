"""Mop-up-85 (eighty-fifth small-town/uncertainty gap-filling chunk;
t9b-m4-tunisia-1945-end) via 2 research passes, all primary/PD/facts-only
plus lead-only sources flagged as such.

Question: the Africa/Tunis seed ends 1945 DST at 1945-09-15T22:00:00Z
(16 Sep 00:00 local, CEST +2 -> CET +1). French metropolitan decree
n.45-1819 (14 Aug 1945) is lead-transcribed as setting the fall-back at
16 Sep 1945, 03:00 local (= 1945-09-16T01:00:00Z), a 3h difference.

Outcome: UNRESOLVED, no correction encoded. The JOT September 1945
issue was not recovered in either pass, and pass B established the
mechanism point: metropolitan law did NOT apply automatically in the
protectorate -- it needed a Beylical decree promulgated by the
Resident-General and published in the JOT. The French 03:00 hour
therefore cannot simply be imposed on Tunis. The seed hour itself is
Shanks-tradition (tzdata rule "Sep 16 0:00", pre-1990 header), with no
Tunisia-specific commentary. The offset change (+2 -> +1 on 15-16 Sep
1945) is not in doubt; only the hour within that night is.

Encoding: ONE chain-neutral disputed annotation row on tunis-tn that
restates the seed's values at the seed instant (values identical to
the zone row, so the merged timeline is unchanged) and records the
dispute, the mechanism point, and the next route. No correction row:
encoding the French instant would assert a Tunisian promulgation that
has not been located.

Corrections to the passes' own claims, verified by the merger:
- Pass B's "decret 45-2732 du 5 nov 1945" repeats the WITHDRAWN
  erroneous number; the abrogating decree is n.45-2782 (registry
  src_fr_decret_1945_11_05, JORFTEXT000000690597, mop50-verified).
- Pass A's "45-1819 existence unverified" is overstated: its existence
  is confirmed by the abrogating decree's title (it abrogates the
  14 Aug 1945 decree on winter time) and by the Poulle/webastro
  transcriptions. What remains unverified is its territorial-
  application clause and any Tunisian promulgation text.

New source: Archontology Tunisia sources page (verified by direct
open this run): Arabic al-Ra'id al-Rasmi al-Tunisi digitised
1860-1951 via the Bibliotheque nationale de Tunisie, while the
French JOT is online only from 1956 -- the Arabic gazette is the
new fastest route to the September 1945 instrument.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(rel):
    with open(os.path.join(DB, rel), encoding="utf-8") as f:
        return json.load(f)


def dump(rel, data):
    with open(os.path.join(DB, rel), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")


cities = load("data/cities.json")
reg = load("sources/registry.json")
zones = load("data/zones.json")

before_keys = len(cities)
before_cities = sum(1 for v in cities.values() if isinstance(v, dict))
print("cities keys/cities before:", before_keys, before_cities)
assert before_keys == 809 and before_cities == 808, "unexpected city count"

tunis = cities["tunis-tn"]
assert tunis["default_zone"] == "Africa/Tunis"
assert tunis["overrides"] == [], "tunis-tn overrides not empty"

# Seed row sanity: Africa/Tunis 1945 fall-back in the zone layer.
seed_rows = [t for t in zones["Africa/Tunis"]["transitions"]
              if t["at_utc"] == "1945-09-15T22:00:00Z"]
assert len(seed_rows) == 1, seed_rows
seed = seed_rows[0]
assert (seed["offset_before_s"], seed["offset_after_s"]) == (7200, 3600)

# New source (lead-only listing; BNT site itself not opened this run).
new_sources = {
    "src_mop85_archontology_tn": {
        "id": "src_mop85_archontology_tn",
        "title": "Archontology, 'Tunisia: Sources' -- gazette holdings listing",
        "url": "https://archontology.org/nations/tunisia/01_sources.php",
        "license": "Reference page; underlying gazettes are Tunisian official "
                   "publications (edicts of government); page terms "
                   "unverified -- lead only",
        "attribution": "Archontology.",
        "note": "Mop-up-85: verified by direct open 2026-10-24. Lists Tunisia "
               "Official Gazette (Arabic) al-Ra'id al-Tunisi / al-Ra'id "
               "al-Rasmi al-Tunisi with web site coverage 1860-1951 via "
               "www.bnt.nat.tn (Bibliotheque nationale de Tunisie), and "
               "Tunisia Official Gazette (French) Journal Officiel Tunisien "
               "with web site coverage only 1956-2018 via legislation.tn. "
               "Hence the September 1945 Tunisian instrument, if digitised "
               "at all, is most plausibly reachable through the Arabic "
               "Ra'id run, not the French JOT run. The BNT site itself was "
               "not opened this run; the September 1945 numbers are "
               "still unread -- next route, not a result.",
    },
}
for sid, entry in new_sources.items():
    assert sid not in reg, "source already registered " + sid
    reg[sid] = entry

# Disputed annotation row: values = seed row, so merged timeline unchanged.
row = {
    "at_utc": "1945-09-15T22:00:00Z",
    "offset_before_s": 7200,
    "offset_after_s": 3600,
    "abbr_before": "CEST",
    "abbr_after": "CET",
    "kind": "standard",
    "certainty": "disputed",
    "source": "src_webastro_cantalien_heure_ete",
    "note": "ANNOTATION, NOT A CORRECTION: values restate the seed's "
            "Africa/Tunis 1945 fall-back (CEST +2 -> CET +1) at the seed "
            "instant; the merged timeline is unchanged. The HOUR is "
            "disputed: French metropolitan decree n.45-1819 (14 Aug 1945) "
            "is lead-transcribed (webastro, quoting JORF 15 Aug 1945, "
            "p. 5072) as setting the fall-back at 16 Sep 1945, 03:00 local "
            "(= 1945-09-16T01:00:00Z), 3h later than the seed's 16 Sep "
            "00:00 local. The decree text itself is NOT primary-verified "
            "this run, and -- decisively -- metropolitan law did not "
            "apply automatically in the protectorate: it needed a "
            "Beylical decree promulgated by the Resident-General and "
            "published in the Journal Officiel Tunisien, and no such "
            "Tunisian promulgation text for September 1945 was located "
            "in either mop-up-85 pass (Gallica JOT run ends 1887; IORT "
            "has no 1945 back run; BNT/ANT holdings are physical). The "
            "seed hour is itself Shanks-tradition (tzdata rule 'Sep 16 "
            "0:00', pre-1990 header; no Tunisia-specific commentary). "
            "Paris (03:00 local), Algiers (01:00 local) and Tunis "
            "(00:00 local) carry three different tzdata hours for the "
            "same date, so the metropolitan hour cannot be inferred "
            "for Tunis. NEXT ROUTE: the Arabic al-Ra'id al-Rasmi "
            "al-Tunisi September 1945 numbers (digitised 1860-1951 via "
            "BNT; see src_mop85_archontology_tn), then Tunis press "
            "15-16 Sep 1945 and the CADN/ANT paper JOT. Do not encode "
            "1945-09-16T01:00:00Z as the Tunisian instant until a "
            "Tunisian instrument is read. (Mop-up-85, 2026-10-24; "
            "bank item t9b-m4-tunisia-1945-end stays open.)",
}
assert row["source"] in reg
tunis["overrides"].append(row)
tunis["overrides"].sort(key=lambda r: r["at_utc"])

# Merged-chain check for tunis-tn.
merged = {r["at_utc"]: r for r in zones["Africa/Tunis"]["transitions"]}
for r in tunis["overrides"]:
    merged[r["at_utc"]] = r
seq = [merged[k] for k in sorted(merged)]
prev = None
for r in seq:
    if r["offset_before_s"] is not None and prev is not None:
        assert r["offset_before_s"] == prev, \
            ("merged-chain break at", r["at_utc"], r["offset_before_s"], prev)
    prev = r["offset_after_s"]
print("tunis-tn merged-chain OK; overrides now:", len(tunis["overrides"]))

dump("sources/registry.json", reg)
dump("data/cities.json", cities)

cities2 = load("data/cities.json")
after_keys = len(cities2)
after_cities = sum(1 for v in cities2.values() if isinstance(v, dict))
print("cities keys/cities after:", after_keys, after_cities)
assert (after_keys, after_cities) == (before_keys, before_cities)
assert len(load("sources/registry.json")) == 1476
print("OK")

# Regenerate ATTRIBUTIONS.md (attributions only -- no zone recompile).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata  # noqa: E402
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
