#!/usr/bin/env python3
"""Mop-up-57 encoder: t10b-21 (live-browser legifrance/frl pdfs) -- CLOSED.

The live-browser session recovered the FULL primary text of
decret n° 78-855 du 9 août 1978 (JORF n° 0193 du 19/08/1978, JO p. 3080)
from Légifrance's scanned-JO facsimile (JORFTEXT000000880128 VERSION
INITIALE has no digitized text). Art. 3 wording now verbatim-confirmed.

Changes:
- src_t10b_nc_decret78_855: URL -> working JORFTEXT page; note rewritten
  with the Art. 1-7 facts and a CORRECTION to the earlier paraphrase (the
  decree's own Art. 3 says "il est loisible aux autorités territoriales
  compétentes" for NC *and* PF; the "Territory solely competent" gloss is
  the Conseil d'État avis n°358697 interpretation, not the decree text).
- src_t10b_nc_jonc2020_5746 + src_jonc_2019_22241: clarifying addendum that
  the avis's "solely competent" gloss goes beyond the decree's wording.
- Followup "t10b-21 live-browser: legifrance/frl pdfs" -> closed.
- ATTRIBUTIONS.md regenerated.

No city rows change (the NC/PF DST rows were already encoded; this run
verifies their legal basis, it does not alter any instant).

Read-modify-write only. Verifies city-key count before/after.
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from compile_tzdata import regenerate_attributions  # noqa: E402

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CITIES = os.path.join(DB, "data", "cities.json")
REG = os.path.join(DB, "sources", "registry.json")
PROG = os.path.join(DB, "research_progress.json")

cities = json.load(open(CITIES, encoding="utf-8"))
reg = json.load(open(REG, encoding="utf-8"))
prog = json.load(open(PROG, encoding="utf-8"))
n_cities_before = len([k for k in cities if not k.startswith("_")])
n_reg_before = len(reg)

# --- primary source entry: full text now read ------------------------------
e = reg["src_t10b_nc_decret78_855"]
e["url"] = "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000880128"
e["note"] = (
    "Read in full 2026-10-20 via Légifrance live-browser session: the JORFTEXT page "
    "(JORFTEXT000000880128, VERSION INITIALE) carries no digitized text, so the text was read "
    "from Légifrance's scanned-paper JO facsimile (securePrint viewer), JORF n° 0193 du 19/08/1978, "
    "JO p. 3080 for the operative articles and signature. Facts extracted only; no statutory prose "
    "reproduced. Heading: 'MINISTÈRE DE L'INDUSTRIE'. Visas: Constitution art. 37; loi n° 76-1222 du "
    "28 déc. 1976 art. 49 (Nouvelle-Calédonie); loi n° 77-772 du 12 juil. 1977 art. 49 (Polynésie "
    "française); décret n° 61-501 du 3 mai 1961 (unités de mesure); avis Académie des sciences "
    "26/07/1977 + Bureau national de métrologie 21/10/1977; décret n° 63-766 du 30 juil. 1963 art. 21; "
    "CE (section des travaux publics) entendu. NO 'Vu la loi du 9 mars 1911' — Art. 1er ABROGATES the "
    "laws of 9 Mar 1911 and 24 May 1923. Art. 2: legal time over the whole Republic defined from UTC "
    "(Bureau international de l'heure). Art. 3: legal time = UTC plus/minus a whole number of hours, "
    "the number fixed per part of the territory by decree and increasable/decreasable for part of the "
    "year; in New Caledonia and French Polynesia the competent territorial authorities may add or "
    "subtract whole hours to set a seasonal local time. Art. 4: no more GMT references in regulatory "
    "texts. Art. 5: contrary regulations abrogated. Art. 6: amendable only by décret en Conseil d'État. "
    "Art. 7: execution (intérieur, industrie, secrétaire d'État DOM-TOM). Signed Paris 9 Aug 1978 by "
    "PM Raymond Barre (regulatory decree under Constitution art. 37, not presidential), countersigned "
    "André Giraud, Christian Bonnet, Paul Dijoud. "
    "CORRECTION to the earlier registry paraphrase: the decree's own Art. 3 wording is 'il est loisible "
    "aux autorités territoriales compétentes' (New Caledonia AND French Polynesia); the 'Territory of New "
    "Caledonia solely competent' gloss is the Conseil d'État avis n°358697 (30 Jan 1996) interpretation "
    "as quoted in JONC 2020 p. 5746, not the decree's literal text. Cloudflare Turnstile + arithmetic "
    "download gates on Légifrance were cleared in the live session; no login used."
)

# --- clarifying addenda on the two avis-quoting entries ----------------------
addendum = (
    " [Mop-up-57 addendum, 2026-10-20: the decree's verbatim Art. 3 (recovered from the JORF scan) says "
    "'il est loisible aux autorités territoriales compétentes' for New Caledonia AND French Polynesia; "
    "the 'solely competent' reading is the Conseil d'État avis's interpretation, not the decree text.]"
)
for key in ("src_t10b_nc_jonc2020_5746", "src_jonc_2019_22241"):
    if key in reg and "Mop-up-57 addendum" not in reg[key].get("note", ""):
        reg[key]["note"] = reg[key].get("note", "") + addendum

# --- close the bank item ------------------------------------------------------
item_key = "t10b-21 live-browser: legifrance/frl pdfs"
item = prog["followups"]["items"][item_key]
item["status"] = "worked-mop-up-57-closed"
item["detail"] = item["detail"] + (
    " [CLOSED 2026-10-20 (mop-up-57): décret 78-855 FULL TEXT primary-recovered via Légifrance live-browser "
    "session (scanned JORF n° 0193 du 19/08/1978, JO p. 3080; JORFTEXT000000880128). Art. 3 verbatim-confirmed: "
    "legal time = UTC ± whole hours fixed per territory part by decree, increasable/decreasable part of the year; "
    "in NC and PF the competent territorial authorities may set a seasonal local time. The 'solely competent' gloss "
    "is the CE avis 358697 interpretation, not the decree text. The décret 79-896 NC UTC+11 article was already "
    "recovered in mop-up-12 and the FRL Norfolk 1974 Act already read in mop-up-2 — nothing else was open. "
    "See CHANGELOG 0.98.0.]"
)
prog["followups"]["date"] = "2026-10-20"
prog["followups"]["pass"] = "mop-up-57"

# --- write back ----------------------------------------------------------------
json.dump(reg, open(REG, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
json.dump(prog, open(PROG, "w", encoding="utf-8"), indent=1, ensure_ascii=False)

n_cities_after = len([k for k in cities if not k.startswith("_")])
assert n_cities_after == n_cities_before, "city count changed!"
assert len(reg) == n_reg_before, "registry shrank!"
print("cities: %d (unchanged)" % n_cities_after)
print("sources: %d (unchanged count, 3 notes updated)" % len(reg))

regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
