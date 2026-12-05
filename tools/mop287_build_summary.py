#!/usr/bin/env python3
"""mop-up-287 summary builder (parent/coordinator).

Builds hidden_files/mop287-summary.json from:
- mop286-summary.json (47 open legs + 636 do_not_retry running total)
- mop287-A/B/C-findings.json (3 text-tier passes)
- mop287-parent-addendum.json (parent live-browser Altaiskaya Dec-1956
  sweep attempt — viewer down — + Gmail check: no new mail)

Passes' open-leg entries carry the full task text with the UPDATE already
appended (keys leg/priority/task; no separate status key), so the builder
takes each pass entry's task verbatim. Reconciliations this run:
- L281-5 updated by BOTH Pass A (record-only) and Pass C (probed both
  hosts once): Pass C's entry is the fresher evidence; use it.
- L284-7: Pass A (via L274-3) confirms the Gudok->Infoteka migration at
  guide grade from the Ex Libris 360 KB note; Pass C (assigned L284-7)
  records it as record-only (migration list itself not read, login-gated).
  Leg stays OPEN; parent appends the reconciliation note.
- L282-10 not worked by any pass; carries forward unchanged.

Does NOT touch db/ (no cities, registry, changelog, progress writes).
"""
import json
import os
import re

GOAL = os.path.expanduser(
    "~/workspace/goals/mit-licensed-timezone-history-database")
HID = os.path.join(GOAL, "hidden_files")

m286 = json.load(open(os.path.join(HID, "mop286-summary.json")))
pa = json.load(open(os.path.join(HID, "mop287-A-findings.json")))
pb = json.load(open(os.path.join(HID, "mop287-B-findings.json")))
pc = json.load(open(os.path.join(HID, "mop287-C-findings.json")))
add = json.load(open(os.path.join(HID, "mop287-parent-addendum.json")))

# ---- do_not_retry -------------------------------------------------------
PARENT_DNR = [
    "NEW (mop-287 parent, live browser 2026-11-18 19:15-19:16 UTC, L284-9/L283-13, browser-task:4a6740cd-2883-507c-8141-7996cbdacc1b): Altaiskaya pravda Dec 1956 sweep COULD NOT START — IRBIS64+ viewer host irbis.akunb.altlib.ru refused to connect (ERR_CONNECTION_REFUSED) on No. 303 (28 Dec 1956) first click + one reload, and on No. 302 (27 Dec 1956) as a viewer-wide check. Main site elib.altlib.ru and the 1956 issue index loaded normally; issue links exist. 0 pages read; no conclusion possible about the 1 Mar 1957 reform item or Loktevsky/Gornyak/Rubtsovsk mentions. Nos. 303/302 are UNREAD (not blank pages), contents not guessed. Resume at No. 303 when the viewer returns. Do NOT re-probe the viewer unless the host is known to have returned to service; the :81 PDF route stays refuted (files missing server-side, mop-283).",
    "NEW (mop-287 parent): Gmail check 2026-11-18 ~19:15 UTC — NO new mail. Only hit was the already-recorded ANB Benin acknowledgement (message 1a1ef333335e6c93, 18 Nov 15:07:40 UTC). No reply from ccodjo@gouv.bj separately; no NAI mail; no DNAM mail; Daniel's 15 Nov MSU email still unanswered. No reply sent to the acknowledgement. Do NOT re-send the 13 Nov enquiry.",
]
NEW_DNR = (
    pa["do_not_retry"] + pb["do_not_retry"] + pc["do_not_retry"] + PARENT_DNR
)
assert len(pa["do_not_retry"]) == 11, len(pa["do_not_retry"])
assert len(pb["do_not_retry"]) == 5, len(pb["do_not_retry"])
assert len(pc["do_not_retry"]) == 10, len(pc["do_not_retry"])
assert len(NEW_DNR) == 28, len(NEW_DNR)  # 11 + 5 + 10 + 2
DNR = [
    "CARRIED FORWARD: 636 entries from mop286-summary.json (mop-285 list of 603 + 33 new in mop-286), carried forward in full by reference — NOT duplicated here. The new entries added this run are listed below (Pass A 11, Pass B 5, Pass C 10, parent 2). Running total 664.",
] + NEW_DNR

# ---- open legs ----------------------------------------------------------
def norm_leg(raw):
    raw = raw.strip()
    raw = re.sub(r"\s*\(live browser\)\s*$", "", raw)
    return [s.strip() for s in raw.split("/")]

# Map leg id -> pass entry (task text already carries the UPDATE).
PASS_ENTRIES = {}
for pletter, pfile in [("A", pa), ("B", pb), ("C", pc)]:
    key = "open_legs_mop288" if pletter == "C" else "open_legs_mop287"
    for entry in pfile[key]:
        for lid in norm_leg(entry["leg"]):
            if lid == "L281-5" and pletter == "A":
                # Pass C probed both hosts once this run; Pass A was
                # record-only. C's entry is the fresher evidence.
                continue
            assert lid not in PASS_ENTRIES, f"duplicate update for {lid}"
            PASS_ENTRIES[lid] = (pletter, entry)

PARENT_UPDATE_L284_9 = (
    "\nUPDATE (mop-287 parent live browser, 2026-11-18 19:15-19:16 UTC, browser-task:4a6740cd-2883-507c-8141-7996cbdacc1b): DEC 1956 SWEEP COULD NOT START — IRBIS64+ viewer host irbis.akunb.altlib.ru refused to connect (ERR_CONNECTION_REFUSED) on No. 303 (28 Dec 1956) + one reload, and on No. 302 (27 Dec 1956) as a viewer-wide check. Main site elib.altlib.ru and the 1956 issue index loaded normally. 0 pages read; Nos. 303/302 UNREAD (not blank), contents not guessed. Resume at No. 303 when the viewer returns. Do not re-probe the viewer unless the host is known to have returned to service. Full record in mop287-parent-addendum.json."
)
PARENT_UPDATE_L283_13 = (
    "\nUPDATE (mop-287 parent live browser, 2026-11-18 19:15-19:16 UTC): Dec 1956 sweep stalled at the starting point — viewer down (ERR_CONNECTION_REFUSED), 0 pages read. The announcement, if printed in Altaiskaya pravda at all, is still narrowed to a Dec 1956 (or earlier) issue or one of the 8 blank Jan pages; resume Dec 1956 from No. 303 backwards when the viewer returns."
)
PARENT_UPDATE_L284_7 = (
    "\nUPDATE (mop-287 parent reconciliation): the Gudok->Infoteka migration is now CONFIRMED at guide grade — Pass A (L274-3) found an Ex Libris 360 KB name-change note (Aug 2026) listing 'GUDWO Gudok -> Infoteka Gudok Digital Archive (DA-GUDO)'. The migration question is settled; what stays open is coverage (UChicago 1918-2022 re-surfaced vs Harvard/BSB 1920-2018) and whether the 2 Mar 1957 issue is listed/available on Infoteka (login-gated). Leg stays open for the coverage/availability check."
)

old_legs = m286["open_legs_mop287"]
assert len(old_legs) == 47, len(old_legs)

legs288 = []
not_worked = []
for leg in old_legs:
    lid = leg["leg"]
    leg = dict(leg)
    if lid in PASS_ENTRIES:
        pletter, entry = PASS_ENTRIES[lid]
        new_task = entry["task"]
        assert "mop-287" in new_task, lid
        # Pass A/B carry the full task history verbatim; Pass C wrote a
        # condensed base + UPDATE. Preserve full history: take verbatim
        # only when the entry contains the full old task; otherwise
        # append just the mop-287 UPDATE suffix to the old task.
        if leg["task"] in new_task:
            leg["task"] = new_task
        else:
            idx = new_task.find("\nUPDATE (mop-287")
            assert idx != -1, lid
            leg["task"] = leg["task"] + new_task[idx:]
        if "priority" in entry:
            leg["priority"] = entry["priority"]
        if "source" in entry:
            leg["source"] = entry["source"]
        if lid == "L284-9":
            leg["task"] = leg["task"] + PARENT_UPDATE_L284_9
        elif lid == "L283-13":
            leg["task"] = leg["task"] + PARENT_UPDATE_L283_13
        elif lid == "L284-7":
            leg["task"] = leg["task"] + PARENT_UPDATE_L284_7
    else:
        not_worked.append(lid)
    legs288.append(leg)

assert sorted(not_worked) == ["L282-10"], not_worked
assert len(legs288) == 47, len(legs288)

# Sanity: every pass entry maps to a carried leg (no orphans).
old_ids = {l["leg"] for l in old_legs}
# Combined entry L272-10+L275-3 counts as two ids; both are old legs.
for lid in PASS_ENTRIES:
    assert lid in old_ids, lid

summary = {
    "mop": "mop-up-287",
    "date": "2026-11-18",
    "coordinator": "research coordinator (parent; three text-tier passes A/B/C + 1 parent live-browser session + Gmail check)",
    "convergence": {
        "agree": True,
        "rows_total": 0,
        "summary": "All three passes agree: zero city rows proposed; no pass produced readable evidence that would add, correct, or re-certify any city row. No pass disagreed with another on any finding. Headline advances: (1) GUDOK MIGRATION SETTLED (Pass A, L274-3): an Ex Libris 360 KB name-change note (Aug 2026) confirms East View migrated to Infoteka and lists 'GUDWO Gudok -> Infoteka Gudok Digital Archive (DA-GUDO)' — this also settles the L284-7 migration question at guide grade (access still login-gated); UChicago's Gudok 1918-2022 listing re-surfaced, so the 2022-vs-2018 coverage-end discrepancy stays unresolved; Harvard DA-GUDO 1920-2018 and BSB (127,957 pp.) re-confirmed verbatim. (2) SIBREVKOM '1919' NOW 4-TO-1 (Pass A, L284-5): the Great Soviet Encyclopedia 'Revolutionary Committees' article cites the 1959 collection as 'Avgust 1919-dekabr 1925' — a fourth '1919' attestation against IAOO's single 'avgust 1918' (lead grade only; only the collection itself settles it); no WorldCat record surfaced. (3) UW LETOPIS' CLOSED-NEGATIVE (Pass A, L284-8): UW Suzzallo's Letopis' Gazetnykh Statei microfilm (A5563) covers 1936-1948; 1958-1971; 1973; 1976-1977 — 1957 is NOT in range, so UW is not a 1957-volume route; new print target: Harvard Widener Slav 590.154 (1956-); UNC guide re-confirmed verbatim. (4) GENEANET BOTH ISSUES INDEXED (Pass B, L282-3): JO Soudan 1956/01/06 AND 1956/01/10 are both indexed on Geneanet — free snippets are name-index entries only, no decree text; consultation is Premium-only ('La consultation du document est reservee aux abonnes Premium'); Premium read still a parent decision. Incidental: CRL digitised Kayes inventory (record 314531) re-surfaced, corroborating the DNAM draft's carton refs (1D/3-7 JO Soudan 1955-1958; 1D/3-4 1938-1956 / 1955-1956). (5) YALE MS 1552 NEW HOST RESOLVED (Pass B, L283-3): finding aid surfaced on ead-pdfs.library.yale.edu/3419.pdf, resolving mop-285's host question; same export (10 Jan 2025), same content; 2015-M-001 still unitemised — reading-room request remains the only route. (6) DIFFA ACCESS DETAIL (Pass B, L282-8): the Sep 2024 Diffa visit report re-verified firsthand — the delegation consulted Le Temps du Niger at the Direction regionale des Archives de Diffa (opened 12 Oct 2012); Lefebvre 2006 (re-rendered): the centre has no professional staff but its archives are 'consultables sur demande'. (7) PARENT LIVE BROWSER — DEC 1956 SWEEP STALLED: the IRBIS64+ viewer host refused all connections (ERR_CONNECTION_REFUSED, 19:15-19:16 UTC, 1 min); 0 pages read; resume at No. 303 when the viewer returns. (8) GMAIL: no new mail — no ANB/CCODJO/NAI/DNAM/MSU replies; Daniel's 15 Nov MSU email still unanswered. (9) TRANSPORT: all 7 text-tier probes failed exactly as before (NGONB, Orion, GASO, Rosarkhiv guides, altarchives.ru, archiv.ab.ru, archportal.nso.ru DNS-dead; guides.rusarchives.ru failure mode converged to DNS this run). Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still unencodable — no district-level witness. L282-10 not worked this run, carried forward unchanged."
    },
    "closed_legs_this_run": [],
    "folded_legs_this_run": [],
    "do_not_retry": DNR,
    "notes": [
        "No db/ data files touched by any pass; the parent encoder registers 0 new sources and amends 8 existing source notes (0 rows, cities.json untouched). Findings JSON + this summary + parent addendum only, per hard rules.",
        "No Shanks/Doane/Gabriel/Le Corre/Wikipedia-text/ODbL data ingested as data. Wikipedia used as a research lead only. Pass verbatim quotes: short catalogue/metadata/service-page lines only.",
        "Mop-286 do_not_retry list (636 entries) carried forward in full by reference; 28 new entries added this run (Pass A 11, Pass B 5, Pass C 10, parent 2). Running total 664.",
        "Open legs carried forward: 47 entries for mop-288 (47 carried, 0 closed, 0 folded, 0 new). L282-10 (UNC Gudok microfilm) was not assigned to any pass this run and carries forward unchanged. Pass A combined L272-10+L275-3 in one entry, as in mop-285/286; the coordinator keeps the combined entry. L281-5 was updated by both Pass A (record-only) and Pass C (probed both hosts once) — Pass C's fresher entry is used.",
        "Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25].",
        "Parent decisions pending (nothing purchased, nobody contacted, nothing sent): (1) DNAM enquiry (L284-1) — full French draft in mop287-B-findings.json (l284_1_draft_email), to archives@archivesmali.gouv.ml re Kayes 1D cartons survival after the 13 May 2020 fire; needs approval to send; carton refs now corroborated by the CRL inventory re-surfacing. (2) ONEP Niamey enquiry (L282-8) — contact onep@intnet.ne (search grade, deliverability unconfirmed); Diffa centre now confirmed consultable on demand. (3) CDSP No. 7 — $14/article or $41/whole issue on East View on-demand, issue AND publication pages require sign-in; identify the pp. 35-36 article first (L280-6, blocked on login); UW Suzzallo search-grade negative this run, print target still unverified at catalogue grade. (4) East View on-demand Sovetskaya Sibir 1957 issue-count check (L283-9, blocked on login). (5) alib.ru 1967 GAAK guide (920 rub, crawl grade) and Bakulin-Blinov 1968 1st ed. (180 rub, crawl grade) purchases; alib.ru listing: 2001 special-documents guide (900 rub). (6) Hokkaido SRC enquiry draft (in mop280-A-findings.json) — confirmed still unsent; back-issue newspapers are in an off-campus warehouse, request ONE WEEK BEFORE use. (7) Geneanet Premium ($8.90/1mo, $59/yr, $109/2yr) for the JO Soudan 1956/01/06 + 1956/01/10 page images (L282-3) — both issues now confirmed indexed. (8) OldNews Pro 7-day free trial (or MyHeritage Omni) for the JO Soudan 1956 / JO Niger Apr-May 1970 / JO Haut-Sénégal-Niger 1920s search test (L282-4; trial terms pinned: 7-day free, Pro $99/yr, 25% off first year, index search free, full images need subscription). (9) Letopis' subscription service at letopisi.dlibrary.org (L284-8): the 1936-1987 Letopis' set is fully OCRed and text-searchable; no pricing or access terms rendered in the text tier; UW is NOT a 1957-volume route; Harvard Widener Slav 590.154 is the new print target. (10) AN Niger / ONEP / Diffa print legs remain in-person only. ANB Benin REPLIED 18 Nov (acknowledgement only) — do NOT re-send; a substantive reply may follow in weeks.",
        "Pass A caveat recorded: alib.ru listings are search/crawl grade; confirm live availability at purchase time. The 1967 GAAK guide pagination discrepancy (286 vs 352 pp.) stands unresolved. The 1959 Sibrevkom collection '1919' vs 'avgust 1918' discrepancy now weighs 4-to-1 for 1919 at lead grade only — only the collection itself settles it. GPNTB remains the only catalogue never actually searched. The Ex Libris 360 KB note URL was not captured in the findings — the Gudok-migration confirmation is recorded via the amended src_cdl_eastview_infoteka note, not a new registry entry.",
        "Pass B caveat recorded: the ONEP contact details are search grade (lesahel.org footer via search rendering; host DNS-dead, not opened); deliverability of onep@intnet.ne unconfirmed. The OldNews scan counts are page grade only and its prose is false in places — route pointer only. The DNAM site is stale (last news 17 Aug 2023). Pass B ran read-only `git status` checks while verifying db/ was untouched — no writes, commits, or changes resulted; flagged here for transparency (outside its hard rule against running git commands).",
        "Pass C caveat recorded: the HathiTrust title-endpoint 404s are text-tier only; the live-browser catalogue leg stands. The CiNii AA12462938 Sovetskaya Sibir microfilm covers only Dec 1957 (No. 285) — it does not help the Feb-Mar reform window. The perm-book.ru 'Zvezda (Perm)' entry is an alphabetical-index name only, no years or holdings.",
        "Parent caveat recorded: the Dec 1956 Altaiskaya pravda sweep is stalled at its starting point by the viewer outage — 0 pages read this run, so the bounded negative from mop-286 (Jan complete except 8 blank pages; Dec Nos. 305/304 read) is unchanged. The viewer failure (ERR_CONNECTION_REFUSED) is new this run; in mop-283 the same viewer worked, and elib.altlib.ru still loads — retry only when the host is known to have returned to service.",
        "Parent live-browser work this run: 1 browser task (browser-task:4a6740cd-2883-507c-8141-7996cbdacc1b, 19:15-19:16 UTC, 1 min, 0 issues read — viewer down) — plus the Gmail check 19:15 UTC.",
    ],
    "open_legs_mop288": legs288,
}

with open(os.path.join(HID, "mop287-summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=1, ensure_ascii=False)
print(f"summary written: {len(legs288)} open legs for mop-288; do_not_retry {len(DNR)} in-file "
      f"(1 carried-forward marker + {len(NEW_DNR)} new); running total 664; "
      f"closed this run: 0; folded: 0; not worked: {not_worked}")
