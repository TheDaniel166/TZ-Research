#!/usr/bin/env python3
"""mop70_encode.py — merge mop-up-70 (t10c-9: Oct-1979 Kiribati instruments).

Findings: hidden_files/mop70-A-findings.json (instrument hunt + tzdata
provenance) and hidden_files/mop70-B-findings.json (WXLE lead verification +
Canton 1971-79 observed-time). All primary/PD/facts-only; two research passes
(agent A: 1979-instrument hunt; agent B: WXLE lead + observed-time bracketing).

VERDICT on the two Oct-1979 rows (Pacific/Kiritimati -10:40->-10 and
Pacific/Kanton -12->-11): no Oct-1979 instrument was located in any route.
The rows are Shanks-derived month-precision modeling syntheses:

(1) tzdata provenance recovered from the git history: commit bcfcd982
    (1993-11-22, Arthur David Olson, "Shanks/Eggert changes", SCCS
    australasia 7.15) introduced both rows from Thomas G. Shanks's
    International Atlas (6th ed.) via Paul Eggert's adaptation. The
    abbreviations used ("1979 Oct") are the month-precision convention;
    no evidence was ever cited in tzdata. Eggert's stated source doctrine
    (2017-02-10 comment in the a25d6154 abbreviation-removal patch):
    "Unless otherwise specified, the source for data through 1990 is:
    Thomas G. Shanks and Rique Pottenger, The International Atlas
    (6th edition)." The 1979 Oct rows sit exactly in the "unless otherwise
    specified" bucket. tz 2021b NEWS describes the era's fixes as
    correcting "entries originally derived from Shanks, Whitman, and
    Mundell"; the 2021 batch touched only the pre-1937 Kanton note, never
    the 1979 rows. Hyperkitty: no correspondent ever supplied a primary
    source or discussed evidence for the rows (only the 2017 abbreviation
    patch thread and Bruce Lilly's 2001 "Time zone trivia" thread, which
    questioned the -10:40 row without replies).

(2) The 1979 instrument hunt went negative with receipts: no digitized
    Kiribati Gazette 1979 run exists online (physical holdings: Kiribati
    National Archives, Tarawa); PacLII's Kiribati gazette database exists
    (IALS description) but returned HTTP 403 to direct fetches this run;
    FAOLEX/InforMEA indexes hold no time-related 1979 Legal Notice
    (Legal Notice No. 31 of 1979 confirms the numbered series existed);
    no Honolulu press (Star-Bulletin/Advertiser) Oct-Dec 1979 item found;
    Pacific Islands Monthly Aug/Sep/Oct 1979 + Mar 1980 opened and
    full-text searched — zero time content; the Kiribati Act 1979 and
    Independence Order 1979 (SI 1979/719) and the Treaty of Tarawa
    (signed 1979-09-20, Senate Executive Report, SERIALSET-13515) contain
    no time provisions. Neither independence (1979-07-12) nor the treaty
    anchors the "October" month. Western Pacific Archives (U. Auckland)
    British colonial records stop 1978; PMB 2008 Tarawa fieldwork (EAP110)
    stops 1975.

(3) The WXLE lead VERIFIES conditionally: David Ricquish's Radio Heritage
    Foundation item (Bryan Clark's log) reads "At 0800 GMT on 17 January
    1973, Wellington DXer Bryan Clark heard ... on 1385 kHz 'It's 9
    o'clock. This is the American Forces Radio and Television Service,
    WXLE, broadcasting from Canton Island in the Phoenix Islands'."
    Arithmetic: 0800 GMT = 21:00 previous-day local under GMT-11, i.e.
    "9 o'clock" fits exactly; -12 would give "8 o'clock", Honolulu -10
    would give "10 o'clock". Ruled out as alternatives: -12, -10, Zulu,
    +1 (absurd). Caveats: single-source secondhand DJ time-check, taped
    ID spots possible (DJ Girard's own account confirms WXLE used
    pre-recorded IDs), DXer GMT logging could be off by an hour.
    If taken at face value, Canton was already at -11 in Jan 1973 —
    latest -12 evidence is the Air Pacific schedule effective 1971-07-06
    (mop66-A), so the -12->-11 change falls between 1971-07-06 and
    1973-01-17, six years before the seed's "1979 Oct". A single
    conditional observation cannot move a row, so the row is graded
    DISPUTED at city level with the tension documented.

(4) Kiritimati: no independent pre-1994 anchor at all; -10:40 origin
    unknown (-10:40 = 160W exactly, 11 min ahead of Kiritimati's own
    LMT -10:29:20; unattested outside Shanks; Eggert's "LINT"/"Line Is
    Time" gloss was invented, removed 2017). City-level re-grade:
    certain -> estimated.

MERGE (zone layer stays per standing rule): two city-level chain rows
mirroring the zone instants with honest grades:
- kanton-ki 1979-10-01T12:00:00Z -12->-11: decree/disputed
- london-ki 1979-10-01T10:40:00Z -1040->-10: decree/estimated
Values and instants unchanged (no attestable replacement exists).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from compile_tzdata import regenerate_attributions

DB = os.path.dirname(HERE)

NEW_SOURCES = {
    "src_mop70_tzgit_provenance": {
        "id": "src_mop70_tzgit_provenance",
        "title": ("tz (IANA time zone database) git history — provenance of the 1979 Oct rows: "
                  "commit bcfcd982 (1993-11-22, Arthur David Olson, 'Shanks/Eggert changes', "
                  "SCCS australasia 7.15); Eggert's 2017-02-10 stated source doctrine "
                  "(source for data through 1990 = Shanks & Pottenger, The International Atlas "
                  "6th ed., 'unless otherwise specified'); tz 2021b NEWS ('entries originally "
                  "derived from Shanks, Whitman, and Mundell'); commit a25d6154 (2017, "
                  "abbreviation removal: LINT/PHOT/LIT/THT were Eggert inventions); commit "
                  "9edbcd11 (2018-02-04, dateline rows corrected to 1994 Dec 31); "
                  "hyperkitty search 'Kiritimati' (no evidence thread ever)"),
        "url": "https://github.com/eggert/tz",
        "license": "tzdata is public domain; used as provenance documentation only",
        "attribution": "IANA Time Zone Database (tzdata)",
        "note": (
            "Provenance documentation (mop-up-70), read from the tz git history and NEWS "
            "file: commit bcfcd982 (1993-11-22, Arthur David Olson) introduced both rows — "
            "'Zone Pacific/Enderbury -12:35:40 - LMT 1901; -12:00 - KJT 1979 Oct; -11:00 - SST' "
            "and 'Zone Pacific/Kiritimati -10:29:20 - LMT 1901; -10:40 - LIT 1979 Oct; "
            "-10:00 - THT' — from Thomas G. Shanks's International Atlas (6th ed.) via Paul "
            "Eggert's adaptation (Shanks is NOT ingested into this database). No evidence "
            "was ever cited in tzdata for the 1979 rows. Eggert's stated doctrine "
            "(2017-02-10, surfaced in the a25d6154 patch): 'Unless otherwise specified, "
            "the source for data through 1990 is: Thomas G. Shanks and Rique Pottenger, "
            "The International Atlas (6th edition).' The 1979 Oct rows sit in the "
            "'unless otherwise specified' bucket. tz 2021b NEWS describes era fixes as "
            "correcting 'entries originally derived from Shanks, Whitman, and Mundell' — "
            "the 2021 batch touched only the pre-1937 Kanton note. Hyperkitty search for "
            "'Kiritimati' returns only the 2017 abbreviation-removal thread and Bruce "
            "Lilly's 2001 'Time zone trivia' (questioning -10:40, no replies); no "
            "correspondent ever supplied a primary source for the Oct-1979 rows. The "
            "1979-10-01 instants are Shanks month-precision modeling syntheses, not "
            "documented changes."
        ),
    },
    "src_mop70_radioheritage_wxle": {
        "id": "src_mop70_radioheritage_wxle",
        "title": ("Radio Heritage Foundation — 'Canton Island in the Phoenix Islands Group, "
                  "WXLE Radio 1385' (David Ricquish, from Wellington DXer Bryan Clark's log); "
                  "companion pages: Wavescan 502/503 (Canton radio history), "
                  "WXLE Memories (Larry Girard account)"),
        "url": "https://www.radioheritage.com/story15/",
        "license": ("article (c) Radio Heritage Foundation; facts extracted as research "
                    "lead only — NOT ingested as data"),
        "attribution": "Radio Heritage Foundation (research lead only)",
        "note": (
            "Unverified single-source lead (mop-up-70): 'At 0800 GMT on 17 January 1973, "
            "Wellington DXer Bryan Clark heard the following announcement on 1385 kHz "
            "\"It's 9 o'clock. This is the American Forces Radio and Television Service, "
            "WXLE, broadcasting from Canton Island in the Phoenix Islands\".' "
            "Arithmetic: 0800 GMT = 21:00 previous-day local under GMT-11 → '9 o'clock' "
            "fits exactly; -12 would give 8 o'clock, Honolulu -10 would give 10 o'clock, "
            "Zulu 8 o'clock. If taken at face value, Canton was already at -11 in "
            "Jan 1973. Caveats: secondhand DJ time-check; taped ID spots possible (DJ "
            "Larry Girard's own account, on Kanton Aug 1971–Jul 1972, confirms WXLE used "
            "pre-recorded IDs); DXer GMT logging could be off by an hour. Probative "
            "value moderate. Station chronology (Wavescan 502/503): WXLE transferred "
            "Eniwetok→Canton 1969, on air ~1971 under Kentron "
            "Hawaii Ltd (Lowell White, 300+ USAF-contract personnel), operator changed to "
            "Global Associates Oct 1974 (Max Chapman), USAF radar phased out Dec 1975, "
            "volunteer operation from 1976-01-07, off air 1979. Direct page fetch timed "
            "out; text verified via two independent search-snippet renderings plus "
            "Wavescan cross-checks."
        ),
    },
    "src_mop70_treaty_tarawa": {
        "id": "src_mop70_treaty_tarawa",
        "title": ("98th Congress Senate Executive Report on the Treaty of Friendship "
                  "Between the United States of America and the Republic of Kiribati "
                  "(Treaty of Tarawa), signed 1979-09-20 — via govinfo, SERIALSET-13515"),
        "url": "https://www.govinfo.gov/content/pkg/SERIALSET-13515_00_00-007-0006-0000/pdf/SERIALSET-13515_00_00-007-0006-0000.pdf",
        "license": "public domain (US government work)",
        "attribution": "U.S. Senate / govinfo (public domain)",
        "note": (
            "Honest negative context (mop-up-70): the Treaty of Tarawa (signed 1979-09-20 "
            "at Tarawa; US recognized Kiribati sovereignty over 14 islands incl. Canton "
            "and Christmas; Senate approved 1983-06-21; entered into force 1983-09-23 at "
            "Suva) is purely sovereignty/friendship — the Senate report's "
            "section-by-section analysis covers Articles 1–3 (sovereignty, consultation, "
            "US use of facilities) with NO time-zone provisions. September 1979 offers "
            "no time-change anchor. DOD decision 1979-03-19: the Canton complex was no "
            "longer needed; USAF contract personnel left just before Kiribati "
            "independence (1979-07-12); the Governor of American Samoa was appointed "
            "Interior Department agent for Canton with an American Samoan representative "
            "on the island (American Samoa = -11 — a possible association mechanism, "
            "hypothesis only, not evidence). The adopted offsets (-11, -10) were not a "
            "unification with Tarawa (+12)."
        ),
    },
    "src_mop70_kiribati_act_1979": {
        "id": "src_mop70_kiribati_act_1979",
        "title": ("Kiribati Act 1979 (c.27, Royal Assent 1979-06-19) and the Kiribati "
                  "Independence Order 1979 (SI 1979/719, made 1979-06-26) — "
                  "legislation.gov.uk full text"),
        "url": "https://www.legislation.gov.uk/uksi/1979/719/made?view=plain",
        "license": "UK Crown copyright, reuse under the Open Government Licence (OGL)",
        "attribution": "UK legislation.gov.uk (OGL)",
        "note": (
            "Honest negative (mop-up-70), read in full text: Kiribati Act 1979 sets "
            "independence effective 1979-07-12; the Independence Order 1979 (Schedule 2 "
            "lists 'Kanton (otherwise known as Abariringa or Canton)' and 'Kiritimati "
            "(otherwise known as Christmas)' in Kiribati territory). Neither "
            "instrument contains any time provision — independence day offers no anchor "
            "for the October-1979 rows. 'Contains public sector information licensed "
            "under the Open Government Licence v3.0.'"
        ),
    },
}

NOTE_KANTON = (
    "Mop-up-70 re-grade of the seed's 1979 row (zone layer: decree/certain, src_iana_2026e): "
    "NO Oct-1979 instrument has been located in any route (Kiribati Gazette 1979 exists only "
    "as physical holdings in the Kiribati National Archives, Tarawa — not digitized; PacLII's "
    "Kiribati gazette database exists but returned HTTP 403 to direct fetches this run; "
    "FAOLEX/InforMEA indexes hold no time-related 1979 Legal Notice, though Legal Notice "
    "No. 31 of 1979 proves the numbered series was running; no Honolulu press Oct-Dec 1979 "
    "item; Pacific Islands Monthly Aug/Sep/Oct 1979 + Mar 1980 opened and full-text searched "
    "— zero time content; the Kiribati Act 1979 + Independence Order 1979 (SI 1979/719) and "
    "the Treaty of Tarawa (signed 1979-09-20) contain NO time provisions, so neither "
    "independence (1979-07-12) nor the treaty anchors the 'October' month — "
    "src_mop70_kiribati_act_1979, src_mop70_treaty_tarawa). Provenance: the row is a "
    "Shanks-derived month-precision modeling synthesis — tz git commit bcfcd982 (1993-11-22, "
    "Arthur David Olson, 'Shanks/Eggert changes') introduced 'Zone Pacific/Enderbury "
    "-12:35:40 - LMT 1901; -12:00 - KJT 1979 Oct; -11:00 - SST' from Shanks's International "
    "Atlas (6th ed.) via Eggert; no evidence was ever cited in tzdata, and no tz-list "
    "correspondent ever supplied a primary source (src_mop70_tzgit_provenance). WHY DISPUTED: "
    "a conditional DXer log implies Canton was ALREADY at -11 in January 1973 — Wellington "
    "DXer Bryan Clark heard AFRTS WXLE (1385 kHz, Canton) announce 'It's 9 o'clock' at "
    "0800 GMT on 1973-01-17; 0800 GMT = 21:00 previous-day local under GMT-11, so '9 "
    "o'clock' fits exactly (unverified single source, taped-ID caveat; src_mop70_radioheritage_wxle). "
    "Latest -12 evidence: the Air Pacific schedule effective 1971-07-06 (mop66-A). So the "
    "-12->-11 change plausibly falls between 1971-07-06 and 1973-01-17 — six years before "
    "the seed's '1979 Oct'. A single conditional observation cannot move the row; row "
    "values and instant unchanged, graded disputed. Revisit triggers: live-browser PacLII "
    "Kiribati gazette search (1979 Legal Notices); NZRDXL archives (Hocken Library, "
    "Bryan Clark's 1973 logs); Kentron/Global Associates station logs; physical Kiribati "
    "National Archives gazette run."
)

NOTE_LONDON = (
    "Mop-up-70 re-grade of the seed's 1979 row (zone layer: decree/certain, src_iana_2026e): "
    "NO Oct-1979 instrument has been located in any route — same negative hunt as Canton "
    "(Kiribati Gazette 1979 only in physical holdings, Tarawa; PacLII 403; FAOLEX/InforMEA "
    "clean; no Honolulu press Oct-Dec 1979; Pacific Islands Monthly 1979 issues searched; "
    "Kiribati Act 1979 + Independence Order 1979 and the Treaty of Tarawa contain no time "
    "provisions — src_mop70_kiribati_act_1979, src_mop70_treaty_tarawa). Provenance: the "
    "row is a Shanks-derived month-precision modeling synthesis — tz git commit bcfcd982 "
    "(1993-11-22, Arthur David Olson, 'Shanks/Eggert changes') introduced 'Zone "
    "Pacific/Kiritimati -10:29:20 - LMT 1901; -10:40 - LIT 1979 Oct; -10:00 - THT' from "
    "Shanks's International Atlas (6th ed.) via Eggert; no evidence was ever cited in "
    "tzdata; no tz-list correspondent ever supplied a primary source "
    "(src_mop70_tzgit_provenance). The -10:40 origin itself is unattested: -10:40 = 160W "
    "exactly, 11 minutes ahead of Kiritimati's own LMT (-10:29:20); Shanks is the only "
    "attestation, and Eggert's 'LINT'/'Line Is Time' gloss was invented (removed 2017) — "
    "treat -10:40 as a conventional value. For Kiritimati there is no independent "
    "pre-1994 anchor at all: -10:40->-10 could be 1979-10, independence-day 1979-07, or "
    "any month between. Row values and instant unchanged (no attestable replacement "
    "exists); graded estimated. Revisit triggers: physical Kiribati National Archives "
    "gazette run; live-browser PacLII Kiribati gazette search; Honolulu-press 1979 "
    "routes (newspapers.com); origin of -10:40 (cable-station/almanac conventions)."
)

# (city, instant, before_s, after_s, abbr_before, abbr_after, note, certainty)
NEW_ROWS = [
    ("kanton-ki", "1979-10-01T12:00:00Z", -43200, -39600, "-12", "-11",
     NOTE_KANTON, "disputed"),
    ("london-ki", "1979-10-01T10:40:00Z", -38400, -36000, "-1040", "-10",
     NOTE_LONDON, "estimated"),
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

    # 2. re-grade rows
    n_new = 0
    for key, at, b, a, abbr_before, abbr_after, note, cert in NEW_ROWS:
        e = cities[key]
        assert e["default_zone"] in ("Pacific/Kanton", "Pacific/Kiritimati"), \
            (key, e["default_zone"])
        assert not any(r["at_utc"] == at for r in e["overrides"]), (key, at)
        zrow = next(r for r in zones[e["default_zone"]]["transitions"]
                    if r["at_utc"] == at)
        assert (zrow["offset_before_s"], zrow["offset_after_s"]) == (b, a), \
            (key, zrow)
        assert (zrow["abbr_before"], zrow["abbr_after"]) == (abbr_before, abbr_after), \
            (key, zrow)
        e["overrides"].append({
            "at_utc": at,
            "offset_before_s": b,
            "offset_after_s": a,
            "abbr_before": abbr_before,
            "abbr_after": abbr_after,
            "kind": "decree",
            "source": "src_mop70_tzgit_provenance",
            "certainty": cert,
            "note": note,
        })
        e["overrides"].sort(key=lambda r: r["at_utc"])
        ok, info = merged_chain_ok(zones, e)
        assert ok, (key, info)
        print(key, "re-grade row added (%s); merged-chain OK" % cert)
        n_new += 1

    assert len(cities) == before_count, "city count dropped!"

    with open(os.path.join(DB, "data", "cities.json"), "w", encoding="utf-8") as f:
        json.dump(cities, f, indent=1, ensure_ascii=False)
        f.write("\n")
    with open(os.path.join(DB, "sources", "registry.json"), "w", encoding="utf-8") as f:
        json.dump(reg, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("cities.json + registry.json written; city keys:", len(cities))
    print("new rows:", n_new, "| new sources:", len(NEW_SOURCES))


if __name__ == "__main__":
    main()
