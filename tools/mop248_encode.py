#!/usr/bin/env python3
"""Mop-up-248 encoder (new-route legs: LLMC/MSU/UW/Amistad + SHD/AlbaNova/
French almanacs + Delpher alternatives + parent live-browser HathiTrust/
Delpher session, 2026-11-13).

Headlines (coordinator + 3 text-tier passes + 1 parent live-browser session
(9 min), all primary/PD/facts-only):
  - BOTH BRACKETS UNCHANGED: Dahomey +1 stays (1955-07, 1955-12];
    western Niger stays (1970-04, 1970-05]. 0 override rows.
  - Pass A (US holdings): LLMC access model + Stanford navigation path
    pinned; title coverage of JO Dahomey / JO AOF / JORN NOT verifiable
    from the text tier (discover.llmc.com 403, single attempt; full title
    list behind member login) -- subscriber check is the only LLMC route.
    MSU 7036 re-verified; ProQuest cross-check: filming is 23 reels,
    1955 included (gaps 1938-41, 1943-44, 1951-52), so Aug-Dec 1955
    should be on the final reel(s) if 7036 is that filming; reel map
    still needs an MSU ask. UW-Madison succeeding-title record verified
    (6 Dec 1958-15 Nov 1975, 6 ACRPP reels, OCLC on1452936427; LLMC sole
    online access) -- proving LLMC holds Dahomey gazettes. Amistad Le
    Temps du Niger confirmed as a title (June 2015 newsletter, verbatim)
    but extent/call number/May-1970 coverage unverified -- human email
    next; NAI Uppsala remains the stronger May-1970 route.
  - Pass B (French almanacs): THREE ROUTES CLOSED, ONE CONFIRMED. SHD
    does NOT hold the 1971 Ephemerides aeronautiques -- its own holdings
    record shows a lacuna Jan 1960-Dec 1974 covering 1971, REFUTING
    mop-246's premise ('1971 volume therefore exists within the run');
    BnF legal deposit is the only possible 1971 holder, cote unknown,
    live-browser only. Ephemerides Nautiques 1956 likely NOT a Dahomey
    witness (contemporary Journal of Navigation review, first page read
    verbatim: permanent part = interpolation/conversion tables,
    navigation tables, Brest tide tables -- no legal-times table).
    Annuaire statistique de l'AOF 1956 read verbatim in full -- no time
    chapter (confirms mop-244; no new registry note needed, it already
    records the full read). CONFIRMED: LIBRIS bib 3500760 -- AlbaNova
    Library holds Annuaire du Bureau des longitudes 1816-1982 (Astr MAG,
    so 1956 covered) with a second copy at Lund and a LIBRIS ILL order
    action -- but whether the 1956 Annuaire carries a world legal-times
    list at all is still unverified (successor lists French decrees
    only). BnF SRU policy-blocked in text tier; SUDOC SRU returns
    diagnostics only -- both stay live-browser legs.
  - Pass C (Delpher alternatives): no KB text read. Delpher SRU/OAI
    gated behind a KB legal-access grant (manuals only supplied by
    email, per KB dataset page verbatim); /nl/api 403; Internet Archive
    holds no Staatsblad volume for 1930-1940 (0 hits);
    officielebekendmakingen.nl 404s all four stb-YYYY-NNN.pdf probes
    (coverage from 1995, retro PDFs only to 1991); Google Books Data API
    429. REAL GAIN: HathiTrust via ISSN 0920-2064 (record 012466651,
    OCLC 5314812) precisely locates all four KBs in Cornell/UC scans
    (1932/83 coo.31924071514545, 1934/81 coo.31924071514974, 1937/383
    coo.31924071514933, 1938/380 coo.31924071514818), all rightsCode 'ic'
    (Limited, search-only). Lead-only secondary (horlogeparlante)
    corroborates the 1937/1938 spring dates and adds candidate fall
    dates (1937-10-03, 1938-10-02, both 02:00) -- still need KB
    verification; recorded lead-only in findings/summary, NOT registered
    as a source and NOT ingested.
  - PARENT LIVE BROWSER (9 min, task browser-task:906ed8f9-...): LEG 1
    HathiTrust COMPLETED, negative -- search-only items return ONLY
    frequency + page-scan numbers, never snippets, so no verbatim KB
    wording/dates/hours obtainable; 'zomertijd'/'Zomertijd' absent from
    the OCR index in all four volumes (controls prove search works:
    '83' 22 hits, '81' 28, '383' 5, '380' 3). Does NOT prove the KBs
    lack summer-time provisions (OCR tokenisation/wording may differ);
    fall-date leads still unverified. KB-number hit locations recorded
    for a future print/scan-on-demand request (1937 '383' seq #600-607;
    1938 '380' seq #647/#649). LEG 2 Delpher manual paging
    BLOCKED/IMPRACTICAL -- mop-247's MMKB10 range
    (001225001-001230004) resolves to 0-page 'Niet gevonden' objects
    (blank title, 'totaal 0 pagina', image-retrieval error); the mapping
    is WRONG as a usable mapping and a future run must re-derive a
    correct, page-bearing Delpher volume identifier from a fresh
    live-browser Delpher search.
  - MEMORY UPDATE (outside this run, recorded in MEMORY.md this window):
    the ANB Benin and NAI Uppsala archive enquiry emails were SENT
    2026-11-13 from Daniel's Gmail at his approval. The loop must NOT
    re-send either; replies take weeks. The Cadiz B.E. 78 enquiry is
    still unsent, awaiting his decision separately.

This run encodes:
  - 9 new registry sources (all holdings/access records; no data
    ingested): src_hathitrust_staatsblad_012466651,
    src_llmc_digital, src_stanford_govt_gazettes_guide,
    src_msu_jo_dahomey_7036, src_uw_madison_jo_dahomey_1958,
    src_amistad_le_temps_du_niger, src_kb_delpher_datasets,
    src_journal_of_navigation_en1956_review,
    src_google_books_staatsblad_1930. All verified absent before adding
    (mop-247's duplicate-key error not repeated).
  - 2 registry note addenda (no new keys): src_mop246_shd_ephemerides_
    aeronautiques (lacuna Jan 1960-Dec 1974 -- SHD holds NO 1971 volume;
    mop-246 premise refuted) and src_libris_annuaire_bdl (LIBRIS ILL
    order action confirmed; 1956 contents question still open).
  - 0 city rows (amsterdam-nl carries no 1932-1938 overrides; the
    Amsterdam DST rows live in the Europe/Amsterdam zone, untouched).
  - research_progress.json completed[] + lock clear; CHANGELOG 0.289.0;
    ATTRIBUTIONS.md regenerated; validate.py afterwards.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HIDDEN = os.path.join(os.path.dirname(DB), "hidden_files")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def dump_json(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)
        f.write("\n")


NEW_SOURCES = {
    "src_hathitrust_staatsblad_012466651": {
        "id": "src_hathitrust_staatsblad_012466651",
        "title": "HathiTrust — Staatsblad van het Koninkrijk der Nederlanden (record 012466651, ISSN 0920-2064, OCLC 5314812, LCCN 18004449)",
        "url": "https://catalog.hathitrust.org/Record/012466651",
        "license": "HathiTrust bibliographic metadata; scans in-copyright (Limited, search-only)",
        "attribution": "HathiTrust / Cornell University Library, University of California",
        "note": (
            "Mop-up-248 Pass C + parent live-browser session (2026-11-13): "
            "HathiTrust holds the Staatsblad serial (Cornell + UC scans, "
            "also Minnesota/Chicago/Ohio State). All four target KBs precisely "
            "located via the Bibliographic API (brief/issn/0920-2064.json): "
            "Stb. 1932 no. 83 in coo.31924071514545 (1932:no.1-135, 1076 page "
            "scans); Stb. 1934 no. 81 in coo.31924071514974 (1934:no.44-207, "
            "1176 scans); Stb. 1937 no. 383 in coo.31924071514933 "
            "(1937:no.1-408, 1532 scans); Stb. 1938 no. 380 in "
            "coo.31924071514818 (1938:no.140-940, 2248 scans). Every 1930s item "
            "is rightsCode 'ic' = Limited (search-only); no full-view item "
            "exists for any target year (full view runs through the 1920s at "
            "latest). PARENT LIVE BROWSER (9 min): 'Search in this text' on "
            "Limited items returns ONLY frequency + page-scan numbers, NEVER "
            "text snippets -- no verbatim KB wording/dates/hours obtainable "
            "from HathiTrust. 'zomertijd'/'Zomertijd'/'zomer' return 'No "
            "results found' in all four volumes, while controls prove search "
            "works ('Besluit' 297 results in 1932; 'tijd' 30; '83' 22 results; "
            "'81' 28; '383' 5 results: seq #600 (p. #6), #601 (p. #7), #606 "
            "(p. #12), #607 (p. #13), #1307; '380' 3 results: seq #647, #649, "
            "#1984 (p. #16)). This does NOT prove the KBs lack summer-time "
            "provisions (OCR tokenisation/wording may differ) and neither "
            "confirms nor refutes the unverified fall-date leads (3 Oct 1937, "
            "2 Oct 1938 at 02:00) or the spring dates/hours. The KB-number "
            "hit locations are the best available pointers for a future "
            "print/scan-on-demand request. Do NOT re-attempt HathiTrust "
            "snippet search -- the interface cannot return snippets."
        ),
    },
    "src_llmc_digital": {
        "id": "src_llmc_digital",
        "title": "LLMC Digital (Law Library Microform Consortium) — database homepage and access model",
        "url": "https://www.llmc.com/",
        "license": "Subscription database; Open Access subset free (discover.llmc.com)",
        "attribution": "LLMC (Law Library Microform Consortium)",
        "note": (
            "Mop-up-248 Pass A (2026-11-13): LLMC is a nonprofit library "
            "consortium, subscription/member database with a free Open Access "
            "subset (homepage, read verbatim: 'Access the Database — Login to "
            "our member portal or check out our Open Access collection'). "
            "Whether the colonial JO Dahomey, JO AOF, or JORN are in LLMC "
            "(subscribed or open-access) CANNOT be established from the text "
            "tier: the open-access portal discover.llmc.com returned HTTP 403 "
            "(single attempt, not retried) and the subscribed title list sits "
            "behind member login. The precise next step is a subscriber check "
            "(UW-Madison or Stanford access): Online Services > Browse "
            "Collections > Special Focus Collections > Foreign Official "
            "Gazettes (path per the Stanford guide, "
            "src_stanford_govt_gazettes_guide). LLMC demonstrably holds at "
            "least one Dahomey gazette title -- the succeeding title "
            "1958-1975 is confirmed in LLMC via UW-Madison "
            "(src_uw_madison_jo_dahomey_1958) -- so the check is worth doing. "
            "2025 relaunch on Veridian (May 2025); pre-2025 LLMC URLs are "
            "stale; discover.llmc.com is the current open-access entry point."
        ),
    },
    "src_stanford_govt_gazettes_guide": {
        "id": "src_stanford_govt_gazettes_guide",
        "title": "Stanford University Libraries guide — Government Gazettes: Colonial states and African societies (LLMC navigation path)",
        "url": "http://guides.library.stanford.edu/c.php?g=1006932&p=7662577",
        "license": "Stanford University Libraries guide; no licence asserted",
        "attribution": "Stanford University Libraries",
        "note": (
            "Mop-up-248 Pass A (2026-11-13, lead-only, search-result text): "
            "'LLMC Digital (Law Library Microform Consortium). Access to "
            "documents by subscription only (Stanford has a subscription.) "
            "Full text books, pamphlets, laws, law reports, official gazettes, "
            "government documents, includes African countries, selected British "
            "command papers, British Colonial Office annual reports, "
            "treaties...' 'For African government gazettes, see Online "
            "Services, Browse Collections, Special Focus Collections, then "
            "Foreign Official Gazettes.' Record: "
            "https://searchworks.stanford.edu/view/8336445. This is the exact "
            "navigation path a subscriber must follow to check JO Dahomey / "
            "JO AOF / JORN in LLMC."
        ),
    },
    "src_msu_jo_dahomey_7036": {
        "id": "src_msu_jo_dahomey_7036",
        "title": "Michigan State University Libraries — Africana Microform: Journal officiel du Dahomey, microfilm 7036 (1894–1955)",
        "url": "https://libguides.lib.msu.edu/c.php?g=711874&p=5065483",
        "license": "MSU Libraries LibGuide; no licence asserted",
        "attribution": "Michigan State University Libraries",
        "note": (
            "Mop-up-248 Pass A (2026-11-13): MSU LibGuide 'Africana Microform "
            "at MSU Libraries: Periodical Holdings' (read verbatim) lists JO "
            "Dahomey 1894-1955 on microfilm 7036 -- still the strongest "
            "physical lead for the 1955 reprint (Aug-Dec 1955 issues). NEW "
            "CROSS-CHECK: the ProQuest French & Francophone Studies Catalog "
            "('Other Serials Published in the Francophone World', yumpu copy, "
            "stale crawl 2025-11-27) lists the same filming as 23 reels: "
            "1894-1937 / 1942 / 1945-1950 / 1953-1955 incl. Supplements "
            "1953-1956 -- coverage matches MSU 7036 exactly, so 1955 IS on "
            "the filming if 7036 is that filming (probable, unproven), and "
            "the target is the final reel(s). GAPS disclosed by the ProQuest "
            "listing, invisible in the LibGuide's flat '(1894-1955)': "
            "1938-1941, 1943-1944, 1951-1952 absent. Still open: which reel "
            "holds Aug-Dec 1955, and whether MSU will scan/ILL it -- ask MSU "
            "Africana / ILL. HathiTrust title search for the colonial JO "
            "Dahomey is negative firsthand; no WorldCat holdings surfaced."
        ),
    },
    "src_uw_madison_jo_dahomey_1958": {
        "id": "src_uw_madison_jo_dahomey_1958",
        "title": "UW-Madison Libraries catalog — Journal officiel de la République du Dahomey, 6 Dec 1958–15 Nov 1975 (ACRPP microfilm, 6 reels)",
        "url": "https://search.library.wisc.edu/catalog/999543635602121",
        "license": "UW-Madison Libraries catalog record; no licence asserted",
        "attribution": "University of Wisconsin-Madison Libraries",
        "note": (
            "Mop-up-248 Pass A (2026-11-13): record verified firsthand "
            "(catalog + 'Online access' page). Succeeding Dahomey title, 6 "
            "Dec 1958-15 Nov 1975, as 6 reels of ACRPP microfilm (imprint: "
            "'Microfilm. Paris : A. C. R. P. P., 1969'), OCLC on1452936427 / "
            "on1114329150, with LLMC as the ONLY online access -- proving "
            "LLMC holds Dahomey gazettes. CORRECTION vs the mop-245 brief "
            "wording: 'ACRPP' is the microfilm PUBLISHER, not a project or "
            "programme acronym; it also appears as a holdings siglum in BnF "
            "SRU 930 fields. This title postdates the Dahomey +1 adoption "
            "bracket (1955-07, 1955-12] and cannot witness it; its value is "
            "the LLMC-coverage proof for the subscriber title check."
        ),
    },
    "src_amistad_le_temps_du_niger": {
        "id": "src_amistad_le_temps_du_niger",
        "title": "Amistad Research Center (Tulane) — Le Temps du Niger holding (June 2015 e-Amistad Reports newsletter)",
        "url": "http://archive.constantcontact.com/fs104/1101492877409/archive/1121118713848.html",
        "license": "Amistad Research Center newsletter; no licence asserted",
        "attribution": "Amistad Research Center, Tulane University",
        "note": (
            "Mop-up-248 Pass A (2026-11-13): June 2015 e-Amistad Reports "
            "newsletter (read verbatim) confirms Le Temps du Niger IS a title "
            "in the Amistad collection. Consult route pinned: find it in "
            "Tulane Library Search, then email "
            "reference@amistadresearchcenter.org (Tulane LibGuide 'News and "
            "Newspapers: Print Newspapers at Tulane' also read verbatim). NOT "
            "established: which years/issues Amistad holds, its call number, "
            "whether May 1970 issues are included, or any scan/copy service "
            "-- no Tulane catalog record surfaced in the text tier. Next step "
            "is a human email to Amistad asking extent, May-1970 coverage, "
            "and copy options; note Amistad's reduced reference capacity after "
            "the April 2025 IMLS grant cancellations and allow extra time. "
            "CAUTION: the newsletter's 'time span ... ranges from the 1960s "
            "to the 2000s' describes the newspaper collection as a whole, "
            "not Le Temps du Niger's extent -- do not cite it as the title's "
            "coverage. The NAI Uppsala run (Nos 1-3023, 1966-1973) remains "
            "the stronger May-1970 route -- and the NAI article-copy email "
            "was SENT 2026-11-13 at Daniel's approval; do NOT re-send."
        ),
    },
    "src_kb_delpher_datasets": {
        "id": "src_kb_delpher_datasets",
        "title": "Koninklijke Bibliotheek — Delpher datasets pages (SRU / OAI-PMH access terms)",
        "url": "https://www.kb.nl/en/research-find/datasets/delpher-newspapers",
        "license": "KB dataset documentation; no licence asserted",
        "attribution": "Koninklijke Bibliotheek (National Library of the Netherlands)",
        "note": (
            "Mop-up-248 Pass C (2026-11-13): Delpher SRU and OAI-PMH APIs "
            "are GATED, not public. Verbatim from the KB dataset page "
            "(crawled 2026-11-13 22:17 UTC): 'There are two APIs: a metadata "
            "harvest API on the basis of OAI-PMH, and a search API on the "
            "basis of SRU. Manuals for these APIs can be supplied once legal "
            "access has been granted via @email. Please note: users must have "
            "some experience of programming.' No public SRU endpoint URL is "
            "published on the KB dataset pages (listed datasets: Delpher "
            "newspapers, Delpher magazines, Delpher ANP radio bulletins, "
            "DBNL; no separate Delpher books dataset page found). Delpher "
            "holds ~320,000 digitised books per Bodleian E-resources, so the "
            "Staatsblad volumes sit in the books collection, but no public "
            "API route to them exists. Direct probe of "
            "https://www.delpher.nl/nl/api returns HTTP 403 in the text "
            "tier. The only Delpher API route is a HUMAN email to KB "
            "dataservices requesting legal access + the SRU/OAI-PMH manuals "
            "for the Delpher books collection, citing Staatsblad "
            "1932/1934/1937/1938. PARENT LIVE BROWSER (2026-11-13): mop-247's "
            "'1932 Staatsblad mapped to 13 objects "
            "(MMKB10:001225001-001230004)' is WRONG as a usable mapping -- "
            "those identifiers resolve to 0-page 'Niet gevonden' Delpher "
            "objects (blank title, 'Ga naar paginanummer (totaal 0 pagina)', "
            "image-retrieval error). A future run must re-derive a correct, "
            "page-bearing Delpher volume identifier from a fresh live-browser "
            "Delpher search before attempting manual paging by KB number."
        ),
    },
    "src_journal_of_navigation_en1956_review": {
        "id": "src_journal_of_navigation_en1956_review",
        "title": "Journal of Navigation — review of Éphémérides Nautiques 1956 (Bureau des longitudes, 1955, 473 pp.)",
        "url": "https://www.cambridge.org/core/journals/journal-of-navigation/article/abs/new-french-nautical-almanac-ephemerides-nautiques-1956-bureau-des-longitudes-1955-473-4-plates-8-105-in-gauthiervillars-paris-price-not-indicated/4B5D2A64CD21244A4864A71C0525ABDA",
        "license": "Cambridge University Press review (copyrighted); cited as a lead only, no text ingested",
        "attribution": "Journal of Navigation (Cambridge University Press)",
        "note": (
            "Mop-up-248 Pass B (2026-11-13): contemporary review, first page "
            "read verbatim. The Éphémérides Nautiques 1956 permanent part "
            "is described as interpolation/conversion tables, navigation "
            "tables and Brest tide tables -- NO legal-times table mentioned. "
            "Éphémérides Nautiques 1956 is therefore LIKELY NOT a Dahomey "
            "+1 witness; do not spend a print-read on it for the bracket "
            "unless the contents question is reopened. (Connaissance des "
            "temps 1956 is already closed: published September 1954.)"
        ),
    },
    "src_google_books_staatsblad_1930": {
        "id": "src_google_books_staatsblad_1930",
        "title": "Google Books — Staatsblad van het Koninkrijk der Nederlanden, 1930 volume (Nummers 1-129), id nGAXaT_B9CwC",
        "url": "https://play.google.com/store/books/details/Netherlands_Staatsblad_van_het_Koninkrijk_der_Nede?id=nGAXaT_B9CwC",
        "license": "Google Books scan; viewability undetermined",
        "attribution": "Google Books / Staatsdrukkerij en Uitgeverijbedrijf",
        "note": (
            "Mop-up-248 Pass C (2026-11-13, partial): Google Books DOES hold "
            "at least one interwar Staatsblad volume as an ebook -- the 1930 "
            "volume (Nummers 1-129), 1258 pp., Google Play id nGAXaT_B9CwC "
            "(search-index text verbatim). Viewability (full view vs snippet "
            "vs no preview) could not be determined from the Play page text "
            "in this tier. The 1930 volume is the ONLY Google Books hit that "
            "surfaces for repeated web searches targeting 1932, 1934, 1937 "
            "and 1938 (other hits: 1901 volume jsVCAAAAYAAJ, 1853 volume "
            "IXbVXs_xSMsC). Absence from web search is NOT proof of absence "
            "from Google Books. The Google Books Data API enumeration was "
            "rate-limited (HTTP 429 after 3 attempts, 2026-11-13) -- single "
            "re-probe only in a later pass, after the limit ages."
        ),
    },
}


def main():
    cities_path = os.path.join(DB, "data", "cities.json")
    reg_path = os.path.join(DB, "sources", "registry.json")
    prog_path = os.path.join(DB, "research_progress.json")

    cities_before = load_json(cities_path)
    n_before = len(cities_before)
    print("city keys before:", n_before)

    # --- 1. Registry: 9 new keys + 2 note addenda ---
    reg = load_json(reg_path)
    n_reg_before = len(reg)
    for key, entry in NEW_SOURCES.items():
        assert key not in reg, "duplicate registry key: %s" % key
        reg[key] = entry
    assert len(reg) == n_reg_before + len(NEW_SOURCES), "registry growth mismatch"
    print("registry: +%d new keys; total sources: %d"
          % (len(NEW_SOURCES), len(reg)))

    assert "src_mop246_shd_ephemerides_aeronautiques" in reg
    reg["src_mop246_shd_ephemerides_aeronautiques"]["note"] += (
        " [Mop-up-248 Pass B (2026-11-13): CORRECTION -- the SHD record "
        "itself refutes the mop-246 premise above ('A 1971 volume therefore "
        "exists within the run; SHD holds unbound fascicles spanning "
        "1947-1977'). The SHD holdings are 1937-1940 and 1942 ONLY, with a "
        "LACUNA from January 1960 to December 1974 that covers 1971 -- SHD "
        "holds NO 1971 volume (cote P 594; ISSN 1149-7327, run 1936-1972). "
        "Do NOT re-attempt SHD for the 1971 volume. The only known possible "
        "1971 holder is now the BnF legal-deposit copy, cote unknown -- a "
        "live-browser BnF catalogue leg. SHD consultation (moot for 1971): "
        "Salle de lecture Louis XIV, Chateau de Vincennes; free but "
        "mandatory reader registration; ALL documents reserved in advance "
        "via the website form (allow 8 days); remote reproduction only via "
        "the SHD site's dedicated forms or by post; delays 'peuvent "
        "atteindre 3 mois pour les demandes d'orientation et 4 mois pour les "
        "demandes de reproduction' on the French page vs 6 weeks / 12 weeks "
        "on the English page -- discrepancy noted, French page is current.]"
    )
    assert "src_libris_annuaire_bdl" in reg
    reg["src_libris_annuaire_bdl"]["note"] += (
        " [Mop-up-248 Pass B (2026-11-13): LIBRIS bib 3500760 re-verified; "
        "AlbaNova Library holdings 1816-1982 (Astr MAG, so 1956 covered); "
        "second copy at Lund University Library (Fysicum AS Annuaire). A "
        "LIBRIS 'Fjarrlana/bestall' ILL order action exists -- a human with "
        "a Swedish library account can order a chapter copy of the Annuaire "
        "1956 legal-times pages IF the contents check shows they exist. "
        "AlbaNova's own ILL terms for journals were NOT verified -- confirm "
        "before ordering. Whether the 1956 Annuaire carries a world "
        "legal-times list at all is STILL UNVERIFIED (its successor volume "
        "lists French decrees only); the live-browser Gallica read of the "
        "Annuaire 1956 table of contents is the check that settles it.]"
    )
    dump_json(reg_path, reg)
    print("registry: 2 note addenda applied")

    # --- 2. cities.json: no changes (0 rows); verify count unchanged ---
    cities = load_json(cities_path)
    assert len(cities) == n_before, "city count must not change"
    print("cities: 0 rows added; keys after:", len(cities))

    # --- 3. research_progress.json: complete mop-up-248, clear lock ---
    prog = load_json(prog_path)
    assert prog["current"] == "mop-up-248", prog["current"]
    prog["completed"].append({
        "id": "mop-up-248",
        "date": "2026-11-13",
        "summary": (
            "Mop-up-248 (new-route legs: LLMC/MSU/UW/Amistad + "
            "SHD/AlbaNova/French almanacs + Delpher alternatives) via "
            "coordinator + 3 text-tier passes + 1 parent live-browser "
            "session (9 min), all primary/PD/facts-only. 819 cities (+0), "
            "2032 sources (+9 holdings/access records, 0 data ingested), 0 "
            "override rows, validate 13/13, 0 merged-chain breaks. HEADLINE "
            "-- BOTH BRACKETS UNCHANGED: Dahomey (1955-07, 1955-12]; "
            "western Niger (1970-04, 1970-05]. Pass A: LLMC access model + "
            "Stanford navigation path pinned, but title coverage of JO "
            "Dahomey / JO AOF / JORN NOT verifiable in text tier "
            "(discover.llmc.com 403, single attempt; full title list behind "
            "member login) -- subscriber check is the only LLMC route. MSU "
            "7036 re-verified; ProQuest cross-check: filming is 23 reels, "
            "1955 included (gaps 1938-41, 1943-44, 1951-52), so Aug-Dec "
            "1955 should be on the final reel(s) if 7036 is that filming; "
            "reel map still needs an MSU ask. UW-Madison succeeding-title "
            "record verified (6 Dec 1958-15 Nov 1975, 6 ACRPP reels, OCLC "
            "on1452936427; LLMC sole online access) -- proving LLMC holds "
            "Dahomey gazettes. Amistad Le Temps du Niger confirmed as a "
            "title (June 2015 newsletter) but extent/call number/May-1970 "
            "coverage unverified -- human email next; NAI Uppsala remains "
            "the stronger May-1970 route. Pass B: THREE ROUTES CLOSED, ONE "
            "CONFIRMED. SHD does NOT hold the 1971 Ephemerides "
            "aeronautiques -- lacuna Jan 1960-Dec 1974 covers 1971, "
            "refuting mop-246's premise; BnF legal deposit is the only "
            "possible 1971 holder, cote unknown, live-browser only. "
            "Ephemerides Nautiques 1956 likely NOT a Dahomey witness "
            "(Journal of Navigation review: permanent part has no "
            "legal-times table). Annuaire statistique de l'AOF 1956 read "
            "verbatim in full -- no time chapter (confirms mop-244). "
            "CONFIRMED: LIBRIS bib 3500760 -- AlbaNova holds Annuaire du "
            "Bureau des longitudes 1816-1982 (Astr MAG, 1956 covered), "
            "second copy Lund, LIBRIS ILL order action -- but whether the "
            "1956 Annuaire carries a world legal-times list is unverified "
            "(successor lists French decrees only). BnF SRU policy-blocked "
            "in text tier; SUDOC SRU returns diagnostics only -- both stay "
            "live-browser legs. Pass C: no KB text read. Delpher SRU/OAI "
            "gated behind a KB legal-access grant; /nl/api 403; Internet "
            "Archive holds no Staatsblad 1930-1940; "
            "officielebekendmakingen.nl 404s all four KB PDFs (coverage "
            "from 1995); Google Books Data API 429. REAL GAIN: HathiTrust "
            "via ISSN 0920-2064 (record 012466651, OCLC 5314812) precisely "
            "locates all four KBs in Cornell/UC scans (1932/83 "
            "coo.31924071514545, 1934/81 coo.31924071514974, 1937/383 "
            "coo.31924071514933, 1938/380 coo.31924071514818), all "
            "rightsCode 'ic'. Lead-only horlogeparlante corroborates the "
            "1937/1938 spring dates and adds candidate fall dates "
            "(1937-10-03, 1938-10-02, 02:00) -- unverified, NOT ingested. "
            "PARENT LIVE BROWSER (9 min): HathiTrust search-only items "
            "return ONLY frequency + page-scan numbers, never snippets -- "
            "no verbatim KB text obtainable; 'zomertijd' absent from the "
            "OCR index in all four volumes (controls prove search works); "
            "KB-number hit locations recorded (1937 '383' seq #600-607; "
            "1938 '380' seq #647/#649). Delpher manual paging "
            "BLOCKED/IMPRACTICAL: mop-247's MMKB10 range resolves to "
            "0-page 'Niet gevonden' objects -- the mapping is WRONG; a "
            "future run must re-derive a correct page-bearing Delpher "
            "volume identifier. MEMORY UPDATE this window: ANB Benin and "
            "NAI Uppsala enquiry emails were SENT 2026-11-13 at Daniel's "
            "approval -- do NOT re-send; replies take weeks. Next legs are "
            "human/subscriber: LLMC subscriber check, MSU reel ask, "
            "Amistad email, KB legal-access email, LIBRIS ILL, Gallica "
            "Annuaire 1956 contents read, BnF print cotes, Delpher volume "
            "re-derivation. Do NOT re-spend text-tier attempts on: Delpher "
            "website search, Delpher /nl/api, IA Staatsblad searches, "
            "officielebekendmakingen.nl 1930s PDFs, Google Books API until "
            "the 429 ages, BnF SRU in text tier, SUDOC SRU, SHD for the "
            "1971 Ephemerides aeronautiques."
        ),
    })
    prog["current"] = None
    prog["current_started_at"] = None
    prog["updated"] = "2026-11-13"
    dump_json(prog_path, prog)
    print("progress: mop-up-248 completed, lock cleared")

    # --- 4. CHANGELOG 0.289.0 at top ---
    cl_path = os.path.join(DB, "CHANGELOG.md")
    with open(cl_path, encoding="utf-8") as f:
        old = f.read()
    entry = (
        "## [0.289.0] - 2026-11-13\n\n"
        "Mop-up-248 (new-route legs: LLMC/MSU/UW/Amistad + SHD/AlbaNova/French "
        "almanacs + Delpher alternatives) via coordinator + 3 text-tier passes + "
        "1 parent live-browser session (9 min), all primary/PD/facts-only. 819 "
        "cities (+0), 2032 sources (+9), 0 override rows, validate 13/13, 0 "
        "merged-chain breaks. HEADLINE — BOTH BRACKETS UNCHANGED: Dahomey "
        "(1955-07, 1955-12]; western Niger (1970-04, 1970-05]. Pass A (US "
        "holdings): LLMC access model + Stanford navigation path pinned, but "
        "title coverage of JO Dahomey / JO AOF / JORN NOT verifiable in the text "
        "tier (discover.llmc.com 403, single attempt; full title list behind "
        "member login) — subscriber check is the only LLMC route. MSU microfilm "
        "7036 re-verified; ProQuest cross-check: the filming is 23 reels, 1955 "
        "included (gaps 1938–41, 1943–44, 1951–52), so Aug–Dec 1955 should be on "
        "the final reel(s) if 7036 is that filming; the reel-to-year map still "
        "needs an MSU ask. UW-Madison succeeding-title record verified (6 Dec "
        "1958–15 Nov 1975, 6 ACRPP reels, OCLC on1452936427; LLMC sole online "
        "access) — proving LLMC holds Dahomey gazettes. CORRECTION: ACRPP is the "
        "microfilm publisher (Paris, 1969), not a programme acronym. Amistad Le "
        "Temps du Niger confirmed as a title (June 2015 newsletter, verbatim) but "
        "extent/call number/May-1970 coverage unverified — human email next "
        "(reference@amistadresearchcenter.org; reduced capacity after the April "
        "2025 IMLS grant cancellations); NAI Uppsala remains the stronger May-1970 "
        "route. Pass B (French almanacs): THREE ROUTES CLOSED, ONE CONFIRMED. SHD "
        "does NOT hold the 1971 Éphémérides aéronautiques — its own holdings "
        "record shows a lacuna Jan 1960–Dec 1974 covering 1971, REFUTING mop-246's "
        "premise; BnF legal deposit is the only possible 1971 holder, cote unknown, "
        "live-browser only. Éphémérides Nautiques 1956 likely NOT a Dahomey witness "
        "(contemporary Journal of Navigation review, first page read verbatim: "
        "permanent part = interpolation/conversion tables, navigation tables, Brest "
        "tide tables — no legal-times table). Annuaire statistique de l'AOF 1956 "
        "read verbatim in full — no time chapter (confirms mop-244). CONFIRMED: "
        "LIBRIS bib 3500760 — AlbaNova Library holds Annuaire du Bureau des "
        "longitudes 1816–1982 (Astr MAG, 1956 covered) with a second copy at Lund "
        "and a LIBRIS ILL order action — but whether the 1956 Annuaire carries a "
        "world legal-times list at all is still unverified (successor lists French "
        "decrees only). BnF SRU policy-blocked in text tier; SUDOC SRU returns "
        "diagnostics only — both stay live-browser legs. Pass C (Delpher "
        "alternatives): no KB text read. Delpher SRU/OAI gated behind a KB "
        "legal-access grant (manuals only supplied by email, per KB dataset page "
        "verbatim); /nl/api 403; Internet Archive holds no Staatsblad volume for "
        "1930–1940 (0 hits); officielebekendmakingen.nl 404s all four "
        "stb-YYYY-NNN.pdf probes (coverage from 1995, retro PDFs only to 1991); "
        "Google Books Data API 429. REAL GAIN: HathiTrust via ISSN 0920-2064 "
        "(record 012466651, OCLC 5314812) precisely locates all four KBs in "
        "Cornell/UC scans (1932/83 coo.31924071514545, 1934/81 coo.31924071514974, "
        "1937/383 coo.31924071514933, 1938/380 coo.31924071514818), all rightsCode "
        "'ic' (Limited, search-only). Lead-only secondary (horlogeparlante) "
        "corroborates the 1937/1938 spring dates and adds candidate fall dates "
        "(1937-10-03, 1938-10-02, both 02:00) — still need KB verification, NOT "
        "ingested. PARENT LIVE BROWSER (9 min): HathiTrust search-only items return "
        "ONLY frequency + page-scan numbers, never snippets — no verbatim KB text "
        "obtainable; 'zomertijd' absent from the OCR index in all four volumes "
        "(controls prove search works: '83' 22 hits, '81' 28, '383' 5, '380' 3); "
        "KB-number hit locations recorded (1937 '383' seq #600–607; 1938 '380' seq "
        "#647/#649) for a future print/scan-on-demand request. Delpher manual "
        "paging BLOCKED/IMPRACTICAL: mop-247's MMKB10 range (001225001–001230004) "
        "resolves to 0-page 'Niet gevonden' objects — the mapping is WRONG; a "
        "future run must re-derive a correct page-bearing Delpher volume identifier "
        "from a fresh live-browser Delpher search. MEMORY UPDATE this window: the "
        "ANB Benin and NAI Uppsala archive enquiry emails were SENT 2026-11-13 at "
        "Daniel's approval — do NOT re-send; replies take weeks. Next legs are "
        "human/subscriber: LLMC subscriber check, MSU reel ask, Amistad email, KB "
        "legal-access email, LIBRIS ILL, Gallica Annuaire 1956 contents read, BnF "
        "print cotes, Delpher volume re-derivation. Do NOT re-spend text-tier "
        "attempts on: Delpher website search, Delpher /nl/api, IA Staatsblad "
        "searches, officielebekendmakingen.nl 1930s PDFs, Google Books API until the "
        "429 ages, BnF SRU in text tier, SUDOC SRU, SHD for the 1971 Éphémérides "
        "aéronautiques. Findings: hidden_files/mop248-A-findings.json, "
        "mop248-B-findings.json, mop248-C-findings.json, mop248-summary.json, "
        "mop248-browser-legs.json; encoder: tools/mop248_encode.py.\n\n"
    )
    assert old.startswith("## [0.288.0]"), "unexpected CHANGELOG head"
    with open(cl_path, "w", encoding="utf-8") as f:
        f.write(entry + old)
    print("CHANGELOG 0.289.0 written at top")

    # --- 5. Regenerate ATTRIBUTIONS.md from the registry ---
    sys.path.insert(0, os.path.join(DB, "tools"))
    import compile_tzdata
    compile_tzdata.regenerate_attributions(DB)
    print("ATTRIBUTIONS.md regenerated")


if __name__ == "__main__":
    main()
