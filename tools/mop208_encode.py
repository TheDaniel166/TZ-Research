"""Mop-up-208 encoder (2026-11-08): t9b-m4 remainder — BOZP/BNE/REBIUN,
Egypt 1984 (LOC Egypt row ESTABLISHED; CRL FOG Egypt holdings), FO 413
Part 67 (TNA catalogue + HathiTrust 1930 index), Sudan 352/2017 (MoJ
download centre has no 2017 issue).

Coordinator + 3 research passes (text) + 4 live-browser legs run by
the parent in parallel (BNE/REBIUN; LOC ArcGIS Egypt row; CRL FOG
Egypt; HathiTrust 1930 FO index / archive.org FO_413_80).

RESULT: 0 new rows (honest negatives + corrections throughout); 810
cities (+0); sources 1758 -> 1771 (+13 new); registry note appends
x5; city note appends x4 (tangier-ma city note, tetouan-ma city
note, cairo-eg 1983-07-11 row, khartoum-sd 2017-10-31 row); validate
13/13; 0 merged-chain breaks.

HEADLINE -- BNE CATALOGUE: DIGITISED ONLY FOR THE 1913-1918 TITLE
(live-browser leg 1, catalogo.bne.es, 2026-11-08 22:15-22:45 UTC).
Protectorado title (1918-1956, ISSN 1888-8100, OCLC 436642705) is
PRINT ONLY at BNE (Sede Central Sala de Prensa y Revistas, Z/1153;
Existencias 1918-1956; Enlaces: MARC XML only, no Hemeroteca link)
— on catalogue evidence 1924 no. 12 is NOT available digitised at
BNE; the Martin Corrales (2012) digitisation claim is contradicted
for this title as far as the current catalogue shows. Influencia
title (1913-1918, ISSN 1888-8097, OCLC 436626650) HAS a Hemeroteca
Digital link + a separate online-version record (ISSN online
2990-5575, 'Texto completo disponible'). Hemeroteca Digital itself
was NOT directly verified: Cloudflare Turnstile uncleared after two
bot-challenge attempts (checkbox clicks reset / tabs hung
page_busy ~15 min; runtime refused a further environment move).
BNE MARCXML serials dump NOT grepped: the browser hung rendering
the large file (~11 min page_busy; no 403/429) — needs a curl/wget
download outside the browser.

HEADLINE -- REBIUN RESOLVED FOR BOTH BOZP TITLES (live-browser leg
1, catalogo.rebiun.org): OCLC 1026611563 = Protectorado title (ISSN
9943-4342, 1919-1957; holdings: AECID, no Comprende; Univ. de
Castilla-La Mancha, Toledo, (1929), (1931), (1932) only); OCLC
1026619615 = Influencia title (ISSN 9943-4334, 1913-1918, N.1 10
abr 1913-n.22 25 nov 1918; 'Nota general: Disponible digitalizado
en la Biblioteca Nacional de Espana'; holdings: AECID + Univ. Pablo
Olavide, no Comprende). OCLC numbers now tied to titles. ISSN/date
discrepancies stand: REBIUN 9943-4342/9943-4334, 1919-1957 vs BNE
1888-8100/1888-8097, 1918-1956; OCLC 1026611563/1026619615 are
REBIUN/WorldCat numbers, BNE's are 436642705/436626650. AECID
holdings ranges still unpinned (REBIUN gives no Comprende; AECID
WorldCat link Cloudflare-gated).

HEADLINE -- LOC EGYPT ROW ESTABLISHED (live-browser leg 2,
2026-11-08 22:15-22:21 UTC): the LOC Foreign Legal Gazettes Guide
ArcGIS dashboard Egypt entry shows al-Jaridah al-rasmiyah
1974-2010, 2012-2019 on MICROFILM (LCCN 79646276, Microfilm
LL-02006, 328 items, Law Library Reading Room, Madison LM242).
Itemised 1984 reels, all 'Available': (1984 Jan-Mar), (1984
Apr-Aug), (1984 Sept-Dec) — the Apr-Aug reel covers the 31 May-29
Jun 1984 Ramadan DST window. Caveats: holdings statement is
'Incomplete' (1975-1995), reels are listed by date range only
(no issue numbers), so it is NOT proven every issue of the window
is on the reel, nor which issue number holds the DST instrument.
Digitised-Onsite Only (LCCN 79646107) and Print rows do NOT cover
1984. Use requires the Law Library Reading Room onsite or
ask-a-librarian (needs Daniel's approval). This supersedes the
coordinator summary's 'LOC row still unchecked' — Pass B could not
read the dashboard by text fetch; the parent's live-browser leg
did.

HEADLINE -- CRL FOG EGYPT (live-browser leg 3, catalog.crl.edu,
2026-11-08 22:15-22:32 UTC): CRL does NOT hold the Arabic 1984
issues. Arabic al-Jaridah (record 1332407, FOG MF-113): 'Center
has: FOG MF-113 Sep. 9, 1971-Aug., 1982' — no 1984. The one 1984
lead is the FRENCH edition, Journal officiel du Gouvernement
egyptien (record 863192, FOG MF-176, 'Translated from the Arabic
edition', twice weekly): holdings read 'FOG MF-176 v.49-65
1922-1938. FOG MF-176 v.76-85 1949-1958. FOG MF-176 1967-1969.
FOG MF-176 Sep., 1982-1991' — but its item table lists only 39
reels (r.1-r.39, 1922-1958); NO reels itemized for 1967-1969 or
1982-1991, so 1984 coverage is stated but NOT itemized and its
physical existence is unverified (needs asking CRL; not done).
If real, the French 1984 issues could be borrowed on microfilm or
requested as digital delivery via a member library's ILL office
(CRL lends to member libraries, not individuals). FOG partner
institutions (Harvard Law, LC Law Library, NYPL, Michigan Law, LA
County Law) NOT checked for Arabic 1984. No digitised 1984 Arabic
gazette exists at CRL (al-Waqai e-resource year facet 1828-1895
only; al-Waqai a supplement since 1976, would not carry the DST
decree anyway).

HEADLINE -- FO 413 PART 67 (live-browser leg 4, 2026-11-08
22:15-22:36 UTC): pinned as a catalogue entity but contents still
unread. TNA Discovery FO 413/80 = 'Further Correspondence Part
LXVII', '1930 July-Dec', NOT digitised, Kew only (neighbours:
79 = Part LXVI Jan-Jun 1930; 81 = Part LXVIII Jan-Jun 1931).
The archive.org file FO_413_80 is NOT Part 67 — its OCR opens
'PART 68 / JANUARY TO JUNE 1931', a second, separate scan of the
same volume as FO_413_81 (30 pages, ~11 MB, md5
5bae60197791c6946b0830ef6b8ce10f); zero 'Greenwich' in its OCR, as
in 79 (Part 66) and 81 (Part 68). Part 67 is the one file missing
between correctly labelled 79 and 81; no online scan exists. The
HathiTrust 1930 FO correspondence index (4 parts, Univ. of
Minnesota items umn.31951d02154610r/11p/12n/13l — CORRECTION to
mop-207: 'umn.' is Minnesota, NOT Michigan; the Michigan copy is
the separate record 000541730) was read in full for the Morocco
heading (Pt.3 pp.1180-1181), Tangier heading (Pt.4 pp.1711-1713)
and 'Time (Summer Time)' heading (Pt.4 p.1755): NO Morocco/Tangier
time material at all; 'Greenwich' hits are place/hospital/college
only (Pt.1: 1, Pt.2: 8, Pt.3: 2, Pt.4: 0). Morocco correspondence
is filed W..../28 (Western Department, Morocco = 28). The index
cannot split 1930 W/28 files by half-year (no despatch dates), so
a Jul-Dec 1930 Tangier-time despatch, if one exists, is not
identifiable from index routes. Caveat: zero-Greenwich findings
are OCR-text findings; the Morocco/Tangier/Time sections were read
in full in text form.

HEADLINE -- SUDAN 352/2017 (Pass C, text, 2026-11-08): still
unrecovered, but a live official route was found and checked — the
Sudan Ministry of Justice download centre (moj.gov.sd/files/
index/28) lists Official Gazette issues 2015-2026 (43 files, 15
Oct 2026 back to 15 Feb 2015) and contains NO 2017 issue (nearest
15 Jan 2018 / 15 Feb 2015); 2020-2021 Nos. 1904-1920 present,
consistent with the LOC holdings gap. Pagination/search not
determinable by text fetch. Remaining routes: onsite LOC
reading-room terminals or ask-a-librarian (needs Daniel's
approval). Jurisiti Africa's new Sudan index (1 Nov 2026) points
at the same MoJ centre.

HEADLINE -- EGYPT 1984 REMAINING ROUTES (Pass B, text): FBIS June
1984 is now the best-defined route — HathiTrust index 000073919
v.4 (1983-1984, Michigan, search-only) under the Middle East &
North Africa series title, then Readex full text (subscription)
or Columbia microfiche/bound volumes. East View Al-Ahram covers
June 1984 but is paywalled, with a UIUC microfilm flag 'Missing
issue 1984:May'. MENA Premium al-Jumhuriyah (1962-86) is
premium-tier only. 31 May-29 Jun 1984 bracket unchanged.

HEADLINE -- BOZP NEW ROUTE (Pass A): the HD Influencia full-text
zip (1913-1918) is downloadable from the title list — grep its OCR
for 1913-1918 Tangier time items (next-pass task, not a row now;
no content read this pass). Discrepancies to resolve when records
are in hand: Influencia ISSN 1888-8097 (HD/CESEDEN) vs 9943-4334
(Mora 2012); end date 25/12/1918 (HD) vs n.22 25 Nov 1918 (Mora)
vs 'numero 10 de diciembre' 1918 (Arques); OCLC 436626650
(BNE, now verified) vs 1026619615 (REBIUN/WorldCat).

ENCODING:
- Registry: +13 sources (East View Al-Ahram; East View MENA
  Premium al-Jumhuriyah; Readex FBIS Daily Reports; HathiTrust
  FBIS index 000073919; TNA FO 409/43; Sudan MoJ download centre;
  LOC Egypt microfilm LL-02006; CRL FOG Egypt French MF-176; TNA
  FO 413/80 catalogue; BNE catalogue Protectorado; BNE catalogue
  Influencia; REBIUN Protectorado 1026611563; REBIUN Influencia
  1026619615).
  NOT re-registered (note append instead — all already exist or
  are duplicates): src_crl_fog_database (EXISTS — duplicates the
  src_crl_fog_faq lineage), src_hathitrust_fo_index_1930_umn
  (same HathiTrust record as existing
  src_hathitrust_fo_index_102205611; Minnesota correction + pt.3
  item id belong as a note there).
  NOT registered (superseded): the coordinator's proposed
  'bne-hd-bozp-influencia-1888-8097' and 'bne-hd-title-list' —
  superseded by the two BNE catalogue records registered here
  (the HD title page itself never loaded — Cloudflare — and reuse
  terms for the digitised zip were not stated).
- Registry note appends x5 (src_crl_fog_faq; src_hathitrust_fo_
  index_102205611; src_loc_flg_guide; src_aecid_bozp_holdings;
  bne-catalogo-prensa-revistas-marcxml).
- City note appends: tangier-ma city note; tetouan-ma city note;
  cairo-eg 1983-07-11 row (LOC Egypt row established + CRL FOG +
  FBIS route); khartoum-sd 2017-10-31 row (MoJ centre clean
  negative for 2017).
- Coordinator-summary corrections (recorded here, not in the db):
  Pass B's 'LOC Guide Egypt row still unchecked' is superseded by
  the parent's live-browser leg 2 (microfilm LL-02006, 1984 reels
  itemised); the coordinator correctly folded the three text
  passes; the four parent browser legs were folded by the parent
  at encode time.
"""

import json
import os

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
assert n_reg_before == 1758, n_reg_before
assert n_over_before == 5601, n_over_before
print("pre-run: keys %d cities %d sources %d overrides %d"
      % (n_keys_before, n_cities_before, n_reg_before, n_over_before))

# ================= Registry: 13 new sources =================
NEW_SOURCES = {
    "src_eastview_al-ahram_digital_archive": {
        "id": "src_eastview_al-ahram_digital_archive",
        "title": "East View Al-Ahram Digital Archive (1875-2018), Global Press Archive",
        "url": "https://www.digento.de/titel/108334.html",
        "license": "Paywalled commercial database (East View Information Services) — LEAD ONLY, no content ingested; access restricted to subscribing institutions",
        "note": (
            "Covers June 1984 (1875-2018/19, searchable full text) — "
            "strongest live press route for the Egypt 1984 Ramadan DST "
            "break. UIUC microfilm flags 'Missing issue 1984:May'; "
            "whether the digital archive also lacks May 1984 is "
            "unestablished. Search Arabic 'التوقيت الصيفي' late May-June "
            "1984. (Pass B, 2026-11-08.)"
        ),
    },
    "src_eastview_mena_premium_al-jumhuriyah": {
        "id": "src_eastview_mena_premium_al-jumhuriyah",
        "title": "East View MENA Premium Collection — al-Jumhuriyah (Egypt, 1962-86)",
        "url": "https://library.georgetown.edu/news/new-databases-provide-middle-eastern-newspapers",
        "license": "Paywalled commercial database (East View Information Services / CRL Alliance) — LEAD ONLY, no content ingested; al-Jumhuriyah is premium-tier, not open access",
        "note": (
            "al-Jumhuriyah (Egypt, 1962-86) covers June 1984; needs "
            "CRL-member/subscribing-institution access. Same "
            "Arabic-term search as Al-Ahram. (Pass B, 2026-11-08.)"
        ),
    },
    "src_fbis_daily_reports_readex": {
        "id": "src_fbis_daily_reports_readex",
        "title": "Readex FBIS Daily Reports, 1941-1996 (full-text database)",
        "url": "http://guides.lib.berkeley.edu/c.php?g=137536&p=2968996",
        "license": "Paywalled commercial database (Readex) of US government (FBIS) content — LEAD ONLY, no content ingested; licensed institutional access",
        "note": (
            "June 1984 Daily Report falls under the Middle East & "
            "North Africa series title; HathiTrust index v.4 "
            "(1983-1984) is the search-only finding aid "
            "(catalog.hathitrust.org/Record/000073919). Best-defined "
            "remaining route for a one-line DST-suspension notice. "
            "(Pass B, 2026-11-08.)"
        ),
    },
    "src_hathitrust_fbis_index_000073919": {
        "id": "src_hathitrust_fbis_index_000073919",
        "title": "HathiTrust record 000073919 — Daily report, Middle East & Africa. Index (FBIS, NewsBank, c1980-c1987)",
        "url": "https://catalog.hathitrust.org/Record/000073919",
        "license": "Public domain (US government work) for indexed FBIS content; HathiTrust record metadata freely viewable",
        "note": (
            "Finding aid only: index v.4 1983-1984 / v.5 1984-1985, "
            "Michigan, Limited (search only). June 1984 falls under "
            "the Middle East & North Africa series title, so the index "
            "lookup is v.4. (Pass B, 2026-11-08.)"
        ),
    },
    "src_tna_fo409_43": {
        "id": "src_tna_fo409_43",
        "title": "TNA Discovery: FO 409/43, Index to General Correspondence 1930, Part III M-R",
        "url": "https://beta.nationalarchives.gov.uk/catalogue/id/C250901/",
        "license": "OGL 3.0",
        "attribution": "The National Archives, Kew (TNA Discovery catalogue entry FO 409/43).",
        "note": (
            "Catalogue description only; 'Access information is "
            "unavailable'. This is the piece holding the Morocco (M) "
            "entries of the 1930 index — the W-number recovery target "
            "(= HathiTrust 1930 pt.3, umn.31951d02154612n). No digitised "
            "copy shown by TNA. (Pass C, 2026-11-08.)"
        ),
    },
    "src_moj_sd_gazette_download_centre": {
        "id": "src_moj_sd_gazette_download_centre",
        "title": "Sudan Ministry of Justice — Download centre, Official Gazette (الجريدة الرسمية)",
        "url": "https://moj.gov.sd/files/index/28",
        "license": "Sudan Government official gazette (public record); reuse terms not stated on the page — verify before reuse",
        "attribution": "Republic of Sudan, Ministry of Justice (moj.gov.sd).",
        "note": (
            "Live official gazette listing checked 2026-11-08: 43 "
            "files, 15 Oct 2026 back to 15 Feb 2015; NO 2017 issue "
            "listed (nearest 15 Jan 2018 / 15 Feb 2015). 2020-2021 "
            "issues Nos. 1904-1920 present. Pagination/search not "
            "determinable by text fetch — live-browser check still "
            "needed. Does NOT contain Resolution 352/2017 as listed. "
            "(Pass C, 2026-11-08.)"
        ),
    },
    "src_loc_flg_egypt_microfilm_ll02006": {
        "id": "src_loc_flg_egypt_microfilm_ll02006",
        "title": "Library of Congress, Foreign Legal Gazettes Guide (ArcGIS dashboard) — Egypt entry: al-Jaridah al-rasmiyah, microfilm 1974-2010, LCCN 79646276, Microfilm LL-02006",
        "url": "https://lccn.loc.gov/79646276",
        "license": "Public domain (US federal work)",
        "attribution": "Library of Congress, Law Library (Foreign Legal Gazettes Guide; catalogue record LCCN 79646276).",
        "note": (
            "1984 reels Jan-Mar / Apr-Aug / Sept-Dec all 'Available', "
            "Law Library Reading Room (Madison, LM242), onsite only; "
            "holdings 'Incomplete' (1975-1995); Apr-Aug 1984 reel "
            "covers the 31 May-29 Jun 1984 Ramadan DST window. Reels "
            "listed by date range only — no issue numbers, so it is "
            "NOT proven every issue of the window is on the reel, nor "
            "which issue number holds the DST instrument. "
            "Digitized-Onsite Only (LCCN 79646107) and Print rows do "
            "NOT cover 1984. Dashboard: https://loc.maps.arcgis.com/"
            "apps/dashboards/72089675f5e845f99d8e6c12e892b96a "
            "(needed a reload + ~30 s before the map/table appeared). "
            "Use requires the Reading Room onsite or ask-a-librarian "
            "(needs Daniel's approval). (Parent live-browser leg 2, "
            "2026-11-08 22:15-22:21 UTC.)"
        ),
    },
    "src_crl_fog_egypt_french_mf176": {
        "id": "src_crl_fog_egypt_french_mf176",
        "title": "CRL catalog record 863192: Journal officiel du Gouvernement égyptien (French edition of al-Jaridah al-rasmiyah), FOG MF-176",
        "url": "https://catalog.crl.edu/record/863192?ln=en",
        "license": "Public domain (pre-1931 / government gazette; verify per issue)",
        "attribution": "Center for Research Libraries (catalog record 863192).",
        "note": (
            "Holdings statement claims 'FOG MF-176 Sep., 1982-1991' "
            "but NO reels are itemized for that range (item table "
            "lists only 39 reels, r.1-r.39, 1922-1958) — 1984 coverage "
            "is stated but NOT itemized and its physical existence is "
            "unverified (needs asking CRL; not done). Translated from "
            "the Arabic edition, twice weekly, includes supplements "
            "and extraordinary numbers. If real, the French 1984 "
            "issues could be borrowed on microfilm or requested as "
            "digital delivery via a member library's ILL office (CRL "
            "lends to member libraries, not individuals). (Parent "
            "live-browser leg 3, 2026-11-08 22:15-22:32 UTC.)"
        ),
    },
    "src_tna_fo413_80_catalogue": {
        "id": "src_tna_fo413_80_catalogue",
        "title": "TNA Discovery: FO 413/80 — Foreign Office Confidential Print Morocco, Further Correspondence Part LXVII (1930 Jul-Dec)",
        "url": "https://discovery.nationalarchives.gov.uk/details/r/C1368143",
        "license": "OGL 3.0",
        "attribution": "The National Archives, Kew (TNA Discovery catalogue entry FO 413/80).",
        "note": (
            "FO 413/80 = Part LXVII, 01 Jul 1930 - 31 Dec 1930; 'This "
            "record has not been digitised and cannot be downloaded' — "
            "Kew viewing/copy order only. Neighbours: FO 413/79 = "
            "Part LXVI Jan-Jun 1930; FO 413/81 = Part LXVIII Jan-Jun "
            "1931. The archive.org file FO_413_80 is a duplicate Part "
            "68 scan (Jan-Jun 1931), NOT Part 67. (Parent "
            "live-browser leg 4, 2026-11-08 22:15-22:36 UTC.)"
        ),
    },
    "src_bne_catalogo_bozp_protectorado": {
        "id": "src_bne_catalogo_bozp_protectorado",
        "title": "BNE catalogue: Boletín oficial de la zona de Protectorado Español en Marruecos (1918-1956), ISSN 1888-8100, OCLC 436642705",
        "url": "https://catalogo.bne.es/discovery/fulldisplay?docid=alma991059307869708606&context=L&vid=34BNE_INST:CATALOGO&lang=es",
        "license": "CC0 (BNE catalogue data)",
        "attribution": "Biblioteca Nacional de España",
        "note": (
            "PRINT RECORD ONLY — no digital/Hemeroteca link (Enlaces: "
            "MARC XML only). Holdings: Sede Central Sala de Prensa y "
            "Revistas (Z/1153); Existencias 1918-1956; Año 6, n.23 (10 "
            "dic 1918)-n.14 (6 abr 1956); n.23-24 of 1918 bound with "
            "n.1-22 of 1918 of the earlier title (ZR/888). On "
            "catalogue evidence 1924 no. 12 is NOT available digitised "
            "at the BNE. ISSN search returns 1-1 de 1 Resultados "
            "(print record alone, no online-version record). (Parent "
            "live-browser leg 1, 2026-11-08 22:15-22:45 UTC.)"
        ),
    },
    "src_bne_catalogo_bozp_influencia": {
        "id": "src_bne_catalogo_bozp_influencia",
        "title": "BNE catalogue: Boletín oficial de la zona de influencia española en Marruecos (1913-1918), ISSN 1888-8097, OCLC 436626650",
        "url": "https://catalogo.bne.es/discovery/fulldisplay?vid=34BNE_INST:CATALOGO&docid=alma991059200879708606&context=L",
        "license": "CC0 (BNE catalogue data)",
        "attribution": "Biblioteca Nacional de España",
        "note": (
            "Print record WITH a Hemeroteca Digital link (Enlaces: "
            "Hemeroteca Digital -> hemerotecadigital.bne.es/issn/"
            "1888-8097) plus a separate online-version record "
            "(alma991052684259708606; ISSN online 2990-5575; "
            "'Disponible en línea', 'Texto completo disponible'). "
            "Range: Año 1 n1 (10 abr 1913)-año 6 n22 (25 nov 1918). "
            "ISSN search returns 1-2 de 2 Resultados (Internet + "
            "print) — the contrast with ISSN 1888-8100 (print only). "
            "Hemeroteca issue-level list NOT directly verified "
            "(Cloudflare Turnstile uncleared after two bot-challenge "
            "attempts). (Parent live-browser leg 1, 2026-11-08 "
            "22:15-22:45 UTC.)"
        ),
    },
    "src_rebiun_bozp_protectorado_1026611563": {
        "id": "src_rebiun_bozp_protectorado_1026611563",
        "title": "REBIUN: Boletín oficial de la zona de protectorado español en Marruecos (OCLC 1026611563)",
        "url": "https://catalogo.rebiun.org/OpacDiscovery/public/catalog/detail/b2FpOmNlbGVicmF0aW9uOmVzLmJhcmF0ei5yZW4vMTM4NjUx",
        "license": "Public domain (REBIUN catalogue record)",
        "attribution": "Red de Bibliotecas Universitarias Españolas (REBIUN)",
        "note": (
            "ISSN 9943-4342; 'Madrid ; Tetuán : Ministerio de Estado. "
            "Dirección General de Marruecos y Colonias, 1919-1957'; "
            "Localizaciones: 2 — (1) Bibliotecas de la AECID, no "
            "'Existencias'/'Comprende' statement (only 'Consultar en "
            "el catálogo' -> AECID WorldCat, Cloudflare-gated, not "
            "pursued); (2) Universidad de Castilla-La Mancha, "
            "Existencias: TO, [Traductores]; (1929), (1931), (1932). "
            "No 1918 or 1924 holdings shown. (Parent live-browser leg "
            "1, 2026-11-08 22:15-22:45 UTC.)"
        ),
    },
    "src_rebiun_bozp_influencia_1026619615": {
        "id": "src_rebiun_bozp_influencia_1026619615",
        "title": "REBIUN: Boletín oficial de la zona de influencia española en Marruecos (OCLC 1026619615)",
        "url": "https://catalogo.rebiun.org/OpacDiscovery/public/catalog/detail/b2FpOmNlbGVicmF0aW9uOmVzLmJhcmF0ei5yZW4vMTM4NjUw",
        "license": "Public domain (REBIUN catalogue record)",
        "attribution": "Red de Bibliotecas Universitarias Españolas (REBIUN)",
        "note": (
            "ISSN 9943-4334; 'Madrid : Imprenta del Ministerio de "
            "Estado, 1913-1918'; N.1 (10 abr 1913)-n.22 (25 nov 1918); "
            "'Nota general: Disponible digitalizado en la Biblioteca "
            "Nacional de España'; 'Título posterior: Boletín oficial "
            "de la zona de protectorado español en Marruecos, "
            "9943-4342, (1918-1956)'. Localizaciones: 3 counted but "
            "only two libraries named (discrepancy as displayed): "
            "Bibliotecas de la AECID + Universidad Pablo Olavide, "
            "neither with an 'Existencias' statement. (Parent "
            "live-browser leg 1, 2026-11-08 22:15-22:45 UTC.)"
        ),
    },
}

for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    assert entry["title"] and entry["url"] and entry["license"], sid
    reg[sid] = entry

# ================= Registry note appends (existing entries) =================
def append_reg(sid, text):
    assert sid in reg, sid
    assert "Mop-up-208" not in reg[sid].get("note", ""), sid
    reg[sid]["note"] = reg[sid].get("note", "") + text

append_reg("src_crl_fog_faq", (
    " Mop-up-208 browser leg 3 (live browser, catalog.crl.edu, "
    "2026-11-08 22:15-22:32 UTC): CRL FOG Egypt holdings now read in "
    "full — 8 records. Arabic al-Jaridah (record 1332407, FOG "
    "MF-113): 'Center has: FOG MF-113 Sep. 9, 1971-Aug., 1982' — NO "
    "1984 Arabic at CRL. French edition (record 863192, FOG MF-176): "
    "holdings state 'FOG MF-176 Sep., 1982-1991' but NO reels are "
    "itemized for that range (item table lists only r.1-r.39, "
    "1922-1958) — 1984 coverage stated, NOT itemized, physical "
    "existence unverified (needs asking CRL; not done). If real, "
    "French 1984 issues could be borrowed on microfilm or requested "
    "as digital delivery via a member library's ILL office (CRL "
    "lends to member libraries, not individuals). FOG partners "
    "(Harvard Law, LC Law Library, NYPL, Michigan Law, LA County "
    "Law) NOT checked for Arabic 1984. No digitised 1984 Arabic "
    "gazette exists at CRL (al-Waqai e-resource year facet 1828-1895 "
    "only). (src_crl_fog_egypt_french_mf176.)"
))

append_reg("src_hathitrust_fo_index_102205611", (
    " Mop-up-208 browser leg 4 (live browser, 2026-11-08 22:15-22:36 "
    "UTC): CORRECTION — 'umn.' is the University of MINNESOTA, not "
    "Michigan (mop-207's 'Michigan items' label was wrong); the "
    "Michigan copy is the separate record 000541730. All four parts "
    "read (pt.1 A-E 660 scans, pt.2 F-L 440, pt.3 M-R 520, pt.4 S-Z "
    "500): Morocco heading (pt.3 pp.1180-1181), Tangier heading "
    "(pt.4 pp.1711-1713) and 'Time (Summer Time)' heading (pt.4 "
    "p.1755) read in full — NO Morocco/Tangier time material at all; "
    "'Greenwich' hits are place/hospital/college only. Morocco "
    "correspondence is filed W..../28 (Western Department, Morocco = "
    "28). The index cannot split 1930 W/28 files by half-year (no "
    "despatch dates), so a Jul-Dec 1930 Tangier-time despatch, if "
    "one exists, is not identifiable from index routes. Caveat: "
    "zero-Greenwich findings are OCR-text findings."
))

append_reg("src_loc_flg_guide", (
    " Mop-up-208 browser leg 2 (live browser, 2026-11-08 22:15-22:21 "
    "UTC): the EGYPT row is now checked — the ArcGIS dashboard Egypt "
    "entry shows al-Jaridah al-rasmiyah 1974-2010, 2012-2019 on "
    "MICROFILM (LCCN 79646276, Microfilm LL-02006, 328 items, Law "
    "Library Reading Room, Madison LM242). Itemised 1984 reels, all "
    "'Available': (1984 Jan-Mar), (1984 Apr-Aug), (1984 Sept-Dec) — "
    "the Apr-Aug reel covers the 31 May-29 Jun 1984 Ramadan DST "
    "window. Caveats: holdings 'Incomplete' (1975-1995); reels "
    "listed by date range only (no issue numbers), so it is NOT "
    "proven every issue of the window is on the reel, nor which "
    "issue number holds the DST instrument. Digitized-Onsite Only "
    "(LCCN 79646107) and Print rows do NOT cover 1984. Use requires "
    "the Reading Room onsite or ask-a-librarian (needs Daniel's "
    "approval). Dashboard needed a reload + ~30 s before the "
    "map/table appeared. (src_loc_flg_egypt_microfilm_ll02006.)"
))

append_reg("src_aecid_bozp_holdings", (
    " Mop-up-208 browser leg 1 (live browser, REBIUN, 2026-11-08 "
    "22:15-22:45 UTC): REBIUN title search RESOLVED for both BOZP "
    "titles — OCLC 1026611563 = Protectorado (ISSN 9943-4342, "
    "1919-1957): AECID holdings with NO 'Comprende' statement "
    "(only 'Consultar en el catálogo' -> AECID WorldCat, "
    "Cloudflare-gated); Univ. de Castilla-La Mancha, Toledo, "
    "(1929), (1931), (1932) only. OCLC 1026619615 = Influencia "
    "(ISSN 9943-4334, 1913-1918): AECID + Univ. Pablo Olavide, "
    "neither with an 'Existencias' statement; 'Disponible "
    "digitalizado en la Biblioteca Nacional de España'. AECID "
    "holdings ranges still unpinned at issue level. "
    "(src_rebiun_bozp_protectorado_1026611563, "
    "src_rebiun_bozp_influencia_1026619615.)"
))

append_reg("bne-catalogo-prensa-revistas-marcxml", (
    " Mop-up-208 browser leg 1 (live browser, 2026-11-08 22:15-22:45 "
    "UTC): MARCXML serials dump STILL NOT grepped — the browser "
    "hung rendering the large file (page_unresponsive / page_busy "
    "~11 min; no 403/429 observed) and the file was not downloaded; "
    "OCLC 1026611563 / 1026619615 grep still pending. Try a "
    "curl/wget download outside the browser. Note: the BNE "
    "catalogue records now show OCLC 436642705 (Protectorado) and "
    "436626650 (Influencia) — 1026611563/1026619615 are "
    "REBIUN/WorldCat numbers, not BNE's."
))

# ================= City note appends =================
# --- tangier-ma city note ---
tg = cities["tangier-ma"]
assert "Mop-up-208" not in tg.get("note", "")
tg["note"] += (
    " Mop-up-208 (Pass C + parent live-browser leg 4, 2026-11-08 "
    "22:15-22:36 UTC): FO 413 Part 67 pinned as a catalogue entity "
    "but contents still unread — TNA FO 413/80 = 'Further "
    "Correspondence Part LXVII', 1930 July-Dec, NOT digitised, Kew "
    "only (neighbours: 79 = Part LXVI Jan-Jun 1930; 81 = Part LXVIII "
    "Jan-Jun 1931). The archive.org file FO_413_80 is NOT Part 67: "
    "its OCR opens 'PART 68 / JANUARY TO JUNE 1931', a second, "
    "separate scan of the same volume as FO_413_81 (30 pages, ~11 "
    "MB); zero 'Greenwich' in its OCR, as in 79 (Part 66) and 81 "
    "(Part 68) — mop-207's sequential-numbering inference (80 = "
    "Part 67) is falsified. The HathiTrust 1930 FO correspondence "
    "index (4 parts, Univ. of Minnesota items — CORRECTION to "
    "mop-207: 'umn.' is Minnesota, NOT Michigan; the Michigan copy "
    "is record 000541730) was read in full for the Morocco heading "
    "(pt.3 pp.1180-1181), Tangier heading (pt.4 pp.1711-1713) and "
    "'Time (Summer Time)' heading (pt.4 p.1755): NO Morocco/Tangier "
    "time material at all; 'Greenwich' hits are place/hospital/"
    "college only. Morocco correspondence is filed W..../28. The "
    "index cannot split 1930 W/28 files by half-year (no despatch "
    "dates), so a Jul-Dec 1930 Tangier-time despatch, if one exists, "
    "is not identifiable from index routes. Caveat: zero-Greenwich "
    "findings are OCR-text findings. Only route for Part 67 contents "
    "is physical Kew viewing or a TNA copy order. "
    "(src_tna_fo413_80_catalogue, src_hathitrust_fo_index_102205611, "
    "src_tna_fo409_43.)"
)

# --- tetouan-ma city note ---
tt = cities["tetouan-ma"]
assert "Mop-up-208" not in tt.get("note", "")
tt["note"] += (
    " Mop-up-208 (Pass A + parent live-browser leg 1, 2026-11-08 "
    "22:15-22:45 UTC): BNE catalogue — digitised version ONLY for "
    "the 1913-1918 Influencia title (ISSN 1888-8097, OCLC 436626650; "
    "Hemeroteca Digital link + separate online record, ISSN online "
    "2990-5575, 'Texto completo disponible'). The 1918-1956 "
    "Protectorado title (ISSN 1888-8100, OCLC 436642705) is PRINT "
    "ONLY at BNE (Sede Central Z/1153, 1918-1956, no digital link) — "
    "on catalogue evidence 1924 no. 12 is NOT available digitised "
    "at the BNE; the Martin Corrales (2012) digitisation claim is "
    "contradicted for this title as far as the current catalogue "
    "shows. Hemeroteca Digital issue-level list NOT directly verified "
    "(Cloudflare Turnstile uncleared after two bot-challenge "
    "attempts). REBIUN RESOLVED for both titles: OCLC 1026611563 = "
    "Protectorado (ISSN 9943-4342, 1919-1957; AECID no Comprende; "
    "UCLM Toledo 1929/1931/1932 only); OCLC 1026619615 = Influencia "
    "(ISSN 9943-4334, 1913-1918; 'Disponible digitalizado en la "
    "Biblioteca Nacional de España'; AECID + Univ. Pablo Olavide). "
    "ISSN/date discrepancies stand (REBIUN 9943-4342/9943-4334, "
    "1919-1957 vs BNE 1888-8100/1888-8097, 1918-1956; OCLC "
    "1026611563/1026619615 are REBIUN/WorldCat numbers, BNE's are "
    "436642705/436626650). BNE MARCXML dump STILL NOT grepped "
    "(browser hung rendering ~11 min; needs curl/wget outside the "
    "browser). NEW ROUTE: grep the HD Influencia full-text zip "
    "(1913-1918) OCR for Tangier time items. 1924 no. 12 STILL "
    "UNPINNED. (src_bne_catalogo_bozp_protectorado, "
    "src_bne_catalogo_bozp_influencia, "
    "src_rebiun_bozp_protectorado_1026611563, "
    "src_rebiun_bozp_influencia_1026619615, "
    "bne-catalogo-prensa-revistas-marcxml.)"
)

# --- cairo-eg: 1983-07-11 row ---
cg = cities["cairo-eg"]
crow = next(o for o in cg["overrides"]
            if o["at_utc"] == "1983-07-11T23:00:00Z")
assert crow["certainty"] == "probable", crow["certainty"]
assert "Mop-up-208" not in crow["note"]
crow["note"] += (
    " Mop-up-208 (Pass B + parent live-browser legs 2-3, 2026-11-08): "
    "LOC EGYPT ROW ESTABLISHED — the LOC Foreign Legal Gazettes "
    "Guide ArcGIS dashboard Egypt entry shows al-Jaridah "
    "al-rasmiyah 1974-2010, 2012-2019 on MICROFILM (LCCN 79646276, "
    "Microfilm LL-02006, Law Library Reading Room, Madison LM242); "
    "itemised 1984 reels, all 'Available': (1984 Jan-Mar), (1984 "
    "Apr-Aug), (1984 Sept-Dec) — the Apr-Aug reel covers the 31 "
    "May-29 Jun 1984 Ramadan DST window. Caveats: holdings "
    "'Incomplete'; reels by date range only (no issue numbers), so "
    "it is NOT proven every issue of the window is on the reel, nor "
    "which issue number holds the DST instrument. Digitized-Onsite "
    "Only and Print rows do NOT cover 1984. Use requires the Reading "
    "Room onsite or ask-a-librarian (needs Daniel's approval). CRL: "
    "Arabic al-Jaridah (FOG MF-113) ends Aug 1982 — NO 1984 Arabic "
    "at CRL; French edition (FOG MF-176) states 'Sep., 1982-1991' "
    "holdings but NO reels itemized for that range — existence "
    "unverified (needs asking CRL); if real, ILL/digital delivery "
    "via a member library is possible. FOG partners NOT checked for "
    "Arabic 1984. FBIS June 1984 is now the best-defined remaining "
    "route: HathiTrust index 000073919 v.4 (1983-1984, Michigan, "
    "search-only) under the Middle East & North Africa series title, "
    "then Readex full text (subscription) or Columbia "
    "microfiche/bound volumes. East View Al-Ahram covers June 1984 "
    "but is paywalled, with a UIUC microfilm flag 'Missing issue "
    "1984:May'. MENA Premium al-Jumhuriyah (1962-86) premium-tier "
    "only. Ramadan 1404 AH bracket unchanged: 31 May-29 June 1984, "
    "Eid 30 June, 696 hours. (src_loc_flg_egypt_microfilm_ll02006, "
    "src_crl_fog_egypt_french_mf176, src_hathitrust_fbis_index_"
    "000073919, src_fbis_daily_reports_readex, "
    "src_eastview_al-ahram_digital_archive, "
    "src_eastview_mena_premium_al-jumhuriyah, src_loc_flg_guide, "
    "src_crl_fog_faq.)"
)

# --- khartoum-sd: 2017-10-31 row ---
kh = cities["khartoum-sd"]
krow = next(o for o in kh["overrides"]
            if o["at_utc"] == "2017-10-31T21:00:00Z")
assert krow["certainty"] == "certain", krow["certainty"]
assert "Mop-up-208" not in krow["note"]
krow["note"] += (
    " Mop-up-208 Pass C (text, 2026-11-08): Sudan Res. 352/2017 "
    "still unrecovered, but a live official route was found and "
    "checked — the Sudan Ministry of Justice download centre "
    "(moj.gov.sd/files/index/28) lists Official Gazette issues "
    "2015-2026 (43 files, 15 Oct 2026 back to 15 Feb 2015) and "
    "contains NO 2017 issue (nearest 15 Jan 2018 / 15 Feb 2015); "
    "2020-2021 Nos. 1904-1920 present, consistent with the LOC "
    "holdings gap. Pagination/search not determinable by text fetch "
    "— live-browser check of the centre still needed. Remaining "
    "routes: onsite LOC reading-room terminals or ask-a-librarian "
    "(needs Daniel's approval). Jurisiti Africa's new Sudan index "
    "(1 Nov 2026) points at the same MoJ centre. "
    "(src_moj_sd_gazette_download_centre.)"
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


chain_tg = merged_chain("Africa/Casablanca", cities["tangier-ma"])
chain_tt = merged_chain("Africa/Casablanca", cities["tetouan-ma"])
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
assert n_over == n_over_before, (n_over, n_over_before)
assert len(reg2) == n_reg_before + 13, (len(reg2), n_reg_before)
for sid in NEW_SOURCES:
    assert sid in reg2, sid
    e = reg2[sid]
    assert e["title"] and e["url"] and e["license"], sid
for sid in ("src_crl_fog_faq", "src_hathitrust_fo_index_102205611",
            "src_loc_flg_guide", "src_aecid_bozp_holdings",
            "bne-catalogo-prensa-revistas-marcxml"):
    assert "Mop-up-208" in reg2[sid]["note"], sid
assert "Mop-up-208" in cities2["tangier-ma"].get("note", "")
assert "Mop-up-208" in cities2["tetouan-ma"].get("note", "")
cg2 = cities2["cairo-eg"]
cr2 = next(o for o in cg2["overrides"]
           if o["at_utc"] == "1983-07-11T23:00:00Z")
assert "Mop-up-208" in cr2["note"]
k2 = cities2["khartoum-sd"]
kr2 = next(o for o in k2["overrides"]
           if o["at_utc"] == "2017-10-31T21:00:00Z")
assert "Mop-up-208" in kr2["note"]
print("mop-up-208 encode OK: 0 new rows; +13 sources; 5 registry note"
      " appends; 4 city note appends (tangier-ma city note, tetouan-ma"
      " city note, cairo-eg 1983-07-11, khartoum-sd 2017-10-31);"
      " cities %d; sources %d; overrides %d; chains Tangier %d,"
      " Tetouan %d, Cairo %d, Khartoum %d"
      % (n_cities_before, len(reg2), n_over, chain_tg, chain_tt,
         chain_cg, chain_kh))
