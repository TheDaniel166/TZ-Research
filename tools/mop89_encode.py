"""Mop-up-89 (eighty-ninth small-town/uncertainty gap-filling chunk;
t9b-m4-tunisia-1945-end follow-up) via text research + 1 live-browser
session on the BNT site, all primary/PD/facts-only (secondary compilations
used as leads only, not ingested).

OUTCOME — HONEST NEGATIVE on the Tunisian instrument, 0 new rows, 1 note
correction. The mop-up-85 "next route" (Arabic al-Ra'id al-Rasmi al-Tunisi
September 1945 numbers "digitised 1860-1951 via BNT") is KILLED as a
digital route:

- BNT's digitised-press portal is Khaldouniya Numérique
  (https://www.bibliotheque.nat.tn/KHNU/). Its Journal Officiel Tunisien
  record (ISSN 2961-6662, "Consultable en ligne",
  .../KHNU/doc/SYRACUSE/6824706/journal-officiel-tunisien) carries the
  bibliographic publication range 1883-1956 BUT states "Dates de
  publication: 1883-1887 (5 années disponibles - 265 numéros)": 1883: 50,
  1884: 55, 1885: 54, 1886: 53, 1887: 53. No year after 1887 is offered.
- KHNU searches for "Journal officiel tunisien 1945" and for the Arabic
  "الرائد الرسمي التونسي" both return "Aucun résultat." (The BNT record
  uses the shorter variant title "الرّائد التونسي".)
- CORRECTION to mop-up-85 / src_mop85_archontology_tn: the archontology
  listing's "1860-1951 via www.bnt.nat.tn" conflates catalogue coverage
  with digitised availability. It must not be cited as digitisation
  coverage. (Same 1887 digitisation boundary as Gallica's JOT run.)
- The September 1945 Tunisian promulgation instrument is therefore still
  unlocated. The seed hour (1945-09-15T22:00:00Z = 16 Sep 00:00 local)
  stays Shanks-tradition; the mop-up-85 disputed annotation row on
  tunis-tn is kept unchanged in values, with this addendum appended to
  its note. No Tunis hour change is encoded: without a Tunisian
  instrument, neither the Paris 03:00 hour nor the Algiers 01:00 hour
  can be imposed on Tunis.

Remaining routes (paper, not digital): BNT Catalogue Général physical
record for the French edition (ISSN 0330-7921,
.../CATG/doc/SYRACUSE/1150587/journal-officiel-tunisien) shows no usable
1945 holdings list — check in person / by enquiry (Salle des
Périodiques, Bd du 9 Avril 1938 Bab Mnara, 1008 Tunis; Salle des
Périodiques 8h30-15h30); ANT Tunis complete-JOT physical collection
(online catalogue, reading room, 5-scan limit); Tunis press 15-17 Sep
1945 via the BNT reading room. Note: https://bnt.nat.tn/ gives a browser
privacy error; the working domain is www.bibliotheque.nat.tn.

PENDING at merge time: a live-browser Légifrance check for décret
n° 45-1819 (14 août 1945) Arts. 1-2 verbatim + territorial-application
clause was still working (it had reached the decree page, titled
"HEURE D'HIVER EN 1945 - RETARD D'1 H. LE 16 SEPTEMBRE 1945", but was
looping on a Cloudflare bot check for the 45-2782 search). Its result,
if any, belongs in a later chunk; nothing from it is encoded here.
45-2782 itself is already registered (src_fr_decret_1945_11_05): it
abrogates only Art. 2 of the 14 Aug 1945 decree (the planned 18 Nov
1945 second step), not the 16 Sep fall-back.
"""

import json
import os
import sys

DB = os.path.expanduser(
    "~/workspace/goals/mit-licensed-timezone-history-database/db")


def load(rel):
    with open(os.path.join(DB, rel), encoding="utf-8") as f:
        return json.load(f)


def dump(rel, obj):
    with open(os.path.join(DB, rel), "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)
        f.write("\n")


cities = load("data/cities.json")
reg = load("sources/registry.json")
zones = load("data/zones.json")

before_cities = sum(1 for k in cities if not k.startswith("_"))
print("cities before:", before_cities)
assert before_cities == 808, before_cities

tunis = cities["tunis-tn"]
assert len(tunis["overrides"]) == 1
row = tunis["overrides"][0]
assert row["at_utc"] == "1945-09-15T22:00:00Z"
assert row["offset_before_s"] == 7200 and row["offset_after_s"] == 3600

ADDENDUM = (
    "\n\n[Mop-up-89 addendum, 2026-10-24: the BNT digital route is KILLED. "
    "BNT Khaldouniya Numérique (https://www.bibliotheque.nat.tn/KHNU/) "
    "holds the Journal Officiel Tunisien digitised only for 1883-1887 "
    "(265 numéros; record ISSN 2961-6662, "
    ".../KHNU/doc/SYRACUSE/6824706/journal-officiel-tunisien) although "
    "its bibliographic range reads 1883-1956; KHNU searches for "
    "'Journal officiel tunisien 1945' and for Arabic "
    "'الرائد الرسمي التونسي' return 'Aucun résultat.' The mop-up-85 "
    "premise that the Arabic Ra'id is 'digitised 1860-1951 via BNT' "
    "(src_mop85_archontology_tn, from the archontology listing) "
    "conflates catalogue coverage with digitised availability and is "
    "WITHDRAWN as a digitisation claim. The September 1945 Tunisian "
    "promulgation instrument remains unlocated; this annotation row "
    "stands unchanged. Remaining routes are paper: BNT Catalogue "
    "Général French-edition physical record (ISSN 0330-7921, "
    ".../CATG/doc/SYRACUSE/1150587/journal-officiel-tunisien; no 1945 "
    "holdings list displayed — enquire in person, Salle des "
    "Périodiques, Bd du 9 Avril 1938 Bab Mnara, 1008 Tunis), the ANT "
    "Tunis complete-JOT physical collection, and Tunis press 15-17 Sep "
    "1945 via the BNT reading room. A Légifrance check of décret "
    "45-1819's text/scope was still pending at merge time and is NOT "
    "encoded here.]"
)
assert "Mop-up-89 addendum" not in row["note"]
row["note"] = row["note"] + ADDENDUM
# source stays src_webastro_cantalien_heure_ete (the row's origin); the
# new BNT source is cited in the addendum prose, as negative evidence.

NEW_SOURCES = {
    "src_mop89_bnt_khnu_jot": {
        "title": "Bibliothèque nationale de Tunisie, Khaldouniya Numérique: "
                 "Journal Officiel Tunisien [Reproduction numérique] = "
                 "الرّائد التونسي (ISSN 2961-6662) — digitised run 1883-1887",
        "url": "https://www.bibliotheque.nat.tn/KHNU/doc/SYRACUSE/6824706/journal-officiel-tunisien",
        "license": "BNT digitised official gazette (Tunisian official publication; "
                   "edict of government); BNT site terms unverified — "
                   "record/negative evidence only",
        "attribution": "Bibliothèque nationale de Tunisie.",
        "note": "Mop-up-89, live-browser read 2026-10-24: record states "
                "bibliographic range 1883-1956 but 'Dates de publication: "
                "1883-1887 (5 années disponibles - 265 numéros)'; viewer "
                "offers 1883: 50, 1884: 55, 1885: 54, 1886: 53, 1887: 53 "
                "numéros and nothing later. KHNU searches 'Journal "
                "officiel tunisien 1945' and Arabic 'الرائد الرسمي "
                "التونسي' return 'Aucun résultat.' Used here ONLY as "
                "negative evidence that no September 1945 JOT issue is "
                "digitised at BNT. Companion physical record: Catalogue "
                "Général French edition, ISSN 0330-7921, "
                ".../CATG/doc/SYRACUSE/1150587/journal-officiel-tunisien "
                "(no 1945 holdings list displayed).",
    },
}
for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    entry["id"] = sid
    reg[sid] = entry

# Correct the mop-up-85 archontology note (append, do not rewrite history).
arch = reg["src_mop85_archontology_tn"]
assert "Mop-up-89 correction" not in arch["note"]
arch["note"] = arch["note"] + (
    " CORRECTION (mop-up-89, live-browser KHNU read 2026-10-24): the "
    "'web site coverage 1860-1951 via www.bnt.nat.tn' clause is "
    "WITHDRAWN as a digitisation claim — KHNU's digitised Journal "
    "Officiel Tunisien run is 1883-1887 only (265 numéros); 1860-1951 "
    "at most describes catalogue/bibliographic coverage. See "
    "src_mop89_bnt_khnu_jot. The September 1945 numbers are still "
    "unread; the next route is paper (BNT reading room / ANT), not "
    "another BNT digital search."
)

dump("sources/registry.json", reg)
dump("data/cities.json", cities)

cities2 = load("data/cities.json")
after_cities = sum(1 for k in cities2 if not k.startswith("_"))
print("cities before/after:", before_cities, after_cities)
assert after_cities == before_cities, "CITY COUNT CHANGED"
assert len(cities2["tunis-tn"]["overrides"]) == 1
# Merged-chain spot check for tunis-tn: overrides REPLACE seed rows at
# the same instant (the annotation restates the seed row, so the seed
# row at 1945-09-15T22:00:00Z is superseded, not chained after).
seed_rows = zones["Africa/Tunis"]["transitions"]
override_instants = {r["at_utc"] for r in cities2["tunis-tn"]["overrides"]}
seed_kept = [r for r in seed_rows if r["at_utc"] not in override_instants]
merged = sorted(seed_kept + cities2["tunis-tn"]["overrides"],
                key=lambda r: r["at_utc"])
off = None
for r in merged:
    if r["at_utc"] == "-9999-01-01T00:00:00Z":
        continue
    if off is not None and r["offset_before_s"] != off:
        raise AssertionError("chain break at %s" % r["at_utc"])
    off = r["offset_after_s"]
print("tunis merged chain: OK (annotation restates seed instant)")

sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
print("sources now:", len(load("sources/registry.json")))

entry = """## [0.130.0] - 2026-10-24

Mop-up-89 (eighty-ninth small-town/uncertainty gap-filling chunk; t9b-m4-tunisia-1945-end follow-up) via text research + 1 live-browser session on the BNT site, all primary/PD/facts-only (secondary compilations as leads only). 808 cities (+0), 1477 sources (+1), 0 new rows, 1 note correction, validate 13/13, 0 merged-chain breaks. HONEST NEGATIVE + PREMISE CORRECTION: the mop-up-85 "next route" — Arabic al-Ra'id September 1945 numbers "digitised 1860-1951 via BNT" — is KILLED as a digital route. BNT Khaldouniya Numérique (bibliotheque.nat.tn/KHNU) holds the Journal Officiel Tunisien digitised only for 1883-1887 (265 numéros; record ISSN 2961-6662) although its bibliographic range reads 1883-1956; KHNU searches for "Journal officiel tunisien 1945" and for Arabic "الرائد الرسمي التونسي" return "Aucun résultat" (the BNT record uses the shorter variant title "الرّائد التونسي"). The archontology listing's "1860-1951 via bnt.nat.tn" (src_mop85_archontology_tn) conflated catalogue coverage with digitised availability and is WITHDRAWN as a digitisation claim (same 1887 boundary as Gallica's JOT run). The September 1945 Tunisian promulgation instrument remains unlocated; the seed hour (1945-09-15T22:00:00Z = 16 Sep 00:00 local) stays Shanks-tradition and the mop-up-85 disputed annotation row on tunis-tn stands unchanged in values, with this addendum appended (its source stays the webastro lead; the new BNT source is cited in the note as negative evidence). Remaining routes are paper: BNT Catalogue Général French-edition physical record (ISSN 0330-7921; no 1945 holdings list displayed — enquire in person, Salle des Périodiques, Bd du 9 Avril 1938 Bab Mnara, 1008 Tunis), the ANT Tunis complete-JOT physical collection, Tunis press 15-17 Sep 1945 via the BNT reading room. PENDING at merge (not encoded): a live-browser Légifrance check of décret 45-1819's text/scope, still working past a Cloudflare bot check at merge time; 45-2782 is already registered (it abrogates only Art. 2 of the 14 Aug 1945 decree, not the 16 Sep fall-back). Findings: hidden_files/mop89-findings.md, mop89-summary.json; encoder: tools/mop89_encode.py. Bank item t9b-m4-tunisia-1945-end stays OPEN (paper routes only).

"""
with open(os.path.join(DB, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.130.0 prepended")
print("OK")
