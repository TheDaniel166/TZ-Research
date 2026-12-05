#!/usr/bin/env python3
"""mop-up-280 coordinator summary builder (parent).

Builds hidden_files/mop280-summary.json from:
- hidden_files/mop279-summary.json (26 open legs + do_not_retry base, running total 300)
- hidden_files/mop280-{A,B,C}-findings.json (pass legs, do_not_retry, open legs)

Closes 2 legs (L270-6 premise-verified, L274-4 NDL keyword-negative) and the
NAI article-copy route (L280-5, reply 16 Nov 2026). Adds 5 new open legs
(L280-1..L280-4, L280-6). Open legs for mop-281: 26 - 2 + 5 = 29.
do_not_retry running total: 300 + 13 (A) + 16 (B) + 18 (C) + 8 (parent) = 355.
Writes the summary only; does NOT touch db/ (encoder does that next).
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
GOAL = os.path.join(HERE, "..", "..")
HF = os.path.join(GOAL, "hidden_files")

MOP279 = json.load(open(os.path.join(HF, "mop279-summary.json")))
A = json.load(open(os.path.join(HF, "mop280-A-findings.json")))
B = json.load(open(os.path.join(HF, "mop280-B-findings.json")))
C = json.load(open(os.path.join(HF, "mop280-C-findings.json")))

LEG_UPDATES = {
    "L272-1": "\nUPDATE (mop-280 parent, 2026-11-17 22:15-22:28 UTC): transport re-probe — irbis.akunb.altlib.ru:81 now DNS failure (was ERR_CONNECTION_REFUSED in mop-279; DNS resolved then). The three unread Altaiskaya pravda pages (No. 59 pp. 1+3, No. 71 p. 2) stay unread. elib.altlib.ru itself was NOT probed this run; the Feb–Mar 1957 issues remain a live-browser read on elib.altlib.ru.",
    "L272-2": "\nUPDATE (mop-280 parent, 2026-11-17 22:15-22:28 UTC): transport re-probe — cat.gpntb.ru now DNS failure (was ERR_TIMED_OUT in mop-279). GPNTB Aprelev title search NOT performed (catalogue did not load); GPNTB remains the only unsearched catalogue for the proceedings.",
    "L272-3": "\nUPDATE (mop-280 parent, 2026-11-17 22:15-22:28 UTC): transport re-probe — poisk.ngonb.ru now ERR_CONNECTION_RESET (was DNS failure in mop-279). 0 Sovetskaya Sibir issues read. Retry only when the host resolves/connects. The Hokkaido microfilm leg (L276-1) remains the concrete alternative.",
    "L272-4": "\nUPDATE (mop-280 parent, 2026-11-17 22:15-22:28 UTC): transport re-probe — search.rsl.ru DNS failure; primo.nlr.ru ERR_TIMED_OUT (was ERR_CONNECTION_RESET in mop-279); lib.tsu.ru DNS failure. No Dolgov 1956 title search possible anywhere. NDL leg is now separate — see L274-4, CLOSED at keyword grade this run.",
    "L272-5": "\nUPDATE (mop-280 parent, 2026-11-17 22:28-22:50 UTC): R-834 Op. 4 PDF READ FIRSTHAND in the live browser (https://www.archiv.ab.ru/files/inventory/%D0%A0834-4.pdf, 74 pp., 68.8 MB): cover 'ФОНД № Р-834, ОПИСЬ № 4 дел постоянного хранения за 1937–1959 гг. (имеются документы за 1931–1936 гг.)' — the search table's 1931–1966 is wrong; 850/857 dela (closing certification p. 72: typed 850 vs words 'eight hundred fifty-seven'; later amendments to 852/854). The 1957 section (pp. 68–69) holds ONLY five dela, 812–816, all statistical reports on deputies/sessions — NO Feb–Mar 1957 time-zone decision delo. Other 1957-touching dela: 811 (1956–1957, admin-territorial-division materials) and 854 (1956–1957, children's-colony commission decisions) — neither concerns time zones. Portal case-title search 1957–1957 for 'поясное время' and 'часовых поясов': 0 records across the whole database (a decision inside a generically titled delo would not match, but Op. 4's own 1957 titles were read directly). The delo 405–425 premise is REFUTED at inventory grade; the notarc mirror's 1958-only/23-unit claim is superseded by the authoritative portal. NEXT: R-834 Op. 5 (1942–1965) 1957 section — see new leg L280-1. Source registered: src_archiv_ab_ru.",
    "L272-7": "\nUPDATE (mop-280 Pass B): three new search phrasings for other Shokalsky 1925 'Поясное время' holdings (catalogue/library combo, site:search.worldcat.org, RGO combo) — no new holding surfaced. RSL 01009112258 / NEB / GPNTB remain transport-blocked and were not re-probed. NLB leg CLOSED-negative in mop-279 stands.",
    "L272-9": "\nUPDATE (mop-280 parent, 2026-11-17 22:15-22:28 UTC): rusneb.ru DNS failure — the NEB 1957 Zvezda catalogue record (000199_000009_014960259) could not be verified. lib.permkrai.ru not re-probed this run. Print leg at PGKUB/GAPK/PKM/RNB stands.",
    "L272-10": "\nUPDATE (mop-280): not worked beyond L275-3 (alib.ru Bakulin-Blinov 1968 listings re-verified firsthand, cheapest 180 rub BS-ivanhoe, exact URL pinned in mop280-A-findings.json). Print/ILL legs stand; LoC copy QB221 .B35 remains the top ILL target.",
    "L273-3": "\nUPDATE (mop-280 Pass A): alib.ru BS-Khobbit copy of the exact 1962 Astronomical Calendar 5th ed. re-verified firsthand — exact URL https://www.alib.ru/5_sobe_panek_m_v_kak_ustroena_vselennaya_w1t10468c485a149638e9b132477d3ac33ab85c.html (crawled 2026-09-12), 772 pp., print run 9000, 340 rub, condition good. PARENT-DECISION purchase for App. III pp. 752-753; confirm live availability at purchase time (crawl grade). NAOJ A3:Ba:1962 and UT 52:S-ATLAS:A2-1 remain the ILL targets. Source registered: src_alib_khobbit_1962.",
    "L267-1": "\nUPDATE (mop-280 parent, 2026-11-17 22:15-22:28 UTC): transport re-probe — irbis.akunb.altlib.ru:81 now DNS failure (was ERR_CONNECTION_REFUSED in mop-279). Krasny Altay 1924 Nos. 94-99 files missing on AKUNB's own systems stands; next step another holding library.",
    "L269-4": "\nUPDATE (mop-280 parent, 2026-11-17 22:15-22:28 UTC): transport re-probe — astro.uni-altai.ru still DNS failure. Retry only when it resolves again. Its Wayback capture is HTTP 403 — do not repeat. The Orion post remains the last untested Wikipedia-adjacent route for the 1956 decision text (alongside the Hokkaido reel and print/ILL).",
    "L269-8": "\nUPDATE (mop-280 parent, 2026-11-17 22:15-22:28 UTC): transport re-probe — archive.nso.ru still DNS failure. Retry only from a resolving network. GANO e-catalogue host e-archive.nso.ru is a DISTINCT host — see L272-6 (also DNS-dead, both tiers).",
    "L270-3": "\nUPDATE (mop-280 parent, 2026-11-17 22:15-22:28 UTC): NDL Search live-browser probe — 0 results for the full Dolgov title and for 'Поясное время' alone (keyword-search negative, not proof of absence; see L274-4, CLOSED at keyword grade). Holdings pinned: Dolgov 1956 book at the National Library of Armenia; map edition at Hamburg, Göttingen, FU Berlin.",
    "L270-7": "\nUPDATE (mop-280): unchanged — Gornyak change-list test still awaits a primary 1957 witness; do NOT encode on geometry or krai-level evidence alone.",
    "L271-9": "\nUPDATE (mop-280 Pass A + Pass B): alib.ru BS-RadaVam 1967 GAAK guide listing re-verified firsthand — exact URL https://www.alib.ru/bs.php4?n9=1500&all=2036&key=vtime+desc&bs=RadaVam&desc&&bstema=tiross2 (crawled 2026-09-13), 352 pp., 920 rub, block excellent / binding very good; seller Rada, rada_alibova@mail.ru, 100% prepayment, Sberbank card. PARENT-DECISION purchase; pagination discrepancy (286 vs 352 pp.) stands. CONFLATION TRAP (Pass B): the 2022 GAAK maralovodstvo collection is ALSO 352 pp. — do not treat a 352 pp. figure as identifying the guide. 'r-696' surfaces nothing and is not a public identifier — stop using it as a search key. Source registered: src_alib_radavam_1967 (Pass B's 'already registered mop-279' was wrong; it was absent from the registry).",
    "L274-3": "\nUPDATE (mop-280 parent): the CDSP on-demand pattern is now demonstrated — per-article ($14) and whole-issue ($41) purchase exists on East View on-demand article pages (see L274-6). The Gudok leg remains subscription/institutional access; BSB announcement stands (first issue 27 Jan 1918).",
    "L274-6": "\nUPDATE (mop-280 parent, 2026-11-17 22:15-22:50 UTC): East View on-demand CDSP READ in the live browser — publication page https://on-demand.eastview.com/browse/publication/549146/udb/350/current-digest-of-the-soviet-press (range Feb 1949–Jan 1992); 'Issue count by year' chart for 1957: 54 issues, BUT the issue dropdown enumerates only 46 numbered issues, No. 1 (9 Jan 1957)–No. 46 (25 Dec 1957) — discrepancy unresolved. No. 7 issue page exists: https://on-demand.eastview.com/browse/issue/729375/udb/350 ('Current Digest of the Soviet Press, Mar. 27, 1957, No. 7, Vol. 9'; 20 articles per page, 5 pages). PURCHASE ROUTE PINNED: article pages show 'Price: $14.00', 'Add to cart', 'Buy the whole issue: $41.00' (two articles checked; nothing bought, no login). The earlier '$1.00' was an unverified text-layer artifact — DISREGARD. Parent decision; before any purchase, identify which article in the issue contents covers the 1 Mar 1957 Sovetskaya Rossiya item (pp. 35–36) — see new leg L280-6. UPDATE (mop-280 Pass A): Google Books id 2cGaHc_0NhUC checked firsthand — metadata only, 'From inside the book' empty in the text tier; four search phrasings for Loktevsky/Gornyak + CDSP return metadata/guides/noise only — no snippet exists in the index for those terms (search-grade negative, not a capability failure). archive.org CDSP only to 1952 stands. Sources: src_eastview_cdsp_no7 registered; src_eastview_ondemand_cdsp note amended.",
    "L274-7": "\nUPDATE (mop-280 parent, 2026-11-17 22:15-22:28 UTC): rusneb.ru DNS failure — the NEB 1957 Zvezda catalogue record (000199_000009_014960259, Nos. 1-105, 107-305) could not be verified. lib.permkrai.ru not re-probed. Print leg at PGKUB/GAPK/PKM/RNB stands.",
    "L275-3": "\nUPDATE (mop-280 Pass A): all three alib.ru Bakulin-Blinov 1968 1st-ed. listings re-verified — cheapest (BS-ivanhoe, Semiluki) firsthand at exact URL https://www.alib.ru/5_levitt_i_za_predelami_izvestnogo_mira_ot_belyh_karlikov_do_kvazarov_w1t1895f9d7810e853f027f974784e53eef5c54.html (crawled 2026-08-16): 180 rub, 320 pp. + insert, print run 3350. Plushkin 200 rub and Kolhoz 2500 rub confirmed at search grade. PARENT-DECISION purchase (crawl grade — confirm live availability at purchase time).",
    "L276-1": "\nUPDATE (mop-280 Pass A): Hokkaido University Library visitors ILL page read firsthand IN FULL (https://www.lib.hokudai.ac.jp/en/services/visitors/ill/, crawled 2026-11-17 22:18 UTC) — INWARD PROCEDURE + PRICE NOW PINNED. In-Japan visitors via own library: 50 yen mono / 100 yen colour per page + postage, bill enclosed, pay by bank transfer. Outside Japan: via own library ONLY, no direct individual requests, and ALL conditions must be met — including 'the requested material must be published in Japan' and HU the sole holding institution in Japan; outside-Japan price unpublished ('contact us via e-mail', sogo@lib.hokudai.ac.jp). Microfilm/newspapers are NON-CIRCULATING for loan — the reel can never be borrowed, only an article photocopied. CONSEQUENCE: Sovetskaya Sibir (published in the USSR) fails the published-in-Japan condition on its face, so the inward ILL route is LIKELY BLOCKED unless an exception applies. On-site use still open (microreader, 2nd floor Central Library, view/copy/convert to PC, 2-hour limit when busy). DRAFT ENQUIRY staged in mop280-A-findings.json (hokkaido_enquiry_draft) to the SRC Library (slv@lib.hokudai.ac.jp) — asks about an exception/direct SRC copy service, price/format/turnaround, article identification needed. NOT sent; PARENT DECISION. Alternative: route via Daniel's own library as an outside-Japan ILL request. Registry note for src_hokudai_visitors_ill amended.",
}

NEW_LEGS = [
    {
        "leg": "L280-1",
        "priority": 1,
        "source": "NEW in mop-280 parent (R-834 Op. 4 read firsthand — 1957 section is statistics only)",
        "task": "R-834 Op. 5 (1942–1965) 1957 section read via archiv.ab.ru: the Op. 4 1957 section holds only statistical dela, so the Feb–Mar 1957 kraiispolkom implementation decision for the 1 Mar 1957 reform — if it is in R-834 at all — is most likely in Op. 5, the other overlapping opis series. Open the Op. 5 scanned PDF from https://www.archiv.ab.ru/fond_info/catalog/search_org/ (search 'Р834'), find the 1957 section, and report any delo concerning the time-zone reform / transition to zone time ('поясное время', 'часовых поясов', 'переход на поясное время') with delo number and exact title. Also run the portal case-title search for 1957 'решения крайисполкома' / 'переход' dela across R-834 opisi. If Op. 5 also has no such delo, record the negative and the next candidate (other R-834 opisi / another fond).",
        "type": "live-browser",
    },
    {
        "leg": "L280-2",
        "priority": 1,
        "source": "NEW in mop-280 parent (R-10 Op. 1 PDF sampled — resolution not pinpointed)",
        "task": "R-10 Op. 1 full read for the Apr–May 1924 Altai gubispolkom mandatory resolution on zone time (L267-1's decisive leg; six-city conditional re-dating depends on it). The PDF https://www.archiv.ab.ru/files/inventory/%D0%A010-1.pdf (106 pp., handwritten, departmentally grouped, not strictly chronological; 1,278 dela, Nos. 1–1265 + 17 liternye) was sampled only (pp. 7, 53–54, 93, 106) — no zone-time entry seen. Case-title searches for 1924 'поясное время' / 'часовых поясов' return 0; 'обязательные постановления' 1924 returns 33 opisi records (delo numbers only from the PDF). Read the PDF in full (or at least the 1924 mandatory-resolutions / protocols sections) and report the delo number and exact title of the resolution, or a page-by-page negative with the pages checked. The resolution most likely sits inside a generically titled protocols/mandatory-resolutions delo, so title search alone will not find it.",
        "type": "live-browser",
    },
    {
        "leg": "L280-3",
        "priority": 1,
        "source": "NEW in mop-280 Pass C (HathiTrust JORN record found — corrects mop-246)",
        "task": "HathiTrust JORN record — live-browser leg: open the HathiTrust web catalogue record titled 'Journal officiel de la République du Niger', Published 1950, Author Niger (found by Pass C via title search; the Bibliographic API title endpoints still 404, so the record number is unresolvable in the text tier). Capture the record number, holdings, and item-level viewability for the 1970 volumes. If a 1970 volume is full-view, read the Apr–May 1970 issues for the GMT→+1 instrument (western Niger bracket (1970-04, 1970-05]). NOTE: HathiTrust Record 008560450 is a FALSE POSITIVE — it is the Journal officiel de la République française (corporate author France); do not cite it as a JORN holding.",
        "type": "live-browser",
    },
    {
        "leg": "L280-4",
        "priority": 2,
        "source": "NEW in mop-280 Pass C (NAI route closed; Niamey print routes pinned)",
        "task": "Niamey print legs for Le Temps du Niger May 1970 (western Niger bracket (1970-04, 1970-05]): (a) Archives nationales du Niger, Niamey — Lefebvre 2006 (Afrique & histoire, vol. 5, pp. 175-183, Cairn) documents its JO + periodical reading-room collection including Le Temps du Niger; (b) ONEP, Niamey — publisher of Le Sahel (successor title), holds the paper's archive per a Jan 2026 report (journalduniger.com). Both in-country, in-person only; no digitised copy, no email route established in the text tier. Read the May 1970 issues for the GMT→+1 decree/announcement, or record the negative with issue numbers checked.",
        "type": "print / in-person",
    },
    {
        "leg": "L280-6",
        "priority": 2,
        "source": "NEW in mop-280 parent (CDSP No. 7 purchase route pinned)",
        "task": "CDSP No. 7 article identification (pre-purchase step, free): on the East View on-demand No. 7 issue page (https://on-demand.eastview.com/browse/issue/729375/udb/350, 20 articles per page, 5 pages), identify which article covers pp. 35–36 — the 1 Mar 1957 Sovetskaya Rossiya item ('S 1 marta 1957 goda: Novye granitsy chasovykh poyasov') — and record its exact title, article-page URL, and word count. Prices pinned: $14.00 per article, $41.00 whole issue (two articles checked; nothing bought, no login). Purchase itself is a PARENT DECISION; do not buy. Note the unresolved 54-vs-46 issue-count discrepancy (chart 54 issues for 1957 vs 46 numbered in the dropdown) only if the page explains it.",
        "type": "live-browser / purchase",
    },
]

CLOSED_LEGS = [
    {
        "detail": "Pass B + parent live browser: the tilda.ws premise is now VERIFIED, not just index-grade. The GAAK portal https://www.archiv.ab.ru/ loads in the live browser: Home > Fondy > Bazy dannykh > Arkhivnyy fond — a searchable database by fond name/number or case-title words, with start/end years. Fond R-10 search ('Р10'): 6 records, Op. 1 'Опись № 1 дел постоянного хранения', 1919–1972, scanned 22.4 MB; Op. 2–6 also listed. Fond R-834 search ('Р834'): 16 records, ALL 16 opisi scanned, incl. Op. 4 (1931–1966 per table, 68.8 MB). Both PDFs rendered: R-10 Op. 1 (106 pp., cover handwritten 'фонд Р-10 опись-1 … 1919 г. Начато: 1920 г. Окончено: 1925 г.') and R-834 Op. 4 (74 pp.). NOTE: the search table gives Op. 1 as 1919–1972, not the 1917–1924 range in the old leg text; the Op. 1 cover says 1919, begun 1920, ended 1925. The leg's remaining work continues as new legs L280-1 (R-834 Op. 5 1957 section) and L280-2 (R-10 Op. 1 full read). Source registered: src_archiv_ab_ru.",
        "leg": "L270-6",
        "status": "CLOSED-premise-verified",
    },
    {
        "detail": "Parent live browser 2026-11-17 22:15-22:28 UTC: NDL Search (https://ndlsearch.ndl.go.jp/) loads and renders as a client-side JS app, and the live browser CAN execute searches. Full-title keyword search for 'Поясное время и новые границы часовых поясов' (Dolgov title, Russian): '検索結果 0件' / '該当する資料はありませんでした' (0 results, no matching materials). Shorter check, keyword 'Поясное время' alone: also 0 results. This is a KEYWORD-SEARCH negative — it does not prove the work is absent from NDL holdings, only that these keyword searches returned nothing. Source registered: src_ndl_search_dolgov.",
        "leg": "L274-4",
        "status": "CLOSED-negative-keyword-grade",
    },
    {
        "detail": "Parent Gmail check 2026-11-17 22:29 UTC: NAI Bibliotek replied 16 Nov 2026 10:27 UTC (Mattias Åkesson, library@nai.uu.se, re the 13 Nov article-copy request, LIBRIS 2254090): 'We have checked our holdings of Le Temps du Niger now and we can't find any issues here from April and May 1970. We have issues until February and then from July again but not from the requested months.' The NAI article-copy route for the May 1970 issue is CLOSED. The missing months coincide exactly with the western Niger bracket (1970-04, 1970-05]. Remaining routes for that paper: the new Niamey print legs (L280-4) and the JORN itself (L280-3). No ANB Benin reply yet (sent 13 Nov; replies take weeks; do NOT re-send).",
        "leg": "L280-5 (NAI article-copy route)",
        "status": "CLOSED-negative",
    },
]

PARENT_DO_NOT_RETRY = [
    "NEW (mop-280 parent): transport re-probe 2026-11-17 22:15-22:28 UTC — 0 of 9 hosts loaded, each tried once: poisk.ngonb.ru ERR_CONNECTION_RESET (was DNS failure in mop-279); search.rsl.ru DNS failure; primo.nlr.ru ERR_TIMED_OUT (was ERR_CONNECTION_RESET in mop-279); lib.tsu.ru DNS failure; astro.uni-altai.ru DNS failure; archive.nso.ru DNS failure; irbis.akunb.altlib.ru:81 DNS failure (was ERR_CONNECTION_REFUSED in mop-279 — DNS no longer resolves); altarchives.ru DNS failure; cat.gpntb.ru DNS failure (was ERR_TIMED_OUT in mop-279). Retry only when a host loads.",
    "NEW (mop-280 parent): NEB Zvezda catalogue record https://rusneb.ru/catalog/000199_000009_014960259 — live browser 2026-11-17 22:15-22:28 UTC: DNS failure (name_not_resolved), no HTTP status. No title/years/issue holdings verified. Do not re-probe until rusneb.ru resolves.",
    "NEW (mop-280 parent): NDL Search live-browser probe 2026-11-17 22:15-22:28 UTC — https://ndlsearch.ndl.go.jp/ loads and searches execute. Full Dolgov title 'Поясное время и новые границы часовых поясов': 0 results; 'Поясное время' alone: 0 results. Keyword-search negative only; do not re-run these exact keyword searches expecting different results.",
    "NEW (mop-280 parent): East View on-demand CDSP 2026-11-17 22:15-22:50 UTC — publication page chart-data table for 1957: 54 issues, but the issue dropdown enumerates only 46 numbered issues (No. 1, 9 Jan 1957 – No. 46, 25 Dec 1957); discrepancy unresolved, nothing on the pages explains it. No. 7 issue page: https://on-demand.eastview.com/browse/issue/729375/udb/350. Article pages show 'Price: $14.00', 'Add to cart', 'Buy the whole issue: $41.00' (two articles checked). The earlier '$1.00' was an unverified text-layer artifact — DISREGARD it. Nothing bought, no login.",
    "NEW (mop-280 parent): GAAK fond R-834 Op. 4 PDF read firsthand 2026-11-17 22:28-22:50 UTC — https://www.archiv.ab.ru/files/inventory/%D0%A0834-4.pdf (74 pp., 68.8 MB; viewer has no usable text search). Cover: 1937–1959 (search table's 1931–1966 is wrong). 1957 section (pp. 68–69) holds only dela 812–816, all statistical reports on deputies/sessions; NO Feb–Mar 1957 time-zone decision delo. Portal case-title search 1957–1957 for 'поясное время' and 'часовых поясов': 0 records. The delo 405–425 premise is REFUTED at inventory grade. Do not re-read Op. 4 for a 1957 time delo; next is Op. 5 (L280-1).",
    "NEW (mop-280 parent): GAAK fond R-10 Op. 1 PDF sampled firsthand 2026-11-17 22:28-22:50 UTC — https://www.archiv.ab.ru/files/inventory/%D0%A010-1.pdf (106 pp., handwritten, departmentally grouped, not chronological). Pages examined: 7, 53–54, 93, 106; no 1924 zone-time entry seen. Case-title searches 1924–1924 for 'поясное время' / 'часовых поясов': 0 records; 'обязательные постановления' 1924 returns 33 opisi records (delo numbers only from the PDF). A full read is still needed (L280-2); do not re-sample the same pages expecting a different result.",
    "NEW (mop-280 parent): Gmail check 2026-11-17 22:29 UTC — NAI replied 16 Nov 2026 (Mattias Åkesson): NO Apr/May 1970 Le Temps du Niger at NAI (holdings to Feb 1970, then from July 1970); NAI article-copy route CLOSED. No ANB Benin reply yet (ccodjo@gouv.bj / journalofficielbenin@gmail.com; sent 13 Nov 2026; replies take weeks; do NOT re-send).",
    "NEW (mop-280 parent): HathiTrust JORN record — Pass C found a web-catalogue record titled 'Journal officiel de la République du Niger', Published 1950, Author Niger (record number unresolvable in the text tier; API title endpoints still 404). HathiTrust Record 008560450 is a FALSE POSITIVE: opened firsthand, it is the Journal officiel de la République française (corporate author France) — do not cite it as a JORN holding.",
]


def main():
    legs280 = []
    for leg in MOP279["open_legs_mop280"]:
        lid = leg["leg"]
        if lid in ("L270-6", "L274-4"):
            continue  # closed this run
        if lid in LEG_UPDATES:
            leg["task"] = leg["task"] + LEG_UPDATES[lid]
        legs280.append(leg)
    assert len(legs280) == 24, f"expected 24 carried legs, got {len(legs280)}"
    legs280.extend(NEW_LEGS)
    assert len(legs280) == 29, f"expected 29 open legs, got {len(legs280)}"

    dnr = []
    dnr.append(
        "CARRIED FORWARD: 300 entries from mop279-summary.json (mop-278 list of 265 + 30 new in mop-279 + 5 parent in mop-279 encoder), carried forward in full by reference — NOT duplicated here. The new entries added this run are listed below (Pass A 13, Pass B 16, Pass C 18, parent 8). Running total 355."
    )
    dnr.extend(A.get("do_not_retry", []))
    dnr.extend(B.get("do_not_retry_new", []))
    dnr.extend(C.get("do_not_retry", []))
    dnr.extend(PARENT_DO_NOT_RETRY)
    assert len(dnr) == 1 + 13 + 16 + 18 + 8 == 56, f"dnr len {len(dnr)}"

    summary = {
        "mop": "mop-up-280",
        "date": "2026-11-17",
        "coordinator": "research coordinator (parent; three text-tier passes A/B/C + live-browser sessions + Gmail check)",
        "convergence": {
            "agree": True,
            "rows_total": 0,
            "summary": "All three passes agree: zero city rows proposed; no pass produced readable evidence that would add, correct, or re-certify any city row. No pass disagreed with another on any finding. Headline advances: (1) the GAAK portal WORKS — archiv.ab.ru is a live searchable database with scanned PDF opisi; R-834 Op. 4 read firsthand (74 pp.) and the delo 405–425 premise is REFUTED at inventory grade (1957 section is statistics only, dela 812–816); the next candidate is R-834 Op. 5 (new leg L280-1). (2) CDSP No. 7 purchase route pinned: $14/article, $41/whole issue on East View on-demand (parent decision; article identification first, L280-6). (3) Hokkaido inward ILL likely blocked by the published-in-Japan condition; SRC enquiry draft staged (parent decision). (4) NAI replied: NO Apr/May 1970 Le Temps du Niger — NAI route closed; new Niamey print legs (L280-4) and a HathiTrust JORN live-browser leg (L280-3). (5) NDL Search CAN be searched in the live browser — 0 results for Dolgov (keyword-grade negative). (6) Transport still 0/9; failure modes keep shifting (irbis :81 and cat.gpntb.ru now DNS failures). Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still unencodable — no district-level witness.",
        },
        "closed_legs_this_run": CLOSED_LEGS,
        "do_not_retry": dnr,
        "notes": [
            "No db/ data files touched by any pass; the parent encoder registers 5 new sources + 4 note amendments (registry only), 0 city rows, cities.json untouched. Findings JSON + this summary + parent addendum only, per hard rules.",
            "No Shanks/Doane/Gabriel/Le Corre/Wikipedia-text/ODbL data ingested as data. Wikipedia used as a research lead only (Pass B: 'Заголовки дел' page citations; Pass A: none as data). Pass verbatim_quotes: short catalogue/metadata/service-page lines only.",
            "Mop-279 do_not_retry list (300 entries) carried forward in full by reference; 55 new entries added this run (Pass A 13, Pass B 16, Pass C 18, parent 8). Running total 355.",
            "Open legs carried forward: 29 entries for mop-281 (24 carried from mop-279 minus 2 closed this run, plus 5 new). L270-6 closed as premise-verified with successor legs L280-1/L280-2; L274-4 closed at keyword grade; NAI route closed (L280-5).",
            "Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25].",
            "Parent decisions pending (nothing purchased, nobody contacted, nothing sent): (1) CDSP No. 7 — $14/article or $41/whole issue on East View on-demand; identify the pp. 35–36 article first (L280-6). (2) alib.ru BS-Khobbit 1962 Astronomical Calendar 5th ed. (772 pp., 340 rub, exact URL pinned) — physical read of App. III pp. 752-753. (3) alib.ru BS-RadaVam 1967 GAAK guide (920 rub, 352 pp.) — resolves the 286 vs 352 pp. discrepancy on receipt. (4) Bakulin-Blinov 1968 1st ed. (cheapest 180 rub, BS-ivanhoe) — appendix question. (5) Hokkaido SRC enquiry draft (in mop280-A-findings.json, hokkaido_enquiry_draft) to slv@lib.hokudai.ac.jp — exception/direct-copy question for the Feb–Mar 1957 Sovetskaya Sibir reform article. (6) East View on-demand single-issue purchase for CDSP No. 7 is the same item as (1). No ANB Benin reply yet — do NOT re-send.",
            "Pass B filing note: its first draft's escaped double quotes were corrupted by the write layer; the file was rewritten with single-quoted inner phrases only — Cyrillic fidelity preserved in the final version. Pass B also flagged that its text-tier rendering of notarc opis 4 showed 15 of 23 units; the parent's live-browser count (mop-277) was 23 — the 8 unrendered units are unaccounted for in the text tier, but the portal's own Op. 4 PDF (read firsthand this run) now supersedes the notarc mirror entirely on opis 4 scope.",
            "Pass C caveat recorded: IA advancedsearch returns 0 even for BNA 1971, which mop-242 read via archive.org OCR — IA 0s do NOT establish absence for the nautical almanacs; HathiTrust catalogue is the better check. Pass A caveat: all alib.ru verifications are crawl snapshots (64–93 days old), not live loads — 'still live' is at crawl grade.",
            "No parent live-browser work beyond the two browser tasks (East View CDSP + archiv.ab.ru + transport re-probe + NEB + NDL; R-834 Op. 4 + R-10 Op. 1 PDF reads + CDSP purchase-route check) and the Gmail check reported to the coordinator this run.",
        ],
        "open_legs_mop281": legs280,
    }
    with open(os.path.join(HF, "mop280-summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=1, ensure_ascii=False)
    print("mop280-summary.json written: 29 open legs, do_not_retry 56 in-file entries (1 marker + 55 new), running total 355")


if __name__ == "__main__":
    main()
