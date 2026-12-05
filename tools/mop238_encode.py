#!/usr/bin/env python3
"""Mop-up-238 encoder (mop-237 AOF follow-through, 2026-11-12).

Headline: the French Sudan row is resolved as a SPLIT, twice over — NBS
Circular 406 Table 4 printed p. 22 (1935) and Circular 496 Table 1 printed
p. 26 (1950) both read French Sudan Eastern 0 (GMT) / Western -1, from page
images in the parent live-browser leg. The 406 split was ALREADY read at
page-image grade in mop-223 — Pass C's "single most valuable follow-up" was
already done; this run independently re-confirms mop-223 exactly. The 496
split (1950) is NEW. 22-reel ProQuest JORN set identified as the NYPL filming
(bib b10171911, CRL-distributed); no reel-to-year map exists. New filming:
ACRPP Paris 1969, 6 reels (UW-Madison, OCLC 1452936427) with an LLMC digital
copy. 0 override rows.

This run encodes:
  - 0 new registry sources (Pass C's 2 NBS "candidates" are DUPLICATES — both
    circulars already registered; notes appended instead);
  - 5 registry note appends (NBS C496; NBS C406; ProQuest catalog; CRL
    rec. 234607; CRL rec. 869630);
  - 2 city row-note addenda (bamako-ml + kayes-ml 1960 disputed rows);
  - followup annotations (3 bracket items + CAMP anomaly) + 1 item marked
    worked-mop-up-238 + 4 new followup items; research_progress.json
    completed[] + lock clear; CHANGELOG 0.279.0; ATTRIBUTIONS.md regenerated;
    validate.py afterwards (outside this script).
"""
import copy
import json
import os
import sys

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
assert n_reg_before == 1953, n_reg_before
assert isinstance(prog["current"], dict) and prog["current"].get("id") == "mop-up-238", prog["current"]

reg_before = copy.deepcopy(reg)
cities_before = copy.deepcopy(cities)

# ---------------------------------------------------------------- 1. Registry note appends (no new sources)
def append_note(key, text):
    assert key in reg, key
    reg[key]["note"] += text

append_note("src_mop64_nbs_circular496",
    " [Mop-up-238 (2026-11-12), NEW — French Sudan split read at PAGE-IMAGE grade (parent live-browser leg, "
    "16:41-16:50 UTC): Circular 496, Table 1, printed p. 26 (HathiTrust Record 007290970, Michigan copy "
    "mdp.39015077302910, seq 30, scan rotated): 'Sudan (French West Africa) — Africa. Eastern part: meridian "
    "East 0 deg, Zone 0 / Z, compared to Greenwich 0, compared to Washington 5f. Western part: meridian West "
    "15 deg, Zone +1 / N, compared to Greenwich 1s, compared to Washington 4f.' I.e. French Sudan STILL split "
    "in 1950 — eastern part GMT, western part -1h. Bamako (western zone per the 1934 Brevie arrete, which "
    "bounds the western Sudan by the eastern limit of the Bamako/Nara/Nema cercles) was therefore still -1 in "
    "1950. The permanent-return bracket (1937-04-03, 1956-02-25] is UNCHANGED; the IANA backzone 1960-06-20 "
    "instant stays outside it (Shanks-derived, lead-only). Pass C's framing of this row as 'OCR-garbled, two "
    "candidate values' is superseded — the garble was a two-column OCR interleave; the page image is unambiguous.]")

append_note("src_us_nbs_circ406_gould_1935",
    " [Mop-up-238 (2026-11-12): INDEPENDENT RE-CONFIRMATION of the mop-223 page-image read (parent live-browser "
    "leg, 16:41-16:50 UTC): Table 4, printed p. 22 (NOT p. 20 as the mop-238 brief staged it — p. 20 runs "
    "Rumania to the Soviet Union), read from page images in TWO scans of the same Google-digitized book "
    "(Google Books Michigan R0VP37OsWuMC, cross-checked against HathiTrust Record 007290977, Illinois copy "
    "uiug.30112106922773, seq 26): 'Sudan — Africa / Anglo-Egyptian — 30 deg E. — 2 fast / French — Eastern — "
    "0 deg — 0 / Western — 15 deg W. — 1 slow'. Context rows re-read from the same images: Dahomey p. 16 GMT; "
    "Senegal p. 20 15W/-1; Niger Territory p. 19 Western GMT / Eastern +1; Nigeria p. 19 +1. CORRECTION TO THE "
    "MOP-238 RECORD: Pass C staged the Sudan row as unresolved ('OCR-garbled, two candidate values') and its "
    "page-image read as the 'single most valuable follow-up' — but the split was ALREADY resolved at "
    "page-image grade in mop-223 (2026-11-10) and recorded in this note and on the bamako-ml 1912 row; the "
    "coordinator's summary missed the mop-223 note. This run's value is the independent re-confirmation plus "
    "the NEW 1950 split (see src_mop64_nbs_circular496). No bracket move.]")

append_note("src_mop228_proquest_french_studies_catalog",
    " [Mop-up-238 Pass A/B (2026-11-12): 22-REEL JORN SET IDENTIFIED — the ProQuest p. 89 'Also available "
    "1959-1987 on 22 reels 35mm' set is the NYPL filming (Research Catalog bib b10171911, 'Microfilm. New "
    "York : New York Public Library, [197-?]- . 22 microfilm reels ; 35 mm. (MN *ZZAN-3500)', call number "
    "*ZAN-T2961, local note 'Available from Center for Research Libraries (Chicago, Ill.)'), matching CRL "
    "FOG MF-235's holdings span 1959-1987 exactly. NO reel-to-year map exists anywhere in the text tier, so "
    "the 1962-1963 reels still cannot be picked out; the 5-reel 1959-1968 set has NO holding library anywhere "
    "in the text tier. '10 reels' caveat CLOSED: two fresh reads (Pass A via Yumpu, Pass B via the "
    "authoritative PDF) confirm the Benin 'Journal Officiel 1958 & 1961-1970' entry is 6 reels; the token "
    "belongs to another entry (Pass A: preceding Le Mouvement Geographique; Pass B: Haute-Volta 1960-1970 — "
    "discrepancy recorded, immaterial). No 'Soudan' entry on pp. 86-90, re-confirmed (second direct PDF read).]")

append_note("src_mop237_crl_record_234607",
    " [Mop-up-238 Pass B (2026-11-12): PARENT OBSERVATION — the reproduction note on THIS record reads "
    "'Microfilm. <Dec. 1, 1963-Nov. 1969>. Paris : A.C.R.P.P., 1971.' while Pass B's newly inventoried UW "
    "ACRPP Dahomey filming is dated Paris 1969 (UW-Madison Micro Film 4270, OCLC 1452936427, 6 reels). The "
    "filming-year mismatch (1971 vs 1969) WEAKENS the single-filming collapse hypothesis (ACRPP 1969 = "
    "ProQuest (c) '1963-1969, 6 reels' = CRL MF-2519); the UW film's filmed-content span is the discriminator "
    "and is unstated in the UW record (1958-1975 is the serial's publication span). NEW DATUM on the CAMP "
    "anomaly: the serial's first issue under the Republic title is 6 Dec 1958 (69e annee, no 31), so the CAMP "
    "line's start 'Dec. 4, 1958' predates the first issue by two days — slightly favouring a cataloguing "
    "conflation/error, but the anomaly is still unresolved. The staged mop-238 re-read of this record was NOT "
    "re-run: the full live re-read was already done in mop-237 (see this note's mop-237 text).]")

append_note("src_mop237_crl_record_869630",
    " [Mop-up-238 Pass A/B (2026-11-12): 22-REEL IDENTITY — the ProQuest '1959-1987 on 22 reels' JORN set is "
    "identified as the NYPL filming (bib b10171911, 22 reels, 'Available from Center for Research Libraries'), "
    "and this record's holdings span '[v.26-28] 1959-1961; v.29-54 1962-1987' matches it exactly, so MF-235 = "
    "NYPL 22-reel filming is LIKELY, NOT PROVEN (MF-235's own reel count is attested nowhere). The 5-reel "
    "1959-1968 set has no holding library anywhere in the text tier. No reel-to-year map exists: the "
    "1962-1963 reels cannot be picked out from the catalogue. The staged mop-238 re-read of this record was "
    "NOT re-run: the full live re-read was already done in mop-237 (see this note's mop-237 text).]")

# ---------------------------------------------------------------- 2. City row-note addenda (no value changes)
def add_row_note(city_key, at_utc, text):
    city = cities[city_key]
    for o in city["overrides"]:
        if o["at_utc"] == at_utc:
            o["note"] = o.get("note", "") + text
            return
    raise AssertionError((city_key, at_utc))

ROW_ADDENDUM = (
    " [Mop-up-238 (2026-11-12): French Sudan still split in 1950 — NBS Circular 496, Table 1, printed p. 26, "
    "read at page-image grade (parent live-browser leg): Eastern part GMT, Western part -1h. Bamako/Kayes "
    "(western zone per the 1934 Brevie arrete) were therefore still -1 in 1950; the permanent-return bracket "
    "(1937-04-03, 1956-02-25] is UNCHANGED and the backzone 1960-06-20 instant stays outside it "
    "(Shanks-derived, lead-only). See src_mop64_nbs_circular496.]"
)
add_row_note("bamako-ml", "1960-06-20T01:00:00Z", ROW_ADDENDUM)
add_row_note("kayes-ml", "1960-06-20T01:00:00Z", ROW_ADDENDUM)

# ---------------------------------------------------------------- 3. Followup annotations + new items
fu = prog["followups"]["items"]

def annotate(key, text):
    assert key in fu, key
    fu[key]["detail"] = fu[key].get("detail", "") + " " + text

annotate("mop223-sudan-return-instrument",
    "[Mop-up-238, 2026-11-12: French Sudan STILL SPLIT in 1950 — NBS Circular 496 Table 1 p. 26, page-image "
    "read (parent live-browser leg): Eastern GMT / Western -1h, same split as Circular 406 (1935) p. 22, which "
    "this run independently re-confirmed in two scans (mop-223 had already read it at page-image grade; Pass "
    "C's 'unresolved garble' framing was stale). Bamako/Kayes still -1 in 1950, so the return is post-1950 "
    "within the bracket (1937-04-03, 1956-02-25]; the 1956-02-25 endpoint's provenance still needs the "
    "re-check (new item mop238-french-sudan-bracket-provenance) because IANA backzone puts the return at "
    "1960-06-20, outside the bracket. Physical route now fully mapped (Pass C): CRL finding aid rec. 314531 — "
    "JO Soudan 1937-1951 (Carton 1D/3-6), 1938-1956 (1D/3-4), 1955-1958 (1D/3-7); JO AOF 1938-1956 (1D/3-4). "
    "Live digital route remains a Daniel-side Geneanet Premium 'heure legale' search (issues confirmed present "
    "for every bracket year 1937-1956); 'Bulletin officiel du Soudan francais' as an alternate venue looks like "
    "a phantom (no evidence it ever existed). Bracket UNCHANGED.]")
annotate("mop223-dahomey-plus1-adoption",
    "[Mop-up-238, 2026-11-12: Bracket UNCHANGED (1954-12, 1956-12]. NBS Circulars 406 (1935) and 496 (1950) "
    "both read Dahomey at GMT (page-image re-verified for 406; 496 Dahomey row read 2026-11-10) — refuting "
    "Shanks 1934 and Whitman 1946 at witness grade (496's France-at-GMT staleness caveat stands, so the 1950 "
    "read is corroboration, not proof). NEW LEAD: LLMC has digitised the JO Republique du Dahomey "
    "(discover.llmc.com/62507; UW record links it; text-tier 403) — a subscribing library could read the "
    "1963-1969 issues AND the 1954-1956 adoption window without microfilm or BnF travel (new item "
    "mop238-llmc-dahomey-coverage). BnF print FOL-LC12-352 (1948-1958) remains the best route.]")
annotate("mop223-western-niger-plus1",
    "[Mop-up-238, 2026-11-12: Bracket UNCHANGED (1962-01, ...]. 22-reel ProQuest JORN set IDENTIFIED as the "
    "NYPL filming (bib b10171911, 22 reels, 'Available from Center for Research Libraries'), matching CRL FOG "
    "MF-235's holdings span 1959-1987 exactly — but NO reel-to-year map exists anywhere in the text tier, so "
    "the 1962-1963 reels still cannot be picked out; the 5-reel 1959-1968 set has NO holding library anywhere "
    "in the text tier. CRL human enquiry for MF-235's reel guide is the only remaining non-BnF route (new item "
    "mop238-crl-mf235-reel-guide). BnF print FOL-O3W-149 (1959-1977) remains the best route. niamey-ne 1960 "
    "row stays DISPUTED.]")
annotate("mop237-crl-camp-anomaly",
    "[Mop-up-238, 2026-11-12: NEW DATUM — the serial's first issue under the Republic title is 6 Dec 1958 "
    "(69e annee, no 31, per the UW-Madison record), so the CAMP line's start 'Dec. 4, 1958' predates the "
    "first issue by two days, slightly favouring a cataloguing conflation/error. PARENT OBSERVATION: this "
    "record's reproduction note reads 'Paris : A.C.R.P.P., 1971' while the newly inventoried UW ACRPP Dahomey "
    "filming is Paris 1969 — the year mismatch weakens the single-filming collapse (ACRPP 1969 = ProQuest (c) "
    "= MF-2519); the UW film's content span is the discriminator. The staged mop-238 re-read was NOT re-run: "
    "the full live re-read was already done in mop-237. Anomaly still unresolved; a CRL reference query or the "
    "physical film / reel guide is the route.]")

fu["mop237-proquest-niger-jorn-holdings"]["status"] = "worked-mop-up-238"
annotate("mop237-proquest-niger-jorn-holdings",
    "[Mop-up-238, 2026-11-12: WORKED by Pass A + Pass B (text tier). 22-reel set (1959-1987) identified as the "
    "NYPL filming (bib b10171911, 22 reels, MN *ZZAN-3500, 'Available from Center for Research Libraries'); "
    "CRL FOG MF-235's holdings span matches exactly, so MF-235 = NYPL filming is likely, not proven (MF-235's "
    "reel count attested nowhere). 5-reel set (1959-1968): NO holding library found anywhere in the text tier. "
    "No reel-to-year map exists for either set. OCLC 4346379 confirmed as a JORN record (Niamey imprint), "
    "distinct from OCLC 556248186 (Porto-Novo imprint), attached to no filming; NYPL bib carries NO OCLC "
    "number (909 exclusion notes explain why). 'OCLC 556248186: 9 editions in 41 libraries' remains UNVERIFIED "
    "after a third text-tier attempt. Remaining routes: ProQuest sales enquiry / signed-in WorldCat (5-reel "
    "set, OCLC 4346379 nature) and CRL human enquiry for the MF-235 reel guide.]")

NEW_ITEMS = {
    "mop238-llmc-dahomey-coverage": {
        "status": "open",
        "detail": "[Mop-up-238, 2026-11-12] LLMC Digital holds the JO Republique du Dahomey, digitised (title 62507, "
        "discover.llmc.com/62507; UW-Madison record links it; text-tier fetch HTTP 403, not retried). Via a "
        "subscribing library, verify whether the digitised run covers 1963-1969 AND the 1954-1956 Dahomey +1 "
        "adoption window. Most actionable new lead this run — it could read the adoption instrument without "
        "microfilm or BnF travel. Note: LLMC's POST-1958 run (6 Dec 1958 – 15 Nov 1975, 18 vols.) was already "
        "known (mop-225); the 1894-1955 LLMC status is still unknown."
    },
    "mop238-nbs-circulars-399-280": {
        "status": "open",
        "detail": "[Mop-up-238, 2026-11-12] Read NBS Circulars 399 (1932) and 280 (1925) as pre-Brevie witnesses for "
        "the French Sudan offset — with page-image verification of the Sudan row (the 406/496 rows are now "
        "resolved at page-image grade; 399/280 are the earlier snapshots). Also check whether van Gent has "
        "published his issue-by-issue list of which Annuaire du Bureau des Longitudes issues carry a time-zone "
        "list (he was 'slowly working through' them, Jul 2025)."
    },
    "mop238-french-sudan-bracket-provenance": {
        "status": "open",
        "detail": "[Mop-up-238, 2026-11-12] PROVENANCE RE-CHECK: French Sudan bracket end 1956-02-25 vs IANA backzone "
        "1960-06-20 (Bamako return at Mali Federation independence). Re-check what the 1956-02-25 endpoint "
        "rests on (25 Feb 1956 P&T concours arrete cited in JO Soudan 15 Sep 1956 pp. 771/773, OCR-grade; 1959 "
        "American Nautical Almanac List II p. 264 read firsthand, 'Corrected to December 1956'). The two "
        "cannot both be right. Note: the backzone date is Shanks-derived (lead-only), so the re-check is of "
        "the project's own witness, not of backzone. The 1950 NBS split (western -1) is consistent with a "
        "post-1950 return and does not discriminate 1956 vs 1960."
    },
    "mop238-crl-mf235-reel-guide": {
        "status": "open",
        "detail": "[Mop-up-238, 2026-11-12] HUMAN: CRL enquiry (ILL / reading room) for FOG MF-235's reel guide — "
        "the only remaining non-BnF route to a reel-to-year map for the 1962-1963 JORN issues (western-Niger "
        "bracket). Also ask CRL to confirm MF-235's reel count (hypothesis: 22, if it is the NYPL filming) and "
        "whether the CAMP-line anomaly on rec. 234607 can be clarified from the physical film."
    },
}
for k, v in NEW_ITEMS.items():
    assert k not in fu, k
    fu[k] = v

prog["followups"]["date"] = "2026-11-12"
prog["followups"]["pass"] = "mop-up-238"

# ---------------------------------------------------------------- 4. research_progress.json: complete + clear lock
prog["completed"].append({
    "id": "mop-up-238",
    "date": "2026-11-12",
    "summary": "Mop-up-238 (mop-237 AOF follow-through) via coordinator + 3 research passes + 1 parent live-browser session, all primary/PD/facts-only. 819 cities (+0), 1953 sources (+0), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — FRENCH SUDAN ROW RESOLVED AS A SPLIT, TWICE OVER: NBS Circular 406 Table 4 printed p. 22 (1935) and Circular 496 Table 1 printed p. 26 (1950) both read French Sudan Eastern 0 (GMT) / Western -1, from page images (parent leg 16:41-16:50 UTC; 406 cross-checked in two scans). The 406 split was ALREADY read at page-image grade in mop-223 — Pass C's 'single most valuable follow-up' was already done; this run re-confirms it exactly. The 496 split (1950) is NEW: Bamako/Kayes still -1 in 1950, bracket (1937-04-03, 1956-02-25] unchanged, backzone 1960-06-20 still outside it. HEADLINE — 22-reel JORN set identified as the NYPL filming (bib b10171911, CRL-distributed); no reel-to-year map exists; 5-reel set has no holder. HEADLINE — NEW FILMING: ACRPP Paris 1969, 6 reels (UW-Madison, OCLC 1452936427) with an LLMC digital copy (title 62507). PARENT OBSERVATION: CRL MF-2519's reproduction note reads 'A.C.R.P.P., 1971' vs the UW film's 1969 — the year mismatch weakens the single-filming collapse. CORRECTION: the staged CRL/BnF re-read legs were already done in mop-237, not re-run. '10 reels' caveat CLOSED (Benin entry is 6 reels). NBS 'candidates' are duplicates (notes appended, no re-registration). Brackets unchanged: Dahomey (1954-12, 1956-12]; western Niger (1962-01, ...]; French Sudan (1937-04-03, 1956-02-25]."
})
prog["current"] = None
prog.pop("current_started_at", None)
prog["updated"] = "2026-11-12T16:55:00Z"

# ---------------------------------------------------------------- 5. Write back + verify counts
json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
json.dump(prog, open(PROG, "w"), indent=1, ensure_ascii=False)

after_sources = len(json.load(open(REG)))
assert after_sources == 1953, after_sources
after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
assert after_keys == 820 and after_cities == 819, (after_keys, after_cities)
assert json.load(open(PROG))["current"] is None
print(f"OK: cities 819->{after_cities} (+0), sources {n_reg_before}->{after_sources} (+0)")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.279.0] - 2026-11-12

Mop-up-238 (mop-237 AOF follow-through) via coordinator + 3 research passes + 1 parent live-browser session, all primary/PD/facts-only. 819 cities (+0), 1953 sources (+0), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — FRENCH SUDAN ROW RESOLVED AS A SPLIT, TWICE OVER: the parent live-browser leg (16:41-16:50 UTC) read NBS Circular 406 Table 4 printed p. 22 (not p. 20 as staged — p. 20 runs Rumania to the Soviet Union) from page images in two scans (Google Books Michigan R0VP37OsWuMC + HathiTrust Record 007290977 Illinois copy uiug.30112106922773 seq 26): 'Sudan — Africa / French — Eastern part: 0 deg meridian, 0 vs Greenwich (GMT); Western part: 15 deg W, 1 h slow (-1h)'. Circular 496 Table 1 printed p. 26 (HathiTrust Record 007290970, mdp.39015077302910 seq 30) shows the SAME split in 1950 (Eastern 0/Z, Western 1s). CORRECTION TO THE MOP-238 RECORD: Pass C staged this as the 'single most valuable follow-up' with the row 'OCR-garbled, two candidate values' — but the 406 split was ALREADY read at page-image grade in mop-223 (2026-11-10) and recorded on src_us_nbs_circ406_gould_1935 and the bamako-ml 1912 row note; this run independently re-confirms mop-223 exactly (context rows re-read: Dahomey p. 16 GMT, Senegal p. 20 -1, Niger Territory p. 19 west GMT/east +1, Nigeria p. 19 +1). The 496 split (1950) is NEW this run. Consequence: Bamako (western zone per the 1934 Brevie arrete) was still -1 in 1950 — the return bracket (1937-04-03, 1956-02-25] is unchanged, and the IANA backzone 1960-06-20 stays outside it (Shanks-derived, lead-only; the 1956-02-25 endpoint's provenance still needs the re-check staged as new followup mop238-french-sudan-bracket-provenance). HEADLINE — 22-REEL JORN SET IDENTIFIED (Pass A): the ProQuest 22-reel set (1959-1987) is the NYPL filming (bib b10171911, 22 reels, 'Available from Center for Research Libraries'), matching CRL FOG MF-235's holdings span 1959-1987 exactly — but NO reel-to-year map exists anywhere in the text tier, so the 1962-1963 reels still cannot be picked out; the 5-reel 1959-1968 set has no holding library at all. HEADLINE — NEW FILMING (Pass B): ACRPP Paris 1969, 6 reels (UW-Madison Micro Film 4270, OCLC 1452936427) with an LLMC digital copy (discover.llmc.com/62507) — a subscribing library could read the Dahomey issues without microfilm or BnF travel; the 6-reel identity is still unresolved. PARENT OBSERVATION: CRL MF-2519's own reproduction note (mop-237) reads 'Paris : A.C.R.P.P., 1971' — a 1971 ACRPP filming, while the UW film is ACRPP Paris 1969; the year mismatch weakens the single-filming collapse (ACRPP 1969 = ProQuest (c) = MF-2519) and the UW film's content span is the discriminator. CORRECTION — STAGED PARENT LEGS ALREADY DONE: the summary's staged CRL rec. 234607/869630 full re-read + BnF MICR D-10042 leg were already executed in mop-237's own parent sessions (mop237-browser-crl-bnf.json: both CRL records read in full incl. MARCXML; MICR D-10042 re-confirmed 1959-1970 lac., no reel count) — NOT re-run; same staleness failure mode as mop-231/232 (coordinator summary restaging legs the parent already did). '10 reels' caveat CLOSED (Benin entry is 6 reels in two fresh reads; passes disagree immaterially on which entry owns the token). NBS 406/496 'candidates' are DUPLICATES — both circulars already registered (notes appended to src_us_nbs_circ406_gould_1935 and src_mop64_nbs_circular496, no re-registration); bamako-ml + kayes-ml 1960 disputed-row notes carry the 1950 addendum. 'OCLC 556248186: 9 editions in 41 libraries' remains UNVERIFIED after a third text-tier attempt. Brackets unchanged: Dahomey (1954-12, 1956-12]; western Niger (1962-01, ...]; French Sudan (1937-04-03, 1956-02-25]. Next legs (mop-239): LLMC coverage check via subscribing library (title 62507); NBS Circulars 399 (1932) + 280 (1925) pre-Brevie witnesses + van Gent Annuaire list; French Sudan 1956-02-25 endpoint provenance re-check vs backzone 1960-06-20; CRL human enquiry for FOG MF-235 reel guide; Daniel-side Geneanet Premium 'heure legale' search in JO Soudan 1937-1956; BnF human print reads (JORN FOL-O3W-149, 1962-63; JO Dahomey FOL-LC12-352, 1955-56); Gallica /date checks on a changed condition only; Whitaker 1965 human borrow; LoC print JO Dahomey 1956-58; Daniel-only OldNews. Findings: hidden_files/mop238-{A,B,C}-findings.json, mop238-summary.json, mop238-browser-nbs-circulars.json; encoder: tools/mop238_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.278.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.279.0 prepended")
