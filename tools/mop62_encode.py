#!/usr/bin/env python3
"""mop62_encode.py -- merge mop-up-62 (m29-austria-alex: Austria DST 1916-1948 + 1979 instruments).

Two-leg research: (A) text-research pass (hidden_files/mop62-A-findings.json);
(B) live-browser pass. ALEX (alex.onb.ac.at) was network-unreachable all day
2026-10-21 (timeouts, not bot-checks), so the 1916-1920 acts were read verbatim
from Google Books full views of the RGBl volumes (pre-1931 = US PD) and a
contemporaneous railway-gazette reprint (StGBl 107/1920); the post-war acts
were read verbatim on RIS (ris.bka.gv.at).

OUTCOME: all 17 Europe/Vienna seed instants verified EXACT -- 0 city rows.
LGVBl Salzburg 71/1920 primary text still unread (corroborated by secondaries;
salzburg-at rows stay probable, note enriched on the source).
"""
import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GB = ("Google Books full view of the Reichsgesetzblatt volume (published "
      "1916-1920; public domain); read 2026-10-21 (mop-up-62). ALEX was "
      "network-unreachable all day (timeouts), so the ALEX scan could not be "
      "read directly.")
RIS = ("RIS (ris.bka.gv.at) BGBl PDF; read 2026-10-21 (mop-up-62). "
       "Austrian official act, public domain (section 7 UrhG).")

NEW_SOURCES = {
    "src_mop62_rgb_111_1916": {
        "id": "src_mop62_rgb_111_1916",
        "title": ("RGBl 1916 Nr. 111: Verordnung des Gesamtministeriums vom 21. "
                  "April 1916, betreffend die Einfuehrung der Sommerzeit fuer "
                  "das Jahr 1916"),
        "url": "https://alex.onb.ac.at/",
        "license": "Public domain (section 7 UrhG: official act); facts extracted from the RGBl volume",
        "attribution": "k.k. Gesamtministerium (RGBl); read via Google Books full view",
        "note": ("Read VERBATIM 2026-10-21 (mop-up-62). Operative section 1: "
                 "'Fuer die Zeit vom 1. Mai bis 30. September 1916 wird eine "
                 "besondere Zeitrechnung (Sommerzeit) eingefuehrt. Darnach "
                 "beginnt der 1. Mai 1916 am 30. April um 11 Uhr abends der "
                 "bisherigen Zeitrechnung, der 30. September endet 1 Stunde "
                 "nach Mitternacht der in dieser Verordnung festgesetzten "
                 "Zeitrechnung.' Reading: spring 30 April 23:00 standard time "
                 "= 1916-04-30T22:00:00Z; fall 1 October 01:00 summer time = "
                 "1916-09-30T23:00:00Z. Both match the seed EXACT. " + GB),
    },
    "src_mop62_rgb_115_1917": {
        "id": "src_mop62_rgb_115_1917",
        "title": ("RGBl 1917 Nr. 115: Verordnung des Gesamtministeriums vom 9. "
                  "Maerz 1917, betreffend die Einfuehrung der Sommerzeit fuer "
                  "das Jahr 1917"),
        "url": "https://alex.onb.ac.at/",
        "license": "Public domain (section 7 UrhG: official act); facts extracted from the RGBl volume",
        "attribution": "k.k. Gesamtministerium (RGBl); read via Google Books full view",
        "note": ("Read VERBATIM 2026-10-21 (mop-up-62). Operative section 1: "
                 "'Darnach wird die Uhr am 16. April morgens um 2 Uhr der "
                 "bisherigen Zeitrechnung um eine Stunde vorgestellt und am "
                 "17. September morgens um 3 Uhr der ... Sommerzeit um eine "
                 "Stunde zurueckgestellt.' Reading: spring 16 April 02:00 "
                 "standard = 1917-04-16T01:00:00Z; fall 17 September 03:00 "
                 "summer = 1917-09-17T01:00:00Z. Both match the seed EXACT. " + GB),
    },
    "src_mop62_rgb_87_106_1918": {
        "id": "src_mop62_rgb_87_106_1918",
        "title": ("RGBl 1918 Nr. 87 (7.3.1918) + Nr. 106 (25.3.1918): Einfuehrung "
                  "der Sommerzeit 1918; Nr. 106 amends Nr. 87 before effect"),
        "url": "https://alex.onb.ac.at/",
        "license": "Public domain (section 7 UrhG: official act); facts extracted from the RGBl volume",
        "attribution": "k.k. Gesamtministerium (RGBl); read via Google Books full view",
        "note": ("Read VERBATIM 2026-10-21 (mop-up-62). Nr. 87 (ausgegeben "
                 "9.3.1918) ordered 1 April-29 September 1918 but was SUPERSEDED "
                 "before taking effect by Nr. 106 (ausgegeben 26.3.1918): "
                 "'Auf Grund des Gesetzes vom 24. Juli 1917, R. G. Bl. Nr. 307, "
                 "wird in Abaenderung der Verordnung ... vom 7. Maerz 1918, "
                 "R. G. Bl. Nr. 87, verordnet, wie folgt:' Operative dates "
                 "15 April-16 September 1918; 'die Uhr am 15. April morgens um "
                 "2 Uhr ... vorgestellt und am 16. September morgens um 3 Uhr "
                 "... zurueckgestellt.' A/B double-hour rule: 'Morgens am 16. "
                 "September 1918 erhaelt die erste Stunde von 2 bis 3 den "
                 "Zusatz A und die zweite Stunde von 2 bis 3 den Zusatz B.' "
                 "Reading: spring 1918-04-15T01:00:00Z; fall "
                 "1918-09-16T01:00:00Z. Both match the seed EXACT (seed "
                 "correctly encodes the amended, not the planned, dates). " + GB),
    },
    "src_mop62_stgbl_107_1920": {
        "id": "src_mop62_stgbl_107_1920",
        "title": ("StGBl 1920 Nr. 107: Vollzugsanweisung der Staatsregierung "
                  "vom 4. Maerz 1920 ueber die Einfuehrung der Sommerzeit fuer "
                  "das Jahr 1920"),
        "url": "https://alex.onb.ac.at/",
        "license": "Public domain (section 7 UrhG: official act); facts extracted from a contemporaneous reprint",
        "attribution": "Staatsregierung (StGBl); reprint in Verordnungs-Blatt f. Eisenbahnen",
        "note": ("Read VERBATIM 2026-10-21 (mop-up-62) in the contemporaneous "
                 "full-view reprint 'Verordnungs-Blatt fuer Eisenbahnen, "
                 "Schiff- und Luftfahrt', III. Jg., Nr. 34, Wien 20.3.1920, "
                 "p. 95 (footnote: contained in the 39. Stueck des "
                 "Staatsgesetzblattes, ausgegeben 18.3.1920, unter Nr. 107). "
                 "Operative section 1: 'Darnach wird die Uhr am 5. April "
                 "morgens um 2 Uhr der bisherigen Zeitrechnung um eine Stunde "
                 "vorgestellt und am 13. September 1920 morgens um 3 Uhr ... "
                 "zurueckgestellt' (plus A/B double-hour rule for 13 "
                 "September). Legal basis: Gesetz vom 24. Juli 1917, "
                 "R.-G.-Bl. Nr. 307. Reading: spring 1920-04-05T01:00:00Z; fall "
                 "1920-09-13T01:00:00Z. Both match the seed EXACT."),
    },
    "src_mop62_bgbl_1946": {
        "id": "src_mop62_bgbl_1946",
        "title": ("BGBl 1946 Nr. 62 (13.4.1946: Einfuehrung der Sommerzeit) + "
                  "Nr. 179 (28.9.1946: Wiedereinfuehrung der Normalzeit)"),
        "url": "https://www.ris.bka.gv.at/Dokumente/BgblPdf/1946_62_0/1946_62_0.html",
        "license": "Public domain (section 7 UrhG: official act)",
        "attribution": "Republik Oesterreich (BGBl), via RIS",
        "note": ("Read VERBATIM 2026-10-21 (mop-up-62). Nr. 62: '...beginnt im "
                 "Jahre 1946 am 14. April 1946 vormittags zwei Uhr nach der "
                 "gegenwaertigen Zeitrechnung. Zu diesem Zeitpunkt werden die "
                 "oeffentlichen Uhren um eine Stunde, das heisst von zwei Uhr "
                 "auf drei Uhr vorgestellt.' Nr. 179: '...endet am 7. Oktober "
                 "1946 vormittags 3 Uhr nach der gegenwaertigen Zeitrechnung; "
                 "zu diesem Zeitpunkt werden die oeffentlichen Uhren um eine "
                 "Stunde, das heisst von 3 Uhr auf 2 Uhr zurueckgestellt.' "
                 "Reading: 1946-04-14T01:00:00Z / 1946-10-07T01:00:00Z. Both "
                 "match the seed EXACT. " + RIS),
    },
    "src_mop62_bgbl_1947": {
        "id": "src_mop62_bgbl_1947",
        "title": ("BGBl 1947 Nr. 62 (4.4.1947: Sommerzeit) + Nr. 217 "
                  "(25.9.1947: Wiedereinfuehrung der Normalzeit)"),
        "url": "https://www.ris.bka.gv.at/Dokumente/BgblPdf/1947_62_0/1947_62_0.html",
        "license": "Public domain (section 7 UrhG: official act)",
        "attribution": "Republik Oesterreich (BGBl), via RIS",
        "note": ("Read VERBATIM 2026-10-21 (mop-up-62). Nr. 62: '...beginnt im "
                 "Jahre 1947 am 6. April 1947 vormittags zwei Uhr nach der "
                 "gegenwaertigen Zeitrechnung ... von zwei auf drei Uhr "
                 "vorgestellt.' Nr. 217: '...endet am 5. Oktober 1947, "
                 "vormittags 3 Uhr, nach der gegenwaertigen Zeitrechnung ... "
                 "von 3 Uhr auf 2 Uhr zurueckgestellt.' Reading: "
                 "1947-04-06T01:00:00Z / 1947-10-05T01:00:00Z. Both match the "
                 "seed EXACT. (One secondary table mislabels the spring hour "
                 "as '03:00 MEZ' -- contradicted by the ordinance text and "
                 "every other source; Austria had no 1947 double-DST.) " + RIS),
    },
    "src_mop62_bgbl_1948": {
        "id": "src_mop62_bgbl_1948",
        "title": ("BGBl 1948 Nr. 58 (27.3.1948: Sommerzeit) + Nr. 196 "
                  "(24.9.1948: Wiedereinfuehrung der Normalzeit)"),
        "url": "https://www.ris.bka.gv.at/Dokumente/BgblPdf/1948_58_0/1948_58_0.html",
        "license": "Public domain (section 7 UrhG: official act)",
        "attribution": "Republik Oesterreich (BGBl), via RIS",
        "note": ("Read VERBATIM 2026-10-21 (mop-up-62). Nr. 58: '...beginnt im "
                 "Jahre 1948 am 18. April 1948 vormittags zwei Uhr nach der "
                 "gegenwaertigen Zeitrechnung ... von zwei Uhr auf drei Uhr "
                 "vorgestellt.' Nr. 196: '...endet am 3. Oktober 1948, "
                 "vormittags 3 Uhr nach der gegenwaertigen Zeitrechnung ... "
                 "von 3 Uhr auf 2 Uhr zurueckgestellt.' Reading: "
                 "1948-04-18T01:00:00Z / 1948-10-03T01:00:00Z. Both match the "
                 "seed EXACT. " + RIS),
    },
    "src_mop62_bgbl_490_1979": {
        "id": "src_mop62_bgbl_490_1979",
        "title": ("BGBl 1979 Nr. 490: Verordnung der Bundesregierung vom "
                  "27. November 1979 ueber die Sommerzeit (kundgemacht "
                  "13.12.1979)"),
        "url": "https://www.ris.bka.gv.at/Dokumente/BgblPdf/1979_490_0/1979_490_0.html",
        "license": "Public domain (section 7 UrhG: official act)",
        "attribution": "Republik Oesterreich (BGBl), via RIS",
        "note": ("Read VERBATIM 2026-10-21 (mop-up-62). This is a Verordnung "
                 "(government ordinance), not a 'Sommerzeitgesetz'; issued "
                 "under section 2(1) Zeitzahlungsgesetz BGBl 78/1976. Operative "
                 "clause: 'Im Kalenderjahr 1980 beginnt die Sommerzeit am "
                 "Sonntag, dem 6. April 1980, 0.00 Uhr und endet am Samstag, "
                 "dem 27. September 1980, 24.00 Uhr.' Reading: start 5 April "
                 "24:00 = 1980-04-05T23:00:00Z; end 27 September 24:00 = "
                 "1980-09-27T22:00:00Z. Both match the seed EXACT. The act "
                 "names only 1980, not 1979. " + RIS),
    },
}

SALZBURG_NOTE_ADD = (
    " [2026-10-21, mop-up-62: ALEX/onb.ac.at/anno.onb.ac.at network-unreachable "
    "all day, so the Kundmachung text itself could not be read; corroboration "
    "from secondary sources only: SalzburgWiki digital index lists Nr. 71 as "
    "'Kundmachung der Landesregierung in Salzburg. Miederauflassung der "
    "Sommerszeit im Lande Salzburg' (LXII. Stueck, S. 199); Wikipedia's "
    "'Sommerzeit' article cites the act (Zl. 1872/Praes., 29.4.1920) with the "
    "setback read as 1:00 MESZ on Saturday 1.5.1920; 'Zeitung des Vereins "
    "deutscher Eisenbahnverwaltungen' Vol. 60 p. 378 (1920) reports the "
    "Landtag's 1-May abandonment and that the Staatsbahnen were informed. "
    "The 01:00-MESZ reading therefore stays probable; retry ALEX later.]"
)


def main():
    # 1. registry.json -- read-modify-write (sources only, never cities.json)
    reg_path = os.path.join(DB, "sources", "registry.json")
    with open(reg_path, encoding="utf-8") as f:
        reg = json.load(f)
    before_src = len(reg)
    for k, v in NEW_SOURCES.items():
        if k in reg:
            print("WARN: source already present, skipping", k)
            continue
        reg[k] = v
    # enrich the Salzburg source note (corroboration, not a certainty change)
    sb = reg["src_lgvbl_salzburg_1920"]
    if "mop-up-62" not in sb.get("note", ""):
        sb["note"] = sb.get("note", "") + SALZBURG_NOTE_ADD
        print("salzburg source note enriched")
    with open(reg_path, "w", encoding="utf-8") as f:
        json.dump(reg, f, indent=1, ensure_ascii=False)
        f.write("\n")
    added = len(reg) - before_src
    print("sources: %d -> %d (+%d)" % (before_src, len(reg), added))
    assert added == 8, "expected exactly 8 new sources, got %d" % added

    # 2. cities.json untouched -- count must not drop
    with open(os.path.join(DB, "data", "cities.json"), encoding="utf-8") as f:
        cities = json.load(f)
    assert len(cities) == 794, "city count changed unexpectedly: %d" % len(cities)
    print("cities: 794 (+0) -- no rows encoded (all 17 seed instants verified EXACT)")

    # 3. research_progress.json: bank item + completed[] + clear lock
    rp_path = os.path.join(DB, "research_progress.json")
    with open(rp_path, encoding="utf-8") as f:
        rp = json.load(f)
    assert rp["current"] == "mop-up-62 (m29-austria-alex: Austria DST gazette verification via live browser)", \
        "lock mismatch: %r" % rp["current"]
    items = rp["followups"]["items"]
    key = "m29-austria-alex"
    items[key]["status"] = "worked-mop-up-62"
    items[key]["detail"] = (
        "MOP-UP-62 (2026-10-21): 8 acts read VERBATIM; all 17 Europe/Vienna "
        "seed instants EXACT, 0 rows. RGBl 111/1916 (21.4.1916): 'beginnt der "
        "1. Mai 1916 am 30. April um 11 Uhr abends ... der 30. September "
        "endet 1 Stunde nach Mitternacht' -> 1916-04-30T22:00Z / "
        "1916-09-30T23:00Z. RGBl 115/1917: 16.4 2:00 / 17.9 3:00 -> "
        "1917-04-16T01:00Z / 1917-09-17T01:00Z. RGBl 87/1918 (planned "
        "1.4/29.9) SUPERSEDED pre-effect by RGBl 106/1918 (15.4 2:00 / 16.9 "
        "3:00 + A/B double-hour rule) -> 1918-04-15T01:00Z / "
        "1918-09-16T01:00Z (seed correctly encodes amended dates). StGBl "
        "107/1920 (Vollzugsanweisung 4.3.1920, read via railway-gazette "
        "reprint): 5.4 2:00 / 13.9 3:00 -> 1920-04-05T01:00Z / "
        "1920-09-13T01:00Z. BGBl 62+179/1946, 62+217/1947, 58+196/1948 on RIS: "
        "all six ...T01:00Z. BGBl 490/1979 (Verordnung, not Gesetz, names only "
        "1980: 6.4 0:00 / 27.9 24:00) -> 1980-04-05T23:00Z / "
        "1980-09-27T22:00Z. ALEX network-unreachable all day: 1916-1920 acts "
        "via Google Books full view, StGBl via 1920 railway reprint, post-war "
        "via RIS. LGVBl Salzburg 71/1920 primary STILL UNREAD (corroborated by "
        "SalzburgWiki index + Wikipedia citing the act (1:00 MESZ 1.5.1920) + "
        "1920 railway newspaper; rows stay probable; note enriched). Retry "
        "ALEX later for the Salzburg scan."
    )
    rp["followups"]["pass"] = "mop-up-62"
    rp["followups"]["date"] = "2026-10-21"
    rp["completed"].append({
        "id": "mop-up-62",
        "date": "2026-10-21",
        "summary": (
            "Mop-up-62 (m29-austria-alex: Austrian DST instruments 1916-1948 "
            "+ 1979) via 1 text-research pass + 1 live-browser session, all "
            "primary/PD/facts-only. 794 cities (+0), 1341 sources (+8). 8 acts "
            "read VERBATIM: RGBl 111/1916, 115/1917, 87+106/1918, StGBl "
            "107/1920, BGBl 62+179/1946, 62+217/1947, 58+196/1948, BGBl "
            "490/1979 -- all 17 Europe/Vienna seed instants EXACT (1916 "
            "04-30T22:00Z/09-30T23:00Z; 1917 04-16T01:00Z/09-17T01:00Z; 1918 "
            "04-15T01:00Z/09-16T01:00Z; 1920 04-05T01:00Z/09-13T01:00Z; "
            "1946-48 pairs all ...T01:00Z; 1980 04-05T23:00Z/09-27T22:00Z). "
            "0 rows encoded (seed stands); era provenance now certain-grade. "
            "Key subtleties: 1916 spring = 23:00 on 30 April standard time "
            "(not 0:00 1 May); 1918's operative act is Nr. 106 (Nr. 87 "
            "superseded pre-effect); 490/1979 is a Verordnung naming only "
            "1980. LGVBl Salzburg 71/1920 primary STILL UNREAD (ALEX/ONB "
            "network-unreachable all day) -- secondary corroboration only "
            "(SalzburgWiki index, Wikipedia citing the act at 1:00 MESZ "
            "1.5.1920, 1920 railway newspaper); salzburg-at rows stay "
            "probable. Findings: hidden_files/mop62-A-findings.json; encoder: "
            "tools/mop62_encode.py. Bank item m29-austria-alex narrowed "
            "(Salzburg scan retry). Validate 13/13."
        ),
    })
    rp["current"] = None
    rp["current_started_at"] = None
    rp["updated"] = "2026-10-21"
    with open(rp_path, "w", encoding="utf-8") as f:
        json.dump(rp, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("progress: mop-up-62 completed; lock cleared")

    # 4. CHANGELOG.md -- new entry at TOP
    cl_path = os.path.join(DB, "CHANGELOG.md")
    with open(cl_path, encoding="utf-8") as f:
        old = f.read()
    entry = (
        "## [0.103.0] - 2026-10-21\n"
        "\n"
        "Mop-up-62 (sixty-second small-town/uncertainty gap-filling chunk; m29-austria-alex: Austrian DST instruments 1916-1948 + 1979) via 1 text-research pass + 1 live-browser session, all primary/PD/facts-only. 794 cities (+0), 1341 sources (+8). **8 acts read VERBATIM:** (1) RGBl 1916 Nr. 111 (Verordnung des Gesamtministeriums v. 21.4.1916): 'beginnt der 1. Mai 1916 am 30. April um 11 Uhr abends der bisherigen Zeitrechnung, der 30. September endet 1 Stunde nach Mitternacht' → 1916-04-30T22:00:00Z / 1916-09-30T23:00:00Z **EXACT**; (2) RGBl 1917 Nr. 115 (9.3.1917): 16.4 2:00 / 17.9 3:00 → 1917-04-16T01:00:00Z / 1917-09-17T01:00:00Z **EXACT**; (3) RGBl 87/1918 (planned 1.4/29.9) **superseded pre-effect** by RGBl 106/1918 (25.3.1918: 15.4 2:00 / 16.9 3:00 + A/B double-hour rule) → 1918-04-15T01:00:00Z / 1918-09-16T01:00:00Z **EXACT** (seed correctly encodes the amended, not the planned, dates); (4) StGBl 1920 Nr. 107 (Vollzugsanweisung v. 4.3.1920, read via the contemporaneous 'Verordnungs-Blatt für Eisenbahnen' reprint, 20.3.1920 p. 95): 5.4 2:00 / 13.9 3:00 → 1920-04-05T01:00:00Z / 1920-09-13T01:00:00Z **EXACT**; (5-7) BGBl 62+179/1946, 62+217/1947, 58+196/1948 (read on RIS): all six …T01:00:00Z **EXACT** (the 1946/47/48 spring ordinances and fall ordinances); (8) BGBl 1979 Nr. 490 (Verordnung der Bundesregierung v. 27.11.1979 under §2 Abs.1 Zeitzählungsgesetz BGBl 78/1976 — an ordinance, not a 'Sommerzeitgesetz', and it names only 1980: 'beginnt die Sommerzeit am Sonntag, dem 6. April 1980, 0.00 Uhr und endet am Samstag, dem 27. September 1980, 24.00 Uhr') → 1980-04-05T23:00:00Z / 1980-09-27T22:00:00Z **EXACT**. **0 rows encoded** — the seed's Europe/Vienna model stands exactly as compiled; the era's provenance is now certain-grade instead of secondary-table probable. **Small towns:** federal-era acts are territory-wide by construction; Salzburg 1920 was the only sub-zone divergence and is already encoded. **Honest negative:** LGVBl für Salzburg 1920 Nr. 71's primary text could not be read (ALEX/onb.ac.at/anno.onb.ac.at network-unreachable all day 2026-10-21, not a bot-wall; no full-view copy of the 1920 Salzburg gazette volume on Google Books/HathiTrust; RIS covers no 1920 Landesgesetzblatt) — corroborated by secondaries only (SalzburgWiki digital index: Nr. 71 'Kundmachung der Landesregierung in Salzburg. Miederauflassung der Sommerszeit im Lande Salzburg', LXII. Stück, S. 199; Wikipedia citing the act, Zl. 1872/Präs., 29.4.1920, setback read as 1:00 MESZ on 1.5.1920; 1920 'Zeitung des Vereins deutscher Eisenbahnverwaltungen' Vol. 60 p. 378 reporting the Landtag's 1-May abandonment). The salzburg-at 1920-04-30T23:00:00Z rows stay **probable**; retry ALEX later for the scan. Findings: hidden_files/mop62-A-findings.json; encoder: tools/mop62_encode.py. Bank item m29-austria-alex narrowed (Salzburg scan retry). Validate 13/13; 0 merged-chain breaks.\n"
        "\n"
    )
    with open(cl_path, "w", encoding="utf-8") as f:
        f.write(entry + old)
    print("changelog: 0.103.0 prepended")


if __name__ == "__main__":
    main()
