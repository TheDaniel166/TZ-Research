"""Mop-up-202 encoder (2026-11-07): t9b-m4 remainder, online legs
(continuation of mop-up-201's ranked open list).

All primary/PD/facts-only. Coordinator (parent) + 3 research passes
(text) + 4 live-browser legs (BVPH, BNE Hemeroteca, HathiTrust,
LA County Law + WorldCat).

RESULT: 0 new rows; 0 certainty changes; 811 keys (810 cities, +0);
sources 1699 -> 1704 (+5); 7 registry note appends; 2 city note
appends (ceuta-es 1918-05-06, khartoum-sd 2017-10-31); validate 13/13;
0 merged-chain breaks.

HEADLINE -- BOZP TITLE QUESTION RESOLVED (with a correction to
mop-201): Reyes Ruiz 2024 (Editorial Universidad de Sevilla,
publisher PDF pp. 149-150) pins all six sought issues: 1918 nos. 5
(10 Mar), 11 (10 Jun), 18 (25 Sep) are ALL under 'Boletin Oficial
de la zona de influencia espanola en Marruecos'; 1924 no. 7
(10 Apr) and nos. 9-10 (May) are under 'Boletin Oficial del
Protectorado espanol en Marruecos'. This CORRECTS mop-201-A's
inference that 1918 nos. 11/18 were 'Protectorado' — they predate
the December changeover. 1924 no. 12 is NOT in Reyes Ruiz (his
no. 12s are 1925/1926); title certainly 'Protectorado', exact date
unpinned. TITLE-CHANGE DISCREPANCY SETTLED AT SOURCE LEVEL:
es.wikipedia's '10 Nov 1918' cites Arques 1954 as its ONLY source
(footnote [2]), and Arques — re-verified from the Dialnet primary
host — says '(numero 10 de diciembre)'. No independent November
source exists; December stands. Numbering arithmetic (twice-monthly,
10th/25th; no. 18 = 25 Sep 1918) shows '(numero 10 de diciembre)'
means the issue DATED 10 December, not issue no. 10. Conclusive
proof still needs the changeover issue itself (BVPH leg / NYPL
v.6 scan).

HEADLINE -- BVPH 429 (THIRD CONSECUTIVE RUN) + BNE TURNSTILE:
the now-allowed BVPH live-browser leg (idPublicacion=1000483,
1918 issue list) returned HTTP 429 on the first and only request —
a hard stop, no retry; BVPH remains the most promising BOZP route
but is rate-limited three runs running (mop-199/200/202). The BNE
Hemeroteca Digital viewer (oid 0003807236) never loaded in the
live browser: Cloudflare Turnstile, repeated challenge attempts
reset to fresh unchecked challenges, then a blank page — 1918
issue-level content unverified; do not re-run the viewer leg
without a new approach. Internet Archive verified negative for
either BOZP title (three advancedsearch queries, numFound 0);
Google Books undetermined (429); CSIC negative; no BNE
Hemeroteca OAI endpoint located; Hispana no record; Europeana 403.

HEADLINE -- HATHITRUST CLOSED FOR 1918/1924 + WORLDCAT NARROWS
HOLDERS: live-browser leg recovered both 'Influencia' records —
Record 000067035 (serial; only 'Full view 1913', Michigan,
mdp.39015070525228, 126 scans, PD-US) and Record 008895191
(1913 no. 1, Princeton, njp.32101046893416, 694 scans, PD-US);
the 'Protectorado' title returns ZERO results. HathiTrust holds
only the 1913 volume — route CLOSED for 1918/1924. (Note: babel
full-view items DID open in the live browser — the babel 403 is
a text-fetch-side block, not a HathiTrust block.) WorldCat: the
Protectorado record 1293061645 (1919-1957, Tetuan) does NOT cover
1918; the duplicate record 1026611563 (1918-1956, Ministerio de
Estado) covers 1918/1924 in principle — holders AECID + MITES
Madrid, but no per-volume holdings detail; the Influencia record
1026619615 (1913-1918) sits at AECID + Ministerio de Politica
Territorial, Madrid. Per-volume confirmation needs those
libraries' own catalogues. LA County Law OPAC was unreachable
(HTTP blank, HTTPS ERR_CONNECTION_RESET; /catalog 404) — retry
later. FOG route CLOSED (mop-197/198: www-apps.crl.edu cert error;
CRL's own page says the union database is retired to partner
catalogues) — not re-run.

HEADLINE -- FO 413 SYSTEMATIC PASS (42 VOLUMES, ALL NEGATIVE):
archive.org item morocco-and-north-west-africa-1839-1957, vols
FO_413_50-93 (Parts 38-78 + post-war Parts 1-5), six terms
(Greenwic/daylight/summer/clock/heure d/GMT) — no passage states
Tangier's time standard, a clock change, or summer time for the
zone; no Tangier row proposed. Two notable hits only: FO_413_60
(Part 48, Jan-Jun 1914), Consul MacLeod's Fez report, 12 Mar 1914
— 'The legal hour has been fixed as that of the meridian of
Greenwich' (FRENCH-zone corroboration of the 1913 dahir, NOT
Tangier; pins no instant); FO_413_88 (Part 78, 1941), Gascoigne's
1940 review — Italian submarines escaped Tangier 'at about 4 a.m.
Greenwich mean time on the night of the 12th-13th December' 1940
(wartime timestamp, consistent with GMT, not a civil-standard
statement). CORRECTIONS: file = Part + 12 confirmed; FO_413_71 =
Part 59, Jan-Jun 1926 (mop-201's 'Jan-Jun 1928' was an OCR misread
of '1926'); FO_413_94's 'Part 82' queried (post-war series suggests
Part 6, 1952 — unverified). GAPS: 1914-1920 (Parts IV/V), Part 67
(Jul-Dec 1930), Parts 72-73 (1934-35), Part 75 (1937), 1942-46;
FO_413_80/81 are duplicate scans of Part 68; the GMT term for vols
50-59 remains UNSEARCHED (HTTP 429, not repeated). BNRM BnM portal
(bnm.bnrm.ma:86) unresolvable to text fetch — untested-in-part,
needs a live-browser leg. Strongest untested primary venue flagged:
the SGG-digitised Bulletin Officiel, Tanger edition (FR/ES/AR).

HEADLINE -- SUDAN 352/2017: HONEST NEGATIVE + ONE NEW ANCHOR:
the Gazette issue number is STILL unrecovered. Makuria
(makuria-frontend.vercel.app) is a statutes + case-law + principles
database (82 laws / 6,935 articles / 309 judgments) with NO gazette
section; its search endpoint 403s to text fetch. Jurisiti Africa's
'Ministry of Justice legal publications and Gazette collection'
entry resolves to moj.gov.sd — the CLOSED route, no separate URL.
Gazettes.Africa, Sudan Laws Online and the Yale Near East guide
expose no 2017 Sudan Gazette issue. NEW VERIFIED ANCHOR: PILPG's
English translation of the Sudan Official Gazette gives 'Official
Gazette No. 1917 of July 17, 2021' verbatim from the masthead — a
real issue-number/date data point (not arithmetic), making PILPG's
Sudan Gazette holdings the most promising remaining lead. CRL's
digitised Sudan Gazette run (WorldCat oclc:915628762, 2,222 issues)
ends in 1987 and CANNOT contain 352/2017; the 1986- ejournal
record (WorldCat 1368702619, 16 libraries incl. UC Berkeley, LOC,
CRL) is the most likely 2017 carrier — needs a holding library's
catalogue. The ~No. 1770 arithmetic pointer stays do-not-cite.

ENCODING:
- Registry: +5 sources (Pass C 2, Pass B 3).
  src_arques_1954_dialnet_primary NOT re-registered (mop-201's
  src_arques_1954_title_change already holds the article); instead
  a mop-202 note append (Dialnet primary-host verification +
  December settlement + mop-201-A correction).
- Registry note appends: src_arques_1954_title_change,
  src_es_bvph_bozp, src_archive_org_fo413_morocco,
  src_umich_bozp_bne_online, src_yale_sudan_gazettes,
  src_fondation_casablanca_koha_boletintanger_204784,
  src_es_bne_hemeroteca_scope.
- City note appends: ceuta-es 1918-05-06; khartoum-sd 2017-10-31.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, "data/cities.json")
reg_p = os.path.join(DB, "sources/registry.json")
zones_p = os.path.join(DB, "data/zones.json")

cities = json.load(open(cities_p, encoding="utf-8"))
reg = json.load(open(reg_p, encoding="utf-8"))
zones = json.load(open(zones_p, encoding="utf-8"))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
n_over_before = sum(len(v.get("overrides", [])) for k, v in cities.items()
                    if k != "_note")
assert n_keys_before == 811, n_keys_before
assert n_cities_before == 810, n_cities_before
assert n_reg_before == 1699, n_reg_before
print("pre-run: keys %d cities %d sources %d overrides %d"
      % (n_keys_before, n_cities_before, n_reg_before, n_over_before))

# ================= Registry: 5 new sources =================
NEW_SOURCES = {
    "src_reyes_ruiz_2024_bozp_citations": {
        "id": "src_reyes_ruiz_2024_bozp_citations",
        "title": "Reyes Ruiz, A. (2024) 'Genesis del Ensanche de Tetuan (Marruecos). El papel de la burguesia comercial catalana', Editorial Universidad de Sevilla (ISBN 978-84-472-2759-4; DOI 10.12795/9788447227594)",
        "url": "https://editorial.us.es/sites/all/modules/tienda_gem/ebook/ebook_previa.php?a=720624&f=pdf",
        "license": "Editorial Universidad de Sevilla 2024 monograph, full copyright ('Reservados todos los derechos'). Secondary scholarly source — short bibliographic citation lines quoted as facts only; no gazette text ingested.",
        "attribution": "Antonio Reyes Ruiz; Editorial Universidad de Sevilla",
        "note": (
            "Mop-up-202 Pass C (2026-11-07): bibliography 'Boletines,"
            " revistas y diarios consultados' (pp. 149-150) pins the six"
            " sought issues: 1918 nos. 5 (10-3-1918), 11 (10-6-1918),"
            " 18 (25-9-1918) under 'Boletin Oficial de la zona de"
            " influencia espanola en Marruecos'; 1924 no. 7"
            " (10-4-1924) and nos. 9-10 (May 1924) under 'Boletin"
            " Oficial del Protectorado espanol en Marruecos'. CORRECTS"
            " mop-201-A's inference that 1918 nos. 11/18 were"
            " 'Protectorado'. 1924 no. 12 NOT in this list (no. 12"
            " entries are 25-6-1925 and 25-6-1926); its title is"
            " certainly 'Protectorado', exact date unpinned. Reyes"
            " Ruiz's 'Archivos y hemerotecas' section also lists the"
            " Biblioteca virtual de prensa historica among his sources,"
            " corroborating BVPH as the working route."
        ),
    },
    "src_hathitrust_bozp_influencia": {
        "id": "src_hathitrust_bozp_influencia",
        "title": "HathiTrust catalogue — 'Boletin oficial de la Zona de Influencia Espanola en Marruecos' title search (2 records)",
        "url": "https://catalog.hathitrust.org/Search/Home?lookfor=%22Boletin+oficial+de+la+zona+de+influencia+espanola+en+Marruecos%22&type=title",
        "license": "HathiTrust catalogue metadata, public catalogue pages. Catalogue metadata only; no item content accessed.",
        "attribution": "HathiTrust; University of Michigan; Princeton University",
        "note": (
            "Mop-up-202 Pass C (text, 2026-11-07) + browser leg 3"
            " (live browser, 2026-11-08 04:35-04:37 UTC): title search"
            " for the 'Protectorado' title returns 'No results matched"
            " your search' (confirmed in the live browser too — no"
            " record at all under that title). Title search for the"
            " 'Influencia' title returns TWO records, both Full View:"
            " (1) serial record 000067035"
            " (https://catalog.hathitrust.org/Record/000067035) —"
            " exactly ONE item, 'Full view 1913', University of"
            " Michigan (babel mdp.39015070525228, 126 page scans,"
            " digitised by Google, Public Domain in the United"
            " States); (2) single-issue record 008895191"
            " (https://catalog.hathitrust.org/Record/008895191) —"
            " 'numero 1-10 de abril de 1913', exactly ONE item, Full"
            " view, Princeton University (babel njp.32101046893416,"
            " 694 page scans, PD-US). NO 1918 or 1924 volume is listed"
            " under either record — HathiTrust route CLOSED for"
            " 1918/1924. The 'Published 1900' date on record 1 is a"
            " cataloguing artifact (record page shows no year). NOTE:"
            " the babel full-view items DID open in the live browser"
            " (a brief Cloudflare 'Just a moment...' check cleared"
            " unaided) — the babel 403 seen by text fetch is a"
            " fetcher-side block, not a HathiTrust block; future"
            " live-browser legs may open babel items directly."
        ),
    },
    "src_pilpg_sudan_gazette_2021_07": {
        "id": "src_pilpg_sudan_gazette_2021_07",
        "title": "PILPG English translation of the Sudan Official Gazette, No. 1917 of July 17, 2021",
        "url": "https://static1.squarespace.com/static/645417eccab89a77aae9c71c/t/6697d9b007cdb91b1d9941f7/1721227697180/PILPG Sudan_Ministry of Justice, General Directorate of Legislation_July 2021 Gazette_English.docx.pdf",
        "license": "PILPG (Public International Law & Policy Group) English translation of a Sudan Official Gazette issue (Republic of Sudan Ministry of Justice publication). No licence statement captured; translation hosted by PILPG.",
        "attribution": "Public International Law & Policy Group (PILPG); Republic of Sudan Ministry of Justice",
        "note": (
            "Mop-up-202 Pass B (2026-11-07): NEW VERIFIED ANCHOR —"
            " verbatim from the Gazette masthead: 'Republic of Sudan"
            " Ministry of Justice / General Directorate of Legislation"
            " Division of the Official Gazette / Official Gazette /"
            " No. 1917 of July 17, 2021'. A real issue-number/date data"
            " point (NOT arithmetic). Contents are Laws No. 14-18 of"
            " 2021 only; no resolutions section, no 2017 content. It"
            " does NOT give the 2017 issue number and no number is"
            " inferred from it. PILPG demonstrably receives Gazette"
            " issues from the MOJ and translates them, so PILPG's Sudan"
            " Gazette holdings are the most promising remaining lead"
            " for a 2017 issue: if PILPG translated any 2017 Gazette"
            " issue, its masthead gives the number directly. No other"
            " PILPG Sudan Gazette issue surfaced in web search. No"
            " PILPG contact was made (no outward contact permitted)."
        ),
    },
    "src_makuria_sudan_law_db": {
        "id": "src_makuria_sudan_law_db",
        "title": "Makuria — Sudanese law database (statutes, judicial precedents, legal principles)",
        "url": "https://makuria-frontend.vercel.app/",
        "license": "Makuria Sudanese legal database. No licence statement captured; venue record only.",
        "attribution": "Makuria",
        "note": (
            "Mop-up-202 Pass B (2026-11-07): homepage + /laws read"
            " firsthand. Self-described as the largest Sudanese legal"
            " database: 82 laws, 6,935 articles, 309 judgments."
            " Sections are Laws, Judicial precedents, Legal principles"
            " — NO gazette section, NO gazette-issue index, NO"
            " resolutions section anywhere on the site. The /laws"
            " browse page lists statutes only (newest first: 2019"
            " Transitional Constitutional Document, 2018 Consumer"
            " Protection Act, 2017 Public Prosecution Act, ...). It"
            " CANNOT supply a Gazette issue number from anything"
            " visible to text fetch. Its search endpoint returned HTTP"
            " 403 to text fetch (not repeated); only a live browser"
            " can test whether the search index covers gazette issues"
            " or resolutions — expected value LOW."
        ),
    },
    "src_jurisiti_sudan_legislation": {
        "id": "src_jurisiti_sudan_legislation",
        "title": "Jurisiti Africa — Sudan legislation & official legal sources",
        "url": "https://www.jurisiti.africa/sudan-legislation.html",
        "license": "Jurisiti Africa guide page. No licence statement captured.",
        "attribution": "Jurisiti Africa",
        "note": (
            "Mop-up-202 Pass B (2026-11-07): page (published 1"
            " November 2026) lists 'Ministry of Justice legal"
            " publications and Gazette collection' — but its outlink"
            " resolves to moj.gov.sd (the MOJ homepage), a CLOSED"
            " route. There is NO separate gazette-collection URL, NO"
            " issue list and NO deep link on the Jurisiti page. The"
            " Jurisiti entry therefore adds no new venue: its 'Gazette"
            " collection' entry IS the closed MOJ site. Route"
            " exhausted as far as text fetch can take it."
        ),
    },
}
for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    assert sid.replace("_", "").isalnum() and sid == sid.lower(), sid
    reg[sid] = entry

# ================= Registry note appends =================
def _upgrade(sid, marker, text):
    e = reg[sid]
    assert marker not in e.get("note", ""), sid
    e["note"] = e.get("note", "") + text

_upgrade("src_arques_1954_title_change", "Mop-up-202", (
    " Mop-up-202 Pass C (2026-11-07): wording re-verified from the"
    " PRIMARY host (Dialnet PDF, articulo/2496284.pdf, crawled"
    " 2024-08-08), not just the 1library mirror: '...hasta el ano"
    " 1918 (numero 10 de diciembre), en que cambio su titulo por el"
    " de Boletin Oficial de la Zona de Protectorado espanol en"
    " Marruecos'. The article also reproduces the two mastheads"
    " (no. 1, 10 April 1913, 'DE INFLUENCIA ESPANOLA'; no. 6,"
    " 25 March 1927, 'ZONA DE PROTECTORADO ESPANOL'). DISCREPANCY"
    " SETTLED AT SOURCE LEVEL: es.wikipedia's '10 de noviembre de"
    " 1918' cites Arques 1954 as its ONLY source (footnote [2]) —"
    " the same source that says December — so Wikipedia's November"
    " date is a misreading/paraphrase with NO independent support;"
    " December stands. CORRECTION TO MOP-201-A: Reyes Ruiz 2024"
    " shows 1918 nos. 11 and 18 under 'Influencia', NOT"
    " 'Protectorado' as mop-201-A inferred — all three 1918 numbers"
    " predate the December changeover. Supporting analysis (derived,"
    " not cited): '(numero 10 de diciembre)' must mean the issue"
    " DATED 10 December, not issue no. 10 — Reyes Ruiz's numbering"
    " (no. 18 = 25 Sep 1918, twice-monthly on the 10th/25th) puts"
    " the 10 Dec 1918 issue at ~no. 23. First 'Protectorado'-titled"
    " issue: 10 December 1918 (per Arques); the 10 November 1918"
    " issue would still be 'Influencia'."
))

_upgrade("src_es_bvph_bozp", "Mop-up-202", (
    " Mop-up-202 browser leg 1 (live browser, 2026-11-08 04:16 UTC):"
    " the now-allowed BVPH leg (mop-200's 'NOT next run' constraint"
    " had expired) returned HTTP 429 'Too Many Requests' on the"
    " first and only request to"
    " numeros_por_mes.do?idPublicacion=1000483&anyo=1918 — a hard"
    " stop, no retry, no 1918 or 1924 issue data retrieved. THIRD"
    " consecutive BVPH 429 across mop-199/200/202 (mop-201 text fetch:"
    " network error). BVPH remains the most promising route for the"
    " 1918/1924 issue lists and the changeover issue, but is"
    " rate-limited; a later run may retry once after the window"
    " expires. The 1924 list URL to try then:"
    " numeros_por_mes.do?idPublicacion=1000483&anyo=1924."
))

_upgrade("src_archive_org_fo413_morocco", "Mop-up-202", (
    " Mop-up-202 Pass A (2026-11-07): SYSTEMATIC PASS COMPLETE —"
    " vols FO_413_50-93 (Parts 38-78 + post-war Parts 1-5, 43 files,"
    " 42 distinct volumes; FO_413_80/81 are duplicate scans of Part"
    " 68), six terms (Greenwic/daylight/summer/clock/heure d/GMT) —"
    " ALL NEGATIVE for Tangier time evidence; no passage states"
    " Tangier's time standard, a clock change, or summer time for"
    " the zone; no Tangier row proposed. Two notable hits only:"
    " (1) FO_413_60 (Part 48, Jan-Jun 1914), Consul MacLeod's Fez"
    " report, 12 Mar 1914: 'The legal hour has been fixed as that of"
    " the meridian of Greenwich' — FRENCH-zone corroboration of the"
    " 1913 dahir, NOT Tangier; pins no instant. (2) FO_413_88 (Part"
    " 78, 1941), Gascoigne's 1940 review: Italian submarines escaped"
    " Tangier 'at about 4 a.m. Greenwich mean time on the night of"
    " the 12th-13th December' (1940) — wartime timestamp, consistent"
    " with GMT, not a civil-standard statement. CORRECTIONS: file ="
    " Part + 12 confirmed from title pages at both ends (FO_413_50"
    " = Part 38; FO_413_93 = post-war Part 5, 1951); FO_413_71 ="
    " Part 59, Jan-Jun 1926 — mop-201's 'Jan-Jun 1928' was an OCR"
    " misread of '1926'; FO_413_94's 'Part 82' is queried (post-war"
    " series suggests Part 6, 1952 — unverified, one-line check for"
    " a later pass). GAPS: 1914-1920 (Parts IV/V, cited in"
    " FO_413_61's header), Part 67 (Jul-Dec 1930), Parts 72-73"
    " (1934-35), Part 75 (1937), 1942-46. The GMT term for vols"
    " 50-59 remains UNSEARCHED (HTTP 429, not repeated — a fresh"
    " session may re-run them as new requests). OCR caveat stands:"
    " literal-find negatives are weak evidence, not proof of"
    " absence."
))

_upgrade("src_umich_bozp_bne_online", "Mop-up-202", (
    " Mop-up-202 browser leg 2 (live browser, 2026-11-08 04:16-04:24"
    " UTC): the BNE Hemeroteca Digital viewer"
    " (hemerotecadigital.bne.es/hd/viewer?oid=0003807236) never"
    " loaded — Cloudflare Turnstile security page ('Verificacion de"
    " Seguridad'); the bot-challenge specialist's repeated checkbox"
    " attempts (reference + native pointer clicks, incl. an 800 ms"
    " hold reaching 'Verifying...' with a spinner) each reset to a"
    " fresh unchecked challenge; after a browser-environment"
    " replacement the reopened tab showed 'Verifying...' then a"
    " blank white page, still blank after 30 s. No 1918 issue list,"
    " calendar or dates were ever shown; n.os 5, 11, 18 unverified;"
    " no issue content viewable; the claimed run range unverified."
    " Do NOT re-run the viewer leg without a new approach. Note the"
    " contrast: text fetch previously got HTTP 403, live browser"
    " gets Turnstile — same outcome (no access). The Michigan"
    " catalogue statement (online run 1913-1918) remains the only"
    " evidence of digitised 1918 content."
))

_upgrade("src_yale_sudan_gazettes", "Mop-up-202", (
    " Mop-up-202 Pass B (2026-11-07): the Yale Near East Collection"
    " 'Official gazettes' guide (guides.library.yale.edu) shows"
    " only ONE country entry to text fetch — Algeria — and NO Sudan"
    " gazette entry, link, or coverage statement (per-country entries"
    " appear collapsed/JS-gated beyond Algeria). Not a 2017 route by"
    " text fetch. The Yale Law Sudan page's 'Sudan Gazette (not"
    " available online)' stands."
))

_upgrade("src_fondation_casablanca_koha_boletintanger_204784", "Mop-up-202", (
    " Mop-up-202 Pass A (2026-11-07): record re-confirmed via the"
    " Koha catalogue — 'Boletin oficial zona de Tanger', call no."
    " M188; issue list received 22/04/2013 includes Nos. 541-553"
    " dated 01/01/1956 and No. 366 dated 05/04/2013 (the No. 366"
    " anomaly is unresolved — a 2013-dated issue inside a"
    " 1948-1956 serial). Physical holdings only (no digitised full"
    " text shown); a holdings lead for a later pass, not a source of"
    " text. On-site consultation only."
))

_upgrade("src_es_bne_hemeroteca_scope", "Mop-up-202", (
    " Mop-up-202 Pass C (2026-11-07): BNE Digital launched Oct 2025"
    " as the unified access point; the Hemeroteca Digital keeps an"
    " independent portal (hemerotecadigital.bne.es) and is also"
    " searchable from BNE Digital. OAI-PMH exists at the Biblioteca"
    " Digital Hispanica level (BNE feeds Europeana and Hispana"
    " through it) but NO Hemeroteca-specific OAI endpoint or"
    " per-title issue-list API was located. A hispana.mcu.es search"
    " for the BOZP title returned no Hispana record; Europeana"
    " website search returned HTTP 403 to text fetch (not repeated)."
    " The BNE Hemeroteca viewer URL was NOT re-fetched this pass"
    " (mop-201 403 stands; live-browser leg handled separately —"
    " Turnstile-blocked, see src_umich_bozp_bne_online)."
))

# ================= City note appends =================
# --- ceuta-es: 1918-05-06 row ---
ceuta = cities["ceuta-es"]
row = next(o for o in ceuta["overrides"]
           if o["at_utc"] == "1918-05-06T23:00:00Z")
assert row["certainty"] == "disputed", row["certainty"]
assert "Mop-up-202" not in row["note"]
row["note"] += (
    " Mop-up-202 (2026-11-07): BVPH live-browser leg (now allowed;"
    " mop-200's deferral expired) returned HTTP 429 on the first"
    " request — THIRD consecutive BVPH 429 (mop-199/200/202); no"
    " 1918/1924 issue data; retry once in a later run after the"
    " window expires. BNE Hemeroteca viewer Turnstile-blocked in"
    " the live browser (repeated challenge resets, then blank page)"
    " — do not re-run without a new approach. TITLE QUESTION"
    " RESOLVED: Reyes Ruiz 2024 pins 1918 nos. 5 (10 Mar), 11"
    " (10 Jun), 18 (25 Sep) ALL under 'Influencia' — correcting"
    " mop-201-A's inference that nos. 11/18 were 'Protectorado';"
    " 1924 no. 7 (10 Apr) and nos. 9-10 (May) are 'Protectorado'."
    " Title-change discrepancy settled at source level: Arques"
    " (Dialnet primary host) says '(numero 10 de diciembre)';"
    " es.wikipedia's '10 Nov 1918' cites Arques as its ONLY source,"
    " so November has no independent support — December stands, and"
    " '(numero 10 de diciembre)' means the issue DATED 10 December."
    " 1924 no. 12 date unpinned (title certainly 'Protectorado')."
    " HathiTrust CLOSED for 1918/1924: only the 1913 volume exists"
    " (records 000067035 Michigan + 008895191 Princeton; zero"
    " 'Protectorado' records). Internet Archive verified negative"
    " for either BOZP title. WorldCat narrows 1918/1924 holdings to"
    " AECID + MITES Madrid (record 1026611563, 1918-1956) and AECID"
    " + Ministerio de Politica Territorial (record 1026619615,"
    " 1913-1918) — per-volume confirmation needs those libraries'"
    " own catalogues. LA County Law OPAC unreachable (retry later)."
    " FOG route CLOSED (www-apps.crl.edu cert error; CRL says the"
    " union database is retired to partner catalogues)."
    " (src_reyes_ruiz_2024_bozp_citations,"
    " src_hathitrust_bozp_influencia, src_es_bvph_bozp,"
    " src_umich_bozp_bne_online.)"
)

# --- khartoum-sd: 2017-10-31 row ---
kh = cities["khartoum-sd"]
krow = next(o for o in kh["overrides"]
            if o["at_utc"] == "2017-10-31T21:00:00Z")
assert krow["certainty"] == "certain", krow["certainty"]
assert "Mop-up-202" not in krow["note"]
krow["note"] += (
    " Mop-up-202 (2026-11-07): Gazette issue number STILL"
    " unrecovered. NEW VERIFIED ANCHOR: PILPG's English translation"
    " of the Sudan Official Gazette gives 'Official Gazette No. 1917"
    " of July 17, 2021' verbatim from the masthead — a real"
    " issue-number/date data point (not arithmetic); PILPG's Sudan"
    " Gazette holdings are the most promising remaining lead (if"
    " PILPG translated any 2017 issue, its masthead gives the number"
    " directly). Makuria is a statutes/case-law/principles database"
    " with NO gazette section (search 403 to text fetch). Jurisiti"
    " Africa's 'MOJ gazette collection' entry resolves to moj.gov.sd"
    " — the closed route, no separate URL. Gazettes.Africa, Sudan"
    " Laws Online and the Yale Near East guide expose no 2017 Sudan"
    " Gazette issue. WorldCat: CRL's digitised Sudan Gazette run"
    " (oclc:915628762, 2,222 issues) ends in 1987 and CANNOT contain"
    " 352/2017; the 1986- ejournal record (WorldCat 1368702619, 16"
    " libraries incl. UC Berkeley, LOC, CRL) is the most likely 2017"
    " carrier — needs a holding library's catalogue. The ~No. 1770"
    " arithmetic pointer stays do-not-cite. Remaining: PILPG holdings"
    " leg, LOC catalogue leg, Makuria JS search (low value)."
    " (src_pilpg_sudan_gazette_2021_07, src_makuria_sudan_law_db,"
    " src_jurisiti_sudan_legislation.)"
)

# ================= Validation =================
for k, v in cities.items():
    if not isinstance(v, dict):
        continue
    ovs2 = v.get("overrides", [])
    ats = [o["at_utc"] for o in ovs2]
    assert len(ats) == len(set(ats)), (k, "duplicate at_utc")
    assert ats == sorted(ats), (k, "overrides not sorted")
    for o in ovs2:
        srcs = o["source"] if isinstance(o["source"], list) else [o["source"]]
        for s in srcs:
            assert s in reg, (k, o["at_utc"], s)
        assert o["certainty"] in ("certain", "probable", "estimated",
                                  "disputed"), o
        assert o["kind"] in ("lmt", "standard", "dst", "double_dst", "war",
                             "decree", "admin"), o


def merged_chain(zone_name, city):
    merged = {}
    for t in zones[zone_name]["transitions"]:
        merged[t["at_utc"]] = dict(t)
    for o in city["overrides"]:
        merged[o["at_utc"]] = dict(o)
    rows_sorted = [merged[k] for k in sorted(merged)]
    prev = None
    for r in rows_sorted:
        if prev is not None:
            assert r["at_utc"] > prev["at_utc"], r
            assert r["offset_before_s"] == prev["offset_after_s"], (
                zone_name, r["at_utc"], r["offset_before_s"],
                prev["offset_after_s"])
        prev = r
    return len(rows_sorted)


chain_ceuta = merged_chain("Africa/Ceuta", cities["ceuta-es"])
chain_kh = merged_chain("Africa/Khartoum", cities["khartoum-sd"])

with open(cities_p, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=1)
with open(reg_p, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=1)

# Re-verify on disk.
cities2 = json.load(open(cities_p))
reg2 = json.load(open(reg_p))
assert len(cities2) == n_keys_before, (len(cities2), n_keys_before)
assert sum(1 for v in cities2.values() if isinstance(v, dict)) == n_cities_before
n_over = sum(len(v.get("overrides", [])) for k, v in cities2.items()
             if k != "_note")
assert n_over == n_over_before, (n_over, n_over_before)
assert len(reg2) == n_reg_before + 5, (len(reg2), n_reg_before)
for sid in NEW_SOURCES:
    assert sid in reg2, sid
    e = reg2[sid]
    assert e["title"] and e["url"] and e["license"], sid
for sid in ("src_arques_1954_title_change", "src_es_bvph_bozp",
            "src_archive_org_fo413_morocco", "src_umich_bozp_bne_online",
            "src_yale_sudan_gazettes",
            "src_fondation_casablanca_koha_boletintanger_204784",
            "src_es_bne_hemeroteca_scope"):
    assert "Mop-up-202" in reg2[sid]["note"], sid
c2 = cities2["ceuta-es"]
r2 = next(o for o in c2["overrides"]
          if o["at_utc"] == "1918-05-06T23:00:00Z")
assert "Mop-up-202" in r2["note"]
k2 = cities2["khartoum-sd"]
kr2 = next(o for o in k2["overrides"]
           if o["at_utc"] == "2017-10-31T21:00:00Z")
assert "Mop-up-202" in kr2["note"]
print("mop-up-202 encode OK: 0 new rows; 0 certainty changes; +5 sources;"
      " 7 registry note appends; 2 city note appends (ceuta-es 1918-05-06,"
      " khartoum-sd 2017-10-31); cities %d; sources %d; overrides %d;"
      " chains Ceuta %d, Khartoum %d"
      % (len(cities2), len(reg2), n_over, chain_ceuta, chain_kh))

# Regenerate ATTRIBUTIONS.md (registry changed by +5 sources).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
