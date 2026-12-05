"""Mop-up-209 encoder (2026-11-09): t9b-m4 remainder, continued.

Coordinator + 3 text-research passes + 3 live-browser legs run by the
parent in parallel (BNE/Hemeroteca Digital; Egypt 1984; FO/Sudan).

RESULT: 1 genuine correction (Tetouan 1913-14: the Spanish protectorate's
own legal-time instrument is the Khalifa's Dahir of 1 June 1914, BOZP
Ano II n.o 29, 10 June 1914, p. 346 — read verbatim from the BNE
Hemeroteca Digital OCR + issue viewer; the 1913-10-26 T11 row is
rewritten as a no-op because that instant is the FRENCH-zone adoption).
810 cities (+0); sources 1771 -> 1785 (+14 new); registry note appends
x17; city note appends x2 (tangier-ma, tetouan-ma); row note appends x2
(cairo-eg 1983-07-11, khartoum-sd 2017-10-31); validate 13/13;
0 merged-chain breaks.

RECONCILIATION NOTE: mop-208's parent had already run live-browser legs
whose results the mop-209 coordinator (working from mop208-summary.json,
written before those legs) did not know about: FO 413/80 = Part LXVII
(src_tna_fo413_80_catalogue), REBIUN OCLC ties
(src_rebiun_bozp_protectorado_1026611563 /
src_rebiun_bozp_influencia_1026619615), the LOC Egypt microfilm row
(src_loc_flg_egypt_microfilm_ll02006), the MoJ download centre
(src_moj_sd_gazette_download_centre), the BNE catalogue records
(src_bne_catalogo_bozp_*). This run INDEPENDENTLY re-verified all of
them in its own browser legs and appends confirmation notes instead of
duplicating registrations. The mop-209 coordinator's proposed
'bvph-bozp-protectorado' is likewise a duplicate of the existing
src_es_bvph_bozp — note appended, not re-registered. The mop-209
coordinator's proposed 'src_tna_fo413_series' (series-level C7727) IS
new and is registered; the piece-level FO 413/80 entry already exists.

MASTHEAD CORRECTION (parent, from the downloaded HD OCR zip):
Arques (1954) is VINDICATED — the title changed with the 10 December
1918 number: n.o 22 (25 Nov 1918) still bears the Influencia masthead;
n.o 23 (10 Dec 1918) and n.o 24 (25 Dec 1918) bear the Protectorado
masthead. HD's '25/12/1918' end date for the Influencia record is a
digitisation-grouping artefact (its record holds 138 issues including
nos. 23-24 under the old title). REBIUN's Influencia span ending n.22
(25 Nov 1918) is correct as a title span. The browser leg's 'run ends
25 Dec 1918' wording is corrected accordingly in the notes below.
"""
import json
import os

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CITIES = os.path.join(DB, "data", "cities.json")
REG = os.path.join(DB, "sources", "registry.json")

cities = json.load(open(CITIES, encoding="utf-8"))
reg = json.load(open(REG, encoding="utf-8"))
n_cities_before = len(cities)
n_reg_before = len(reg)

DAHIR = "src_bozp_1914_dahir_gmt"

# ================= Tetouan 1913-14 correction =================
tet = cities["tetouan-ma"]
old = [r for r in tet["overrides"] if r["at_utc"] == "1913-10-26T00:30:20Z"]
assert len(old) == 1, old
old = old[0]
assert old["offset_before_s"] == -1288 and old["offset_after_s"] == 0, old
old.update({
    "offset_before_s": -1288,
    "offset_after_s": -1288,
    "abbr_before": "LMT",
    "abbr_after": "LMT",
    "kind": "lmt",
    "source": DAHIR,
    "certainty": "probable",
    "note": (
        "Mop-up-209: no-op replacing the T11 estimated LMT->+00 row at "
        "this instant. 1913-10-26T00:30:20Z is the FRENCH-zone GMT "
        "adoption (seed Africa/Casablanca); it did not legally apply to "
        "the Spanish protectorate zone. The Spanish zone's own legal-time "
        "instrument is the Khalifa's Dahir of 1 June 1914 (see the "
        "1914-06-01 row): no time-standard item exists anywhere in the "
        "1913-1918 Influencia BOZP run before that Dahir (exhaustive "
        "grep of the BNE Hemeroteca Digital OCR zip, 138 issues: the "
        "Dahir is the sole 'Greenwich' hit). De facto practice in "
        "Tetouan Oct 1913-June 1914 is unproven -- the no-op is the "
        "legal record, graded probable, not certain."
    ),
})
new_row = {
    "at_utc": "1914-06-01T00:00:00Z",
    "offset_before_s": -1288,
    "offset_after_s": 0,
    "abbr_before": "LMT",
    "abbr_after": "+00",
    "kind": "decree",
    "source": DAHIR,
    "certainty": "probable",
    "note": (
        "Mop-up-209: Spanish protectorate legal time established by "
        "Dahir of the Khalifa Muley El Mehdi, dated 6 Rayeb 1332 "
        "(1 June 1914), published BOZP Ano II n.o 29, 10 June 1914, "
        "p. 346 (issue p. 50), read verbatim from the BNE Hemeroteca "
        "Digital OCR (zip) and the HD issue viewer. Art. 1: 'La hora "
        "oficial para todos los efectos legales en todas las regiones "
        "de la zona del Protectorado espanol en Marruecos sera la hora "
        "del tiempo solar medio del meridiano que pasa por la ciudad de "
        "Greenwich, denominado vulgarmente tiempo de la Europa "
        "occidental'. Art. 2 charges telegraph-office chiefs with "
        "execution. Scope is the Spanish protectorate zone only (not "
        "the Tangier international zone, not Ceuta/Melilla). No hour "
        "stated in the Dahir; instant modelled as 00:00 UTC on the "
        "Dahir date (published 10 June 1914; effective date taken as "
        "the Dahir date). Corrects the seed/T11 model, which had "
        "Tetouan on GMT from the French-zone instant 1913-10-26."
    ),
}
tet["overrides"].append(new_row)
tet["overrides"].sort(key=lambda r: r["at_utc"])
assert [r["at_utc"] for r in tet["overrides"]] == sorted(
    r["at_utc"] for r in tet["overrides"])
assert len(tet["overrides"]) == 35, len(tet["overrides"])

# ================= City note appends =================
def append_city(city_id, text):
    c = cities[city_id]
    assert "Mop-up-209" not in c.get("note", ""), city_id
    c["note"] = (c.get("note", "") + text).strip()

append_city("tangier-ma", (
    " [Mop-up-209 (2026-11-09): BOZP/HD -- Protectorado title ABSENT "
    "from BNE Hemeroteca Digital, re-verified live (title-list query + "
    "ISSN 1888-8100 no-result page, twice; 'Relacionado' is plain text, "
    "not a link). Influencia HD record: ISSN 1888-8097, 10/04/1913-"
    "25/12/1918, 138 issues; its OCR zip (138 files, snapshot in "
    "hidden_files/mop209-bozp-zip/) holds the 1914 GMT Dahir (Spanish "
    "protectorate zone only -- NOT Tangier) and no other time-standard "
    "item. MASTHEAD CHECK settles the title change: n.o 22 (25 Nov "
    "1918) still bears the Influencia masthead; n.o 23 (10 Dec 1918) "
    "and n.o 24 (25 Dec 1918) bear the Protectorado masthead -- Arques "
    "(1954) vindicated; HD's 25/12/1918 end date is a digitisation-"
    "grouping artefact. 1924 BOZP no. 12 (~25 June 1924, Reyes Ruiz "
    "2024) still unfound in any digitised route (not HD, not OldNews "
    "which starts 1925, not Google Books TCRXAAAAMAAJ which is a 1913 "
    "compilation volume, not the gazette run); BVPH (idPublicacion="
    "1000483) confirmed to hold the Protectorado title but 1924 "
    "coverage unknown -- post-429-gap live-browser target. FO -- FO "
    "371/14996-15009 piece range VERIFIED (TNA 'code 28' + FO + 1930 "
    "search, exactly 14 records); Morocco section of the 1930 FO index "
    "pt. 3 (pp. 1180-1181, Michigan Babel copy) transcribed with "
    "W-numbers -- no Tangier-time/Greenwich item, Tangier items only "
    "'See TANGIER' cross-references; next: the TANGIER heading in pt. 4 "
    "+ FO 371 pieces 15000-15002. FO 413 Part 67 = FO 413/80 (Part "
    "LXVII, Jul-Dec 1930), NOT digitised -- Kew viewing/copy order "
    "only.]"
))
append_city("tetouan-ma", (
    " [Mop-up-209 (2026-11-09): GENUINE CORRECTION -- the 1914 GMT "
    "Dahir (BOZP Ano II n.o 29, 10 June 1914, p. 346) establishes legal "
    "Greenwich mean solar time for the Spanish protectorate zone, dated "
    "1 June 1914: the 1913-10-26 T11 row is rewritten as a no-op (that "
    "instant is the French-zone adoption) and a new 1914-06-01T00:00:00Z "
    "LMT->+00 row is added (probable; date-only instrument, no hour "
    "stated). No other time-standard item exists in the 1913-1918 "
    "Influencia run (exhaustive zip grep). Title change settled by "
    "mastheads: Influencia ends n.o 22 (25 Nov 1918); Protectorado "
    "begins n.o 23 (10 Dec 1918). 1924 BOZP no. 12 (~25 June 1924) "
    "still unfound; BVPH post-gap target.]"
))

# ================= Row note appends =================
def append_row(city_id, at_utc, text):
    rows = [r for r in cities[city_id]["overrides"]
            if r["at_utc"] == at_utc]
    assert len(rows) == 1, (city_id, at_utc, len(rows))
    assert "Mop-up-209" not in rows[0].get("note", ""), (city_id, at_utc)
    rows[0]["note"] = rows[0].get("note", "") + text

append_row("cairo-eg", "1983-07-11T23:00:00Z", (
    " [Mop-up-209 (2026-11-09): Egypt 1984 Ramadan-DST question still "
    "open but narrowed -- FBIS June 1984 reel (archive.org "
    "micro_IA1176909_0429, Nos. 107-127, 1-29 June) keyword-negative, "
    "and the May/July reels (0427 = No. 105, 30 May; 0428 = inferred "
    "No. 106, 31 May; 0451 = inferred No. 128, 2 July) also negative "
    "for 'summer time'/'daylight'/'clock' (0428/0451 identifications "
    "rest on sequence position only -- bare metadata; noisy-OCR "
    "caveat). CEDEJ Egyptian Press Archive search (Arabic 'التوقيت "
    "الصيفي' / 'التوقيت', English 'summer time', 25 May-5 Jul 1984) "
    "returned no results (control query works; curated-clipping "
    "caveat). laweg.net search found no 1984 DST decision (only "
    "482/1984 nursing schools + 82/1984 summer working hours). LOC "
    "dashboard Egypt row independently re-verified: al-Jaridah "
    "al-rasmiyah on microfilm 1974-2010, 2012-2019, LCCN 79646276, "
    "Microfilm LL-02006, holdings 1975-1995 incomplete -- the Thu 31 "
    "May / Thu 28 June 1984 gazette issues are held onsite only "
    "(Reading Room / ask-a-librarian needs Daniel's approval). Caution: "
    "the 1982 Egypt DST reintroduction law is cited as both Law "
    "51/1982 and 54/1982, even within one source -- verify from the "
    "gazette before citing. 31 May-29 Jun 1984 bracket unchanged.]"
))
append_row("khartoum-sd", "2017-10-31T21:00:00Z", (
    " [Mop-up-209 (2026-11-09): Resolution 352/2017 still unrecovered. "
    "Sudan MoJ download centre has NO pagination ('?page=2' returns "
    "the identical 43-file page) -- the 2017 absence is a property of "
    "the centre itself. Durham Sudan Archive gazettes guide re-checked "
    "live: its tabbed lists end at Sudan Gazette no. 1107, 15 July "
    "1970 (the '1899-1975' summary claim is contradicted by its own "
    "lists) -- no post-2000 holding, so the resolution is not there. "
    "IANA tz Oct 2017 thread re-checked: no citable government "
    "publication/newspaper URL was ever supplied (only the Sudanese "
    "NTC's confirmation). FLAG: Microsoft's support article misdates "
    "the switch as 'November 11, 2017' -- do not cite it; all other "
    "sources give 1 Nov 2017.]"
))

# ================= New registry sources =================
NEW_SOURCES = {
    "src_bozp_1914_dahir_gmt": {
        "id": "src_bozp_1914_dahir_gmt",
        "title": "Dahir of the Khalifa Muley El Mehdi establishing legal time (Greenwich mean solar time) in the Spanish protectorate zone of Morocco, 1 June 1914 (BOZP Ano II n.o 29, 10 June 1914, p. 346)",
        "url": "https://hemerotecadigital.bne.es/hd/issn/1888-8097",
        "license": "Public domain (1914 Spanish official gazette; edict of government). Text read verbatim from BNE Hemeroteca Digital OCR + issue viewer.",
        "note": (
            "NEW (mop-up-209, parent live-browser leg + zip grep). Art. 1: "
            "legal time for all regions of the Spanish protectorate zone "
            "is the mean solar time of the Greenwich meridian "
            "('tiempo de la Europa occidental'); Art. 2 charges "
            "telegraph-office chiefs with execution. Dated 6 Rayeb 1332 "
            "(1 June 1914); published BOZP Ano II n.o 29, 10 June 1914, "
            "p. 346 (issue p. 50). No hour stated. Scope is the Spanish "
            "protectorate zone only (not the Tangier international zone, "
            "not Ceuta/Melilla). Sole 'Greenwich' hit in the whole "
            "1913-1918 Influencia run (exhaustive grep of the HD OCR "
            "zip, 138 issues; snapshot in hidden_files/mop209-bozp-zip/)."
        ),
    },
    "src_bne_hd_bozp_influencia": {
        "id": "src_bne_hd_bozp_influencia",
        "title": "BNE Hemeroteca Digital — Boletin oficial de la zona de influencia espanola en Marruecos (ISSN 1888-8097, 10 Apr 1913-25 Dec 1918)",
        "url": "https://hemerotecadigital.bne.es/hd/issn/1888-8097",
        "license": "BNE digitisation of a public-domain gazette; HD reuse terms not stated on the title page — facts only, no bulk ingest.",
        "attribution": "Biblioteca Nacional de España",
        "note": (
            "NEW (mop-up-209, parent live-browser leg, 2026-11-08 "
            "20:38-21:11 EST). Title record: 138 ejemplares, 6,912 "
            "paginas, Madrid, Espanol, bimensual, continued by the "
            "Protectorado title. Full-text OCR zip downloaded (2.8 MB; "
            "snapshot hidden_files/mop209-bozp-zip/, 138 files). "
            "Title-restricted search counts: Greenwich 1, meridiano 7, "
            "reloj 4, Tanger 365, 'Tanger hora' 11, 'hora oficial' 117; "
            "the sole time-standard item is the 1914 GMT Dahir. "
            "'Relacionado' Protectorado entry is plain text, not a "
            "link; Protectorado title ABSENT from HD (ISSN 1888-8100 "
            "no-result page, verified twice; title-list query returns "
            "only 'El Protectorado espanol'). The record's 25/12/1918 "
            "end date is a digitisation-grouping artefact: issues 23-24 "
            "(10/25 Dec 1918) bear the Protectorado masthead (verified "
            "from the zip OCR); the Influencia title ends n.o 22 "
            "(25 Nov 1918)."
        ),
    },
    "src_oldnews_bozp_protectorado": {
        "id": "src_oldnews_bozp_protectorado",
        "title": "OldNews (MyHeritage) — Boletin Oficial de la Zona de Protectorado Espanol en Marruecos, scans from 1925",
        "url": "https://www.oldnews.com/en/newspapers/spain/madrid/madrid/boletin-oficial-de-la-zona-de-protectorado-espanol-en-marruecos",
        "license": "Unknown — MyHeritage OldNews commercial aggregator; scan provenance not stated; subscription access. LEAD/AUDIT ONLY, not a data source.",
        "note": (
            "NEW (mop-up-209 Pass A). Page states Protectorado scans "
            "start 1925 (4,205 scans; run listed 1925-1956), so it does "
            "NOT cover 1924 no. 12. Boilerplate dates on the page are "
            "unreliable ('founded in 1912'). Audit/lead source for "
            "post-1924 Tangier time items. Parent to confirm access "
            "terms before any use."
        ),
    },
    "src_google_books_bozp_tcrxaaaamaaj": {
        "id": "src_google_books_bozp_tcrxaaaamaaj",
        "title": "Google Books — Boletin oficial de la Zona de Influencia Espanola en Marruecos (vol. TCRXAAAAMAAJ)",
        "url": "https://books.google.com/books?id=TCRXAAAAMAAJ",
        "license": "Public domain text (1913 Spanish official compilation); Google Books full view. LEAD ONLY — not the gazette run.",
        "note": (
            "NEW (mop-up-209 Pass A, CORRECTED by the parent "
            "live-browser leg). Slim 1913 compilation volume, NOT the "
            "gazette run and NOT a Protectorado or mixed volume: 1912 "
            "Hispano-French convention (p. 1), Tangier-Fez railway "
            "protocol (p. 21), minister's note (p. 31), Real orden 27 "
            "Feb 1913 (p. 45), instructions (p. 51), Real decreto 3 Apr "
            "1913 (p. 73), discursos (pp. 85, 97). Original from "
            "University of Michigan, digitized 30 Jan 2008. The p. 75 "
            "premise is falsified: p. 75 is a 1913 Real decreto on "
            "tariffs in Ceuta, Melilla, Chafarinas, Penon, Gomera and "
            "Alhucemas; in-book search for 'jesuitas' returns no "
            "results (the Paulo III passage is a cross-book match)."
        ),
    },
    "src_arques_1954_zona_influencia": {
        "id": "src_arques_1954_zona_influencia",
        "title": "Arques, E. (1954). 'Zona de influencia en vez de protectorado'. Cuadernos de estudios africanos (28)",
        "url": "https://1library.co/document/wye0j5eq-zona-de-influencia-en-vez-de-protectorado.html",
        "license": "Secondary source (1954 journal article, Cuadernos de estudios africanos 28) — title-change evidence only, not a data source.",
        "note": (
            "NEW (mop-up-209 Pass A). States the Influencia title ran "
            "'hasta el ano 1918 (numero 10 de diciembre), en que cambio "
            "su titulo por el de Boletin Oficial de la Zona de "
            "Protectorado espanol en Marruecos'. VINDICATED by the "
            "parent's masthead check of the BNE HD OCR zip (mop-up-209): "
            "n.o 22 (25 Nov 1918) still bears the Influencia masthead; "
            "n.o 23 (10 Dec 1918) bears the Protectorado masthead. "
            "REBIUN's Influencia span ending n.22 (25 Nov 1918) is "
            "therefore correct as a title span; HD's 25/12/1918 end "
            "date is a digitisation-grouping artefact."
        ),
    },
    "src_reyes_ruiz_ensanche_tetouan_2024": {
        "id": "src_reyes_ruiz_ensanche_tetouan_2024",
        "title": "Reyes Ruiz, A. (2024). Genesis del Ensanche de Tetuan (Marruecos). Editorial Universidad de Sevilla",
        "url": "https://editorial.us.es/sites/all/modules/tienda_gem/ebook/ebook_previa.php?a=720624&f=pdf",
        "license": "Secondary source (2024 book, (c) Editorial Universidad de Sevilla) — bibliography/issue-date index only, not a data source.",
        "note": (
            "NEW (mop-up-209 Pass A). Bibliography lists BOZP issue "
            "dates consulted, including 1924 nos. 7 (10-4-1924), 9-10 "
            "(May 1924), 13 (July 1924); 1925 no. 12 = 25-6-1925, from "
            "which 1924 no. 12 ~= 25 June 1924 is inferred. Influencia "
            "issues cited through n.o 18 (25-9-1918)."
        ),
    },
    "src_archive_org_fbis_mea_june_1984": {
        "id": "src_archive_org_fbis_mea_june_1984",
        "title": "FBIS Daily Report, Middle East & Africa, Vol. V Nos. 107-127, June 1984 (archive.org microfilm reel micro_IA1176909_0429)",
        "url": "https://archive.org/download/micro_IA1176909_0429/micro_IA1176909_0429.pdf",
        "license": "Public domain (US government work) — FBIS Daily Report; openly viewable on archive.org",
        "note": (
            "NEW (mop-up-209 Pass B). Microfilm reel "
            "micro_IA1176909_0429: FBIS Daily Report, Middle East & "
            "Africa, Vol. V Nos. 107-127, 1-29 June 1984. Searched this "
            "pass by keyword + contents: no DST/clock item (noisy-OCR "
            "caveat). The 30-31 May (FBIS-MEA-84-105/106) and 2 July "
            "(84-128) issues are NOT in this reel. GovInfo shipping "
            "list 85-107-M confirms numbering (PrEx 7.10:FBIS-MEA-). "
            "Parent live-browser leg: the May/July reels were also "
            "searched and are negative — 0427 = No. 105, 30 May 1984 "
            "(metadata-confirmed); 0428 = inferred No. 106, 31 May; "
            "0451 = inferred No. 128, 2 July ('summer time'/'clock'/"
            "'daylight' all 0; 0428/0451 identifications rest on "
            "sequence position only — bare metadata)."
        ),
    },
    "src_cedej_egyptian_press_archive": {
        "id": "src_cedej_egyptian_press_archive",
        "title": "Egyptian Press Archive of CEDEJ (Bibliotheca Alexandrina)",
        "url": "http://cedej.bibalex.org",
        "license": "Unknown — open-access presentation by Bibliotheca Alexandrina / CEDEJ; press clips themselves are in-copyright newspaper content; LEAD ONLY, no content ingested",
        "note": (
            "NEW (mop-up-209 Pass B). Openly presented archive, "
            "1950s-2017, 1,795,000 clips from 300 Egyptian/Arab "
            "journals, searchable by date/publisher/subject "
            "(Arabic/English/French). Covers June 1984. Parent "
            "live-browser leg (2026-11-08): advanced search, 25 May-5 "
            "Jul 1984 — Arabic 'التوقيت الصيفي', English 'summer time' "
            "and broader Arabic 'التوقيت' all returned 'No Results "
            "found' (control query 'مصر' returned 3,775 results, so "
            "the search works). Curated clipping collection, not a "
            "complete run — the negative does not prove no press "
            "coverage existed."
        ),
    },
    "src_laweg_egypt_portal": {
        "id": "src_laweg_egypt_portal",
        "title": "Egypt Law & Judiciary Portal (laweg.net) — Official Gazette / al-Waqai decisions index",
        "url": "https://www.laweg.net/Default.aspx?action=LawEg&Type=17&PFIID=15780&PPFIID=24591",
        "license": "Unknown — private Egyptian legal portal reproducing official texts (edicts of government); terms not stated; LEAD ONLY, no content ingested",
        "note": (
            "NEW (mop-up-209 Pass B). 'بوابة مصر للقانون والقضاء' — "
            "indexes Official Gazette (al-Jaridah al-rasmiyah) and "
            "al-Waqai al-Misriyah decisions and judgments; "
            "demonstrably carries 1984 items (e.g. Minister of "
            "Education Decision 106/1984; Law 19/1984). Parent "
            "live-browser leg (2026-11-08): 'التوقيت الصيفي' search "
            "(year 1984, gazette 'الجريدة الرسمية') returned 9 results "
            "1966-2013, none a 1984 DST decision (working-hours "
            "decisions); title-only exact-phrase search 0 results; "
            "broader 'الصيفي' 251 results paged manually (site "
            "year/gazette filters appear non-functional) — only two "
            "1984 items, neither DST: decision 482/1984 (nursing-school "
            "study organization) and decision 82/1984 (Cairo "
            "governorate summer working hours, 1 Apr-31 Oct each year "
            "-- working hours, not clock time). No 1984 DST decree or "
            "gazette issue identified here."
        ),
    },
    "src_archive_org_jordan_times_1984": {
        "id": "src_archive_org_jordan_times_1984",
        "title": "Jordan Times, 1984 (archive.org, full year)",
        "url": "https://archive.org/stream/JordanTimes1984JordanEnglish/May%2031%201984%2C%20Jordan%20Times%2C%20%232580%2C%20Jordan%20%28en%29_djvu.txt",
        "license": "In-copyright newspaper (Jordan Times, 1984) — LEAD / citation only, no content ingested as data",
        "note": (
            "NEW (mop-up-209 Pass B). Full year 1984 openly viewable "
            "on archive.org with OCR. Searched this pass: 'summer "
            "time' 0 hits, 'clocks' 0 hits; 'summer' 9 hits all non-DST. "
            "Useful negative; noisy-OCR caveat applies."
        ),
    },
    "src_archive_org_iht_1984": {
        "id": "src_archive_org_iht_1984",
        "title": "International Herald Tribune, 1984 (archive.org, full year)",
        "url": "https://archive.org/stream/InternationalHeraldTribune1984FranceEnglish/May%2031%201984%2C%20International%20Herald%20Tribune%2C%20%2331501%2C%20France%20%28en%29_djvu.txt",
        "license": "In-copyright newspaper (International Herald Tribune, 1984) — LEAD / citation only, no content ingested as data",
        "note": (
            "NEW (mop-up-209 Pass B). Full year 1984 openly viewable "
            "on archive.org with OCR. Searched this pass: 'summer "
            "time' 0 hits; 'daylight' 2 hits, both 'broad daylight' in "
            "crime reporting. Useful negative; noisy-OCR caveat "
            "applies. The Times (UK) 1984 (NewsUK1984UKEnglish) is a "
            "further open route, not yet searched."
        ),
    },
    "src_tna_fo_correspondence_1920_onwards_guide": {
        "id": "src_tna_fo_correspondence_1920_onwards_guide",
        "title": "TNA research guide: Foreign Office and Foreign and Commonwealth Office correspondence 1920 onwards",
        "url": "https://www.nationalarchives.gov.uk/help-with-your-research/research-guides/foreign-office-and-foreign-and-commonwealth-office-correspondence-1920-onwards/",
        "license": "OGL 3.0",
        "attribution": "The National Archives, Kew (research guide).",
        "note": (
            "NEW (mop-up-209 Pass C). Method source, not a data source: "
            "§3 confirms the FO 409 index (150 vols) is free to "
            "download; §4 gives the index-entry reading (right-to-left: "
            "country code / file number / paper number) and the "
            "catalogue search method ('code 28', FO, 1930, sort by "
            "reference) for mapping W-numbers to FO 371 pieces. No "
            "duplicate of src_tna_fo409_43 (that entry is the FO "
            "409/43 catalogue record, this is the method guide)."
        ),
    },
    "src_tna_fo413_series": {
        "id": "src_tna_fo413_series",
        "title": "TNA Discovery: FO 413, Foreign Office: Confidential Print Morocco and North West Africa",
        "url": "https://beta.nationalarchives.gov.uk/catalogue/id/C7727/",
        "license": "OGL 3.0",
        "attribution": "The National Archives, Kew (TNA Discovery catalogue entry FO 413).",
        "note": (
            "NEW (mop-up-209 Pass C). Series-level only: FO 413 "
            "Confidential Print Morocco and North West Africa, "
            "1839-1969, 150 volumes, Open unless otherwise stated, "
            "acquired from the FCO 2017. Establishes the TNA volume "
            "count (150) against the archive.org item's 99 files — the "
            "basis for Part 67 possibly existing as a physical TNA "
            "volume. Parent live-browser leg: TNA Discovery search "
            "within FO 413 for 1930 lists FO 413/80 as 'Further "
            "Correspondence Part LXVII', 1930 July-Dec. — see "
            "src_tna_fo413_80_catalogue (already registered in "
            "mop-up-208); FO 413/80 has not been digitised and cannot "
            "be downloaded (Kew viewing/copy order only). Piece-level "
            "mapping still needs a live-browser Discovery search."
        ),
    },
    "src_iana_tz_oct2017_sudan_thread": {
        "id": "src_iana_tz_oct2017_sudan_thread",
        "title": "IANA tz mailing list, October 2017: [IANA #985615] Sudan Time Zone change",
        "url": "https://lists.iana.org/hyperkitty/list/tz@iana.org/2017/10/?page=2",
        "license": "tz mailing-list archive — public discussion; research lead only per CONTRIBUTING (not a data source)",
        "attribution": "IANA Time Zone Database mailing list (lists.iana.org).",
        "note": (
            "NEW (mop-up-209 Pass C). Lead only. October 2017 thread: "
            "Sudanese NTC confirmation (Yahia Abdalla / Ahmed Atyya, "
            "16-18 Oct 2017) that the +3 to +2 change is permanent from "
            "1 Nov 2017; coordinator Paul Eggert's request for a "
            "citable government publication or newspaper URL went "
            "unanswered in the thread; 2017c announcement cites only "
            "the mailing-list discussion. Gives no gazette issue number "
            "or date for Res. 352/2017. Re-checked this run: still no "
            "citable government URL supplied."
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
    assert "Mop-up-209" not in reg[sid].get("note", ""), sid
    reg[sid]["note"] = reg[sid].get("note", "") + text

append_reg("src_es_bvph_bozp", (
    " [Mop-up-209 Pass A: BVPH CONFIRMED to hold the Protectorado "
    "title (thesis bibliography cites BOZP (1945) No. 37, p. 936 via "
    "prensahistorica.mcu.es OCR) — 1924 holdings unknown; BVPH was NOT "
    "fetched this run (HTTP 429 rule) and must not be retried until the "
    "429 gap has passed. Post-gap live-browser target for 1924 no. 12 "
    "(most likely dated 25 June 1924).]"
))
append_reg("src_hathitrust_fbis_index_000073919", (
    " [Mop-up-209 Pass B correction: HathiTrust Bibliographic API pins "
    "v.4 1983-1984 = Michigan mdp.39015064009221, v.5 1984-1985 = "
    "mdp.39015064009213 (both Limited search-only). Record-level "
    "identifiers: LCCN 82647405, OCLC 8198391, ISSN 0736-3427. The same "
    "record also holds Minnesota v.1-2 / v.3 nos. 1, 2, 4 and California "
    "v.6-8 items — not Michigan-only.]"
))
append_reg("src_fbis_daily_reports_readex", (
    " [Mop-up-209 Pass B correction: the open alternative now exists "
    "for June 1984 — the FBIS-MEA daily reports themselves are openly "
    "viewable on archive.org (reel micro_IA1176909_0429, registered "
    "separately as src_archive_org_fbis_mea_june_1984, keyword-negative "
    "for DST), so Readex is no longer the only full-text route for June "
    "1984; Readex remains the fallback for the 30-31 May and 2 July "
    "issues and for full-text search across the run.]"
))
append_reg("src_eastview_al-ahram_digital_archive", (
    " [Mop-up-209 Pass B correction: Cornell guide records that CRL's "
    "own Al-Ahram digital issues end Oct-Dec 1970 with post-1923 "
    "content restricted — a different collection from East View's, with "
    "no 1984 content; do not confuse the two. Also: no "
    "newspaperarchive.com / ProQuest / Google Books route to 1984 "
    "Al-Ahram found; Factiva coverage starts 2013 (UW-Madison).]"
))
append_reg("src_eastview_mena_premium_al-jumhuriyah", (
    " [Mop-up-209 Pass B correction: verified against East View's own "
    "MENA page and three library guides — the open-access MENA "
    "collection is out-of-copyright material, publications 1902-1972; "
    "al-Jumhuriyah (Egypt, 1962-86) is entirely in the Premium tier "
    "(five in-copyright titles, 1956-2021), automatically available "
    "only to CRL member institutions or by purchase. No 1984 "
    "al-Jumhuriyah content is openly accessible.]"
))
append_reg("src_crl_fog_database", (
    " [Mop-up-209 Pass B correction: Project Jara'id lists CRL's "
    "al-Waqai al-Misriyah holdings as 1829-1895 only (scattered) — the "
    "FOG Egypt titles are 19th-century holdings; no 1984 CRL gazette "
    "holding has surfaced. FOG per-title holdings detail still needs a "
    "live browser but is now assessed LOW value.]"
))
append_reg("src_tna_fo409_43", (
    " [Mop-up-209 correction (parent live-browser leg): the mop-208 "
    "note 'No digitised copy shown by TNA' is WRONG — TNA's own "
    "research guide states the FO 409 index 'can also be downloaded "
    "and viewed online for free' and lists FO 409 among free "
    "digital-microfilm downloads. The ~92.5 MB PDF is confirmed as "
    "TNA's free download for FO 409/43/1 (Letter M only, "
    "discovery.nationalarchives.gov.uk/details/r/C11737821); HathiTrust "
    "Babel pt. 3 (516 scans) is the whole Part III M-R volume, which "
    "TNA splits into /1 Letter M, /2 N, /3 O, /4 P, /5 Q, /6 R.]"
))
append_reg("src_tna_fo371_14996_15009", (
    " [Mop-up-209 (parent live-browser leg): piece range now VERIFIED, "
    "not assumed — TNA Discovery advanced search, exact phrase 'code "
    "28', reference FO, 1930-1930, sorted by Reference, returned "
    "exactly these 14 records. The Morocco section of the 1930 index "
    "pt. 3 (pp. 1180-1181, Michigan Babel copy mdp.39015076222168, seq "
    "130-131) is transcribed with W-numbers and FO 371 piece mappings "
    "(full transcription in hidden_files/mop209-browser3-fo-sudan-"
    "findings.json); NO Tangier-time/Greenwich item appears in the "
    "Morocco section — Tangier items are only 'See TANGIER' "
    "cross-references. Next: the TANGIER heading in pt. 4 + FO 371 "
    "pieces 15000-15002 (files 497/679, Tangier-related papers).]"
))
append_reg("src_hathitrust_fo_index_000541730", (
    " [Mop-up-209 (parent live-browser leg): Michigan copy OPENED in "
    "the live browser (babel, item mdp.39015076222168, 516 scans; "
    "Cloudflare check cleared via the bot-challenge agent). The Morocco "
    "section (pt. 3, pp. 1180-1181, seq 130-131) was read and "
    "transcribed in full with W-numbers; 'Morocco' search returned 67 "
    "hits. Full transcription in hidden_files/mop209-browser3-fo-sudan-"
    "findings.json.]"
))
append_reg("src_loc_foreign_legal_gazettes", (
    " [Mop-up-209 (parent live-browser leg): Egypt row independently "
    "re-verified — filtering the ArcGIS dashboard to Egypt returns 18 "
    "rows; al-Jaridah al-rasmiyah on microfilm 1974-2010, 2012-2019, "
    "LCCN 79646276, Microfilm LL-02006, holdings 1975-1995 incomplete "
    "(Law Library Reading Room, onsite only). See "
    "src_loc_flg_egypt_microfilm_ll02006 for the itemised 1984 reels.]"
))
append_reg("src_loc_flg_egypt_microfilm_ll02006", (
    " [Mop-up-209 (parent live-browser leg, 2026-11-08): independently "
    "re-verified — dashboard Egypt filter returns 18 rows; the "
    "microfilm row (1974-2010, 2012-2019, LCCN 79646276) verified "
    "against the catalogue record (search.catalog.loc.gov): "
    "al-Jaridah al-rasmiyah, Microform, Arabic, published Cairo; "
    "holdings '1975-1995 — Incomplete', Law Library Reading Room, "
    "Microfilm LL-02006. The Digitized-Onsite Only row (LCCN 79646107) "
    "covers only 1991, 1993, 1995, 2007, 2009-2010 and the Print row "
    "only 1972, 1982, 1991, 2018 — neither covers 1984. CEDEJ, "
    "laweg.net and the FBIS May/July reels were all searched the same "
    "day and are negative for a 1984 DST suspension; the Thu 31 May / "
    "Thu 28 June 1984 gazette issues remain uninspected (onsite only).]"
))
append_reg("src_moj_sd_gazette_download_centre", (
    " [Mop-up-209 Pass C correction: the centre has NO pagination — "
    "'?page=2' returns the identical single page of 43 files, so the "
    "43-file listing is the complete Official Gazette category as "
    "served, not page 1 of several; the 2015-2018 gap is a gap in the "
    "centre itself.]"
))
append_reg("src_rebiun_bozp_protectorado_1026611563", (
    " [Mop-up-209 (parent live-browser leg): a SECOND REBIUN "
    "Protectorado record exists (1918-1956, ISSN 1888-8100, Semanal): "
    "CSIC — existencias '(1943-44)'; Universidad Pontificia Comillas, "
    "Biblioteca Central — '(1944: 4, 9)'. No 1924 holding in either "
    "Protectorado record. BNElab CCPP fallback URL returns 404.]"
))
append_reg("src_rebiun_bozp_influencia_1026619615", (
    " [Mop-up-209 (parent live-browser leg): a SECOND Influencia record "
    "exists with ISSNs 1888-8097 AND 9943-4334 and 8 Localizaciones — "
    "Biblioteca de Catalunya, Universidad Complutense de Madrid, "
    "Universidad de Deusto, Universidad Politecnica de Madrid, "
    "Universitat Politecnica de Valencia, Universidade de Santiago de "
    "Compostela, Universidad de Sevilla named (7 of the counted 8), no "
    "'Comprende' shown. Neither Influencia record gives 1918 "
    "issue-level detail.]"
))
append_reg("src_bne_catalogo_bozp_influencia", (
    " [Mop-up-209 (parent live-browser leg): Hemeroteca Digital title "
    "page verified directly (Cloudflare Turnstile cleared via the "
    "bot-challenge agent): ISSN 1888-8097, 10/04/1913-25/12/1918, 138 "
    "ejemplares, 6,912 paginas. The full-text OCR zip was downloaded "
    "and its 138 files listed (snapshot hidden_files/mop209-bozp-zip/); "
    "the 1914 GMT Dahir was read verbatim from it (see "
    "src_bozp_1914_dahir_gmt). MASTHEAD CHECK: n.o 22 (25 Nov 1918) "
    "still bears the Influencia masthead; n.o 23-24 (10/25 Dec 1918) "
    "bear the Protectorado masthead — so this catalogue record's range "
    "ending n22 (25 Nov 1918) is CORRECT as a title span, and HD's "
    "25/12/1918 end date is a digitisation-grouping artefact.]"
))
append_reg("src_bne_catalogo_bozp_protectorado", (
    " [Mop-up-209 (parent live-browser leg): Protectorado title ABSENT "
    "from Hemeroteca Digital, re-verified — HD title-list query for "
    "'Protectorado' returns only 'El Protectorado espanol', and "
    "hemerotecadigital.bne.es/hd/issn/1888-8100 loads as 'Su consulta "
    "no ha devuelto ningun resultado.' (verified twice; control "
    "1888-8097 loads the full record in the same session). The HD "
    "'Relacionado' entry for the Protectorado title is plain text, not "
    "a link.]"
))
append_reg("src_tna_fo413_80_catalogue", (
    " [Mop-up-209 (parent live-browser leg): independently re-confirmed "
    "— TNA Discovery search within series FO 413 for 1930 lists FO "
    "413/80 as 'Further Correspondence Part LXVII', 1930 July-Dec.; "
    "not digitised. The earlier 'Part 67' keyword search returned 0 "
    "results because the piece is catalogued under its Roman numeral "
    "LXVII. FO 413/128 (bound Parts LIX-LXXIV, 1926-1936) is likewise "
    "not digitised.]"
))
append_reg("src_durham_sudan_archive_gazettes_guide", (
    " [Mop-up-209 (parent live-browser leg, 2026-11-08): guide page "
    "read at https://libguides.durham.ac.uk/asc-sudan-archive/gazettes "
    "(last updated Oct 22, 2026). Its tabbed issue lists end at Sudan "
    "Gazette no. 1107, 15 July 1970 (1966-1970 tab, nos. 1016-1107) — "
    "the 'almost complete set 1899-1975' summary claim is contradicted "
    "by its own lists; no 1971-1975 issues are listed and no post-2000 "
    "holding exists. Resolution 352/2017 is therefore not in Durham's "
    "gazette holding. Originals at Palace Green Library, Barker "
    "Research Library search room, appointments at least three working "
    "days in advance.]"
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
print("cities:", n_cities_before, "->", len(cities))
print("sources:", n_reg_before, "->", len(reg), "(+", len(NEW_SOURCES), "new)")
print("tetouan overrides:", len(cities["tetouan-ma"]["overrides"]))
