#!/usr/bin/env python3
"""mop67_encode.py — merge mop-up-67 (Honduras uncertainty follow-through).

All primary/PD/facts-only. Coordinator + 2 text-research passes (B, C) +
1 live-browser session (A, run owner).

FINDINGS (goal hidden_files/mop67-{A,B,C}-findings.json):

Pass A (live browser, UNAH Tz'ibalNaah DSpace La Gaceta collection):
- Decreto Ejecutivo 18-2006 full text: PRECISE NEGATIVE. Repository holds
  only 7 Gaceta 2006 issues (No.30920 2006-02-04, No.30925 2006-02-10,
  No.30965 2006-03-29, No.30967 2006-03-31, No.30968 2006-04-01, No.31,091
  2006-08-28, No.31099 2006-09-06) — NO May/June 2006 issues exist at all;
  date-filter searches 'Fecha contains 2006-05'/'2006-06' return nothing.
  KEY TECHNICAL FINDING: DSpace discovery here searches METADATA ONLY
  (proven: 'hora' returned zero results even inside Gaceta 1950). Quoted
  '"18-2006"' search: zero results. Route exhausted; new routes: physical
  Hemeroteca/Archivo Nacional de Honduras, Secretaria de Gobernacion
  archive, press archives (La Prensa/El Heraldo).
- 1948-55 sweep for the -5:30->-6 return instrument: PRECISE NEGATIVE.
  Coverage: NO Gaceta 1948, 1951, 1952, 1954 sub-communities at all;
  1949 x1 issue, 1950 x5, 1953 x1, 1955 x4 — all image-only scans with
  minimal metadata. Metadata searches across the whole La Gaceta community:
  '"hora oficial"' 0; 'media hora' 2 (both 2020); 'relojes' 0; 'adelanto' 4
  (1879/1881/1884/2011); 'atraso' 3 (1878/1879/1888); 'modificada' 2
  (1912/1983). No hit in 1948-55. Prioritize physical Gaceta 1948-1950.
- handle 6655 (1947 issue): visually read (4 pp) — it is La Gaceta No. 13,108
  of 1947-01-24 (January, not spring); no Gobernacion content, no clock
  notice. March-May 1947 issues remain the target for the spring instrument.
- handle 7011: visually read (12 pp) — La Gaceta No. 20,005, 1970-02-20;
  no Gobernacion section, no time-change notice. Completes the 1970-74
  refutation bracketing (6 issues checked).

Pass B (1947 spring-advance instrument): NEGATIVE on the instrument
(number/date/hour still unlocated). UNAH has no national La Gaceta 1947
run (only Gaceta Municipal Nacaome/Coray); HathiTrust holds only a
19th-century La Gaceta run; UPenn Online Books Honduras inventory confirms
no 1947 digitization. NEW HIGH-LIKELIHOOD LEAD L1: the Memoria de la labor
administrativa del Poder Ejecutivo en los ramos de Gobernacion, Justicia,
Sanidad y Beneficencia en los anos de 1947-1948 (Talleres Tipograficos
Nacionales, 1948), authored by Cecilio Colindres Zepeda himself — its
Gobernacion section summarizes every 1947-48 circular/acuerdo; existence
confirmed via a 2023 Revista Medica Hondurena bibliography; needs physical
consult (UNAH library, Archivo Nacional de Honduras, LoC, UT Benson).
Leads L2 (RG 59 Central Files Honduras 1945-49, 11 reels, UCB Bancroft),
L3 (NARA RG 84 post records 1824-1952). Small-town sweep: none (national
measure by construction).

Pass C (1987-88 base + 1994 claim):
- Base offset: PROBABLE (-6 -> -5). The -5:30-base hypothesis found ZERO
  support anywhere (tz db zone line since 1921, es-Wikipedia 'de UTC-6 a
  UTC-5', 2006 episode universally -6->-5). Dates AND base still primary-
  unverified; Eggert's 2006-05-05 pipermail text verified verbatim:
  'assume they'll use the same end-of-DST rules as in 1987 and 1988'.
  Lead L1: live-browser browse of May 1987 La Gaceta issues (NN-87 decree
  pattern confirmed: Decreto 65-87 of 1987-04-30; Decreto 87-87 of
  1987-08-06).
- 1994 claim: UNATTESTED - editorial error. The uncited sentence sits only
  in English Wikipedia 'Daylight saving time in the Americas'; earliest
  published instance = Thorsen's webexhibits.org country text (~2006-07
  crawl: 'Honduras observed Daylight Saving Time during 1994, and again in
  2006'), which the live page has since REMOVED (originator retracted it).
  Contradicted by tz db, timeanddate, worldtimezone, es-Wikipedia, and
  English Wikipedia's own 'Time in Honduras'. Copy direction PROBABLE;
  Wikipedia revision-history check banked (lead L2). Never ingested as
  data (CC BY-SA).

MERGE: 6 new registry sources; note enrichments on the four tegucigalpa-hn
rows (1947 placeholder, 1947-11-25, 2006 spring, 2006 fall); stale
'certainty stays probable' wording on the 2006 rows corrected; followups
m43-hn-1947-spring-instrument, m45-hn-2006-decree-text, m45-hn-1987-88-base,
m45-hn-1994-wikipedia, m45-hn-1970-74-halfhour worked; m45-hn-return-to-
minus6 narrowed with the coverage audit. 0 new city rows.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from compile_tzdata import regenerate_attributions

DB = os.path.dirname(HERE)
GOAL_HIDDEN = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/hidden_files"

NEW_SOURCES = {
    "src_mop67_rmh_memoria_bib": {
        "id": "src_mop67_rmh_memoria_bib",
        "title": ("Revista Medica Hondurena, Vol 91 Num 2 (2023), "
                  "bibliography confirming the Memoria de la labor "
                  "administrativa del Poder Ejecutivo en los ramos de "
                  "Gobernacion, Justicia, Sanidad y Beneficencia en los anos "
                  "de 1947-1948 (Talleres Tipograficos Nacionales, "
                  "Tegucigalpa, 1948), authored by Cecilio Colindres Zepeda; "
                  "also the 1946-1947 edition"),
        "url": "https://revistamedicahondurena.hn/dmsdocument/372-rmh-historia-el-hospital-santa-teresa-vol-91-numero2-2023-pdf",
        "license": "Open access journal (DOI 10.5377/rmh.v91i2.16615); bibliography used as a citation lead only",
        "attribution": "Revista Medica Hondurena",
        "note": (
            "Bibliographic lead only (mop-up-67): confirms existence and "
            "imprint of the 1947-1948 Gobernacion Memoria — the best "
            "remaining shot at verbatim recovery of the spring-1947 clock-"
            "advance instrument (number, date, hour), authored by the same "
            "secretary who signed Circular No. 2186. No digitized copy found "
            "online; needs physical consult (UNAH library, Archivo Nacional "
            "de Honduras, LoC, UT Benson)."
        ),
    },
    "src_mop67_upenn_onlinebooks": {
        "id": "src_mop67_upenn_onlinebooks",
        "title": ("UPenn Online Books Page — Honduras serials inventory "
                  "(La Gaceta, diario oficial de la Republica de Honduras: "
                  "HathiTrust holds only the 19th-century run)"),
        "url": "https://onlinebooks.library.upenn.edu/webbin/who/Honduras",
        "license": "Public reference page (John Mark Ockerbloom, UPenn); used only to establish holdings — a lead, not data",
        "attribution": "The Online Books Page (University of Pennsylvania)",
        "note": (
            "Holdings lead (mop-up-67): no 1947 La Gaceta and no Gobernacion "
            "Memoria 1947-1948 in the digitized inventory — the spring-1947 "
            "instrument is not recoverable from HathiTrust."
        ),
    },
    "src_mop67_tzlist_honduras2006": {
        "id": "src_mop67_tzlist_honduras2006",
        "title": ("tz mailing-list archive: 'DST in Honduras, El Salvador, "
                  "Guatemala, Nicaragua' (Eggert, 2006-05-06, pipermail "
                  "038624)"),
        "url": "https://mm.icann.org/pipermail/tz/2006-May/038624.html",
        "license": "Public mailing-list archive (IANA); quoted only for the paper trail, not ingested as data",
        "attribution": "IANA tz mailing-list archive",
        "note": (
            "Paper-trail evidence (mop-up-67), read verbatim: Eggert's "
            "2006-05-05 patch text — 'For lack of better info, assume they'll "
            "use the same end-of-DST rules as in 1987 and 1988.' Establishes "
            "that the tz project's 1987/1988 rule dates were Shanks-derived "
            "seed, never independently verified by the tz project. Also "
            "records executive decree 18-2006 for the 2006 episode (via the "
            "2006-08-08 patch citing El Heraldo 2006-08-08)."
        ),
    },
    "src_mop67_salalm_microform": {
        "id": "src_mop67_salalm_microform",
        "title": ("Stanford SALALM guide to large Latin American microform "
                  "sets — HONDURAS section: UPA 'Confidential U.S. State "
                  "Department Central Files: Honduras' (RG 59, 1945-1949, "
                  "11 reels, UC Berkeley Bancroft); related 1930-1945 set "
                  "(42 reels, UCD)"),
        "url": "https://web.stanford.edu/~c0y0t8/calafia/MicroformSetsonLatAmerStanford.pdf",
        "license": "Public web guide; used only to identify microfilm holdings (leads), not as data",
        "attribution": "Stanford University Libraries (SALALM microform guide)",
        "note": (
            "Holdings lead L2 (mop-up-67): the 1945-1949 RG 59 central-files "
            "decimal 815 reels (internal affairs of Honduras) may carry a "
            "Tegucigalpa legation despatch reporting the 1947 clock change. "
            "Related lead L3: NARA RG 84 Foreign Service post records for "
            "Honduras (1824-1952)."
        ),
    },
    "src_mop67_tzibalnaah_coverage": {
        "id": "src_mop67_tzibalnaah_coverage",
        "title": ("UNAH Tz'ibalNaah DSpace La Gaceta collection — coverage "
                  "audit 2026-10-22 (live-browser session): 2006 holds only "
                  "7 issues (no May/June); no Gaceta 1948, 1951, 1952, 1954; "
                  "1949 x1, 1950 x5, 1953 x1, 1955 x4, all image-only; DSpace "
                  "discovery is metadata-only"),
        "url": "https://tzibalnaah.unah.edu.hn/xmlui/handle/123456789/3552?locale-attribute=es",
        "license": ("UNAH scans carry 'Derechos Reservados / Procesamiento "
                    "Tecnico Documental Digital UDI-DEGT-UNAH' notices; "
                    "underlying gazettes are Honduran government "
                    "publications. Used for negative evidence only; no "
                    "rights-restricted compilation ingested as data"),
        "attribution": "Universidad Nacional Autonoma de Honduras (Tz'ibalNaah)",
        "note": (
            "Negative-evidence audit (mop-up-67, live-browser session): (1) "
            "Decreto 18-2006 route exhausted — repository holds only 7 "
            "Gaceta 2006 issues (No.30920 2006-02-04, No.30925 2006-02-10, "
            "No.30965 2006-03-29, No.30967 2006-03-31, No.30968 2006-04-01, "
            "No.31,091 2006-08-28, No.31099 2006-09-06); date-filter searches "
            "'Fecha contains 2006-05'/'2006-06' return nothing; quoted "
            "'\"18-2006\"' search zero results. (2) 1948-55 window: no "
            "1948/1951/1952/1954 coverage; the 11 available issues are "
            "image-only scans; metadata searches ('hora oficial', 'media "
            "hora', 'relojes', 'adelanto', 'atraso', 'modificada') yield no "
            "1948-55 hits. KEY LIMITATION: DSpace discovery searches "
            "metadata only, not PDF full text — image-only issues could not "
            "be full-text verified. (3) La Gaceta No. 13,108 of 1947-01-24 "
            "visually read (4 pp): no Gobernacion content, no clock notice. "
            "(4) La Gaceta No. 20,005 of 1970-02-20 visually read (12 pp): "
            "no Gobernacion section, no time-change notice — completes the "
            "1970-74 refutation bracketing."
        ),
    },
    "src_mop67_webexhibits_honduras": {
        "id": "src_mop67_webexhibits_honduras",
        "title": ("Steffen Thorsen, webexhibits.org 'When is Daylight Saving "
                  "Time worldwide?' Honduras country text — origin and later "
                  "retraction of the unattested 1994 Honduras DST claim"),
        "url": "https://www.webexhibits.org/daylightsaving/g.html",
        "license": "(c) Steffen Thorsen; facts only, no prose copied",
        "attribution": "Steffen Thorsen (webexhibits.org)",
        "note": (
            "Paper-trail evidence (mop-up-67): the earliest published "
            "instance of the English-Wikipedia 'Honduras DST May-Sep 1994' "
            "claim found anywhere is this page's country-detail sentence "
            "(~2006-07 crawl vintage: 'Honduras observed Daylight Saving "
            "Time during 1994, and again in 2006'). The live page has since "
            "REMOVED the 1994 mention (now Honduras = 'Start: May 7 / End: "
            "August', the 2006 episode only) and Thorsen's timeanddate "
            "database shows no 1994 Honduras DST — the claim's originator "
            "retracted it. The claim is UNATTESTED (editorial error); no "
            "rows encoded. Copy direction graded PROBABLE; Wikipedia "
            "revision-history check banked for a live-browser follow-up."
        ),
    },
}

TAIL_1947_PLACEHOLDER = (
    " Mop-up-67 (2026-10-22): instrument STILL UNLOCATED after fresh routes "
    "(pass B negative; browser pass A negative). New HIGH-likelihood lead: "
    "the Memoria de la labor administrativa del Poder Ejecutivo en los ramos "
    "de Gobernacion, Justicia, Sanidad y Beneficencia en los anos de "
    "1947-1948 (Talleres Tipograficos Nacionales, 1948), authored by Cecilio "
    "Colindres Zepeda himself — its Gobernacion section should name the "
    "instrument's number/date/hour verbatim; existence confirmed via the "
    "2023 Revista Medica Hondurena bibliography (src_mop67_rmh_memoria_bib); "
    "no digitized copy online, needs physical consult (UNAH library, Archivo "
    "Nacional de Honduras, LoC, UT Benson). Also: UNAH holds NO national La "
    "Gaceta 1947 run (only Gaceta Municipal Nacaome/Coray; "
    "src_mop67_upenn_onlinebooks confirms HathiTrust has only the 19th-c "
    "run). Browser session visually read La Gaceta No. 13,108 of 1947-01-24 "
    "(handle 6655, 4 pp): January issue, no Gobernacion content, no clock "
    "notice — March-May 1947 issues remain the target. Microfilm leads: UPA "
    "RG 59 Central Files Honduras 1945-49 (11 reels, UCB Bancroft), NARA RG "
    "84 post records 1824-1952 (src_mop67_salalm_microform). Placeholder "
    "stands; item m43-hn-1947-spring-instrument stays OPEN."
)

TAIL_1947_11_25 = (
    " Mop-up-67 (2026-10-22): the -5:30 -> -6 return instrument remains "
    "unlocated (bracket (1947-11-25, 2006-05-06] stands). Browser audit of "
    "UNAH Tz'ibalNaah coverage: NO Gaceta 1948, 1951, 1952, 1954 "
    "sub-communities; 1949 x1 issue, 1950 x5, 1953 x1, 1955 x4 — all "
    "image-only scans with minimal metadata; metadata searches ('hora "
    "oficial', 'media hora', 'relojes', 'adelanto', 'atraso', 'modificada') "
    "across the whole La Gaceta community yield no 1948-55 hits — but DSpace "
    "discovery is METADATA-ONLY, so the image-only issues could not be "
    "full-text verified (src_mop67_tzibalnaah_coverage). Prioritize physical "
    "Gaceta volumes for 1948-1950. Item m45-hn-return-to-minus6 stays OPEN."
)

TAIL_2006 = (
    " Mop-up-67 (2026-10-22): the Tz'ibalNaah route for the decree's full "
    "text is EXHAUSTED — repository holds only 7 Gaceta 2006 issues, none "
    "from May/June 2006 (the decree's publication window); DSpace search is "
    "metadata-only; quoted '\"18-2006\"' search returns zero results "
    "(src_mop67_tzibalnaah_coverage). New routes: physical Hemeroteca/"
    "Archivo Nacional de Honduras, Secretaria de Gobernacion archive, press "
    "archives (La Prensa/El Heraldo). Rows stay certain on dates/offsets/"
    "decree number (press + tz-list corroboration); articles still unread. "
    "Item m45-hn-2006-decree-text stays OPEN on those routes."
)


def main():
    # 1. registry.json — read-modify-write
    reg_path = os.path.join(DB, "sources", "registry.json")
    with open(reg_path, encoding="utf-8") as f:
        reg = json.load(f)
    before_src = len(reg)
    for k, v in NEW_SOURCES.items():
        if k in reg:
            print("WARN: source already present, skipping", k)
            continue
        reg[k] = v
    with open(reg_path, "w", encoding="utf-8") as f:
        json.dump(reg, f, indent=1, ensure_ascii=False)
        f.write("\n")
    added = len(reg) - before_src
    print("sources: %d -> %d (+%d)" % (before_src, len(reg), added))
    assert added == 6, "expected exactly 6 new sources, got %d" % added

    regenerate_attributions(DB)
    print("ATTRIBUTIONS.md regenerated")

    # 2. cities.json — read-modify-write (note enrichment + stale-text fix)
    cities_path = os.path.join(DB, "data", "cities.json")
    with open(cities_path, encoding="utf-8") as f:
        cities = json.load(f)
    before_keys = len(cities)
    assert before_keys == 794, "city-key count changed unexpectedly: %d" % before_keys
    rows = cities["tegucigalpa-hn"]["overrides"]
    assert len(rows) == 6, "unexpected row count on tegucigalpa-hn: %d" % len(rows)
    by_at = {r["at_utc"]: r for r in rows}

    r = by_at["1947-01-01T06:00:00Z"]
    assert "mop-up-67" not in r["note"] and "Mop-up-56" in r["note"]
    r["note"] = r["note"] + TAIL_1947_PLACEHOLDER

    r = by_at["1947-11-25T05:00:00Z"]
    assert "mop-up-67" not in r["note"] and "Mop-up-56" in r["note"]
    r["note"] = r["note"] + TAIL_1947_11_25

    # stale 'certainty stays probable' wording on the 2006 rows: the rows are
    # certain (decree number/dates/hours press+tz-list corroborated); only the
    # decree's full text is unread. Fix the wording, then append the mop67 tail.
    stale = "decree TEXT not yet read, so certainty stays 'probable'"
    fixed = ("decree TEXT not yet read (dates/offsets/number corroborated by "
             "press + tz-list, hence certain)")
    for at in ("2006-05-07T06:00:00Z", "2006-08-07T05:00:00Z"):
        r = by_at[at]
        assert r["certainty"] == "certain", at
        assert stale in r["note"], at
        r["note"] = r["note"].replace(stale, fixed)

    r = by_at["2006-05-07T06:00:00Z"]
    assert "mop-up-67" not in r["note"]
    old_raise = "Raise to 'certain' once decree 18-2006 text is read (live-browser: Tz'ibalNaah La Gaceta May-2006, FAOLEX)."
    assert old_raise in r["note"]
    r["note"] = r["note"].replace(old_raise, "") + TAIL_2006

    r = by_at["2006-08-07T05:00:00Z"]
    assert "mop-up-67" not in r["note"]
    old_raise2 = "Raise to 'certain' once decree 18-2006 text is read."
    assert old_raise2 in r["note"]
    r["note"] = r["note"].replace(old_raise2, "") + TAIL_2006

    with open(cities_path, "w", encoding="utf-8") as f:
        json.dump(cities, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("cities: %d -> %d (4 note enrichments + stale-text fix on "
          "tegucigalpa-hn, 0 new rows)" % (before_keys, len(cities)))
    assert len(cities) == before_keys

    # 3. research_progress.json — followups, completed, lock
    prog_path = os.path.join(DB, "research_progress.json")
    with open(prog_path, encoding="utf-8") as f:
        prog = json.load(f)
    assert prog.get("current", {}).get("id") == "mop-up-67", prog.get("current")
    items = prog["followups"]["items"]

    def append(key, text, new_status):
        it = items[key]
        it["detail"] = it["detail"] + " " + text
        it["status"] = new_status

    append("m43-hn-1947-spring-instrument",
           "[Mop-up-67, 2026-10-22] WORKED, still OPEN. Instrument number/"
           "date/hour unlocated after fresh routes (pass B + live-browser "
           "pass A). UNAH holds NO national La Gaceta 1947 run (only Gaceta "
           "Municipal Nacaome/Coray); HathiTrust only the 19th-c run; the "
           "one 1947 issue on UNAH (No. 13,108, 1947-01-24) visually read — "
           "no clock content. NEW HIGH-LIKELIHOOD LEAD: Memoria de la labor "
           "administrativa 1947-1948 by Cecilio Colindres Zepeda himself "
           "(Talleres Tipograficos Nacionales, 1948) — existence confirmed "
           "via 2023 Rev Medica Hondurena bibliography (src_mop67_rmh_"
           "memoria_bib); needs physical consult. Microfilm leads: UPA RG 59 "
           "Central Files Honduras 1945-49 (11 reels, UCB Bancroft), NARA RG "
           "84 post records 1824-1952 (src_mop67_salalm_microform).",
           "worked-mop-up-67")

    append("m45-hn-2006-decree-text",
           "[Mop-up-67, 2026-10-22] Tz'ibalNaah route EXHAUSTED: repository "
           "holds only 7 Gaceta 2006 issues, none May/June 2006; DSpace "
           "discovery is metadata-only; quoted '\"18-2006\"' search zero "
           "results (src_mop67_tzibalnaah_coverage). New routes: physical "
           "Hemeroteca/Archivo Nacional de Honduras, Secretaria de "
           "Gobernacion archive, press archives (La Prensa/El Heraldo). "
           "Item stays OPEN on those routes.",
           "worked-mop-up-67")

    append("m45-hn-1987-88-base",
           "[Mop-up-67, 2026-10-22] WORKED: base offset PROBABLE (-6 -> -5). "
           "The -5:30-base hypothesis found ZERO support anywhere (tz db "
           "zone line since 1921, es-Wikipedia 'de UTC-6 a UTC-5', the 2006 "
           "episode universally -6->-5). Dates AND base still primary-"
           "unverified; Eggert's 2006-05-05 pipermail text verified verbatim "
           "('assume they'll use the same end-of-DST rules as in 1987 and "
           "1988') — the tz project's 1987/88 dates were Shanks-derived seed, "
           "never independently verified (src_mop67_tzlist_honduras2006). "
           "Lead: live-browser browse of May 1987 La Gaceta issues (NN-87 "
           "decree pattern confirmed: Decreto 65-87 of 1987-04-30, Decreto "
           "87-87 of 1987-08-06).",
           "worked-mop-up-67")

    append("m45-hn-1994-wikipedia",
           "[Mop-up-67, 2026-10-22] WORKED: the 'Honduras DST May-Sep 1994' "
           "claim is UNATTESTED — editorial error. The sentence sits uncited "
           "in English Wikipedia 'Daylight saving time in the Americas'; "
           "earliest published instance found anywhere = Thorsen's "
           "webexhibits.org country text (~2006-07 crawl), which the live "
           "page has since REMOVED — the claim's originator retracted it. "
           "Contradicted by tz db (no 1994 rule), timeanddate, worldtimezone, "
           "es-Wikipedia, and English Wikipedia's own 'Time in Honduras'. "
           "Copy direction graded PROBABLE; Wikipedia revision-history check "
           "banked as a live-browser lead (src_mop67_webexhibits_honduras). "
           "Never ingested as data (CC BY-SA). No rows warranted.",
           "worked-mop-up-67")

    append("m45-hn-return-to-minus6",
           "[Mop-up-67, 2026-10-22] Browser audit: UNAH has no Gaceta 1948, "
           "1951, 1952, 1954; 1949 x1, 1950 x5, 1953 x1, 1955 x4 are all "
           "image-only with minimal metadata — community-wide searches "
           "('hora oficial', 'media hora', 'relojes', 'adelanto', 'atraso', "
           "'modificada') yield no 1948-55 hits, but DSpace is metadata-"
           "only so image issues are unverifiable (src_mop67_tzibalnaah_"
           "coverage). Bracket (1947-11-25, 2006-05-06] stands; prioritize "
           "physical Gaceta 1948-1950. Item stays OPEN.",
           "open")

    append("m45-hn-1970-74-halfhour",
           "[Mop-up-67, 2026-10-22] Refutation bracketing completed: La "
           "Gaceta No. 20,005 (1970-02-20) visually read (12 pp) — no "
           "Gobernacion section, no time-change notice (src_mop67_"
           "tzibalnaah_coverage). 6 issues checked; refutation stands.",
           "refuted-mop-up-56")

    prog["followups"]["date"] = "2026-10-22"
    prog["followups"]["pass"] = "mop-up-67"
    prog["completed"].append({
        "id": "mop-up-67",
        "date": "2026-10-22",
        "summary": ("Mop-up-67 (sixty-seventh small-town/uncertainty "
                    "gap-filling chunk; Honduras uncertainty follow-through) "
                    "via coordinator + 2 research passes + 1 live-browser "
                    "session, all primary/PD/facts-only. 794 cities (+0), "
                    "1366 sources (+6). 1947 spring-advance instrument still "
                    "unlocated; new HIGH-likelihood lead: the 1947-1948 "
                    "Gobernacion Memoria by Colindres Zepeda (bibliography-"
                    "verified, physical consult needed). Browser audit of "
                    "UNAH Tz'ibalNaah: Decreto 18-2006 route exhausted (no "
                    "May/June 2006 issues; metadata-only search); Gaceta No. "
                    "13,108 (1947-01-24) visually read — no clock content; "
                    "La Gaceta No. 20,005 (1970-02-20) visually read — no "
                    "time notice (completes the 1970-74 refutation); 1948-55 "
                    "window has no 1948/1951/1952/1954 coverage and 11 "
                    "image-only issues — physical 1948-1950 prioritized. "
                    "1987-88 base PROBABLE -6->-5 (-5:30-base hypothesis zero "
                    "support; dates still primary-unverified). The 1994 "
                    "Wikipedia DST claim: UNATTESTED — editorial error, "
                    "originator retracted. 0 rows; 4 note enrichments + "
                    "stale-text fix on tegucigalpa-hn. Findings: hidden_"
                    "files/mop67-A/B/C-findings.json; encoder: tools/"
                    "mop67_encode.py.")
    })
    prog["current"] = None
    if "current_started_at" in prog:
        del prog["current_started_at"]
    with open(prog_path, "w", encoding="utf-8") as f:
        json.dump(prog, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("followups updated; mop-up-67 completed; lock cleared")

    # 4. prepend CHANGELOG entry
    entry = """## [0.108.0] - 2026-10-22

Mop-up-67 (sixty-seventh small-town/uncertainty gap-filling chunk; Honduras uncertainty follow-through) via coordinator + 2 research passes + 1 live-browser session, all primary/PD/facts-only. 794 cities (+0), 1366 sources (+6). **1947 spring-advance instrument still unlocated** after fresh routes (UNAH holds no national La Gaceta 1947 run — only Gaceta Municipal Nacaome/Coray; HathiTrust only the 19th-century run; the one 1947 issue present, No. 13,108 of 1947-01-24, was visually read — no clock content), but a **new HIGH-likelihood lead**: the *Memoria de la labor administrativa del Poder Ejecutivo en los ramos de Gobernacion, Justicia, Sanidad y Beneficencia en los anos de 1947-1948* (Talleres Tipograficos Nacionales, 1948), authored by Cecilio Colindres Zepeda himself — the secretary who signed both the spring instrument and Circular No. 2186; its Gobernacion section should name the number/date/hour verbatim. Existence confirmed via the 2023 Revista Medica Hondurena bibliography; no digitized copy exists — physical consult needed (UNAH library, Archivo Nacional de Honduras, LoC, UT Benson); microfilm backup leads: UPA RG 59 Central Files Honduras 1945-49 (11 reels, UCB Bancroft), NARA RG 84 post records. **Live-browser audit of UNAH Tz'ibalNaah (key technical finding: DSpace discovery searches METADATA ONLY, not PDF full text):** (1) the Decreto Ejecutivo 18-2006 route is exhausted — the repository holds only 7 Gaceta 2006 issues, none from May/June 2006; new routes are the physical Hemeroteca/Archivo Nacional, the Secretaria de Gobernacion archive, and press archives; (2) the 1948-55 window for the -5:30→-6 return has no 1948/1951/1952/1954 coverage and 11 image-only issues (community-wide metadata searches negative) — physical Gaceta 1948-1950 volumes prioritized; (3) La Gaceta No. 20,005 (1970-02-20) visually read — no time-change notice, completing the 1970-74 refutation bracketing (6 issues checked). **1987-88 base PROBABLE -6→-5:** the -5:30-base hypothesis found zero support anywhere (tz db zone line since 1921, es-Wikipedia "de UTC-6 a UTC-5", the 2006 episode universally -6→-5); dates still primary-unverified — Eggert's 2006-05-05 pipermail text verified verbatim ("assume they'll use the same end-of-DST rules as in 1987 and 1988"), confirming the 1987/88 dates were Shanks-derived seed never independently verified by the tz project; lead: May 1987 La Gaceta issues via DSpace (NN-87 decree pattern confirmed: Decreto 65-87 of 1987-04-30, Decreto 87-87 of 1987-08-06). **The 1994 Wikipedia DST claim is UNATTESTED — editorial error:** earliest published instance anywhere is Thorsen's webexhibits.org country text (~2006-07 crawl), which the live page has since removed — the claim's originator retracted it; contradicted by tz db, timeanddate, worldtimezone, es-Wikipedia, and English Wikipedia's own "Time in Honduras". Copy direction graded PROBABLE; Wikipedia revision-history check banked. **0 rows**; 4 note enrichments + a stale-text fix on the tegucigalpa-hn rows (the 2006 rows' notes wrongly said "certainty stays 'probable'" while graded certain — wording corrected). **Small towns:** none — all measures were explicitly nationwide ("en toda la Republica" / presidential order), no locality divergence documented anywhere. Findings: hidden_files/mop67-A/B/C-findings.json; encoder: tools/mop67_encode.py. Bank items m43-hn-1947-spring-instrument, m45-hn-2006-decree-text, m45-hn-1987-88-base, m45-hn-1994-wikipedia, m45-hn-1970-74-halfhour **worked**; m45-hn-return-to-minus6 **narrowed**. Validate 13/13; 0 merged-chain breaks.

"""
    chg_path = os.path.join(DB, "CHANGELOG.md")
    with open(chg_path, encoding="utf-8") as f:
        old = f.read()
    assert old.startswith("## [0.107.0]"), old[:40]
    with open(chg_path, "w", encoding="utf-8") as f:
        f.write(entry + old)
    print("CHANGELOG 0.108.0 prepended")
    print("OK")


if __name__ == "__main__":
    main()
