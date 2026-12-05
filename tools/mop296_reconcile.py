#!/usr/bin/env python3
"""mop296_reconcile.py — build mop296-summary.json from the three pass findings
files plus the parent live-browser addendum. Read-only wrt db/ (writes only
hidden_files/mop296-summary.json). Run from the goal root."""
import json, os, textwrap

ROOT = os.path.expanduser("~/workspace/goals/mit-licensed-timezone-history-database")
HF = os.path.join(ROOT, "hidden_files")

def load(p):
    with open(os.path.join(HF, p), encoding="utf-8") as f:
        return json.load(f)

s295 = load("mop295-summary.json")
legs295 = {l["leg"]: dict(l) for l in s295["open_legs_mop296"]}

verdicts = {}  # leg -> (pass, status, oneliner)
for p in "ABC":
    d = load(f"mop296-{p}-findings.json")
    lg = d["legs"]
    items = lg.items() if isinstance(lg, dict) else [(x.get("leg"), x) for x in lg]
    for k, l in items:
        status = l.get("status") or l.get("verdict")
        if p == "A":
            f0 = (l.get("found") or [""])[0]
            one = " ".join(f0.split())[:280]
        elif p == "B":
            one = " ".join((l.get("summary") or "").split())[:280]
        else:
            one = " ".join((l.get("verdict_detail") or l.get("summary") or "").split())[:280]
        verdicts[k] = (p, status, one)

# Parent live-browser outcomes (browser-task:df8c9d78-97be-5920-8362-3fbd23650cc0,
# 2026-11-19 22:28-22:32 UTC) — override / supplement the pass verdicts.
parent = {
    "L295-5": ("parent", "closed",
        "CLOSED (parent live browser, firsthand): LIBRIS 2254090 holdings verified — "
        "'No 1258-1739 (1964-1966); Luckor, No 1-3023 (1966-1973); Luckor' (NAI Afr, 'Per Temps'). "
        "Both ranges are real, but 'Luckor' (gaps) after EACH range means the record does not prove "
        "May 1970 is held — consistent with NAI's 17 Nov reply (no Apr/May 1970 held). "
        "The LIBRIS-vs-NAI flag is reconciled at holdings grade; which issues are missing is unknown. "
        "No NAI re-email. Do not re-open without a changed condition."),
    "L293-3": ("parent", "closed",
        "CLOSED (parent live browser, firsthand; this leg was omitted from all three pass briefs and "
        "worked by the parent instead): RGO e-catalogue (elib.rgo.ru) searched — 'Шокальский' 31 results "
        "reviewed in full, none a 1925 booklet on zone time; 'поясное время' 0 results; "
        "'Шокальский 1925' 0 results. No 1925 Shokalsky booklet record exists in the RGO e-catalogue as "
        "searched. Caveat: physical holdings may simply not be in the e-catalogue."),
    "L293-4": ("parent", "closed",
        "CLOSED (parent live browser, firsthand): archive.org collection "
        "per_current-digest-of-the-russian-press does NOT resolve ('Item cannot be found', twice); "
        "site-wide search for CDSP 1957 returns 13 items (CIA Reading Room; years 1999/1997/1962/1961/1960/1958) "
        "and title+year:1957 returns 0 results. No 1957 Vol 9 issue found on archive.org. Caveat: the "
        "collection could exist under a different identifier."),
    "L295-2": ("parent", "record-only",
        "RECORD-ONLY (parent live browser): vital.lib.tsu.ru DNS-unresolvable in the live browser too "
        "(Chrome DNS_PROBE_STARTED, retried once, same error) — confirms the text-tier finding. No Dolgov "
        "search possible there. Next: find whether the repository moved to a new host/name."),
    "L295-6": ("parent", "advanced",
        "ADVANCED (partial, parent live browser): BU Africana Niger page loaded fully — 'Online Newspapers: "
        "Niger' lists exactly 5 items (Actu Niger, Liberation Niger, Niger Diaspora, A Niamey, Le Sahel), "
        "none Le Temps du Niger; BU route CLOSED-negative for LTdN. MSU MSS 555 half UNRESOLVED: two "
        "coordinator text-tier searches (2026-11-19 ~22:35 UTC) were noise (Univ. of Michigan Greek MSS; "
        "MSU LibGuides/On the Banks) — the 'MSS 555' identifier itself is unconfirmed and no MSU "
        "Archives record surfaced. Leg stays open, narrowed to the MSU MSS 555 identification."),
}
for k, v in parent.items():
    verdicts[k] = v

CLOSED = {"L269-4", "L293-1", "L295-5", "L293-3", "L293-4"}

# Renumbering: Pass A keeps L296-1..4; Pass B's L296-1 -> L296-5; Pass C's L296-1 -> L296-6, L296-2 -> L296-7.
def new_legs():
    a = load("mop296-A-findings.json")["proposed_new_legs"]
    b = load("mop296-B-findings.json")["proposed_new_legs"]
    c = load("mop296-C-findings.json")["proposed_new_legs"]
    out = []
    for l in a:
        out.append(dict(l))
    for l in b:
        nl = dict(l); nl["leg"] = "L296-5"
        nl["source"] = "NEW in mop-296 Pass B (L282-9); renumbered by coordinator from B's L296-1"
        out.append(nl)
    for i, l in enumerate(c):
        nl = dict(l)
        nl["leg"] = f"L296-{6+i}"
        nl["source"] = f"NEW in mop-296 Pass C; renumbered by coordinator from C's L296-{i+1}"
        out.append(nl)
    return out

new = new_legs()

open297 = []
for leg_id, leg in legs295.items():
    if leg_id in CLOSED:
        continue
    p, status, one = verdicts.get(leg_id, ("?", "unworked", "NOT WORKED THIS RUN — assignment gap"))
    stamp = {"A": "~22:23", "B": "~22:18", "C": "~22:26", "parent": "22:28-22:32"}.get(p, "?")
    extra = ""
    if leg_id == "L272-7":
        extra = (" NOTE: the RGO e-catalogue route for this leg is now exhausted (L293-3 closed firsthand "
                 "by the parent live browser this run — no 1925 booklet record in elib.rgo.ru).")
    leg["task"] = (leg["task"] + f"\nUPDATE (mop-296 Pass {p}, 2026-11-19 {stamp} UTC): "
                   f"{status.upper()} — {one}{extra}")
    open297.append(leg)
for l in new:
    open297.append(l)

# do_not_retry accounting
nA = len(load("mop296-A-findings.json").get("new_do_not_retry", []))
nB = len(load("mop296-B-findings.json").get("do_not_retry_new", []))
nC = len(load("mop296-C-findings.json").get("do_not_retry_new", []))
nCoord = 2  # coordinator MSU MSS 555 searches, in the parent addendum
total = 1110 + nA + nB + nC + nCoord

summary = {
    "mop": "mop-up-296",
    "date": "2026-11-19",
    "coordinator": ("research coordinator (three text-tier passes A/B/C + 1 parent live-browser session "
                    "browser-task:df8c9d78-97be-5920-8362-3fbd23650cc0 + Gmail check)"),
    "convergence": {
        "agree": True,
        "rows_total": 0,
        "summary": (
            "All three passes agree: zero city rows proposed; no pass produced readable evidence that would "
            "add, correct, or re-certify any city row. No pass disagreed with another on any finding. "
            "Headline advances: (1) Pass A — L269-4 CLOSED (Orion posts already read firsthand mop-294 Pass C; "
            "the 'still unread' note predated that read); L271-9 ADVANCED (KU ArchivesSpace 261079 confirmed "
            "firsthand as the 1987 'Altaiskii krai' guidebook, not the 1967 GAAK guide — the KU-identity question "
            "is closed). (2) Pass B — L293-1 CLOSED (parent-resolved: Tulane holds LTdN Jan 1973–Apr 1974 only); "
            "L282-9 ADVANCED (AN Niger current director M. Alasan Idris / Alhassane Idrissa, Dec 2024 session; "
            "supersedes Habou Boukari 2017 / ICA Hamadou Ali; no email surfaced, nothing sent). (3) Pass C — "
            "L295-1 ADVANCED (archive.org Monthly List mapped: Vol 9 Nos. 1/5/9 only; HathiTrust Record 102419446 "
            "Cornell full-view bound volumes v.9 pts 1–4 + v.10 pts 1–6 pinned firsthand); L295-7 ADVANCED (2002 "
            "GANO guide buyable 800/1080 rub, ISBN 5-7870-0064-1); L295-3 ADVANCED (GAAK enquiry draft written, "
            "sending is a parent decision); L280-4 ADVANCED (Diffa centre pinned: director Elhadj Mato Adamou, "
            "creation arrêté 17 Oct 2011, 5 agents; AN Niger ~1030-title periodicals collection confirmed as a "
            "second LTdN print holding via Lefebvre 2006). (4) Parent live browser — L295-5 CLOSED (LIBRIS 2254090 "
            "holdings verified firsthand: 'No 1258-1739 (1964-1966); Luckor, No 1-3023 (1966-1973); Luckor' — the "
            "'Luckor' gaps reconcile the LIBRIS line with NAI's 'no Apr/May 1970 held' reply; specific missing "
            "issues unknown); L293-3 CLOSED (RGO e-catalogue searched firsthand: 31 Shokalsky hits, none a 1925 "
            "booklet; 'поясное время' 0; 'Шокальский 1925' 0); L293-4 CLOSED (archive.org "
            "per_current-digest-of-the-russian-press does not resolve; no 1957 Vol 9 found); L295-2 confirmed "
            "DNS-dead in the live browser too; L295-6 advanced (BU Africana Niger page: 5 items, none LTdN — BU "
            "route closed-negative; MSU MSS 555 half unresolved, identifier unconfirmed). (5) Gmail: no new mail; "
            "ANB acknowledgement (18 Nov) only; Daniel's 15 Nov MSU email still unanswered; do NOT re-send. "
            "Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row "
            "stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still "
            "unencodable — no district-level witness."
        ),
    },
    "closed_legs_this_run": ["L269-4", "L293-1", "L295-5", "L293-3", "L293-4"],
    "folded_legs_this_run": [],
    "do_not_retry": [
        f"CARRIED FORWARD: 1110 entries from mop295-summary.json (mop-295 list: 1050 carried from mop-294 + "
        f"60 new in mop-295 findings files), carried forward in full by reference — NOT duplicated here. "
        f"New entries added this run: Pass A {nA}, Pass B {nB}, Pass C {nC} (in their findings files), "
        f"coordinator 2 (below). Running total {total}.",
        "NEW (mop-296 coordinator): Search phrasing 'MSU Libraries MSS 555 manuscript collection catalog' — "
        "noise (Univ. of Michigan Greek MSS catalogue, Beinecke MS 55, Home Depot MS-555 spec); no MSU Archives "
        "MSS 555 record. Do not repeat (L295-6). 2026-11-19 ~22:35 UTC.",
        "NEW (mop-296 coordinator): Search phrasing '\"MSS 555\" Michigan State University Libraries archives "
        "collection' — noise (MSU LibGuides genealogy/university-publications pages, On the Banks directories, "
        "HathiTrust Michigan catalogues); no MSS 555 record. The 'MSS 555' identifier itself is unconfirmed. "
        "Do not repeat (L295-6). 2026-11-19 ~22:35 UTC.",
    ],
    "notes": [
        "No db/ data files touched by any pass; the coordinator registers 0 new sources and amends 0 existing "
        "source notes (0 rows, cities.json untouched). Findings JSON (A/B/C) + this summary + parent addendum only, per hard rules.",
        "No Shanks/Doane/Gabriel/Le Corré/Wikipedia-text/ODbL data ingested as data. Wikipedia used as a research "
        "lead only. Pass verbatim quotes: short catalogue/metadata/service-page lines only, plus short excerpts of "
        "the KU ArchivesSpace record, RGO feed, metrics.tilda.ws GAPK note, archive.org/HathiTrust catalogue "
        "metadata, and the lesahel.org Diffa visit report.",
        f"Mop-295 do_not_retry list (1110 entries) carried forward in full by reference; {nA+nB+nC} new entries "
        f"added this run in the findings files (Pass A {nA}, Pass B {nB}, Pass C {nC}) + 2 coordinator entries "
        f"(above), running total {total}.",
        "Open legs carried forward: 58 entries for mop-297 (51 carried, 5 closed, 0 folded, 7 new: L296-1–L296-7). "
        "All 56 mop-296 legs were worked or recorded this run: Pass A worked 19 (1 advanced, 1 closed, 10 negative, "
        "7 record-only), Pass B worked 14 (1 advanced, 1 closed, 3 negative, 9 record-only), Pass C worked 22 "
        "(4 advanced, 6 negative, 12 record-only), parent live browser worked 5 (3 closed, 1 advanced-partial, "
        "1 record-only; L293-3 was unassigned to any pass). No leg was left unworked.",
        "Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays "
        "DISPUTED; French Sudan (1937-04-03, 1956-02-25].",
        "Coordinator exec-failure record: the runtime delivery records for this run show one exec call with exitCode 1 "
        "(subprocess.nonzero_exit) in Pass B; the exact failing command was NOT recorded in its findings file, so it "
        "cannot be named here. Pass B completed and wrote valid JSON; no db/ effect observed (findings only). Recorded "
        "here, not re-run. (Same pattern as mop-294/mop-295.)",
        "Renumbering note: all three passes independently proposed legs L296-1 (and Pass C also L296-2). The coordinator "
        "kept Pass A's numbers (L296-1–L296-4) and renumbered Pass B's to L296-5 and Pass C's to L296-6/L296-7; the "
        "original proposal numbers are recorded in each new leg's source field.",
        "Coordinator flag (new this run): L293-3 was omitted from all three pass briefs in the coordinator's split "
        "(56 legs, 55 assigned). Caught at reconciliation; the leg was worked by the parent live-browser session "
        "instead (RGO e-catalogue searched firsthand — closed negative). Next run's split must be diffed against the "
        "open-legs list before dispatch.",
        "Parent decisions pending (nothing purchased, nobody contacted, nothing sent): (1) DNAM enquiry (L284-1) — draft "
        "carried forward UNCHANGED in mop296-B-findings.json (l284_1_draft_email_refined): carton 1D/3-5 as third "
        "carton; to archives@archivesmali.gouv.ml re Kayes 1D cartons survival after the 13 May 2020 fire; needs "
        "approval to send. (2) Hokkaido SRC enquiry (L276-1) — draft carried forward UNCHANGED in "
        "mop296-C-findings.json (l276_1_draft_email_refined), still UNSENT; FLAG: the draft is addressed to "
        "src@slav.hokudai.ac.jp (verified mop-289, re-verified mop-293) instead of the old draft's "
        "slv@lib.hokudai.ac.jp / sogo@lib.hokudai.ac.jp — updating the addressee is the parent's call. (3) GAAK "
        "enquiry (L295-3) — NEW draft written this run in mop296-C-findings.json (l295_3_draft_enquiry, Russian text "
        "+ gloss, fond R-834 opisi / 1967 guide); sending is a parent decision. FLAG: Q3 (Op. 11 D.141) rationale "
        "was weakened by the Orion-blog reading of the 28 May 1956 decision. (4) ONEP Niamey enquiry (L282-8) — "
        "the Tulane check it was waiting on is now CLOSED (holdings Jan 1973–Apr 1974 only), so the ONEP escalation "
        "no longer waits on Tulane; contacts onep@intnet.ne (search grade) and alternate contact@lesahel.org + "
        "mobile +227 89 43 26 20; Diffa centre CONFIRMED to hold Le Temps du Niger issues consultable in person. "
        "Any enquiry is a parent decision. (5) AN Niger enquiry (L282-9) — NEW this run: director is M. Alasan Idris "
        "/ Alhassane Idrissa (Dec 2024 session; spelling varies); new leg L296-5 is the follow-through (find a current "
        "contact route, reconcile spelling); the dated 2013-directory address tanko_1968@yahoo.fr must NOT be used "
        "without parent approval; nothing sent. (6) CDSP No. 7 — $14/article or $41/whole issue on East View "
        "on-demand; No. 6 dated 20 Mar 1957; No. 7 now bounded by inference at ≈27 Mar 1957 (weekly cadence; "
        "Lituanus cites Vol IX No. 10 pp. 16–17 for a 28 Feb 1957 item); pp. 35–36 article still unidentified; "
        "new leg L295-8 (UIUC-affiliate read via East View) stands. NEW this run: archive.org CDSP 1957 route "
        "CLOSED at the per_current-digest-of-the-russian-press identifier (L293-4) — a different identifier is the "
        "only remaining archive.org angle. (7) alib.ru purchases: 1967 GAAK guide (920 rub); Bakulin-Blinov 1968 1st "
        "ed. (180 rub); Ezhegodnik knigi SSSR 1956 2nd-half copy (1390 rub); Sukhanova 1983 GANO guide (450 rub); "
        "NEW this run: 2002 GANO guide (800 rub BS-galaksi57 / 1080 rub BS-RadaVam, ISBN 5-7870-0064-1; new leg "
        "L296-7) — all parent-decision purchases. (8) OldNews Pro 7-day free trial (or MyHeritage Omni) for the JO "
        "Soudan 1956 / JO Niger Apr-May 1970 / JO Haut-Sénégal-Niger 1920s search test (L282-4); trial terms pinned. "
        "(9) East View on-demand Sovetskaya Sibir 1957 issue-count check (L283-9, blocked on login); UDB-REG ruled "
        "out for 1957. Hokkaido East View microfilm set (L276-1) is the stronger route for the Feb-Mar 1957 "
        "Sovetskaya Sibir read. (10) Letopis' subscription service at letopisi.dlibrary.org (L284-8); Harvard HOLLIS "
        "online route; UNC microfilm 1943-1984; HathiTrust 1957 run (search-only, text-tier-blocked). (11) BSB Gudok "
        "Digital Archive (L282-10) — digital route for the Mar 1957 Gudok read; UNC 1945-1988 microfilm leg stands. "
        "(12) IAOO (Omsk) SIF scan/reading-room request for the 1959 Sibrevkom collection (L284-5) — holding "
        "CONFIRMED; '1919' weight stays 5-to-1; nothing sent. (13) Hokkaido microform-page title-list check for "
        "Krasny Altay (L284-3) — text tier cannot open the page; parent live-browser check suggested; NEW this run: "
        "no Militera landing page surfaced; bukvica route still live-browser-only. (14) Westfall 1992 book p. 145 "
        "(L282-1) — full text readable via archive.org but the p. 145 passage was not locatable in OCR; a "
        "page-image/IIIF read remains a parent live-browser leg. (15) AN Niger / ONEP / Diffa print legs: Diffa "
        "CONFIRMED to hold Le Temps du Niger issues consultable in person; IRSH Niamey is a candidate in-person leg "
        "(NOT a confirmed holding). ANB Benin REPLIED 18 Nov (acknowledgement only) — do NOT re-send; a substantive "
        "reply may follow in weeks. (16) Daniel's 15 Nov MSU email still unanswered — do NOT contact MSU; MSU 7036 "
        "is now the SECOND route for Dec 1955 behind MEAE digitised (MEAE now closed for 1955). (17) NEW this run: "
        "L296-1 (GAPK 'Архивы Прикамья' portal, live browser) for the Zvezda 1 Mar 1957 firsthand-read route. "
        "(18) NEW this run: L296-4 (GPNTB resolver host check — resolver.gpntb.ru is a DIFFERENT host from the "
        "DNS-dead cat.gpntb.ru; do NOT re-probe cat.gpntb.ru). (19) NEW this run: L296-6 (HathiTrust live-browser "
        "Dolgov search in Monthly List v.9 pts 2–4, Record 102419446). (20) NEW this run: L296-2 (Vokhrysheva 1968 "
        "Altai bibliography, CiNii BA38585272) and L296-3 (DFG Barnaul 1953–1964 project contact lead — parent "
        "decision whether to contact). (21) R-10 Op. 1 PDF full read (L280-2) — live-browser only. (22) R-834 "
        "Op. 8/11/12/13 1957 sections (L281-5) — live-browser portal leg only; the 28 May 1956 commission decision "
        "text does NOT close D.141 outright. (23) Altaiskaya pravda December 1956 sweep: COMPLETE (25/25, mop-293); "
        "January 1957 complete except 8 blank pages; do NOT re-read. (24) TSU Dolgov verification (L294-1): no "
        "WorldCat or RNL record this run; TSU holding lead still unverified; vital.lib.tsu.ru confirmed DNS-dead in "
        "the live browser this run — the repository may have moved host/name.",
    ],
    "open_legs_mop297": open297,
}

with open(os.path.join(HF, "mop296-summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=1, ensure_ascii=False)

print("open legs mop297:", len(open297))
print("closed:", sorted(CLOSED))
print("new legs:", [l["leg"] for l in new])
print("do_not_retry total:", total)
# sanity: every mop296 leg accounted for
worked = set(verdicts)
missing = set(legs295) - worked
print("unworked legs:", missing)
assert not missing, missing
