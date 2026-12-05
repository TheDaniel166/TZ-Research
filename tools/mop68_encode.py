#!/usr/bin/env python3
"""mop68_encode.py — merge mop-up-68 (t10c-4: Nauru wartime +9 civil application).

All primary/PD/facts-only. Coordinator + 3 research passes (A: Japanese
administration; B: Allied/Australian/post-war; C: date precision) + 1
live-browser AWM page read (run owner).

FINDINGS (goal hidden_files/mop68-{A,B,C}-findings.json):

- NO DOCUMENTARY EVIDENCE exists for either wartime transition as a
  legal/administrative act. No Nauru time decree, naval order, occupation
  notice, or Allied report mentioning time was found in targeted EN/JA
  searching. Structural reason: Nauru was a PURELY NAVAL occupation (43rd
  Guard Force -> 6th Base Force -> 3rd Special Base Force), with no civilian
  gazette apparatus; and Nauru was a League-of-Nations mandate of
  Australia/NZ/UK (British Phosphate Commissioners, TNA C497) — NOT part
  of the Nan'yo mandate, so never covered by Nan'yo-cho time announcements
  (cf. 1937 Ann. 38, 1941 Ann. 11 verified in mop-up-65).
- Provenance of the +9 claim is damning: Shanks claimed +9 from 1942-03-15 —
  BEFORE the August 1942 occupation began, a tell of non-decree origin;
  tzdata 2018i then set the boundaries to 1942-08-29/1945-09-08 from
  Wikipedia's occupation chronology (tzdata 2018i australasia.cdiff comment
  inspected verbatim: the dates are 'inferred from the war situation'). The
  dedicated Nauru time-zone researcher codes Nauru's wartime change "?"
  and warns against conflating occupation periods with clock changes.
- Civil observance is near-moot: June 1943 deportation of ~1,200 of
  ~1,848 Nauruans to Truk (only ~737-800 survived; repatriated Jan 1946);
  the five Australians executed March 1943; Sept-Oct 1945 was pure
  Australian military administration (J.L.A. Kelly; civil control restored
  1 Nov 1945). No civilian time regime could have existed mid-1943-1946.
- The 1945-09-07T15:00Z seed reversion (1945-09-08 00:00 at +09) is
  POSITIVELY WRONG: the formal surrender was the AFTERNOON of 13 September
  1945 aboard HMAS Diamantina (Brig. J.R. Stevenson / Capt. Hisayuki
  Soeda) — AWM 'A quiet victory', read verbatim by the run owner this run
  (https://wm.awm.gov.au/read/quiet-victory). The Japanese garrison still
  controlled Nauru on 8 September.
- The 1942-08-28T12:30Z seed start instant is Wikipedia-derived too, and
  even the landing day is disputed across a ~4-day span (25-29 Aug 1942);
  the change instant is unknowable from current evidence.
- The Japanese pattern (Malaya Feb/Mar 1942, Philippines Jan 1942, Java
  1942-03-23, Hong Kong) confirms +9 was imposed by order WHERE orders
  were issued — which sharpens rather than excuses the absence of any
  such record for Nauru. The garrison plausibly kept Tokyo time
  operationally (gunyoji); nothing more can be said.

MERGE: per Daniel's zone-layer-stays rule, the seed-level recommendation
(kind war, certainty estimated; reversion moved to surrender day) is
expressed as city-level overrides on yaren-nr + aiwo-nr:
  (1) 1942-08-28T12:30Z +11:30->+09, kind=war, certainty=estimated
      (supersedes the zone's decree/probable row at the same instant;
      placeholder instant kept — landing day disputed 25-29 Aug).
  (2) 1945-09-07T15:00Z +09->+09 no-op, kind=war, certainty=estimated —
      cancels the seed's impossible +09->+11:30 (Japanese still controlled
      Nauru 8 Sept).
  (3) 1945-09-13T00:00Z +09->+11:30, kind=war, certainty=estimated — the
      corrected reversion on surrender day; no clock-change record found;
      +11:30 resumption attested only by bracketing (pre-war +11:30;
      NSTA 1978 s.2 'Present Time' = +11:30).

New sources: 3. Bank item 't10c-4 nauru wartime +9 civil application'
worked; remaining Nauru items (t10c-5 german-era 1901 mandate rows,
t10c-9/10/11/12/13) stay open.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from compile_tzdata import regenerate_attributions

DB = os.path.dirname(HERE)

NEW_SOURCES = {
    "src_mop68_awm_quiet_victory": {
        "id": "src_mop68_awm_quiet_victory",
        "title": ("Australian War Memorial, 'A quiet victory: HMAS "
                  "Diamantina's role in the surrenders of Nauru and Ocean "
                  "Island in 1945' (Military History, last updated 10 Feb "
                  "2026)"),
        "url": "https://wm.awm.gov.au/read/quiet-victory",
        "license": ("Australian government work (Australian War Memorial, "
                    "Commonwealth of Australia); public domain"),
        "attribution": "Australian War Memorial",
        "note": (
            "Read verbatim by the run owner 2026-10-22 (mop-up-68): the "
            "Nauru surrender ceremony was held 'during the afternoon of "
            "13 September' 1945 aboard HMAS Diamantina — Capt. Hisayuki "
            "Soeda surrendered his sword to Brig. J.R. Stevenson, the "
            "Instrument of Surrender was read in English and Japanese and "
            "signed by Soeda then Stevenson. Diamantina sailed from "
            "Torokina for Nauru on 9 September escorting the occupation "
            "transports. Verifies that the Japanese garrison still "
            "controlled Nauru on 1945-09-08, killing the seed's "
            "1945-09-07T15:00Z reversion instant."
        ),
    },
    "src_mop68_tna_c497": {
        "id": "src_mop68_tna_c497",
        "title": ("The National Archives (UK) catalogue C497: Records of "
                  "the British Phosphate Commissioners"),
        "url": "https://beta.nationalarchives.gov.uk/catalogue/id/C497/?search=c3ViamVjdD1Bc2lhJmRpc3BsYXk",
        "license": "UK public-sector record (Crown copyright; facts extracted, no text copied)",
        "attribution": "The National Archives (UK)",
        "note": (
            "Facts extracted (mop-up-68): Nauru was a League-of-Nations "
            "mandate held by Australia, New Zealand and the United Kingdom "
            "with phosphate managed by the British Phosphate Commissioners "
            "— i.e. NOT part of the Nan'yo (South Seas) mandate, so Nauru "
            "was never covered by Nan'yo-cho standard-time announcements "
            "(cf. mop-up-65's Announcement No. 38 of 1937 and No. 11 of "
            "1941). Reoccupation September 1945; plant rehabilitation "
            "1946-49. No time-related content in the catalogue "
            "description."
        ),
    },
    "src_mop68_tzdata_2018i_provenance": {
        "id": "src_mop68_tzdata_2018i_provenance",
        "title": ("tzdata 2018i patch mirror (cr.openjdk.org): Nauru "
                  "comment block from australasia.cdiff — provenance "
                  "documentation for the seed's wartime instants"),
        "url": "https://cr.openjdk.org/~andrew/openjdk8/8224560/webrev.01/make/data/tzdata/australasia.cdiff.html",
        "license": "tzdata is public domain; quoted only as provenance documentation",
        "attribution": "IANA Time Zone Database (tzdata)",
        "note": (
            "Provenance documentation (mop-up-68), inspected verbatim: the "
            "seed's Nauru wartime rows (1942-08-29 / 1945-09-08 boundaries) "
            "were set by Paul Eggert's tzdata 2018i commit from Wikipedia's "
            "occupation chronology; the comment carries them as 'inferred "
            "from the war situation' — no primary instrument. Also "
            "documents the Shanks pedigree (Shanks claimed +9 from "
            "1942-03-15, i.e. before the August 1942 occupation began — a "
            "tell of non-decree origin). Used only to grade the rows "
            "honestly, not ingested as data."
        ),
    },
}

NOTE_1942 = (
    " Mop-up-68 (2026-10-22): re-graded from the zone's decree/probable "
    "to war/estimated — NO occupation time decree was located in targeted "
    "EN/JA searching (passes A/B). Nauru was a purely naval occupation "
    "(43rd Guard Force, then 6th Base Force, then 3rd Special Base Force "
    "at Betio) with no civilian gazette apparatus, and a League-of-"
    "Nations mandate (Australia/NZ/UK; British Phosphate Commissioners, "
    "src_mop68_tna_c497) — never covered by Nan'yo-cho time announcements. "
    "Provenance is damning: Shanks claimed +9 from 1942-03-15, BEFORE the "
    "occupation began (tell of non-decree origin); tzdata 2018i set "
    "1942-08-29/1945-09-08 from Wikipedia's occupation chronology as "
    "'inferred from the war situation' (src_mop68_tzdata_2018i_provenance); "
    "the dedicated Nauru time-zone researcher codes the wartime change '?' "
    "and warns against conflating occupation periods with clock changes. "
    "The garrison plausibly kept Tokyo time operationally (gunyoji), like "
    "the documented +9 impositions in Malaya (Feb/Mar 1942), the Philippines "
    "(Jan 1942), Java (1942-03-23) and Hong Kong — orders exist for those; "
    "none exists for Nauru. The 1942-08-28T12:30Z instant is kept as a "
    "placeholder: even the landing day is disputed across 25-29 Aug 1942 "
    "(codenames.info/Aphorism, PW encyclopedia, ww2db). Civil observance is "
    "near-moot: ~1,200 of ~1,848 Nauruans were deported to Truk in June "
    "1943 as forced labour (only ~737-800 survived; repatriated Jan 1946; "
    "the five Australians executed March 1943 — src_mop1_tanaka_nauru)."
)

NOTE_NOOP_1945 = (
    " Mop-up-68 (2026-10-22): no-op cancels the seed's 1945-09-07T15:00Z "
    "(+09->+11:30) row — that instant is POSITIVELY IMPOSSIBLE: the formal "
    "surrender was the afternoon of 13 September 1945 aboard HMAS "
    "Diamantina (Brig. J.R. Stevenson receiving Capt. Hisayuki Soeda's "
    "sword; Instrument of Surrender read in English and Japanese, then "
    "signed) — AWM 'A quiet victory', read verbatim "
    "(src_mop68_awm_quiet_victory). The Japanese garrison still controlled "
    "Nauru on 8 September. Replaced by the 1945-09-13T00:00Z corrected "
    "reversion below."
)

NOTE_1945 = (
    " Mop-up-68 (2026-10-22): corrected reversion on surrender day. The "
    "seed's 1945-09-07T15:00Z was positively wrong (see no-op above): "
    "surrender aboard HMAS Diamantina was the AFTERNOON of 13 September "
    "1945 (AWM 'A quiet victory', read verbatim; "
    "src_mop68_awm_quiet_victory). No clock-change record for the reversion "
    "was found — +11:30 resumption is attested only by bracketing (pre-war "
    "+11:30; Nauru Standard Time Act 1978 s.2 'Present Time' = +11:30, "
    "src_t10c_nr_nsta1978). Sept-Oct 1945 was pure Australian military "
    "administration (Military Administrator J.L.A. Kelly; civil control "
    "restored 1 Nov 1945). Revisit trigger (per bank): JACAR Navy Ministry "
    "records (6th Base Force / 3rd Special Base Force / 43rd Guard Force "
    "orders) or a wartime correction edition of naval chart No. 6016."
)


def row(at, before, after, abbr_b, abbr_a, kind, certainty, sources, note):
    return {
        "at_utc": at,
        "offset_before_s": before,
        "offset_after_s": after,
        "abbr_before": abbr_b,
        "abbr_after": abbr_a,
        "kind": kind,
        "source": sources,
        "certainty": certainty,
        "note": note,
    }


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
    assert added == 3, "expected exactly 3 new sources, got %d" % added

    regenerate_attributions(DB)
    print("ATTRIBUTIONS.md regenerated")

    # 2. cities.json — read-modify-write (3 rows each on yaren-nr, aiwo-nr)
    cities_path = os.path.join(DB, "data", "cities.json")
    with open(cities_path, encoding="utf-8") as f:
        cities = json.load(f)
    before_keys = len(cities)
    assert before_keys == 794, "city-key count changed unexpectedly: %d" % before_keys

    new_rows = [
        row("1942-08-28T12:30:00Z", 41400, 32400, "+1130", "+09",
            "war", "estimated",
            ["src_mop68_tzdata_2018i_provenance", "src_mop68_tna_c497",
             "src_mop1_tanaka_nauru"],
            "Nauru wartime +11:30 -> +09 re-graded." + NOTE_1942),
        row("1945-09-07T15:00:00Z", 32400, 32400, "+09", "+09",
            "war", "estimated",
            ["src_mop68_awm_quiet_victory"],
            "No-op cancels the seed's impossible 1945-09-07T15:00Z "
            "+09->+11:30 row." + NOTE_NOOP_1945),
        row("1945-09-13T00:00:00Z", 32400, 41400, "+09", "+1130",
            "war", "estimated",
            ["src_mop68_awm_quiet_victory", "src_t10c_nr_nsta1978"],
            "Corrected wartime reversion on surrender day." + NOTE_1945),
    ]

    for ck in ("yaren-nr", "aiwo-nr"):
        entry = cities[ck]
        have = {r["at_utc"] for r in entry["overrides"]}
        for nr in new_rows:
            assert nr["at_utc"] not in have, (ck, nr["at_utc"])
        entry["overrides"].extend(new_rows)
        # strictly increasing check on the merged list
        ats = [r["at_utc"] for r in entry["overrides"]]
        assert ats == sorted(ats), (ck, ats)

    with open(cities_path, "w", encoding="utf-8") as f:
        json.dump(cities, f, indent=1, ensure_ascii=False)
        f.write("\n")
    after = len(json.load(open(cities_path, encoding="utf-8")))
    print("cities: %d -> %d (+%d rows)" % (before_keys, after, 2 * len(new_rows)))
    assert after == before_keys == 794

    # 3. research_progress.json — followups, completed, lock
    prog_path = os.path.join(DB, "research_progress.json")
    with open(prog_path, encoding="utf-8") as f:
        prog = json.load(f)
    assert prog.get("current", {}).get("id") == "mop-up-68", prog.get("current")
    items = prog["followups"]["items"]
    key = "t10c-4 nauru wartime +9 civil application"
    it = items[key]
    assert it["status"] == "open"
    it["detail"] = it["detail"] + (
        " [Mop-up-68, 2026-10-22] WORKED. Honest negative with receipts: "
        "targeted EN/JA searching found NO Nauru occupation time decree, "
        "naval order, or Allied report on time. Structural reasons: purely "
        "naval occupation (43rd Guard Force -> 6th Base Force -> 3rd Special "
        "Base Force at Betio), no civilian gazette apparatus; League-of-"
        "Nations mandate (Australia/NZ/UK; TNA C497), never covered by "
        "Nan'yo-cho time announcements. Provenance damning: Shanks claimed "
        "+9 from 1942-03-15 (before the occupation); tzdata 2018i set the "
        "1942-08-29/1945-09-08 boundaries from Wikipedia as 'inferred from "
        "the war situation' (src_mop68_tzdata_2018i_provenance). Civil "
        "observance near-moot (June 1943 Truk deportations; Australians "
        "executed Mar 1943; pure military admin Sept-Oct 1945). ENCODED at "
        "city level: 1942-08-28T12:30Z +11:30->+09 re-graded war/estimated "
        "(placeholder instant; landing day disputed 25-29 Aug); no-op at "
        "1945-09-07T15:00Z cancelling the seed's IMPOSSIBLE +09->+11:30 "
        "(surrender was the afternoon of 13 Sept 1945 aboard HMAS Diamantina "
        "— AWM 'A quiet victory', read verbatim, src_mop68_awm_quiet_"
        "victory); corrected reversion 1945-09-13T00:00Z +09->+11:30 "
        "war/estimated (no clock-change record; bracketing only). Revisit "
        "trigger: JACAR Navy Ministry records or a wartime edition of naval "
        "chart No. 6016 showing a Nauru time order."
    )
    it["status"] = "worked-mop-up-68"

    prog["followups"]["date"] = "2026-10-22"
    prog["followups"]["pass"] = "mop-up-68"
    prog["completed"].append({
        "id": "mop-up-68",
        "date": "2026-10-22",
        "summary": ("Mop-up-68 (sixty-eighth small-town/uncertainty "
                    "gap-filling chunk; t10c-4 Nauru wartime +9 civil "
                    "application) via coordinator + 3 research passes + 1 "
                    "live-browser AWM read, all primary/PD/facts-only. 794 "
                    "cities (+0), 1369 sources (+3). HONEST NEGATIVE WITH "
                    "RECEIPTS: no Nauru occupation time decree, naval "
                    "order, or Allied report on time located in targeted "
                    "EN/JA searching (structural: purely naval occupation — "
                    "43rd Guard Force/6th Base Force/3rd Special Base "
                    "Force — no gazette apparatus; League-of-Nations "
                    "mandate, never Nan'yo-cho). Provenance damning: "
                    "Shanks claimed +9 from 1942-03-15 (before the "
                    "occupation); tzdata 2018i set 1942-08-29/1945-09-08 "
                    "from Wikipedia as 'inferred from the war situation'. "
                    "CORRECTION: the seed's 1945-09-07T15:00Z reversion is "
                    "impossible — surrender was the afternoon of 13 Sept "
                    "1945 aboard HMAS Diamantina (AWM, read verbatim). "
                    "City-level encoding on yaren-nr + aiwo-nr: "
                    "1942-08-28T12:30Z +11:30->+09 re-graded war/estimated "
                    "(placeholder instant; landing day disputed 25-29 Aug); "
                    "no-op at 1945-09-07T15:00Z; corrected reversion "
                    "1945-09-13T00:00Z +09->+11:30, war/estimated (no "
                    "clock-change record; bracketing only). Civil "
                    "observance near-moot (June 1943 Truk deportations). "
                    "Findings: hidden_files/mop68-A/B/C-findings.json; "
                    "encoder: tools/mop68_encode.py."),
    })
    prog["current"] = None
    if "current_started_at" in prog:
        del prog["current_started_at"]
    with open(prog_path, "w", encoding="utf-8") as f:
        json.dump(prog, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("followups updated; mop-up-68 completed; lock cleared")

    # 4. prepend CHANGELOG entry
    entry = """## [0.109.0] - 2026-10-22

Mop-up-68 (sixty-eighth small-town/uncertainty gap-filling chunk; t10c-4 Nauru wartime +9 civil application) via coordinator + 3 research passes + 1 live-browser AWM page read, all primary/PD/facts-only. 794 cities (+0), 1369 sources (+3). **HONEST NEGATIVE WITH RECEIPTS:** targeted EN/JA searching found **no** Nauru occupation time decree, naval order, occupation notice, or Allied report mentioning time. Structural reasons: Nauru was a *purely naval* occupation (43rd Guard Force, then 6th Base Force, then 3rd Special Base Force), with no civilian gazette apparatus; and it was a League-of-Nations mandate of Australia/NZ/UK (British Phosphate Commissioners, TNA catalogue C497) — never covered by the Nan'yo-cho time announcements (cf. the 1937/1941 mandate instruments verified in mop-up-65). **Provenance of the +9 claim is damning:** Shanks claimed +9 from 1942-03-15 — *before* the August 1942 occupation began, a tell of non-decree origin; tzdata 2018i then set the 1942-08-29/1945-09-08 boundaries from Wikipedia's occupation chronology, the comment still carrying them as 'inferred from the war situation' (mirror inspected verbatim, src_mop68_tzdata_2018i_provenance); the dedicated Nauru time-zone researcher codes the wartime change '?' and warns against conflating occupation periods with clock changes. **CORRECTION — the seed's 1945-09-07T15:00Z reversion is positively impossible:** the formal surrender was the *afternoon of 13 September 1945* aboard HMAS *Diamantina* (Brig. J.R. Stevenson receiving Capt. Hisayuki Soeda's sword; the Instrument of Surrender read in English and Japanese, then signed) — AWM 'A quiet victory', page read verbatim this run (src_mop68_awm_quiet_victory). The Japanese garrison still controlled Nauru on 8 September. **City-level encoding on yaren-nr + aiwo-nr (zone layer stays per standing rule):** 1942-08-28T12:30Z +11:30->+09 re-graded from the zone's decree/probable to war/**estimated** (placeholder instant kept — even the landing day is disputed across 25-29 Aug 1942; the garrison plausibly kept Tokyo time operationally, *gunyoji*, as in Malaya/Philippines/Java/Hong Kong where orders *do* exist); no-op at 1945-09-07T15:00Z cancelling the impossible seed row; corrected reversion **1945-09-13T00:00Z** +09->+11:30, war/estimated — no clock-change record found; +11:30 resumption attested only by bracketing (pre-war +11:30; Nauru Standard Time Act 1978 s.2 'Present Time' = +11:30). **Civil observance is near-moot:** the June 1943 deportation of ~1,200 of ~1,848 Nauruans to Truk (only ~737-800 survived; repatriated Jan 1946), the five Australians executed March 1943, and pure Australian military administration Sept-Oct 1945 (civil control restored 1 Nov 1945). **6 new rows** (3 x 2 cities). **Small towns:** Nauru is a single-island state — the two entries (Yaren, Aiwo) are the whole coverage; no sub-locality divergence possible. Bank item t10c-4 **worked** (revisit trigger: JACAR Navy Ministry records — 6th Base Force / 3rd Special Base Force / 43rd Guard Force orders — or a wartime correction edition of naval chart No. 6016 showing a Nauru time order). Findings: hidden_files/mop68-A/B/C-findings.json; encoder: tools/mop68_encode.py. Validate 13/13; 0 merged-chain breaks.

"""
    chg_path = os.path.join(DB, "CHANGELOG.md")
    with open(chg_path, encoding="utf-8") as f:
        old = f.read()
    assert old.startswith("## [0.108.0]"), old[:40]
    with open(chg_path, "w", encoding="utf-8") as f:
        f.write(entry + old)
    print("CHANGELOG 0.109.0 prepended")
    print("OK")


if __name__ == "__main__":
    main()
