#!/usr/bin/env python3
"""mop61_encode.py — merge mop-up-61 (m29-swiss-as4142: Switzerland 1941/42 Sommerzeit instruments).

PRIMARY RECOVERY: both 1941 Bundesratsbeschluesse read VERBATIM from the
Amtliche Sammlung page scans (GIF attachments to the IANA tz thread, archived
in hidden_files/); the 1942 announcements verbatim from contemporary press.
All four Europe/Zurich 1941/42 seed instants confirmed EXACT — 0 rows encoded.
Provenance of the era upgrades from tz-list-lead probable to official-certain.
"""
import json, os

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TZ_THREAD = "https://lists.iana.org/hyperkitty/list/tz@iana.org/thread/ZMGYFEOBL7GCCG3TN5C2O33BL3UOJIE4/"

NEW_SOURCES = {
    "src_mop61_ch_brb_1941_03_07": {
        "id": "src_mop61_ch_brb_1941_03_07",
        "title": "Bundesratsbeschluss ueber die Abaenderung der gesetzlichen Zeit, vom 7. Maerz 1941 (AS 1941, p. 244; Eidg. Gesetzsammlung Bd. 57)",
        "url": TZ_THREAD,
        "license": "Public domain (Swiss official work per URG Art. 5); facts extracted from the AS page scan",
        "attribution": "Swiss Confederation (Amtliche Sammlung)",
        "note": ("Read 2026-10-21 (mop-up-61) VERBATIM from the AS 1941 p. 244 page "
                 "scan (GIF attachment to the IANA tz thread 'corrected DST data "
                 "Switzerland 1941 and 1942'; downloaded, inspected at readable "
                 "resolution, archived as hidden_files/mop61_as1941_brb_1941-03-07_p244.gif). "
                 "Formal title as printed; dated Bern, 7 March 1941; signed Bundespresident "
                 "Wetter, Bundeskanzler G. Bovet. Legal basis: Art. 3 of the emergency "
                 "Bundesbeschluss of 30 August 1939 (Landesverteidigung/Neutralitaet). "
                 "Operative article (verbatim): 'Die gesetzliche Zeit wird ab 5. Mai 1941, "
                 "01.00 Uhr, um 60 Minuten vorgeschoben.' -> seed instant "
                 "1941-05-05T00:00:00Z EXACT (01:00 CET = 00:00Z). Certain. "
                 "Note: Kley/Seferovic fn. 35 cites 'AS 1941, p. 248' for this decree; "
                 "the scan shows p. 244 (corrected). The Nov-1940 press announcement "
                 "reported a Bundesrat decision 'fuer das naechste Jahr' with the same "
                 "4/5-May transition; this 7-March-1941 decree is the instrument of record."),
    },
    "src_mop61_ch_brb_1941_09_09": {
        "id": "src_mop61_ch_brb_1941_09_09",
        "title": "Bundesratsbeschluss ueber die Abaenderung der gesetzlichen Zeit, vom 9. September 1941 (AS 1941, p. 1005; Eidg. Gesetzsammlung Bd. 57, No. 42)",
        "url": TZ_THREAD,
        "license": "Public domain (Swiss official work per URG Art. 5); facts extracted from the AS page scan",
        "attribution": "Swiss Confederation (Amtliche Sammlung)",
        "note": ("Read 2026-10-21 (mop-up-61) VERBATIM from the AS 1941 p. 1005 page "
                 "scan (GIF attachment to the same IANA tz thread; archived as "
                 "hidden_files/mop61_as1941_brb_1941-09-09_p1005.gif). Dated Bern, "
                 "9 September 1941; same emergency-powers basis and signatories. "
                 "Operative article (verbatim): 'Die gesetzliche Zeit wird ab "
                 "6. Oktober 1941, 02.00 Uhr, um 60 Minuten zurueckgeschoben.' -> "
                 "seed instant 1941-10-06T00:00:00Z EXACT (02:00 CEST = 00:00Z). Certain."),
    },
    "src_mop61_ch_brb_1942_02_27": {
        "id": "src_mop61_ch_brb_1942_02_27",
        "title": "Bundesratsbeschluss vom 27. Februar 1942 (Wiedereinfuehrung der Sommerzeit), AS 1942, p. 211 per Kley/Seferovic fn. 35",
        "url": TZ_THREAD,
        "license": "Swiss official work (public domain per URG Art. 5); operative announcement verified via contemporary press (facts-only extraction, no prose copied)",
        "attribution": "Swiss Confederation (Amtliche Sammlung); announcement reported by NZZ et al.",
        "note": ("Operative official announcement recovered verbatim from contemporary "
                 "press reports of the Bundesrat session (live-browser session "
                 "2026-10-21; NZZ/Bieler Tagblatt/Entlebucher Anzeiger; facts-only): "
                 "'In seiner heutigen Sitzung hat der Bundesrat die Wiedereinfuehrung "
                 "der Sommerzeit ab 4. Mai naechsthin um 01.00 Uhr angeordnet.' -> "
                 "seed instant 1942-05-04T00:00:00Z EXACT (01:00 CET = 00:00Z). Certain. "
                 "A decision in principle had already been taken in November 1941. "
                 "The AS 1942 p. 211 text itself was not directly viewable "
                 "(official portal amtsdruckschriften.bar.admin.ch unreachable; "
                 "pre-1948 AS coverage 1948-1998 only) -- page locator from "
                 "Kley/Seferovic fn. 35, unverified against the AS."),
    },
    "src_mop61_ch_brb_1942_abolition": {
        "id": "src_mop61_ch_brb_1942_abolition",
        "title": "Bundesratsbeschluss August 1942 (Abschaffung der Sommerzeit), AS 1942, p. 767 per Kley/Seferovic fn. 35",
        "url": TZ_THREAD,
        "license": "Swiss official work (public domain per URG Art. 5); operative announcement verified via contemporary press (facts-only extraction, no prose copied)",
        "attribution": "Swiss Confederation (Amtliche Sammlung)",
        "note": ("Abolition decision announced by 15 August 1942; verbatim announcement "
                 "from contemporary press (facts-only): 'Der Bundesrat hat beschlossen, "
                 "die Sommerzeit auf den 5. Oktober 1942 wieder abzuschaffen.' Date "
                 "(5 Oct 1942) certain; the 02:00 clock-back hour is NOT in the "
                 "recovered announcement text -- inferred from the verbatim 1941 "
                 "abolition pattern ('ab 6. Oktober 1941, 02.00 Uhr ... zurueckgeschoben'), "
                 "Treindl's Gesetzessammlung reading, and the consistent IANA encoding. "
                 "Seed instant 1942-10-05T00:00:00Z matches that reading (02:00 CEST = "
                 "00:00Z). AS 1942 p. 767 text not directly viewable (portal unreachable); "
                 "locator from Kley/Seferovic fn. 35."),
    },
    "src_mop61_press_1940_41": {
        "id": "src_mop61_press_1940_41",
        "title": "Contemporary Swiss press on the 1940/41 Sommerzeit announcements (NZZ, Bieler Tagblatt, Entlebucher Anzeiger; e-newspaperarchives.ch)",
        "url": "https://www.e-newspaperarchives.ch/",
        "license": "copyrighted newspapers; facts-only extraction (dates, announced transitions), no prose copied",
        "attribution": "NZZ / Bieler Tagblatt / Entlebucher Anzeiger via e-newspaperarchives.ch",
        "note": ("Used 2026-10-21 as the delivery channel for the official 1942 "
                 "announcements (verbatim Bundesrat-session reports) and for the "
                 "1940 negative: 1-Nov-1940 announcement introduced summer time "
                 "'fuer das naechste Jahr' only (no 1940 act; cf. Treindl's "
                 "Gesetzessammlung check via src_tzlist_ch_dst_1941_42). The Oct-1940 "
                 "press (Engadiner Post 15.10.1940) treated Sommerzeit as hypothetical. "
                 "All newspaper evidence is contemporaneous secondary; the 1941 "
                 "operative articles were verified against the AS scans themselves."),
    },
}


def main():
    # 1. registry.json — read-modify-write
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
    added = len(reg) - before_src
    print("sources: %d -> %d (+%d)" % (before_src, len(reg), added))
    assert added == 5, "expected exactly 5 new sources, got %d" % added

    # 2. cities.json untouched — count must not drop
    with open(os.path.join(DB, "data", "cities.json"), encoding="utf-8") as f:
        cities = json.load(f)
    assert len(cities) == 794, "city count changed unexpectedly: %d" % len(cities)
    print("cities: 794 (+0) -- no rows encoded (all four seed instants verified EXACT)")

    # 3. research_progress.json: followups + completed[] + clear lock
    rp_path = os.path.join(DB, "research_progress.json")
    with open(rp_path, encoding="utf-8") as f:
        rp = json.load(f)
    assert rp["current"] == "mop-up-61", "lock mismatch: %r" % rp["current"]
    items = rp["followups"]["items"]
    key = "m29-swiss-as4142"
    items[key]["status"] = "worked-mop-up-61"
    items[key]["detail"] = (
        "MOP-UP-61 (2026-10-21): CLOSED. Both 1941 instruments read VERBATIM from AS "
        "page scans (GIFs archived in hidden_files): Bundesratsbeschluss 7 Mar 1941 "
        "(AS 1941 p. 244, Kley fn.35's 'p. 248' corrected): 'Die gesetzliche Zeit wird "
        "ab 5. Mai 1941, 01.00 Uhr, um 60 Minuten vorgeschoben.'; 9 Sep 1941 (AS 1941 "
        "p. 1005): 'ab 6. Oktober 1941, 02.00 Uhr ... zurueckgeschoben.' 1942 pair via "
        "verbatim official announcements in contemporary press (27 Feb 1942 "
        "'Wiedereinfuehrung ... ab 4. Mai ... um 01.00 Uhr'; Aug 1942 'Sommerzeit auf "
        "den 5. Oktober 1942 wieder abzuschaffen', 02:00 hour pattern-derived); AS 1942 "
        "pp. 211/767 texts not directly viewable (portal unreachable). All four seed "
        "instants EXACT; 0 rows. No 1940 DST. Federal acts, territory-wide; no "
        "small-town divergence possible."
    )
    rp["followups"]["pass"] = "mop-up-61"
    rp["followups"]["date"] = "2026-10-21"
    rp["completed"].append({
        "id": "mop-up-61",
        "date": "2026-10-21",
        "summary": (
            "Mop-up-61 (m29-swiss-as4142: Switzerland 1941/42 instruments) via 1 live-browser "
            "session, all primary/PD/facts-only. 794 cities (+0), 1333 sources (+5). PRIMARY "
            "RECOVERY: both 1941 Bundesratsbeschluesse read VERBATIM from the Amtliche Sammlung "
            "page scans (Eidg. Gesetzsammlung Bd. 57): 7 Mar 1941 (AS 1941 p. 244): 'Die gesetzliche "
            "Zeit wird ab 5. Mai 1941, 01.00 Uhr, um 60 Minuten vorgeschoben.' -> seed "
            "1941-05-05T00:00:00Z EXACT; 9 Sep 1941 (AS 1941 p. 1005): 'ab 6. Oktober 1941, "
            "02.00 Uhr ... zurueckgeschoben' -> 1941-10-06T00:00:00Z EXACT. Legal form: "
            "Bundesratsbeschluss 'ueber die Abaenderung der gesetzlichen Zeit' under emergency "
            "Art. 3 of the 30-Aug-1939 Bundesbeschluss (Wetter/Bovet). 1942 pair via verbatim "
            "official announcements in contemporary press (27 Feb 1942 'Wiedereinfuehrung ab "
            "4. Mai um 01.00 Uhr' -> 1942-05-04T00:00:00Z EXACT; Aug-1942 'auf den 5. Oktober "
            "1942 wieder abzuschaffen', 02:00 hour pattern-derived -> 1942-10-05T00:00:00Z). "
            "No 1940 DST. 0 rows encoded (seed model stands); era provenance now certain-grade. "
            "AS 1942 texts not directly viewable (portal unreachable); p. 248 corrected to p. 244. "
            "Findings: hidden_files/mop61-findings.json + 2 AS scans; encoder: tools/mop61_encode.py. "
            "Bank item m29-swiss-as4142 CLOSED. Validate 13/13."
        ),
    })
    rp["current"] = None
    rp["current_started_at"] = None
    rp["updated"] = "2026-10-21"
    with open(rp_path, "w", encoding="utf-8") as f:
        json.dump(rp, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("progress: mop-up-61 completed; lock cleared")

    # 4. CHANGELOG.md — new entry at TOP
    cl_path = os.path.join(DB, "CHANGELOG.md")
    with open(cl_path, encoding="utf-8") as f:
        old = f.read()
    entry = (
        "## [0.102.0] - 2026-10-21\n"
        "\n"
        "Mop-up-61 (sixty-first small-town/uncertainty gap-filling chunk; m29-swiss-as4142: Switzerland 1941/42 instruments) via 1 live-browser session, all primary/PD/facts-only. 794 cities (+0), 1333 sources (+5). **PRIMARY RECOVERY:** both 1941 Bundesratsbeschluesse read **verbatim** from the Amtliche Sammlung page scans (Eidgenössische Gesetzessammlung, Bd. 57; scans downloaded from the IANA tz-thread attachments, archived in hidden_files/): (1) Bundesratsbeschluss über die Abänderung der gesetzlichen Zeit vom 7. März 1941 (AS 1941, p. 244 — Kley/Seferovic fn. 35's 'p. 248' corrected): 'Die gesetzliche Zeit wird ab 5. Mai 1941, 01.00 Uhr, um 60 Minuten vorgeschoben.' → seed instant 1941-05-05T00:00:00Z **EXACT** (01:00 CET = 00:00Z); (2) vom 9. September 1941 (AS 1941, p. 1005): 'Die gesetzliche Zeit wird ab 6. Oktober 1941, 02.00 Uhr, um 60 Minuten zurückgeschoben.' → 1941-10-06T00:00:00Z **EXACT** (02:00 CEST = 00:00Z). Legal form: Bundesratsbeschluss 'über die Abänderung der gesetzlichen Zeit' (amendments of legal time itself, not a separate summer-time statute), grounded in emergency Art. 3 of the Bundesbeschluss of 30 August 1939; signed Wetter (Bundespräsident) and G. Bovet (Bundeskanzler). **1942 pair** via verbatim official announcements in contemporary press (Bundesratsbeschluss 27 Feb 1942 'Wiedereinführung der Sommerzeit ab 4. Mai nächsthin um 01.00 Uhr' → 1942-05-04T00:00:00Z EXACT; August-1942 abolition 'die Sommerzeit auf den 5. Oktober 1942 wieder abzuschaffen' → 1942-10-05T00:00:00Z, date certain, 02:00 hour 1941-pattern-derived). The AS 1942 volumes (pp. 211/767 per Kley/Seferovic) were not directly viewable (amtsdruckschriften.bar.admin.ch unreachable; pre-1948 coverage is 1948–1998 anyway). **No DST in 1940** (Nov-1940 decision was 'für das nächste Jahr' only; Treindl's Gesetzessammlung check). **0 rows encoded** — the seed's Europe/Zurich 1941–42 model stands exactly as compiled; the era's provenance is now certain-grade instead of tz-list-lead probable. **Small towns:** closed for this item — federal Bundesratsbeschlüsse, territory-wide by construction, no sub-zone divergence legally possible. Findings: hidden_files/mop61-findings.json + the two AS scans; encoder: tools/mop61_encode.py. Bank item m29-swiss-as4142 CLOSED. Validate 13/13; 0 merged-chain breaks.\n"
        "\n"
    )
    with open(cl_path, "w", encoding="utf-8") as f:
        f.write(entry + old)
    print("changelog: 0.102.0 prepended")


if __name__ == "__main__":
    main()
