"""Mop-up-200 encoder (2026-11-07): t9b-m4 remainder, online legs
(continuation of mop-up-199's ranked open list).

All primary/PD/facts-only. Coordinator + 3 research passes (text) +
3 live-browser legs.

RESULT: 0 new rows; 0 certainty changes; 811 keys (810 cities, +0);
sources 1668 -> 1684 (+16); 2 registry note appends; 1 city note
append (ceuta-es 1918-05-06 row); validate 13/13; 0 merged-chain
breaks.

HEADLINE -- BOZP 1918/1924 VOLUMES LOCATED (catalogue level):
NYPL Research Catalog record b12482785 holds the Boletin Oficial
de la Zona de Protectorado de Espana en Marruecos, Ano 1-44,
1913-Apr 6 1956: *SLG [Text] Ano 1-36, 1913-1948 (incomplete) and
*ZAN-T126 [Microfilm] Ano 37-44, 1949-1956 (incomplete). Year filter
returns exactly one item for 1918 — v.6 (1918), print/text, Offsite
storage, General Research Division — and one for 1924 — v.12 (1924),
same. Both "Request for onsite use" / "Request scan"; no online full
text. This also verifies in substance the mop-199 brief's ReCAP
assertion (v.43-44, May 1955-Apr 1956): the *ZAN-T126 microfilm run
covers 1949-Apr 1956 including those volumes. Issue-level contents
(v.6 = 1918 n.os 5/11/18; v.12 = 1924 n.os 7/9-10/12) are NOT
stated by any catalogue — they need the volumes/scans themselves
(NYPL scan request, needs Daniel's go-ahead). SECOND 1918 ROUTE:
University of Michigan Library Search lists the BNE Hemeroteca
Digital run of the old-title BOZP, "Available from 1913 until 1918"
(record 99187388228606381, link hemerotecadigital.bne.es
details.vm?q=id:0003807236); the BNE title page itself was
Cloudflare-blocked in the live browser, so which 1918 issues are
digitised is unverified. Michigan physical holdings are 1913 only
(HathiTrust full text 1913 + offsite shelving); LoC Law catalogue is
a CLEAN NEGATIVE for both titles (new EBSCO catalogue; LCCN
sn94086071 also no results); LA County Law catalogue UNCHECKED
(catalogue server unreachable in the live browser — not a negative).
CRL's own catalogue holds only 1949/1952-1956 (records 480664,
897893; successor-title records 661600, 241543) — re-verified this
run; the retired FOG per-title detail pages (www-apps.crl.edu/fog/)
did NOT resolve in the live browser (NET::ERR_CERT_COMMON_NAME_
INVALID, cert Subject pantheonsite.io, no Proceed option) — the
BOZP detail page's partner/year list stays unread by browser, while
Pass A read the Lesotho detail page in full via TEXT fetch, proving
detail pages still resolve that way. FOG list page itself never
loaded in the live browser.

- PASS A (FOG partners, text): FOG per-title detail pages DO still
  resolve via text fetch (Lesotho page opened in full; "Archiving
  institutions and holding detail" names LA County Law print
  1967-1979/1982-1985, LoC print 1968-1975/1988+ + microfilm
  1977-1987, CRL vols 1970-1994) — corrects mop-199's framing; only
  the BOZP/Sudan detail-page URLs are unobtainable by text fetch
  (list page exposes no outlinks). Partner catalogues all
  UNDETERMINED by text fetch (LA County + LoC catalogues 403;
  NYPL/Michigan search-index negatives). Sudan gazette years-held
  NOT pinned; adjacent evidence filed (Berkeley LawCat 189285 title
  history 1899-1987; CRL digitised samples 1915-1960; Durham print
  run 1899-1955).
- PASS B (Egypt + Sudan gazette, text): PREMISE CORRECTION — the
  four Egypt standing laws' gazette issue numbers/dates were ALREADY
  verified (mop-186 Gazette-plate firsthand reads + mop-192 Manshurat
  PDF full reads) and sit in the registry; mop-199's "still
  unverified" reflected its own pass, not the registry state. This
  pass independently re-corroborated all four via Manshurat node
  metadata + Zenodo plate filenames (51/1982: Gazette No. 26
  (repeated), 5 Jul 1982, p. 2; 4/1985: No. 17bis, 30 Apr 1985,
  p. 2; 141/1988: No. 19, 12 May 1988, p. 751; 14/1995: No. 15
  (repeated), 17 Apr 1995). Residual caveat: 14/1995's issue number
  rests on the mop-192 PDF read alone (no Zenodo plate; record ends
  1988) and no plate image was re-read firsthand this pass. Egypt
  gazette-verification item CLOSED with that caveat. Sudan Gazette
  352/2017 issue still unlocated (WorldCat/HathiTrust search-index
  negatives; LLMC as catalogued ends No. 1412, 5 Jan 1987); NEW
  ROUTE: LOC Foreign Legal Gazettes Guide (LC "has some issues of
  the Gazette" per a 2004 law-librarians article) — needs a browser
  leg. Egypt 1984 Ramadan break still unevidenced; OCO's own record
  independently calls it "THE ONE GENUINE UNRESOLVED HOLE"
  (tz-egypt.html item 6, 696 hours on the literal statutory reading,
  "not encoded, not claimed"). OCO VERSION DRIFT FLAG: live page
  (2026f) says 26 wrong moments and 1976-81 May 1 "did not move";
  Zenodo file (2026e) says 25 and "+02->+03" — cite OCO
  documents/plates only, with version named. Press keeps erring on
  law numbers (khabrna repeats "Law 47/1988"; one article cites the
  2023 law as both No. 24 and No. 34).
- PASS C (Tangier, text): honest negative. Dutch 2.05.119 finding
  aid retrieved and searched (1911 lines; heure/GMT/Greenwich/
  zomertijd all zero; only "Bulletin" hit is inv.nr. 101, a
  trademarks Bulletin — distractor); numbering vs 2.05.69 RESOLVED
  (separate accesses; 2.05.119 = legation/consulate-general Tanger
  1907-1944, 195 inv.nrs., physical-only). Dutch 2.05.211 finding
  aid retrieved and searched (2956 lines; all time terms zero);
  Tanger post reports are inv.nr. 385 but run 1954-1977 — POST-WINDOW,
  so the mop-199 lead is downgraded to post-1950 confirmation only.
  Fondation Casablanca Koha record 204784 VERIFIED ("Boletin oficial
  zona de Tanger", call no. M188, Salle des revues, closed
  subscription; last-20-issues list Nos. 541-553 dated 01/01/1956;
  "from No. 340, 1948" is the cataloguer's description basis, NOT a
  proven first-held issue; Spanish title vs French Bulletin needs
  on-site check; NO. 366 / 05/04/2013 date anomaly flagged).
  Kew: FO 174 series + FO 994 transfer note re-confirmed; FO
  174/348-359 piece pages NOT retrieved (beta catalogue 403 to text
  fetch — route unresolved, not a negative). FO 1111 verified
  (digital copies downloadable; Morocco code stem 28; indexes London
  correspondence, not FO 174). HathiTrust 000541730 CORRECTED:
  full view covers 1920-1930, not just 1929/1930; 1931+ limited;
  same index as TNA FO 409 (150 vols, downloadable free).
- BROWSER 2 (OldNews El Correo de Cadiz, live): clean negative
  with a DECISIVE COVERAGE FINDING — OldNews holds NO April 1919
  El Correo de Cadiz issues at all (1919 records run only 14 Aug-17
  Sep 1919, 50 records); the 7/8 Apr 1919 search zeros (all three
  keywords) are a coverage gap, not proof the circular was never
  printed. The date filter honours only the year (month/day ignored)
  and the title's records are page-level only with no searchable OCR
  text. OldNews route CLOSED for April 1919. Remaining for B.E.
  num. 78: AHP Cadiz enquiry (approval pending), BVPH once the 429
  clears, BNE/CCPP print-holdings check, Diputacion Archivo Digital
  browser leg.
- BROWSER 3 (BA/CEDEJ viewer, live): viewer STILL BLOCKED (6th
  consecutive blocked run) — DocumentFrm.aspx returns no content for
  either doc (824028, 11341) in every variant (http/https, lang
  en/ar, reload, 30s wait; ERR_EMPTY_RESPONSE). The archive itself
  loads and both catalogue items were independently confirmed through
  its own date searches. Egypt 1984 Ramadan break stays unevidenced;
  no further viewer attempts — failure is viewer-wide and systemic.

ENCODING:
- Registry: +16 sources (7 Pass A, 1 Pass B, 6 Pass C, 2 browser-1).
  src_crl_catalog_bozp NOT re-registered (already in registry from
  mop-197, same records/conclusion); instead a mop-200 note append.
- Registry note appends: src_crl_catalog_bozp (mop-200 live-browser
  re-verification + FOG detail cert block), src-eg-oco-2026 (OCO
  version-drift flag + 1984-hole confirmation).
- City note append: ceuta-es 1918-05-06 row (OldNews coverage gap;
  OldNews route closed for April 1919; remaining B.E. 78 routes).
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
assert n_reg_before == 1668, n_reg_before
print("pre-run: keys %d cities %d sources %d overrides %d"
      % (n_keys_before, n_cities_before, n_reg_before, n_over_before))

# ================= Registry: 16 new sources =================
NEW_SOURCES = {
    "src_fog_lesotho_detail": {
        "id": "src_fog_lesotho_detail",
        "title": "FOG per-title detail page — Lesotho government gazette (structure proof)",
        "url": "https://www-apps.crl.edu/fog/lesotho-government-gazette",
        "license": "CRL website content; no licence statement captured on the page. Catalogue metadata only.",
        "attribution": "Center for Research Libraries",
        "note": (
            "Mop-up-200 Pass A (2026-11-07): method proof, not BOZP data:"
            " the FOG per-title detail page for the Lesotho government"
            " gazette, opened in full via text fetch (crawl 2025-11-09)."
            " Proves detail pages still resolve and expose 'Archiving"
            " institutions and holding detail' with years held per"
            " institution. No BOZP holding taken from it."
        ),
    },
    "src_fog_list": {
        "id": "src_fog_list",
        "title": "Foreign Official Gazette Database — title list (CRL, retired)",
        "url": "https://www-apps.crl.edu/fog?keys=&field_fog_title_country_target_id=All&field_fog_holding_institution_target_id=All&order=field_fog_title_region&sort=asc",
        "license": "CRL website content; no licence statement captured. Catalogue metadata only.",
        "attribution": "Center for Research Libraries",
        "note": (
            "Mop-up-200 Pass A (2026-11-07): retired FOG title list;"
            " both BOZP titles confirmed listed (Boletin oficial de la"
            " zona norte de Marruecos | MOROCCO (NORTHERN ZONE);"
            " Boletin oficial de la zona de protectorado espanol en"
            " Marruecos | MOROCCO (SPANISH ZONE)). List view exposes"
            " Title/Country/Region only — no holdings."
        ),
    },
    "src_crl_official_gazettes_topic": {
        "id": "src_crl_official_gazettes_topic",
        "title": "Official Gazettes | CRL (FOG programme page)",
        "url": "https://www.crl.edu/collections/topics/official-gazettes",
        "license": "CRL website content; no licence statement captured.",
        "attribution": "Center for Research Libraries",
        "note": (
            "Mop-up-200 Pass A (2026-11-07): confirms FOG is a ~650-title"
            " union list (CRL + five partners) and names digitisation"
            " partners incl. LA Law Library and NYPL; notes CRL-LLMC"
            " partnership ended 1 July 2022."
        ),
    },
    "src_lawcat_sudan_gazette_189285": {
        "id": "src_lawcat_sudan_gazette_189285",
        "title": "al-Ghazitah al-Sudaniyah = The Sudan gazette (LawCat record 189285, LLMC-Digital)",
        "url": "https://lawcat.berkeley.edu/record/189285?ln=en",
        "license": "Berkeley Law Library catalogue (LawCat) metadata, freely accessible. No licence statement captured.",
        "attribution": "Berkeley Law Library",
        "note": (
            "Mop-up-200 Pass A (2026-11-07): LLMC-Digital bibliographic"
            " record for al-Ghazitah al-Sudaniyah / Sudan Government"
            " gazette: imprint 1899-, began No. 1 (7 Mar 1899), full"
            " title history to 2003, latest issue consulted No. 1412"
            " (5 Jan 1987). Adjacent evidence for the Sudan gazette"
            " years-held question, NOT the CRL catalogue field itself."
        ),
    },
    "src_crl_digital_sudan_gazette": {
        "id": "src_crl_digital_sudan_gazette",
        "title": "Sudan Government Gazette — digitised issues, CRL Digital Collections (sampled)",
        "url": "https://digitalcollections.crl.edu/record/556047/files/005.pdf",
        "license": "CRL Digital Collections; digitised public-domain-era gazette issues, freely accessible. No licence statement captured on the sample PDFs.",
        "attribution": "Center for Research Libraries",
        "note": (
            "Mop-up-200 Pass A (2026-11-07): sampled digitised Sudan"
            " Government Gazette issues at CRL: No. 1 of 1915; No. 651"
            " (15 Sep 1937); No. 728 (15 May 1948); No. 839 (15 Feb"
            " 1952); No. 881 (15 May 1955); No. 946 Republic gazette"
            " (15 May 1960). Sampling only — not a years-held statement."
        ),
    },
    "src_durham_sudan_archive_guide": {
        "id": "src_durham_sudan_archive_guide",
        "title": "Summary Guide to the Sudan Archive (Durham University Library)",
        "url": "https://reed.dur.ac.uk/xtf/view?docId=ark/32150_s1k930bx05z.xml&toc.id=",
        "license": "Durham University Library public archive guide; no licence statement captured.",
        "attribution": "Durham University Library",
        "note": (
            "Mop-up-200 Pass A (2026-11-07): Summary Guide to the Sudan"
            " Archive states 'Series of journals include The Sudan"
            " Government Gazette (1899-1955)'. Durham's print run years,"
            " not CRL's catalogue years-held field."
        ),
    },
    "src_lalawlibrary_research_databases": {
        "id": "src_lalawlibrary_research_databases",
        "title": "Research Databases — LA Law Library (Online Catalog link)",
        "url": "http://www.lalawlibrary.org/legal-research/research-databases",
        "license": "LA Law Library website content; no licence statement captured.",
        "attribution": "LA County Law Library",
        "note": (
            "Mop-up-200 Pass A (2026-11-07): confirms the LA Law Library"
            " Online Catalog exists and links to it at"
            " https://www.lalawlibrary.org/catalog (HTTP 403 to text"
            " fetch this pass). Catalogue metadata only."
        ),
    },
    "src_loc_foreign_legal_gazettes": {
        "id": "src_loc_foreign_legal_gazettes",
        "title": "Law Library of Congress — Foreign Legal Gazettes collection and Guide",
        "url": "https://www.loc.gov/collections/foreign-legal-gazettes/about-this-collection/",
        "license": "Public US government pages (loc.gov, public domain as US federal works).",
        "attribution": "Law Library of Congress",
        "note": (
            "Mop-up-200 Pass B (2026-11-07): PROPOSED new registry entry"
            " (finding aid only — no data taken from it this pass). LOC"
            " Foreign Legal Gazettes collection: one of the largest"
            " gazette collections in the world, collecting since the"
            " mid-19th century; the interactive Foreign Legal Gazettes"
            " Guide shows per-title holdings via catalogue links (about"
            " half of 240 jurisdictions captured as of early 2024)."
            " Relevant because a 2004 law-librarians article confirms LC"
            " holds 'some issues' of the Sudan Gazette; whether the"
            " holding reaches 2017 is unknown until the Guide is queried"
            " (browser leg). Source id normalised from the pass's"
            " hyphenated proposal 'src-loc-foreign-legal-gazettes' to"
            " the registry's ^[a-z0-9_]+$ pattern."
        ),
    },
    "src_nl_nationaal_archief_2_05_119": {
        "id": "src_nl_nationaal_archief_2_05_119",
        "title": "Nationaal Archief, Den Haag — Inventaris van het archief van het Nederlandse Gezantschap in Marokko, en Consulaat-Generaal te Tanger, 1907-1944 (toegang 2.05.119)",
        "url": "https://www.nationaalarchief.nl/onderzoeken/archief/2.05.119/download/pdf",
        "license": "Dutch government finding aid; 'Volledig openbaar', no copyright restriction on reproduction of the finding aid. Finding aid only — no record content read; candidate registry entry as a research lead, not a data source.",
        "attribution": "Nationaal Archief, Den Haag",
        "note": (
            "Mop-up-200 Pass C (2026-11-07): 195 inv.nrs., 3.00 m,"
            " archiefblok Z38, version 28-10-2025 (Sasabone 2006)."
            " Full-text search for heure/GMT/Greenwich/zomertijd: zero"
            " matches. Physical-only."
        ),
    },
    "src_nl_nationaal_archief_2_05_211": {
        "id": "src_nl_nationaal_archief_2_05_211",
        "title": "Nationaal Archief, Den Haag — Inventaris van het archief van het Nederlandse Gezantschap, later de Ambassade en Consulaten in Marokko, 1940-1979 (toegang 2.05.211)",
        "url": "https://www.nationaalarchief.nl/onderzoeken/archief/2.05.211/download/pdf",
        "license": "Dutch government finding aid; deels openbaar, deels beperkt openbaar (A); no copyright restriction on the finding aid. Finding aid only — candidate registry entry as a research lead, not a data source.",
        "attribution": "Nationaal Archief, Den Haag",
        "note": (
            "Mop-up-200 Pass C (2026-11-07): 453 inv.nrs., 4.20 m,"
            " archiefblok Z130, version 06-07-2021 (CAS 1093, 2008)."
            " Full-text search for heure/GMT/Greenwich/zomertijd: zero"
            " matches. Tanger post reports are inv.nr. 385, 1954-1977"
            " — post-window. Physical-only."
        ),
    },
    "src_fondation_casablanca_koha_boletintanger_204784": {
        "id": "src_fondation_casablanca_koha_boletintanger_204784",
        "title": "Fondation du Roi Abdul-Aziz Al Saoud, Casablanca — Koha catalogue record: 'Boletin oficial zona de Tanger' (biblionumber 204784, call no. M188)",
        "url": "http://catalog.fondation.org.ma:81/cgi-bin/koha/opac-detail.pl?biblionumber=204784",
        "license": "Library catalogue record (bibliographic metadata); freely citable for research. No Bulletin content read; candidate registry entry as a holdings lead, not a data source.",
        "attribution": "Fondation du Roi Abdul-Aziz Al Saoud, Casablanca",
        "note": (
            "Mop-up-200 Pass C (2026-11-07): serial; description from"
            " No. 340 (1948); closed subscription; Bibliotheque"
            " centrale, Salle des revues. Last-20-issues list shows"
            " Nos. 541-553 (1956). On-site consultation only; earliest"
            " held issue unconfirmed; Spanish title vs French Bulletin"
            " needs on-site check."
        ),
    },
    "src_tna_fo_174_series": {
        "id": "src_tna_fo_174_series",
        "title": "The National Archives (UK) — FO 174 series page: Consulate and Legation, Tangier, and Embassy, Rabat, Morocco: General Correspondence, 1785-1973",
        "url": "https://beta.nationalarchives.gov.uk/catalogue/id/C7488/",
        "license": "Crown copyright, Open Government Licence v3.0. Catalogue text only; no record content read.",
        "attribution": "The National Archives (UK)",
        "note": (
            "Mop-up-200 Pass C (2026-11-07): 409 files/volumes; gaps"
            " 1897-1906 and 1935-1941. FO 994 transfer note (records"
            " transferred to FO 174/348-359 in 1981, 1946-1948)"
            " re-confirmed via catalogue search result; piece pages not"
            " retrieved this pass."
        ),
    },
    "src_tna_fo_1111_series": {
        "id": "src_tna_fo_1111_series",
        "title": "The National Archives (UK) — FO 1111 series page: Foreign Office: Card Indexes to Correspondence from 1906 to 1920",
        "url": "https://beta.nationalarchives.gov.uk/catalogue/id/C8410/",
        "license": "Crown copyright, Open Government Licence v3.0. Catalogue text only.",
        "attribution": "The National Archives (UK)",
        "note": (
            "Mop-up-200 Pass C (2026-11-07): digital copies available"
            " to download; indexes London general correspondence, not"
            " FO 174. Morocco country-code stem 28."
        ),
    },
    "src_hathitrust_fo_index_000541730": {
        "id": "src_hathitrust_fo_index_000541730",
        "title": "HathiTrust — Index to the correspondence of the Foreign Office for the year ... (Record 000541730), 1920-1951",
        "url": "https://catalog.hathitrust.org/Record/000541730",
        "license": "HathiTrust catalogue record; the index volumes 1920-1930 are full view (public domain, non-US serial item date 1901-1931). Catalogue record only read; no volume content read.",
        "attribution": "HathiTrust",
        "note": (
            "Mop-up-200 Pass C (2026-11-07): Kraus-Thomson reissue"
            " 1969-1982 of the printed FO index; full view 1920-1930"
            " pts. 1-4, limited (search only) 1931+. Same index as TNA"
            " FO 409 (150 vols, 1920-1953 + 1959, downloadable free per"
            " TNA guide). London-side only."
        ),
    },
    "src_nypl_bozp_b12482785": {
        "id": "src_nypl_bozp_b12482785",
        "title": "NYPL Research Catalog — Boletin oficial de la zona de protectorado español en Marruecos [microform]",
        "url": "https://www.nypl.org/research/research-catalog/bib/b12482785",
        "license": "Catalogue record (bibliographic metadata); NYPL scan-on-request service",
        "attribution": "New York Public Library",
        "note": (
            "Mop-up-200 browser leg 1 (live browser, 2026-11-07"
            " 22:17-22:32 UTC, 14m): NYPL Research Catalog record for"
            " BOZP, 1913-Apr 6 1956, 44 v. Holdings: *SLG [Text] Ano"
            " 1-36, 1913-1948 (incomplete); *ZAN-T126 [Microfilm] Ano"
            " 37-44, 1949-1956 (incomplete). Year filter: v.6 (1918)"
            " and v.12 (1924), both *SLG print/text, Offsite storage,"
            " General Research Division, 'Request for onsite use' /"
            " 'Request scan'. No online full text. This also verifies"
            " in substance the mop-199 brief's ReCAP assertion (v.43-44,"
            " May 1955-Apr 1956): the *ZAN-T126 microfilm run covers"
            " 1949-Apr 1956 including those volumes. Issue-level"
            " contents (1918 n.os 5/11/18; 1924 n.os 7/9-10/12) NOT"
            " stated — needs the volumes/scans themselves (NYPL scan"
            " request, needs Daniel's go-ahead)."
        ),
    },
    "src_umich_bozp_bne_online": {
        "id": "src_umich_bozp_bne_online",
        "title": "University of Michigan Library Search — BNE Hemeroteca Digital BOZP online record (1913-1918)",
        "url": "https://search.lib.umich.edu/catalog/record/99187388228606381",
        "license": "Catalogue record (bibliographic metadata); BNE Hemeroteca Digital content is public-domain gazette material",
        "attribution": "University of Michigan Library; Biblioteca Nacional de España",
        "note": (
            "Mop-up-200 browser leg 1 (live browser, 2026-11-07"
            " 22:17-22:32 UTC, 14m): University of Michigan Library"
            " Search online record listing the BNE Hemeroteca Digital"
            " run of the old-title BOZP, 'Available from 1913 until"
            " 1918'. BNE title page itself was Cloudflare-blocked in"
            " the live browser (2026-11-07); issue-level 1918 coverage"
            " unverified. Michigan physical holdings are 1913 only"
            " (HathiTrust full text 1913 + offsite shelving, record"
            " 990000670350106381)."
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

_upgrade("src_crl_catalog_bozp", "Mop-up-200", (
    " Mop-up-200 (live browser, 2026-11-07 22:17-22:32 UTC, 14m):"
    " re-verified — CRL Catalog title search returns 4 records; the"
    " two BOZP records are 480664 (print, Tetuan, '19uu-1956') and"
    " 897893 (microfilm MF-17884, Jan 4 1952-Apr 6 1956); the other"
    " two are the successor title 'Boletin oficial de la zona norte"
    " de Marruecos' (661600, 1956-1957; 241543, 1956-1959). FOG"
    " collection browse page:"
    " catalog.crl.edu/search?c=Foreign+Official+Gazette+Database."
    " The retired FOG per-title detail pages (www-apps.crl.edu/fog/)"
    " did NOT resolve in the live browser"
    " (NET::ERR_CERT_COMMON_NAME_INVALID, cert Subject"
    " 'pantheonsite.io', no Proceed option) — the BOZP detail page's"
    " partner/year list stays unread by browser; text fetch"
    " reportedly reads the Lesotho detail page, so the text-fetch"
    " route remains possible. CRL itself still holds no 1918/1924"
    " BOZP."
))

_upgrade("src-eg-oco-2026", "Mop-up-200", (
    " Mop-up-200 (2026-11-07): VERSION DRIFT FLAG — the live companion"
    " page (oco.bg/tz/egypt, release 2026f, checked 2026-10-28) says"
    " the world table gets 26 moments wrong and that the clock 'did"
    " not move' on 1 May 1976-1981, while the Zenodo file"
    " tz-egypt.html (version 2026e, checked 2026-09-12) says 25"
    " moments wrong and that the clock 'went +02:00 -> +03:00' on"
    " those dates. OCO's interpretive readings moved between versions"
    " within ~6 weeks while its plate scans and law texts are stable."
    " Cite OCO only for the documents/plates, never for its moment"
    " verdicts, and always name the version. OCO independently"
    " confirms the 1984 Ramadan break as 'the one genuine unresolved"
    " hole' (tz-egypt.html item 6: Ramadan 1404 ~1-29 Jun 1984 inside"
    " the 1 May-30 Sep window; 696 hours on the literal statutory"
    " reading; 'not encoded, not claimed')."
))

# ================= City note append =================
# --- ceuta-es: 1918-05-06 row, OldNews coverage-gap finding ---
ceuta = cities["ceuta-es"]
row = next(o for o in ceuta["overrides"]
           if o["at_utc"] == "1918-05-06T23:00:00Z")
assert row["certainty"] == "disputed", row["certainty"]
assert "Mop-up-200" not in row["note"]
row["note"] += (
    " Mop-up-200 (live browser, 2026-11-07 22:17-22:28 UTC, 10m):"
    " OldNews El Correo de Cadiz searched for 7 and 8 Apr 1919"
    " ('cambio de hora', 'hora oficial', 'hora legal') — no results,"
    " as for 6 Apr 1919 ('hora oficial', mop-198). DECISIVE COVERAGE"
    " FINDING: OldNews holds NO April 1919 El Correo de Cadiz issues"
    " at all — its 1919 records for the title run only 14 Aug-17 Sep"
    " 1919 (50 records); the zeros are a coverage gap, not proof the"
    " circular was never printed. The OldNews date filter honours only"
    " the year (month/day ignored) and the title's records are"
    " page-level only with no searchable OCR text, so keyword search"
    " is broken for this title. OldNews route CLOSED for April 1919."
    " Remaining for B.E. num. 78: the Archivo Provincial de Cadiz"
    " enquiry (draft written, unsent, in mop198-A-findings.json;"
    " email verified on the current Junta page; needs Daniel's"
    " approval to send); BVPH once the 429 clears (El Noticiero"
    " Gaditano path 1002546997 confirmed; El Correo de Cadiz title"
    " page to be located; do NOT cite BVPH path 223607); BNE/CCPP"
    " catalogue check for El Correo de Cadiz print holdings;"
    " Diputacion Archivo Digital browser leg (April 1919 record +"
    " 'Prensa historica' collection). Ceuta 1918-19 stays UNDECIDED."
    " (src_nypl_bozp_b12482785, src_umich_bozp_bne_online,"
    " src_crl_catalog_bozp.)"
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
assert len(reg2) == n_reg_before + 16, (len(reg2), n_reg_before)
for sid in NEW_SOURCES:
    assert sid in reg2, sid
    e = reg2[sid]
    assert e["title"] and e["url"] and e["license"], sid
assert "Mop-up-200" in reg2["src_crl_catalog_bozp"]["note"]
assert "Mop-up-200" in reg2["src-eg-oco-2026"]["note"]
c2 = cities2["ceuta-es"]
r2 = next(o for o in c2["overrides"]
          if o["at_utc"] == "1918-05-06T23:00:00Z")
assert "Mop-up-200" in r2["note"]
print("mop-up-200 encode OK: 0 new rows; 0 certainty changes; +16 sources;"
      " 2 registry note appends; 1 city note append (ceuta-es 1918-05-06);"
      " cities %d; sources %d; overrides %d; chain Ceuta %d"
      % (len(cities2), len(reg2), n_over, chain_ceuta))

# Regenerate ATTRIBUTIONS.md (registry changed by +16 sources).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
