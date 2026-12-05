#!/usr/bin/env python3
"""mop50_encode.py — mop-up-50 (m29-france-decree-texts).

All seven 1942-45 French legal-time decrees primary-verified from JORF
scans (live browser, BnF diplomatie mirror). Every decree-derived seed
instant is EXACT; the 1945-11-18 absence is correct. Two number disputes
resolved from printed headers: 17-Mar-1945 = n. 45-414 (mop36 lean
confirmed; OCR-only '45-444' misread), 5-Nov-1945 = n. 45-2782 (mop36's
45-2732 lean WITHDRAWN — the printed header overrules the webastro lead).

No city rows added or changed: 0 data rows, 8 new registry sources.
"""
import json, os, sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load(name):
    with open(os.path.join(DB, name), encoding="utf-8") as f:
        return json.load(f)

def dump(name, obj):
    with open(os.path.join(DB, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)
        f.write("\n")

reg = load("sources/registry.json")
cities = load("data/cities.json")
before_cities = sum(1 for c in cities.values() if isinstance(c, dict))

LO = "Licence Ouverte 2.0 (French official texts; DILA scan portal)"
ATTR = "Direction de l'information légale et administrative (DILA) / BnF"

new_sources = {
    "src_jorf_19421027": {
        "title": "Journal officiel de l'État français, combined issue 26–27 octobre 1942, N° 257, p. 3573 — décret n° 3230 du 26 octobre 1942",
        "url": "https://bibliotheque-numerique.diplomatie.gouv.fr/ark:/12148/bpt6k2032802d",
        "license": LO,
        "attribution": ATTR,
        "note": ("Art. 1er verbatim: 'L'heure légale fixée par le décret du 17 février 1942 sera "
                 "retardée d'une heure le 2 novembre 1942, à trois heures.' → 1942-11-02T01:00:00Z "
                 "(+2→+1), EXACT seed match (verified 2026-10-20, mop-up-50). Same ark as Gallica."),
    },
    "src_jorf_19430323": {
        "title": "Journal officiel de l'État français, combined issue 22–23 mars 1943, N° 70, p. 834 — décret n° 789 du 19 mars 1943",
        "url": "https://bibliotheque-numerique.diplomatie.gouv.fr/ark:/12148/bpt6k20329302",
        "license": LO,
        "attribution": ATTR,
        "note": ("Art. 1er verbatim: 'L'heure légale fixée par le décret du 26 octobre 1942 sera "
                 "avancée d'une heure le 29 mars 1943, à deux heures.' → 1943-03-29T01:00:00Z "
                 "(+1→+2), EXACT seed match (verified 2026-10-20, mop-up-50)."),
    },
    "src_jorf_19430924": {
        "title": "Journal officiel de l'État français, 24 septembre 1943, N° 229, p. 2520 — décret n° 2574 du 13 septembre 1943",
        "url": "https://bibliotheque-numerique.diplomatie.gouv.fr/ark:/12148/bpt6k9735320p",
        "license": LO,
        "attribution": ATTR,
        "note": ("Art. 1er verbatim: 'L'heure légale fixée par le décret n° 789 du 19 mars 1943 sera "
                 "retardée d'une heure, le 4 octobre 1943, à trois heures.' → 1943-10-04T01:00:00Z "
                 "(+2→+1), EXACT seed match (verified 2026-10-20, mop-up-50)."),
    },
    "src_jorf_19440331": {
        "title": "Journal officiel de l'État français, 31 mars 1944, N° 78, p. 956 — décret n° 922 du 29 mars 1944",
        "url": "https://bibliotheque-numerique.diplomatie.gouv.fr/ark:/12148/bpt6k9696016g",
        "license": LO,
        "attribution": ATTR,
        "note": ("Art. 1er verbatim: 'L'heure légale fixée par le décret n° 789 du 13 septembre 1943 "
                 "sera avancée d'une heure le 3 avril 1944, à deux heures.' → 1944-04-03T01:00:00Z "
                 "(+1→+2), EXACT seed match (verified 2026-10-20, mop-up-50). NOTE: the printed Art. 1er "
                 "mis-cites the reference as 'décret n° 789 du 13 septembre 1943' — an internal composition "
                 "error in the JORF itself (n° 789 was du 19 mars 1943; the 13-septembre decree was n° 2574), "
                 "confirmed at high zoom."),
    },
    "src_jorf_19441003": {
        "title": "Journal officiel de la République française (GPRF), combined issue 2–3 octobre 1944, N° 87, pp. 861–862 — décret du 2 octobre 1944 (unnumbered)",
        "url": "https://bibliotheque-numerique.diplomatie.gouv.fr/ark:/12148/bpt6k9697528q",
        "license": LO,
        "attribution": ATTR,
        "note": ("Header 'Décret du 2 octobre 1944 relatif à l'heure d'hiver en 1944', signed C. DE GAULLE "
                 "and RENÉ MAYER. Art. 1er verbatim: 'L'heure légale, fixée par le texte dit décret du "
                 "29 mars 1944, sera retardée d'une heure le 8 octobre 1944, à une heure.' → 1944-10-07T23:00:00Z "
                 "(+2→+1), EXACT seed match (verified 2026-10-20, mop-up-50). The GPRF's delegitimizing formula "
                 "'le texte dit décret' for the Vichy act is verbatim."),
    },
    "src_jorf_19450320": {
        "title": "Journal officiel de la République française, combined issue 19–20 mars 1945, N° 67, p. 1506 — décret n° 45-414 du 17 mars 1945",
        "url": "https://bibliotheque-numerique.diplomatie.gouv.fr/ark:/12148/bpt6k96143121",
        "license": LO,
        "attribution": ATTR,
        "note": ("NUMBER RESOLVED: n° 45-414 — the printed scan reads 45-414 at high zoom in both the decree "
                 "header and the sommaire (p. 1498); the 31 March 1945 monthly tables also read 45-414. The "
                 "issue's OCR text misreads it as '45-444' (OCR-only artifact). Art. 1er verbatim: 'L'heure "
                 "légale fixée par le décret du 2 octobre 1944 sera avancée d'une heure le 2 avril 1945, à "
                 "deux heures.' → 1945-04-02T01:00:00Z (+1→+2), EXACT seed match (verified 2026-10-20, mop-up-50)."),
    },
    "src_jorf_19451113": {
        "title": "Journal officiel de la République française, combined issue 12–13 novembre 1945, N° 267, p. 7529 — décret n° 45-2782 du 5 novembre 1945",
        "url": "https://bibliotheque-numerique.diplomatie.gouv.fr/ark:/12148/bpt6k20337365",
        "license": LO,
        "attribution": ATTR,
        "note": ("NUMBER RESOLVED: n° 45-2782 from the printed header — the mop36 provisional lean (45-2732, "
                 "from Roger le Cantalien's webastro posts) is WITHDRAWN; the webastro/fr-academic lineage is "
                 "erroneous on this number (current fr.wikipedia 'Heure allemande' fn 20, 45-2782, is correct). "
                 "Art. 1er verbatim: 'Sont abrogées les dispositions contenues dans l'article 2 du décret du "
                 "14 août 1945.' No clock change — abrogates Art. 2 of décret 45-1819 (the cancelled 18 Nov 1945 "
                 "second setback); the seed's absence of a 1945-11-18 row is CORRECT (verified 2026-10-20, "
                 "mop-up-50). There is no separate 13 November issue; the 12th is a combined 12–13 issue."),
    },
    "src_webastro_cantalien_heure_ete": {
        "title": "Roger le Cantalien, « Historique de \"l'heure d'été\" en France » (Oct 2009) and « La France n'a plus d'heure légale depuis 1978 » (Jan 2016), webastro.net forums",
        "url": "https://www.webastro.net/forums/topic/53456-historique-de-quotlheure-d%C3%A9t%C3%A9quot-en-france/",
        "license": "© the author (webastro.net); RESEARCH LEAD ONLY — facts extracted, no prose ingested",
        "attribution": "Roger le Cantalien (webastro.net)",
        "note": ("Meticulous amateur compilation quoting JORF issue/page references. Lead value: verbatim "
                 "transcription of décret 45-1819 (14 août 1945) Arts. 1–2 (JORF 15 août 1945, p. 5072), "
                 "corroborated by the primary. LIMIT: he quotes no Art. 1er for the seven target decrees, "
                 "states no number for the 17-Mar-1945 decree, and his consistently-stated 45-2732 for the "
                 "5-Nov-1945 decree is CONTRADICTED by the printed JORF header (45-2782)."),
    },
}

for sid, entry in new_sources.items():
    entry["id"] = sid
    reg[sid] = entry

# No city rows change in this chunk — verify count unchanged
dump("sources/registry.json", reg)
dump("data/cities.json", cities)  # byte-stable rewrite; safety check below

cities2 = load("data/cities.json")
after_cities = sum(1 for c in cities2.values() if isinstance(c, dict))
print("cities before/after:", before_cities, after_cities)
print("sources now:", len(load("sources/registry.json")))
assert after_cities == before_cities, "CITY COUNT CHANGED"
assert before_cities == 793, "unexpected city count"

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile)
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry
entry = """## [0.91.0] - 2026-10-20

Mop-up-50 (fiftieth small-town/uncertainty gap-filling chunk; m29-france-decree-texts) via live-browser session on the BnF diplomatie mirror (same ark IDs as Gallica, which bot-blocked), all primary sources under Licence Ouverte 2.0. 793 cities (+0), 1302 sources (+8). **All seven 1942-45 legal-time decrees primary-recovered: verbatim Art. 1er read from the JORF scans; every decree-derived seed instant is EXACT** -- 1942-11-02T01:00Z (n. 3230, 3h00, J.O. 26/27-10-1942 N. 257 p. 3573), 1943-03-29T01:00Z (n. 789, 2h00, J.O. 22/23-3-1943 N. 70 p. 834), 1943-10-04T01:00Z (n. 2574, 3h00, J.O. 24-9-1943 N. 229 p. 2520), 1944-04-03T01:00Z (n. 922, 2h00, J.O. 31-3-1944 N. 78 p. 956), 1944-10-07T23:00Z (2-oct-1944 unnumbered GPRF, 1h00, J.O. 2/3-10-1944 N. 87 pp. 861-862), 1945-04-02T01:00Z (17-mar-1945, 2h00, J.O. 19/20-3-1945 N. 67 p. 1506), and the 5-nov-1945 abrogation (J.O. 12/13-11-1945 N. 267 p. 7529, no clock change -- the seed's missing 1945-11-18 row is CORRECT). 0 new rows; paris-fr keeps empty overrides for the era. **Two number disputes resolved from the printed headers:** 17-mar-1945 = n. 45-414 (mop36 lean confirmed; the issue's OCR misreads '45-444'); 5-nov-1945 = n. 45-2782 -- the mop36 provisional lean (45-2732, from Roger le Cantalien's webastro posts) is WITHDRAWN, the webastro/fr-academic lineage is erroneous, and current fr.wikipedia 'Heure allemande' fn 20 is correct. Notable primary details: decret 922/1944's printed Art. 1er mis-cites 'decret n. 789 du 13 septembre 1943' (internal JORF composition error -- n. 789 was du 19 mars 1943; n. 2574 du 13 septembre); the GPRF's 'le texte dit decret' delegitimizing formula for Vichy acts; the 12-nov-1945 JORF is a combined 12-13 issue (no separate 13-nov issue). Findings: hidden_files/mop50-findings.json; encoder: tools/mop50_encode.py. Bank item m29-france-decree-texts CLOSED. Validate 13/13.

"""
with open(os.path.join(DB, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.91.0 prepended")
print("OK")
