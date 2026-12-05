#!/usr/bin/env python3
"""Mop-up-143 (t9b-m4-spanish-protectorate, Tangier/Ifni scope leg part 2).

Registry-only chunk: NO city rows added, NO city created. The FRUS
decree-law text pins the legal mechanism by which protectorate
legislation could reach Tangier, but no Tangier-specific time
disposition was located, so the mop-up-139 decision (no tangier-ma
entry on the scaffold alone) stands. Venues for the next tests are
registered as leads, with no rows citing them yet.
"""
import json
import sys

BASE = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"

NEW = {
    "src_frus_1940_tangier_decreelaw": {
        "id": "src_frus_1940_tangier_decreelaw",
        "title": "Decree law of the Chief of State establishing the juridical regime of the Zone of Tangier, 23 November 1940 (FRUS 1940, vol. III, doc. 729)",
        "url": "https://history.state.gov/historicaldocuments/frus1940v03/d729",
        "license": "public-domain (U.S. government work)",
        "attribution": "U.S. Department of State, Office of the Historian",
        "note": "Mop-up-143 (t9b-m4-spanish-protectorate, Tangier scope): text read firsthand this run (FRUS telegram, Ambassador Weddell, translation of the decree law published in the Boletin Oficial of 1 December 1940). Article I: from publication, legislation issued with application to the Spanish Protectorate in Morocco shall also have effect in the Zone of Tangier. Article II: from 1 January 1941 all antecedent Spanish and Hispano-Jalifiano law in effect in the Protectorate shall be applied to the Zone (the Foreign Minister may advance parts before that date). Article III reserves special Tangier legislation 'to the extent indispensable'. MECHANISM ONLY: this pins how protectorate law could reach Tangier, but it is not a Tangier time disposition, and Article III plus the October 1945 Committee of Control review leave actual clock practice in Tangier unconfirmed -- so no tangier-ma entry is created on this source alone, and no city row cites it yet. It replaces mop-up-139's unverified secondary annexation date (mve2gm, conflated with the Ley de Responsabilidades Politicas) as the mechanism citation.",
    },
    "src_frus_1939_tangier_bulletin": {
        "id": "src_frus_1939_tangier_bulletin",
        "title": "FRUS 1940, vol. III, doc. 705: Diplomatic Agent at Tangier (Blake) despatch No. 1522 enclosing Official Bulletin of the Zone texts",
        "url": "https://history.state.gov/historicaldocuments/frus1940v03/d705",
        "license": "public-domain (U.S. government work)",
        "attribution": "U.S. Department of State, Office of the Historian",
        "note": "Mop-up-143 (t9b-m4-spanish-protectorate, Tangier scope): venue confirmation only. The despatch encloses English translations of laws regulating war-time trade in the Tangier Zone and states copies of the Official Bulletin of the Zone containing the French text are also enclosed -- confirming the Zone's own gazette ('Official Bulletin of the Zone' / Bulletin officiel de la zone de Tanger) as the publication venue for pre-1940 Assembly enactments. Not a time source; no city row cites it yet.",
    },
    "src_fondation_tangier_bulletin_catalog": {
        "id": "src_fondation_tangier_bulletin_catalog",
        "title": "Koha catalog record: Boletin oficial zona de Tanger (Fondation, Bibliotheque centrale, call number M188)",
        "url": "http://catalog.fondation.org.ma:81/cgi-bin/koha/opac-detail.pl?biblionumber=204784&shelfbrowse_itemnumber=434986",
        "license": "catalog record; facts extracted only",
        "attribution": "Fondation (Bibliotheque centrale) Koha catalog",
        "note": "Mop-up-143 (t9b-m4-spanish-protectorate, Tangier scope): physical-holdings venue only. The record describes the serial from issue no. 340 (1948) onward in the listing shown, with the latest issue shown no. 541 (1 January 1956); no digitization was located in this run. Next test for pre-1940 Tangier enactments and for 1942-45 occupation-era clock practice is this bulletin (physical holdings, e.g. Fondation/Rabat) or a future digitization -- not BVPH, which holds the protectorate bulletin, not the Zone bulletin. No city row cites this source yet.",
    },
    "src_worldcat_tangier_gazette": {
        "id": "src_worldcat_tangier_gazette",
        "title": "WorldCat title record: Tangier gazette (OCLC 35827742)",
        "url": "https://search.worldcat.org/title/tangier-gazette/oclc/35827742",
        "license": "catalog record; facts extracted only",
        "attribution": "WorldCat",
        "note": "Mop-up-143 (t9b-m4-spanish-protectorate, Tangier scope): press venue, negative on digitization. The Tangier Gazette (French, published Tangier, run to 1941 per the record) is NOT digitized in any source located this run; physical volumes are held at the Tangier American Legation Museum library (legation.org, lead only). A Gazette clock-change notice for Tangier in 1939-1941 or 1942-45 would be press corroboration, not an instrument. No city row cites this source yet.",
    },
    "src_jable_ulpgc": {
        "id": "src_jable_ulpgc",
        "title": "JABLE, Archivo de Prensa Digital (Biblioteca de la Universidad de Las Palmas de Gran Canaria)",
        "url": "https://jable.ulpgc.es/acercade",
        "license": "ULPGC digital press archive; free public access to historical titles",
        "attribution": "Biblioteca de la Universidad de Las Palmas de Gran Canaria (ULPGC)",
        "note": "Mop-up-143 (t9b-m4-spanish-protectorate, Ifni scope): route only, lead-grade. The A.O.E. semanario (Sidi Ifni, 1945-1968, weekly, founded by the AOE governor-general) is listed as held in JABLE; JABLE's own about page confirms the archive covers Canary and Spanish-colonial-African press. Future leg: text-search AOE issues around peninsular DST dates for Ifni clock notices. AOE is a weekly magazine, not a gazette, so any notice found would be press corroboration, not a time instrument. BOE web search this run surfaced no Ifni time order. No city row cites this source yet.",
    },
}


def main():
    cities_path = f"{BASE}/data/cities.json"
    reg_path = f"{BASE}/sources/registry.json"
    cities = json.load(open(cities_path))
    n_before = len(cities) - (1 if "_note" in cities else 0)
    tet_before = len(cities["tetouan-ma"]["overrides"])
    reg = json.load(open(reg_path))
    n_reg_before = len(reg)
    assert n_before == 809, n_before
    assert tet_before == 34, tet_before
    for k, v in NEW.items():
        assert k not in reg, k
        reg[k] = v
    with open(reg_path, "w", encoding="utf-8") as f:
        json.dump(reg, f, indent=2, ensure_ascii=False)
        f.write("\n")
    sys.path.insert(0, f"{BASE}/tools")
    from compile_tzdata import regenerate_attributions
    regenerate_attributions(BASE)
    cities2 = json.load(open(cities_path))
    n_after = len(cities2) - (1 if "_note" in cities2 else 0)
    reg2 = json.load(open(reg_path))
    assert n_after == n_before, (n_before, n_after)
    assert len(cities2["tetouan-ma"]["overrides"]) == 34
    assert len(reg2) == n_reg_before + len(NEW), len(reg2)
    assert "tangier-ma" not in cities2 and "sidi-ifni-ma" not in cities2
    print("cities: %d -> %d (+0)" % (n_before, n_after))
    print("sources: %d -> %d (+%d)" % (n_reg_before, len(reg2), len(NEW)))
    print("tetouan-ma rows: 34 (unchanged); tangier-ma/sidi-ifni-ma NOT created")
    print("mop-up-143: encode OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
