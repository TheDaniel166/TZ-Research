#!/usr/bin/env python3
"""Mop-up-228 encoder (parent). AOF follow-through (mop-227 open items).

HEADLINE: NO BRACKET MOVED, 0 ROWS. Two legs closed at catalogue level
and the next live-browser round fully staged.
- Fol.Lc.12.357 CONFIRMED firsthand from the ENSSIB BnF press catalogue
  (JO Niger notice, pp. 41-42: no. 1 Jan 1933 - no. 344 Nov 1958;
  holdings 1933-37 lac. / 1938-46 lac. / 1947, 1948 (Inc.) 1949-1958) —
  the 1957-58 reading leg is bookable. BUT Fol.Ow 149 is NOT in that
  source (zero matches in the whole ENSSIB PDF) and must be re-verified
  against catalogue.bnf.fr before the 1959 JORN leg is booked.
- WHITMAN BL RECORD CLOSED: Astrolearn Bibliography p. 205 read in full;
  the 1949/1954-5 datings attach to other Whitman titles (Pluto; Planets
  series), not World Time Differences — no second edition evidenced; no
  digitised copy has appeared.
- ANNUAIRE 1960/1961 arks re-verified against the exact tz-list message
  (van Gent, '[tz] Error in the Annuaire du Bureau des Longitudes for
  1923', MYQEJMSXO2AIEZ3UIXZKMTTAIPY7KNT2); anchor CORRECTED: f206/f261
  are 'heure d'ete' (DST-table) pages, NOT the standard-time table — the
  live-browser leg must find the 'heure legale' table separately.
- GALLICA BLOCKED AGAIN (parent browser leg 1): JO Soudan bpt6k9663740s
  (Ray IDs a58c88156affc071 / a58c89ee7e80105c) and JO Dahomey Colonie
  cb328020595 (a58c8a25bbc1105c / a58c8c065f49105c) — no coverage obtained;
  both legs remain open RETRY legs. Pass A text-tier Gallica read was
  policy-blocked for browser.open (no Ray ID; fetch-policy block).
- Beito Dec 1949 USNI inventory of every table type in the revised 1950
  American Nautical Almanac lists NO standard-time/place table —
  strengthens (does not close) the 1950 negative; 1947/1950 front-matter
  check still needs a live-browser read. CRL 711346 = Conover itself
  CONFIRMED and closed (retire the superseded Witherell-digitisation
  claim); CRL files 007/009/070 re-read in full (007 = Introduction tail,
  not a standalone Sources file; 1958 republic-proclamation dates are
  constitutional-status dates, not clock changes). Witherell '2,431
  entries' figure NOT verified — do not cite as established.
- MSU JO Dahomey microfilm 7036 still gives no reel mapping (catalogue
  403 again; ProQuest 23-reel set re-read verbatim; 1946 = reels 20-21
  arithmetically consistent but unverified; MSU-set = ProQuest-set
  unproven). CRL FOG exclusion of Dahomey/Niger re-confirmed from three
  guides, but the FOG union-list query itself was never executed. LLMC
  post-1958 JO Dahomey run re-verified firsthand (UW-Madison record,
  sole online option LLMC, 6 Dec 1958-15 Nov 1975).
CORRECTIONS to prior records: (a) Kati encoding confirmed a third time
(mop-225, 6 rows) — the mop-227 summary's 'awaiting parent encode' line
is wrong; do not repeat it. (b) COORDINATOR ERROR this run: the mop-228
spawn briefs carried the STALE western-Niger bracket (1959-12,
1960-01-01]; the correct bracket is (1960-11, ...] per CHANGELOG 0.268.0
— future briefs must use (1960-11, ...]. (c) Fol.Ow 149 provenance
flagged (see headline). (d) Witherell entry count unverified (see above).
NEW SOURCES: 4 (Beito 1949; ProQuest French studies catalog; UW-Madison
JO Dahomey record; Astrolearn Whitman bibliography). Registry note
appends: enssib_bnf_presse_aof_1982, witherell_1967, conover_1960,
annuaire_bdl_1960_1961, msu_libguide_africana_microform,
crl_fog_database. 0 city rows changed, 0 city notes enriched.
Read-modify-write of the actual files; city count verified before
(813) and after (813, +0).
"""
import copy
import json
import os
import sys
from pathlib import Path

DB = Path(__file__).resolve().parents[1]
CITIES = DB / "data" / "cities.json"
REG = DB / "sources" / "registry.json"

cities = json.load(open(CITIES))
reg = json.load(open(REG))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
assert n_keys_before == 814 and n_cities_before == 813, (n_keys_before, n_cities_before)
assert n_reg_before == 1865, n_reg_before

cities_before = copy.deepcopy(cities)
reg_before = copy.deepcopy(reg)

# ---- 1. New registry sources (4). Keys must be ^[a-z0-9_]+$.
NEW = {
    "src_mop228_beito_1950_nautical_almanac": {
        "id": "src_mop228_beito_1950_nautical_almanac",
        "title": "Beito, 'The New Type 1950 Nautical Almanac', U.S. Naval Institute Proceedings, Dec 1949, Vol. 75/12/562",
        "url": "https://www.usni.org/magazines/proceedings/1949/december/new-type-1950-nautical-almanac",
        "license": "Copyrighted magazine article (1949) — research lead only; table inventory described, no text ingested as data",
        "attribution": "U.S. Naval Institute Proceedings, Dec 1949",
        "note": "Mop-up-228 Pass B (2026-11-11): Beito inventories every table type in the completely revised 1950 American Nautical Almanac ('A sample of all types of tables found in the 1950 almanac is shown herewith, except the Sun's Upper Limb Correction table, Polaris tables, and Conversion of Arc to Time table. The almanac contains 288 pages.') — no standard-time, zone-time or place list appears in that complete inventory. This STRENGTHENS but does not close the 1950 negative: it is a contemporary secondary description, not a direct read of the almanac's own front matter. Beito also states the pre-1950 almanac had 'no material change' since 1934, so a 1947 table, if any, would be of the old-format type. Direct front-matter check of the 1947/1950 HathiTrust items (Record 006085044) still needs a live-browser read.",
    },
    "src_mop228_proquest_french_studies_catalog": {
        "id": "src_mop228_proquest_french_studies_catalog",
        "title": "ProQuest French & Francophone Studies Catalog (yumpu mirror), p. 89 — JO Dahomey 23-reel microfilm set",
        "url": "https://www.yumpu.com/en/document/view/24535856/proquest-french-studies-subject-catalog-pdf/89",
        "license": "Commercial publisher catalogue — holdings lead only; no text ingested as data",
        "attribution": "ProQuest",
        "note": "Mop-up-228 Pass C (2026-11-11): re-read verbatim (crawled 2025-11-27): 'Journal officiel du Dahomey * 1894-1937, 1942, 1945-1950 & 1953-1955 Benin Includes Supplements 1953-1956 23 reels 35mm'. Also 'Journal Officiel 1958 & 1961-1970 Porto-Novo, Benin ... 6 reels 35mm' and 'Journal officiel de la Republique du Dahomey * 1963 - 1969 Benin 6 reels 35mm'. NO reel-by-reel list, so 1946 = reels 20-21 stays an arithmetic estimate only (54 year-volumes / 23 reels; 1946 is the 47th volume) and MSU-set = ProQuest-set is unproven.",
    },
    "src_mop228_uw_madison_jo_dahomey": {
        "id": "src_mop228_uw_madison_jo_dahomey",
        "title": "UW-Madison Libraries catalogue record 999543635602121 — Journal officiel de la Republique du Dahomey (post-1958 run)",
        "url": "https://search.library.wisc.edu/catalog/999543635602121",
        "license": "Library catalogue (public) — holdings fact only",
        "attribution": "University of Wisconsin-Madison Libraries",
        "note": "Mop-up-228 Pass C (2026-11-11): re-opened firsthand — 'Journal officiel de la Republique du Dahomey', 'Journals, Magazines, Newspapers; Microforms', 'Available as Online, Physical', subject 'Gazettes -- Benin'. The online-access page lists exactly one online option: '1. LLMC' (via na02.alma.exlibrisgroup.com) — sole online option for the 6 Dec 1958 - 15 Nov 1975 run (18 vols., ACRPP 1969, 6 reels). Pre-1958 / Niger coverage in LLMC still unknown; only a subscribing-library in-LLMC title search can settle it.",
    },
    "src_mop228_astrolearn_whitman_biblio": {
        "id": "src_mop228_astrolearn_whitman_biblio",
        "title": "Astrolearn, Bibliography of Astrology Page 205 (Whitman - Wilczkowski)",
        "url": "https://www.astrolearn.com/astrology-bibliography/bibliography-of-astrology-page-205-whitman-wilczkowski/",
        "license": "Bookseller bibliography — bibliographic lead only; no text ingested as data",
        "attribution": "Astrolearn",
        "note": "Mop-up-228 Pass C (2026-11-11): read IN FULL firsthand. Whitman 'World Time Differences' entry + footnote [9] 'B.L. gives 1965'; collation '25 + [1] + [pp. 28-66] + [4 pages of advertisements]' (= 66 pp.). Footnotes [8] (1949 original / 1954-5 edition) and [2] (BL 1954-5 second editions) attach to OTHER Whitman titles (Pluto; Planets series), NOT to World Time Differences — the apparent counter-evidence to 'no second edition' is explained, not merely un-found. Fresh Google Books / IA / HathiTrust / WorldCat checks: no digitised copy has appeared. CLOSES the Whitman second-edition question; the only remaining Whitman action would be the physical loan/reading leg itself (BL X.619/1159., whole-item loan, £35, per mop-225).",
    },
}
for k, v in NEW.items():
    assert k not in reg, k
    assert k == v["id"]
    reg[k] = v
print(f"OK: {len(NEW)} new sources registered")

# ---- 2. Registry note appends (no duplicates).
def append_note(key, text):
    assert key in reg, key
    assert text not in reg[key].get("note", "")
    reg[key]["note"] = reg[key].get("note", "") + text

append_note("src_enssib_bnf_presse_aof_1982",
    " [Mop-up-228 Pass C (2026-11-11): JO Niger notice read VERBATIM "
    "firsthand from the PDF text layer (OCR-scrambled two-column layout; "
    "substance legible): 'Journal officiel du Niger paraissant deux fois "
    "par mois [puis une fois par mois].- 1ere annee, no 1 (1933 janvier) - "
    "26e annee, no 344 (1958, nov.).- Ouagadougou : Imprimerie du "
    "Gouvernement, 1933-1958.'; title chain Colonie (no. 39, 1934) -> "
    "Territoire ([1949]) -> Republique (no. 345, 31 Dec 1958); printed "
    "successively at Ouagadougou, Porto-Novo, Bamako and Niamey; holdings "
    "'BN Fol.Lc.12.357 1933-1937 lac. / 1938-1946 lac. / 1947, 1948 (Inc.) "
    "1949-1958' — Fol.Lc.12.357 CONFIRMED firsthand; the 1957-58 reading "
    "leg (nos. ~321-344) is bookable. FLAG: a whole-PDF text find for "
    "'Ow 149' returns ZERO matches — Fol.Ow 149 (the JORN 1959 call "
    "number, mop-224/225/226/227) is NOT confirmed by ENSSIB and must be "
    "re-verified against catalogue.bnf.fr before the 1959 reading leg is "
    "booked. The 'Fol.Ow 132' on the same ENSSIB pages is the Mauritania "
    "JO, not Niger.]")
append_note("src_witherell_1967",
    " [Mop-up-228 Pass B (2026-11-11): CORRECTION — the '2,431 entries' "
    "figure in this entry's mop-227 note was NOT verified by Pass B; no "
    "source read states that count. Do NOT cite it as established until "
    "a paginated source (contents/index page or catalogue note) is "
    "produced. Google Books id dt6wkBZ8xQwC re-verified (No preview; "
    "201 pp.). HathiTrust babel viewer still 403 in the text tier — the "
    "Dahomey/Niger/Soudan JO entries are unread; live-browser viewer "
    "read staged.]")
append_note("src_conover_1960",
    " [Mop-up-228 Pass B (2026-11-11): CRL files re-read in full. File "
    "007 is the TAIL of the Introduction (loi-cadre / 1958 referendum "
    "discussion, roman p. vii) followed by the 'Sources' bibliography — "
    "NOT a standalone 'Sources' file (mop-227's label refined). File 009 "
    "is the Introduction opening. File 070 = entries 385-388, incl. the "
    "1958 republic-proclamation dates (Sudan Nov 24 ... Niger Dec 19) — "
    "constitutional-status dates, NOT clock changes; no rows follow. "
    "CRL 711346 = this Conover guide itself CONFIRMED and closed.]")
append_note("src_annuaire_bdl_1960_1961",
    " [Mop-up-228 Pass A (2026-11-11): arks RE-VERIFIED against the "
    "exact tz-list message — van Gent, '[tz] Error in the Annuaire du "
    "Bureau des Longitudes for 1923' (MYQEJMSXO2AIEZ3UIXZKMTTAIPY7KNT2, "
    "2025-07-22, 1:28 p.m. page header), NOT the other same-week message "
    "'[tz] Re: Annuaire ... as a useful source...' (TCGHFI2BFV5S225L4YF"
    "N344DG7DSZWJA), which contains no 1960/1961 ark. ANCHOR "
    "CORRECTION: scan f206 (1960) / f261 (1961) are pages of the 'heure "
    "d'ete' (DST-history) table, NOT the standard-time ('heure legale' / "
    "colonies) table — the live-browser leg must locate the standard-time "
    "table separately via the issue's table of contents, using f206/f261 "
    "only as a neighbourhood anchor (roughly f180-f230). Gallica was "
    "policy-blocked for browser.open in the text tier this run (no Ray "
    "ID; fetch-policy block, not retried) — the tables await the live-"
    "browser leg. No 1946-1956 or 1962 arks found; ark IDs are not "
    "sequential by year, so none can be derived by pattern.]")
append_note("src_msu_libguide_africana_microform",
    " [Mop-up-228 Pass C (2026-11-11): re-read in full — still NO reel "
    "count and NO reel-to-year mapping (contrast Chad/Ethiopia entries, "
    "which carry reel notes). MSU catalogue record 7036 re-tested once: "
    "HTTP 403 (upstream_access_rejected), same block as mop-227. The "
    "ProQuest 23-reel set (src_mop228_proquest_french_studies_catalog) "
    "gives no reel-by-reel list either, so 1946 = reels 20-21 stays an "
    "arithmetic estimate and MSU-set = ProQuest-set is unproven. "
    "Live-browser catalogue read staged.]")
append_note("src_crl_fog_database",
    " [Mop-up-228 Pass C (2026-11-11): digitised-set exclusion of "
    "Benin/Dahomey and Niger re-confirmed from three guides (UARK blog, "
    "IALS, Cornell — same ten-country list; Cornell's 'eleven' count "
    "discrepancy noted, list consistent). BUT the FOG union-list query "
    "itself was NEVER executed — no working query URL located in the "
    "text tier; live-browser leg staged. LoC Foreign Legal Gazettes "
    "Guide is interactive (map/dropdowns), not operable in the text "
    "tier; no lccn.loc.gov hits for either gazette.]")
print("OK: 6 registry notes appended")

# ---- 3. Verify nothing else changed in cities.json / registry.
assert cities == cities_before, "cities.json must be untouched this run"
for k, before in reg_before.items():
    after = reg[k]
    assert after == before or k in (
        "src_enssib_bnf_presse_aof_1982", "src_witherell_1967",
        "src_conover_1960", "src_annuaire_bdl_1960_1961",
        "src_msu_libguide_africana_microform", "src_crl_fog_database"), k
assert set(reg) == set(reg_before) | set(NEW)
print("OK: cities.json untouched; registry diff is exactly 4 new sources + 6 note appends")

# ---- Write back.
json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
open(CITIES, "a").write("\n")
json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
open(REG, "a").write("\n")

after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
after_sources = len(json.load(open(REG)))
assert after_keys == 814 and after_cities == 813, (after_keys, after_cities)
assert after_sources == 1869, after_sources
print(f"OK: cities {n_cities_before}->{after_cities} (+0), "
      f"sources {n_reg_before}->{after_sources} (+{len(NEW)}), "
      f"0 override rows changed, 0 merged-chain breaks expected")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.269.0] - 2026-11-11

Mop-up-228 (mop-227 AOF follow-through) via coordinator + 3 research passes + 1 parent live-browser session, all primary/PD/facts-only. 813 cities (+0), 1869 sources (+4), 0 override rows added, 0 row notes enriched, validate 13/13, 0 merged-chain breaks. HEADLINE — NO BRACKET MOVED, but two legs closed at catalogue level and the next live-browser round fully staged: Fol.Lc.12.357 CONFIRMED firsthand from the ENSSIB BnF press catalogue (JO Niger notice, pp. 41-42: no. 1 Jan 1933 - no. 344 Nov 1958; holdings 1933-37 lac. / 1938-46 lac. / 1947, 1948 (Inc.) 1949-1958) — the 1957-58 reading leg is bookable; BUT Fol.Ow 149 is NOT in that source (zero matches in the whole ENSSIB PDF) and must be re-verified against catalogue.bnf.fr before the 1959 JORN leg is booked. WHITMAN BL RECORD CLOSED: Astrolearn Bibliography p. 205 read in full — the 1949/1954-5 datings attach to other Whitman titles (Pluto; Planets series), not World Time Differences — no second edition evidenced; no digitised copy has appeared. ANNUAIRE 1960/1961 arks re-verified against the exact tz-list message (van Gent, '[tz] Error in the Annuaire du Bureau des Longitudes for 1923', MYQEJMSXO2AIEZ3UIXZKMTTAIPY7KNT2); anchor CORRECTED: scan f206/f261 are 'heure d'ete' (DST-history) pages, NOT the standard-time table — the live-browser leg must find the 'heure legale' table separately. HEADLINE — GALLICA BLOCKED AGAIN (parent leg 1): JO Soudan bpt6k9663740s (Ray IDs a58c88156affc071 / a58c89ee7e80105c) and JO Dahomey Colonie cb328020595 (a58c8a25bbc1105c / a58c8c065f49105c) — no coverage obtained; both legs remain open RETRY legs. HEADLINE — TEXT-TIER LEGS: Beito Dec 1949 USNI inventory of every table type in the revised 1950 American Nautical Almanac lists NO standard-time/place table — strengthens (does not close) the 1950 negative; 1947/1950 front-matter check still needs a live-browser read. CRL 711346 = Conover itself CONFIRMED and closed; CRL files 007/009/070 re-read in full (007 = Introduction tail, not a standalone Sources file; 1958 republic-proclamation dates are constitutional-status dates, not clock changes). Witherell '2,431 entries' figure NOT verified — do not cite as established. MSU JO Dahomey microfilm 7036 still gives no reel mapping (catalogue 403 again; ProQuest 23-reel set re-read verbatim; 1946 = reels 20-21 arithmetically consistent but unverified; MSU-set = ProQuest-set unproven). CRL FOG exclusion of Dahomey/Niger re-confirmed from three guides, but the FOG union-list query itself was never executed. LLMC post-1958 JO Dahomey run re-verified firsthand (UW-Madison record, sole online option LLMC, 6 Dec 1958-15 Nov 1975). CORRECTIONS: (a) Kati encoding confirmed a third time (mop-225, 6 rows) — the mop-227 summary's 'awaiting parent encode' line is wrong; do not repeat it. (b) COORDINATOR ERROR this run: the mop-228 spawn briefs carried the STALE western-Niger bracket (1959-12, 1960-01-01]; the correct bracket is (1960-11, ...] per CHANGELOG 0.268.0 — future briefs must use (1960-11, ...]. (c) Fol.Ow 149 provenance flagged (see headline). (d) Witherell entry count unverified (see above). Next legs: live browser — Gallica Annuaire 1960 (bpt6k9651481s) 'heure legale' table, then 1961 (bpt6k9656689b); HathiTrust Air Almanac 1961/1962 JA-AP (uiug.30112106762153 / uiug.30112106762187); BnF catalogue verification of Fol.Ow 149, then JO Niger reading leg (Fol.Lc.12.357 for 1957-58); Gallica title browsing for 1946-56/1962 Annuaire arks (1956 highest value); HathiTrust Witherell/Conover viewers + CRL record page file list; MSU catalogue record 7036 reel notes; American Nautical Almanac 1947/1950 front-matter check; CRL FOG query + LoC Guide lookup; subscribing-library in-LLMC title search. Findings: hidden_files/mop228-{A,B,C}-findings.json, mop228-summary.json, mop228-browser1-gallica-findings.json; encoder: tools/mop228_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.268.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.269.0 prepended")
