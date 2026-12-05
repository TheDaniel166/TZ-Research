"""Mop-up-87 (eighty-seventh small-town/uncertainty gap-filling chunk;
m38 Manitoba 1963 cluster) via 2 text research passes + 1 live-browser session,
all primary/PD/facts-only (blog paraphrase flagged lead-only, not ingested).

RESOLVED — Winnipeg 1963 municipal DST hours (m38-tribune-notice-hours):
The City of Winnipeg DST notice (Tribune 1963-04-25 p.2, uofm:2001916),
read via live browser 2026-10-24 (Islandora OCR/HOCR + HQ image view),
states: DST from 12:01 a.m. CST Sunday April 28, 1963 (clocks advanced 1h)
to 1:01 a.m. CDT Sunday October 27, 1963 (clocks restored). The companion
Apr 27 item (uofm:2002011, 'PUT CLOCKS AHEAD ONE HOUR TONIGHT') independently
states 12:01 a.m. Sunday. Two consequences:

1. CORRECTION of the seed spring instant for Winnipeg: the seed's
   1963-04-28T08:00:00Z spring (2 a.m. CST) is 1h59m late. This also WITHDRAWS
   the registry note on src_tribune_1963_04_27 that claimed the seed spring
   was 'VERIFIED, no correction needed' on a '~2 a.m.' reading — that reading
   was wrong; the items state 12:01 a.m. New rows: correction at
   1963-04-28T06:01:00Z (-21600 -> -18000, certain) + replacement no-op at
   the seed instant 1963-04-28T08:00:00Z (-18000 -> -18000, certain).
   Brandon is untouched: Brandon was not on the Winnipeg municipal scheme
   (its Apr 28 no-op + May 12 province start stand).

2. The municipal Oct 27 end NEVER OCCURRED: the province-wide fall-back
   on Sep 8, 1963 (already encoded, probable hour) returned Winnipeg to CST
   first. Annotation no-op at 1963-10-27T06:01:00Z (-21600 -> -21600,
   certain) records the superseded municipal end so it is not re-added as
   a fall-back later. The Sep 8 fall-back hour stays probable: the Sep 6
   item (live-browser re-read) states no hour and no numeric date ('before
   going to bed Saturday', Saturday = Sep 7); the 2 a.m. CST hour still
   rests on the 1967 act's statutory form + the 1964 Tribune '2 a.m.' item.
   The municipal 12:01 convention does NOT transfer to the province scheme.

NOT RESOLVED — chapter number (m38-sm1963-chapter, stays OPEN):
Pass A (honest negative) confirmed the pre-1987 act was C.C.S.M. c. O20
(S.M. 1987-88 c. 2 amends 'chapter O20'; S.M. 1987-88 c. 9 Sch. A lists
O20 = Official Time Act in the pre-re-enactment order; RSM 1987 swapped
the pair to O30), and that free online sessional coverage gaps exactly
over 1963 (HathiTrust 1891-1930; government site 1988-present). The
live-browser Gazette route is KILLED: the U of M site's 'Manitoba Gazette'
collection (uofm:2675748) is an 1878-79 weekly, not the official Gazette,
and site-wide searches for 'Official Time Act' / 'Smellie' return no
Gazette result. Remaining routes: HeinOnline Provincial Statutes of
Canada (Manitoba 1871-1965) via a subscribing library; Manitoba
Legislative Library (in person/email) for the 1963 volume contents page;
print/microfilm of the 1890-1992 Acts series via interlibrary loan.

Registry note updates only (no new sources): src_tribune_1963_04_25
rewritten with the recovered facts; src_tribune_1963_04_27 corrected
('~2 a.m./verified' withdrawn); src_tribune_1963_09_06 gains a
live-browser re-read confirmation clause. No city-count change.
"""

import json
import os
import subprocess
import sys

DB = os.path.expanduser(
    "~/workspace/goals/mit-licensed-timezone-history-database/db")
HID = os.path.expanduser(
    "~/workspace/goals/mit-licensed-timezone-history-database/hidden_files")


def load(rel):
    with open(os.path.join(DB, rel), encoding="utf-8") as f:
        return json.load(f)


def dump(rel, obj):
    with open(os.path.join(DB, rel), "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)
        f.write("\n")


cities = load("data/cities.json")
reg = load("sources/registry.json")
zones = load("data/zones.json")

before_cities = sum(1 for k in cities if not k.startswith("_"))
assert before_cities == 808, before_cities
wpg = cities["winnipeg-mb"]
before_rows = len(wpg["overrides"])
print("winnipeg rows before:", before_rows)


def row(at, b, a, ab, aa, kind, src, cert, note):
    return {"at_utc": at, "offset_before_s": b, "offset_after_s": a,
            "abbr_before": ab, "abbr_after": aa, "kind": kind,
            "source": src, "certainty": cert, "note": note}


NEW_ROWS = [
    row("1963-04-28T06:01:00Z", -21600, -18000, "CST", "CDT", "dst",
        "src_tribune_1963_04_25", "certain",
        "CORRECTION (mop-up-87): City of Winnipeg DST notice, Tribune "
        "1963-04-25 p.2 (uofm:2001916), read via live browser 2026-10-24 "
        "(OCR/HOCR + HQ image view): DST from 12:01 a.m. CST Sunday "
        "April 28, 1963, clocks advanced one hour. The seed's "
        "1963-04-28T08:00:00Z spring instant is 1h59m late; the companion "
        "Apr 27 item (uofm:2002011) independently states 12:01 a.m. Sunday."),
    row("1963-04-28T08:00:00Z", -18000, -18000, "CDT", "CDT", "dst",
        "src_tribune_1963_04_25", "certain",
        "Replacement no-op cancelling the seed's 1963-04-28T08:00:00Z "
        "spring row: Winnipeg was already on DST from 06:01Z (see the "
        "06:01Z correction row); no clock change at 08:00Z."),
    row("1963-10-27T06:01:00Z", -21600, -21600, "CST", "CST", "dst",
        "src_tribune_1963_04_25", "certain",
        "Annotation no-op: the municipal scheme's stated end (1:01 a.m. "
        "CDT Sunday October 27, 1963, Tribune 1963-04-25 p.2) NEVER "
        "OCCURRED — the province-wide fall-back on Sep 8, 1963 (Sunday "
        "after Labour Day, already encoded) had already returned Winnipeg "
        "to CST. No clock change on Oct 27; this row exists so the "
        "municipal end is not re-added later as a fall-back."),
]

for r in NEW_ROWS:
    assert r["at_utc"] not in [x["at_utc"] for x in wpg["overrides"]], \
        "duplicate override instant " + r["at_utc"]
wpg["overrides"].extend(NEW_ROWS)
wpg["overrides"].sort(key=lambda r: r["at_utc"])
ats = [r["at_utc"] for r in wpg["overrides"]]
assert ats == sorted(ats) and len(ats) == len(set(ats))

# Merged-chain check: overrides replace seed rows at the same instant.
merged = {t["at_utc"]: t for t in zones["America/Winnipeg"]["transitions"]}
for r in wpg["overrides"]:
    merged[r["at_utc"]] = r
prev = None
for k in sorted(merged):
    r = merged[k]
    if r["offset_before_s"] is not None and prev is not None:
        assert r["offset_before_s"] == prev, \
            "merged chain break at %s: %s != %s" % (k, r["offset_before_s"], prev)
    prev = r["offset_after_s"]
print("winnipeg merged-chain OK; rows now:", len(wpg["overrides"]))

# Registry note updates (no new sources).
old25 = reg["src_tribune_1963_04_25"]["note"]
assert "unrecoverable" in old25, old25
reg["src_tribune_1963_04_25"]["note"] = (
    "Winnipeg Evening Tribune, 1963-04-25 (Thu), p.2 (U of M Digital "
    "Collections, uofm:2001916). City of Winnipeg official DST notice, "
    "citing a January City by-law + February Council resolution. "
    "RECOVERED by live-browser read 2026-10-24 (mop-up-87; Islandora "
    "OCR/HOCR + HQ image view; supersedes the earlier 'dates/hours "
    "unrecoverable from OCR' note): DST from 12:01 a.m. Central Standard "
    "Time Sunday April 28, 1963 (clocks advanced one hour) to 1:01 a.m. "
    "Central Daylight Saving Time Sunday October 27, 1963 (clocks "
    "restored to CST). The October end was pre-empted province-wide by "
    "the Sep 8, 1963 fall-back (see the Oct 27 annotation no-op on "
    "winnipeg-mb).")
old27 = reg["src_tribune_1963_04_27"]["note"]
assert "no correction needed" in old27, old27
reg["src_tribune_1963_04_27"]["note"] = (
    "Winnipeg Evening Tribune, 1963-04-27 (Sat), p.43 (uofm:2002011). "
    "Boxed item 'PUT CLOCKS AHEAD ONE HOUR TONIGHT': DST starts in "
    "Greater Winnipeg (clocks ahead Saturday night Apr 27); notes the "
    "pending provincial time bill; last DST ran last-Sun-Apr to "
    "last-Sun-Oct; the new bill aims at uniform provincial time while "
    "communities currently set their own. MOP-UP-87 CORRECTION: the "
    "live-browser read of this item and of the Apr 25 notice gives the "
    "start as 12:01 a.m. Sunday (= 1963-04-28T06:01:00Z), NOT ~2 a.m.; "
    "the earlier registry claim that the seed's 08:00Z spring instant "
    "was 'VERIFIED, no correction needed' is WITHDRAWN — the seed "
    "spring row is corrected by mop-up-87 rows on winnipeg-mb.")
reg["src_tribune_1963_09_06"]["note"] += (
    " Live-browser re-read 2026-10-24 (mop-up-87) confirms: the item "
    "states no clock hour and no numeric date — only 'before going to "
    "bed Saturday' (Saturday = Sep 7); the 2:00 a.m. CST fall-back hour "
    "remains inferred, not stated.")

dump("data/cities.json", cities)
dump("sources/registry.json", reg)

after_cities = sum(1 for k in load("data/cities.json") if not k.startswith("_"))
assert after_cities == before_cities == 808, (before_cities, after_cities)
print("cities unchanged:", after_cities, "| sources:", len(load("sources/registry.json")))

sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")

r = subprocess.run([sys.executable, os.path.join(DB, "tools/validate.py")],
                   capture_output=True, text=True, cwd=DB)
print(r.stdout[-800:])
if r.returncode != 0:
    print(r.stderr[-800:])
    sys.exit(r.returncode)
print("validate exit", r.returncode)
print("OK: 3 rows added to winnipeg-mb; 0 new sources; 0 new cities")
