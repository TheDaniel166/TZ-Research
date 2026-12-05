"""Mop-up-210 encoder (2026-11-09): t9b-m4 remainder, continued.

Coordinator + 3 text-research passes + 2 live-browser legs run by the
parent in parallel (catalogue archaeology: BVPH/REBIUN/UCLM/WorldCat;
TNA FO 371 + BNE MARCXML).

RESULT: 0 rows (no primary-verified instant in any pass). 811 cities
(+0); sources 1785 -> 1787 (+2 new); registry note appends x11; city
note appends x3 (tangier-ma, cairo-eg, khartoum-sd); validate 13/13;
0 merged-chain breaks.

HEADLINE RESOLUTIONS:
- 1982 Egypt law number RESOLVED: Law 51 of 1982 (the 1982 gazette
  plate + the repealing Law 4/1985 plate agree on 51; manshurat node
  32831 re-read; Law 54/1982 is the diplomatic/consular corps law; the
  '54' is a slip in the 2023 bill's explanatory memorandum).
- Sudan Resolution 352/2017: text ALREADY HELD since mop-199
  (src_sudan_resolution_352_2017); only the low-priority Gazette
  issue/date remains open. Mop-209's 'unrecovered' framing corrected.
- 1930 FO index pt.4 TANGIER heading: CLOSED as negative, now twice
  over (Babel live browser mop-208 leg 4 + archive.org OCR this pass:
  zero 'Greenwich' in the whole pt.4 volume). File 679 is French Zone
  politics, NOT Tangier — the brief's premise was wrong; file 497
  (inter-zone customs/fiscal/telegraph) is the Tangier-relevant file.
- WorldCat verification RESOLVED for all four BOZP OCLC numbers
  (436626650 / 1026611563 / 1026619615 / 436642705).
- REBIUN 3rd/8th 'un-named location' mysteries SOLVED by the parent
  live-browser leg: no missing institutions — UPO (record 1) and
  Biblioteca de Catalunya (record 2) each hold TWO catalogue links,
  which is what the location counts count.
- AECID Protectorado holding CONFIRMED to cover 1924 (Fondos
  '1923-1924' unbracketed; no 1924 issue in the Faltan list), call
  number 4H-1262 — NOT 4H-168 as Mora 2012 claimed. AECID is the
  confirmed physical route to BOZP 1924 no. 12.
- UCLM holdings are NOT only 1929/1931/1932: also 1930, 1934, 1935
  (REBIUN's summary is incomplete). Still no 1924 at UCLM.
- TNA FO 371/15000-15002 descriptions verified verbatim in the live
  browser (C2772665/6/7); all three 'not digitised and cannot be
  downloaded'.
- BVPH: HTTP 429 again — fifth consecutive run. 1924 digitisation
  still unverified; needs a much longer cooling-off.
- BNE MARCXML: live-browser attempt hit Cloudflare Error 521 (host
  down), differing from the curl 403 — retry later after host recovery.
- The Times 1984: clean negative on 2 Jun and 29 Jun; 1 Jun and 30 Jun
  issues ABSENT from the archive.org item (gap, not a negative).
"""
import importlib.util
import json
import os

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CITIES = os.path.join(DB, "data", "cities.json")
REG = os.path.join(DB, "sources", "registry.json")

cities = json.load(open(CITIES, encoding="utf-8"))
reg = json.load(open(REG, encoding="utf-8"))
n_cities_before = len(cities)
n_reg_before = len(reg)

# ================= New registry sources =================
NEW_SOURCES = {
    "src_archive_org_fo_index_1930_pt4": {
        "id": "src_archive_org_fo_index_1930_pt4",
        "title": "archive.org — Index to the Correspondence of The Foreign Office for the Year 1930: Vol 4 S-Z (1930 pt.4)",
        "url": "https://archive.org/details/index-to-the-correspondence-of-the-foreign-office_1930_4_s-z",
        "license": "Public domain (HathiTrust marks the 1920-1930 index volumes pdus; Kraus-Thomson 1969 reissue of the 1930 Foreign Office index; archive.org scan with tesseract OCR)",
        "attribution": "Internet Archive (scan); Great Britain, Foreign Office (index).",
        "note": (
            "NEW text-readable route, mop-210 Pass B (2026-11-09): "
            "archive.org item "
            "index-to-the-correspondence-of-the-foreign-office_1930_4_s-z, "
            "'Index to the Correspondence of The Foreign Office for the "
            "Year 1930: Vol 4 S-Z', 490 images, djvu.txt 2,243,051 bytes, "
            "OCR tesseract 5.3.0, publicdate 2024-12-11, ark "
            "/13960/s2bx83w64v6. All four 1930 volumes exist on "
            "archive.org (_1930_1_a-e, _1930_2_f-l, _1930_3_m-r, "
            "_1930_4_s-z) — corrects mop-209 Pass C 'no archive.org "
            "copy'. Read in full by text fetch this pass: TANGIER "
            "heading pp.1711-1713 (no time entry); zero 'Greenwich' in "
            "the whole volume; Time (Summer Time) pp.1755-1756 covers "
            "US/Argentina/Belgium/Netherlands/Portugal/Spain/France "
            "only. Independently confirms mop-208 Babel leg 4. No "
            "duplicate: no archive.org FO-index entry existed in the "
            "registry (only src_archive_org_fo413_morocco, a different "
            "item)."
        ),
    },
    "src_archive_org_the_times_1984": {
        "id": "src_archive_org_the_times_1984",
        "title": "The Times (UK), 1984 (archive.org, full year)",
        "url": "https://archive.org/stream/NewsUK1984UKEnglish/Jun%2002%201984%2C%20The%20Times%2C%20%2361847%2C%20UK%20%28en%29_djvu.txt",
        "license": "In-copyright newspaper (The Times, 1984) — LEAD / citation only, no content ingested as data",
        "attribution": "The Times, London (NewsUK / Gale digitisation via archive.org).",
        "note": (
            "NEW (mop-210 Pass C). archive.org item NewsUK1984UKEnglish, "
            "The Times full year 1984, openly readable with OCR. "
            "Searched this pass: Sat 2 Jun 1984 #61847 (63,355 lines) — "
            "'Egypt' 0 hits, 'summer time' 0 hits, 'Cairo' 1 hit "
            "(marriage notice); Fri 29 Jun 1984 #61870 (51,516 lines) — "
            "'Egypt' 1 hit (Olympic basketball draw listing only), "
            "'summer time' 0 hits, 'Cairo' 1 hit (garbled travel text). "
            "Clean negative for an Egypt clock item on both dates "
            "(noisy-OCR caveat). COVERAGE GAP: the 1 Jun (#61846) and "
            "30 Jun issues are ABSENT from the item (download list jumps "
            "May 31 #61845 to Jun 02 #61847, and Jun 29 #61870 to Jul 02 "
            "#61872) — those two dates are unsearched, not negative. No "
            "duplicate: registry has src_archive_org_jordan_times_1984 "
            "and src_archive_org_iht_1984 but no Times entry (checked "
            "2026-11-09)."
        ),
    },
}

for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    assert entry["title"] and entry["url"] and entry["license"], sid
    reg[sid] = entry

# ================= City note appends =================
def append_city(city_id, text):
    c = cities[city_id]
    assert "Mop-up-210" not in c.get("note", ""), city_id
    c["note"] = (c.get("note", "") + text).strip()

append_city("tangier-ma", (
    " [Mop-up-210 (2026-11-09): 1930 FO index pt.4 TANGIER heading "
    "negative now confirmed TWICE over — Babel live browser (mop-208 "
    "leg 4) and archive.org OCR (this pass): heading pp.1711-1713 read "
    "in full (gambling, courts, customs, administration, ex-enemy "
    "nationals, port, finances, consulates — no time entry); zero "
    "'Greenwich' in the whole pt.4 volume; 'Time (Summer Time)' "
    "pp.1755-1756 covers US/Argentina/Belgium/Netherlands/Portugal/"
    "Spain/France only. Archive.org holds all four 1930 index volumes "
    "with full OCR (corrects mop-209 'no archive.org copy'). File 497 "
    "(inter-zone customs/fiscal/telegraph, incl. Tangier-zone papers "
    "W12371/W10801/497/28 and W4179/W4637/497/28) sits in FO "
    "371/15000-15001; file 679 is French Zone politics, NOT Tangier. "
    "TNA Discovery record pages for FO 371/15000-15002 verified "
    "verbatim in the live browser (C2772665/6/7): descriptions are "
    "file/paper ranges only, and all three state 'This record has not "
    "been digitised and cannot be downloaded' — Kew viewing/copy order "
    "only for the file-497 papers. No 1930 Tangier-time item exists in "
    "the FO index; the pt.4 heading item is CLOSED, do not carry it "
    "forward. BOZP — AECID Protectorado holding CONFIRMED to cover "
    "1924 (WorldCat Discovery, live browser: Fondos '1923-1924' "
    "unbracketed, no 1924 issue in the Faltan list; Revistas call "
    "number 4H-1262, NOT 4H-168 as Mora 2012 claimed): AECID is the "
    "confirmed physical route to BOZP 1924 no. 12 (~25 June 1924). "
    "BVPH: HTTP 429 again — fifth consecutive run; 1924 digitisation "
    "still unverified, needs a much longer cooling-off before any "
    "retry. UCLM holds 1930/1934/1935 Protectorado issues too (not "
    "only 1929/1931/1932 as REBIUN summarises), still no 1924.]"
))
append_city("cairo-eg", (
    " [Mop-up-210 (2026-11-09): the 1982 law number is RESOLVED — Law "
    "51 of 1982. The 1982 gazette plate (Zenodo "
    "03b_1982-07-05_JR-26bis-p2) and the repealing Law 4/1985 plate "
    "(Zenodo 04_1985-04-30_JR-17bis, issue 17bis, 30 Apr 1985, p. 2, "
    "Art. 1 repeals 'Law 51/1982') agree on 51; manshurat node 32831 "
    "re-read by text fetch this pass (doc. no. 51, 1982, issued 30 Jun "
    "1982, published 5 Jul 1982, in force 25 Jul 1982). The '54' figure "
    "traces to a single self-contradictory paragraph in the 2023 bill's "
    "explanatory memorandum (arabkhabar: 51 enacted, 54 repealed by Law "
    "4/1985). Law 54/1982 is a real but different law — the "
    "diplomatic/consular corps law (laweg.net State Council "
    "principles) — whose number the memorandum evidently conflated. No "
    "gazette leg is needed for the number. Egypt 1984 Ramadan DST "
    "break STILL OPEN: The Times 2 Jun and 29 Jun 1984 searched clean "
    "(no Egypt clock item, no 'summer time'); the 1 Jun and 30 Jun "
    "issues are ABSENT from the archive.org item (gap, not a negative); "
    "BBC SWB 1984 and MEED 1984 have no open digitisation/backfile. "
    "Bracket 31 May–29 Jun 1984 unchanged; target gazette issues Thu "
    "31 May / Thu 28 Jun 1984 (LOC microfilm LL-02006, onsite only) "
    "remain the only route.]"
))
append_city("khartoum-sd", (
    " [Mop-up-210 (2026-11-09): correction to the mop-209 framing — "
    "Resolution 352/2017 full text is ALREADY HELD "
    "(src_sudan_resolution_352_2017, mop-199: IANA tz-list RAR, read "
    "firsthand from the scan; dated 28 Sep 2017; Clause 2 pins the "
    "instant 2017-10-31T21:00:00Z). The khartoum-sd row is certain on "
    "that source. This pass's new searches (SUNA Arabic; Sudan Gazette "
    "issue-number English) are clean negatives: no SUNA article, no "
    "gazette PDF, no gazette issue number/date anywhere. The ONLY open "
    "Sudan item is the low-priority Gazette issue number/date; no live "
    "route remains except onsite LOC (needs Daniel's approval). Do not "
    "re-run Durham/MoJ/IANA/SUNA searches for the resolution text. "
    "FLAG (re-confirmed): Microsoft's support article still misdates "
    "the switch as 'November 11, 2017' in English, German and "
    "Indonesian — do not cite it for the date.]"
))

# ================= Registry note appends =================
def append_reg(sid, text):
    assert sid in reg, sid
    assert "Mop-up-210" not in reg[sid].get("note", ""), sid
    reg[sid]["note"] = reg[sid].get("note", "") + text

append_reg("src_bne_catalogo_bozp_influencia", (
    " [Mop-up-210 Pass A (text, 2026-11-09): WorldCat VERIFIED "
    "directly — search.worldcat.org/title/boletin-oficial-de-la-zona-"
    "de-influencia-espanola-en-marruecos/oclc/436626650 reads 'Journal, "
    "Magazine, Spanish, 1913-1918 / Publisher: [s.n.], Madrid, "
    "1913-1918'. OCLC 436626650 IS the Influencia title (the "
    "Wikipedia-lead pairing is now confirmed). No ISSN or holdings "
    "shown in the text extraction. Parent live-browser leg: the "
    "WorldCat page shows '4 editions in 18 libraries'; the Featured "
    "list shows 10 (Stanford/Hoover, Dallas Theological Seminary, "
    "Tulsa, Concordia College, Luther Seminary, Concordia Theological "
    "Seminary, HathiTrust, Michigan/Hatcher, Virginia Tech, Library of "
    "Congress); the tab panel text says 'Unable to find libraries on "
    "WorldCat with this item', contradicting the 18-library header — "
    "the full 18 are not displayed. No ISSN is displayed on the page.]"
))
append_reg("src_bne_catalogo_bozp_protectorado", (
    " [Mop-up-210 Pass A (text, 2026-11-09): WorldCat VERIFIED "
    "directly — search.worldcat.org/title/boletin-oficial-de-la-zona-"
    "de-protectorado-espanol-en-marruecos/oclc/436642705 reads 'Journal, "
    "Magazine, Spanish, 1918-1956 / Publisher: Ministerio de Estado, "
    "Ministerio de Estado, Madrid, Tetuán, 1918-1956'. OCLC 436642705 "
    "IS the Protectorado title (BNE's number), Madrid + Tetuán imprint. "
    "HathiTrust Bibliographic API for 436642705 returns empty (not a "
    "HathiTrust record) — HathiTrust is now closed for all four BOZP "
    "OCLC numbers. Parent live-browser leg: the WorldCat page shows "
    "'1 edition in 5 libraries': Hemeroteca Municipal de Madrid, "
    "CSIC, Ministerio de Política Territorial y Memoria Democrática, "
    "Biblioteca Nacional de España, Ministerio de Agricultura, Pesca y "
    "Alimentación. No ISSN is displayed on the page.]"
))
append_reg("src_rebiun_bozp_protectorado_1026611563", (
    " [Mop-up-210 Pass A (text, 2026-11-09): WorldCat VERIFIED "
    "directly — OCLC 1026611563 = Protectorado, 'Journal, Magazine, "
    "Spanish, 1918-1956 / Publisher: Ministerio de Estado, Madrid, "
    "1918-1956'. The REBIUN OCLC tie is independently confirmed. No "
    "ISSN or holdings shown in the WorldCat text extraction. UCLM "
    "record number pinned from the REBIUN link target: "
    "catalogo.biblioteca.uclm.es/opac/BaratzCL?TITN=350015 (page itself "
    "timed out to text fetch). AECID WorldCat Discovery search "
    "(aecid.on.worldcat.org/search?queryString=no:1026611563) yields no "
    "extractable content by text fetch; AECID issue-level holdings "
    "still unknown by text routes. Parent live-browser leg: AECID "
    "holdings CONFIRMED — WorldCat Discovery (Turnstile cleared on "
    "retry) shows the record 'Año 6, n. 23 (10 dic. 1918)-n. 14 "
    "(6 abr. 1956)', 2 holdings at 1 location: Revistas-Consulta en "
    "sala, call number 4H-1262 (NOT 4H-168 as Mora 2012 claimed), "
    "Fondos '1918-1919(1920)1921(1922)1923-1924(1925)1926(1927-1934)"
    "1935(1936)1938(1939)1940(1941-1947)1948-1949(1950-1952)1953-1955"
    "(1956-1957)'; Monografs-Consulta en sala, H-AGR 22 (no Fondos "
    "line). 1924 IS covered: '1923-1924' unbracketed in Fondos and no "
    "1924 issue in the Faltan list — AECID is the confirmed physical "
    "route to BOZP 1924 no. 12. UCLM holdings CORRECTION (live "
    "browser, TITN=350015 Colecciones tab): NOT only 1929/1931/1932 — "
    "also V.18 n.8 (1930 Apr), n.15 (1930 Aug); V.22 n.12 (1934 Apr), "
    "n.19 (1934 Jul); V.23 n.6 (1935 Feb, last received). REBIUN's "
    "summary '(1929), (1931), (1932)' is incomplete; still no 1924 at "
    "UCLM. WorldCat page for this OCLC shows '2 editions in 3 "
    "libraries' but names only 2 (AECID; MITES) — the third library is "
    "not displayed.]"
))
append_reg("src_rebiun_bozp_influencia_1026619615", (
    " [Mop-up-210 Pass A (text, 2026-11-09): WorldCat VERIFIED "
    "directly — OCLC 1026619615 = Influencia, 'Journal, Magazine, "
    "Spanish, 1913-1918 / Publisher: Imprenta del Ministerio de "
    "Estado, Madrid, 1913-1918'. The REBIUN OCLC tie is independently "
    "confirmed. REBIUN PDF view of this record adds: 'Periodicidad "
    "actual: Quincenal', 'El n.1 incluye tres mapas', 'Índices al "
    "final de cada número y al final de cada año'. The PDF view "
    "contains NO holdings/location section. Alternate ODA host exposed "
    "by the PDF view: odarebiun1.pro.baratznet.cloud:28443. Parent "
    "live-browser leg: the 3rd-location mystery is SOLVED — there is "
    "no third distinct institution: REBIUN counts 3 Localizaciones "
    "but names only AECID + UPO, and UPO holds TWO catalogue links "
    "(Alma docids 991001765109704989 and 991001987867304989); the count "
    "counts links, not institutions. The second Influencia record "
    "(detail .../MTM4NjQ5, ISSNs 1888-8097 + 9943-4334, successor ISSN "
    "1888-8100) is likewise solved: 8 Localizaciones, 7 institutions "
    "named (BC, UCM, UDE, UPM, UPVA, USC, USE) — Biblioteca de "
    "Catalunya holds TWO catalogue links (Alma docids "
    "991015738719706706 and 991015739019706706). Its only in-REBIUN "
    "Comprende statement is Deusto's: '1913-1917 (1918)'. USE (Sevilla, "
    "FAMA) is online-only (BNE Hemeroteca Digital, 1913-1918), no "
    "physical Comprende. UPO/BC Alma links were DNS-unreachable in the "
    "browser (ERR_NAME_NOT_RESOLVED); UCM's REBIUN link is a Cloudflare-"
    "gated WorldCat Discovery search — Comprende statements for those "
    "holdings remain unread. WorldCat page for OCLC 1026619615 shows "
    "'1 edition in 2 libraries': AECID and Ministerio de Política "
    "Territorial y Memoria Democrática.]"
))
append_reg("bne-catalogo-prensa-revistas-marcxml", (
    " [Mop-up-210 Pass A (text, 2026-11-09): BNE MARCXML still "
    "unreachable by curl — https://www.bne.es/media/datosgob/catalogo-"
    "bibliografico/seriadas/seriadas-MARCXML.xml returns HTTP 403 "
    "(653,871-byte block page, curl exit 18; SHA-256 "
    "5a5cba32568c82aba716f958f9ffe1580471e6c47118f60aec8df1eaac8ac9ac) and "
    "the alternate descarga-page tarball "
    "https://www.bne.es/redBNE/alma/SuministroRegistros/Bibliograficos/"
    "SERIADA-xml_new.tar.gz likewise HTTP 403 (184,569-byte block "
    "page, curl exit 18; SHA-256 "
    "ae3bf2fdc7c606c92655a76f0d375e651e669f27b653ce765d0834a70e87ffdd). "
    "Block files hashed and deleted; no dump obtained, no OCLC grep "
    "run. Internet Archive advancedsearch returns 0 items for both "
    "BOZP titles. Parent live-browser leg: one attempt at the task URL "
    "returned Cloudflare Error 521 'Web server is down' (2026-11-09 "
    "04:32:54 UTC, Ray ID a57a18a6a8da8f51) — the BNE host itself was "
    "down, not merely blocking; the 403-vs-521 difference suggests the "
    "block may be intermittent/host-state dependent. Do NOT retry "
    "either URL by curl/text fetch (403, do-not-retry); a later "
    "live-browser retry after the host recovers is the route.]"
))
append_reg("src_hathitrust_fo_index_000541730", (
    " [Mop-up-210 Pass B: Michigan 1930 pt.4 item id pinned via "
    "HathiTrust Bibliographic API (2026-11-09): mdp.39015076222333, "
    "pdus, Full view. Michigan 1930 pt.1 mdp.39015076222028, pt.2 "
    "mdp.39015076222176 likewise confirmed. Archive.org text-readable "
    "copies of all four 1930 volumes now identified (see "
    "src_archive_org_fo_index_1930_pt4); the pt.4 TANGIER heading "
    "negative was independently confirmed from the archive.org OCR "
    "(zero 'Greenwich' in the whole volume).]"
))
append_reg("src_hathitrust_fo_index_102205611", (
    " [Mop-up-210 Pass B: archive.org text-readable copies of all four "
    "1930 volumes identified "
    "(index-to-the-correspondence-of-the-foreign-office_1930_1_a-e / "
    "_1930_2_f-l / _1930_3_m-r / _1930_4_s-z) — corrects mop-209 Pass C "
    "'no archive.org copy'. The pt.4 negative is now doubly confirmed: "
    "Babel live browser (mop-208 leg 4) AND archive.org OCR (this "
    "pass) — TANGIER heading pp.1711-1713 read in full, zero "
    "'Greenwich' in the whole pt.4 volume, Time (Summer Time) "
    "pp.1755-1756 covers US/Argentina/Belgium/Netherlands/Portugal/"
    "Spain/France only. Pt.3 'Greenwich' = 2 hits, both non-Morocco "
    "(Icelandic weather forecasts GMT; Greenwich Hospital Society).]"
))
append_reg("src_tna_fo371_14996_15009", (
    " [Mop-up-210 Pass B: files 497/679 identified from the 1930 index "
    "(pt.3 Morocco section pp.1180-1181 + pt.4 Tangier heading "
    "pp.1711-1713, archive.org OCR). File 497 = inter-zone "
    "customs/fiscal/telegraph, including Tangier-zone items: "
    "W944/497/28, W497/497/28 (file), W4514/497/28, W4179/W4637/497/28, "
    "W4686/497/28, W12371/W10801/497/28 — papers 497/944 in FO "
    "371/15000, the rest in FO 371/15001. File 679 = FRENCH ZONE "
    "political/military (Berber dahir unrest W8183/.../679/28, "
    "Marrakesh W1297/679/28, tribesmen W7534/W9507/679/28, Sgatt "
    "plateau W4683/W5859/W6731/679/28, French policy W679/W1165/679/28) "
    "— NOT Tangier-related; papers straddle FO 371/15001/15002. Neither "
    "file has a time item in the index. TNA Discovery text fetch failed "
    "this pass (empty body, HTTP 202, 2026-11-09, not retried), so "
    "catalogue descriptions still rest on the mop-208 live-browser "
    "read; piece contents need Kew viewing or a copy order; nothing "
    "digitised. Parent live-browser leg (2026-11-09 04:31-04:33 UTC): "
    "descriptions verified verbatim — FO 371/15000 (C2772665) 'Morocco. "
    "Code 28 Files 199 (papers 12335 - end) - 497 (to paper 1098)'; FO "
    "371/15001 (C2772666) 'Morocco. Code 28 Files 497 (papers 2097 - "
    "end) - 679 (to paper 4586)'; FO 371/15002 (C2772667) 'Morocco. "
    "Code 28 Files 679 (papers 4683 - end) - 1027 (to paper 2592)'; all "
    "three state 'This record has not been digitised and cannot be "
    "downloaded'. File 497 therefore spans 15000 (to paper 1098) and "
    "15001 (papers 2097-end); file 679 spans 15001 (to paper 4586) and "
    "15002 (papers 4683-end).]"
))
append_reg("src-eg-law51-1982", (
    " [Mop-up-210 Pass C: the 51-vs-54 conflict is RESOLVED in favour "
    "of 51. The repealing Law 4/1985 plate (issue 17bis, 30 Apr 1985, "
    "p. 2) Art. 1 repeals 'Law 51/1982'; manshurat node 32831 re-read "
    "by text fetch 2026-11-09 (doc. no. 51, 1982; issued 30 Jun 1982; "
    "published 5 Jul 1982; in force 25 Jul 1982). The '54' figure comes "
    "from a single self-contradictory paragraph in the 2023 bill's "
    "explanatory memorandum (arabkhabar, 25 Oct 2023: 51 enacted, 54 "
    "repealed). Law 54/1982 is the diplomatic/consular corps law "
    "(laweg.net State Council principles, 4 Apr 1998 session), an "
    "unrelated statute whose number the memorandum conflated.]"
))
append_reg("src-eg-law4-1985", (
    " [Mop-up-210 Pass C: Art. 1 of this law repealing 'Law 51/1982' "
    "(read firsthand from the gazette plate, issue 17bis, 30 Apr 1985, "
    "p. 2) is the second gazette-level confirmation that the 1982 "
    "summer-time law is 51, not 54 — see the note appended to "
    "src-eg-law51-1982 for the full resolution of the 51-vs-54 "
    "conflict.]"
))
append_reg("src_es_bvph_bozp", (
    " [Mop-up-210 (parent live-browser leg, 2026-11-09 04:31-04:43 UTC): "
    "BVPH returned HTTP 429 Too Many Requests on the first request to "
    "the Protectorado record (idPublicacion=1000483) — fifth consecutive "
    "run rate-limited. Whether the 1924 run is digitised, and whether "
    "issue no. 12 (~25 June 1924) is present with OCR, remains "
    "UNVERIFIED. Do NOT retry until a much longer cooling-off has "
    "passed (weeks, not days). The AECID physical holding (4H-1262, "
    "1924 covered) is now the confirmed route to the issue itself.]"
))

# ================= Write back =================
assert len(cities) == n_cities_before, (len(cities), n_cities_before)
assert len(reg) == n_reg_before + len(NEW_SOURCES), (len(reg), n_reg_before)
with open(CITIES, "w", encoding="utf-8") as f:
    json.dump(cities, f, indent=1, ensure_ascii=False)
    f.write("\n")
with open(REG, "w", encoding="utf-8") as f:
    json.dump(reg, f, indent=1, ensure_ascii=False)
    f.write("\n")

# Regenerate ATTRIBUTIONS.md from the registry (generated file, do not hand-edit).
spec = importlib.util.spec_from_file_location(
    "compile_tzdata", os.path.join(DB, "tools", "compile_tzdata.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
mod.regenerate_attributions(DB)

print("cities:", n_cities_before, "->", len(cities))
print("sources:", n_reg_before, "->", len(reg), "(+", len(NEW_SOURCES), "new)")
