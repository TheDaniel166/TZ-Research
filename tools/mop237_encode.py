#!/usr/bin/env python3
"""Mop-up-237 encoder (mop-236 AOF follow-through, 2026-11-12).

Headline: ProQuest catalog page attribution CORRECTED (6-reel entry is p. 86,
Niger/JORN entry is p. 89, p. 93 is the EU Official Journal); NYPL bibs read
live — JORN is 22 reels (not 21) with NO OCLC 4346379 attached and NO holdings
stated; République is 14 reels (not 11), Schomburg, holdings = one 1970 issue.
CRL 234607/869630 re-read live: CAMP anomaly confirmed genuine, still no reel
counts. Whitaker 1965 + Annuaire 1963/64/65 both closed as double negatives
(no accessible non-Gallica copy). BnF SRU is newly domain-blocked in the text
tier but works in the live browser (full ARK required). 0 override rows.

This run encodes:
  - 4 new registry sources (2 NYPL bibs; 2 CRL records);
  - 7 registry note appends (ProQuest catalog; LoC JORN NYPL 21-reel; LoC
    République NYPL 4590694; BnF République cb34467929r; WorldCat CRL film
    records; CRL FOG catalog; Annuaire serial);
  - followup annotations + 5 new followup items; 1 followup item marked
    worked-mop-up-237; research_progress.json completed[] + lock clear;
    CHANGELOG 0.278.0; ATTRIBUTIONS.md regenerated; validate.py afterwards
    (outside this script).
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
assert n_reg_before == 1949, n_reg_before
assert isinstance(prog["current"], dict) and prog["current"].get("id") == "mop-up-237", prog["current"]

reg_before = copy.deepcopy(reg)
cities_before = copy.deepcopy(cities)

PD_GAZ_NYPL = "Public domain (official gazette); NYPL catalogue metadata"
ATTR_NYPL = "New York Public Library"
PD_GAZ_CRL = "Public domain (official gazette); CRL catalogue metadata"
ATTR_CRL = "Center for Research Libraries"

# ---------------------------------------------------------------- 1. New sources
NEW = {
    "src_mop237_nypl_jorn_b10171911": {
        "id": "src_mop237_nypl_jorn_b10171911",
        "title": "Journal officiel de la République du Niger [microform] — NYPL Research Catalog bib b10171911 (22 reels)",
        "url": "https://www.nypl.org/research/research-catalog/bib/b10171911",
        "license": PD_GAZ_NYPL,
        "attribution": ATTR_NYPL,
        "note": "LEAD ONLY — bibliographic verification (Mop-up-237 parent live-browser leg, 2026-11-12 13:29-13:36 UTC; bib page + MARC read in full, no login wall). Call number *ZAN-T2961. Reproduction note verbatim: 'Microfilm. New York : New York Public Library, [197-?]- . 22 microfilm reels ; 35 mm. (MN *ZZAN-3500).' CORRECTIONS to the mop-236 record: (a) 22 reels, NOT 21 — the 21-reel figure came from LoC BIBFRAME instance 11220859 (OCLC ocm04346379), which is NOT attached to this NYPL bib; (b) a Unique-identifier search for OCLC 4346379 at NYPL returns 'No results found' — this bib carries no OCLC number (035 fields 'NN744505023' and '(WaOLN)nyp0234277'; 909 notes 'Not for export in OCLC Reclamation Project' / 'OCLC Holdings Update Project Exclusion 2022'). 'Library has' enumeration: NONE EXISTS — the bib page has no holdings/items section (search result lists '0 resources'; bib page says only 'Please contact a librarian for assistance'); MARC has no 866 field. NYPL therefore does NOT state which years/reels it holds and does NOT confirm coverage of 1962-1963. One MARC rendering showed a cataloger's query note 500 'No. 36 1962?' (suggesting the filmed run may begin around no. 36, 1962) — not a holdings statement, and it vanished on reload (MARC page rendered two different field sets; the stable facts quoted here were identical in both). Local note: 'Available from Center for Research Libraries (Chicago, Ill.)' — i.e. the CRL FOG MF-235 filming. No data ingested.",
    },
    "src_mop237_nypl_republique_b11886609": {
        "id": "src_mop237_nypl_republique_b11886609",
        "title": "Journal officiel de la République du Dahomey [microform] — NYPL Research Catalog bib b11886609 (14 reels)",
        "url": "https://www.nypl.org/research/research-catalog/bib/b11886609",
        "license": PD_GAZ_NYPL,
        "attribution": ATTR_NYPL,
        "note": "LEAD ONLY — bibliographic verification (Mop-up-237 parent live-browser leg, 2026-11-12 13:29-13:36 UTC; bib page + MARC read in full, no login wall). OCLC 4590694 CONFIRMED (MARC 001 = 4590694, 003 = OCoLC; Unique-identifier search returns exactly this record). Call number Sc+ 349.668-D — NOT a *ZAN-* number; held at the Schomburg Center for Research in Black Culture, Jean Blackwell Hutson Research and Reference Division. Reproduction note verbatim: 'Microfilm. année 58-86 (déc.1950-1975). New York : New York Public Library, 1962-1978. 14 microfilm reels ; 35 mm. (MN *ZZAN-2750).' CORRECTION to the mop-235/236 record: 14 reels, NOT 11 — the 11-reel figure came from LoC BIBFRAME instance 11201322 and is contradicted by NYPL's own catalog. 'Library has' enumeration, FULL and verbatim: 'Library has: Vol. 81, no. 26 (1970).' — NYPL holds a SINGLE issue (1 item available); the filming's 1950-1975 span is not NYPL's holdings. NYPL therefore cannot supply the 1963-1969 République issues. No data ingested.",
    },
    "src_mop237_crl_record_234607": {
        "id": "src_mop237_crl_record_234607",
        "title": "Journal officiel de la République du Dahomey — CRL Catalog record 234607 (MF-2519)",
        "url": "https://catalog.crl.edu/record/234607",
        "license": PD_GAZ_CRL,
        "attribution": ATTR_CRL,
        "note": "LEAD ONLY — bibliographic verification (Mop-up-237 parent live-browser leg, 2026-11-12 13:29-13:34 UTC; record + MARCXML read in full; the text tier's empty HTTP 202 did not recur). Holdings verbatim (HTML Details and MARCXML 590 $a, identical): 'MF-2519 CAMP Dec. 4, 1958-Dec. 15, 1968.' Reproduction verbatim (MARCXML 533): 'Microfilm. <Dec. 1, 1963-Nov. 1969>. Paris : A.C.R.P.P., 1971. microfilm reels ; 35 mm.' CAMP ANOMALY CONFIRMED AS GENUINE: the holdings span (1958-1968) starts five years before and ends a year before the film's own stated coverage (1963-1969) — a cataloguing discrepancy, not a misread. Publication Dates 1963-1969; 'Description based on: Dec. 1, 1963; title from caption'; 'Latest issue consulted: Jan. 1, 1969'; Frequency Semimonthly; OCoLC 551681740; LCCN 2010238276. Items section: NONE (Details / Formats / Add to Basket only; Statistics 'No data available') — structural, confirmed on re-read. Reel count: NONE anywhere (no 300 field, no 863/866 holdings fields in the MARCXML; 'microfilm reels' is given without a number). The ProQuest '1963-1969, 6 reels' identification vs this filming stays unverified. No data ingested.",
    },
    "src_mop237_crl_record_869630": {
        "id": "src_mop237_crl_record_869630",
        "title": "Journal officiel de la République du Niger — CRL Catalog record 869630 (FOG MF-235)",
        "url": "https://catalog.crl.edu/record/869630",
        "license": PD_GAZ_CRL,
        "attribution": ATTR_CRL,
        "note": "LEAD ONLY — bibliographic verification (Mop-up-237 parent live-browser leg, 2026-11-12 13:29-13:34 UTC; record + MARCXML read in full). Holdings verbatim (HTML Details and MARCXML 590 $a, identical): 'FOG MF-235 [v.26-28] 1959-1961; v.29-54 1962-1987.' Reproduction verbatim (MARCXML 533): 'Microfilm. Paris, A.C.R.P.P., 1971. microfilm reels ; 35 mm.' (no $m date range). ISSN 1729-6358; Imprint 'Porto-Novo : Impr. officielle du Dahomey'; Frequency 'Semimonthly, Jan. 15, 1962-'; Former Frequency 'Monthly, <jan. 1959>-Nov. 1960. / Weekly, Dec. 1960-Dec. 1961.'; 'Description based on: 26e année, no 1 (Jan. 1960); title from caption'; 'Latest issue consulted: 27e année, no 1 (Jan. 1, 1970)'; OCoLC 556248186; LCCN 2010238295. Items section: NONE (same layout as rec. 234607). Reel count: NONE, and no reel-to-year mapping — the only year mapping is the volume ranges inside the holdings line itself. CONSEQUENCE: FOG MF-235 DOES cover the western-Niger bracket window in principle (v.29-54 = 1962-1987, so the 1962-1963 issues are on this film), but the specific reels cannot be identified from the catalogue — only the physical film or a reel guide can settle it. No data ingested.",
    },
}
for k, v in NEW.items():
    assert k not in reg, k
    reg[k] = v

# ---------------------------------------------------------------- 2. Registry note appends
def append_note(key, text):
    assert key in reg, key
    reg[key]["note"] += text

append_note("src_mop228_proquest_french_studies_catalog",
    " [Mop-up-237 Pass C (2026-11-12): PAGE-ATTRIBUTION CORRECTION — the authoritative ProQuest PDF is now fetched in full from ProQuest's "
    "own site (https://prod-about.proquest.com/globalassets/proquest/files/excel-files/french_studies_catalog.pdf, USC014-01, Revised May "
    "2010, 12,898 lines in text tier; this supersedes the Yumpu copy as the citation source). The 6-reel 'Journal Officiel 1958 & "
    "1961-1970' Benin entry is on catalog p. 86 (NOT p. 93 as the mop-236 brief staged it); the Niger/JORN entry is on p. 89; p. 93 is the "
    "'Journal officiel de l'Union européenne' (30,600 fiche) with NO Niger/Dahomey content. Yumpu's extracted index line ('pp. 92-93 = "
    "Mauritius Monaco St. Peirre') is garbled; direct page reads override it. Niger entry verbatim (p. 89): 'Journal Officiel de la "
    "République du Niger / 1959 - 1968 / Niamey, Niger / Also available 1959-1987 on 22 reels 35mm / 5 reels 35mm' — a NEW western-Niger "
    "lead (ProQuest JORN 1959-1968 on 5 reels / 1959-1987 on 22 reels; holdings/reel contents unverified). NO 'Soudan' entry anywhere in "
    "pp. 86-90 — a negative for the French Sudan leg (Mali offerings start 1960). 6-reel identity PARTIALLY TESTED, NOT RESOLVED: the "
    "ProQuest '1963-1969, 6 reels' entry matches CRL MF-2519 on span+reels, but CRL's CAMP line starts Dec. 4, 1958 (anomaly — see "
    "src_mop237_crl_record_234607); set (a) is NOT shown to be CRL MF-2519 nor BnF MICR D-10042 (MICR D-10042 starts 1959, different "
    "provenance); OCLC 556248186 (JORN, Porto-Novo imprint, 195u) is only circumstantially consistent with set (a). Do NOT merge. HathiTrust: "
    "both OCLCs return no holdings.]")
append_note("src_mop236_loc_jorn_nypl_21reel",
    " [Mop-up-237 parent live-browser leg (2026-11-12 13:29-13:36 UTC): CORRECTION — NYPL's own Research Catalog bib b10171911 "
    "(https://www.nypl.org/research/research-catalog/bib/b10171911, call number *ZAN-T2961) states '22 microfilm reels', NOT 21, and "
    "carries NO OCLC number: a Unique-identifier search for OCLC 4346379 at NYPL returns 'No results found' (035 fields 'NN744505023' and "
    "'(WaOLN)nyp0234277'; 909 notes 'Not for export in OCLC Reclamation Project' / 'OCLC Holdings Update Project Exclusion 2022'). The "
    "21-reel figure in this entry's title/note is the LoC BIBFRAME instance 11220859 figure (LCCN 78645698, OCLC ocm04346379) — that "
    "filming's identity with NYPL's current 22-reel bib is now UNVERIFIED, and the 'only reel count recovered for ANY JORN filming' claim "
    "is superseded: NYPL's own filming is 22 reels. The NYPL bib also states NO holdings ('0 resources'; 'Please contact a librarian for "
    "assistance'; no 866 field), so 1962-1963 coverage at NYPL is unconfirmed. See new source src_mop237_nypl_jorn_b10171911.]")
append_note("src_mop235_loc_dahomey_rep_nypl_4590694",
    " [Mop-up-237 parent live-browser leg (2026-11-12 13:29-13:36 UTC): CORRECTION — NYPL's own Research Catalog bib b11886609 "
    "(https://www.nypl.org/research/research-catalog/bib/b11886609; OCLC 4590694 CONFIRMED: MARC 001 = 4590694, 003 = OCoLC) states '14 "
    "microfilm reels', NOT 11: 'Microfilm. année 58-86 (déc.1950-1975). New York : New York Public Library, 1962-1978. 14 microfilm reels ; "
    "35 mm. (MN *ZZAN-2750).' The 11-reel figure in this entry's note is the LoC BIBFRAME instance 11201322 figure and is contradicted by "
    "NYPL's own catalog. Call number Sc+ 349.668-D (Schomburg Center for Research in Black Culture). 'Library has' enumeration, FULL and "
    "verbatim: 'Library has: Vol. 81, no. 26 (1970).' — NYPL holds a SINGLE issue; the filming's 1950-1975 span is not NYPL's holdings, so "
    "NYPL cannot supply the 1963-1969 issues. The FOG MF-165 identification in this note (which rested on the LoC 11-reel figure) is now "
    "UNVERIFIED and should be re-checked: the NYPL filming spans 1950-1975 while CRL rec. 375452 (FOG MF-165) holds only 1969-1975 "
    "volumes. The mop-236 'reel counts in the family: 15 / 11 / 5' line is corrected to 15 / 14 / 5. See new source "
    "src_mop237_nypl_republique_b11886609.]")
append_note("src_mop236_bnf_jo_republique_dahomey_cb34467929r",
    " [Mop-up-237 parent live-browser leg (2026-11-12 13:29-13:34 UTC): SRU re-read via the LIVE BROWSER — SRU works there (the "
    "domain-policy block is text-tier-only). The bare identifier does NOT match the bib.ark index (0 records); the FULL ARK "
    "'ark:/12148/cb34467929r' is required (1 record, UNIMARC marcxchange). Record re-confirmed: 200 'Journal officiel de la République du "
    "Dahomey / Texte imprimé'; 210 'Porto-Novo, DY [s.n.] 1959-1975'; holdings 930/955: FOL-O3W-152 '1959-1975' and MICR D-10042 "
    "'|1959-1970 (lac)' — still NO reel count, NO digitised-holdings note, NO 856/Gallica link. HTML record page confirms the same. Linked "
    "titles: preceding 'Journal officiel du Dahomey' ($0 42355727), succeeding 'Journal officiel de la République populaire du Bénin' "
    "($0 34495422); author 710 $3 11883010 = the Dahomey authority (ISNI 0000000106734193), resolving linked notice cb11883010c. data.bnf.fr "
    "would NOT load in the live browser (two attempts left the tab on chrome://newtab/, no error page) — linked notices cb38495122t and "
    "cb328021196 remain unresolved. The 6-reel identity stays unresolved; MICR D-10042's span (1959-1970) overlaps both ProQuest 6-reel "
    "entries but matches neither exactly (the generic entry includes a 1958 issue, outside MICR D-10042's span).]")
append_note("src_mop236_worldcat_crl_film_records",
    " [Mop-up-237 Pass C (2026-11-12): the 'OCLC 556248186: 9 editions in 41 libraries incl. CRL' claim could NOT be verified in text tier "
    "(WorldCat holdings behind sign-in; title page fetched, no holdings/editions/span data visible) — treat as UNVERIFIED, not established. "
    "HathiTrust returns no holdings for either OCLC 551681740 or 556248186 (re-confirmed).]")
append_note("src_mop232_crl_catalog_fog",
    " [Mop-up-237 parent live-browser leg (2026-11-12 13:29-13:34 UTC): rec. 234607 (République, MF-2519) and rec. 869630 (JORN, FOG MF-235) "
    "RE-READ live — the text tier's empty HTTP 202 for 234607 did not recur (first live view briefly blank, then the record rendered fully "
    "on re-read). Holdings confirmed verbatim: 234607 'MF-2519 CAMP Dec. 4, 1958-Dec. 15, 1968' (MARCXML 590 $a identical) — the CAMP anomaly "
    "is a GENUINE cataloguing discrepancy (holdings start 5 years before and end a year before the film's own Dec. 1, 1963-Nov. 1969 "
    "coverage), not a misread; 869630 'FOG MF-235 [v.26-28] 1959-1961; v.29-54 1962-1987'. Both records still have NO Items section "
    "(structural) and NO reel count anywhere (no 300/863/866 fields). Consequence for the western-Niger bracket: FOG MF-235 DOES cover "
    "1962-1987 (v.29-54) in principle, but the 1962-1963 reels cannot be identified from the catalogue. New dedicated sources "
    "src_mop237_crl_record_234607 / src_mop237_crl_record_869630.]")
append_note("src_mop229_annuaire_bdl_gallica_serial",
    " [Mop-up-237 Pass B (2026-11-12): DOUBLE NEGATIVE for the 1963/64/65 issues via non-Gallica routes — no digitised copy exists anywhere "
    "accessible: archive.org 0 hits; HathiTrust holds only 1977+; Cnum/Persée none; IMCCE confirms digitisation is a BnF/Gallica programme. "
    "Post-1960 West African coverage UNRESOLVED: van Gent (IANA tz, Jul 2025) says coverage is 'limited to France and its colonies only'; "
    "the legal-time section is confirmed present in 1960/61 for France only — whether independent Niger/Dahomey/Mali appear in 1963/64/65 "
    "is inference, not a reading. Whitaker's Almanack 1965 is the same story (Pass B): no accessible full copy — archive.org only the "
    "lending-restricted copy; Google Books snippet-only and now rate-limited (HTTP 429); HathiTrust record 010417126 holds eds. 100-131 "
    "only, no ed. 97 (1965); record 007833466 has no 1965 item; UPenn confirms later volumes searchable-not-readable. Both candidates stay "
    "human-borrow / Gallica-only. METHOD NOTE: the BnF catalogue SRU endpoint is NOW domain-blocked in the text tier (worked as recently as "
    "mop-236-C the same day); it still works in the live browser with the full ARK in the bib.ark query.]")

# ---------------------------------------------------------------- 3. Followup annotations + new items
fu = prog["followups"]["items"]

def annotate(key, text):
    assert key in fu, key
    fu[key]["detail"] = fu[key].get("detail", "") + " " + text

annotate("mop236-nypl-yumpu-93",
    "[Mop-up-237, 2026-11-12: WORKED, both legs, via 2 parent live-browser sessions (13:29-13:36 UTC) + Pass C text tier. (1) NYPL bibs read "
    "in full: JORN b10171911 (*ZAN-T2961) is 22 reels, NOT 21, carries NO OCLC 4346379 (Unique-identifier search: no results), and states NO "
    "holdings ('0 resources' — 1962-1963 coverage unconfirmed; one MARC rendering showed a 500 note 'No. 36 1962?', not a holdings "
    "statement). République b11886609 (OCLC 4590694 confirmed) is 14 reels, NOT 11, Schomburg Center, holdings = ONE issue only (vol. 81, "
    "no. 26, 1970). Both mop-236 reel counts are corrected; neither NYPL filming supplies the bracket-window issues. New sources "
    "src_mop237_nypl_jorn_b10171911 / src_mop237_nypl_republique_b11886609; corrections appended to src_mop236_loc_jorn_nypl_21reel and "
    "src_mop235_loc_dahomey_rep_nypl_4590694. (2) ProQuest catalog p. 93: PAGE ATTRIBUTION CORRECTED — the authoritative PDF (ProQuest's own "
    "site, USC014-01, May 2010) shows the 6-reel entry on p. 86, the Niger/JORN entry on p. 89 ('1959-1968, 5 reels; also 1959-1987, 22 "
    "reels' — NEW western-Niger lead), and p. 93 is the EU Official Journal with no Niger content; NO 'Soudan' entry in pp. 86-90. See "
    "src_mop228_proquest_french_studies_catalog note.]")
annotate("mop235-crl-republique-reel-count",
    "[Mop-up-237, 2026-11-12: RE-READ live (parent browser leg, 13:29-13:34 UTC) — rec. 234607 holdings 'MF-2519 CAMP Dec. 4, 1958-Dec. 15, "
    "1968' confirmed verbatim (HTML + MARCXML 590 $a identical); the CAMP anomaly (holdings 1958-1968 vs film coverage Dec. 1, 1963-Nov. "
    "1969) is a GENUINE cataloguing discrepancy, not a misread. Still NO Items section (structural) and NO reel count anywhere (no "
    "300/863/866 fields). The ProQuest '1963-1969, 6 reels' identification vs CRL MF-2519 stays unverified — the span match is now "
    "qualified by the CAMP anomaly. New dedicated source src_mop237_crl_record_234607. BnF MICR D-10042 re-read via live-browser SRU: "
    "1959-1970 (lac.), still no reel count (see mop236-micr-d-10042-reel-count).]")
annotate("mop235-jorn-reel-mapping",
    "[Mop-up-237, 2026-11-12: NYPL leg WORKED (parent browser, 13:29-13:36 UTC) — NYPL's own JORN filming is 22 reels (b10171911, *ZAN-T2961), "
    "NOT the 21-reel OCLC 4346379 filming carried from mop-236 (OCLC 4346379 is not attached to the NYPL bib at all); the LoC 21-reel "
    "figure's identity with NYPL's bib is unverified. NYPL states NO holdings for JORN, so the 1962-1963 issues cannot be confirmed held "
    "at NYPL from the catalogue — a librarian query is the only route (new item mop237-nypl-librarian-query). CRL FOG MF-235 re-read: "
    "holdings 'v.26-28 1959-1961; v.29-54 1962-1987' — the film DOES cover the bracket years in principle, but no reel-to-year map exists. "
    "NEW LEAD: ProQuest JORN 1959-1968 on 5 reels / 1959-1987 on 22 reels (catalog p. 89) — holdings unverified (new item "
    "mop237-proquest-niger-jorn-holdings). Bracket unchanged (1962-01, ...].]")
annotate("mop223-western-niger-plus1",
    "[Mop-up-237, 2026-11-12: Bracket UNCHANGED (1962-01, ...]. NYPL JORN bib read live: 22 reels, no holdings stated — NYPL cannot confirm "
    "1962-1963 coverage (librarian query only). CRL FOG MF-235 covers 1962-1987 by volume range (v.29-54) but has no reel map. NEW LEAD: "
    "ProQuest offers JORN 1959-1968 on 5 reels and 1959-1987 on 22 reels (catalog p. 89) — find holding libraries and reel contents "
    "(new item mop237-proquest-niger-jorn-holdings). BnF print FOL-O3W-149 (1959-1977) remains the best route. niamey-ne 1960 row stays "
    "DISPUTED.]")
annotate("mop223-dahomey-plus1-adoption",
    "[Mop-up-237, 2026-11-12: Bracket UNCHANGED (1954-12, 1956-12]. NYPL République bib read live: 14 reels (not 11), holdings = ONE issue "
    "only (vol. 81, no. 26, 1970) — NYPL is NOT a route for the 1963-1969 issues, let alone the 1955-1956 adoption window. BnF print "
    "FOL-LC12-352 (1948-1958) remains the best route; BnF print FOL-O3W-152 (République title, 1959-1975, same record as MICR D-10042) is "
    "a second print holding for the later window (new item mop237-bnf-fol-o3w-152).]")
annotate("mop236-micr-d-10042-reel-count",
    "[Mop-up-237, 2026-11-12: SRU re-read via LIVE BROWSER (text tier now domain-blocked) — full ARK 'ark:/12148/cb34467929r' required for the "
    "bib.ark index; record re-confirmed: MICR D-10042 '1959-1970 (lac.)', still NO reel count, no digitised note, no 856 link. Its span "
    "overlaps both ProQuest 6-reel entries but matches neither exactly (the generic entry includes a 1958 issue, outside MICR D-10042's "
    "span). data.bnf.fr would not load in the live browser — linked notices cb38495122t / cb328021196 still unresolved; cb11883010c resolved "
    "as the Dahomey authority (710 $3 11883010, ISNI 0000000106734193). The human reel-count leg at BnF is still the cheapest identity test.]")
annotate("mop236-whitakers-1965-borrow",
    "[Mop-up-237, 2026-11-12: Pass B double negative — NO accessible copy exists: archive.org only the lending-restricted copy; Google Books "
    "snippet-only and now rate-limited (HTTP 429); HathiTrust record 010417126 holds eds. 100-131 only, no ed. 97 (1965); record 007833466 "
    "has no 1965 item; UPenn confirms later volumes searchable-not-readable. The table was NOT read; Niger presence/absence and Dahomey's "
    "1965 entry remain unknown. Human borrow only — do not re-search the same routes.]")
annotate("mop236-annuaire-gallica-1963-65",
    "[Mop-up-237, 2026-11-12: Pass B double negative — NO non-Gallica digitised copy of the 1963/64/65 Annuaire exists: archive.org 0 hits; "
    "HathiTrust only 1977+; Cnum/Persée none; IMCCE confirms digitisation is a BnF/Gallica programme. Post-1960 West African coverage "
    "UNRESOLVED (van Gent: 'limited to France and its colonies only'; legal-time section confirmed present in 1960/61 for France only). "
    "Gallica /date retry only on a changed condition (blocked 8 runs).]")

fu["mop236-nypl-yumpu-93"]["status"] = "worked-mop-up-237"

NEW_FU = {
    "mop237-proquest-niger-jorn-holdings": {
        "status": "open",
        "detail": "[Mop-up-237, 2026-11-12] NEW LEAD from the authoritative ProQuest catalog (p. 89): 'Journal Officiel de la République du Niger / "
        "1959 - 1968 / Niamey, Niger / Also available 1959-1987 on 22 reels 35mm / 5 reels 35mm'. Find holding libraries for the 5-reel "
        "(1959-1968) and 22-reel (1959-1987) sets and any reel-level contents/reel guides. If any library's reel guide maps reels to years, "
        "the 1962-1963 issues covering the western-Niger bracket (1962-01, ...] could be read without BnF travel. Related: WorldCat full "
        "holdings for OCLC 551681740 and 556248186 (sign-in) — parent live-browser leg. Do NOT merge these sets with CRL FOG MF-235 or with "
        "the NYPL 22-reel filming on span evidence alone.",
    },
    "mop237-nypl-librarian-query": {
        "status": "open",
        "detail": "[Mop-up-237, 2026-11-12] NYPL JORN bib b10171911 (*ZAN-T2961, 22 reels, MN *ZZAN-3500) states NO holdings ('0 resources'; 'Please "
        "contact a librarian for assistance'; no 866 field). A librarian query is the only route to learn which years/reels NYPL holds — "
        "ask whether the 1962-1963 issues are on the film and whether the film can be consulted/scanned. Also resolve the OCLC 4346379 / "
        "21-reel filming identity question: LoC BIBFRAME instance 11220859 (LCCN 78645698, OCLC ocm04346379, '21 microfilm reels') is not "
        "attached to NYPL's current bib — is it the same filming under an old OCLC link, or a different filming? NYPL's Ask service is "
        "registered (src_nypl_ask); a human query is the route.",
    },
    "mop237-crl-camp-anomaly": {
        "status": "open",
        "detail": "[Mop-up-237, 2026-11-12] CRL rec. 234607 (MF-2519) CAMP-line anomaly, confirmed genuine on live re-read: holdings 'MF-2519 CAMP "
        "Dec. 4, 1958-Dec. 15, 1968' vs the film's own reproduction note '<Dec. 1, 1963-Nov. 1969>'. The holdings span starts five years before "
        "and ends a year before the filmed coverage. Possible readings: (a) the CAMP line describes CRL's broader holdings across the title "
        "family (cf. the MF-2519 r.19/1967 item row on rec. 942596 suggesting reels numbered across the family); (b) a cataloguing error. "
        "The anomaly qualifies the ProQuest '1963-1969, 6 reels' span-match identification — do not merge on span alone. Route: CRL reference "
        "query, or the physical film / a reel guide.",
    },
    "mop237-bnf-sru-live-browser": {
        "status": "open",
        "detail": "[Mop-up-237, 2026-11-12] METHOD: the BnF catalogue SRU endpoint (catalogue.bnf.fr/api/SRU) is NOW domain-blocked in the text tier "
        "(worked as recently as mop-236-C the same day) but WORKS in the live browser. The bare identifier does NOT match the bib.ark index "
        "(0 records); the FULL ARK 'ark:/12148/cb34467929r' is required. Future Pass A legs needing MARCXML should use the live browser (or "
        "another catalogue: Sudoc/WorldCat) — do not burn runs re-trying the text-tier SRU route. data.bnf.fr would not load in the live "
        "browser (two attempts, no error page) — linked notices cb38495122t / cb328021196 remain unresolved via that route.",
    },
    "mop237-bnf-fol-o3w-152": {
        "status": "open",
        "detail": "[Mop-up-237, 2026-11-12] BnF print holding FOL-O3W-152: 'Journal officiel de la République du Dahomey' in PRINT, 1959-1975 "
        "(Tolbiac; same catalogue record cb34467929r as microfilm MICR D-10042). A second print route for the Dahomey window besides "
        "FOL-LC12-352 (1948-1958) — relevant to the later République era (1963-1969 6-reel identity question) and to any post-1958 Dahomey "
        "check. Human leg: confirm issue-level holdings at Tolbiac and whether the 1963-1969 issues are present.",
    },
}
for k, v in NEW_FU.items():
    assert k not in fu, k
    fu[k] = v
prog["followups"]["date"] = "2026-11-12"
prog["followups"]["pass"] = "mop-up-237"

# ---------------------------------------------------------------- 4. research_progress.json completed[] + lock clear
prog["completed"].append({
    "id": "mop-up-237",
    "date": "2026-11-12",
    "summary": "Mop-up-237 (mop-236 AOF follow-through) via coordinator + 3 research passes + 2 parent live-browser sessions, all primary/PD/facts-only. 819 cities (+0), 1953 sources (+4), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — PROQUEST PAGE ATTRIBUTION CORRECTED: the authoritative ProQuest PDF (ProQuest's own site, USC014-01, May 2010) puts the 6-reel 'Journal Officiel 1958 & 1961-1970' entry on catalog p. 86, the Niger/JORN entry on p. 89, and p. 93 is the EU Official Journal — 'p. 93' was wrong; new western-Niger lead: ProQuest JORN 1959-1968 on 5 reels / 1959-1987 on 22 reels (holdings unverified); NO 'Soudan' entry in pp. 86-90. HEADLINE — NYPL BIBS READ LIVE: JORN b10171911 is 22 reels (not 21), carries NO OCLC 4346379, and states NO holdings — 1962-63 coverage unconfirmed; République b11886609 (OCLC 4590694 confirmed) is 14 reels (not 11), Schomburg Center, holdings = ONE issue only (vol. 81, no. 26, 1970). Both mop-236 reel counts corrected. HEADLINE — CRL RE-READ LIVE: rec. 234607 CAMP holdings 'Dec. 4, 1958-Dec. 15, 1968' confirmed verbatim — the anomaly vs the film's Dec. 1, 1963-Nov. 1969 coverage is genuine; rec. 869630 holdings 'v.26-28 1959-1961; v.29-54 1962-1987' — the film covers the bracket years in principle, but no reel counts or reel maps exist for either filming. HEADLINE — DOUBLE NEGATIVES: Whitaker's Almanack 1965 (no accessible copy; HathiTrust eds. 100-131 only; Google Books rate-limited) and Annuaire 1963/64/65 (no non-Gallica copy anywhere) both closed as negatives; post-1960 West African coverage unresolved. METHOD: BnF SRU newly domain-blocked in text tier but works in the live browser (full ARK required for bib.ark); MICR D-10042 re-confirmed 1959-1970 (lac.), still no reel count; data.bnf.fr would not load. 'OCLC 556248186: 9 editions in 41 libraries' now UNVERIFIED (holdings behind sign-in). Brackets unchanged: Dahomey (1954-12, 1956-12]; western Niger (1962-01, ...]; French Sudan (1937-04-03, 1956-02-25]. Next legs (mop-238): ProQuest Niger JORN holdings/reel-contents hunt; NYPL librarian query (JORN holdings + OCLC 4346379 identity); CRL CAMP-anomaly query; BnF FOL-O3W-152 print check; Gallica /date checks (NUMP-2377/NUMP-20366) on a changed condition only; BnF human print reads (JORN FOL-O3W-149; JO Dahomey FOL-LC12-352); Whitaker 1965 human borrow; LoC print JO Dahomey 1956-58; Daniel-only OldNews. Findings: hidden_files/mop237-{A,B,C}-findings.json, mop237-summary.json, mop237-browser-{nypl,crl-bnf}.json; encoder: tools/mop237_encode.py.",
})
prog["current"] = None
if "current_started_at" in prog:
    del prog["current_started_at"]

# ---------------------------------------------------------------- 5. Write back (cities untouched — assert no diff)
assert cities == cities_before, "cities.json changed unexpectedly"
assert reg != reg_before
json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
open(REG, "a").write("\n")
json.dump(prog, open(PROG, "w"), indent=1, ensure_ascii=False)
open(PROG, "a").write("\n")

after_sources = len(json.load(open(REG)))
assert after_sources == 1953, after_sources
after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
assert after_keys == 820 and after_cities == 819, (after_keys, after_cities)
print(f"OK: cities 819->{after_cities} (+0), sources {n_reg_before}->{after_sources} (+4)")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.278.0] - 2026-11-12

Mop-up-237 (mop-236 AOF follow-through) via coordinator + 3 research passes + 2 parent live-browser sessions, all primary/PD/facts-only. 819 cities (+0), 1953 sources (+4), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — PROQUEST PAGE ATTRIBUTION CORRECTED: the authoritative ProQuest French & Francophone Studies Catalog PDF, fetched in full from ProQuest's own site (USC014-01, Revised May 2010), puts the 6-reel 'Journal Officiel 1958 & 1961-1970' Benin entry on catalog p. 86, the Niger/JORN entry on p. 89, and p. 93 is the 'Journal officiel de l'Union européenne' (30,600 fiche) with no Niger/Dahomey content — the mop-236 brief's 'p. 93' staging was wrong (Yumpu's extracted index line is garbled; direct page reads override it). NEW WESTERN-NIGER LEAD (p. 89, verbatim): 'Journal Officiel de la République du Niger / 1959 - 1968 / Niamey, Niger / Also available 1959-1987 on 22 reels 35mm / 5 reels 35mm' — holdings/reel contents unverified. NO 'Soudan' entry anywhere in pp. 86-90 — a negative for the French Sudan leg (Mali offerings start 1960). 6-reel identity PARTIALLY TESTED, NOT RESOLVED: ProQuest '1963-1969, 6 reels' matches CRL MF-2519 on span+reels, but CRL's CAMP line starts Dec. 4, 1958 (anomaly, see below); set (a) is NOT shown to be CRL MF-2519 nor BnF MICR D-10042. HEADLINE — NYPL BIBS READ LIVE (13:29-13:36 UTC, no login wall): JORN bib b10171911 (*ZAN-T2961) is 22 microfilm reels, NOT 21 — the 21-reel figure came from LoC BIBFRAME instance 11220859 (OCLC ocm04346379), which is NOT attached to this NYPL bib (Unique-identifier search for OCLC 4346379 returns 'No results found'; 035 fields 'NN744505023' / '(WaOLN)nyp0234277'; 909 'Not for export in OCLC Reclamation Project' / 'OCLC Holdings Update Project Exclusion 2022'). The NYPL bib states NO holdings ('0 resources'; 'Please contact a librarian for assistance'; no 866 field), so 1962-1963 coverage at NYPL is unconfirmed — a librarian query is the only route (one MARC rendering showed a cataloger's query note 500 'No. 36 1962?', not a holdings statement). République bib b11886609 (OCLC 4590694 CONFIRMED) is 14 microfilm reels, NOT 11 — the 11-reel figure came from LoC BIBFRAME instance 11201322 and is contradicted by NYPL's own catalog; call number Sc+ 349.668-D, Schomburg Center; 'Library has' enumeration, FULL and verbatim: 'Library has: Vol. 81, no. 26 (1970).' — NYPL holds a SINGLE issue, so NYPL cannot supply the 1963-1969 issues. Both mop-236 reel counts are corrected (the 'reel counts in the family: 15 / 11 / 5' line is now 15 / 14 / 5), and the FOG MF-165 identification resting on the 11-reel figure is now unverified. HEADLINE — CRL RE-READ LIVE (13:29-13:34 UTC): rec. 234607 (République, MF-2519) holdings 'MF-2519 CAMP Dec. 4, 1958-Dec. 15, 1968' confirmed verbatim (HTML + MARCXML 590 $a identical) — the CAMP anomaly vs the film's own '<Dec. 1, 1963-Nov. 1969>' coverage is a GENUINE cataloguing discrepancy, not a misread; rec. 869630 (JORN, FOG MF-235) holdings 'FOG MF-235 [v.26-28] 1959-1961; v.29-54 1962-1987' — the film DOES cover the western-Niger bracket years in principle (v.29-54 = 1962-1987), but with no reel count or reel-to-year map the 1962-1963 reels cannot be identified from the catalogue. Both records still have NO Items section (structural) and NO reel count anywhere (no 300/863/866 fields). HEADLINE — DOUBLE NEGATIVES (Pass B): Whitaker's Almanack 1965 — no accessible full copy (archive.org only the lending-restricted copy; Google Books snippet-only and now rate-limited HTTP 429; HathiTrust record 010417126 holds eds. 100-131 only, no ed. 97 (1965); record 007833466 has no 1965 item); Annuaire du Bureau des Longitudes 1963/64/65 — no non-Gallica digitised copy anywhere (archive.org 0 hits; HathiTrust only 1977+; Cnum/Persée none; IMCCE confirms digitisation is a BnF/Gallica programme). Post-1960 West African coverage in the Annuaire stays unresolved (van Gent: 'limited to France and its colonies only'; legal-time section confirmed present in 1960/61 for France only). METHOD: BnF catalogue SRU is NOW domain-blocked in the text tier (worked as recently as mop-236-C the same day) but WORKS in the live browser — the bare identifier does not match the bib.ark index (0 records); the FULL ARK 'ark:/12148/cb34467929r' is required. Live-browser SRU re-read confirms MICR D-10042 as 1959-1970 (lac.), still no reel count; NEW print holding on the same record: FOL-O3W-152 (République title, print, 1959-1975) — a second print route for the Dahomey window. data.bnf.fr would not load in the live browser — linked notices cb38495122t / cb328021196 still unresolved; cb11883010c resolved as the Dahomey authority (710 $3 11883010, ISNI 0000000106734193). CORRECTION: 'OCLC 556248186: 9 editions in 41 libraries incl. CRL' could NOT be verified in text tier (holdings behind sign-in) — treat as unverified, not established. Gallica NOT retried (blocked 8 runs; no changed condition). Brackets unchanged: Dahomey (1954-12, 1956-12]; western Niger (1962-01, ...]; French Sudan (1937-04-03, 1956-02-25]. Next legs (mop-238): ProQuest Niger JORN holdings/reel-contents hunt; NYPL librarian query (JORN holdings + OCLC 4346379 identity); CRL CAMP-anomaly query; BnF FOL-O3W-152 print check; Gallica /date checks (NUMP-2377/NUMP-20366) on a changed condition only; BnF human print reads (JORN FOL-O3W-149, 1962-63; JO Dahomey FOL-LC12-352, 1955-56); Whitaker 1965 human borrow; LoC print JO Dahomey 1956-58; Daniel-only OldNews. Findings: hidden_files/mop237-{A,B,C}-findings.json, mop237-summary.json, mop237-browser-{nypl,crl-bnf}.json; encoder: tools/mop237_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.277.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.278.0 prepended")
