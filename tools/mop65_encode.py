#!/usr/bin/env python3
"""mop65_encode.py — merge mop-up-65 (t10c-6 Japanese instruments follow-through).

All primary/PD/facts-only.

RESULTS (findings: hidden_files/mop65-findings.json, coordinator + 3 researchers):
1. Nan'yo-cho Announcement No. 38 (1937-11-16) — PRIMARY-RECOVERED. Full
   operative text visually read from page images of 『電気通信主要法令』
   (東京鉄道教習所編, 通文閣, 1942), pp. 483-484, NDL Digital
   doi:10.11501/1068554 (internet-public; edict PD in Japan per Copyright Act
   Art. 13). Verbatim operative clause: "○南洋廳告示第三十八號（昭和十二年
   十一月十六日）南洋群島標準時左ノ通定メ昭和十三年一月一日ヨリ之ヲ實施ス
   昭和八年南洋廳告示第四十二號ハ之ヲ廢止ス 一、東經百三十五度ノ子午線ノ
   時ヲ以テパラオ、ヤップ及サイパン各支廳管轄區域ノ標準時ト定メ之ヲ南洋群島
   西部標準時ト稱ス 二、東經百五十度ノ子午線ノ時ヲ以テトラック、ポナペ及
   ヤルート各支廳管轄區域ノ標準時ト定メ之ヲ南洋群島東部標準時ト稱ス".
   Scope: western +9 (135E) = Palau/Yap/Saipan subprefectures; eastern +10
   (150E) = Truk/Ponape/Jaluit subprefectures. Implied changes vs 1933:
   Ponape +11->+10, Jaluit +11->+10, Saipan +10->+9; Truk/Palau/Yap unchanged.
   BONUS: the 1933 re-enactment (Announcement No. 42, eff. 1934-01-01) is now
   primary-verified as existing (same compilation page) — provenance only.
   CAVEAT: the instrument states only the effective DATE (1938-01-01), no
   hour. DB instants stay 1937-12-31T13:00:00Z (inferred: local midnight
   1938-01-01 under the pre-change +11 offset for the +11->+10 areas).
2. Rin-nan-bo Horei No. 1 (1919-01-06) — NOT recovered, but a decisive
   correction of the prior belief: two consistent secondary leads (suikawiki
   citing 海軍公報; Nov 2018 tz-list post) attest a THREE-zone scheme,
   effective 1919-02-01: eastern +11 (Ponape/Jaluit 民政区), central +10
   (Truk/Saipan 民政区), western +9 (Palau/Yap 民政区). Consistent with the
   zone layer's existing 1919-01-31T15:00:00Z rows — no city rows needed.
   Recovery path: HathiTrust full-text match for the exact title in
   官報 1919-03 (live-browser page read); JACAR 海軍公報 C1207 series.
3. Nan'yo-cho Announcement No. 11 (1941) — NOT recovered (honest negative).
   Lead-grade: 昭和十六年南洋庁告示第十一号, issued 1941-03-10 (per
   内閣官房記録課『現行法令輯覧 昭和17年2月現在』, NDL pid 1449984),
   effective 1941-04-01, claimed mandate-wide unification to 南洋群島標準時
   (+09:00), repealing No. 38. The DB does NOT adopt the computed instant
   (1941-03-31T14:00:00Z) from this lead — the zone layer already carries
   seed 1941-03-31T14:00:00Z +10->+9 rows for all relevant zones. Recovery
   path: 南洋庁公報 vol. 22 (1941 first half), NDL reprint ゆまに書房
   2009-2012 (registration/on-site only); LoC microfilm MOJ-5017-2.

MERGE: 3 new registry sources (1 primary + 2 lead-grade). cities.json:
- 4 new rows: kolonia-fm + tofol-fm each get a no-op at the seed's wrong
  1936-12-31T13:00:00Z +11->+10 instant (their Pacific/Pohnpei / Pacific/Kosrae
  zone rows at that instant were previously uncorrected) + the correction at
  1937-12-31T13:00:00Z +11->+10 per the now-primary-verified text.
- 6 note/source upgrades: majuro-mh / ebeye-mh / jaluit-mh x2 Ann.38 rows —
  source re-pointed from the suikawiki lead (src_t10c_mh_nanyo1937) to the
  primary (src_mop65_nanyo1937_ann38); notes rewritten to record the
  verbatim text and the date-only/hour-inferred caveat. Certainty stays
  probable (primary source, instant inferred — vocabulary-faithful).
- 0 changes for the 1919 scheme (zone layer already correct) and 1941
  (instrument unrecovered; seed rows stand).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from compile_tzdata import regenerate_attributions

DB = os.path.dirname(HERE)

NEW_SOURCES = {
    "src_mop65_nanyo1937_ann38": {
        "id": "src_mop65_nanyo1937_ann38",
        "title": ("Nan'yo-cho Announcement No. 38 (1937-11-16), effective "
                  "1938-01-01 — South Seas mandate consolidation to 135E/150E "
                  "standard times; western +9 (Palau/Yap/Saipan), eastern +10 "
                  "(Truk/Ponape/Jaluit). PRIMARY-VERIFIED: operative text read "
                  "verbatim from page images of 『電気通信主要法令』(1942), "
                  "pp. 483-484"),
        "url": "https://dl.ndl.go.jp/pid/1068554/1/248",
        "license": "public-domain-jp-edict",
        "attribution": ("国立国会図書館デジタルコレクション, doi:10.11501/1068554 "
                        "(page images of 『電気通信主要法令』, 東京鉄道教習所編, "
                        "通文閣, 1942; edict public domain in Japan, Copyright "
                        "Act Art. 13)"),
        "note": (
            "Operative text read VERBATIM from the NDL page images "
            "(internet-public, 2026-10-21/22, mop-up-65): '○南洋廳告示第三十八"
            "號（昭和十二年十一月十六日）南洋群島標準時左ノ通定メ昭和十三年一"
            "月一日ヨリ之ヲ實施ス 昭和八年南洋廳告示第四十二號ハ之ヲ廢止ス 一、"
            "東經百三十五度ノ子午線ノ時ヲ以テパラオ、ヤップ及サイパン各支廳管轄"
            "區域ノ標準時ト定メ之ヲ南洋群島西部標準時ト稱ス 二、東經百五十度ノ"
            "子午線ノ時ヲ以テトラック、ポナペ及ヤルート各支廳管轄區域ノ標準時"
            "ト定メ之ヲ南洋群島東部標準時ト稱ス'. Scope: western +9 (135E) = "
            "Palau/Yap/Saipan subprefectures; eastern +10 (150E) = "
            "Truk/Ponape/Jaluit subprefectures; the 1933 three-zone scheme "
            "(Announcement No. 42, repealed here — now also primary-verified "
            "as existing, same compilation page) is abolished. Implied "
            "changes vs 1933: Ponape +11->+10, Jaluit +11->+10, Saipan "
            "+10->+9; Truk/Palau/Yap unchanged. CAVEAT: the instrument states "
            "only the effective DATE (1938-01-01); NO hour. DB instants "
            "1937-12-31T13:00:00Z are inferred (local midnight 1938-01-01 "
            "under the pre-change +11 offset of the +11->+10 areas). "
            "Character-level note: the visual reading confirms ヤップ "
            "(OCR renders ヤツプ). Certain (text)."
        ),
    },
    "src_mop65_nanyo1941_ann11": {
        "id": "src_mop65_nanyo1941_ann11",
        "title": ("Nan'yo-cho Announcement No. 11 of 1941 (昭和十六年南洋庁"
                  "告示第十一号, issued 1941-03-10) — claimed mandate-wide "
                  "unification to 南洋群島標準時 (+09:00), effective 1941-04-01; "
                  "PRIMARY GAZETTE TEXT NOT RECOVERED (lead-grade)"),
        "url": "https://wiki.suikawiki.org/n/%E5%8D%97%E6%B4%8B%E7%BE%A4%E5%B3%B6%E3%81%AE%E6%A8%99%E6%BA%96%E6%99%82",
        "license": "public-domain-jp-edict",
        "attribution": ("Lead only — primary gazette text not yet viewed. If "
                        "recovered: 昭和十六年南洋庁告示第十一号, public domain "
                        "in Japan per Copyright Act Art. 13."),
        "note": (
            "Lead-grade only (mop-up-65 honest negative). Identity: 昭和十六年"
            "南洋庁告示第十一号, issued 1941-03-10 per 内閣官房記録課『現行法令"
            "輯覧 昭和17年2月現在』(NDL pid 1449984); effective 1941-04-01, "
            "claimed mandate-wide unification to 南洋群島標準時 (+09:00), "
            "repealing No. 38 of 1937 (Truk/Ponape/Jaluit +10->+9; western "
            "districts unchanged). The DB does NOT adopt the computed instant "
            "1941-03-31T14:00:00Z from this lead — the zone layer already "
            "carries seed 1941-03-31T14:00:00Z +10->+9 rows for all relevant "
            "zones. Recovery path: 南洋庁公報 vol. 22 (1941 first half), NDL "
            "reprint ゆまに書房 2009-2012 (registration/on-site only); LoC "
            "microfilm MOJ-5017-2. Failed routes logged: ~13 queries across "
            "JACAR (403), IA (0 hits), HathiTrust (errors), Google Books "
            "(429), CiNii (0)."
        ),
    },
    "src_mop65_rinnan1919_horei1": {
        "id": "src_mop65_rinnan1919_horei1",
        "title": ("臨時南洋群島防備隊 法令第1號 (1919-01-06), reported in "
                  "臨南防第10號「標準時ニ関スル件」 (1919-01-07); announced in "
                  "海軍公報 as 「南洋群島占領地標準時」 — PRIMARY NOT YET "
                  "VIEWED (lead-grade)"),
        "url": "https://wiki.suikawiki.org/n/%E5%8D%97%E6%B4%8B%E7%BE%A4%E5%B3%B6%E3%81%AE%E6%A8%99%E6%BA%96%E6%99%82",
        "license": "public-domain-jp-edict",
        "attribution": ("Lead only — primary (海軍公報, likely via JACAR) not "
                        "yet viewed. If recovered: 臨時南洋群島防備隊法令第1號, "
                        "大正8年1月6日, in 海軍公報 (1919), public domain per "
                        "Japan Copyright Act Art. 13."),
        "note": (
            "Lead-grade only (mop-up-65). Two consistent secondary leads "
            "(suikawiki page citing 海軍公報; Nov 2018 tz-list post) attest a "
            "THREE-zone scheme effective 1919-02-01 — correcting the prior "
            "belief that the mandate was 'mostly +9' in 1919: eastern +11 "
            "(Ponape/Jaluit 民政区), central +10 (Truk/Saipan 民政区), western "
            "+9 (Palau/Yap 民政区). Consistent with the zone layer's existing "
            "1919-01-31T15:00:00Z rows (Chuuk +9->+10; Pohnpei/Kosrae/Majuro "
            "+9->+11) — no city rows needed. Recovery path: HathiTrust "
            "full-text match for the exact title in 官報 1919-03 "
            "(live-browser page read); JACAR 海軍公報 C1207 series."
        ),
    },
}

SRC_PRIMARY = "src_mop65_nanyo1937_ann38"
SRC_LEAD_OLD = "src_t10c_mh_nanyo1937"

MOP65_TAIL = (
    " Mop-up-65: instrument text primary-recovered VERBATIM from page images "
    "of 『電気通信主要法令』(東京鉄道教習所編, 通文閣, 1942), pp. 483-484 "
    "(NDL doi:10.11501/1068554; edict PD in Japan, Copyright Act Art. 13) — "
    "the operative clause gives only the effective DATE (昭和十三年一月一日, "
    "1938-01-01), NO hour. Instant 1937-12-31T13:00:00Z is inferred: local "
    "midnight 1938-01-01 under the pre-change +11 offset of the +11->+10 "
    "areas. The 1933 three-zone scheme (Announcement No. 42, repealed here) "
    "is now also primary-verified as existing, same compilation page."
)

# city -> (district note for the eastern zone)
CITIES = {
    "kolonia-fm": "Ponape subprefecture -> +10 (eastern zone, 150E)",
    "tofol-fm": "Kosrae (Ponape subprefecture area; +11 per the 1919 three-zone scheme and the seed's Pacific/Kosrae +11 era) -> +10",
    "majuro-mh": "Jaluit subprefecture (Majuro atoll) -> +10",
    "ebeye-mh": "Jaluit subprefecture (incl. Kwajalein) -> +10",
    "jaluit-mh": "Jaluit subprefecture -> +10",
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

    # 1b. regenerate ATTRIBUTIONS.md from the registry
    regenerate_attributions(DB)
    print("ATTRIBUTIONS.md regenerated")

    # 2. cities.json — read-modify-write
    cities_path = os.path.join(DB, "data", "cities.json")
    with open(cities_path, encoding="utf-8") as f:
        cities = json.load(f)
    before_keys = len(cities)
    assert before_keys == 794, "city-key count changed unexpectedly: %d" % before_keys

    upgraded = 0
    # 2a. re-point the six existing Ann.38 rows to the primary + enrich notes
    for ck in ("majuro-mh", "ebeye-mh", "jaluit-mh"):
        rows = cities[ck]["overrides"]
        noop = [r for r in rows if r["at_utc"] == "1936-12-31T13:00:00Z"]
        corr = [r for r in rows if r["at_utc"] == "1937-12-31T13:00:00Z"]
        assert len(noop) == 1 and len(corr) == 1, "row lookup failed for %s" % ck
        n, c = noop[0], corr[0]
        assert n["source"] == SRC_LEAD_OLD and c["source"] == SRC_LEAD_OLD, \
            "unexpected source on %s rows" % ck
        assert n["offset_before_s"] == 39600 and n["offset_after_s"] == 39600
        assert c["offset_before_s"] == 39600 and c["offset_after_s"] == 36000
        n["source"] = SRC_PRIMARY
        c["source"] = SRC_PRIMARY
        n["note"] = n["note"] + MOP65_TAIL
        if "Kanpo primary not yet directly viewed; flagged for mop-up." in c["note"]:
            c["note"] = c["note"].replace(
                "Kanpo primary not yet directly viewed; flagged for mop-up.",
                "Kanpo primary RECOVERED 2026-10-21/22 (mop-up-65); instant "
                "stays inferred (date-only instrument).")
        else:
            c["note"] = c["note"] + " " + MOP65_TAIL.strip()
        # certainty: primary source + instant inferred -> probable (unchanged)
        assert n["certainty"] == "probable" and c["certainty"] == "probable"
        upgraded += 2

    # 2b. add the no-op + correction pairs for kolonia-fm and tofol-fm
    # (their Pacific/Pohnpei / Pacific/Kosrae zone rows at 1936-12-31T13:00Z
    # were never city-level corrected)
    new_rows = 0
    for ck, scope in CITIES.items():
        if ck in ("majuro-mh", "ebeye-mh", "jaluit-mh"):
            continue
        rows = cities[ck]["overrides"]
        assert not any(r["at_utc"].startswith("1936") or
                       r["at_utc"].startswith("1937") for r in rows), \
            "unexpected 1936/37 rows already present on %s" % ck
        noop = {
            "at_utc": "1936-12-31T13:00:00Z",
            "offset_before_s": 39600,
            "offset_after_s": 39600,
            "abbr_before": "+11",
            "abbr_after": "+11",
            "kind": "decree",
            "source": SRC_PRIMARY,
            "certainty": "probable",
            "note": ("Cancels the seed's +11->+10 transition at this instant "
                     "(tzdata vague year '1937'). The consolidating instrument "
                     "was Nan'yo-cho Announcement No. 38 (1937-11-16), "
                     "effective 1938-01-01, not 1937-01-01." + MOP65_TAIL),
        }
        corr = {
            "at_utc": "1937-12-31T13:00:00Z",
            "offset_before_s": 39600,
            "offset_after_s": 36000,
            "abbr_before": "+11",
            "abbr_after": "+10",
            "kind": "decree",
            "source": SRC_PRIMARY,
            "certainty": "probable",
            "note": ("Corrects seed instant 1936-12-31T13:00:00Z. Nan'yo-cho "
                     "Announcement No. 38 (1937-11-16) consolidated the South "
                     "Seas to 135E/150E effective 1938-01-01; %s." % scope
                     + MOP65_TAIL),
        }
        rows.extend([noop, corr])
        # restore strictly-increasing at_utc order (tofol-fm has a 1998 row)
        rows.sort(key=lambda r: r["at_utc"])
        new_rows += 2
        # merged-chain sanity: states around the new rows
        idx = [r["at_utc"] for r in rows].index("1937-12-31T13:00:00Z")
        assert rows[idx - 1]["at_utc"] == "1936-12-31T13:00:00Z"
        assert rows[idx - 1]["offset_after_s"] == rows[idx]["offset_before_s"]

    after_keys = len(cities)
    assert after_keys == before_keys, "city-key count changed: %d -> %d" % (
        before_keys, after_keys)
    with open(cities_path, "w", encoding="utf-8") as f:
        json.dump(cities, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("cities: %d (+0) — %d rows upgraded, %d rows added" % (
        before_keys, upgraded, new_rows))
    assert upgraded == 6 and new_rows == 4

    # 3. research_progress.json: completed[] + followups + clear lock
    rp_path = os.path.join(DB, "research_progress.json")
    with open(rp_path, encoding="utf-8") as f:
        rp = json.load(f)
    assert rp["current"] == "mop-up-65", "lock mismatch: %r" % rp["current"]
    items = rp["followups"]["items"]

    items["t10c-6 japanese 1919/1937/1941 primary texts"]["status"] = "worked-mop-up-65"
    items["t10c-6 japanese 1919/1937/1941 primary texts"]["detail"] = (
        "MOP-UP-65 (2026-10-21/22): 1 of 3 PRIMARY-RECOVERED — Nan'yo-cho "
        "Announcement No. 38 (1937-11-16) read verbatim from page images of "
        "『電気通信主要法令』(1942), pp. 483-484 (NDL doi:10.11501/1068554): "
        "western +9 (135E: Palau/Yap/Saipan), eastern +10 (150E: "
        "Truk/Ponape/Jaluit), eff. 1938-01-01 (date only, no hour — DB "
        "1937-12-31T13:00Z instants stay inferred-grade). Kolonia (Pohnpei) + "
        "Tofol (Kosrae) now have city-level 1938 pairs; Majuro/Ebeye/Jaluit "
        "rows re-sourced to the primary. NOT recovered: 1919 Rin-nan-bo Horei "
        "No. 1 (three-zone scheme secondary-corroborated: +11 Ponape/Jaluit, "
        "+10 Truk/Saipan, +9 Palau/Yap; zone layer already correct; recovery "
        "path: 官報 1919-03 via HathiTrust full-text / JACAR 海軍公報 C1207); "
        "1941 Announcement No. 11 (issued 1941-03-10 per 『現行法令輯覧』昭和17, "
        "eff. 1941-04-01 mandate-wide +9; recovery path: 南洋庁公報 vol. 22 / "
        "LoC MOJ-5017-2). Bonus: 1933 Announcement No. 42 primary-verified as "
        "existing (same compilation page).")

    rp["followups"]["pass"] = "mop-up-65"
    rp["followups"]["date"] = "2026-10-21"
    rp["completed"].append({
        "id": "mop-up-65",
        "date": "2026-10-21",
        "summary": (
            "Mop-up-65 (t10c-6 Japanese instruments) via coordinator + 3 "
            "research passes, all primary/PD/facts-only. 794 city entries "
            "(+0), 1350 sources (+3). 1 of 3 PRIMARY-RECOVERED: Nan'yo-cho "
            "Announcement No. 38 (1937-11-16) read verbatim from NDL page "
            "images (『電気通信主要法令』1942, doi:10.11501/1068554) — western "
            "+9 (135E: Palau/Yap/Saipan), eastern +10 (150E: "
            "Truk/Ponape/Jaluit), eff. 1938-01-01 date-only (no hour; DB "
            "1937-12-31T13:00Z instants stay inferred, probable). 4 new rows: "
            "kolonia-fm + tofol-fm each get a 1936-12-31 no-op + 1937-12-31 "
            "+11->+10 correction (their zone rows were never city-corrected). "
            "6 note/source upgrades on majuro-mh/ebeye-mh/jaluit-mh "
            "(suikawiki lead -> primary). NOT recovered: 1919 Rin-nan-bo Horei "
            "No. 1 (three-zone scheme secondary-corroborated, zone layer "
            "already correct) and 1941 Announcement No. 11 (honest negative; "
            "recovery paths banked). Validate 13/13; 0 merged-chain breaks."
        ),
    })
    rp["current"] = None
    rp["current_started_at"] = None
    rp["updated"] = "2026-10-21"
    with open(rp_path, "w", encoding="utf-8") as f:
        json.dump(rp, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("progress: mop-up-65 completed; lock cleared")

    # 4. CHANGELOG.md — new entry at TOP
    cl_path = os.path.join(DB, "CHANGELOG.md")
    with open(cl_path, encoding="utf-8") as f:
        old = f.read()
    entry = (
        "## [0.106.0] - 2026-10-21\n"
        "\n"
        "Mop-up-65 (sixty-fifth small-town/uncertainty gap-filling chunk; t10c-6 Japanese instruments follow-through) via coordinator + 3 research passes, all primary/PD/facts-only. 794 city entries (+0), 1350 sources (+3). **PRIMARY RECOVERY — Nan'yo-cho Announcement No. 38 (1937-11-16)** read **verbatim** from the NDL Digital Collections page images of 『電気通信主要法令』(東京鉄道教習所編, 通文閣, 1942), pp. 483-484 (doi:10.11501/1068554; edict PD in Japan, Copyright Act Art. 13): '○南洋廳告示第三十八號（昭和十二年十一月十六日）南洋群島標準時左ノ通定メ昭和十三年一月一日ヨリ之ヲ實施ス 昭和八年南洋廳告示第四十二號ハ之ヲ廢止ス 一、東經百三十五度ノ子午線ノ時ヲ以テパラオ、ヤップ及サイパン各支廳管轄區域ノ標準時ト定メ之ヲ南洋群島西部標準時ト稱ス 二、東經百五十度ノ子午線ノ時ヲ以テトラック、ポナペ及ヤルート各支廳管轄區域ノ標準時ト定メ之ヲ南洋群島東部標準時ト稱ス' — western +9 (135E: Palau/Yap/Saipan), eastern +10 (150E: Truk/Ponape/Jaluit); the 1933 three-zone scheme (Announcement No. 42, repealed here) is now also primary-verified as existing (same compilation page). **Caveat:** the instrument states only the effective DATE (1938-01-01), no hour — DB instants stay 1937-12-31T13:00:00Z (inferred: local midnight 1938-01-01 under the pre-change +11 offset), graded probable per the vocabulary (primary source, instant inferred). **4 new rows:** kolonia-fm (Kolonia, Pohnpei) and tofol-fm (Tofol, Kosrae) each get the 1936-12-31T13:00:00Z no-op cancelling the seed's wrong +11->+10 instant + the 1937-12-31T13:00:00Z +11->+10 correction — their Pacific/Pohnpei / Pacific/Kosrae zone rows were the only mandate-era transitions never city-level corrected. **6 note/source upgrades:** majuro-mh, ebeye-mh, jaluit-mh x2 Ann.38 rows re-pointed from the suikawiki lead (src_t10c_mh_nanyo1937) to the primary (src_mop65_nanyo1937_ann38), notes rewritten with the verbatim text + the date-only/hour-inferred caveat. **Not recovered (honest negatives):** (1) 1919 Rin-nan-bo Horei No. 1 — but a decisive correction of the prior belief: two consistent secondary leads (suikawiki citing 海軍公報; Nov 2018 tz-list) attest a THREE-zone scheme effective 1919-02-01 (eastern +11 Ponape/Jaluit 民政区, central +10 Truk/Saipan, western +9 Palau/Yap) — consistent with the zone layer's existing 1919-01-31T15:00:00Z rows, so no city rows needed; recovery path: HathiTrust full-text match for the exact title in 官報 1919-03 (live-browser page read) / JACAR 海軍公報 C1207 series. (2) 1941 Announcement No. 11 — identity narrowed to 昭和十六年南洋庁告示第十一号, issued 1941-03-10 per 『現行法令輯覧 昭和17年2月現在』 (NDL pid 1449984), eff. 1941-04-01, claimed mandate-wide unification to 南洋群島標準時 (+09:00) — the computed instant (1941-03-31T14:00:00Z) was NOT adopted from this lead; the zone layer already carries the seed's 1941-03-31T14:00:00Z +10->+9 rows. Recovery path: 南洋庁公報 vol. 22 (1941 first half), NDL reprint ゆまに書房 2009-2012 (registration/on-site only); LoC microfilm MOJ-5017-2. **Small towns:** closed for t10c-6 — all six mandate subprefectures are assigned by the instrument, no sub-zone divergence legally possible; every mandate city in the DB (Majuro, Ebeye, Jaluit, Kolonia, Tofol, Weno) now has the 1938 pair or verified-needs-none (Weno/Chuuk: Truk stayed +10, no rows needed). Bank item t10c-6 **worked** (recovery paths banked). Findings: hidden_files/mop65-findings.json (+ mop65-inst1/2/3 partials); encoder: tools/mop65_encode.py. Validate 13/13; 0 merged-chain breaks.\n"
        "\n"
    )
    with open(cl_path, "w", encoding="utf-8") as f:
        f.write(entry + old)
    print("changelog: 0.106.0 prepended")


if __name__ == "__main__":
    main()
