"""Mop-up-201 encoder (2026-11-07): t9b-m4 remainder, online legs
(continuation of mop-up-200's ranked open list).

All primary/PD/facts-only. Coordinator + 3 research passes (text) +
2 live-browser legs.

RESULT: 0 new rows; 0 certainty changes; 811 keys (810 cities, +0);
sources 1684 -> 1699 (+15); 2 registry note appends; 2 city note
appends (ceuta-es 1918-05-06, khartoum-sd 2017-10-31); validate 13/13;
0 merged-chain breaks.

HEADLINE -- FOG SLUG HYPOTHESIS DISPROVEN + TITLE CHANGE FRAMED:
Pass A proved the /fog/<slug> pattern works (Lesotho detail page
re-opened in full via text fetch) but BOZP's slugs differ — both
title-derived slugs 404, and FOG lists only the later 'Protectorado'
title. Arques 1954 pins the serial's title change: 'Boletin Oficial
de la Zona de Influencia espanola en Marruecos' from no. 1
(10 Apr 1913) until 1918 no. 10 (December), then '...de Protectorado...'
— so 1918 no. 5 sits under 'Influencia', nos. 11 and 18 under
'Protectorado'; catalogue searches must cover both titles. (es.wikipedia
says 10 Nov 1918 — flagged, unsettled.) NEW BVPH LEAD: BOZP is
idPublicacion=1000483 with a per-year issue browser (CSIC article
reference); text fetch of the 1918 issue list failed with a network
error. The live-browser BVPH leg stays DEFERRED per mop-200's
'NOT next run' constraint — it was not attempted this run.

HEADLINE -- AHP CADIZ CONTACT VERIFIED, ENQUIRY STILL UNSENT:
informacion.ahp.ca.ccul@juntadeandalucia.es confirmed across Junta de
Andalucia questionnaires 2006-2011, a 2022 IAW programme and a 2023
Portal de Archivos notice (live use in 2023), plus the Ministerio del
Interior directory. Phone discrepancy flagged: Junta sources give
956 203 351 (the mop-198 draft number), Interior gives 95 626 09 01
— confirm before calling. The draft enquiry (mop198-A-findings.json)
remains unsent pending Daniel's approval; no email was sent.

HEADLINE -- DIPUTACION ARCHIVO DIGITAL NEGATIVE (verified):
live-browser leg drove the Archivo Digital 'Prensa historica y otras
publicaciones' collection: three searches ('El Correo de Cadiz' +
April 1919 dates; title only; dates only) all returned 'No hay
documentacion para los filtros seleccionados', while a control search
for 'Centinela' returned 'EL CENTINELA TARIFA 1902' — the search
works, so the archive holds no El Correo de Cadiz at all and no
Prensa Historica documents dated April 1919. B.E. 78 is not in this
archive as searched. Remaining print route: CCPP Fondos MARC grep
(BNE descarga page exposes CC0 MARC downloads; text fetch strips
hrefs, so a browser leg must capture the file URLs first).

HEADLINE -- KEW FO 174/348-359 CATALOGUED + 'CODE 28' CORRECTED:
live-browser leg opened all twelve beta piece pages (FO 174,
'Consulate and Legation, Tangier': 348 'Consular buildings and
property' 1946 — the only closed/retained one; 349-351
'Telecommunications and broadcasting' 1947; 352 St Andrew's Church;
353 British School; 354 British interests and properties; 355 Spanish
and French interests and properties; 356 Imperial War Graves
Commission; 357 Disaffection of European Cemetery; 358 Cape Spartel
Lighthouse 1948; 359 British Post Office 1948; formerly FO 994/1-12,
transferred 1981). All 'Held by creating department, not available at
TNA'; no download option; no time content in any title. CORRECTION:
there is NO FO 1111 piece 'Morocco, code 28' — 28 is Morocco's
index-number in the printed FO index (HathiTrust 1929 pt.1 p.iv §14);
FO 1111 pieces are yearly alphabetical ranges (e.g. FO 1111/112-113
for 1913 M-range). FO 409 series is 1920-1959, 129 vols (not
1920-1950); FO 409/39/1 (1929 Part III Letter M) is downloadable
free (~91.1 MB, not downloaded). HathiTrust 1929 pt.1/pt.3, 1930
pt.3/pt.4 searched: NO 'Standard Time' entry for Morocco/Tangier
(1930 pt.4's 3 hits are false positives); 1929 pt.4 is NOT full view
under the Michigan record (Minnesota record 102205611 has it).
FO 174/348-359 dates (1946-48) post-date the Tangier GMT window
anyway.

HEADLINE -- 675PO/D INVENTORY RE-VERIFIED NEGATIVE + LOC SUDAN
GUIDE READ: the ark resolves to D/64 'Affaires allemandes'; no
'Voir l'instrument de recherche' button exists on the page; the
52-page inventory PDF was reached via site search and its Presse
articles D/95-99 list Tangier newspapers only (no Bulletin officiel
de la zone de Tanger entry); exact-phrase searches negative. This
complements mop-199's full-PDF text-layer search (zero hits for
heure/GMT/Greenwich/temps). LOC Foreign Legal Gazettes Guide
(ArcGIS dashboard) read in the live browser: Sudan 'al-Jaridah
al-rasmiyah li-Jumhuriyat al-Sudan al-Dimuqratiyah' — Digitized-Onsite
Only, coverage 2017-, LCCN 2004204786; Microfilm 2001-, LCCN
2007217093; Print 1975-1986, 1991, 2000-. The Resolution 352/2017
Gazette issue number is NOT exposed (coverage years only; digitised
run onsite-only via Stacks). LLMC-Digital coverage ends No. 1412
(5 Jan 1987); the ~No. 1770 arithmetic pointer is unverified and
must NOT be cited.

NEW TEXT ROUTE OPENED: archive.org FO 413 Confidential Print
Morocco (item morocco-and-north-west-africa-1839-1957) is
text-fetchable; FO_413_71 (Jan-Jun 1928) and FO_413_94 (1952)
checked negative for literal 'Greenwich'/'summer time' (OCR caveat:
poor OCR, weak negatives). In-window volumes map to ~FO_413_50-93;
a systematic pass is a concrete next item. BNRM catalogue untested.

ENCODING:
- Registry: +15 sources (Pass A 4, Pass B 6, Pass C 3, browser legs 2).
  src_bvph_bozp_1000483 NOT re-registered (src_es_bvph_bozp already
  holds the exact URL from mop-131); instead a mop-201 note append.
  src_francearchives_675po_d NOT re-registered (already holds the
  inventory PDF + mop-199 full-text negative); instead a mop-201
  note append.
- Registry note appends: src_es_bvph_bozp, src_francearchives_675po_d.
- City note appends: ceuta-es 1918-05-06 (Diputacion negative +
  AHP email verified + phone discrepancy + enquiry pending approval);
  khartoum-sd 2017-10-31 (LOC Guide Sudan rows + issue number still
  unrecovered + LLMC ends 1987).
"""

import json
import os
import sys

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
assert n_reg_before == 1684, n_reg_before
print("pre-run: keys %d cities %d sources %d overrides %d"
      % (n_keys_before, n_cities_before, n_reg_before, n_over_before))

# ================= Registry: 15 new sources =================
NEW_SOURCES = {
    "src_arques_1954_title_change": {
        "id": "src_arques_1954_title_change",
        "title": "Arques, E. (1954) 'Zona de influencia en vez de protectorado', Cuadernos de estudios africanos",
        "url": "https://1library.co/document/wye0j5eq-zona-de-influencia-en-vez-de-protectorado.html",
        "license": "Journal article (Cuadernos de estudios africanos, 1954) via 1library mirror. Secondary source — facts-only lead. No licence statement captured.",
        "attribution": "Enrique Arques; Cuadernos de estudios africanos",
        "note": (
            "Mop-up-201 Pass A (2026-11-07): states the serial was"
            " 'Boletin Oficial de la Zona de Influencia espanola en"
            " Marruecos' from no. 1 (10 Apr 1913) until 1918 (no. 10 of"
            " December), when it became 'Boletin Oficial de la Zona de"
            " Protectorado espanol en Marruecos'; reproduces both"
            " mastheads. Key framing for the 1918 remainder (no. 5"
            " under 'Influencia'; nos. 11, 18 under 'Protectorado')."
            " es.wikipedia's '10 November 1918' changeover date"
            " conflicts with Arques's 'no. 10 of December' — flagged,"
            " not resolved; Wikipedia is a lead only."
        ),
    },
    "src_rimar_bozp_1918_1956": {
        "id": "src_rimar_bozp_1918_1956",
        "title": "RIMAR project report — bibliography on the Spanish Protectorate in Morocco (IAPH)",
        "url": "https://1library.co/es/docs/informe-bibligrafia-formato.12609056",
        "license": "IAPH (Instituto Andaluz del Patrimonio Historico) project report via 1library mirror. Secondary source — facts-only lead. No licence statement captured.",
        "attribution": "Instituto Andaluz del Patrimonio Historico (IAPH)",
        "note": (
            "Mop-up-201 Pass A (2026-11-07): dates the 'Boletin"
            " oficial de la zona de Protectorado espanol en Marruecos'"
            " 1918-1956, consistent with Arques. Also lists BNE"
            " Hemeroteca Digital / Biblioteca Digital Hispanica among"
            " the catalogues consulted for Protectorate bibliography."
        ),
    },
    "src_crl_sudan_gazette_352_1919": {
        "id": "src_crl_sudan_gazette_352_1919",
        "title": "Sudan Government Gazette No. 352, 25th November, 1919 (CRL Digital Collections)",
        "url": "https://digitalcollections.crl.edu/record/556132/files/007.pdf",
        "license": "CRL Digital Collections; digitised public-domain-era gazette issue, freely accessible. No licence statement captured.",
        "attribution": "Center for Research Libraries",
        "note": (
            "Mop-up-201 Pass A (2026-11-07): NEAR-MISS WARNING — this"
            " is gazette ISSUE No. 352 of 1919, NOT Resolution 352 of"
            " 2017. Recorded only to prevent confusion between the two"
            " '352's. Berkeley LawCat record 189285 gives the full"
            " title history 1899-2003; latest issue consulted No. 1412"
            " (5 Jan 1987). No 2017 coverage."
        ),
    },
    "src_bne_ccpp": {
        "id": "src_bne_ccpp",
        "title": "Biblioteca Nacional de Espana — Catalogo Colectivo de Publicaciones Periodicas (CCPP)",
        "url": "https://www.bne.es/es/catalogos/catalogo-colectivo-publicaciones-periodicas",
        "license": "BNE catalogue page; CCPP data itself is CC0 (see src_bne_ccpp_descarga). Catalogue metadata only.",
        "attribution": "Biblioteca Nacional de Espana",
        "note": (
            "Mop-up-201 Pass B (2026-11-07): the CCPP ran 1968-2007"
            " across ~1,000 Spanish libraries, collecting serials"
            " holdings; retired from consultation in 2025. The"
            " catalogue that records which libraries held 'El Correo"
            " de Cadiz' and which years. No El Correo de Cadiz record"
            " recovered by text fetch this pass. NOTE: CCPP (serials"
            " holdings) is NOT the CCPB (Catalogo Colectivo del"
            " Patrimonio Bibliografico, pre-1958 heritage) — the two"
            " were conflated in the mop-200 brief; both were checked"
            " as far as text fetch allows."
        ),
    },
    "src_bne_ccpp_descarga": {
        "id": "src_bne_ccpp_descarga",
        "title": "BNE — Descarga de ficheros: CCPP bibliographic and holdings MARC files (2007 state, CC0)",
        "url": "https://www.bne.es/es/perfiles/bibliotecarios/suministro-registros/descarga-ficheros",
        "license": "CC0 per BNE (catalogue data; reuse free, attribution appreciated).",
        "attribution": "Biblioteca Nacional de Espana",
        "note": (
            "Mop-up-201 Pass B (2026-11-07): the 'Descarga de"
            " ficheros' page states the CCPP bibliographic and"
            " holdings MARC files are downloadable 'en el estado de su"
            " ultima actualizacion en 2007' and that the catalogue was"
            " withdrawn from consultation in 2025. BLOCKER: the text"
            " fetcher strips hrefs, so the exact download URLs for the"
            " four CCPP files (Bibliograficos .mrc/.xml, Fondos"
            " .mrc/.xml) could NOT be recovered from the fetched text."
            " A browser leg must capture them; then grep the Fondos"
            " MARC for 'El Correo de Cadiz'. Do NOT guess the file"
            " URLs."
        ),
    },
    "src_dipucadiz_archivo_digital": {
        "id": "src_dipucadiz_archivo_digital",
        "title": "Diputacion de Cadiz — Archivo Digital (Prensa historica y otras publicaciones)",
        "url": "https://www.dipucadiz.es/archivo_de_la_diputacion_provincial/archivos-digitales/",
        "license": "Diputacion de Cadiz public archive pages. No licence statement captured.",
        "attribution": "Diputacion Provincial de Cadiz",
        "note": (
            "Mop-up-201 Pass B (text, 2026-11-07) + browser leg 2"
            " (live browser, 2026-11-07 20:16-20:41 EST): the Archivo"
            " Digital lists 'Prensa historica y otras publicaciones'"
            " among its collections; the interface is wholly JS-driven"
            " (no search URL / record links / issue list visible to"
            " text fetch). LIVE-BROWSER VERIFIED NEGATIVE: three"
            " searches in the collection ('El Correo de Cadiz' +"
            " 01/04/1919-30/04/1919; title only; dates only) all"
            " returned 'No hay documentacion para los filtros"
            " seleccionados', while a control search for 'Centinela'"
            " returned 'EL CENTINELA TARIFA 1902' — the search works,"
            " so the archive holds no El Correo de Cadiz at all and no"
            " Prensa Historica documents dated April 1919. B.E. 78 is"
            " not in this archive as searched."
        ),
    },
    "src_dipucadiz_fondos": {
        "id": "src_dipucadiz_fondos",
        "title": "Diputacion de Cadiz — Fondos y colecciones del Archivo",
        "url": "https://www.dipucadiz.es/archivo_de_la_diputacion_provincial/fondos-y-colecciones/",
        "license": "Diputacion de Cadiz public archive pages. No licence statement captured.",
        "attribution": "Diputacion Provincial de Cadiz",
        "note": (
            "Mop-up-201 Pass B (2026-11-07): verbatim — 'Algunas de"
            " ellas han sido digitalizadas por su interes y/o elevada"
            " frecuencia de consulta, como la del Boletin Oficial de"
            " la Provincia de Cadiz o la de prensa historica.'"
            " Confirms the prensa historica collection is digitised,"
            " but the page gives no title list, no date coverage and"
            " no link into the collection."
        ),
    },
    "src_loc_flg_guide": {
        "id": "src_loc_flg_guide",
        "title": "Law Library of Congress — Foreign Legal Gazettes collection and Guide",
        "url": "https://www.loc.gov/collections/foreign-legal-gazettes/about-this-collection/",
        "license": "Public US government pages (loc.gov, public domain as US federal works).",
        "attribution": "Law Library of Congress",
        "note": (
            "Mop-up-201 Pass B (text, 2026-11-07) + browser leg 2"
            " (live browser, 2026-11-07 20:16-20:41 EST): the Guide is"
            " a JS ArcGIS dashboard"
            " (https://loc.maps.arcgis.com/apps/dashboards/"
            "72089675f5e845f99d8e6c12e892b96a#p1=Complete); text fetch"
            " returns no extractable content. By design it gives"
            " catalogue-level holdings rows only, never issue contents."
            " Browser leg read the Sudan rows: al-Jaridah al-rasmiyah"
            " li-Jumhuriyat al-Sudan al-Dimuqratiyah — Digitized-Onsite"
            " Only, coverage 2017-, LCCN 2004204786; Microfilm,"
            " coverage 2001-, LCCN 2007217093; Print 'The Democratic"
            " Republic of the Sudan Gazette', coverage 1975-1986,"
            " 1991, 2000-. The Resolution 352/2017 Gazette issue"
            " number is NOT exposed. (Mop-200 registered"
            " src_loc_foreign_legal_gazettes for the same collection;"
            " this entry is the Guide's own about-page record.)"
        ),
    },
    "src_yale_sudan_gazettes": {
        "id": "src_yale_sudan_gazettes",
        "title": "Yale Law Library — Sudan country page (Gazettes)",
        "url": "https://library.law.yale.edu/countries/sudan",
        "license": "Yale Law Library country guide. No licence statement captured.",
        "attribution": "Yale Law Library",
        "note": (
            "Mop-up-201 Pass B (2026-11-07): under 'Gazettes': 'Sudan"
            " Gazette (not available online)' and 'LLOC Foreign Legal"
            " Gazettes Guide (2020)'. Yale records the Sudan Gazette"
            " as not available online."
        ),
    },
    "src_ahp_cadiz_contact": {
        "id": "src_ahp_cadiz_contact",
        "title": "Archivo Historico Provincial de Cadiz — contact (Junta de Andalucia, Portal de Archivos)",
        "url": "http://www.juntadeandalucia.es/cultura/archivos/web_es/contenido?id=cc9b6d52-732b-11ee-b27c-000ae4865a5f&idContArch=82d41584-62db-11dd-92d8-31450f5b9dd5&idArchivo=1768e203-7d1c-11df-bd0a-000ae4865a5f&idTipo=81f4b1a3-e224-11dd-ac81-00e000a6f9bf&idProvincia=e88950c4-3b6d-11dd-92fe-31450f5b9dd5",
        "license": "Junta de Andalucia public archive pages. Contact metadata only.",
        "attribution": "Junta de Andalucia — Portal de Archivos de Andalucia",
        "note": (
            "Mop-up-201 Pass B (2026-11-07): email VERIFIED as the"
            " archive's published contact address:"
            " informacion.ahp.ca.ccul@juntadeandalucia.es — consistent"
            " across Junta Cuestionario Anual de Archivos 2006/2008/"
            "2009/2011, the 2022 Semana Internacional de los Archivos"
            " programme and this 2023 Portal de Archivos seminar"
            " notice (live use in 2023), plus the Ministerio del"
            " Interior directory. PHONE DISCREPANCY: Junta sources"
            " give 956 203 351 (the mop-198 draft number); Interior"
            " gives 95 626 09 01 — confirm before calling. No email"
            " was sent; the mop-198 draft enquiry remains unsent"
            " pending Daniel's approval."
        ),
    },
    "src_hathitrust_fo_index_102205611": {
        "id": "src_hathitrust_fo_index_102205611",
        "title": "HathiTrust — Index to the correspondence of the Foreign Office for the year ... (Record 102205611, University of Minnesota copy)",
        "url": "https://catalog.hathitrust.org/Record/102205611",
        "license": "HathiTrust catalogue record; the index volumes 1920-1930 are full view (public domain). Catalogue record only read; no volume content read.",
        "attribution": "HathiTrust; University of Minnesota",
        "note": (
            "Mop-up-201 Pass C (2026-11-07): also Full view 1920-1930"
            " pt.1-pt.4, INCLUDING 1929 pt.4 — which the Michigan"
            " record 000541730 lacks (it lists 1929 pt.3 twice and no"
            " pt.4). The 1929 Tangier main section (pt.4, S-Z) is"
            " therefore reachable as full view under this record. No"
            " babel item link was opened from it (babel 403 to text"
            " fetch); Minnesota item IDs are not exposed in the"
            " catalogue rendering."
        ),
    },
    "src_tna_fo_409_series": {
        "id": "src_tna_fo_409_series",
        "title": "The National Archives (UK) — FO 409 series page: Foreign Office: Indexes to General Correspondence (Printed Series), 1920-1959",
        "url": "https://beta.nationalarchives.gov.uk/catalogue/id/C7723/",
        "license": "Crown copyright, Open Government Licence v3.0. Catalogue text only; no record content read.",
        "attribution": "The National Archives (UK)",
        "note": (
            "Mop-up-201 browser leg 1 (live browser, 2026-11-07"
            " 20:16-20:32 EST): catalogue date is 1920-1959 (129"
            " volumes), NOT 1920-1950 as briefed. 'This series contains"
            " subject indexes compiled annually... From 1920 to 1951"
            " the index is in the form of printed volumes, arranged in"
            " alphabetical order of subjects... The index can be used"
            " to identify correspondence in FO 371 and FO 372.' Pieces"
            " by year and part (1929: FO 409/37-40; 1930: /41-44);"
            " Morocco falls under 'M', i.e. Part III volumes."
            " Downloadable piece reached: FO 409/39/1, '1929 Part III"
            " Letter M.', free PDF ~91.1 MB (NOT downloaded, NOT"
            " added to basket). The 1930 Letter M item FO 409/43/1"
            " download status was not verified."
        ),
    },
    "src_tna_fo_guide_1906_1919": {
        "id": "src_tna_fo_guide_1906_1919",
        "title": "The National Archives (UK) — Research guide: Foreign Office correspondence 1906-1919",
        "url": "https://www.nationalarchives.gov.uk/help-with-your-research/research-guides/foreign-office-correspondence-1906-1919/",
        "license": "Crown copyright, Open Government Licence v3.0. Research-guide text only.",
        "attribution": "The National Archives (UK)",
        "note": (
            "Mop-up-201 Pass C (2026-11-07): section 5.1 stem-code"
            " table VERIFIES code 28 = Morocco. Method: FO 1111 series"
            " search by year, download alphabetical sections; the card"
            " gives country code + paper/file numbers; Morocco"
            " political code 28 -> FO 371, commercial 128 -> FO 368,"
            " consular 228 -> FO 369, treaty 328 -> FO 372. For"
            " 1910-1919 the cards carry file numbers directly; for"
            " 1906-1910 the FO 566 registers (NOT digitised) are"
            " needed. CORRECTION: 'code 28' is Morocco's index-number"
            " in the printed FO index, NOT an FO 1111 piece number"
            " (browser leg 1 confirmed: no FO 1111 piece titled"
            " 'Morocco, code 28' exists)."
        ),
    },
    "src_archive_org_fo413_morocco": {
        "id": "src_archive_org_fo413_morocco",
        "title": "archive.org — FO 413 Confidential Print: Morocco and North-West Africa, 1839-1957 (djvu text)",
        "url": "https://archive.org/details/morocco-and-north-west-africa-1839-1957",
        "license": "archive.org-hosted scans of Crown-copyright government publications (FO Confidential Prints, 1839-1957); usable as primary source text.",
        "attribution": "Internet Archive; The National Archives (UK)",
        "note": (
            "Mop-up-201 Pass C (2026-11-07): NEW TEXT-FETCHABLE ROUTE."
            " Full OCR text of FO 413 volumes 1839-1957 as djvu.txt"
            " files. Two volumes checked by literal find: FO_413_71"
            " (Jan-Jun 1928, 8,146 lines, Tangier-heavy) and FO_413_94"
            " (1952, 25,816 lines, Ch. III Tangier) — 'Greenwich' and"
            " 'summer time' ZERO matches in both. OCR CAVEAT: the OCR"
            " is poor ('Tangier' renders as 'Taagier'/'Toagier'), so"
            " literal-find negatives are weak — negatives for the"
            " literal strings only, not proof of absence. By the"
            " observed file sequence (FO_413_71 = 1928, FO_413_94 ="
            " 1952), in-window volumes (1913-1950) map to roughly"
            " FO_413_50-93; a systematic pass over those files'"
            " Tangier chapters is a concrete next item."
        ),
    },
    "src_lccn_sudan_gazette_2004204786": {
        "id": "src_lccn_sudan_gazette_2004204786",
        "title": "Library of Congress catalogue — al-Jaridah al-rasmiyah li-Jumhuriyat al-Sudan al-Dimuqratiyah = The Democratic Republic of the Sudan gazette (LCCN 2004204786)",
        "url": "https://lccn.loc.gov/2004204786",
        "license": "Public US government catalogue record (loc.gov, public domain as US federal work).",
        "attribution": "Library of Congress",
        "note": (
            "Mop-up-201 browser leg 2 (live browser, 2026-11-07"
            " 20:16-20:41 EST): '[s.n., al-Khartum, 1975]-',"
            " 'Available: 40 of 40 volumes remaining'; Stacks link"
            " 'Available onsite via Stacks. December 1, 2010 - May 12,"
            " 2021. All issues within this range might not be"
            " available' — Stacks access is only for registered"
            " researchers at designated reading-room terminals. The"
            " digitised 2017- run (per the LOC Foreign Legal Gazettes"
            " Guide) is onsite-only; no issue number for Resolution"
            " 352/2017 is exposed."
        ),
    },
}
for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    assert sid.replace("_", "").isalnum() and sid == sid.lower(), sid
    reg[sid] = entry

# ================= Registry note appends =================
def _upgrade(sid, marker, text):
    e = reg[sid]
    assert marker not in e.get("note", ""), sid
    e["note"] = e.get("note", "") + text

_upgrade("src_es_bvph_bozp", "Mop-up-201", (
    " Mop-up-201 Pass A (2026-11-07): the publication exists in BVPH"
    " as idPublicacion=1000483 with a per-year issue browser (CSIC"
    " article reference, 10 Mar 1931 issue cited); a thesis"
    " bibliography cites BOZP (1945) No. 37 via BVPH. Direct text"
    " fetch of the 1918 issue list"
    " (numeros_por_mes.do?idPublicacion=1000483&anyo=1918) failed"
    " with a network error (no HTTP status). The live-browser BVPH"
    " leg for the 1918/1924 issue lists stays DEFERRED per mop-200's"
    " 'BVPH retry once the 429 clears — NOT next run' constraint;"
    " this run is the next run, so it was not attempted. Do NOT cite"
    " BVPH path 223607 (known wrong)."
))

_upgrade("src_francearchives_675po_d", "Mop-up-201", (
    " Mop-up-201 browser leg 2 (live browser, 2026-11-07 20:16-20:41"
    " EST): re-verified — the ark 5hjqgdxm1vct resolves to a single"
    " article, 675PO/D/64 'Affaires allemandes.' (1920-1940); NO"
    " button labelled 'Voir l'instrument de recherche' exists on the"
    " ark page or the finding-aid page (action bar offers only"
    " share/print/favorites; the Serie D tree node would not expand)."
    " The 52-page inventory PDF was reached via the site's own search"
    " (query '675PO/D'); its Presse articles D/95-99 (PDF pp. 45-47)"
    " list Tangier newspapers only (Revue francaise de Tanger,"
    " L'Essor marocain, La Liberte, Tanger soir, Journal de Tanger;"
    " La Depeche marocaine; Agence Havas; Journal de Tanger;"
    " Echo de Tanger; La Vedetta di Tangeri / El Messagero di"
    " Tangeri) — no 'Bulletin officiel de la zone de Tanger' entry."
    " Corroborated by site full-text search for the exact phrase (96"
    " results; the 675PO/D PDF in none) and a FranceArchives"
    " exact-phrase search ('Aucun resultat'). Limit: PDF pp. 6-34,"
    " 36-39, 41-44 were not read page by page, so a stray mention"
    " cannot be wholly excluded — but this complements mop-199's"
    " full-PDF text-layer search (zero hits for heure/GMT/Greenwich/"
    " temps)."
))

# ================= City note appends =================
# --- ceuta-es: 1918-05-06 row ---
ceuta = cities["ceuta-es"]
row = next(o for o in ceuta["overrides"]
           if o["at_utc"] == "1918-05-06T23:00:00Z")
assert row["certainty"] == "disputed", row["certainty"]
assert "Mop-up-201" not in row["note"]
row["note"] += (
    " Mop-up-201 (live browser, 2026-11-07 20:16-20:41 EST):"
    " Diputacion de Cadiz Archivo Digital VERIFIED NEGATIVE — three"
    " searches in the 'Prensa historica y otras publicaciones'"
    " collection ('El Correo de Cadiz' + 01/04/1919-30/04/1919; title"
    " only; dates only) all returned 'No hay documentacion para los"
    " filtros seleccionados', while a control search for 'Centinela'"
    " returned 'EL CENTINELA TARIFA 1902' — the search works, so the"
    " archive holds no El Correo de Cadiz at all and no Prensa"
    " Historica documents dated April 1919. B.E. 78 is not in this"
    " archive as searched. AHP CADIZ CONTACT VERIFIED:"
    " informacion.ahp.ca.ccul@juntadeandalucia.es (Junta documents"
    " 2006-2023 + Interior directory); phone discrepancy — Junta"
    " 956 203 351 vs Interior 95 626 09 01, confirm before calling."
    " The draft enquiry (mop198-A-findings.json) remains UNSENT"
    " pending Daniel's approval. Remaining for B.E. 78: CCPP Fondos"
    " MARC grep (BNE descarga page exposes CC0 MARC downloads; a"
    " browser leg must capture the file URLs — text fetch strips"
    " hrefs); BVPH once the 429 clears (deferred this run per"
    " mop-200). Ceuta 1918-19 stays UNDECIDED."
    " (src_dipucadiz_archivo_digital, src_ahp_cadiz_contact,"
    " src_bne_ccpp_descarga.)"
)

# --- khartoum-sd: 2017-10-31 row ---
kh = cities["khartoum-sd"]
krow = next(o for o in kh["overrides"]
            if o["at_utc"] == "2017-10-31T21:00:00Z")
assert krow["certainty"] == "certain", krow["certainty"]
assert "Mop-up-201" not in krow["note"]
krow["note"] += (
    " Mop-up-201 (live browser, 2026-11-07 20:16-20:41 EST): LOC"
    " Foreign Legal Gazettes Guide (ArcGIS dashboard) Sudan rows read"
    " — al-Jaridah al-rasmiyah li-Jumhuriyat al-Sudan"
    " al-Dimuqratiyah: Digitized-Onsite Only, coverage 2017-, LCCN"
    " 2004204786; Microfilm, coverage 2001-, LCCN 2007217093; Print,"
    " coverage 1975-1986, 1991, 2000-. The Gazette issue number"
    " containing Resolution 352/2017 is NOT exposed (coverage years"
    " only; digitised run onsite-only via Stacks, registered"
    " researchers at reading-room terminals). LLMC-Digital coverage"
    " as catalogued ends at No. 1412 (5 Jan 1987), so the 2017 issue"
    " is not there. The ~No. 1770 arithmetic pointer (30 years at"
    " ~12 issues/year from Jan 1987) is UNVERIFIED estimation — do"
    " NOT cite any Gazette issue number for Resolution 352/2017."
    " Remaining routes: Sudan Ministry of Justice gazette collection"
    " / Makuria Sudanese law database (untested, JS-driven)."
    " (src_loc_flg_guide, src_lccn_sudan_gazette_2004204786.)"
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


chain_ceuta = merged_chain("Africa/Ceuta", cities["ceuta-es"])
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
assert len(reg2) == n_reg_before + 15, (len(reg2), n_reg_before)
for sid in NEW_SOURCES:
    assert sid in reg2, sid
    e = reg2[sid]
    assert e["title"] and e["url"] and e["license"], sid
assert "Mop-up-201" in reg2["src_es_bvph_bozp"]["note"]
assert "Mop-up-201" in reg2["src_francearchives_675po_d"]["note"]
c2 = cities2["ceuta-es"]
r2 = next(o for o in c2["overrides"]
          if o["at_utc"] == "1918-05-06T23:00:00Z")
assert "Mop-up-201" in r2["note"]
k2 = cities2["khartoum-sd"]
kr2 = next(o for o in k2["overrides"]
           if o["at_utc"] == "2017-10-31T21:00:00Z")
assert "Mop-up-201" in kr2["note"]
print("mop-up-201 encode OK: 0 new rows; 0 certainty changes; +15 sources;"
      " 2 registry note appends; 2 city note appends (ceuta-es 1918-05-06,"
      " khartoum-sd 2017-10-31); cities %d; sources %d; overrides %d;"
      " chains Ceuta %d, Khartoum %d"
      % (len(cities2), len(reg2), n_over, chain_ceuta, chain_kh))

# Regenerate ATTRIBUTIONS.md (registry changed by +15 sources).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
