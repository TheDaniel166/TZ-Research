#!/usr/bin/env python3
"""mop297_reconcile.py — build mop297-summary.json from the three pass findings
files plus the parent live-browser addendum. Read-only wrt db/ (writes only
hidden_files/mop297-summary.json). Run from the goal root."""
import json, os

ROOT = os.path.expanduser("~/workspace/goals/mit-licensed-timezone-history-database")
HF = os.path.join(ROOT, "hidden_files")

def load(p):
    with open(os.path.join(HF, p), encoding="utf-8") as f:
        return json.load(f)

s296 = load("mop296-summary.json")
legs296 = {l["leg"]: dict(l) for l in s296["open_legs_mop297"]}

verdicts = {}  # leg -> (pass, status, oneliner)
for p in "ABC":
    d = load(f"mop297-{p}-findings.json")
    lg = d["legs"]
    items = lg.items() if isinstance(lg, dict) else [(x.get("leg"), x) for x in lg]
    for k, l in items:
        status = l.get("status") or l.get("verdict") or "?"
        if p == "A":
            f0 = (l.get("found") or [""])[0]
            one = " ".join(f0.split())[:300]
        elif p == "B":
            one = " ".join((l.get("verdict_detail") or "").split())[:300]
        else:
            one = " ".join((l.get("verdict_detail") or l.get("summary") or "").split())[:300]
        verdicts[k] = (p, status, one)

# Parent live-browser outcomes (browser-task:fab570c1-df29-5649-900f-c9e9a392dfff,
# 2026-11-20 01:15-01:35 UTC) — override / supplement the pass verdicts.
parent = {
    "L296-4": ("parent", "closed",
        "CLOSED (parent live browser, firsthand): resolver.gpntb.ru ERR_NAME_NOT_RESOLVED — it is NOT a "
        "working alternative host to cat.gpntb.ru; both GPNTB hosts are DNS-dead in both tiers. The "
        "resolver-host question is answered; do not re-probe either host without a changed condition."),
    "L272-2": ("parent", "negative",
        "Parent live browser: cat.gpntb.ru ERR_CONNECTION_TIMED_OUT (page never loaded; a different failure "
        "mode from the resolver's DNS error). GPNTB remains the only catalogue never actually searched."),
    "L272-3": ("parent", "negative",
        "Parent live browser: poisk.ngonb.ru ERR_NAME_NOT_RESOLVED. 0 Sovetskaya Sibir issues read. Hokkaido "
        "microfilm leg (L276-1) remains the concrete alternative."),
    "L272-6": ("parent", "negative",
        "Parent live browser: cfc.rusarchives.ru ERR_CONNECTION_TIMED_OUT; e-archive.nso.ru "
        "ERR_NAME_NOT_RESOLVED. Both TsFK/GANO hosts dead in both tiers."),
    "L269-8": ("parent", "negative",
        "Parent live browser: archive.nso.ru ERR_NAME_NOT_RESOLVED. No GASO title list seen."),
    "L269-13": ("parent", "negative",
        "Parent live browser: guides.rusarchives.ru certificate error persists (NET::ERR_CERT_AUTHORITY_INVALID; "
        "Advanced shows only 'Back to safety', no Proceed link). Host is UP (TLS handshake completes, domestic-CA "
        "certificate). NOTE: the leg advanced this run via the purchase route (Pass A), so the portal is no longer "
        "the only route to the Sibrevkom F. R-1 entry."),
    "L283-10": ("parent", "negative",
        "Parent live browser: archportal.nso.ru/doc_arc ERR_NAME_NOT_RESOLVED. GANO GIS portal DNS-dead in both tiers."),
    "L283-9": ("parent", "record-only",
        "Parent live browser: East View on-demand Sovetskaya Sibir page redirects to login unauthenticated; no "
        "publication page, coverage years, or 1957 issues visible without signing in (not signed in). East View "
        "account remains a parent decision."),
    "L284-7": ("parent", "record-only",
        "Parent live browser: online.infoteka.com redirects to login unauthenticated; no UDB-to-Infoteka migration "
        "list visible. Gudok migration/coverage (UChicago 1918-2022 vs Harvard/BSB 1918-2018) could not be reconciled "
        "from this page. Infoteka access remains a parent decision."),
    "L267-1": ("parent", "advanced",
        "ADVANCED (parent live browser, firsthand): AKUNB elib Krasny Altay 1924 issue list renders (Nos. 1-295); "
        "Nos. 94-99 present: 94: 24 Apr, 95: 25 Apr, 96: 26 Apr, 97: 29 Apr, 98: 30 Apr, 99: 3 May 1924. FLAG: 1-day "
        "discrepancy vs mop-279's dates (97: 30 Apr, 98: 1 May) — recorded, not resolved by assumption. PDFs give "
        "ERR_CONNECTION_REFUSED on irbis.akunb.altlib.ru:81 — NEW failure mode (was 'File not found' mop-279): the "
        "PDF host itself now refuses connections. No per-issue full text reachable. Next step remains another holding "
        "library (RSL microfilm, L295-9)."),
    "L284-9": ("parent", "record-only",
        "Parent live browser, firsthand: Altaiskaya pravda 1957 year page loads ('1957 year: No. 1 - No. 306'); "
        "January Nos. 1-25 listed (No. 1, 1 Jan; No. 25, 31 Jan 1957). NO viewer renders; links are the same direct "
        "irbis.akunb.altlib.ru:81 PDFs and clicking No. 1 gave ERR_CONNECTION_REFUSED. No IRBIS64+ viewer on port 443 "
        "on this path, so no January 1957 issue is viewable page-by-page here. Sweep cannot proceed via this path. "
        "NOTE: this bears on the Dec 1956 discrepancy — mop-293 says 25/25 complete, mop-296 Pass C says 23/25 "
        "(Nos. 304-305 unread); the two remaining Dec issues cannot be re-checked via the elib path until the :81 host "
        "returns."),
    "L284-3": ("parent", "negative",
        "Parent live browser: search.rsl.ru ERR_NAME_NOT_RESOLVED. Neither the Krasny Altay microfilm search nor "
        "record 01004503918 (1957 Zvezda, Perm) could be checked."),
    "L295-1": ("parent", "advanced",
        "ADVANCED (parent live browser, firsthand): HathiTrust Record 102419446 loaded; in-item 'Search in This Text' "
        "in v.9:pt.2 (Oct-Nov 1956, 678 scans, coo.31924106374212) DOES work (Cloudflare check cleared on its own): "
        "'Dolgov' = 8 results, all other Dolgovs (B. N. silicon organic compounds p. 177; A. P. dermatitis; L. A.; "
        "V. A. electric locomotives; I. F.; V. V. welding; B. A.) — none a 'Poyasnoe vremya' title. 'Poyasnoe "
        "vremya' = 0 results in that volume. No Dolgov 1956 entry in v.9:pt.2; other volumes (v.9 pt.3/4, v.10) NOT "
        "searched. Method proven; leg stays open for the remaining volumes."),
    "L296-6": ("parent", "advanced",
        "ADVANCED (parent live browser, firsthand): same HathiTrust result as L295-1 — in-item search works in "
        "v.9:pt.2; 'Dolgov' 8 hits, all other Dolgovs; 'Poyasnoe vremya' 0 hits. No Dolgov 1956 entry in v.9:pt.2; "
        "v.9 pt.3/4 and v.10 pts 1-5 remain to be searched (live browser / HathiTrust member)."),
    "L282-1": ("parent", "advanced",
        "ADVANCED (parent live browser, firsthand): MSU catalogue record folio.in00001205025 — 'Journal officiel de "
        "la République du Dahomey.', Format 'Microfilm, Periodical', 'Continues: Dahomey. Journal officiel de la "
        "colonie du Dahomey.', Holdings 'MSU Microforms - Remote Storage', Call Number '7036 Microfilm', Issues "
        "'(1894-1955)', 'Library Use Only'. YES — the run's stated span ends in 1955, so Dec 1955 falls within it; "
        "catalogue gives year granularity only, no month-by-month breakdown. Corroborates Pass B's ProQuest line at "
        "catalogue grade. Daniel's 15 Nov MSU email still unanswered — do NOT contact MSU."),
    "L283-8": ("parent", "record-only",
        "NOT ANSWERED (parent live browser): IUCAT Cloudflare Turnstile never cleared — 5 verify rounds across two "
        "browsers + one environment replacement; a further replacement was refused (budget spent). No error code or Ray "
        "ID; search results never loaded. Whether the KRS1.5 .F74 JO AOF microfilm run includes Jul-Dec 1955 is still "
        "unknown; the tab is left on the Turnstile page for a retry by the user in person or from another "
        "network/browser. Do NOT re-attempt the Turnstile in the live browser without a changed condition."),
}
for k, v in parent.items():
    verdicts[k] = v

CLOSED = {"L273-3", "L296-4"}

# Renumbering: Pass C keeps L297-1..4; Pass A L297-1 -> L297-5; Pass B L297-1 -> L297-6.
# Pass A L297-2 (2002 GANO guide purchase decision) is FOLDED into existing leg L296-7 (same decision) — not a new leg.
def new_legs():
    c = load("mop297-C-findings.json")["proposed_new_legs"]
    a = load("mop297-A-findings.json")["proposed_new_legs"]
    b = load("mop297-B-findings.json")["proposed_new_legs"]
    out = []
    for l in c:
        out.append(dict(l))
    a1 = dict(a[0]); a1["leg"] = "L297-5"
    a1["source"] = "NEW in mop-297 Pass A (L267-1 incidental); renumbered by coordinator from A's L297-1"
    out.append(a1)
    b1 = dict(b[0]); b1["leg"] = "L297-6"
    b1["source"] = "NEW in mop-297 Pass B (L284-5); renumbered by coordinator from B's L297-1"
    out.append(b1)
    return out

new = new_legs()

open298 = []
for leg_id, leg in legs296.items():
    if leg_id in CLOSED:
        continue
    p, status, one = verdicts.get(leg_id, ("?", "unworked", "NOT WORKED THIS RUN — assignment gap"))
    stamp = {"A": "~01:20", "B": "~01:20", "C": "~01:05", "parent": "01:15-01:35"}.get(p, "?")
    extra = ""
    if leg_id == "L296-7":
        extra = (" NOTE: Pass A's proposed L297-2 (same 2002 GANO guide purchase/ILL decision) is FOLDED into "
                 "this leg by the coordinator — no duplicate leg created. Purchase details: alib.ru 800/1080/2500 rub; "
                 "CiNii BA71360101, 5 libraries; ISBN 5-7870-0064-1; 959 pp. (960 pp. per one seller — check on receipt).")
    leg["task"] = (leg["task"] + f"\nUPDATE (mop-297 Pass {p}, 2026-11-20 {stamp} UTC): "
                   f"{status.upper()} — {one}{extra}")
    open298.append(leg)
for l in new:
    open298.append(l)

# do_not_retry accounting: mop-296 running total was 1161.
nA = len(load("mop297-A-findings.json").get("new_do_not_retry", []))
nB = len(load("mop297-B-findings.json").get("do_not_retry_new", []))
nC = len(load("mop297-C-findings.json").get("do_not_retry_new", []))
nCoord = 5  # coordinator parent live-browser entries, in mop297-parent-addendum.json
total = 1161 + nA + nB + nC + nCoord

summary = {
    "mop": "mop-up-297",
    "date": "2026-11-19",
    "coordinator": ("research coordinator (three text-tier passes A/B/C + 1 parent live-browser session "
                    "browser-task:fab570c1-df29-5649-900f-c9e9a392dfff + Gmail check)"),
    "convergence": {
        "agree": True,
        "rows_total": 0,
        "summary": (
            "All three passes agree: zero city rows proposed; no pass produced readable evidence that would add, "
            "correct, or re-certify any city row. No pass disagreed with another on any finding. Headline advances: "
            "(1) Pass A — L273-3 CLOSED (CDSP Vol. IX No. 7 date pinned as 27 March 1957 at citation grade via an "
            "OhioLINK thesis citing 'The Current Digest of the Soviet Press, Vol. IX, March 27, 1957, p. 28' — "
            "consistent with No. 5 = 13 Mar, No. 6 = 20 Mar; the pp. 35-36 article itself is still unidentified, "
            "that work lives on in L280-6); L269-13 ADVANCED (2002 GANO guide pinned as purchasable: alib.ru 800/1080/"
            "2500 rub, print run 1020, CiNii BA71360101, 5 libraries — the Sibrevkom F. R-1 entry no longer depends on "
            "the cert-blocked Rosarkhiv portal; purchase is a parent decision). (2) Pass B — L284-5 ADVANCED (NEW "
            "holding: Hokkaido University Library Slavic special-collections list (lensen2) lists the 1959 Sibrevkom "
            "collection, read firsthand; year OCR-truncated '191~' so the 1918-vs-1919 weight stays 5-to-1); L284-3 "
            "ADVANCED (Militera word-searchable digital copy of Gazety SSSR pinned via the Harvard Soviet History "
            "guide; militera.lib.ru is policy-blocked in the text tier, so the vol. 3 URL resolution is live-browser-"
            "only); L282-1 ADVANCED (ProQuest Dahomey catalog line pinned with a citable URL; Dec 1955 inside the "
            "advertised 1953-1955 range, reel breakdown still unknown); L283-10 ADVANCED (2012 GANO guide imprint "
            "1022 pp. corroborated at lead grade); L284-7 ADVANCED (Harvard DA-GUDO 1920-2018 and Princeton 1918+ "
            "coverage lines pinned; UChicago's 2022 end-date is now the outlier). (3) Pass C — L284-8 ADVANCED "
            "(HathiTrust record 000635695 pins the full 1957 Letopis' gazetnykh statei run at search-only grade: "
            "Michigan nos 1-13, 14-26, index, 40-52; Indiana 27-39); L295-1 ADVANCED (Vol. 10 full-view parts "
            "enumerated, extending the HathiTrust Monthly List search scope to Jan 1958); L295-2 ADVANCED "
            "(sun.tsu.ru identified as the indexed host for TSU repository PDFs, DNS-dead in the text tier); L295-6 "
            "ADVANCED (MSS 555 confirmed as a real MSU collection at guide grade, plus a NEW Amistad/Tulane holding "
            "lead for Le Temps du Niger; Yale MS 1552 re-confirmed as 1963-only); L296-3 ADVANCED (DFG project "
            "251857643 confirmed at GEPRIS grade; forthcoming Garms monograph on Barnaul 1953-1964, ISBN "
            "978-3-506-70842-7, due 2027, identified as a future source); L296-5 ADVANCED (AN Niger postal route "
            "pinned: B.P. 550, Niamey, tel +227-20.72.26.82; director spelling still unresolved, no email exists). "
            "(4) Parent live browser — L296-4 CLOSED (resolver.gpntb.ru DNS-dead in the live browser too — NOT a "
            "working alternative host; both GPNTB hosts DNS-dead in both tiers); L282-1 ADVANCED further (MSU "
            "catalogue firsthand: JO Dahomey microfilm 7036, issues (1894-1955), Library Use Only — Dec 1955 within "
            "span at year granularity); L267-1 ADVANCED (AKUNB elib Krasny Altay 1924 issue list renders; Nos. 94-99 "
            "present with dates — FLAG a 1-day discrepancy vs mop-279 for Nos. 97/98; PDFs ERR_CONNECTION_REFUSED on "
            ":81, a NEW failure mode vs 'File not found'); L295-1/L296-6 ADVANCED (HathiTrust in-item search works in "
            "v.9:pt.2 Oct-Nov 1956: 'Dolgov' 8 hits, all other Dolgovs; 'Poyasnoe vremya' 0 hits — no Dolgov 1956 "
            "entry in that volume; other volumes unsearched); L283-8 NOT ANSWERED (IUCAT Cloudflare Turnstile never "
            "cleared after 5 verify rounds + one environment replacement; further replacement refused); L283-9/L284-7 "
            "record-only (East View on-demand and Infoteka both login-walled unauthenticated; no migration list "
            "visible); L272-2/L272-3/L272-6/L269-8/L283-10/L284-3 still dead in the live browser (GPNTB timeout, "
            "NGONB/TsFK-GANO/GASO/GANO-GIS/RSL DNS or timeout); L269-13 cert error persists (no Proceed link). "
            "(5) Gmail: no new mail; no ANB/MSU/NAI/DNAM replies. ANB acknowledgement only; Daniel's 15 Nov MSU email "
            "still unanswered; do NOT re-send. DNAM draft carried forward unchanged, still UNSENT. Hokkaido draft still "
            "UNSENT, parent decision. Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], "
            "Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still "
            "unencodable — no district-level witness."
        ),
    },
    "closed_legs_this_run": ["L273-3", "L296-4"],
    "folded_legs_this_run": ["Pass A L297-2 (2002 GANO guide purchase/ILL decision) folded into existing leg L296-7 — same decision, no duplicate leg created."],
    "do_not_retry": [
        f"CARRIED FORWARD: 1161 entries from mop296-summary.json (mop-296 running total), carried forward in full "
        f"by reference — NOT duplicated here. New entries added this run: Pass A {nA}, Pass B {nB}, Pass C {nC} "
        f"(in their findings files), coordinator 5 (in mop297-parent-addendum.json). Running total {total}.",
        "NEW (mop-297 coordinator, parent live browser): resolver.gpntb.ru DNS-dead in the LIVE browser too "
        "(ERR_NAME_NOT_RESOLVED, 2026-11-20 01:15 UTC) — not a working alternative to cat.gpntb.ru. Both GPNTB hosts "
        "DNS-dead in both tiers. Do not re-probe either without a changed condition. (L296-4 closed.)",
        "NEW (mop-297 coordinator, parent live browser): IUCAT Cloudflare Turnstile never cleared — 5 verify rounds "
        "across two browsers + one environment replacement; further replacement refused (budget spent). Do not "
        "re-attempt the Turnstile in the live browser without a changed condition (different network/browser, or in "
        "person). (L283-8 unanswered.)",
        "NEW (mop-297 coordinator, parent live browser): East View on-demand Sovetskaya Sibir publication page "
        "redirects to login unauthenticated (2026-11-20 01:15 UTC); no coverage data visible. Do not re-probe without "
        "an East View account. (L283-9.)",
        "NEW (mop-297 coordinator, parent live browser): online.infoteka.com redirects to login unauthenticated; no "
        "UDB-to-Infoteka migration list visible. Do not re-probe without an Infoteka account. (L284-7.)",
        "NEW (mop-297 coordinator, parent live browser): AKUNB irbis.akunb.altlib.ru:81 now ERR_CONNECTION_REFUSED "
        "(was 'File not found' mop-279) — the PDF host itself refuses connections. The elib issue lists still render; "
        "the PDFs do not. Do not re-probe the :81 PDFs until the host returns to service. (L267-1, L284-9.)",
    ],
    "notes": [
        "No db/ data files touched by any pass; the coordinator registers 0 new sources and amends 0 existing "
        "source notes (0 rows, cities.json untouched). Findings JSON (A/B/C) + this summary + parent addendum only, per hard rules.",
        "No Shanks/Doane/Gabriel/Le Corré/Wikipedia-text/ODbL data ingested as data. Wikipedia used as a research "
        "lead only. Pass verbatim quotes: short catalogue/metadata/service-page lines only, plus short excerpts of the "
        "OhioLINK thesis citation, the Hokkaido lensen2 list, the Harvard Soviet History guide, the MSU catalogue "
        "record, and the HathiTrust catalogue record.",
        f"Mop-296 do_not_retry list (1161 entries) carried forward in full by reference; {nA+nB+nC} new entries "
        f"added this run in the findings files (Pass A {nA}, Pass B {nB}, Pass C {nC}) + 5 coordinator entries "
        f"(above), running total {total}.",
        "Open legs carried forward: 62 entries for mop-298 (56 carried, 2 closed, 1 folded, 6 new: L297-1–L297-6). "
        "All 58 mop-297 legs were worked or recorded this run: Pass A worked 19 (2 advanced, 14 negative, 3 "
        "record-only), Pass B worked 20 (5 advanced, 9 negative, 6 record-only), Pass C worked 19 (6 advanced, 1 "
        "unchanged, 6 negative, 6 record-only), parent live browser worked 16 items (2 closed/advanced, 15 answered, "
        "1 unanswered — IUCAT Turnstile). Split verified 58/58 against the open-legs list BEFORE dispatch (mop-296 "
        "flag: L293-3 was omitted from the split last run — not repeated). No leg was left unworked.",
        "Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays "
        "DISPUTED; French Sudan (1937-04-03, 1956-02-25].",
        "Coordinator flag (new this run): Dec 1956 Altaiskaya pravda sweep discrepancy — curated memory says the sweep "
        "was complete (25/25) in mop-293, but mop-296 Pass C says 23/25 with Nos. 304-305 unread, and the parent live "
        "browser this run found the :81 PDF host now refuses connections, so the two remaining Dec issues cannot be "
        "re-checked via the elib path until the host returns. Recorded as an open discrepancy; NOT resolved by "
        "assumption. Related: Krasny Altay 1924 Nos. 97/98 dates differ by one day between mop-279 (97: 30 Apr, 98: "
        "1 May) and this run's elib read (97: 29 Apr, 98: 30 Apr) — also recorded, not resolved.",
        "Coordinator process fix (Pass B note): hidden_files/mop297-legs.txt truncated every leg's task text at "
        "exactly 2500 characters, forcing the passes to recover the mop-290..mop-296 UPDATE notes from the mop-296 "
        "findings files. Next run's legs file must carry the FULL leg text with no truncation.",
        "Renumbering note: all three passes independently proposed legs L297-1 (and Pass A also L297-2). The "
        "coordinator kept Pass C's numbers (L297-1–L297-4) and renumbered Pass A's to L297-5 and Pass B's to "
        "L297-6; Pass A's L297-2 was folded into existing leg L296-7 (same 2002 GANO guide purchase decision). The "
        "original proposal numbers are recorded in each new leg's source field.",
        "Parent decisions pending (nothing purchased, nobody contacted, nothing sent): (1) DNAM enquiry (L284-1) — draft "
        "carried forward UNCHANGED in mop297-B-findings.json (l284_1_draft_email_refined): carton 1D/3-5 as third "
        "carton; to archives@archivesmali.gouv.ml re Kayes 1D cartons survival after the 13 May 2020 fire; needs "
        "approval to send. (2) Hokkaido SRC enquiry (L276-1) — draft carried forward UNCHANGED in "
        "mop280-A-findings.json, still UNSENT; the draft is addressed to src@slav.hokudai.ac.jp (verified mop-289, "
        "re-verified mop-293) instead of the old draft's slv@lib.hokudai.ac.jp / sogo@lib.hokudai.ac.jp — updating "
        "the addressee is the parent's call. (3) GAAK enquiry (L295-3) — draft in mop296-C-findings.json "
        "(l295_3_draft_enquiry, Russian text + gloss, fond R-834 opisi / 1967 guide); sending is a parent decision. "
        "FLAG: Q3 (Op. 11 D.141) rationale was weakened by the Orion-blog reading of the 28 May 1956 decision. "
        "(4) ONEP Niamey enquiry (L282-8) — contacts onep@intnet.ne (search grade) and alternate "
        "contact@lesahel.org + mobile +227 89 43 26 20; Diffa centre CONFIRMED to hold Le Temps du Niger issues "
        "consultable in person. Any enquiry is a parent decision. (5) AN Niger enquiry (L282-9/L296-5) — director is "
        "M. Alasan Idris / Alhassane Idrissa (Dec 2024 session; spelling varies, unresolved); postal route now pinned "
        "(B.P. 550, Niamey, tel +227-20.72.26.82); the dated 2013-directory address tanko_1968@yahoo.fr must NOT be "
        "used without parent approval; nothing sent. (6) CDSP No. 7 — $14/article or $41/whole issue on East View "
        "on-demand; No. 7 date now PINNED as 27 Mar 1957 at citation grade (L273-3 closed); pp. 35-36 article still "
        "unidentified (L280-6); UIUC-affiliate read (L295-8) stands. (7) alib.ru purchases: 1967 GAAK guide (920 rub); "
        "Bakulin-Blinov 1968 1st ed. (180 rub); Ezhegodnik knigi SSSR 1956 2nd-half copy (1390 rub); Sukhanova 1983 "
        "GANO guide (450 rub); 2002 GANO guide (800 rub BS-galaksi57 / 1080 rub BS-RadaVam, ISBN 5-7870-0064-1, "
        "CiNii BA71360101 — L296-7) — all parent-decision purchases. (8) OldNews Pro 7-day free trial (or MyHeritage "
        "Omni) for the JO Soudan 1956 / JO Niger Apr-May 1970 / JO Haut-Sénégal-Niger 1920s search test (L282-4); "
        "trial terms pinned. Incidental: OldNews has a 'Journal Officiel de la Guinée Française' title page (13,832 "
        "scans from 1901, Conakry) — French Guinea is not in our brackets; noted only. (9) East View on-demand "
        "Sovetskaya Sibir 1957 issue-count check (L283-9, login-walled); UDB-REG ruled out for 1957. Hokkaido East "
        "View microfilm set (L276-1) is the stronger route for the Feb-Mar 1957 Sovetskaya Sibir read. (10) Letopis' "
        "subscription service at letopisi.dlibrary.org (L284-8); Harvard HOLLIS online route; UNC microfilm "
        "1943-1984; HathiTrust 1957 run (search-only) — NEW: HathiTrust-member full-text search of the Michigan 1957 "
        "nos 1-26 index volume is the concrete next step (new leg L297-2, parent decision / live browser). (11) BSB "
        "Gudok Digital Archive (L282-10) — digital route for the Mar 1957 Gudok read; UNC 1945-1988 microfilm leg "
        "stands. (12) IAOO (Omsk) SIF scan/reading-room request for the 1959 Sibrevkom collection (L284-5) — holding "
        "CONFIRMED; '1919' weight stays 5-to-1; NEW second holding at Hokkaido (lensen2 list) — Hokkaido OPAC check is "
        "new leg L297-6; nothing sent. (13) Hokkaido microform-page title-list check for Krasny Altay (L284-3) — text "
        "tier cannot open the page; parent live-browser check suggested; NEW: Militera word-searchable Gazety SSSR "
        "copy pinned via the Harvard guide — vol. 3 URL resolution is a live-browser leg (new leg L297-5). (14) "
        "Westfall 1992 book p. 145 (L282-1) — full text readable via archive.org but the p. 145 passage was not "
        "locatable in OCR; a page-image/IIIF read remains a parent live-browser leg. (15) AN Niger / ONEP / Diffa "
        "print legs: Diffa CONFIRMED to hold Le Temps du Niger issues consultable in person; IRSH Niamey is a "
        "candidate in-person leg (NOT a confirmed holding). ANB Benin REPLIED 18 Nov (acknowledgement only) — do NOT "
        "re-send; a substantive reply may follow in weeks. (16) Daniel's 15 Nov MSU email still unanswered — do NOT "
        "contact MSU; MSU 7036 is now catalogue-confirmed (issues 1894-1955) as the route for Dec 1955 behind MEAE "
        "digitised (MEAE now closed for 1955). (17) NEW this run: L297-1 (Amistad/Tulane LTdN holding check) and "
        "L297-4 (sun.tsu.ru live-browser check) and L297-3 (Garms monograph watch, due 2027). (18) NEW this run: "
        "L297-5 (Gazety SSSR vol. 3 on Militera for the Krasny Altay holdings entry) and L297-6 (Hokkaido OPAC check "
        "for the 1959 Sibrevkom collection). (19) R-10 Op. 1 PDF full read (L280-2) — live-browser only. (20) R-834 "
        "Op. 8/11/12/13 1957 sections (L281-5) — live-browser portal leg only; the 28 May 1956 commission decision "
        "text does NOT close D.141 outright. (21) Altaiskaya pravda December 1956 sweep: DISPUTED completeness "
        "(see coordinator flag above); January 1957 complete except 8 blank pages; do NOT re-read. The AKUNB :81 PDF "
        "host now refuses connections, so the elib path is blocked until it returns. (22) TSU Dolgov verification "
        "(L294-1): no WorldCat or RNL record this run; TSU holding lead still unverified; NEW: sun.tsu.ru is the "
        "indexed host for TSU repository PDFs (vital.lib.tsu.ru DNS-dead in both tiers) — live-browser check is new "
        "leg L297-4.",
    ],
    "open_legs_mop298": open298,
}

with open(os.path.join(HF, "mop297-summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=1, ensure_ascii=False)

print("open legs mop298:", len(open298))
print("closed:", sorted(CLOSED))
print("folded:", summary["folded_legs_this_run"])
print("new legs:", [l["leg"] for l in new])
print("do_not_retry total:", total)
# sanity: every mop297 leg accounted for
worked = set(verdicts)
missing = set(legs296) - worked
print("unworked legs:", missing)
assert not missing, missing
# sanity: no duplicate leg ids in open298
ids = [l["leg"] for l in open298]
assert len(ids) == len(set(ids)), [x for x in ids if ids.count(x) > 1]
print("no duplicate leg ids; all 58 legs accounted for")
