"""Mop-up-217 encoder (2026-11-09/10): t9b-m4 remainder (BOZP 1924 no. 12
holdings; Honduras decree texts m45-hn-1987-88-base / m45-hn-return-to-minus6 /
m45-hn-2006-decree-text; Peru decree texts m16a-1 / m16a-2 / m16a-4).

Coordinator + 3 text-research passes + 3 parent live-browser legs
(leyes.hn Supabase anon-key; Tz'ibalNaah recovery; Erandique Hemeroteca),
all primary/PD/facts-only.

RESULT: 0 rows. 810 cities (+0); sources 1820 -> 1821 (+1 new);
registry note appends x10; city note appends x3 (tegucigalpa-hn,
comayagua-hn, lima-pe); validate 13/13; 0 merged-chain breaks (no
rows changed).

HEADLINES:
- HONDURAS -5:30->-6 return: PARTIAL BREAKTHROUGH (Pass B) — Google
  Books DOES hold full-view La Gaceta year volumes for 1948 and 1954
  (confirmed via the Other-editions listing on the 1983 volume page,
  id 2GN-O1Vq6GEC, in three independent queries); related year volumes
  1972/1976/1979/1983/1984 also confirmed. Limits: the 1948/1954
  volume IDs could not be recovered at text tier (crawls strip the
  Other-editions links) and no 'hora oficial' hit surfaced (weak
  negative only — within-book search untested). Next leg (live
  browser): open 2GN-O1Vq6GEC, recover the 1948/1954 volume IDs from
  Other editions, run Search-inside for 'hora oficial' / 'media hora'
  / 'relojes' / 'adelanto' / 'atraso' / 'modificada', record month
  coverage per year volume. Bracket (1947-11-25, 1987-05-03] stands.
  Registered as google-books-la-gaceta-honduras.
- HONDURAS leyes.hn / Supabase (parent browser leg 1, 01:16-01:34
  UTC): anon key NOT recovered — the live-browser environment exposes
  no DevTools/network panel, no page source, no DOM/JS execution
  (view-source, Ctrl+Shift+I/J, right-click all inert; F12
  unavailable); Next.js chunk names are content-hashed and
  undiscoverable from the rendered page (/_next manifest paths 404;
  ?__nextDataReq=1 renders the normal page; /api/search is the site's
  own 404; Bing search for the project ref no hits; 4.9 MB sitemap
  unreadable via the browser tool). GET on the list endpoint returns
  {"statusCode":"404","error":"Bucket not found"} — a GET on a
  POST-only endpoint, proves nothing. Bucket listing NEVER executed;
  bucket-level absence NOT established. Parent curl attempt: HTTP 429
  (Vercel checkpoint) — same as earlier runs; the anon-key route via
  curl is blocked too. KEY CORRECTION: the Gaceta listing has 161
  pages / 3,201 editions and its EARLIEST edition is No. 10,000,
  dated 2013 — the site's Gaceta database covers roughly 2013-2026
  only, which explains why 1987/88 and 2006 editions are missing from
  it. The 1987/88 and 2006 PDFs are therefore very unlikely to be in
  the bucket either, but that is an inference, not a bucket listing.
  Per-issue: /gaceta/25210, /25335, /25657, /30994 all 'Edition not
  found'; 'PCM-18-2006' search 268 results, no decree; 'horario de
  verano' 30 results, no DST decree. Two object-name patterns
  verified (uncategorized/<dbid>-<uploaddate>-<edition>.pdf;
  <category>/<dbid>-<base64>.pdf); public-object GETs work
  unauthenticated.
- HONDURAS Tz'ibalNaah (parent browser leg 2, 01:16-01:20 UTC): host
  STILL DOWN — nginx 502 Bad Gateway on the homepage at 01:17 UTC and
  again after a 3-minute wait at 01:20 UTC, and on /server/api at
  01:20 UTC. Outage continuous from 22:17-22:27 UTC 2026-11-09
  through 01:20 UTC 2026-11-10, no recovery observed. No 1987/88
  issue and none of the 11 1949-55 issues could be opened; DSpace 7
  REST API untested, not negative. Retry in a later loop once the
  outage clears.
- HONDURAS Erandique (parent browser leg 3, 01:16-01:22 UTC):
  CORRECTION to mop-216's 'login-walled' framing — the hemeroteca did
  NOT redirect to a login page in this session; the public anonymous
  'Catalogo de Publicaciones' (v1.1.3.20230130) is searchable by
  publication name, keywords and date range, and no login form,
  pricing, free/paid tier or registration route was encountered
  anywhere. BUT the route is CLOSED for the 1987 question on holdings
  grounds: La Gaceta holdings are only 19 documents, ALL from 1879;
  date-filter 1987-01-01..1987-12-31 returns only 5 publications / 16
  documents, NO periodicos; the only 1987 items are Azcona
  presidential press clippings (ene-feb, abr-may, jul-ago, ago-oct
  1987; several carry metadata dates of 1981, a data-entry error).
  Keyword search 'horario de verano' zero results (metadata-only
  search, not full text). Document viewing is NOT possible
  anonymously: every 'Visualizar' link is javascript:void(0) and
  clicking it does nothing — no viewer, modal, navigation or login
  prompt. No account created, nothing registered/paid/submitted.
- PERU (Pass C): Google Books Vol. 38 (1946) 'relojes' snippet retry
  again HTTP 429 (one permitted retry, 3 attempts); exact law
  title/wording still unreadable, tax closure stands. HathiTrust Tomo
  XXXI item CONFIRMED via Bibliographic API (record 008903550:
  Michigan mdp.35112102882216, t.30/31 1938/1939, Limited
  search-only) but in-text search again HTTP 403 at text tier —
  live-browser leg still required, cross-check only (Cultura
  full-volume searches for 1938 and 1939 already clean-negative). CRL
  /nanna/ route closed for this run with no new lead.
- SUDAN (Pass A): laws.moj.gov.sd identically TLS-broken on the one
  permitted retry (curl 52 empty reply; openssl 'wrong version
  number'; HTTP cPanel default page only). No new digital route to
  the Egypt 1984 al-Jaridah al-rasmiyah issues (Google Books/
  HathiTrust/archive.org/Yale guide/Arabic search; archive.org has
  only JPRS reprints, no 1984 DST hit) — bracket 31 May-29 Jun 1984
  stands. No new digitisation signal for Tangier FO 371/15000-15001
  file 497; Adam Matthew FO Files for the Middle East covers
  1971-1981 only, not 1930 FO 371. Adjacent finding: the
  already-registered archive.org FO 413 Morocco run holds Parts 56
  (1924) and 59 (1928) plus 1950s parts, but FO 413/80 (Part 67)
  presence is unconfirmed — small follow-up flagged.
- HONDURAS 1987/88 (Pass B): no new trace — Thorsen 2000 table
  re-fetched verbatim (Honduras row unchanged); no 1987/88 press
  coverage; no new IIJ Tomo I/II mirrors.

RECONCILIATION (parent): the coordinator's summary was written before
the three browser legs returned, so its ranked open list is stale in
three places — (1) the leyes.hn anon-key leg RAN and failed on
tooling grounds (no DevTools in this browser environment), but it
produced the coverage correction (Gaceta DB 2013-2026 only) that
reframes the 404s as a coverage gap, not a search failure; the
bucket-listing step itself remains open (needs DevTools/curl access
to the site's JS or operator help); (2) the Erandique leg RAN and is
now CLOSED for 1987 on holdings grounds (no 1987 La Gaceta or
newspaper; viewer gated) — the coordinator's 'login-walled' item is
superseded; (3) the Tz'ibalNaah leg RAN — still 502, outage
continuous. The Google Books 1948/1954 live-browser leg is now the
single highest-value next step. See
hidden_files/mop217-parent-addendum.json.
NOT REGISTERED (with reason): none — the coordinator's single
candidate (google-books-la-gaceta-honduras) is registered. Egypt 1984
needs no registry change.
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
    "google-books-la-gaceta-honduras": {
        "id": "google-books-la-gaceta-honduras",
        "title": "Google Books — La Gaceta: diario oficial de la República de Honduras (full-view year volumes)",
        "url": "https://books.google.com/books?id=2GN-O1Vq6GEC",
        "license": "Google Books full-view; underlying texts are Honduran official gazette issues (government works); consult-only, never data.",
        "attribution": "Google Books",
        "note": (
            "Mop-up-217 Pass B (2026-11-10): Google Books DOES hold "
            "full-view La Gaceta year volumes for 1948 and 1954 "
            "(confirmed via the Other-editions listing on the 1983 "
            "volume page, id 2GN-O1Vq6GEC, in three independent "
            "queries); related year volumes 1972/1976/1979/1983/1984 "
            "also confirmed. Title: 'La Gaceta: diario oficial de la "
            "República de Honduras'. Limits: the 1948/1954 volume IDs "
            "could not be recovered at text tier (crawls strip the "
            "Other-editions links) and no 'hora oficial' hit surfaced "
            "(weak negative only — within-book search untested). Next "
            "leg (live browser): open 2GN-O1Vq6GEC, recover the "
            "1948/1954 volume IDs from Other editions, run Search-"
            "inside for 'hora oficial' / 'media hora' / 'relojes' / "
            "'adelanto' / 'atraso' / 'modificada', and record month "
            "coverage per year volume (the 1983 volume's indexed OCR "
            "mentions Oct/Nov 1983, so a year volume may be a "
            "partial-year binding). Route for the Honduras -5:30->-6 "
            "return question; bracket (1947-11-25, 1987-05-03] stands."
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
    assert "Mop-up-217" not in reg[sid].get("note", ""), sid
    reg[sid]["note"] = (reg[sid].get("note", "") + text).strip()

append_reg("src_sd_moj_gazette",
    " [Mop-up-217 Pass A (2026-11-10, one permitted retry): "
    "laws.moj.gov.sd identically TLS-broken — curl 52 empty reply; "
    "openssl 'wrong version number', no peer certificate; HTTP cPanel "
    "default page only. Identical to mop-216. Retry later or another "
    "source.]")

append_reg("src_archive_org_fo413_morocco",
    " [Mop-up-217 Pass A (2026-11-10): archive.org item parts "
    "confirmed present — FO 413/68 Part 56 Jul-Dec 1924, FO 413/71 "
    "Part 59 Jan-Jun 1928, FO 413/93 Part 5 1951, FO 413/94 Part 1 "
    "1952, FO 413/99 Part 1 1957, plus /25, /26, /27, /37. FO 413/80 "
    "(Part 67) presence NOT confirmed — needs a file-list check "
    "(small follow-up flagged this run).]")

append_reg("src_hathitrust_anuario_t3031",
    " [Mop-up-217 Pass C (2026-11-10): item re-verified via HathiTrust "
    "Bibliographic API record 008903550 as mdp.35112102882216, t.30/31 "
    "1938/1939, Limited search-only; in-text search for 'hora oficial' "
    "again HTTP 403 at text tier — live-browser leg still required; "
    "cross-check only given the Cultura clean negatives for 1938 and "
    "1939.]")

append_reg("src_mop213_iij_indice_gaceta",
    " [Mop-up-217 Pass B (2026-11-10): no new mirrors of Tomos I/II — "
    "Google Drive file-ID searches return zero relevant hits; the IIJ "
    "landing page remains the only host.]")

append_reg("src_mop211_thorsen_dst_map_2000",
    " [Mop-up-217 Pass B (2026-11-10): 2000 map re-fetched verbatim; "
    "Honduras row unchanged, DST in 1987-1988, 2006; no Thorsen "
    "update.]")

append_reg("supabase-law-pdfs-gaceta",
    " [Mop-up-217 parent live-browser leg 1 (2026-11-10 01:16-01:34 "
    "UTC): anon key NOT recovered — this browser environment exposes "
    "no DevTools/network panel, no page source, no DOM/JS execution "
    "(view-source, Ctrl+Shift+I/J, right-click all inert; F12 "
    "unavailable); Next.js chunk names are content-hashed and "
    "undiscoverable from the rendered page (/_next manifest paths "
    "404; ?__nextDataReq=1 renders the normal page; /api/search is "
    "the site's own 404; Bing search for the project ref no hits; "
    "4.9 MB sitemap unreadable via the browser tool). GET on the list "
    "endpoint returns {\"statusCode\":\"404\",\"error\":\"Bucket not "
    "found\"} — a GET on a POST-only endpoint, proves nothing. Bucket "
    "listing NEVER executed; bucket-level absence NOT established. "
    "Parent curl attempt: HTTP 429 (Vercel checkpoint) — same as "
    "earlier runs. KEY CORRECTION: the Gaceta listing has 161 pages / "
    "3,201 editions and its EARLIEST edition is No. 10,000, dated "
    "2013 — the site's Gaceta database covers roughly 2013-2026 only, "
    "which explains why 1987/88 and 2006 editions are missing from "
    "it; the 1987/88 and 2006 PDFs are therefore very unlikely to be "
    "in the bucket either, but that is an inference, not a bucket "
    "listing. Per-issue: /gaceta/25210, /25335, /25657, /30994 all "
    "'Edition not found'; 'PCM-18-2006' search 268 results, no decree; "
    "'horario de verano' 30 results, no DST decree. Two object-name "
    "patterns verified (uncategorized/<dbid>-<uploaddate>-<edition>"
    ".pdf; <category>/<dbid>-<base64>.pdf); public-object GETs work "
    "unauthenticated. Bucket-listing step remains open: needs "
    "DevTools/curl access to the site's JS or operator help.]")

append_reg("erandique-hemeroteca-virtual",
    " [Mop-up-217 parent live-browser leg 3 (2026-11-10 01:16-01:22 "
    "UTC): CORRECTION to mop-216's 'login-walled' framing — the "
    "hemeroteca did NOT redirect to a login page in this session; the "
    "public anonymous 'Catalogo de Publicaciones' (v1.1.3.20230130) "
    "is searchable by publication name, keywords and date range, and "
    "no login form, pricing, free/paid tier or registration route was "
    "encountered anywhere on erandique.com or the hemeroteca. BUT the "
    "route is CLOSED for the 1987 question on holdings grounds: La "
    "Gaceta holdings are only 19 documents, ALL from 1879 (24 Jan-22 "
    "Nov 1879); date-filter 1987-01-01..1987-12-31 returns only 5 "
    "publications / 16 documents, NO periodicos (Jose Azcona del Hoyo "
    "10, Banco Central de Honduras 1, Gacetillas Economicas 1, "
    "Revista Centroamericana de Economia 2, Bicentenario Francisco "
    "Morazan 2). The only 1987 items are Azcona presidential press "
    "clippings ('Actividades del Pdt Jose S. Azcona 1987' + 'Recortes "
    "de prensa Pdte. Jose Azcona' ene-feb, abr-may, jul-ago, ago-oct "
    "1987); several carry metadata dates of 1981, a data-entry error. "
    "Keyword search 'horario de verano' zero results (metadata-only "
    "search, not full text). Document viewing is NOT possible "
    "anonymously: every 'Visualizar' link is javascript:void(0) and "
    "clicking it does nothing — no viewer, modal, navigation or login "
    "prompt. No account created, nothing registered/paid/submitted.]")

append_reg("src_mop77_tzibalnaah_1988_issue",
    " [Mop-up-217 parent live-browser leg 2 (2026-11-10 01:16-01:20 "
    "UTC): host STILL DOWN — nginx 502 Bad Gateway on the homepage "
    "at 01:17 UTC and again after a 3-minute wait at 01:20 UTC, and "
    "on /server/api at 01:20 UTC. Outage continuous from 22:17-22:27 "
    "UTC 2026-11-09 through 01:20 UTC 2026-11-10, no recovery "
    "observed. No 1987/88 issue and none of the 11 1949-55 issues "
    "could be opened; the DSpace 7 REST API remains untested, not "
    "negative. Retry in a later loop once the outage clears.]")

append_reg("src_mop77_azcona_erandique",
    " [Mop-up-217 parent live-browser leg 3 (2026-11-10): the "
    "Erandique hemeroteca's Azcona archive (id=120, 38 documents) "
    "holds 1987 material — 'Actividades del Pdt Jose S. Azcona 1987' "
    "and 'Recortes de prensa Pdte. Jose Azcona' for ene-feb, abr-may, "
    "jul-ago and ago-oct 1987 (presidential press clippings, not La "
    "Gaceta or a newspaper run; several carry metadata dates of 1981, "
    "a data-entry error). The catalogue is publicly browsable but the "
    "document viewer does not open anonymously (javascript:void(0) "
    "links) and no registration route is visible — see "
    "erandique-hemeroteca-virtual. Possible lead only if viewer access "
    "is ever established.]")

append_reg("src_googlebooks_anuario_1946",
    " [Mop-up-217 Pass C (2026-11-10): Google Books Vol. 38 (1946) "
    "'relojes' snippet retry again HTTP 429 (one permitted retry, 3 "
    "attempts); exact law title/wording on pp. 253-254 still "
    "unreadable, tax closure stands. Only route left is a library "
    "copy / live-browser snippet leg — low value.]")

# ================= City note appends =================
def append_city(city_id, text):
    c = cities[city_id]
    assert "Mop-up-217" not in c.get("note", ""), city_id
    c["note"] = (c.get("note", "") + text).strip()

append_city("tegucigalpa-hn",
    " [Mop-up-217 (2026-11-10): leyes.hn coverage CORRECTION — the "
    "site's Gaceta database covers roughly 2013-2026 only (161 pages / "
    "3,201 editions; earliest edition No. 10,000, dated 2013), which "
    "explains the 1987/88 and 2006 'Edition not found' results; the "
    "Supabase anon key was NOT recovered (no DevTools in this browser "
    "environment; curl 429), so bucket-level absence is NOT "
    "established, but the 1987/88 and 2006 PDFs are very unlikely to "
    "be in the bucket. Tz'ibalNaah host STILL DOWN (nginx 502, "
    "01:17-01:20 UTC; outage continuous since 22:17 UTC 2026-11-09). "
    "Erandique Hemeroteca CLOSED for 1987 (no 1987 La Gaceta or "
    "newspaper; viewer gated). NEW ROUTE for the -5:30->-6 return: "
    "Google Books holds full-view La Gaceta year volumes for 1948 and "
    "1954 (id 2GN-O1Vq6GEC) — next leg is a live-browser Search-inside "
    "for 'hora oficial' / 'media hora' / 'relojes'. Brackets stand: "
    "-5:30->-6 return (1947-11-25, 2006-05-06]; 1987/88 DST episodes "
    "still unattested (Thorsen re-fetched verbatim, unchanged).]")

append_city("comayagua-hn",
    " [Mop-up-217 (2026-11-10): leyes.hn coverage CORRECTION — the "
    "site's Gaceta database covers roughly 2013-2026 only (earliest "
    "edition No. 10,000, dated 2013), which explains the 1987/88 and "
    "2006 'Edition not found' results; Supabase anon key NOT "
    "recovered (no DevTools in this browser environment; curl 429), "
    "bucket listing still open. Tz'ibalNaah host STILL DOWN (nginx "
    "502, 01:17-01:20 UTC; outage continuous since 22:17 UTC "
    "2026-11-09). Erandique Hemeroteca CLOSED for 1987. NEW ROUTE for "
    "the -5:30->-6 return: Google Books full-view La Gaceta year "
    "volumes for 1948 and 1954 (id 2GN-O1Vq6GEC) — next leg is a "
    "live-browser Search-inside. Brackets stand.]")

append_city("lima-pe",
    " [Mop-up-217 (2026-11-10): HathiTrust Tomo XXXI item CONFIRMED "
    "via Bibliographic API (record 008903550: Michigan "
    "mdp.35112102882216, t.30/31 1938/1939, Limited search-only) but "
    "in-text search for 'hora oficial' again HTTP 403 at text tier — "
    "live-browser leg still required, cross-check only (Cultura "
    "full-volume searches for 1938 and 1939 already clean-negative). "
    "Google Books Vol. 38 (1946) 'relojes' snippet retry again HTTP "
    "429; exact law title/wording still unreadable, tax closure "
    "stands. Peru physical leg only now (BNP Sala de Hemeroteca / "
    "CENDOC).]")

# ================= Followups updates =================
def append_followup(fid, text):
    it = prog["followups"]["items"][fid]
    assert it["status"] == "worked-mop-up-216", (fid, it["status"])
    it["status"] = "worked-mop-up-217"
    it["detail"] = (it.get("detail", "") + text).strip()

append_followup("t9b-m4-spanish-protectorate",
    " [Mop-up-217, 2026-11-10: no BOZP leg ran this run. BNE remains "
    "the CONFIRMED physical route to 1924 no. 12 (issue-level "
    "confirmed mop-216: Alma 991059307869708606, 'ANO 12 N.12 (JUN 25, "
    "1924)', Z/1153, Prestable); next step is reading the BNE copy "
    "onsite or by copy request (approval needed). AECID (4H-1262) "
    "second physical route; BGAT top Tetuan route. BVPH still "
    "429-blocked — do NOT retry. Issue contents NOT inspected.]")

append_followup("m45-hn-2006-decree-text",
    " [Mop-up-217, 2026-11-10: leyes.hn live-browser leg 1 — anon key "
    "NOT recovered (no DevTools/network panel in this browser "
    "environment; chunk names hashed; /api/search is the site's own "
    "404; sitemap unreadable). GET on the list endpoint returns "
    "'Bucket not found' (GET on a POST-only endpoint — proves "
    "nothing). Bucket listing NEVER executed. KEY CORRECTION: the "
    "Gaceta listing's earliest edition is No. 10,000, dated 2013 — "
    "the site's Gaceta database covers roughly 2013-2026 only, which "
    "explains the 1987/88 and 2006 'Edition not found' results; the "
    "2006 PDF is very unlikely to be in the bucket, but that is an "
    "inference, not a bucket listing. Parent curl attempt: HTTP 429 "
    "(Vercel checkpoint). Remaining routes: bucket listing via "
    "DevTools/curl access to the site's JS or operator help; physical "
    "leg — La Gaceta No. 30,994 (2006-05-06) at ENAG Hemeroteca / "
    "Archivo Nacional / Secretaria de Gobernacion archive.]")

append_followup("m45-hn-1987-88-base",
    " [Mop-up-217, 2026-11-10: Tz'ibalNaah host STILL DOWN — nginx 502 "
    "on homepage and /server/api at 01:17-01:20 UTC; outage continuous "
    "since 22:17 UTC 2026-11-09, no recovery observed. No 1987/88 "
    "issue could be opened; DSpace 7 REST API untested, not negative. "
    "Leyes.hn coverage correction (Gaceta DB 2013-2026 only) reframes "
    "the 1987/88 404s as a coverage gap; anon key NOT recovered, "
    "bucket listing still open. Erandique Hemeroteca CLOSED for 1987 "
    "on holdings grounds (no 1987 La Gaceta or newspaper; only Azcona "
    "press clippings; viewer gated). Thorsen 2000 table re-fetched "
    "verbatim (Honduras row unchanged). The 1987/88 DST episodes "
    "remain unattested. Remaining routes: Tz'ibalNaah DSpace leg once "
    "the host recovers; Supabase bucket-listing leg; physical/scanned "
    "collection.]")

append_followup("m45-hn-return-to-minus6",
    " [Mop-up-217, 2026-11-10: PARTIAL BREAKTHROUGH — Google Books "
    "DOES hold full-view La Gaceta year volumes for 1948 and 1954 "
    "(confirmed via the Other-editions listing on the 1983 volume, id "
    "2GN-O1Vq6GEC, in three independent queries); related year "
    "volumes 1972/1976/1979/1983/1984 also confirmed. Limits: the "
    "1948/1954 volume IDs could not be recovered at text tier and no "
    "'hora oficial' hit surfaced (weak negative only — within-book "
    "search untested). Next leg (live browser): open 2GN-O1Vq6GEC, "
    "recover the 1948/1954 volume IDs, run Search-inside for 'hora "
    "oficial' / 'media hora' / 'relojes' / 'adelanto' / 'atraso' / "
    "'modificada', record month coverage per year volume. Registered "
    "as google-books-la-gaceta-honduras. Tz'ibalNaah host STILL DOWN "
    "(nginx 502, 01:17-01:20 UTC) — none of the 11 known 1949-55 "
    "issues could be opened. Erandique CLOSED for 1987 (and no 1948/54 "
    "La Gaceta there either — its La Gaceta holdings are 1879 only). "
    "Bracket (1947-11-25, 2006-05-06] stands.]")

append_followup("m16a-1",
    " [Mop-up-217, 2026-11-10: no change to the CLOSED status (ADLP "
    "clean negative, mop-212). No new lead this run; the decrees "
    "themselves (if any) remain findable only in El Peruano (BNP, "
    "physical).]")

append_followup("m16a-2",
    " [Mop-up-217, 2026-11-10: HathiTrust Tomo XXXI item CONFIRMED via "
    "Bibliographic API (record 008903550: Michigan "
    "mdp.35112102882216, t.30/31 1938/1939, Limited search-only) but "
    "in-text search for 'hora oficial' again HTTP 403 at text tier — "
    "live-browser HathiTrust search is the only remaining route, and "
    "it is a cross-check only (Cultura full-volume searches for 1938 "
    "and 1939 already clean-negative). Google Books Vol. 38 (1946) "
    "'relojes' snippet retry again HTTP 429; exact law title/wording "
    "still unreadable, tax closure stands. All six El Peruano windows "
    "remain physical-only at BNP Sala de Hemeroteca / Editora Peru "
    "CENDOC.]")

append_followup("m16a-4",
    " [Mop-up-217, 2026-11-10: no change — the 1946 'relojes' lead "
    "stays CLOSED as a tax law (mop-215). Google Books Volumen 38 "
    "(1946), id Y9wqAQAAMAAJ, snippet search for 'relojes': again HTTP "
    "429 (one permitted retry, 3 attempts) — no new evidence. The "
    "exact law title/wording on pp. 253-254 remains unreadable "
    "(search-only, no snippets); low-value library/live-browser leg "
    "only.]")

prog["followups"]["date"] = "2026-11-09"
prog["followups"]["pass"] = "mop-up-217"

# ================= Progress update =================
cur = prog.get("current")
assert isinstance(cur, dict) and cur.get("id") == "mop-up-217", cur
prog["completed"].append({
    "id": "mop-up-217",
    "date": "2026-11-09",
    "summary": (
        "Mop-up-217 (t9b-m4 remainder + Honduras + Peru decree texts) "
        "via coordinator + 3 research passes + 3 parent live-browser "
        "legs, all primary/PD/facts-only. 810 cities (+0), 1821 sources "
        "(+1), 0 new rows, validate 13/13, 0 merged-chain breaks. "
        "HEADLINE — HONDURAS -5:30->-6 return: PARTIAL BREAKTHROUGH — "
        "Google Books holds full-view La Gaceta year volumes for 1948 "
        "and 1954 (Other-editions listing on the 1983 volume, id "
        "2GN-O1Vq6GEC); next leg is a live-browser Search-inside for "
        "'hora oficial'. HEADLINE — leyes.hn coverage CORRECTION: the "
        "site's Gaceta database covers roughly 2013-2026 only (earliest "
        "edition No. 10,000, dated 2013), which reframes the 1987/88 "
        "and 2006 'Edition not found' results as a coverage gap; the "
        "Supabase anon key was NOT recovered (no DevTools in this "
        "browser environment; curl 429), so bucket-level absence is NOT "
        "established. Tz'ibalNaah host STILL DOWN (nginx 502, "
        "01:17-01:20 UTC; outage continuous since 22:17 UTC "
        "2026-11-09). Erandique Hemeroteca CLOSED for 1987 on holdings "
        "grounds (La Gaceta holdings are 1879 only; viewer gated) — "
        "corrects mop-216's 'login-walled' framing (catalogue is "
        "publicly browsable). PERU: HathiTrust Tomo XXXI item confirmed "
        "via Bibliographic API but in-text search 403 again; Google "
        "Books Vol. 38 snippet search 429 again. SUDAN: "
        "laws.moj.gov.sd identically TLS-broken (one retry). EGYPT "
        "1984: no digitised gazette route found; bracket 31 May-29 Jun "
        "1984 stands. TANGIER: no new FO 371 digitisation signal; FO "
        "413/80 (Part 67) presence unconfirmed — small follow-up. "
        "CHANGELOG 0.258.0."
    ),
})
prog["current"] = None
prog["updated"] = "2026-11-09"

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
print("progress: mop-up-217 completed, lock cleared")
