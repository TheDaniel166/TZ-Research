#!/usr/bin/env python3
"""mop-up-285 summary builder (parent/coordinator).

Builds hidden_files/mop285-summary.json from:
- mop284-summary.json (49 open legs + 548 do_not_retry running total)
- mop285-A/B/C-findings.json (3 text-tier passes)
- mop285-parent-addendum.json (parent live-browser Jan-1957 sweep + Gmail check)

Does NOT touch db/ (no cities, registry, changelog, progress writes).
"""
import json
import os
import re

GOAL = os.path.expanduser(
    "~/workspace/goals/mit-licensed-timezone-history-database")
HID = os.path.join(GOAL, "hidden_files")

m284 = json.load(open(os.path.join(HID, "mop284-summary.json")))
pa = json.load(open(os.path.join(HID, "mop285-A-findings.json")))
pb = json.load(open(os.path.join(HID, "mop285-B-findings.json")))
pc = json.load(open(os.path.join(HID, "mop285-C-findings.json")))
add = json.load(open(os.path.join(HID, "mop285-parent-addendum.json")))

# ---- do_not_retry -------------------------------------------------------
PARENT_DNR = [
    "NEW (mop-285 parent, live browser 2026-11-18 13:16-14:53 UTC, L284-9, browser-task:14840b8e-9ca0-54e5-8eeb-676d2abc9ca9): Altaiskaya pravda Jan 1957 issues Nos. 2-12 read visually via the port-443 IRBIS64+ viewer (guest login, reader card GUEST; per-issue records A33/1957/N reached via the bibliographic index I=А33/1957/N, 'Postranichnyy prosmotr polnogo teksta' viewer, two-page mode). 43 of 48 pages read; NO 1 Mar 1957 reform announcement or advance notice in any page read. Per-issue: No. 2 (3 Jan, all 4 pp.); No. 3 (4 Jan, all 4 pp. — 'Sokrashchennyy rabochiy den — na vsekh shakhtakh Donbassa' is Donbass mines, NOT a time-zone reform); No. 4 (5 Jan, pp. 2-4 read, p. 1 UNREAD blank pane, 4 attempts); No. 5 (6 Jan, pp. 2-4 read, p. 1 UNREAD blank pane); No. 6 (8 Jan, all 4 pp.); No. 7 (9 Jan, pp. 1-2 read, pp. 3-4 UNREAD blank pane after 180 s and again 120 s after record reload); No. 8 (10 Jan, pp. 1, 2, 4 read, p. 3 UNREAD blank pane); No. 9 (11 Jan, all 4 pp.); No. 10 (12 Jan, all 8 pp., expanded issue); No. 11 (13 Jan, all 4 pp. — 'Chasovye na perekrestkakh' p. 4 is traffic police, not time); No. 12 (15 Jan, all 4 pp. — issue list gives 15 Jan, not 13 Jan). 5 pages remain unread, NOT guessed: No. 4 p. 1, No. 5 p. 1, No. 7 pp. 3-4, No. 8 p. 3. Optional Nos. 14-19 NOT attempted (~95 min for the batch; load times rose to ~120 s per spread). Method notes: :81 PDF links dead (ERR_CONNECTION_REFUSED); IRBIS keyword search tokenises 'А33/1957/N' (326 documents) — reach the exact record via the bibliographic index; viewer occasionally stuck after closing/reopening (record-URL reload cleared it for No. 6, not No. 7 pp. 3-4). Remaining for L284-9: Jan Nos. 14-19, 21-25 unread, the 5 blank pages to retry, Dec 1956 not started. Do not re-read Nos. 1-13, 20, 26 or the Feb-Mar 1957 issues for the reform item.",
    "NEW (mop-285 parent): Gmail check 2026-11-18 13:15 UTC — no ANB Benin reply yet (ccodjo@gouv.bj / journalofficielbenin@gmail.com; sent 13 Nov 2026; replies take weeks; do NOT re-send). No new mail from NAI Uppsala or DNAM since 17 Nov. Daniel's own 15 Nov email to MSU (Mr Ponder) re microfilm 7036 reel contents is still unanswered in Gmail; await his reply, do not duplicate.",
]
NEW_DNR = (
    pa["do_not_retry"] + pb["do_not_retry"] + pc["do_not_retry"] + PARENT_DNR
)
assert len(pa["do_not_retry"]) == 19, len(pa["do_not_retry"])
assert len(pb["do_not_retry"]) == 15, len(pb["do_not_retry"])
assert len(pc["do_not_retry"]) == 19, len(pc["do_not_retry"])
assert len(NEW_DNR) == 55, len(NEW_DNR)  # 19 + 15 + 19 + 2
DNR = [
    "CARRIED FORWARD: 548 entries from mop284-summary.json (mop-283 list of 506 + 42 new in mop-284), carried forward in full by reference — NOT duplicated here. The new entries added this run are listed below (Pass A 19, Pass B 15, Pass C 19, parent 2). Running total 603.",
] + NEW_DNR

# ---- open legs ----------------------------------------------------------
# Collect per-leg updates from the passes' open-leg entries.
def norm_leg(raw):
    # 'L280-3 (live browser)' -> 'L280-3'; 'L272-9 / L274-7' -> ['L272-9','L274-7']
    raw = raw.strip()
    raw = re.sub(r"\s*\(live browser\)\s*$", "", raw)
    return [s.strip() for s in raw.split("/")]

UPDATES = {}  # leg id -> (pass, status text)
for pletter, pfile in [("A", pa), ("B", pb), ("C", pc)]:
    key = "open_legs_mop286" if "open_legs_mop286" in pfile else "open_legs_carried_forward"
    for entry in pfile[key]:
        status = entry.get("status") or entry.get("status_update") or ""
        status = re.sub(r"^UPDATE \(mop-285[^)]*\):\s*", "", status)
        for lid in norm_leg(entry["leg"]):
            assert lid not in UPDATES, f"duplicate update for {lid}"
            UPDATES[lid] = (pletter, status)

CLOSED = {
    "L284-4": "CLOSED-ANSWERED (mop-285 Pass A, 2026-11-18): the Bakulin-Blinov 1977 2nd edition full text on djvu.online does NOT carry the 1956-decision boundary material. Its §9 (pp. 28-29) mentions the revision — 'V 1956 g. … granitsy chasovykh poyasov … byli peresmotreny i s 1 dekabrya 1956 g. ustanovleny novye (sm. prilozhenie)' — but the appendix is only conversion Tables 1-5, and 'Altay' occurs 0 times in the whole book. The '(sm. prilozhenie)' pointer is a dead end in this edition; the 1968 1st-edition appendix question (L272-10+L275-3) can only be settled from the 1st edition itself. Lead only — no text ingested as data.",
    "L283-7": "CLOSED (superseded by L284-1, mop-285 Pass B): the AN Mali enquiry re Kayes cartons is superseded by the DNAM enquiry leg L284-1 (new contact archives@archivesmali.gouv.ml; draft written this run, NOT sent — parent decision). CRL 314531 remains only the digitised inventory; CRL Chicago does NOT hold the cartons.",
}
FOLDED = {
    "L274-6": "FOLDED into L280-6 (mop-285): L274-6 and L280-6 are the same CDSP No. 7 article-identification task (identify the pp. 35-36 article). Pass C worked it as L280-6 this run (no indexed contents; WorldCat no record); the single L280-6 entry now carries the task.",
}

PARENT_UPDATE_L284_9 = (
    "\nUPDATE (mop-285 parent live browser, 2026-11-18 13:16-14:53 UTC, browser-task:14840b8e-9ca0-54e5-8eeb-676d2abc9ca9): ADVANCED-PARTIAL — Jan 1957 issues Nos. 2-12 read visually via the port-443 IRBIS64+ viewer (43 of 48 pages); NO 1 Mar 1957 reform announcement or advance notice in any page read. 5 pages remain unread, NOT guessed (No. 4 p. 1, No. 5 p. 1, No. 7 pp. 3-4, No. 8 p. 3 — blank panes despite repeated attempts). Nos. 14-19 NOT attempted (batch took ~95 min; load times rose to ~120 s per spread). Remaining: Jan Nos. 14-19, 21-25 unread, the 5 blank pages to retry, Dec 1956 not started. Direct-link pattern documented in mop285-parent-addendum.json (reach per-issue records via the bibliographic index I=А33/1957/N; keyword search tokenises the ID). Do not re-read Nos. 1-13, 20, 26 for the reform item."
)

old_legs = m284["open_legs_mop285"]
assert len(old_legs) == 49, len(old_legs)

legs286 = []
for leg in old_legs:
    lid = leg["leg"]
    if lid in CLOSED or lid in FOLDED:
        continue
    leg = dict(leg)
    if lid == "L284-9":
        leg["task"] = leg["task"] + PARENT_UPDATE_L284_9
    elif lid in UPDATES:
        pletter, status = UPDATES[lid]
        leg["task"] = leg["task"] + (
            f"\nUPDATE (mop-285 Pass {pletter}, 2026-11-18 ~13:15 UTC): {status}"
        )
    legs286.append(leg)

# New leg L285-1 (Pass B) — take B's entry verbatim.
new_b = [e for e in pb["open_legs_mop286"] if e["leg"] == "L285-1"]
assert len(new_b) == 1
legs286.append(dict(new_b[0]))
assert len(legs286) == 47, len(legs286)  # 49 - 2 closed - 1 folded + 1 new

# Sanity: every mop-284 leg is accounted for.
accounted = {l["leg"] for l in legs286}
missing = [l["leg"] for l in old_legs
           if l["leg"] not in accounted and l["leg"] not in CLOSED and l["leg"] not in FOLDED]
assert not missing, missing

summary = {
    "mop": "mop-up-285",
    "date": "2026-11-18",
    "coordinator": "research coordinator (parent; three text-tier passes A/B/C + 1 parent live-browser session + Gmail check)",
    "convergence": {
        "agree": True,
        "rows_total": 0,
        "summary": "All three passes agree: zero city rows proposed; no pass produced readable evidence that would add, correct, or re-certify any city row. No pass disagreed with another on any finding. Headline advances: (1) Altaiskaya pravda Jan 1957 issues Nos. 2-12 read in the live browser (43/48 pages; NO reform item; 5 pages blank/unread, not guessed; Nos. 14-19, 21-25 still unread, Dec 1956 not started) — L284-9 advanced-partial. (2) L284-4 CLOSED-ANSWERED: the Bakulin-Blinov 1977 2nd edition on djvu.online does NOT carry the 1956-decision boundary material (§9 cites an appendix that is only conversion tables; 'Altay' occurs 0 times) — the 1968 1st-edition appendix question can only be settled from the 1st edition itself. (3) AOF: JO AOF Jul-Dec 1955 confirmed item-level at IU (IUCAT 6859344 — both 1955 halves plus both 1956 halves, Microfilm LL 02078), so the Dahomey +1 window and the French Sudan return window are both readable from one microfilm set; ONEP contact route found (onep@intnet.ne, search grade, nothing sent); OldNews counts re-verified but issue browsing refuted on both title pages (new sub-leg L285-1, JO Haut-Sénégal-Niger); DNAM enquiry DRAFTED (full French draft in mop285-B-findings.json, NOT sent — parent decision). (4) Siberia: CiNii record for the 2002 GANO guide read firsthand (new ILL target); GANO contact email ganso@nso.ru surfaced (search grade, nothing sent); Hokkaido CiNii record re-verified; GPNTB still the only catalogue never searched; RSL/NLR/TSU all DNS-unresolvable again; Infoteka landing page is login-gated in the text tier. (5) Cross-checks: HathiTrust title endpoints confirmed 404 in the text tier; new pin CiNii AA12462938 (Sovetskaya Sibir LoC microfilm ed. — but 1957 coverage is only No. 285, December, useless for the Feb-Mar window); Harvard OARRSH cites a GASO page as a live-browser lead. (6) Gmail: no ANB Benin reply yet (do NOT re-send); Daniel's 15 Nov MSU email still unanswered. Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still unencodable — no district-level witness."
    },
    "closed_legs_this_run": [
        {"leg": k, "reason": v} for k, v in CLOSED.items()
    ],
    "folded_legs_this_run": [
        {"leg": k, "reason": v} for k, v in FOLDED.items()
    ],
    "do_not_retry": DNR,
    "notes": [
        "No db/ data files touched by any pass; the parent encoder registers 14 new sources (0 rows, cities.json untouched). Findings JSON + this summary + parent addendum only, per hard rules.",
        "No Shanks/Doane/Gabriel/Le Corre/Wikipedia-text/ODbL data ingested as data. Wikipedia used as a research lead only. Pass verbatim quotes: short catalogue/metadata/service-page lines only.",
        "Mop-284 do_not_retry list (548 entries) carried forward in full by reference; 55 new entries added this run (Pass A 19, Pass B 15, Pass C 19, parent 2). Running total 603.",
        "Open legs carried forward: 47 entries for mop-286 (49 carried, 2 closed, 1 folded into L280-6, 1 new L285-1). Pass C combined L272-9/L274-7 and L267-1/L284-6 in its open list; the coordinator split them back into separate entries, each carrying the combined update. L274-6 folded into L280-6 (same CDSP No. 7 article-ID task).",
        "Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25].",
        "Parent decisions pending (nothing purchased, nobody contacted, nothing sent): (1) DNAM enquiry (L284-1) — full French draft in mop285-B-findings.json (l284_1_draft_email), to archives@archivesmali.gouv.ml re Kayes 1D cartons survival after the 13 May 2020 fire; needs approval to send. (2) ONEP Niamey enquiry (L282-8) — contact onep@intnet.ne found this run (search grade, deliverability unconfirmed). (3) CDSP No. 7 — $14/article or $41/whole issue on East View on-demand, issue AND publication pages require sign-in; identify the pp. 35-36 article first (L280-6, blocked on login). (4) East View on-demand Sovetskaya Sibir 1957 issue-count check (L283-9, blocked on login). (5) alib.ru 1967 GAAK guide (920 rub, crawl grade) and Bakulin-Blinov 1968 1st ed. (180 rub, crawl grade) purchases; new alib.ru listing: 2001 special-documents guide (900 rub). (6) Hokkaido SRC enquiry draft (in mop280-A-findings.json) — confirmed still unsent; back-issue newspapers are in an off-campus warehouse, request ONE WEEK BEFORE use. (7) Geneanet Premium ($8.90/1mo, $59/yr, $109/2yr) for the JO Soudan 1956/01/06 + 1956/01/10 page images (L282-3). (8) OldNews Pro 7-day free trial (or MyHeritage Omni) for the JO Soudan 1956 / JO Niger Apr-May 1970 search test (L282-4; JO Niger title page now exists, text unreliable — L284-10; new sub-leg L285-1 JO Haut-Sénégal-Niger). (9) Letopis' subscription service at letopisi.dlibrary.org (new incidental lead, Pass A). (10) AN Niger / ONEP / Diffa print legs remain in-person only. No ANB Benin reply yet — do NOT re-send.",
        "Pass A caveat recorded: alib.ru listings are search/crawl grade (85 days old this run for the GAAK guide); confirm live availability at purchase time. The 1967 GAAK guide pagination discrepancy (286 vs 352 pp.) stands unresolved. The IAOO 'avgust 1918' vs 'Avgust 1919' discrepancy for the 1959 Sibrevkom collection stands (the collection itself was not among IAOO's downloadable publications).",
        "Pass B caveat recorded: the ONEP contact details are search grade (lesahel.org footer via search rendering; host DNS-dead, not opened); deliverability of onep@intnet.ne unconfirmed. The OldNews scan counts are page grade only and its prose is false in places — route pointer only. The DNAM site is stale (last news 17 Aug 2023); DNAM's own account says thousands of unique documents 'ont disparu à jamais'.",
        "Pass C caveat recorded: the HathiTrust title-endpoint 404s are text-tier only; the live-browser catalogue leg stands. Record 008560450 is JORF, not JORN — do not cite it as a JORN holding. The CiNii AA12462938 Sovetskaya Sibir microfilm covers only Dec 1957 (No. 285) — it does not help the Feb-Mar reform window.",
        "Parent caveat recorded: the L284-9 Jan-1957 sweep is bounded — 15 of 26 January issues now read (Nos. 1-13, 20, 26), 11 unread (Nos. 14-19, 21-25), 5 pages blank/unread, Dec 1956 untouched; the negative covers only the pages read. The live-browser DNS failures for Russian subdomains may be environment-specific (elib.altlib.ru and irbis.akunb.altlib.ru resolve normally in the same environment).",
        "Parent live-browser work this run: 1 browser task (browser-task:14840b8e-9ca0-54e5-8eeb-676d2abc9ca9, 13:16-14:53 UTC, 1h 37m, 11 issues) — plus the Gmail check 13:15 UTC.",
    ],
    "open_legs_mop286": legs286,
}

with open(os.path.join(HID, "mop285-summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=1, ensure_ascii=False)
print(f"summary written: {len(legs286)} open legs for mop-286; do_not_retry {len(DNR)} in-file "
      f"(1 carried-forward marker + {len(NEW_DNR)} new); running total 603; "
      f"closed this run: {len(CLOSED)}; folded: {len(FOLDED)}")
