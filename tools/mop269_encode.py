#!/usr/bin/env python3
"""mop269_encode.py — mop-up-269 (Rubtsovsk/Siberia open legs L269-1..14).

Parent live browser read the EBID flipbook at PAGE-IMAGE grade on all three
1919 nodes (Decree No.59 §5 appendix + Note to §5 verbatim; 24 Jun 1919
rules decree; postponement decree No.147, new node 349088) — confirming the
mop-264 reading exactly: the 5/6 note assigns ONLY the rivers to the 6th
belt; the Barnaul–Semipalatinsk railway is a boundary segment with no belt
assignment. No rows move. Pass A closed the Tomsk Railway assignment search
(negative) and verified both 1924 decrees' EBID nodes. Pass B read the BRE
Shokalsky entry in full (no commission mention) and retired the 2001-guide
paging leg. Pass C: Gornyak still untested; Dolgov 1956 imprint established.

0 data rows; 5 new registry sources (the five EBID nodes).
"""
import json, os, sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load(name):
    with open(os.path.join(DB, name), encoding="utf-8") as f:
        return json.load(f)

def dump(name, obj):
    with open(os.path.join(DB, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)
        f.write("\n")

reg = load("sources/registry.json")
cities = load("data/cities.json")
before_cities = sum(1 for c in cities.values() if isinstance(c, dict))
before_sources = len(reg)

LIC = "Public domain (official document of the RSFSR/USSR; EBID digitisation)"
ATTR = "Electronic Library of Historical Documents (EBID) / docs.historyrussia.org"

new_sources = {
    "src_ebid_decree59_1919": {
        "title": "Decree No.59 'On the introduction of time reckoning according to the international system of time zones' (SNK RSFSR, 8 Feb 1919; SU 1919 No.6 art.59) — EBID node 349000",
        "url": "https://docs.historyrussia.org/ru/nodes/349000",
        "license": LIC,
        "attribution": ATTR,
        "note": ("Read at PAGE-IMAGE grade by the parent live browser 2026-11-16 "
                 "(mop-up-269): 1943 reprint pp. 92-95 — preamble, §§1-4, §5 boundary "
                 "appendix verbatim in full, Note to §5 verbatim, §6, signatures; "
                 "published Izvestiya VTsIK No.37, 18 Feb 1919. Confirms the mop-264 "
                 "reading exactly: the 5/6 note assigns ONLY the rivers to the 6th "
                 "belt ('Vse oznachennye reki otnosyatsya k 6-mu poyasu'); the "
                 "Barnaul–Semipalatinsk railway is a boundary segment with no belt "
                 "assignment, and the 10-verst strip rule presupposes that assignment. "
                 "Corroborates rubtsovsk-ru V / barnaul-ru VI; no rows changed. "
                 "EBID full-text search (/ru/nodes/search) verified the node in mop-268 "
                 "at OCR grade; the text-tier page viewer failure does not reproduce "
                 "in the live browser."),
    },
    "src_ebid_decree_24jun1919": {
        "title": "Decree 'On the rules for bringing into force the decree on time reckoning according to the international system of time zones' (SNK RSFSR, 24 Jun 1919; SU 1919 No.28 art.314) — EBID node 349255",
        "url": "https://docs.historyrussia.org/ru/nodes/349255",
        "license": LIC,
        "attribution": ATTR,
        "note": ("Read at PAGE-IMAGE grade by the parent live browser 2026-11-16 "
                 "(mop-up-269): 1943 reprint p. 447 — trains and telegrams on Moscow "
                 "(2nd-belt) time only, from 1 Jul 1919; published Izvestiya VTsIK "
                 "No.138, 27 Jun 1919. Preamble cites SU No.6 art.59 and No.14 "
                 "art.147. No boundary or local-commission clause (those are Decree "
                 "No.59 ss.2/3 and the Note to §5). Corroborates the existing "
                 "encoding; no rows changed."),
    },
    "src_ebid_postponement_1919": {
        "title": "Decree No.147 'On the postponement of bringing into force the decree on time reckoning according to the international system of time zones' (SNK RSFSR, 29 Mar 1919; SU 1919 No.14 art.147) — EBID node 349088",
        "url": "https://docs.historyrussia.org/ru/nodes/349088",
        "license": LIC,
        "attribution": ATTR,
        "note": ("Read at PAGE-IMAGE grade by the parent live browser 2026-11-16 "
                 "(mop-up-269): 1943 reprint p. 207 — entry into force deferred to "
                 "1 Jul 1919; published Izvestiya VTsIK No.69, 30 Mar 1919. NOTE: "
                 "the reprint prints 'dekreta ot 14 fevralya' (decree of 14 February); "
                 "the decree itself is dated 8 February — quoted as printed. This is "
                 "the instrument behind the 1 Jul 1919 effective date (the 1 Apr 1919 "
                 "date printed in Decree No.59 was superseded). Node found via the "
                 "EBID search this run; no rows changed."),
    },
    "src_ebid_decree_17jan1924": {
        "title": "Decree 'On the introduction of time reckoning according to the international system of time zones' (SNK RSFSR, approved 17 Jan 1924) — EBID node 357821",
        "url": "https://docs.historyrussia.org/ru/nodes/357821",
        "license": LIC,
        "attribution": ATTR,
        "note": ("Node verified 2026-11-16 (mop-up-269 Pass A, EBID metadata + OCR): "
                 "published Izvestiya TsIK/VTsIK No.37, 14 Feb 1924; 1 May / 14-15 May "
                 "1924 implementation schedule read in OCR. Registry entry only; "
                 "no rows changed. Parent-verified node metadata 2026-11-16 "
                 "(browser.open)."),
    },
    "src_ebid_decree_15mar1924": {
        "title": "Decree 'On the introduction of time reckoning according to the international system of time zones' (SNK RSFSR, approved 15 Mar 1924; SU art.419) — EBID node 357955",
        "url": "https://docs.historyrussia.org/ru/nodes/357955",
        "license": LIC,
        "attribution": ATTR,
        "note": ("Node verified 2026-11-16 (mop-up-269 Pass A, EBID metadata + OCR): "
                 "published Izvestiya TsIK/VTsIK No.75, 1 Apr 1924; SU art.419. "
                 "DISCREPANCY (flagged, node metadata preferred): the contents OCR "
                 "excerpt seemed to associate art.419 with Izvestiya No.63, 16 Mar "
                 "1924. Registry entry only; no rows changed. Parent-verified node "
                 "metadata 2026-11-16 (browser.open)."),
    },
}

for sid, entry in new_sources.items():
    entry["id"] = sid
    reg[sid] = entry

dump("sources/registry.json", reg)

cities2 = load("data/cities.json")
after_cities = sum(1 for c in cities2.values() if isinstance(c, dict))
print("cities before/after:", before_cities, after_cities)
print("sources before/after:", before_sources, len(reg))
assert after_cities == before_cities, "CITY COUNT CHANGED"
assert before_cities == 832, "unexpected city count"

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile)
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry
entry = """## [0.310.0] - 2026-11-16

Mop-up-269 (Rubtsovsk/Siberia open legs L269-1..14 + carried L267-1/L267-2) via coordinator + 3 text-tier passes + 1 parent live-browser session (21 min), all primary/PD/facts-only. 832 cities (+0), 2104 sources (+5), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — DECREE No.59 READ AT PAGE-IMAGE GRADE, NO ROWS: (1) Parent live browser read the EBID flipbook at page-image grade on all three 1919 nodes (the text-tier viewer failure does not reproduce in the live browser): node 349000, Decree No.59 (1943 reprint pp. 92-95) — §5 boundary appendix verbatim in full, Note to §5 verbatim, §§1-4, 6 and signatures; node 349255, 24 Jun 1919 rules decree (p. 447) — trains + telegrams on Moscow (2nd-belt) time from 1 Jul 1919; node 349088, postponement decree No.147 (29 Mar 1919, SU No.14 art.147, p. 207) — entry deferred to 1 Jul 1919 (reprint prints 'decree of 14 February', quoted as printed; the decree itself is 8 Feb). Confirms the mop-264 reading exactly: the 5/6 note assigns ONLY the rivers to the 6th belt; the Barnaul–Semipalatinsk railway is a boundary segment with no belt assignment, and the 10-verst strip rule presupposes that assignment — so the Rubtsovsk V reading is unchanged (probable) and no rows move. (2) Pass A CLOSED L269-2(a): no source assigns the Tomsk Railway (or its Rubtsovsk section) to a belt — EBID SU-1919 search (171 tokenised hits, zero 'Tomskaya') + Russian web searches, negative; the railway nuance is closed. Shokalsky 1925 booklet: absent from HathiTrust (title-specific negative) and archive.org (0 hits); Google Books 429-blocked, not a negative — print/reading-room leg only. Pass A also verified both 1924 decrees' EBID nodes (357821 = 17 Jan 1924, Izvestiya No.37, 14 Feb 1924; 357955 = 15 Mar 1924, Izvestiya No.75, 1 Apr 1924, SU art.419) and re-attempted the Vestnik search — EBID holds SU volumes citing Vestnik, not the journal; new hypothesis (flagged): Vestnik 1924 No.4 art.132 cites the 15 Mar decree, so No.1 art.10 may be the 17 Jan decree. All five EBID nodes registered as sources (+5). (3) Pass B: BRE Shokalsky entry read in full (old.bigenc.ru PDF) — NO time-commission / 1919-decree / time-zone mention (completed-negative); also resolves the Andreeva-initial discrepancy (BRE cites 'Andreeva E. V.', 1956 2nd ed. — pl.wiki's 'Andreeva V.' is wrong). Kraiispolkom main fond NOT found, with a premise correction: the 2001 TsKhAF guide (r-695) is the Department of Special Documentation guide and cannot be paged past p. 1 in the text tier — the 'page pp. 3-18' leg is RETIRED; the main fond most likely lives in the print-only 1967 GAAK guide (r-696) / 1984 supplement (r-696.1); f. 1041 (kraiispolkom decisions 1965-67) is a new lead but a subordinate body. Biografika still unretrieved (no URL ever surfaced). GAAK f. R-10 opisi not online; op. 1 confirmed in use in published literature (Celiščeva 2022 cites F.R-10 Op.1 D.298) — reading-room/order route. (4) Pass C: Gornyak still UNTESTED in the text tier — no textual pre-1957 boundary list anywhere; Dolgov 1956 full imprint established from two sources (IANA tz thread + Eggert 2018; tzdata europe comment; RSGU syllabus): 'Poyasnoe vremya i novye granitsy chasovykh poyasov', comp. P.N. Dolgov, ed. G.D. Burdun, Moscow 1956 — framing correction: it publishes the NEW boundaries, so the Dolgov test is a change-list test only (Loktevsky district present = V before 1957, refuting the hypothesis; absent = weak support for already-VI). New print lead: Sovetskaya Rossiya, 1 Mar 1957, 'S 1 marta 1957 goda: Novye granitsy chasovykh poyasov' (lead grade only). Pamyati/Shokalskaya/Andreeva: new repository probes (NEB, Runivers, prlib.ru, GPNTB elib) all negative — print-only stands; side find: Shokalsky manuscript fond (2 units, 1924/1939) at RNL. 1924 gubispolkom resolution: no citation/date/number outside the Krasny Altay run in any angle. (5) Parent live browser: Krasny Altay L267-1 STILL BLOCKED — :81 file server ERR_CONNECTION_REFUSED on retry (13:15-13:36 UTC); CORRECTION to mop-267: the 1924 PDFs are NOT absent from the catalogue — the elib list (elib.altlib.ru/arkhiv-gazet/22-krasnyj-altaj/249-krasnyj-altaj-1924) lists Nos. 94-99 with PDF links on the dead :81 host (No.94 24 Apr … No.99 3 May 1924); retry only when :81 returns. AKUNB Periodika DB (L269-3): NEGATIVE for 1957 rayon items — no Loktevsky/Lokot title in 60 titles; Aleysk ('Mayak truda'), Shipunovo ('Stepnaya nov'), Pospelikha ('Novyy put') titles cover recent years only; full-text searches ('poyasnoe vremya', 'perevod chasov', 'kraiispolkom') yield only 2022/2025 false positives. Altaiskaya pravda Mar 1957 Nos. 53-76 (full run Nos. 1-306 listed) UNREADABLE — same :81 block. Orion blog (L269-4): BLOCKED — astro.uni-altai.ru does not resolve (DNS failure in the live browser too). Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Findings: hidden_files/mop269-A/B/C-findings.json, mop269-summary.json; encoder: tools/mop269_encode.py.

"""

with open(os.path.join(DB, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.310.0 prepended")
