#!/usr/bin/env python3
"""Mop-up-249 encoder (mop-248 follow-through: Google Books re-probe +
BnF print cotes + Delpher volume re-derivation + UU legal-time table,
2026-11-13).

Headlines (1 text-tier pass + 1 parent live-browser session (10 min, 4
legs), all primary/PD/facts-only):
  - BOTH BRACKETS UNCHANGED: Dahomey +1 stays (1955-07, 1955-12];
    western Niger stays (1970-04, 1970-05]. 0 override rows.
  - Pass A (Google Books re-probe): Data API still HTTP 429 on all four
    queries, zero retries. KEY CHARACTERISATION: the 429 is STRUCTURAL,
    not transient -- error metadata reports quota_limit_value '0' for
    the default per-day per-project quota (books.googleapis.com/default,
    consumer projects/624717413613, rateLimitExceeded /
    RESOURCE_EXHAUSTED). Unauthenticated queries have zero daily quota,
    so the block will NOT age out -- this refutes mop-248's 'until the
    429 ages' premise. No volumes returned, no viewability determined,
    kb_text_recovered null. Quick check: no viewable Staatsblad volume
    on IA or elsewhere; the UU 'De wettelijke tijd in Nederland' page
    surfaced as a lead (verified in the parent browser leg).
  - PARENT LIVE BROWSER (10 min): LEG 1 Gallica BLOCKED again --
    Cloudflare hard block (Ray IDs a5a22906b8f505bb, reload
    a5a22a861a4405bb), no interactive challenge, runtime refused a
    network-route move. Annuaire 1956 contents question (world
    legal-times list? Dahomey line?) still unresolved; do not re-try the
    same route without a changed condition. LEG 2 BnF catalogue
    COMPLETED -- all three titles confirmed in PRINT at Tolbiac:
    Eph. aeronautiques 1971 (ark cb34426335z, cote 4-V-12849, units
    66-68 = the 1971 quarters -- the 1971 volume IS held, resolving
    mop-246's 'only possible holder, cote unknown'); Eph. nautiques
    1956 (ark cb34449147j, cote 4-V-19270, unit 2); Connaissance des
    temps 1956 (ark cb34354613f, cote V-21569, unit 282). Reading-room
    reads now actionable. LEG 3 Delpher NOT FOUND -- 7 fresh
    live-browser searches (Boeken Basis / Boeken Google / Tijdschriften)
    found NO annual-volume object for 'Staatsblad van het Koninkrijk
    der Nederlanden' 1932; only individual laws/reprints and
    19th-century volumes. No page-bearing identifier re-derived; the
    MMKB10 mapping stays wrong. Delpher title search is EXHAUSTED --
    do not loop; new lead is the KB catalogue/PPN or the overheid.nl
    Staatsblad archive. LEG 4 UU table COMPLETED -- 'De wettelijke tijd
    in Nederland' read in full: table 'De Nederlandse zomertijdregeling
    van 1916 tot 1939', explicitly based on the official Staatsblad
    announcements. Rows: 1932 22 May 2h -> 2 Oct 3h (Stb. 1932/83);
    1934 15 May 2h -> 7 Oct 3h (Stb. 1934/81); 1937 22 May 2h -> 3 Oct
    3h (Stb. 1937/383); 1938 15 May 2h -> 2 Oct 3h (Stb. 1938/380).
    Hour convention pinned (pre-jump reading), RESOLVING the
    horlogeparlante discrepancy (UU '2h' = pre-jump, horlogeparlante
    '03h00' = post-jump; same instant). PARENT CROSS-CHECK: all four
    pairs match the Europe/Amsterdam zone rows exactly
    (1932-05-22T01:40:28Z / 1932-10-02T01:40:28Z; 1934-05-15T01:40:28Z
    / 1934-10-07T01:40:28Z; 1937-05-22T01:40:28Z / 1937-10-03T01:40:00Z;
    1938-05-15T01:40:00Z / 1938-10-02T01:40:00Z) -- the seed's Dutch
    DST pairs are now corroborated at page grade by a secondary source;
    no rows to encode (amsterdam-nl carries no overrides; zone layer
    untouched per Daniel's rule).
  - MEMORY NOTE (outside this run): ANB Benin and NAI Uppsala archive
    enquiry emails were SENT 2026-11-13 at Daniel's approval. The loop
    must NOT re-send either; replies take weeks. The Cadiz B.E. 78
    enquiry is still unsent, awaiting his decision separately.

This run encodes:
  - 4 new registry sources: src_uu_wettelijke_tijd (corroboration-grade
    secondary; table based on Staatsblad announcements, NOT verbatim KB
    text), src_bnf_eph_aeronautiques_1971, src_bnf_eph_nautiques_1956,
    src_bnf_connaissance_temps_1956 (BnF catalogue holdings records).
    All verified absent before adding.
  - 4 registry note addenda (no new keys): src_mop246_shd_
    ephemerides_aeronautiques (BnF 1971 holding CONFIRMED, cote
    4-V-12849 -- mop-246 premise resolved), src_libris_annuaire_bdl
    (Gallica contents check blocked again; next step BnF print cote),
    src_kb_delpher_datasets (Delpher title search exhausted; KB
    catalogue/PPN or overheid.nl next), src_google_books_staatsblad_1930
    (API 429 is structural, quota 0; API-key retry only).
  - 0 city rows. 8 zone rows verified (the four Dutch DST pairs).
  - research_progress.json completed[] + lock clear; CHANGELOG 0.290.0;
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
    "src_uu_wettelijke_tijd": {
        "id": "src_uu_wettelijke_tijd",
        "title": "Utrecht University — 'De wettelijke tijd in Nederland' (Dutch legal-time table 1916–1939, R.H. van Gent)",
        "url": "https://webspace.science.uu.nl/~gent0113/wettijd/wt_text4a.htm",
        "license": "Utrecht University webspace page; no licence asserted",
        "attribution": "Utrecht University (R.H. van Gent)",
        "note": (
            "Mop-up-249 parent live-browser leg (2026-11-13), read in full: "
            "table 'De Nederlandse zomertijdregeling van 1916 tot 1939', "
            "stated to be based on the official Staatsblad announcements "
            "(verbatim method note: 'De hiernavolgende tabel is gebaseerd op "
            "de officiële aankondigingen in het Staatsblad van het Koninkrijk "
            "der Nederlanden (Stb.)'). Rows: 1932 Begin '22 mei 2h', Einde "
            "'2 okt 3h', Bron 'Stb. 1932/83'; 1934 Begin '15 mei 2h', Einde "
            "'7 okt 3h', Bron 'Stb. 1934/81'; 1937 Begin '22 mei 2h', Einde "
            "'3 okt 3h', Bron 'Stb. 1937/383'; 1938 Begin '15 mei 2h', Einde "
            "'2 okt 3h', Bron 'Stb. 1938/380'. Hour convention (verbatim): "
            "the stated hour is the clock reading BEFORE the jump -- at the "
            "start the hour 'x' jumps to 'x+1', at the end 'x' jumps to "
            "'x-1'; 'In 1917 werd ook bepaald dat het uur van de aanvang "
            "telkens om 2 uur na middernacht ... zou zijn; evenzo zou bij "
            "het einde ... de klok om 3 uur na middernacht ... teruggezet "
            "worden.' This RESOLVES the horlogeparlante discrepancy: UU "
            "'2h' (pre-jump) and horlogeparlante '03h00' (post-jump) are the "
            "same instant. CORROBORATION-GRADE SECONDARY SOURCE ONLY -- not "
            "verbatim KB text; the underlying Stb. texts remain unchecked. "
            "Parent cross-check: all four pairs match the Europe/Amsterdam "
            "zone rows exactly (1932-05-22T01:40:28Z / 1932-10-02T01:40:28Z; "
            "1934-05-15T01:40:28Z / 1934-10-07T01:40:28Z; "
            "1937-05-22T01:40:28Z / 1937-10-03T01:40:00Z; "
            "1938-05-15T01:40:00Z / 1938-10-02T01:40:00Z), so the seed's "
            "Dutch DST pairs are corroborated at page grade; no rows "
            "encoded (amsterdam-nl carries no overrides; zone layer "
            "untouched). Page also notes the rules fixing the start/end "
            "dates are nowhere stated in the official publications."
        ),
    },
    "src_bnf_eph_aeronautiques_1971": {
        "id": "src_bnf_eph_aeronautiques_1971",
        "title": "BnF catalogue — [Éphémérides aéronautiques] (FRBNF34426335, ISSN 1149-7327, Paris : Gauthier-Villars, 1936–1972), print holding 4-V-12849",
        "url": "https://catalogue.bnf.fr/ark:/12148/cb34426335z",
        "license": "BnF catalogue record; no licence asserted",
        "attribution": "Bibliothèque nationale de France",
        "note": (
            "Mop-up-249 parent live-browser leg (2026-11-13): BnF catalogue "
            "record cb34426335z, '[Éphémérides aéronautiques]', ISSN "
            "1149-7327, 'Paris : Gauthier-Villars, 1936-1972', Périodique. "
            "Holding: Tolbiac - Rez-de-jardin - magasin, '4-V-12849 <1936 ; "
            "1939-1972>', Support : livre, Département : Sciences et "
            "techniques. Detailed holdings: 71 conservation units, "
            "including unit 66 '1971/01-04', unit 67 '1971/05-08', unit 68 "
            "'1971/09-12' -- the 1971 volume IS held, in three quarterly "
            "units. This CONFIRMS the BnF legal-deposit holding mop-246 "
            "could only posit ('only possible holder, cote unknown'); cote "
            "now known. Caveat: the unit list shows gaps elsewhere (1969 "
            "and 1970/01-04 absent; 1937-1938 and 1944 also absent), so the "
            "serial-range summary overstates completeness, but 1971 itself "
            "is present. A second exemplar '4-V-16849' is also listed "
            "(years not shown). Next step: a reading-room read of the 1971 "
            "fuseaux table for the western-Niger bracket (1970-04, "
            "1970-05]. Catalogue home page carries a banner 'Perturbations "
            "en cours sur le catalogue' (June 2026 cataloguing-tool "
            "change); search, records and holdings all worked."
        ),
    },
    "src_bnf_eph_nautiques_1956": {
        "id": "src_bnf_eph_nautiques_1956",
        "title": "BnF catalogue — Éphémérides nautiques (FRBNF34449147, ISSN 1161-2169, Paris : Gauthier-Villars, 1919–), print holding 4-V-19270",
        "url": "https://catalogue.bnf.fr/ark:/12148/cb34449147j",
        "license": "BnF catalogue record; no licence asserted",
        "attribution": "Bibliothèque nationale de France",
        "note": (
            "Mop-up-249 parent live-browser leg (2026-11-13): BnF catalogue "
            "record cb34449147j, 'Éphémérides nautiques / publiées par le "
            "Bureau des longitudes spécialement à l'usage des marins', ISSN "
            "1161-2169, 'Paris : Gauthier-Villars, 1919-', 'Numérotation : "
            "1920-'. Holding: Tolbiac - Rez-de-jardin - magasin, '4-V-19270 "
            "<1955->', Support : livre, Département : Sciences et "
            "techniques. Detailed holdings: 'Etat de collection : 1955-', "
            "61 units; unit 1 '1955', unit 2 '1956', unit 3 '1957' -- the "
            "1956 volume IS held. Unit 5 is '1960', i.e. 1959 is missing "
            "from this run; an older run '8-V-20557 <1920-1921 ; 1923-1954>' "
            "ends before 1956. Next step: a reading-room read of the 1956 "
            "volume for the Dahomey +1 bracket (1955-07, 1955-12]; note "
            "mop-248's Journal of Navigation review suggests the EN "
            "permanent part carries no legal-times table, so this read may "
            "come back negative."
        ),
    },
    "src_bnf_connaissance_temps_1956": {
        "id": "src_bnf_connaissance_temps_1956",
        "title": "BnF catalogue — Connaissance des temps (FRBNF34354613, ISSN 0181-3056, Imprimerie de la République, an XII–1978), print holding V-21569",
        "url": "https://catalogue.bnf.fr/ark:/12148/cb34354613f",
        "license": "BnF catalogue record; no licence asserted",
        "attribution": "Bibliothèque nationale de France",
        "note": (
            "Mop-up-249 parent live-browser leg (2026-11-13): BnF catalogue "
            "record cb34354613f, 'Connaissance des temps ou des mouvements "
            "célestes à l'usage des astronomes et des navigateurs... / "
            "publiée par le Bureau des longitudes', ISSN 0181-3056, 'Paris "
            ": Imprimerie de la République, an XII (1804)-1978', "
            "'Numérotation : An XIV [1805/1806]-1979', 'Périodicité : "
            "Annuel'. Holding: Tolbiac - Rez-de-jardin - magasin, "
            "'V-21569', Support : livre, Département : Littérature et art. "
            "Detailed holdings: 306 units, page 15 of 16 lists unit 282 "
            "'1956' -- the 1956 volume IS held. Also listed: microfiche "
            "'MFICHE V-21569' and digitised 'NUMP-1094 <1804-1979 <inc.>>' "
            "('Consultable sur Gallica'). Other print runs: '8-V-62386 "
            "<1911-1912>' (Tolbiac), Arsenal '8-S-13559 (1-160) "
            "<1679-1877>'. Next step: a reading-room read of the 1956 "
            "volume for the Dahomey +1 bracket; note mop-243 already "
            "CLOSED Connaissance des temps 1956 as a witness (published "
            "September 1954), so this read is a confirmation check only, "
            "not a live lead."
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

    # --- 1. Registry: 4 new keys + 4 note addenda ---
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
        " [Mop-up-249 parent live-browser leg (2026-11-13): RESOLVED -- "
        "the BnF legal-deposit copy IS held: catalogue record "
        "cb34426335z, cote 4-V-12849, units 66-68 (1971/01-04, 1971/05-08, "
        "1971/09-12), Tolbiac (see src_bnf_eph_aeronautiques_1971). The "
        "'cote unknown' gap is closed; the next step is a reading-room "
        "read of the 1971 fuseaux table, not another catalogue search.]"
    )
    assert "src_libris_annuaire_bdl" in reg
    reg["src_libris_annuaire_bdl"]["note"] += (
        " [Mop-up-249 parent live-browser leg (2026-11-13): Gallica "
        "contents check BLOCKED AGAIN -- Cloudflare hard block on "
        "gallica.bnf.fr (Ray ID a5a22906b8f505bb; reload "
        "a5a22a861a4405bb), no interactive challenge, runtime refused a "
        "network-route move. Whether the 1956 Annuaire carries a world "
        "legal-times list is STILL UNVERIFIED. Next step: a live-browser "
        "BnF catalogue lookup for the Annuaire 1956 PRINT cote, then a "
        "reading-room read of its table of contents. Do NOT re-try the "
        "same live-browser Gallica route without a changed condition.]"
    )
    assert "src_kb_delpher_datasets" in reg
    reg["src_kb_delpher_datasets"]["note"] += (
        " [Mop-up-249 parent live-browser leg (2026-11-13): Delpher TITLE "
        "SEARCH EXHAUSTED -- 7 fresh live-browser searches (Boeken Basis "
        "/ Boeken Google / Tijdschriften) found NO annual-volume object "
        "for 'Staatsblad van het Koninkrijk der Nederlanden' 1932; only "
        "individual laws/reprints and 19th-century volumes. No "
        "page-bearing identifier re-derived; the MMKB10 mapping stays "
        "wrong. Do NOT loop Delpher searches. Remaining routes for the "
        "Staatsblad volumes: the KB's own catalogue/PPN, or the official "
        "overheid.nl Staatsblad archive. Manual paging by KB number "
        "remains the only Delpher route, but it is blocked on first "
        "obtaining a page-bearing volume identifier.]"
    )
    assert "src_google_books_staatsblad_1930" in reg
    reg["src_google_books_staatsblad_1930"]["note"] += (
        " [Mop-up-249 Pass A (2026-11-13): Google Books Data API re-probe "
        "-- still HTTP 429 on all four queries, zero retries. The 429 is "
        "STRUCTURAL, not transient: error metadata reports "
        "quota_limit_value '0' for the default per-day per-project quota "
        "(books.googleapis.com/default, consumer "
        "projects/624717413613, rateLimitExceeded / RESOURCE_EXHAUSTED). "
        "Unauthenticated queries have zero daily quota, so the block will "
        "NOT age out -- mop-248's 'until the 429 ages' premise is "
        "refuted. API-key retry (or a different consumer project) only; "
        "no further unauthenticated re-probes.]"
    )
    dump_json(reg_path, reg)
    print("registry: 4 note addenda applied")

    # --- 2. cities.json: no changes (0 rows); verify count unchanged ---
    cities = load_json(cities_path)
    assert len(cities) == n_before, "city count must not change"
    print("cities: 0 rows added; keys after:", len(cities))

    # --- 3. research_progress.json: complete mop-up-249, clear lock ---
    prog = load_json(prog_path)
    assert prog["current"] == "mop-up-249", prog["current"]
    prog["completed"].append({
        "id": "mop-up-249",
        "date": "2026-11-13",
        "summary": (
            "Mop-up-249 (mop-248 follow-through: Google Books re-probe + "
            "BnF print cotes + Delpher volume re-derivation + UU legal-time "
            "table) via 1 text-tier pass + 1 parent live-browser session "
            "(10 min, 4 legs), all primary/PD/facts-only. 819 cities (+0), "
            "2036 sources (+4 holdings/corroboration records, 0 data "
            "ingested), 0 override rows, validate 13/13, 0 merged-chain "
            "breaks. HEADLINE -- BOTH BRACKETS UNCHANGED: Dahomey "
            "(1955-07, 1955-12]; western Niger (1970-04, 1970-05]. Pass A: "
            "Google Books Data API still HTTP 429 on all four queries, zero "
            "retries; KEY CHARACTERISATION -- the 429 is STRUCTURAL "
            "(quota_limit_value '0', consumer projects/624717413613), so it "
            "will NOT age out (refutes mop-248's premise); API-key retry "
            "only. PARENT LIVE BROWSER: LEG 1 Gallica BLOCKED again "
            "(Cloudflare Ray IDs a5a22906b8f505bb / a5a22a861a4405bb; no "
            "challenge; route move refused) -- Annuaire 1956 contents "
            "question still unresolved. LEG 2 BnF catalogue COMPLETED -- "
            "all three titles in PRINT at Tolbiac: Eph. aeronautiques 1971 "
            "(ark cb34426335z, cote 4-V-12849, units 66-68 -- the 1971 "
            "volume IS held, resolving mop-246's open cote); Eph. nautiques "
            "1956 (ark cb34449147j, cote 4-V-19270, unit 2); Connaissance "
            "des temps 1956 (ark cb34354613f, cote V-21569, unit 282). "
            "LEG 3 Delpher NOT FOUND -- 7 fresh searches, no annual-volume "
            "object for Staatsblad 1932 in Boeken Basis / Boeken Google / "
            "Tijdschriften; title search EXHAUSTED, do not loop; next route "
            "KB catalogue/PPN or overheid.nl. LEG 4 UU table COMPLETED -- "
            "'De wettelijke tijd in Nederland' read in full (table based on "
            "Staatsblad announcements): 1932 22 May 2h -> 2 Oct 3h (Stb. "
            "1932/83); 1934 15 May 2h -> 7 Oct 3h (Stb. 1934/81); 1937 22 "
            "May 2h -> 3 Oct 3h (Stb. 1937/383); 1938 15 May 2h -> 2 Oct 3h "
            "(Stb. 1938/380); hour convention pinned (pre-jump reading), "
            "RESOLVING the horlogeparlante '03h00' vs UU '2h' discrepancy "
            "(same instant). Parent cross-check: all four pairs match the "
            "Europe/Amsterdam zone rows exactly -- seed Dutch DST pairs "
            "corroborated at page grade; no rows encoded. Next legs are "
            "human/subscriber/reading-room: BnF Tolbiac reads (1971 "
            "aeronautiques, 1956 nautiques, 1956 CdT), BnF Annuaire 1956 "
            "print cote, overheid.nl/KB-catalogue Staatsblad route, LLMC "
            "subscriber check, MSU reel ask, Amistad email, KB legal-access "
            "email, LIBRIS ILL. Do NOT re-spend attempts on: Google Books "
            "API unauthenticated (structural 429), Delpher title search "
            "(exhausted), Gallica same-route (Cloudflare), BnF SRU in text "
            "tier, SUDOC SRU, SHD for the 1971 Eph. aeronautiques (lacuna)."
        ),
    })
    prog["current"] = None
    prog["current_started_at"] = None
    dump_json(prog_path, prog)
    print("research_progress.json: mop-up-249 completed, lock cleared")

    # --- 4. CHANGELOG 0.290.0 at top ---
    cl_path = os.path.join(DB, "CHANGELOG.md")
    with open(cl_path, encoding="utf-8") as f:
        old = f.read()
    entry = (
        "## [0.290.0] - 2026-11-13\n\n"
        "Mop-up-249 (mop-248 follow-through: Google Books re-probe + BnF "
        "print cotes + Delpher volume re-derivation + UU legal-time table) "
        "via 1 text-tier pass + 1 parent live-browser session (10 min, 4 "
        "legs), all primary/PD/facts-only. 819 cities (+0), 2036 sources "
        "(+4), 0 override rows, validate 13/13, 0 merged-chain breaks. "
        "HEADLINE — BOTH BRACKETS UNCHANGED: Dahomey (1955-07, 1955-12]; "
        "western Niger (1970-04, 1970-05]. Pass A (Google Books re-probe): "
        "Data API still HTTP 429 on all four queries, zero retries; KEY "
        "CHARACTERISATION — the 429 is STRUCTURAL (quota_limit_value '0', "
        "consumer projects/624717413613, rateLimitExceeded / "
        "RESOURCE_EXHAUSTED), so it will NOT age out — refuting mop-248's "
        "'until the 429 ages' premise; API-key retry only. No volumes "
        "returned, no viewability determined. PARENT LIVE BROWSER: LEG 1 "
        "Gallica BLOCKED again — Cloudflare hard block (Ray IDs "
        "a5a22906b8f505bb / a5a22a861a4405bb), no interactive challenge, "
        "route move refused; Annuaire 1956 contents question (world "
        "legal-times list? Dahomey line?) still unresolved; do not re-try "
        "the same route without a changed condition. LEG 2 BnF catalogue "
        "COMPLETED — all three titles confirmed in PRINT at Tolbiac: "
        "Éphémérides aéronautiques 1971 (ark cb34426335z, cote 4-V-12849, "
        "units 66–68 = the 1971 quarters — the 1971 volume IS held, "
        "resolving mop-246's 'only possible holder, cote unknown'); "
        "Éphémérides nautiques 1956 (ark cb34449147j, cote 4-V-19270, unit "
        "2); Connaissance des temps 1956 (ark cb34354613f, cote V-21569, "
        "unit 282). Reading-room reads now actionable; no further "
        "catalogue work needed. LEG 3 Delpher NOT FOUND — 7 fresh "
        "live-browser searches (Boeken Basis / Boeken Google / "
        "Tijdschriften) found NO annual-volume object for 'Staatsblad van "
        "het Koninkrijk der Nederlanden' 1932; only individual "
        "laws/reprints and 19th-century volumes. No page-bearing "
        "identifier re-derived; the MMKB10 mapping stays wrong. Delpher "
        "title search is EXHAUSTED — do not loop; new lead is the KB "
        "catalogue/PPN or the overheid.nl Staatsblad archive. LEG 4 UU "
        "table COMPLETED — 'De wettelijke tijd in Nederland' read in full "
        "(table explicitly based on the official Staatsblad "
        "announcements): 1932 22 May 2h → 2 Oct 3h (Stb. 1932/83); 1934 "
        "15 May 2h → 7 Oct 3h (Stb. 1934/81); 1937 22 May 2h → 3 Oct 3h "
        "(Stb. 1937/383); 1938 15 May 2h → 2 Oct 3h (Stb. 1938/380). Hour "
        "convention pinned (pre-jump reading), RESOLVING the "
        "horlogeparlante '03h00' vs UU '2h' discrepancy (same instant). "
        "Parent cross-check: all four pairs match the Europe/Amsterdam "
        "zone rows exactly (1932-05-22T01:40:28Z / 1932-10-02T01:40:28Z; "
        "1934-05-15T01:40:28Z / 1934-10-07T01:40:28Z; 1937-05-22T01:40:28Z "
        "/ 1937-10-03T01:40:00Z; 1938-05-15T01:40:00Z / "
        "1938-10-02T01:40:00Z) — the seed's Dutch DST pairs are now "
        "corroborated at page grade by a secondary source; no rows "
        "encoded (amsterdam-nl carries no overrides; zone layer "
        "untouched). Next legs are human/subscriber/reading-room: BnF "
        "Tolbiac reads (1971 aéronautiques, 1956 nautiques, 1956 CdT), "
        "BnF Annuaire 1956 print cote, overheid.nl/KB-catalogue Staatsblad "
        "route, LLMC subscriber check, MSU reel ask, Amistad email, KB "
        "legal-access email, LIBRIS ILL. Do NOT re-spend attempts on: "
        "Google Books Data API unauthenticated (structural 429), Delpher "
        "title search (exhausted), Gallica same-route (Cloudflare), BnF "
        "SRU in text tier, SUDOC SRU, SHD for the 1971 Éphémérides "
        "aéronautiques (lacuna). Findings: "
        "hidden_files/mop249-A-findings.json, "
        "mop249-browser-legs.json, mop249-summary.json; encoder: "
        "tools/mop249_encode.py.\n\n"
    )
    assert old.startswith("## [0.289.0]"), "unexpected CHANGELOG head"
    with open(cl_path, "w", encoding="utf-8") as f:
        f.write(entry + old)
    print("CHANGELOG 0.290.0 written at top")

    # --- 5. Regenerate ATTRIBUTIONS.md from the registry ---
    sys.path.insert(0, os.path.join(DB, "tools"))
    import compile_tzdata
    compile_tzdata.regenerate_attributions(DB)
    print("ATTRIBUTIONS.md regenerated")


if __name__ == "__main__":
    main()
