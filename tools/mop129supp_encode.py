#!/usr/bin/env python3
"""Mop-up-129 supplement encoder (m29-netherlands-delpher: Delpher leg).

Delpher live-browser leg (browser-task:b9db3d4e-d573-5160-b56d-
9775bca5a977; harness-measured 2026-10-30T01:17-01:57Z; read-only,
Delpher Tijdschriften only) delivered AFTER the mop-up-129 commit.
Delpher was accessible (NOT in maintenance mode). All four mop63
honest negatives were FOUND and read verbatim from Delpher scans
(Dutch official works, public domain):

- 1932/83: BESLUIT 11 Mar 1932 (Het Loo), issued 22 Mar 1932:
  vervroeging 22 May-2 Oct 1932. Confirms zone 1932-05-22 /
  1932-10-02 instants. Certain.
- 1934/81: BESLUIT 27 Feb 1934 ('s-Gravenhage), issued 6 Mar 1934:
  vervroeging 15 May-7 Oct 1934. Confirms zone 1934-05-15 /
  1934-10-07 instants. Certain on dates. FLAGGED: the report reads
  the 1908-wet citation as 'Staatsblad n°. 296' (vs 236 in 1932/1938
  and in the 1908 wet itself) -- possible scan misread or original
  misprint; re-verify against the scan image before citing the 1934
  header verbatim. Dates unaffected.
- 1938/380: BESLUIT 14 Feb 1938 (Soestdijk), issued 28 Feb 1938:
  vervroeging 15 May-2 Oct 1938. Confirms zone 1938-05-15 /
  1938-10-02 instants. Certain.
- 1937/82 bijvoegsel: Rondschrijven Minister van Binnenlandsche
  Zaken, 17 Mar 1937, no. 11136 afd. B.B. (signed J. A. de Wilde):
  5° East meridian method from 1 Jul 1937. Confirms zone base
  change 1937-06-30T22:40:28Z. Certain. NOTE: the circular sits in
  the SEPARATE Bijvoegsel 1937 volume (MMKB10:001005002, scans
  121-122), NOT attached to a main-series issue 82 scan.

Method finding: the KBs do not use the word 'zomertijd'; they are
worded 'vervroeging ... van den wettelijken tijd' -- 'vervroeging'
(and 'meridiaan' for 1937) is the operative Delpher search term.

ENCODED: 4 new registry sources (per-instrument Delpher scan URLs)
+ resolution addendum on src_mop63_nl_kb_annual_1918_1939. 0 city
rows (seed matches everywhere; national, territory-wide
instruments; small-town sweep negative). No value/certainty/instant
changes to any city row.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from compile_tzdata import regenerate_attributions  # noqa: E402

CITIES = os.path.join(DB, "data", "cities.json")
REGISTRY = os.path.join(DB, "sources", "registry.json")

PD = ("Public domain (Dutch official work / edict of government; "
      "operative facts extracted from the Staatsblad scan)")
ATTR = "Staatsblad van het Koninkrijk der Nederlanden (Koninkrijk der Nederlanden)"

NEW_SOURCES = {
    "src_mop129_nl_kb_1932_83": {
        "id": "src_mop129_nl_kb_1932_83",
        "title": "BESLUIT van den 11den Maart 1932, tot vervroeging in 1932 van den wettelijken tijd (Staatsblad 1932, n°. 83)",
        "url": "https://www.delpher.nl/nl/tijdschriften/view?coll=dts&identifier=MMKB10:001225002:00140",
        "license": PD,
        "attribution": ATTR,
        "note": (
            "Read 2026-10-30 (mop-up-129 supplement) VERBATIM from the "
            "Delpher scan (Delpher accessible; not in maintenance mode). "
            "KB dated 11 Mar 1932 (Het Loo), issued 22 Mar 1932. Operative: "
            "'te bepalen dat in 1932 de vervroeging met één uur van den "
            "wettelijken tijd, bedoeld in artikel 1 der wet van 23 Juli "
            "1908 (Staatsblad n°. 236), zal aanvangen den twee en "
            "twintigsten Mei en zal eindigen den tweeden October.' "
            "Confirms 22 May-2 Oct 1932 = zone 1932-05-22T01:40:28Z / "
            "1932-10-02T01:40:28Z (2h/3h hours statutory via Wet 1918/165 "
            "Art. 2). Certain. Resolves a mop63 honest negative."
        ),
    },
    "src_mop129_nl_kb_1934_81": {
        "id": "src_mop129_nl_kb_1934_81",
        "title": "BESLUIT van den 27sten Februari 1934, tot vervroeging in 1934 van den wettelijken tijd (Staatsblad 1934, n°. 81)",
        "url": "https://www.delpher.nl/nl/tijdschriften/view?coll=dts&identifier=MMKB10:001238001:00345",
        "license": PD,
        "attribution": ATTR,
        "note": (
            "Read 2026-10-30 (mop-up-129 supplement) VERBATIM from the "
            "Delpher scan. KB dated 27 Feb 1934 ('s-Gravenhage), issued "
            "6 Mar 1934. Operative dates: 15 May-7 Oct 1934, confirming "
            "zone 1934-05-15T01:40:28Z / 1934-10-07T01:40:28Z. Certain on "
            "dates. FLAGGED: the report reads the 1908-wet citation as "
            "'Staatsblad n°. 296' (the 1908 wet is n°. 236, as cited in "
            "the 1932 and 1938 KBs) -- possible scan misread or original "
            "misprint; re-verify against the scan image before citing "
            "the 1934 header verbatim. Dates unaffected. Resolves a "
            "mop63 honest negative."
        ),
    },
    "src_mop129_nl_kb_1938_380": {
        "id": "src_mop129_nl_kb_1938_380",
        "title": "BESLUIT van 14 Februari 1938, tot vervroeging in 1938 van den wettelijken tijd (Staatsblad 1938, n°. 380)",
        "url": "https://www.delpher.nl/nl/tijdschriften/view?coll=dts&identifier=MMKB10:001258003:00037",
        "license": PD,
        "attribution": ATTR,
        "note": (
            "Read 2026-10-30 (mop-up-129 supplement) VERBATIM from the "
            "Delpher scan. KB dated 14 Feb 1938 (Soestdijk), issued 28 "
            "Feb 1938. Operative: 15 May-2 Oct 1938, confirming zone "
            "1938-05-15T01:40:00Z / 1938-10-02T01:40:00Z (post-circular "
            "+0:20 base). Certain. Resolves a mop63 honest negative."
        ),
    },
    "src_mop129_nl_circ_1937_82bijv": {
        "id": "src_mop129_nl_circ_1937_82bijv",
        "title": "Rondschrijven van den Minister van Binnenlandsche Zaken, van 17 Maart 1937, no. 11136, afd. B. B., betreffende tijdregeling (Bijvoegsel tot het Staatsblad 1937, no. 82)",
        "url": "https://www.delpher.nl/nl/tijdschriften/view?coll=dts&identifier=MMKB10:001005002:00121",
        "license": PD,
        "attribution": ATTR,
        "note": (
            "Read 2026-10-30 (mop-up-129 supplement) VERBATIM from the "
            "Delpher scans 121-122 of the SEPARATE Bijvoegsel 1937 "
            "volume (MMKB10:001005002; second scan: "
            "...:00122). Circular dated 17 Mar 1937, signed J. A. de "
            "Wilde. Operative recommendation: apply exclusively the "
            "time-calculation method by the meridian exactly 5° East "
            "of Greenwich, starting 1 Jul 1937 -- making the "
            "difference from Greenwich time exactly 20 minutes. "
            "Confirms the zone base change 1937-06-30T22:40:28Z "
            "(+0:19:32 -> +0:20:00). Certain. NOTE: the circular is "
            "NOT attached to a main-series Staatsblad issue 82 scan; "
            "main-series 1937 'meridiaan' hits are unrelated "
            "geographic notices. Resolves a mop63 honest negative."
        ),
    },
}

ADDENDUM = (
    " [Mop-up-129 supplement, 2026-10-30] DELPHER LEG DELIVERED: "
    "all four mop63 honest negatives RESOLVED as primary-verified "
    "certain from Delpher scans (Delpher accessible, not in "
    "maintenance mode): 1932/83 (KB 11 Mar 1932, 22 May-2 Oct), "
    "1934/81 (KB 27 Feb 1934, 15 May-7 Oct; header citation reads "
    "'n°. 296' vs the 1908 wet's 236 -- flagged for scan re-check, "
    "dates unaffected), 1938/380 (KB 14 Feb 1938, 15 May-2 Oct), "
    "1937/82 bijvoegsel (circular 17 Mar 1937 no. 11136, 5° East "
    "meridian from 1 Jul 1937; in the separate Bijvoegsel volume, "
    "not attached to a main-series issue 82 scan). All seed "
    "instants confirmed; 0 city rows. Per-instrument sources: "
    "src_mop129_nl_kb_1932_83, src_mop129_nl_kb_1934_81, "
    "src_mop129_nl_kb_1938_380, src_mop129_nl_circ_1937_82bijv. "
    "Method finding: the KBs say 'vervroeging ... van den "
    "wettelijken tijd', not 'zomertijd' -- 'vervroeging' "
    "('meridiaan' for 1937) is the operative Delpher search term. "
    "Findings: hidden_files/mop129-browser-findings.json."
)


def main():
    cities = json.load(open(CITIES))
    before = len(cities) - 1  # '_note' key is not a city
    assert before == 808, before

    reg = json.load(open(REGISTRY))
    reg_before = len(reg)
    assert reg_before == 1532, reg_before
    for sid, src in NEW_SOURCES.items():
        assert sid not in reg, sid
        reg[sid] = src
    entry = reg["src_mop63_nl_kb_annual_1918_1939"]
    if "Mop-up-129 supplement" not in entry["note"]:
        entry["note"] += ADDENDUM
    json.dump(reg, open(REGISTRY, "w"), indent=2, ensure_ascii=False)

    regenerate_attributions(DB)

    after = len(json.load(open(CITIES))) - 1
    assert before == after, (before, after)
    assert len(json.load(open(REGISTRY))) == reg_before + 4
    print(f"cities before={before} after={after} "
          f"registry {reg_before} -> {reg_before + 4} "
          f"new_sources={sorted(NEW_SOURCES)}")


if __name__ == "__main__":
    main()
