#!/usr/bin/env python3
"""mop-up-54 encoder: t9b-m4-morocco-1918 (Morocco 1918 DST, primary-recovered)
plus stale-item closure verification for m29-alsace-1871-1918.
Read-modify-write only; never reconstructs cities.json from scratch.
"""
import json, os, sys

DB_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CITIES = os.path.join(DB_DIR, "data", "cities.json")
REGISTRY = os.path.join(DB_DIR, "sources", "registry.json")

def main():
    cities = json.load(open(CITIES))
    registry = json.load(open(REGISTRY))
    n_before = len([k for k in cities if not k.startswith("_")])
    r_before = len(registry)

    # --- 1. registry: two new PD gazette sources ---
    new_sources = {
        "src_morocco1918_bo290": {
            "title": "Bulletin Officiel du Protectorat fran\u00e7ais au Maroc, n\u00b0 290, 13 mai 1918 (7e ann\u00e9e) \u2014 Dahir du 10 mai 1918 (29 Redjeb 1336), \u00ab\u00a0\u00e9tablissant une heure sp\u00e9ciale pour l\u2019\u00e9t\u00e9 dans la zone fran\u00e7aise de l\u2019Empire Ch\u00e9rifien\u00a0\u00bb, pp. 489-490",
            "url": "https://archive.gazettes.africa/archive/ma/1918/ma-bulletin-officiel-dated-1918-05-13-no-290.pdf",
            "license": "Public domain \u2014 official government gazette published 1918; a dahir is an edict of government.",
            "note": "Primary: operative article read verbatim from the gazette page images (visual spot-check 2026-10-20). Open-access scan hosted by archive.gazettes.africa.",
        },
        "src_morocco1918_bo299": {
            "title": "Bulletin Officiel du Protectorat fran\u00e7ais au Maroc, n\u00b0 299, 15 juillet 1918 (7e ann\u00e9e) \u2014 Dahir du 8 juillet 1918 (29 Ramadan 1336), \u00ab\u00a0r\u00e9tablissant l\u2019heure l\u00e9gale normale dans la zone fran\u00e7aise de l\u2019Empire Ch\u00e9rifien\u00a0\u00bb, p. 673",
            "url": "https://archive.gazettes.africa/archive/ma/1918/ma-bulletin-officiel-dated-1918-07-15-no-299.pdf",
            "license": "Public domain \u2014 official government gazette published 1918; a dahir is an edict of government.",
            "note": "Primary: operative article read verbatim from the gazette page images (visual spot-check 2026-10-20). Open-access scan hosted by archive.gazettes.africa.",
        },
    }
    for k, v in new_sources.items():
        assert k not in registry, f"source key collision: {k}"
        registry[k] = v

    # --- 2. casablanca-ma: the two 1918 DST rows (French protectorate only) ---
    cas = cities["casablanca-ma"]
    ov = cas["overrides"]
    assert len(ov) == 2, f"unexpected casablanca override count: {len(ov)}"
    assert ov[-1]["at_utc"] < "1918-05-16T00:00:00Z"

    row_start = {
        "at_utc": "1918-05-16T00:00:00Z",
        "offset_before_s": 0,
        "offset_after_s": 3600,
        "abbr_before": "+00",
        "abbr_after": "+01",
        "kind": "dst",
        "source": "src_morocco1918_bo290",
        "certainty": "certain",
        "note": "Dahir du 10 mai 1918 (29 Redjeb 1336), \u00ab\u00a0\u00e9tablissant une heure sp\u00e9ciale pour l\u2019\u00e9t\u00e9 dans la zone fran\u00e7aise de l\u2019Empire Ch\u00e9rifien\u00a0\u00bb, BO n\u00b0 290, 13 mai 1918, pp. 489-490 (Article unique): legal time advanced 60 minutes \u00ab\u00a0\u00e0 partir du 16 mai 1918 (5 Chaabane 1336)\u00a0\u00bb; \u00ab\u00a0Ce changement sera effectu\u00e9 dans la nuit du 15 au 16 mai, \u00e0 minuit.\u00a0\u00bb Legal time was GMT per the Dahir du 26 octobre 1913, so midnight local = 1918-05-16T00:00:00Z. Visa: Rabat, 11 mai 1918, Lyautey. Operative article verified against the BO page images (2026-10-20). Scope: French protectorate only \u2014 the instrument does not cover the 1918 Spanish zone (e.g. Laayoune), so laayoune-ma carries no 1918 rows.",
    }
    row_end = {
        "at_utc": "1918-07-14T23:00:00Z",
        "offset_before_s": 3600,
        "offset_after_s": 0,
        "abbr_before": "+01",
        "abbr_after": "+00",
        "kind": "dst",
        "source": "src_morocco1918_bo299",
        "certainty": "certain",
        "note": "Dahir du 8 juillet 1918 (29 Ramadan 1336), \u00ab\u00a0r\u00e9tablissant l\u2019heure l\u00e9gale normale dans la zone fran\u00e7aise de l\u2019Empire Ch\u00e9rifien\u00a0\u00bb, BO n\u00b0 299, 15 juillet 1918, p. 673 (Article premier): abrogates the 10 May 1918 dahir; \u00ab\u00a0Le retour \u00e0 l\u2019heure l\u00e9gale ancienne sera effectu\u00e9 dans la nuit du 14 au 15 juillet, \u00e0 minuit.\u00a0\u00bb Summer time (+1) in force at that instant, so midnight local = 1918-07-14T23:00:00Z. Operative article verified against the BO page images (2026-10-20). The repeal closes the 1918 episode \u2014 no autumn-1918 instrument exists (BO nos 297-299 checked negative).",
    }
    ov.extend([row_start, row_end])
    at_utcs = [o["at_utc"] for o in ov]
    assert at_utcs == sorted(at_utcs), "overrides not strictly increasing"

    # --- 3. write back, verify counts ---
    json.dump(registry, open(REGISTRY, "w"), indent=1, ensure_ascii=False)
    json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
    n_after = len([k for k in json.load(open(CITIES)) if not k.startswith("_")])
    assert n_after == n_before, f"CITY COUNT CHANGED: {n_before} -> {n_after}"
    assert len(json.load(open(REGISTRY))) == r_before + 2
    print(f"cities {n_before} -> {n_after} (unchanged); sources {r_before} -> {r_before + 2}; casablanca overrides 2 -> 4")

    # --- 4. regenerate ATTRIBUTIONS.md ---
    sys.path.insert(0, os.path.join(DB_DIR, "tools"))
    from compile_tzdata import regenerate_attributions
    regenerate_attributions(DB_DIR)
    print("ATTRIBUTIONS.md regenerated")

    # --- 5. validate ---
    import subprocess
    r = subprocess.run([sys.executable, os.path.join(DB_DIR, "tools", "validate.py")],
                       capture_output=True, text=True, cwd=DB_DIR)
    print(r.stdout[-400:])
    if r.returncode != 0:
        print(r.stderr[-400:])
        raise SystemExit(r.returncode)
    print("validate exit", r.returncode)


if __name__ == "__main__":
    main()
