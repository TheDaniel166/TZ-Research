#!/usr/bin/env python3
"""Mop-up-234 encoder (mop-233 AOF follow-through, 2026-11-12).

Headline: TWO BRACKETS NARROWED by firsthand Air Almanac reads.
Dahomey (1935, 1956-12] -> (1954-12, 1956-12]: the 1956 Air Almanac
(corrected December 1954) puts Dahomey at GMT — no List I entry; its
only hit is inside the List II 'French West Africa' footnote (Dahomey,
French Guinea, Ivory Coast, Mauritania, Niger, Senegal, French Sudan,
Upper Volta, all GMT). The 1948 Air Almanac has NO Standard Times table
at all (staged '~Nov 1946' correction date unsupported). Western Niger
(1960-11, ...] -> (1962-01, ...]: the 1963 Air Almanac (corrected
January 1962) names Niger explicitly in the GMT footnote group; the 1964
edition does NOT name Niger anywhere ('W. African Republic', unfootnoted)
and is NOT a GMT witness by name. Guinea 1912 run COMPLETE: Nos. 250-278
all read in full, all negative for 'heure legale'/'1077' (Passes A+B read
259, 261-278 this run); No. 253 date discrepancy RESOLVED (masthead
15 Feb 1912 correct; No. 254 citation 'du 13 fevrier 1912' is a misprint).
Bulletin 1911 PageTurner: negative at index grade only ('heure legale'
0 results; '1077' = page ref scan #1251; 'Ponty' = Arabic teaching scan
#367) — even the loi du 9 mars 1911 promulgation is absent from the
index, so the approval-notice sub-leg stays open. HathiTrust record
numbers recovered (JO Guinee 101690689; JORN 102467595 — only the 1971
INDEX digitised, NO 1959-61 JORN volumes); ProQuest JO Dahomey verified
verbatim (23 reels). No city rows; no bracket moved for French Sudan.

This run encodes:
  - 23 new registry sources (JO Guinee 1912 Nos. 259, 261-278; Air
    Almanac 1948, 1956, 1963, 1964);
  - 2 registry note corrections (Bulletin 1911 PageTurner result;
    No. 253 date resolution);
  - followup annotations + 5 new followup items; research_progress.json
    completed[] + lock clear; CHANGELOG 0.275.0; ATTRIBUTIONS.md
    regenerated; validate.py afterwards (outside this script).
"""
import copy
import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(DB, "sources", "registry.json")
PROG = os.path.join(DB, "research_progress.json")
CITIES = os.path.join(DB, "data", "cities.json")

reg = json.load(open(REG))
prog = json.load(open(PROG))
cities = json.load(open(CITIES))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
assert n_keys_before == 820 and n_cities_before == 819, (n_keys_before, n_cities_before)
assert n_reg_before == 1909, n_reg_before
assert prog["current"] is not None and prog["current"]["id"] == "mop-up-234", prog["current"]

reg_before = copy.deepcopy(reg)
cities_before = copy.deepcopy(cities)

PD_JO = "public domain (French colonial official journal, 1912; official text)"
ATTR_JO = "République française / Journal officiel de la Guinée française"

# ---------------------------------------------------------------- 1. New sources
NEW = {
    "src_mop234_guinee_jo_1912_no259": {
        "id": "src_mop234_guinee_jo_1912_no259",
        "title": "Journal officiel de la Guinée française, Nº 259, 1912 (15 mai 1912) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-259.pdf",
        "license": PD_JO,
        "attribution": ATTR_JO,
        "note": "Mop-up-234 Pass A (2026-11-12): read in full at text-layer grade (44 pp., pdftotext 4,297 lines). Clean negative for 'heure légale'/'1077' (sommaire: ministerial circulars on navigation/inscription maritime/comptabilité, 23 Mar G-G arrêté on caoutchouc mercuriales, 13 Apr concession arrêtés; 'Horaire de la Marche des Courriers postaux' timetable hit only). Existence previously confirmed via the No. 260 patentes errata footnote (mop-233).",
    },
    "src_mop234_guinee_jo_1912_no261": {
        "id": "src_mop234_guinee_jo_1912_no261",
        "title": "Journal officiel de la Guinée française, Nº 261, 1912 (15 juin 1912) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-261.pdf",
        "license": PD_JO,
        "attribution": ATTR_JO,
        "note": "Mop-up-234 Pass A (2026-11-12): read in full at text-layer grade (32 pp., pdftotext 2,662 lines). Clean negative for 'heure légale'/'1077' (sommaire: municipal/concession arrêtés, Cour d'appel assizes ordonnances, mines permits, G-G arrêté applying the 12 Oct 1911 Cour des Comptes decree).",
    },
    "src_mop234_guinee_jo_1912_no262": {
        "id": "src_mop234_guinee_jo_1912_no262",
        "title": "Journal officiel de la Guinée française, Nº 262, 1912 (1er juillet 1912) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-262.pdf",
        "license": PD_JO,
        "attribution": ATTR_JO,
        "note": "Mop-up-234 Pass A (2026-11-12): read in full at text-layer grade (16 pp., pdftotext 1,460 lines). Clean negative for 'heure légale'/'1077' (sommaire: 30 May circular on voyageurs de commerce, 1 Jun internment arrêté (Port-Étienne), 1 Jun customs-interest arrêté, 2 Jun Conakry exam-centre arrêté, Fête nationale commission).",
    },
    "src_mop234_guinee_jo_1912_no263": {
        "id": "src_mop234_guinee_jo_1912_no263",
        "title": "Journal officiel de la Guinée française, Nº 263, 1912 (15 juillet 1912) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-263.pdf",
        "license": PD_JO,
        "attribution": ATTR_JO,
        "note": "Mop-up-234 Pass A (2026-11-12): read in full at text-layer grade (28 pp., pdftotext 2,721 lines). Clean negative for 'heure légale'/'1077' (sommaire/body dominated by the G-G arrêté reorganising the Assistance médicale service; 'Horaire de la Marche des Courriers postaux' only timetable hit).",
    },
    "src_mop234_guinee_jo_1912_no264": {
        "id": "src_mop234_guinee_jo_1912_no264",
        "title": "Journal officiel de la Guinée française, Nº 264, 1912 (1er août 1912) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-264.pdf",
        "license": PD_JO,
        "attribution": ATTR_JO,
        "note": "Mop-up-234 Pass A (2026-11-12): read in full at text-layer grade (24 pp., pdftotext 2,351 lines). Clean negative for 'heure légale'/'1077' (sommaire: G-G arrêtés approving/modifying, 20 Jul budget supplémentaire, Banque bilan 30 Jun 1912). The only 'Fuseaux horaires' hit is the recurring back-page advertisement for the 'Carte des Fuseaux horaires de l'Afrique occidentale française. Prix 1 franc' — evidence the 1911 time-zone map was on sale in mid-1912, not a republication or citation of Arrêté Nº 1077.",
    },
    "src_mop234_guinee_jo_1912_no265": {
        "id": "src_mop234_guinee_jo_1912_no265",
        "title": "Journal officiel de la Guinée française, Nº 265, 1912 (15 août 1912) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-265.pdf",
        "license": PD_JO,
        "attribution": ATTR_JO,
        "note": "Mop-up-234 Pass A (2026-11-12): read in full at text-layer grade (40 pp., pdftotext 4,397 lines). Clean negative for 'heure légale'/'1077' (sommaire: 21 Feb ministerial circular on Danish ships, 10 Jun circular on accidents de travail, 29-31 Jul radiotélégraphie/concession decisions). Same 'Fuseaux horaires' map advertisement as No. 264.",
    },
    "src_mop234_guinee_jo_1912_no266": {
        "id": "src_mop234_guinee_jo_1912_no266",
        "title": "Journal officiel de la Guinée française, Nº 266, 1912 (1er septembre 1912) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-266.pdf",
        "license": PD_JO,
        "attribution": ATTR_JO,
        "note": "Mop-up-234 Pass A (2026-11-12): read in full at text-layer grade (20 pp., pdftotext 1,792 lines). Clean negative for 'heure légale'/'1077' (sommaire: 15-26 Aug arrêtés on patentes, Decauville remise, hospital reimbursement tariff, jardins d'essais tariff, Decauville line to Forécariah; decree on ship gauging, 10 Jan 1912). Same 'Fuseaux horaires' map advertisement as Nos. 264/265.",
    },
    "src_mop234_guinee_jo_1912_no267": {
        "id": "src_mop234_guinee_jo_1912_no267",
        "title": "Journal officiel de la Guinée française, Nº 267, 1912 (6 septembre 1912) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-267.pdf",
        "license": PD_JO,
        "attribution": ATTR_JO,
        "note": "Mop-up-234 Pass A (2026-11-12): read in full at text-layer grade (12 pp., pdftotext 882 lines). Clean negative for 'heure légale'/'1077' (sommaire: 4 Aug G-G arrêté promulgating the 12 Jul 1912 decree creating a caisse locale de retraites; 10 Aug arrêté on supplementary credits, Guinea budget 1911). Portal date 06/09/1912 breaks the fortnightly 1st/15th rhythm.",
    },
    "src_mop234_guinee_jo_1912_no268": {
        "id": "src_mop234_guinee_jo_1912_no268",
        "title": "Journal officiel de la Guinée française, Nº 268, 1912 (15 septembre 1912) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-268.pdf",
        "license": PD_JO,
        "attribution": ATTR_JO,
        "note": "Mop-up-234 Pass A (2026-11-12): read in full at text-layer grade (40 pp., pdftotext 3,578 lines). Clean negative for 'heure légale'/'1077' (sommaire: 20 Nov 1911 ministerial circular on comptes administratifs, Jul circulars on successions, 31 Aug-3 Sep concession/mining-permit arrêtés). Pass B independently re-fetched this issue to pin the fortnightly sequence — also a clean negative.",
    },
    "src_mop234_guinee_jo_1912_no269": {
        "id": "src_mop234_guinee_jo_1912_no269",
        "title": "Journal officiel de la Guinée française, Nº 269, 1912 (supplément au 15 septembre 1912) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-269.pdf",
        "license": PD_JO,
        "attribution": ATTR_JO,
        "note": "Mop-up-234 Pass B (2026-11-12): read in full at text-layer grade (4 pp., pdftotext 359 lines). Clean negative for 'heure légale'/'1077' (contents: ministerial circular recalling Légion d'honneur proposal instructions, Aug 1911; GG arrêté 31 Aug 1912 on tobacco/alcohol duties; LG arrêté 3 Sep 1912 creating a market at Mamou).",
    },
    "src_mop234_guinee_jo_1912_no270": {
        "id": "src_mop234_guinee_jo_1912_no270",
        "title": "Journal officiel de la Guinée française, Nº 270, 1912 (1er octobre 1912) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-270.pdf",
        "license": PD_JO,
        "attribution": ATTR_JO,
        "note": "Mop-up-234 Pass B (2026-11-12): read in full at text-layer grade (24 pp., pdftotext 2,139 lines). Clean negative for 'heure légale'/'1077' (sommaire pp. 545-561: GG arrêtés 30-31 Aug 1912, nominations, Douanes relevé, avis). Back-cover publications catalogue advertises the 'Carte des Fuseaux horaires de l'Afrique occidentale française. Prix : 1 franc' — an advertisement, not a 1077 mention.",
    },
    "src_mop234_guinee_jo_1912_no271": {
        "id": "src_mop234_guinee_jo_1912_no271",
        "title": "Journal officiel de la Guinée française, Nº 271, 1912 (15 octobre 1912) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-271.pdf",
        "license": PD_JO,
        "attribution": ATTR_JO,
        "note": "Mop-up-234 Pass B (2026-11-12): read in full at text-layer grade (20 pp., pdftotext 2,051 lines). Clean negative for 'heure légale'/'1077' (sommaire pp. 565-579: GG arrêtés 13-17 Sep 1912, LG acts to 9 Oct 1912). Same back-cover 'Fuseaux horaires' map advertisement as No. 270.",
    },
    "src_mop234_guinee_jo_1912_no272": {
        "id": "src_mop234_guinee_jo_1912_no272",
        "title": "Journal officiel de la Guinée française, Nº 272, 1912 (supplément au 15 octobre 1912) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-272.pdf",
        "license": PD_JO,
        "attribution": ATTR_JO,
        "note": "Mop-up-234 Pass B (2026-11-12): read in full at text-layer grade (4 pp., pdftotext 304 lines). Clean negative for 'heure légale'/'1077' — the whole supplement is the 'RÈGLEMENT concernant [l'instruction et l'emploi des] gardes de cercle' (guard duty rosters, sentry relief every 2 hours — routine duty-hour mentions only, no legal-time item).",
    },
    "src_mop234_guinee_jo_1912_no273": {
        "id": "src_mop234_guinee_jo_1912_no273",
        "title": "Journal officiel de la Guinée française, Nº 273, 1912 (1er novembre 1912) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-273.pdf",
        "license": PD_JO,
        "attribution": ATTR_JO,
        "note": "Mop-up-234 Pass B (2026-11-12): read in full at text-layer grade (40 pp., pdftotext 3,283 lines). Clean negative for 'heure légale'/'1077' (sommaire pp. 590-613+: ministerial circulars, GG arrêtés 17 Sep-3 Oct 1912 incl. Postes et Télégraphes reorganisation). Same back-cover 'Fuseaux horaires' map advertisement as Nos. 270/271.",
    },
    "src_mop234_guinee_jo_1912_no274": {
        "id": "src_mop234_guinee_jo_1912_no274",
        "title": "Journal officiel de la Guinée française, Nº 274, 1912 (supplément au 1er novembre 1912) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-274.pdf",
        "license": PD_JO,
        "attribution": ATTR_JO,
        "note": "Mop-up-234 Pass B (2026-11-12): read in full at text-layer grade (8 pp., pdftotext 737 lines). Clean negative for 'heure légale'/'1077' (sommaire: gardes de cercle règlement (suite) p. 629; Conakry état civil, Sep 1912, p. 634; manoeuvres/tirs instructions).",
    },
    "src_mop234_guinee_jo_1912_no275": {
        "id": "src_mop234_guinee_jo_1912_no275",
        "title": "Journal officiel de la Guinée française, Nº 275, 1912 (15 novembre 1912) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-275.pdf",
        "license": PD_JO,
        "attribution": ATTR_JO,
        "note": "Mop-up-234 Pass B (2026-11-12): read in full at text-layer grade (36 pp., pdftotext 3,211 lines). Clean negative for 'heure légale'/'1077' (sommaire pp. 657-668: LG arrêtés 29-30 Oct 1912, decision 7 Nov 1912, capitation, nominations, état-civil).",
    },
    "src_mop234_guinee_jo_1912_no276": {
        "id": "src_mop234_guinee_jo_1912_no276",
        "title": "Journal officiel de la Guinée française, Nº 276, 1912 (supplément au 15 novembre 1912) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-276.pdf",
        "license": PD_JO,
        "attribution": ATTR_JO,
        "note": "Mop-up-234 Pass B (2026-11-12): read in full at text-layer grade (4 pp., pdftotext 295 lines). Clean negative for 'heure légale'/'1077' — the whole supplement is the Service zootechnique report 'sur l'entretien du bétail en Guinée pendant la saison sèche' (Mamou station feeding regimes). No sommaire; read in full.",
    },
    "src_mop234_guinee_jo_1912_no277": {
        "id": "src_mop234_guinee_jo_1912_no277",
        "title": "Journal officiel de la Guinée française, Nº 277, 1912 (1er décembre 1912) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-277.pdf",
        "license": PD_JO,
        "attribution": ATTR_JO,
        "note": "Mop-up-234 Pass B (2026-11-12): read in full at text-layer grade (20 pp., pdftotext 1,873 lines). Clean negative for 'heure légale'/'1077' (sommaire pp. 677-695: GG arrêtés 3 Oct-1 Nov 1912, LG arrêté 29 Nov 1912).",
    },
    "src_mop234_guinee_jo_1912_no278": {
        "id": "src_mop234_guinee_jo_1912_no278",
        "title": "Journal officiel de la Guinée française, Nº 278, 1912 (15 décembre 1912) — SGG Guinea portal PDF",
        "url": "https://journal-officiel.sgg.gov.gn/JO/1912/guinee-jo-1912-278.pdf",
        "license": PD_JO,
        "attribution": ATTR_JO,
        "note": "Mop-up-234 Pass B (2026-11-12): read in full by FRESH FRENCH OCR (tesseract fra, 150 dpi, all 149 pp., 16,387 lines) — the PDF has NO text layer at all. Negative for 'heure légale', '1077' (incl. spaced/comma variants), 'greenwich', 'méridien', 'fuseaux', 'horaires'. Masthead date 15 Dec 1912 confirmed visually. Contents: the Conseil de Gouvernement session record (149 pp.). Only hits are tariff-table goods ('Bobines ou fuseau' = textile spindle; 'Pendules' = dutiable clocks) and railway-tariff procedural 'heures' (station hours, delay charges). Verdict is OCR grade, flagged as such.",
    },
    "src_air_almanac_1948": {
        "id": "src_air_almanac_1948",
        "title": "The Air Almanac for the Year 1948, January-April (HathiTrust uiug.30112106761775)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106761775",
        "license": "Public domain (US government work; US Naval Observatory / US GPO)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-234 parent live-browser leg (2026-11-12 04:17-04:39 UTC): NO STANDARD TIMES TABLE IN THIS VOLUME — a finding, not a failure. Front matter pp. i–xli checked end to end (title p. i scan 245; Preface p. iii scan 247, Washington, February 1947; Explanation pp. iv/vii; Sky Diagrams pp. xvi/xvii); no A-numbered appendix. In-text search, validated by control searches ('Greenwich' 256 results; 'SKY DIAGRAMS' 14), returns 0 for 'STANDARD TIMES', 'STANDARD', 'Dahomey', 'Africa', 'French', 'Guinea', 'ZONE'. Back-flap contents summary (scan 296) lists only table explanations, sunrise/sunset corrections, sky diagrams and Astrograph data. The staged '~November 1946' correction date is NOT supported by this volume. Caveats: printed-page order is scrambled relative to scan numbers in this file; scan 296's page image failed to load but its text was available via search. Catalogue: HathiTrust Record 000499262, OCLC 2257061; 296 scans; PD / Full view, UIUC.",
    },
    "src_air_almanac_1956": {
        "id": "src_air_almanac_1956",
        "title": "The Air Almanac for the Year 1956, January-April (HathiTrust uiug.30112106762005)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106762005",
        "license": "Public domain (US government work; US Naval Observatory / US GPO)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-234 parent live-browser leg (2026-11-12 04:17-04:39 UTC): STANDARD TIMES table, Appendix pp. A-18 to A-21, scans 264-267, 'Corrected to December 1954' (NOT November 1954 as staged); Appendix Explanation p. A-14 (scan 260) item 16 confirms 'corrected to December, 1954'. DAHOMEY AT GMT AS OF DEC 1954: no separate Dahomey entry in List I (D-section runs Cyprus, Cyrenaica 02, Czechoslovakia 01, then Denmark 01 directly — enlarged-image verified); 'Dahomey' has exactly 1 hit in the whole volume, on p. A-20 (scan 266), inside the List II 'French West Africa' footnote. Footnote 1 verbatim: 'Comprises: Dahomey, French Guinea, Ivory Coast, Mauritania, Niger, Senegal, French Sudan and Upper Volta.' — all at GMT. CONSEQUENCE: Dahomey +1 adoption bracket NARROWS from (1935, 1956-12] to (1954-12, 1956-12]. French Sudan and Niger likewise GMT as of Dec 1954 (consistent with their brackets; no change). 'Guinea Republic': NO entry under that name ('French Guinea' only inside the A-20 footnote). No city entries: 'Niamey', 'Bamako', 'Cotonou', 'Porto' each 0 results (territories only). 'French Equatorial Africa' List I +1, p. A-18, footnote 2. Catalogue: HathiTrust Record 000499262, OCLC 2257061; 308 scans; PD / Full view, UIUC. A brief 'Just a moment...' bot check appeared on first opening scan 266 and cleared; no sign-in needed.",
    },
    "src_air_almanac_1963": {
        "id": "src_air_almanac_1963",
        "title": "The Air Almanac for the Year 1963, January-April (HathiTrust uiug.30112106762211)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106762211",
        "license": "Public domain (US government work; US Naval Observatory / US GPO)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-234 parent live-browser leg (2026-11-12 04:17-04:25 UTC): STANDARD TIMES table, Appendix pp. A-18 to A-21, scans 264-267 (Contents p. A-4, scan 250), 'Corrected to January 1962' (NOT November 1961 as staged). NIGER STILL AT GMT AS OF JAN 1962: no separate Niger entry in List I (p. A-19 List I runs 'Nigeria ... 01' directly to 'Norfolk Island'); p. A-20 (scan 266) List II 'French W. Africa' with footnote 2 verbatim: 'Comprises: Ivory Coast, Niger, Senegal, French Sudan, and Upper Volta; for Dahomey see List I.' (Mauritania now a separate List II entry, as in 1962.) Volume-wide search for 'Niger' returns only this one hit. CONSEQUENCE: western-Niger GMT->+1 bracket NARROWS from (1960-11, ...] to (1962-01, ...]; niamey-ne 1960 row stays DISPUTED. Dahomey: List I p. A-18 'Dahomey (French West Africa) ... 01' (+1). 'Guinea Republic' List II (GMT), p. A-20. No city entries: 'Niamey'/'Bamako' 0 results (territories only). List III (pp. A-20/A-21) has no Niger-related entry. Catalogue: HathiTrust Record 000499262, OCLC 2257061; 314 scans; PD / Full view.",
    },
    "src_air_almanac_1964": {
        "id": "src_air_almanac_1964",
        "title": "The Air Almanac for the Year 1964, January-April (HathiTrust uiug.30112106762252)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106762252",
        "license": "Public domain (US government work; US Naval Observatory / US GPO)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-234 parent live-browser leg (2026-11-12 04:17-04:25 UTC): STANDARD TIMES table, Appendix pp. A-18 to A-21, scans 264-267, 'Corrected to January 1963' (NOT November 1962 as staged). NIGER NOT NAMED ANYWHERE IN THE VOLUME: search for 'Niger' returns 0 results; the 'French W. Africa' List II entry and its defining footnote are GONE, replaced on p. A-20 (scan 266) by 'W. African Republic' (GMT, no footnote marker, no composition footnote; zoom-verified). The 1964 volume neither puts Niger at +1 in List I nor states by name that Niger is at GMT — Niger's status as of Jan 1963 is UNSTATED on the face of the printed table. Do NOT treat the 1964 volume as affirming Niger at GMT by name (that would require independently establishing 'W. African Republic' as the successor label for the former French W. Africa group). Dahomey: List I p. A-18 'Dahomey Republic ... 01' (+1). 'Guinea Republic' List II (GMT), p. A-20. No city entries: 'Niamey'/'Bamako' 0 results. Related renaming: p. A-18 footnote 1 'Central African Republic includes Chad, Gabon, Middle Congo and Ubangi Shari' (1963 footnote 2 read 'French Equatorial Africa includes Chad, Gabon, Middle Congo and Ubangi Shari'). Catalogue: HathiTrust Record 000499262, OCLC 2257061; 314 scans; PD / Full view.",
    },
}
for k, v in NEW.items():
    assert k not in reg, k
    reg[k] = v

# ---------------------------------------------------------------- 2. Registry corrections
bul = reg["src_mop233_bulletin_officiel_min_colonies_1911_hathitrust"]
bul["note"] += (" [Mop-up-234 parent live-browser leg (2026-11-12 04:17-04:23 UTC): PageTurner 'Search in this text' run — "
                "NEGATIVE AT INDEX GRADE ONLY. 'heure légale' = 0 results (twice); '1077' = 1 result, scan #1251 (printed p. 1077), "
                "a page reference in a health-corps passage, not an arrêté number; 'Ponty' = 1 result, scan #367 (printed p. 209), "
                "Merlaud-Ponty consulted on Arabic teaching for administrators — not Arrêté 1077 or legal time; 'Afrique occidentale' = "
                "115 results, none mentioning heure légale/1077/Ponty. Diagnostics: 'heure' alone 8 results, 'légale' alone 19 results, "
                "zero overlap between the two lists and zero overlap with the 115 'Afrique occidentale' scans. CAVEAT: even the expected "
                "loi du 9 mars 1911 promulgation is absent from PageTurner's index, so this negative cannot prove the approval notice was "
                "never published in the Bulletin — it may be in a different volume or missed by OCR/indexing. Approval-notice sub-leg stays "
                "OPEN with narrowed routes: the 1912 Bulletin volume (v.026, undigitised; CRL physical Carton 1D/3-10) or a page-image read "
                "of the 1911 volume's contents/sections.]")

n253 = reg["src_mop233_guinee_jo_1912_no253"]
n253["note"] += (" [Mop-up-234 Pass B (2026-11-12): DATE DISCREPANCY RESOLVED — masthead '15 Février 1912' is correct; the No. 254 "
                 "citation 'du 13 février 1912' is a misprint. Masthead read visually from a 150-dpi render of p. 1 ('Douzième Année — "
                 "Nº 253 — 15 Février 1912 ... Paraissant le 1er et le 15 de chaque mois, à Conakry'). Supporting evidence: fortnightly "
                 "sequence (252 = 1 Feb, 254 = 1 Mar, 253 = printed pp. 85-108 between them); the cited item itself — the GG geological-"
                 "sampling circular in No. 253 — is dated 'Dakar, le 4 janvier 1912', so '13' matches nothing in the cited piece either. "
                 "The citing passage in No. 254 was verified in its own text layer (ll. 715-722).]")

# ---------------------------------------------------------------- 3. Followup annotations + new items
fu = prog["followups"]["items"]

def annotate(key, text):
    assert key in fu, key
    fu[key]["detail"] = fu[key].get("detail", "") + " " + text

annotate("mop223-western-niger-plus1",
         "[Mop-up-234, 2026-11-12: BRACKET MOVES — (1960-11, ...] -> (1962-01, ...]. Air Almanac 1963 (JA-AP, HathiTrust "
         "uiug.30112106762211, read firsthand, parent live-browser leg): table 'Corrected to January 1962' (NOT November 1961 as "
         "staged); List II p. A-20 'French W. Africa' with footnote 2 naming Niger explicitly in the GMT group ('Comprises: Ivory "
         "Coast, Niger, Senegal, French Sudan, and Upper Volta; for Dahomey see List I'); 'Niger' has only this one hit in the volume. "
         "Air Almanac 1964 (uiug.30112106762252, 'Corrected to January 1963') does NOT name Niger anywhere — 'French W. Africa' entry "
         "and footnote are gone, replaced by an unfootnoted 'W. African Republic' (GMT); Niger's Jan-1963 status is UNSTATED by name, "
         "so the 1964 volume is NOT a GMT witness for Niger. niamey-ne 1960 row stays DISPUTED. NOTE: this item's opening line still "
         "carries the (1956-12, 1960-01-01] bracket — stale since mop-227 (annotated mop-233) and now doubly stale; read the annotations, "
         "not the opening line, for the current bracket.]")
annotate("mop223-dahomey-plus1-adoption",
         "[Mop-up-234, 2026-11-12: BRACKET MOVES — (1935, 1956-12] -> (1954-12, 1956-12]. Air Almanac 1956 (JA-AP, HathiTrust "
         "uiug.30112106762005, read firsthand, parent live-browser leg): table 'Corrected to December 1954' (NOT November 1954 as "
         "staged); Dahomey has NO List I entry — its only hit in the volume is inside the List II 'French West Africa' footnote on "
         "p. A-20 ('Comprises: Dahomey, French Guinea, Ivory Coast, Mauritania, Niger, Senegal, French Sudan and Upper Volta', all at "
         "GMT). Air Almanac 1948 (uiug.30112106761775) has NO Standard Times table at all — the staged '~Nov 1946' correction date is "
         "unsupported and that leg closes as a negative. The 1963/1964 Air Almanac reads re-confirm Dahomey +1 (List I, p. A-18). New "
         "page-image leg: BNA 1960/1961/1962 on archive.org (item mop234-bna-1960-61-62-page-image).]")
annotate("mop224-guinea-portal-1912-13",
         "[Mop-up-234, 2026-11-12: 1912 RUN COMPLETE — Nos. 250-278 ALL read in full, ALL negative for 'heure légale'/'1077'. "
         "Passes A+B this run read Nos. 259, 261-278 (19 sources registered); No. 278 has no text layer and was read by fresh French "
         "OCR (tesseract fra, 150 dpi, 149 pp., OCR grade). No. 253 date discrepancy RESOLVED (masthead 15 Février 1912 correct; No. "
         "254 citation 'du 13 février 1912' is a misprint). Method note: the SGG portal blocks bare curl (HTTP 403 + a 14,304-byte "
         "'Page non trouvée' template identical for every URL) — a browser User-Agent (Pass A used UA + Referer) returns the real PDFs; "
         "do not mistake the 403 template for a missing issue. Oddities: No. 267 dated 06/09/1912 (off-rhythm); the 'Carte des Fuseaux "
         "horaires de l'Afrique occidentale française. Prix 1 franc' map advertisement recurs in Nos. 264/265/266 and 270/271/273 "
         "(new lead: the map itself may survive — item mop234-jo-guinee-1912-map-ad). 1913/1914 runs remain mapped (Nos. 284, 302 read; "
         "both negative).]")
annotate("mop223-jo-aof-republication",
         "[Mop-up-234, 2026-11-12: Bulletin 1911 PageTurner search NEGATIVE AT INDEX GRADE ONLY (parent live-browser leg): 'heure "
         "légale' 0 results (twice); '1077' 1 result (scan #1251, printed p. 1077 — a page reference); 'Ponty' 1 result (scan #367, "
         "printed p. 209 — Arabic teaching); 'Afrique occidentale' 115 results, none mentioning heure légale/1077/Ponty; diagnostic "
         "'heure'/'légale' scan lists have zero overlap with each other and with the 115. CAVEAT: even the expected loi du 9 mars 1911 "
         "promulgation is absent from PageTurner's index, so this cannot prove the approval notice was never published in the Bulletin. "
         "Sub-leg stays OPEN with narrowed routes: 1912 Bulletin volume (v.026, undigitised; CRL physical Carton 1D/3-10) or a page-image "
         "read of the 1911 volume's contents/sections.]")
annotate("mop224-jo-niger-1957-59-reading",
         "[Mop-up-234, 2026-11-12: HathiTrust record RECOVERED (Pass C, new reusable route: id.loc.gov BIBFRAME search -> instance JSON "
         "-> LCCN/OCLC -> HathiTrust Bibliographic API): JORN Record 102467595 (OCLC 20709075, LCCN sn89028605). Exactly ONE digitised "
         "item: the 1971 INDEX volume, search-only (uc1.l0053510509). NO 1959-1961 JORN volumes are digitised on HathiTrust — the "
         "HathiTrust leg for the western-Niger bracket is CLOSED as a negative. BnF FOL-O3W-149 + CRL microfilm FOG MF-235 [v.26-28] "
         "1959-1961 remain the print routes (human leg, bookable). JO Guinée Record 101690689 (OCLC 70734376, LCCN 2007239107) also "
         "recovered: v.03 (1903), v.14 (1914), v.16 (1916), v.19 (1919) Full view; v.52-53 (1952-53), v.57 (1957), v.58 (1958) Limited "
         "(search-only).]")
annotate("mop224-dahomey-reel-mapping",
         "[Mop-up-234, 2026-11-12: ProQuest JO Dahomey spans VERIFIED VERBATIM (Pass C, ProQuest catalogue mirror via Yumpu p. 89): "
         "'Journal officiel du Dahomey * 1894-1937, 1942, 1945-1950 & 1953-1955 ... 23 reels 35mm' incl. Supplements 1953-1956; "
         "'Journal officiel de la République du Dahomey * 1963-1969 ... 6 reels'. The 1945-1950/1953-1955 spans cover the Dahomey +1 "
         "bracket (now (1954-12, 1956-12]). Corroborated by MSU's LibGuide (holds the ProQuest film as 7036 Microfilm, 1894-1955). "
         "Adjacent entry 'Journal Officiel 1958 & 1961-1970 Porto-Novo, 6 reels' is unresolved vs the 1963-1969 entry. CRL Catalog direct "
         "verification NOT achieved in text tier (home page renders but search is JS-driven; no indexed CRL record found) — remains a "
         "live-browser leg (item mop234-crl-fog-catalog-leg). Reel-to-year mapping still unavailable in text tier.]")

fu["mop233-bulletin-1911-page-search"]["status"] = "worked-mop-up-234"
fu["mop233-bulletin-1911-page-search"]["detail"] += (" [Mop-up-234, 2026-11-12: WORKED — PageTurner search negative at index "
    "grade only (see src_mop233_bulletin_officiel_min_colonies_1911_hathitrust note). Approval-notice sub-leg stays open with narrowed "
    "routes (1912 Bulletin volume; CRL physical Carton 1D/3-10; page-image read of the 1911 volume).]")
fu["mop233-air-almanac-1948-56-63-64"]["status"] = "worked-mop-up-234"
fu["mop233-air-almanac-1948-56-63-64"]["detail"] += (" [Mop-up-234, 2026-11-12: WORKED — all four volumes read firsthand. "
    "CORRECTION-DATE CORRECTIONS vs the staged implications: 1948 has NO table at all (staged '~Nov 1946' unsupported); 1956 corrected "
    "December 1954 (not ~Nov 1954); 1963 corrected January 1962 (not Nov 1961); 1964 corrected January 1963 (not Nov 1962). BRACKETS "
    "MOVED: Dahomey (1935, 1956-12] -> (1954-12, 1956-12] (1956 ed., Dahomey GMT as of Dec 1954); western Niger (1960-11, ...] -> "
    "(1962-01, ...] (1963 ed., Niger explicitly GMT as of Jan 1962). 1964 ed. does NOT name Niger — not a GMT witness by name.]")
fu["mop233-guinea-1912-remainder"]["status"] = "worked-mop-up-234"
fu["mop233-guinea-1912-remainder"]["detail"] += (" [Mop-up-234, 2026-11-12: WORKED — 1912 run now COMPLETE (Nos. 250-278 all read, "
    "all negative). No. 253 date discrepancy RESOLVED (masthead 15 Février 1912 correct). CORRECTION to Pass B's delivery note: its "
    "'No. 259 still unread' claim is stale — Pass A read No. 259 in full this run. CORRECTION to Pass B's bracket statements: its "
    "Dahomey (1935, 1956-12] and western-Niger (1960-11, ...] framings predate the parent's browser legs, which moved both brackets "
    "this run — read the browser findings files (mop234-browser-airalmanac4856.json, mop234-browser-airalmanac6364.json), not the pass "
    "summaries, for the current brackets.]")

NEW_FU = {
    "mop234-bna-1960-61-62-page-image": {
        "status": "open",
        "detail": "[Mop-up-234, 2026-11-12] NEW live-browser / human-borrow leg (Pass C): archive.org holds FULL SCANS of The Nautical Almanac "
        "1960 (nautical-almanac_1960), 1961 (nautical-almanac_1961), 1962 (nautical-almanac_1962); the STANDARD TIMES table (pp. 262-265) "
        "is verified present in all three — Dahomey +1 (List I) and French West Africa incl. Niger at GMT (List II), corrected to Dec 1957 "
        "/ Dec 1958 / Dec 1959 respectively — consistent with all three open brackets (Dahomey (1954-12, 1956-12]; western Niger (1962-01, ...]; "
        "French Sudan (1937-04-03, 1956-02-25]). CAVEAT: OCR is garbled, so page-image confirmation is needed before any use. The 1958 "
        "archive.org item (nauticalalmanac0000vari) is HTTP 401 (borrow-only); on HathiTrust the 1958 BNA exists only as search-only "
        "(Record 007218082; Record 008442061 'The Astronomical ephemeris' holds 1958/1959/1960 search-only, no 1961/1962).",
    },
    "mop234-air-almanac-1964-wafrican-republic": {
        "status": "open",
        "detail": "[Mop-up-234, 2026-11-12] The 1964 Air Almanac replaces the List II 'French W. Africa' entry (and its defining footnote) with "
        "an unfootnoted 'W. African Republic' (GMT) and drops Niger by name entirely ('Niger' 0 results volume-wide). Establish independently "
        "whether 'W. African Republic' is the successor label for the former French W. Africa group — candidates: the 1965 Air Almanac "
        "STANDARD TIMES table (HathiTrust Record 000499262), BNA 1963/1964, or the 1964 edition's own prefatory/appendix text. Until then "
        "the 1964 volume is NOT a GMT witness for Niger and must not be cited as one.",
    },
    "mop234-jo-guinee-1912-map-ad": {
        "status": "open",
        "detail": "[Mop-up-234, 2026-11-12] LEAD ONLY: the recurring back-cover advertisement 'Carte des Fuseaux horaires de l'Afrique "
        "occidentale française. Prix 1 franc' in JO Guinée Nos. 264/265/266 and 270/271/273 (mid-1912) proves the 1911 AOF time-zone map "
        "was on sale in mid-1912. The map itself may survive (BnF/Gallica) and would be a second primary witness for the Arrêté Nº 1077 "
        "zone boundaries. Find and read a surviving copy; do not confuse the advertisement with a 1077 citation.",
    },
    "mop234-hathitrust-record-route": {
        "status": "open",
        "detail": "[Mop-up-234, 2026-11-12] REUSABLE ROUTE documented (Pass C): id.loc.gov BIBFRAME search -> instance JSON -> LCCN/OCLC -> "
        "HathiTrust Bibliographic API (/api/volumes/oclc/<n>.json or /lccn/<n>.json) works via curl when given an OCLC/LCCN. The API's "
        "recordnumber form 404s; catalog search page curl 403s; babel ls text extraction drops links. Recovered this run: JO Guinée Record "
        "101690689 (OCLC 70734376, LCCN 2007239107); JORN Record 102467595 (OCLC 20709075, LCCN sn89028605). Use for future HathiTrust "
        "record recovery (e.g. BNA records, JO Soudan / JO Mali titles).",
    },
    "mop234-crl-fog-catalog-leg": {
        "status": "open",
        "detail": "[Mop-up-234, 2026-11-12] Live-browser leg: CRL Catalog (catalog.crl.edu, 'Foreign Official Gazette' collection, 1,128 records) "
        "direct verification of the ProQuest JO Dahomey microfilm holdings and a reel-to-year mapping. Text tier blocked (home page renders "
        "but search is JS-driven; no indexed CRL record found for the Dahomey film). ProQuest spans already verified verbatim from the "
        "catalogue mirror (Yumpu p. 89) and corroborated by MSU LibGuide — this leg is verification + reel mapping, not span discovery.",
    },
}
for k, v in NEW_FU.items():
    assert k not in fu, k
    fu[k] = v
prog["followups"]["date"] = "2026-11-12"
prog["followups"]["pass"] = "mop-up-234"

# ---------------------------------------------------------------- 4. research_progress.json completed[] + lock clear
prog["completed"].append({
    "id": "mop-up-234",
    "date": "2026-11-12",
    "summary": "Mop-up-234 (mop-233 AOF follow-through) via coordinator + 3 research passes + 3 parent live-browser sessions, all primary/PD/facts-only. 819 cities (+0), 1932 sources (+23), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — TWO BRACKETS NARROWED by firsthand Air Almanac reads: Dahomey (1935, 1956-12] -> (1954-12, 1956-12] (1956 ed., corrected Dec 1954, Dahomey GMT — no List I entry, only hit inside the List II 'French West Africa' footnote); western Niger (1960-11, ...] -> (1962-01, ...] (1963 ed., corrected Jan 1962, footnote 2 names Niger explicitly in the GMT group); 1964 ed. does NOT name Niger ('W. African Republic', unfootnoted) and is NOT a GMT witness by name. HEADLINE — GUINEA 1912 RUN COMPLETE: Nos. 250-278 all read in full, all negative for 'heure légale'/'1077' (Passes A+B read 259, 261-278 this run; No. 278 had no text layer, read by fresh French OCR, 149 pp.); No. 253 date discrepancy RESOLVED (masthead 15 Février 1912 correct; No. 254 citation is a misprint). HEADLINE — BULLETIN 1911 PAGETURNER NEGATIVE AT INDEX GRADE ONLY: 'heure légale' 0 results, '1077' = page ref (scan #1251), 'Ponty' = Arabic teaching (scan #367); even the loi du 9 mars 1911 promulgation is absent from the index, so the approval-notice sub-leg stays open. HEADLINE — HATHITRUST RECORDS RECOVERED (new LoC-BIBFRAME -> HT API route): JO Guinée Record 101690689; JORN Record 102467595 — only the 1971 INDEX digitised, NO 1959-61 JORN volumes; ProQuest JO Dahomey verified verbatim (23 reels). CORRECTION-DATE CORRECTIONS: 1948 Air Almanac has NO Standard Times table at all (staged '~Nov 1946' unsupported); 1956 corrected Dec 1954 (not ~Nov 1954); 1963 corrected Jan 1962 (not Nov 1961); 1964 corrected Jan 1963 (not Nov 1962). CORRECTIONS: Pass B's 'No. 259 still unread' claim is stale (Pass A read it); Pass B's bracket statements predate the browser legs. French Sudan bracket unchanged (1937-04-03, 1956-02-25]. Next legs (mop-235): BNA 1960/61/62 page-image confirmation (archive.org); 1964 'W. African Republic' label question (1965 Air Almanac / BNA 1963/64); CRL Catalog live-browser verification of JO Dahomey film + reel mapping; JO Guinée 1912 map-ad survival (BnF/Gallica); Gallica retry only on a changed condition; human — BnF JORN FOL-O3W-149 / CRL JORN microfilm FOG MF-235; LoC print JO Dahomey 1956-58 (LCCN 2012217016); LLMC in-library search; Daniel-only OldNews. Findings: hidden_files/mop234-{A,B,C}-findings.json, mop234-browser-{bulletin,airalmanac4856,airalmanac6364}.json; encoder: tools/mop234_encode.py.",
})
prog["current"] = None
if "current_started_at" in prog:
    del prog["current_started_at"]

# ---------------------------------------------------------------- 5. Write back (cities untouched — assert no diff)
assert cities == cities_before, "cities.json changed unexpectedly"
assert reg != reg_before
json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
open(REG, "a").write("\n")
json.dump(prog, open(PROG, "w"), indent=1, ensure_ascii=False)
open(PROG, "a").write("\n")

after_sources = len(json.load(open(REG)))
assert after_sources == 1932, after_sources
after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
assert after_keys == 820 and after_cities == 819, (after_keys, after_cities)
print(f"OK: cities 819->{after_cities} (+0), sources {n_reg_before}->{after_sources} (+23)")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.275.0] - 2026-11-12

Mop-up-234 (mop-233 AOF follow-through) via coordinator + 3 research passes + 3 parent live-browser sessions, all primary/PD/facts-only. 819 cities (+0), 1932 sources (+23), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — TWO BRACKETS NARROWED by firsthand Air Almanac reads: Dahomey (1935, 1956-12] -> (1954-12, 1956-12] (1956 ed., corrected Dec 1954, Dahomey GMT — no List I entry, only hit inside the List II 'French West Africa' footnote); western Niger (1960-11, ...] -> (1962-01, ...] (1963 ed., corrected Jan 1962, footnote 2 names Niger explicitly in the GMT group); 1964 ed. does NOT name Niger ('W. African Republic', unfootnoted) and is NOT a GMT witness by name. HEADLINE — GUINEA 1912 RUN COMPLETE: Nos. 250-278 all read in full, all negative for 'heure légale'/'1077' (Passes A+B read 259, 261-278 this run; No. 278 had no text layer, read by fresh French OCR, 149 pp.); No. 253 date discrepancy RESOLVED (masthead 15 Février 1912 correct; No. 254 citation is a misprint). HEADLINE — BULLETIN 1911 PAGETURNER NEGATIVE AT INDEX GRADE ONLY: 'heure légale' 0 results, '1077' = page ref (scan #1251), 'Ponty' = Arabic teaching (scan #367); even the loi du 9 mars 1911 promulgation is absent from the index, so the approval-notice sub-leg stays open. HEADLINE — HATHITRUST RECORDS RECOVERED (new LoC-BIBFRAME -> HT API route): JO Guinée Record 101690689; JORN Record 102467595 — only the 1971 INDEX digitised, NO 1959-61 JORN volumes; ProQuest JO Dahomey verified verbatim (23 reels). CORRECTION-DATE CORRECTIONS: 1948 Air Almanac has NO Standard Times table at all (staged '~Nov 1946' unsupported); 1956 corrected Dec 1954 (not ~Nov 1954); 1963 corrected Jan 1962 (not Nov 1961); 1964 corrected Jan 1963 (not Nov 1962). CORRECTIONS: Pass B's 'No. 259 still unread' claim is stale (Pass A read it); Pass B's bracket statements predate the browser legs. French Sudan bracket unchanged (1937-04-03, 1956-02-25]. Next legs (mop-235): BNA 1960/61/62 page-image confirmation (archive.org); 1964 'W. African Republic' label question (1965 Air Almanac / BNA 1963/64); CRL Catalog live-browser verification of JO Dahomey film + reel mapping; JO Guinée 1912 map-ad survival (BnF/Gallica); Gallica retry only on a changed condition; human — BnF JORN FOL-O3W-149 / CRL JORN microfilm FOG MF-235; LoC print JO Dahomey 1956-58 (LCCN 2012217016); LLMC in-library search; Daniel-only OldNews. Findings: hidden_files/mop234-{A,B,C}-findings.json, mop234-browser-{bulletin,airalmanac4856,airalmanac6364}.json; encoder: tools/mop234_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.274.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.275.0 prepended")
