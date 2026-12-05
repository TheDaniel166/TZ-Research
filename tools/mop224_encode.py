#!/usr/bin/env python3
"""Mop-up-224 encoder (parent). AOF follow-through (mop-223 open items).

HEADLINE: KOULIKORO ENCODED. The 29 Oct 1936 DST decision covers Koulikoro
explicitly (named in the title and Art. 1er: "l'agglomération urbaine de
Bamako-Koulouba-Point G-Kati-Koulikoro"). Since Koulikoro was GMT (2e ZONE)
from 1 Jan 1912, its DST pair is 0 -> +3600 -> 0, NOT Bamako's
-3600 -> 0 -> -3600. New city koulikoro-ml (GeoNames 2454530, verified by a
parent live-browser leg on geonames.org — PPLA, 12.86273 / -7.55985, pop.
64,128), 6 override rows: T11 marker (LMT -1814s), 1912 GMT adoption
(probable), 1934 no-op (certain), 1936-37 DST pair (certain), 1960 no-op
(certain). Instants: advance at local midnight Nov 1-2 under GMT =
1936-11-02T00:00:00Z; retard at local midnight Apr 3-4 under +1 =
1937-04-03T23:00:00Z — each exactly 1h earlier in UTC than Bamako's pair,
because Koulikoro's base/DST offsets are each 1h ahead. Art. 3 excepts the
Koulikoro post office and the Dakar-Niger railway (institutional carve-out,
noted, not encoded) — same treatment as Bamako.

DAHOMEY +1 (Pass B): bracket UNCHANGED (1935, 1956-12]. Two new findings:
(1) the British Library HOLDS Whitman "World Time Differences" — Astrolearn
p. 205 fn [9], "B.L. gives 1965" — a second holding independent of UCLA
(Eggert's c. 1993 sighting remains the only UCLA evidence); no shelfmark
yet — top live-browser leg is BL Explore. (2) UCLA Document Delivery does
NOT copy books — the mop-223 staged ILL text was wrong on the route; a
non-UC researcher must go through their own library's ILL as a loan, or via
SRLF (OCLC/ALA form). ILL draft rewritten accordingly (findings file).
JO du Dahomey: ProQuest entry re-verified verbatim (23 reels; supplements
1953-1956); NO reel-by-reel contents list exists — 1946 ≈ reels 20-21,
Feb-Apr 1934 ≈ reels 17-18 are ARITHMETIC ESTIMATES ONLY (±1 reel), to be
verified via ProQuest's contents list or a holding library. All new
digitised routes negative with receipts (Gallica, OldNews, Retronews,
Geneanet, archive.org, Google Books, BnF, ANB). EAP1055 is court records,
not the JO. Westfall pp. 143-145 body text unread (OCR scrambled; download
leg staged).

WESTERN NIGER + FRENCH-SUDAN RETURN (Pass C): brackets UNCHANGED
(western Niger (1956-12, 1960-01-01]; French-Sudan return (1937-04-03,
1956-02-25]). Both now have EXACT physical reading targets and no digitised
shortcut. BIG RESULT: the BnF press catalogue (ENSSIB 1982, catalogue
pp. 40-42, read verbatim) holds the FULL JO AOF run in print — new series
1905-1959, weekly, nos. 1-3049, call number Fol.Lc.12.341 (plus the
1895-1900 title variant under the same number). No digitised JO AOF exists
anywhere found (Gallica, HathiTrust, Sudoc, Persée, CRL, archive.org,
Odyssée all negative). CORRECTION to mop223-C: the CRL inventory (record
314531) has a second file, 027.pdf (cartons 1D/3-1 to 3-4), which that pass
never read — it adds JO AOF 1938-1956 and 1942-1958 and JO Soudan 1938-1956
and 1956-1959 in CRL physical cartons. Both inventory files now read
verbatim. JO Niger 1957-59: BnF print only (Fol.Lc.12.357, 1949-1958;
JORN Fol.Ow 149, 1959) + Meiji ACRPP microfilm (CiNii AA12067707,
AA12067751); title chain completed/corrected (no. 1 = Jan 1933; "Colonie du
Niger" from no. 39 of 1934; "Territoire" from [1949]; "République" from
no. 345, 31 Dec 1958; numbering restarts Jan 1959). No CiNii/ACRPP
microfilm exists for the 1934-49 "colonie" years — BnF print is the only
route there. JO Soudan 1956-58 digitised on Gallica (already fully
enumerated for time content in mop223-browser9 — no permanent return
instrument); 1959-60 print only (BnF Fol.O3w 134 / Fol.Ow 135; CRL
cartons). GAP FLAGGED: Apr-Dec 1937 JO AOF exists only at BnF print (CRL's
1930s JO AOF jumps from 1932 to 1938-1956), so the return-act reading leg
must start at BnF for that window.

New sources: 4 (ENSSIB BnF press catalogue 1982; CRL inventory record
314531; CiNii JO Niger Territory 1949-58; CiNii JO Niger République
1958-59). Registry note updates: Whitman (BL holding + ILL-route
correction), Dahomey JO microfilm (re-verified + reel estimates labelled),
1936 DST decision (Koulikoro now encoded), Niger 1933-34 microfilm
(title-chain correction).
Read-modify-write of the actual files; city count verified before (811)
and after (812, +1).
"""
import json
import os
import sys
from pathlib import Path

DB = Path(__file__).resolve().parents[1]
CITIES = DB / "data" / "cities.json"
ZONES = DB / "data" / "zones.json"
REG = DB / "sources" / "registry.json"

cities = json.load(open(CITIES))
zones = json.load(open(ZONES))
reg = json.load(open(REG))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
assert n_keys_before == 812 and n_cities_before == 811, (n_keys_before, n_cities_before)
assert n_reg_before == 1833, n_reg_before

ARRETE11 = "src_jo_guinee_1911_ponty_arrete_19110922"
ARRETE34 = "src_jo_soudan_1934_brevie_arrete_19340226"
DST1936 = "src_jo_soudan_1936_dst_decision_19361029"
ALMANAC = "src_american_nautical_almanac_1959"
T11 = "src_t11_lmt_longitude"

# ---- Seed sanity: Africa/Bamako zone rows being corrected.
def zone_row(zone, at):
    rows = [t for t in zones[zone]["transitions"] if t["at_utc"] == at]
    assert len(rows) == 1, (zone, at, rows)
    return rows[0]

assert zone_row("Africa/Bamako", "1912-01-01T00:32:00Z")["offset_after_s"] == 0
assert zone_row("Africa/Bamako", "1934-02-26T00:00:00Z")["offset_after_s"] == -3600
assert zone_row("Africa/Bamako", "1960-06-20T01:00:00Z")["offset_after_s"] == 0
assert "koulikoro-ml" not in cities

# ---- New registry sources.
NEW_SOURCES = [
    {
        "id": "src_enssib_bnf_presse_aof_1982",
        "title": "Presse en Afrique occidentale française des origines aux indépendances, et conservée à la bibliothèque [nationale] (ENSSIB mémoire, 15 June 1982) — catalogue pp. 40-42: Journal officiel de l'Afrique occidentale française, du Niger, du Soudan, du Dahomey",
        "url": "https://www.enssib.fr/bibliotheque-numerique/documents/63203-presse-en-afrique-occidentale-francaise-des-origines-aux-independances-et-conservee-a-la-bibliotheque.pdf",
        "license": "lead-only (bibliographic catalogue; holdings facts cited, no text reproduced)",
        "attribution": "ENSSIB / Bibliothèque nationale de France",
        "note": "Mop-up-224 Pass C (2026-11-10): BnF press catalogue, catalogue pp. 40-42 + alphabetical index p. 64, read verbatim from the PDF text layer (OCR-garbled in places; call numbers cross-checked against the CiNii records). KEY HOLDINGS: Journal officiel de l'Afrique occidentale française, new series, weekly, no. 1 (7 Jan 1905) - no. 3049 (15 Aug 1959), Saint-Louis, BnF Fol.Lc.12.341, 1905-1959 with lacunae (extent unspecified); plus the 1895-1900 title variant (40e année no. 2088, 19 Oct 1895 - 45e année no. 274, 27 Dec 1900) under the same call number. JO du Niger: Fol.Lc.12.357 (1933-1937 lac., 1938-1946 lac., 1949-1958) + JORN Fol.Ow 149 (1959 nos. 1-20, 1960 nos. 1-10). JO du Soudan français: 16e année no. 350 (15 Feb 1921) - 54e année no. 1402 (24 Nov 1958), Bamako, BnF Fol.Lc.12.367 (1921) + Fol.Lc.349 (1922-1958); successor JO de la République soudanaise from no. 1, 24 Nov 1958 (Fol.O3w 134); JO de la Fédération du Mali Fol.Ow 135 (1959 nos. 1-40). No digitisation note attaches to any of these notices: print only. CORRECTS mop223-B ('no BnF catalogue or Sudoc record surfaced' for JO AOF — the record exists; the 'not in Gallica' conclusion stands).",
    },
    {
        "id": "src_crl_inventory_314531",
        "title": "Center for Research Libraries, record 314531: inventory of the physical carton collection 'Journaux officiels de l'Afrique occidentale française et du Soudan français' (files 027.pdf + 028.pdf, cartons 1D/3-1 to 1D/3-10)",
        "url": "https://digitalcollections.crl.edu/nanna/record/314531",
        "license": "lead-only (CRL finding aid; holdings facts cited, no text reproduced)",
        "attribution": "Center for Research Libraries",
        "note": "Mop-up-224 Pass C (2026-11-10): both inventory files read VERBATIM (027.pdf cartons 1D/3-1 to 1D/3-4, 34 lines; 028.pdf cartons 1D/3-5 to 1D/3-10, 37 lines). CORRECTION to mop223-C, which read only 028.pdf: file 027.pdf adds JO AOF (1951), JO AOF (1942-1958), JO AOF (1938-1956), JO du Soudan français (1938-1956), JO du Soudan Français (1955-1956) and JO du Soudan Français (1956-1959) in CRL physical cartons. JO AOF years present in CRL: 1920, 1932, 1938-1956, 1941-1950, 1942-1958, 1949, 1951, 1957-1960, 1958, 1959. JO AOF years ABSENT from CRL: 1911, 1934, 1935-1937, 1912-1919, 1921-1931, 1933. NO Journal officiel du Niger entry in any carton. The bare record page returned HTTP 403 to the text tier (not retried); whether further files exist under the record is unknown, but the two files cover cartons 1D/3-1 to 1D/3-10 contiguously, so the inventory is probably complete. CAUTION: cartons 1D/3-2 and 1D/3-3 list 'Journal officiel de la Fédération du Mali (1956-1959)' and '(1956-1958)', but that title only began 25 Apr 1959 — treat CRL's Fédération-du-Mali date ranges as carton-level approximations, not title facts. The JOs themselves are NOT digitised; this is a finding aid for a physical collection.",
    },
    {
        "id": "src_cinii_jo_niger_territory_1949_58",
        "title": "CiNii Books AA12067707 — Journal officiel du Territoire du Niger (ACRPP 1972 microfilm, -25e année no 344, 1er déc. 1958; Meiji University Library holds 1949-1958, years 16-25)",
        "url": "https://ci.nii.ac.jp/ncid/AA12067707",
        "license": "lead-only (bibliographic record; microfilm not consulted)",
        "attribution": "CiNii / Meiji University Library",
        "note": "Mop-up-224 Pass C (2026-11-10): catalogue record read verbatim. ACRPP 1972 microfilm of the Journal officiel du Territoire du Niger; run described from 16e année no. 226 (1er déc. 1949) to 25e année no. 344 (1er déc. 1958). Meiji holds 1949-1958. BnF print parallel: Fol.Lc.12.357, 1949-1958. Title chain: 'Journal officiel du Niger' (no. 1, Jan 1933) -> 'Journal officiel de la Colonie du Niger' (from no. 39, 1934) -> 'Journal officiel du Territoire du Niger' (from [1949]) -> 'Journal officiel de la République du Niger' (from no. 345, 31 Dec 1958). No digitised copy exists; the 1957-58 issues are BnF print + this microfilm only.",
    },
    {
        "id": "src_cinii_jo_niger_republique_1958_59",
        "title": "CiNii Books AA12067751 — Journal officiel de la République du Niger (ACRPP 1972 microfilm, 25e année no 345, 31 déc. 1958 -; Meiji University Library holds 1958-1959, 25(345),26)",
        "url": "https://ci.nii.ac.jp/ncid/AA12067751",
        "license": "lead-only (bibliographic record; microfilm not consulted)",
        "attribution": "CiNii / Meiji University Library",
        "note": "Mop-up-224 Pass C (2026-11-10): catalogue record read verbatim. ACRPP 1972 microfilm of the Journal officiel de la République du Niger, from 25e année no. 345 (31 déc. 1958); Meiji holds 1958-1959. BnF print parallel: Fol.Ow 149 (1959 nos. 1-20, 1960 nos. 1-10). The 1959 volume restarts issue numbering at no. 1 (26e année, 1 Jan 1959). No digitised copy exists; the 1959 issues are BnF print + this microfilm only. The western-Niamey GMT->+1 instrument (bracket (1956-12, 1960-01-01]) is to be read in these issues (or in JO AOF 1957-59 if a Governor-General act).",
    },
]
for s in NEW_SOURCES:
    assert s["id"] not in reg, "duplicate id: " + s["id"]
    reg[s["id"]] = s

# ---- Registry note updates.
# 1. Whitman: BL holding found + UCLA Document Delivery correction.
reg["src_whitman_wtd_biblio"]["note"] += (" [Mop-up-224 Pass B (2026-11-10): NEW — the British "
    "Library HOLDS 'World Time Differences': Astrolearn bibliography p. 205, footnote [9], "
    "read verbatim: 'B.L. gives 1965'. A second holding independent of UCLA (whose existence "
    "still rests solely on Eggert's c. 1993 sighting). No shelfmark/BL system number surfaced "
    "via web search — top live-browser leg is BL Explore (title 'World time differences', "
    "author 'Whitman, Edward W.'). The 1965 date is consistent with Whitman reporting a 1946 "
    "adoption but proves nothing about it; it also raises the possibility of multiple "
    "issues/editions, which the ILL draft now asks the holding library to clarify. CAUTION: "
    "footnote [8] ('BL gives 1954-5 ... published in 1949') attaches to the 'Pluto the "
    "Transformer' entry, NOT to World Time Differences — do not cite 1949 as a WTD edition "
    "date. CORRECTION to the mop-223 staged ILL text: UCLA Document Delivery does NOT copy "
    "books ('Books are not available through document delivery... Those without library cards "
    "should contact their local library to request an interlibrary loan'); the request must go "
    "through the requester's own local/university library ILL service as a LOAN (or to the BL "
    "via BL Document Supply), or as an SRLF loan (OCLC/ALA form to "
    "srlf-request@library.ucla.edu; U.S. loans $21, international $15 + shipping). The UCLA "
    "catalogue search itself was blocked (403) in this environment and no UCLA record surfaced; "
    "a live-browser leg is still needed for call number/location/availability. ILL draft "
    "rewritten in hidden_files/mop224-B-findings.json; NOTHING SENT.]")
# 2. Dahomey JO microfilm: re-verified + reel estimates labelled.
reg["src_dahomey_jo_microfilm"]["note"] += (" [Mop-up-224 Pass B (2026-11-10): entry re-verified "
    "verbatim from the ProQuest French Studies catalog (rev. May 2010) + Yumpu mirror p. 89: "
    "'Journal officiel du Dahomey * 1894-1937, 1942, 1945-1950 & 1953-1955 Benin Includes "
    "Supplements 1953-1956 23 reels 35mm' (the supplements were not in the mop-223 summary "
    "line). MSU Africana Microform 7036 re-verified verbatim: 'Dahomey. Journal officiel de la "
    "Republique du Dahomey. 7036 Microfilm (1894-1955)'. The catalogue gives NO reel-by-reel "
    "contents list — the reel numbers in the findings are ARITHMETIC ESTIMATES ONLY (1946 "
    "≈ reels 20-21; Feb-Apr 1934 ≈ reels 17-18, ±1 reel), to be verified via ProQuest's "
    "contents list or a holding library before any reel ILL. No digitised JO du Dahomey copy "
    "exists anywhere found (Gallica, OldNews, Retronews, Geneanet, archive.org, Google Books, "
    "BnF, ANB all negative this pass). EAP1055 is Dahomey COURT records, not the JO.]")
# 3. 1936 DST decision: Koulikoro now encoded.
reg[DST1936]["note"] += (" [Mop-up-224 (2026-11-10): KOULIKORO NOW ENCODED — new city entry "
    "koulikoro-ml (GeoNames 2454530, verified by a parent live-browser leg): the same decision "
    "covers Koulikoro explicitly (named in the title and Art. 1er), and since Koulikoro was GMT "
    "(2e ZONE) from 1 Jan 1912 its pair is 0->+3600 at 1936-11-02T00:00:00Z and +3600->0 at "
    "1937-04-03T23:00:00Z (certain; local-midnight changeovers, each 1h earlier in UTC than "
    "Bamako's pair). The mop-up-223 note's 'no koulikoro-ml entry is created this run' is "
    "superseded. Kati and Point G — the other agglomeration members besides Bamako/Koulouba/ "
    "Koulikoro — still have no city entries; their DST pairs would mirror Bamako's (-3600->0 / "
    "0->-3600).]")
# 4. Niger 1933-34 microfilm: title-chain correction.
reg["src_ne_jo_1933_34_microfilm"]["note"] += (" [Mop-up-224 Pass C (2026-11-10): TITLE CHAIN "
    "CORRECTED and completed (BnF press catalogue ENSSIB 1982, pp. 41-42 + CiNii): no. 1 = "
    "Jan 1933 (not 1934); with no. 39 of 1934 the title becomes 'Journal officiel de la Colonie "
    "du Niger'; in [1949] it becomes 'Journal officiel du Territoire du Niger'; with no. 345 "
    "of 31 Dec 1958 it becomes 'Journal officiel de la République du Niger'; the 1959 volume "
    "restarts issue numbering at no. 1 (26e année, 1 Jan 1959). Wikipedia's 'created 1934' "
    "counts the year-numbering (year 1 = 1934), not the first issue; CiNii's 1 Jan 1933 start "
    "stands. No CiNii/ACRPP microfilm exists for the 1934-49 'colonie' years — BnF print "
    "(Fol.Lc.12.357, 1933-1937 lac. and 1938-1946 lac.) is the only route there.]")

# ---- Row helper.
def row(at, before, after, abbr_b, abbr_a, kind, source, certainty, note):
    return {"at_utc": at, "offset_before_s": before, "offset_after_s": after,
            "abbr_before": abbr_b, "abbr_after": abbr_a, "kind": kind,
            "source": source, "certainty": certainty, "note": note}

# ---- New city: koulikoro-ml (Pass A findings + parent GeoNames leg).
# GeoNames 2454530 verified by parent live-browser leg 2026-11-10 22:21-22:22 UTC:
# Koulikoro, PPLA, 12.86273 / -7.55985, pop. 64,128, Africa/Bamako.
# LMT -1814s = round(-7.55985 * 240); differs from the seed reference-meridian
# LMT -1920s by +106s, so a T11 marker row is needed (unlike Bamako).
cities["koulikoro-ml"] = {
    "name": "Koulikoro",
    "country": "ML",
    "admin1": "Koulikoro",
    "lat": 12.86273,
    "lon": -7.55985,
    "geonames_id": 2454530,
    "default_zone": "Africa/Bamako",
    "overrides": [
        row("-9999-01-01T00:00:00Z", None, -1814, None, "LMT", "lmt",
            T11, "estimated",
            "T11 longitude-derived LMT backfill: Koulikoro initial state set to per-city LMT "
            "-0:30:14 (longitude 7.55985W; method: round(lon x 240) s); the seed's Africa/Bamako "
            "reference-meridian LMT is -0:32:00; replaces the seed's initial state -0:32:00. "
            "Estimated fallback -- no record of Koulikoro's pre-1912 local-time practice was "
            "located."),
        row("1912-01-01T00:32:00Z", -1814, 0, "LMT", "GMT", "decree",
            ARRETE11, "probable",
            "Mop-up-224: Koulikoro LMT -0:30:14 -> +0:00:00 GMT at the seed's Africa/Bamako "
            "instant 1912-01-01T00:32:00Z (seed instant kept for chain continuity; local "
            "wall-clock under Koulikoro LMT at that instant was 00:01:46). Arrêté Nº 1077 du "
            "Gouverneur général (Dakar, 22 septembre 1911, W. Ponty), Tableau de concordance: "
            "Koulikoro under 2e ZONE (GMT). Corroborated by the Recueil de constantes physiques "
            "(1913) §18b GMT group ('Côte d'Ivoire, Dahomey, Haut-Sénégal-Niger jusqu'à la "
            "limite Niamey/Zinder', mise en vigueur 1er janvier 1912) and the 1912 AOF map's U "
            "band (Koulikoro itself unlabelled on the map). Certainty attaches to the adoption "
            "(offset_after + instant); the city LMT value is the estimated T11 part. Unlike "
            "Bamako/Kayes, Koulikoro was GMT from 1912, not -1."),
        row("1934-02-26T00:00:00Z", 0, 0, "GMT", "GMT", "decree",
            ARRETE34, "certain",
            "Mop-up-224: NO-OP cancelling the seed's 1934-02-26T00:00:00Z GMT->-01 row: "
            "Koulikoro was already on GMT since 1 Jan 1912 (Arrêté Nº 1077, Tableau de "
            "concordance 2e ZONE; see the 1912 row) and the 1934 instrument re-states it — "
            "Arrêté du Gouverneur général (Dakar, 26 février 1934, Brévié), JO du Soudan "
            "français, 15 mai 1934, A29 Nº 671, pp. 246-247, Art. 1er 2º puts 'la partie du "
            "Soudan située à l'Est de la limite orientale des cercles de Bamako, Nara et Néma' "
            "at Fuseau nº 0 (GMT); Koulikoro lies east of that limit. Mirrors the "
            "timbuktu-ml 1934 no-op (mop-up-223). Precedent: tetouan-ma 1939-09-12, "
            "cordoba-ar 1991-10-20 (certain)."),
        row("1936-11-02T00:00:00Z", 0, 3600, "GMT", "+01", "dst",
            DST1936, "certain",
            "Mop-up-224: TEMPORARY daylight-saving advance — Decision of the "
            "Lieutenant-Governor (Koulouba, 29 octobre 1936, Alfasssa), JO du Soudan français, "
            "1er novembre 1936, A31 Nº 736, p. 729: 'A partir de lundi 2 novembre 1936 "
            "jusqu'au samedi 3 avril 1937 inclus, l'heure légale sera avancée de soixante "
            "minutes dans l'agglomération urbaine de Bamako-Koulouba-Point G-Kati-Koulikoro.' "
            "Art. 2: the advance happens 'dans la nuit du 1er au 2 novembre 1936 à minuit' — "
            "midnight local under the GMT offset, i.e. 00:00Z on 2 Nov. Koulikoro is named "
            "explicitly in the agglomeration (unlike Kayes, which is NOT covered). Abbreviation "
            "'+01' follows the casablanca-ma 1918 DST precedent. Art. 3 excepts the Dakar-Niger "
            "railway services and the Bamako, Koulouba, Kati and Koulikoro post offices, which "
            "stay on the 1934 arrêté time — an institutional carve-out, noted here, not a city "
            "split."),
        row("1937-04-03T23:00:00Z", 3600, 0, "+01", "GMT", "dst",
            DST1936, "certain",
            "Mop-up-224: Return to legal time — same 29 Oct 1936 decision, Art. 5: 'Dans la "
            "nuit du 3 au 4 avril 1937, l'heure sera retardée de soixante minutes à minuit pour "
            "revenir à l'heure légale.' Midnight local under the DST (+1) offset, i.e. 23:00Z "
            "on 3 Apr. One hour earlier in UTC than Bamako's 1937-04-04T00:00:00Z return "
            "because Koulikoro's DST offset was +1, not 0 — both towns retarded at local "
            "midnight Apr 3-4."),
        row("1960-06-20T01:00:00Z", 0, 0, "GMT", "GMT", "decree",
            ARRETE34, "certain",
            "Mop-up-224: NO-OP cancelling the seed's Africa/Bamako 1960-06-20T01:00:00Z "
            "-01->GMT row for this city: Koulikoro was already on GMT (see the 1912 row and "
            "the 1934 no-op) and never was -1, so no transition occurred at this instant. "
            "French Sudan already GMT as corrected to Dec 1956 per the 1959 American Nautical "
            "Almanac, List II p. 264, read firsthand (src_american_nautical_almanac_1959). The "
            "zone row presupposes the -1 interval, which applies to Bamako/Kayes, not to "
            "Koulikoro. Mirrors the timbuktu-ml 1960 no-op (mop-up-223). NO disputed annotation "
            "is needed for Koulikoro: unlike Bamako/Kayes there is no disputed -1->GMT return "
            "interval here — the permanent-return bracket (1937-04-03, 1956-02-25] concerns "
            "only the -1 cities."),
    ],
}

# ---- Merged-timeline check for the new city.
def merged(key):
    zone = zones[cities[key]["default_zone"]]["transitions"]
    ovs = {r["at_utc"]: r for r in cities[key]["overrides"]}
    out = []
    for t in zone:
        out.append(ovs.get(t["at_utc"], t))
    for r in cities[key]["overrides"]:
        if r["at_utc"] not in {t["at_utc"] for t in zone}:
            out.append(r)
    out.sort(key=lambda r: r["at_utc"])
    return out

tl = merged("koulikoro-ml")
prev = None
breaks = []
for i, r in enumerate(tl):
    if i and r["at_utc"] <= tl[i - 1]["at_utc"]:
        breaks.append(("order", r["at_utc"]))
    if prev is not None and r["offset_before_s"] != prev:
        breaks.append(("chain", r["at_utc"], r["offset_before_s"], prev))
    prev = r["offset_after_s"]
assert not breaks, breaks
assert [(r["at_utc"], r["offset_after_s"]) for r in tl] == [
    ("-9999-01-01T00:00:00Z", -1814), ("1912-01-01T00:32:00Z", 0),
    ("1934-02-26T00:00:00Z", 0), ("1936-11-02T00:00:00Z", 3600),
    ("1937-04-03T23:00:00Z", 0), ("1960-06-20T01:00:00Z", 0)]

# ---- Write back.
json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
open(CITIES, "a").write("\n")
json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
open(REG, "a").write("\n")

after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
after_sources = len(json.load(open(REG)))
assert after_keys == 813 and after_cities == 812, (after_keys, after_cities)
assert after_sources == 1837, after_sources
print(f"OK: cities {n_cities_before}->{after_cities} (+1: koulikoro-ml), "
      f"sources {n_reg_before}->{after_sources} (+4), "
      f"6 override rows on the new city, 0 merged-chain breaks")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.265.0] - 2026-11-10

Mop-up-224 (mop-223 AOF follow-through) via coordinator + 3 research passes + 1 parent live-browser leg (GeoNames), all primary/PD/facts-only. 812 cities (+1: koulikoro-ml), 1837 sources (+4), validate 13/13, 0 merged-chain breaks. HEADLINE — KOULIKORO ENCODED: the 29 Oct 1936 DST decision covers Koulikoro explicitly (named in the title and Art. 1er of the Bamako-Koulouba-Point G-Kati-Koulikoro agglomeration decision); since Koulikoro was GMT (2e ZONE) from 1 Jan 1912, its DST pair is 0->+3600->0, NOT Bamako's -3600->0->-3600 — 1936-11-02T00:00:00Z 0->+3600 and 1937-04-03T23:00:00Z +3600->0 (certain), each exactly 1h earlier in UTC than Bamako's pair (local-midnight changeovers; Koulikoro's base/DST offsets are each 1h ahead). Full chain on the new entry (GeoNames 2454530, verified by a parent live-browser leg: PPLA, 12.86273 / -7.55985, pop. 64,128): T11 marker LMT -0:30:14 (-1814s, estimated), 1912 GMT adoption (probable, Ponty tableau 2e ZONE), 1934 no-op (certain, 1934 arrêté Art. 1er 2º), 1960 no-op (certain — Koulikoro was never -1; no disputed annotation needed). Art. 3's post-office/railway exception is an institutional carve-out, noted not encoded. HEADLINE — WHITMAN: the British Library HOLDS 'World Time Differences' (Astrolearn p. 205 fn [9]: 'B.L. gives 1965') — a second holding independent of UCLA; no shelfmark yet (top leg: BL Explore). CORRECTION: UCLA Document Delivery does NOT copy books, so the mop-223 staged ILL text was wrong on the route — the request must go through the requester's own library ILL as a loan, or via SRLF; ILL draft rewritten (findings), nothing sent. JO du Dahomey: ProQuest entry re-verified verbatim (23 reels; supplements 1953-1956); NO reel-by-reel list exists — 1946 ≈ reels 20-21 and Feb-Apr 1934 ≈ reels 17-18 are arithmetic estimates only (±1 reel). All new digitised routes negative (Gallica, OldNews, Retronews, Geneanet, archive.org, Google Books, BnF, ANB); EAP1055 is court records, not the JO. HEADLINE — JO AOF VENUE PINNED: the BnF press catalogue (ENSSIB 1982, pp. 40-42, read verbatim) holds the FULL JO AOF run in print — new series 1905-1959, weekly, nos. 1-3049, call number Fol.Lc.12.341 (plus the 1895-1900 variant). No digitised JO AOF exists anywhere found. CORRECTION to mop223-C: the CRL inventory (record 314531) has a second file, 027.pdf (cartons 1D/3-1 to 3-4), adding JO AOF 1938-1956 and 1942-1958 and JO Soudan 1938-1956 and 1956-1959 in CRL physical cartons; both files now read verbatim. JO Niger 1957-59: BnF print only (Fol.Lc.12.357 + JORN Fol.Ow 149) + Meiji ACRPP microfilm (CiNii AA12067707/AA12067751); title chain corrected (no. 1 = Jan 1933; 'Colonie du Niger' from no. 39 of 1934; 'Territoire' from [1949]; 'République' from no. 345, 31 Dec 1958); no microfilm for the 1934-49 'colonie' years — BnF print only. JO Soudan 1956-58 digitised on Gallica (already enumerated in mop-223 leg 9 — no permanent return instrument); 1959-60 print only. GAP: Apr-Dec 1937 JO AOF exists only at BnF print (CRL jumps 1932 -> 1938-1956), so the French-Sudan return-act leg must start at BnF for that window. BRACKETS UNCHANGED: Dahomey +1 (1935, 1956-12]; western Niger GMT->+1 (1956-12, 1960-01-01]; French-Sudan return (1937-04-03, 1956-02-25]. Findings: hidden_files/mop224-{A,B,C}-findings.json, mop224-summary.json; encoder: tools/mop224_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.264.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.265.0 prepended")
