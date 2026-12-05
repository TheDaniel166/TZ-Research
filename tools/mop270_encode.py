#!/usr/bin/env python3
"""mop270_encode.py — mop-up-270 (Rubtsovsk/Siberia open legs L270-1..9).

Coordinator + 3 text-tier passes + 2 parent live-browser sessions.
0 data rows. Registry-only: (1) EBID node 395406 (9 Feb 1931 decree No.107,
closing mop-269's L270-3 register instruction — 357821/357955 were registered
in mop-269; 395406 was not); (2) WorldCat Dolgov 1956 title pages (parent
live-browser leg: print-only holdings, no digitised copy anywhere).

CHANGELOG / research_progress / daily log are the parent's close-out steps
(browser task 2 + Aprelev OCR sweep still pending at encode time).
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
before_sources = len(reg)

LIC = "Public domain (official document of the RSFSR/USSR; EBID digitisation)"
ATTR = "Electronic Library of Historical Documents (EBID) / docs.historyrussia.org"

new_sources = {
    "src_ebid_decree_1931_no107": {
        "title": "Decree No.107 'On the introduction of time reckoning according to the international system of time zones' (SNK USSR, 9 Feb 1931) — EBID node 395406",
        "url": "https://docs.historyrussia.org/ru/nodes/395406",
        "license": LIC,
        "attribution": ATTR,
        "note": ("Node verified 2026-11-16 (mop-up-269 Pass A, EBID metadata + OCR "
                 "excerpt): cites the 1924 time decree as published in 'Vestnik "
                 "TsIK, SNK i STO SSSR 1924 g. No.4, st.132' — a second, distinct "
                 "Vestnik locator (mop-266's was No.1 art.10). HYPOTHESIS ONLY "
                 "(mop-270 Pass A, strengthened by three new bracketing anchors "
                 "No.2 art.24 / No.2 art.31 / No.6 art.208): No.1 art.10 = 17 Jan "
                 "1924 decree (node 357821) and No.4 art.132 = 15 Mar 1924 decree "
                 "(node 357955); no source yet names either decree beside its "
                 "Vestnik locator — do NOT cite either locator as verified. EBID "
                 "was unreachable in mop-270 (search DNS/timeout; node 357821 HTTP "
                 "502 x3 — transient outages, not negatives). Registry entry only; "
                 "no rows changed."),
    },
    "src_worldcat_dolgov_1956": {
        "title": "WorldCat title pages for Dolgov 1956 'Poyasnoe vremya i novye granitsy chasovykh poyasov' (OCLC 1603929648, OCLC 248780516)",
        "url": "https://search.worldcat.org/title/248780516",
        "license": "catalog record; facts extracted only",
        "attribution": "WorldCat",
        "note": ("LEAD ONLY — bibliographic verification (mop-up-270 parent "
                 "live-browser leg, 2026-11-16, 11:15-11:23 AM EST): title search "
                 "returned exactly 2 records, both Print Book, Russian, 1956, "
                 "neither with a digitised copy or 'View online' link. OCLC "
                 "1603929648: author Petr Nikolaevich Dolgov, 'B. i., Moskva, "
                 "1956'; 1 library: National Library of Armenia, Yerevan. OCLC "
                 "248780516: subtitle ': karta chasovykh poyasov SSSR'; '[Tekst "
                 "sostavlen P.N. Dolgovym]. Komitet standartov, mer i "
                 "izmeritelnykh priborov pri Sovete ministrov SSSR. "
                 "Mezhvedomstvennaya Komissiya edinoy sluzhby vremeni, P. N. "
                 "Dolgov'; 3 libraries: SUB Hamburg, SUB Gottingen, FU Berlin "
                 "Universitatsbibliothek. Record 2 is the closest match to the "
                 "requested imprint (same issuing bodies; a map of USSR time "
                 "zones). Neither record names editor G.D. Burdun in the displayed "
                 "fields; neither gives pagination or a Moscow place of "
                 "publication — Burdun editorship still rests on the IANA tz "
                 "thread / tzdata comment, not on WorldCat. TSU Scientific "
                 "Library copy (mop-269 Pass C) is NOT in WorldCat — a fourth "
                 "holding, still the only known copy in Russia. No digitised copy "
                 "found anywhere. RSL (search.rsl.ru) and NLR (nlr.ru / "
                 "primo.nlr.ru) catalogues were unreachable from that browser "
                 "(DNS/timeout) — holdings unknown, not 'not found'. No data "
                 "ingested. Do not re-run the WorldCat title search without a "
                 "new angle."),
    },
}

for sid, entry in new_sources.items():
    entry["id"] = sid
    assert sid not in reg, f"duplicate source id {sid}"
    reg[sid] = entry

dump("sources/registry.json", reg)

cities2 = load("data/cities.json")
after_cities = sum(1 for c in cities2.values() if isinstance(c, dict))
print("cities before/after:", before_cities, after_cities)
print("sources before/after:", before_sources, len(reg))
assert after_cities == before_cities, "CITY COUNT CHANGED"
assert before_cities == 832, "unexpected city count"

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile)
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
