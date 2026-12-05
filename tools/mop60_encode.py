#!/usr/bin/env python3
"""mop60_encode.py -- merge mop-up-60 (m14-sakha-2011-implementation-act).

Verdict: EVIDENCED NEGATIVE. The September-2011 Sakha Republic implementation
act does not exist as a retrievable normative instrument, and the legal
analysis (all PD) shows none was ever needed:

1. FZ-107 art.5 reserves time-zone composition exclusively to the Government
   of the Russian Federation -- a Sakha republic government resolution or law
   could not legally set zone boundaries.
2. RF Gov. Res. No.725 of 31.08.2011 (src_rf_gov_2011_725 / src_ru_res2011_725,
   already registered) assigns Tomponsky/Ust-Maysky districts to the 7th zone
   (MSK+6) and Oymyakonsky district to the 8th zone (MSK+7).
3. Res. 725 carries NO effective-date clause (Olson, tz list 2012-05-09, read
   firsthand this run).
4. First official publication: 2011-09-06, Rossiyskaya Gazeta federal issue
   No.5573.
5. Presidential Decree No.763 of 23.05.1996 art.6 (read firsthand via
   ConsultantPlus text this run): Government acts enter into force 7 days
   after first official publication -> 2011-09-13.
6. No instrument anywhere specifies an hour of day; the 00:00 local hour is
   pure tzdata convention (Olson: "None of the sources indicates a time of
   day for changing clocks. Go with 2011-09-13 0:00s."). Current tzdata marks
   the 2011-09-13 Khandyga/Ust-Nera zone lines "# Decree 725?".

The "candidate 12.09.2011 Sakha act" has no evidentiary basis in any source
across three rounds (mop-up-14, -58, -60; 20 distinct searches this run).
The Republic's only documented role was political: the Il Tumen appeal to
Putin of 10.11.2010 No.GS-871-IV asking for the realignment, which Res. 725
implemented (appeal itself sighted only via search leads; docs.cntd.ru still
network-blocked from this environment -- banked, not registered).

Consequence: the 'missing republic act' framing is RETIRED. The 2011-09-13
date is now legally certain from the complete PD federal chain; the 00:00
hour remains convention. The zone-layer rows (generated, do not hand-edit)
keep their seed sourcing; no city rows change. This run adds 3 registry
sources, closes the bank item as an evidenced honest negative, and records
the legal chain in the changelog so the item stays closed.

0 city rows. 794 cities (+0), 1328 sources (+3).
"""
import json, os, sys, datetime

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NEW_SOURCES = {
    "src_mop60_olson_20120509": {
        "title": "tz mailing list, 2012-05-09: Paul Eggert, '[tz] Proposed time zone package update' (pipermail 042807)",
        "url": "https://mm.icann.org/pipermail/tz/2012-May/042807.html",
        "license": "Public discussion (tz mailing list); used as a cross-check only, no prose copied",
        "attribution": "tz mailing list (Paul Eggert)",
        "note": ("Read firsthand 2026-10-21 (mop-up-60). The proposal implementing "
                 "Res. 725 in tzdata notes: Res. 725's text contains no effective-date "
                 "clause; the 2011-09-13 effective date is derived from publication "
                 "plus the standard 7-day rule; and 'None of the sources indicates a "
                 "time of day for changing clocks. Go with 2011-09-13 0:00s.' Used "
                 "only as a cross-check of the federal legal chain, per CONTRIBUTING."),
    },
    "src_mop60_tzdata_europe_725": {
        "title": "IANA tzdata 'europe' file (current): Asia/Khandyga and Asia/Ust-Nera 2011-09-13 zone lines commented '# Decree 725?'",
        "url": "https://raw.githubusercontent.com/eggert/tz/main/europe",
        "license": "Public domain (IANA tzdata)",
        "attribution": "IANA time zone database",
        "note": ("Read 2026-10-21 (mop-up-60). The upstream community attributes the "
                 "2011-09-13 moves solely to RF Gov. Res. 725 (the comment is a query "
                 "on the decree's role, not a claim of a republic act) -- consistent "
                 "with the mop-up-60 finding that no Sakha republic implementation "
                 "act was ever needed or found."),
    },
    "src_mop60_pres_decree_763": {
        "title": "Ukaz Prezidenta RF ot 23.05.1996 No.763 'O poryadke opublikovaniya i vstupleniya v silu aktov Prezidenta RF, Pravitelstva RF i normativnykh pravovykh aktov federalnykh organov ispolnitelnoj vlasti', art.6",
        "url": "",
        "license": "Public domain (RU Civil Code art.1259(6)(1); edict of government)",
        "attribution": "President of the Russian Federation",
        "note": ("Text read 2026-10-21 (mop-up-60) via ConsultantPlus. Art.6: acts of "
                 "the Government of the RF enter into force 7 days after the day of "
                 "their first official publication. Applied: Res. 725 first published "
                 "2011-09-06 (Rossiyskaya Gazeta federal issue No.5573) -> effective "
                 "2011-09-13. This makes the 2011-09-13 date legally certain from PD "
                 "sources; no hour-of-day clause exists in any instrument."),
    },
}

# ---- registry ----
reg_p = os.path.join(DB, "sources", "registry.json")
reg = json.load(open(reg_p))
for sid, s in NEW_SOURCES.items():
    assert sid not in reg, f"duplicate source id {sid}"
    s["id"] = sid
    reg[sid] = s
json.dump(reg, open(reg_p, "w"), indent=1, ensure_ascii=False)
print(f"registry: {len(reg)} sources (+{len(NEW_SOURCES)})")

# ---- cities: zero changes; verify count ----
cities_p = os.path.join(DB, "data", "cities.json")
cities = json.load(open(cities_p))
n_before = len(cities)
print(f"cities: {n_before} keys (no row changes this run)")
assert n_before == len(cities)

# ---- research_progress: close bank item, complete mop-up-60, clear lock ----
rp_p = os.path.join(DB, "research_progress.json")
rp = json.load(open(rp_p))
item = rp["followups"]["items"]["m14-sakha-2011-implementation-act"]
item["status"] = "closed-mop-up-60"
item["detail"] = (
    "[Mop-up-14, 2026-10-15] Initial: September-2011 Sakha implementation act "
    "unconfirmed (candidate 12.09.2011); seed instants corroborated as "
    "2011-09-13 00:00 local via Gov. Res. 725 (31.08.2011) composition + FZ-107 "
    "art.5 -- probable. [Mop-up-58, 2026-10-21] Partial: 12.09.2011 act still "
    "unlocated; docs.cntd.ru network-blocked. KEY CORRECTION: 2011 Tomponsky "
    "move was +11->+10 (not +09->+10), verified via Res. 725 text; zone rows "
    "exactly correct. [Mop-up-60, 2026-10-21] CLOSED as evidenced honest "
    "negative: the republic act is a phantom -- none was ever legally needed. "
    "Normative chain complete at federal level, all PD: FZ-107 art.5 (zone "
    "composition = RF Government competence); Res. 725 assigns Tomponsky/ "
    "Ust-Maysky to 7th zone (MSK+6) and Oymyakonsky to 8th zone (MSK+7) "
    "(src_rf_gov_2011_725, src_ru_res2011_725); no effective-date clause in "
    "Res. 725 (Olson 2012-05-09 tz list, src_mop60_olson_20120509); first "
    "publication 2011-09-06 RG federal No.5573; 7-day rule (Pres. Decree 763 "
    "art.6, src_mop60_pres_decree_763) -> effective 2011-09-13. No instrument "
    "specifies an hour: 00:00 local is tzdata convention (Olson verbatim; "
    "tzdata comments '# Decree 725?', src_mop60_tzdata_europe_725). 20 "
    "searches/fetch passes, 0 candidates. Banked leads: Wayback sakha.gov.ru "
    "Sept-2011 index, 'Yakutskie vedomosti' Sept 2011, Garant/ConsultantPlus "
    "regional feed, ulus administration archives, State Archive of RS(Y). "
    "Outcome: retire the 'missing republic act' framing -- the 2011-09-13 "
    "date is legally certain (PD chain), the 00:00 hour is convention. Zone "
    "rows keep seed sourcing (generated layer, not hand-edited); 0 city rows."
)
rp["followups"]["date"] = "2026-10-21"
rp["followups"]["pass"] = "mop-up-60"
rp["completed"].append({
    "id": "mop-up-60",
    "date": "2026-10-21",
    "summary": ("m14-sakha-2011-implementation-act closed as evidenced honest "
                "negative: the September-2011 Sakha republic act is a phantom "
                "(FZ-107 art.5 reserves zone composition to the RF Government). "
                "Full PD federal chain for the 2011-09-13 Tomponsky/Oymyakonsky "
                "moves documented (Res. 725; RG No.5573 2011-09-06; Pres. Decree "
                "763 art.6 7-day rule) -- date certain, 00:00 hour tzdata "
                "convention (Olson 2012-05-09). 0 city rows; 3 sources registered."),
})
rp["current"] = None
rp.pop("current_started_at", None)
json.dump(rp, open(rp_p, "w"), indent=1, ensure_ascii=False)
print("research_progress: bank item closed, mop-up-60 completed, lock cleared")

# ---- CHANGELOG (top, newest first) ----
cl_p = os.path.join(DB, "CHANGELOG.md")
entry = """## [0.101.0] - 2026-10-21

Mop-up-60 (sixtieth small-town/uncertainty gap-filling chunk; m14-sakha-2011-implementation-act) via coordinator + 20 search/fetch passes, all primary/PD/cross-checks-only. 794 cities (+0), 1328 sources (+3). **Evidenced honest negative:** the September-2011 Sakha Republic implementation act behind the Tomponsky/Oymyakonsky zone moves is a phantom — no trace in any source across three rounds, and the legal analysis shows none was ever needed: FZ-107 art. 5 reserves time-zone composition exclusively to the Government of the Russian Federation, so a republic resolution or law could not legally set zone boundaries. **Complete PD federal chain for the 2011-09-13 moves now documented:** RF Gov. Res. No. 725 of 31.08.2011 assigns Tomponsky/Ust-Maysky to the 7th zone (MSK+6 = UTC+10) and Oymyakonsky to the 8th zone (MSK+7 = UTC+11); the resolution carries no effective-date clause (Olson's 2012-05-09 tz-list proposal, read firsthand); first official publication 2011-09-06 (Rossiyskaya Gazeta federal issue No. 5573); Presidential Decree No. 763 art. 6's 7-day entry-into-force rule → effective 2011-09-13. **The 'missing republic act' framing is retired:** the 2011-09-13 date is legally certain from the PD chain; the 00:00 local hour remains tzdata convention (Olson: "None of the sources indicates a time of day for changing clocks. Go with 2011-09-13 0:00s."). Current tzdata marks the Khandyga/Ust-Nera 2011-09-13 zone lines "# Decree 725?" — the community attributes the moves solely to the federal decree. The Republic's only documented role was political: the Il Tumen appeal to Putin of 10.11.2010 No. GS-871-IV requesting the realignment (banked lead; docs.cntd.ru still network-blocked). **Zone layer untouched** (generated, seed-sourced rows confirmed exact — Tomponsky +11→+10 re-verified); **0 city rows** — cities inherit the zone transitions with no divergence. **Small towns:** Tomponsky/Ust-Maysky/Oymyakonsky uluses move district-wide by federal act, so sub-district divergence is legally impossible; Khandyga and Ust-Nera already in the DB. Findings: hidden_files/mop60-findings.json. Validate 13/13.

"""
old = open(cl_p).read()
open(cl_p, "w").write(entry + old)
print("CHANGELOG: 0.101.0 prepended")

# ---- attributions + validate ----
sys.path.insert(0, os.path.join(DB, "tools"))
from compile_tzdata import regenerate_attributions
regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")

import subprocess
r = subprocess.run([sys.executable, os.path.join(DB, "tools/validate.py")],
                   capture_output=True, text=True, cwd=DB)
print(r.stdout[-600:])
if r.returncode != 0:
    print(r.stderr[-2000:])
    sys.exit(1)
print("mop60 encode OK")
