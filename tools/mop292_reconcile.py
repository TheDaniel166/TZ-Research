#!/usr/bin/env python3
"""mop-up-292 parent reconcile: fold the parent live-browser + Gmail addendum
into the coordinator's mop292-summary.json (findings files only; no db/ data
writes). Mirrors the mop-291 parent-correction pattern."""
import json

BASE = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/hidden_files/"
SUMMARY = BASE + "mop292-summary.json"
ADDENDUM = BASE + "mop292-parent-addendum.json"

s = json.load(open(SUMMARY))
a = json.load(open(ADDENDUM))

# 1. Fold parent do-not-retry entries into the summary list.
parent_entries = a["do_not_retry_new"]
before = len(s["do_not_retry"])
s["do_not_retry"].extend(parent_entries)
assert len(s["do_not_retry"]) == before + len(parent_entries)

# 2. Fix the accounting note (940 -> 944).
for i, n in enumerate(s["notes"]):
    if n.startswith("Mop-291 do_not_retry list (893 entries)"):
        s["notes"][i] = (
            "Mop-291 do_not_retry list (893 entries) carried forward in full by reference; "
            "47 new entries added this run in the findings files (Pass A 30, Pass B 12, Pass C 5) "
            "+ 4 parent entries (MEAE Dahomey ARK/years + MEAE cert non-recurrence + Altaiskaya Dec sweep + Gmail), "
            "running total 944."
        )
    if n.startswith("Coordinator caveat: no parent live-browser session"):
        s["notes"][i] = (
            "Coordinator caveat CORRECTED by the parent addendum: the parent DID run a live-browser session "
            "(browser-task:527d0860-8e93-5168-923d-6f39aa6d308c, 2026-11-19 10:14-11:01 UTC) and a Gmail check "
            "(~10:14 UTC) this run — see mop292-parent-addendum.json. Same correction pattern as mop-290/291."
        )
    if n.startswith("Altaiskaya pravda December 1956 sweep:"):
        s["notes"][i] = (
            "Altaiskaya pravda December 1956 sweep: SUPERSEDED by the parent live-browser session this run — "
            "20 further issues read (Nos. 300-281), no 1 Mar 1957 reform item; the sweep is now 23 of 25 issues read, "
            "resume at No. 304 (29 Dec 1956), then No. 305, then November 1956 (No. 280 downward). "
            "See mop292-parent-addendum.json (L284-9)."
        )
    if n.startswith("Parent decisions pending"):
        s["notes"][i] = n + (
            " CORRECTION (mop-292 parent): MEAE is now CLOSED for the Dahomey 1955 instrument — the digitised run "
            "holds only 1951-1953 (85 numéros), no 1955 issues; the JO Soudan 1956 year page remains the first route "
            "for the French Sudan bracket."
        )

# 3. Parent UPDATE lines appended to the affected open legs.
PARENT_UPDATES = {
    "L282-1": "UPDATE (mop-292 parent, live browser 2026-11-19 10:14-11:01 UTC, browser-task:527d0860-8e93-5168-923d-6f39aa6d308c): MEAE JO DAHOMEY ROUTE REFUTED FOR 1955. Title found (44 search results); ARK ark:/12148/cb42355727g; record: 'Journal officiel du Dahomey', editor [s.n.] (Porto-Novo), 1948-1958, source BnF FOL-LC12-3, online 02/04/2023. Date page shows only '3 années disponibles - 85 numéros': 1951 (42), 1952 (35), 1953 (8). NO 1955 year page, NO 1955 issue. Cross-check search 'Journal officiel du Dahomey 1955' (89 results) leads to the same title; its 11 matching issues are all 1951-1952 (e.g. No. 2687, 5 Jan 1952; No. 2731, 15 Nov 1952); '1955' matched only the title's date-range metadata. The mop-291 premise ('Dec 1955 very likely readable via MEAE') is refuted at holdings grade — the Aug-Dec 1955 issues (est. Nos. ~2750-2770) do not exist in this digitised run. MEAE route CLOSED for the Dahomey +1 instrument; do not re-open expecting 1955. Remaining routes: BnF Gallica directly, MSU 7036, JO AOF Jul-Dec 1955 (L283-8).",
    "L282-3": "UPDATE (mop-292 parent, live browser 2026-11-19 10:14-11:01 UTC): MEAE site loaded NORMALLY this run — no certificate error, no reload needed. Mop-291's NET::ERR_CERT_AUTHORITY_INVALID was page/session-specific to the JO Soudan page, not site-wide; the JO Soudan 1956 year page may load on a retry. Geneanet Premium stays the fallback; subscription remains a parent decision.",
    "L284-9": "UPDATE (mop-292 parent, live browser 2026-11-19 10:14-11:01 UTC, browser-task:527d0860-8e93-5168-923d-6f39aa6d308c): 20 ISSUES READ. Port-443 IRBIS64+ viewer (guest login, ticket GUEST), ELIB_FULLTEXT; viewer worked throughout; no port-81 PDFs used. Nos. 300 down to 281 read page by page at headline level (4 pp. each, 80 pp.): 300 (25 Dec), 299 (23 Dec), 298 (22 Dec), 297 (21 Dec), 296 (20 Dec), 295 (19 Dec), 294 (18 Dec), 293 (16 Dec), 292 (15 Dec), 291 (14 Dec), 290 (13 Dec), 289 (12 Dec), 288 (11 Dec), 287 (9 Dec), 286 (8 Dec), 285 (7 Dec), 284 (6 Dec), 283 (5 Dec), 282 (4 Dec), 281 (1 Dec 1956). NO 1 Mar 1957 reform announcement or advance notice in any of them; NO Loktevsky or Gornyak mention at headline level. Only watched-district hit: No. 286 p. 3 photo caption 'Na svinoferme Rubtsovskogo sovkhoza...' (Rubtsovsky sovkhoz pig farm, unrelated to time zones; remaining caption text not reliably legible). Near-miss, not a hit: No. 287 p. 4 'U okhotnikov Gornogo Altaya' (Gorny Altai region, not Gornyak). No. 289 did not surface in full-text search; reached via inventory search A33/1956/289 (title record lists 1956 Nos. 1-305). Caveat: headline-level sweep; small-print tables not read line by line. Dec 1956 sweep now 23 of 25 issues read (281-303); remaining: Nos. 304-305 (29-30 Dec 1956) + November 1956 (No. 280 downward). The 1 Mar 1957 reform announcement remains unfound in this paper through 25 Dec 1956.",
}

by_leg = {l["leg"]: l for l in s["open_legs_mop293"]}
for leg_id, upd in PARENT_UPDATES.items():
    assert leg_id in by_leg, leg_id
    by_leg[leg_id]["task"] = by_leg[leg_id].get("task", "") + "\n" + upd

# 4. Post-reconciliation: parent-verified counts.
s["post_reconciliation"] = {
    "city_count_note": "0 rows proposed; db/ untouched by any pass (findings JSON + this summary + parent addendum only), so counts are unchanged from mop-291: 832 cities on disk (excluding '_note'); registry 2198 (+0, 0 notes amended); validate 13/13; 0 merged-chain breaks. (Counts re-verified by the parent encoder this run.)",
    "closed_legs_this_run": [],
    "folded_legs_this_run": [],
    "not_worked_this_run": [],
    "do_not_retry_accounting": "Coordinator's list: a 'CARRIED FORWARD: 893 entries' marker + 47 new entries (Pass A 30, Pass B 12, Pass C 5). Parent folded +4 entries (MEAE Dahomey ARK/years + MEAE cert non-recurrence + Altaiskaya Dec sweep + Gmail). Running total: 893 + 47 + 4 = 944 distinct do-not-retry items.",
    "parent_live_browser_folded": [
        "L282-1 MEAE JO Dahomey 1948-1958 (ARK cb42355727g): date page shows only 1951-1953 (85 numéros) — NO 1955 issues; the mop-291 'very likely readable' premise is REFUTED; MEAE route closed for the 1955 instrument",
        "L282-3 MEAE site loaded normally this run — no cert error; mop-291's cert error was page/session-specific",
        "L284-9 Altaiskaya Dec 1956: IRBIS64+ viewer WORKED — Nos. 300-281 read at headline level (80 pp.), no reform item; Dec sweep now 23/25 read, resume at No. 304",
    ],
    "registry_amended": [],
    "sources_registered": [],
    "sources_not_registered_url_dups": [],
    "parent_gmail_check": "2026-11-19 ~10:14 UTC: no new mail. ANB acknowledgement (1a1ef333335e6c93, 18 Nov 15:07:40 UTC) still latest; Daniel's 15 Nov MSU email still unanswered; no NAI mail; no DNAM mail. No reply sent. Incidental: three moira-website CI failure notifications (7857e7e, a5e10ec, 970b240) already recorded in mop-290/291 — not this loop.",
}

json.dump(s, open(SUMMARY, "w"), indent=1, ensure_ascii=False)
print("reconciled: do_not_retry list now", len(s["do_not_retry"]), "items (marker + 47 pass + 4 parent)")
print("open legs mop293:", len(s["open_legs_mop293"]))
