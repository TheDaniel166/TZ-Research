"""Mop-up-205 encoder (2026-11-08): t9b-m4 remainder — Tangier GMT
(FO 413 vols 87/88, FO-index babel legs), Morocco 1939-40 dahirs
(BO 1402-bis / 1412 / 1426, SGG live reads), Egypt 1984 laweg.net
leg, Sudan 352/2017 non-text routes.

Coordinator + 3 research passes (text) + 4 live-browser legs run by
the parent (laweg.net, BNE Hemeroteca, HathiTrust FO-index,
SGG dahir texts).

RESULT: 2 new rows on casablanca-ma (1940-02-25 correction pair);
810 cities (+0); sources 1736 -> 1739 (+3 SGG BO sources); registry
note appends x5; city note appends x4 (tangier-ma city note,
casablanca-ma NEW city note, cairo-eg 1983-07-11, khartoum-sd
2017-10-31); validate 13/13; 0 merged-chain breaks.

HEADLINE -- MOROCCO 1940-02-25 CORRECTED +2h: the Dahir du 16 fevrier
1940 (BO n.1426, masthead 23 Feb 1940 — resolving the 22 vs 23 Feb
dispute in favour of 23 Feb) orders the re-advance "dans la nuit du
24 au 25 fevrier, a 2 heures du matin" — 02:00 local GMT, i.e.
1940-02-25T02:00:00Z. The seed's 1940-02-25T00:00:00Z was a tzdata
00:00 guess, 2h early. Encoded: no-op at 1940-02-25T00:00:00Z
(0 -> 0) + correction at 1940-02-25T02:00:00Z (0 -> +3600), both
certain, kind dst, src_ma_bo_1940_1426.

HEADLINE -- 1939 SEED INSTANTS CONFIRMED EXACT (no rows): Dahir du
9 septembre 1939 (BO 1402-bis, masthead 10 Sep 1939): advance "dans
la nuit du 11 au 12 septembre, a zero heure" — midnight local GMT =
1939-09-12T00:00:00Z, seed exact. Dahir du 11 novembre 1939 (BO
1412, masthead 17 Nov 1939): reversion "dans la nuit du 18 au 19
novembre 1939, a vingt-quatre heures" — 24:00 on 18 Nov in the
advanced (+1) time then in force = 1939-11-18T23:00:00Z, seed exact.
(Note: Pass B's conditional row #2 proposed 1939-11-18T23:00:00Z as
a NEW row — that would DUPLICATE the seed row at the same instant;
correctly NOT encoded. The browser leg's "confirms the seed instant"
is right: tzdata's rule wall-time 00:00 on 19 Nov at +1 already
converts to 23:00Z on 18 Nov.) BO 1411 (10 Nov 1939) checked: full
sommaire read, no 'heure' text. Scope: French zone only. All three
operative articles read verbatim from SGG page images (scans, no
text layer; enlarged crops).

HEADLINE -- EGYPT 51 vs 54/1982 RESOLVED (live-browser leg,
2026-11-08 13:14-13:20 UTC): Law 51/1982 IS the DST law ("قانون رقم
51 لسنة 1982 فى شأن تقرير نظام للتوقيت الصيفى", ItemID 65712,
"اعتبارا من أول مايو حتى آخر سبتمبر من كل عام..."); Law 54/1982 is
the FY 82/1983 state budget law (ItemID 65714) — any DST citation
of 54/1982 is wrong. 1984 Ramadan-break instrument NOT found on
laweg.net (exhaustive Arabic phrase searches; DST chain indexed is
108/1957, 51/1982, 4/1985, 141/1988, 14/1995, 35/2014, DL 24/2015,
62/2016). laweg full-text viewer BROKEN site-wide (ViewActivePages
links redirect to the law-office page) — no gazette issue/date or
verbatim text obtainable there. Ramadan 1404 AH bracket CORRECTED to
31 May-29 June 1984 (Eid 30 June; 29 days = 696 hours exactly).
New lead: IDE-JETRO holds al-Jaridah al-rasmiyah 1958-2014 in print
(CiNii AA12745830; 1984 coverage unconfirmed).

HEADLINE -- FO 413 IN-WINDOW COVERAGE CLOSED EXCEPT PART 67: vols 87
(Pt 77, 1939-40) and 88 (Pt 78, 1941) searched negative on all eight
terms (heure, GMT, Greenwich, temps, time, summer, daylight,
clock). The single 'Greenwich mean time' hit in vol. 88 is a
near-miss: an event timestamp (Italian submarines escaping Tangier,
night of 12-13 Dec 1940), not a legal-time standard. Part 67
re-confirmed genuinely absent from the archive.org item. FO 403
piece numbers still unknown; search space bounded to FO 403/1-482;
AM Digital contents CSV is a dead link (404).

HEADLINE -- FO-INDEX BABEL LEGS (live browser, 2026-11-08
13:14-13:29 UTC): 1928 pts 1-4, 1929 pts 1-3, 1930 pts 1-4
full-text searched — NO Tangier/Morocco time entry anywhere; the
TIME (Summer Time) entries cover only Belgium/France/Germany/
Netherlands/US/Argentina/Portugal. CORRECTIONS: the mdp.39015074868240
item ID is a dead 404 — working links are the umn.31951d021546xx
volumes via catalog record 102205611. 1929 pt.4 was OUT OF SCOPE and
is still unchecked (holds the 1929 Tangier main entry + TIME entry)
— follow-up for the next run.

HEADLINE -- BNE HEMEROTECA BLOCKED: Turnstile/human-verification at
the entry page (2026-11-08 13:14-13:15 UTC); no catalogue info
obtained. 1924 BOZP no. 12 STILL UNPINNED. Do NOT retry next run
without a gap; AECID on-site/scan route (needs Daniel's approval)
remains the concrete path.

HEADLINE -- SUDAN 352/2017: honest negative, no new anchor (LCCN
2004204786 still 403; no new WorldCat record; Berkeley lawcat
unchanged, latest issue No. 1412, 5 Jan 1987; Durham/Yale guides
checked, no 2017 holding). Online text research exhausted; remaining
routes all non-text.

ENCODING:
- Registry: +3 sources (SGG BO 1402-bis, BO 1412, BO 1426).
  NOT re-registered: laweg (src_laweg_net_legislation_search exists —
  note append instead); HathiTrust FO-index
  (src_hathitrust_fo_index_102205611 exists — note append instead).
- Registry note appends: tna-fo403-series, src_morocco1918_bo290,
  src_hathitrust_fo_index_102205611, src_laweg_net_legislation_search,
  src_archive_org_fo413_morocco.
- City note appends: tangier-ma city note; casablanca-ma NEW city
  note; cairo-eg 1983-07-11; khartoum-sd 2017-10-31.
- Coordinator-summary staleness (recorded in the parent addendum,
  not in the db): the summary says "No live-browser legs were run
  this chunk" — the parent ran 4 in parallel with the text passes
  (laweg, BNE, HathiTrust, SGG); Pass C's "laweg leg fully
  specified" is superseded by the executed leg. Also the summary's
  mop205-summary.json arrived truncated by one closing brace; the
  parent repaired it by appending the missing '}' (findings file
  only, no db data).
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, "data/cities.json")
reg_p = os.path.join(DB, "sources/registry.json")
zones_p = os.path.join(DB, "data/zones.json")

cities = json.load(open(cities_p, encoding="utf-8"))
reg = json.load(open(reg_p, encoding="utf-8"))
zones = json.load(open(zones_p, encoding="utf-8"))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
n_over_before = sum(len(v.get("overrides", [])) for k, v in cities.items()
                    if k != "_note")
assert n_keys_before == 811, n_keys_before
assert n_cities_before == 810, n_cities_before
assert n_reg_before == 1736, n_reg_before
assert n_over_before == 5599, n_over_before
print("pre-run: keys %d cities %d sources %d overrides %d"
      % (n_keys_before, n_cities_before, n_reg_before, n_over_before))

# ================= Registry: 3 new sources (SGG BO PDFs) =================
NEW_SOURCES = {
    "src_ma_bo_1939_1402bis": {
        "id": "src_ma_bo_1939_1402bis",
        "title": "Bulletin Officiel du Protectorat français au Maroc, n° 1402-bis, 10 septembre 1939 — Dahir du 9 septembre 1939 (24 rejeb 1358) établissant une heure spéciale dans la zone française",
        "url": "https://www.sgg.gov.ma/BO/bo_fr/1939/bo_1402-bis_fr.pdf",
        "license": "Public domain — official government gazette published 1939; a dahir is an edict of government.",
        "attribution": "Secrétariat Général du Gouvernement (Morocco)",
        "note": (
            "Primary: operative article read verbatim from the SGG "
            "page images (scan, no text layer; enlarged crops, "
            "2026-11-08). Article unique: legal time advanced 60 "
            "minutes from 12 September 1939 (27 rejeb 1358); 'Ce "
            "changement sera effectué dans la nuit du 11 au 12 "
            "septembre, à zéro heure.' Midnight local GMT = "
            "1939-09-12T00:00:00Z — confirms the seed instant "
            "exactly, no correction row. SGG BO list gives this "
            "issue's date as 1939-09-09 but the PDF masthead reads "
            "10 septembre 1939; the dahir itself is dated 9 Sep "
            "1939. BO 1402 (14 Sep 1939) searched negative — the "
            "dahir is in the bis supplement only (sommaire entry at "
            "the foot of p. 1, BO p. 1425, PDF p. 17 of 20). Scope: "
            "French zone only."
        ),
    },
    "src_ma_bo_1939_1412": {
        "id": "src_ma_bo_1939_1412",
        "title": "Bulletin Officiel du Protectorat français au Maroc, n° 1412, 17 novembre 1939 — Dahir du 11 novembre 1939 (28 ramadan 1358) fixant la date du rétablissement de l'heure normale",
        "url": "https://www.sgg.gov.ma/BO/bo_fr/1939/BO_1412_Fr.pdf",
        "license": "Public domain — official government gazette published 1939; a dahir is an edict of government.",
        "attribution": "Secrétariat Général du Gouvernement (Morocco)",
        "note": (
            "Primary: operative article read verbatim from the SGG "
            "page images (scan, no text layer; enlarged crops, "
            "2026-11-08). Article unique: legal time 'sera "
            "rétablie dans la nuit du 18 au 19 novembre 1939, à "
            "vingt-quatre heures' — 24:00 on 18 Nov in the advanced "
            "(+1) time then in force = 1939-11-18T23:00:00Z, "
            "confirming the seed instant exactly, no correction row. "
            "Simultaneously abrogates the 9 Sep 1939 dahir "
            "(independently confirming that dahir's date/title). "
            "BO p. 1712 (PDF p. 4 of 18). BO 1411 (10 Nov 1939) "
            "checked this run: full sommaire read, no 'heure' text. "
            "Scope: French zone only."
        ),
    },
    "src_ma_bo_1940_1426": {
        "id": "src_ma_bo_1940_1426",
        "title": "Bulletin Officiel du Protectorat français au Maroc, n° 1426, 23 février 1940 — Dahir du 16 février 1940 (7 moharrem 1359) établissant une heure spéciale dans la zone française",
        "url": "https://www.sgg.gov.ma/BO/bo_fr/1940/BO_1426_Fr.pdf",
        "license": "Public domain — official government gazette published 1940; a dahir is an edict of government.",
        "attribution": "Secrétariat Général du Gouvernement (Morocco)",
        "note": (
            "Primary: operative article read verbatim from the SGG "
            "page images (scan, no text layer; enlarged crops, "
            "2026-11-08). Article unique: legal time advanced 60 "
            "minutes from 25 February 1940 (16 moharrem 1359); 'Ce "
            "changement sera effectué dans la nuit du 24 au 25 "
            "février, à 2 heures du matin.' 02:00 local GMT = "
            "1940-02-25T02:00:00Z — the seed's 1940-02-25T00:00:00Z "
            "was a tzdata 00:00 guess, 2h early; corrected on "
            "casablanca-ma (no-op at 00:00Z + correction at 02:00Z, "
            "certain). Masthead confirmed from the PDF itself: "
            "'Nº 1426 — 23 février 1940', resolving the 22 vs 23 Feb "
            "dispute in favour of 23 February. BO p. 214 (PDF p. 6 "
            "of 12). This is a re-ADVANCE, not a reversion. Scope: "
            "French zone only."
        ),
    },
}
for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    assert sid.replace("_", "").replace("-", "").isalnum() and sid == sid.lower(), sid
    reg[sid] = entry

# ================= Registry note appends =================
def _upgrade(sid, marker, text):
    e = reg[sid]
    assert marker not in e.get("note", ""), sid
    e["note"] = e.get("note", "") + text

_upgrade("tna-fo403-series", "Mop-up-205", (
    " Mop-up-205 Pass A (2026-11-08): search space now bounded to"
    " FO 403/1-482 (AM Digital introduction, cn mirror, read"
    " firsthand 2026-11-08); the AM Digital 'downloadable list of"
    " all documents' CSV is a dead link (HTTP 404, 2026-11-08)."
    " Piece numbers for the Morocco 1919-1920 (Parts IV/V) and"
    " 1942-1946 print still unknown — needs a live-browser TNA"
    " catalogue leg or Kew enquiry (single most concrete remaining"
    " FO gap)."
))

_upgrade("src_morocco1918_bo290", "Mop-up-205", (
    " Mop-up-205 (2026-11-08): BO 1402 (14 Sep 1939) searched"
    " negative for the 9 Sep 1939 time dahir (Gazettes.Africa PDF,"
    " 1401 OCR lines: 'heure' 1 incidental hit, 'soixante' 0,"
    " '12 septembre' 0) — the dahir is in BO 1402-bis (10 Sep 1939),"
    " read verbatim this run via the SGG live-browser leg"
    " (src_ma_bo_1939_1402bis). The 1939-40 dahir trio is now fully"
    " primary-read: BO 1402-bis (9 Sep 1939 advance, midnight), BO"
    " 1412 (11 Nov 1939 reversion, 24:00 on 18 Nov), BO 1426 (16 Feb"
    " 1940 re-advance, 02:00). The 1939 seed instants are confirmed"
    " exact; only the 1940-02-25 instant needed correction (+2h, on"
    " casablanca-ma, src_ma_bo_1940_1426)."
))

_upgrade("src_hathitrust_fo_index_102205611", "Mop-up-205", (
    " Mop-up-205 browser leg 2 (live browser, 2026-11-08 13:14-13:29"
    " UTC): 1928 pts 1-4, 1929 pts 1-3, 1930 pts 1-4 full-text"
    " searched — NO Tangier/Morocco time entry anywhere (no 'Time'"
    " subentry under any Morocco or Tangier main entry; the TIME"
    " (Summer Time) entries at 1928 pt.4 p. 1751 and 1930 pt.4"
    " p. 1755 cover only Belgium/France/Germany/Netherlands/US/"
    " Argentina/Portugal). CORRECTION: the mdp.39015074868240 item"
    " ID is a dead 404 — working links are the umn.31951d021546xx"
    " volumes via this catalog record. 1929 pt.4 was OUT OF SCOPE"
    " and is still unchecked (holds the 1929 Tangier main entry +"
    " TIME entry) — follow-up for the next run. Method limit: OCR"
    " full-text search + entry-page snippets, not a page-by-page"
    " visual read."
))

_upgrade("src_laweg_net_legislation_search", "Mop-up-205", (
    " Mop-up-205 browser leg 1 (live browser, 2026-11-08 13:14-13:20"
    " UTC): 51 vs 54/1982 RESOLVED — Law 51/1982 IS the DST law"
    " (ItemID 65712; 'قانون رقم 51 لسنة 1982 فى شأن تقرير نظام"
    " للتوقيت الصيفى'; snippet: 'اعتبارا من أول مايو حتى آخر سبتمبر"
    " من كل عام...'); Law 54/1982 is the FY 82/1983 state budget law"
    " (ItemID 65714) — any DST citation of 54/1982 is wrong."
    " 1984 Ramadan-break instrument NOT found on laweg.net"
    " (exhaustive Arabic phrase searches; DST chain indexed: Law"
    " 108/1957, 51/1982, 4/1985, 141/1988, 14/1995, 35/2014,"
    " decree-law 24/2015, 62/2016). Full-text viewer BROKEN"
    " site-wide: ViewActivePages links redirect to the law-office"
    " page on every attempt — no gazette issue/date or verbatim text"
    " obtainable from laweg.net. Ramadan 1404 AH bracket CORRECTED"
    " to 31 May-29 June 1984 (Eid 30 June; 29 days = 696 hours)."
    " New lead: IDE-JETRO holds al-Jaridah al-rasmiyah 1958-2014 in"
    " print (CiNii AA12745830; 1984 coverage unconfirmed)."
))

_upgrade("src_archive_org_fo413_morocco", "Mop-up-205", (
    " Mop-up-205 Pass A (2026-11-08): FO 413 in-window coverage now"
    " COMPLETE except Part 67 — vols 87 (Pt 77, 1939-40, 11,020"
    " lines) and 88 (Pt 78, 1941, 5,842 lines) searched on all eight"
    " terms (heure, GMT, Greenwich, temps, time, summer, daylight,"
    " clock), both NEGATIVE for Tangier legal time. The single"
    " 'Greenwich mean time' hit in vol. 88 is a near-miss: an event"
    " timestamp (Italian submarines escaping Tangier, night of 12-13"
    " Dec 1940), not a legal-time standard. Part 67 re-confirmed"
    " genuinely absent from the archive.org item. The Tangier GMT"
    " window now rests on FO 403 (1919-20, 1942-46), the FO-index"
    " babel legs, and the SGG/BNRM route (Tanger edition BNRM"
    " physical-only)."
))

# ================= City rows: casablanca-ma Feb 1940 pair =================
cb = cities["casablanca-ma"]
assert len(cb["overrides"]) == 6, len(cb["overrides"])
assert "note" not in cb, "casablanca-ma already has a note field"

NEW_ROWS = [
    {
        "at_utc": "1940-02-25T00:00:00Z",
        "offset_before_s": 0,
        "offset_after_s": 0,
        "abbr_before": "+00",
        "abbr_after": "+00",
        "kind": "dst",
        "source": "src_ma_bo_1940_1426",
        "certainty": "certain",
        "note": (
            "No-op cancelling the seed's Africa/Casablanca"
            " 1940-02-25T00:00:00Z advance row: the Dahir du 16"
            " fevrier 1940 (BO n.1426, masthead 23 Feb 1940) orders"
            " the re-advance 'dans la nuit du 24 au 25 fevrier, a 2"
            " heures du matin' — 02:00 local GMT, not midnight. The"
            " seed's 00:00Z instant was a tzdata 00:00 guess, 2h"
            " early; the real advance is the correction row at"
            " 1940-02-25T02:00:00Z. Mop-up-205 (SGG live-browser"
            " leg, 2026-11-08 13:23-13:31 UTC; operative article read"
            " verbatim from the SGG page images)."
        ),
    },
    {
        "at_utc": "1940-02-25T02:00:00Z",
        "offset_before_s": 0,
        "offset_after_s": 3600,
        "abbr_before": "+00",
        "abbr_after": "+01",
        "kind": "dst",
        "source": "src_ma_bo_1940_1426",
        "certainty": "certain",
        "note": (
            "Correction of the seed's 1940-02-25T00:00:00Z advance"
            " (cancelled by the no-op at 00:00Z): Dahir du 16"
            " fevrier 1940 (7 moharrem 1359), 'etablissant une heure"
            " speciale dans la zone francaise de l'Empire cherifien',"
            " BO n.1426, 23 fevrier 1940, BO p. 214 (Article unique):"
            " legal time 'sera avancee de soixante minutes a partir"
            " du 25 fevrier 1940 (16 moharrem 1359), et jusqu'a ce"
            " qu'il en soit autrement ordonne. Ce changement sera"
            " effectue dans la nuit du 24 au 25 fevrier, a 2 heures"
            " du matin.' 02:00 local (GMT, the time then in force) ="
            " 1940-02-25T02:00:00Z. This is a re-ADVANCE, not a"
            " reversion. Masthead confirmed from the PDF itself"
            " ('Nº 1426 — 23 fevrier 1940'), resolving the 22 vs 23"
            " Feb dispute in favour of 23 February. Scope: French"
            " zone only. Mop-up-205 (SGG live-browser leg,"
            " 2026-11-08 13:23-13:31 UTC)."
        ),
    },
]
for r in NEW_ROWS:
    assert r["at_utc"] not in [o["at_utc"] for o in cb["overrides"]], r["at_utc"]
cb["overrides"].extend(NEW_ROWS)
cb["overrides"].sort(key=lambda o: o["at_utc"])

# --- casablanca-ma: NEW city-level note (1939-40 verification) ---
cb["note"] = (
    "Mop-up-205 (2026-11-08): the 1939-40 French-zone dahir trio is"
    " now fully primary-read from SGG page images (live browser,"
    " 13:23-13:31 UTC; scans, no text layer; enlarged crops)."
    " 1939-09-12 CONFIRMED EXACT (no row): Dahir du 9 septembre"
    " 1939, BO 1402-bis (masthead 10 Sep 1939) — advance 'dans la"
    " nuit du 11 au 12 septembre, a zero heure'; midnight local GMT"
    " = 1939-09-12T00:00:00Z, the seed instant. 1939-11-19 CONFIRMED"
    " EXACT (no row): Dahir du 11 novembre 1939, BO 1412 (masthead"
    " 17 Nov 1939) — reversion 'dans la nuit du 18 au 19 novembre"
    " 1939, a vingt-quatre heures'; 24:00 on 18 Nov in the advanced"
    " (+1) time then in force = 1939-11-18T23:00:00Z, the seed"
    " instant. (Pass B's conditional row #2 proposing"
    " 1939-11-18T23:00:00Z as a new row would have DUPLICATED the"
    " seed row — correctly not encoded.) 1940-02-25 CORRECTED +2h:"
    " Dahir du 16 fevrier 1940, BO 1426 (masthead 23 Feb 1940) —"
    " re-advance at 02:00 local, not midnight; no-op at"
    " 1940-02-25T00:00:00Z + correction at 1940-02-25T02:00:00Z,"
    " both certain (src_ma_bo_1940_1426). BO 1411 (10 Nov 1939)"
    " checked: full sommaire read, no 'heure' text. Scope: French"
    " zone only — Tangier and the Spanish zone are NOT covered by"
    " these dahirs. (src_ma_bo_1939_1402bis, src_ma_bo_1939_1412,"
    " src_ma_bo_1940_1426.)"
)

# ================= City note appends =================
# --- tangier-ma: city-level note ---
tg = cities["tangier-ma"]
assert "Mop-up-204" in tg.get("note", ""), tg.get("note", "")[:50]
assert "Mop-up-205" not in tg["note"]
tg["note"] += (
    " Mop-up-205 (2026-11-08): FO 413 in-window coverage now"
    " COMPLETE except Part 67 — vols 87 (Pt 77, 1939-40) and 88 (Pt"
    " 78, 1941) searched negative on all eight terms (heure, GMT,"
    " Greenwich, temps, time, summer, daylight, clock); the only"
    " 'Greenwich mean time' hit (vol. 88) is an event timestamp"
    " (Italian submarines escaping Tangier, night of 12-13 Dec 1940),"
    " not a legal-time standard. Part 67 (Jul-Dec 1930) re-confirmed"
    " genuinely absent. FO 403 piece numbers still unknown; search"
    " space bounded to FO 403/1-482; AM Digital contents CSV dead"
    " (404). FO-index babel legs (live browser, 13:14-13:29 UTC):"
    " 1928 pts 1-4, 1929 pts 1-3, 1930 pts 1-4 full-text searched —"
    " NO Tangier/Morocco time entry; the mdp.39015074868240 item ID"
    " is a dead 404 (working links are the umn.31951d021546xx"
    " volumes via catalog record 102205611). 1929 pt.4 still"
    " unchecked (out of scope) — follow-up. BNE Hemeroteca Digital"
    " BLOCKED by Turnstile (13:14-13:15 UTC) — 1924 BOZP no. 12"
    " still unpinned; do not retry without a gap. AECID on-site/scan"
    " route (needs Daniel's approval) remains the concrete BOZP"
    " path. TNA piece pages FO 1111/112-113, FO 409/39/1, 43/1 still"
    " unread (beta catalogue 403)."
    " (src_archive_org_fo413_morocco, tna-fo403-series,"
    " src_hathitrust_fo_index_102205611.)"
)

# --- cairo-eg: 1983-07-11 row ---
cg = cities["cairo-eg"]
crow = next(o for o in cg["overrides"]
            if o["at_utc"] == "1983-07-11T23:00:00Z")
assert crow["certainty"] == "probable", crow["certainty"]
assert "Mop-up-205" not in crow["note"]
crow["note"] += (
    " Mop-up-205 (2026-11-08): the 1984 Ramadan break remains"
    " UNEVIDENCED — no instrument, decision number, gazette issue"
    " or date found on laweg.net either (live browser, 13:14-13:20"
    " UTC; exhaustive Arabic phrase searches; the DST chain laweg"
    " indexes is 108/1957, 51/1982, 4/1985, 141/1988, 14/1995,"
    " 35/2014, DL 24/2015, 62/2016). 51 vs 54/1982 RESOLVED: Law"
    " 51/1982 IS the DST law (ItemID 65712); Law 54/1982 is the FY"
    " 82/1983 state budget law (ItemID 65714) — any DST citation of"
    " 54/1982 is wrong. laweg full-text viewer BROKEN site-wide"
    " (ViewActivePages links redirect to the law-office page) — no"
    " gazette issue/date obtainable there. Ramadan 1404 AH bracket"
    " CORRECTED to 31 May-29 June 1984 (Eid 30 June; 29 days = 696"
    " hours exactly). New lead: IDE-JETRO holds al-Jaridah"
    " al-rasmiyah 1958-2014 in print (CiNii AA12745830; 1984"
    " coverage unconfirmed)."
    " (src_laweg_net_legislation_search.)"
)

# --- khartoum-sd: 2017-10-31 row ---
kh = cities["khartoum-sd"]
krow = next(o for o in kh["overrides"]
            if o["at_utc"] == "2017-10-31T21:00:00Z")
assert krow["certainty"] == "certain", krow["certainty"]
assert "Mop-up-205" not in krow["note"]
krow["note"] += (
    " Mop-up-205 (2026-11-08): Gazette issue number STILL"
    " unrecovered — honest negative, no new anchor. LCCN 2004204786"
    " still 403 to text fetch (unchanged, not retried); no new"
    " WorldCat record; Berkeley lawcat unchanged (latest issue No."
    " 1412, 5 Jan 1987); Durham Sudan Archive guide checked"
    " (colonial-era collection, no 2017 holding); Yale gazettes"
    " guide checked, no 2017 holding. Online text research on this"
    " item is now exhausted; remaining routes are all non-text (LOC"
    " ask-a-librarian — catalogue record LCCN 2004204786"
    " live-browser leg first; PILPG holdings enquiry — needs"
    " Daniel's approval; MOJ itself). Do NOT re-run CRL/TNA/"
    " moj.gov.sd."
)

# ================= Validation =================
for k, v in cities.items():
    if not isinstance(v, dict):
        continue
    ovs2 = v.get("overrides", [])
    ats = [o["at_utc"] for o in ovs2]
    assert len(ats) == len(set(ats)), (k, "duplicate at_utc")
    assert ats == sorted(ats), (k, "overrides not sorted")
    for o in ovs2:
        srcs = o["source"] if isinstance(o["source"], list) else [o["source"]]
        for s in srcs:
            assert s in reg, (k, o["at_utc"], s)
        assert o["certainty"] in ("certain", "probable", "estimated",
                                  "disputed"), o
        assert o["kind"] in ("lmt", "standard", "dst", "double_dst", "war",
                             "decree", "admin"), o


def merged_chain(zone_name, city):
    merged = {}
    for t in zones[zone_name]["transitions"]:
        merged[t["at_utc"]] = dict(t)
    for o in city["overrides"]:
        merged[o["at_utc"]] = dict(o)
    rows_sorted = [merged[k] for k in sorted(merged)]
    prev = None
    for r in rows_sorted:
        if prev is not None:
            assert r["at_utc"] > prev["at_utc"], r
            assert r["offset_before_s"] == prev["offset_after_s"], (
                zone_name, r["at_utc"], r["offset_before_s"],
                prev["offset_after_s"])
        prev = r
    return len(rows_sorted)


chain_cb = merged_chain("Africa/Casablanca", cities["casablanca-ma"])
chain_tg = merged_chain("Africa/Casablanca", cities["tangier-ma"])
chain_cg = merged_chain("Africa/Cairo", cities["cairo-eg"])
chain_kh = merged_chain("Africa/Khartoum", cities["khartoum-sd"])

with open(cities_p, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=1)
with open(reg_p, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=1)

# Re-verify on disk.
cities2 = json.load(open(cities_p))
reg2 = json.load(open(reg_p))
assert len(cities2) == n_keys_before, (len(cities2), n_keys_before)
assert sum(1 for v in cities2.values() if isinstance(v, dict)) == n_cities_before
n_over = sum(len(v.get("overrides", [])) for k, v in cities2.items()
             if k != "_note")
assert n_over == n_over_before + 2, (n_over, n_over_before)
assert len(reg2) == n_reg_before + 3, (len(reg2), n_reg_before)
for sid in NEW_SOURCES:
    assert sid in reg2, sid
    e = reg2[sid]
    assert e["title"] and e["url"] and e["license"], sid
for sid in ("tna-fo403-series", "src_morocco1918_bo290",
            "src_hathitrust_fo_index_102205611",
            "src_laweg_net_legislation_search",
            "src_archive_org_fo413_morocco"):
    assert "Mop-up-205" in reg2[sid]["note"], sid
cb2 = cities2["casablanca-ma"]
assert len(cb2["overrides"]) == 8, len(cb2["overrides"])
noop = next(o for o in cb2["overrides"]
            if o["at_utc"] == "1940-02-25T00:00:00Z")
assert noop["offset_before_s"] == 0 and noop["offset_after_s"] == 0
assert noop["certainty"] == "certain" and noop["source"] == "src_ma_bo_1940_1426"
corr = next(o for o in cb2["overrides"]
            if o["at_utc"] == "1940-02-25T02:00:00Z")
assert corr["offset_before_s"] == 0 and corr["offset_after_s"] == 3600
assert corr["certainty"] == "certain" and corr["source"] == "src_ma_bo_1940_1426"
assert "Mop-up-205" in cb2.get("note", "")
assert "Mop-up-205" in cities2["tangier-ma"].get("note", "")
cg2 = cities2["cairo-eg"]
cr2 = next(o for o in cg2["overrides"]
           if o["at_utc"] == "1983-07-11T23:00:00Z")
assert "Mop-up-205" in cr2["note"]
k2 = cities2["khartoum-sd"]
kr2 = next(o for o in k2["overrides"]
           if o["at_utc"] == "2017-10-31T21:00:00Z")
assert "Mop-up-205" in kr2["note"]
print("mop-up-205 encode OK: 2 new rows (casablanca-ma 1940-02-25"
      " pair); +3 sources; 5 registry note appends; 4 city note"
      " appends (tangier-ma city note, casablanca-ma NEW city note,"
      " cairo-eg 1983-07-11, khartoum-sd 2017-10-31); cities %d;"
      " sources %d; overrides %d; chains Casablanca %d, Tangier %d,"
      " Cairo %d, Khartoum %d"
      % (len(cities2), len(reg2), n_over, chain_cb, chain_tg,
         chain_cg, chain_kh))

# Regenerate ATTRIBUTIONS.md (registry changed by +3 sources).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
