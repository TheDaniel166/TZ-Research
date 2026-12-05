"""Mop-up-188 encoder (2026-11-06): Libya cluster (t9b-m4-libya-1920 +
t9b-m4-libya-1951-55 + t9b-m4-libya-1981-97). 3 research passes, all
primary/PD/facts-only. Parent verified firsthand: BEA Spring 1951 rotation
sheet (times read from the PDF), UK Nautical Almanac 1960 p. 263 page image
('Tripolitania ... 02', corrected Dec 1957), Milne 1899 Tripoli 1:55:56
(ordered-table alignment + Turkey cross-check).

HEADLINES
- LIBYA WAS ALREADY +2 BY SPRING 1951 (Pass B): BEA Vickers Viking rotation
  sheet, Spring 1951 -- Malta dep 07:30 -> Tripoli arr 10:05, Tripoli dep
  17:15 -> Malta arr 17:50 (both 1h35m, only if Tripoli is +2 vs Malta +1),
  Benghazi dep 13:55 -> Cairo arr 17:45 (3h50, only if Benghazi = Cairo = +2).
  Corroborated by UK Nautical Almanac 1960, Standard Times (corrected Dec
  1957): 'Tripolitania ... 02', 'Cyrenaica‡ ... 02' (‡ = used throughout the
  year). The seed's three 1951/53/55 'winter DST' episodes are Shanks
  artifacts (IANA africa file cites Shanks & Pottenger, which cites no source;
  FO files 1951-56 searched, zero hits) and the 1958-vs-1959 +1->+2 dispute is
  MOOT (change predates both horns by 7-8 years).
  ENCODED (4 cities): disputed placeholder +1->+2 row at 1951-04-01T00:00Z
  (represents 'spring 1951'; sheet carries no validity dates -- note says so,
  do not cite 1 Apr 1951 as the change date; true instant in (1942-11-02,
  spring 1951]); no-ops cancelling the 6 winter-episode seed rows (+2->+2);
  no-ops cancelling the 1958-12-31 seed row (tripoli-ly already had one;
  1958-01-01 disputed row rewritten in place as a no-op); 1942-11-02 R.D.L.
  1221 row downgraded probable->disputed (Italian law real; BMA practice
  uncertain). Sebha-ly rows are disputed with a Fezzan-evidence caveat (no
  Fezzan-specific source; applied on the zone-level falsification).
  NOT encoded: the exact +1->+2 date/hour (needs the Tripolitania Gazette
  1943-51 or a BMA notice); Fezzan 1943-51 practice; whether the BMA applied
  Italian DST 1943-48.
- 1920 CET ADOPTION DECREE NOT FOUND (Pass A): the seed's 1919-12-31T23:07:16Z
  instant is Shanks-only (no Libya citation in the IANA africa file; no decree
  in Gazzetta Ufficiale Dec 1919 / Jan 1920; no digitised Bollettini found;
  NYPL holding unverified). No rows proposed. Milne 1899 (verified firsthand)
  DOES pin pre-1920 Tripoli civil time at 1:55:56 'Like Turkey' (I.T.B.) --
  ENCODED on tripoli-ly only (T11 marker + transition rows rewritten in place,
  probable, with the I.T.B. caveat and the unverified-1920-instant note).
  Railway CET by Jan 1917 (FS Orario Generale) is railway time only -- no rows.
- 1981-97 GPC ERA (Pass C): 229/1995 + 1019/1990 full texts read -- both
  contain a 'first working day' clause (seasonal time takes effect from the
  start of the first working day of the first week of April/October). It bites
  in NONE of the 1995-97 transitions, but the DB notes wrongly said 'time of
  day not stated'. ENCODED: note corrections on the 1995-09-30 / 1996-03-31 /
  1996-09-30 / 1997-03-31 / 1997-09-30 rows (4 cities) + the 1991-03-31 row
  (source corrected 509/1991 -> 1019/1990: 509 was not yet in force on 1 Apr
  1991; 1995-09-30 source corrected 509/1991 -> 229/1995: 509 abrogated 25 Sep
  1995). NO instant changes. The 10 conditional re-encodings under 1143/1981
  and 509/1991 are NOT applied (both texts unlocated; clause presence
  unverified). 2012 instants verified certain (tz-list translation + Herald)
  but the resolution NUMBER is still unlocated -- no rows (no precedent for
  encoding seed-row confirmations as city rows); sources documented in the
  summary/CHANGELOG, not registered as orphans. Small towns: verified
  negative, one national clock 1981-2013 -- no new city entries.

See hidden_files/mop188-A-findings.json, mop188-B-findings.json,
mop188-C-findings.json, mop188-browser-findings.json, mop188-summary.json.
"""

import json
import os
import sys

# ---- Live-browser leg outcome (filled in from the browser handoff) ----
# BROWSER_CLAUSE_229: "confirmed" | "blocked" | "refuted" | "pending"
# The 229/1995 first-working-day clause was read in full by Pass C
# (lawsociety.ly + CRL Official Gazette scan, Arabic quoted in the findings).
# The live-browser leg re-verifies it firsthand before note corrections apply.
BROWSER_CLAUSE_229 = "confirmed"  # live-browser leg 2026-11-06 10:51-10:55 UTC:
# CRL Official Gazette scan (record 399768, Gazette pp. 682-683): Art. 1 ends
# with the first-working-day clause, verified firsthand. lawsociety.ly full
# slug 404s; the registry's truncated slug still returns 200 (curl-checked).

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, "data/cities.json")
zones_p = os.path.join(DB, "data/zones.json")
reg_p = os.path.join(DB, "sources/registry.json")

cities = json.load(open(cities_p))
zones = json.load(open(zones_p))
reg = json.load(open(reg_p))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
n_over_before = sum(len(v.get("overrides", [])) for k, v in cities.items()
                    if k != "_note")

LY = ["tripoli-ly", "benghazi-ly", "misrata-ly", "sebha-ly"]
for k in LY:
    assert k in cities, k

# ================= New registry sources =================
NEW_SOURCES = {
    "src_ly_bea_viking_1951": {
        "title": "Vickers Viking Operations: British European Airways, Spring 1951 (aircraft rotation sheet)",
        "url": "https://www.vintageaircraftclub.org/wp-content/uploads/cycles_1951.pdf",
        "license": "Contemporary airline timetable, published 1951 (UK, BEA - public corporation); scan hosted by Vintage Aircraft Club. Used as a primary contemporary source for local times.",
        "attribution": "British European Airways, Spring 1951. Rotation sheet: Malta dep 07:30 -> Tripoli arr 10:05 dep 10:40 -> Benghazi arr 13:10 dep 13:55 -> Cairo arr 17:45; return Cairo dep 09:00 -> Benghazi arr 13:10 dep 13:55 -> Tripoli arr 16:30 dep 17:15 -> Malta arr 17:50. Verified firsthand from the PDF by the parent run.",
    },
    "src_ly_nautalm_1960": {
        "title": "The Nautical Almanac for the Year 1960 (HM Nautical Almanac Office, HMSO), Standard Times pp. 262-265",
        "url": "https://archive.org/details/nautical-almanac_1960",
        "license": "Public domain (UK Crown copyright expired; HMSO publication 1959; archive.org scan).",
        "attribution": "Standard Times table 'Corrected to December 1957': p. 263 'Tripolitania ... 02'; p. 262 'Cyrenaica‡ ... 02' (‡ = 'This time is used throughout the year, but may differ from the legal time'). Verified visually from the printed page image (leaf n266) by the parent run.",
    },
    "src_milne_1899": {
        "title": "John Milne, 'Civil time', Geographical Journal 13(2):173-194 (Feb 1899)",
        "url": "https://ia800507.us.archive.org/4/items/cihm_10115/cihm_10115_djvu.txt",
        "license": "Public domain (published 1899).",
        "attribution": "John Milne, Geographical Journal, 1899; via Internet Archive. Tripoli entry: '1 55 56 F, Like Turkey. I.T.B.' Verified firsthand from the djvu text by the parent run (ordered-table alignment + Turkey cross-check).",
    },
}
for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    reg[sid] = entry

# ================= Helpers =================
def find_row(city, at_utc):
    hits = [o for o in cities[city]["overrides"] if o["at_utc"] == at_utc]
    assert len(hits) == 1, (city, at_utc, len(hits))
    return hits[0]

def add_row(city, row):
    ovs = cities[city]["overrides"]
    assert all(o["at_utc"] != row["at_utc"] for o in ovs), (city, row["at_utc"])
    ovs.append(row)
    ovs.sort(key=lambda o: o["at_utc"])

# ================= Pass B: 1951 placeholder + winter-episode no-ops ====
PLACEHOLDER_AT = "1951-04-01T00:00:00Z"
WINTER_SEED_ROWS = [
    ("1951-10-14T01:00:00Z", "+1 -> +2", "1951"),
    ("1951-12-31T22:00:00Z", "+2 -> +1", "1951"),
    ("1953-10-09T01:00:00Z", "+1 -> +2", "1953"),
    ("1953-12-31T22:00:00Z", "+2 -> +1", "1953"),
    ("1955-09-29T23:00:00Z", "+1 -> +2", "1955"),
    ("1955-12-31T22:00:00Z", "+2 -> +1", "1955"),
]

PLACEHOLDER_NOTE = (
    "PLACEHOLDER INSTANT. Permanent +1 -> +2 change: BEA Spring 1951 rotation "
    "sheet (src_ly_bea_viking_1951) proves Tripoli and Benghazi at GMT+2 in "
    "spring 1951 (Malta dep 07:30 -> Tripoli arr 10:05; Tripoli dep 17:15 -> "
    "Malta arr 17:50; Benghazi dep 13:55 -> Cairo arr 17:45; Malta/Rome/Tunis "
    "+1). The sheet carries no validity dates, so the change is placed at "
    "1951-04-01T00:00Z to represent 'spring 1951' -- do NOT cite 1 Apr 1951 "
    "as the change date. True instant lies in (1942-11-02, spring 1951]; "
    "leading hypothesis is the BMA adopting Cairo time on takeover (Benghazi "
    "20 Nov 1942 / Tripoli 23 Jan 1943), unproven. Corroborated by UK "
    "Nautical Almanac 1960, Standard Times (corrected Dec 1957), p. 263: "
    "'Tripolitania ... 02' (src_ly_nautalm_1960)."
)
PLACEHOLDER_NOTE_SEBHA = PLACEHOLDER_NOTE + (
    " No Fezzan-specific evidence: the French administration's practice "
    "1943-51 is unrecorded; applied to Fezzan on the zone-level falsification "
    "of the seed's winter-DST rows (Shanks artifacts, no instrument anywhere)."
)

def winter_noop_note(at_utc, seed_desc, year):
    return (
        "No-op cancelling the seed's %s row (%s). The %s winter-DST episode is "
        "a Shanks artifact: Libya was already +2 by spring 1951 (BEA Spring "
        "1951 rotation sheet, src_ly_bea_viking_1951) and +2 year-round by Dec "
        "1957 (UK Nautical Almanac 1960, Standard Times p. 263: 'Tripolitania "
        "... 02', src_ly_nautalm_1960). IANA's africa file cites Shanks & "
        "Pottenger, which cites no source, for these rules; no Libyan "
        "instrument or contemporary report supports the episode (Foreign "
        "Office files 1951-56 searched, zero hits). The permanent +1 -> +2 "
        "change is the disputed placeholder row at 1951-04-01T00:00Z."
        % (at_utc, seed_desc, year)
    )

n_new_rows = 0
for k in LY:
    sebha = (k == "sebha-ly")
    # 1. Placeholder +1 -> +2 row.
    add_row(k, {
        "at_utc": PLACEHOLDER_AT,
        "offset_before_s": 3600, "offset_after_s": 7200,
        "abbr_before": "CET", "abbr_after": "EET",
        "kind": "decree", "source": "src_ly_bea_viking_1951",
        "certainty": "disputed",
        "note": PLACEHOLDER_NOTE_SEBHA if sebha else PLACEHOLDER_NOTE,
    })
    n_new_rows += 1
    # 2. No-ops cancelling the six winter-episode seed rows.
    for at_utc, seed_desc, year in WINTER_SEED_ROWS:
        note = winter_noop_note(at_utc, seed_desc, year)
        if sebha:
            note += (" No Fezzan-specific evidence for this episode either; "
                     "applied on the zone-level falsification (see placeholder "
                     "row note).")
        add_row(k, {
            "at_utc": at_utc,
            "offset_before_s": 7200, "offset_after_s": 7200,
            "abbr_before": "EET", "abbr_after": "EET",
            "kind": "decree", "source": "src_ly_bea_viking_1951",
            "certainty": "disputed" if sebha else "probable",
            "note": note,
        })
        n_new_rows += 1

# 3. 1958-12-31 seed-row no-ops for the three cities that lack one.
#    (tripoli-ly already has one from the earlier disputed-pair encoding.)
NOOP_1958_NOTE = (
    "No-op cancelling the seed's 1958-12-31T23:00:00Z row (+1 -> +2). The "
    "1958/1959 adoption is moot: Libya was already +2 by spring 1951 (BEA "
    "Spring 1951 rotation sheet, src_ly_bea_viking_1951) and +2 year-round by "
    "Dec 1957 (UK Nautical Almanac 1960, Standard Times p. 263, "
    "src_ly_nautalm_1960). The permanent +1 -> +2 change is the disputed "
    "placeholder row at 1951-04-01T00:00Z."
)
for k in ("benghazi-ly", "misrata-ly", "sebha-ly"):
    note = NOOP_1958_NOTE
    if k == "sebha-ly":
        note += (" No Fezzan-specific evidence; applied on the zone-level "
                 "falsification (see placeholder row note).")
    add_row(k, {
        "at_utc": "1958-12-31T23:00:00Z",
        "offset_before_s": 7200, "offset_after_s": 7200,
        "abbr_before": "EET", "abbr_after": "EET",
        "kind": "decree", "source": "src_ly_bea_viking_1951",
        "certainty": "disputed" if k == "sebha-ly" else "probable",
        "note": note,
    })
    n_new_rows += 1

# ================= Rewrites in place =================
n_rewritten = 0

# 4. tripoli-ly 1958-01-01 disputed row -> no-op (dispute moot).
r = find_row("tripoli-ly", "1958-01-01T00:00:00Z")
assert (r["offset_before_s"], r["offset_after_s"]) == (3600, 7200)
r["offset_before_s"] = 7200
r["source"] = "src_ly_bea_viking_1951"
r["note"] = (
    "REWRITTEN mop-up-188 as a no-op. The disputed 1958-vs-1959 +1->+2 "
    "adoption is MOOT: Libya was already +2 by spring 1951 (BEA Spring 1951 "
    "rotation sheet, src_ly_bea_viking_1951) and +2 year-round by Dec 1957 "
    "(UK Nautical Almanac 1960, Standard Times p. 263: 'Tripolitania ... 02', "
    "src_ly_nautalm_1960). Secondary compilations dating the move to "
    "1958-01-01 01:00 local and tzdata's year-only '1959' (resolved to "
    "1958-12-31T23:00Z) are both downstream of the same Shanks-derived error "
    "as the falsified 1951/53/55 winter-DST episodes. The permanent +1->+2 "
    "change is the disputed placeholder row at 1951-04-01T00:00Z."
)
n_rewritten += 1

# 5. 1942-11-02 R.D.L. 1221 row: probable -> disputed + note append.
RDL1221_APPEND = (
    " Mop-up-188: Italian law is real, but the return to +1 may never have "
    "taken effect under the BMA, or was reversed at an unknown date before "
    "spring 1951 (BEA Spring 1951 sheet proves +2 by then, "
    "src_ly_bea_viking_1951). Do not treat as established Libyan practice "
    "after Nov 1942."
)
for k in LY:
    r = find_row(k, "1942-11-02T01:00:00Z")
    assert (r["offset_before_s"], r["offset_after_s"]) == (7200, 3600)
    r["certainty"] = "disputed"
    if RDL1221_APPEND.strip() not in r["note"]:
        r["note"] = r["note"] + RDL1221_APPEND
    n_rewritten += 1

# 6. tripoli-ly T11 rows: Milne 1899 Turkish time 1:55:56 replaces LMT.
r = find_row("tripoli-ly", "-9999-01-01T00:00:00Z")
assert r["offset_after_s"] == 3163, r
r["offset_after_s"] = 6956
r["certainty"] = "probable"
r["source"] = "src_milne_1899"
r["note"] = (
    "Mop-up-188 (Milne 1899): Tripoli's pre-1920 civil time was Turkish / "
    "Constantinople time +1:55:56 ('Like Turkey', International Telegraph "
    "Bureau), NOT the longitude-derived LMT +0:52:43. John Milne, 'Civil "
    "time', Geographical Journal 13(2), Feb 1899 (src_milne_1899) -- verified "
    "firsthand from the djvu text: the value sits between Trinidad (4:06:25) "
    "and Tunis (0:09:21, Paris time) in the ordered table, and matches "
    "Turkey's own 1:55:56 entry. I.T.B.-sourced, and Milne's preface warns "
    "I.T.B. notes 'show many inconsistencies' -- hence probable, not certain. "
    "Whether 1:55:56 persisted through the Italian occupation (1911-19) is "
    "unverified; Libyan railway time was CET by Jan 1917 (FS Orario "
    "Generale), but railway time is not civil time."
)
n_rewritten += 1
r = find_row("tripoli-ly", "1919-12-31T23:07:16Z")
assert (r["offset_before_s"], r["offset_after_s"]) == (3163, 3600), r
r["offset_before_s"] = 6956
r["certainty"] = "probable"
r["source"] = "src_milne_1899"
r["note"] = (
    "Mop-up-188: Tripoli 1:55:56 (Turkish time, Milne 1899, src_milne_1899) -> "
    "+1:00:00 CET at the seed's Africa/Tripoli instant 1919-12-31T23:07:16Z "
    "(the seed's local wall-clock time there was 00:00:00). The instant "
    "itself is Shanks-only: no 1920 CET-adoption decree for Libya was located "
    "(Gazzetta Ufficiale Dec 1919 / Jan 1920 searched; no digitised "
    "Bollettino Ufficiale della Tripolitania e Cirenaica found) -- the "
    "1919-12-31 instant is the seed's received date, kept for chain "
    "continuity, certainty probable at best. Whether the 1:55:56 era ended at "
    "this instant or earlier (railway CET by Jan 1917) is unverified."
)
n_rewritten += 1

# 7. Pass C note corrections (first-working-day clause) -- ONLY if the
#    live-browser leg confirmed the clause firsthand.
n_note_fixes = 0
if BROWSER_CLAUSE_229 == "confirmed":
    CLAUSE = (
        " Art. 1 states the seasonal times take effect from the start of the "
        "FIRST WORKING DAY of the first week of April/October -- the earlier "
        "note ('time of day not stated') was wrong."
    )
    # 1991-03-31: governing decision is 1019/1990, not 509/1991.
    for k in LY:
        r = find_row(k, "1991-03-31T23:00:00Z")
        assert r["source"] == "src_ly_gpc509_1991_lawsociety", (k, r["source"])
        r["source"] = "src_ly_gpc1019_1990_lawsociety"
        r["note"] = (
            "Decision 1019/1990 (issued 31 Oct 1990, effective 4 Nov 1990; "
            "abrogated by 509/1991 on 2 Jul 1991): winter GMT+1 (1 Oct-31 Mar), "
            "summer GMT+2 (1 Apr-30 Sep)." + CLAUSE +
            " 1 Apr 1991 was a Monday (working day), so the encoded instant "
            "(00:00 local, 1991-03-31T23:00Z) stands. Mop-up-188: source "
            "corrected from 509/1991 (not yet in force on 1 Apr 1991) to "
            "1019/1990."
        )
        n_note_fixes += 1
    # 1995-09-30: governing decision is 229/1995, not 509/1991.
    for k in LY:
        r = find_row(k, "1995-09-30T22:00:00Z")
        assert r["source"] == "src_ly_gpc509_1991_lawsociety", (k, r["source"])
        r["source"] = "src_ly_gpc229_1995_lawsociety"
        r["note"] = (
            "Decision 229/1995 (issued 25 Sep 1995, effective from issuance, "
            "Art. 7; abrogates 509/1991): winter GMT+1, summer GMT+2, explicit."
            + CLAUSE +
            " 1 Oct 1995 was a Sunday (working day), so the encoded instant "
            "(00:00 local, 1995-09-30T22:00Z) stands. Mop-up-188: source "
            "corrected from 509/1991 (abrogated 25 Sep 1995) to 229/1995."
        )
        n_note_fixes += 1
    # 1996/1997 229-era rows: note correction only.
    for at_utc, day, weekday in [
        ("1996-03-31T23:00:00Z", "1 Apr 1996", "Monday"),
        ("1996-09-30T22:00:00Z", "1 Oct 1996", "Tuesday"),
        ("1997-03-31T23:00:00Z", "1 Apr 1997", "Tuesday"),
        ("1997-09-30T22:00:00Z", "1 Oct 1997", "Wednesday"),
    ]:
        for k in LY:
            r = find_row(k, at_utc)
            assert r["source"] == "src_ly_gpc229_1995_lawsociety", (k, at_utc)
            assert "Time of day not stated in the decisions" in r["note"], (k, at_utc)
            r["note"] = (
                "Decision 229/1995 (25 Sep 1995): winter GMT+1, summer GMT+2, "
                "explicit." + CLAUSE +
                " %s was a %s (working day), so the encoded instant (00:00 "
                "local) stands." % (day, weekday)
            )
            n_note_fixes += 1
elif BROWSER_CLAUSE_229 == "pending":
    raise SystemExit("BROWSER_CLAUSE_229 still pending -- run only after the "
                     "live-browser leg returns.")
else:
    print("NOTE: BROWSER_CLAUSE_229=%s -- Pass C note corrections NOT applied; "
          "rows keep their existing notes." % BROWSER_CLAUSE_229)

# ================= Validation =================
# Schema-conformance spot checks (full validate.py runs separately).
for k, v in cities.items():
    if not isinstance(v, dict):
        continue
    ovs = v.get("overrides", [])
    ats = [o["at_utc"] for o in ovs]
    assert len(ats) == len(set(ats)), (k, "duplicate at_utc")
    assert ats == sorted(ats), (k, "overrides not sorted")
    for o in ovs:
        srcs = o["source"] if isinstance(o["source"], list) else [o["source"]]
        for s in srcs:
            assert s in reg, (k, o["at_utc"], s)
        assert o["certainty"] in ("certain", "probable", "estimated", "disputed"), o
        assert o["kind"] in ("lmt", "standard", "dst", "double_dst", "war",
                             "decree", "admin"), o

# Merged-chain check (zone + city overrides).
def merged_chain(zone_name, city):
    merged = {}
    for t in zones[zone_name]["transitions"]:
        merged[t["at_utc"]] = dict(t)
    for o in city["overrides"]:
        merged[o["at_utc"]] = dict(o)
    rows = [merged[k] for k in sorted(merged)]
    prev = None
    for r in rows:
        if prev is not None:
            assert r["at_utc"] > prev["at_utc"], r
            assert r["offset_before_s"] == prev["offset_after_s"], (
                r["at_utc"], r["offset_before_s"], prev["offset_after_s"])
        prev = r
    return len(rows)

chain_lens = {}
for k in LY:
    chain_lens[k] = merged_chain("Africa/Tripoli", cities[k])

with open(cities_p, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=1)
with open(reg_p, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=1)

# Re-verify on disk.
cities2 = json.load(open(cities_p))
reg2 = json.load(open(reg_p))
assert len(cities2) == n_keys_before, (len(cities2), n_keys_before)
assert sum(1 for v in cities2.values() if isinstance(v, dict)) == n_cities_before
assert len(reg2) == n_reg_before + 3, len(reg2)
for src in ("src_ly_bea_viking_1951", "src_ly_nautalm_1960", "src_milne_1899"):
    assert src in reg2, src
n_over = sum(len(v.get("overrides", [])) for k, v in cities2.items()
             if k != "_note")
assert n_over == n_over_before + n_new_rows, (n_over, n_over_before, n_new_rows)
assert n_new_rows == 31, n_new_rows
assert n_rewritten == 7, n_rewritten
print("mop-up-188 encode OK: %d new rows; %d rewrites; %d note fixes; cities %d; "
      "sources %d (+3); overrides %d; chains %s"
      % (n_new_rows, n_rewritten, n_note_fixes, len(cities2), len(reg2),
         n_over, chain_lens))

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
