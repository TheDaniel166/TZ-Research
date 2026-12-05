"""Mop-up-197 encoder (2026-11-07): t9b-m4 remainder, live-browser legs
(continuation of mop-up-196's ranked open list, items 1-6).

All primary/PD/facts-only. Coordinator + 3 research passes + 4
live-browser legs (OldNews BOZP+JORF, 17m; CRL FOG + Google Books, 5m;
moj.gov.sd, 2m; laweg.net + Al-Ahram, 25m).

RESULT: 3 new rows + 3 modified rows + 1 note update; 811 cities (+0);
sources 1659 -> 1664 (+5).

HEADLINE -- TUNISIA MAY 1943 ADVANCE, CORROBORATED AND ENCODED: the
press-OCR report that mop-up-196 downgraded to DOUBTFUL is now
corroborated by FOUR contemporary dailies via OldNews search snippets
(full pages paywalled, not read): Le Petit Marocain 5 May 1943 (advance
planned night of 8-9 May, military reasons); L'Echo d'Oran 8 May 1943
(deferred by the Governor-General's communique of 7 May); Le Petit
Marocain 19 May 1943 (night of 22-23 May, +60 min in Algeria and
Tunisia); Le Tell (Blida) 22 May 1943 (same). 22 May 1943 was a
Saturday, matching 'la nuit du samedi 22 au dimanche 23 mai'. The
advance is encoded as a probable row (hour inferred 02:00 local per the
1943 French convention -- both bookend decrees specify 2h; no snippet
states the hour). Consequence: the seed's 29 Mar 1943 Tunis spring is
SPURIOUS -- Vichy Decret 789 (19 Mar 1943) was a metropole decree not
applied in Axis-occupied Tunisia, so the 29 Mar annotation row is
converted into a no-op cancellation (with knock-on level corrections to
the 17 Apr and 25 Apr no-ops, 7200 -> 3600). The 15 Sep 1943 return
decree retards clocks by only 60 min, which is consistent with a single
+1 step in May and inconsistent with a 29 Mar advance followed by a May
advance. Same pair encoded for Algiers (seed has no 1943 Algiers rows at
all): May advance (probable) + 26 Sep return (certain, decree covers
Algeria explicitly).

- PASS A (El Correo de Cadiz / IA advancedsearch, text): honest
  negative. OldNews holds El Correo de Cadiz (from 1912, 3,405 scans)
  but the text-fetchable page is only a JS search form -- whether 6-8
  Apr 1919 issues are searchable is untestable by text fetch (route
  null; needs a browser leg driving the form). IA advancedsearch: clean
  negative (1 BOP Cadiz hit, an 1833 issue only; IA does hold other 1919
  provincial BOPs -- Soria full-year, Zamora 1919-04-11 -- just not
  Cadiz). BNE Hemeroteca Digital: El Correo de Cadiz, El Noticiero
  Gaditano and BOP Cadiz not held at all. Flag: OldNews's 'founded 1867'
  claim for El Correo de Cadiz looks like a conflation with Diario de
  Cadiz -- do not cite it for title history. NOTE: Pass A's 'highest
  value' lead (read RD 28 Mar 1919 Art. 1 scope via BOE Gazeta) is
  already closed -- mop-up-196 re-read Arts. 1-3 verbatim and found the
  decree scope-silent; not re-opened.
- PASS B (Tunisia press-OCR provenance, text): provenance traced and
  dead-ended at mop192-oldnews-findings.json (OldNews search OCR, viewer
  paywalled, no URLs/scan IDs recorded). Senat Rapport 50 read in full:
  NOT about time -- the 27 May 1943 citation is an ordonnance on conge
  d'armistice pension rights; it only proves that issue exists. AN:
  FRAN_IR_001514 is a printed research guide (nothing digitised);
  F/60MLI/23 boite 26 is a restitution-themed photocopy selection, not a
  full run -- it may not contain a time decree even on-site. New lead:
  OldNews holds La Depeche tunisienne May 1943 (2,430 scans) -- the
  Tunis daily itself was never searched.
- PASS C (Sudan Arabic / Egypt text / Tangier catalogue, text): honest
  negative. Sudan Res. 352/2017: four new Arabic exact-phrase searches
  clean negative; new lead Makuria (Sudanese legal database, statutes /
  case law only). Egypt: laweg.net JS-driven (browser leg's job); the
  1982 Cabinet-decision premise corrected -- the instrument is Law
  51/1982. Tangier: TNA series is FO 174, not FO 1111 (correction);
  Quai d'Orsay 675PO/B1 and /C searched for 'heure' -- no legal-time
  entry; series D inventory not yet searched; Tangier Gazette digitised
  runs 1927-33, 1934-40, 1949-50 in the open-access East View/CRL MENA
  collection (1913-26 run: British Library reels / Readex only).
- BROWSER LEG 1 (OldNews BOZP + JORF Algiers, 17m): search free,
  full-page viewing paywalled (no subscription taken). BOZP OCR index is
  SPARSE AND PATCHY -- 1926 has zero indexed articles (the 1926 control
  dahir is invisible to search), so per-year 'hora legal' / 'adelanto'
  negatives are weak (no DST item in the indexed issues, not no DST item
  that year). ONE DST ITEM FOUND: BOZP 21 Sep 1945, p. 17, 'DAHIR
  RELATIVO AL CAMBIO DE HORA EN LA ZONA DE PROTECTORADO' -- 29 Sep
  lasts 25 hours, clocks back 01:00 on 30 Sep to 24:00; dahir dated 7
  Chaual 1364 (= 15 Sep 1945), promulgated by Alto Comisario Varela.
  This is the SAME dahir already encoded certain in tetouan-ma
  (1945-09-29 row, dahir 14 Sep 1945) -- second independent attestation,
  note update only. JORF Algiers on OldNews is NOT OCR-searchable (0
  indexed articles); no 'Journal officiel de l'Algerie' title exists
  there (the Algiers-published JORF, 1,015 scans from 1943, is the
  title); the 10 Jun 1943 start date remains unconfirmed firsthand.
  Tunisia May advance corroborated (see headline).
- BROWSER LEG 2 (CRL FOG + Google Books, 5m): FOG record FAILED TO
  LOAD -- www-apps.crl.edu presents an invalid certificate
  (NET::ERR_CERT_COMMON_NAME_INVALID, no proceed link); main crl.edu
  loads fine. FOG union holdings (other institutions) stay UNKNOWN, not
  absent -- retry in a later run if the cert is fixed. CRL Catalog
  fallback: CRL's own BOZP holdings start 4 Jan 1952 (microfilm
  MF-17884, reels 1-4, 1952-1956); NYPL reproduction 1949-Apr 1956 --
  neither covers the 1918/1924 issues (definitive negative for CRL).
  Google Books live search (web UI, no API): no 1918/1924 volume under
  either title. New volumes mapped, all preview-unavailable: 1937
  (dEbMzQEACAAJ), 1941-1957 run (oJUXNQEACAAJ), 1946 Issue 47
  (Yh-SNQEACAAJ); second 1913 scan found (PrxMAAAAYAAJ, Princeton, full
  preview). The 1941-1957 run is a lead for later BOZP-year DST items if
  a preview ever opens.
- BROWSER LEG 3 (moj.gov.sd, 2m): Resolution 352/2017 NOT FOUND. The
  Gazette archive (43 entries, single page) covers 2026, 2025, 2021-18
  and one 2015 issue -- no 2017 or 2016 issue at all (list jumps from 15
  Jan 2018 straight to 15 Feb 2015). Site search for 'التوقيت الصيفي' /
  'قرار 352' returns zero relevant hits, and the search does index 2017
  news, so the negative is genuine. The moj.gov.sd route is CLOSED for
  this item unless the ministry posts the missing years or an enquiry is
  approved (moj@moj.gov.sd recorded only, not contacted).
- BROWSER LEG 4 (laweg.net + Al-Ahram, 25m): Egypt instruments
  REFRAMED -- no annual 1983/84/89 decisions exist; the seasons ran
  under standing laws: Law 51/1982 (1983-84, 1 May-end Sep), Law 4/1985
  (repeal), Law 141/1988 (1989), Law 14/1995 (amendment, not applicable
  to 1989). All four already registered with gazette-level metadata
  (mop-up-186); laweg corroborates them. The 47/1988-vs-141/1988
  conflict resolves in favour of 141/1988. 1984 RAMADAN BREAK: no
  suspending instrument in laweg's index (precise negative at index
  level) -- BUT this does not close the question, because under Law
  51/1982 Art. 2 (Ramadan exception, already documented in the db via
  mop-up-186) no separate instrument would be needed; the laweg excerpt
  is truncated and shows no Ramadan exception only because it is cut
  off. laweg detail pages redirect to a promo page (enactment dates /
  gazette numbers unobtainable); search needs alif maqsura spelling
  (التوقيت الصيفى). Al-Ahram: East View GPA archive 1876-2024 is
  institutional/paywalled; ahram.org.eg's own 1984 issue pages tested
  (1 May, 1 Oct 1984) are dead links behind a Cloudflare gate.

ENCODING:
- tunis-tn: 1943-03-29 row CONVERTED restatement -> no-op cancellation
  (offset_after 7200 -> 3600; certainty disputed -> probable) + 17 Apr
  and 25 Apr no-ops level-corrected 7200 -> 3600 + NEW 1943-05-23
  advance row (probable, hour inferred).
- algiers-dz: NEW 1943-05-23 advance row (probable, hour inferred) +
  NEW 1943-09-26 return row (certain, decree covers Algeria).
- tetouan-ma: note update on the 1945-09-29 row (OldNews corroboration).
- Registry: +5 sources (OldNews BOZP; OldNews 1943 press; CRL Catalog
  BOZP; Google Books 1937-1957 volumes; East View Al-Ahram archive) + 8
  registry note upgrades. No Egypt rows touched (laweg corroborates
  laws already in the db; 1984 break still open).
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
assert n_reg_before == 1659, n_reg_before

# ================= Registry: 5 new sources =================
NEW_SOURCES = {
    "src_oldnews_bozp": {
        "id": "src_oldnews_bozp",
        "title": "OldNews (MyHeritage) — Boletín Oficial de la Zona de Protectorado español en Marruecos (1925–1956, 4,205 scans)",
        "url": "https://www.oldnews.com/en/newspapers/spain/madrid/madrid/boletin-oficial-de-la-zona-de-protectorado-espanol-en-marruecos",
        "license": "Spanish official gazette — public-domain edict; OldNews/MyHeritage scan access. Search free; full-page viewing paywalled (no subscription taken).",
        "attribution": "Boletín Oficial de la Zona de Protectorado español en Marruecos, via OldNews",
        "note": "Mop-up-197 (live-browser leg, 2026-11-07 13:15-13:32 UTC, 17m): search is free, full-page viewing paywalled ('View the full page and much more' / 'Try 7 days free'); stopped at the paywall, no subscription. OCR index is SPARSE AND PATCHY: 1926 has zero indexed articles (the 1926 control dahir, BOZP no. 9, 10 May 1926, is invisible to search), and only scattered issue dates per year are indexed (1925: 133 articles; 1931: 37; 1936: 256; 1951: 520; others 0-326), so per-year negatives mean 'no DST item in the indexed issues', not 'no DST item that year'. ONE DST ITEM FOUND: BOZP 21 Sep 1945, p. 17, 'DAHIR RELATIVO AL CAMBIO DE HORA EN LA ZONA DE PROTECTORADO' (fall-back, 29 Sep 25 hours, clocks back 01:00 on 30 Sep), read from the enlarged blurred preview image — the same dahir already encoded certain in tetouan-ma (second independent attestation). 'hora legal' and 'adelanto de la hora' return 0 results title-wide.",
    },
    "src_oldnews_1943_press": {
        "id": "src_oldnews_1943_press",
        "title": "Le Petit Marocain / L'Écho d'Oran / Le Tell, May 1943 — summer-time advance reports (via OldNews search)",
        "url": "https://www.oldnews.com/",
        "license": "1943 newspapers (facts only; no data ingested). Search snippets free; full pages paywalled (no subscription taken).",
        "attribution": "Le Petit Marocain; L'Écho d'Oran; Le Tell, via OldNews",
        "note": "Mop-up-197 (live-browser leg, 2026-11-07 13:15-13:32 UTC, 17m): four contemporary dailies corroborate the 22-23 May 1943 advance (+60 min, Algeria and Tunisia): Le Petit Marocain (Casablanca) 5 May 1943, 'AVANCE DE L'HEURE en Algérie - Tunisie dans la nuit du 8 au 9 mai' (Alger, 4 May; military reasons); L'Écho d'Oran 8 May 1943, 'L'AVANCE DE L'HEURE EN ALGERIE EST DIFFEREE' (Governor-General's communiqué, 7 May); Le Petit Marocain 19 May 1943, 'L'AVANCE DE L'HEURE EN ALGERIE - TUNISIE' (Rabat, 18 May: 'Dans la nuit du 22 au 23 mai, l'heure légale sera avancée de 60 minutes en Algérie et en Tunisie'); Le Tell (Blida) 22 May 1943, 'AVANCE DE L'HEURE pendant la nuit du samedi 22 au dimanche 23 Mai'. Snippet text only — no snippet states the hour; the 02:00-local hour in the encoded rows is inferred from the 1943 French convention (see tunis-tn / algiers-dz notes). The governing order itself sits in the Journal officiel du commandement en chef français, physical-only at the Archives nationales (FRAN_IR_001514; F/60MLI/23 boîte 26).",
    },
    "src_crl_catalog_bozp": {
        "id": "src_crl_catalog_bozp",
        "title": "CRL Catalog — Boletín oficial de la zona de protectorado español en Marruecos (records 480664, 897893)",
        "url": "https://catalog.crl.edu/record/897893?ln=en",
        "license": "Catalogue record (facts only).",
        "attribution": "Center for Research Libraries catalog",
        "note": "Mop-up-197 (live-browser leg, 2026-11-07 13:15-13:20 UTC, 5m): the CRL FOG record (www-apps.crl.edu) FAILED TO LOAD — invalid certificate (NET::ERR_CERT_COMMON_NAME_INVALID, no proceed link); main crl.edu loads fine, so the FOG union holdings (other institutions) stay UNKNOWN, not absent; retry in a later run if the cert is fixed. CRL Catalog fallback: record 897893 — Center has MF-17884 r.1-4, Jan 4, 1952-Apr 6, 1956, SCATTERED ISSUES WANTING (microfilm, (OCoLC)32291518); reproduction note 'Microfilm. 1949-abr.1956. New York: New York Public Library, 6 microfilm reels' (Center holds only reels 1-4). Record 480664 gives no item-level holdings. Neither covers the 1918/1924 issues (nos. 5, 11, 18 of 1918; nos. 7, 9, 10, 12 of 1924) — definitive negative for CRL itself.",
    },
    "src_gbooks_bozp_1937_1957": {
        "id": "src_gbooks_bozp_1937_1957",
        "title": "Google Books — Boletín oficial de la Zona de Protectorado español en Marruecos, 1937 / 1941–1957 / 1946 Issue 47 volumes",
        "url": "https://www.google.com/search?tbo=p&tbm=bks&q=%22Bolet%C3%ADn+oficial+de+la+Zona+de+Protectorado+espa%C3%B1ol+en+Marruecos%22",
        "license": "Google Books listing (finding aid only; preview unavailable for these volumes).",
        "attribution": "Google Books",
        "note": "Mop-up-197 (live-browser leg, 2026-11-07 13:15-13:20 UTC, 5m; web interface only, Google Books API NOT used): volumes found, none 1918/1924 — 1946 Issue 47 (ID Yh-SNQEACAAJ, Tetuán 27 Nov 1946, 13 pp., Spanish/Arabic, preview unavailable); 1937 (ID dEbMzQEACAAJ, 210 pp., Alta Comisaría, preview unavailable; page also lists no. 9 of 31 Mar 1942, 129 pp.); 1941-1957 run (ID oJUXNQEACAAJ, 'año 29. no. 1. año 45. no. 52. 1 enero 1941-27 dic. 1957', preview unavailable). The 1941-1957 run is a lead for later BOZP-year DST items (1941, 1947-48, 1950-55) if a preview ever opens. 1918/1924 date filters: no gazette volume (caveat: depends on Google's publication-date metadata).",
    },
    "src_ahram_archive_eastview": {
        "id": "src_ahram_archive_eastview",
        "title": "East View Global Press Archive — Al-Ahram Digital Archive (1876–2024)",
        "url": "https://www.eastview.com/resources/gpa/al-ahram/",
        "license": "Subscription product description (access terms only; no content read).",
        "attribution": "East View Information Services",
        "note": "Mop-up-197 (live-browser leg, 2026-11-07 13:15-13:41 UTC, 25m): Key Stats — Archive 1876-2024 (content for 2021-2022 not currently available), Arabic, daily, Cairo, PDF page-based; 'contains all obtainable published issues from 1876 on.' Coverage therefore includes 1984 (1 May, 1 Oct, Ramadan 1984). Access is institutional/paywalled (Global Press Archive platform, a Stanford Libraries / Hoover Institution initiative); page offers only 'Request Trial' and a brochure, no open browsing. No login attempted, no trial requested. Al-Ahram's own archive (ahram.org.eg) is open-access in principle but Cloudflare-gated and unreliable; the 1984 issue pages tested (1 May and 1 Oct 1984) return Al-Ahram's own 'page not found' (dead links). A definitive answer on the 1984 Ramadan break needs institutional East View access or a working route past ahram.org.eg's Cloudflare gate.",
    },
}
for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    reg[sid] = entry

# ================= Registry note upgrades =================
def _upgrade(sid, marker, text):
    e = reg[sid]
    assert marker not in e.get("note", ""), sid
    e["note"] = e.get("note", "") + text

_upgrade("src_eg_laweg", "Mop-up-197", (
    " Mop-up-197 (live-browser leg, 2026-11-07 13:15-13:41 UTC, 25m):"
    " search works; quirks — the word must be spelled with alif maqsura"
    " (ى), 'التوقيت الصيفى', to hit (the ي spelling returns nothing in"
    " title search); the year filter is unreliable (a 1984 search returned"
    " 1966-2013 items), so years were checked by paging. No separate"
    " 1983/84/89 summer-time decisions exist in the index — the seasons"
    " ran under standing laws: Law 51/1982 (1983-84), Law 4/1985 (repeal),"
    " Law 141/1988 (1989), Law 14/1995 (amendment, not applicable to"
    " 1989); all four already registered with gazette-level metadata"
    " (src-eg-law51-1982, src-eg-law4-1985, src-eg-law141-1988,"
    " src-eg-law14-1995) — laweg corroborates them and resolves the"
    " 47/1988-vs-141/1988 conflict in favour of 141/1988. 1984 RAMADAN"
    " BREAK: no suspending instrument in the index (precise negative at"
    " index level) — but this does NOT close the question, because under"
    " Law 51/1982 Art. 2 (Ramadan exception, already documented in the db"
    " via mop-up-186) no separate instrument would be needed, and the"
    " laweg excerpt is truncated. LIMITATION: full-text detail pages do"
    " not open in this browser (every click redirects to the law-office"
    " promo page), so exact enactment dates, gazette issue numbers and"
    " full texts could NOT be obtained from laweg.net; list-view"
    " titles/numbers/years/excerpts only."
))

_upgrade("src_sd_moj_gazette", "Mop-up-197", (
    " Mop-up-197 (live-browser leg, 2026-11-07 13:15-13:17 UTC, 2m):"
    " Resolution 352/2017 NOT FOUND — the Gazette archive"
    " (https://moj.gov.sd/files/index/28, 43 entries, single page, no"
    " pagination) covers 2026, 2025, 2021-18 and one 2015 issue; there is"
    " NO 2017 or 2016 entry (the list jumps from 'جريدة 15 يناير 2018م'"
    " straight to 'جريدة 15 فبراير 2015'). Site search for 'التوقيت"
    " الصيفي' / 'قرار 352' returns zero relevant hits, and the search does"
    " index 2017 news, so the negative is genuine. The moj.gov.sd route is"
    " CLOSED for this item unless the ministry posts the missing years or"
    " an enquiry is approved (moj@moj.gov.sd recorded only, not"
    " contacted). New lead from Pass C: Makuria (Sudanese legal database,"
    " statutes/case law only, no gazette index visible)."
))

_upgrade("src_fr_senat_1961_50", "Mop-up-197", (
    " Mop-up-197 (Pass B, 2026-11-07): read in full — NOT about time. The"
    " 27 May 1943 citation is the 'ordonnance du 13 mai 1943 portant"
    " abrogation de la position de congé d'armistice pour les officiers et"
    " sous-officiers de l'armée de terre (Journal officiel du commandement"
    " en chef, Alger, 27 mai 1943)' in a report on pension rights for"
    " military in congé d'armistice (Darou, Commission des Affaires"
    " sociales, 9 Nov 1961). It only proves the 27 May 1943 issue exists"
    " and must NOT be cited as support for any time row. AN catalogue:"
    " FRAN_IR_001514 is a printed-sources research guide (nothing"
    " digitised); F/60MLI/23 boîte 26 is a restitution-themed photocopy"
    " selection, not a full run — it may not contain a time decree even"
    " on-site."
))

_upgrade("src_mop192_jorf_1943_789", "Mop-up-197", (
    " Mop-up-197 (2026-11-07): re-read in full from the copy in"
    " hidden_files/mop192-JODEF_19430323_70.pdf (JODEF, 22-23 Mar 1943, p."
    " 834): Art. 1er, 'L'heure légale sera avancée d'une heure le 29 mars"
    " 1943, à deux heures.' A Vichy metropole decree; it was NOT applied"
    " in Axis-occupied Tunisia (occupied Nov 1942-7 May 1943) — the seed's"
    " 29 Mar 1943 Tunis spring is spurious and is cancelled in this run"
    " (see tunis-tn 1943-03-29 row); the real 1943 spring advance was the"
    " Governor-General's order executed night of 22-23 May 1943. The 2h"
    " hour is also the convention used to infer the hour of the May"
    " advance row (no press snippet states the hour)."
))

_upgrade("src_mop192_jorf_1943_retour_hiver", "Mop-up-197", (
    " Mop-up-197 (2026-11-07): the same decree now also grounds the"
    " algiers-dz 1943-09-26 return row — it covers Algeria explicitly"
    " ('en Algérie et en Tunisie'), and the seed's Africa/Algiers has no"
    " 1943 rows at all. The decree's 60-minute retardation is also the"
    " evidence that Tunis was at +2, not +3, before 26 Sep 1943, which is"
    " what falsifies a 29 Mar advance followed by a May advance."
))

_upgrade("src_gbooks_bozp_1913", "Mop-up-197", (
    " Mop-up-197 (live-browser leg, 2026-11-07 13:15-13:20 UTC, 5m; web"
    " interface only, API NOT retried): no 1918/1924 BOZP volume under"
    " either gazette title (date-filtered searches; caveat: depends on"
    " Google's publication-date metadata). Second 1913 scan found"
    " (PrxMAAAAYAAJ, Princeton original, digitized Mar 10 2010, full"
    " preview) — 1913-only, no 1918/1924 relevance. Later volumes mapped"
    " under src_gbooks_bozp_1937_1957."
))

_upgrade("src-eg-law51-1982", "Mop-up-197", (
    " Mop-up-197 (live-browser leg, 2026-11-07): laweg.net list-view"
    " corroborates the law (title + 1 May-end September annual window"
    " excerpt); detail page unopenable (redirects to promo page), so no"
    " new gazette metadata. 1984 Ramadan break: no separate suspending"
    " instrument in laweg's index — but under Art. 2 (Ramadan exception)"
    " none would be needed, so the break question stays open."
))

_upgrade("src_es_bop_cadiz_archivo_digital", "Mop-up-197", (
    " Mop-up-197 (Pass A, 2026-11-07): BNE Hemeroteca Digital has NO BOP"
    " Cadiz title at all (full title list searched in-page); Internet"
    " Archive advancedsearch for BOP Cadiz returns 1 hit, an 1833 issue"
    " only (IA does hold other 1919 provincial BOPs — Soria full-year,"
    " Zamora 1919-04-11 — just not Cadiz). El Correo de Cadiz is on"
    " OldNews (from 1912, 3,405 scans) but its page is a JS search form"
    " untestable by text fetch — a live-browser leg driving the form is"
    " still needed for the 6-8 Apr 1919 press coverage. Pass A's lead to"
    " re-read RD 28 Mar 1919 Art. 1 scope via BOE Gazeta is already"
    " closed (mop-up-196 re-read Arts. 1-3 verbatim: scope-silent)."
))

# ================= City changes =================
# --- tunis-tn ---
tunis = cities["tunis-tn"]
mar29 = next(o for o in tunis["overrides"]
             if o["at_utc"] == "1943-03-29T01:00:00Z")
assert mar29["offset_before_s"] == 3600 and mar29["offset_after_s"] == 7200
assert mar29["certainty"] == "disputed"
assert "Mop-up-197" not in mar29["note"]
mar29["offset_after_s"] = 3600
mar29["certainty"] = "probable"
mar29["note"] = mar29["note"] + (
    " [Mop-up-197 CORRECTION, 2026-11-07: this row is CONVERTED from a"
    " restatement of the seed into a CANCELLATION. The seed's 29 Mar 1943"
    " spring is spurious for Tunis: Vichy Décret n°789 (19 Mar 1943,"
    " JODEF 23 Mar 1943 p. 834: advance 29 Mar at 2h) was a metropole"
    " decree and was not applied in Axis-occupied Tunisia (occupied Nov"
    " 1942-7 May 1943). The real 1943 spring advance was the"
    " Governor-General's order executed in the night of Sat 22-Sun 23 May"
    " 1943 (see the new 1943-05-23 row): four contemporary dailies attest"
    " it (Le Petit Marocain 5 May: planned night of 8-9 May; L'Écho"
    " d'Oran 8 May: deferred by the Governor-General's communiqué of 7"
    " May; Le Petit Marocain 19 May and Le Tell 22 May: night of 22-23"
    " May, +60 min in Algeria and Tunisia). The 15 Sep 1943 return decree"
    " retards clocks by only 60 min, which is consistent with a single +1"
    " step in May and inconsistent with a 29 Mar advance followed by a May"
    " advance. The seed's Africa/Algiers has no 1943 rows at all — the"
    " same non-application holds for Algeria. (src_mop192_jorf_1943_789,"
    " src_oldnews_1943_press.)]"
)

apr17 = next(o for o in tunis["overrides"]
             if o["at_utc"] == "1943-04-17T00:00:00Z")
apr25 = next(o for o in tunis["overrides"]
             if o["at_utc"] == "1943-04-25T01:00:00Z")
for row in (apr17, apr25):
    assert row["offset_before_s"] == 7200 and row["offset_after_s"] == 7200
    assert "Mop-up-197" not in row["note"]
    row["offset_before_s"] = 3600
    row["offset_after_s"] = 3600
    row["note"] = row["note"] + (
        " [Mop-up-197, 2026-11-07: level corrected 7200 -> 3600 on both"
        " sides as a knock-on of the 29 Mar cancellation (preceding row):"
        " Tunis was at +1, not +2, on this date — the seed row is still"
        " cancelled, now against the corrected +1 level.]"
    )

MAY_NOTE_TUNIS = (
    "Mop-up-197 (live-browser OldNews leg, 2026-11-07 13:15-13:32 UTC,"
    " 17m): Governor-General's summer-time advance, executed in the night"
    " of Sat 22-Sun 23 May 1943 (22 May 1943 was a Saturday), +60 min in"
    " Algeria and Tunisia. Attested by four contemporary dailies via"
    " OldNews search snippets (full pages paywalled, not read): Le Petit"
    " Marocain (Casablanca) 5 May 1943 'AVANCE DE L'HEURE en Algérie -"
    " Tunisie dans la nuit du 8 au 9 mai' (Alger, 4 May; military reasons);"
    " L'Écho d'Oran 8 May 1943 'L'AVANCE DE L'HEURE EN ALGERIE EST"
    " DIFFEREE' (Governor-General's communiqué, 7 May); Le Petit Marocain"
    " 19 May 1943 'L'AVANCE DE L'HEURE EN ALGERIE - TUNISIE' (Rabat, 18"
    " May: 'Dans la nuit du 22 au 23 mai, l'heure légale sera avancée de"
    " 60 minutes en Algérie et en Tunisie'); Le Tell (Blida) 22 May 1943"
    " 'AVANCE DE L'HEURE pendant la nuit du samedi 22 au dimanche 23"
    " Mai'. HOUR INFERRED, not sourced: 02:00 local (23 May 01:00Z at +1)"
    " per the 1943 French convention — Vichy Décret n°789 advanced clocks"
    " at 2h, and the 15 Sep 1943 return decree also specifies 2h; no press"
    " snippet states the hour. The governing order itself (Governor-"
    " General, May 1943) sits in the Journal officiel du commandement en"
    " chef français, physical-only at the Archives nationales"
    " (FRAN_IR_001514; F/60MLI/23 boîte 26). This row replaces the seed's"
    " spurious 29 Mar spring (see the 1943-03-29 no-op row); the 26 Sep"
    " 1943 return row stands unchanged. (src_oldnews_1943_press; hour"
    " convention src_mop192_jorf_1943_789.)"
)
tunis["overrides"].append({
    "city": "tunis-tn",
    "at_utc": "1943-05-23T01:00:00Z",
    "offset_before_s": 3600,
    "offset_after_s": 7200,
    "abbr_before": "CET",
    "abbr_after": "CEST",
    "kind": "dst",
    "source": "src_oldnews_1943_press",
    "certainty": "probable",
    "note": MAY_NOTE_TUNIS,
})

# --- algiers-dz ---
algiers = cities["algiers-dz"]
assert not any(o["at_utc"].startswith("1943") for o in algiers["overrides"])
algiers["overrides"].append({
    "city": "algiers-dz",
    "at_utc": "1943-05-23T01:00:00Z",
    "offset_before_s": 3600,
    "offset_after_s": 7200,
    "abbr_before": "CET",
    "abbr_after": "CEST",
    "kind": "dst",
    "source": "src_oldnews_1943_press",
    "certainty": "probable",
    "note": (
        "Mop-up-197 (live-browser OldNews leg, 2026-11-07 13:15-13:32 UTC,"
        " 17m): Governor-General's summer-time advance, executed in the"
        " night of Sat 22-Sun 23 May 1943 (22 May 1943 was a Saturday), +60"
        " min in Algeria and Tunisia — same event as the tunis-tn row of"
        " the same instant (see that row's note for the four-daily"
        " attestation). HOUR INFERRED, not sourced: 02:00 local (23 May"
        " 01:00Z at +1) per the 1943 French convention (Vichy Décret n°789"
        " advanced clocks at 2h; the 15 Sep 1943 return decree also"
        " specifies 2h). The seed's Africa/Algiers has no 1943 rows at all,"
        " so this advance and the companion 26 Sep 1943 return (same run)"
        " are new rows, not corrections. (src_oldnews_1943_press; hour"
        " convention src_mop192_jorf_1943_789.)"
    ),
})
algiers["overrides"].append({
    "city": "algiers-dz",
    "at_utc": "1943-09-26T00:00:00Z",
    "offset_before_s": 7200,
    "offset_after_s": 3600,
    "abbr_before": "CEST",
    "abbr_after": "CET",
    "kind": "standard",
    "source": "src_mop192_jorf_1943_retour_hiver",
    "certainty": "certain",
    "note": (
        "Mop-up-197 (2026-11-07): Décret du 15 septembre 1943 relatif au"
        " retour à l'heure d'hiver (JORF Alger n. 0019, 16 Sep 1943, p."
        " 129), read verbatim (mop-up-192): 'Le retour a l'heure d'hiver"
        " aura lieu en Algerie et en Tunisie le 26 septembre 1943 a 2"
        " heures. En consequence, l'heure sera retardee de 60 minutes.' 2h"
        " local (CEST, +2) = 1943-09-26T00:00:00Z. The decree covers"
        " Algeria explicitly; the seed's Africa/Algiers has no 1943 rows at"
        " all, so this return and the companion 23 May 1943 advance (same"
        " run) are new rows, not corrections."
        " (src_mop192_jorf_1943_retour_hiver.)"
    ),
})

# --- tetouan-ma: note update only ---
# Keep override arrays sorted by at_utc after appends.
for _city in (tunis, algiers):
    _city["overrides"].sort(key=lambda o: o["at_utc"])
tetouan = cities["tetouan-ma"]
sep29 = next(o for o in tetouan["overrides"]
             if o["at_utc"] == "1945-09-29T23:00:00Z")
assert sep29["certainty"] == "certain"
assert "Mop-up-197" not in sep29["note"]
sep29["note"] = sep29["note"] + (
    " [Mop-up-197 addendum, 2026-11-07: independently re-found via"
    " OldNews search (live browser, 13:15-13:32 UTC): BOZP 21 Sep 1945, p."
    " 17, 'DAHIR RELATIVO AL CAMBIO DE HORA EN LA ZONA DE PROTECTORADO',"
    " Art. 1er (25-hour 29 Sep; clocks marking 01:00 on 30 Sep put back to"
    " 24:00), read from the enlarged blurred preview image (full page"
    " paywalled). The dahir's Islamic date line reads '7 de Chaual de 1364"
    " (correspondiente al 15 de septiembre de 1945)'; the preview image"
    " reads the promulgation as 'Dado en Tetuán, a 14 de septiembre de"
    " 1945' — consistent with the dahir 14 Sep 1945 already cited. The same"
    " garbled snippet-OCR '11 Aug 1945' date seen here is the misread"
    " mop-up-139 already corrected. No change to the instant; second"
    " independent attestation. (src_oldnews_bozp.)]"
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


chain_tunis = merged_chain("Africa/Tunis", cities["tunis-tn"])
chain_algiers = merged_chain("Africa/Algiers", cities["algiers-dz"])
chain_tetouan = merged_chain("Africa/Casablanca", cities["tetouan-ma"])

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
assert n_over == n_over_before + 3, (n_over, n_over_before)
assert len(reg2) == n_reg_before + 5, (len(reg2), n_reg_before)
t2 = cities2["tunis-tn"]
assert next(o for o in t2["overrides"]
            if o["at_utc"] == "1943-03-29T01:00:00Z")["offset_after_s"] == 3600
assert next(o for o in t2["overrides"]
            if o["at_utc"] == "1943-05-23T01:00:00Z")["offset_after_s"] == 7200
a2 = cities2["algiers-dz"]
assert next(o for o in a2["overrides"]
            if o["at_utc"] == "1943-05-23T01:00:00Z")["offset_after_s"] == 7200
assert next(o for o in a2["overrides"]
            if o["at_utc"] == "1943-09-26T00:00:00Z")["offset_after_s"] == 3600
assert "Mop-up-197" in next(
    o["note"] for o in cities2["tetouan-ma"]["overrides"]
    if o["at_utc"] == "1945-09-29T23:00:00Z")
for sid in NEW_SOURCES:
    assert sid in reg2, sid
print("mop-up-197 encode OK: 3 new rows (tunis-tn 1943-05-23 advance;"
      " algiers-dz 1943-05-23 advance + 1943-09-26 return) + 3 modified"
      " rows (tunis-tn 29 Mar cancellation + 17/25 Apr level corrections)"
      " + 1 note update (tetouan-ma 1945-09-29); cities %d; sources %d;"
      " overrides %d; chains Tunis %d / Algiers %d / Tetouan %d"
      % (len(cities2), len(reg2), n_over, chain_tunis, chain_algiers,
         chain_tetouan))

# Regenerate ATTRIBUTIONS.md (registry changed by +5 sources).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
