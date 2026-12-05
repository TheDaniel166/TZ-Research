"""Mop-up-191 encoder (2026-11-06): t9b-m4 Egypt + Sudan + Tunisia remainder.

Coordinator + 3 text-research passes (findings only, no db writes) plus
2 live-browser legs (Egypt; Sudan + Tunisia). All primary/PD/facts-only.

HEADLINES
- TUNISIA MODERN DECREES -- PRIMARY-RECOVERED, refutes mop-up-190's
  "likely never gazetted": the live-browser leg read all three decrees
  verbatim from the jort.tn archive (official domains jort.gov.tn /
  iort.gov.tn unusable from here). Decret 2005-1221 du 27 avril 2005
  (JORT n. 34 du 29 avril 2005, p. 995): DST 1 May 0h local (30 Apr
  23:00Z) to 30 Sep 1h local. Decret 2006-576 du 6 mars 2006 (JORT n. 19
  du 7 mars 2006, p. 475): standing rule, last Sun Mar 2h to last Sun
  Oct 3h -- all six 2006-2008 seed instants match EXACTLY. Decret
  2009-647 du 13 mars 2009 (JORT n. 21 du 13 mars 2009, p. 749):
  abrogates arts. 2-3 of 2006-576 -- the 2009 abolition WAS gazetted;
  the seed correctly has no 2009 rows. ENCODED on tunis-tn: the 2005
  fall-back is a genuine 1h seed error -- the decree's "30 septembre
  a 1 heure" is 1:00 local DST = 2005-09-29T23:00:00Z, not the seed's
  2005-09-30T00:00:00Z (no-op at the seed instant + correction row,
  certain; the no-op carries the post-correction offsets 3600->3600
  CET->CET per the Strasbourg/Paramaribo/Cayenne convention). The 2005
  spring instant matches the seed exactly, no row.
- EGYPT 1900 INSTRUMENT -- PRIMARY-RECOVERED: Lyons, "Civil Time in
  Egypt", Cairo Scientific Journal vol. II (1908), pp. 53-55, read
  verbatim from HathiTrust page images (hvd.32044094195567, PD-US,
  no restriction), quotes the Ministry of Public Works notice in the
  Official Journal No. 94, 22 August 1900, adopting 30th-meridian
  ("East Europe") time on and after 1 September 1900, Abbassia
  Observatory signal. ENCODED as provenance: the 7 Egypt cities'
  1900 correction + no-op rows (mop-up-186, via the Nature 1900
  summary) are re-sourced to Lyons with an addendum superseding the
  "unlocated" sentence; certainty stays probable (the notice states a
  date, not an hour -- midnight remains inferred). Lyons also records
  pre-1900 Cairo civil time 2h 5m 8.9s (7508.9s, matching the seed's
  7509s LMT row); T11 longitude-derived offset_before values are kept
  for global T11 consistency (t9b-m4-milne-cairo-lmt). Sudan: EET
  adopted except Suakin (local time until a June 1904 PROPOSAL --
  adoption unconfirmed; no suakin-sd city exists; no row).
- EGYPT 1946-56 NO-DST -- VALIDATED CLEAN NEGATIVES with positive
  controls: JPress/Palestine Post exact-phrase "summer time in Egypt"
  1946-56 = 0 hits (unfiltered: exactly 1 hit ever, 29 Sep 1943
  "EGYPT'S SUMMER TIME EXTENDED"); Delpher "zomertijd in Egypte"
  1946-56 = 0 hits (unfiltered: exactly 1 hit ever, Het Vaderland
  25 Mar 1942). Caveat: one NLI article (Untitled, Palestine Post
  17 Apr 1950) unread -- Turnstile would not clear. No rows.
- EGYPT 1904 -- archive.org full-text sweep of the 56-issue Oct-Dec
  1904 run (inventory corrected from 9, and from Pass B's 15):
  "standard time" 0 hits in 1904 (both hits are 1905), "time ball"
  0, time-"unification" 0. Clean negative; does not falsify the
  "without a law" claim. No rows.
- CEDEJ press archive (cedej.bibalex.org): open and searchable
  (1,795,000+ clips, 1950s-2017). "التوقيت الصيفي": 2 hits in 1984
  (4 Jul 1984, tying summer time's start to the fasting month;
  31 Mar 1984, summer working hours), 0 in 1983, 0 in 1989 -- but
  the article viewer would not load, so no text/date read: LEAD ONLY
  for the 1984 Ramadan break, not an encodable instant. Al-Ahram
  Digital Archive (East View): subscription-only, access status only.
- SUDAN RES. 352/2017: citation traced to article creation (rev
  1036095324, LunaEatsTuna, 29 Jul 2021), bare, never contained a
  URL -- sole attestation remains Wikipedia. Makuria confirmed
  statutes-only (makuria.legal; "82 laws, 6,857 articles, 309
  judgments"; no cabinet-resolutions category). TNA FO 867/43
  (1930-32, would hold the 1931 notice) and FO 867/104 (1970-71,
  would hold a 1971 DST order) pinned, neither digitised (Kew visit
  needed). Wayback wildcard CDX for suna-sd.net blocked (504/429) --
  retry later, not a clean negative. No rows.
- TUNISIA 1943: Retronews does NOT carry La Depeche tunisienne
  (absent from its 2,000+ title catalogue) -- double-flip unverifiable
  there. Pass C notes a new single-season tension (JORF-derived table
  shows one 1943 period, 29 Mar-4 Oct) -- decisive check is the March
  1943 decree in JORF Edition d'Alger via OldNews. No rows.
- COORDINATOR FLAGS: OCO "phantom summers" claims (tzdb 1976-81 and
  1985-87 seasons have no enabling instrument; 1988 season could not
  open until 17/18 May 1988) are flagged for independent verification
  against the manshurat PDFs before ANY deletion/correction rows are
  proposed -- OCO grades are internally inconsistent (README B vs
  EG.json A) and Zenodo-vs-live drift (25 vs 26 wrong moments). NOT
  encoded. Also: Pass C repeats the withdrawn "45-2732" number for
  the 5 Nov 1945 abrogating decree -- mop-up-50 already resolved it
  from the printed header as 45-2782; recorded here, not re-opened.
- EGYPT 1945: civil basis identified as Decree-Law 113/1945
  (manshurat node 72128, issued 4 Oct 1945, published 6 Oct 1945);
  the Council decision itself still unlocated. No rows.

Small towns: none -- no documented sub-zone divergence anywhere in
this chunk (Tunisia national decrees; Egypt national; Sudan national).

See hidden_files/mop191-summary.json, mop191-A/B/C-findings.json,
mop191-browser1-findings.json, mop191-browser2-findings.json.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, "data/cities.json")
zones_p = os.path.join(DB, "data/zones.json")
reg_p = os.path.join(DB, "sources/registry.json")

cities = json.load(open(cities_p))
zones = json.load(open(zones_p))
reg = json.load(open(reg_p))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
n_over_before = sum(len(v.get("overrides", [])) for k, v in cities.items()
                    if k != "_note")

assert "tunis-tn" in cities
assert cities["tunis-tn"]["default_zone"] == "Africa/Tunis"
EGYPT_CITIES = ["alexandria-eg", "aswan-eg", "cairo-eg", "giza-eg",
                "luxor-eg", "port-said-eg", "suez-eg"]
for k in EGYPT_CITIES:
    assert cities[k]["default_zone"] == "Africa/Cairo", k

# ================= New registry sources =================
NEW_SOURCES = {
    "src_jort_2005_1221": {
        "id": "src_jort_2005_1221",
        "title": "Décret n° 2005-1221 du 27 avril 2005, fixant l'heure "
                 "légale pour l'année 2005, Journal Officiel de la "
                 "République Tunisienne n° 34 du 29 avril 2005, p. 995",
        "url": "https://www.jort.tn/",
        "license": "Tunisian official gazette text (government edict); "
                   "retrieved via the independent jort.tn archive (not "
                   "affiliated with the Imprimerie Officielle; only the "
                   "Arabic text is authoritative).",
        "attribution": "Journal Officiel de la République Tunisienne, "
                       "Décret n° 2005-1221 du 27 avril 2005.",
        "note": "Mop-up-191 live-browser leg (2026-11-06): read firsthand "
                "from jort.tn full-text search ('heure légale', 11 "
                "issues). Operative text: legal time advanced one hour "
                "from Sunday 1 May 2005 at 0h local (Sat 30 Apr 23:00 "
                "UTC) to Friday 30 September at 1h local. The 2005 "
                "fall-back instant is 2005-09-29T23:00:00Z, one hour "
                "earlier than the seed's 2005-09-30T00:00:00Z -- the "
                "seed row is corrected on tunis-tn. The same leg "
                "retrieved Décret n° 2006-576 du 6 mars 2006 (JORT n° "
                "19 du 7 mars 2006, p. 475; standing DST rule, last "
                "Sun Mar 2h to last Sun Oct 3h -- all six 2006-2008 "
                "seed instants exact) and Décret n° 2009-647 du 13 "
                "mars 2009 (JORT n° 21 du 13 mars 2009, p. 749; "
                "abrogates arts. 2-3 of 2006-576 -- 2009 abolition "
                "gazetted; seed correctly has no 2009 rows). Those two "
                "decrees are documented here and in hidden_files/"
                "mop191-browser2-findings.json; they are not separate "
                "registry entries (zero-orphan-source convention).",
    },
    "src_lyons_civil_time_egypt_1908": {
        "id": "src_lyons_civil_time_egypt_1908",
        "title": "Captain H. G. Lyons, 'Civil Time in Egypt', The Cairo "
                 "Scientific Journal, vol. II (1908), pp. 50-55",
        "url": "https://babel.hathitrust.org/cgi/pt?id=hvd.32044094195567",
        "license": "Public domain in the United States (published 1908).",
        "attribution": "H. G. Lyons, 'Civil Time in Egypt', The Cairo "
                       "Scientific Journal vol. II (1908).",
        "note": "Mop-up-191 live-browser leg (2026-11-06): read firsthand "
                "from the HathiTrust page images (hvd.32044094195567, "
                "608 scans, Full View / Public Domain in the US; no "
                "access restriction encountered). Pp. 53-55 quote "
                "verbatim the Ministry of Public Works notice in the "
                "Official Journal No. 94, 22 August 1900, adopting "
                "30th-meridian time ('East Europe time') on and after "
                "1 September 1900, signal from Abbassia Observatory -- "
                "the 1900 instrument, previously unlocated (mop-up-186 "
                "had only the Nature 1900 summary). Also records "
                "pre-1900 Cairo civil time as 2h 5m 8.9s fast on GMT; "
                "Alexandria and Port Said used local time before 1900; "
                "the Sudan Government adopted EET except at Suakin "
                "(local time until a June 1904 proposal by the Governor "
                "of Suakin to adopt 30th-meridian time -- proposal "
                "only, adoption unconfirmed); Alexandria time ball "
                "since 1 Jan 1884 (Fort Kom el Nadura), Port Said since "
                "1 Oct 1897.",
    },
}
for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    reg[sid] = entry

# ================= Tunisia 2005 fall-back correction (tunis-tn) ==========
# Decree 2005-1221: return "vendredi 30 septembre à 1 heure" = 1:00 local
# DST (+2) = 2005-09-29T23:00:00Z. Seed has 2005-09-30T00:00:00Z (1h late).
# Correction precedes the seed instant, so the no-op at the seed instant
# carries the POST-correction offsets (3600->3600 CET->CET), per the
# Strasbourg/Paramaribo/Cayenne convention.
seed_tunis = {t["at_utc"]: t for t in zones["Africa/Tunis"]["transitions"]}
assert seed_tunis["2005-09-30T00:00:00Z"]["offset_before_s"] == 7200
assert seed_tunis["2005-09-30T00:00:00Z"]["offset_after_s"] == 3600
assert seed_tunis["2005-04-30T23:00:00Z"]["offset_after_s"] == 7200
assert "2005-09-29T23:00:00Z" not in seed_tunis

tunis_rows = [
    {
        "city": "tunis-tn",
        "at_utc": "2005-09-29T23:00:00Z",
        "offset_before_s": 7200,
        "offset_after_s": 3600,
        "abbr_before": "CEST",
        "abbr_after": "CET",
        "kind": "standard",
        "source": "src_jort_2005_1221",
        "certainty": "certain",
        "note": "Mop-up-191 (2026-11-06): Décret n° 2005-1221 du 27 avril "
                "2005, fixant l'heure légale pour l'année 2005 (JORT n° "
                "34 du 29 avril 2005, p. 995), read firsthand from the "
                "jort.tn archive: 'l'heure légale... sera avancée d'une "
                "heure du dimanche 1er mai à 0 heure (samedi 30 avril à "
                "23 heures en temps universel) au vendredi 30 septembre "
                "à 1 heure'. The fall-back is 1:00 local (CEST, +2) on "
                "Friday 30 September = 2005-09-29T23:00:00Z -- one hour "
                "earlier than the seed's 2005-09-30T00:00:00Z (see "
                "no-op row). Corrects the seed instant. The 2005 spring "
                "instant (2005-04-30T23:00:00Z) matches the seed "
                "exactly, no row. The 2006-2008 seasons are governed by "
                "the standing Décret n° 2006-576 du 6 mars 2006 (JORT "
                "n° 19 du 7 mars 2006, p. 475: DST last Sunday of March "
                "at 2h to last Sunday of October at 3h) -- all six seed "
                "instants match exactly; the 2009 abolition is Décret n° "
                "2009-647 du 13 mars 2009 (JORT n° 21 du 13 mars 2009, "
                "p. 749, abrogating arts. 2-3 of 2006-576) and the seed "
                "correctly has no 2009 rows. This corrects mop-up-190's "
                "'likely never gazetted' conclusion: the decrees were "
                "gazetted; the earlier pass searched the (unreachable) "
                "IORT site and press communiques only.",
    },
    {
        "city": "tunis-tn",
        "at_utc": "2005-09-30T00:00:00Z",
        "offset_before_s": 3600,
        "offset_after_s": 3600,
        "abbr_before": "CET",
        "abbr_after": "CET",
        "kind": "standard",
        "source": "src_jort_2005_1221",
        "certainty": "certain",
        "note": "No transition here: the 2005 fall-back happened at "
                "2005-09-29T23:00:00Z (preceding row), not at the seed's "
                "2005-09-30T00:00:00Z -- Décret n° 2005-1221 du 27 avril "
                "2005 (JORT n° 34 du 29 avril 2005, p. 995) sets the "
                "return at 1:00 local on 30 September.",
    },
]
ovs = cities["tunis-tn"]["overrides"]
for r in tunis_rows:
    assert all(o["at_utc"] != r["at_utc"] for o in ovs), r["at_utc"]
    ovs.append(r)
ovs.sort(key=lambda o: o["at_utc"])

# ================= Egypt 1900 re-source (7 cities x 2 rows) ==============
EGYPT_ADDENDUM_CORRECTION = (
    " [Mop-up-191 addendum, 2026-11-06: SUPERSEDES the 'unlocated' "
    "sentence above -- the notice is now located and read verbatim: "
    "Lyons, 'Civil Time in Egypt', The Cairo Scientific Journal vol. "
    "II (1908), pp. 53-55, quoting the Ministry of Public Works notice "
    "in the Official Journal No. 94, 22 August 1900 ('On and after 1st "
    "September 1900, Universal time will be adopted, and the time signal "
    "will be sent from Abbassia Observatory at the time of Mean Noon on "
    "the 30th meridian east of Greenwich, commonly known as East Europe "
    "time'). Row re-sourced from the Nature summary to Lyons; certainty "
    "stays probable -- the notice states a date, not an hour, so "
    "midnight remains the inferred reading. Lyons also records pre-1900 "
    "Cairo civil time as 2h 5m 8.9s fast on GMT (7508.9s, matching the "
    "seed's 7509s LMT row); the T11 longitude-derived offset_before is "
    "kept for global T11 consistency (see t9b-m4-milne-cairo-lmt).]"
)
EGYPT_ADDENDUM_NOOP = (
    " [Mop-up-191 addendum, 2026-11-06: the 1 Sep 1900 general adoption "
    "is now primary-located (Lyons 1908, quoting Official Journal No. "
    "94, 22 Aug 1900); row re-sourced from the Nature summary to Lyons. "
    "The 1 Oct instant is the Alexandria/Port Said harbour time-ball "
    "switch only.]"
)
n_resourced = 0
for k in EGYPT_CITIES:
    for o in cities[k]["overrides"]:
        if o["at_utc"] == "1900-08-31T21:54:51Z":
            assert o["source"] == "src_mop186_nature_1900", (k, o)
            assert o["offset_after_s"] == 7200, o
            o["source"] = "src_lyons_civil_time_egypt_1908"
            assert "remain unlocated" in o["note"], (k, o["note"][:120])
            o["note"] += EGYPT_ADDENDUM_CORRECTION
            n_resourced += 1
        elif o["at_utc"] == "1900-09-30T21:54:51Z":
            assert o["source"] == "src_mop186_nature_1900", (k, o)
            assert o["offset_before_s"] == 7200 and o["offset_after_s"] == 7200, o
            o["source"] = "src_lyons_civil_time_egypt_1908"
            o["note"] += EGYPT_ADDENDUM_NOOP
            n_resourced += 1
assert n_resourced == 14, n_resourced

# ================= Validation =================
for k, v in cities.items():
    if not isinstance(v, dict):
        continue
    ovs2 = v.get("overrides", [])
    ats = [o["at_utc"] for o in ovs2]
    assert len(ats) == len(set(ats)), (k, "duplicate at_utc")
    assert ats == sorted(ats), (k, "overrides not sorted")
    for o in ovs2:
        srcs = o["source"] if isinstance(o["source"], list) else [o["source"]]
        for s in srcs:
            assert s in reg, (k, o["at_utc"], s)
        assert o["certainty"] in ("certain", "probable", "estimated",
                                  "disputed"), o
        assert o["kind"] in ("lmt", "standard", "dst", "double_dst", "war",
                             "decree", "admin"), o


def merged_chain(zone_name, city):
    merged = {}
    for t in zones[zone_name]["transitions"]:
        merged[t["at_utc"]] = dict(t)
    for o in city["overrides"]:
        merged[o["at_utc"]] = dict(o)
    rows_sorted = [merged[k] for k in sorted(merged)]
    prev = None
    for r in rows_sorted:
        if prev is not None:
            assert r["at_utc"] > prev["at_utc"], r
            assert r["offset_before_s"] == prev["offset_after_s"], (
                r["at_utc"], r["offset_before_s"], prev["offset_after_s"])
        prev = r
    return len(rows_sorted)


chain_tunis = merged_chain("Africa/Tunis", cities["tunis-tn"])
for k in EGYPT_CITIES:
    merged_chain("Africa/Cairo", cities[k])

with open(cities_p, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=1)
with open(reg_p, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=1)

# Re-verify on disk.
cities2 = json.load(open(cities_p))
reg2 = json.load(open(reg_p))
assert len(cities2) == n_keys_before, (len(cities2), n_keys_before)
assert sum(1 for v in cities2.values() if isinstance(v, dict)) == n_cities_before
assert len(reg2) == n_reg_before + 2, len(reg2)
for sid in NEW_SOURCES:
    assert sid in reg2, sid
n_over = sum(len(v.get("overrides", [])) for k, v in cities2.items()
             if k != "_note")
assert n_over == n_over_before + 2, (n_over, n_over_before)
assert len(cities2["tunis-tn"]["overrides"]) == 5
print("mop-up-191 encode OK: 2 new rows (tunis-tn) + 14 re-sourced "
      "(Egypt 1900); cities %d; sources %d (+2); overrides %d; Tunis "
      "merged chain %d rows"
      % (len(cities2), len(reg2), n_over, chain_tunis))

# Regenerate ATTRIBUTIONS.md (attributions only -- no zone recompile).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
