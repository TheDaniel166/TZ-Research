#!/usr/bin/env python3
"""mop-up-286 summary builder (parent/coordinator).

Builds hidden_files/mop286-summary.json from:
- mop285-summary.json (47 open legs + 603 do_not_retry running total)
- mop286-A/B/C-findings.json (3 text-tier passes)
- mop286-parent-addendum.json (parent live-browser Jan-1957 sweep + Dec 1956
  start + transport probes + Gmail check: ANB Benin replied, ack only)

Passes' open-leg entries carry the full task text with the UPDATE already
appended (keys leg/priority/task; no separate status key), so the builder
takes each pass entry's task verbatim. Legs no pass worked (L270-3, L280-2)
carry forward unchanged.

Does NOT touch db/ (no cities, registry, changelog, progress writes).
"""
import json
import os
import re

GOAL = os.path.expanduser(
    "~/workspace/goals/mit-licensed-timezone-history-database")
HID = os.path.join(GOAL, "hidden_files")

m285 = json.load(open(os.path.join(HID, "mop285-summary.json")))
pa = json.load(open(os.path.join(HID, "mop286-A-findings.json")))
pb = json.load(open(os.path.join(HID, "mop286-B-findings.json")))
pc = json.load(open(os.path.join(HID, "mop286-C-findings.json")))
add = json.load(open(os.path.join(HID, "mop286-parent-addendum.json")))

# ---- do_not_retry -------------------------------------------------------
PARENT_DNR = [
    "NEW (mop-286 parent, live browser 2026-11-18 16:16-17:45 UTC, L284-9/L283-13, browser-task:13e7b2a7-622a-5258-9506-da5ea377f82f): Altaiskaya pravda Jan 1957 sweep COMPLETED except blank pages — Nos. 14-19 and 21-25 read in full (49 Jan pages this session) + Dec 1956 Nos. 305/304 read (8 pp.); NO 1 Mar 1957 reform announcement or advance notice on any page read; no Loktevsky/Gornyak/Rubtsovsk time-zone mention (one Rubtsovsk mention, No. 22 p. 2, labour/election context). 5 retried blank pages STILL blank (No. 4 p. 1, No. 5 p. 1, No. 7 pp. 3-4, No. 8 p. 3); 3 NEW blank pages (No. 16 pp. 3-4, p. 7) — 8 pages total unread across Jan Nos. 1-26, contents NOT guessed. Dec 1956 continues from No. 303 backwards. Transport probes (single attempt each, live browser): cat.gpntb.ru ERR_TIMED_OUT; poisk.ngonb.ru / archportal.nso.ru / altarchives.ru name_not_resolved; guides.rusarchives.ru certificate error (warning not bypassed). Do not re-read Jan Nos. 1-26 or Dec Nos. 304-305 for the reform item.",
    "NEW (mop-286 parent): Gmail check 2026-11-18 16:16 UTC — ANB BENIN REPLIED (message 1a1ef333335e6c93, journalofficielbenin@gmail.com, 18 Nov 2026 15:07:40 UTC): ACKNOWLEDGEMENT OF RECEIPT ONLY ('J\\'ai bien accusé réception de votre message. Merci') — no substantive answer, no scan, no cote, no referral. ccodjo@gouv.bj has not replied separately. Do NOT re-send the 13 Nov enquiry; a substantive reply may follow in weeks. No reply sent to the acknowledgement. No new NAI/DNAM mail; Daniel's 15 Nov MSU email still unanswered.",
]
NEW_DNR = (
    pa["do_not_retry"] + pb["do_not_retry"] + pc["do_not_retry"] + PARENT_DNR
)
assert len(pa["do_not_retry"]) == 11, len(pa["do_not_retry"])
assert len(pb["do_not_retry"]) == 7, len(pb["do_not_retry"])
assert len(pc["do_not_retry"]) == 13, len(pc["do_not_retry"])
assert len(NEW_DNR) == 33, len(NEW_DNR)  # 11 + 7 + 13 + 2
DNR = [
    "CARRIED FORWARD: 603 entries from mop285-summary.json (mop-284 list of 548 + 55 new in mop-285), carried forward in full by reference — NOT duplicated here. The new entries added this run are listed below (Pass A 11, Pass B 7, Pass C 13, parent 2). Running total 636.",
] + NEW_DNR

# ---- open legs ----------------------------------------------------------
def norm_leg(raw):
    raw = raw.strip()
    raw = re.sub(r"\s*\(live browser\)\s*$", "", raw)
    return [s.strip() for s in raw.split("/")]

# Map leg id -> pass entry (task text already carries the UPDATE).
PASS_ENTRIES = {}
for pletter, pfile in [("A", pa), ("B", pb), ("C", pc)]:
    for entry in pfile["open_legs_mop286"]:
        for lid in norm_leg(entry["leg"]):
            assert lid not in PASS_ENTRIES, f"duplicate update for {lid}"
            PASS_ENTRIES[lid] = (pletter, entry)

PARENT_UPDATE_L284_9 = (
    "\nUPDATE (mop-286 parent live browser, 2026-11-18 16:16-17:45 UTC, browser-task:13e7b2a7-622a-5258-9506-da5ea377f82f): JAN 1957 SWEEP COMPLETE except 8 blank pages — Nos. 14-19 and 21-25 read in full this session (49 Jan pages); NO reform item on any page read; no Loktevsky/Gornyak/Rubtsovsk time-zone mention (one Rubtsovsk labour-context mention, No. 22 p. 2). 5 retried blank pages still blank (No. 4 p. 1, No. 5 p. 1, No. 7 pp. 3-4, No. 8 p. 3); 3 NEW blank pages (No. 16 pp. 3-4, p. 7). DEC 1956 STARTED: Nos. 305 (30 Dec) and 304 (29 Dec) read, no reform item; continue from No. 303 backwards. Full per-issue record in mop286-parent-addendum.json. Do not re-read Jan Nos. 1-26 or Dec Nos. 304-305 for the reform item."
)
PARENT_UPDATE_L283_13 = (
    "\nUPDATE (mop-286 parent live browser, 2026-11-18 16:16-17:45 UTC): Jan 1957 sweep now COMPLETE except 8 blank pages (No. 4 p. 1, No. 5 p. 1, No. 7 pp. 3-4, No. 8 p. 3, No. 16 pp. 3-4, p. 7) — NO reform announcement or advance notice in any page read, so if the announcement was printed in Altaiskaya pravda at all it is in a Dec 1956 (or earlier) issue, or on one of the 8 blank pages. Dec 1956 started: Nos. 305/304 read, no reform item; continue from No. 303 backwards."
)

old_legs = m285["open_legs_mop286"]
assert len(old_legs) == 47, len(old_legs)

legs287 = []
not_worked = []
for leg in old_legs:
    lid = leg["leg"]
    leg = dict(leg)
    if lid in PASS_ENTRIES:
        pletter, entry = PASS_ENTRIES[lid]
        new_task = entry["task"]
        assert "mop-286" in new_task, lid
        assert len(new_task) >= len(leg["task"]), lid
        leg["task"] = new_task
        if "priority" in entry:
            leg["priority"] = entry["priority"]
        if "source" in entry:
            leg["source"] = entry["source"]
        if lid == "L284-9":
            leg["task"] = leg["task"] + PARENT_UPDATE_L284_9
        elif lid == "L283-13":
            leg["task"] = leg["task"] + PARENT_UPDATE_L283_13
    else:
        not_worked.append(lid)
    legs287.append(leg)

assert sorted(not_worked) == ["L270-3", "L280-2"], not_worked
assert len(legs287) == 47, len(legs287)

# Sanity: every pass entry maps to a carried leg (no orphans).
old_ids = {l["leg"] for l in old_legs}
# Combined entry L272-10+L275-3 counts as two ids; both are old legs.
for lid in PASS_ENTRIES:
    assert lid in old_ids, lid

summary = {
    "mop": "mop-up-286",
    "date": "2026-11-18",
    "coordinator": "research coordinator (parent; three text-tier passes A/B/C + 1 parent live-browser session + Gmail check)",
    "convergence": {
        "agree": True,
        "rows_total": 0,
        "summary": "All three passes agree: zero city rows proposed; no pass produced readable evidence that would add, correct, or re-certify any city row. No pass disagreed with another on any finding. Headline advances: (1) ANB BENIN REPLIED (Gmail, 18 Nov 15:07:40 UTC) — acknowledgement of receipt only, no substantive answer yet; do NOT re-send; Daniel's 15 Nov MSU email still unanswered. (2) Altaiskaya pravda JAN 1957 SWEEP COMPLETE except 8 blank pages: Nos. 14-19 and 21-25 read in full in the live browser (49 Jan pages this session, 57 total incl. Dec 1956 Nos. 305/304) — NO 1 Mar 1957 reform announcement or advance notice anywhere read; the 5 retried blank pages are still blank and 3 new blank pages appeared (No. 16 pp. 3-4, p. 7); Dec 1956 started from No. 303 backwards. (3) AOF: OldNews JO Haut-Sénégal-Niger title page read firsthand — search-form only, AI prose internally inconsistent (est. 1931 vs scans from 1919), predecessor question unsettled; trial terms pinned (7-day free, Pro $99/yr, 25% off first year, via MyHeritage blog 2024-03-01) — trial still a parent decision, covering three title pages now; ONEP 1970 Le Temps du Niger quotes re-verified; DNAM addressee re-confirmed, draft still UNSENT. (4) Siberia: Letopis' gazetnykh statei 1936-1987 set is FULLY OCRed and full-text searchable via the letopisi.dlibrary.org subscription service — a direct text-search route to the 2 Mar 1957 Gudok item (and any 1 Mar 1957 Sovetskaya Sibir reform item) without UNC microfilm; subscription is a parent decision. The 1959 Sibrevkom collection's date now weighs 3 bibliography attestations of '1919' (incl. an independent scholarly bibliography) against IAOO's single 'avgust 1918' — lead grade only, the collection itself still settles it. (5) Transport: all 7 text-tier probes + 5 live-browser probes failed exactly as before (NGONB, Orion, GASO, Rosarkhiv guides, altarchives.ru, archiv.ab.ru, archportal.nso.ru DNS-dead; GPNTB timed out live, DNS-dead text; guides.rusarchives.ru cert error). (6) Cross-checks: CiNii AA11242062 (Hokkaido) + AA12462938 + BD04626880 re-verified; alib.ru 1967 GAAK guide re-verified 920 rub / 352 pp. (pagination discrepancy stands); perm-book.ru index lists 'Zvezda (Perm)' as a name only. Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still unencodable — no district-level witness. L270-3 and L280-2 not worked this run, carried forward unchanged."
    },
    "closed_legs_this_run": [],
    "folded_legs_this_run": [],
    "do_not_retry": DNR,
    "notes": [
        "No db/ data files touched by any pass; the parent encoder registers 3 new sources (0 rows, cities.json untouched). Findings JSON + this summary + parent addendum only, per hard rules.",
        "No Shanks/Doane/Gabriel/Le Corre/Wikipedia-text/ODbL data ingested as data. Wikipedia used as a research lead only. Pass verbatim quotes: short catalogue/metadata/service-page lines only.",
        "Mop-285 do_not_retry list (603 entries) carried forward in full by reference; 33 new entries added this run (Pass A 11, Pass B 7, Pass C 13, parent 2). Running total 636.",
        "Open legs carried forward: 47 entries for mop-287 (47 carried, 0 closed, 0 folded, 0 new). L270-3 (Dolgov holdings) and L280-2 (GAAK R-10 Op. 1 candidate dela) were not assigned to any pass this run and carry forward unchanged. Pass A combined L272-10+L275-3 in one entry, as in mop-285; the coordinator keeps the combined entry.",
        "Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25].",
        "Parent decisions pending (nothing purchased, nobody contacted, nothing sent): (1) DNAM enquiry (L284-1) — full French draft in mop285-B-findings.json (l284_1_draft_email), to archives@archivesmali.gouv.ml re Kayes 1D cartons survival after the 13 May 2020 fire; needs approval to send. (2) ONEP Niamey enquiry (L282-8) — contact onep@intnet.ne (search grade, deliverability unconfirmed). (3) CDSP No. 7 — $14/article or $41/whole issue on East View on-demand, issue AND publication pages require sign-in; identify the pp. 35-36 article first (L280-6, blocked on login). (4) East View on-demand Sovetskaya Sibir 1957 issue-count check (L283-9, blocked on login). (5) alib.ru 1967 GAAK guide (920 rub, crawl grade) and Bakulin-Blinov 1968 1st ed. (180 rub, crawl grade) purchases; alib.ru listing: 2001 special-documents guide (900 rub). (6) Hokkaido SRC enquiry draft (in mop280-A-findings.json) — confirmed still unsent; back-issue newspapers are in an off-campus warehouse, request ONE WEEK BEFORE use. (7) Geneanet Premium ($8.90/1mo, $59/yr, $109/2yr) for the JO Soudan 1956/01/06 + 1956/01/10 page images (L282-3). (8) OldNews Pro 7-day free trial (or MyHeritage Omni) for the JO Soudan 1956 / JO Niger Apr-May 1970 / JO Haut-Sénégal-Niger 1920s search test (L282-4; trial terms pinned this run: 7-day free, Pro $99/yr, 25% off first year, index search free, full images need subscription). (9) Letopis' subscription service at letopisi.dlibrary.org — NEW this run (L284-8): the 1936-1987 Letopis' set is fully OCRed and text-searchable; no pricing or access terms rendered in the text tier. (10) AN Niger / ONEP / Diffa print legs remain in-person only. ANB Benin REPLIED 18 Nov (acknowledgement only) — do NOT re-send; a substantive reply may follow in weeks.",
        "Pass A caveat recorded: alib.ru listings are search/crawl grade (85 days old for the GAAK guide); confirm live availability at purchase time. The 1967 GAAK guide pagination discrepancy (286 vs 352 pp.) stands unresolved. The 1959 Sibrevkom collection '1919' vs 'avgust 1918' discrepancy now weighs 3-to-1 for 1919 at lead grade only — only the collection itself settles it. GPNTB remains the only catalogue never actually searched.",
        "Pass B caveat recorded: the ONEP contact details are search grade (lesahel.org footer via search rendering; host DNS-dead, not opened); deliverability of onep@intnet.ne unconfirmed. The OldNews scan counts are page grade only and its prose is false in places (JO Haut-Sénégal-Niger: 'established 1931' vs 'scans from 1919') — route pointer only. The DNAM site is stale (last news 17 Aug 2023). MSU LibGuide not re-opened this run (checked ~3h ago in mop-285).",
        "Pass C caveat recorded: the HathiTrust title-endpoint 404s are text-tier only; the live-browser catalogue leg stands. Record 008560450 is JORF, not JORN — do not cite it as a JORN holding. The CiNii AA12462938 Sovetskaya Sibir microfilm covers only Dec 1957 (No. 285) — it does not help the Feb-Mar reform window. The perm-book.ru 'Zvezda (Perm)' entry is an alphabetical-index name only, no years or holdings.",
        "Parent caveat recorded: the L284-9 Jan-1957 sweep is bounded — all 26 January issues are now read except 8 blank pages (No. 4 p. 1, No. 5 p. 1, No. 7 pp. 3-4, No. 8 p. 3, No. 16 pp. 3-4, p. 7), whose contents were NOT guessed; the negative covers only the pages read. The announcement, if printed in Altaiskaya pravda at all, is now narrowed to a Dec 1956 (or earlier) issue or one of the 8 blank pages. The live-browser DNS failures for Russian subdomains may be environment-specific (elib.altlib.ru and irbis.akunb.altlib.ru resolve normally in the same environment).",
        "Parent live-browser work this run: 1 browser task (browser-task:13e7b2a7-622a-5258-9506-da5ea377f82f, 16:16-17:45 UTC, 1h 29m, 13 issues + 5 blank-page retries + 5 transport probes) — plus the Gmail check 16:16 UTC.",
    ],
    "open_legs_mop287": legs287,
}

with open(os.path.join(HID, "mop286-summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=1, ensure_ascii=False)
print(f"summary written: {len(legs287)} open legs for mop-287; do_not_retry {len(DNR)} in-file "
      f"(1 carried-forward marker + {len(NEW_DNR)} new); running total 636; "
      f"closed this run: 0; folded: 0; not worked: {not_worked}")
