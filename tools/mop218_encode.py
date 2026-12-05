"""Mop-up-218 encoder (2026-11-10): t9b-m4 remainder (BOZP 1924 no. 12
holdings; Honduras decree texts m45-hn-1987-88-base / m45-hn-return-to-minus6 /
m45-hn-2006-decree-text; Peru decree texts m16a-1 / m16a-2 / m16a-4).

Coordinator + 3 text-research passes + 1 parent live-browser leg
(Google Books Search-inside, La Gaceta Honduras 1948/1954),
all primary/PD/facts-only.

RESULT: 0 rows. 810 cities (+0); sources 1821 -> 1823 (+2 new:
google-books-la-gaceta-1948, google-books-la-gaceta-1954);
registry note appends x8; city note appends x4 (tegucigalpa-hn,
comayagua-hn, lima-pe, tangier-ma); validate 13/13;
0 merged-chain breaks (no rows changed).

HEADLINES:
- HONDURAS -5:30->-6 return (parent browser leg, 04:15-04:37 UTC):
  volume IDs RECOVERED via the 'Other editions' carousel on the 1983
  volume page (2GN-O1Vq6GEC) — 1948: 46mf-lK58nEC, 1954: 7HCossdkkRQC
  (the 'View all' editions listing itself is empty: 'Sorry - We do not
  have any other editions'). Search-inside run for all six terms
  ('hora oficial' / 'media hora' / 'relojes' / 'adelanto' / 'atraso' /
  'modificada') in both volumes; every hit inspected in the page
  images; NO 'hora oficial' instrument and no evidence of a return
  from -5:30 to -6. BOUNDED negative: the 1948 volume is 16 scanned
  pages covering Jan-May 1948 only; the 1954 volume is 27 scanned
  pages covering Oct-Dec 1954 only. Unsearched months: Jun-Dec 1948
  and Jan-Sep 1954 (no Google Books volume for them). Two Google
  'unusual traffic' interstitials cleared by the bot-challenge agent
  (reCAPTCHA grids); Search-inside itself never blocked. Bracket
  (1947-11-25, 1987-05-03] stands. Fallbacks unchanged: the 11 known
  1949-55 Tz'ibalNaah issues once the host recovers; Supabase
  bucket-listing leg. Both volumes registered as new sources.
- HONDURAS Tz'ibalNaah (Pass A): host STILL DOWN — HTTP 502
  nginx/1.18.0 on homepage and /server/api at 2026-11-10 04:18 UTC;
  outage continuous since 22:17 UTC 2026-11-09, ~30 h. Caution: web
  search still returns cached Tz'ibalNaah PDF text — that is the
  search index, not a recovered host.
- HONDURAS leyes.hn (Pass A): anon key NOT recovered — single curl
  hit HTTP 429 Vercel checkpoint (24,732 bytes, X-Vercel-Mitigated:
  challenge); stopped immediately, no chunk fetched, no retry.
- PERU (Pass B): HathiTrust Tomo XXXI in-text search for 'hora
  oficial' again HTTP 403 at text tier (one attempt, 04:16:43 UTC);
  Google Books Vol. 38 (Y9wqAQAAMAAJ) 'relojes' snippet retry again
  HTTP 429 (one permitted retry). Tax closure stands; exact law
  title/wording on pp. 253-254 still unreadable.
- SUDAN (Pass C): laws.moj.gov.sd still identically TLS-broken on the
  one permitted retry (04:17 UTC: curl 52, openssl 'wrong version
  number'; HTTP cPanel stub). Resolution 352/2017 gazette issue/date
  still open, low priority.
- EGYPT 1984 (Pass C): no new digitised gazette route (Arabic web,
  archive.org web + advancedsearch API — no 1984 JPRS-NEA item exists
  — HathiTrust query, all negative). Bracket 31 May-29 Jun 1984
  stands. Note: horlogeparlante lists 1984 DST as 1 May-1 Oct with no
  Ramadan break — a compiled secondary, recorded as a lead only, NOT
  proposed as a source.
- TANGIER (Pass C): CORRECTION to mop-216/mop-217 framing 'FO 413/80
  (Part 67)' — the archive.org FO 413 Morocco item's FO_413_80 file
  IS present (full 8-file set, pdf 11.5 MB, djvu.txt 186,904 bytes)
  but its contents are Part 68, Jan-Jun 1931, NOT Part 67; FO_413_81
  is a duplicate scan of the same volume; FO_413_79 is Part 66,
  Jan-Jun 1930. The item's FO_413_NN filenames are the uploader's
  scan sequence, not TNA piece numbers — file presence does NOT
  establish TNA FO 413/80 is digitised here, and Part 67 is not
  identified anywhere in the item. Whether TNA's catalogue describes
  FO 413/80 as Part 67 remains unverified. Side benefit: Part 68 is
  directly readable (117 'Tangier' mentions, 0 'Greenwich'; Chapter
  III Tangier Zone).
- BOZP 1924 no. 12: status stands, no new digitisation signal; no
  enquiry sent. BNE remains the CONFIRMED physical route (issue-level,
  Alma 991059307869708606, Z/1153, Prestable); next step is reading
  the BNE copy onsite or by copy request (approval needed).

RECONCILIATION (parent): the coordinator's summary predates the
browser leg — its ranked list is corrected in
hidden_files/mop218-parent-addendum.json (Google Books leg ran and is
done; volume IDs recovered; negative bounded to the months present).
NOT REGISTERED (with reason): horlogeparlante 1984 DST listing
(compiled secondary, lead only); no other candidates.
"""
import importlib.util
import json
import os

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CITIES = os.path.join(DB, "data", "cities.json")
REG = os.path.join(DB, "sources", "registry.json")
PROG = os.path.join(DB, "research_progress.json")

cities = json.load(open(CITIES, encoding="utf-8"))
reg = json.load(open(REG, encoding="utf-8"))
prog = json.load(open(PROG, encoding="utf-8"))
n_cities_before = len(cities)
n_reg_before = len(reg)

# ---- Lock format: recent runs store current as {"id": ..., "current_started_at": ...}.
# This run's lock was set in the older string form; normalize before asserting.
if isinstance(prog.get("current"), str):
    prog["current"] = {
        "id": prog["current"],
        "current_started_at": prog.pop("current_started_at", None),
    }

# ================= New registry sources =================
NEW_SOURCES = {
    "google-books-la-gaceta-1948": {
        "id": "google-books-la-gaceta-1948",
        "title": "Google Books — La Gaceta: diario oficial de la República de Honduras, 1948 year volume",
        "url": "https://books.google.com/books?id=46mf-lK58nEC",
        "license": "Google Books full-view; underlying text is Honduran official gazette issues (government works); consult-only, never data.",
        "attribution": "Google Books",
        "note": (
            "Mop-up-218 parent live-browser leg (2026-11-10 04:15-04:37 "
            "UTC): volume ID recovered via the 'Other editions' carousel "
            "on the 1983 volume page (2GN-O1Vq6GEC). Search-inside run "
            "for 'hora oficial' / 'media hora' / 'relojes' / 'adelanto' "
            "/ 'atraso' / 'modificada'; every hit inspected in the page "
            "images; no 'hora oficial' instrument and no evidence of a "
            "return from -5:30 to -6. BOUNDED negative: the volume is "
            "16 scanned pages covering Jan-May 1948 ONLY (Jan 2 No. "
            "13,391; Jan 3 No. 13,396; Feb; Mar; Apr 2 No. 13,465; Apr "
            "13 No. 13,474; May) — no Jun-Dec 1948 issues are in it. "
            "Hits were all term-level matches (company statutes 'fecha, "
            "hora y lugar'; land-auction 'hora señalada'; 'Horacio'; "
            "'media vara'; 'RELOJES PÚBLICOS' budget line; trademark "
            "'relojes de pared y de mesa'; 'adelanto' = progress; "
            "'atrasos' = IMF payment arrears). Google Books matches "
            "terms per page, not phrases. Route for the Honduras "
            "-5:30->-6 return question; bracket (1947-11-25, "
            "1987-05-03] stands."
        ),
    },
    "google-books-la-gaceta-1954": {
        "id": "google-books-la-gaceta-1954",
        "title": "Google Books — La Gaceta: diario oficial de la República de Honduras, 1954 year volume",
        "url": "https://books.google.com/books?id=7HCossdkkRQC",
        "license": "Google Books full-view; underlying text is Honduran official gazette issues (government works); consult-only, never data.",
        "attribution": "Google Books",
        "note": (
            "Mop-up-218 parent live-browser leg (2026-11-10 04:15-04:37 "
            "UTC): volume ID recovered via the 'Other editions' carousel "
            "on the 1983 volume page (2GN-O1Vq6GEC). Search-inside run "
            "for 'hora oficial' / 'media hora' / 'relojes' / 'adelanto' "
            "/ 'atraso' / 'modificada'; every hit inspected in the page "
            "images; no 'hora oficial' instrument and no evidence of a "
            "return from -5:30 to -6. BOUNDED negative: the volume is "
            "27 scanned pages covering Oct-Dec 1954 ONLY (Oct 1; Oct 4 "
            "No. 15,409; Oct 6 No. 15,410; Oct 14; Oct 29; Nov 12; Dec "
            "10; Dec 29 No. 15,480) — no Jan-Sep 1954 issues observed; "
            "it also reprints older material (1941 school regulations, "
            "1952/1953 acuerdos). Hits were all term-level matches "
            "(school 'hora fijada' timetables; railroad tariff 'por "
            "hora o fracción'; 'horas de trabajo'; 'Toques de la "
            "media' bugle call; trademark 'relojes de pared y de "
            "mesa'; 'adelanto' = student progress; 'Modificada' = "
            "paving plan). Google Books matches terms per page, not "
            "phrases. Route for the Honduras -5:30->-6 return "
            "question; bracket (1947-11-25, 1987-05-03] stands."
        ),
    },
}

for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    assert entry["title"] and entry["url"] and entry["license"], sid
    reg[sid] = entry

# ================= Registry note appends =================
def append_reg(sid, text):
    assert sid in reg, sid
    assert "Mop-up-218" not in reg[sid].get("note", ""), sid
    reg[sid]["note"] = (reg[sid].get("note", "") + text).strip()

append_reg("google-books-la-gaceta-honduras",
    " [Mop-up-218 parent live-browser leg (2026-11-10 04:15-04:37 "
    "UTC): volume IDs RECOVERED via the 'Other editions' carousel on "
    "this 1983 volume page — 1948: 46mf-lK58nEC; 1954: 7HCossdkkRQC "
    "(the 'View all' editions listing itself is empty: 'Sorry - We do "
    "not have any other editions of La Gaceta'). Search-inside run for "
    "'hora oficial' / 'media hora' / 'relojes' / 'adelanto' / 'atraso' "
    "/ 'modificada' in both volumes; every hit inspected in the page "
    "images; no 'hora oficial' instrument and no evidence of a return "
    "from -5:30 to -6. BOUNDED negative: 1948 volume = 16 scanned "
    "pages, Jan-May 1948 only; 1954 volume = 27 scanned pages, "
    "Oct-Dec 1954 only. Unsearched months: Jun-Dec 1948 and Jan-Sep "
    "1954 (no Google Books volume for them). Two Google 'unusual "
    "traffic' interstitials cleared by the bot-challenge agent "
    "(reCAPTCHA grids); Search-inside itself never blocked. Both "
    "volumes registered as google-books-la-gaceta-1948 and "
    "google-books-la-gaceta-1954. Bracket (1947-11-25, 1987-05-03] "
    "stands.]")

append_reg("supabase-law-pdfs-gaceta",
    " [Mop-up-218 Pass A (2026-11-10 04:18 UTC): text-tier curl to "
    "https://leyes.hn/ still HTTP 429 Vercel checkpoint (24,732 "
    "bytes, X-Vercel-Mitigated: challenge); anon key NOT recovered, "
    "no chunk fetched, no retry. Bucket-listing step still open "
    "(needs DevTools/curl access to the site's JS or operator help).]")

append_reg("src_mop77_tzibalnaah_1988_issue",
    " [Mop-up-218 Pass A (2026-11-10 04:18 UTC): host STILL DOWN — "
    "HTTP 502 nginx/1.18.0 on homepage and /server/api; outage "
    "continuous since 22:17 UTC 2026-11-09, ~30 h. Caution: web "
    "search still returns cached Tz'ibalNaah PDF text — that is the "
    "search index, not a recovered host. Retry in a later loop once "
    "the outage clears.]")

append_reg("src_hathitrust_anuario_t3031",
    " [Mop-up-218 Pass B (2026-11-10 04:16:43 UTC): in-text search "
    "for 'hora oficial' again HTTP 403 at text tier (one attempt) — "
    "live-browser leg still required; cross-check only given the "
    "Cultura clean negatives for 1938 and 1939.]")

append_reg("src_googlebooks_anuario_1946",
    " [Mop-up-218 Pass B (2026-11-10): Google Books Vol. 38 (1946) "
    "'relojes' snippet retry again HTTP 429 (one permitted retry); "
    "exact law title/wording on pp. 253-254 still unreadable, tax "
    "closure stands. Only route left is a library copy / "
    "live-browser snippet leg — low value.]")

append_reg("src_sd_moj_gazette",
    " [Mop-up-218 Pass C (2026-11-10 04:17 UTC): re-verified blocked "
    "— HTTPS curl 52 empty reply, openssl 'wrong version number', no "
    "peer certificate; HTTP cPanel default-page stub only; identical "
    "to mop-216/mop-217. Resolution 352/2017 gazette issue/date still "
    "open, low priority.]")

append_reg("src_archive_org_fo413_morocco",
    " [Mop-up-218 Pass C (2026-11-10): CORRECTION to the mop-216/217 "
    "framing 'FO 413/80 (Part 67)' — the item's FO_413_80 file IS "
    "present as a full 8-file set (pdf 11.5 MB, djvu.txt 186,904 "
    "bytes) but its contents are Part 68, Jan-Jun 1931 (title page "
    "'PART 68 / JANUARY TO JUNE 1931', print no. 13145; Chapter III "
    "Tangier Zone; 117 'Tangier' mentions, 0 'Greenwich'), NOT Part "
    "67; FO_413_81 is a duplicate scan of the same Part 68 volume; "
    "FO_413_79 is Part 66, Jan-Jun 1930. The item's FO_413_NN "
    "filenames are the uploader's scan sequence, not TNA piece "
    "numbers — file presence does NOT establish that TNA FO 413/80 "
    "is digitised here, and Part 67 is not identified anywhere in "
    "the item. Whether TNA's catalogue describes FO 413/80 as Part "
    "67 remains unverified. Next leg: verify the TNA Discovery piece "
    "record for FO 413/80 before citing it as the Part 67 source. "
    "Side benefit: Part 68 is directly readable at "
    "https://archive.org/download/morocco-and-north-west-africa-1839-1957/FO_413_80_djvu.txt "
    "if any 1931 Tangier-time question arises.]")

# ================= City note appends =================
def append_city(city_id, text):
    c = cities[city_id]
    assert "Mop-up-218" not in c.get("note", ""), city_id
    c["note"] = (c.get("note", "") + text).strip()

append_city("tegucigalpa-hn",
    " [Mop-up-218 (2026-11-10): Google Books Search-inside DONE — "
    "1948 volume id 46mf-lK58nEC (16 pp., Jan-May 1948 only) and 1954 "
    "volume id 7HCossdkkRQC (27 pp., Oct-Dec 1954 only) searched for "
    "'hora oficial' / 'media hora' / 'relojes' / 'adelanto' / 'atraso' "
    "/ 'modificada'; every hit inspected, no 'hora oficial' "
    "instrument and no evidence of a return from -5:30 to -6. BOUNDED "
    "negative only: Jun-Dec 1948 and Jan-Sep 1954 unsearched (no "
    "Google Books volume for them). Tz'ibalNaah host STILL DOWN "
    "(nginx 502, 04:18 UTC; outage ~30 h since 22:17 UTC 2026-11-09). "
    "leyes.hn anon key NOT recovered (curl 429 Vercel checkpoint). "
    "Brackets stand: -5:30->-6 return (1947-11-25, 2006-05-06]; "
    "1987/88 DST episodes still unattested.]")

append_city("comayagua-hn",
    " [Mop-up-218 (2026-11-10): Google Books Search-inside DONE — "
    "1948 volume id 46mf-lK58nEC (Jan-May 1948 only) and 1954 volume "
    "id 7HCossdkkRQC (Oct-Dec 1954 only) searched for 'hora oficial' "
    "/ 'media hora' / 'relojes' / 'adelanto' / 'atraso' / 'modificada'; "
    "no 'hora oficial' instrument, no evidence of a return from "
    "-5:30 to -6. BOUNDED negative: Jun-Dec 1948 and Jan-Sep 1954 "
    "unsearched. Tz'ibalNaah host STILL DOWN (nginx 502, ~30 h). "
    "leyes.hn anon key NOT recovered (curl 429). Brackets stand.]")

append_city("lima-pe",
    " [Mop-up-218 (2026-11-10): HathiTrust Tomo XXXI in-text search "
    "for 'hora oficial' again HTTP 403 at text tier (one attempt, "
    "04:16:43 UTC) — live-browser leg still required, cross-check "
    "only (Cultura 1938/1939 clean negatives stand). Google Books "
    "Vol. 38 (1946) 'relojes' snippet retry again HTTP 429; exact law "
    "title/wording on pp. 253-254 still unreadable, tax closure "
    "stands. Peru physical leg only now (BNP Sala de Hemeroteca / "
    "CENDOC).]")

append_city("tangier-ma",
    " [Mop-up-218 (2026-11-10): CORRECTION to the mop-216/217 framing "
    "'FO 413/80 (Part 67)' — the archive.org FO 413 Morocco item's "
    "FO_413_80 file IS present but its contents are Part 68, Jan-Jun "
    "1931, NOT Part 67; FO_413_81 duplicates it; FO_413_79 is Part "
    "66, Jan-Jun 1930. The item's FO_413_NN filenames are the "
    "uploader's scan sequence, not TNA piece numbers, so file "
    "presence does NOT establish TNA FO 413/80 is digitised here and "
    "Part 67 is not identified anywhere in the item. Whether TNA's "
    "catalogue describes FO 413/80 as Part 67 remains unverified — "
    "next leg is verifying the TNA Discovery piece record before "
    "citing FO 413/80 as the Part 67 source. Part 68 is directly "
    "readable (117 'Tangier' mentions, 0 'Greenwich'; Chapter III "
    "Tangier Zone).]")

# ================= Followups updates =================
def append_followup(fid, text):
    it = prog["followups"]["items"][fid]
    assert it["status"] == "worked-mop-up-217", (fid, it["status"])
    it["status"] = "worked-mop-up-218"
    it["detail"] = (it.get("detail", "") + text).strip()

append_followup("t9b-m4-spanish-protectorate",
    " [Mop-up-218, 2026-11-10: no BOZP leg ran this run beyond a "
    "status-only web search (no new digitisation signal). BNE remains "
    "the CONFIRMED physical route to 1924 no. 12 (issue-level "
    "confirmed mop-216: Alma 991059307869708606, 'ANO 12 N.12 (JUN 25, "
    "1924)', Z/1153, Prestable); next step is reading the BNE copy "
    "onsite or by copy request (approval needed). AECID (4H-1262) "
    "second physical route; BGAT top Tetuan route. BVPH still "
    "429-blocked — do NOT retry. Issue contents NOT inspected.]")

append_followup("m45-hn-2006-decree-text",
    " [Mop-up-218, 2026-11-10: leyes.hn anon key NOT recovered — "
    "text-tier curl to https://leyes.hn/ again HTTP 429 Vercel "
    "checkpoint (24,732 bytes, X-Vercel-Mitigated: challenge; one "
    "attempt, stopped immediately, no chunk fetched, no retry). "
    "Bucket listing NEVER executed; bucket-level absence NOT "
    "established. Remaining routes: bucket listing via DevTools/curl "
    "access to the site's JS or operator help; physical leg — La "
    "Gaceta No. 30,994 (2006-05-06) at ENAG Hemeroteca / Archivo "
    "Nacional / Secretaria de Gobernacion archive.]")

append_followup("m45-hn-1987-88-base",
    " [Mop-up-218, 2026-11-10: Tz'ibalNaah host STILL DOWN — HTTP "
    "502 nginx/1.18.0 on homepage and /server/api at 04:18 UTC; "
    "outage continuous since 22:17 UTC 2026-11-09, ~30 h. No 1987/88 "
    "issue could be opened; DSpace 7 REST API untested, not negative. "
    "Caution: web search still returns cached Tz'ibalNaah PDF text — "
    "that is the search index, not a recovered host. Leyes.hn anon "
    "key NOT recovered (curl 429 again). The 1987/88 DST episodes "
    "remain unattested. Remaining routes: Tz'ibalNaah DSpace leg once "
    "the host recovers; Supabase bucket-listing leg; physical/scanned "
    "collection.]")

append_followup("m45-hn-return-to-minus6",
    " [Mop-up-218, 2026-11-10: Google Books Search-inside leg DONE "
    "(parent live-browser leg, 04:15-04:37 UTC) — volume IDs "
    "recovered via the 'Other editions' carousel on the 1983 volume "
    "page: 1948 = 46mf-lK58nEC, 1954 = 7HCossdkkRQC (the 'View all' "
    "editions listing is itself empty). All six terms searched inside "
    "both volumes, every hit inspected in the page images: NO 'hora "
    "oficial' instrument and no evidence of a return from -5:30 to "
    "-6. BOUNDED negative: the 1948 volume is 16 scanned pages "
    "covering Jan-May 1948 only; the 1954 volume is 27 scanned pages "
    "covering Oct-Dec 1954 only. Unsearched months: Jun-Dec 1948 and "
    "Jan-Sep 1954 (no Google Books volume for them). Both volumes "
    "registered (google-books-la-gaceta-1948, "
    "google-books-la-gaceta-1954). Remaining routes for the return: "
    "the 11 known 1949-55 Tz'ibalNaah issues once the host recovers "
    "from its 502 outage; Supabase bucket-listing leg. Bracket "
    "(1947-11-25, 2006-05-06] stands.]")

append_followup("m16a-1",
    " [Mop-up-218, 2026-11-10: no change to the CLOSED status (ADLP "
    "clean negative, mop-212). No new lead this run; the decrees "
    "themselves (if any) remain findable only in El Peruano (BNP, "
    "physical).]")

append_followup("m16a-2",
    " [Mop-up-218, 2026-11-10: HathiTrust Tomo XXXI in-text search "
    "for 'hora oficial' again HTTP 403 at text tier (one attempt, "
    "04:16:43 UTC) — live-browser HathiTrust search is the only "
    "remaining route, and it is a cross-check only (Cultura "
    "full-volume searches for 1938 and 1939 already clean-negative). "
    "Google Books Vol. 38 (1946) 'relojes' snippet retry again HTTP "
    "429; exact law title/wording still unreadable, tax closure "
    "stands. All six El Peruano windows remain physical-only at BNP "
    "Sala de Hemeroteca / Editora Peru CENDOC.]")

append_followup("m16a-4",
    " [Mop-up-218, 2026-11-10: no change — the 1946 'relojes' lead "
    "stays CLOSED as a tax law (mop-215). Google Books Volumen 38 "
    "(1946), id Y9wqAQAAMAAJ, snippet search for 'relojes': again "
    "HTTP 429 (one permitted retry) — no new evidence. The exact law "
    "title/wording on pp. 253-254 remains unreadable (search-only, no "
    "snippets); low-value library/live-browser leg only.]")

# Sudan followup lives as a top-level string in followups, not under items.
s = prog["followups"]["mop22-sudan-1931-1970-85"]
assert isinstance(s, str), s
prog["followups"]["mop22-sudan-1931-1970-85"] = (s +
    " [Mop-up-218, 2026-11-10: laws.moj.gov.sd re-verified blocked — "
    "HTTPS curl 52 empty reply, openssl 'wrong version number', no "
    "peer certificate; HTTP cPanel default-page stub only (one "
    "permitted retry, 04:17 UTC). Resolution 352/2017 gazette "
    "issue/date still open, low priority; retry later or another "
    "source.]").strip()

prog["followups"]["date"] = "2026-11-10"
prog["followups"]["pass"] = "mop-up-218"

# ================= Progress update =================
cur = prog.get("current")
assert isinstance(cur, dict) and cur.get("id") == "mop-up-218", cur
prog["completed"].append({
    "id": "mop-up-218",
    "date": "2026-11-10",
    "summary": (
        "Mop-up-218 (t9b-m4 remainder + Honduras + Peru decree texts) "
        "via coordinator + 3 research passes + 1 parent live-browser "
        "leg, all primary/PD/facts-only. 810 cities (+0), 1823 sources "
        "(+2), 0 new rows, validate 13/13, 0 merged-chain breaks. "
        "HEADLINE — HONDURAS -5:30->-6 return: Google Books "
        "Search-inside DONE — volume IDs recovered (1948: "
        "46mf-lK58nEC; 1954: 7HCossdkkRQC); all six terms searched "
        "inside both volumes, every hit inspected, no 'hora oficial' "
        "instrument found. BOUNDED negative: 1948 volume covers "
        "Jan-May 1948 only (16 pp.), 1954 covers Oct-Dec 1954 only "
        "(27 pp.); Jun-Dec 1948 and Jan-Sep 1954 unsearched. Bracket "
        "(1947-11-25, 1987-05-03] stands. HEADLINE — TANGIER "
        "CORRECTION: the archive.org 'FO_413_80' file is Part 68 "
        "(Jan-Jun 1931), not Part 67 — the mop-216/217 framing is "
        "wrong; Part 67 is not identified in that item and TNA's "
        "catalogue description of FO 413/80 as Part 67 remains "
        "unverified. Tz'ibalNaah host STILL DOWN (nginx 502, ~30 h "
        "outage); leyes.hn anon key NOT recovered (curl 429); "
        "HathiTrust Tomo XXXI search 403 and Google Books Vol. 38 "
        "snippet search 429 again at text tier; laws.moj.gov.sd still "
        "TLS-broken; Egypt 1984 no new digitised route (bracket 31 "
        "May-29 Jun 1984 stands); BOZP 1924 no. 12 status stands, no "
        "enquiry sent. CHANGELOG 0.259.0."
    ),
})
prog["current"] = None
prog["updated"] = "2026-11-10"

# ================= Write back =================
assert len(cities) == n_cities_before, (len(cities), n_cities_before)
assert len(reg) == n_reg_before + len(NEW_SOURCES), (len(reg), n_reg_before)
with open(CITIES, "w", encoding="utf-8") as f:
    json.dump(cities, f, indent=1, ensure_ascii=False)
    f.write("\n")
with open(REG, "w", encoding="utf-8") as f:
    json.dump(reg, f, indent=1, ensure_ascii=False)
    f.write("\n")
with open(PROG, "w", encoding="utf-8") as f:
    json.dump(prog, f, indent=1, ensure_ascii=False)
    f.write("\n")

# Regenerate ATTRIBUTIONS.md from the registry (generated file, do not hand-edit).
spec = importlib.util.spec_from_file_location(
    "compile_tzdata", os.path.join(DB, "tools", "compile_tzdata.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
mod.regenerate_attributions(DB)

print("cities:", n_cities_before, "->", len(cities))
print("sources:", n_reg_before, "->", len(reg), "(+", len(NEW_SOURCES), "new)")
print("progress: mop-up-218 completed, lock cleared")
