#!/usr/bin/env python3
"""mop53_encode.py - mop-up-53 (t10b-16 + t10b-4): New Caledonia / New Hebrides
1912 +11:00 adoption -- PRIMARY RECOVERY.

The live-browser RetroNews session FOUND the instrument both bank items were
after:

  No 28 -- ARRETE fixant la determination de l'heure legale en
  Nouvelle-Caledonie pour la mettre en concordance avec le systeme universel
  des fuseaux horaires. (Du 10 janvier 1912.)
  Signed: 'Noumea, le 10 janvier 1912. Jules RICHARD.'
  Issued by: 'NOUS GOUVERNEUR DE LA NOUVELLE-CALEDONIE ET DEPENDANCES,
  CHEVALIER DE LA LEGION D'HONNEUR'.
  Vises: decret du 12 decembre 1874; loi du 9 mars 1911 portant modification
  de l'heure legale francaise; circulaire no 780 du 24 mars 1911 du Ministre
  des Colonies.
  Article unique (verbatim): 'A partir du 13 janvier 1912 l'heure legale en
  Nouvelle-Caledonie, aux Iles Loyalty et aux Nouvelles-Hebrides sera l'heure
  legale de la France avancee de onze heures.'
  Published: Journal officiel de la Nouvelle-Caledonie et dependances, issue
  dated 15 January 1912 on the masthead (RetroNews indexes it as
  '14 janvier 1912'), printed p. 31 (viewer p. 7/18); sommaire entry:
  '10 janvier 1912. -- Arrete fixant la determination de l'heure legale en
  Nouvelle-Caledonie ... 31'. Page images freely viewable, no login
  (in-document OCR search is subscriber-only; not used).
  RetroNews permalink:
  https://www.retronews.fr/journal/journal-officiel-de-la-nouvelle-caledonie-et-dependances/14-janvier-1912/7/1d1cb0e7-a4a9-481f-bda4-4313a2acb785

Consequences:
- t10b-16 CLOSED: the NC governor's arrete is identified (No 28, 10 Jan 1912,
  Jules Richard), effective 'a partir du 13 janvier 1912'. No hour of day is
  stated, so the instant is inferred as local midnight -- the seed instants
  (1912-01-12T12:54:12Z NC = local midnight 13 Jan at LMT +11:05:50) are EXACT
  at that convention. Certainty probable (primary source, hour inferred).
  Signatory question answered: Jules Richard, governor in office Jan 1912.
- t10b-4 RESOLVED: the arrete directly extends +11 'aux Nouvelles-Hebrides',
  so no separate French-side NH implementing arrete was needed -- none found
  in the 15 Jan, 1 Feb, or 15 Feb 1912 JONC issues (sommaires checked; only
  unrelated NH items). The joint-vs-parallel question is answered for the
  French administration; a possible British-side King's Regulation remains an
  open lead but is not needed for the legal-time model. Seed Efate instant
  1912-01-12T12:46:44Z (= local midnight 13 Jan 1912 at Vila LMT +11:13:16)
  stands EXACT.
- Jan-12 vs Jan-13 framing RESOLVED: horlogeparlante's 'Fri 12 Jan 1912 23:54
  GMT+11' is the seed instant in the after-offset frame (secondary lead only,
  not ingested).
- 2017-292 check: metropolitan decret (6 Mar 2017), different instrument type
  from the 1912 colonial arrete -- recorded, not encoded.
- CIRCULAR-NUMBER DISCREPANCY (honest, unresolved): the JONC arrete's vises
  cite 'circulaire no 780 du 24 mars 1911', while Djibouti arrete n. 349
  (official e-gazette, new PD source src_mop53_djibouti_ejo_349) cites
  'circulaire ministerielle du 24 mars 1911, No 1780'. Same date, different
  number -- one of the two prints carries a typo. Recorded in both source
  notes; NOT resolved.

Data changes (in-place re-sourcing of the T11 synthetic rows; instants and
offsets unchanged):
- noumea-nc, bourail-nc, poindimie-nc, lifou-nc: 1912-01-12T12:54:12Z row
  estimated -> probable, source src_mop53_jonc_1912_no28, note rewritten.
- luganville-vu: 1912-01-12T12:46:44Z row estimated -> probable, source
  src_mop53_jonc_1912_no28 (arreté covers the NH), note rewritten.
- port-vila-vu: 0 overrides; inherits the zone's verified seed row -- no
  change (mop-up-52 Belgium pattern).
- src_t10b_nc_circ1911 note: appends the 780/1780 attestation discrepancy.

Read-modify-write on the on-disk files. Never reconstructs from scratch.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB_DIR = os.path.dirname(HERE)
CITIES = os.path.join(DB_DIR, "data", "cities.json")
REG = os.path.join(DB_DIR, "sources", "registry.json")

NC_1912_INSTANT = "1912-01-12T12:54:12Z"
VU_1912_INSTANT = "1912-01-12T12:46:44Z"
NC_CITIES = ["noumea-nc", "bourail-nc", "poindimie-nc", "lifou-nc"]
VU_CITIES = ["luganville-vu"]
ARRETE_SRC = "src_mop53_jonc_1912_no28"

NEW_SOURCES = {
    ARRETE_SRC: {
        "title": "Journal officiel de la Nouvelle-Caledonie et dependances, 15 janvier 1912, p. 31 -- Arrete No 28 du 10 janvier 1912 fixant la determination de l'heure legale en Nouvelle-Caledonie",
        "url": "https://www.retronews.fr/journal/journal-officiel-de-la-nouvelle-caledonie-et-dependances/14-janvier-1912/7/1d1cb0e7-a4a9-481f-bda4-4313a2acb785",
        "license": "Public domain (1912 French colonial official gazette; edict of government; copyright expired)",
        "note": ("Page image read directly 2026-10-20 via BnF RetroNews (freely viewable, no login; "
                 "RetroNews indexes the issue as '14 janvier 1912', masthead date 15 January 1912; printed p. 31, "
                 "viewer p. 7/18; sommaire: '10 janvier 1912. -- Arrete fixant la determination de l'heure legale "
                 "en Nouvelle-Caledonie pour la mettre en concordance avec le systeme universel des fuseaux "
                 "horaires... 31'). Full title: 'No 28. -- ARRETE fixant la determination de l'heure legale en "
                 "Nouvelle-Caledonie pour la mettre en concordance avec le systeme universel des fuseaux horaires. "
                 "(Du 10 janvier 1912).' Issued by 'NOUS GOUVERNEUR DE LA NOUVELLE-CALEDONIE ET DEPENDANCES, "
                 "CHEVALIER DE LA LEGION D'HONNEUR', signed 'Noumea, le 10 janvier 1912. Jules RICHARD.' Vises: "
                 "decret du 12 decembre 1874; loi du 9 mars 1911 portant modification de l'heure legale francaise; "
                 "'circulaire no 780 du 24 mars 1911 du Ministre des Colonies'. Article unique (verbatim): "
                 "'A partir du 13 janvier 1912 l'heure legale en Nouvelle-Caledonie, aux Iles Loyalty et aux "
                 "Nouvelles-Hebrides sera l'heure legale de la France avancee de onze heures.' Effective date "
                 "13 January 1912; NO hour of day stated -- instant modeled as local midnight (seed-arithmetically "
                 "exact), certainty probable. Scope note: the arrete directly extends +11 to the New Hebrides, so "
                 "no separate French-side NH implementing arrete was needed (15 Jan / 1 Feb / 15 Feb 1912 JONC "
                 "sommaires checked, no NH time act). RetroNews 1907-1911 JONC coverage gap: no Dec 1911 issues "
                 "exist in that collection (jumps 28 Dec 1906 -> Jan 1912), so no foreshadowing notice recoverable "
                 "there. (mop-up-53; closes t10b-16, resolves t10b-4)"),
    },
    "src_mop53_djibouti_ejo_349": {
        "title": "eJO (Journal officiel electronique de Djibouti) -- Arrete n. 349 determinant l'indication journaliere de l'heure legale",
        "url": "https://www.journalofficiel.dj/texte-juridique/arrete-n-349-determinant-lindication-journaliere-de-lheure-legale/",
        "license": "Public domain (official government gazette; edict of government; facts extracted only, no prose copied)",
        "note": ("Read directly 2026-10-20 (mop-up-53). The arrete's visas cite 'la circulaire ministerielle du "
                 "24 mars 1911, No 1780, au sujet de l'application de cette mesure a la Cote Francaise des Somalis' "
                 "-- confirming the per-colony local-arrete mechanism behind the 1911 metropolitan circular "
                 "(Djibouti made its own arrete local, 29 June 1911). DISCREPANCY: the JONC arrete No 28 (10 Jan "
                 "1912) cites the same-dated circular as 'no 780'. One of the two prints carries a typo; "
                 "unresolved. One short visa quoted as research evidence; no statutory prose reproduced."),
    },
}

CIRC1911_NOTE_ADD = (" 2026-10-20 (mop-up-53): the circular's number is attested as 'no 780' in the vises of JONC "
    "arrete No 28 (10 Jan 1912) and as 'No 1780' in the vises of Djibouti arrete n. 349 (official e-gazette) -- "
    "same date (24 March 1911), conflicting numbers; one print carries a typo, unresolved. See "
    "src_mop53_jonc_1912_no28 and src_mop53_djibouti_ejo_349.")

NC_ROW_NOTE = ("Primary: arrete No 28 du Gouverneur de la Nouvelle-Caledonie et dependances, signe a Noumea le "
    "10 janvier 1912 par Jules Richard (JONC 15 janvier 1912, p. 31; src_mop53_jonc_1912_no28). Article unique: "
    "'A partir du 13 janvier 1912 l'heure legale en Nouvelle-Caledonie, aux Iles Loyalty et aux Nouvelles-Hebrides "
    "sera l'heure legale de la France avancee de onze heures.' No hour of day stated -- instant modeled as local "
    "midnight 13 Jan 1912, which is exactly the seed instant (certainty probable). Vises: decret du 12 decembre "
    "1874; loi du 9 mars 1911; circulaire no 780 du 24 mars 1911 (number conflicts with Djibouti arrete n. 349's "
    "'No 1780' -- one print has a typo, unresolved). Replaces the T11 longitude-derived estimated row at the "
    "identical instant; per-city LMT before-offset retained. (mop-up-53; closes t10b-16)")

VU_ROW_NOTE = ("Primary: arrete No 28 du Gouverneur de la Nouvelle-Caledonie et dependances, 10 janvier 1912, "
    "Jules Richard (JONC 15 janvier 1912, p. 31; src_mop53_jonc_1912_no28) -- its Article unique extends +11 "
    "directly 'aux Nouvelles-Hebrides', so no separate French-side NH implementing arrete was needed (15 Jan / "
    "1 Feb / 15 Feb 1912 JONC sommaires checked, none found). This resolves t10b-4 for the French administration; "
    "a possible British-side King's Regulation remains an open lead but is not needed for the legal-time model. "
    "Effective 13 Jan 1912, no hour stated -- instant modeled as local midnight, exactly the seed instant "
    "1912-01-12T12:46:44Z (= midnight 13 Jan at Luganville LMT +11:08:40; certainty probable). Replaces the T11 "
    "longitude-derived estimated row at the identical instant; per-city LMT before-offset retained. (mop-up-53)")


def resource(cities, key, instant, note):
    ov = cities[key]["overrides"]
    hits = [r for r in ov if r.get("at_utc") == instant]
    assert len(hits) == 1, "expected exactly one %s row on %s, got %d" % (instant, key, len(hits))
    r = hits[0]
    assert r["certainty"] == "estimated" and r["source"] == "src_t11_lmt_longitude", \
        "unexpected pre-state on %s: %s / %s" % (key, r["certainty"], r["source"])
    r["source"] = ARRETE_SRC
    r["certainty"] = "probable"
    r["note"] = note


def main():
    with open(CITIES, encoding="utf-8") as f:
        cities = json.load(f)
    with open(REG, encoding="utf-8") as f:
        reg = json.load(f)

    before_city_count = len(cities)
    before_src_count = len(reg)

    for sid, sentry in NEW_SOURCES.items():
        if sid in reg:
            raise SystemExit("registry id already exists: %s" % sid)
        reg[sid] = sentry

    reg["src_t10b_nc_circ1911"]["note"] = reg["src_t10b_nc_circ1911"].get("note", "") + CIRC1911_NOTE_ADD

    for ck in NC_CITIES:
        assert ck in cities, "missing city %s" % ck
        resource(cities, ck, NC_1912_INSTANT, NC_ROW_NOTE)
    for ck in VU_CITIES:
        assert ck in cities, "missing city %s" % ck
        resource(cities, ck, VU_1912_INSTANT, VU_ROW_NOTE)

    after_city_count = len(cities)
    if after_city_count != before_city_count:
        raise SystemExit("CITY COUNT CHANGED: %d -> %d" % (before_city_count, after_city_count))

    with open(CITIES, "w", encoding="utf-8") as f:
        json.dump(cities, f, ensure_ascii=False, indent=2)
        f.write("\n")
    with open(REG, "w", encoding="utf-8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print("cities: %d (unchanged); rows re-sourced: %d; sources added: %d (reg %d -> %d)"
          % (after_city_count, len(NC_CITIES) + len(VU_CITIES), len(NEW_SOURCES), before_src_count, len(reg)))

    # regenerate ATTRIBUTIONS.md
    sys.path.insert(0, os.path.join(DB_DIR, "tools"))
    from compile_tzdata import regenerate_attributions
    regenerate_attributions(DB_DIR)
    print("ATTRIBUTIONS.md regenerated")

    # validate
    import subprocess
    r = subprocess.run([sys.executable, os.path.join(DB_DIR, "tools", "validate.py")],
                       capture_output=True, text=True, cwd=DB_DIR)
    print(r.stdout[-600:])
    if r.returncode != 0:
        print(r.stderr[-600:])
        raise SystemExit(r.returncode)
    print("validate exit", r.returncode)


if __name__ == "__main__":
    main()
