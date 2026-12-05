#!/usr/bin/env python3
"""Mop-up-226 progress update (parent): completed entry + followups surgery.
Run AFTER tools/mop226_encode.py. Preserves every followup item not named here.
"""
import json
from pathlib import Path

P = Path(__file__).resolve().parents[1] / "research_progress.json"
d = json.load(open(P))
assert d["current"] == "mop-up-226", d["current"]
fu = d["followups"]["items"]

COMPLETED = {
    "id": "mop-up-226",
    "date": "2026-11-10",
    "summary": "Mop-up-226 (mop-225 AOF follow-through) via coordinator + 3 research passes + 3 parent live-browser legs (Gallica title records x3), all primary/PD/facts-only. 813 cities (+0), 1860 sources (+11), 0 override rows added, 5 rows re-cited, validate 13/13, 0 merged-chain breaks. HEADLINE — GALLICA TITLE MAP PINNED: JO Niger title cb32802170z holds 1938-1949 only (7 issues; no 1957-59); JO Dahomey title cb42355727g holds 1951-1953 only (85 title-page / 65 year-page issues; no 1935-50 or 1954-56); JORM title cb328021045 holds 1958 (4 issues, all viewable) — closes mop224-gallica-jorm-1958; bpt6k9642176g reconciled as the N°1 issue ark. HEADLINE — 1934 CITATION FIX: the five 1934 no-ops (bamako/kayes/conakry/nouakchott/niamey) re-cited from the 1911 Ponty arrêté to the 1934 Brévié instrument; all seven AOF cities' 1934 no-ops now cite the 1934 instrument. No bracket moved (Dahomey (1935, 1956-12]; western Niger (1959-12, 1960-01-01]; French-Sudan (1937-04-03, 1956-02-25]). JRASC Oct 1958 firsthand read corroborates the Dec-1956 upper bounds (March 1957 table; no narrowing). Guinea 1911 no. 247 read at issue level: no Nº 1077 (negative). Corrections: Pass A's cb41207484m parent-title inference superseded by firsthand cb32802170z; coordinator summary's 'Kati awaiting encode' line wrong (Kati encoded mop-225). TOP NEXT LEG: Gallica JO Soudan ark bpt6k9663740s coverage (Apr-Dec 1937 could close the French-Sudan bracket). CHANGELOG 0.267.0.",
}
assert all(c["id"] != "mop-up-226" for c in d["completed"])
d["completed"].append(COMPLETED)


def append_item(key, text):
    assert key in fu, key
    fu[key]["detail"] = fu[key].get("detail", "") + text


def set_status(key, status):
    assert key in fu, key
    fu[key]["status"] = status


# --- Resolved / worked this run.
set_status("mop225-gallica-jo-niger-title", "worked-mop-up-226")
append_item("mop225-gallica-jo-niger-title",
    " [Mop-up-226, 2026-11-10] RESOLVED for this title: parent live-browser "
    "leg 1 read the title record directly (ark cb32802170z, "
    "https://gallica.bnf.fr/ark:/12148/cb32802170z/date) — '6 Years "
    "available - 7 Issues', digitised 1938-1949 ONLY (1938:1, 1941:1, "
    "1942:1, 1946:1, 1947:2, 1949:1); NO 1957/58/59 issues. The western-"
    "Niger instrument leg stays with BnF print (Fol.Lc.12.357) / JORN "
    "(Fol.Ow 149) / Meiji microfilm. Pass A's inference that no. 190's "
    "parent title is cb41207484m is SUPERSEDED — cb32802170z was derived "
    "firsthand from the issue page's own 'See all issues for the year "
    "1947' link. The Territoire title (cb412074880) /date check remains a "
    "live-browser leg (new item mop226-gallica-niger-territoire-date). "
    "MINOR FLAG: the browser report called the known issue ark '1 Jan "
    "1947' vs the Wikipedia citation's 'no. 190, 1 Apr 1947' — with 2 "
    "issues listed for 1947 both may exist (new item "
    "mop226-jo-niger-issue-date).]")
set_status("mop225-gallica-jo-dahomey-title", "worked-mop-up-226")
append_item("mop225-gallica-jo-dahomey-title",
    " [Mop-up-226, 2026-11-10] RESOLVED as a partial negative: parent "
    "live-browser leg 2 read the title record directly (ark cb42355727g, "
    "https://gallica.bnf.fr/ark:/12148/cb42355727g/date) — '3 Years "
    "available - 85 Issues': 1951 (42), 1952 (35), 1953 (8); NO "
    "digitised issues for 1935-1950 or 1954-1956. Count discrepancy: "
    "the year pages say 30/27/8 = 65. The 1946 Whitman window stays off "
    "Gallica; the Colonie title (cb328020595, 1894-1948) /date check is "
    "the remaining Gallica route for 1946 (new item "
    "mop226-gallica-dahomey-colonie-date).]")
set_status("mop224-gallica-jorm-1958", "closed-mop-up-226")
append_item("mop224-gallica-jorm-1958",
    " [Mop-up-226, 2026-11-10] CLOSED: parent live-browser leg 3 — the "
    "Archontology '1958' link is live and resolves to Gallica title ark "
    "cb328021045 (https://gallica.bnf.fr/ark:/12148/cb328021045/date), "
    "'1 Year available - 4 Issues', all 1958, all verified viewable: "
    "N° 1, 24 Nov 1958 (bpt6k9642176g); N° 3, 10 Dec 1958 "
    "(bpt6k9642177w); N° 4, 15 Dec 1958 (bpt6k96421789); N° 5, 31 Dec "
    "1958 (bpt6k9642179q). N° 2 absent; 1959-1960 not on Gallica. "
    "RECONCILIATION: bpt6k9642176g is the N° 1 ISSUE ark, not a separate "
    "periodical-notice ark. Caveat: the 1958 issues post-date the "
    "French-Sudan return bracket, so they cannot contain the return "
    "instrument.]")
set_status("mop225-1934-noop-citation-inconsistency", "worked-mop-up-226")
append_item("mop225-1934-noop-citation-inconsistency",
    " [Mop-up-226, 2026-11-10] FIXED: the five rows (bamako-ml, "
    "kayes-ml, conakry-gn, nouakchott-mr at 1934-02-26T00:00:00Z; "
    "niamey-ne at 1934-02-26T01:00:00Z) were re-cited to "
    "src_jo_soudan_1934_brevie_arrete_19340226 (values unchanged, "
    "no-ops; audit clause appended to each row note). All seven AOF "
    "cities' 1934 no-ops now cite the 1934 instrument. Encoder: "
    "tools/mop226_encode.py; CHANGELOG 0.267.0.]")
set_status("mop98-timbuktu-zone-mapping", "closed-mop-up-226")
append_item("mop98-timbuktu-zone-mapping",
    " [Mop-up-226, 2026-11-10] UNDERLYING 1934 DISPUTE NOW CLOSED: the "
    "1934 instrument was found and read verbatim in mop-223 (Brévié "
    "arrêté, JO Soudan 15 May 1934, pp. 246-247), the seed's 1934 rows "
    "were refuted as stated for all eight AOF cities, and mop-226 "
    "re-cited the last five 1934 no-ops to the 1934 instrument — all "
    "seven AOF cities' 1934 no-ops now cite it. No part of this item "
    "remains open.]")

# --- Open items with mop-226 additions.
append_item("mop223-dahomey-plus1-adoption",
    " [Mop-up-226, 2026-11-10] Gallica title map now pinned: both "
    "Dahomey runs have title pages (Colonie 1894-1948 cb328020595; "
    "Dahomey 1948-58 cb42355727g); the 1948-58 title holds 1951-53 only, "
    "so the 1946 window's Gallica route is the Colonie title /date "
    "check (new item mop226-gallica-dahomey-colonie-date). New almanac "
    "routes: Annuaire du Bureau des longitudes 1946-56 (Gallica) + "
    "American Nautical Almanac 1946-56 (HathiTrust) — new items "
    "mop226-annuaire-1946-56. JRASC Oct 1958 firsthand read (March 1957 "
    "table) corroborates the Dec-1956 upper bound but does not narrow "
    "it. Mêtinhoué thesis identified (Univ. d'Abomey-Calavi) — lead to "
    "JO Dahomey special issues 1946-57 at Archives nationales, "
    "Porto-Novo (src_metinhoue_thesis).]")
append_item("mop223-sudan-return-instrument",
    " [Mop-up-226, 2026-11-10] NEW TOP LEAD: Gallica periodical notice "
    "bpt6k9663740s for JO du Soudan français 1921-1958 (coverage "
    "unverified; src_gallica_jo_soudan_notice) — if Apr-Dec 1937 is "
    "covered, the return instrument may be readable without the BnF "
    "print leg (new item mop226-gallica-jo-soudan-ark). JRASC Oct 1958 "
    "firsthand read (March 1957 table) corroborates GMT, later than "
    "the 1956-02-25 upper bound — no narrowing.]")
append_item("mop223-western-niger-plus1",
    " [Mop-up-226, 2026-11-10] Gallica JO Niger title (cb32802170z) "
    "holds 1938-1949 only — no 1957-59 under that title; the Territoire "
    "title (cb412074880) /date check remains (new item "
    "mop226-gallica-niger-territoire-date). Other-almanac witness "
    "found: The Air Almanac 1961/1962 STANDARD TIMES table (HathiTrust "
    "full view) — live-browser leg (new item mop226-air-almanac-6162). "
    "BnF JO Niger reading leg (Fol.Lc.12.357 + Fol.Ow 149) still the "
    "only route that can fix the move date.]")
append_item("mop224-guinea-portal-1912-13",
    " [Mop-up-226, 2026-11-10] 1911 no. 247 NOW READ at issue level "
    "(3,599 lines OCR): no '1077', no 'heure légale', no JO AOF "
    "reference table — the last portal issue that could have carried a "
    "Nº 1077 follow-up is eliminated (text-layer negative; "
    "src_jo_guinee_1911_no247). Portal index page opened (1,870 "
    "results, year filter; src_guinea_jo_portal_index) — the definitive "
    "1912/13 browse is now a precisely staged live-browser leg using "
    "that filter. No 1912-13 issue found in search (search-index "
    "negative only).]")
append_item("mop223-jo-aof-republication",
    " [Mop-up-226, 2026-11-10] 'Not in Gallica' now corroborated by two "
    "independent BnF sources: catalogue title cb32802025v has no 856 "
    "Gallica link, and the BnF LibGuide marks the JOAOF row "
    "'Années numérisées: x / Lien Gallica: x' (print FOL-LC12-341, "
    "microfilm M-5696; src_bnf_joaof_title). Live-browser Gallica "
    "confirmation still staged because catalogue 856 is demonstrably "
    "incomplete for the Niger titles.]")
append_item("mop224-jo-aof-bnf-reading",
    " [Mop-up-226, 2026-11-10] Try the Gallica JO Soudan ark "
    "(bpt6k9663740s, new item mop226-gallica-jo-soudan-ark) FIRST — if "
    "its coverage includes Apr-Dec 1937, this print leg may be "
    "unnecessary. Otherwise this BnF leg (Fol.Lc.12.341) remains the "
    "fallback for the French-Sudan return act.]")
append_item("mop224-jo-niger-1957-59-reading",
    " [Mop-up-226, 2026-11-10] Gallica title record (cb32802170z) holds "
    "1938-1949 only — the 'no digitised JO Niger' record is now wrong "
    "only for that span; the 1957-59 issues remain BnF print + Meiji "
    "microfilm only, EXCEPT the untested Territoire title page "
    "(cb412074880/date; new item mop226-gallica-niger-territoire-date).]")
append_item("mop224-westfall-dahomey-pp143-145",
    " [Mop-up-226, 2026-11-10] Contents pinned (Pass B): Dahomey "
    "p. 145, French Sudan p. 150 (Niger p. 159 per the mop-225 index "
    "read). Body text still unread — only via the archive.org lending "
    "item frenchcolonialaf0000west (controlled digital lending, needs "
    "a borrow); the front-matter-only scan cannot yield it by any "
    "extraction method.]")

# --- New open items from mop-226.
NEW_ITEMS = {
    "mop226-gallica-jo-soudan-ark": {
        "status": "open",
        "detail": "[Mop-up-226, 2026-11-10] TOP NEXT LEG. Gallica periodical notice bpt6k9663740s for JO du Soudan français 1921-1958 (src_gallica_jo_soudan_notice; surfaced via Bibliothèque Eiffel fonds-documentaire records) — coverage UNVERIFIED. Live-browser leg: open the ark, check which years/issues are digitised; if Apr-Dec 1937 is covered, read for the French-Sudan -1->GMT return instrument; if 1956 is covered, read for any return confirmation. Same session: JORM ark bpt6k9642176g is the N°1 issue ark (reconciled mop-226) — no separate check needed.",
    },
    "mop226-gallica-niger-territoire-date": {
        "status": "open",
        "detail": "[Mop-up-226, 2026-11-10] Live-browser leg: Gallica Territoire du Niger — try https://gallica.bnf.fr/ark:/12148/cb412074880/date directly (no catalogue 856, but 856-absence is weak evidence: the Colonie title also lacks one yet holds a digitised 1947 issue). Record whether a title page exists and which years are present, esp. 1957-58 (nos. ~317-345). Same session: cb328020893/date (République du Niger 1959-60). Settles Niger 1957-59 Gallica status — the top digital route for the western-Niger instrument.",
    },
    "mop226-gallica-dahomey-colonie-date": {
        "status": "open",
        "detail": "[Mop-up-226, 2026-11-10] Live-browser leg: Gallica /date pages cb328020595 (JO de la Colonie du Dahomey 1894-1948, esp. 1946 issue arks) and cb42355727g (JO du Dahomey 1948-58, esp. 1956 issue arks). Record year lists + lacunae. The 1948-58 title is proven to hold 1951-53 only; the Colonie title is the remaining Gallica route for the 1946 Whitman window and the 1935-48 stretch of the Dahomey bracket.",
    },
    "mop226-air-almanac-6162": {
        "status": "open",
        "detail": "[Mop-up-226, 2026-11-10] Live-browser leg: HathiTrust The Air Almanac 1961 and 1962 STANDARD TIMES pages (full view; catalogue API https://catalog.hathitrust.org/api/volumes/oclc/2257061.html) — read the Niger / Dahomey / French West Africa entries. Independently-compiled NAO table — the only other-almanac witness found for the 1960-62 Niger tension (seed 1960-01-01 +1 vs Nautical Almanac Oct-1960/Oct-1961 GMT). HathiTrust returned 403 in the text tier on a single attempt (not retried).",
    },
    "mop226-annuaire-1946-56": {
        "status": "open",
        "detail": "[Mop-up-226, 2026-11-10] Live-browser leg: Gallica Annuaire du Bureau des longitudes editions 1946-1956 (Dahomey +1; French-Sudan return) and 1961-1962 (Niger) — locate arks via Gallica search, read the legal-time / fuseaux horaires tables for France and its colonies. IMCCE: 218 annuaires digitised (1797-1969); IANA tz-list confirms post-WWII editions still carry France-and-colonies time-zone info. Gallica-only in the text tier.",
    },
    "mop226-witherell-conover-viewer": {
        "status": "open",
        "detail": "[Mop-up-226, 2026-11-10] Live-browser leg: HathiTrust Witherell Record 102339077 full view (Univ. of California scan) and/or CRL record 711346 file list — read the Dahomey, Niger, and Soudan sections' JO entries. Only CRL files 007/009/070 are search-indexed; territory JO lists still unread. Conover 1960 likewise unread (HathiTrust record number TBD; HeinOnline holds it on 2 microfiche, src_heinonline_african_law_list39).",
    },
    "mop226-llmc-dahomey-niger": {
        "status": "open",
        "detail": "[Mop-up-226, 2026-11-10] LLMC Digital title search via a subscribing library (UW-Madison or Stanford) for 'Journal officiel du Dahomey' 1894-1955 and 'Journal officiel du Niger' 1957-59. Stanford gazette guide gives the LLMC navigation (Online Services > Browse Collections > Special Focus Collections > Foreign Official Gazettes). Only digitised route left untested for both target runs; the 1958-1975 Dahomey hit proves LLMC actually digitised this title family.",
    },
    "mop226-jrasc-page-image": {
        "status": "open",
        "detail": "[Mop-up-226, 2026-11-10] Page-image confirmation of the JRASC Oct 1958 Dahomey List I read (pp. 204-207, British Nautical Almanac table corrected March 1957): the djvu text layer scrambles the numeric offset column, so List membership is the legible evidence but the '01' figure needs a page image. Same live-browser session as the American Nautical Almanac 1947/50/53/56 STANDARD TIMES reads (HathiTrust Record 006085044).",
    },
    "mop226-jo-niger-issue-date": {
        "status": "open",
        "detail": "[Mop-up-226, 2026-11-10] MINOR. Gallica issue ark bpt6k9928247: mop-225 records it as JO du Niger no. 190, 1 Apr 1947 (Wikipedia/Eouagnignon citation, p. 85 = f95.image); the mop-226 parent browser leg called it '1 Jan 1947'. The title record (cb32802170z) lists 2 issues for 1947, so both may exist. Resolve by reading the issue's masthead/date line in the Gallica viewer on a later leg; does not affect any bracket or coverage conclusion.",
    },
}
for k, v in NEW_ITEMS.items():
    assert k not in fu, k
    fu[k] = v

d["followups"]["pass"] = "mop-up-226"
d["followups"]["date"] = "2026-11-10"
d["current"] = None
d["current_started_at"] = None
d["updated"] = "2026-11-10"

json.dump(d, open(P, "w"), indent=1, ensure_ascii=False)
open(P, "a").write("\n")
print("OK: completed mop-up-226 appended; followups pass=mop-up-226; "
      f"{len(NEW_ITEMS)} new open items; lock cleared")
print("total completed:", len(d["completed"]), "| followup items:", len(fu))
from collections import Counter
print(Counter(v.get("status", "?") for v in fu.values()).most_common(5))
print("open items:", sum(1 for v in fu.values() if v.get("status") == "open"))
