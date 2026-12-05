#!/usr/bin/env python3
"""Mop-up-250 encoder (mop-249 follow-through: overheid.nl / KB-catalogue
Staatsblad route + BnF Annuaire 1956 print cote, 2026-11-14).

Headlines (coordinator + 2 text-tier passes + 1 parent live-browser
session, 40 min, 2 legs; all primary/PD/facts-only):
  - BOTH BRACKETS UNCHANGED: Dahomey +1 stays (1955-07, 1955-12];
    western Niger stays (1970-04, 1970-05]. 0 override rows.
  - LEG A (mop249-overheid-staatsblad) -- TEXT TIER BLOCKED, LIVE
    BROWSER RECOVERED. overheid.nl pattern URLs 404 (coverage floor
    post-1938); KB catalogue JS-driven, no text-tier PPN route; KB Data
    Services SRU/OAI gated behind a granted-access email (not sent);
    HathiTrust 1931+ search-only; Google Books 1932 volume fragment
    view only. Utrecht table re-read at page grade -- all four rows
    match the zone rows exactly. LIVE BROWSER (40 min): KB catalogue
    search returns the serial 'Staatsblad van het Koninkrijk der
    Nederlanden.', 1883-1951 (Zwolle: Tjeenk Willink), PPN (NL-LeOCL)
    038255545, OCLC 72749684, shelfmark T 1777, holdings (1883)-(1950);
    the KB record contains NO Delpher link (no 856), so Delpher was
    reached via its own Tijdschriften search. KEY CHARACTERISATION:
    the decrees do NOT use the word 'zomertijd'; they are titled 'tot
    vervroeging in [year] van den wettelijken tijd' -- which is why
    full-text searches for 'zomertijd' returned nothing in mop-247/248.
    All four KB texts read VERBATIM from Delpher page images at 2x
    zoom: 1932/83 (MMKB10:001225002, p.140; 22 May-2 Oct 1932),
    1934/81 (MMKB10:001238001, p.345; 15 May-7 Oct 1934), 1937/383
    (MMKB10:001253002, p.562; 22 May-3 Oct 1937), 1938/380
    (MMKB10:001258003, p.37; 15 May-2 Oct 1938). All four dates match
    the Europe/Amsterdam zone rows exactly. NEW: 1937/383 is the FIRST
    full verbatim read (mop-63 had only a partial Google Books snippet,
    end date not visible); 1932/83, 1934/81, 1938/380 were already
    verbatim-read in the mop-129 supplement and are independently
    RE-VERIFIED here (same Delpher objects/pages). RE-CONFIRMATION
    (not new): none of the four KBs states an hour of day -- date-only;
    the 2h/3h changeover hours are statutory via Wet 1918/165 Art. 2
    (mop-63), not in the KB texts -- so mop-249's 'hour convention
    pinned' framing is corrected to: UU's hours rest on the statute.
    Zone instants stand; no rows to encode (amsterdam-nl carries no
    overrides; zone layer untouched per Daniel's rule).
  - LEG B (mop249-bnf-annuaire-cote) -- PARTIAL. Text tier: BnF
    catalogue policy-blocked; 1956 volume identified (Annuaire pour
    l'an 1956, avec un Supplement pour l'an 1957, Gauthier-Villars,
    1956, viii+729 pp., via the Nature review); digitised copy exists
    at serial level (IMCCE: 218 volumes; Gallica 1797-1969) but no
    per-volume 1956 item ark recoverable; print holdings AlbaNova
    Stockholm (Astr MAG, 1816-1982) + Lund UB; no 1956 copy on
    HathiTrust/archive.org/Google Books. Van Gent (tz@iana.org, 21 Jul
    2025): post-WWII lists are France + colonies only, and not all
    issues have one -- whether 1956 has even the reduced list is
    unverified. LIVE BROWSER: BnF serial record read in full (public +
    Intermarc, ark cb343785544; FRBNF34378554; ISSN 0373-5117;
    coverage 1797-1969). Tolbiac print cote for the serial run is
    V-21601 ('1 unite', 'Exemplaire disponible', Rez-de-jardin) --
    but the record gives NO year range and NO holdings statement for
    V-21601, so the 1956 volume is NOT confirmed under it. V-21600 is
    NOT an Annuaire cote (17th-century Almanac, ark cb34454103x).
    Digitised copy NUMP-11581 covers <1797-1950> only; nearest dated
    print copy is Richelieu 8-SG PER T-111 <1950-1951>. UNRESOLVED:
    no print cote for the 1956 volume specifically, no per-volume item
    identifier. Next step: reader-account reservation lookup (human,
    not pursued -- no login in this task) or a Tolbiac reading-room
    check whether V-21601 includes 1956. Gallica NOT opened (blocked
    8+ runs; no changed condition).

This run encodes:
  - 4 new registry sources: src_mop250_nl_kb_1937_383 (first full
    verbatim read), src_kb_catalogue_staatsblad (PPN 038255545),
    src_bnf_annuaire_serial_cb343785544 (BnF record, V-21601),
    src_libris_annuaire_bdl_electronic (bib 18900349, Gallica run
    1797-1969). All verified absent before adding.
  - 6 registry note addenda (no new keys): the three mop-129 KB
    sources (independent re-verification 2026-11-14),
    src_kb_delpher_datasets (PPN + no-856 + 'tot vervroeging' title
    characterisation), src_libris_annuaire_bdl (V-21601 / V-21600),
    src_uu_wettelijke_tijd (hours rest on Wet 1918/165, not the KBs).
  - 0 city rows. 8 zone rows verified (the four Dutch DST pairs).
  - research_progress.json completed[] + lock clear; CHANGELOG 0.291.0;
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


BROWSER_LEGS = {
    "mop": 250,
    "date": "2026-11-14",
    "session": "parent live-browser, 2026-11-14 04:24-05:05 UTC (40 min, harness-measured)",
    "task": "browser-task:b8327af7-db75-5f69-88ad-d3bd31557fff",
    "legs": {
        "A": {
            "id": "mop249-overheid-staatsblad",
            "verdict": "recovered",
            "kb_catalogue": {
                "title": "Staatsblad van het Koninkrijk der Nederlanden.",
                "years": "1883-1951 (Zwolle: Tjeenk Willink), numbering 1883-1950, annual",
                "ppn": "(NL-LeOCL) 038255545",
                "oclc": "72749684",
                "alma": "991010135389707151 / docid alma99248866409601",
                "shelfmark": "T 1777",
                "holdings": "(1883)-(1950)",
                "record_url": "https://catalogus.kb.nl/nde/fulldisplay?query=Staatsblad%20van%20het%20Koninkrijk%20der%20Nederlanden&tab=Everything&search_scope=MyInst_and_CI&classify=true&lang=nl&vid=31UKB_OPC:KB2026&docid=alma99248866409601&adaptor=Local%20Search%20Engine&context=L&isFrbr=false&isHighlightedRecord=false&state=",
                "delpher_link_in_record": False,
                "note": "KB record contains NO Delpher link (no 856 field); Delpher reached via its own Tijdschriften search.",
            },
            "delpher_characterisation": (
                "Each annual volume is split into several chunk objects "
                "(e.g. 1932: MMKB10:001225001/002/003, 001227001, "
                "001230002/003). The decrees do NOT use the word "
                "'zomertijd'; they are titled 'tot vervroeging in [year] "
                "van den wettelijken tijd' -- which is why full-text "
                "searches for 'zomertijd' returned nothing in mop-247/248."
            ),
            "decrees": [
                {
                    "kb": "1932/83",
                    "delpher": "MMKB10:001225002, p. 140",
                    "issued": "Het Loo, 11 March 1932; published 22 March 1932",
                    "operative": "start 22 May 1932, end 2 October 1932",
                    "zone_rows": "1932-05-22T01:40:28Z / 1932-10-02T01:40:28Z",
                    "status": "re-verified (verbatim-read in mop-129 supplement)",
                    "note": "Volume contents list misprints the 1908 act date as '29 Juli 1908'; the decree itself says '23 Juli 1908'.",
                },
                {
                    "kb": "1934/81",
                    "delpher": "MMKB10:001238001, p. 345",
                    "issued": "'s-Gravenhage, 27 February 1934; published 6 March 1934",
                    "operative": "start 15 May 1934, end 7 October 1934",
                    "zone_rows": "1934-05-15T01:40:28Z / 1934-10-07T01:40:28Z",
                    "status": "re-verified (verbatim-read in mop-129 supplement)",
                    "note": "Header reads 'Staatsblad no. 236' at 2x zoom, confirming mop-130's resolution of the '296' misread.",
                },
                {
                    "kb": "1937/383",
                    "delpher": "MMKB10:001253002, p. 562",
                    "issued": "'s-Gravenhage, 9 March 1937; published 15 March 1937",
                    "operative": "start 22 May 1937, end 3 October 1937",
                    "zone_rows": "1937-05-22T01:40:28Z / 1937-10-03T01:40:00Z",
                    "status": "FIRST full verbatim read (mop-63 had only a partial Google Books snippet; end date not visible)",
                    "note": "New registry source src_mop250_nl_kb_1937_383.",
                },
                {
                    "kb": "1938/380",
                    "delpher": "MMKB10:001258003, p. 37",
                    "issued": "Soestdijk, 14 February 1938; published 28 February 1938",
                    "operative": "start 15 May 1938, end 2 October 1938",
                    "zone_rows": "1938-05-15T01:40:00Z / 1938-10-02T01:40:00Z",
                    "status": "re-verified (verbatim-read in mop-129 supplement)",
                },
            ],
            "hour_correction": (
                "None of the four decrees as printed states an hour of "
                "the day -- date-only, one-hour advancement. This was "
                "already known since mop-63: the 2h/3h changeover hours "
                "are statutory via Wet 1918/165 Art. 2, not in the KB "
                "texts. Mop-249's 'hour convention pinned' framing is "
                "corrected to: the UU table's hours rest on the statute. "
                "Zone instants stand; no rows encoded."
            ),
        },
        "B": {
            "id": "mop249-bnf-annuaire-cote",
            "verdict": "partial",
            "record": {
                "ark": "cb343785544",
                "frbnf": "FRBNF34378554",
                "issn": "0373-5117",
                "coverage": "1797-1969",
                "publishers": "Imprimerie de la Republique [1797-1824], Bachelier [1825-1863], Gauthier-Villars [1864-1968]",
                "url": "https://catalogue.bnf.fr/ark:/12148/cb343785544",
                "intermarc_url": "https://catalogue.bnf.fr/ark:/12148/cb343785544.intermarc",
            },
            "tolbiac_cote": "V-21601",
            "tolbiac_cote_note": (
                "'Tolbiac - Rez-de-jardin - magasin: V-21601, support : "
                "livre' -- the record gives NO year range and NO holdings "
                "statement for V-21601 (detail: '1 unite', 'Exemplaire "
                "disponible'). The 1956 volume is NOT confirmed under it."
            ),
            "v21600": "NOT an Annuaire cote: exact COTE search 'V-21600' returns a different record (17th-century Almanac, ark cb34454103x).",
            "other_copies": (
                "Digitised NUMP-11581 covers <1797-1950> only; nearest "
                "dated print copy is Richelieu, Societe de Geographie, "
                "8-SG PER T-111 <1950-1951>."
            ),
            "unresolved": (
                "No print cote for the 1956 volume specifically, no "
                "per-volume item identifier. Next step: reader-account "
                "reservation lookup (human, no login in this task) or a "
                "Tolbiac reading-room check whether V-21601 includes 1956."
            ),
            "stale_render_artifact": (
                "On the very first load the page briefly showed a "
                "different holdings set (including 'V-21600 <1900-1969>'); "
                "every subsequent load, the Intermarc format, and the "
                "COTE search all contradict that -- treated as a "
                "stale-render artifact, not reported as fact."
            ),
            "gallica": "NOT opened (Cloudflare-blocked 8+ runs; no changed condition).",
        },
    },
    "bracket_impact": {
        "dahomey_1955_07_to_1955_12": "UNCHANGED",
        "western_niger_1970_04_to_1970_05": "UNCHANGED",
    },
    "followups_status": {
        "mop249-overheid-staatsblad": "WORKED -- KB catalogue PPN 038255545 found; all four KBs verbatim-read from Delpher (1937/383 first full read); 'tot vervroeging' title characterisation explains the failed 'zomertijd' searches. Print fallback (KB reading room / Haags Gemeentearchief P 1218.0) no longer needed for these four KBs.",
        "mop249-bnf-annuaire-cote": "PARTIALLY WORKED -- serial cote V-21601 found but 1956 volume unconfirmed under it; next step is a reader-account reservation lookup (human) or Tolbiac reading-room check.",
    },
}

NEW_SOURCES = {
    "src_mop250_nl_kb_1937_383": {
        "id": "src_mop250_nl_kb_1937_383",
        "title": "BESLUIT van den 9den Maart 1937, tot vervroeging in 1937 van den wettelijken tijd (Staatsblad 1937, no. 383)",
        "url": "https://www.delpher.nl/nl/tijdschriften/view?coll=dts&identifier=MMKB10:001253002:00562",
        "license": "Public domain (Dutch official work / edict of government; operative facts extracted from the Staatsblad scan)",
        "attribution": "Staatsblad van het Koninkrijk der Nederlanden (Koninkrijk der Nederlanden)",
        "note": (
            "Read 2026-11-14 (mop-up-250 parent live-browser session) "
            "VERBATIM from the Delpher page image at 2x zoom "
            "(MMKB10:001253002, p. 562). KB dated 9 Mar 1937 "
            "('s-Gravenhage), issued 15 Mar 1937. Operative: 'te bepalen, "
            "dat in 1937 de vervroeging met een uur van den wettelijken "
            "tijd, bedoeld in artikel 1 der wet van 23 Juli 1908 "
            "(Staatsblad No. 236), zal aanvangen den twee en twintigsten "
            "Mei en zal eindigen den derden October.' Dates 22 May-3 Oct "
            "1937 = zone 1937-05-22T01:40:28Z / 1937-10-03T01:40:00Z "
            "(seconds split from the 1937-07-01 base change to +0:20:00). "
            "FIRST full verbatim read: mop-63 had only a partial Google "
            "Books snippet (start date only, end date not visible). "
            "Date-only like the other three KBs: no hour stated; the 2h/3h "
            "hours are statutory via Wet 1918/165 Art. 2. Certain on dates."
        ),
    },
    "src_kb_catalogue_staatsblad": {
        "id": "src_kb_catalogue_staatsblad",
        "title": "KB catalogue — 'Staatsblad van het Koninkrijk der Nederlanden.', 1883-1951 (PPN 038255545)",
        "url": "https://catalogus.kb.nl/nde/fulldisplay?query=Staatsblad%20van%20het%20Koninkrijk%20der%20Nederlanden&tab=Everything&search_scope=MyInst_and_CI&classify=true&lang=nl&vid=31UKB_OPC:KB2026&docid=alma99248866409601&adaptor=Local%20Search%20Engine&context=L&isFrbr=false&isHighlightedRecord=false&state=",
        "license": "Bibliographic metadata (public catalogue record)",
        "attribution": "Koninklijke Bibliotheek (KB), Nationale Bibliotheek van Nederland",
        "note": (
            "Mop-up-250 parent live-browser session (2026-11-14): serial "
            "'Staatsblad van het Koninkrijk der Nederlanden.', 1883-1951 "
            "(Zwolle: Tjeenk Willink), numbering 1883-1950, annual. PPN "
            "(NL-LeOCL) 038255545; OCLC 72749684; Alma 991010135389707151; "
            "shelfmark (852) 'T 1777'; holdings (866/953) '(1883)-(1950)'. "
            "The KB record contains NO Delpher link (no 856 field) -- "
            "Delpher must be reached via its own Tijdschriften search. "
            "Resolves the mop249-overheid-staatsblad PPN question."
        ),
    },
    "src_bnf_annuaire_serial_cb343785544": {
        "id": "src_bnf_annuaire_serial_cb343785544",
        "title": "BnF catalogue — 'Annuaire pour l'an ... publié par le Bureau des longitudes' (serial ark cb343785544)",
        "url": "https://catalogue.bnf.fr/ark:/12148/cb343785544",
        "license": "Bibliographic metadata (public catalogue record)",
        "attribution": "Bibliothèque nationale de France",
        "note": (
            "Mop-up-250 parent live-browser session (2026-11-14): serial "
            "record read in full, public format + Intermarc. FRBNF34378554; "
            "ISSN 0373-5117; coverage 1797-1969; publishers Imprimerie de "
            "la République [1797-1824], Bachelier [1825-1863], "
            "Gauthier-Villars [1864-1968]. 13 exemplaires. The only "
            "Tolbiac print copy is 'Tolbiac - Rez-de-jardin - magasin: "
            "V-21601, support : livre' -- but the record gives NO year "
            "range and NO holdings statement for V-21601 ('1 unité', "
            "'Exemplaire disponible'), so the 1956 volume is NOT "
            "confirmed under it. Digitised copy NUMP-11581 covers "
            "<1797-1950> only; nearest dated print copy is Richelieu, "
            "Société de Géographie, 8-SG PER T-111 <1950-1951>. "
            "COTE-search cross-check: 'V-21601' returns 3 notices "
            "including this serial; 'V-21600' is a different record "
            "(17th-century Almanac, ark cb34454103x) -- V-21600 is NOT "
            "an Annuaire cote. Next step: reader-account reservation "
            "lookup (human) or Tolbiac reading-room check whether "
            "V-21601 includes 1956. Gallica NOT opened (blocked)."
        ),
    },
    "src_libris_annuaire_bdl_electronic": {
        "id": "src_libris_annuaire_bdl_electronic",
        "title": "LIBRIS — Annuaire pour l'an ... publié par le Bureau des longitudes, electronic resource (bib 18900349, Gallica run 1797-1969)",
        "url": "https://libris.kb.se/bib/18900349",
        "license": "Bibliographic metadata (public catalogue record)",
        "attribution": "LIBRIS / Kungliga biblioteket",
        "note": (
            "Mop-up-250 text-tier pass (2026-11-14): e-journal via "
            "Gallica. Gothenburg UB: available 1797/01/01 until "
            "1969/01/31 (Gallica Periodicals: Full Text); Linköping UB: "
            "holdings 1796-01-01 to 1968-12-31. Confirms the Gallica "
            "digitised run includes 1956 at serial level; no per-volume "
            "1956 item ark recoverable in text tier."
        ),
    },
}

NOTE_ADDENDA = {
    "src_mop129_nl_kb_1932_83": (
        " [Mop-up-250, 2026-11-14] Independently RE-VERIFIED from the "
        "Delpher page image at 2x zoom (MMKB10:001225002, p. 140; parent "
        "live-browser session): same text, same dates 22 May-2 Oct 1932. "
        "The volume's contents list misprints the 1908 act's date as '29 "
        "Juli 1908'; the decree itself reads '23 Juli 1908'."
    ),
    "src_mop129_nl_kb_1934_81": (
        " [Mop-up-250, 2026-11-14] Independently RE-VERIFIED from the "
        "Delpher page image at 2x zoom (MMKB10:001238001, p. 345; parent "
        "live-browser session): same text, same dates 15 May-7 Oct 1934. "
        "Header reads 'Staatsblad no. 236' at zoom, confirming mop-130's "
        "resolution of the '296' misread."
    ),
    "src_mop129_nl_kb_1938_380": (
        " [Mop-up-250, 2026-11-14] Independently RE-VERIFIED from the "
        "Delpher page image at 2x zoom (MMKB10:001258003, p. 37; parent "
        "live-browser session): same text, same dates 15 May-2 Oct 1938."
    ),
    "src_kb_delpher_datasets": (
        " [Mop-up-250, 2026-11-14] KB catalogue PPN for the Staatsblad "
        "serial now known: (NL-LeOCL) 038255545 (src_kb_catalogue_"
        "staatsblad). The KB record contains NO Delpher link (no 856) -- "
        "Delpher must be reached via its own Tijdschriften search. "
        "KEY CHARACTERISATION: the DST decrees do NOT use the word "
        "'zomertijd'; they are titled 'tot vervroeging in [year] van den "
        "wettelijken tijd' -- which is why full-text searches for "
        "'zomertijd' returned nothing in mop-247/248. Annual volumes are "
        "split into several chunk objects (e.g. 1932: MMKB10:001225001/"
        "002/003, 001227001, 001230002/003)."
    ),
    "src_libris_annuaire_bdl": (
        " [Mop-up-250, 2026-11-14] BnF serial record read in full (parent "
        "live-browser session): Tolbiac print cote for the serial run is "
        "V-21601, but the record gives no year range/holdings for it, so "
        "the 1956 volume is NOT confirmed under V-21601. V-21600 is NOT "
        "an Annuaire cote (17th-century Almanac, ark cb34454103x). Next "
        "step: reader-account reservation lookup (human) or Tolbiac "
        "reading-room check. See src_bnf_annuaire_serial_cb343785544."
    ),
    "src_uu_wettelijke_tijd": (
        " [Mop-up-250, 2026-11-14] FRAMING CORRECTION to mop-249: the "
        "four KBs as printed state NO hour of day (date-only) -- "
        "re-confirmed by verbatim reads of all four KBs from Delpher "
        "page images. The table's 2h/3h hours therefore rest on Wet "
        "1918/165 Art. 2 (mop-63), not on the KB texts. Zone instants "
        "stand; no rows encoded."
    ),
}


def main():
    reg_path = os.path.join(DB, "sources", "registry.json")
    cities_path = os.path.join(DB, "data", "cities.json")
    prog_path = os.path.join(DB, "research_progress.json")

    # --- 0. Write the parent live-browser legs file ---
    dump_json(os.path.join(HIDDEN, "mop250-browser-legs.json"), BROWSER_LEGS)
    print("mop250-browser-legs.json written")

    # --- 1. Registry: 4 new sources + 6 note addenda ---
    reg = load_json(reg_path)
    n_before = len(reg)
    for key, src in NEW_SOURCES.items():
        assert key not in reg, f"duplicate registry id: {key}"
        reg[key] = src
    for key, add in NOTE_ADDENDA.items():
        assert key in reg, f"missing registry id for addendum: {key}"
        assert "Mop-up-250" not in reg[key].get("note", ""), f"addendum already applied: {key}"
        reg[key]["note"] = reg[key].get("note", "") + add
    dump_json(reg_path, reg)
    print(f"registry: {n_before} -> {len(reg)} (+{len(NEW_SOURCES)} new, {len(NOTE_ADDENDA)} addenda)")

    # --- 2. cities.json: no changes (0 rows); verify count unchanged ---
    cities = load_json(cities_path)
    assert len(cities) == 820, f"unexpected city-key count: {len(cities)}"
    print("cities: 0 rows added; keys:", len(cities), "(819 cities + _note)")

    # --- 3. research_progress.json: complete mop-up-250, clear lock ---
    prog = load_json(prog_path)
    assert prog["current"] == "mop-up-250", prog["current"]
    prog["completed"].append({
        "id": "mop-up-250",
        "date": "2026-11-14",
        "summary": (
            "Mop-up-250 (mop-249 follow-through: overheid.nl / KB-catalogue "
            "Staatsblad route + BnF Annuaire 1956 print cote) via coordinator "
            "+ 2 text-tier passes + 1 parent live-browser session (40 min, 2 "
            "legs), all primary/PD/facts-only. 819 cities (+0), 2040 sources "
            "(+4), 0 override rows, validate 13/13, 0 merged-chain breaks. "
            "HEADLINE -- BOTH BRACKETS UNCHANGED: Dahomey (1955-07, "
            "1955-12]; western Niger (1970-04, 1970-05]. LEG A (Staatsblad): "
            "text tier BLOCKED (overheid.nl 404s; KB catalogue JS-driven; "
            "KB Data Services SRU/OAI gated behind granted-access email, not "
            "sent; HathiTrust 1931+ search-only; Google Books fragment view "
            "only) -- but the LIVE BROWSER RECOVERED all four KBs verbatim "
            "from Delpher page images at 2x zoom: KB catalogue PPN "
            "(NL-LeOCL) 038255545 (OCLC 72749684, shelfmark T 1777, holdings "
            "1883-1950; record has NO Delpher link); Stb. 1932/83 "
            "(MMKB10:001225002 p.140; 22 May-2 Oct 1932), 1934/81 "
            "(MMKB10:001238001 p.345; 15 May-7 Oct 1934), 1937/383 "
            "(MMKB10:001253002 p.562; 22 May-3 Oct 1937), 1938/380 "
            "(MMKB10:001258003 p.37; 15 May-2 Oct 1938) -- all four dates "
            "match the Europe/Amsterdam zone rows exactly. 1937/383 is the "
            "FIRST full verbatim read (mop-63 had only a partial snippet); "
            "the other three were already verbatim-read in the mop-129 "
            "supplement and are independently re-verified here. KEY "
            "CHARACTERISATION: the decrees never use 'zomertijd' -- titled "
            "'tot vervroeging in [year] van den wettelijken tijd', which is "
            "why the mop-247/248 'zomertijd' searches returned nothing. "
            "FRAMING CORRECTION (re-confirmed, known since mop-63): no KB "
            "states an hour -- date-only; the 2h/3h hours are statutory via "
            "Wet 1918/165 Art. 2, so mop-249's 'hour convention pinned' "
            "rests on the statute, not the KB texts. LEG B (Annuaire 1956 "
            "cote): PARTIAL -- BnF serial record read in full (ark "
            "cb343785544; ISSN 0373-5117; 1797-1969); Tolbiac print cote for "
            "the serial run is V-21601, but the record gives no year range "
            "or holdings for it, so the 1956 volume is NOT confirmed under "
            "it; V-21600 is NOT an Annuaire cote (17th-century Almanac, "
            "cb34454103x); digitised NUMP-11581 covers <1797-1950> only. "
            "Next step: reader-account reservation lookup (human) or "
            "Tolbiac reading-room check. Gallica NOT opened (blocked). "
            "Next legs are human/subscriber/reading-room: BnF Tolbiac reads "
            "(1971 aeronautiques, 1956 nautiques, 1956 CdT, Annuaire 1956 "
            "via V-21601 check), LLMC subscriber check, MSU reel ask, "
            "Amistad email, KB legal-access email, LIBRIS ILL. Do NOT "
            "re-spend attempts on: overheid.nl 1930s pattern URLs (404), "
            "Delpher 'zomertijd' search (wrong term), Google Books API "
            "unauthenticated (structural 429), Delpher title search "
            "(exhausted), Gallica same-route (Cloudflare), BnF SRU in text "
            "tier, SUDOC SRU, SHD for the 1971 Ephemerides aeronautiques "
            "(lacuna)."
        ),
    })
    prog["current"] = None
    prog["current_started_at"] = None
    dump_json(prog_path, prog)
    print("research_progress.json: mop-up-250 completed, lock cleared")

    # --- 4. CHANGELOG 0.291.0 at top ---
    cl_path = os.path.join(DB, "CHANGELOG.md")
    with open(cl_path, encoding="utf-8") as f:
        old = f.read()
    entry = (
        "## [0.291.0] - 2026-11-14\n\n"
        "Mop-up-250 (mop-249 follow-through: overheid.nl / KB-catalogue "
        "Staatsblad route + BnF Annuaire 1956 print cote) via coordinator "
        "+ 2 text-tier passes + 1 parent live-browser session (40 min, 2 "
        "legs), all primary/PD/facts-only. 819 cities (+0), 2040 sources "
        "(+4), 0 override rows, validate 13/13, 0 merged-chain breaks. "
        "HEADLINE — BOTH BRACKETS UNCHANGED: Dahomey (1955-07, 1955-12]; "
        "western Niger (1970-04, 1970-05]. LEG A (Staatsblad): text tier "
        "BLOCKED (overheid.nl 404s; KB catalogue JS-driven; KB Data "
        "Services SRU/OAI gated behind a granted-access email, not sent; "
        "HathiTrust 1931+ search-only; Google Books fragment view only) — "
        "but the LIVE BROWSER RECOVERED all four KBs verbatim from Delpher "
        "page images at 2x zoom: KB catalogue PPN (NL-LeOCL) 038255545 "
        "(OCLC 72749684, shelfmark T 1777, holdings 1883–1950; the record "
        "has NO Delpher link); Stb. 1932/83 (MMKB10:001225002 p. 140; 22 "
        "May–2 Oct 1932), 1934/81 (MMKB10:001238001 p. 345; 15 May–7 Oct "
        "1934), 1937/383 (MMKB10:001253002 p. 562; 22 May–3 Oct 1937), "
        "1938/380 (MMKB10:001258003 p. 37; 15 May–2 Oct 1938) — all four "
        "dates match the Europe/Amsterdam zone rows exactly. 1937/383 is "
        "the FIRST full verbatim read (mop-63 had only a partial Google "
        "Books snippet); the other three were already verbatim-read in the "
        "mop-129 supplement and are independently re-verified here. KEY "
        "CHARACTERISATION: the decrees never use 'zomertijd' — titled "
        "'tot vervroeging in [year] van den wettelijken tijd', which is "
        "why the mop-247/248 'zomertijd' searches returned nothing. "
        "FRAMING CORRECTION (re-confirmed, known since mop-63): no KB "
        "states an hour — date-only; the 2h/3h hours are statutory via "
        "Wet 1918/165 Art. 2, so mop-249's 'hour convention pinned' rests "
        "on the statute, not the KB texts. LEG B (Annuaire 1956 cote): "
        "PARTIAL — BnF serial record read in full (ark cb343785544; ISSN "
        "0373-5117; 1797–1969); Tolbiac print cote for the serial run is "
        "V-21601, but the record gives no year range or holdings for it, "
        "so the 1956 volume is NOT confirmed under it; V-21600 is NOT an "
        "Annuaire cote (17th-century Almanac, cb34454103x); digitised "
        "NUMP-11581 covers <1797–1950> only. Next step: reader-account "
        "reservation lookup (human) or Tolbiac reading-room check. "
        "Gallica NOT opened (blocked). Next legs are human/subscriber/"
        "reading-room: BnF Tolbiac reads (1971 aéronautiques, 1956 "
        "nautiques, 1956 CdT, Annuaire 1956 via V-21601 check), LLMC "
        "subscriber check, MSU reel ask, Amistad email, KB legal-access "
        "email, LIBRIS ILL. Do NOT re-spend attempts on: overheid.nl "
        "1930s pattern URLs (404), Delpher 'zomertijd' search (wrong "
        "term), Google Books API unauthenticated (structural 429), "
        "Delpher title search (exhausted), Gallica same-route "
        "(Cloudflare), BnF SRU in text tier, SUDOC SRU, SHD for the 1971 "
        "Éphémérides aéronautiques (lacuna). Findings: "
        "hidden_files/mop250-A-findings.json, mop250-B-findings.json, "
        "mop250-summary.json, mop250-browser-legs.json; encoder: "
        "tools/mop250_encode.py.\n\n"
    )
    assert old.startswith("## [0.290.0]"), "unexpected CHANGELOG head"
    with open(cl_path, "w", encoding="utf-8") as f:
        f.write(entry + old)
    print("CHANGELOG 0.291.0 written at top")

    # --- 5. Regenerate ATTRIBUTIONS.md from the registry ---
    sys.path.insert(0, os.path.join(DB, "tools"))
    import compile_tzdata
    compile_tzdata.regenerate_attributions(DB)
    print("ATTRIBUTIONS.md regenerated")


if __name__ == "__main__":
    main()
