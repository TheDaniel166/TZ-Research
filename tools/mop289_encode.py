#!/usr/bin/env python3
"""mop-up-289 encoder (parent merge).

0 rows, 0 new sources. This script:
- appends the parent live-browser UPDATE to L281-5 (narrowed to Op. 11 D.141)
  and L283-11 in hidden_files/mop289-summary.json, and moves L283-11 to
  closed_legs_this_run (answered);
- corrects the coordinator note (parent DID run live-browser + Gmail this run)
  and the do-not-retry totals (62 new entries in the file, total 764);
- adds parent transport do-not-retry entries;
- prepends the CHANGELOG 0.330.0 entry;
- appends the mop-up-289 completed entry to db/research_progress.json and
  clears the run lock.
Does NOT touch db/data/cities.json or db/sources/registry.json.
"""
import json, re, datetime

ROOT = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database"
SUMMARY = f"{ROOT}/hidden_files/mop289-summary.json"
CHANGELOG = f"{ROOT}/db/CHANGELOG.md"
PROGRESS = f"{ROOT}/db/research_progress.json"

s = json.load(open(SUMMARY))

PARENT_UPDATE_2815 = (
    "\nUPDATE (mop-289 parent live browser, 2026-11-19 01:22-01:41 UTC, "
    "browser-task:e53d9a40-9ccb-539e-b5a9-38f332deb6c1): altarchives.ru RENDERS — "
    "fond R-834 'Администрация Алтайского края, г. Барнаул' found "
    "(https://altarchives.ru/stocks/441810539; 23,437 dela, 16 opisi, 1931-2016). "
    "Op. 8 (399 dela, opis scanned, 47 images; cover 1949-1968), Op. 11 (1,136 dela), "
    "Op. 12 (438 dela), Op. 13 (476 dela) 1957 sections checked: title searches "
    "'время' = 0 and 'поясн' = 0 in every opis; no 1957 delo title concerns time "
    "reckoning (Op. 8 1957 dela are cadres/statistics/staffing/children's-commission "
    "material; Op. 13's two '1957' hits are personnel files). KEY FINDING: Op. 11 "
    "D.141 (14.01.1957-29.04.1957, 'Постановления Совета Министров СССР ... с № 25 "
    "по № 475', https://altarchives.ru/case/530000099) is the delo that would contain "
    "a 1 Mar 1957 USSR Council of Ministers decree, but it is NOT scanned and the "
    "portal gives no decree-level index — presence of the belt-time decree inside it "
    "can neither be confirmed nor ruled out from the portal. NEXT STEP (narrowed): "
    "read D.141 contents (scan request / reading room) or find the decree's number. "
    "Op. 12 1957 dela (D202-D216) are RSFSR-level implementation volumes, not the USSR "
    "decree itself. Individual dela are titles/dates only ('Дело отсканировано? нет'); "
    "only the opisi themselves are viewable as scans. 1967 GAAK guide NOT listed as "
    "digitised (portal 'Путеводители' page lists only the 2008 municipal-archives guide "
    "and the 2001 TsKhAF guide; 'Бородкин' search = nothing found). No login was needed "
    "for any of this; no paywall encountered (Pass C's 'login-gated' note refers to "
    "altarchives.ru/srv/login, which was not encountered during these checks)."
)

PARENT_UPDATE_28311 = (
    "\nUPDATE (mop-289 parent live browser, 2026-11-19 01:17-01:41 UTC, "
    "browser-task:e53d9a40-9ccb-539e-b5a9-38f332deb6c1): ANSWERED — altarchives.ru "
    "RENDERS in the live browser (01:18 UTC) after being DNS-dead in both tiers since "
    "mop-284: 'Архивы Алтайского края' portal with search box, krai map, 'ГОРОДА И "
    "РАЙОНЫ' list, News/Events (latest 8 Oct 2026). Fond R-834 opisi ARE listed "
    "(16 opisi; Op. 8 1949-1973, Op. 11 1938-2008, Op. 12 1938-1980, Op. 13 1936-2008); "
    "the 1957 sections of all four were searched/read (see L281-5 update for the full "
    "delo list) — no time-reckoning delo title; individual 1957 dela are NOT viewable "
    "online beyond titles/dates (not scanned); only the opisi themselves are viewable "
    "as scans. The 1967 guide is NOT listed as a digitised item. No login was needed; "
    "no paywall encountered. LEG CLOSED-ANSWERED; the R-834 1957 question continues as "
    "narrowed L281-5 (Op. 11 D.141)."
)

legs = {l["leg"]: l for l in s["open_legs_mop290"]}
assert "L281-5" in legs and "L283-11" in legs
legs["L281-5"]["task"] += PARENT_UPDATE_2815
legs["L283-11"]["task"] += PARENT_UPDATE_28311

closed = s["open_legs_mop290"].pop(
    next(i for i, l in enumerate(s["open_legs_mop290"]) if l["leg"] == "L283-11"))
s["closed_legs_this_run"].append({
    "leg": "L283-11",
    "outcome": "closed-answered (parent live browser)",
    "summary": closed["task"][-900:],
})
assert len(s["open_legs_mop290"]) == 46

# Parent transport do-not-retry entries (new this run).
parent_dnr = [
    "NEW (mop-289 parent, live browser 2026-11-19 01:17 UTC, browser-task:e53d9a40-9ccb-539e-b5a9-38f332deb6c1): poisk.ngonb.ru/flip236/periodika/sovsib/1957/119/ — DNS failure again (name_not_resolved, DNS_PROBE_STARTED), 1 attempt. 0 Sovetskaya Sibir issues read. Retry only when the host resolves (L272-3).",
    "NEW (mop-289 parent, live browser 2026-11-19 01:18 UTC): e-archive.nso.ru/ — DNS failure again (name_not_resolved), 1 attempt. No catalogue homepage rendered. Retry only when the host resolves (L272-6).",
    "NEW (mop-289 parent, live browser 2026-11-19 01:18 UTC): archportal.nso.ru/doc_arc — DNS failure again (name_not_resolved), 1 attempt. No portal rendered. Retry only when the host resolves (L283-10).",
    "NEW (mop-289 parent, live browser 2026-11-19 01:20 UTC): cfc.rusarchives.ru/CFC-search/ — connection timeout (ERR_TIMED_OUT); DNS apparently resolved but the host took too long to respond, 1 attempt. No search form rendered. Retry only when a changed condition (L272-6).",
    "NEW (mop-289 parent, live browser 2026-11-19 01:18-01:41 UTC): altarchives.ru NOW RESOLVES in the live browser — the DNS-dead entry for this host is LIFTED for live-browser work (portal rendered fully; fond R-834 found; Op. 8/11/12/13 1957 sections checked; see L281-5/L283-11 updates). Text-tier status untested this run. Portal search and opis scans worked WITHOUT login; altarchives.ru/srv/login exists but was not encountered. Do NOT re-probe irbis.akunb.altlib.ru viewer or :81 PDFs (mop-288 do-not-retry stands); do NOT re-probe online.infoteka.com expecting a public list; do NOT re-open perm-book.ru.",
    "NEW (mop-289 parent): Gmail check 2026-11-19 ~01:16 UTC — NO new mail. Only hit was the already-recorded ANB Benin acknowledgement (message 1a1ef333335e6c93, 18 Nov 15:07:40 UTC). No reply from ccodjo@gouv.bj separately; no NAI mail; no DNAM mail; no MSU mail; Daniel's 15 Nov MSU email still unanswered. No reply sent to the acknowledgement.",
]
s["do_not_retry"].extend(parent_dnr)

# Correct the coordinator's notes: parent DID run live-browser + Gmail; fix totals.
s["notes"] = [n for n in s["notes"]
              if not n.startswith("Coordinator note: this run had no parent")]
s["notes"].insert(2,
    "Mop-288 do_not_retry list (702 entries) carried forward in full by reference; "
    "62 new entries added this run in the findings files (Pass A 24, Pass B 17, "
    "Pass C 21) + 6 parent entries (5 transport/Gmail + 1 altarchives lift), running "
    "total 770. (Coordinator report said 61/763; the files carry 62 — file count used.)")
s["notes"] = [n for n in s["notes"]
              if not n.startswith("Mop-288 do_not_retry list (702 entries) carried forward")
              or n.startswith("Mop-288 do_not_retry list (702 entries) carried forward in full by reference; 62 new")]
# drop the old (wrong-count) do-not-retry note if still present
s["notes"] = [n for n in s["notes"] if "61 new entries" not in n]
s["notes"].append(
    "Parent correction: the coordinator's 'no parent live-browser session and no Gmail "
    "check' note was wrong — the parent DID run both (2 live-browser sessions, "
    "browser-task:e53d9a40-9ccb-539e-b5a9-38f332deb6c1, 01:17-01:41 UTC; Gmail check "
    "01:16 UTC, no new mail). L283-11 closed-answered by the parent this run; L281-5 "
    "narrowed to Op. 11 D.141. 46 open legs carried to mop-290 (47 - 1 closed).")
s["notes"] = [n for n in s["notes"]
              if not n.startswith("Open legs carried forward: 47 entries")]
s["notes"].insert(3,
    "Open legs carried forward: 46 entries for mop-290 (47 carried, 1 closed "
    "(L283-11, parent live browser), 0 folded, 0 new). 3 legs not worked this run and "
    "carried forward unchanged: L283-12 (perm-book.ru per-title page — closed-negative "
    "by mop-288 parent, not assigned), L284-6 (answered by mop-288 parent, not "
    "assigned), L284-9 (Dec 1956 sweep, IRBIS64+ viewer down, not assigned — parent "
    "leg). L269-12 was record-only as briefed (deprioritised).")
s["convergence"]["summary"] = (
    "All three passes agree: zero city rows proposed; no pass produced readable "
    "evidence that would add, correct, or re-certify any city row. No pass disagreed "
    "with another on any finding. Headline advances: (1) PARENT LIVE BROWSER — "
    "altarchives.ru renders again; fond R-834 found (23,437 dela, 16 opisi); Op. "
    "8/11/12/13 1957 sections checked, no time delo; Op. 11 D.141 (14.01-29.04.1957, "
    "SM USSR decrees No. 25-475) is the delo that would hold a 1 Mar 1957 USSR decree "
    "(not scanned, no decree-level index); 1967 GAAK guide not digitised on the portal. "
    "L283-11 closed-answered; L281-5 narrowed to D.141. Transport: NGONB, GANO "
    "e-catalogue, archportal DNS-dead again; TsFK timed out. (2) Pass A — Hokkaido "
    "Lensen bibliography does NOT give a sixth '1919' attestation (year OCR-damaged "
    "'191~'); weight stays 5-to-1; Harvard HOLLIS Letopis' route is browse-only "
    "(searching 'to be introduced later'). (3) Pass B — DNAM draft refined again "
    "(CRL 028.pdf read firsthand; carton 1D/3-5 added as third carton, still UNSENT); "
    "JO Haut-Sénégal-Niger predecessor question SETTLED at guide grade (decree 4 Dec "
    "1920, effective 1 Jan 1921); new MEAE digitised JO Niger route (1938-1949 only) "
    "plus NEW JORN publisher phone 20.72.39.30; new CDSP institutional-subscription "
    "route class; IRSH Niamey documentation centre is a candidate in-person leg only. "
    "(4) Pass C — Hokkaido SRC contact email FOUND: src@slav.hokudai.ac.jp (verified "
    "verbatim on SRC-domain pages); slv@lib.hokudai.ac.jp is not the SRC address. "
    "Draft still UNSENT. (5) Gmail: no new mail — no ANB/NAI/DNAM/MSU replies; Daniel's "
    "15 Nov MSU email still unanswered. Brackets unchanged: Dahomey (1955-07, 1955-12]; "
    "western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan "
    "(1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still unencodable — no "
    "district-level witness. 46 legs carried to mop-290.")

json.dump(s, open(SUMMARY, "w"), indent=1, ensure_ascii=False)

# CHANGELOG 0.330.0 at the top.
entry = """## [0.330.0] - 2026-11-18

Mop-up-289 (Rubtsovsk/Siberia + AOF open legs) via coordinator + 3 text-tier passes + 2 parent live-browser sessions + Gmail check, all primary/PD/facts-only. 832 cities (+0), 2198 sources (+0), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — R-834 FOND FOUND ON ALTARCHIVES.RU; HOKKAIDO SRC EMAIL FOUND; JO HAUT-SÉNÉGAL-NIGER PREDECESSOR SETTLED; DNAM DRAFT GAINS THIRD CARTON: (1) Parent live browser: altarchives.ru RENDERS again (DNS-dead since mop-284) — fond R-834 'Администрация Алтайского края' exists (23,437 dela, 16 opisi, 1931–2016); Op. 8/11/12/13 1957 sections checked — no delo title concerns time ('время'/'поясн' title searches = 0); Op. 11 D.141 (14.01–29.04.1957, SM USSR decrees № 25–475) is the delo that would hold a 1 Mar 1957 USSR decree, but it is not scanned and the portal gives no decree-level index, so the decree's presence there can neither be confirmed nor ruled out — next step is reading D.141 or finding the decree number; 1967 GAAK guide NOT listed as digitised on the portal (only the 2008 municipal-archives guide and the 2001 TsKhAF guide). L283-11 closed-answered; L281-5 narrowed to D.141. Transport: NGONB, GANO e-catalogue, archportal DNS-dead again (1 attempt each); TsFK timed out (DNS resolved). (2) Siberia passes: Hokkaido SRC contact email FOUND — src@slav.hokudai.ac.jp, verified verbatim on SRC-domain pages; slv@lib.hokudai.ac.jp is NOT the SRC address and should no longer be used; enquiry draft still UNSENT. Sibrevkom '1919' stays 5-to-1 (Hokkaido Lensen bibliography year OCR-damaged '191~', not a sixth attestation; no Hokkaido holding established). Harvard HOLLIS Letopis' route refined: RKP electronic collection is browse-only, searching 'to be introduced later' — the 2 Mar 1957 Gudok item needs browsing the 1957 volume's index. (3) AOF: DNAM draft refined again — CRL inventory 028.pdf read firsthand, carton 1D/3-5 ('Journaux officiels du Soudan français et de la Fédération du Mali, 1950—1959') is a third carton potentially holding Jan–Feb 1956; still UNSENT, parent decision. Predecessor question SETTLED at guide grade: ICJ Niger memorial, decree of 4 Dec 1920 reconstituted Soudan français from Haut-Sénégal et Niger effective 1 Jan 1921 — JO Haut-Sénégal-Niger IS the predecessor title; OldNews's 'established in 1931' is false. New digitised JO du Niger route verified firsthand (French Foreign Ministry digital library, 7 issues 1938–1949 only) + NEW JORN publisher phone 20.72.39.30. New CDSP route class: institutional CDSP Digital Archive subscriptions (Emory/Alberta/Duke/Vanderbilt/Harvard); pp. 35–36 article still unidentified. New candidate in-person leg: IRSH Niamey documentation centre (NOT a confirmed holding). (4) Gmail: no new mail; ANB acknowledgement only (already recorded); Daniel's 15 Nov MSU email still unanswered; do NOT re-send. Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still unencodable — no district-level witness. 46 open legs carried to mop-290. Findings: hidden_files/mop289-A/B/C-findings.json, mop289-summary.json, mop289-parent-addendum.json; encoder: tools/mop289_encode.py.

"""
text = open(CHANGELOG).read()
assert text.startswith("## [0.329.0]"), "CHANGELOG top unexpected"
open(CHANGELOG, "w").write(entry + text)

# research_progress.json: complete mop-up-289, clear lock.
p = json.load(open(PROGRESS))
assert p["current"] and p["current"]["id"] == "mop-up-289"
p["completed"].append({
    "id": "mop-up-289",
    "date": "2026-11-18",
    "summary": "Mop-up-289 (Rubtsovsk/Siberia + AOF open legs) via coordinator + 3 text-tier passes + 2 parent live-browser sessions + Gmail check, all primary/PD/facts-only. 832 cities (+0), 2198 sources (+0), 0 override rows. HEADLINE: altarchives.ru renders again — fond R-834 found (23,437 dela, 16 opisi); Op. 8/11/12/13 1957 sections checked, no time delo; Op. 11 D.141 (14.01-29.04.1957, SM USSR decrees No. 25-475) is the delo that would hold a 1 Mar 1957 USSR decree (not scanned, no decree-level index); L283-11 closed-answered, L281-5 narrowed to D.141; 1967 GAAK guide not digitised on the portal. Hokkaido SRC email FOUND: src@slav.hokudai.ac.jp (slv@lib.hokudai.ac.jp is not the SRC address); draft still UNSENT. Sibrevkom '1919' stays 5-to-1. HOLLIS Letopis' browse-only. DNAM draft refined again (carton 1D/3-5 added, still UNSENT). JO Haut-Sénégal-Niger predecessor SETTLED (decree 4 Dec 1920, eff. 1 Jan 1921). New MEAE digitised JO Niger route (1938-1949 only) + JORN phone 20.72.39.30. Gmail: no new mail; MSU email still unanswered. Brackets unchanged. 46 open legs carried to mop-290.",
})
p["current"] = None
p.pop("current_started_at", None)
p["updated"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
json.dump(p, open(PROGRESS, "w"), indent=1, ensure_ascii=False)
print("merge done: summary updated, CHANGELOG 0.330.0, progress mop-up-289 complete, lock cleared")
