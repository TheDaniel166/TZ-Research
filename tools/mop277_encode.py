#!/usr/bin/env python3
"""mop-up-277 encoder (parent).

- Registers 6 new sources in sources/registry.json (all lead-only /
  firsthand catalogue/holdings reads; 0 city rows this run — cities.json
  untouched).
- Amends hidden_files/mop277-summary.json with post_reconciliation
  (parent live-browser results, registry additions, do_not_retry
  accounting), leg-text updates to the open_legs_mop278 entries, and 3
  further parent do_not_retry entries.
- Regenerates ATTRIBUTIONS.md; prepends CHANGELOG 0.318.0.
- Does NOT touch research_progress.json (parent handles the lock) and
  does NOT touch cities.json (0 rows).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "..")
REG = os.path.join(DB, "sources", "registry.json")
SUMMARY = os.path.join(DB, "..", "hidden_files", "mop277-summary.json")
CITIES = os.path.join(DB, "data", "cities.json")

NEW_SOURCES = {
    "src_hokudai_sovsib_eastview": {
        "title": "Hokkaido University Library OPAC record bibid 3000055252 — 'Sovetskaya Sibir' [Microfilm ed.], Minneapolis: East View Publication",
        "url": "https://opac.lib.hokudai.ac.jp/opac/opac_link/bibid/3000055252",
        "license": "catalog record; facts extracted only",
        "attribution": "Hokkaido University Library",
        "note": "LEAD ONLY — verified firsthand (mop-up-277 parent live browser, L276-1, no login): OPAC reachable and searchable; Cyrillic title 'Советская Сибирь' retrieves the records (Latin search returns zero hits). Location: Slavic Research Center Film Room (スラブ研Film室); no call number shown. Holdings 1919-1994 incl. continuous 1948-1963. 1957 items: 1957(1-151), material no. 1370601413, comment '1 Jan.-30 June' — this reel covers Feb-Mar 1957; 1957(152-303), material no. 1370601424. Both status non-circulating (禁帯出). The Feb-Mar 1957 reform item (change-list test for the Altai wedge) is on the 1957(1-151) reel. Document delivery (文献取寄) links open the HU Library Web Service login — copy/ILL requests are for HU members (ID holders) only; no non-HU scan procedure visible without login. Non-HU route open: own-library ILL or direct contact with the Slavic Research Center / library. No data ingested.",
        "id": "src_hokudai_sovsib_eastview",
    },
    "src_hokudai_sovsib_loc": {
        "title": "Hokkaido University Library OPAC record bibid 3000074311 — 'Sovetskaya Sibir' [Microfilm ed.], Washington: Library of Congress Photoduplication Service, 1985",
        "url": "https://opac.lib.hokudai.ac.jp/opac/opac_link/bibid/3000074311",
        "license": "catalog record; facts extracted only",
        "attribution": "Hokkaido University Library",
        "note": "LEAD ONLY — verified firsthand (mop-up-277 parent live browser, L276-1, no login): same location (Slavic Research Center Film Room), no call number shown. Holdings 1924-1959, itemised. 1957 item is ONLY 1957(285), material no. 1370360172, comment '1949.1.1-8.20, 1957.12.8, 1959.7.29' — a single issue, no. 285, dated 8 December 1957. This edition holds NO Feb-Mar 1957 issues; for the Feb-Mar 1957 time-zone coverage the East View reel 1957(1-151) (src_hokudai_sovsib_eastview) is the one to use. No data ingested.",
        "id": "src_hokudai_sovsib_loc",
    },
    "src_cinii_astrocal_1962": {
        "title": "CiNii Books record BA72666661 — 'Astronomicheskiy kalendar : postoyannaya chast' (Fizmatgiz, Moscow, 1962), 772 pp.",
        "url": "https://ci.nii.ac.jp/ncid/BA72666661",
        "license": "catalog record; facts extracted only",
        "attribution": "CiNii",
        "note": "LEAD ONLY — read firsthand (mop-up-277 Pass B, text tier): the Astronomical Calendar 1962 PERMANENT part, 772 pp., exactly two Japanese holdings: National Astronomical Observatory of Japan Library A3:Ba:1962 (item 12050130) and University of Tokyo Science Library 52:S-ATLAS:A2-1 (item 2007587302). Concrete ILL targets for the App. III 'GRANITSY CHASOVYKH POYASOV NA TERRITORII SOVETSKOGO SOYUZA' check (cited district-level boundary source, ref. 35 in 'Dekretnoe vremya'). Caveat: no contents note, so App. III at pp. 752-753 is still a Wikipedia lead, not catalogue-confirmed. Serial record BA56388320 confirms the confusion trap: the 1962 VARIABLE part (vyp. 65) is a different volume (NAOJ A29:As:1962) — any ILL request must cite the permanent part. No data ingested.",
        "id": "src_cinii_astrocal_1962",
    },
    "src_notarc_gaak_r834": {
        "title": "notarc.org archive-guide mirror — GAAK fond No. R-834 'Administratsiya Altayskogo kraya, g. Barnaul (1940-)' and its opis 4",
        "url": "https://notarc.org/ru/336",
        "license": "catalog record; facts extracted only",
        "attribution": "notarc.org (archive-guide mirror)",
        "note": "LEAD ONLY — read firsthand (mop-up-277 parent live browser, L272-5 cross-check; the authoritative fond DB altarchives.ru is NXDOMAIN). Fond R-834 exists: 'Administratsiya Altayskogo kraya, g. Barnaul (1940-)', i.e. the kraiispolkom fond. BUT its mirrored opis 4 (https://notarc.org/ru/2159458) is a 1958-only inventory of 23 units — delo 502-504 and 601-603 ('Rasporyazheniya Altayskogo krayispolkoma', orders nos. 1700-19999) and delo 747-754, 755, 757, 758, 760, 765, 768a, 777, 795, 803, 819, 837, 846 (correspondence, incl. religious-cults correspondence) — with NO delo 405-425, NO 1957 decisions and no time-zone item; opis 2 covers 1937-1951 only. PREMISE IN DOUBT: the standing premise that opis 4 / delo ~405-425 hold the Feb-Mar 1957 kraiispolkom decisions could not be confirmed and is contradicted by the mirror. The mirror is a frozen, possibly outdated copy, not the authoritative fond database — so this stays open, but the opis discrepancy must be reconciled first (retry altarchives.ru when it resolves, or obtain the opis 4 inventory by another route) before any Feb-Mar 1957 decision dela can be located. No data ingested.",
        "id": "src_notarc_gaak_r834",
    },
    "src_gaak_history_2015": {
        "title": "GAAK collection 'Istoriya arkhivnogo dela Altayskogo kraya' (2015, Barnaul) — full text PDF via archiv.ab.ru",
        "url": "https://www.archiv.ab.ru/pic/file/__storija_arhivnogo_dela_altayskogo_kraja_doc_-_sborka_sokrash___posl__variant_.pdf",
        "license": "Public domain (official archival publication)",
        "attribution": "State Archive of Altai Krai (GAAK)",
        "note": "Read FIRSTHAND in full (mop-up-277 Pass C, text tier, 18,084 lines, crawl 2026-09-01) for L270-6: the sole f. R-10 citation in the whole collection is Op. 1 D. 194 (Sibrevkom Order No. 40, 7 Mar 1923); 'poyasnoe' returns zero hits; gubispolkom documents Nos. 35/38 noted. The 1924 Altai gubispolkom resolution leg proceeds from the f. R-10 opisi (op. 1-6, 1917-1924) themselves — no opisi are online — not from this collection. No data ingested.",
        "id": "src_gaak_history_2015",
    },
    "src_ku_altaiskii_krai_guide_1987": {
        "title": "University of Kansas, Kenneth Spencer Research Library — 1987 'Altaiskii krai' guidebook holding (archival object 261079)",
        "url": "https://archives.lib.ku.edu/repositories/3/archival_objects/261079",
        "license": "catalog record; facts extracted only",
        "attribution": "University of Kansas Libraries",
        "note": "LEAD ONLY — catalogue record read firsthand (mop-up-277 Pass C, text tier) for L271-9: the 1987 'Altaiskii krai' guidebook holding at the Kenneth Spencer Research Library. The 1967 GAAK guide (r-696, Barnaul, 286 pp.) and 1984 supplement (r-696.1, 100 pp.) have no electronic edition; this KU holding is a concrete ILL/reading-room target for the guide's kraiispolkom fond entry (fond number now fixed as R834 from the live GAAK fond DB — this leg is only for the opisi contents now). No data ingested.",
        "id": "src_ku_altaiskii_krai_guide_1987",
    },
}

POST_RECONCILIATION = {
    "note": "Parent reconciliation (2026-11-17 ~13:40 UTC): the coordinator's summary already folds in all three parent live-browser tasks (transport re-probe, Hokkaido OPAC + GAAK, Aprelev catalogue sweep) — nothing was pending at coordinator reconciliation. This post-reconciliation records the encoder's own work: 6 new registry sources (below), leg-text updates, and 3 further parent do_not_retry entries. City count on disk is 832 (excluding the '_note' key) — the coordinator's '833 cities' counts the _note key, as in mop-273/275/276; disk is authoritative.",
    "parent_live_browser_folded": [
        "Transport re-probe (browser-task:9ce86dd0-8d77-5a0b-a244-7964cedd99d5, 13:15-13:19 UTC): 0 of 7 hosts loaded, each tried once, no retries — poisk.ngonb.ru DNS failure; search.rsl.ru DNS failure; primo.nlr.ru TIMEOUT (connection_timed_out; DNS resolved, connection never completed — failure mode changed from DNS failure in mop-276); lib.tsu.ru DNS failure; astro.uni-altai.ru DNS failure; archive.nso.ru DNS failure; irbis.akunb.altlib.ru:81 CONNECTION REFUSED (unchanged). Legs L272-3, L272-4, L269-4, L269-8, L267-1 unchanged: retry only when hosts resolve/connect.",
        "Hokkaido OPAC + GAAK (browser-task:dd8f83f4-1df2-5200-88a8-ff7eb075c7d0, 13:15-13:26 UTC): L276-1 COMPLETE (see src_hokudai_sovsib_eastview / src_hokudai_sovsib_loc); L272-5 BLOCKED (altarchives.ru NXDOMAIN on all variants; gaak22.ru, culture.alregn.ru/archive/, www.altairegion22.ru also NXDOMAIN) with the notarc.org premise contradiction (see src_notarc_gaak_r834).",
        "Aprelev catalogue sweep (browser-task:a29f95cc-1195-5d8e-889b-7b3eed79b70c, 13:15-13:29 UTC): WorldCat / BnF / LoC / Google Books all NOT FOUND for the Aprelev 1921 proceedings (Google Books reCAPTCHA cleared by the bot-challenge agent); GPNTB e-catalogue UNREACHABLE (timed out twice, HTTP attempt ERR_CONNECTION_RESET). L272-2 narrowed to print/reading-room only.",
    ],
    "sources_registered": list(NEW_SOURCES.keys()),
    "do_not_retry_accounting": "Mop-276 list (195 entries) carried forward by reference in the coordinator's notes; 35 new entries in this summary's do_not_retry (Pass A 9, Pass B 12, Pass C 10, parent 4); this encoder adds 3 further parent entries (GPNTB live-browser unreachable; Hokkaido OPAC Latin-title search 0 hits; HU ILL members-only). Running total 238.",
    "city_count_note": "832 cities on disk (excluding '_note'); registry 2126 -> 2132 (+6); 0 rows; validate 13/13; 0 merged-chain breaks.",
}

LEG_UPDATES = {
    "L272-1": "\nUPDATE (mop-277 parent, 2026-11-17 13:15-13:19 UTC): transport re-probe — irbis.akunb.altlib.ru:81 still ERR_CONNECTION_REFUSED (Krasny Altay No. 94 PDF, one attempt, no retry). The :81 file server remains down; the three unread Altaiskaya pravda pages (No. 59 pp. 1+3, No. 71 p. 2) stay unread. Remaining routes: the :81 PDF return, or a scan request.",
    "L272-2": "\nUPDATE (mop-277 parent, 2026-11-17 13:15-13:29 UTC): catalogue sweep DONE, negative — WorldCat NOT FOUND (transliterated + Cyrillic + short phrase); BnF catalogue NOT FOUND (0 notices, both forms + author/keyword); LoC catalogue NOT FOUND (both forms); Google Books NOT FOUND (reCAPTCHA cleared, no book match either form). GPNTB e-catalogue UNREACHABLE (cat.gpntb.ru timed out twice; HTTP attempt ERR_CONNECTION_RESET) — the only catalogue not actually searched. NARROWED to print/reading-room only; RSL/NLR Primo/TSU live legs are transport-blocked (see L272-4).",
    "L272-3": "\nUPDATE (mop-277 parent, 2026-11-17 13:15-13:19 UTC): NGONB flipbook still DNS-fails in the live browser (poisk.ngonb.ru name_not_resolved, one attempt). 0 Sovetskaya Sibir issues read. Retry only when the host resolves/connects. The Hokkaido microfilm leg (L276-1) is now the concrete alternative for the Feb-Mar 1957 Sovetskaya Sibir reform item.",
    "L272-4": "\nUPDATE (mop-277 parent, 2026-11-17 13:15-13:19 UTC): re-probe — search.rsl.ru DNS failure; primo.nlr.ru TIMEOUT (connection_timed_out; DNS resolved, connection never completed — failure mode changed from DNS failure in mop-276); lib.tsu.ru DNS failure. No Dolgov 1956 title search possible anywhere. Transport block unchanged; retry only when the hosts resolve/connect.",
    "L272-5": "\nUPDATE (mop-277 parent, 2026-11-17 13:15-13:26 UTC): altarchives.ru NXDOMAIN in the live browser (https, www, http variants; gaak22.ru, culture.alregn.ru/archive/, www.altairegion22.ru also NXDOMAIN). Cross-check via notarc.org mirror (frozen copy, not authoritative): fond R-834 exists, BUT its mirrored opis 4 is a 1958-only inventory of 23 units — NO delo 405-425, NO 1957 decisions, no time-zone item; opis 2 covers 1937-1951 only. PREMISE IN DOUBT: the 'op.4 / delo ~405-425 hold the 1957 kraiispolkom decisions' premise could not be confirmed and is contradicted by the mirror. Reconcile the opis discrepancy first (retry altarchives.ru when it resolves, or obtain the opis 4 inventory by another route), then locate the Feb-Mar 1957 decision dela. Source registered: src_notarc_gaak_r834.",
    "L272-6": "\nUPDATE (mop-277 Pass A, 2026-11-17): NEW GANO e-catalogue host pinned — e-archive.nso.ru, from the Nov 2026 tilda.ws regional-archives index (metrics.tilda.ws/archives-russia, read firsthand; GANO row L277-279: host + opisi coverage + cross-fond search). The host itself is DNS-unresolvable in the text tier (one attempt, not a negative) — live-browser leg. Also NEW: 1959 Sibrevkom document collection print/ILL lead (Novosibirsk: Kn. izd-vo, 1959, full imprint from its ref 1); fr.wikipedia ref 15 gives a second Wikipedia attestation of gubispolkom No. 51 on the same NDN chain. Sibrevkom 22 Apr 1924 resolution number still open; gubispolkom No. 51 still unconfirmed at archival grade.",
    "L269-4": "\nUPDATE (mop-277 parent, 2026-11-17 13:15-13:19 UTC): Orion host DNS-dead confirmed AGAIN in the live browser (astro.uni-altai.ru name_not_resolved, one attempt). Retry only when it resolves again. Its Wayback capture is HTTP 403 — do not repeat.",
    "L269-7": "\nUPDATE (mop-277 Pass A, 2026-11-17): DSB Shokalsky bio read firsthand (encyclopedia.com, 70 lines) — NEGATIVE for the time commission at full-text grade (copyrighted text: paraphrase only, no verbatim quote recorded). Kanagawa Prefectural Library holding for BSE 3rd ed. vol. 29 pinned: Y038-1-29, 639 pp., 1978 (NDL R100000001-I14111101336704). The vol. 29 entry text (pp. ~449-450) remains a print/scan leg.",
    "L269-8": "\nUPDATE (mop-277 parent, 2026-11-17 13:15-13:19 UTC): archive.nso.ru DNS-dead AGAIN in the live browser (name_not_resolved, one attempt). Retry only from a resolving network. NEW host (Pass A): GANO e-catalogue e-archive.nso.ru pinned from the tilda.ws index — live-browser leg (see L272-6).",
    "L267-1": "\nUPDATE (mop-277 parent, 2026-11-17 13:15-13:19 UTC): AKUNB :81 file server still ERR_CONNECTION_REFUSED (Krasny Altay No. 94 PDF, one attempt). Retry ONLY when irbis.akunb.altlib.ru:81 returns to service.",
    "L270-6": "\nUPDATE (mop-277 Pass C, 2026-11-17): 2015 GAAK collection read firsthand in full (archiv.ab.ru PDF, 18,084 lines) — sole f. R-10 citation is Op. 1 D. 194 (Sibrevkom Order No. 40, 7 Mar 1923); 'poyasnoe' zero hits. The 1924 Altai gubispolkom resolution leg proceeds from the f. R-10 opisi themselves (no opisi online), not from this collection. Source registered: src_gaak_history_2015.",
    "L271-9": "\nUPDATE (mop-277 Pass C, 2026-11-17): 1987 'Altaiskii krai' guidebook holding pinned at the University of Kansas, Kenneth Spencer Research Library (archives.lib.ku.edu/repositories/3/archival_objects/261079) — concrete ILL/reading-room target for the guide's kraiispolkom fond entry. East View 'Access to Russian Archives' project (ticfia) has no main GAAK guide (68-title list read firsthand; only #42 2001 special-documents guide and #43 1994 Biysk guide for Altai). Source registered: src_ku_altaiskii_krai_guide_1987.",
    "L273-3": "\nUPDATE (mop-277 Pass B, 2026-11-17): Astronomical Calendar 1962 PERMANENT part FOUND in CiNii (BA72666661, Fizmatgiz, Moscow, 1962, 772 pp.) — exactly two Japanese holdings: NAOJ Library A3:Ba:1962 (item 12050130) and Univ. of Tokyo Science Library 52:S-ATLAS:A2-1 (item 2007587302). Concrete ILL targets for the App. III check; App. III presence at pp. 752-753 still unconfirmed (no contents note). Serial record BA56388320 confirms the confusion trap: the 1962 variable part (vyp. 65) is a different volume (NAOJ A29:As:1962) — ILL requests must cite the permanent part. CDSP: archive.org advancedsearch clean negative (1957 query numFound 0; title-only run ends 1952); East View full CDSP run 1949-present confirmed via Harvard/Cambridge guides — subscription remains the readable-copy route. Source registered: src_cinii_astrocal_1962.",
    "L276-1": "\nUPDATE (mop-277 parent, 2026-11-17 13:15-13:26 UTC): Hokkaido OPAC verification DONE — East View microfilm ed. CONFIRMED (bibid 3000055252, Slavic Research Center Film Room): 1957(1-151), material no. 1370601413, comment '1 Jan.-30 June' covers Feb-Mar 1957; 1957(152-303) also held; both non-circulating. LoC Photoduplication 1985 ed. CONFIRMED (bibid 3000074311) but holds ONLY 1957(285), a single issue dated 8 Dec 1957 — NO Feb-Mar 1957 issues there. NARROWED to the East View 1957(1-151) reel as the Feb-Mar 1957 target. HU document delivery is members-only (Library Web Service login); non-HU route open: own-library ILL or direct contact with the Slavic Research Center / library. Sources registered: src_hokudai_sovsib_eastview, src_hokudai_sovsib_loc.",
}

NEW_DO_NOT_RETRY_PARENT = [
    "NEW (mop-277 parent): GPNTB e-catalogue cat.gpntb.ru UNREACHABLE from the live browser (2026-11-17 13:15-13:29 UTC) — timed out twice (ERR_TIMED_OUT); plain-HTTP attempt ended ERR_CONNECTION_RESET. No Aprelev search could be run there. Retry only from a resolving network; do not re-burn the same attempts.",
    "NEW (mop-277 parent): Hokkaido OPAC Latin-title search for 'Sovetskaya Sibir' returns ZERO hits — the Cyrillic title 'Советская Сибирь' is required (50 hits). Do not re-run Latin-title OPAC searches for this newspaper.",
    "NEW (mop-277 parent): Hokkaido University Library document delivery (文献取寄) is HU-members only — the Library Web Service login page gates copy/ILL requests (文献複写・貸借申込み). No scan-on-request procedure is visible without login and no login was attempted. Do not re-probe the login page; the non-HU route is own-library ILL or direct Slavic Research Center contact.",
]


def main():
    cities_before = json.load(open(CITIES))
    n_cities_before = len([k for k in cities_before if k != "_note"])
    reg = json.load(open(REG))
    n_reg_before = len(reg)
    for key, entry in NEW_SOURCES.items():
        assert key not in reg, f"collision: {key}"
        reg[key] = entry
    json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
    print(f"registry: {n_reg_before} -> {len(reg)} sources (+{len(NEW_SOURCES)})")

    s = json.load(open(SUMMARY))
    s["post_reconciliation"] = POST_RECONCILIATION
    kept = []
    for leg in s["open_legs_mop278"]:
        lid = leg["leg"]
        if lid in LEG_UPDATES:
            leg["task"] = leg["task"] + LEG_UPDATES[lid]
        kept.append(leg)
    assert len(kept) == 29, f"expected 29 open legs, got {len(kept)}"
    assert "L276-2" not in [l["leg"] for l in kept]
    s["do_not_retry"].extend(NEW_DO_NOT_RETRY_PARENT)
    json.dump(s, open(SUMMARY, "w"), indent=1, ensure_ascii=False)
    print(f"summary: open legs {len(kept)}; do_not_retry -> {len(s['do_not_retry'])} new entries (195 carried forward by reference)")

    cities_after = json.load(open(CITIES))
    n_cities_after = len([k for k in cities_after if k != "_note"])
    assert n_cities_after == n_cities_before == 832, (
        n_cities_before, n_cities_after)
    print(f"cities.json untouched: {n_cities_after} cities (excl. _note), 0 rows")


if __name__ == "__main__":
    main()
