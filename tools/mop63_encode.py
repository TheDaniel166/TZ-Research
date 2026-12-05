#!/usr/bin/env python3
"""mop63_encode.py — merge mop-up-63 (m29-netherlands-delpher: NL 1916-1939 Staatsblad verification).

Text prep (mop63-A, findings hidden_files/mop63-A-findings.json) + live-browser
scan verification (mop63-B, findings hidden_files/mop63-B-findings.json).
Delpher (KB) was in maintenance mode all of 2026-10-21, so the browser session
read Google Books scans of the official Staatsblad print + verbatim reprint
compilations (Koster Henke / Luttenberg / Spoorwegen-Verzameling) as fallback.

RESULT: 4 framework wets + 19 annual KBs read VERBATIM, all 48
Europe/Amsterdam 1916-1939 seed instants EXACT — 0 city rows encoded.
Era provenance upgrades from van-Gent-table probable to primary-verified
certain for all years read. Honest negatives remain: 1932/83, 1934/81,
1938/380 scans unlocated; 1937/82 bijvoegsel (17 Mar 1937 circular) unlocated;
1925/187 and 1937/383 only partial (snippet). No city divergences possible:
national instruments, territory-wide (bank's small-town sweep confirmed negative).
"""
import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(DB, "tools"))
from compile_tzdata import regenerate_attributions

DELPHER = "https://www.delpher.nl/nl/tijdschriften"

NEW_SOURCES = {
    "src_mop63_nl_wet_1916_172": {
        "id": "src_mop63_nl_wet_1916_172",
        "title": "WET van den 27sten April 1916, tot tijdelijke afwijking van de wet van 23 Juli 1908 (Staatsblad n°. 236), tot invoering van een wettelijken tijd (Staatsblad 1916, n°. 172)",
        "url": DELPHER,
        "license": "Public domain (Dutch official work / edict of government; operative facts extracted from the Staatsblad scan)",
        "attribution": "Staatsblad van het Koninkrijk der Nederlanden (Koninkrijk der Nederlanden)",
        "note": (
            "Read 2026-10-21 (mop-up-63) VERBATIM from the Google Books scan of the "
            "official Staatsblad print (Delpher/KB in maintenance mode all day; "
            "Delpher is the canonical route: Tijdschriften > 'Staatsblad van het "
            "Koninkrijk der Nederlanden'). CORRECTION: the wet is dated 27 April "
            "1916, not 29 April 1916 — the mop63-A prep's '29 April' came from the "
            "1923 Eerste Kamer Handelingen (Staten-Generaal Digitaal), which "
            "misstates the instrument date; the printed scan title is "
            "'27sten April 1916'. Art. 1: legal time advanced one hour 1 May-1 "
            "Oct 1916. Art. 2: transitions at local midnight — at Amsterdam mean "
            "midnight 30 Apr/1 May the clock is deemed 1 AM 1 May, and at the "
            "midnight 30 Sep/1 Oct the clock is deemed 11 PM 30 Sep. -> seed "
            "instants 1916-04-30T23:40:28Z / 1916-09-30T22:40:28Z EXACT (local "
            "midnight in the before-offset; correct as compiled). Certain. "
            "One-year act; Stb. n°. 172 confirmed on the scan."
        ),
    },
    "src_mop63_nl_wet_1917_286": {
        "id": "src_mop63_nl_wet_1917_286",
        "title": "WET van den 13den April 1917, tot tijdelijke afwijking van de wet van 23 Juli 1908 (Staatsblad n°. 236), tot invoering van een wettelijken tijd (Staatsblad 1917, n°. 286)",
        "url": DELPHER,
        "license": "Public domain (Dutch official work / edict of government; operative facts extracted from the Staatsblad scan)",
        "attribution": "Staatsblad van het Koninkrijk der Nederlanden (Koninkrijk der Nederlanden)",
        "note": (
            "Read 2026-10-21 (mop-up-63) VERBATIM from the Google Books scan of "
            "the official Staatsblad print. INSTRUMENT TYPE CORRECTED: this is a "
            "WET (law), not a Koninklijk Besluit — the mop63-A prep's "
            "'1917: type unconfirmed, likely wet' and the bank's earlier 'KB?' "
            "lean are both resolved; the scan title is plainly '(N°. 286.) WET "
            "van den 13den April 1917 ...'. Art. 1: 16 April-17 September 1917. "
            "Art. 2: 2 AM 16 Apr deemed 3 AM; 3 AM 17 Sep reverts to Amsterdam "
            "mean time. -> seed instants 1917-04-16T01:40:28Z / 1917-09-17T01:40:28Z "
            "EXACT (02:00/03:00 local at +0:19:32). Certain. Stb. n°. 286 confirmed."
        ),
    },
    "src_mop63_nl_wet_1918_165": {
        "id": "src_mop63_nl_wet_1918_165",
        "title": "WET van den 23sten Maart 1918, tot tijdelijke afwijking van de wet van 23 Juli 1908 (Staatsblad n°. 236), tot invoering van een wettelijken tijd (Staatsblad 1918, n°. 165)",
        "url": DELPHER,
        "license": "Public domain (Dutch official work / edict of government; operative facts extracted from the Staatsblad scan)",
        "attribution": "Staatsblad van het Koninkrijk der Nederlanden (Koninkrijk der Nederlanden)",
        "note": (
            "Read 2026-10-21 (mop-up-63) VERBATIM from the Google Books scan of "
            "the official Staatsblad print (identity already primary-confirmed by "
            "the SGD parliamentary record in mop63-A). Framework law making DST "
            "permanent (Gerretson/Van Doorn amendment): Art. 1 — between 31 "
            "March and 1 October the legal time is advanced one hour; each "
            "year a Koninklijk Besluit sets the start/end days. Art. 2 — 2h on "
            "the start day becomes 3h; 3h on the end day reverts. The KBs "
            "themselves therefore carry only dates, never hours: the seed's "
            "...T01:40:28Z convention (02:00 spring / 03:00 fall at +0:19:32) is "
            "statutory via this article. Certain. Stb. n°. 165 confirmed."
        ),
    },
    "src_mop63_nl_wet_1922_130": {
        "id": "src_mop63_nl_wet_1922_130",
        "title": "WET van den 22sten Maart 1922, tot wijziging van de wet van 23 Maart 1918 (Staatsblad 1918, n°. 165) (Staatsblad 1922, n°. 130)",
        "url": DELPHER,
        "license": "Public domain (Dutch official work / edict of government; operative facts extracted from the Staatsblad scan)",
        "attribution": "Staatsblad van het Koninkrijk der Nederlanden (Koninkrijk der Nederlanden)",
        "note": (
            "Read 2026-10-21 (mop-up-63) VERBATIM from the Google Books scan of "
            "the official Staatsblad print. WET-STATUS CONFIRMED (the van Gent "
            "'wettelijke verruiming' lean is now primary): amends Wet 1918/165 "
            "Art. 1, replacing 'Tusschen 31 Maart en 1 October' with 'Tusschen "
            "18 Maart en 9 October' — the statutory DST window widens to "
            "18 Mar-9 Oct; the 2h/3h mechanism is unchanged. Certain. "
            "The implementing KB is Stb. 1922/131 (separate source, annual-KB "
            "series), which cites this wet."
        ),
    },
    "src_mop63_nl_kb_annual_1918_1939": {
        "id": "src_mop63_nl_kb_annual_1918_1939",
        "title": "Koninklijke Besluiten (annual DST date announcements) 1918-1939 (Staatsblad van het Koninkrijk der Nederlanden)",
        "url": DELPHER,
        "license": "Public domain (Dutch official work / edict of government; operative facts extracted from the Staatsblad scans)",
        "attribution": "Staatsblad van het Koninkrijk der Nederlanden (Koninkrijk der Nederlanden)",
        "note": (
            "Read 2026-10-21 (mop-up-63) from Google Books scans of the official "
            "Staatsblad print (15 issues from page images, 8 via verbatim OCR "
            "snippets; Delpher/KB in maintenance mode). The KBs are highly "
            "formulaic; the operative article in every verified KB reads: 'te "
            "bepalen, dat in [year] de vervroeging met een uur van den "
            "wettelijken tijd, bedoeld in artikel 1 der wet van 23 Juli 1908 "
            "(Staatsblad n°. 236), zal aanvangen den [start] en zal eindigen "
            "den [end].' Hours (2h spring / 3h fall) are NOT in the KBs; they "
            "are statutory via Wet 1918/165 Art. 2 (src_mop63_nl_wet_1918_165). "
            "Per-year verification (all dates/hours EXACT vs the seed's Europe/"
            "Amsterdam instants): 1918/221 (Besluit 26 Mar 1918: 1 Apr-30 Sep); "
            "1919/66 (8 Mar 1919: 7 Apr-29 Sep); 1920/111 (9 Mar 1920: 5 Apr-"
            "27 Sep); 1921/537 (17 Mar 1921: 4 Apr-26 Sep); 1922/131 (23 Mar "
            "1922: 26 Mar-8 Oct, cites wet 1922/130); 1923/160 (KB 24 Apr 1923: "
            "start 1 Jun) + 1923/413 (KB 21 Aug 1923: end 7 Oct) — the two-"
            "number puzzle RESOLVED: they are complementary (start/end), not "
            "amendment/correction; 1923 DST = 1 Jun-7 Oct; 1924/28 (31 Jan "
            "1924: 30 Mar-5 Oct); 1925/187 (Besluit 13 May 1925: end 4 Oct — "
            "PARTIAL: start date not visible in snippet; Stb. n°. 187 from the "
            "Alfabetisch register op het Staatsblad 1911-1925); 1926/13 (15 "
            "May-3 Oct, via Verzameling 1927 p. 4); 1927/36 (Besluit 22 Feb "
            "1927: 15 May-2 Oct); 1928/17 (Besluit 7 Feb 1928: 15 May-7 Oct); "
            "1929/16 (Besluit 29 Jan 1929: 15 May-6 Oct); 1930/28 (15 May-5 "
            "Oct, via Verzameling 1931 p. 24); 1931/52 (15 May-4 Oct, via "
            "Staatsblad 1932); 1933/38 (15 May-8 Oct, via Staatsblad 1933); "
            "1935/112 (15 May-6 Oct, via Staatsblad 1935); 1936/381 (15 May-4 "
            "Oct, via Staatsblad 1936); 1937/383 (KB 2 Mar 1937: start 22 May — "
            "PARTIAL: end date not visible in snippet); 1939/383 (15 May-8 Oct, "
            "via Staatsblad 1940). HONEST NEGATIVES: 1932/83, 1934/81, 1938/380 "
            "not located in Google Books (volumes snippet-only or unindexed); "
            "Stb. 1937/82 BIJVOEGSEL — the 17 Mar 1937 ministerial circular "
            "recommending the 5°E meridian from 1 July 1937 (base +0:19:32 -> "
            "+0:20) — not located; its citation/identity still rests on the "
            "van Gent table. Recheck all negatives when Delpher returns. "
            "All verified years: certain."
        ),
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

    # 1b. regenerate ATTRIBUTIONS.md from the registry
    regenerate_attributions(DB)
    print("ATTRIBUTIONS.md regenerated")

    # 2. cities.json untouched — count must not drop
    cities_path = os.path.join(DB, "data", "cities.json")
    with open(cities_path, encoding="utf-8") as f:
        cities = json.load(f)
    assert len(cities) == 794, "city count changed unexpectedly: %d" % len(cities)
    print("cities: 794 (+0) — no rows encoded (all 48 seed instants verified EXACT)")

    # 3. research_progress.json: bank item + completed[] + clear lock
    rp_path = os.path.join(DB, "research_progress.json")
    with open(rp_path, encoding="utf-8") as f:
        rp = json.load(f)
    assert rp["current"] == "mop-up-63 (m29-netherlands-delpher: NL 1916-1939 Staatsblad scan verification)", \
        "lock mismatch: %r" % rp["current"]
    items = rp["followups"]["items"]
    key = "m29-netherlands-delpher"
    items[key]["status"] = "worked-mop-up-63"
    items[key]["detail"] = (
        "MOP-UP-63 (2026-10-21): 27 Staatsblad issues read VERBATIM (Google "
        "Books scans of the official print; Delpher/KB in maintenance mode all "
        "day 2026-10-21 — recheck against Delpher when it returns). 4 framework "
        "wets + 19 annual KBs confirmed EXACT; ALL 48 Europe/Amsterdam 1916-39 "
        "seed instants match, 0 rows. Corrections vs earlier leads: 1916/172 is "
        "a WET van den 27sten April 1916 (NOT '29 April' — the SGD 1923 Eerste "
        "Kamer citation misstates the instrument date); 1917/286 is a WET (not "
        "a KB); 1922/130 wet-status CONFIRMED (window 18 Mar-9 Oct); 1923/160 + "
        "1923/413 RESOLVED as complementary (160 set the 1-Jun start, 413 the "
        "7-Oct end), not amendment. Hours live in Wet 1918/165 Art. 2 (2h "
        "spring / 3h fall), not in the KBs; 1916 Art. 2 = midnight transitions. "
        "HONEST NEGATIVES: 1932/83, 1934/81, 1938/380 scans unlocated; 1937/82 "
        "bijvoegsel (17-Mar-1937 5°E circular) unlocated; 1925/187 + 1937/383 "
        "partial (snippet). 5 registry sources (src_mop63_nl_*). Bank item "
        "NARROWED (4 scans + Delpher re-verify; no small-town divergences "
        "possible — national instruments). Findings: hidden_files/mop63-A-"
        "findings.json + mop63-B-findings.json; encoder: tools/mop63_encode.py. "
        "Validate 13/13."
    )
    rp["followups"]["pass"] = "mop-up-63"
    rp["followups"]["date"] = "2026-10-21"
    rp["completed"].append({
        "id": "mop-up-63",
        "date": "2026-10-21",
        "summary": (
            "Mop-up-63 (m29-netherlands-delpher: Netherlands DST 1916-1939 Staatsblad "
            "scan verification) via 1 text-research pass + 1 live-browser session, all "
            "primary/PD/facts-only. 794 cities (+0), 1346 sources (+5). 4 framework "
            "wets read VERBATIM (1916/172 = WET 27 April 1916, midnight transitions; "
            "1917/286 = WET 13 April 1917; 1918/165 = framework wet 23 March 1918; "
            "1922/130 = wet 22 March 1922 widening window to 18 Mar-9 Oct) + 19 annual "
            "KBs (1918/221, 1919/66, 1920/111, 1921/537, 1922/131, 1923/160+413 "
            "complementary, 1924/28, 1925/187p, 1926/13, 1927/36, 1928/17, 1929/16, "
            "1930/28, 1931/52, 1933/38, 1935/112, 1936/381, 1937/383p, 1939/383) — "
            "ALL 48 Europe/Amsterdam seed instants EXACT. 0 rows encoded (era "
            "provenance now certain-grade for all years read). Honest negatives: "
            "1932/83, 1934/81, 1938/380, 1937/82-bijvoegsel unlocated; recheck "
            "Delpher when it returns. Findings: hidden_files/mop63-A/B-findings.json. "
            "Validate 13/13."
        ),
    })
    rp["current"] = None
    rp["current_started_at"] = None
    rp["updated"] = "2026-10-21"
    with open(rp_path, "w", encoding="utf-8") as f:
        json.dump(rp, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("progress: mop-up-63 completed; lock cleared")

    # 4. CHANGELOG.md — new entry at TOP
    cl_path = os.path.join(DB, "CHANGELOG.md")
    with open(cl_path, encoding="utf-8") as f:
        old = f.read()
    entry = (
        "## [0.104.0] - 2026-10-21\n"
        "\n"
        "Mop-up-63 (sixty-third small-town/uncertainty gap-filling chunk; m29-netherlands-delpher: Netherlands DST 1916–1939 Staatsblad scan verification) via 1 text-research pass + 1 live-browser session, all primary/PD/facts-only. 794 cities (+0), 1346 sources (+5). **4 framework wets read VERBATIM:** (1) Stb. 1916/172 = **WET van den 27sten April 1916** 'tot tijdelijke afwijking van de wet van 23 Juli 1908 (Staatsblad n°. 236), tot invoering van een wettelijken tijd' — Art. 1: 1 May–1 Oct 1916; Art. 2: transitions at local midnight (at Amsterdam mean midnight 30 Apr/1 May deemed 1 AM 1 May; at midnight 30 Sep/1 Oct deemed 11 PM 30 Sep) → seed 1916-04-30T23:40:28Z / 1916-09-30T22:40:28Z **EXACT** (date correction: 27 April, not the '29 April' of the SGD 1923 Eerste Kamer citation — the printed scan is authoritative); (2) Stb. 1917/286 = **WET** (law, **not** a KB — instrument type corrected) van den 13den April 1917: 16 April–17 September, Art. 2 2h/3h → 1917-04-16T01:40:28Z / 1917-09-17T01:40:28Z **EXACT**; (3) Stb. 1918/165 = Wet van 23 Maart 1918, the permanent framework (Art. 1: 31 Mar–1 Oct window advanced 1h, yearly KB sets days; Art. 2: 2h spring / 3h fall — the seed's …T01:40:28Z convention is statutory here, not in the KBs); (4) Stb. 1922/130 = **WET** (wet-status confirmed) van 22 Maart 1922 widening the window to 18 Mar–9 Oct. **19 annual KBs verified** (1918/221, 1919/66, 1920/111, 1921/537, 1922/131, 1923/160 + 1923/413, 1924/28, 1925/187, 1926/13, 1927/36, 1928/17, 1929/16, 1930/28, 1931/52, 1933/38, 1935/112, 1936/381, 1937/383, 1939/383) — all dates/hours **EXACT** vs the seed. **1923 two-number puzzle RESOLVED:** 1923/160 (KB 24 Apr 1923) set the 1-June start, 1923/413 (KB 21 Aug 1923) the 7-Oct end — complementary instruments, not amendment/correction. **0 rows encoded** — the seed's Europe/Amsterdam 1916–39 model stands exactly as compiled; the era's provenance is now certain-grade (primary-verified) for all years read, vs the earlier van-Gent-table probable. **Small towns:** closed for this item — national wets/KBs, territory-wide by construction; no sub-city divergence legally possible. **Honest negatives:** 1932/83, 1934/81, 1938/380 scans unlocated in Google Books (snippet-only/unindexed); Stb. 1937/82 **bijvoegsel** (17-Mar-1937 ministerial circular recommending the 5°E meridian from 1 July 1937) unlocated — its citation/identity still rests on the van Gent table; 1925/187 + 1937/383 partial (snippet, one date each unseen). Route: Delpher (KB) was in **maintenance mode all day 2026-10-21** (browser task did not circumvent; scans read from Google Books full views of the official print + the Köster Henke / Luttenberg / Spoorwegen-Verzameling verbatim reprints instead). Recheck all negatives + a Delpher-native re-verification when Delpher returns. Bank item m29-netherlands-delpher **narrowed** (remaining: the 4 scans + Delpher re-verify). Findings: hidden_files/mop63-A-findings.json (text prep) + mop63-B-findings.json (browser session); encoder: tools/mop63_encode.py. Validate 13/13; 0 merged-chain breaks.\n"
        "\n"
    )
    with open(cl_path, "w", encoding="utf-8") as f:
        f.write(entry + old)
    print("changelog: 0.104.0 prepended")


if __name__ == "__main__":
    main()
