#!/usr/bin/env python3
"""mop-up-283 summary builder (parent/coordinator).

Builds hidden_files/mop283-summary.json from:
- mop282-summary.json (41 open legs + 454 do_not_retry running total)
- mop283-A/B/C-findings.json (3 text-tier passes)
- mop283-parent-addendum.json (parent live-browser L272-1/L267-1/L280-6/L272-3/L280-2 + Gmail check)

Does NOT touch db/ (no cities, registry, changelog, progress writes).
"""
import json
import os

GOAL = os.path.expanduser(
    "~/workspace/goals/mit-licensed-timezone-history-database")
HID = os.path.join(GOAL, "hidden_files")

m282 = json.load(open(os.path.join(HID, "mop282-summary.json")))
pa = json.load(open(os.path.join(HID, "mop283-A-findings.json")))
pb = json.load(open(os.path.join(HID, "mop283-B-findings.json")))
pc = json.load(open(os.path.join(HID, "mop283-C-findings.json")))
add = json.load(open(os.path.join(HID, "mop283-parent-addendum.json")))

# ---- do_not_retry -------------------------------------------------------
# mop-282: 408 carried + 46 new = 454 running total.
# mop-283: Pass A 18 entries incl. 1 flagged REPEAT (CiNii phrasing, not new)
#   -> 17 genuinely new; Pass B 15; Pass C 13; parent 7. Total new 52.
PARENT_DNR = [
    "NEW (mop-283 parent, live browser 2026-11-18 07:14-07:51 UTC, L272-1): Altaiskaya pravda Feb-Mar 1957 gap issues read IN FULL via the port-443 IRBIS64+ viewer — Nos. 61 (13 Mar), 62 (14 Mar), 63 (15 Mar), 64 (16 Mar), 66 (18 Mar), 67 (20 Mar), 68 (21 Mar), 69 (22 Mar), 70 (23 Mar), 72 (26 Mar), 73 (27 Mar), 74 (29 Mar), 75 (30 Mar), 4 pages each; No. 59 p. 4 NOW READ (no reform item). NO 1 Mar 1957 reform coverage in any page read; Loktevsky district / Gornyak / Rubtsovsk NOT named in any time-zone connection. DATE CORRECTION: mastheads/index give 13-30 Mar for Nos. 61-75, not 12-29 Mar as briefed. Near misses logged (Rubtsovsk red-banner award No. 62 p. 2; 'extend institutions hours' letter No. 67 p. 2; 'gornolyzhnikov' = skiers No. 69 p. 4; Loktevsky-district seed-inspection piece No. 70 p. 3; SVODKA meat table listing Loktevsky district No. 72 p. 3; 'Rabotat po-novomu' working-methods piece + 'Zakon gor' story title No. 75). Combined with mop-282 (Nos. 44-58, 60, 65, 76), the FULL Feb-Mar 1957 run Nos. 44-76 is now read except 2 pages. L272-1 CLOSED as a negative for the Feb-Mar window. Do not re-read the issues read in full for the reform item.",
    "NEW (mop-283 parent, live browser 2026-11-18 07:14-07:51 UTC, L272-1): No. 59 p. 1 and No. 71 p. 2 STILL fail to load in the 443 viewer (blank pane, no error; No. 59 p. 1 tried 4x incl. fresh reopen, No. 71 p. 2 tried 3x) — persistent across mop-282 and mop-283. No. 71 pp. 1, 3-4 read/glimpsed, no reform item. These 2 pages are the only unread pages of the Feb-Mar 1957 run; do not burn further runs re-probing them without a changed condition (different viewer path or a scan request).",
    "NEW (mop-283 parent, live browser 2026-11-18 07:14-07:23 UTC, L267-1): Krasny Altay 1924 Nos. 94-99 (K122/1924/94-99) ALL show 'File not found or the gateway does not have full access to it' in the port-443 IRBIS64+ viewer (click does nothing, 0 pages read, retry once each) — the mop-282 hypothesis that the 443 viewer might render them is REFUTED; files are missing on AKUNB's own systems. Control check proves the viewer works (Altaiskaya pravda 1979 No. 211 rendered pp. 1-2). Do NOT re-probe :81 or the 443 viewer for these six issues; next step is another holding library/archive.",
    "NEW (mop-283 parent, live browser 2026-11-18 07:14-07:15 UTC, L280-6): East View On Demand issue page https://on-demand.eastview.com/browse/issue/729375/udb/350 now REDIRECTS to https://on-demand.eastview.com/login (Username/Password) — sign-in required before issue contents can be browsed; no saved login for eastview.com, nothing bought. NOTE: mop-280 parent read this same issue page openly on 2026-11-17 (46 numbered issues, $14/article, $41/issue) — access has changed or was session-dependent. The pp. 35-36 article was NOT identified. Do NOT retry the same URL expecting open contents; next step needs an East View account (parent decision) or the UW Suzzallo print copy (947.08 CU).",
    "NEW (mop-283 parent, live browser 2026-11-18 07:14-07:21 UTC, L272-3): poisk.ngonb.ru DNS failure AGAIN in the live browser (name_not_resolved, 1 attempt, no retry). Failure-mode history: DNS (mop-278/281) -> connection-reset (mop-279/280) -> DNS (mop-282 text tier, mop-283 live). 0 Sovetskaya Sibir issues read. Retry only when the host resolves. Hokkaido microfilm leg (L276-1) remains the concrete alternative.",
    "NEW (mop-283 parent, live browser 2026-11-18 07:14-07:21 UTC, L280-2): R-10 Op. 1 PDF (106 pp.) loaded; 1924 section read pp. 77-84 at enlarged size (1924 = pp. 78-83, dela 990-1060; 1925 starts p. 84, delo 1061). NO delo title in 990-1060 contains 'poyasnoe vremya' / 'chasovye poyasa' / 'vremya' or any time-zone wording — title search is a NEGATIVE. Only delo with 'obyazatelnye postanovleniya' in its title is 1034 (metric system, Sep 1924-Dec 1925) — not time. Generic dela spanning Apr-May 1924 that could contain the resolution, in relevance order: 1011 (Presidium protocols + postanovleniya/prikazy, 24 Jan-12 Dec 1924), 1021 (Algubispolkom protocols, 20 Mar-31 Dec 1924), 999 (prikazy/postanovleniya, 7 Jan-22 Nov 1924), 1004 (Presidium protocols, 10 Jan-27 Dec 1924). Delo 1030 (peasant loan) and 1048 (starts 9 Dec 1924) excluded. NEXT STEP: read the CONTENTS of 1011/1021/999 (archive scan request / reading room) — the inventory cannot settle it. Do not re-read the inventory titles for the resolution.",
    "NEW (mop-283 parent): Gmail check 2026-11-18 07:13 UTC — no ANB Benin reply yet (ccodjo@gouv.bj / journalofficielbenin@gmail.com; sent 13 Nov 2026; replies take weeks; do NOT re-send). Only message in the query window is the known NAI reply of 16 Nov 2026 (route CLOSED in mop-280).",
]
NEW_DNR = (
    [e for e in pa["do_not_retry"] if not e.startswith("REPEAT")]
    + pb["do_not_retry"] + pc["do_not_retry"] + PARENT_DNR
)
assert len(pa["do_not_retry"]) == 18, len(pa["do_not_retry"])
assert len(pb["do_not_retry"]) == 15, len(pb["do_not_retry"])
assert len(pc["do_not_retry"]) == 13, len(pc["do_not_retry"])
assert len(NEW_DNR) == 52, len(NEW_DNR)  # 17 + 15 + 13 + 7
DNR = [
    "CARRIED FORWARD: 454 entries from mop282-summary.json (mop-281 list of 408 + 46 new in mop-282), carried forward in full by reference — NOT duplicated here. The new entries added this run are listed below (Pass A 17 genuinely new + 1 flagged repeat, Pass B 15, Pass C 13, parent 7). Running total 506."
] + NEW_DNR

# ---- open legs ----------------------------------------------------------
# Pass A supplies fully-updated task text for its 12 entries (13 legs:
# L272-10 and L275-3 merged into one entry).
A_LEGS = {l["leg"]: l for l in pa["open_legs_mop284"]}
assert len(A_LEGS) == 12, len(A_LEGS)

# Pass C / Pass B / parent updates appended to the mop-282 task text.
UPDATES = {
    "L272-3": "\nUPDATE (mop-283 Pass C, 2026-11-18 ~07:15 UTC): record only — host still DNS-unresolvable in the text tier; 0 issues read. NEW LIVE-BROWSER ROUTE: East View on-demand Sovetskaya Sibir publication page (on-demand.eastview.com/browse/publication/657/udb/12) — read the 'Issue count by year' table for 1957 and check Feb-Mar 1957 availability (new leg L283-9; single-issue purchase is a parent decision). Hokkaido microfilm (L276-1) remains the concrete alternative. UPDATE (mop-283 parent live browser, 2026-11-18 07:14-07:21 UTC): poisk.ngonb.ru DNS failure AGAIN (name_not_resolved, 1 attempt). Failure modes: DNS (mop-278/281) -> connection-reset (mop-279/280) -> DNS (mop-282 text, mop-283 live). Retry only when the host resolves.",
    "L272-6": "\nUPDATE (mop-283 Pass C, 2026-11-18 ~07:21 UTC): NARROWED — genuinely new catalogue route surfaced via search: archportal.nso.ru/doc_arc (GANO GIS 'Electronic Archive of Novosibirsk Oblast'; metrics.tilda.ws archives-russia index: most GANO opisi in the e-catalogue with case-title search; online viewing of metric books / ZAGS records, paid access). Text-tier probe failed (DNS-unresolvable, 1 attempt) — LIVE-BROWSER leg L283-10: search F. R-1 for the Sibrevkom 22 Apr 1924 resolution NUMBER and F. R-1133 for the 23 Apr 1924 gubispolkom decree No. 51. Harvard Digital Handbook OARRSH entries are descriptions of resources, not title lists — no new GASO title/coverage evidence.",
    "L272-9": "\nUPDATE (mop-283 Pass C, 2026-11-18 ~07:15 UTC): UNCHANGED — no other digitised 1957 Zvezda run exists; perm-book.ru periodicals index page is index-only (no per-title detail/outlinks in the text tier). Print leg stands. NEW low-priority live-browser cross-check L283-12 (perm-book.ru per-title Zvezda page, years/holdings for 1957); the RNL guide already settles the digitisation question (1917-24 + 1941-45 only).",
    "L274-7": "\nUPDATE (mop-283 Pass C, 2026-11-18 ~07:15 UTC): UNCHANGED — firsthand read still needs the Perm Gorky Library e-library / print / microfilm route (see L272-9).",
    "L267-1": "\nUPDATE (mop-283 Pass C, 2026-11-18 ~07:15 UTC): text-tier probe of the port-443 IRBIS64+ front end failed (network error) — viewer read stays with the parent's live browser. UPDATE (mop-283 parent live browser, 2026-11-18 07:14-07:23 UTC): VIEWER ROUTE REFUTED — all six issues (K122/1924/94-99) show 'File not found or the gateway does not have full access to it' in the 443 viewer (0 pages read, retry once each); control check proves the viewer works (Altaiskaya pravda 1979 No. 211 rendered). Files missing on AKUNB's systems. Do NOT re-probe :81 or the 443 viewer for these six; next step is another holding library/archive for Krasny Altay 1924 Nos. 94-99.",
    "L269-4": "\nUPDATE (mop-283 Pass C, 2026-11-18 ~07:15 UTC): UNCHANGED — record only. Neither Orion post read; astro.uni-altai.ru still DNS-unresolvable in the text tier. Retry only when the host resolves.",
    "L269-8": "\nUPDATE (mop-283 Pass C, 2026-11-18 ~07:15 UTC): UNCHANGED — no new indexed GASO title/coverage page; archive.nso.ru / e-archive.nso.ru still DNS-dead in both tiers. Harvard OARRSH re-surfacing adds no holdings evidence.",
    "L269-13": "\nUPDATE (mop-283 Pass C, 2026-11-18 ~07:15 UTC): UNCHANGED — record only. Rosarkhiv guides portal still blocked in the text tier.",
    "L271-9": "\nUPDATE (mop-283 Pass C, 2026-11-18 ~07:15-07:21 UTC): NARROWED — no digitised copy of the 1967 GAAK guide anywhere; 1984 supplement still entirely untraced; alib.ru BS-RadaVam listing re-verified via search rendering (crawls 68/85 days old): still 920 rub — SEARCH/CRAWL GRADE, confirm live availability at purchase time (parent decision); 286 vs 352 pp. pagination discrepancy STANDS (GIN RAS bibliography gives 286 pp.). NEW ROUTE: altarchives.ru — GAAK opisi portal with online viewing of individual files (text-tier DNS-unresolvable, 1 attempt) — live-browser leg L283-11: check fond R834 Op. 8/11/12/13 1957 sections (feeds L281-5). KU ArchivesSpace 261079 (1987 guidebook) unchanged.",
    "L269-11": "\nUPDATE (mop-283 Pass C, 2026-11-18 ~07:15 UTC): UNCHANGED — Sovetskaya Sibir 1957 holding in Elektronnaya Sibir still repository-unverified (Harvard OARRSH re-surfacing adds no evidence).",
    "L269-12": "\nUPDATE (mop-283 Pass C, 2026-11-18 ~07:15 UTC): UNCHANGED — deprioritisation stands.",
    "L270-7": "\nUPDATE (mop-283 Pass C, 2026-11-18 ~07:15 UTC): UNCHANGED — Gornyak change-list test waits on Dolgov 1956 / Sovetskaya Rossiya 1 Mar 1957 text (see L270-3).",
    "L282-3": "\nUPDATE (mop-283 Pass B, 2026-11-18 ~07:20 UTC): Geneanet Premium price PINNED firsthand: $8.90/1 month, $59/1 year, $109/2 years. Subscription remains a PARENT DECISION. Text tier exhausted for phrase variants ('heure de Greenwich' 6 results, all Le Petit Méridional radio listings, 0 JO Soudan; 'temps universel' 0 free results — both search-grade negatives; OCR caveat stands).",
    "L282-4": "\nUPDATE (mop-283 Pass B, 2026-11-18 ~07:20 UTC): OldNews Pro 7-day trial live-browser test still a PARENT DECISION. No JO Dahomey title page exists on OldNews — now confirmed at BROWSE grade (L281-2 closed).",
    "L282-1": "\nUPDATE (mop-283 Pass B, 2026-11-18 ~07:20 UTC): MSU LibGuide entry re-confirmed firsthand (JO Dahomey microfilm 7036, 1894-1955); whether Dec 1955 issues are included is STILL UNCONFIRMED (no LIB. HAS qualifier, no separate catalogue record). Consult route pinned: catalogue record / staff enquiry, then read JO Dahomey Aug-Dec 1955.",
    "L282-5": "\nUPDATE (mop-283 Pass B, 2026-11-18 ~07:20 UTC): Amistad holding re-confirmed firsthand at newsletter grade (catalogued 2015, in Tulane's library catalogue); dates held STILL unknown; May 1970 inclusion unconfirmed. Successor leg L283-4 (Tulane Primo catalogue, live browser).",
    "L282-8": "\nUPDATE (mop-283 Pass B, 2026-11-18 ~07:20 UTC): ONEP facts verified; NO web-verifiable contact route; lesahel.org is DNS-unresolvable in the text tier and the mop-282 1970 quotes / Sep 2024 Diffa report were NOT re-verified this run — they stand unreplicated, not refuted. In-person only (ONEP Niamey / Direction régionale des Archives de Diffa).",
    "L282-9": "\nUPDATE (mop-283 Pass B, 2026-11-18 ~07:20 UTC): NOT CONFIRMABLE from the web — Lefebvre confirms the collections exist in general terms but names neither JORN 1970 nor May 1970 completeness. NEW ACCESS CAVEAT (Lefebvre §10): post-early-1960s material is 'en grande majorité non-consultables' in practice despite the 30-year rule — a May 1970 read may need a derogation from the Director.",
    "L280-4": "\nUPDATE (mop-283 Pass B, 2026-11-18 ~07:20 UTC): ADVANCED — Lefebvre 2006 verified FIRSTHAND IN FULL via Cairn (AN Niger ~7,000 m, important JO collection, ~1,030 periodicals incl. the Le Temps du Niger lineage) + §10 access caveat (see L282-9). NEW US HOLDING: Yale MS 1552 (Niger Collection) holds Le Temps du Niger 1963, b.1 f.1 — open for research, not May 1970 but the first US holding beyond NAI/Amistad (new leg L283-3, accession 2015-M-001).",
    "L281-4": "\nUPDATE (mop-283 Pass B, 2026-11-18 ~07:20 UTC): carried forward unchanged. Successor live-browser leg L283-6 (ANOM IREL search for JO Dahomey 1955 / JO Soudan 1956 + the ANB electronic-reels portal).",
    "L280-6": "\nUPDATE (mop-283 parent, live browser 2026-11-18 07:14-07:15 UTC): BLOCKED (sign-in) — the East View on-demand No. 7 issue page now redirects to https://on-demand.eastview.com/login; no saved login for eastview.com, nothing bought. NOTE: mop-280 parent read this same page openly on 2026-11-17 — access has changed or was session-dependent. The pp. 35-36 article (1 Mar 1957 Sovetskaya Rossiya item) was NOT identified. Do NOT retry the same URL expecting open contents; next step needs an East View account (parent decision) or the UW Suzzallo print copy (947.08 CU).",
}

CLOSED = {
    "L272-1": "CLOSED as a negative for the Feb-Mar 1957 window (parent live browser 2026-11-18 07:14-07:51 UTC): all 13 gap issues (Nos. 61-64, 66-70, 72-75) read IN FULL + No. 59 p. 4 read; NO reform coverage anywhere; only No. 59 p. 1 and No. 71 p. 2 still unread (persistent blank-pane failures). The announcement, if printed in this paper at all, is in a Jan 1957 (or 1956) issue — new leg L283-13.",
    "L281-1": "CLOSED (text tier exhausted): Geneanet phrase variants exhausted ('heure légale' 4 hits library-wide, 0 JO Soudan; 'fuseau horaire' 0; 'heure de Greenwich' 6, 0 JO Soudan; 'temps universel' 0). Successor is the Premium live-browser read L282-3 (price pinned $8.90/1mo, $59/yr).",
    "L281-2": "CLOSED-NEGATIVE: no OldNews Journal Officiel du Dahomey title page exists — confirmed at browse grade, not just search grade (mop-283 Pass B).",
    "L282-2": "CLOSED on coverage: IUCAT librarian view lists item-level holdings for JO AOF 1955 — both '1955 Jan.-June' and '1955 July-Dec.' (KRS1.5 .F74, Microfilm LL 02078, ACRPP Paris 1968, 35mm; OCoLC 47007263). 1955 IS held at IU/LC. Remaining work is reading the film — new leg L283-8.",
    "L281-3": "CLOSED (identified): CRL 314531 files/001.pdf is the cover — 'Répertoire des fonds clos du Cercle de Kayes (Document provisoire), 275 cartons, 30.25 m, août 2010'. The cartons are the Kayes circle's closed fonds held IN MALI, not at CRL Chicago (CRL hosts only the digitised inventory; no CRL catalogue record exists). Successor: AN Mali enquiry L283-7.",
    "L282-6": "CLOSED as a text-tier leg (superseded): FLARE search page found and opened, but the search itself is NOT submittable in the text tier; no FLARE record for our titles surfaced. Successor is the live-browser search L283-5.",
    "L282-7": "CLOSED (identified — same finding as L281-3): repository is in Mali; consult/copy route is the AN Mali enquiry L283-7. CRL 314531 is only the digitised inventory.",
}

old_legs = m282["open_legs_mop283"]
assert len(old_legs) == 41, len(old_legs)

legs284 = []
for leg in old_legs:
    lid = leg["leg"]
    if lid in CLOSED:
        continue
    if lid in ("L272-10", "L275-3"):
        # merged into the single Pass A entry; add once, at L272-10's slot
        if lid == "L272-10":
            merged = dict(A_LEGS["L272-10+L275-3"])
            merged["leg"] = "L272-10+L275-3"
            legs284.append(merged)
        continue
    leg = dict(leg)
    if lid in A_LEGS:
        legs284.append(dict(A_LEGS[lid]))
        continue
    if lid in UPDATES:
        leg["task"] = leg["task"] + UPDATES[lid]
    legs284.append(leg)

# Parent updates folded into two Pass A legs whose routes the parent also worked.
for leg in legs284:
    if leg["leg"] == "L280-2":
        leg["task"] += "\nUPDATE (mop-283 parent live browser, 2026-11-18 07:14-07:21 UTC): R-10 Op. 1 PDF loaded; 1924 section (pp. 78-83, dela 990-1060) read — NO delo title mentions zone time (title-search NEGATIVE). Candidate generic dela: 1011, 1021, 999, 1004 (in relevance order); delo 1034 is the metric system, not time. NEXT STEP: read the CONTENTS of 1011/1021/999 (scan request / reading room) — the inventory cannot settle it."
    if leg["leg"] == "L274-6":
        leg["task"] += "\nUPDATE (mop-283 parent live browser, 2026-11-18 07:14-07:15 UTC): BLOCKED (sign-in) — the East View on-demand No. 7 issue page now redirects to the login page; no saved login for eastview.com. The pp. 35-36 article was NOT identified (see L280-6). Do NOT retry the same URL expecting open contents; next step needs an East View account (parent decision) or the UW Suzzallo print copy."

NEW_LEGS = [dict(l) for l in pb["new_open_legs_mop284"]] + [
    {
        "leg": "L283-9",
        "priority": 1,
        "source": "NEW in mop-283 Pass C (was L283-1 in the C file; renumbered by the coordinator to avoid collision with Pass B's L283-1)",
        "task": "East View on-demand Sovetskaya Sibir publication page (https://on-demand.eastview.com/browse/publication/657/udb/12/советская-сибирь) — live-browser leg: read the 'Issue count by year' table for 1957 and check whether Feb-Mar 1957 issues are listed/available (single-issue purchase possibility, as with CDSP No. 7). If the 1 Mar 1957 reform item is listed, identify the issue/article for a purchase decision (parent decision; do not buy). Text-tier opens of on-demand pages render shell-only, so do not spend text-tier probes on it.",
        "type": "live-browser",
    },
    {
        "leg": "L283-10",
        "priority": 2,
        "source": "NEW in mop-283 Pass C (was L283-2 in the C file; renumbered by the coordinator)",
        "task": "Live-browser probe of archportal.nso.ru/doc_arc (GANO GIS 'Electronic Archive of Novosibirsk Oblast'; text-tier DNS-unresolvable, 2026-11-18 ~07:22 UTC, 1 attempt — do not re-probe in the text tier): search F. R-1 for the Sibrevkom 22 Apr 1924 resolution NUMBER (date pinned, number open) and F. R-1133 for the Novonikolaevsk gubispolkom decree of 23 Apr 1924 No. 51 ('O vvedenii schyota vremeni po mezhdunarodnoy sisteme chasovykh poyasov'). Note whether the e-catalogue / case-title search is free and whether F. R-1 / F. R-1133 opisi are searchable there, or whether the portal is paid document-viewing only (metrics.tilda.ws says access is paid).",
        "type": "live-browser",
    },
    {
        "leg": "L283-11",
        "priority": 2,
        "source": "NEW in mop-283 Pass C (was L283-3 in the C file; renumbered by the coordinator)",
        "task": "Live-browser probe of altarchives.ru (GAAK opisi portal; text-tier DNS-unresolvable, 2026-11-18 ~07:20 UTC, 1 attempt — do not re-probe in the text tier): check whether fond R834 opisi are listed and whether the 1957 sections of Op. 8 (1949-1973), Op. 11 (1938-2008), Op. 12 (1938-1980), Op. 13 (1936-2008) can be read or searched there (feeds L281-5), and whether individual 1957 dela are viewable online. If the portal loads, also check whether the 1967 guide itself is listed as a digitised item (unlikely; the portal is opisi, not the guide).",
        "type": "live-browser",
    },
    {
        "leg": "L283-12",
        "priority": 3,
        "source": "NEW in mop-283 Pass C (was L283-4 in the C file; renumbered by the coordinator)",
        "task": "Live-browser follow of the perm-book.ru periodicals index link for 'Zvezda (Perm)': does a per-title page exist, and what years / holdings (PGKUB, GAPK, PKM, RNB, Perm Digital Library) does it list for 1957? The text-tier rendering of the index page (2026-11-18 07:15 UTC) exposes no per-title detail or outlinks, so this is live-browser only. Low value — the RNL guide already settles the digitisation question (1917-24 + 1941-45 only); this is only a holdings cross-check.",
        "type": "live-browser",
    },
    {
        "leg": "L283-13",
        "priority": 3,
        "source": "NEW in mop-283 parent (L272-1 closed for the Feb-Mar window; the announcement, if printed in Altaiskaya pravda at all, must be in a Jan 1957 or 1956 issue)",
        "task": "Altaiskaya pravda Jan 1957 (and Dec 1956) sweep for the 1 Mar 1957 time-zone reform announcement / advance notice, via the port-443 IRBIS64+ viewer (guest login; same route as L272-1). The 1956 decision predates the 1 Mar 1957 change, so a late-1956 or January-1957 advance notice is possible. Read Jan 1957 issues (Nos. ~1-43) visually, page by page; same search terms as L272-1 ('poyasnoe vremya', 'chasovye poyasa', 'novye granitsy chasovykh poyasov', 'po novomu vremeni') and the same Loktevsky/Gornyak/Rubtsovsk watch. Do NOT re-read the Feb-Mar 1957 issues.",
        "type": "live-browser",
    },
]
legs284.extend(NEW_LEGS)
assert len(legs284) == 46, len(legs284)  # 33 carried entries + 13 new

summary = {
    "mop": "mop-up-283",
    "date": "2026-11-18",
    "coordinator": "research coordinator (parent; three text-tier passes A/B/C + 4 parent live-browser sessions + Gmail check)",
    "convergence": {
        "agree": True,
        "rows_total": 0,
        "summary": "All three passes agree: zero city rows proposed; no pass produced readable evidence that would add, correct, or re-certify any city row. No pass disagreed with another on any finding. Headline advances: (1) L272-1 CLOSED as a negative for the Feb-Mar 1957 window in the live browser — all 13 gap issues (Nos. 61-64, 66-70, 72-75) read IN FULL + No. 59 p. 4 read; NO 1 Mar 1957 reform coverage anywhere; only No. 59 p. 1 and No. 71 p. 2 still unread (persistent blank-pane failures). Combined with mop-282, the full Feb-Mar 1957 run Nos. 44-76 is now read except 2 pages. (2) L267-1 viewer route REFUTED: all six Krasny Altay 1924 issues show 'File not found' in the port-443 viewer (control check proves the viewer works) — files missing on AKUNB's systems; next step is another holding library. (3) L280-2 NARROWED: R-10 Op. 1 1924 section read (dela 990-1060) — no time-zone title; candidate generic dela 1011/1021/999/1004 identified for a contents read. (4) AOF: CiNii AA11242062 verified firsthand in the text tier (Hokkaido Sovetskaya Sibir holding 1919-1994, continuous 1948-1963); JO AOF 1955 coverage CONFIRMED at IU/LC (both halves — L282-2 closed); CRL 314531 identified as the Kayes circle's closed fonds held IN MALI, not at CRL (L281-3/L282-7 closed); Lefebvre 2006 verified firsthand in full via Cairn, with a new §10 access caveat; Yale MS 1552 holds Le Temps du Niger 1963 (new US holding); Geneanet Premium price pinned ($8.90/1mo, $59/yr); no OldNews JO Dahomey page exists (browse grade — L281-2 closed). (5) CDSP: East View on-demand issue page now REQUIRES SIGN-IN (access changed since mop-280) — pp. 35-36 article NOT identified (L280-6 blocked). (6) NGONB DNS failure again in the live browser. (7) Gmail: no ANB Benin reply yet (do NOT re-send). Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still unencodable — no district-level witness."
    },
    "closed_legs_this_run": [
        {"leg": k, "reason": v} for k, v in CLOSED.items()
    ],
    "do_not_retry": DNR,
    "notes": [
        "No db/ data files touched by any pass; the parent encoder registers 4 new sources + 14 note amendments (registry only), 0 city rows, cities.json untouched. Findings JSON + this summary + parent addendum only, per hard rules.",
        "No Shanks/Doane/Gabriel/Le Corre/Wikipedia-text/ODbL data ingested as data. Wikipedia used as a research lead only. Pass verbatim quotes: short catalogue/metadata/service-page lines only.",
        "Mop-282 do_not_retry list (454 entries) carried forward in full by reference; 52 new entries added this run (Pass A 17 genuinely new + 1 flagged repeat, Pass B 15, Pass C 13, parent 7). Running total 506.",
        "Open legs carried forward: 46 entries for mop-284 (33 carried, 7 closed, 13 new). Pass B and Pass C both minted L283-1…L283-4 independently; consolidated numbering used here — Pass B keeps L283-1–L283-8, Pass C's four are renumbered L283-9–L283-12. Parent adds L283-13 (Jan 1957 Altaiskaya pravda sweep). L272-10 and L275-3 are carried as one merged entry.",
        "Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25].",
        "Parent decisions pending (nothing purchased, nobody contacted, nothing sent): (1) CDSP No. 7 — $14/article or $41/whole issue on East View on-demand, but the issue page now requires sign-in; identify the pp. 35-36 article first (L280-6, blocked on login). (2) East View on-demand Sovetskaya Sibir 1957 issue-count check (L283-9, live browser). (3) alib.ru 1967 GAAK guide (920 rub, crawl grade) and Bakulin-Blinov 1968 1st ed. (180 rub, crawl grade) purchases. (4) Hokkaido SRC enquiry draft (in mop280-A-findings.json) to slv@lib.hokudai.ac.jp — confirmed still unsent. (5) Geneanet Premium ($8.90/1mo, $59/yr, $109/2yr) for the JO Soudan 1956/01/06 + 1956/01/10 page images (L282-3). (6) OldNews Pro 7-day free trial (or MyHeritage Omni $399/yr) for the JO Soudan 1956 / JO Niger Apr-May 1970 search test (L282-4). (7) AN Mali enquiry re Kayes cartons (L283-7) — a new contact. No ANB Benin reply yet — do NOT re-send.",
        "Pass B caveat recorded: lesahel.org is DNS-unresolvable in the text tier and the mop-282 1970 quotes / Sep 2024 Diffa report were NOT re-verified this run — they stand unreplicated, not refuted (L282-8). Geneanet OCR negatives are search-grade; a decree could phrase the change without the four tested terms.",
        "Pass C caveat recorded: alib.ru listings are search/crawl grade (68-85 days old this run); confirm live availability at purchase time. The 1967 GAAK guide pagination discrepancy (286 vs 352 pp.) stands unresolved. The ru.wikipedia claim of NGONB Sovetskaya Sibir copies 1919-2021 is lead-grade and unverifiable while the host is dead.",
        "Parent caveat recorded: the L272-1 negative is bounded by the 2 unread pages (No. 59 p. 1, No. 71 p. 2 — persistent blank-pane failures) and by the Jan 1957 / 1956 window, which is outside the leg's scope (new leg L283-13). The L267-1 viewer negative is conclusive for AKUNB's systems, not for the issues' existence elsewhere.",
        "Parent live-browser work this run: 4 browser tasks — L272-1 Altaiskaya pravda gap issues (browser-task:bd165ab1-c66c-5ab0-a33c-2f9786db461d, 07:14-07:51 UTC, 36 min), L267-1 Krasny Altay viewer (browser-task:0075ddaf-2df8-577a-8fd1-290b6591e2c3, 07:14-07:23 UTC, 8 min), L280-6 CDSP article ID (browser-task:771984ff-66a1-5110-9354-f16f6c400441, 07:14-07:15 UTC, <1 min, blocked on sign-in), L272-3 NGONB + L280-2 R-10 Op. 1 (browser-task:3d83ef26-8ccd-5572-ae3c-41c4231f7291, 07:14-07:21 UTC, 6 min) — plus the Gmail check.",
    ],
    "open_legs_mop284": legs284,
}

with open(os.path.join(HID, "mop283-summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=1, ensure_ascii=False)
print(f"summary written: {len(legs284)} open legs for mop-284; do_not_retry {len(DNR)} in-file "
      f"(1 carried-forward marker + {len(NEW_DNR)} new); running total 506; "
      f"closed this run: {len(CLOSED)}")
