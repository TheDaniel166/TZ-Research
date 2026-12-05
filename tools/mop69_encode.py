#!/usr/bin/env python3
"""mop69_encode.py — merge mop-up-69 (t10c-5: German-era 1901 mandate rows).

All primary/PD/facts-only. Coordinator + 3 research passes + 1 live-browser
DSDK full-text session (run owner).

VERDICT (findings: hidden_files/mop69-A/B/C-findings.json): the tzdata "1901"
German-era transitions are FICTION — Shanks placeholders, not German mandates.
Three independent angles converged:

(1) Gazette hunt (negative with receipts): no Verordnung/Bekanntmachung
    c.1899-1902 adopting standard time in the Pacific colonies in any
    searchable route. Deutsches Kolonialblatt via DSDK full-text (Bremen):
    "Zeitbestimmung" 47 hits all astronomical position-finding; "Normalzeit"
    6 hits, only time-zone-relevant one = the Togo decree of 15 Dec 1907
    (eff. 1908-01-01 — the only German colonial Normalzeit decree ever
    found); "Ortszeit" 11 hits, no Pacific decree. Spennemann's annotated
    bibliography of German-language sources (legislation section, thousands
    of entries) searched: zero Zeit/Normalzeit/Zeitbestimmung/Ortszeit
    entries; the 1899 Posadowsky Verfuegung (DKBl 11(3):94) establishing the
    Islands Territory administration mentions no time. Blocked routes
    (revisit banked): Trove/NLA Amtsblaetter (Anubis bot-wall), Hamburg SUB
    Deutsches Kolonialblatt digitization (Kitodo "MANUAL CODE REQUIRED").

(2) Observed practice: a c.1904 US Naval Observatory table listed +10 as
    merely PROPOSED for the German Pacific possessions (Hayden, Publ. USNO
    2nd Ser. vol. 4 appendix); the 1906 Chigaku Zasshi (Journal of Geography)
    table (end-1905 data) marked the German Bismarck Archipelago,
    Kaiser-Wilhelms-Land, Carolines and Marianas at +10 as "not implemented"
    (both via the suikawiki South-Sea-Islands compilation, read verbatim
    this run; primaries not directly viewed — J-STAGE/HathiTrust
    verification banked). The German-built Jaluit wireless station kept
    170E-meridian time (+11:20, ~Jaluit LMT) into Jan 1915, switching to JST
    at noon on 9 Feb 1915. The Jan 1919 Japanese three-zone ordinance
    (135E/150E/165E) cites no German predecessor — evidence none had been
    promulgated.

(3) Provenance: tz git commit bcfcd982 (1993-11-22) created the 1901
    LMT->zone rows (Truk LMT->+10, Ponape LMT->+11, Yap LMT->+9 to 1969 Oct,
    Majuro/Kwajalein LMT->+11) with Eggert's source note naming Shanks's
    International Atlas 3rd ed. (1991) as authority ("Except where noted
    below, it is the source for the data above"). Shanks used 1901-01-01
    00:00 as an unknown-date placeholder worldwide. Eggert retained the rows
    on 2018-11-19 as merely "not entirely implausible", citing Wikipedia.
    The Chuuk/Yap +10 vs Kosrae/Pohnpei +11 split back-projects the modern
    FSM state split (documented 1999) and the Japanese 1919 scheme — Shanks
    himself had Yap at +9 from 1901.

MERGE (zone layer stays per standing rule): the five 1901 seed rows are
re-graded lmt/probable -> lmt/estimated at city level (values and
placeholder instants unchanged — no attestable replacement transition
exists): weno-fm + colonia-fm (Chuuk/Yap, 1900-12-31T13:52:52Z LMT->+10),
tofol-fm (Kosrae, 1900-12-31T13:08:04Z LMT->+11), kolonia-fm (Pohnpei,
1900-12-31T13:27:08Z LMT->+11), koror-pw (Palau, 1900-12-31T15:02:04Z
LMT->+09). The three Marshall cities already carry city-level estimated
T11 rows at their 1901 instants (majuro-mh, ebeye-mh, jaluit-mh) — notes
enriched with the mop-up-69 evidence. 5 new rows, 3 note enrichments.

FLAGGED, NOT FIXED (compiler is Daniel's call): zones.json Pacific/Yap
holds Port Moresby rows (LMT 9:48:40, PMMT 9:48:32, +10 from 1894-12-31) —
the compiler followed the stale australasia comment "# For Chuuk and Yap
see Pacific/Port_Moresby." instead of backzone's authoritative
"Link Pacific/Chuuk Pacific/Yap". No city currently uses Pacific/Yap
(colonia-fm -> Pacific/Chuuk), so no live corruption. Banked as
compiler-pacific-yap-link (open).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from compile_tzdata import regenerate_attributions

DB = os.path.dirname(HERE)

NEW_SOURCES = {
    "src_mop69_suikawiki_ssi": {
        "id": "src_mop69_suikawiki_ssi",
        "title": ("suikawiki, \u5357\u6d0b\u7fa4\u5cf6\u306e\u6a19\u6e96\u6642 (Standard time of the South Sea Islands) "
                  "\u2014 research compilation on time in the former German Pacific, read verbatim 2026-10-22"),
        "url": "https://wiki.suikawiki.org/n/\u5357\u6d0b\u7fa4\u5cf6\u306e\u6a19\u6e96\u6642",
        "license": ("license unverified; used as research lead only \u2014 facts cross-checked, "
                    "never ingested as data"),
        "attribution": "suikawiki contributors (research lead only)",
        "note": (
            "Secondary compilation (mop-up-69), read verbatim: (a) c.1904 USNO table listed +10 as merely "
            "PROPOSED for the German Bismarck Archipelago/New Guinea/Carolines/Marianas (Hayden, 'The Present "
            "Status of the Use of Standard Time', Publ. USNO 2nd Ser. vol. 4 appendix, p. G15); (b) the 1906 "
            "Chigaku Zasshi (Journal of Geography) table (end-1905 data) marked the German Bismarck Archipelago, "
            "Kaiser-Wilhelms-Land, Carolines and Marianas at +10 as \u672a\u5b9f\u65bd 'not implemented'; (c) Shanks "
            "(2003) set 1901-01-01 00:00 for Palau/N. Marianas +9, Yap +9, Guam/Chuuk +10, "
            "Kosrae/Pohnpei/Marshalls +11, with the compiler judging the 1901 dates' basis unknown ('date unknown' "
            "placeholder); (d) Jan 1915 Japanese Navy Jaluit wireless-station log: 170E-meridian time (+11:20) in "
            "use, switching to JST at noon on 9 Feb 1915; (e) the Jan 1919 Japanese three-zone ordinance cites no "
            "prior standard-time law. The underlying primaries (USNO vol. 4 appendix; 1906 Chigaku Zasshi; the "
            "Jaluit station log) were NOT directly viewed this run \u2014 J-STAGE / HathiTrust / Google Books "
            "verification is a banked revisit trigger."
        ),
    },
    "src_mop69_tzlist_2018": {
        "id": "src_mop69_tzlist_2018",
        "title": ("tz mailing list, Oct-Nov 2018: Phake Nick, '[tz] Timezone history for some Pacific Islands' "
                  "(2018-10-27); Paul Eggert reply (2018-11-19)"),
        "url": "https://lists.iana.org/hyperkitty/list/tz@iana.org/message/55ZXWPOUT2NBR4QY3YGOTTFVY7KZQPPI/",
        "license": "mailing-list posts, authors retain copyright; quoted as research lead only",
        "attribution": "Phake Nick; Paul Eggert (public mailing-list contributions)",
        "note": (
            "Research lead (mop-up-69): Phake Nick reported the 1906 Japanese magazine marking of German-occupied "
            "Caroline/Mariana islands at GMT+10 as 'not implemented (yet)' and the suikawiki claim that Shanks "
            "used 1901 as a placeholder end-date for LMT worldwide, suggesting the dates be removed. Eggert "
            "declined ('We can't simply erase instances of \"1901\", as we need to have a transition date'), "
            "offering only a plausibility argument \u2014 'It's not entirely implausible that Germany introduced "
            "time zones to the Pacific in 1901, as the imperial government of Germany didn't obtain control of "
            "much of this area until 1899 (at least, that's what Wikipedia says...)' \u2014 citing Wikipedia "
            "(CC BY-SA, lead only), no German source."
        ),
    },
    "src_mop69_tzgit_1901": {
        "id": "src_mop69_tzgit_1901",
        "title": ("tz git history provenance for the 1901 rows: commit bcfcd982 (1993-11-22) 'Shanks/Eggert changes'; "
                  "Eggert's 1993-11-18 source note; commit e972ffad (2018-11-18) 'Updates for Guam DST, Japanese in Pacific'"),
        "url": "https://github.com/eggert/tz",
        "license": "tzdata is public domain; used as provenance documentation only",
        "attribution": "IANA Time Zone Database (tzdata)",
        "note": (
            "Provenance documentation (mop-up-69): commit bcfcd982 (1993-11-22, Arthur David Olson) created the "
            "original model \u2014 Truk LMT->+10, Ponape LMT->+11, Yap LMT->+9 (to 1969 Oct), Majuro/Kwajalein "
            "LMT->+11, all switching from LMT at '1901'. Eggert's 1993-11-18 source note: 'Thomas G. Shanks, The "
            "International Atlas (3rd edition), San Diego: ACS Publications, Inc. (1991). Except where noted "
            "below, it is the source for the data above.' Commit e972ffad (2018-11-18) added the vague '1914 Oct' "
            "Japanese-occupation transitions with the comment 'The 1906 GMT+10 info about German-controlled "
            "islands might not have been done, so omit it from the data for now.' No German source was ever "
            "cited in tzdata or on the tz list for any 1901 row."
        ),
    },
    "src_mop69_dsdk_search": {
        "id": "src_mop69_dsdk_search",
        "title": ("Digitale Sammlung Deutscher Kolonialismus (Bremen) full-text search session, 2026-10-22 \u2014 "
                  "no Pacific time decree found"),
        "url": "https://de.wikipedia.org/wiki/Digitale_Sammlung_Deutscher_Kolonialismus",
        "license": "n/a \u2014 own research log",
        "attribution": "mop-up-69 research session",
        "note": (
            "Honest negative with receipts (mop-up-69, live-browser): full-text searches of the ~245,000-page "
            "Digitale Sammlung Deutscher Kolonialismus. 'Zeitbestimmung' (47 hits) was exclusively about "
            "astronomical/geographical position determination (Ortsbestimmung), not time decrees. 'Normalzeit' "
            "(6 hits) had one time-zone-relevant hit only \u2014 the Togo decree. The exact phrase 'Einf\u00fchrung "
            "einer Normalzeit' (2 hits) appeared only in the Togo decree and its reprint in Zorn/Sassen, Deutsche "
            "Kolonialgesetzgebung (2nd ed., 1913). 'Ortszeit' (11 hits) had no Pacific decree. The ONLY "
            "'Normalzeit' decree the German colonial administration ever issued that was found: Bekanntmachung des "
            "Gouverneurs von Togo vom 15. Dezember 1907 (Amtsbl. S. 262), eff. 1908-01-01 (customs-house clock at "
            "Lome). DSDK holdings are extensive but not guaranteed complete; the printed Kolonialgesetzgebung "
            "volumes 4-6 (1898-1902) remain unchecked in full."
        ),
    },
    "src_mop69_spennemann_bib": {
        "id": "src_mop69_spennemann_bib",
        "title": ("Spennemann, 'An Annotated Bibliography of German Language Sources on the Mariana Islands' \u2014 "
                  "German Colonial Administration (legislation) section, searched 2026-10-22"),
        "url": "https://marshall.csu.edu.au/CNMI/CNMIBIB/Administration.html",
        "license": "website; non-copyrightable facts cited",
        "attribution": "Dirk H.R. Spennemann (bibliography)",
        "note": (
            "Honest negative with receipts (mop-up-69, live-browser): the legislation section \u2014 thousands of "
            "annotated entries covering all German colonial legislation for the Islands Territory (Carolines, "
            "Palau, Marianas, Marshalls), incl. every Deutsches Kolonialblatt item \u2014 was term-searched for "
            "Zeit, Normalzeit, Zeitbestimmung, Ortszeit, Stunden: no Verordnung/Bekanntmachung/Verf\u00fcgung/Erlass "
            "on time exists in the annotations (the only 'Zeit' hits were substrings of 'Kolonialzeitung'). The "
            "administration-seat instrument \u2014 Posadowsky Verf\u00fcgung of 24 July 1899 (DKBl 11(3):94; also in "
            "Zimmermann's Kolonialgesetzgebung IV, p. 83) \u2014 mentions no time. No separate Marshall/Carolines/"
            "Palau bibliography pages exist on the site (guessed URLs 404)."
        ),
    },
    "src_mop69_amtsblatt_blocked": {
        "id": "src_mop69_amtsblatt_blocked",
        "title": ("Blocked-route log (mop-up-69): Trove/NLA and Hamburg SUB Deutsches Kolonialblatt digitizations "
                  "bot-walled, not searchable this run"),
        "url": "http://nla.gov.au/nla.obj-40965307",
        "license": "n/a \u2014 own research log",
        "attribution": "mop-up-69 research session",
        "note": (
            "Access log, not evidence: the Amtsblatt f\u00fcr das Schutzgebiet der Karolinen, Palau und Marianen "
            "and the Amtsblatt f\u00fcr das Schutzgebiet der Marschallinseln (digitized on Trove/NLA) could not be "
            "searched \u2014 NLA object fetch returned an Anubis bot-wall ('Access Denied'). The Hamburg SUB "
            "Deutsches Kolonialblatt digitization (Kitodo PPN86748196X) returned 'Bot Detection \u2014 MANUAL CODE "
            "REQUIRED'. A local 1899-1902 Normalzeit notice would most plausibly appear in these Amtsbl\u00e4tter, "
            "so the negative is strong but not conclusive. Revisit triggers: live-browser Trove OCR session; "
            "Deutsche Seewarte overseas-station sheets (Jaluit from 1891, Yap/Tomil from 1899, Ponape/Kolonia from "
            "1900, Palau/Malakal from 1901) via the BSH digital library."
        ),
    },
    "src_mop69_nbs406": {
        "id": "src_mop69_nbs406",
        "title": "NBS Circular 406: Standard Time Throughout the World (U.S. Bureau of Standards, March 1935), Table 4",
        "url": "https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular406.pdf",
        "license": "public domain (US government work)",
        "attribution": "U.S. Bureau of Standards (public domain)",
        "note": (
            "Primary-grade contemporary table (mop-up-69), read directly: Table 4 'Legal time used in the different "
            "countries' (pp. 19-22): 'Palau Islands ... 135 deg. E. ... 9 fast', 'Marianas Islands ... 150 deg. E. "
            "... 10 fast', 'Marshall Islands ... 165 deg. E. ... 11 fast'. There is NO Caroline Islands entry "
            "anywhere in the table \u2014 the Carolines are omitted entirely. Brackets Japanese-era (1935) practice, "
            "consistent with the 1919/1937 Japanese schemes; it does not cover the German era directly."
        ),
    },
}

NOTE_10 = (
    "Mop-up-69 re-grade of the seed's 1901 row (zone layer: lmt/probable, src_iana_2026e): NO German "
    "standard-time instrument c.1899-1902 was located in any searchable route (Deutsches Kolonialblatt via DSDK "
    "full-text \u2014 'Zeitbestimmung' hits all astronomical, 'Normalzeit' hits only the Togo 1907 decree; "
    "Spennemann colonial-legislation bibliography \u2014 zero time entries; Marineverordnungsblatt/RGBl negative; "
    "the Karolinen/Palau/Marianen Amtsblatt is bot-walled \u2014 revisit banked; src_mop69_dsdk_search, "
    "src_mop69_spennemann_bib, src_mop69_amtsblatt_blocked). Positive contemporary evidence AGAINST +10 being in "
    "force: a c.1904 US Naval Observatory table listed +10 as merely PROPOSED for the German Pacific possessions, "
    "and the 1906 Chigaku Zasshi (Journal of Geography) table (end-1905 data) marked the German Bismarck "
    "Archipelago, Kaiser-Wilhelms-Land, Carolines and Marianas at +10 as 'not implemented' (both via the "
    "suikawiki South-Sea-Islands compilation, read verbatim 2026-10-22; primaries not directly viewed \u2014 "
    "J-STAGE/HathiTrust verification banked; src_mop69_suikawiki_ssi). The 1901-01-01 instant is a modeling "
    "convention: Shanks's unknown-date placeholder (International Atlas 3rd ed. 1991), transcribed into tzdata "
    "1993-11-22 and retained by Eggert 2018-11-19 as merely 'not entirely implausible' (src_mop69_tzgit_1901, "
    "src_mop69_tzlist_2018). Row values unchanged: no attestable replacement transition exists (German-era "
    "practice was local mean time; the Jan 1919 Japanese three-zone ordinance cites no German predecessor)."
)

NOTE_11 = (
    "Mop-up-69 re-grade of the seed's 1901 row (zone layer: lmt/probable, src_iana_2026e): NO German "
    "standard-time instrument c.1899-1902 was located in any searchable route (Deutsches Kolonialblatt via DSDK "
    "full-text; Spennemann colonial-legislation bibliography \u2014 zero time entries; Marineverordnungsblatt/RGBl "
    "negative; the Karolinen/Palau/Marianen Amtsblatt is bot-walled \u2014 revisit banked; "
    "src_mop69_dsdk_search, src_mop69_spennemann_bib, src_mop69_amtsblatt_blocked). The +10 vs +11 Carolines split "
    "is not German practice: it back-projects the modern FSM state split (documented 1999) and the Japanese 1919 "
    "eastern zone (165E: Ponape+Jaluit civil districts) \u2014 Shanks himself had Yap at +9 from 1901, and the 1906 "
    "Chigaku Zasshi table (end-1905 data) marked the Carolines as a whole at +10 as 'not implemented' (via the "
    "suikawiki South-Sea-Islands compilation, read verbatim 2026-10-22; primaries not directly viewed; "
    "src_mop69_suikawiki_ssi). The 1901-01-01 instant is a modeling convention: Shanks's unknown-date placeholder "
    "(International Atlas 3rd ed. 1991), transcribed into tzdata 1993-11-22 and retained by Eggert 2018-11-19 as "
    "merely 'not entirely implausible' (src_mop69_tzgit_1901, src_mop69_tzlist_2018). Row values unchanged: no "
    "attestable replacement transition exists, and the Jan 1919 Japanese three-zone ordinance cites no German "
    "predecessor."
)

NOTE_09 = (
    "Mop-up-69 re-grade of the seed's 1901 row (zone layer: lmt/probable, src_iana_2026e): NO German "
    "standard-time instrument c.1899-1902 was located in any searchable route (Deutsches Kolonialblatt via DSDK "
    "full-text \u2014 the only German colonial 'Normalzeit' decree ever found is Togo's of 15 Dec 1907; "
    "Spennemann colonial-legislation bibliography \u2014 zero time entries; Marineverordnungsblatt/RGBl negative; "
    "the Karolinen/Palau/Marianen Amtsblatt is bot-walled \u2014 revisit banked; src_mop69_dsdk_search, "
    "src_mop69_spennemann_bib, src_mop69_amtsblatt_blocked). The 1901-01-01 instant is a modeling convention: "
    "Shanks's unknown-date placeholder (International Atlas 3rd ed. 1991: Palau +9 from 1901-01-01 00:00, basis "
    "unknown), transcribed into tzdata 1993-11-22 and retained by Eggert 2018-11-19 as merely 'not entirely "
    "implausible' (src_mop69_tzgit_1901, src_mop69_tzlist_2018). Palau +9 back-projects the Japanese 1919 western "
    "zone (135E: Palau+Yap civil districts), not a German decree. Row values unchanged: no attestable replacement "
    "transition exists, and the Jan 1919 Japanese three-zone ordinance cites no German predecessor "
    "(src_mop69_suikawiki_ssi)."
)

ENRICH_MH = (
    " [Mop-up-69: no German standard-time instrument c.1899-1902 located in any searchable route (Deutsches "
    "Kolonialblatt via DSDK full-text; Spennemann colonial-legislation bibliography; the Marschallinseln "
    "Amtsblatt is bot-walled \u2014 revisit banked). The German-built Jaluit wireless station was still keeping "
    "170E-meridian time (+11:20, ~Jaluit LMT) in Jan 1915, switching to JST at noon on 9 Feb 1915 (via the "
    "suikawiki South-Sea-Islands compilation, read verbatim 2026-10-22; station log not directly viewed) \u2014 "
    "consistent with local-meridian practice carrying over from the German era. The 1901-01-01 instant is "
    "Shanks's unknown-date placeholder convention (International Atlas 3rd ed. 1991), transcribed into tzdata "
    "1993-11-22 and retained by Eggert 2018-11-19 as merely 'not entirely implausible' "
    "(src_mop69_suikawiki_ssi, src_mop69_dsdk_search, src_mop69_spennemann_bib, src_mop69_amtsblatt_blocked, "
    "src_mop69_tzgit_1901, src_mop69_tzlist_2018).]"
)

# (city, instant, before_s, after_s, abbr_after, note)
NEW_ROWS = [
    ("weno-fm", "1900-12-31T13:52:52Z", 36428, 36000, "+10", NOTE_10),
    ("colonia-fm", "1900-12-31T13:52:52Z", 36428, 36000, "+10", NOTE_10),
    ("tofol-fm", "1900-12-31T13:08:04Z", 39116, 39600, "+11", NOTE_11),
    ("kolonia-fm", "1900-12-31T13:27:08Z", 37972, 39600, "+11", NOTE_11),
    ("koror-pw", "1900-12-31T15:02:04Z", 32276, 32400, "+09", NOTE_09),
]

ENRICH_ROWS = [
    ("majuro-mh", "1900-12-31T12:35:12Z"),
    ("ebeye-mh", "1900-12-31T12:50:40Z"),
    ("jaluit-mh", "1900-12-31T12:35:12Z"),
]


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
    cities = json.load(open(os.path.join(DB, "data", "cities.json")))
    reg = json.load(open(os.path.join(DB, "sources", "registry.json")))
    zones = json.load(open(os.path.join(DB, "data", "zones.json")))
    before_count = len(cities)
    assert before_count == 794, before_count

    # 1. registry
    for k, v in NEW_SOURCES.items():
        assert k not in reg, k
        reg[k] = v
    print("registered %d new sources" % len(NEW_SOURCES))

    # 2. new re-grade rows
    n_new = 0
    for key, at, b, a, abbr_after, note in NEW_ROWS:
        e = cities[key]
        assert e["default_zone"] in ("Pacific/Chuuk", "Pacific/Kosrae",
                                     "Pacific/Pohnpei", "Pacific/Palau"), \
            (key, e["default_zone"])
        assert not any(r["at_utc"] == at for r in e["overrides"]), (key, at)
        zrow = next(r for r in zones[e["default_zone"]]["transitions"]
                    if r["at_utc"] == at)
        assert (zrow["offset_before_s"], zrow["offset_after_s"]) == (b, a), \
            (key, zrow)
        e["overrides"].append({
            "at_utc": at,
            "offset_before_s": b,
            "offset_after_s": a,
            "abbr_before": "LMT",
            "abbr_after": abbr_after,
            "kind": "lmt",
            "source": "src_mop69_suikawiki_ssi",
            "certainty": "estimated",
            "note": note,
        })
        e["overrides"].sort(key=lambda r: r["at_utc"])
        ok, info = merged_chain_ok(zones, e)
        assert ok, (key, info)
        print(key, "re-grade row added; merged-chain OK")
        n_new += 1

    # 3. note enrichments on the three Marshall cities' existing T11 rows
    n_enrich = 0
    for key, at in ENRICH_ROWS:
        e = cities[key]
        rows = [r for r in e["overrides"] if r["at_utc"] == at]
        assert len(rows) == 1, (key, at)
        r = rows[0]
        assert r["certainty"] == "estimated" and ENRICH_MH not in r["note"], key
        r["note"] = r["note"] + ENRICH_MH
        ok, info = merged_chain_ok(zones, e)
        assert ok, (key, info)
        print(key, "note enriched; merged-chain OK")
        n_enrich += 1

    assert len(cities) == before_count, "city count dropped!"

    with open(os.path.join(DB, "data", "cities.json"), "w", encoding="utf-8") as f:
        json.dump(cities, f, indent=1, ensure_ascii=False)
        f.write("\n")
    with open(os.path.join(DB, "sources", "registry.json"), "w", encoding="utf-8") as f:
        json.dump(reg, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("cities.json + registry.json written; city keys:", len(cities))

    # 4. attributions
    regenerate_attributions(DB)
    print("ATTRIBUTIONS.md regenerated")

    # 5. research_progress.json — followups, completed, lock
    prog_path = os.path.join(DB, "research_progress.json")
    with open(prog_path, encoding="utf-8") as f:
        prog = json.load(f)
    assert prog.get("current", {}).get("id") == "mop-up-69", prog.get("current")
    items = prog["followups"]["items"]
    key = "t10c-5 german-era 1901 mandate rows"
    it = items[key]
    assert it["status"] == "open"
    it["detail"] = it["detail"] + (
        " [Mop-up-69, 2026-10-22] WORKED. VERDICT: the '1901' rows are fiction \u2014 Shanks placeholders, not "
        "German mandates. (1) Gazette hunt negative with receipts: no Verordnung/Bekanntmachung c.1899-1902 in any "
        "searchable route \u2014 Deutsches Kolonialblatt via DSDK full-text ('Zeitbestimmung' hits all "
        "astronomical; 'Normalzeit' hits only the Togo 15 Dec 1907 decree, the sole German colonial Normalzeit "
        "decree ever found); Spennemann colonial-legislation bibliography (zero time entries; the 1899 Posadowsky "
        "Verf\u00fcgung establishing the Islands Territory administration mentions no time). Amtsblatt "
        "Karolinen/Palau/Marianen + Marschallinseln routes bot-walled (Trove Anubis / Hamburg SUB Kitodo) \u2014 "
        "revisit banked. (2) Observed practice: c.1904 USNO table listed +10 as merely PROPOSED for the German "
        "Pacific possessions; 1906 Chigaku Zasshi table (end-1905 data) marked German Bismarck/KWL/Carolines/"
        "Marianas +10 as 'not implemented' (both via suikawiki compilation, read verbatim; primaries not directly "
        "viewed \u2014 J-STAGE/HathiTrust verification banked); Jaluit wireless station kept 170E-meridian time "
        "(+11:20) into Jan 1915, switching to JST at noon 9 Feb 1915; the Jan 1919 Japanese three-zone ordinance "
        "cites no German predecessor. (3) Provenance: tz git bcfcd982 (1993-11-22) created the 1901 rows from "
        "Shanks's International Atlas 3rd ed. (1991) 'date unknown' placeholder; Eggert retained them 2018-11-19 "
        "as merely 'not entirely implausible', citing Wikipedia. The Chuuk/Yap +10 vs Kosrae/Pohnpei +11 split "
        "back-projects the modern FSM state split (1999) and the Japanese 1919 scheme (Shanks himself had Yap at "
        "+9 from 1901). ENCODED at city level (zone layer stays): 5 re-grade rows lmt/probable->lmt/estimated "
        "(weno-fm, colonia-fm, tofol-fm, kolonia-fm, koror-pw; values/placeholder instants unchanged \u2014 no "
        "attestable replacement transition); 3 note enrichments on the Marshall cities' existing estimated T11 "
        "rows (majuro-mh, ebeye-mh, jaluit-mh). Revisit triggers: J-STAGE verification of the 1906 Chigaku Zasshi "
        "table; HathiTrust/Google Books USNO Publ. vol. 4 appendix; live-browser Amtsblatt OCR; Deutsche "
        "Seewarte station sheets via BSH."
    )
    it["status"] = "worked-mop-up-69"
    items["compiler-pacific-yap-link"] = {
        "status": "open",
        "detail": (
            "FLAGGED 2026-10-22 (mop-up-69), NOT fixed: zones.json Pacific/Yap holds Port Moresby rows (LMT "
            "9:48:40, PMMT 9:48:32, +10 from 1894-12-31T14:11:28Z) \u2014 the compiler followed the stale "
            "australasia comment '# For Chuuk and Yap see Pacific/Port_Moresby.' instead of backzone's "
            "authoritative 'Link Pacific/Chuuk Pacific/Yap' (backzone line 1727; local tzdata cache "
            "db/tools/.cache/tzdata/). No city currently uses Pacific/Yap (colonia-fm -> Pacific/Chuuk), so no "
            "live data corruption. Per Daniel's standing rule ('leave the seed as-is, correct the rows at city "
            "level', Oct 2026) the compiler/zones.json were left untouched \u2014 fixing is Daniel's call."
        ),
    }
    prog["followups"]["date"] = "2026-10-22"
    prog["followups"]["pass"] = "mop-up-69"
    prog["completed"].append({
        "id": "mop-up-69",
        "date": "2026-10-22",
        "summary": ("Mop-up-69 (sixty-ninth small-town/uncertainty gap-filling chunk; t10c-5 German-era 1901 "
                    "mandate rows) via coordinator + 3 research passes + 1 live-browser DSDK full-text session, "
                    "all primary/PD/facts-only. 794 cities (+0), 1376 sources (+7). VERDICT: the '1901' German-era "
                    "rows are fiction \u2014 Shanks placeholders, not German mandates. (1) Gazette hunt negative "
                    "with receipts: no German time Verordnung/Bekanntmachung c.1899-1902 in any searchable route "
                    "(DSDK full-text; Spennemann legislation bibliography; the 1899 Posadowsky Verf\u00fcgung "
                    "mentions no time); Amtsblatt routes bot-walled, revisit banked. (2) Observed practice: "
                    "c.1904 USNO table had +10 merely PROPOSED; 1906 Chigaku Zasshi table marked German "
                    "Bismarck/KWL/Carolines/Marianas +10 'not implemented' (via suikawiki, primaries not directly "
                    "viewed); Jaluit wireless on 170E-meridian time into Jan 1915; the Jan 1919 Japanese ordinance "
                    "cites no German predecessor. (3) Provenance: tz git bcfcd982 (1993-11-22) created the rows "
                    "from Shanks's 'date unknown' placeholder; Eggert kept them 2018 as 'not entirely "
                    "implausible'. The +10/+11 Carolines split back-projects the modern FSM split and the 1919 "
                    "Japanese scheme (Shanks had Yap at +9). City-level: 5 re-grade rows lmt/probable->lmt/"
                    "estimated (weno-fm, colonia-fm, tofol-fm, kolonia-fm, koror-pw; values unchanged); 3 note "
                    "enrichments (majuro-mh, ebeye-mh, jaluit-mh). FLAGGED (not fixed): zones.json Pacific/Yap "
                    "holds Port Moresby rows \u2014 compiler followed a stale comment over backzone's Link; no "
                    "city affected; banked as compiler-pacific-yap-link. Findings: hidden_files/mop69-A/B/C-"
                    "findings.json; encoder: tools/mop69_encode.py."),
    })
    prog["current"] = None
    if "current_started_at" in prog:
        del prog["current_started_at"]
    with open(prog_path, "w", encoding="utf-8") as f:
        json.dump(prog, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("followups updated; mop-up-69 completed; lock cleared")

    # 6. prepend CHANGELOG entry
    entry = """## [0.110.0] - 2026-10-22

Mop-up-69 (sixty-ninth small-town/uncertainty gap-filling chunk; t10c-5 German-era 1901 mandate rows) via coordinator + 3 research passes + 1 live-browser DSDK full-text session, all primary/PD/facts-only. 794 cities (+0), 1376 sources (+7). **VERDICT: the "1901" German-era rows are fiction \u2014 Shanks placeholders, not German mandates.** Three independent angles converged. **(1) Gazette hunt, negative with receipts:** no Verordnung/Bekanntmachung c.1899-1902 adopting standard time in the Pacific colonies in any searchable route \u2014 Deutsches Kolonialblatt via DSDK full-text ("Zeitbestimmung" 47 hits all astronomical position-finding; "Normalzeit" 6 hits, only time-zone-relevant one = the Togo decree of 15 Dec 1907, eff. 1908-01-01, the *only* German colonial Normalzeit decree ever found); Spennemann's annotated bibliography of German-language sources (legislation section, thousands of entries: zero Zeit/Normalzeit/Zeitbestimmung/Ortszeit entries; the 1899 Posadowsky Verf\u00fcgung establishing the Islands Territory administration mentions no time). The Amtsblatt f\u00fcr die Karolinen/Palau/Marianen and f\u00fcr die Marschallinseln routes are bot-walled (Trove Anubis / Hamburg SUB Kitodo) \u2014 revisit banked. **(2) Observed practice:** a c.1904 US Naval Observatory table listed +10 as merely *proposed* for the German Pacific possessions (Hayden, Publ. USNO 2nd Ser. vol. 4 appendix); the 1906 Chigaku Zasshi (Journal of Geography) table (end-1905 data) marked the German Bismarck Archipelago, Kaiser-Wilhelms-Land, Carolines and Marianas at +10 as "not implemented" (both via the suikawiki South-Sea-Islands compilation, read verbatim this run; primaries not directly viewed \u2014 J-STAGE/HathiTrust verification banked); the German-built Jaluit wireless station kept 170E-meridian time (+11:20, ~Jaluit LMT) into Jan 1915, switching to JST at noon on 9 Feb 1915; the Jan 1919 Japanese three-zone ordinance (135E/150E/165E) cites no German predecessor. **(3) Provenance:** tz git commit bcfcd982 (1993-11-22) created the 1901 LMT->zone rows (Truk LMT->+10, Ponape LMT->+11, Yap LMT->+9 to 1969 Oct, Majuro/Kwajalein LMT->+11) with Eggert's source note naming Shanks's *International Atlas* 3rd ed. (1991) as authority; Shanks used 1901-01-01 00:00 as an unknown-date placeholder worldwide; Eggert retained the rows on 2018-11-19 as merely "not entirely implausible", citing Wikipedia. The Chuuk/Yap +10 vs Kosrae/Pohnpei +11 split back-projects the modern FSM state split (documented 1999) and the Japanese 1919 scheme \u2014 Shanks himself had Yap at +9 from 1901. **City-level encoding (zone layer stays per standing rule):** the five 1901 seed rows re-graded lmt/probable -> lmt/**estimated** on weno-fm + colonia-fm (Chuuk/Yap, 1900-12-31T13:52:52Z LMT->+10), tofol-fm (Kosrae, 1900-12-31T13:08:04Z LMT->+11), kolonia-fm (Pohnpei, 1900-12-31T13:27:08Z LMT->+11), koror-pw (Palau, 1900-12-31T15:02:04Z LMT->+09) \u2014 values and placeholder instants unchanged (no attestable replacement transition exists); the three Marshall cities' 1901 instants already carried city-level estimated T11 rows (majuro-mh, ebeye-mh, jaluit-mh) \u2014 notes enriched with the mop-up-69 evidence. **5 new rows, 3 note enrichments, 0 new cities.** **Small towns:** t10c-16 (Lelu/Malem/Utwe/Nett/Sokehs/Tol/Fefan/Rull/Gagil/Melekeok) stays open as the dedicated small-town item; no sub-locality divergence found this chunk. **Flagged, not fixed (compiler is Daniel's call):** zones.json Pacific/Yap holds Port Moresby rows (LMT 9:48:40, PMMT 9:48:32, +10 from 1894-12-31T14:11:28Z) \u2014 the compiler followed the stale australasia comment "# For Chuuk and Yap see Pacific/Port_Moresby." instead of backzone's authoritative "Link Pacific/Chuuk Pacific/Yap"; no city currently uses Pacific/Yap (colonia-fm -> Pacific/Chuuk), so no live corruption; banked as compiler-pacific-yap-link. Bank item t10c-5 **worked** (revisit triggers: J-STAGE verification of the 1906 Chigaku Zasshi table; HathiTrust/Google Books USNO Publ. vol. 4 appendix; live-browser Amtsblatt OCR; Deutsche Seewarte station sheets via BSH). Findings: hidden_files/mop69-A/B/C-findings.json; encoder: tools/mop69_encode.py. Validate 13/13; 0 merged-chain breaks.

"""
    chg_path = os.path.join(DB, "CHANGELOG.md")
    with open(chg_path, encoding="utf-8") as f:
        old = f.read()
    assert old.startswith("## [0.109.0]"), old[:40]
    with open(chg_path, "w", encoding="utf-8") as f:
        f.write(entry + old)
    print("CHANGELOG 0.110.0 prepended")
    print("OK: %d new rows, %d enrichments" % (n_new, n_enrich))


if __name__ == "__main__":
    main()
