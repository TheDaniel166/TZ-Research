#!/usr/bin/env python3
"""mop59_encode.py — merge mop-up-59 (t10b-17: NC DST implementing acts) findings.

Bank item t10b-17: legal basis for all three NC DST seasons now answered from
official sources, but the act texts/numbers/signatories remain honest negatives
(JONC pre-2002 undigitized). No city override rows: the six Pacific/Noumea
seed instants are uncontradicted (arithmetically confirmed against secondaries),
so nothing is corrected or re-sourced at city level; the small-town angle is
closed (territory-wide acts only — divergence legally impossible).
This run adds 5 new registry sources, closes no rows, narrows the bank item.
"""
import json, os, sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GOAL = os.path.dirname(DB)

NEW_SOURCES = {
    "src_mop59_jonc_2020_ce_avis": {
        "title": "JONC 26 mai 2020, p. 5746 -- Observations et propositions des commissions (Avis n. 07/2020 du CESE sur l'heure legale): quotes Conseil d'Etat avis n. 358697 du 30 janvier 1996 verbatim",
        "url": "https://juridoc.gouv.nc/JuriDoc/JdJ202.nsf/JoncP/2020-05746/%24File/2020-5746.pdf?openElement=",
        "license": "Licence Ouverte 2.0 (official Journal officiel de la Nouvelle-Caledonie; facts extracted only, no prose copied)",
        "attribution": "Journal officiel de la Nouvelle-Caledonie",
        "note": ("Read 2026-10-21 (mop-up-59). Quotes the CE avis 358697 saisine "
                 "('saisi en 1996 par le ministere delegue a l'outre-mer') and the "
                 "holding: the Territory of New Caledonia is 'seul competent' to "
                 "institute seasonal legal time 'applicable a l'ensemble de ce "
                 "territoire' (decret 78-855 Art. 3 al. 3 interpretation). Certain "
                 "for the avis's existence, date and holding. OCR elsewhere in the "
                 "PDF is partially garbled -- no facts taken from garbled lines."),
    },
    "src_mop59_jonc_2019_voeu": {
        "title": "JONC n. 22241, 26 decembre 2019 -- Voeu n. 2-2019/APS du 19 decembre 2019 (Assemblee de la province Sud) sur l'heure legale en Nouvelle-Caledonie",
        "url": "https://mobi-juridoc.gouv.nc/JuriDoc/JdJ201.nsf/JoncP/2019-22241/$File/2019-22241.pdf?OpenElement",
        "license": "Licence Ouverte 2.0 (official Journal officiel de la Nouvelle-Caledonie; facts extracted only)",
        "attribution": "Journal officiel de la Nouvelle-Caledonie",
        "note": ("Read 2026-10-21 (mop-up-59). Recitals cite decrets 78-855, 79-896, "
                 "2017-292, CE avis 358697, deliberation 01-89/APS and rapport "
                 "38391-2019/1-ACTS/DJA; states 'la Nouvelle-Caledonie est l'autorite "
                 "competente pour instituer une heure legale applicable sur l'ensemble "
                 "du territoire'; current UTC+11 'en application du decret n. 79-896'. "
                 "Art. 1: vow for permanent UTC+12. The vow names NO 1977/1978/1996 "
                 "implementing acts -- that route is CLOSED (honest negative)."),
    },
    "src_mop59_decret_2017_292": {
        "title": "Decret n. 2017-292 du 6 mars 2017 relatif au temps legal francais (Legifrance)",
        "url": "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000034154759",
        "license": "Public domain (official government gazette; edict of government; facts extracted only)",
        "attribution": "Journal officiel de la Republique francaise",
        "note": ("Read 2026-10-21 (mop-up-59). Sauvegarde clause: abrogates decrets "
                 "78-855 and 79-896 'sauf en tant qu'ils s'appliquent en "
                 "Nouvelle-Caledonie et en Polynesie francaise jusqu'a ce que les "
                 "autorites locales competentes aient edicte les regles fixant "
                 "l'heure legale localement applicable'. Proves 78-855 Art. 3's "
                 "seasonal faculty and 79-896's UTC+11 base coexisted in NC through "
                 "at least 6 March 2017, and NC had enacted no standing legal-time "
                 "rules (the 1996 act was a one-season measure)."),
    },
    "src_mop59_senat_r79_68": {
        "title": "Senat, rapport n. 68 (session 1979-1980), annexe I: texte de la loi n. 76-1222 du 28 decembre 1976 (statut Stirn) modifiee",
        "url": "https://intranet.senat.fr/rap/1979-1980/i1979_1980_0068.pdf",
        "license": "Official parliamentary document; facts extracted only, no prose copied",
        "attribution": "Senat de la Republique francaise",
        "note": ("Read 2026-10-21 (mop-up-59; official reproduction of the loi text, "
                 "not the JORF original; cross-confirmed by rapport r84-155). Art. 2: "
                 "Haut-commissaire 'chef du territoire'; Art. 5: rend executoires par "
                 "arrete les deliberations; Art. 7: residual territorial competence "
                 "('Toutes les autres matieres sont de la competence territoriale') "
                 "-- 'heure legale'/time absent from the State's limitative list. "
                 "Legal basis of the 1977-78 NC DST season, which predates decret "
                 "78-855 (probable, verified from official source)."),
    },
    "src_mop59_senat_r84_155": {
        "title": "Senat, rapport n. r84-155 (1984) sur la loi n. 76-1222: le domaine de competence de l'Etat est defini de maniere limitative",
        "url": "https://WWW.Senat.Fr/rap/r84-155/r84-1551.pdf",
        "license": "Official parliamentary document; facts extracted only, no prose copied",
        "attribution": "Senat de la Republique francaise",
        "note": ("Read 2026-10-21 (mop-up-59). Confirms the limitative-enumeration "
                 "reading of loi 76-1222 Art. 7 (State = competence d'attribution, "
                 "Territory = competence de droit commun), corroborating the "
                 "1977-78 season's territorial-competence basis."),
    },
}


def main():
    # 1. registry.json — read-modify-write, never from scratch
    reg_path = os.path.join(DB, "sources", "registry.json")
    with open(reg_path, encoding="utf-8") as f:
        reg = json.load(f)
    before_src = len(reg)
    for k, v in NEW_SOURCES.items():
        if k in reg:
            print("WARN: source already present, skipping", k)
            continue
        reg[k] = v
    with open(reg_path, "w", encoding="utf-8") as f:
        json.dump(reg, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("sources: %d -> %d (+%d)" % (before_src, len(reg), len(reg) - before_src))
    assert len(reg) == before_src + 5, "expected exactly 5 new sources"

    # 2. cities.json untouched — verify city count did not drop
    with open(os.path.join(DB, "data", "cities.json"), encoding="utf-8") as f:
        cities = json.load(f)
    assert len(cities) == 794, "city count changed unexpectedly: %d" % len(cities)
    print("cities: 794 (+0) -- no rows encoded this run")

    # 3. mop-up bank: t10b-17 worked-mop-up-59, narrowed (act texts stay open)
    bank_path = os.path.join(GOAL, "hidden_files", "mop_up_bank.json")
    with open(bank_path, encoding="utf-8") as f:
        bank = json.load(f)
    hit = False
    for i in bank["chunks"]["mop-up-2"]["items"]:
        if i["id"] == "t10b-17":
            i["status"] = "worked-2026-10-21 (mop-up-59)"
            i["finding"] = (
                "MOP-UP-59 (2026-10-21): legal basis for all three seasons now answered "
                "from official sources -- (a) 1977-78: loi n. 76-1222 (statut Stirn) "
                "Art. 7 residual territorial competence (Senat rapport n. 68 1979-1980, "
                "probable); the season predates decret 78-855. (b) 1978-79: decret "
                "78-855 Art. 3 (probable, by chronology; first season under the Art. 3 "
                "faculty). (c) 1996-97: decret 78-855 Art. 3 as settled by CE avis "
                "n. 358697 du 30 janv. 1996 (avis existence/date/holding certain, read "
                "verbatim in JONC 26 mai 2020 p. 5746; covers seasonal time only). "
                "Decret 2017-292 primary text proves 78-855/79-896 coexisted in NC "
                "through at least 6 March 2017 and NC enacted no standing legal-time "
                "rules (one-season measures only). The 2019-voeu-recitals route is "
                "CLOSED (names no implementing acts). All six Pacific/Noumea seed "
                "instants uncontradicted (no rows). Small-town angle CLOSED: "
                "territory-wide acts only (CE avis: 'applicable a l'ensemble de ce "
                "territoire'), divergence legally impossible. Framing note: 1 Dec "
                "1996 was a Sunday, not Saturday. ACT TEXTS/numbers/signatories still "
                "UNRECOVERED (honest negative; JONC pre-2002 undigitized; 1996 JONC "
                "not full-text-indexed) -- 12 live-browser/archival leads banked in "
                "hidden_files/mop59-nc-dst-findings.json. Findings file: "
                "hidden_files/mop59-nc-dst-findings.json; encoder: tools/mop59_encode.py.")
            hit = True
    assert hit, "t10b-17 not found in bank"
    with open(bank_path, "w", encoding="utf-8") as f:
        json.dump(bank, f, indent=1, ensure_ascii=False)
    print("bank: t10b-17 status updated (remains open for act-text recovery)")

    # 4. research_progress.json: followups + completed[] + clear lock
    rp_path = os.path.join(DB, "research_progress.json")
    with open(rp_path, encoding="utf-8") as f:
        rp = json.load(f)
    assert rp["current"] == "mop-up-59", "lock mismatch: %r" % rp["current"]
    items = rp["followups"]["items"]
    key = "t10b-17 nc dst implementing acts"
    items[key]["status"] = "worked-mop-up-59"
    items[key]["detail"] = ("MOP-UP-59 (2026-10-21): legal basis answered for all 3 seasons "
        "(76-1222 Art.7 / 78-855 Art.3 / CE avis 358697); act texts still unrecovered; "
        "seed instants uncontradicted; small-town angle closed. See bank note.")
    rp["followups"]["pass"] = "mop-up-59"
    rp["followups"]["date"] = "2026-10-21"
    rp["completed"].append({
        "id": "mop-up-59",
        "date": "2026-10-21",
        "summary": ("Mop-up-59 (t10b-17 NC DST legal-basis) via coordinator + 3 research passes, "
            "all primary/PD/facts-only. 794 cities (+0), 1325 sources (+5). Legal basis for all "
            "three NC DST seasons answered: 1977-78 = loi n. 76-1222 (statut Stirn) Art. 7 "
            "residual territorial competence, verified from official Senate reproduction "
            "(probable); 1978-79 = decret 78-855 Art. 3 (probable, by chronology); "
            "1996-97 = decret 78-855 Art. 3 as settled by CE avis n. 358697 du 30/01/1996 "
            "(avis existence/date/holding certain, read verbatim in JONC 26 mai 2020 p. 5746). "
            "Decret 2017-292 primary text proves 78-855/79-896 coexisted in NC through "
            "2017-03-06 and NC enacted no standing legal-time rules (one-season measures). "
            "2019-voeu-recitals route CLOSED. All six Pacific/Noumea seed instants "
            "uncontradicted (0 rows; framing note: 1 Dec 1996 was a Sunday). "
            "Small-town angle CLOSED (territory-wide acts; CE: 'applicable a l'ensemble de "
            "ce territoire'). ACT TEXTS still honest negatives (JONC pre-2002 undigitized) -- "
            "12 live-browser/archival leads banked. Findings: hidden_files/mop59-nc-dst-findings.json. "
            "Validate 13/13. CHANGELOG 0.100.0."),
    })
    rp["current"] = None
    rp["current_started_at"] = None
    rp["updated"] = "2026-10-21"
    with open(rp_path, "w", encoding="utf-8") as f:
        json.dump(rp, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("progress: mop-up-59 completed; lock cleared")

    # 5. CHANGELOG.md — new entry at TOP (newest first)
    cl_path = os.path.join(DB, "CHANGELOG.md")
    with open(cl_path, encoding="utf-8") as f:
        old = f.read()
    entry = (
        "## [0.100.0] - 2026-10-21\n"
        "\n"
        "Mop-up-59 (fifty-ninth small-town/uncertainty gap-filling chunk; t10b-17 New Caledonia DST implementing acts) via coordinator + 3 research passes, all primary/PD/facts-only. 794 cities (+0), 1325 sources (+5). **Legal basis answered for all three NC DST seasons:** (1) 1977-78 = loi n° 76-1222 du 28 décembre 1976 (statut Stirn) Art. 7 residual territorial competence — the season predates décret 78-855, so the Art. 3 seasonal-time faculty did not yet exist; verified from an official Senate reproduction of the loi (Senate report n° 68, 1979-1980), probable. (2) 1978-79 = décret n° 78-855 du 9 août 1978 Art. 3 (probable, by chronology — the first season under the Art. 3 faculty, which the 78-855 JORF scan primary-recovered in mop-up-57). (3) 1996-97 = décret 78-855 Art. 3 as settled by Conseil d'État avis n° 358697 du 30 janvier 1996 — the avis's existence, date and holding read verbatim in JONC 26 mai 2020 p. 5746 (certain): the Territory is 'seul compétent pour instituer une heure légale saisonnière applicable à l'ensemble de ce territoire'; covers seasonal time only. **Décret n° 2017-292 primary text (Légifrance):** its sauvegarde clause proves 78-855 and 79-896 coexisted in NC through at least 6 March 2017 and NC had enacted no standing legal-time rules — the 1996 act was a one-season measure, the first seasonal exercise since 1978-79. **Honest negatives:** the act texts, numbers and signatories for all three seasons remain unrecovered (JONC pre-2002 undigitized; 1996 JONC not full-text-indexed) — the 2019-vœu-recitals route is CLOSED (names no territorial acts); 12 live-browser/archival leads banked for future recovery. **Seed confirmed:** all six Pacific/Noumea instants (1977-12-03T13:00Z / 1978-02-26T12:00Z / 1978-12-02T13:00Z / 1979-02-26T12:00Z / 1996-11-30T15:00Z / 1997-03-01T15:00Z) uncontradicted — 0 rows encoded; framing note: 1 Dec 1996 was a Sunday, not Saturday. **Small towns:** closed for t10b-17 — the acts are territory-wide by law (CE: 'applicable à l'ensemble de ce territoire'), so sub-territory divergence is legally impossible; no city-level rows needed. Findings: hidden_files/mop59-nc-dst-findings.json; encoder: tools/mop59_encode.py. Bank item t10b-17 narrowed (act-text recovery only). Validate 13/13; 0 merged-chain breaks.\n"
        "\n"
    )
    with open(cl_path, "w", encoding="utf-8") as f:
        f.write(entry + old)
    print("changelog: 0.100.0 prepended")


if __name__ == "__main__":
    main()
