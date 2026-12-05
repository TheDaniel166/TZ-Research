#!/usr/bin/env python3
"""Mop-up-274 encoder: registry-only. No city rows (0 rows this run).

- Appends the mop-274 K10plus MARC findings to src_worldcat_dolgov_1956.
- Registers src_ndl_bakulin_blinov_1968 (first catalogue record ever located
  for the Bakulin-Blinov 1968 1st edition; coordinator Pass A text-tier find,
  independently confirmed by the parent live-browser leg).
- Regenerates ATTRIBUTIONS.md via compile_tzdata.regenerate_attributions.
- cities.json is NOT touched; the script asserts the city-key count is
  unchanged (833 keys incl. _note == 832 cities).
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
import compile_tzdata  # noqa: E402

DB_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    cities_path = os.path.join(DB_DIR, "data", "cities.json")
    with open(cities_path, encoding="utf-8") as f:
        cities_before = json.load(f)
    assert len(cities_before) == 833, len(cities_before)

    reg_path = os.path.join(DB_DIR, "sources", "registry.json")
    with open(reg_path, encoding="utf-8") as f:
        reg = json.load(f)
    assert "src_worldcat_dolgov_1956" in reg
    assert "src_ndl_bakulin_blinov_1968" not in reg
    n_before = len(reg)

    reg["src_worldcat_dolgov_1956"]["note"] += (
        " Mop-up-274 parent live-browser leg (2026-11-16, 23:17-23:57 EST): "
        "K10plus SRU full MARC for OCoLC 248780516 (ID (DE-627)341879894) "
        "supplies what WorldCat does not — imprint 'Moskva, 1956' with NO "
        "publisher name, and pagination '300: 17 S., 1 Faltkt.' (17 pages + "
        "1 folded map; the map is the subtitle's 'karta chasovykh poyasov "
        "SSSR'). Shelfmarks: SUB Hamburg (DE-18) A 1959/1309; SUB Goettingen "
        "(DE-7) RUb 56. No digitised-copy link (no 856 field). CAUTIONS: (1) "
        "neither WorldCat nor K10plus names G. D. Burdun as editor — "
        "'ed. G.D. Burdun' (IANA tz thread / tzdata comment) is still "
        "uncorroborated; (2) the 17 pp. + folded-map pagination comes from "
        "the 248780516 record and is presumed to describe the same edition "
        "as 1603929648 (no pagination shown). BnF 0 notices; LoC 'No "
        "results'; BL catalogue 'No records found'. No digitised copy "
        "anywhere — the Loktevsky change-list test stays untested; print "
        "access routes are SUB Hamburg A 1959/1309, SUB Goettingen RUb 56, "
        "FU Berlin, National Library of Armenia (reading room / ILL). "
        "KEY ENVIRONMENT FINDING this leg: every Russian/Belarusian "
        "catalogue host was unreachable from the live browser (DNS failure: "
        "search.rsl.ru, rusneb.ru, lib.tsu.ru; timeout/reset: primo.nlr.ru, "
        "cat.gpntb.ru, elib.nlb.by) — transport failures, not negatives; "
        "RSL/NLR Primo/GPNTB, the most likely holders, remain unchecked."
    )

    reg["src_ndl_bakulin_blinov_1968"] = {
        "title": "NDL Search / CiNii record for Bakulin-Blinov 'Sluzhba tochnogo vremeni', 1st edition (Nauka, Moscow, 1968)",
        "url": "https://ndlsearch.ndl.go.jp/en/books/R100000136-I1970304959918807602",
        "license": "catalog record; facts extracted only",
        "attribution": "National Diet Library / CiNii",
        "note": "LEAD ONLY — bibliographic verification (mop-up-274: coordinator Pass A text-tier find, independently confirmed by the parent live-browser leg, 2026-11-16, 23:17-23:40 EST): first catalogue record ever located for the 1968 1st edition. Title: Sluzhba tochnogo vremeni; authors P. I. Bakulin, N. S. Blinov; publisher Izd-vo 'Nauka', Glavnaya redaktsiya fiziko-matematicheskoy literatury; Moskva, 1968; 21 cm; bibliography p. [320]; subject Time-signals; LCC QB221; LC Control Number 71422915; NCID BA8819322X. Sole Japanese holding: Main Library, University of Osaka, ID 06958142918, OPAC https://opac.library.osaka-u.ac.jp/opac/opac_link/bibid/2003010338. No shelfmark/call number and no contents or appendix information in the records — whether the 1st edition's appendix carries a new-boundaries table cannot be answered from catalog metadata alone; the 320 pp. + insert pagination and 3,350 print run are NOT stated in the records. Jisc Library Hub Discover holds only the 1977 2nd edition (British Library, shelfmark RES (XB) PK 44); no 1968 record there. No data ingested. Next step is a physical/ILL read of the appendix (change-list test).",
        "id": "src_ndl_bakulin_blinov_1968",
    }

    with open(reg_path, "w", encoding="utf-8") as f:
        json.dump(reg, f, indent=1, ensure_ascii=False)
        f.write("\n")

    compile_tzdata.regenerate_attributions(DB_DIR)

    with open(cities_path, encoding="utf-8") as f:
        cities_after = json.load(f)
    assert len(cities_after) == len(cities_before) == 833
    print("registry: %d -> %d sources" % (n_before, len(reg)))
    print("cities keys unchanged: %d (832 cities + _note)" % len(cities_after))
    print("ATTRIBUTIONS.md regenerated")


if __name__ == "__main__":
    main()
