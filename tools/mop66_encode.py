#!/usr/bin/env python3
"""mop66_encode.py — merge mop-up-66 (t10c-8 Kanton -12 basis follow-through).

All primary/PD/facts-only.

RESULTS (findings: hidden_files/mop66-A/B/C-findings.json, coordinator + 3 researchers):
- Adopting authority for -12: NONE found; silence is systematic. Administrative
  spine primary-verified and all silent on time: EO 7828 (1938-03-03), the
  1939-04-06 US-UK condominium exchange of notes (7 paragraphs), FRUS 1937 d94
  (Lane telegram), Hansard 1938-03-09, FRUS 1938 d69/d74. -12 was de facto
  scheduled/observed time with no discoverable instrument.
- CORRECTION of a prior DB claim: the mop-up-39 "primary fact" that SNL 1937
  attested -12 on 1937-06-08 is DEMOTED. Mitchell (PASP 50(293), Feb 1938)
  reports the June 1937 US National Geographic / US Navy eclipse expedition
  kept HONOLULU time (-10:30) afloat and ashore ("totality began at 8:36 a.m.
  (our time ashore)"). The island was uninhabited; SNL's "7:07 a.m. local"
  was an editorial prediction convention, not observed island time. -12 as
  observed island time is corroborated only from the 1940s (Pan Am scheduled
  service from Jul 1940; PIM 1940-07-15; BCPA 1946-53 timetable leg-time
  arithmetic = exactly -12 against Hawaii's then -10:30; Air Pacific Jul 1971;
  1962 FAA crash logged in "local time") through 1971. Absent 1937-40; thin
  1971-79 (one unverified WXLE radio lead implying -11 in Jan 1973 -> t10c-9).
- No row value changes on kanton-ki (the 1937-08-31T00:00:00Z instant is
  IANA-modeled from first settlement per the 2021 tz-list thread, not a
  documented change; LMT -11:26:53 -> -12 stays estimated).

MERGE: 10 new registry sources; note enrichment on kanton-ki's 1937-08-31
row; correction tail on src_mop39_snl1937; followups t10c-8 worked, t10c-9
WXLE lead banked. 0 new city rows.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from compile_tzdata import regenerate_attributions

DB = os.path.dirname(HERE)

NEW_SOURCES = {
    "src_mop66_mitchell_pasp1938": {
        "id": "src_mop66_mitchell_pasp1938",
        "title": ("Mitchell, S. A. (Feb 1938), 'The Total Eclipse Observed on "
                  "Canton Island', PASP 50(293):23-30 — the June 1937 US "
                  "National Geographic / US Navy eclipse expedition kept "
                  "Honolulu time (-10:30) afloat and ashore on Canton"),
        "url": "https://iopscience.iop.org:443/article/10.1086/124881/pdf",
        "license": ("copyright status unverified (1938 journal article); "
                    "facts only, short fair-use quote, no prose copied"),
        "attribution": ("S. A. Mitchell, Publications of the Astronomical "
                        "Society of the Pacific 50(293), 1938; facts cited "
                        "only"),
        "note": (
            "Primary-grade contemporary expedition report (mop-up-66): "
            "'totality began at 8:36 a.m. (our time ashore)' — the island was "
            "uninhabited; the expedition kept Honolulu time (-10:30). This "
            "DEMOTES the mop-up-39 reading of SNL 1937-05-29 ('7:07 a.m. local "
            "time' = -12): that was an editorial prediction convention for an "
            "uninhabited island, not observed island time. -12 as observed "
            "island time is corroborated only from the 1940s onward."
        ),
    },
    "src_mop66_eo7828": {
        "id": "src_mop66_eo7828",
        "title": ("Executive Order No. 7828 (1938-03-03): placing Canton "
                  "Island and Enderbury Island under the jurisdiction of the "
                  "Secretary of the Interior; Federal Register Vol. 3 No. 46, "
                  "pp. 609-610"),
        "url": "https://archives.federalregister.gov/issue_slice/1938/3/8/609-610.pdf",
        "license": "Public domain (US government)",
        "attribution": "Federal Register (US National Archives)",
        "note": (
            "Primary-read 2026-10-22 (mop-up-66): the US administrative spine "
            "for Canton (EO 7828 = the 1938 Interior jurisdiction order) "
            "contains NO time provision. Systematic silence: none of the "
            "primary administrative instruments for Canton 1937-39 mentions "
            "local time — -12 has no discoverable adopting authority on paper."
        ),
    },
    "src_mop66_us_uk_1939_notes": {
        "id": "src_mop66_us_uk_1939_notes",
        "title": ("April 6, 1939 exchange of notes between the US and UK "
                  "establishing joint administration (condominium) of Canton "
                  "and Enderbury Islands (7-paragraph text)"),
        "url": "https://www.govinfo.gov/content/pkg/SERIALSET-10294_00_00-037-0536-0000/pdf/SERIALSET-10294_00_00-037-0536-0000.pdf",
        "license": "Public domain (US government)",
        "attribution": "govinfo.gov (US Government Publishing Office)",
        "note": (
            "Primary-read 2026-10-22 (mop-up-66): the full 7-paragraph "
            "condominium text contains NO time provision. Administrative spine "
            "silent on time."
        ),
    },
    "src_mop66_hansard_1938_canton": {
        "id": "src_mop66_hansard_1938_canton",
        "title": ("Hansard, HC Deb 9 March 1938, vol 332, cc1870-1: "
                  "Canton and Enderbury Islands (British parliamentary "
                  "record; effective occupation Aug 5, 1937)"),
        "url": "https://api.parliament.uk/historic-hansard/commons/1938/mar/09/canton-and-endebury-islands",
        "license": "Open Parliament Licence",
        "attribution": "UK Parliament (Historic Hansard)",
        "note": (
            "Primary-read 2026-10-22 (mop-up-66): Hansard's account of the "
            "British settlement (effective occupation Aug 5, 1937) has no time "
            "provision. Note: IANA's 1937-08-31 instant for Pacific/Kanton "
            "derives from the Aug 27, 1937 FRUS telegram (HMS Leith leaving "
            "Suva Aug 26), not from a clock-change record — the DB instant is "
            "modeled from first settlement."
        ),
    },
    "src_mop66_frus1938_d69_d74": {
        "id": "src_mop66_frus1938_d69_d74",
        "title": ("FRUS 1938, Vol. II, docs 69 & 74: Phoenix Group "
                  "administrative timeline (British naval party, US colonists)"),
        "url": "https://history.state.gov/historicaldocuments/frus1938v02/d69",
        "license": "Public domain (US government)",
        "attribution": "Office of the Historian, US Department of State",
        "note": (
            "Primary-read 2026-10-22 (mop-up-66): the FRUS Phoenix Group "
            "documents contain NO time provision. Administrative spine silent "
            "on time."
        ),
    },
    "src_mop66_pim_1940_07_15": {
        "id": "src_mop66_pim_1940_07_15",
        "title": ("Pacific Islands Monthly, Vol. X No. 12 (Jul 15, 1940): "
                  "'S. Pacific Airmail Inaugurated at Last' (Pan Am's "
                  "Canton-stopover service)"),
        "url": "https://www.pacificislandsmonthly.com/issues/1940-07-15-nla.obj-315402125.html",
        "license": ("facts only; license of the digitized periodical "
                    "unverified, no prose copied"),
        "attribution": "Pacific Islands Monthly (digitized via National Library of Australia)",
        "note": (
            "Contemporary record (mop-up-66) of Pan Am's Canton-stopover "
            "scheduled service from July 1940 — anchors the start of the "
            "corroborated -12 scheduled-service era (~1940) on Canton."
        ),
    },
    "src_mop66_panam_canton": {
        "id": "src_mop66_panam_canton",
        "title": ("Pan Am Historical Foundation, 'Canton: Critical Stopover' "
                  "(Canton Island as a Pan Am Pacific Clipper base)"),
        "url": "https://www.panam.org/index.php?option=com_content&view=article&id=650:canton-critical-stopover&catid=49:explorations",
        "license": "(c) Pan Am Historical Foundation; facts only, no prose copied",
        "attribution": "Pan Am Historical Foundation",
        "note": (
            "Facts-only lead (mop-up-66): Pan Am's base on Canton Island "
            "(May 1939) and scheduled service (Jul 12/14, 1940) — the most "
            "plausible institutional origin of the de facto -12 observance; "
            "no dated -12 adoption document found."
        ),
    },
    "src_mop66_captains_log_2003": {
        "id": "src_mop66_captains_log_2003",
        "title": ("The Captain's Log, Vol 28 No 1 (Summer 2003), World Airline "
                  "Historical Society: 'Airlines of the South Pacific' "
                  "timetable feature (transcriptions of an undated 1946-53 "
                  "BCPA timetable and an Air Pacific Jul 1971 schedule)"),
        "url": "https://wahsonline.com/wp-content/uploads/2023/12/Captains-Log-Vol-28-No-1.pdf",
        "license": "(c) World Airline Historical Society; facts extracted from scan transcription only",
        "attribution": "World Airline Historical Society",
        "note": (
            "Corroborating timetables (mop-up-66): the 1946-53 BCPA timetable "
            "leg-time arithmetic (Honolulu dep 9:00 p.m. -> Canton arr "
            "5:30 a.m. = exactly -12 against Hawaii's then -10:30) and the "
            "Air Pacific Jul 1971 schedule both attest -12 as scheduled "
            "Canton time. Corroboration window for observed -12: 1940s-1971."
        ),
    },
    "src_mop66_nga_pub126": {
        "id": "src_mop66_nga_pub126",
        "title": ("NGA Sailing Directions (Enroute) Pacific Islands, Pub. 126, "
                  "13th ed. 2025, §4.5 (Canton Island entry: NO time note)"),
        "url": "https://msi.nga.mil/api/publications/download?type=view&key=16694491/SFH00000/Pub126bk.pdf",
        "license": "Public domain (US government)",
        "attribution": "National Geospatial-Intelligence Agency",
        "note": (
            "Negative evidence, checked 2026-10-22 (mop-up-66): the current "
            "edition carries no local-time note for Canton — nautical "
            "publications were a dead end for a mid-century -12 attestation. "
            "H.O. Pub. 166 (1952), the 1992 DMA enroute scan, and the 1978 "
            "Pacific Islands Year Book were access-blocked (403/401/CAPTCHA); "
            "live-browser retry queued."
        ),
    },
    "src_mop66_baaa_n116a": {
        "id": "src_mop66_baaa_n116a",
        "title": ("Bureau of Aircraft Accidents Archives: crash of Lockheed "
                  "L-749A N116A (FAA), Topham/Canton Island, 1962-04-26 "
                  "(accident logged at '1213 local time')"),
        "url": "https://www.baaa-acro.com/city/topham-canton-island",
        "license": "database compilation; facts only, no prose copied",
        "attribution": "Bureau of Aircraft Accidents Archives",
        "note": (
            "Corroboration only (mop-up-66): a 1962 accident report logs "
            "Canton Island time as '1213 local time' — usage of a local time "
            "on Canton in 1962, but the offset is not derivable from it."
        ),
    },
}

MOP66_TAIL = (
    " Mop-up-66 (2026-10-22): CORRECTION — the Science News Letter 'attestation' "
    "is demoted: SNL's '7:07 a.m. local time' was an editorial prediction "
    "convention for an uninhabited island, not observed island time. The only "
    "observed civil time on Canton in June 1937 was Honolulu time (-10:30), kept "
    "by the US National Geographic / US Navy eclipse expedition afloat and "
    "ashore (Mitchell, PASP 50(293), Feb 1938: 'totality began at 8:36 a.m. "
    "(our time ashore)'). No 1937 -10:30 row is encoded (transient expedition/"
    "ship time on an uninhabited island, not island civil time — a row would "
    "mislead). -12 as observed/scheduled island time is corroborated only from "
    "the 1940s (Pan Am scheduled service from Jul 1940; BCPA 1946-53 leg-time "
    "arithmetic = exactly -12 against Hawaii's then -10:30; Air Pacific Jul "
    "1971; 1962 accident logged in local time) through 1971. The adopting "
    "authority remains unidentified and the administrative spine is "
    "systematically silent on time (EO 7828 1938-03-03; 1939-04-06 US-UK "
    "condominium notes; FRUS 1937 d94; FRUS 1938 d69/d74; Hansard 1938-03-09). "
    "The 1937-08-31 instant is IANA-modeled from first settlement (2021 tz-list "
    "thread confirms the derivation), not a documented change; the adoption "
    "window is Aug 1937 -> 1946, most plausibly tied to Pan Am's May 1939 base / "
    "Jul 1940 scheduled service. Row values unchanged (still estimated)."
)

SNL_TAIL = (
    " CORRECTION (mop-up-66, 2026-10-22): the '7:07 a.m. local time' was an "
    "editorial press convention for an uninhabited island, NOT observed island "
    "time. The only observed civil time on Canton in June 1937 was Honolulu "
    "time (-10:30), kept by the US National Geographic / US Navy eclipse "
    "expedition afloat and ashore (Mitchell, PASP 50(293), Feb 1938: "
    "'totality began at 8:36 a.m. (our time ashore)'). -12 as observed island "
    "time is corroborated only from the 1940s (Pan Am scheduled service; BCPA "
    "leg-time arithmetic; Air Pacific Jul 1971) through 1971. See "
    "src_mop66_mitchell_pasp1938."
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
    # correction tail on the SNL entry (honest provenance update)
    snl = reg["src_mop39_snl1937"]
    assert "Mop-up-39:" in snl.get("note", "")
    assert "mop-up-66" not in snl["note"]
    snl["note"] = snl["note"] + SNL_TAIL
    with open(reg_path, "w", encoding="utf-8") as f:
        json.dump(reg, f, indent=1, ensure_ascii=False)
        f.write("\n")
    added = len(reg) - before_src
    print("sources: %d -> %d (+%d)" % (before_src, len(reg), added))
    assert added == 10, "expected exactly 10 new sources, got %d" % added

    regenerate_attributions(DB)
    print("ATTRIBUTIONS.md regenerated")

    # 2. cities.json — read-modify-write (note enrichment only, no row changes)
    cities_path = os.path.join(DB, "data", "cities.json")
    with open(cities_path, encoding="utf-8") as f:
        cities = json.load(f)
    before_keys = len(cities)
    assert before_keys == 794, "city-key count changed unexpectedly: %d" % before_keys

    rows = cities["kanton-ki"]["overrides"]
    assert len(rows) == 2, "unexpected row count on kanton-ki: %d" % len(rows)
    r = rows[1]
    assert r["at_utc"] == "1937-08-31T00:00:00Z", r["at_utc"]
    assert r["offset_before_s"] == -41213 and r["offset_after_s"] == -43200
    assert r["certainty"] == "estimated" and r["source"] == "src_t11_lmt_longitude"
    assert "Mop-up-39:" in r["note"] and "mop-up-66" not in r["note"]
    r["note"] = r["note"] + MOP66_TAIL
    with open(cities_path, "w", encoding="utf-8") as f:
        json.dump(cities, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("cities: %d -> %d (note enrichment on kanton-ki, 0 new rows)" % (
        before_keys, len(cities)))
    assert len(cities) == before_keys

    # 3. followups — t10c-8 worked; bank the WXLE lead on t10c-9
    prog_path = os.path.join(DB, "research_progress.json")
    with open(prog_path, encoding="utf-8") as f:
        prog = json.load(f)
    items = prog["followups"]["items"]
    i8 = items["t10c-8 kanton -12 basis 1937-79"]
    assert i8["status"] == "open"
    i8["status"] = "worked-mop-up-66"
    i8["detail"] = (
        "[Mop-up-66, 2026-10-22] WORKED. CORRECTION: the mop-up-39 'primary "
        "fact' (SNL 1937-05-29 attests -12 on 1937-06-08) is DEMOTED — SNL's "
        "'7:07 a.m. local time' was an editorial prediction convention for "
        "an uninhabited island; the only observed civil time in June 1937 was "
        "Honolulu time (-10:30) kept by the US NGS/US Navy eclipse expedition "
        "afloat and ashore (Mitchell, PASP 50(293) Feb 1938). -12 as observed "
        "island time corroborated only from the 1940s (Pan Am scheduled "
        "service Jul 1940; PIM 1940-07-15; BCPA 1946-53 leg-time arithmetic = "
        "exactly -12 vs Hawaii -10:30; Air Pacific Jul 1971; 1962 FAA crash "
        "in local time) through 1971; absent 1937-40, thin 1971-79. "
        "Administrative spine primary-verified and silent on time (EO 7828, "
        "1939-04-06 US-UK condominium notes, FRUS 1937 d94, FRUS 1938 "
        "d69/d74, Hansard 1938-03-09) — no adopting authority on paper. The "
        "1937-08-31 instant is IANA-modeled from first settlement (2021 "
        "tz-list thread), not a documented change; adoption window Aug 1937 "
        "-> 1946, most plausibly Pan Am's May 1939 base / Jul 1940 service. "
        "0 rows; 2 note enrichments (kanton-ki row + src_mop39_snl1937); 10 "
        "new sources. NGA Pub 126 13th ed carries no Canton time note; "
        "H.O. Pub. 166 (1952) / 1992 DMA enroute / 1978 PI Year Book were "
        "access-blocked (live-browser retry queued)."
    )
    i9 = items["t10c-9 oct-1979 kiribati instruments"]
    assert i9["status"] == "open"
    i9["detail"] = i9["detail"] + (
        " [Mop-up-66, 2026-10-22: NEW LEAD — unverified Radio Heritage "
        "Foundation item (radioheritage.com, page timed out; lead only) "
        "reports AFRTS station WXLE announcing \"It's 9 o'clock\" at 0800 GMT "
        "on 1973-01-17, implying Canton was already -11 in Jan 1973. If "
        "verified (NZ DX Times 1973), the 1979-10-01 -12->-11 row needs "
        "re-examination.]"
    )
    prog["followups"]["date"] = "2026-10-22"
    prog["followups"]["pass"] = "mop-up-66"
    with open(prog_path, "w", encoding="utf-8") as f:
        json.dump(prog, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("followups: t10c-8 worked, t10c-9 WXLE lead banked")

    # 4. prepend CHANGELOG entry
    entry = """## [0.107.0] - 2026-10-22

Mop-up-66 (sixty-sixth small-town/uncertainty gap-filling chunk; t10c-8 Kanton -12 basis follow-through) via coordinator + 3 research passes, all primary/PD/facts-only. 794 cities (+0), 1360 sources (+10). **CORRECTION of a prior DB claim:** the mop-up-39 "primary fact" that Science News Letter 1937-05-29 attested Canton at -12 on 1937-06-08 is **demoted** — SNL's "7:07 a.m. local time" was an editorial prediction convention for an uninhabited island, not observed island time. The only observed civil time on Canton in June 1937 was **Honolulu time (-10:30)**, kept by the US National Geographic / US Navy eclipse expedition afloat and ashore (Mitchell, PASP 50(293), Feb 1938: "totality began at 8:36 a.m. (our time ashore)"). **-12 as observed/scheduled island time is corroborated only from the 1940s** (Pan Am scheduled service from Jul 1940; Pacific Islands Monthly 1940-07-15; the undated 1946-53 BCPA timetable's leg-time arithmetic = exactly -12 against Hawaii's then -10:30; Air Pacific Jul 1971 schedule; the 1962 FAA crash logged in "local time") **through 1971** — absent 1937-40, thin 1971-79. **Adopting authority: none found, and the silence is systematic** — the full administrative spine was primary-verified and is all silent on time: EO 7828 (1938-03-03, Federal Register), the 1939-04-06 US-UK condominium exchange of notes (7 paragraphs, govinfo), FRUS 1937 d94 (Lane telegram), FRUS 1938 d69/d74, Hansard 1938-03-09. The db's 1937-08-31T00:00:00Z instant is IANA-modeled from first settlement (confirmed by the 2021 tz-list thread), not a documented change; the honest adoption window is Aug 1937 -> 1946, most plausibly tied to Pan Am's May 1939 base / Jul 1940 scheduled service. **0 rows** (row values unchanged, still estimated; no -10:30 row encoded — transient expedition/ship time on an uninhabited island is not island civil time); **2 note enrichments** (kanton-ki 1937-08-31 row + the src_mop39_snl1937 registry note, both now carrying the correction). **New lead routed to t10c-9:** an unverified Radio Heritage Foundation item reports AFRTS WXLE announcing "It's 9 o'clock" at 0800 GMT on 1973-01-17 (implying -11 in Jan 1973); if verified it tensions the 1979-10-01 -12->-11 row. NGA Pub 126 13th ed. 2025 carries no Canton time note; H.O. Pub. 166 (1952) / the 1992 DMA enroute scan / the 1978 Pacific Islands Year Book were access-blocked (live-browser retry queued). Findings: hidden_files/mop66-A/B/C-findings.json; encoder: tools/mop66_encode.py. Bank item t10c-8 **worked**. Validate 13/13; 0 merged-chain breaks.

"""
    chg_path = os.path.join(DB, "CHANGELOG.md")
    with open(chg_path, encoding="utf-8") as f:
        old = f.read()
    with open(chg_path, "w", encoding="utf-8") as f:
        f.write(entry + old)
    print("CHANGELOG 0.107.0 prepended")
    print("OK")


if __name__ == "__main__":
    main()
