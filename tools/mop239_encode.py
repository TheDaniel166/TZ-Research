#!/usr/bin/env python3
"""Mop-up-239 encoder (mop-238 AOF follow-through, 2026-11-12).

Headline: the French Sudan east/west split is traced to 1932 — NBS Circular
399, Table 2, printed p. 16, read at page-image grade (200 dpi renders of the
NIST PDF): 'Sudan — Africa. Anglo-Egyptian: 30 deg E., 2 fast, 7 p.m. French:
Eastern 0 deg, 0, 5 p.m.; Western 15 deg W., 1 slow, 4 p.m.' Identical to the
1935 (Circ. 406, Table 4, p. 22) and 1950 (Circ. 496, Table 1, p. 26)
readings. The split therefore predates the 1934 Brevie arrete, which
formalised a split the Bureau already carried in September 1932; the arrete
cannot be used to date the split. Bamako/Kayes (western) were -1h at every
attested snapshot 1932-1950. 1925 is a NEGATIVE: NBS Circular 280, Table 2
(printed pp. 6-9), contains NO French Sudan row at all — only the aggregate
'West Africa: French — 0.00, 5 p.m., 0 deg', which must not be cited for
Bamako/Kayes (the table is internally inconsistent: Senegal, French Guinea,
Mauritania listed separately at -1h). Dahomey at GMT in 1925 (the OCR-implied
+1 is wrong — image unambiguous), consistent with the Dahomey +1 bracket.

Bracket verdict: STAY — French Sudan -1 -> GMT return stays
(1937-04-03, 1956-02-25]. The P&T attestation (JO Soudan 15 Sep 1956,
pp. 771/773) was not weakened beyond its already-known character (OCR grade,
incidental concours instruction, September sentence citing the 25 Feb 1956
arrete); the December-1956 Almanac backstop is firsthand (mop-223 leg 1 read
List II p. 264 from HathiTrust page images — the brief's 'never read
directly' premise was stale). IANA backzone / Shanks 1960-06-20 stays
contradicted by two independent witnesses and outside the bracket; lead-only,
not data. Van Gent Annuaire issue-by-issue list: NOT PUBLISHED (three tz
posts 20-23 July 2025 only; latest dated evidence 22 July 2025 'I have not
checked all issues yet'; no list on his personal site). Gallica is now
POLICY-BLOCKED in the text tier (9th consecutive Gallica failure, first as a
policy block rather than Cloudflare) — the JO Soudan 15 Sep 1956 page-image
re-read was NOT attempted in the live browser this run (8 consecutive
live-browser Cloudflare blocks, no changed condition); staged for mop-240.

This run encodes:
  - 1 new registry source (JO Soudan 15 Sep 1956 issue, ark bpt6k96496237 —
    the P&T attestation becomes citable from the registry, not only from
    mop-223 findings and row notes);
  - 3 registry note appends (NBS C399; NBS C280; van Gent Annuaire 2025);
  - 2 city row-note addenda (bamako-ml + kayes-ml 1960 disputed rows);
  - followup annotations (2 bracket items) + 2 items marked worked-mop-up-239
    + 3 new followup items; research_progress.json completed[] + lock clear;
    CHANGELOG 0.280.0; ATTRIBUTIONS.md regenerated; validate.py afterwards
    (outside this script).
"""
import copy
import json
import os
import sys
from datetime import datetime, timezone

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
assert isinstance(prog["current"], dict) and prog["current"].get("id") == "mop-up-239", prog["current"]

reg_before = copy.deepcopy(reg)
cities_before = copy.deepcopy(cities)

# ---------------------------------------------------------------- 1. New registry source
NEW_SOURCE_KEY = "src_mop239_jo_soudan_1956_09_15"
assert NEW_SOURCE_KEY not in reg, NEW_SOURCE_KEY
reg[NEW_SOURCE_KEY] = {
    "id": NEW_SOURCE_KEY,
    "title": "Journal officiel du Soudan français, 15 septembre 1956, A52 Nº 1326, pp. 771 and 773: two P&T concours decisions citing arrêté nº 1713 P. du 25 février 1956",
    "url": "https://gallica.bnf.fr/ark:/12148/bpt6k96496237",
    "license": "public domain (French colonial official journal, 1956; official text)",
    "attribution": "République française / Journal officiel du Soudan français",
    "note": "Mop-up-239 (2026-11-12): carries the P&T attestation behind the French Sudan -1 -> GMT return "
    "bracket endpoint 1956-02-25. Two September 1956 decisions (pp. 771 and 773, identical wording), OCR-grade "
    "transcription from mop-223 parent leg 9 (hidden_files/mop223-browser9-josoudan-findings.json, "
    "heure_legale_hits.10): 'Les heures indiquées pour les épreuves du concours dans l'arrêté nº 1713 P. du "
    "25 février 1956 sont les heures G. M. T. Pour les centres du Dahomey et du Niger, il y aura lieu de tenir "
    "compte du décalage de l'heure légale, afin que les épreuves se déroulent simultanément [dans tous les "
    "centres].' The '[dans tous les centres]' tail is an uncertain OCR reading. The attestation is INCIDENTAL "
    "(a synchronisation instruction inside a P&T concours arrêté, not a legal-time decree) and the GMT sentence "
    "sits in the September decisions, not in the 25 Feb 1956 arrêté itself — 'Sudan GMT by 25 Feb 1956' rests "
    "on the natural reading that the February exam hours were fixed in Sudan legal time. PAGE-IMAGE READ "
    "OUTSTANDING: Gallica is policy-blocked in the text tier (9th consecutive Gallica failure, first as a "
    "policy block rather than Cloudflare); the live-browser re-read was NOT attempted this run (8 consecutive "
    "live-browser Cloudflare blocks, no changed condition) and is staged as the single most valuable "
    "follow-up for mop-240 (new item mop239-jo-soudan-1956-09-15-page-image). The return instrument itself "
    "remains unlocated (JO AOF / ANOM / physical). Bracket (1937-04-03, 1956-02-25] UNCHANGED this run.",
}

# ---------------------------------------------------------------- 2. Registry note appends (no re-registration)
def append_note(key, text):
    assert key in reg, key
    reg[key]["note"] += text

append_note("src_mop106_nbs_circular399",
    " [Mop-up-239 Pass A (2026-11-12): French Sudan split read at PAGE-IMAGE grade — NIST PDF rendered to "
    "PNG at 200 dpi with pdftoppm; Sudan row and all neighbouring rows read from the rendered page images, "
    "NOT from the OCR text layer (the NIST text layer interleaves the Sudan sub-rows with the Straits "
    "Settlements and Sumatra rows and was used only to locate them). Circular 399, Table 2 (Continued), "
    "printed p. 16 (PDF p. 18 of 20): 'Sudan — Africa. Anglo-Egyptian: 30 deg E., 2 fast, 7 p.m. French: "
    "Eastern 0 deg, 0, 5 p.m.; Western 15 deg W., 1 slow, 4 p.m.' The split therefore predates the 1934 "
    "Brevie arrete (JO Soudan 15 May 1934), which formalised a split the Bureau already carried in September "
    "1932; the arrete cannot be used to date the split. Bamako/Kayes (western zone per the arrete) were -1h "
    "as of 1932. Neighbouring rows read from the same images: Dahomey 0 deg, 0, 'Adopted Jan. 1, 1912' "
    "(p. 10); Senegal 15 deg W, 1 slow, 'Adopted Jan. 1, 1912' (p. 14); Nigeria 15 deg E, 1 fast, 'Adopted "
    "Sept. 1, 1919' (p. 13); Niger Territory Western 0 deg, 0 / Eastern 15 deg E, 1 fast, 'Adopted Jan. 1, "
    "1912' (p. 13). Remarks column for the Sudan rows is blank (no adoption date), as for the Anglo-Egyptian "
    "sub-row recorded in mop-106. No Khartoum or Bamako city-level entry appears; the Sudan entry is "
    "territory-level only. Minor flag: a 'Do.' in the Remarks column at Sumatra-block level on p. 16 is NOT "
    "attributed to Sudan. NBS Sudan-row table now complete: 1925 no row (see src_mop22c_nbs_circ280); 1932 "
    "split; 1935 split (src_us_nbs_circ406_gould_1935); 1950 split (src_mop64_nbs_circular496).]")

append_note("src_mop22c_nbs_circ280",
    " [Mop-up-239 Pass B (2026-11-12): French Sudan NEGATIVE at PAGE-IMAGE grade — NIST PDF rendered to PNG "
    "at 200 dpi with pdftoppm; all four Table 2 pages (printed pp. 6-9, PDF pp. 10-13 of 14) read as images. "
    "Circular 280 contains NO separate 'Sudan, French' / 'French Sudan' row anywhere in Table 2 (signed "
    "'Washington, June 12, 1925', predating the 29 Oct 1925 cover date by ~4.5 months) — neither the split, "
    "nor a single -1h, nor a single GMT assigned to French Sudan as such. The territory is covered only by "
    "the aggregate 'West Africa: French — 0.00, 5.00 p.m., 0 deg' (printed p. 9). That aggregate GMT must NOT "
    "be read as evidence Bamako/Kayes were at GMT in 1925: the table is coarse and internally inconsistent "
    "(Senegal, French Guinea, Mauretania listed separately at -1h / 15 deg W while the aggregate sits at 0). "
    "The circular is simply silent on French Sudan; -1h for Bamako/Kayes stands on Arrete No. 1077 itself. "
    "No Niger Territory row either. Neighbouring rows (page-image grade): Dahomey 0.00 / 0 deg GMT — the "
    "NIST crawler OCR wrongly suggests 1.00 fast for Dahomey (image unambiguous; consistent with the Dahomey "
    "+1 bracket (1954-12, 1956-12]); Ivory Coast 0.00 / 0 deg; Senegal, French Guinea, Mauretania 1.00 slow / "
    "15 deg W; Nigeria 1.00 fast / 15 deg E ('Adopted Sept. 1, 1919'); Anglo-Egyptian Sudan 2.00 fast / "
    "30 deg E (different territory, the only 'Sudan' row). Minor flag (out of scope, unresolved): on printed "
    "p. 7 the Burma row's meridian column appears to read '97 deg 30 min W' in the image, while "
    "src_mm_nbs_circ_280 records 97d30'E — a possible original misprint or a 200 dpi misread.]")

append_note("src_mop230_van_gent_annuaire_2025",
    " [Mop-up-239 Pass C (2026-11-12): van Gent's issue-by-issue list of which Annuaire du Bureau des "
    "Longitudes issues carry a time-zone list is NOT PUBLISHED as of 2026-11-12. Three tz posts 20-23 July "
    "2025 only; latest dated evidence is his 22 July 2025 post ('I have not checked all issues yet', about "
    "the erroneous 1923 DST start date, traced through the 1924, 1935, 1960, 1961 and 2002 issues). No "
    "follow-up tz post after 23 July 2025 found; his personal site (webspace.science.uu.nl/~gent0113/, "
    "crawled 2026-11-06) has no list page. His July 2025 findings were folded into tzdata 2025c commentary, "
    "which is not the list. Whether the 1955/1956 Annuaires carry a colonies time-zone list therefore still "
    "needs a direct Gallica read (new item mop239-annuaire-1955-56-gallica). Absence-of-publication is "
    "established by search, not by a statement from van Gent; he may hold an unpublished working list. No "
    "contact was made.]")

# ---------------------------------------------------------------- 3. City row-note addenda (no value changes)
def add_row_note(city_key, at_utc, text):
    city = cities[city_key]
    for o in city["overrides"]:
        if o["at_utc"] == at_utc:
            o["note"] = o.get("note", "") + text
            return
    raise AssertionError((city_key, at_utc))

ROW_ADDENDUM = (
    " [Mop-up-239 (2026-11-12): French Sudan split traced to 1932 — NBS Circular 399, Table 2, printed "
    "p. 16, read at page-image grade (200 dpi renders of the NIST PDF): Eastern part GMT, Western part -1h, "
    "identical to the 1935 (Circ. 406) and 1950 (Circ. 496) readings. The split predates the 1934 Brevie "
    "arrete, which formalised a split the Bureau already carried in September 1932. Bamako/Kayes (western) "
    "were therefore -1h at every attested snapshot 1932-1950. The 1925 circular (Circ. 280) is silent on "
    "French Sudan — no separate row, only the aggregate 'West Africa: French' at GMT, which must not be cited "
    "for Bamako/Kayes. Bracket (1937-04-03, 1956-02-25] UNCHANGED. See src_mop106_nbs_circular399, "
    "src_mop22c_nbs_circ280.]"
)
add_row_note("bamako-ml", "1960-06-20T01:00:00Z", ROW_ADDENDUM)
add_row_note("kayes-ml", "1960-06-20T01:00:00Z", ROW_ADDENDUM)

# ---------------------------------------------------------------- 4. Followup annotations + new items
fu = prog["followups"]["items"]

def annotate(key, text):
    assert key in fu, key
    fu[key]["detail"] = fu[key].get("detail", "") + " " + text

annotate("mop223-sudan-return-instrument",
    "[Mop-up-239, 2026-11-12: BRACKET STAY — French Sudan -1 -> GMT return stays (1937-04-03, 1956-02-25]. "
    "The P&T attestation (JO Soudan 15 Sep 1956, pp. 771/773) was not weakened beyond its already-known "
    "character (OCR grade, incidental concours instruction, September sentence citing the 25 Feb 1956 "
    "arrete); the December-1956 Almanac backstop is now confirmed FIRSTHAND (mop-223 leg 1 read List II "
    "p. 264 from HathiTrust page images — the mop-239 brief's 'never read directly' premise was stale). "
    "The IANA backzone / Shanks 1960-06-20 instant stays contradicted by two independent witnesses and "
    "outside the bracket; lead-only, not data. NBS series now complete: 1925 silent on French Sudan (Circ. "
    "280, no row, aggregate GMT only — must not be cited for Bamako/Kayes); 1932 split (Circ. 399 Table 2 "
    "p. 16, page-image grade); 1935 split (Circ. 406); 1950 split (Circ. 496). The split predates the 1934 "
    "Brevie arrete. New registry source src_mop239_jo_soudan_1956_09_15 (Gallica ark bpt6k96496237) makes the "
    "P&T attestation citable; its page-image read is outstanding (Gallica policy-blocked in text tier, 9th "
    "consecutive Gallica failure; live-browser re-read NOT attempted — 8 consecutive live-browser Cloudflare "
    "blocks, no changed condition — staged as new item mop239-jo-soudan-1956-09-15-page-image). Bracket "
    "UNCHANGED.]")
annotate("mop223-dahomey-plus1-adoption",
    "[Mop-up-239, 2026-11-12: Bracket UNCHANGED (1954-12, 1956-12]. Dahomey at GMT in 1925 (NBS Circular "
    "280, Table 2, p. 7, page-image grade — the NIST crawler OCR wrongly suggests +1) and GMT in 1932 (NBS "
    "Circular 399, Table 2, p. 10, 'Adopted Jan. 1, 1912'), consistent with the bracket; +1 came later. "
    "No new narrowing evidence. BnF print FOL-LC12-352 (1948-1958) remains the best route; LLMC title 62507 "
    "coverage check still open (mop238-llmc-dahomey-coverage).]")

fu["mop238-nbs-circulars-399-280"]["status"] = "worked-mop-up-239"
annotate("mop238-nbs-circulars-399-280",
    "[Mop-up-239, 2026-11-12: WORKED by Passes A + B (text tier, page-image grade from 200 dpi renders of "
    "the NIST PDFs; OCR used only to locate). Circular 399 (1932), Table 2, printed p. 16: French Sudan "
    "SPLIT — Eastern 0 deg / 0 (GMT); Western 15 deg W / 1 slow (-1h) — identical to 1935 (Circ. 406) and "
    "1950 (Circ. 496). The split predates the 1934 Brevie arrete; Bamako/Kayes (western) were -1h at every "
    "attested snapshot 1932-1950. Circular 280 (1925), Table 2, printed pp. 6-9: NO French Sudan row at all "
    "— only the aggregate 'West Africa: French' at GMT, which must not be cited for Bamako/Kayes (table "
    "internally inconsistent: Senegal/French Guinea/Mauretania separately at -1h). Dahomey GMT in 1925 and "
    "1932, consistent with its +1 bracket. Van Gent Annuaire list: NOT PUBLISHED as of 2026-11-12 (three tz "
    "posts 20-23 July 2025 only; latest 22 July 2025 'I have not checked all issues yet'; no list on his "
    "personal site) — the 1955/1956 Annuaire question still needs a direct Gallica read (new item "
    "mop239-annuaire-1955-56-gallica). No live-browser reads needed for the circulars. Both circulars were "
    "already registered; notes appended (src_mop106_nbs_circular399, src_mop22c_nbs_circ280), no "
    "re-registration. Brackets unchanged.]")

fu["mop238-french-sudan-bracket-provenance"]["status"] = "worked-mop-up-239"
annotate("mop238-french-sudan-bracket-provenance",
    "[Mop-up-239, 2026-11-12: WORKED by Pass C (text tier). VERDICT: STAY — bracket end stays 1956-02-25; "
    "bracket remains (1937-04-03, 1956-02-25]. No move, no widen. The 1956-02-25 endpoint rests on the P&T "
    "attestation: JO Soudan 15 Sep 1956, pp. 771/773 — two September 1956 decisions citing arrete nº 1713 P. "
    "du 25 fevrier 1956, declaring the concours exam hours to be G.M.T. and naming Dahomey and Niger as the "
    "only centres needing adjustment. Softenings recorded as caveats, not as a reason to move: the attestation "
    "is incidental (a synchronisation instruction, not a time instrument), OCR-grade with an uncertain tail "
    "('[dans tous les centres]'), and the GMT sentence is dated September 1956 while the endpoint date is "
    "the cited February arrete ('by 25 Feb 1956' follows only if the February hours were fixed in Sudan "
    "legal time — the natural reading). The December-1956 Almanac backstop is FIRSTHAND (mop-223 leg 1 read "
    "List II p. 264 from HathiTrust page images; the mop-239 brief premise that it 'was never read directly' "
    "was stale — only the Elz 2021 report itself remains second-hand). The IANA backzone / Shanks 1960-06-20 "
    "instant stays contradicted by two independent witnesses and outside the bracket; lead-only, not data. "
    "Gallica policy-blocked in text tier (9th consecutive Gallica failure, first as a policy block) — the JO "
    "Soudan pp. 771/773 page-image re-read was NOT attempted in the live browser this run (8 consecutive "
    "live-browser Cloudflare blocks, no changed condition); staged as new item "
    "mop239-jo-soudan-1956-09-15-page-image. New registry source src_mop239_jo_soudan_1956_09_15 makes the "
    "attestation citable. The return instrument itself remains unlocated (JO AOF / ANOM / physical).]")

NEW_ITEMS = {
    "mop239-jo-soudan-1956-09-15-page-image": {
        "status": "open",
        "detail": "[Mop-up-239, 2026-11-12] PARENT LIVE-BROWSER: JO Soudan français, 15 September 1956 (A52 Nº 1326), "
        "printed pp. 771/773 — page-image read of the two P&T concours decisions citing arrêté nº 1713 P. du "
        "25 février 1956 (Gallica ark bpt6k96496237; new registry source src_mop239_jo_soudan_1956_09_15). "
        "Transcribe both decisions verbatim from the page image, confirm the '[dans tous les centres]' tail, "
        "and record the decisions' own dates and numbers. This lifts the French Sudan bracket endpoint's "
        "attestation from OCR to page-image grade — the single most valuable follow-up from mop-239. Gallica "
        "is now POLICY-BLOCKED in the text tier (9th consecutive Gallica failure); the live browser was NOT "
        "attempted this run (8 consecutive live-browser Cloudflare blocks, no changed condition) — retry the "
        "live browser only; do not re-try the text tier without a changed condition."
    },
    "mop239-jo-soudan-1713p": {
        "status": "open",
        "detail": "[Mop-up-239, 2026-11-12] OPTIONAL TIGHTENING LEG: locate arrêté nº 1713 P. itself in JO Soudan "
        "français circa March 1956 and check whether its printed exam hours carry a GMT label or are bare "
        "local hours. If the February arrêté's hours are labelled GMT (or expressed in Sudan legal time), the "
        "'GMT by 25 Feb 1956' reading of the September decisions is confirmed at the source; if they are bare "
        "local hours, the endpoint's softening (September sentence, not February text) gains weight. Same "
        "Gallica constraints as mop239-jo-soudan-1956-09-15-page-image."
    },
    "mop239-annuaire-1955-56-gallica": {
        "status": "open",
        "detail": "[Mop-up-239, 2026-11-12] Annuaire du Bureau des Longitudes 1955/1956: whether those editions carry "
        "a colonies time-zone list — direct Gallica read needed (serial ark cb343785544). Van Gent has NOT "
        "published his issue-by-issue list (three tz posts 20-23 July 2025 only; latest 22 July 2025 'I have "
        "not checked all issues yet'; no list on his personal site webspace.science.uu.nl/~gent0113/). His "
        "July 2025 findings were folded into tzdata 2025c commentary, which is not the list. Gallica "
        "policy-blocked in the text tier — live-browser leg only, on a changed condition."
    },
}
for k, v in NEW_ITEMS.items():
    assert k not in fu, k
    fu[k] = v

prog["followups"]["date"] = "2026-11-12"
prog["followups"]["pass"] = "mop-up-239"

# ---------------------------------------------------------------- 5. research_progress.json: complete + clear lock
prog["completed"].append({
    "id": "mop-up-239",
    "date": "2026-11-12",
    "summary": "Mop-up-239 (mop-238 AOF follow-through) via coordinator + 3 research passes, all primary/PD/facts-only. 819 cities (+0), 1954 sources (+1), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — FRENCH SUDAN SPLIT TRACED TO 1932: NBS Circular 399, Table 2, printed p. 16, read at page-image grade (200 dpi renders of the NIST PDF): 'Sudan — Africa. Anglo-Egyptian: 30 deg E., 2 fast, 7 p.m. French: Eastern 0 deg, 0, 5 p.m.; Western 15 deg W., 1 slow, 4 p.m.' — identical to the 1935 (Circ. 406) and 1950 (Circ. 496) readings, so the split predates the 1934 Brevie arrete, which formalised a split the Bureau already carried in September 1932; Bamako/Kayes (western) were -1h at every attested snapshot 1932-1950. HEADLINE — 1925 IS A NEGATIVE: NBS Circular 280, Table 2 (printed pp. 6-9), contains NO French Sudan row at all — only the aggregate 'West Africa: French' at GMT, which must not be cited for Bamako/Kayes (table internally inconsistent: Senegal/French Guinea/Mauretania separately at -1h); Dahomey at GMT in 1925 (OCR-implied +1 is wrong — image unambiguous). HEADLINE — BRACKET STAY: French Sudan -1 -> GMT return stays (1937-04-03, 1956-02-25]; the P&T attestation (JO Soudan 15 Sep 1956, pp. 771/773) was not weakened beyond its already-known character (OCR grade, incidental, September sentence citing a February arrete) and the December-1956 Almanac backstop is firsthand (mop-223 leg 1 — the brief's 'never read directly' premise was stale); IANA backzone / Shanks 1960-06-20 stays contradicted by two independent witnesses, lead-only. HEADLINE — VAN GENT LIST NOT PUBLISHED: three tz posts 20-23 July 2025 only; latest 22 July 2025 'I have not checked all issues yet'; no list on his personal site; Annuaire 1955/56 still needs a direct Gallica read. HEADLINE — GALLICA NOW POLICY-BLOCKED in the text tier (9th consecutive Gallica failure, first as a policy block rather than Cloudflare); the JO Soudan pp. 771/773 live-browser re-read was NOT attempted (8 consecutive live-browser Cloudflare blocks, no changed condition) and is staged as the single most valuable follow-up for mop-240. NEW SOURCE: src_mop239_jo_soudan_1956_09_15 (Gallica ark bpt6k96496237) makes the P&T attestation citable from the registry. Brackets unchanged: Dahomey (1954-12, 1956-12]; western Niger (1962-01, ...]; French Sudan (1937-04-03, 1956-02-25]."
})
prog["current"] = None
prog.pop("current_started_at", None)
prog["updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# ---------------------------------------------------------------- 6. Write back + verify counts
json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
json.dump(prog, open(PROG, "w"), indent=1, ensure_ascii=False)

after_sources = len(json.load(open(REG)))
assert after_sources == 1954, after_sources
after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
assert after_keys == 820 and after_cities == 819, (after_keys, after_cities)
assert json.load(open(PROG))["current"] is None
print(f"OK: cities 819->{after_cities} (+0), sources {n_reg_before}->{after_sources} (+1)")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.280.0] - 2026-11-12

Mop-up-239 (mop-238 AOF follow-through) via coordinator + 3 research passes, all primary/PD/facts-only. 819 cities (+0), 1954 sources (+1), 0 override rows, validate 13/13, 0 merged-chain breaks. HEADLINE — FRENCH SUDAN SPLIT TRACED TO 1932: NBS Circular 399, Table 2, printed p. 16, read at page-image grade (200 dpi renders of the NIST PDF): 'Sudan — Africa. Anglo-Egyptian: 30 deg E., 2 fast, 7 p.m. French: Eastern 0 deg, 0, 5 p.m.; Western 15 deg W., 1 slow, 4 p.m.' — identical to the 1935 (Circ. 406, Table 4, p. 22) and 1950 (Circ. 496, Table 1, p. 26) readings, so the split predates the 1934 Brevie arrete, which formalised a split the Bureau already carried in September 1932; Bamako/Kayes (western) were -1h at every attested snapshot 1932-1950. HEADLINE — 1925 IS A NEGATIVE: NBS Circular 280, Table 2 (printed pp. 6-9), contains NO French Sudan row at all — only the aggregate 'West Africa: French' at GMT, which must not be cited for Bamako/Kayes (the table is internally inconsistent: Senegal, French Guinea, Mauretania listed separately at -1h); Dahomey at GMT in 1925 (the NIST crawler OCR wrongly suggests +1 — image unambiguous), consistent with the Dahomey +1 bracket. HEADLINE — BRACKET STAY: French Sudan -1 -> GMT return stays (1937-04-03, 1956-02-25]; the P&T attestation (JO Soudan 15 Sep 1956, pp. 771/773) was not weakened beyond its already-known character (OCR grade, incidental concours instruction, September sentence citing the 25 Feb 1956 arrete) and the December-1956 Almanac backstop is firsthand (mop-223 leg 1 read List II p. 264 from HathiTrust page images — the brief's 'never read directly' premise was stale); the IANA backzone / Shanks 1960-06-20 instant stays contradicted by two independent witnesses and outside the bracket (lead-only, not data). HEADLINE — VAN GENT ANNUAIRE LIST NOT PUBLISHED: three tz posts 20-23 July 2025 only; latest dated evidence 22 July 2025 'I have not checked all issues yet'; no list on his personal site; whether the 1955/1956 Annuaires carry a colonies time-zone list still needs a direct Gallica read. HEADLINE — GALLICA NOW POLICY-BLOCKED in the text tier (9th consecutive Gallica failure, first as a policy block rather than Cloudflare); the JO Soudan 15 Sep 1956 pp. 771/773 live-browser page-image re-read was NOT attempted this run (8 consecutive live-browser Cloudflare blocks, no changed condition) and is staged as the single most valuable follow-up for mop-240. NEW SOURCE: src_mop239_jo_soudan_1956_09_15 (Gallica ark bpt6k96496237) makes the P&T attestation citable from the registry, not only from mop-223 findings and row notes. CORRECTIONS: Pass B's 'split appears by 1935 at the latest' is superseded within this run by Pass A (1932); the ANA p. 264 'never read directly' premise was stale (mop-223 leg 1). No duplicate source registrations — all brief-named sources were already in the registry. Brackets unchanged: Dahomey (1954-12, 1956-12]; western Niger (1962-01, ...]; French Sudan (1937-04-03, 1956-02-25]. Next legs (mop-240): parent live-browser JO Soudan 15 Sep 1956 pp. 771/773 page-image read (ark bpt6k96496237); locate arrete nº 1713 P. itself in JO Soudan circa March 1956; Annuaire 1955/1956 direct Gallica read; LLMC title 62507 coverage check via subscribing library; CRL human enquiry for FOG MF-235 reel guide; Daniel-side Geneanet Premium 'heure legale' search in JO Soudan 1937-1956; BnF human print reads (JORN FOL-O3W-149, 1962-63; JO Dahomey FOL-LC12-352, 1955-56); Whitaker 1965 human borrow; LoC print JO Dahomey 1956-58; Daniel-only OldNews. Findings: hidden_files/mop239-{A,B,C}-findings.json, mop239-summary.json; encoder: tools/mop239_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.279.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.280.0 prepended")
