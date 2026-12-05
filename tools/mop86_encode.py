"""Mop-up-86 (eighty-sixth small-town/uncertainty gap-filling chunk;
mop32-hartford-1947-54-fall) via 3 research passes, all primary/PD/facts-only
plus lead-only sources flagged as such.

Question: the db encoded Hartford fall-backs on the LAST SUNDAY OF OCTOBER
for 1947-1954 (16 rows: 8 September no-ops cancelling the seed's September
falls + 8 October fall-backs), all sourced to src_ct_gen_stat_1-6_hist and
graded probable, on the claim that the CT Gen. Stat. section 1-6 statutory
history "confirms pre-1967 CT DST ran 1:00 AM EST last-Sun-Apr to 2:00 AM
EDT last-Sun-Oct".

Merger-verified falsification (read directly from cga.ct.gov this run):
the section 1-6 history note says ONLY that the 1967 act changed the
BEGINNING hour from 1:00 a.m. to 2:00 a.m. on the last Sunday in April and
repealed the governor's-proclamation power; P.A. 87-53 moved the beginning
to the first Sunday in April; the 2012 act moved the END from the last
Sunday in October to the first Sunday in November. It NEVER states the
pre-1967 end month. The October half of the registry note was an over-read
(combining the pre-1967 spring hour with the pre-2012 end month). The
spring 1:00 a.m. rows STAND (genuinely confirmed); the October fall rows
have no source and are DELETED, restoring the seed's September falls
(2:00 a.m. EDT = 06:00Z, last Sunday in September) for 1947-1954.

Supporting evidence for September (none of it Hartford-named primary):
FRB Dallas district notices already in the registry name Boston (First
District, which includes Hartford) on DST Apr 27-Sep 28, 1952
(src_frb_dallas_dst_1952_notice), Apr 28-Sep 27, 1947 and Apr 25-Sep 26,
1948 (1947/1948 notices, Boston named), and to Oct 30 in 1955
(src_frb_dallas_dst_1955); NY Fed circulars give NY/Buffalo September
ends 1950/1953/1954; every compilation consulted agrees September 1947-54,
October 1955 (leads only, not data). Zero October evidence for 1947-54
was found in any pass.

NOT settled: the 1947 act text itself (1949 Rev. S. 8882) and the 1955
supplement (S. 3356d) were not retrieved (HathiTrust 403 / holdings gaps),
and governor's-proclamation October extensions (possible under the
pre-1967 proclamation power) were not searched. The item is worked but
stays OPEN for those two routes; the deletion is the honest correction
of an unsourced encoding, not a claim of a primary-verified September.
No new sources: every citation used was already registered.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(rel):
    with open(os.path.join(DB, rel), encoding="utf-8") as f:
        return json.load(f)


def dump(rel, obj):
    with open(os.path.join(DB, rel), "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.write("\n")


cities = load("data/cities.json")
reg = load("sources/registry.json")
before_cities = sum(1 for c in cities.values() if isinstance(c, dict))
hart = cities["hartford-ct"]
before_rows = len(hart["overrides"])
print("cities before:", before_cities, "| hartford rows before:", before_rows)
assert before_cities == 808, before_cities
assert before_rows == 90, before_rows

DELETE = [
    # September no-ops + October fall-backs, 1947-1954
    "1947-09-28T06:00:00Z", "1947-10-26T06:00:00Z",
    "1948-09-26T06:00:00Z", "1948-10-31T06:00:00Z",
    "1949-09-25T06:00:00Z", "1949-10-30T06:00:00Z",
    "1950-09-24T06:00:00Z", "1950-10-29T06:00:00Z",
    "1951-09-30T06:00:00Z", "1951-10-28T06:00:00Z",
    "1952-09-28T06:00:00Z", "1952-10-26T06:00:00Z",
    "1953-09-27T06:00:00Z", "1953-10-25T06:00:00Z",
    "1954-09-26T06:00:00Z", "1954-10-31T06:00:00Z",
]
kept = []
deleted = []
for r in hart["overrides"]:
    if r["at_utc"] in DELETE:
        assert r["source"] == "src_ct_gen_stat_1-6_hist", r
        deleted.append(r)
    else:
        kept.append(r)
assert len(deleted) == 16, len(deleted)
assert len(kept) == 74, len(kept)
assert [r["at_utc"] for r in kept] == sorted(r["at_utc"] for r in kept)
hart["overrides"] = kept

# Correct the registry note (the falsified October claim).
old_note = reg["src_ct_gen_stat_1-6_hist"]["note"]
assert "last-Sun-Oct" in old_note, old_note
reg["src_ct_gen_stat_1-6_hist"]["note"] = (
    "Statutory history, verified by direct read of cga.ct.gov 2026-10-24: "
    "'1967 act changed beginning hour of daylight saving time from one "
    "o'clock a.m. to two o'clock a.m. on last Sunday in April and repealed "
    "provision for imposing or extending daylight saving time by governor's "
    "proclamation'. Lineage: 1949 Rev. S. 8882; 1955, S. 3356d; 1967, P.A. 334; "
    "P.A. 87-53; June 12 Sp. Sess. P.A. 12-2. The history note confirms the "
    "pre-1967 1:00 AM spring hour ONLY: it never states the pre-1967 end "
    "month, and the 2012 act's 'last Sunday in October' end belongs to the "
    "post-1987 era, not 1947-54. A previous version of this note claimed it "
    "confirmed a pre-1967 last-Sun-Oct fall-back; that claim was an over-read "
    "and was struck in mop-up-86, which deleted the 16 Hartford October "
    "fall-back rows it had (mis)sourced. The 1947 act text (1949 Rev. "
    "S. 8882) and the 1955 supplement (S. 3356d) remain unretrieved."
)

dump("data/cities.json", cities)
dump("sources/registry.json", reg)

# Re-verify from disk.
cities2 = load("data/cities.json")
reg2 = load("sources/registry.json")
after_cities = sum(1 for c in cities2.values() if isinstance(c, dict))
assert after_cities == before_cities == 808, after_cities
assert len(cities2["hartford-ct"]["overrides"]) == 74
for r in cities2["hartford-ct"]["overrides"]:
    assert r["source"] in reg2, r["source"]
    assert r["certainty"] in ("certain", "probable", "estimated", "disputed")
    assert r["kind"] in ("lmt", "standard", "dst", "double_dst", "war", "decree", "admin")

# Merged-timeline chain check for hartford-ct vs America/New_York seed.
zones = load("data/zones.json")
seed = {t["at_utc"]: t for t in zones["America/New_York"]["transitions"]}
merged = dict(seed)
for r in cities2["hartford-ct"]["overrides"]:
    merged[r["at_utc"]] = r
prev_after = None
breaks = 0
for at in sorted(merged):
    t = merged[at]
    before = t.get("offset_before_s")
    if prev_after is not None and before is not None and before != prev_after:
        print("CHAIN BREAK at", at, "expected", prev_after, "got", before)
        breaks += 1
    prev_after = t.get("offset_after_s")
print("hartford rows after:", 74, "| deleted:", 16, "| merged-chain breaks:", breaks)
assert breaks == 0
print("sources now:", len(reg2))

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata

compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry.
entry = """## [0.127.0] - 2026-10-24

Mop-up-86 (eighty-sixth small-town/uncertainty gap-filling chunk; mop32-hartford-1947-54-fall) via 3 research passes, all primary/PD/facts-only (lead sources flagged). 808 cities (+0), 1476 sources (+0), 16 rows DELETED, validate 13/13, 0 merged-chain breaks.
- mop32-hartford-1947-54-fall: FALSIFICATION + CORRECTION. The 16 Hartford rows encoding fall-backs on the last Sunday of OCTOBER for 1947-1954 (8 September no-ops + 8 October falls, all src_ct_gen_stat_1-6_hist/probable) rested on a misreading: the CT Gen. Stat. section 1-6 history note, read verbatim from cga.ct.gov by the merger this run, states ONLY that the 1967 act changed the beginning hour from 1:00 a.m. to 2:00 a.m. on the last Sunday in April and repealed the governor's-proclamation power (plus P.A. 87-53 moving the beginning to the first Sunday in April, and the 2012 act moving the end from the last Sunday in October to the first Sunday in November). It NEVER states the pre-1967 end month; the pre-2012 October end belongs to the post-1987 era. The registry note's October claim is struck and rewritten. DELETED all 16 rows: Hartford now inherits the seed's September fall-backs (last Sunday in September, 2:00 a.m. EDT = 06:00Z) for 1947-1954, exactly as the seed's America/New_York rule already had them. Supporting (not Hartford-named) evidence: FRB Dallas notices already in the registry name Boston (First District, which includes Hartford) on DST Apr 27-Sep 28, 1952 (src_frb_dallas_dst_1952_notice), Apr 28-Sep 27, 1947 and Apr 25-Sep 26, 1948 (Boston named), and to Oct 30 in 1955 (src_frb_dallas_dst_1955); NY Fed circulars give NY/Buffalo September ends 1950/1953/1954; every compilation consulted agrees September 1947-54, October 1955 (leads only, not data). ZERO October evidence for 1947-54 was found in any pass. Spring 1:00 a.m. rows STAND (genuinely confirmed by the history note); 1955+ behaviour untouched (seed already October from 1955). NOT settled: the 1947 act text itself (1949 Rev. S. 8882) and the 1955 supplement (S. 3356d) were not retrieved (HathiTrust 403 / holdings gaps: no 1947 public-acts volume in record 010083737; CONTENTdm 1949 Rev. v.4 pt.2 not surfaced), and governor's-proclamation October extensions under the pre-1967 proclamation power were not searched -- item stays OPEN for those routes (live-browser HathiTrust Suppl. 1955 read; CONTENTdm browse to 1949 Rev. v.4 pt.2 sec. 8882; CSL/HeinOnline 1967 P.A. 334 text, which quotes the pre-1967 sec. 1-6). Correction to pass B: it missed the already-registered 1947 and 1948 Dallas notices naming Boston September ends (found by the merger in the registry).
- Findings: hidden_files/mop86-A/B/C-findings.json, mop86-summary.json; encoder: tools/mop86_encode.py. Bank item mop32-hartford-1947-54-fall worked, follow-ups banked.

"""
with open(os.path.join(DB, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG prepended")
