#!/usr/bin/env python3
"""Mop-up-34 encoder: Alsace-Lorraine 1871-1918 German era (T3 Europe followups).

Replaces the French-inherited 1891-1918 chain on strasbourg-fr / metz-fr with the
Reichsland reality (Reichsgesetz 1893 CET adoption; 1916-18 German Sommerzeit;
Nov-1918 liberation switch to French time) and adds mulhouse-fr.
Read-modify-write only; never reconstructs cities.json from scratch.
"""
import json, sys, os

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CITIES = os.path.join(DB, "data", "cities.json")
REG = os.path.join(DB, "sources", "registry.json")

SEED_1891 = "1891-03-15T23:50:39Z"
SEED_1911 = "1911-03-10T23:50:39Z"
ADOPT_1893 = "1893-03-31T23:00:00Z"

NEW_SOURCES = {
    "src_de_rgbl_1893_einheitszeit": {
        "title": "Reichsgesetzblatt 1893: Gesetz, betreffend die Einf\u00fchrung einer einheitlichen Zeitbestimmung (12 March 1893)",
        "url": "https://content.staatsbibliothek-berlin.de/dc/PPN782866085.ocr.txt",
        "license": "Public domain (German official work, UrhG \u00a75(1); promulgated 1893)",
        "note": "Reichsgesetz text read verbatim from the Staatsbibliothek zu Berlin OCR of the Hamburgische Gesetzsammlung 1893 (reproducing the Reichsgesetz): 'Die gesetzliche Zeit in Deutschland ist die mittlere Sonnenzeit des f\u00fcnfzehnten L\u00e4ngengrades \u00f6stlich von Greenwich. Dieses Gesetz tritt mit dem Zeitpunkt in Kraft, in welchem nach der im vorhergehenden Absatz festgesetzten Zeitbestimmung der 1. April 1893 beginnt.' Signed Berlin, 12 March 1893. Promulgated for the entire Reich (RGBl 1893 No. 7) -- applied in the Reichsland Elsass-Lothringen."
    },
    "src_mop34_alsace_1918_liberation": {
        "title": "Mop-up-34 estimation method: Alsace-Lorraine 1918 liberation clock change",
        "url": "",
        "license": "MIT (project-internal estimation method note)",
        "note": "Estimation method: at the November 1918 liberation the Reichsland left German CET (+1) for French legal time (GMT+0 per the loi du 9 mars 1911). City dates follow the French entry dates (Mulhouse 17 Nov, Metz 19 Nov, Strasbourg 22 Nov 1918 -- a Sunday, Tuesday, Friday) from convergent secondary accounts; the exact hour of the setback is unrecovered and modeled at local midnight (CET). A primary (military proclamation or municipal order) is still sought -- banked as followup m29-alsace-1918-hour."
    },
}

FRENCH_NOOPS = [
    # (at_utc, before, after, abbr_b, abbr_a, kind, note)
    ("1916-06-14T23:00:00Z", 7200, 7200, "CEST", "CEST", "dst",
     "No transition: the French 1916 summer-time law (9 June 1916) and its 10 June 1916 decree did not apply in the Reichsland; German CEST in force since 1916-04-30T22:00:00Z."),
    ("1916-10-01T23:00:00Z", 3600, 3600, "CET", "CET", "standard",
     "No transition: the French fall-back did not apply in the Reichsland; German CEST ended 1916-09-30T23:00:00Z."),
    ("1917-03-24T23:00:00Z", 3600, 3600, "CET", "CET", "dst",
     "No transition: the French spring-forward did not apply in the Reichsland; German DST began 1917-04-16T01:00:00Z."),
    ("1917-10-07T23:00:00Z", 3600, 3600, "CET", "CET", "standard",
     "No transition: the French fall-back did not apply in the Reichsland; German CEST ended 1917-09-17T01:00:00Z."),
    ("1918-03-09T23:00:00Z", 3600, 3600, "CET", "CET", "dst",
     "No transition: the French spring-forward did not apply in the Reichsland; German DST began 1918-04-15T01:00:00Z."),
    ("1918-10-06T23:00:00Z", 3600, 3600, "CET", "CET", "standard",
     "No transition: the French fall-back did not apply in the Reichsland; German CEST ended 1918-09-16T01:00:00Z."),
]

GERMAN_DST = [
    ("1916-04-30T22:00:00Z", 3600, 7200, "CET", "CEST", "dst",
     "German Sommerzeit 1916 (Reichsverordnung, Reich-wide incl. the Reichsland): 30 Apr 1916 23:00 CET -> 1 May 1916 00:00 CEST (PTB table)."),
    ("1916-09-30T23:00:00Z", 7200, 3600, "CEST", "CET", "dst",
     "German Sommerzeit 1916 ended 1 Oct 1916 01:00 CEST (PTB table)."),
    ("1917-04-16T01:00:00Z", 3600, 7200, "CET", "CEST", "dst",
     "German Sommerzeit 1917: 16 Apr 1917 02:00 CET -> 03:00 CEST (PTB table)."),
    ("1917-09-17T01:00:00Z", 7200, 3600, "CEST", "CET", "dst",
     "German Sommerzeit 1917 ended 17 Sep 1917 03:00 CEST (PTB table)."),
    ("1918-04-15T01:00:00Z", 3600, 7200, "CET", "CEST", "dst",
     "German Sommerzeit 1918: 15 Apr 1918 02:00 CET -> 03:00 CEST (PTB table)."),
    ("1918-09-16T01:00:00Z", 7200, 3600, "CEST", "CET", "dst",
     "German Sommerzeit 1918 ended 16 Sep 1918 03:00 CEST (PTB table)."),
]

SRC_RGBl = "src_de_rgbl_1893_einheitszeit"
SRC_PTB = "src_de_ptb_dst_history"
SRC_LIB = "src_mop34_alsace_1918_liberation"


def row(at, before, after, ab, aa, kind, source, certainty, note):
    return {"at_utc": at, "offset_before_s": before, "offset_after_s": after,
            "abbr_before": ab, "abbr_after": aa, "kind": kind,
            "source": source, "certainty": certainty, "note": note}


def german_era_rows(lmt_s, liberation_at, liberation_note):
    rows = [
        row(SEED_1891, lmt_s, lmt_s, "LMT", "LMT", "lmt", SRC_RGBl, "probable",
            "No transition: the French law of 14 March 1891 (LMT -> Paris mean time) applied to France; "
            "the city was in the German Reichsland Elsass-Lothringen (1871-1918), under Reich time law -- "
            "the 1893 Reichsgesetz applied to the entire Reich. Replaces the T11 row that inherited the seed's French PMT adoption."),
        row(ADOPT_1893, lmt_s, 3600, "LMT", "CET", "decree", SRC_RGBl, "certain",
            "Reichsgesetz 'betreffend die Einf\u00fchrung einer einheitlichen Zeitbestimmung' (signed Berlin, 12 March 1893): "
            "'Die gesetzliche Zeit in Deutschland ist die mittlere Sonnenzeit des f\u00fcnfzehnten L\u00e4ngengrades \u00f6stlich von Greenwich'; "
            "effective 'at the moment at which, per the new reckoning, 1 April 1893 begins' = 1893-03-31T23:00:00Z. "
            "Text read verbatim (Staatsbibliothek zu Berlin OCR). Note: tzdata models Europe/Berlin's adoption as "
            "local-midnight-LMT -> 01:00 CET (1893-03-31T23:06:32Z); encoded per the law's own effective-moment clause."),
        row(SEED_1911, 3600, 3600, "CET", "CET", "decree", SRC_RGBl, "probable",
            "No transition: the French law of 9 March 1911 (PMT -> GMT) applied to France; "
            "the Reichsland stayed on CET under Reich time law."),
    ]
    for at, b, a, ab, aa, kind, note in GERMAN_DST:
        rows.append(row(at, b, a, ab, aa, kind, SRC_PTB, "certain", note))
    for at, b, a, ab, aa, kind, note in FRENCH_NOOPS:
        rows.append(row(at, b, a, ab, aa, kind, SRC_PTB, "probable", note))
    rows.append(row(liberation_at, 3600, 0, "CET", "WET", "decree", SRC_LIB, "estimated", liberation_note))
    rows.sort(key=lambda r: r["at_utc"])
    return rows


def merged_chain_ok(zones, city):
    """Merged timeline: city overrides replace seed rows at the same instant."""
    merged = {r["at_utc"]: r for r in zones[city["default_zone"]]["transitions"]}
    for r in city["overrides"]:
        merged[r["at_utc"]] = r
    seq = [merged[k] for k in sorted(merged)]
    prev = None
    for r in seq:
        if r["offset_before_s"] is not None and prev is not None:
            if r["offset_before_s"] != prev:
                return False, (r["at_utc"], r["offset_before_s"], prev)
        prev = r["offset_after_s"]
    return True, None


def main():
    cities = json.load(open(CITIES))
    reg = json.load(open(REG))
    zones = json.load(open(os.path.join(DB, "data", "zones.json")))
    before_count = len(cities)

    for k, v in NEW_SOURCES.items():
        if k in reg:
            print("source already registered:", k)
        reg[k] = v

    plan = {
        "strasbourg-fr": (1861, "1918-11-21T23:00:00Z",
            "DAY-PRECISION: French troops under Gouraud entered Strasbourg 22 Nov 1918 (Friday); "
            "'instauration de l'heure fran\u00e7aise' set the city back 1h from CET to French legal time "
            "(GMT+0, loi du 9 mars 1911). Exact hour unrecovered -- modeled at local midnight (CET). "
            "Entry date from convergent secondary accounts; a primary (military proclamation / municipal order) is still sought."),
        "metz-fr": (1482, "1918-11-18T23:00:00Z",
            "DAY-PRECISION: French troops under P\u00e9tain entered Metz 19 Nov 1918 (Tuesday); "
            "'instauration de l'heure fran\u00e7aise' set the city back 1h from CET to French legal time "
            "(GMT+0, loi du 9 mars 1911). Exact hour unrecovered -- modeled at local midnight (CET). "
            "Entry date from convergent secondary accounts; a primary (military proclamation / municipal order) is still sought."),
    }

    for key, (lmt_s, lib_at, lib_note) in plan.items():
        e = cities.get(key)
        if e is None:
            print("MISSING city:", key); sys.exit(1)
        ovs = e["overrides"]
        # replace the 1891 T11 row in place with the no-op
        replaced = False
        for i, r in enumerate(ovs):
            if r["at_utc"] == SEED_1891:
                ovs[i] = row(SEED_1891, lmt_s, lmt_s, "LMT", "LMT", "lmt", SRC_RGBl, "probable",
                    "No transition: the French law of 14 March 1891 (LMT -> Paris mean time) applied to France; "
                    "the city was in the German Reichsland Elsass-Lothringen (1871-1918), under Reich time law -- "
                    "the 1893 Reichsgesetz applied to the entire Reich. Replaces the T11 row that inherited the seed's French PMT adoption.")
                replaced = True
        if not replaced:
            print("1891 row not found on", key); sys.exit(1)
        new_rows = german_era_rows(lmt_s, lib_at, lib_note)
        # drop the 1891 no-op from new_rows (already replaced in place) to avoid dupes
        new_rows = [r for r in new_rows if r["at_utc"] != SEED_1891]
        ovs.extend(new_rows)
        ovs.sort(key=lambda r: r["at_utc"])
        # strict increase check
        ats = [r["at_utc"] for r in ovs]
        assert len(ats) == len(set(ats)), "duplicate at_utc on %s" % key
        assert ats == sorted(ats), "not sorted on %s" % key
        ok, info = merged_chain_ok(zones, e)
        assert ok, "merged chain break on %s: %r" % (key, info)
        print(key, "rows:", len(ovs), "merged-chain OK")

    # new small town: mulhouse-fr
    mh_lmt = 1761  # round(7.3359*240)
    mh = {
        "name": "Mulhouse", "ascii_name": "Mulhouse", "country": "FR", "admin1": "Grand Est",
        "lat": 47.7508, "lon": 7.3359, "geonames_id": None, "default_zone": "Europe/Paris",
        "overrides": [
            row("-9999-01-01T00:00:00Z", None, mh_lmt, None, "LMT", "lmt",
                "src_t11_lmt_longitude", "estimated",
                "Longitude-derived LMT backfill (mop-up-34 convention, cf. T11): Mulhouse initial state set to per-city LMT +0:29:21 "
                "(longitude 7.3359\u00b0E; method: round(lon x 240) s); the seed's Europe/Paris reference-meridian LMT is +0:09:21; "
                "replaces the seed's initial state. Estimated fallback -- no record of Mulhouse's pre-1893 local-time practice was located.")
        ] + german_era_rows(mh_lmt, "1918-11-16T23:00:00Z",
            "DAY-PRECISION: French troops entered Mulhouse 17 Nov 1918 (Sunday); "
            "'instauration de l'heure fran\u00e7aise' set the city back 1h from CET to French legal time "
            "(GMT+0, loi du 9 mars 1911). Exact hour unrecovered -- modeled at local midnight (CET). "
            "Entry date from convergent secondary accounts; a primary is still sought. "
            "NOT encoded: the Aug-1914 battle flips (German->French 8 Aug, ->German 10 Aug, ->French 22 Aug, ->German 24 Aug; secondary-only lead) -- "
            "de-facto wartime changes, exact hours unrecoverable; banked."),
    }
    mh["overrides"].sort(key=lambda r: r["at_utc"])
    ats = [r["at_utc"] for r in mh["overrides"]]
    assert len(ats) == len(set(ats)) and ats == sorted(ats)
    ok, info = merged_chain_ok(zones, mh)
    assert ok, "merged chain break on mulhouse-fr: %r" % (info,)
    cities["mulhouse-fr"] = mh
    print("mulhouse-fr rows:", len(mh["overrides"]), "merged-chain OK")

    assert len(cities) == before_count + 1, "city count dropped!"
    json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
    json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
    print("cities:", before_count, "->", len(cities), "| sources:", len(reg))


if __name__ == "__main__":
    main()
