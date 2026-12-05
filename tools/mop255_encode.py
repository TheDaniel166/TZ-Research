#!/usr/bin/env python3
"""Mop-up-255 encoder (Turkey pre-1978 follow-through, 5th chunk,
2026-11-14).

Coordinator + 3 text-tier passes + 1 parent live-browser session
(8 min, 3 legs), all primary/PD/facts-only.

Pass A (Istanbul hours): Q2 RESOLVED -- the 1921 DST start hour for
Istanbul is MIDNIGHT. Evidence: Kosmos no. 910 (1/14 Mar 1921),
Inter-Allied Commission notice, clocks forward 'on the night of 1/14
to 2/15 March at midnight' (already registered
src_mop254_kosmos_1921_start); Kiranlar 2006 pp. 79-80 process
account -- the Commission's text is the SINGLE source document for
the Istanbul decision (Commission text -> commissioners' approval ->
Hariciye joint takrir -> press ilan; BEO 350655 tamim, 7 Mart 1337,
transmits it); corroborated by Ileri, 14 Mart 1338, s. 1 (1922 start,
same 15 March date): 'Bu gece yarısından itibaren saatlerimizi bir
saat ileri sürmek suretiyle...' (Kiranlar p. 76 fn 36 / p. 80 fn 53).
CAVEAT (in the row note): the BEO 350655 tamim text itself was not
read (BOA catalogue login-only); Kiranlar cites it for the date only.
Graded certain to mirror the izmir-tr treatment of the identical
evidence. Q1 NO CHANGE: the Istanbul 1919 end hour was not recovered
from Istanbul press; the Smyrna 01:00 datum (Kosmos no. 414, re-dated
2 Oct Gregorian) weakens the 23:00 assumption but does not replace it
(different issuing authority) -- added to the 1919 end row's note.
Q3: no newly-accessible digitised Ileri/Ikdam 1919-1921 route;
Constantinople Greek-press route CLOSED (no holdings 1919-1922 in
the Hellenic Parliament Digital Library).

Pass B (Greece/FEK): FEK negative NOT completed in the text tier
(official API retrieval-only; search.et.gr JS-gated) -- staged as a
live-browser leg. 1916 EET law number NOT located. Strongest primary
evidence: KOINONIA 4 Apr 1919 -- Council rejected general DST,
railway-only (Macedonian railways). Greece +2 flat 1919-21 now
PROBABLE on primary Athens-press evidence, not certain. 1920-21
Athens hits are all Constantinople; two 1922 hits unread. No rows.

Pass C (small towns): clean Kosmos negative for all four towns
(phrase + town name = 0 hits, verified control); the 1921 notice
names no territory, so the regime cannot be extended by inference.
No rows. Aydin reoccupation leans 3 Jul 1919 (probable; two TUBA
chapters vs Dincel 2023 alone for 4 Jul) but the recapture date is
newly disputed (28 vs 30 Jun) and no hour source exists -- Aydin
rows blocked. Denizli confirmed never occupied -- CLOSED, no rows.
GeoNames coords verified for Aydin (37.845011, 27.839631),
Manisa (38.612019, 27.426469), Balikesir (39.649169, 27.886111,
ID 322165); Aydin/Manisa city IDs unverified; Usak unverified.

Parent live-browser legs (mop255-browser-legs.json): LEG 1 -- all four
archive.org Takvim-i Vekayi volumes exist (33/35/36/37); LEG 2 --
Ankara gazeteler veritabani DNS failure, unresolved; LEG 3 -- RG 6492
3/5049 first line RESOLVED/CLOSED verbatim ('10/10/1946 tarihinde
Montreux'de toplanmış olan Avrupa doğru mü-'; first word is the date,
not 'doğru'/'orerleri').

Parent TV bonus (text tier, this run): issues 3509 and 3510 _djvu.txt
read firsthand -- no DST ilan in either. 3509 masthead 25 Mart 1335
(= 7 Apr 1919); 3510 internal irade dates 25-30 Mart 1330
(~9-12 Apr 1919). The 'saat' hits are all court/commission/auction
contexts. Checked union for the Apr 1919 ilan is now 3508/3509/3510/
3511/3515/3520/3524, all negative; the ilan was a Hariciye circular +
press ilan, plausibly never gazetted in TV. Remaining unchecked April
issues: 3516-3519, 3521-3523, 3525.

This run encodes (istanbul-tr only, 3 rows touched):
  - CORRECT the 1921 start hour 21:00Z -> 22:00Z (certain).
  - Note-only update to the 1921-04-02T22:00Z no-op (referenced start
    instant 21:00Z -> 22:00Z).
  - Note enrichment on the 1919-10-01T20:00Z end row (Smyrna 01:00
    datum; instant/certainty unchanged, stays estimated).
  - 14 new registry sources (coordinator proposed 15 unique after
    dedup; nbs-circular-406 HELD -- Pass B saw it only in search
    results, not read firsthand, and no data depends on it).
  - 0 new cities; small towns: none encoded (no town-level evidence).
  - Open: Istanbul 1919 end hour; BEO 350655 tamim text; TV
    follow-through (3516-3519/3521-3523/3525, 1335 H, 1334 H Apr-Oct
    1916); FEK negative + 1916 law number (live browser); 1922 Athens
    hits unread; small-town Q1 for all four towns; Aydin dates;
    GeoNames IDs (Aydin/Manisa/Usak); Ankara gazeteler DNS; 1942 hour.
  - research_progress.json completed[] + lock clear; CHANGELOG 0.296.0;
    ATTRIBUTIONS.md regenerated; validate.py afterwards.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TV_ATTRIBUTION = "Takvim-i Vekayi (Ottoman official gazette), via archive.org"
TV_LICENSE = (
    "Public-domain original (Ottoman official gazette); archive.org "
    "hosting terms apply to the scans"
)

NEW_SOURCES = {
    "dspace-parliament-newspapers": {
        "id": "dspace-parliament-newspapers",
        "title": "Hellenic Parliament Digital Library -- Newspapers (DSpace)",
        "url": "https://digitallibrary.parliament.gr/newspapers/",
        "license": "Originals 1919-1922 (Greek press) are public domain by age; the DSpace portal's own reuse terms were not verified -- flag on registration.",
        "attribution": "Hellenic Parliament Digital Library",
        "note": "Mop-up-255 (Pass B): used firsthand via the discover API (Athens-press queries F10-F17; KOINONIA 4 Apr 1919 Council report). Collection-level entry; the per-issue Kosmos sources from mop-254 are registered separately. Constantinople coverage query totalElements 0 (Pass A F3) -- no Constantinople-published issues 1919-1922 in the library.",
    },
    "et-gr-fek-api-doc": {
        "id": "et-gr-fek-api-doc",
        "title": "FEK API documentation (et.gr)",
        "url": "https://site-test.et.gr/yphresia_api_gia_fek/",
        "license": "Official Greek Government Gazette portal; public, free, no authentication. Reuse terms not verified in detail -- flag on registration.",
        "attribution": "Greek Government Gazette (FEK), et.gr",
        "note": "Mop-up-255 (Pass B): retrieval-only API (F2). No full-text search endpoint exists; record the endpoint shapes, not a search capability. FEK negative search staged as a live-browser leg.",
    },
    "archive-org-tv1337": {
        "id": "archive-org-tv1337",
        "title": "Takvim-i Vekayi 1337 H (archive.org)",
        "url": "https://archive.org/details/takvim-i-vekayi37",
        "license": TV_LICENSE,
        "attribution": TV_ATTRIBUTION,
        "note": "Mop-up-255 (Pass B/C + parent): individual issue PDFs <issue>-1337.pdf; _djvu.txt files readable in the text tier. File range observed 3362-3536; issue 3554 NOT in this item. Checked for the Apr 1919 DST ilan (union across passes + parent): 3508, 3509, 3510, 3511, 3515, 3520, 3524 -- all negative ('saat' hits are court/commission/auction contexts; OCR caveats noted). 3509 masthead 25 Mart 1335 (= 7 Apr 1919); 3510 internal irade dates 25-30 Mart 1330 (~9-12 Apr 1919). Remaining unchecked April issues: 3516-3519, 3521-3523, 3525. TV publication of the ilan remains unestablished.",
    },
    "archive-org-tv1333": {
        "id": "archive-org-tv1333",
        "title": "Takvim-i Vekayi 1333 H (archive.org)",
        "url": "https://archive.org/details/Takvim-i-Vekayi33",
        "license": TV_LICENSE,
        "attribution": TV_ATTRIBUTION,
        "note": "Mop-up-255 (Pass B): existence verified by the parent's live-browser leg (advancedsearch numFound 1). Not yet read in this pass.",
    },
    "archive-org-tv1335": {
        "id": "archive-org-tv1335",
        "title": "Takvim-i Vekayi 1335 H (archive.org)",
        "url": "https://archive.org/details/Takvim-i-Vekayi35",
        "license": TV_LICENSE,
        "attribution": TV_ATTRIBUTION,
        "note": "Mop-up-255 (Pass B): existence verified by the parent's live-browser leg (advancedsearch numFound 1). 1335 H leg (Oct 1916-Sep 1917, +2 civil adoption notice) still open.",
    },
    "archive-org-tv1336": {
        "id": "archive-org-tv1336",
        "title": "Takvim-i Vekayi 1336 H (archive.org)",
        "url": "https://archive.org/details/takvim-i-vekayi36",
        "license": TV_LICENSE,
        "attribution": TV_ATTRIBUTION,
        "note": "Mop-up-255 (Pass B): existence verified by the parent's live-browser leg (advancedsearch numFound 1). 1336 H leg (Sep 1917-Aug 1918, +2 civil adoption notice) still open.",
    },
    "rg-6492-pdf": {
        "id": "rg-6492-pdf",
        "title": "Resmi Gazete 6492 (28/12/1946)",
        "url": "https://www.resmigazete.gov.tr/arsiv/6492.pdf",
        "license": "Turkish official gazette (Resmi Gazete), government publication; reuse terms not verified in detail -- flag on registration.",
        "attribution": "Resmi Gazete (Turkish official gazette)",
        "note": "Mop-up-255 (Pass B + parent live-browser leg): 3/5049 first line resolved and closed. First line verbatim: '10/10/1946 tarihinde Montreux'de toplanmış olan Avrupa doğru mü-'; second line: 'nasebetleri ve tren orerleri konferansının, Avrupa'da yaz saati tatbika-'. Neither 'doğru' nor 'orerleri' is the first word -- the first word is the date '10/10/1946'. PDF 5 pp; PDF p.1 = Sahife 11593 by consecutive numbering (PDF p.4 header 'Sahife: 11596').",
    },
    "dincel-2023-ctad-19-39": {
        "id": "dincel-2023-ctad-19-39",
        "title": "Dincel 2023, 'Greek Occupation of Western Anatolia according to Archival Documents', CTAD 19/39, pp. 1210-1211",
        "url": "https://www.academia.edu/126159047/Greek_Occupation_of_Western_Anatolia_according_to_Archival_Documents",
        "license": "not verified -- research lead",
        "attribution": "Dincel 2023, CTAD 19/39",
        "note": "Mop-up-255 (Pass C): read firsthand via Academia mirror (2897 lines). Occupation chronology; 4 Jul 1919 Aydin reoccupation (vs 3 Jul in two TUBA chapters). Direct CTAD PDF text-tier fetch failed -- barred from retry.",
    },
    "tuba-aydin-2023-ch03": {
        "id": "tuba-aydin-2023-ch03",
        "title": "Turan & Uzman, 'Aydın During the National Struggle', TUBA, DOI 10.53478/TUBA.978-625-8352-63-4.ch03",
        "url": "https://tuba.gov.tr/.../aydin-during-the-national-struggle",
        "license": "not verified -- research lead",
        "attribution": "Turan & Uzman 2023, TUBA",
        "note": "Mop-up-255 (Pass C): read firsthand. Aydin occupied 27 May 1919, recaptured 28 June, reoccupied 3 July 1919, liberated 7 Sep 1922. Recapture date newly disputed (28 Jun here vs 30 Jun Kostuklu + Dincel).",
    },
    "tuba-manisa-2023-ch04": {
        "id": "tuba-manisa-2023-ch04",
        "title": "Bilgi, 'Manisa During the National Struggle', TUBA, DOI 10.53478/TUBA.978-625-8352-63-4.ch04",
        "url": "https://tuba.gov.tr/.../manisa-during-the-national-struggle",
        "license": "not verified -- research lead",
        "attribution": "Bilgi 2023, TUBA",
        "note": "Mop-up-255 (Pass C): read firsthand (abstract only). Manisa occupied 25 May 1919, liberated 8 Sep 1922. No time content.",
    },
    "tuba-usak-2023-ch05": {
        "id": "tuba-usak-2023-ch05",
        "title": "Tutsak, 'Uşak During the National Struggle', TUBA, DOI 10.53478/TUBA.978-625-8352-63-4.ch05",
        "url": "https://tuba.gov.tr/.../usak-during-the-national-struggle",
        "license": "not verified -- research lead",
        "attribution": "Tutsak 2023, TUBA",
        "note": "Mop-up-255 (Pass C): read firsthand (abstract only). Usak occupied 29 Aug 1920. No time content.",
    },
    "kostuklu-tuba-denizli-ch01": {
        "id": "kostuklu-tuba-denizli-ch01",
        "title": "Köstüklü, 'Millî Mücadele Döneminde Denizli', TUBA, DOI 10.53478/TUBA.978-625-8352-64-1.ch01",
        "url": "http://saraykoyheyetimilliye.blogspot.com/2026/05/milli-mucadele-doneminde-denizli-nuri_11.html",
        "license": "not verified -- research lead",
        "attribution": "Köstüklü, TUBA (via blog reprint -- verify against the TUBA original)",
        "note": "Mop-up-255 (Pass C): read firsthand via BLOG REPRINT, not the TUBA original -- flag reprint status; verify against the TUBA original before treating as primary. Aydin retaken 30 June, reoccupied 3 July 1919; Manisa 25 May 1919; Aydin 27 May 1919; Nazilli evacuated 20 June 1919; Greeks never reached Denizli.",
    },
    "sunay-2021-balikesir": {
        "id": "sunay-2021-balikesir",
        "title": "Sunay 2021, Balikesir occupation, YTA 39 (2021), DOI 10.26650/YTA2021-842417",
        "url": "https://cdn.istanbul.edu.tr/file/JTA6CLJ8T5/029AF2E822AE484383F82D9F92BB8FF1",
        "license": "CC BY-NC 4.0",
        "attribution": "Sunay 2021, YTA 39",
        "note": "Mop-up-255 (Pass C): read firsthand (PDF; lines 0-389 of 3086 read in full + full-text 'saat' find). Balikesir occupied 30 June 1920, held more than two years. No DST/time-zone content.",
    },
    "geonames-search-tr-cities": {
        "id": "geonames-search-tr-cities",
        "title": "GeoNames web search pages (geonames.org/search.html?q=<city>&country=TR) + Balikesir place page",
        "url": "https://www.geonames.org/322165/balikesir.html",
        "license": "GeoNames data CC BY 4.0 (geonames.org/export/)",
        "attribution": "GeoNames (CC BY 4.0)",
        "note": "Mop-up-255 (Pass C): coords verified for Aydin (37.845011, 27.839631), Manisa (38.612019, 27.426469), Balikesir (39.649169, 27.886111, ID 322165). Aydin/Manisa city IDs unverified (Aydin outlink led to ADM1 province 322819); Usak unverified (search page network failure).",
    },
}

NEW_START_1921_NOTE = (
    "Mop-up-255: CORRECTED HOUR (was 1921-03-14T21:00Z, 23:00 local "
    "estimated). Inter-Allied Commission notice, Kosmos no. 910 (1/14 "
    "Mar 1921): clocks forward one hour 'on the night of 1/14 to 2/15 "
    "March at midnight'. Arithmetic: 15 Mar 00:00 local (+2) = 14 Mar "
    "22:00Z. The Commission's text is the source document for the "
    "Istanbul decision (Kiranlar 2006 pp. 79-80: Commission text -> "
    "commissioners' approval -> Hariciye -> press ilan; BEO 350655 "
    "tamim, 7 Mart 1337, transmits it), and the night matches "
    "Istanbul's 14->15 March start exactly. Corroborated by Ileri, 14 "
    "Mart 1338, s. 1 (1922 start, same 15 March date): 'Bu gece "
    "yarısından itibaren saatlerimizi bir saat ileri sürmek suretiyle...' "
    "(Kiranlar p. 76 fn 36 / p. 80 fn 53). CAVEAT: the BEO 350655 tamim "
    "text itself was not read (BOA catalogue login-only); Kiranlar "
    "cites it for the date only, so whether the tamim states an hour is "
    "still open (open item O4). Replaces the current 1921-03-14T21:00Z "
    "row (23:00 local, estimated)."
)

SMYRNA_0100_APPEND = (
    " Mop-up-255: the Smyrna end that same night was 01:00 local "
    "(Kosmos no. 414, Prefecture abolition, encoded on izmir-tr as "
    "1919-10-01T22:00Z) -- this weakens the 23:00 assumption but does "
    "not replace it (different issuing authority); the row stays "
    "estimated pending Ileri Oct 1919 / Ikdam / BOA SD 2842/32 ek 1."
)


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def dump_json(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)
        f.write("\n")


def find_row(city, at_utc):
    for r in city["overrides"]:
        if r["at_utc"] == at_utc:
            return r
    return None


def main():
    cities_path = os.path.join(DB, "data", "cities.json")
    registry_path = os.path.join(DB, "sources", "registry.json")
    zones_path = os.path.join(DB, "data", "zones.json")
    cities = load_json(cities_path)
    registry = load_json(registry_path)
    zones = load_json(zones_path)
    n_keys_before = len(cities)
    n_src_before = len(registry)

    # --- 1. New registry sources ---
    for key, src in NEW_SOURCES.items():
        assert key not in registry, f"source {key} already registered"
        registry[key] = src
    assert "src_mop254_kosmos_1921_start" in registry

    # --- 2. istanbul-tr row surgery ---
    city = cities["istanbul-tr"]
    assert len(city["overrides"]) == 40, "unexpected istanbul override count"

    # Snapshot the four 1922 rows: they must be byte-identical afterwards.
    rows_1922_before = {
        at_utc: dict(find_row(city, at_utc))
        for at_utc in ("1922-03-14T22:00:00Z", "1922-03-25T22:00:00Z",
                       "1922-10-07T21:00:00Z", "1922-10-31T21:00:00Z")
    }
    assert all(rows_1922_before.values()), "1922 rows missing"

    # 2a. Correct the 1921 start hour 21:00Z -> 22:00Z.
    old_start = find_row(city, "1921-03-14T21:00:00Z")
    assert old_start is not None, "1921-03-14T21:00Z row missing"
    assert old_start["certainty"] == "probable", "1921 start not probable"
    assert old_start["offset_before_s"] == 7200
    assert old_start["offset_after_s"] == 10800
    assert old_start["source"] == "src_mop30_kiranlar2006"
    city["overrides"].remove(old_start)
    assert find_row(city, "1921-03-14T22:00:00Z") is None
    city["overrides"].append({
        "at_utc": "1921-03-14T22:00:00Z",
        "offset_before_s": 7200, "offset_after_s": 10800,
        "abbr_before": "EET", "abbr_after": "EEST",
        "kind": "dst", "source": "src_mop254_kosmos_1921_start",
        "certainty": "certain", "note": NEW_START_1921_NOTE,
    })

    # 2b. Note-only update to the 1921-04-02 no-op.
    noop = find_row(city, "1921-04-02T22:00:00Z")
    assert noop is not None, "1921-04-02 no-op missing"
    assert noop["certainty"] == "probable"
    assert "1921-03-14T21:00Z" in noop["note"]
    noop["note"] = noop["note"].replace(
        "1921-03-14T21:00Z.",
        "1921-03-14T22:00Z (hour corrected mop-255; was 21:00Z)."
    )
    assert "1921-03-14T22:00Z" in noop["note"]

    # 2c. Note enrichment on the 1919 end row (instant/certainty unchanged).
    end1919 = find_row(city, "1919-10-01T20:00:00Z")
    assert end1919 is not None, "1919-10-01 row missing"
    assert end1919["certainty"] == "estimated"
    assert SMYRNA_0100_APPEND.strip() not in end1919["note"]
    end1919["note"] = end1919["note"] + SMYRNA_0100_APPEND

    # 2d. Guard: the four 1922 rows stay DISPUTED and unchanged.
    for at_utc, before in rows_1922_before.items():
        row = find_row(city, at_utc)
        assert row is not None, f"1922 row {at_utc} missing"
        assert row == before, f"1922 row {at_utc} changed"

    city["overrides"].sort(key=lambda r: r["at_utc"])
    assert len(city["overrides"]) == 40, "istanbul override count changed"

    # --- 3. City-key count guard + write ---
    assert len(cities) == n_keys_before, "city-key count changed!"
    dump_json(cities_path, cities)
    dump_json(registry_path, registry)
    print(f"cities keys: {n_keys_before} (unchanged); "
          f"sources: {n_src_before} -> {len(registry)}")

    # --- 4. Merged-chain check for istanbul-tr ---
    zone = zones["Europe/Istanbul"]["transitions"]
    by_instant = {t["at_utc"]: t for t in zone}
    for ov in city["overrides"]:
        by_instant[ov["at_utc"]] = ov
    merged = [by_instant[k] for k in sorted(by_instant)]
    assert merged[0]["at_utc"].startswith("-9999"), "istanbul-tr"
    prev_after = None
    for t in merged:
        if prev_after is not None:
            assert t["offset_before_s"] == prev_after, (
                "istanbul-tr chain break at %s: before %s != prev after %s"
                % (t["at_utc"], t["offset_before_s"], prev_after)
            )
        prev_after = t["offset_after_s"]
    print(f"merged chain istanbul-tr: {len(merged)} rows, 0 breaks")

    # --- 5. CHANGELOG 0.296.0 at top ---
    cl_path = os.path.join(DB, "CHANGELOG.md")
    with open(cl_path, encoding="utf-8") as f:
        old_cl = f.read()
    entry = (
        "## [0.296.0] - 2026-11-14\n\n"
        "Mop-up-255 (Turkey pre-1978 follow-through, 5th chunk) via "
        "coordinator + 3 text-tier passes + 1 parent live-browser session "
        "(8 min, 3 legs) + parent text-tier TV reads, all primary/PD/"
        "facts-only. 819 cities (+0), 2080 sources (+14), 3 rows touched "
        "on istanbul-tr, validate 13/13, 0 merged-chain breaks. HEADLINE "
        "-- ISTANBUL 1921 START HOUR CORRECTED TO MIDNIGHT (certain): "
        "the Inter-Allied Commission notice (Kosmos no. 910, 1/14 Mar "
        "1921) is the source document for the Istanbul decision "
        "(Kiranlar pp. 79-80 process account; BEO 350655 tamim transmits "
        "it), corroborated by Ileri 14 Mart 1338 midnight quotation for "
        "the same 15 March start in 1922 -- istanbul-tr 1921-03-14T21:00Z "
        "-> 1921-03-14T22:00Z, probable -> certain (caveat: the BEO "
        "350655 tamim text itself unread, BOA catalogue login-only; "
        "Kiranlar cites it for the date only). The 1921-04-02 no-op note "
        "updated to the corrected instant. The Istanbul 1919 end hour "
        "stays unrecovered (1919-10-01T20:00Z, estimated; Smyrna 01:00 "
        "datum added to its note -- it weakens the 23:00 assumption but "
        "does not replace it). Greece +2 flat 1919-21 rises to PROBABLE "
        "on primary Athens-press evidence (KOINONIA 4 Apr 1919: Council "
        "rejected general DST, railway-only) -- FEK negative still open "
        "(live-browser leg). Small towns: clean Kosmos negative for "
        "Manisa/Aydin/Balikesir/Usak, no rows; the 1921 notice names no "
        "territory, so the regime cannot be extended by inference; "
        "Aydin reoccupation leans 3 Jul 1919 but the recapture date is "
        "newly disputed (28 vs 30 Jun) and no hour source exists; "
        "Denizli confirmed never occupied and CLOSED. TV bonus: archive."
        "org issues 3509 + 3510 read firsthand by the parent (no DST "
        "ilan in either; 3509 masthead 25 Mart 1335 = 7 Apr 1919; 3510 "
        "irade dates 25-30 Mart 1330) -- the checked union for the Apr "
        "1919 ilan is now 3508/3509/3510/3511/3515/3520/3524, all "
        "negative; the ilan was a Hariciye circular + press ilan, "
        "plausibly never gazetted in TV. All four TV volumes confirmed "
        "to exist on archive.org. RG 6492 / 3/5049 first line CLOSED "
        "verbatim (first word is the date '10/10/1946'). Ankara "
        "gazeteler veritabani still DNS-dead. 1922 rows stay DISPUTED. "
        "Findings: hidden_files/mop255-A/B/C-findings.json, "
        "mop255-summary.json, mop255-browser-legs.json; encoder: "
        "tools/mop255_encode.py.\n\n"
    )
    assert old_cl.startswith("## [0.295.0]"), "unexpected CHANGELOG head"
    with open(cl_path, "w", encoding="utf-8") as f:
        f.write(entry + old_cl)
    print("CHANGELOG 0.296.0 written at top")

    # --- 6. Regenerate ATTRIBUTIONS.md from the registry ---
    sys.path.insert(0, os.path.join(DB, "tools"))
    import compile_tzdata

    compile_tzdata.regenerate_attributions(DB)
    print("ATTRIBUTIONS.md regenerated")

    # --- 7. research_progress.json: complete mop-up-255, clear lock ---
    prog_path = os.path.join(DB, "research_progress.json")
    prog = load_json(prog_path)
    cur = prog.get("current")
    assert isinstance(cur, dict) and cur.get("id") == "mop-up-255", (
        "lock mismatch: %r" % (cur,))
    prog["completed"].append({
        "id": "mop-up-255",
        "date": "2026-11-14",
        "summary": (
            "Mop-up-255 (Turkey pre-1978 follow-through) via coordinator + "
            "3 text-tier passes + 1 parent live-browser session (8 min) + "
            "parent text-tier TV reads, all primary/PD/facts-only. 819 "
            "cities (+0), 2080 sources (+14), 3 rows touched on "
            "istanbul-tr, validate 13/13, 0 merged-chain breaks. HEADLINE "
            "— Istanbul 1921 start hour corrected to midnight (certain): "
            "Kosmos no. 910 Inter-Allied notice is the source document "
            "for the Istanbul decision (Kiranlar pp. 79-80; BEO 350655 "
            "tamim transmits it; Ileri 14 Mart 1338 midnight quotation "
            "corroborates) — 1921-03-14T21:00Z -> 1921-03-14T22:00Z, "
            "probable -> certain (caveat: BEO 350655 tamim text unread). "
            "1921-04-02 no-op note updated; 1919 end row note enriched "
            "with the Smyrna 01:00 datum (instant stays 1919-10-01T20:00Z "
            "estimated). Greece +2 flat 1919-21 now PROBABLE (KOINONIA "
            "4 Apr 1919); FEK negative still open. Small towns: clean "
            "Kosmos negative, no rows; Aydin dates disputed; Denizli "
            "closed (never occupied). TV: issues 3509/3510 read by the "
            "parent, no ilan; checked union now 7 issues, all negative. "
            "RG 6492 / 3/5049 first line CLOSED verbatim. Ankara "
            "gazeteler still DNS-dead. 1922 rows stay DISPUTED. "
            "CHANGELOG 0.296.0."
        ),
    })
    prog["current"] = None
    prog.pop("current_started_at", None)
    prog["updated"] = "2026-11-14"
    dump_json(prog_path, prog)
    print("research_progress.json: mop-up-255 complete, lock cleared")


if __name__ == "__main__":
    main()
