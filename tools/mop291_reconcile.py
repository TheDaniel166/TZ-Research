#!/usr/bin/env python3
"""mop-up-291 parent reconcile: fold the parent live-browser + Gmail addendum
into the coordinator's mop291-summary.json (findings files only; no db/ data
writes). Mirrors the mop-290 parent-correction pattern."""
import json

BASE = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/hidden_files/"
SUMMARY = BASE + "mop291-summary.json"
ADDENDUM = BASE + "mop291-parent-addendum.json"

s = json.load(open(SUMMARY))
a = json.load(open(ADDENDUM))

# 1. Fold parent do-not-retry entries into the summary list.
parent_entries = a["do_not_retry_new"]
before = len(s["do_not_retry"])
s["do_not_retry"].extend(parent_entries)
assert len(s["do_not_retry"]) == before + len(parent_entries)

# 2. Fix the accounting note (882 -> 893) and the carried-forward note.
for i, n in enumerate(s["notes"]):
    if n.startswith("Mop-290 do_not_retry list (841 entries)"):
        s["notes"][i] = (
            "Mop-290 do_not_retry list (841 entries) carried forward in full by reference; "
            "41 new entries added this run in the findings files (Pass A 28, Pass B 13, Pass C 0) "
            "+ 11 parent entries (MEAE cert + Altaiskaya :81 PDF + IRBIS search + 7 transport re-probes + Gmail), "
            "running total 893."
        )

# 3. Parent UPDATE lines appended to the affected open legs.
PARENT_UPDATES = {
    "L282-3": "UPDATE (mop-291 parent, live browser 2026-11-19 07:14-07:27 UTC, browser-task:18236970-e3ba-53f4-be37-391ac330ca73): MEAE page BLOCKED in the live browser — Chrome privacy error NET::ERR_CERT_AUTHORITY_INVALID on first load and after one reload; NOT bypassed. Nothing read: 1956 year page, per-issue links, and the 1956/01/06 + 1956/01/10 issues all unresolved; the 1956 = 33 numeros figure could not be re-verified from the site. This is a live-browser cert condition, NOT route closure — the text tier verified the same page firsthand in mop-290 (and Pass B verified the JO Dahomey 1948-1958 MEAE title in the text tier this run). Retry on a changed condition; Geneanet Premium stays the fallback.",
    "L284-9": "UPDATE (mop-291 parent, live browser 2026-11-19 07:14-07:27 UTC, browser-task:18236970-e3ba-53f4-be37-391ac330ca73): VIEWER WORKED this run. Port-443 IRBIS64+ viewer loaded; guest login (reader card GUEST) signed in; records A33/1956/303, /302, /301 read at headline level (all 4 pp. each) — NO 1 Mar 1957 reform announcement or advance notice in any of them. Port-81 PDFs still ERR_CONNECTION_REFUSED. IRBIS full-text cross-check: 'chasovykh poyasov' 1956 = 1 doc, A33/2016/59 (2016 issue), no 1956 hit. Dec 1956 sweep now 6 of 25 issues read (305/304 mop-286; 303/302/301 this run). RESUME at No. 300 (A33/1956/300). Unread: Nos. 300-281 and 304-305. Jan 1957 sweep remains complete except 8 blank pages.",
    "L272-2": "UPDATE (mop-291 parent, live browser 2026-11-19 07:14-07:27 UTC): cat.gpntb.ru probed once — timeout (ERR_TIMED_OUT; DNS resolved, host never answered), 1 attempt. GPNTB catalogue STILL never actually searched. Print/reading-room + GPNTB-when-it-loads.",
    "L272-3": "UPDATE (mop-291 parent, live browser 2026-11-19 07:14-07:27 UTC): poisk.ngonb.ru/flip236/periodika/sovsib/1957/119/ — DNS failure again (DNS_PROBE_STARTED), 1 attempt. 0 Sovetskaya Sibir issues read. Retry only when the host resolves.",
    "L272-6": "UPDATE (mop-291 parent, live browser 2026-11-19 07:14-07:27 UTC): e-archive.nso.ru DNS failure again (DNS_PROBE_STARTED), 1 attempt; cfc.rusarchives.ru/CFC-search/ timed out again (ERR_TIMED_OUT), 1 attempt. No catalogue homepage or search form rendered. Retry only when the hosts resolve/connect.",
    "L269-8": "UPDATE (mop-291 parent, live browser 2026-11-19 07:14-07:27 UTC): archive.nso.ru DNS failure again (DNS_PROBE_STARTED), 1 attempt. No GASO collections page rendered. Retry only when the host resolves.",
    "L269-13": "UPDATE (mop-291 parent, live browser 2026-11-19 07:14-07:27 UTC): guides.rusarchives.ru — TLS failure (NET::ERR_CERT_AUTHORITY_INVALID); DNS resolves but the cert warning was NOT bypassed, 1 attempt. Retry only on a changed condition.",
    "L283-10": "UPDATE (mop-291 parent, live browser 2026-11-19 07:14-07:27 UTC): archportal.nso.ru/doc_arc — DNS failure again (DNS_PROBE_STARTED), 1 attempt. No portal rendered. Retry only when the host resolves.",
}

by_leg = {l["leg"]: l for l in s["open_legs_mop292"]}
for leg_id, upd in PARENT_UPDATES.items():
    assert leg_id in by_leg, leg_id
    by_leg[leg_id]["task"] = by_leg[leg_id].get("task", "") + "\n" + upd

# 4. Post-reconciliation corrections.
pr = s["post_reconciliation"]
pr["do_not_retry_accounting"] = (
    "Coordinator's list: a 'CARRIED FORWARD: 841 entries' marker + 41 new entries "
    "(Pass A 28, Pass B 13, Pass C 0). Parent folded +11 entries (MEAE cert + Altaiskaya :81 PDF "
    "+ IRBIS search + 7 transport re-probes + Gmail). Running total: 841 + 41 + 11 = 893 "
    "distinct do-not-retry items."
)
pr["parent_live_browser_folded"] = [
    "L282-3 MEAE JO Soudan 1956 page cert-blocked (ERR_CERT_AUTHORITY_INVALID, not bypassed) — nothing read",
    "L284-9 Altaiskaya Dec 1956: IRBIS64+ viewer WORKED — Nos. 303/302/301 read at headline level, no reform item; resume at No. 300",
    "L272-2 GPNTB timeout (DNS resolved, host never answered) — still never searched",
    "L272-3 NGONB DNS failure again",
    "L272-6 e-archive DNS failure + TsFK timeout again",
    "L269-8 GASO DNS failure again",
    "L269-13 guides portal TLS cert error (not bypassed)",
    "L283-10 archportal DNS failure again",
]
pr["parent_gmail_check"] = (
    "2026-11-19 ~07:14 UTC: no new mail. ANB acknowledgement (1a1ef333335e6c93, 18 Nov 15:07:40 UTC) "
    "still latest; Daniel's 15 Nov MSU email still unanswered; no NAI mail; no DNAM mail. No reply sent. "
    "Incidental: two further moira-website CI failure notifications (4b0c249, cddb7a8) — not this loop."
)
pr["city_count_note"] = (
    "0 rows proposed; db/ untouched by any pass (findings JSON + this summary only), so counts are "
    "unchanged from mop-290: 832 cities on disk (excluding '_note'); registry 2198 (+0, 0 notes amended); "
    "validate 13/13; 0 merged-chain breaks. (Counts re-verified by the parent encoder this run.)"
)

json.dump(s, open(SUMMARY, "w"), indent=1, ensure_ascii=False)
print("mop-291 reconcile: parent entries folded; do_not_retry total now 893 distinct items; summary rewritten")
