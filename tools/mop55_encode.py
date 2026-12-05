#!/usr/bin/env python3
"""mop-up-55 encoder: m5-palestine-1940-46 hour-clause recovery attempt.

Outcome: HONEST NEGATIVE on both primary-read routes. No city rows encoded.
Registers the ISA Palestine Gazette digitization as a PD research route and
updates the existing src_pal_gazette_* notes (Yale findit route is dead).
Registry-only change; cities.json untouched.
"""
import json, os, sys

DB_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY = os.path.join(DB_DIR, "sources", "registry.json")
CITIES = os.path.join(DB_DIR, "data", "cities.json")


def main():
    registry = json.load(open(REGISTRY))
    r_before = len(registry)
    cities = json.load(open(CITIES))
    n_before = len([k for k in cities if not k.startswith("_")])

    # --- 1. register the ISA Palestine Gazette digitization (PD research route) ---
    new_sources = {
        "src_isa_palestine_gazette": {
            "title": "Palestine Gazette (official gazette of the Government of Palestine, 1920-1948), digitized collection, Israel State Archives",
            "url": "https://www.archives.gov.il/",
            "license": "public-domain",
            "attribution": "Palestine Gazette, Government of Palestine (expired Crown copyright); digitization by the Israel State Archives",
            "note": (
                "PD research route for the 1940-46 Summer Time Orders (live-browser pass 2026-10-20). "
                "ISA holds ~702 Palestine Gazette files; supplements are filed separately under depositor 'פרסומי מנדט' "
                "(Mandate publications). HEBREW-edition Supplement No. 2 files located: No. 1013 (file 001vkpt, "
                "מ-7124/12, Nos 1001-1019, 18/04/1940-13/06/1940, 154 pp) -> Order 73/1940; No. 1055 (file 001vkpr, "
                "מ-7124/14, Nos 1040-1066, 29/08/1940-26/12/1940, 325 pp) -> Order 196/1940; No. 1228 (file 001vkny, "
                "מ-7119/23, Nos 1207-1240, 02/07/1942-31/12/1942) -> Order 86/1942; No. 1487 (file 001vkdt, מ-7156/2, "
                "Nos 1477-1488, 23/02/1946-18/04/1946, 267 pp) -> Order 14/1946. "
                "NOT located: Supplement No. 2 for No. 1256 (25 Mar 1943), No. 1323 (H1-1944), No. 1402 (H1-1945); "
                "the 1945 index notes issues 1388, 1391, 1392, 1402 missing. "
                "English-edition Supplements No. 2 for the regular 1940-46 issues were NOT found in the ISA "
                "collection (only an Extraordinary No. 1243 supplement, file 00381nx). "
                "The Hebrew PDFs have no text layer (scanned page images); reading the operative hour clauses "
                "needs a Hebrew-capable page-image pass, banked as the next route."
            ),
        },
    }
    for k, v in new_sources.items():
        assert k not in registry, f"source key collision: {k}"
        registry[k] = v

    # --- 2. mark the Yale findit route dead on the existing order sources ---
    dead = (
        "2026-10-20: the findit.library.yale.edu/images_layout/view route is DEAD (verified live: the legacy "
        "viewer is retired; every URL redirects to collections.library.yale.edu, which does not host these "
        "scans; legacy object IDs invalid; the AMEEL digitization was never migrated). The hour-of-change "
        "clause remains UNREAD; use src_isa_palestine_gazette (Hebrew edition) instead."
    )
    for k in [
        "src_pal_gazette_1940_73",
        "src_pal_gazette_1940_196",
        "src_pal_gazette_1942_86",
        "src_pal_gazette_1943_21",
        "src_pal_gazette_1944_19",
        "src_pal_gazette_1945_20",
        "src_pal_gazette_1946_14",
    ]:
        e = registry.get(k)
        if e and dead not in e.get("note", ""):
            e["note"] = e.get("note", "") + " " + dead

    # --- 3. write back, verify counts ---
    json.dump(registry, open(REGISTRY, "w"), indent=1, ensure_ascii=False)
    n_after = len([k for k in json.load(open(CITIES)) if not k.startswith("_")])
    assert n_after == n_before, f"CITY COUNT CHANGED: {n_before} -> {n_after}"
    assert len(json.load(open(REGISTRY))) == r_before + 1, "registry count mismatch"
    print(f"cities {n_before} -> {n_after} (unchanged); sources {r_before} -> {r_before + 1}; "
          f"7 existing order-source notes updated with dead-route flag")

    # --- 4. regenerate ATTRIBUTIONS.md ---
    sys.path.insert(0, os.path.join(DB_DIR, "tools"))
    from compile_tzdata import regenerate_attributions
    regenerate_attributions(DB_DIR)
    print("ATTRIBUTIONS.md regenerated")


if __name__ == "__main__":
    main()
