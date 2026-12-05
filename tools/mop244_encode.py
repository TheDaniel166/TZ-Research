#!/usr/bin/env python3
"""Mop-up-244 encoder (mop-243 AOF follow-through, 2026-11-13).

Headlines (all primary/PD/facts-only; 2 text-tier passes + 1 parent live-browser
SRU session, 4 catalogue questions):
  - BOTH BRACKETS UNCHANGED. Western Niger stays (1970-04, 1970-05]; Dahomey
    stays (1955-07, 1955-12]. No new witness was read on any leg; this run's
    output is routes, closures, and catalogue-grade holdings facts.
  - WESTERN NIGER: HathiTrust JORN record re-verified via the Bibliographic
    API — still exactly one item, the 1971 INDEX only (uc1.l0053510509, Limited
    search-only); no 1970 volume or 1969/1970 index exists. CRL's digitised
    gazette programme does NOT include Niger at all (IALS country list) — the
    CRL digital route for JORN is closed, not merely unsearched. ANOM is
    colonial-only and cannot hold the 1970 post-independence decree. FAOLEX is
    agri-law only. No mid-1970 almanac witness: CdT 1971 search-only (and
    probably no legal-time table); Nautisches Jahrbuch 1971 not held in
    HathiTrust; Anuario Madrid 1971 not digitised; Star Almanac 1971 has no
    time table by content. NEW LEADS: Archives diplomatiques Niamey series
    478PO/1/1-205 (1951-1989) + Consulat Niamey 479PO/1/1-5 (1962-1972);
    Ephémérides nautiques 1971 print — its permanent part is CONFIRMED to
    carry a 'tableau des fuseaux horaires' (profmarine teaching sheet).
    CORRECTIONS: the 1970 Niger daily was 'Le Temps du Niger' (renamed Le
    Sahel 29 Apr 1974), not 'Le Sahel'; JORN 1970 is the 37e annee; the
    Annuaire is NOT a confirmed Niger witness (1981 contents show a France-only
    time chapter). BnF SRU (parent): JORN is exactly one record, cb328020893,
    holdings FOL-O3W-149, 955 '1959-1977 ; 1996-2001' — NEW: holdings extend
    to 1996-2001; no microfilm, no Gallica link.
  - DAHOMEY: mechanism case now documented — the 1912 and 1934 time acts were
    both AOF-level (Dakar); a 1955 act would most likely be a Governor-General
    arrêté signed Bernard Cornut-Gentille (21 Sep 1952 - 5 Jul 1956; de.wikipedia
    gives the end as 5 Jun 1956 — one-month discrepancy noted); territorial
    alternative would be Governor Casimir Marc Biros (1955-1958). No digitised
    JO AOF 1955 anywhere; BnF SRU (parent): JO AOF main record cb32802025v,
    1907-1959 (to 15 Aug 1959, 55e annee n. 3049), holdings FOL-LC12-341 +
    MICROFILM M-5696, MFILM 1953-1959 — the 1955 issues ARE on microfilm;
    serial not digitised (one 1913 issue digitised, bpt6k6200000b). CRL finding
    aids: Carton 1D/3-3 JO AOF 1942-1958; Carton 1D/3-4 JO AOF 1938-1956
    (1955 appears only in those two cartons). MSU microfilm 7036 JO Dahomey
    1894-1955 re-verified verbatim (strongest instrument route; still no reel
    map). Annuaire 1956: SRU confirms the Gallica digitised range is
    1797-1950 ONLY — the 1956 volume is NOT digitised on Gallica either; no
    1956 issue-level record; print cote for 1956 unestablished. EN 1956:
    serial cb34449147j, print 4-V-19270 (1955-), no digitised version, no
    separate 1956 monograph record. CLOSED: BNA 1956 (correction-date logic —
    a hypothetical table would be corrected ~Dec 1953); Statesman's Year-Book
    1956 (preface 23 Apr 1956, cutoff after the bracket; Dahomey ch. p. 1005
    unread); JO Togo 1955 (full run digitised, no 'heure légale' hit; Togo
    stayed GMT, trust territory not AOF); Annuaire statistique de l'AOF Vol. 5
    Tome 1 (digitised, no legal-time chapter). ANOM portals blocked in text
    tier (Access Denied + Anubis); CADN 34QO/9-34QO/25 (1953-1959) is the
    alternate human route. Gallica NOT retried (blocked 9 runs; no changed
    condition) — the SRU catalogue reads replace it this run.

This run encodes:
  - 8 new registry sources + 6 registry note addenda (incl. a cote correction
    on src_cinii_jo_niger_republique_1958_59: 'Fol.Ow 149' is wrong, the BnF
    JORN print cote is FOL-O3W-149);
  - 3 city-row note enrichments (niamey-ne 1960 disputed row; porto-novo-bj +
    cotonou-bj 1934 rows) — 0 new override rows;
  - 2 followup items worked (mop243-western-niger-jorn-instrument,
    mop243-dahomey-en1956-annuaire1956) + 2 new followup items;
    research_progress.json completed[] + lock clear;
    CHANGELOG 0.285.0; ATTRIBUTIONS.md regenerated; validate.py afterwards
    (outside this script).
"""
import copy
import json
import os
import sys
from datetime import datetime, timezone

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
assert n_reg_before == 1982, n_reg_before
assert prog["current"] == "mop-up-244", prog["current"]

reg_before = copy.deepcopy(reg)
cities_before = copy.deepcopy(cities)

# ---------------------------------------------------------------- 1. New registry sources
NEW_SOURCES = {
    "src_mop244_hathitrust_jorn_record": {
        "id": "src_mop244_hathitrust_jorn_record",
        "title": "HathiTrust Record 102467595 — Journal officiel de la Republique du Niger (OCLC 20709075, LCCN sn89028605) — negative record: only the 1971 index digitised",
        "url": "https://catalog.hathitrust.org/Record/102467595",
        "license": "HathiTrust catalog metadata (bibliographic record); the single item is in-copyright, Limited (search-only)",
        "attribution": "HathiTrust",
        "note": "Mop-up-244 Pass A (2026-11-13): re-verified via the Bibliographic API (catalog.hathitrust.org/api/volumes/full/recordnumber/102467595.json — the bare /api/volumes/recordnumber/ form returns HTTP 404). The record has exactly ONE item: htid uc1.l0053510509, enumcron 'INDEX: yr.1971 mi.Index', rightsCode 'ic', 'Limited (search-only)'. No 1970 volume, no 1969 or 1970 index, no other item. Confirms the mop-235 state; nothing new digitised. MARC notes microfilm holdings: LoC Microfilm Preservation Program (OCoLC)58651958; NYPL (OCoLC)4346379; (OCoLC)6388111. Serial description: 'Semimonthly, Jan. 15, 1962-; Weekly, Dec. 1960-Dec. 1961; Monthly, <Jan. 1959>-Nov. 1960'. Standing citation for 'only the 1971 JORN index is digitised'.",
    },
    "src_mop244_archdiplo_niamey": {
        "id": "src_mop244_archdiplo_niamey",
        "title": "Archives diplomatiques (France) — Ambassade de France à Niamey, 478PO/1/1-205 (1951-1989); Consulat de France à Niamey, 479PO/1/1-5 (1962-1972) — human leg for the 1970 Niger time change",
        "url": "http://archivesdiplomatiques.diplomatie.gouv.fr/search/results?target=controlledAccessGeographicName&keyword=Niger&sort=relevance&mode=mosaic",
        "license": "French public archives; consultation in reading room / reproduction on request (not a citable published source until read)",
        "attribution": "Ministère de l'Europe et des Affaires étrangères (Archives diplomatiques)",
        "note": "Mop-up-244 Pass A (2026-11-13): NEW HUMAN LEG — post-independence diplomatic series covering Niger 1970. 478PO/1/1-205 (Ambassade de France à Niamey, 1951-1989); 479PO/1/1-5 (Consulat de France à Niamey, 1962-1972); also Consulat de France à Zinder 750PO/1/1-11 (1963-1976) and Dossiers thématiques (mission de coopération) 480PO/1/1-1070 (1960-1989). Embassy despatches in 1970 may report the decree or note the Niamey clock change. Not digitised in the text tier; reading-room or reproduction-request leg. ANOM cannot hold the 1970 decree (colonial archives only); ANOM library Niger press ends 1964.",
    },
    "src_mop244_en_serial_bnf": {
        "id": "src_mop244_en_serial_bnf",
        "title": "BnF catalogue record ark:/12148/cb34449147j — Éphémérides nautiques (Bureau des longitudes), serial from 1920; print holdings incl. 4-V-19270 (1955-)",
        "url": "https://catalogue.bnf.fr/ark:/12148/cb34449147j",
        "license": "BnF catalogue metadata (public-sector bibliographic record)",
        "attribution": "Bibliothèque nationale de France",
        "note": "Mop-up-244 parent live-browser SRU leg (2026-11-13, 10:25-10:28 UTC): NO separate monograph record for the 1956 volume exists (title + date queries return 0 records); the record is the serial cb34449147j, 'Éphémérides nautiques, publiées par le Bureau des longitudes spécialement à l'usage des marins', key title 'Éphémérides nautiques pour l'an ...', 207: 1920, Paris, Gauthier-Villars, 1919- (later Montrouge, Dunod; Paris, Edinautic), ISSN 1161-2169. Holdings: 8-V-20557 (1920-1921; 1923-1954), 4-V-19270 (1955-), 4-D3 MON-841 (1996), GE FF-19015 (1985) — so the 1956 volume is held in print under 4-V-19270 (1955-). No Gallica/856 link: no digitised version linked. The 1971 volume is a live print candidate for the western-Niger bracket: a French nautical teaching sheet (ressources.profmarine.fr, 'Les documents en navigation astronomique', v2.5) confirms the permanent part at the end of the volume contains a 'tableau des fuseaux horaires'.",
    },
    "src_mop244_annuaire_stat_aof": {
        "id": "src_mop244_annuaire_stat_aof",
        "title": "Annuaire statistique de l'Afrique occidentale française, Vol. 5 Tome 1 (années 1950-1954), Haut-Commissariat de l'AOF, Paris: Imprimerie Servant-Crouzet, 1956 — negative record: no legal-time chapter",
        "url": "https://ireda.afristat.org/ressources/annuaire_statistique_aof_1950-1954_v5_t1-1425.pdf",
        "license": "Public domain (French government publication, 1956)",
        "attribution": "Haut-Commissariat de l'Afrique occidentale française",
        "note": "Mop-up-244 Pass B (2026-11-13): fully digitised at ireda.afristat.org (PDF). Sommaire: 'Climatologie - Population - Enseignement - Santé Publique - Justice - Agriculture - Eaux et Forêts - Élevage - Pêche - Coopération - Mutualité - Crédit agricole - Industrie - Mines - Électricité - Commerce extérieur - Prix et indices des prix' (Tome 2: Transports et Communications, Main-d'oeuvre et Travail, Monnaie et Crédit, Finances Publiques, Investissements). NO time / legal-time chapter — NEGATIVE on contents grounds for the Dahomey +1 bracket. The 1957 mise à jour (ireda.ceped.org) likewise has no time chapter. HathiTrust record 002130208 holds 1949 and 1950-54, all 'Limited (search only)'.",
    },
    "src_mop244_jo_togo_1955": {
        "id": "src_mop244_jo_togo_1955",
        "title": "Journal officiel du Territoire du Togo, 1955 (issues 839-863), Government of Togo — negative record: no 'heure légale' / 'fuseau horaire' hit; Togo stayed GMT",
        "url": "http://jo.gouv.tg/sites/default/files/annee/1955/jo%201955-863.pdf",
        "license": "Public domain (Togolese government gazette)",
        "attribution": "Government of Togo",
        "note": "Mop-up-244 Pass B (2026-11-13): full 1955 run digitised at jo.gouv.tg (issues 839-863, 1 Jan-1 Nov 1955), full-text searched — no 'heure légale' / 'fuseau horaire' hit in any indexed issue. CLOSED as a venue with a mechanism reason, not just absence: Togo was a UN trust territory, not part of AOF, and stayed at GMT throughout (IANA Africa/Lome is a link to Africa/Abidjan; 'Time in Togo ... adopted this time zone in 1907', never observed DST). An AOF federal act would not have been promulgated in Togo.",
    },
    "src_mop244_statesmans_1956": {
        "id": "src_mop244_statesmans_1956",
        "title": "The Statesman's Year-Book 1956, 93rd edition, ed. S. H. Steinberg (London: Macmillan, 1956), DOI 10.1057/9780230270855 — negative record: preface 23 April 1956, cutoff after the Dahomey bracket",
        "url": "https://rd.springer.com/content/pdf/bfm:978-0-230-27085-5/1.pdf",
        "license": "Copyrighted (Palgrave Macmillan, 1956) — research lead only, do not ingest",
        "attribution": "Palgrave Macmillan / Springer",
        "note": "Mop-up-244 Pass B (2026-11-13): full PDF readable via Springer (1,644 pp.). Contents: 'French West Africa 996 ... Dahomey 1005 ... Niger 1006'. BUT the text-tier extraction covers FRONT MATTER ONLY (title, preface, contents, comparative statistical tables pp. xiv-xxvi); the country chapters (pp. 1-1644) are not in the extracted text — 'Dahomey' occurs only in the contents line. Preface dated 23 April 1956, so the data cutoff POST-DATES the (1955-07, 1955-12] bracket: even a full read could only confirm +1 by April 1956 (already known from Air Almanac 1957), never narrow the bracket. CLOSED as a narrowing witness on cutoff grounds; the Dahomey chapter (p. 1005) remains unread in the text tier.",
    },
    "src_mop244_whitakers_1956": {
        "id": "src_mop244_whitakers_1956",
        "title": "Whitaker's Almanack 1956 (An Almanack for the Year of Our Lord ..., Vol. 88), J. Whitaker & Sons, London, 1956 — lead only: snippet-view, whether it lists Dahomey time unestablished",
        "url": "https://books.google.com/books?id=CFIQAAAAIAAJ",
        "license": "Copyrighted (J. Whitaker & Sons, 1956) — research lead only",
        "attribution": "J. Whitaker & Sons",
        "note": "Mop-up-244 Pass B (2026-11-13): Google Books holds the volume (id CFIQAAAAIAAJ) but snippet-view only; browser.open returned HTTP 429 (rate-limited) — blocked, NOT retried. HathiTrust record 010417126 holds NO 1956 edition (earliest listed is ed. 100, 1968; all 'Limited (search only)'). No archive.org copy found. Whether Whitaker's country entries list Dahomey time is UNESTABLISHED. No accessible full copy in the text tier.",
    },
    "src_mop244_cadn_aof": {
        "id": "src_mop244_cadn_aof",
        "title": "Centre des Archives diplomatiques de Nantes — Afrique-Levant / AOF, cotes 34QO/9-34QO/25 (1953-1959); Direction des Affaires Africaines et Malgaches / Dahomey, QONT/1-QONT/24 (1959-1969) — human leg",
        "url": "https://archivesdiplomatiques.diplomatie.gouv.fr/search/results?target=controlledAccessGeographicName&keyword=Dahomey&mode=table&sort=date_dsc",
        "license": "French public archives; consultation in reading room / reproduction on request (not a citable published source until read)",
        "attribution": "Ministère de l'Europe et des Affaires étrangères (Archives diplomatiques)",
        "note": "Mop-up-244 Pass B (2026-11-13): alternate human route surfaced while ANOM IREL was blocked in the text tier (anom.archivesnationales.culture.gouv.fr 'Access Denied: error code 8d404b6f750adefd'; recherche-anom.culture.gouv.fr Anubis bot-check wall). CADN holdings: 'Afrique-Levant (Afrique) / Afrique occidentale française (AOF) | Cote 34QO/9-34QO/25 | Date 1953-1959 | Lieu Sénégal, Bénin, Dahomey, Haute-Volta...' and 'Direction des Affaires Africaines et Malgaches / Dahomey' QONT/1-QONT/24 (1959-1969). Not digitised in the text tier; reading-room leg for Dahomey 1955 arrêtés.",
    },
}
for k, v in NEW_SOURCES.items():
    assert k not in reg, k
    reg[k] = v

# ---------------------------------------------------------------- 2. Registry note addenda (existing sources)
def append_reg_note(key, text):
    old = reg[key]["note"]
    assert text not in old, key
    reg[key]["note"] = old + " " + text

append_reg_note("src_bnf_joaof_title",
    "[Mop-up-244 parent live-browser SRU leg (2026-11-13, 10:25-10:28 UTC): record re-read in full. "
    "207: '1re année, n° 1 (7 janv. 1907)-55e année, n° 3049 (15 août 1959)'; 210: Gorée, Impr. du "
    "Gouvernement général de l'A.O.F., 1905-1959 (also Dakar, Rufisque); hebdomadaire. Holdings: "
    "FOL-LC12-341, MICROFILM M-5696, MFILM FOL-LC12-341, ACRPP. 955 recolement: 01/10/1895-31/08/1959; "
    "7 Jan 1905 [I, n° 1] to the end; MFILM 1953-1959 — the 1955 issues ARE on BnF microfilm M-5696 "
    "(print FOL-LC12-341), a human route to the Dahomey +1 instrument if it is an AOF-level arrêté. "
    "No Gallica/856 link in this record. Earlier run cb32802024h (1895-1900, Saint-Louis) also on "
    "FOL-LC12-341 / MICROFILM M-5696. One digitised single issue exists: n° 260 (5 Dec 1913), Gallica "
    "ark bpt6k6200000b (NUMP-6200000b) — the serial itself is not digitised.]")

append_reg_note("src_mop229_annuaire_bdl_gallica_serial",
    "[Mop-up-244 parent live-browser SRU leg (2026-11-13, 10:25-10:28 UTC): serial record cb343785544 "
    "re-confirmed by ark lookup (title 'Annuaire pour l'an ... publié par le Bureau des longitudes', "
    "207: 'Année V de l'ère française = 1797 ancien style-1969', ISSN 0373-5117). Gallica link IS present "
    "(cb343785544/date, NUMP-11581) BUT the digitised range in 955 is '1797-1950 <inc.>' — the 1956 "
    "volume is NOT digitised on Gallica. No separate 1956 issue-level record exists (title searches "
    "reviewed all 22 records: extracts from 1834-1949, a 1926 monograph, the 1970-1976 successor serial, "
    "related monographs — none is a 1956 issue). Print holdings in the serial record list no "
    "1956-specific cote (closest: 8-SG PER T-111, 1950-1951), so the BnF print cote for the 1956 volume "
    "is still unestablished. The Annuaire 1956 is now a print-only witness. New plausibility evidence "
    "this pass (Pass B): Gauquelin 1983 — the Annuaire 'had the most correct list of the summer times in "
    "France'; Le Corre (1982), 'Régimes horaires pour l'Europe et l'Afrique', took its list from the "
    "Annuaire — so the Annuaire DOES carry legal-time lists, but the 1956 edition's publication "
    "month/cutoff is unestablished.]")

append_reg_note("src_mop231_bnf_catalogue_jorn",
    "[Mop-up-244 parent live-browser SRU leg (2026-11-13, 10:25-10:28 UTC): exactly ONE record for "
    "this title (cb328020893, ISSN 1729-6358; 207: '26e année, n° 1 (1er janvier 1959)'; 210: Niamey, "
    "Imprimerie générale du Niger, 1959-; mensuel 1959-Nov 1960, hebdomadaire Dec 1960-1961, bimensuel "
    "1962-). Holdings: FOL-O3W-149, 955: '1959-1977 ; 1996-2001' — NEW: BnF holdings extend beyond 1977 "
    "to include 1996-2001. No microfilm copy, no Gallica/856 link. Related titles from the broader "
    "'Journal officiel du Niger' search (8 records): predecessor Journal officiel du Territoire du Niger, "
    "cb412074880 (1948-1958, FOL-LC12-357, no digitisation); Journal officiel du Niger 1933-1934, "
    "cb32802170z, IS digitised on Gallica (cb32802170z/date, NUMP-17950); Journal officiel du "
    "Haut-Sénégal-Niger, cb32802168d (1906-1921), digitised on Gallica AND microfilm M-5544; Journal "
    "officiel de la Colonie du Niger, cb41207484m (1934-1948, FOL-LC12-357). JORN 1970 is the 37e "
    "année (1959 = 26e année).]")

append_reg_note("src_mop232_crl_catalog_fog",
    "[Mop-up-244 Pass B (2026-11-13): CRL finding aids for the JO AOF physical holdings — record "
    "314531, files 027.pdf / 028.pdf: Carton 1D/3-3 'Journal officiel de l'Afrique occidentale française "
    "(1942-1958)'; Carton 1D/3-4 'Journal officiel de l'Afrique occidentale française (1938-1956)'. "
    "Both ranges cover 1955; 1955 appears ONLY in cartons 1D/3-3 and 1D/3-4 (other cartons hold 1949, "
    "1941-1950, 1920, 1932, 1959, 1957-1960). Format is physical (CRL FOG microfilm per the mop-232 "
    "pattern), not digitised full text. The CRL record page itself "
    "(digitalcollections.crl.edu/nanna/record/314531) failed to load in the text tier (empty response, "
    "HTTP 202) — the finding-aid PDFs are the evidence.]")

append_reg_note("src_msu_libguide_africana_microform",
    "[Mop-up-244 Pass B (2026-11-13): re-verified verbatim from the guide page (crawled 2026-11-13 "
    "10:16 UTC): 'Benin — Dahomey. Journal officiel de la Republique du Dahomey. 7036 Microfilm "
    "(1894-1955)' — coverage runs through 1955, i.e. includes the Dahomey +1 bracket year; still NO reel "
    "count and NO reel-to-year mapping on the guide, so which reel holds 1955 must be established via "
    "MSU or an ILL request first. Strongest new instrument route of this pass (it was already on record "
    "from mop-224/227/228; this is a re-verification, not a new discovery). The MSU catalogue record "
    "itself (catalog.lib.msu.edu/Record/7036) was not re-tested this pass.]")

append_reg_note("src_cinii_jo_niger_republique_1958_59",
    "[Mop-up-244 (2026-11-13): COTE CORRECTION — the 'BnF print parallel: Fol.Ow 149' stated in this "
    "note is WRONG; the BnF JORN print cote is FOL-O3W-149 (mop-236; re-confirmed by the parent "
    "live-browser SRU leg this run, record cb328020893, holdings '1959-1977 ; 1996-2001'). 'Fol.Ow 149' "
    "is a Portuguese finance title. The CiNii/ACRPP microfilm facts in this note are unaffected.]")

# ---------------------------------------------------------------- 3. City-row note enrichments (0 new rows)
def append_note(city_key, at_utc, text):
    rows = cities[city_key]["overrides"]
    row = next(r for r in rows if r["at_utc"] == at_utc)
    assert text not in row["note"]
    row["note"] = row["note"] + " " + text

append_note("niamey-ne", "1960-01-01T00:00:00Z",
    "[Mop-up-244 (2026-11-13): BRACKET UNCHANGED at (1970-04, 1970-05] — no new witness on any leg. "
    "HathiTrust JORN record re-verified via the Bibliographic API (src_mop244_hathitrust_jorn_record): "
    "still exactly one item, the 1971 INDEX only (uc1.l0053510509, Limited search-only); no 1970 volume, "
    "no 1969/1970 index. CRL's digitised gazette programme does NOT include Niger at all (IALS country "
    "list) — the CRL digital route for JORN is closed, not merely unsearched. ANOM is colonial-only and "
    "cannot hold the 1970 decree; FAOLEX is agri-law only. No mid-1970 almanac witness: CdT 1971 "
    "search-only (and probably no legal-time table); Nautisches Jahrbuch 1971 not held in HathiTrust; "
    "Anuario Madrid 1971 not digitised; Star Almanac 1971 has no time table by content. NEW HUMAN LEGS: "
    "Archives diplomatiques Niamey series 478PO/1/1-205 (1951-1989) + Consulat Niamey 479PO/1/1-5 "
    "(1962-1972) (src_mop244_archdiplo_niamey); Éphémérides nautiques 1971 print — its permanent part is "
    "CONFIRMED to carry a 'tableau des fuseaux horaires' (src_mop244_en_serial_bnf). BnF SRU: JORN is "
    "exactly one record (cb328020893), holdings FOL-O3W-149, '1959-1977 ; 1996-2001' — NEW: holdings "
    "extend to 1996-2001; no microfilm, no Gallica link. CORRECTIONS: the 1970 Niger daily was 'Le Temps "
    "du Niger' (renamed Le Sahel 29 Apr 1974), not 'Le Sahel'; JORN 1970 is the 37e année; the Annuaire "
    "is NOT a confirmed Niger witness (1981 contents show a France-only time chapter). The JORN "
    "instrument itself (BnF print FOL-O3W-149, Tolbiac) remains the only direct route to an exact "
    "instant. Row stays DISPUTED, values unchanged.]")

dahomey_text = (
    "[Mop-up-244 (2026-11-13): Dahomey +1 adoption bracket UNCHANGED at (1955-07, 1955-12]. "
    "MECHANISM CASE NOW DOCUMENTED: the 1912 adoption (Arrêté Nº 1077, Dakar 22 Sep 1911, W. Ponty) and "
    "the 1934 Brévié arrêté were both AOF-level acts, and JO AOF is the documented venue for "
    "Governor-General arrêtés (Carde arrêté 225, 27 Jan 1930, JO AOF 15 Feb 1930; Brévié 151 A.P., JO AOF "
    "6 Feb 1932; arrêté 910 A.P., 25 Apr 1940); territorial JOs reprint/reference federal acts. A 1955 "
    "act would most likely be a Governor-General arrêté signed Bernard Cornut-Gentille (21 Sep 1952 - "
    "5 Jul 1956; de.wikipedia gives the end as 5 Jun 1956 — one-month discrepancy noted); the "
    "territorial alternative would be Governor Casimir Marc Biros (1955-1958). Loi-cadre decentralisation "
    "came after the window (13 Jul 1956, JO AOF), so the Governor-General still held federal authority "
    "Aug-Nov 1955. No digitised JO AOF 1955 anywhere; BnF SRU (parent live-browser leg): JO AOF main "
    "record cb32802025v, 1907-1959 (to 15 Aug 1959, 55e année n° 3049), holdings FOL-LC12-341 + MICROFILM "
    "M-5696, MFILM 1953-1959 — the 1955 issues ARE on microfilm; serial not digitised (one 1913 issue "
    "digitised, bpt6k6200000b). CRL finding aids: Carton 1D/3-3 JO AOF 1942-1958; Carton 1D/3-4 JO AOF "
    "1938-1956. MSU microfilm 7036 JO Dahomey 1894-1955 re-verified verbatim (strongest instrument route; "
    "still no reel map). Annuaire 1956: Gallica digitised range is 1797-1950 ONLY — the 1956 volume is NOT "
    "digitised on Gallica either; no 1956 issue-level record; print cote for 1956 unestablished "
    "(src_mop229_annuaire_bdl_gallica_serial). EN 1956: serial cb34449147j, print 4-V-19270 (1955-), no "
    "digitised version (src_mop244_en_serial_bnf). CLOSED: BNA 1956 (correction-date logic — a hypothetical "
    "table would be corrected ~Dec 1953); Statesman's Year-Book 1956 (preface 23 Apr 1956, cutoff after "
    "the bracket; src_mop244_statesmans_1956); JO Togo 1955 (full run digitised, no 'heure légale' hit; "
    "Togo stayed GMT, trust territory not AOF; src_mop244_jo_togo_1955); Annuaire statistique de l'AOF "
    "Vol. 5 Tome 1 (digitised, no legal-time chapter; src_mop244_annuaire_stat_aof). ANOM portals blocked "
    "in text tier (Access Denied + Anubis); CADN 34QO/9-34QO/25 (1953-1959) is the alternate human route "
    "(src_mop244_cadn_aof). Gallica NOT retried (blocked 9 runs; no changed condition). The adoption "
    "instrument itself is still unlocated; BnF print FOL-LC12-352 (1948-1958) remains a prime route.]"
)
append_note("porto-novo-bj", "1934-02-26T00:00:00Z", dahomey_text)
append_note("cotonou-bj", "1934-02-26T00:00:00Z", dahomey_text)

# ---------------------------------------------------------------- 4. research_progress.json: followups
fu = prog["followups"]["items"]

def annotate(key, text):
    assert key in fu, key
    assert text not in fu[key].get("detail", "")
    fu[key]["detail"] = fu[key].get("detail", "") + " " + text

fu["mop243-western-niger-jorn-instrument"]["status"] = "worked-mop-up-244"
annotate("mop243-western-niger-jorn-instrument",
    "[Mop-up-244, 2026-11-13: WORKED. Pass A (5 legs, all negative) + parent live-browser SRU leg. "
    "HathiTrust JORN Record 102467595 re-verified via the Bibliographic API: still exactly one item, "
    "the 1971 INDEX only (uc1.l0053510509, Limited search-only) — no 1970 volume, no 1969/1970 index "
    "(src_mop244_hathitrust_jorn_record). CRL's digitised gazette programme does NOT include Niger at "
    "all (IALS country list) — CRL digital route closed. ANOM colonial-only; FAOLEX agri-law only. No "
    "mid-1970 almanac witness (CdT 1971 search-only and probably no table; Nautisches Jahrbuch 1971 not "
    "held; Anuario Madrid 1971 not digitised; Star Almanac 1971 no time table). BnF SRU: JORN exactly "
    "one record (cb328020893), holdings FOL-O3W-149, '1959-1977 ; 1996-2001' — NEW: holdings extend to "
    "1996-2001. NEW HUMAN LEGS: Archives diplomatiques 478PO/1/1-205 + 479PO/1/1-5 "
    "(src_mop244_archdiplo_niamey); Éphémérides nautiques 1971 print (fuseaux table confirmed, "
    "src_mop244_en_serial_bnf). CORRECTIONS: 1970 daily was 'Le Temps du Niger' (renamed Le Sahel 29 Apr "
    "1974); JORN 1970 = 37e année; Annuaire NOT a confirmed Niger witness. Bracket unchanged "
    "(1970-04, 1970-05]. BnF print FOL-O3W-149 remains the prime instrument route.]")

fu["mop243-dahomey-en1956-annuaire1956"]["status"] = "worked-mop-up-244"
annotate("mop243-dahomey-en1956-annuaire1956",
    "[Mop-up-244, 2026-11-13: WORKED. Pass B (5 legs, all negative) + parent live-browser SRU leg. "
    "MECHANISM: AOF-level (Dakar) act now documented from precedents; likely signatory Cornut-Gentille "
    "(21 Sep 1952 - 5 Jul 1956; de.wikipedia end 5 Jun 1956); territorial alternative Biros (1955-1958). "
    "BnF SRU: JO AOF cb32802025v, 1907-1959, holdings FOL-LC12-341 + MICROFILM M-5696, MFILM 1953-1959 — "
    "the 1955 issues ARE on microfilm (new human route); serial not digitised. CRL finding aids: Carton "
    "1D/3-3 JO AOF 1942-1958; Carton 1D/3-4 JO AOF 1938-1956. MSU microfilm 7036 JO Dahomey 1894-1955 "
    "re-verified verbatim (strongest instrument route; still no reel map). Annuaire 1956: Gallica "
    "digitised range is 1797-1950 ONLY — NOT digitised on Gallica either; no 1956 issue record; print "
    "cote unestablished (but Gauquelin/Le Corre now make the Annuaire a PLAUSIBLE witness — it carries "
    "legal-time lists). EN 1956: serial cb34449147j, print 4-V-19270 (1955-), no digitised version. "
    "CLOSED: BNA 1956 (correction-date logic); Statesman's 1956 (preface 23 Apr 1956); JO Togo 1955 "
    "(no hit; Togo stayed GMT); Annuaire statistique AOF Vol. 5 Tome 1 (no time chapter). ANOM portals "
    "blocked in text tier; CADN 34QO/9-34QO/25 alternate human route (src_mop244_cadn_aof). Bracket "
    "unchanged (1955-07, 1955-12].]")

NEW_ITEMS = {
    "mop244-western-niger-archdiplo-en1971": {
        "status": "open",
        "detail": "[Mop-up-244, 2026-11-13] WESTERN-NIGER INSTRUMENT, new human legs (bracket (1970-04, 1970-05]): "
        "(a) Archives diplomatiques, La Courneuve: Ambassade de France à Niamey 478PO/1/1-205 "
        "(1951-1989) and Consulat de France à Niamey 479PO/1/1-5 (1962-1972) — 1970 despatches may "
        "report the decree or note the Niamey clock change (src_mop244_archdiplo_niamey). (b) "
        "Éphémérides nautiques 1971 print — permanent part CONFIRMED to carry a 'tableau des fuseaux "
        "horaires'; locate a print copy (BnF? SHOM library?) and read the Niger line + the volume's "
        "correction date (src_mop244_en_serial_bnf). (c) BnF print JORN FOL-O3W-149 (1959-1977; "
        "1996-2001), Tolbiac — read the 1970 issues (37e année) for the decree itself; still the only "
        "direct route to the instrument. (d) Outreach: Direction du Journal officiel, B.P. 116 Niamey "
        "(tel. 20.72.39.30 per the JORN masthead) / Archives nationales du Niger. CRL MF-235 reel "
        "contents: ask CRL or a member library which reels cover 1970 within v.29-54 (1962-1987)."
    },
    "mop244-dahomey-joaof-microfilm-msu": {
        "status": "open",
        "detail": "[Mop-up-244, 2026-11-13] DAHOMEY INSTRUMENT, routes consolidated (bracket (1955-07, 1955-12]): "
        "(a) BnF MICROFILM M-5696 (MFILM FOL-LC12-341), 1953-1959 — JO AOF 1955 on microfilm; read the "
        "Aug-Dec 1955 issues for a Cornut-Gentille arrêté on legal time (src_bnf_joaof_title). (b) BnF "
        "print JO AOF FOL-LC12-341, same issues. (c) CRL Cartons 1D/3-3 (JO AOF 1942-1958) and 1D/3-4 "
        "(1938-1956) — physical/microfilm (src_mop232_crl_catalog_fog). (d) MSU microfilm 7036, JO "
        "Dahomey 1894-1955 — read Aug-Dec 1955 issues; establish which reel holds 1955 first "
        "(src_msu_libguide_africana_microform). (e) BnF print JO Dahomey FOL-LC12-352 (1948-1958). "
        "(f) CADN 34QO/9-34QO/25 (AOF 1953-1959) (src_mop244_cadn_aof). (g) Annuaire 1956 print — cote "
        "for the 1956 volume still unestablished; EN 1956 print 4-V-19270 (1955-) "
        "(src_mop244_en_serial_bnf). Gallica: Annuaire 1956 NOT digitised (range ends 1950); JO AOF "
        "serial NOT digitised — do not re-spend text-tier runs on Gallica/BnF SRU/loc.gov/ANOM for "
        "these titles."
    },
}
for k, v in NEW_ITEMS.items():
    assert k not in fu, k
    fu[k] = v

prog["followups"]["date"] = "2026-11-13"
prog["followups"]["pass"] = "mop-up-244"

# ---------------------------------------------------------------- 5. research_progress.json: complete + clear lock
prog["completed"].append({
    "id": "mop-up-244",
    "date": "2026-11-13",
    "summary": "Mop-up-244 (mop-243 AOF follow-through) via 2 text-tier passes + 1 parent live-browser SRU session (4 catalogue questions), all primary/PD/facts-only. 819 cities (+0), 1990 sources (+8), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — BOTH BRACKETS UNCHANGED. Western Niger stays (1970-04, 1970-05]; Dahomey stays (1955-07, 1955-12]. No new witness was read on any leg; this run's output is routes, closures, and catalogue-grade holdings facts. HEADLINE — WESTERN NIGER: HathiTrust JORN record re-verified via the Bibliographic API — still exactly one item, the 1971 INDEX only (uc1.l0053510509, Limited search-only); CRL's digitised gazette programme does NOT include Niger at all (IALS country list); ANOM colonial-only; FAOLEX agri-law only; no mid-1970 almanac witness (CdT 1971 search-only, Nautisches Jahrbuch 1971 not held, Anuario Madrid 1971 not digitised, Star Almanac 1971 no time table). NEW LEADS: Archives diplomatiques Niamey 478PO/1/1-205 + Consulat 479PO/1/1-5; Éphémérides nautiques 1971 print (fuseaux table confirmed via profmarine sheet). CORRECTIONS: 1970 Niger daily was 'Le Temps du Niger' (renamed Le Sahel 29 Apr 1974); JORN 1970 is the 37e année; Annuaire NOT a confirmed Niger witness. BnF SRU: JORN exactly one record (cb328020893), holdings FOL-O3W-149, '1959-1977 ; 1996-2001' — NEW: holdings extend to 1996-2001. HEADLINE — DAHOMEY: AOF-level mechanism documented (1912 + 1934 precedents; likely signatory Cornut-Gentille, 21 Sep 1952-5 Jul 1956; territorial alternative Biros 1955-1958). BnF SRU: JO AOF cb32802025v, 1907-1959, holdings FOL-LC12-341 + MICROFILM M-5696, MFILM 1953-1959 — the 1955 issues ARE on microfilm (new human route); serial not digitised (one 1913 issue digitised). CRL finding aids: Carton 1D/3-3 JO AOF 1942-1958; Carton 1D/3-4 JO AOF 1938-1956. MSU microfilm 7036 JO Dahomey 1894-1955 re-verified verbatim (strongest instrument route; still no reel map). Annuaire 1956: Gallica digitised range is 1797-1950 ONLY — NOT digitised on Gallica either; no 1956 issue record; print cote unestablished (but Gauquelin/Le Corre now make the Annuaire a PLAUSIBLE witness). EN 1956: serial cb34449147j, print 4-V-19270 (1955-), no digitised version. CLOSED: BNA 1956 (correction-date logic), Statesman's 1956 (preface 23 Apr 1956), JO Togo 1955 (no hit; Togo stayed GMT), Annuaire statistique AOF Vol. 5 Tome 1 (no time chapter). ANOM portals blocked in text tier; CADN 34QO/9-34QO/25 alternate human route. Gallica NOT retried (blocked 9 runs; no changed condition). Next legs: Archives diplomatiques 478PO/479PO + EN 1971 print + JORN print FOL-O3W-149 (western Niger); JO AOF microfilm M-5696 / CRL cartons / MSU 7036 / CADN 34QO (Dahomey)."
})
prog["current"] = None
prog["current_started_at"] = None
prog["updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# ---------------------------------------------------------------- 6. Write back + verify counts
json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
json.dump(prog, open(PROG, "w"), indent=1, ensure_ascii=False)

after_sources = len(json.load(open(REG)))
assert after_sources == 1990, after_sources
after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
assert after_keys == 820 and after_cities == 819, (after_keys, after_cities)
assert json.load(open(PROG))["current"] is None
# cities.json must differ ONLY by the 3 note enrichments: verify no override added/removed
before_rows = sum(len(v.get("overrides", [])) for v in cities_before.values() if isinstance(v, dict))
after_rows = sum(len(v.get("overrides", [])) for v in json.load(open(CITIES)).values() if isinstance(v, dict))
assert before_rows == after_rows, (before_rows, after_rows)
print(f"OK: cities 819->{after_cities} (+0), sources {n_reg_before}->{after_sources} (+8), override rows {before_rows}->{after_rows} (+0)")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")
