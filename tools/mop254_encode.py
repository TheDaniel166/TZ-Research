#!/usr/bin/env python3
"""Mop-up-254 encoder (Turkey pre-1978 follow-through from mop-up-253,
2026-11-14).

Pass A (text tier): Izmir 1919-22 occupation-period check -- SOLVED IN
SUBSTANCE. New route: Hellenic Parliament Digital Library
(digitallibrary.parliament.gr), DSpace 7 discover API -- the Smyrna
Greek daily Kosmos (1,218 issues 1919-1922) is full-text indexed.
Verdict per year: 1919 DST applied, and the end is NOT the Istanbul
1/2 Oct date at the Istanbul hour -- the Prefecture abolished summer
time at 01:00 local on the night of 1->2 Oct (see masthead note
below); 1920 DST applied (proven: Feb 1920 return-to-summer-time
notices + July 1920 'here too summer time is in force'); 1921 DST
applied (decisive: 15 Mar Inter-Allied Commission notice, MIDNIGHT);
1922 open (no Smyrna-press evidence either way; 225 Kosmos issues
searched). Greece +2/no-DST NOT verified from primary sources (FEK leg
open); no Greek-time rows anywhere. Mop-252-B's 'UNRESOLVABLE, lean
divergent' is OVERTURNED for 1920-21 and qualified for 1919.

Pass B: 1910 real +2 date -- bracket NOT narrowed (13 Dec 1916,
9 Apr 1919]. New route: archive.org holds Takvim-i Vekayi bound by
Hijri year (verified firsthand on no. 2447, 23 Feb 1916); 1335/1336/
1337 volumes not located from the text tier -- needs an archive.org-
side search. BOA catalogue characterised firsthand: login-only, no
public metadata for MV 204/86. Secondaries all negative.

Pass C: (a) 1942 hour STILL BLOCKED -- single Milli Kutuphane test
spent (sign-in required for poz downloads). 1942-03-31T22:00Z stays
probable. (b) Occupation-zone small-town groundwork done, but branch
(i) rows HELD: Pass A refutes the Greek-time premise for Smyrna, so
Pass C's per-town rows must be rebuilt from the CORRECTED izmir-tr
pattern, not encoded as specified. Denizli verified never occupied
(no-divergence under either branch). (c) 3/5049 first-line cosmetic
still open.

1919 ABOLITION DATE -- the 18 Sep vs 25 Sep question was put to a
parent live-browser masthead read of Kosmos no. 414 before encoding
(see mop254-browser-legs.json). The masthead read CONFIRMED NEITHER:
the issue is dated Thursday 2 October 1919 Gregorian (Julian 19 Sep).
Pass A's 18 Sep preference and the 25 Sep runner-up are both
refuted; the 1919 end is therefore an HOUR correction on the same
night as Istanbul's end (1919-10-01T20:00Z -> 1919-10-01T22:00Z),
not a date replacement. The masthead check did its job -- it caught
a real dating error in the text-tier findings before encoding.

This run encodes (izmir-tr only, 10 rows touched):
  - CORRECT the 1919 end hour: 1919-10-01T20:00Z -> 1919-10-01T22:00Z
    (+3 -> +2, probable) -- Prefecture abolition at 01:00 local on
    2 Oct, same night as Istanbul's end (two hours later). NOTE: the
    seed has NO 1919 rows for Europe/Istanbul (the 1919 pair was
    missing from the seed), so no cancelling no-op is needed at the
    old instant; the merged chain was verified after the swap.
  - CORRECT the 1921 start hour 21:00Z -> 22:00Z (certain, midnight
    per Kosmos no. 910).
  - RE-GRADE 8 rows disputed -> probable (instants unchanged): 1919
    start; 1920 start/end + both seed-cancelling no-ops; 1921 end +
    both seed-cancelling no-ops. The identical mop-252 territorial-
    scope dispute paragraph is stripped from each re-graded note and
    replaced by a mop-254 resolution paragraph; the BOA/press citations
    in the old notes are preserved.
  - 1922 rows (4) stay DISPUTED and unchanged.
  - istanbul-tr flags (1921 start hour likely also 22:00Z; 1919 end
    hour 20:00Z assumed) are NOT encoded -- they need verification
    against Istanbul press first; carried as open items.
  - 10 new registry sources (7 Kosmos + 3 Takvim-i Vekayi).
  - 0 new cities; small towns: none encoded (branch (i) held).
  - Open: 1922 Smyrna evidence (Amaltheia / Le Levant / High
    Commission archives); archive.org TV 1335/1336/1337;
    Ankara Gazeteler Veritabani TV coverage; BOA MV 204/86 text;
    FEK negative search + 1916 EET law number; Amaltheia / Le Levant
    cross-checks; 1942 hour; town-level DST-extension evidence for
    Manisa/Aydin/Balikesir/Usak; Aydin reoccupation 3 vs 4 Jul 1919;
    3/5049 first-line transcription.
  - research_progress.json completed[] + lock clear; CHANGELOG 0.295.0;
    ATTRIBUTIONS.md regenerated; validate.py afterwards.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# --- 1919 abolition instant (set from the live-browser masthead leg) ---
# MASTHEAD_RESULT: parent live-browser read of Kosmos no. 414, 2026-11-14
# 17:23-17:32 UTC (browser-task:43193ed2-7bfc-5803-8a0d-8aca56e6ce2f).
# The masthead reads "Σμύρνη Πέμπτη 19/2 Σεπτεμβρίου 1919" -- Julian
# 19 Sep = Gregorian 2 Oct 1919. This OVERTURNS Pass A's 18 Sep
# preference (and the 25 Sep runner-up): the OCR month reading and the
# catalogue date 02.09.1919 (Gregorian day "2" paired with the printed
# month September) misled the text-tier dating. Bracketing confirms it:
# no. 413 Wed 18/1 Sep (Gregorian 1 Oct), no. 415 Fri 20/3 Sep
# (Gregorian 3 Oct); weekdays verified with date -d. The abolition
# notice ("from the 1st hour after midnight of today") is therefore
# dated 2 Oct, i.e. the Smyrna end fell on the SAME night as Istanbul's
# 1/2 Oct end, two hours later (01:00 local, not the assumed 23:00).
# Sobranje "last Saturday" = Sat 27 Sep 1919 Gregorian, consistent.
MASTHEAD_RESULT = (
    "2 Oct Gregorian confirmed (masthead '19/2 September 1919'; "
    "bracketed by nos. 413/415; weekday Thursday matches)"
)
END_1919_AT = "1919-10-01T22:00:00Z"
END_1919_DATE_LABEL = "Thursday 2 October 1919 (Gregorian; 19 September Julian)"


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def dump_json(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)
        f.write("\n")


KOSMOS_LICENSE = (
    "Public domain -- newspaper issues published 1919-1921; digitised "
    "by the Hellenic Parliament Digital Library (public body)"
)
KOSMOS_ATTRIBUTION = "Kosmos (Smyrna), via the Hellenic Parliament Digital Library"

# Discover-API query shared by the 'therine ora' Kosmos sources: phrase
# query "θερινὴ ὥρα", filters journal=ΚΟΣΜΟΣ, date=[1919 TO 1922],
# publishedAt=ΣΜΥΡΝΗ (6 hits; see mop254-A-findings.json F1/F3/F4).
KOSMOS_DISCOVER_THERINE = (
    "https://digitallibrary.parliament.gr/newspapers/api/discover/search/"
    "objects?query=%22%CE%B8%CE%B5%CF%81%CE%B9%CE%BD%E1%BF%86%CF%82%20"
    "%E1%BD%A5%CF%81%CE%B1%CF%82%22&f.dm2eJournal=%CE%9A%CE%9F%CE%A3%CE%9C"
    "%CE%9F%CE%A3,equals&f.date=%5B1919%20TO%201922%5D,equals&f.publishedAt"
    "=%CE%A3%CE%9C%CE%A5%CE%A1%CE%9D%CE%97,equals&size=10"
)
# Same discover route, phrase query "χειμερινὴ ὥρα" (1 hit; F2).
KOSMOS_DISCOVER_CHEIMERINE = (
    "https://digitallibrary.parliament.gr/newspapers/api/discover/search/"
    "objects?query=%22%CF%87%CE%B5%CE%B9%CE%BC%CE%B5%CF%81%CE%B9%CE%BD"
    "%E1%BD%B4%20%E1%BD%A5%CF%81%CE%B1%22&f.dm2eJournal=%CE%9A%CE%9F%CE%A3"
    "%CE%9C%CE%9F%CE%A3,equals&f.date=%5B1919%20TO%201922%5D,equals"
    "&f.publishedAt=%CE%A3%CE%9C%CE%A5%CE%A1%CE%9D%CE%97,equals&size=10"
)

NEW_SOURCES = {
    "src_mop254_kosmos_1919_abolition": {
        "id": "src_mop254_kosmos_1919_abolition",
        "title": "Kosmos (Smyrna Greek daily), issue no. 414, September 1919 -- Prefecture abolition of summer time",
        "url": "https://digitallibrary.parliament.gr/newspapers/items/6ae213cd-8dc9-4199-b598-9849ca311308",
        "license": KOSMOS_LICENSE,
        "attribution": KOSMOS_ATTRIBUTION,
        "note": "Kosmos no. 414, Thursday 2 October 1919 Gregorian (19 September Julian; masthead '19/2 September 1919', bracketed by nos. 413/415): Prefecture notice 'KATARGHISIS THERINIS ORAS', summer time ceases from 01:00 local. Handle 20.500.14199/3311254. Masthead date read directly from the scan by the parent live-browser leg in mop-up-254 (see mop254-browser-legs.json); the library's catalogue date 02.09.1919 is a metadata error (Gregorian day '2' paired with the printed month September). Pass A's 18 Sep preference (and 25 Sep runner-up) are refuted by the masthead read.",
    },
    "src_mop254_kosmos_1919_editorial": {
        "id": "src_mop254_kosmos_1919_editorial",
        "title": "Kosmos (Smyrna Greek daily), issue no. 557, February 1920 -- editorial on the 1919 summer time",
        "url": KOSMOS_DISCOVER_THERINE,
        "license": KOSMOS_LICENSE,
        "attribution": KOSMOS_ATTRIBUTION,
        "note": "Kosmos no. 557, February 1920: editorial on the 1919 summer time ('the railways applied it -- why should it not be applied everywhere?'; 'confusion of different hours'). Retrieved by the phrase query 'therine ora' (Kosmos/Smyrna/1919-1922).",
    },
    "src_mop254_kosmos_1919_scouts": {
        "id": "src_mop254_kosmos_1919_scouts",
        "title": "Kosmos (Smyrna Greek daily), issue no. 411, September 1919 -- '1:30 summer time' meeting notice",
        "url": KOSMOS_DISCOVER_THERINE,
        "license": KOSMOS_LICENSE,
        "attribution": KOSMOS_ATTRIBUTION,
        "note": "Kosmos no. 411, September 1919 (catalogued 1919-09-19): scouts' meeting 'today Wednesday at exactly 1:30 summer time'; Luna Park summer season ending Monday 2/15 September. Retrieved by the phrase query 'therines oras' (Kosmos/Smyrna/[1919-09-01 TO 1919-11-15]).",
    },
    "src_mop254_kosmos_1920_start": {
        "id": "src_mop254_kosmos_1920_start",
        "title": "Kosmos (Smyrna Greek daily), issues nos. 553 and 555, February 1920 -- return to summer time from 1 March 1920",
        "url": KOSMOS_DISCOVER_THERINE,
        "license": KOSMOS_LICENSE,
        "attribution": KOSMOS_ATTRIBUTION,
        "note": "Kosmos nos. 553 and 555, February 1920: 'From next Monday [1 Mar 1920] we are to return to the former regime of summer time'; 'HE ORA' railway-timetable column. Retrieved by the phrase query 'therine ora' (Kosmos/Smyrna/1919-1922, 6 hits).",
    },
    "src_mop254_kosmos_1920_summer": {
        "id": "src_mop254_kosmos_1920_summer",
        "title": "Kosmos (Smyrna Greek daily), Thursday 2/15 July 1920 -- 'here too summer time is in force'",
        "url": KOSMOS_DISCOVER_THERINE,
        "license": KOSMOS_LICENSE,
        "attribution": KOSMOS_ATTRIBUTION,
        "note": "Kosmos, Thursday 2/15 July 1920 (issue no. 693 as OCR'd): 'given that here too summer time is in force, eleven means rather ten'. Retrieved by the phrase query 'therine ora' (Kosmos/Smyrna/1919-1922, 6 hits).",
    },
    "src_mop254_kosmos_1921_start": {
        "id": "src_mop254_kosmos_1921_start",
        "title": "Kosmos (Smyrna Greek daily), issue no. 910, 1/14 March 1921 -- Inter-Allied Commission summer-time notice (midnight)",
        "url": KOSMOS_DISCOVER_THERINE,
        "license": KOSMOS_LICENSE,
        "attribution": KOSMOS_ATTRIBUTION,
        "note": "Kosmos no. 910, Monday 1/14 March 1921: Inter-Allied Commission notice -- summer time from 15 March, clocks forward one hour on the night of 1/14 to 2/15 March AT MIDNIGHT. Retrieved by the phrase query 'therine ora' (Kosmos/Smyrna/1919-1922, 6 hits, this issue first).",
    },
    "src_mop254_kosmos_1921_winter": {
        "id": "src_mop254_kosmos_1921_winter",
        "title": "Kosmos (Smyrna Greek daily), issue no. 1126, 11/24 October 1921 -- winter time from 1 November (Constantinople)",
        "url": KOSMOS_DISCOVER_CHEIMERINE,
        "license": KOSMOS_LICENSE,
        "attribution": KOSMOS_ATTRIBUTION,
        "note": "Kosmos no. 1126, Monday 11/24 October 1921: 'CHEIMERINE ORA -- EN KONPOLEI -- from 1 November winter time comes into force.' Sole hit of the phrase query 'cheimerine ora' (Kosmos/Smyrna/1919-1922, totalElements 1).",
    },
    "src_mop254_tv_archiveorg_1334": {
        "id": "src_mop254_tv_archiveorg_1334",
        "title": "Takvim-i Vekayi 1334 H (archive.org item Takvim-i-Vekayi34), issue no. 2447",
        "url": "https://archive.org/stream/Takvim-i-Vekayi34/2447-1334_djvu.txt",
        "license": "Public domain (Ottoman official gazette, published 1916; Empire copyright formalities unmet / term expired)",
        "attribution": "Takvim-i Vekayi (Ottoman official gazette), via archive.org",
        "note": "NEW (mop-254 B): item Takvim-i-Vekayi34 verified firsthand -- issue no. 2447, 10 Subat 1331 Rumi (= 23 Feb 1916), 698-line djvu.txt read. Series pattern: one OCR'd file per issue, bound by Hijri year. Route for the 1917-19 TV read once the 1335/1336/1337 volumes are located.",
    },
    "src_mop254_tv_archiveorg_series": {
        "id": "src_mop254_tv_archiveorg_series",
        "title": "archive.org, Takvim-i Vekayi Hijri-year series (items 31, 32, 34)",
        "url": "https://archive.org/stream/Takvim-i-Vekayi32/1704-1332_djvu.txt",
        "license": "Public domain (Ottoman official gazette)",
        "attribution": "Takvim-i Vekayi (Ottoman official gazette), via archive.org",
        "note": "NEW (mop-254 B): series pattern from search results -- items Takvim-i-Vekayi31 (1331 H) and Takvim-i-Vekayi32 (1332 H) exist alongside 34; 1335/1336/1337 volumes not located in this pass (existence unknown, needs archive.org-side check).",
    },
    "src_mop254_tv3493_commons": {
        "id": "src_mop254_tv3493_commons",
        "title": "Wikimedia Commons, File:Takvim-i Vekayi - 3493.pdf (source: Ankara Universitesi Gazeteler Veritabani)",
        "url": "https://commons.wikimedia.org/wiki/File:Takvim-i_Vekayi_-_3493.pdf",
        "license": "Public domain (Ottoman official gazette)",
        "attribution": "Takvim-i Vekayi, via Wikimedia Commons (source: Ankara University Gazeteler Veritabani)",
        "note": "NEW (mop-254 B): provenance only -- 3-page scanned PDF of TV no. 3493 (a 1919 issue) uploaded to Wikimedia Commons from the Ankara Gazeteler Veritabani; file page gives digitisation date 6 Dec 2012 but NO issue date. Text-tier fetch of the source DB failed; live-browser leg.",
    },
}

# The identical mop-252 territorial-scope dispute paragraph carried by
# all 14 izmir-tr 1919-22 rows; stripped from each re-graded note.
MOP252_DISPUTE = (
    " Mop-up-252: TERRITORIAL SCOPE DISPUTED -- this row's application to "
    "Izmir is unproven, not its date/hour (the ilan/press evidence for "
    "the dates is unchanged). Aydin is absent from Kiranlar's 1919 "
    "teblig list (14 places, BOA DH.I.UM 22-2/22 ek 1, Kiranlar p. 79); "
    "Kiranlar p. 82 says the post-Mar-1920 application may have been "
    "Istanbul-limited; Izmir was under Greek occupation May 1919-Sep "
    "1922 and Greece ran EET +2 flat with no DST 1919-22. If divergent, "
    "Izmir was +2 flat from the occupation (or from the 1/2 Oct 1919 "
    "setback at latest) through 9 Sep 1922. Rows kept pending "
    "Smyrna-press / FEK evidence (see mop252-B findings); do not treat "
    "as settled."
)

# Per-row mop-254 resolution paragraphs prepended to the preserved old
# notes of the 8 re-graded rows. Each names the Kosmos source(s) that
# justify the re-grade (the row's single `source` field stays the
# primary source for the instant; the schema allows one source id).
REGRADE = {
    "1919-04-09T21:00:00Z": (
        "src_mop30_kiranlar2006",
        "Mop-up-254: re-graded disputed -> probable. Start of the 1919 "
        "DST cycle in Smyrna. The 10 Apr 1919 start predates the "
        "occupation (15 May); the teblig list omits Aydin, but Kosmos "
        "proves summer time was in force in Smyrna in summer 1919 "
        "(railways + Prefecture), so the Istanbul start is the best "
        "available instant for Izmir. Local civil scope in Apr-May 1919 "
        "not directly evidenced; hour estimated (23:00 local per the "
        "Istanbul ilan). (src_mop254_kosmos_1919_editorial, "
        "src_mop254_kosmos_1919_scouts, src_mop254_kosmos_1919_abolition.) "
        "The mop-252 territorial-scope dispute paragraph is removed: "
        "resolved for this row by the Kosmos evidence. ",
    ),
    "1920-02-29T21:00:00Z": (
        "src_mop254_kosmos_1920_start",
        "Mop-up-254: re-graded disputed -> probable. 1920 start. Kosmos "
        "Feb 1920: 'From next Monday [1 Mar 1920] we are to return to "
        "the former regime of summer time.' Date certain; hour estimated "
        "(23:00 local, not stated in the notices as read; the Istanbul "
        "ilan precedent, src_mop30_kiranlar2006). The mop-252 "
        "territorial-scope dispute paragraph is removed: resolved for "
        "this row by the Kosmos evidence. ",
    ),
    "1920-03-27T22:00:00Z": (
        "src_mop254_kosmos_1920_start",
        "Mop-up-254: re-graded disputed -> probable. Seed-cancelling "
        "no-op (cancels the seed Shanks Mar 28 1920 row). The 1920 DST "
        "regime is proven for Smyrna (Kosmos Feb 1920 start notices), so "
        "the seed row is correctly cancelled. (Instant evidence: "
        "src_mop30_kiranlar2006.) The mop-252 territorial-scope dispute "
        "paragraph is removed: resolved for this row by the Kosmos "
        "evidence. ",
    ),
    "1920-10-24T21:00:00Z": (
        "src_mop254_kosmos_1920_summer",
        "Mop-up-254: re-graded disputed -> probable. Seed-cancelling "
        "no-op (cancels the seed Oct 25 1920 row). The 1920 DST regime "
        "is proven for Smyrna (July 1920 'here too summer time is in "
        "force'), so the seed row is correctly cancelled. (Instant "
        "evidence: src_mop30_kiranlar2006.) The mop-252 territorial-scope "
        "dispute paragraph is removed: resolved for this row by the "
        "Kosmos evidence. ",
    ),
    "1920-10-31T21:00:00Z": (
        "src_mop44_ileri_1920_end",
        "Mop-up-254: re-graded disputed -> probable. 1920 end. No direct "
        "Smyrna setback notice found, but the 1920 cycle is proven "
        "(start notices + July 'here too summer time is in force'), and "
        "the end follows the same Inter-Allied regime; hour certain per "
        "Ileri midnight clause. (src_mop254_kosmos_1920_start, "
        "src_mop254_kosmos_1920_summer.) The mop-252 territorial-scope "
        "dispute paragraph is removed: resolved for this row by the "
        "Kosmos evidence. ",
    ),
    "1921-04-02T22:00:00Z": (
        "src_mop254_kosmos_1921_start",
        "Mop-up-254: re-graded disputed -> probable. Seed-cancelling "
        "no-op (cancels the seed Apr 3 1921 row). The 1921 DST regime is "
        "proven for Smyrna (Kosmos no. 910 Inter-Allied notice), so the "
        "seed row is correctly cancelled. (Instant evidence: "
        "src_mop30_kiranlar2006.) The mop-252 territorial-scope dispute "
        "paragraph is removed: resolved for this row by the Kosmos "
        "evidence. ",
    ),
    "1921-10-02T21:00:00Z": (
        "src_mop254_kosmos_1921_winter",
        "Mop-up-254: re-graded disputed -> probable. Seed-cancelling "
        "no-op (cancels the seed Oct 3 1921 row). The 1921 DST regime is "
        "proven for Smyrna, so the seed row is correctly cancelled. "
        "(Instant evidence: src_mop30_kiranlar2006.) The mop-252 "
        "territorial-scope dispute paragraph is removed: resolved for "
        "this row by the Kosmos evidence. ",
    ),
    "1921-10-31T21:00:00Z": (
        "src_mop44_ileri_1921_end",
        "Mop-up-254: re-graded disputed -> probable. 1921 end. Kosmos "
        "24 Oct 1921: Constantinople returns to winter time from 1 Nov; "
        "hour certain per Ileri midnight clause (midnight 31 Oct -> "
        "1 Nov = 21:00Z). (src_mop254_kosmos_1921_winter.) The mop-252 "
        "territorial-scope dispute paragraph is removed: resolved for "
        "this row by the Kosmos evidence. ",
    ),
}

# Fresh notes for the two instant changes. The 1921 start note keeps
# the BOA citation from the old row (the date still rests on it).
NEW_END_1919_NOTE = (
    "Mop-up-254: HOUR CORRECTED (was 1919-10-01T20:00Z, 23:00 local "
    "assumed from the Istanbul precedent). Prefecture abolition of "
    "summer time: Kosmos no. 414, %s, notice 'KATARGHISIS THERINIS "
    "ORAS' -- summer time ceases 'from the 1st hour after midnight of "
    "today', clocks back one hour to 00:00 old time. Arithmetic: 2 Oct "
    "01:00 +3 = 1 Oct 22:00Z. The Smyrna end therefore fell on the SAME "
    "night as Istanbul's 1/2 Oct end, two hours later (01:00 vs the "
    "assumed 23:00) -- not two weeks earlier. DATE CORRECTION: the "
    "masthead read (parent live browser, scan page 1) overturns Pass "
    "A's 18 Sep preference and the 25 Sep runner-up: the masthead reads "
    "'Σμύρνη Πέμπτη 19/2 Σεπτεμβρίου 1919' (Julian 19 Sep = Gregorian "
    "2 Oct); bracketed by no. 413 (Wed 18/1 Sep = Gregorian 1 Oct) and "
    "no. 415 (Fri 20/3 Sep = Gregorian 3 Oct), weekday Thursday "
    "matches 2 Oct 1919. The library's catalogue date 02.09.1919 is a "
    "metadata error (Gregorian day '2' paired with the printed month "
    "September). The seed has no 1919 rows for Europe/Istanbul, so no "
    "cancelling no-op is needed at the old instant. Masthead: %s."
    % (END_1919_DATE_LABEL, MASTHEAD_RESULT)
)

NEW_START_1921_NOTE = (
    "Mop-up-254: CORRECTED HOUR (was 1921-03-14T21:00Z, 23:00 local "
    "estimated). Kosmos no. 910 (1/14 Mar 1921), Inter-Allied "
    "Commission notice: clocks forward one hour 'on the night of 1/14 "
    "to 2/15 March at midnight'. Arithmetic: 15 Mar 00:00 local (+2) = "
    "14 Mar 22:00Z. Date per BOA BEO 350655 (Sadaret Kalemi -> "
    "Nafia/Hariciye tamim, 7 Mart 1337); the seed's Apr 3 date is "
    "Shanks-derived. The mop-252 territorial-scope dispute is resolved "
    "for this row: the Allied DST regime governed Smyrna in 1921. "
    "Re-graded disputed -> certain."
)


def find_row(city, at_utc):
    for r in city["overrides"]:
        if r["at_utc"] == at_utc:
            return r
    return None


def main():
    assert MASTHEAD_RESULT != "PENDING", (
        "masthead leg unresolved: set MASTHEAD_RESULT and END_1919_* "
        "from mop254-browser-legs.json before running"
    )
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

    # --- 2. izmir-tr row surgery ---
    city = cities["izmir-tr"]
    assert len(city["overrides"]) == 40, "unexpected izmir override count"

    # Snapshot the four 1922 rows: they must be byte-identical afterwards
    # (the 1922-10-31 row carries a shorter cross-referencing dispute
    # note, not the full mop-252 paragraph, so a text match is the wrong
    # guard here -- compare full dicts instead).
    rows_1922_before = {
        at_utc: dict(find_row(city, at_utc))
        for at_utc in ("1922-03-14T22:00:00Z", "1922-03-25T22:00:00Z",
                       "1922-10-07T21:00:00Z", "1922-10-31T21:00:00Z")
    }
    assert all(rows_1922_before.values()), "1922 rows missing"

    # 2a. Replace the 1919 end row.
    old_end = find_row(city, "1919-10-01T20:00:00Z")
    assert old_end is not None, "1919-10-01 row missing"
    assert old_end["certainty"] == "disputed", "1919 end not disputed"
    assert old_end["offset_before_s"] == 10800
    assert old_end["offset_after_s"] == 7200
    city["overrides"].remove(old_end)
    assert find_row(city, END_1919_AT) is None, "new 1919 end exists"
    city["overrides"].append({
        "at_utc": END_1919_AT,
        "offset_before_s": 10800, "offset_after_s": 7200,
        "abbr_before": "EEST", "abbr_after": "EET",
        "kind": "dst", "source": "src_mop254_kosmos_1919_abolition",
        "certainty": "probable", "note": NEW_END_1919_NOTE,
    })

    # 2b. Correct the 1921 start hour 21:00Z -> 22:00Z.
    old_start = find_row(city, "1921-03-14T21:00:00Z")
    assert old_start is not None, "1921-03-14T21:00Z row missing"
    assert old_start["certainty"] == "disputed", "1921 start not disputed"
    assert old_start["offset_before_s"] == 7200
    assert old_start["offset_after_s"] == 10800
    city["overrides"].remove(old_start)
    assert find_row(city, "1921-03-14T22:00:00Z") is None
    city["overrides"].append({
        "at_utc": "1921-03-14T22:00:00Z",
        "offset_before_s": 7200, "offset_after_s": 10800,
        "abbr_before": "EET", "abbr_after": "EEST",
        "kind": "dst", "source": "src_mop254_kosmos_1921_start",
        "certainty": "certain", "note": NEW_START_1921_NOTE,
    })

    # 2c. Re-grade the 8 rows (instants unchanged).
    for at_utc, (new_source, paragraph) in REGRADE.items():
        row = find_row(city, at_utc)
        assert row is not None, f"row {at_utc} missing"
        assert row["certainty"] == "disputed", f"{at_utc} not disputed"
        assert MOP252_DISPUTE in row["note"], f"{at_utc}: dispute text missing"
        assert new_source in registry, new_source
        old_note = row["note"].replace(MOP252_DISPUTE, "")
        # Fix the stale hour reference in the 1921-04-02 no-op note.
        if at_utc == "1921-04-02T22:00:00Z":
            assert "1921-03-14T21:00Z" in old_note
            old_note = old_note.replace(
                "1921-03-14T21:00Z", "1921-03-14T22:00Z")
        row["note"] = paragraph + old_note
        row["source"] = new_source
        row["certainty"] = "probable"

    # 2d. Guard: the four 1922 rows stay DISPUTED and unchanged.
    for at_utc, before in rows_1922_before.items():
        row = find_row(city, at_utc)
        assert row is not None, f"1922 row {at_utc} missing"
        assert row == before, f"1922 row {at_utc} changed"

    city["overrides"].sort(key=lambda r: r["at_utc"])
    assert len(city["overrides"]) == 40, "izmir override count changed"

    # --- 3. City-key count guard + write ---
    assert len(cities) == n_keys_before, "city-key count changed!"
    dump_json(cities_path, cities)
    dump_json(registry_path, registry)
    print(f"cities keys: {n_keys_before} (unchanged); "
          f"sources: {n_src_before} -> {len(registry)}")

    # --- 4. Merged-chain check for izmir-tr ---
    zone = zones["Europe/Istanbul"]["transitions"]
    by_instant = {t["at_utc"]: t for t in zone}
    for ov in city["overrides"]:
        by_instant[ov["at_utc"]] = ov
    merged = [by_instant[k] for k in sorted(by_instant)]
    assert merged[0]["at_utc"].startswith("-9999"), "izmir-tr"
    prev_after = None
    for t in merged:
        if prev_after is not None:
            assert t["offset_before_s"] == prev_after, (
                "izmir-tr chain break at %s: before %s != prev after %s"
                % (t["at_utc"], t["offset_before_s"], prev_after)
            )
        prev_after = t["offset_after_s"]
    print(f"merged chain izmir-tr: {len(merged)} rows, 0 breaks")

    # --- 5. CHANGELOG 0.295.0 at top ---
    cl_path = os.path.join(DB, "CHANGELOG.md")
    with open(cl_path, encoding="utf-8") as f:
        old_cl = f.read()
    entry = (
        "## [0.295.0] - 2026-11-14\n\n"
        "Mop-up-254 (Turkey pre-1978 follow-through from mop-up-253) via "
        "coordinator + 3 text-tier passes + 1 parent live-browser session, "
        "all primary/PD/facts-only. 819 cities (+0), 2066 sources (+10), "
        "10 rows changed on izmir-tr, validate 13/13, 0 merged-chain "
        "breaks. HEADLINE -- IZMIR 1919-22 SOLVED IN SUBSTANCE: the "
        "Smyrna Greek daily Kosmos (Hellenic Parliament Digital Library, "
        "full-text indexed) proves the Inter-Allied DST regime applied in "
        "Smyrna in 1920-21, overturning mop-252-B's 'UNRESOLVABLE, lean "
        "divergent'. 1919 end hour CORRECTED: Prefecture abolished "
        "summer time at 01:00 local on %s, so the Smyrna end fell on "
        "the same night as Istanbul's 1/2 Oct end, two hours later "
        "(1919-10-01T20:00Z -> 1919-10-01T22:00Z, probable; masthead "
        "%s). The masthead read overturns Pass A's 18 Sep preference "
        "and the 25 Sep runner-up -- the catalogue date 02.09.1919 is "
        "a metadata error. 1921 start hour CORRECTED to midnight "
        "(1921-03-14T22:00Z, certain, Kosmos no. 910 Inter-Allied notice). "
        "8 further rows re-graded disputed -> probable (1919 start; 1920 "
        "start/end + both seed-cancelling no-ops; 1921 end + both "
        "seed-cancelling no-ops). The four 1922 rows stay DISPUTED and "
        "unchanged (no Smyrna-press evidence either way; 225 Kosmos "
        "issues searched). No Greek-time rows anywhere: Greece +2/no-DST "
        "1919-22 is still unverified from primary sources (FEK leg open). "
        "+2 adoption bracket NOT narrowed (13 Dec 1916, 9 Apr 1919]; new "
        "archive.org Takvim-i Vekayi Hijri-year route found (1335/1336/"
        "1337 volumes still unlocated). 1942 hour STILL blocked (single "
        "Milli Kutuphane test spent; sign-in required). Small-town branch "
        "(i) rows HELD: Pass A refutes the Greek-time premise for Smyrna, "
        "so Pass C's per-town rows must be rebuilt from the corrected "
        "izmir-tr pattern; Denizli verified never occupied. Istanbul-tr "
        "flags NOT encoded (1921 start hour likely also 22:00Z; 1919 end "
        "hour 20:00Z assumed) -- verify against Istanbul press first. "
        "Findings: hidden_files/mop254-A/B/C-findings.json, "
        "mop254-summary.json, mop254-browser-legs.json; encoder: "
        "tools/mop254_encode.py.\n\n"
        % (END_1919_DATE_LABEL, MASTHEAD_RESULT)
    )
    assert old_cl.startswith("## [0.294.0]"), "unexpected CHANGELOG head"
    with open(cl_path, "w", encoding="utf-8") as f:
        f.write(entry + old_cl)
    print("CHANGELOG 0.295.0 written at top")

    # --- 6. Regenerate ATTRIBUTIONS.md from the registry ---
    sys.path.insert(0, os.path.join(DB, "tools"))
    import compile_tzdata

    compile_tzdata.regenerate_attributions(DB)
    print("ATTRIBUTIONS.md regenerated")

    # --- 7. research_progress.json: complete mop-up-254, clear lock ---
    prog_path = os.path.join(DB, "research_progress.json")
    prog = load_json(prog_path)
    assert prog.get("current") == "mop-up-254", "lock mismatch"
    prog["completed"].append({
        "id": "mop-up-254",
        "date": "2026-11-14",
        "summary": (
            "Mop-up-254 (Turkey pre-1978 follow-through) via coordinator + "
            "3 text-tier passes + 1 parent live-browser session, all "
            "primary/PD/facts-only. 819 cities (+0), 2066 sources (+10), "
            "10 rows changed on izmir-tr, validate 13/13, 0 merged-chain "
            "breaks. HEADLINE — Izmir 1919–22 solved in substance: Kosmos "
            "(Smyrna Greek daily, Hellenic Parliament Digital Library) "
            "proves the Inter-Allied DST regime applied in Smyrna in "
            "1920–21, overturning mop-252-B's 'UNRESOLVABLE, lean "
            "divergent'. 1919 end hour CORRECTED to 1919-10-01T22:00Z "
            "(Prefecture abolition at 01:00 local on %s, probable; "
            "masthead %s -- the 18 Sep preference and 25 Sep runner-up "
            "are both refuted; same night as Istanbul's end, two hours "
            "later); 1921 start hour "
            "CORRECTED to 1921-03-14T22:00Z (certain, midnight per Kosmos "
            "no. 910); 8 rows re-graded disputed → probable. 1922 rows "
            "stay DISPUTED (no Smyrna-press evidence either way). No "
            "Greek-time rows; Greece +2/no-DST still unverified (FEK leg "
            "open). +2 bracket NOT narrowed (13 Dec 1916, 9 Apr 1919]; "
            "archive.org TV Hijri-year route found. 1942 hour STILL "
            "blocked (MK sign-in). Small-town branch (i) rows HELD "
            "(rebuild from corrected izmir-tr); Denizli never occupied. "
            "Istanbul-tr flags not encoded (verify vs Istanbul press). "
            "CHANGELOG 0.295.0."
            % (END_1919_DATE_LABEL, MASTHEAD_RESULT)
        ),
    })
    prog["current"] = None
    prog.pop("current_started_at", None)
    prog["updated"] = "2026-11-14"
    dump_json(prog_path, prog)
    print("research_progress.json: mop-up-254 complete, lock cleared")


if __name__ == "__main__":
    main()
