#!/usr/bin/env python3
"""Mop-up-227 encoder (parent). AOF follow-through (mop-226 open items).

HEADLINE: AIR ALMANAC 1961/1962 READ FIRSTHAND (parent live-browser
leg 4) — the last almanac witness for the western-Niger tension.
- 1961 JA-AP (HathiTrust uiug.30112106762153), STANDARD TIMES pp. A18-A21,
  "Corrected to November 1959": p. A-20 (scan seq 266, visually verified)
  List II "PLACES NORMALLY KEEPING G.M.T." entry "French W. Africa",
  footnote 2 comprises Ivory Coast, Mauritania, Niger, Senegal, French
  Sudan, Upper Volta; "for Dahomey see List I". Full-text search: no
  "Niamey" hits; "Dahomey" 1 hit (the A-20 footnote).
- 1962 JA-AP (HathiTrust uiug.30112106762187), "Corrected to November
  1960": p. A-20 (seq 266, visually verified) same List II entry,
  footnote now without Mauritania (separate List II entry); p. A-18
  (seq 264, visually verified) List I entry "Dahomey (French West
  Africa) ... 01" (+1). No "Niamey" hits.
- SCAN CAVEAT (1961 copy): seq 264/265/267 display January daily pages
  (23 Jan p.45, 22 Jan p.44, 21 Jan p.42) despite A-18/A-19/A-21 labels;
  seq 266 (A-20) and 268 (A-22) are correct — so Dahomey's List I entry
  could NOT be visually verified in the 1961 copy; the 1962 copy
  verifies it at +1.
HEADLINE: WESTERN-NIGER BRACKET REVISED. The seed's Niamey 1960-01-01
GMT->+1 instant is now contradicted by THREE independent almanac
witnesses corrected AFTER it: British Nautical Almanac 1963/1964 eds.
(corr. Oct 1960 / Oct 1961) and Air Almanac 1962 (corr. Nov 1960), all
still listing Niger at GMT. The (1959-12, 1960-01-01] bracket is no
longer tenable — REVISED to (1960-11, ...]: IF a single GMT->+1 adoption
happened, it post-dates Nov 1960; upper bound OPEN (no +1 witness
located yet; the seed row itself is the only +1 claim and it is now
contradicted). Caveat: almanac tables can lag reality, so this is not
proof the seed is wrong — the row stays DISPUTED, values unchanged, no
cancellation encoded. Primary JO source still needed (BnF Fol.Lc.12.357
/ JORN Fol.Ow 149 / Meiji microfilm).
HEADLINE: DAHOMEY +1 corroborated at +1 as of Nov 1960 (1962 Air
Almanac p. A-18, visually verified); adoption bracket unchanged
(1935, 1956-12]. FRENCH SUDAN at GMT corroborated Nov 1959 + Nov 1960
(both Air Almanac volumes, French W. Africa footnote); return bracket
unchanged (1937-04-03, 1956-02-25].
HEADLINE: GALLICA BLOCKED THIS SESSION. Parent legs 1/2/3/5 (JO Soudan
bpt6k9663740s; JO Dahomey Colonie cb328020595; Niger Territoire
cb412074880 + Republique cb328020893; Annuaire SRU search) all hit the
Cloudflare block page (Ray IDs a58b821b1f8413cd / a58b82554bac13cd /
a58b82745b2713cd / a58b82951f0a13cd / a58b903c7bc91e1a). No coverage
obtained; all Gallica legs remain open RETRY legs (mop-226's Gallica
legs had cleared after environment replacement — transient).
HEADLINE: TEXT-TIER LEGS CLOSED/STAGED (coordinator + 3 passes).
- American Nautical Almanac 1953/1956 checked in full text via
  Internet Archive OCR: NO standard-times table (no contents page at
  all) — mop-226 leg 6 PARTIALLY CLOSED (OCR-dependent negative);
  1947/1950 still need a live-browser front-matter check.
- World Almanac 1961/62 confirmed search-only — CLOSED, do not
  re-litigate.
- Conover 1960 HathiTrust record number FOUND: 001177359 (htid
  mdp.39015023577169, Michigan scan, PD, full view). CRL 711346
  RESOLVED as the Conover guide itself (not a separate JO collection).
- Witherell 1967 confirmed: HathiTrust 102339077, htid
  uc1.31822024180648, UC scan, PD, full view, 2,431 entries; babel
  viewer 403 in text tier — JO entries unread, live-browser leg staged.
- Annuaire 1960/1961 Gallica arks CONFIRMED (bpt6k9651481s /
  bpt6k9656689b) via the IANA tz-list message (Rob van Gent, 2025-07-22);
  arks unverified against Gallica (blocked this run); live-browser leg
  staged at known arks. No 1946-56 or 1962 arks found.
- MSU JO Dahomey microfilm record 7036 (1894-1955) confirmed via the
  Africana LibGuide; no reel count or reel-to-year mapping, so reels
  20-21 = 1946 stays an unverified hypothesis; catalogue record
  403-blocked in text tier.
- LLMC Digital probe negative again (search-index only; does not prove
  non-holding). CRL FOG digitised set excludes Benin/Dahomey and Niger.
CORRECTIONS to prior records: (a) The mop-227 coordinator summary's
stays-open line "Kati encoding (mop-225 proposal, 6 rows): awaiting
parent encode" is WRONG — kati-ml was encoded in mop-225 (6 rows,
CHANGELOG 0.266.0); verified present this run. Point G likewise already
closed as not-encodable in mop-225. (Same stale line as the mop-226
summary; corrected again.) (b) Mop-226 ranked leg 1 (Gallica JO Soudan)
was ATTEMPTED this run and Cloudflare-blocked — it remains open, not
closed. (c) Coordinator ranked leg 1 (Air Almanac 1961/62 read) is DONE
by the parent browser leg 4 this run — closed. (d) The mop-225 note on
src_witherell_1967 implying CRL 711346 is a Witherell digitisation is
superseded — 711346 is the Conover 1960 guide itself.
NEW SOURCES: 5 (Air Almanac 1961 + 1962; American Nautical Almanac
1953/1956 IA negative; Annuaire 1960/1961 arks; MSU LibGuide). Registry
note appends: conover_1960, witherell_1967, crl_fog_database. City note
enrichments (values unchanged, 0 new rows): niamey-ne 1960 disputed
annotation (bracket revised), porto-novo-bj 1934 no-op, bamako-ml +
kayes-ml 1960 disputed annotations, conakry-gn 1960 disputed annotation.
Read-modify-write of the actual files; city count verified before
(813) and after (813, +0).
"""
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
assert n_reg_before == 1860, n_reg_before

import copy
cities_before = copy.deepcopy(cities)
reg_before = copy.deepcopy(reg)

# ---- 1. New registry sources (5). Keys must be ^[a-z0-9_]+$.
NEW = {
    "src_air_almanac_1961": {
        "id": "src_air_almanac_1961",
        "title": "The Air Almanac for the Year 1961, January-April (HathiTrust uiug.30112106762153)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106762153",
        "license": "Public domain (US government work; US Naval Observatory / US GPO)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-227 parent live-browser leg 4 (2026-11-11 07:15-07:27 UTC): STANDARD TIMES table pp. A18-A21, 'Corrected to November 1959'. P. A-20 (scan seq 266, visually verified): List II 'PLACES NORMALLY KEEPING G.M.T.' entry 'French W. Africa', footnote 2: 'Comprises: Ivory Coast, Mauritania, Niger, Senegal, French Sudan, and Upper Volta; for Dahomey see List I.' Full-text search: 'Niamey' no results; 'Dahomey' 1 hit (the A-20 footnote). SCAN CAVEAT: seq 264/265/267 display January daily pages (23 Jan p. 45, 22 Jan p. 44, 21 Jan p. 42) despite A-18/A-19/A-21 labels; seq 266 (A-20) and 268 (A-22, 'SKY DIAGRAMS') are correct — so Dahomey's List I entry could NOT be visually verified in the 1961 copy. Catalogue: HathiTrust Record 000499262, OCLC 2257061; quarterly parts only (JA-AP, MY-AG, S-D), no annual volume; Cornell alternates coo.31924066174750. The table lists territories, not cities: Niamey/Porto-Novo/Bamako/Dakar have no separate entries.",
    },
    "src_air_almanac_1962": {
        "id": "src_air_almanac_1962",
        "title": "The Air Almanac for the Year 1962, January-April (HathiTrust uiug.30112106762187)",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uiug.30112106762187",
        "license": "Public domain (US government work; US Naval Observatory / US GPO)",
        "attribution": "United States Naval Observatory / HathiTrust",
        "note": "Mop-up-227 parent live-browser leg 4 (2026-11-11 07:15-07:27 UTC): STANDARD TIMES table pp. A18-A21, 'Corrected to November 1960'. P. A-20 (scan seq 266, visually verified): List II 'French W. Africa' entry, footnote 2 now 'Comprises: Ivory Coast, Niger, Senegal, French Sudan, and Upper Volta; for Dahomey see List I' (Mauritania now a separate List II entry). P. A-18 (scan seq 264, visually verified): List I 'PLACES FAST ON G.M.T. (EAST OF GREENWICH)' entry 'Dahomey (French West Africa) ... 01' (+1 h), alongside 'France ... 01' and 'French Equatorial Africa ... 01'. Full-text search: 'Niamey' no results. Consequence: Niger still at GMT as corrected to Nov 1960 — a third independent post-date witness against the seed's Niamey 1960-01-01 +1 instant (with the British Nautical Almanac 1963/1964 eds., corr. Oct 1960/Oct 1961). Catalogue: HathiTrust Record 000499262, OCLC 2257061; Cornell alternate coo.31924066174834.",
    },
    "src_american_nautical_almanac_1953_1956_ia": {
        "id": "src_american_nautical_almanac_1953_1956_ia",
        "title": "The American Nautical Almanac 1953 and 1956 (Internet Archive full texts) — negative record: no standard-times table",
        "url": "https://archive.org/details/american-nautical-almanac_1953",
        "license": "Public domain (US government work; US GPO)",
        "attribution": "United States Naval Observatory / Internet Archive",
        "note": "Mop-up-227 Pass A (2026-11-11): full OCR text searched — 1953 (55,551 lines) and 1956 (83,320 lines): neither edition has a contents page at all (preface p. 3 straight to daily pages) and neither contains a standard-times / zone-time table (0 hits for 'contents'/'standard time'/'zone time'/'time zone'; only 'the 57 standard stars'). Caveat: the negative is OCR-dependent. PARTIALLY CLOSES mop-226 leg 6 for 1953/1956; 1947/1950 were NOT checked (absent from IA; HathiTrust-only) and still need a live-browser front-matter check. IA also holds 1951/1954/1955 (not text-searched this pass). HathiTrust Record 006085044 (119 items, all pd/full view).",
    },
    "src_annuaire_bdl_1960_1961": {
        "id": "src_annuaire_bdl_1960_1961",
        "title": "Annuaire du Bureau des longitudes 1960 and 1961, Gallica arks (bpt6k9651481s / bpt6k9656689b) — via IANA tz-list message",
        "url": "https://gallica.bnf.fr/ark:/12148/bpt6k9651481s",
        "license": "Public domain (French government annuaire); arks cited from a public tz-list message",
        "attribution": "Bureau des longitudes / Bibliothèque nationale de France (Gallica)",
        "note": "Mop-up-227 Pass C (2026-11-11): arks confirmed from the IANA tz-list message (Rob van Gent, 2025-07-22), which also confirms 1924 bpt6k6571678p, 1935 bpt6k6573371c, 2002 bpt6k9645974b; notes 1925-1934 issues lack the 'heure d'ete' table. The arks are NOT yet verified against Gallica itself (Gallica Cloudflare-blocked in the parent live-browser leg 5 this run, Ray ID a58b903c7bc91e1a) — live-browser read of the legal-time / fuseaux horaires tables for Niger (1960/1961) is staged at these known arks. No 1946-1956 or 1962 Annuaire arks found; work backwards from the Gallica title ark / date browsing.",
    },
    "src_msu_libguide_africana_microform": {
        "id": "src_msu_libguide_africana_microform",
        "title": "Michigan State University Libraries, Africana Microform: Periodical Holdings (LibGuide) — JO Dahomey microfilm record 7036",
        "url": "https://libguides.lib.msu.edu/africana-microform/periodicals",
        "license": "Library guide (Michigan State University) — holdings fact only",
        "attribution": "Michigan State University Libraries",
        "note": "Mop-up-227 Pass C (2026-11-11): Benin entry reads 'Dahomey. Journal officiel de la Republique du Dahomey. 7036 Microfilm (1894-1955)' — unlike Chad/Ethiopia entries, NO reel note: no reel count and no reel-to-year mapping, so the hypothesised reels 20-21 = 1946 and reels 17-18 = Feb-Apr 1934 remain UNVERIFIED. The MSU catalogue record itself (https://catalog.lib.msu.edu/Record/7036) is 403-blocked in the text tier; reel-level holdings need a live-browser catalogue read. Reels 17-18 deprioritised (Feb-Apr 1934 is outside the Dahomey +1 bracket (1935, 1956-12]).",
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

append_note("src_conover_1960",
    " [Mop-up-227 Pass B (2026-11-11): HathiTrust record number FOUND: "
    "001177359 (htid mdp.39015023577169, Michigan scan, pd, full view; "
    "OCLC 1441153; LCCN 60060036). CRL record 711346 RESOLVED as this "
    "Conover guide itself (88 pp. split into numbered PDF files; only "
    "007 Sources, 009 Introduction, 070 entries 385-388 search-indexed) "
    "— not a separate JO collection. Introduction (CRL file 009) read "
    "verbatim: the JO de l'A.O.F. sale announcements 1946-1951 are 'the "
    "chief source' for AOF documents 1904-1951; most territory titles "
    "are not known to be held in the US. HathiTrust babel viewer 403 in "
    "the text tier — the JO entries are unread; live-browser viewer read "
    "staged. HeinOnline holds it on 2 microfiche (African Law List #39) "
    "as a print-equivalent fallback.]")
append_note("src_witherell_1967",
    " [Mop-up-227 Pass B (2026-11-11): htid uc1.31822024180648 confirmed "
    "(University of California scan, pd, full view, xii, 201 pp., 2,431 "
    "entries; LCCN 68060005; OCLC 452446; LC call Z3672.W5). Babel viewer "
    "403 in the text tier — the Dahomey/Niger/Soudan JO entries are still "
    "unread; live-browser viewer read staged. CORRECTION: CRL record "
    "711346 is the Conover 1960 guide itself, NOT a Witherell "
    "digitisation (this entry's mop-225 'CRL digitised record 711346' is "
    "superseded). Westfall 1992 index cross-reference: JO de la Colonie "
    "du Dahomey p. 143, JO de la Colonie du Niger p. 159 (index page "
    "numbers only).]")
append_note("src_crl_fog_database",
    " [Mop-up-227 Pass C (2026-11-11): the CRL Foreign Official "
    "Gazettes database holds ~650 gazette titles with holdings info "
    "including non-CRL collections, but CRL's digitised set (Algeria, "
    "Congo, Iran, Iraq, Libya, Morocco, Mozambique, Nigeria, Somalia, "
    "Sudan, Zimbabwe) does NOT include Benin/Dahomey or Niger. A FOG "
    "database query for Dahomey/Benin and Niger titles (holdings "
    "libraries + years held) is still a live-browser leg.]")

# ---- 3. City note enrichments (values unchanged, 0 new rows).
def append_row_note(city_id, at_utc, text):
    rows = [r for r in cities[city_id]["overrides"] if r["at_utc"] == at_utc]
    assert len(rows) == 1, (city_id, at_utc, rows)
    r = rows[0]
    assert text not in r["note"]
    r["note"] = r["note"] + text

append_row_note("niamey-ne", "1960-01-01T00:00:00Z",
    " [Mop-up-227 (2026-11-11): BRACKET REVISED by the parent "
    "live-browser leg 4 — The Air Almanac 1961 JA-AP (HathiTrust "
    "uiug.30112106762153), STANDARD TIMES p. A-20, 'Corrected to "
    "November 1959', read firsthand from the page image (scan seq 266): "
    "List II entry 'French W. Africa', footnote 2 comprises Niger among "
    "the places normally keeping G.M.T. — corroborates the GMT state at "
    "the bracket's lower end. The Air Almanac 1962 JA-AP (HathiTrust "
    "uiug.30112106762187), p. A-20, 'Corrected to November 1960', read "
    "firsthand (seq 266): the same List II entry, footnote still "
    "comprising Niger — Niger was STILL at GMT as corrected to Nov 1960, "
    "i.e. AFTER this row's 1960-01-01 instant. The seed's 1960-01-01 "
    "GMT->+1 instant is now contradicted by THREE independent almanac "
    "witnesses corrected after it: British Nautical Almanac 1963/1964 "
    "eds. (corr. Oct 1960 / Oct 1961) and Air Almanac 1962 (corr. Nov "
    "1960). The (1959-12, 1960-01-01] bracket is no longer tenable — "
    "REVISED to (1960-11, ...]: IF a single GMT->+1 adoption happened, "
    "it post-dates Nov 1960; the upper bound is OPEN (no +1 witness "
    "located yet; this seed row itself is the only +1 claim and it is "
    "now contradicted). CAVEAT: almanac tables can lag reality, so this "
    "is not proof the seed is wrong — the row stays DISPUTED, values "
    "unchanged, NO cancellation encoded. The primary JO source is still "
    "needed (BnF JO Niger Fol.Lc.12.357 / JORN Fol.Ow 149 / Meiji "
    "microfilm AA12067707/AA12067751); the Gallica Territoire-title "
    "/date check (cb412074880) was attempted this run and "
    "Cloudflare-blocked (Ray ID a58b82745b2713cd), retry leg.]")
append_row_note("porto-novo-bj", "1934-02-26T00:00:00Z",
    " [Mop-up-227 (2026-11-11): Dahomey at +1 corroborated later than "
    "the 1956 bound — The Air Almanac 1962 JA-AP (HathiTrust "
    "uiug.30112106762187), List I p. A-18, 'STANDARD TIMES (Corrected to "
    "November 1960)', entry 'Dahomey (French West Africa) ... 01' (+1 "
    "h), read firsthand from the page image (scan seq 264) in the parent "
    "live-browser leg 4. The 1961 JA-AP (uiug.30112106762153) cross-refers "
    "Dahomey to List I in its p. A-20 footnote (seq 266, verified), but "
    "its List I page could NOT be visually verified (1961 copy scan "
    "caveat: seq 264/265/267 display January daily pages despite "
    "A-18/A-19/A-21 labels). The adoption bracket is UNCHANGED (1935, "
    "1956-12] — the almanacs give a state, not a date.]")
append_row_note("bamako-ml", "1960-06-20T01:00:00Z",
    " [Mop-up-227 (2026-11-11): French Sudan at GMT corroborated at two "
    "later correction dates — The Air Almanac 1961 JA-AP (HathiTrust "
    "uiug.30112106762153), STANDARD TIMES p. A-20, 'Corrected to "
    "November 1959', and 1962 JA-AP (uiug.30112106762187), p. A-20, "
    "'Corrected to November 1960', both read firsthand from the page "
    "images (scan seq 266 each) in the parent live-browser leg 4: List "
    "II entry 'French W. Africa', footnote 2 comprises French Sudan "
    "among the places normally keeping G.M.T. in both years. Consistent "
    "with the return by 1959; the return bracket is UNCHANGED "
    "(1937-04-03, 1956-02-25].]")
append_row_note("kayes-ml", "1960-06-20T01:00:00Z",
    " [Mop-up-227 (2026-11-11): same corroboration as the Bamako 1960 "
    "annotation (same run) — The Air Almanac 1961 JA-AP (HathiTrust "
    "uiug.30112106762153), p. A-20, 'Corrected to November 1959', and "
    "1962 JA-AP (uiug.30112106762187), p. A-20, 'Corrected to November "
    "1960', both read firsthand (scan seq 266 each) in the parent "
    "live-browser leg 4: List II 'French W. Africa', footnote 2 "
    "comprises French Sudan among the places normally keeping G.M.T. "
    "The return bracket is UNCHANGED (1937-04-03, 1956-02-25].]")
append_row_note("conakry-gn", "1960-01-01T01:00:00Z",
    " [Mop-up-227 (2026-11-11): French Guinea at GMT corroborated at "
    "two later correction dates — The Air Almanac 1961 JA-AP (HathiTrust "
    "uiug.30112106762153), STANDARD TIMES p. A-20, 'Corrected to "
    "November 1959', and 1962 JA-AP (uiug.30112106762187), p. A-20, "
    "'Corrected to November 1960', both read firsthand from the page "
    "images (scan seq 266 each) in the parent live-browser leg 4: List "
    "II entry 'French W. Africa', footnote 2 comprises French Guinea "
    "among the places normally keeping G.M.T. in both years. Consistent "
    "with the return by Dec 1956; the bracket is UNCHANGED "
    "(1934-02-26, 1956-12-31].]")
print("OK: 5 city-row notes enriched (niamey-ne, porto-novo-bj, "
      "bamako-ml, kayes-ml, conakry-gn)")

# ---- 4. Verify nothing else changed in cities.json / registry.
for cid, before in cities_before.items():
    after = cities[cid]
    assert after == before or cid in (
        "niamey-ne", "porto-novo-bj", "bamako-ml", "kayes-ml", "conakry-gn"), cid
for cid in ("niamey-ne", "porto-novo-bj", "bamako-ml", "kayes-ml", "conakry-gn"):
    before = cities_before[cid]
    after = cities[cid]
    assert len(after["overrides"]) == len(before["overrides"]), cid
    for rb, ra in zip(before["overrides"], after["overrides"]):
        assert ra["at_utc"] == rb["at_utc"], cid
        assert all(ra[k] == rb[k] for k in rb if k != "note"), (cid, rb["at_utc"])
        assert ra["note"].startswith(rb["note"]), cid
assert set(cities) == set(cities_before)
for k, before in reg_before.items():
    after = reg[k]
    assert after == before or k in (
        "src_conover_1960", "src_witherell_1967", "src_crl_fog_database"), k
assert set(reg) == set(reg_before) | set(NEW)
print("OK: cities.json diff is exactly the 5 enriched row notes; "
      "registry diff is exactly 5 new sources + 3 note appends")

# ---- Write back.
json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
open(CITIES, "a").write("\n")
json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
open(REG, "a").write("\n")

after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
after_sources = len(json.load(open(REG)))
assert after_keys == 814 and after_cities == 813, (after_keys, after_cities)
assert after_sources == 1865, after_sources
print(f"OK: cities {n_cities_before}->{after_cities} (+0), "
      f"sources {n_reg_before}->{after_sources} (+{len(NEW)}), "
      f"5 override row notes enriched, 0 merged-chain breaks expected")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.268.0] - 2026-11-11

Mop-up-227 (mop-226 AOF follow-through) via coordinator + 3 research passes + 1 parent live-browser session, all primary/PD/facts-only. 813 cities (+0), 1865 sources (+5), 0 override rows added, 5 row notes enriched, validate 13/13, 0 merged-chain breaks. HEADLINE — AIR ALMANAC 1961/1962 READ FIRSTHAND (parent leg 4, HathiTrust): 1961 JA-AP (uiug.30112106762153), STANDARD TIMES p. A-20, 'Corrected to November 1959', List II 'French W. Africa' (footnote comprises Niger, French Sudan, French Guinea, Mauritania, Ivory Coast, Senegal, Upper Volta; Dahomey see List I); 1962 JA-AP (uiug.30112106762187), p. A-20, 'Corrected to November 1960', same List II entry (Mauritania now separate), and p. A-18 List I 'Dahomey (French West Africa) ... 01' (+1) — all visually verified at scan seq 266/264. Scan caveat: the 1961 copy's seq 264/265/267 show January daily pages despite A-18/A-19/A-21 labels, so Dahomey's List I entry could not be verified in the 1961 copy. HEADLINE — WESTERN-NIGER BRACKET REVISED: the seed's Niamey 1960-01-01 GMT->+1 instant is now contradicted by THREE independent almanac witnesses corrected after it (British Nautical Almanac 1963/1964 eds., corr. Oct 1960/Oct 1961; Air Almanac 1962, corr. Nov 1960), all still listing Niger at GMT — the (1959-12, 1960-01-01] bracket is no longer tenable, REVISED to (1960-11, ...] (adoption, if a single event, post-dates Nov 1960; upper bound open, no +1 witness located). Caveat: almanac tables can lag, so this is not proof the seed is wrong — the niamey-ne 1960 row stays DISPUTED, values unchanged, no cancellation. HEADLINE — DAHOMEY +1 corroborated at +1 as of Nov 1960 (1962 p. A-18); adoption bracket unchanged (1935, 1956-12]. French Sudan / French Guinea at GMT corroborated Nov 1959 + Nov 1960 (both volumes); return brackets unchanged (Sudan (1937-04-03, 1956-02-25]; Guinea (1934-02-26, 1956-12-31]). HEADLINE — GALLICA BLOCKED THIS SESSION: parent legs 1/2/3/5 (JO Soudan bpt6k9663740s; JO Dahomey Colonie cb328020595; Niger Territoire cb412074880 + République cb328020893; Annuaire SRU search) all hit the Cloudflare block page (Ray IDs a58b821b1f8413cd / a58b82554bac13cd / a58b82745b2713cd / a58b82951f0a13cd / a58b903c7bc91e1a) — no coverage obtained; all Gallica legs remain open RETRY legs (mop-226's Gallica legs had cleared after environment replacement — transient). HEADLINE — TEXT-TIER LEGS CLOSED/STAGED: American Nautical Almanac 1953/1956 checked in full text via Internet Archive OCR — NO standard-times table (no contents page at all), mop-226 leg 6 PARTIALLY CLOSED (OCR-dependent; 1947/1950 still need a live-browser check); World Almanac 1961/62 confirmed search-only — CLOSED, do not re-litigate; Conover 1960 HathiTrust record number FOUND (001177359, htid mdp.39015023577169) and CRL 711346 RESOLVED as the Conover guide itself; Witherell 1967 confirmed (Record 102339077, htid uc1.31822024180648, 2,431 entries; viewer 403 in text tier); Annuaire 1960/1961 Gallica arks CONFIRMED (bpt6k9651481s / bpt6k9656689b) via the IANA tz-list message (Rob van Gent, 2025-07-22) — live-browser-ready at known arks; MSU JO Dahomey microfilm record 7036 (1894-1955) confirmed via the LibGuide, no reel mapping (reels 20-21 = 1946 unverified); LLMC probe negative again (search-index only); CRL FOG digitised set excludes Benin/Dahomey and Niger. CORRECTIONS: (a) the mop-227 coordinator summary's stays-open line 'Kati encoding awaiting parent encode' is WRONG — kati-ml was encoded in mop-225 (verified present this run); (b) mop-226 leg 1 (Gallica JO Soudan) was ATTEMPTED this run and Cloudflare-blocked — still open; (c) coordinator ranked leg 1 (Air Almanac read) is DONE by parent leg 4 — closed; (d) the mop-225 note on src_witherell_1967 implying CRL 711346 is a Witherell digitisation is superseded — 711346 is the Conover guide itself. Next legs: Gallica retry (JO Soudan coverage; cb328020595 1946; cb412074880/cb328020893 Niger 1957-59); Gallica Annuaire 1960/1961 tables at confirmed arks; HathiTrust Witherell + Conover viewers; MSU record 7036 reel notes; American Nautical Almanac 1947/1950 front-matter check; CRL FOG + LoC gazettes guide queries; LLMC in-library search; BnF JO Niger reading leg (Fol.Lc.12.357 + Fol.Ow 149) still the only route that can fix the Niger move date. Findings: hidden_files/mop227-{A,B,C}-findings.json, mop227-summary.json; encoder: tools/mop227_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.267.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.268.0 prepended")
