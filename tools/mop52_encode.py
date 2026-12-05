#!/usr/bin/env python3
"""mop52_encode.py - mop-up-52 (m29-belgium-moniteur): Belgium 1919-1939 DST
primary recovery.

What was found:
- 1919 spring + fall decrees VERBATIM from HathiTrust full-view Moniteur belge
  scans (live browser; no login/paywall): AR du 26 fevrier 1919 (MB 27 Feb
  1919, p. 699; HathiTrust uc1.c2626780 scan #407): "Dans la nuit du 1er au 2
  mars 1919, a 23 heures, l'heure legale sera avancee de 60 minutes." -> seed
  1919-03-01T23:00Z EXACT. AR du 20 septembre 1919 (MB 22-23 Sept 1919, p.
  4855; HathiTrust uc1.c2626783 scan #1883): "Dans la nuit du 4 au 5 octobre
  1919, a 24 heures, l'heure legale sera retardee de 60 minutes." -> seed
  1919-10-04T23:00Z EXACT (24h local on Oct 4 = 23:00Z). The 1919 spring
  decree cites "l'arrete-loi du 4 mars 1918" as legal basis - that resolves
  the bank's '1919 enabling instrument unlocated' question at facts level.
- 1922 spring + fall decrees VERBATIM (same route): AR du 28 fevrier 1922
  (MB 8 Mar 1922, p. 2038; HathiTrust uc1.c2627080): "Dans la nuit du 25 au 26
  mars 1922, a 23 heures, l'heure legale sera avancee de soixante minutes."
  -> 1922-03-25T23:00Z EXACT. AR du 1er octobre 1922 (MB 2-3 Oct 1922,
  N. 275-276, p. 6913; HathiTrust uc1.c2627085): "Dans la nuit du 7 au 8
  octobre 1922, a 24 heures, l'heure legale sera retardee de 60 minutes."
  -> 1922-10-07T23:00Z EXACT. Both cite "Vu la loi du 7 fevrier 1920"; the
  fall decree cites "Revu Notre arrete du 28 fevrier 1922".
- Legal genealogy (research subagent, facts-only): Loi du 7 fevrier 1920
  (MB 8 Feb 1920) "portant modification a la loi du 29 avril 1892 fixant
  l'heure legale en Belgique" - the enabling act for ALL annual DST arretes
  1920-1939 (cites "dans des circonstances speciales"); primary-verified via
  three independent official citations (rapport au Roi preceding AR
  19/12/2001; preamble of AR 12/12/1997; expose des motifs DOC 53 3255/001).
- All 42 seed instants 1919-1939 EXACT (0 corrections): confirmed against the
  Royal Observatory of Belgium official table, which is now registered as a
  facts-cited source.
- 1921 decrees NOT locatable: the HathiTrust catalog record holds no volumes
  covering Jan-Oct 1921 (only Nov-Dec 1921; in-volume "heure legale" search
  negative). 1920 and 1923-1939 annual arretes unlocated; Moniteur belge only
  freely online from July 1997. Remaining routes: KBR BelgicaPress (MyKBR
  scientific account needed - user approval), lachambre.be DPS travaux of the
  1920 law, Google Books pre-1930 MB volumes.
- AR du 15 septembre 1928 (nl.wikipedia, CC BY-SA research-lead only): identity
  lead behind the autumn-1928 23:00Z->02:00Z hour-convention change; text
  unlocated, NOT ingested.

Data consequence: 0 rows changed - the seed instants are all exact, so no
city-level divergence rows exist for this era. This is a verification +
source-registration chunk (mop-up-50 pattern). Small towns: none - national
decrees, no sub-zone divergences found.

Read-modify-write on the on-disk files. Never reconstructs from scratch.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB_DIR = os.path.dirname(HERE)
CITIES = os.path.join(DB_DIR, "data", "cities.json")
REG = os.path.join(DB_DIR, "sources", "registry.json")

NEW_SOURCES = {
    "src_mop52_mb_1919_26feb": {
        "title": "Arrêté royal du 26 février 1919 (Moniteur belge, 27 février 1919, p. 699)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uc1.c2626780",
        "license": "public-domain",
        "attribution": "Moniteur belge (official government gazette; edict of government)",
        "note": "Verbatim text read from HathiTrust full-view scan (item uc1.c2626780, 'Moniteur belge. Belgisch staatsblad 1919:1', scan #407; no login/paywall) 2026-10-20 (mop-up-52). Art. 1er: 'Dans la nuit du 1er au 2 mars 1919, à 23 heures, l'heure légale sera avancée de 60 minutes.' Signed Brussels by King Albert, proposal of the Minister of the Interior, countersigned CH. DE BROQUEVILLE; cites the arrêté-loi du 4 mars 1918 as legal basis. Confirms seed 1919-03-01T23:00Z EXACT (certain). Quarterly index (p. 1873, scan #27): 'Heure légale. - Avance de 60 minutes dans la nuit du 1er au 2 mars 1919. Arrêté royal du 26 février 1919, 699.' No printed instrument number (identified by date only); gazette working term is 'heure légale', not 'heure d'été'.",
    },
    "src_mop52_mb_1919_20sep": {
        "title": "Arrêté royal du 20 septembre 1919 (Moniteur belge, 22-23 septembre 1919, p. 4855)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uc1.c2626783",
        "license": "public-domain",
        "attribution": "Moniteur belge (official government gazette; edict of government)",
        "note": "Verbatim text read from HathiTrust full-view scan (item uc1.c2626783, 'Moniteur belge. Belgisch staatsblad 1919:3', scan #1883) 2026-10-20 (mop-up-52). Preamble: 'Revu Notre arrêté du 26 février 1919'. Art. 1er: 'Dans la nuit du 4 au 5 octobre 1919, à 24 heures, l'heure légale sera retardée de 60 minutes.' 24h local on 4 Oct = 23:00Z -> seed 1919-10-04T23:00Z EXACT (certain). No printed instrument number.",
    },
    "src_mop52_mb_1922_28feb": {
        "title": "Arrêté royal du 28 février 1922 (Moniteur belge, 8 mars 1922, p. 2038)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uc1.c2627080",
        "license": "public-domain",
        "attribution": "Moniteur belge (official government gazette; edict of government)",
        "note": "Verbatim text read from HathiTrust full-view scan (item uc1.c2627080, 'Moniteur belge. Belgisch staatsblad 1922:3') 2026-10-20 (mop-up-52). Signed 'ALBERT, Roi des Belges', countersigned 'Par le Roi: Le Ministre de l'Intérieur et de l'Hygiène, PAUL BERRYER'; cites 'Vu la loi du 7 février 1920'. Art. 1er: 'Dans la nuit du 25 au 26 mars 1922, à 23 heures, l'heure légale sera avancée de soixante minutes.' -> seed 1922-03-25T23:00Z EXACT (certain). Printed p. 2038 (HathiTrust scan label misreads 2058).",
    },
    "src_mop52_mb_1922_01oct": {
        "title": "Arrêté royal du 1er octobre 1922 (Moniteur belge, 2-3 octobre 1922, N° 275-276, p. 6913)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uc1.c2627085",
        "license": "public-domain",
        "attribution": "Moniteur belge (official government gazette; edict of government)",
        "note": "Verbatim text read from HathiTrust full-view scan (item uc1.c2627085, 'Moniteur belge. Belgisch staatsblad 1922:8') 2026-10-20 (mop-up-52). Signed 'ALBERT, Roi des Belges', countersigned Paul Berryer, Ministre de l'Intérieur et de l'Hygiène; cites 'Vu la loi du 7 février 1920' and 'Revu Notre arrêté du 28 février 1922'. Art. 1er: 'Dans la nuit du 7 au 8 octobre 1922, à 24 heures, l'heure légale sera retardée de 60 minutes.' 24h local on 7 Oct = 23:00Z -> seed 1922-10-07T23:00Z EXACT (certain).",
    },
    "src_mop52_loi_1920_02_07": {
        "title": "Loi du 7 février 1920 portant modification à la loi du 29 avril 1892 fixant l'heure légale en Belgique (Moniteur belge, 8 février 1920)",
        "url": "https://etaamb.openjustice.be/fr/arrete-royal-du-19-decembre-2001_n2001001327",
        "license": "public-domain",
        "attribution": "Moniteur belge (official government gazette; edict of government)",
        "note": "The enabling act for all annual Belgian DST arrêtés 1920-1939 (and later: arrêtés du Régent 1946/1947, post-1977 arrêtés royaux): authorises the Government to modify the legal time 'dans des circonstances spéciales'. Existence, exact title, date and clause primary-verified via three independent official citations (mop-up-52 research pass, facts only): rapport au Roi preceding the arrêté royal du 19/12/2001 ('En vertu de la loi du 7 février 1920 ... le Gouvernement est toutefois autorisé à modifier, dans des circonstances spéciales, l'heure légale'); preamble of the arrêté royal du 12/12/1997 ('Vu la loi du 7 février 1920 portant modification à la loi du 29 avril 1892 fixant l'heure légale'); exposé des motifs, DOC 53 3255/001 (Chambre 2013-2014). Repealed by loi du 11/06/2018, art. 6 (itself official; its repeal clause confirms the exact titles/dates of both the 1892 and 1920 laws). The instrument text itself was not read directly; Moniteur belge pre-1997 issues are not freely online. Linked via the etaamb mirror of the 19/12/2001 arrêté (unofficial mirror of the official gazette).",
    },
    "src_mop52_rob_table": {
        "title": "Dates of summer time and winter time in Belgium - Royal Observatory of Belgium",
        "url": "https://robinfo.oma.be/en/astro-info/time/the-belgian-timezone-and-the-daylight-time-saving-system/dates-of-summer-time-",
        "license": "facts-cited",
        "attribution": "Royal Observatory of Belgium (Belgian federal scientific institution) — facts cited; republication terms unverified",
        "note": "Official ROB historical table of Belgian summer/winter time transitions (consulted in French and Dutch versions, identical). All 42 Europe/Brussels seed instants 1919-1939 match this table EXACTLY, including the 1919-spring-1928 local-midnight (23:00Z) hour convention and the fall-1928-onward 02:00Z convention. Cross-check basis of the T3c 'probable' grading; the table supplies dates/hours only (no instrument identities). Facts extracted only, no text reproduced. (mop-up-52)",
    },
}


def main():
    with open(CITIES, encoding="utf-8") as f:
        cities = json.load(f)
    with open(REG, encoding="utf-8") as f:
        reg = json.load(f)

    before_city_count = len(cities)
    # No city edits this chunk: all seed instants verified exact (mop-up-50 pattern).

    for sid, sentry in NEW_SOURCES.items():
        if sid in reg:
            raise SystemExit("registry id already exists: %s" % sid)
        reg[sid] = sentry

    after_city_count = len(cities)
    if after_city_count != before_city_count:
        raise SystemExit("CITY COUNT CHANGED %d -> %d; refusing to write"
                         % (before_city_count, after_city_count))

    with open(CITIES, "w", encoding="utf-8") as f:
        json.dump(cities, f, ensure_ascii=False, indent=2)
        f.write("\n")
    with open(REG, "w", encoding="utf-8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print("cities: %d (unchanged); rows added/changed/deleted: 0/0/0; sources added: %d"
          % (after_city_count, len(NEW_SOURCES)))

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
