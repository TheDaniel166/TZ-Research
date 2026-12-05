#!/usr/bin/env python3
"""mop-up-290 parent reconcile: fold the parent live-browser + Gmail addendum
into the coordinator's mop290-summary.json (findings files only; no db/ data
writes). Mirrors the mop-289 parent-correction pattern."""
import json

BASE = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/hidden_files/"
SUMMARY = BASE + "mop290-summary.json"
ADDENDUM = BASE + "mop290-parent-addendum.json"

s = json.load(open(SUMMARY))
a = json.load(open(ADDENDUM))

# 1. Fold parent do-not-retry entries into the summary list.
parent_entries = a["do_not_retry_new"]
before = len(s["do_not_retry"])
s["do_not_retry"].extend(parent_entries)
assert len(s["do_not_retry"]) == before + len(parent_entries)

# 2. Fix the accounting note (831 -> 841) and the carried-forward note.
for i, n in enumerate(s["notes"]):
    if n.startswith("Mop-289 do_not_retry list (770 entries)"):
        s["notes"][i] = (
            "Mop-289 do_not_retry list (770 entries) carried forward in full by reference; "
            "61 new entries added this run in the findings files (Pass A 28, Pass B 19, Pass C 14) "
            "+ 10 parent entries (7 transport re-probes + Altaiskaya viewer + R-834 D.141 + Gmail), "
            "running total 841."
        )

# 3. Parent UPDATE lines appended to the affected open legs.
PARENT_UPDATES = {
    "L272-2": "UPDATE (mop-290 parent, live browser 2026-11-19 04:16-04:27 UTC, browser-task:dc3fd2c6-aaf7-5c18-b183-6f03bacb6a1f): cat.gpntb.ru/ probed once — connection timeout (ERR_TIMED_OUT; DNS resolved, host never answered), 1 attempt. GPNTB catalogue STILL never actually searched. Print/reading-room + GPNTB-when-it-loads.",
    "L272-3": "UPDATE (mop-290 parent, live browser 2026-11-19 04:16-04:27 UTC): poisk.ngonb.ru/flip236/periodika/sovsib/1957/119/ — DNS failure again (DNS_PROBE_STARTED), 1 attempt. 0 Sovetskaya Sibir issues read. Retry only when the host resolves. Hokkaido microfilm (L276-1) and East View on-demand (L283-9) remain the alternatives.",
    "L272-6": "UPDATE (mop-290 parent, live browser 2026-11-19 04:16-04:27 UTC): e-archive.nso.ru/ DNS failure again (DNS_PROBE_STARTED), 1 attempt; cfc.rusarchives.ru/CFC-search/ timed out again (ERR_TIMED_OUT), 1 attempt. No catalogue homepage or search form rendered. Retry only when the hosts resolve/connect.",
    "L269-8": "UPDATE (mop-290 parent, live browser 2026-11-19 04:16-04:27 UTC): archive.nso.ru/ DNS failure again (DNS_PROBE_STARTED), 1 attempt. No GASO collections page rendered. Retry only when the host resolves.",
    "L269-13": "UPDATE (mop-290 parent, live browser 2026-11-19 04:16-04:27 UTC): guides.rusarchives.ru/ — TLS failure (NET::ERR_CERT_AUTHORITY_INVALID); DNS resolves but the cert warning was NOT bypassed, 1 attempt. Retry only when a changed condition.",
    "L283-10": "UPDATE (mop-290 parent, live browser 2026-11-19 04:16-04:27 UTC): archportal.nso.ru/doc_arc — DNS failure again (DNS_PROBE_STARTED), 1 attempt. No portal rendered. Retry only when the host resolves.",
    "L281-5": "UPDATE (mop-290 parent, live browser 2026-11-19 04:16-04:27 UTC, browser-task:dc3fd2c6-aaf7-5c18-b183-6f03bacb6a1f): VERIFIED FIRSTHAND — altarchives.ru/case/530000099: Op. 11 D.141 title + bounds 14.01-29.04.1957 confirmed, explicitly NOT scanned ('Delo otskanirovano? net'), no decree-level index or contents on the portal; no deeper portal access exists. 1967 GAAK guide confirmed NOT a digitised item on the portal (Putevoditeli section lists only the 2008 + 2001 guides). D.141 consultable only in the GAAK reading room or by order. Combined with Pass C's commission-decision reframing (lead grade): the D.141 hunt is now CONDITIONAL — D.141 holds a decree only if the instrument was an SM USSR decree; the decree-number route (find the 1 Mar 1957 instrument number elsewhere) is now the only remote path; a reading-room/order request for D.141 is a parent decision. Do NOT re-probe the portal for D.141 contents.",
    "L284-9": "UPDATE (mop-290 parent, live browser 2026-11-19 04:16-04:27 UTC, browser-task:dc3fd2c6-aaf7-5c18-b183-6f03bacb6a1f): WORKED — IRBIS64+ viewer STILL refuses connections: http://irbis.akunb.altlib.ru:81/pm/pm000035/1956303.pdf failed ERR_CONNECTION_REFUSED on the No. 303 (28 Dec 1956) click, same as mop-287; 0 Dec 1956 issues read. Catalogue side healthy: elib.altlib.ru 1956 list confirms Dec issues Nos. 281 (1 Dec) through 305 (30 Dec) exist; 1956 holds Nos. 1-305, 1957 holds Nos. 1-283. Resume at No. 303 only when the :81 viewer returns. Dec Nos. 305/304 remain read (mop-286); Jan 1957 sweep remains complete except 8 blank pages.",
}

by_leg = {l["leg"]: l for l in s["open_legs_mop291"]}
for leg_id, upd in PARENT_UPDATES.items():
    assert leg_id in by_leg, leg_id
    by_leg[leg_id]["task"] = by_leg[leg_id].get("task", "") + "\n" + upd

# 4. Correct the not-worked lists: L284-9 WAS worked by the parent.
s["post_reconciliation"]["not_worked_this_run"] = [
    x for x in s["post_reconciliation"]["not_worked_this_run"]
    if not x.startswith("L284-9")
]
s["post_reconciliation"]["parent_live_browser_folded"] = [
    "L272-2 GPNTB timeout (DNS resolved, host never answered) — still never searched",
    "L272-3 NGONB DNS failure again",
    "L272-6 e-archive DNS failure + TsFK timeout again",
    "L269-8 GASO DNS failure again",
    "L269-13 guides portal TLS cert error (not bypassed)",
    "L283-10 archportal DNS failure again",
    "L281-5 R-834 Op. 11 D.141 verified firsthand, NOT scanned, no deeper portal access",
    "L284-9 Altaiskaya Dec 1956 sweep: IRBIS viewer still refused; 0 issues read; catalogue confirms Nos. 281-305",
]
s["post_reconciliation"]["do_not_retry_accounting"] = (
    "Coordinator's list: a 'CARRIED FORWARD: 770 entries' marker + 61 new entries "
    "(Pass A 28, Pass B 19, Pass C 14). Parent folded +10 entries (7 transport re-probes "
    "+ Altaiskaya viewer + R-834 D.141 + Gmail). Running total: 770 + 61 + 10 = 841."
)
s["post_reconciliation"]["parent_gmail_check"] = (
    "2026-11-19 ~04:16 UTC: no new mail. ANB acknowledgement (1a1ef333335e6c93, 18 Nov 15:07:40 UTC) "
    "still latest; Daniel's 15 Nov MSU email still unanswered; no NAI mail; no DNAM mail. "
    "No reply sent. Incidental: three GitHub moira-website CI failure notifications (7857e7e, a5e10ec, 970b240)."
)

# 5. Fix the '5 legs not worked' note -> 4 (L284-9 worked by parent) + parent correction note.
for i, n in enumerate(s["notes"]):
    if n.startswith("Open legs carried forward: 46 entries for mop-291"):
        s["notes"][i] = (
            "Open legs carried forward: 46 entries for mop-291 (46 carried, 0 closed, 0 folded, 0 new). "
            "4 legs not worked this run and carried forward unchanged: L267-1 (Krasny Altay 1924 Nos. 94-99 — "
            "parent live-browser leg, not assigned), L283-12 (perm-book.ru per-title page — closed-negative by "
            "mop-288 parent, not assigned), L283-13 (Altaiskaya pravda Jan 1957 — parent live-browser leg, not "
            "assigned), L284-6 (AKUNB Krasny Altay 1924 year-link — answered by mop-288 parent, not assigned). "
            "L284-9 WAS worked by the parent live browser this run (viewer re-probe, 0 issues read). "
            "L269-12 was record-only as briefed (deprioritised)."
        )
    if n.startswith("This summary reconciles the three text-tier passes only"):
        s["notes"][i] = (
            "Parent correction: the coordinator's 'no parent live-browser session or Gmail check' note was wrong — "
            "the parent DID run both (1 live-browser session, browser-task:dc3fd2c6-aaf7-5c18-b183-6f03bacb6a1f, "
            "04:16-04:27 UTC; Gmail check 04:16 UTC, no new mail). Parent do-not-retry entries (10) folded into "
            "this summary; running total is 841, not 831. L284-9 worked by the parent (viewer still down); "
            "L281-5 narrowed (D.141 verified not scanned). 46 open legs carried to mop-291."
        )

json.dump(s, open(SUMMARY, "w"), indent=1, ensure_ascii=False)
print("summary reconciled: do_not_retry =", len(s["do_not_retry"]),
      "| open legs =", len(s["open_legs_mop291"]),
      "| not_worked =", len(s["post_reconciliation"]["not_worked_this_run"]))
