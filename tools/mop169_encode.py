#!/usr/bin/env python3
"""Mop-up-169: t9b-m4 Spanish protectorate, Ifni regime via the 1969
retrocession instruments.

Live browser 2026-11-04 01:14-01:35 UTC (20:14-20:35 EST 2026-11-03).
Two legs; NO city entry created and NO rows written (Tangier precedent,
mop-up-161).

LEG A (BOE, read in full): Instrumento de Ratificacion del Tratado de
Fez, BOE-A-1969-694 (BOE No. 134, 5 June 1969, pp. 8805-8808, scanned
image read page by page). Treaty Arts. 1-12, annexed Protocol Arts.
1-5 and exchange of letters searched visually for hora, horario,
reloj, adelanto, retraso, meridiano, Greenwich: NO clause touches
legal time, clocks, or Ifni's time regime at/after handover. Art. 2
allows transfer within three months of entry into force on a date and
modalities agreed by the Parties; Art. 12 ties entry into force to
the exchange of ratifications in Rabat and states no calendar date;
30 June 1969 does not appear in the text and was not inferred from it.
Only time-adjacent words are dates/delays (fecha, plazo).

LEG B (Moroccan Bulletin officiel 1969): sgg.gov.ma BLOCKED (timed
out twice; not searched, not a negative). gazettes.africa mirror
holds only 8 Morocco 1969 issues, so NOT a complete weekly run: no
18/25/30 June 1969 issue and no 1969 index listed. Checked: No. 2954
(11 June 1969, sommaire) and No. 2957 (3 July 1969, sommaire plus
'Ifni'/'heure' text query, no matches) -- no dahir/decret/arrete
integrating Ifni or extending Moroccan legal time to former Ifni.
Mirror OCR-index searches: 'Ifni' 172 documents, none from 1969;
'heure legale' 21 documents, none from 1969 (Morocco-only narrowing
did not apply, so mirror-index negatives, not verified Morocco-only
OCR). The missing late-June issues are NOT excluded by this leg.

NOT RE-DONE: BOE 1940 Orden scope negative; JABLE AOE 1949/1955
negatives and coverage ending 12/05/1968; JABLE El Eco de Canarias
retrocession-week check; BOE 1966-1969 summer-time-order wordings.
No sign-in, payment, or verification-wall workaround anywhere (a
Cloudflare check on gazettes.africa cleared on the archive-PDF route
after one environment replacement; no finding rests on a blocked page).

This script intentionally writes nothing to cities.json. It adds two
registry sources, regenerates ATTRIBUTIONS.md with the same format as
tools/compile_tzdata.py::regenerate_attributions, prepends CHANGELOG
0.210.0, and marks mop-up-169 complete while clearing the lock.
"""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DB_DIR = os.path.dirname(HERE)

NEW_SOURCES = {
    "src_es_boe_tratado_fez_ifni_1969": {
        "id": "src_es_boe_tratado_fez_ifni_1969",
        "title": "Instrumento de Ratificacion del Tratado por el que el Estado Espanol retrocede al Reino de Marruecos el territorio de Ifni, firmado en Fez el 4 de enero de 1969 (BOE-A-1969-694, BOE No. 134, 5 June 1969, pp. 8805-8808)",
        "url": "https://www.boe.es/diario_boe/txt.php?id=BOE-A-1969-694",
        "license": "Spanish official bulletin -- edict of government, public domain",
        "attribution": "Boletin Oficial del Estado",
        "note": "Mop-up-169: treaty text, annexed Protocol and exchange of letters read in full (scanned-image PDF, page-by-page visual read; BOE XML text field empty). CLEAN NEGATIVE on the time question: no clause touches legal time, clocks, or Ifni's time regime at/after handover. Art. 2: transfer within three months of entry into force, on a date/modalities agreed by the Parties. Art. 12: entry into force on exchange of ratifications in Rabat, no calendar date stated; 30 June 1969 does not appear in the text. Consulted as a negative for the Ifni regime question; no rows written.",
    },
    "src_ma_gazettes_africa_bo_1969_handover_search": {
        "id": "src_ma_gazettes_africa_bo_1969_handover_search",
        "title": "Gazettes.Africa mirror, Morocco Gazettes 1969: Bulletin Officiel issues around the Ifni handover (Nos. 2954, 11 June 1969; 2957, 3 July 1969) and mirror OCR-index searches",
        "url": "https://gazettes.africa/gazettes/ma/1969",
        "license": "Public domain -- official government gazette (Moroccan Bulletin Officiel); mirror copy",
        "attribution": "Bulletin Officiel du Royaume du Maroc (via Gazettes.Africa mirror)",
        "note": "Mop-up-169: PARTIAL NEGATIVE only. sgg.gov.ma timed out twice (blocked, not searched). Mirror holds only 8 Morocco 1969 issues -- not a complete weekly run; no 18/25/30 June 1969 issue listed. No. 2954 sommaire and No. 2957 sommaire + 'Ifni'/'heure' query checked: no Ifni integration or legal-time-extension item. Mirror OCR index: 'Ifni' 172 docs, none 1969; 'heure legale' 21 docs, none 1969 (Morocco-only narrowing did not apply). Late-June 1969 issues remain unexcluded.",
    },
}

CHANGELOG_ENTRY = """## [0.210.0] - 2026-11-03

Mop-up-169 (t9b-m4-spanish-protectorate, Ifni regime via the 1969 retrocession instruments): NO city entry created and NO rows written -- deliberately, on the mop-up-161 Tangier precedent: adding Sidi Ifni on the Africa/Casablanca seed would silently assert a Spanish-era match the evidence does not establish, and this leg establishes no regime. 809 cities (+0), 1592 sources (+2), 0 new rows, validate 13/13, merged chain unchanged. HEADLINE: the retrocession treaty itself is now read in full and it says nothing about time -- closing the 'treaty/protocol time clause' route for good -- while the Moroccan gazette leg is only a partial negative because the official site was blocked and the mirror lacks the late-June 1969 issues. LEG A (BOE, live browser 01:14-01:35 UTC): Instrumento de Ratificacion del Tratado de Fez, BOE-A-1969-694 (BOE No. 134, 5 June 1969, pp. 8805-8808, scanned-image PDF read page by page). Treaty Arts. 1-12, annexed Protocol Arts. 1-5 and exchange of letters searched visually for hora/horario/reloj/adelanto/retraso/meridiano/Greenwich: NO clause touches legal time, clocks, or Ifni's time regime at/after handover. Art. 2 allows transfer within three months of entry into force on a date and modalities agreed by the Parties; Art. 12 ties entry into force to the exchange of ratifications in Rabat and states no calendar date; 30 June 1969 does not appear in the text and was not inferred from it. Only time-adjacent words are dates/delays (fecha, plazo); Protocol Art. 5 (Faro de Ifni normal functioning) says nothing about time. LEG B (Moroccan Bulletin officiel 1969): sgg.gov.ma BLOCKED (timed out twice; not searched, not a negative). gazettes.africa mirror holds only 8 Morocco 1969 issues (Nos. 2935, 2943, 2946, 2950, 2954, 2957, 1968-as-listed, 2974) -- NOT a complete weekly run, with no 18/25/30 June 1969 issue and no 1969 index listed. Issues actually checked: No. 2954 (11 June 1969, sommaire) and No. 2957 (3 July 1969, sommaire plus 'Ifni'/'heure' text query, no matches) -- no dahir, decret or arrete integrating Ifni or extending Moroccan legal time to former Ifni, and no Sidi Ifni mention. Mirror OCR-index searches: 'Ifni' 172 documents, none from 1969; 'heure legale' 21 documents, none from 1969 (Morocco-only narrowing did not apply, so mirror-index negatives, not verified Morocco-only OCR). CAVEAT, stated plainly: a body-level item in the missing late-June issues is NOT excluded by this leg, so the Moroccan-gazette route stays open pending an sgg.gov.ma retry. No sign-in, payment, or verification-wall workaround anywhere. Bank item t9b-m4-spanish-protectorate worked, still open (Ifni regime 1934-1969 -- next routes: SGG Bulletin officiel 1969 late-June issues once sgg.gov.ma responds, or Ifni provincial orders; Tetouan 1956 exact day/hour; BNE Diario de Africa once verification passes; Tangier GPA page-image confirmation; BVPH no. 39 inquiries; 1918-25 via non-BVPH holdings).
- Findings: hidden_files/mop169-summary.json; encoder: tools/mop169_encode.py.

"""


def main():
    reg_path = os.path.join(DB_DIR, "sources", "registry.json")
    with open(reg_path, encoding="utf-8") as f:
        reg = json.load(f)
    before_sources = len(reg)
    for key, entry in NEW_SOURCES.items():
        assert key not in reg, "registry id already exists: %s" % key
        reg[key] = entry
    with open(reg_path, "w", encoding="utf-8") as f:
        json.dump(reg, f, indent=1, ensure_ascii=False)
        f.write("\n")

    # Regenerate ATTRIBUTIONS.md, same format as compile_tzdata.py.
    lines = ["# Attributions",
             "",
             "Generated from `sources/registry.json` by "
             "`tools/compile_tzdata.py`. Do not hand-edit.",
             ""]
    for key in sorted(reg):
        e = reg[key]
        lines.append("## %s" % e.get("title", key))
        lines.append("")
        lines.append("- Registry id: `%s`" % key)
        lines.append("- URL: %s" % e.get("url", ""))
        lines.append("- License: %s" % e.get("license", ""))
        if e.get("attribution"):
            lines.append("- Required attribution: %s" % e["attribution"])
        if e.get("note"):
            lines.append("- Note: %s" % e["note"])
        lines.append("")
    with open(os.path.join(DB_DIR, "ATTRIBUTIONS.md"), "w",
              encoding="utf-8") as f:
        f.write("\n".join(lines))

    cl_path = os.path.join(DB_DIR, "CHANGELOG.md")
    with open(cl_path, encoding="utf-8") as f:
        old = f.read()
    assert "0.210.0" not in old
    with open(cl_path, "w", encoding="utf-8") as f:
        f.write(CHANGELOG_ENTRY + old)

    cities_path = os.path.join(DB_DIR, "data", "cities.json")
    with open(cities_path, encoding="utf-8") as f:
        cities = json.load(f)
    city_count = sum(1 for k in cities if k != "_note")
    assert city_count == 809, city_count

    prog_path = os.path.join(DB_DIR, "research_progress.json")
    with open(prog_path, encoding="utf-8") as f:
        prog = json.load(f)
    assert prog["current"] == "mop-up-169"
    prog["completed"].append({
        "id": "mop-up-169",
        "date": "2026-11-03",
        "summary": "Mop-up-169 (t9b-m4-spanish-protectorate, Ifni regime via the 1969 retrocession instruments): NO city entry and NO rows -- deliberately, on the mop-up-161 Tangier precedent, since neither leg resolves Ifni's Spanish-era regime. BOE-A-1969-694 (Treaty of Fez ratification, BOE 5 June 1969, pp. 8805-8808) read in full: no clause touches legal time or clocks (Art. 2 three-month transfer window; Art. 12 exchange-of-ratifications entry into force, no calendar date; 30 June 1969 absent from the text). Moroccan BO 1969: sgg.gov.ma BLOCKED (timeouts, not searched); gazettes.africa mirror holds only 8 issues, Nos. 2954 (11 June) and 2957 (3 July) checked with no Ifni legal-time item, and mirror OCR index shows no 1969 'Ifni' or 'heure legale' document -- partial negative only, late-June issues unexcluded. 809 cities (+0), 1592 sources (+2), 0 new rows, validate 13/13. CHANGELOG 0.210.0. Still open: Ifni regime (SGG late-June 1969 retry; Ifni provincial orders); Tetouan 1956 day/hour; BNE Diario de Africa; Tangier GPA page images; BVPH no. 39; 1918-25 via non-BVPH holdings.",
    })
    prog["current"] = None
    prog["current_started_at"] = None
    prog["updated"] = "2026-11-03"
    with open(prog_path, "w", encoding="utf-8") as f:
        json.dump(prog, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print("sources %d -> %d; cities %d; lock cleared"
          % (before_sources, len(reg), city_count))


if __name__ == "__main__":
    main()
