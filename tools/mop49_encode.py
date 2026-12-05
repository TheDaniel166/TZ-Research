#!/usr/bin/env python3
"""mop49_encode.py — mop-up-49 (m29-alsace-1918-hour).

Strasbourg's 1918 liberation clock-change hour recovered from a primary:
Strassburger neueste Nachrichten Nr. 272, 21 Nov 1918, front-page municipal
notice (dated Strasbourg, 20 Nov 1918): public municipal clocks set onto
French time 'morgen mittag 12 Uhr' (1918-11-21 12:00 local CET = 11:00Z),
set back to '11 Uhr 5 Minuten' per the OCR reading of the Gallica scan.

Metz and Mulhouse: no primary found after a full Gallica sweep
(Metzer Zeitung holdings end 1908; Neue Mülhauser Zeitung Nov-Dec 1918
negative) — rows stay estimated, notes record the negative.
"""
import json, os, datetime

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
before_total_rows = sum(len(c.get("overrides", [])) for c in cities.values() if isinstance(c, dict))

# 1. new primary source: the SNN municipal notice (PD, published 1918)
reg["src_mop49_snn_1918_11_21"] = {
    "title": "Strassburger neueste Nachrichten, Nr. 272, 21 Nov 1918, front page: municipal notice 'Bekanntmachung, betreffend Einführung der französischen Zeit an Stelle der mitteleuropäischen' (Strasbourg, 20 Nov 1918)",
    "url": "https://gallica.bnf.fr/ark:/12148/cb344124174/date1918 (issue 1918/11/21, N272; found via Gallica full-text search for 'zurückzustellen', Nov-Dec 1918)",
    "license": "Public domain in the US (published 1918, pre-1931); bare facts extracted only, no text reproduced",
    "note": "Mayor's notice: public municipal clocks to be brought onto French time 'morgen mittag 12 Uhr' (21 Nov 1918, 12:00 noon local CET) and 'demgemäß auf 11 Uhr 5 Minuten zurückgestellt' (set back to 11:05 per the Gallica OCR reading); municipal offices, works and schools henceforth on French time. The 55-minute detail (11:05 rather than 11:00) is as OCR-read; flag for higher-zoom page-image re-verification."
}

# 2. refresh the estimation-method source note: Strasbourg hour now pinned
mop34 = reg["src_mop34_alsace_1918_liberation"]
mop34["note"] = ("Estimation method: at the November 1918 liberation the Reichsland left German CET (+1) "
    "for French legal time (GMT+0 per the loi du 9 mars 1911). City dates follow the French entry dates "
    "(Mulhouse 17 Nov, Metz 19 Nov, Strasbourg 22 Nov 1918) from convergent secondary accounts. "
    "UPDATE 2026-10-20 (mop-up-49): Strasbourg's hour is now PRIMARY-PINNED -- municipal notice of "
    "20 Nov 1918 (SNN Nr. 272, 21 Nov 1918) set the city's public clocks to French time at 21 Nov 1918 "
    "12:00 noon local CET (11:00Z), a day BEFORE the French troops entered Strasbourg (22 Nov). "
    "Metz and Mulhouse hours remain unrecovered after a full Gallica sweep "
    "(Metzer Zeitung digitized holdings end 1908; Neue Mülhauser Zeitung Nov-Dec 1918 negative); "
    "their rows stay estimated at local midnight. Followup m29-alsace-1918-hour PARTIALLY CLOSED.")

# 3. strasbourg-fr: replace the estimated row with the primary-pinned one
sb = cities["strasbourg-fr"]
old = [r for r in sb["overrides"] if r.get("at_utc") == "1918-11-21T23:00:00Z"]
assert len(old) == 1, "expected exactly one 1918-11-21 estimated row on strasbourg-fr"
sb["overrides"] = [r for r in sb["overrides"] if r.get("at_utc") != "1918-11-21T23:00:00Z"]
sb["overrides"].append({
    "at_utc": "1918-11-21T11:00:00Z",
    "offset_before_s": 3600,
    "offset_after_s": 0,
    "abbr_before": "CET",
    "abbr_after": "WET",
    "kind": "decree",
    "source": "src_mop49_snn_1918_11_21",
    "certainty": "probable",
    "note": ("Primary: Strasbourg mayor's municipal notice dated 20 Nov 1918, front page of Strassburger "
        "neueste Nachrichten Nr. 272 (21 Nov 1918, Gallica). Public municipal clocks ordered onto French "
        "time 'morgen mittag 12 Uhr' -- 21 Nov 1918 12:00 noon local CET = 1918-11-21T11:00:00Z; "
        "municipal offices, works and schools henceforth on French time. The change took effect the day "
        "BEFORE French troops entered Strasbourg (22 Nov), correcting the entry-date coincidence. "
        "Printed setback reads 'auf 11 Uhr 5 Minuten zurückgestellt' (55 min, as OCR-read from the Gallica "
        "scan) rather than the expected full hour -- flagged: higher-zoom page-image re-verification needed "
        "before encoding any 3300s sub-hour model; offset modeled 3600->0. Certainty probable (contemporary "
        "primary, instant read from OCR of the scan).")
})
sb["overrides"].sort(key=lambda r: r["at_utc"])

# 4. metz-fr / mulhouse-fr: honest negative recorded, rows stay estimated
neg_note = (" 2026-10-20 (mop-up-49) honest negative after a full Gallica sweep: Metzer Zeitung digitized "
    "holdings END in 1908 (5,715 issues, 1871-1908) so no Nov-1918 issues exist there; Neue Mülhauser Zeitung "
    "Nov-Dec 1918 searched keyword-by-keyword ('zurückgestellt', 'Uhren', 'französische Zeit', 'Greenwich', "
    "etc.) -- no clock-change notice found; the only 'heure française' hit (1918/11/18) was a false positive "
    "('République française ... malheurs d'une guerre'). Row stays estimated; a Metz/Mulhouse municipal notice "
    "analogous to Strasbourg's (21 Nov) may exist in non-digitized press. AD Haut-Rhin 13 Fi16 affiche "
    "('Mulhouse, 17 novembre 1918') read directly -- commemorative chromolithograph, no time text.")
for ck in ("metz-fr", "mulhouse-fr"):
    for r in cities[ck]["overrides"]:
        if r.get("at_utc", "").startswith("1918-11-"):
            r["note"] = r["note"] + neg_note

dump("sources/registry.json", reg)
dump("data/cities.json", cities)

cities2 = load("data/cities.json")
after_cities = sum(1 for c in cities2.values() if isinstance(c, dict))
after_total_rows = sum(len(c.get("overrides", [])) for c in cities2.values() if isinstance(c, dict))
print("cities before/after:", before_cities, after_cities)
print("rows before/after:", before_total_rows, after_total_rows)
assert after_cities == before_cities, "CITY COUNT CHANGED"
assert after_total_rows == before_total_rows, "ROW COUNT CHANGED (expected replace-in-place)"
# verify the new strasbourg row chains cleanly
ov = cities2["strasbourg-fr"]["overrides"]
at = [r["at_utc"] for r in ov]
assert at == sorted(at), "non-monotonic"
assert "1918-11-21T11:00:00Z" in at
print("strasbourg 1918 rows:", [r["at_utc"] for r in ov if "1918-11" in r["at_utc"]])
print("OK")
