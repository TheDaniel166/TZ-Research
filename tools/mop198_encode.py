"""Mop-up-198 encoder (2026-11-07): t9b-m4 remainder, online legs
(continuation of mop-up-197's ranked open list, items 1-6).

All primary/PD/facts-only. Coordinator + 3 research passes + 4
live-browser legs (OldNews El Correo de Cadiz; OldNews + Gallica La
Depeche tunisienne; CRL FOG; Makuria/Sudan).

RESULT: 1 new row (provenance annotation) + 0 modified rows; 811 keys
(810 cities, +0); sources 1664 -> 1665 (+1).

HEADLINE -- SUDAN RESOLUTION 352/2017 CORROBORATED BY AN OFFICIAL
SOURCE: the Central Bank of Sudan's own website (cbos.gov.sd, news item
dated 31/10/2017) cites "قرار مجلس الوزراء رقم (352) لسنة 2017م والخاص
بإعادة توقيت السودان إلى التوقيت الدولى" (Council of Ministers Resolution
No. 352 of 2017, on returning Sudan's time to international time) as the
basis for banks working the new winter time from Wednesday 1 November
2017. Radio Tamazuj (30 Oct 2017) and a Telegram channel (2 Nov 2017)
agree; IANA tz-list mail (NTC Sudan, Oct-Nov 2017) corroborates the
change itself. The full text of the resolution and any Sudan Gazette copy
remain unlocated (moj.gov.sd has no 2017 issue at all — route closed
mop-197; Makuria holds no gazette/decisions content — closed this run).
Encoded as a probable provenance-annotation row on khartoum-sd restating
the seed's Africa/Khartoum 2017 instant (2017-10-31T21:00:00Z = midnight
local at +3, exactly consistent with "from Wednesday 1 November"): the
resolution number, subject and effective date are now officially
corroborated; the hour itself is the seed's, not stated in the CBOS text.

- PASS A (Ceuta 1919, text): honest negative. B.E. num. 78 still
  unlocated; no 6-8 Apr 1919 Cadiz press text found on any text-fetchable
  route. Planesas read in full (1527 lines): exactly ONE Ceuta/Melilla
  mention in the whole article (p. 389, about the 2002 decree's
  introduction), zero "Marruecos" mentions, scope footnote excludes only
  the Canaries — Planesas does NOT decide Ceuta scope, in either
  direction. IA clean negatives (El Noticiero Gaditano numFound 0; La
  Correspondencia de Cadiz 2 unrelated 19th-century docs); BNE Hemeroteca
  Digital negatives re-verified firsthand for all titles. La
  Correspondencia de Cadiz (1875-1910) drops out — it did not exist in
  April 1919. BVPH holding of El Noticiero Gaditano now confirmed from a
  scholarly citation (UCA thesis, BVPH path 1002546997, 16 Aug 1920
  issue) — a lead for a later leg, not an April 1919 holding. BOP Cadiz
  April 1919 PDFs are image-only (direct text fetch fails) and the
  Diputacion record page now 403s the text fetcher, so the mop-195 volume
  mapping stands unreplicated. Draft AHP Cadiz enquiry written (unsent,
  in mop198-A-findings.json) with verified contact details.
- PASS B (Tunisia May 1943, text): honest negative on the hour. The
  governing order (Journal officiel du commandement en chef francais,
  ~20-27 May 1943) has NO digitised run anywhere found online — physical-
  only (AN Pierrefitte, via FRAN_IR_001514 guide and the F/60MLI/23 boite
  26 restitution photocopy selection). New anchor: Senat Rapport no 50
  (1961-62) cites a "Journal officiel du commandement en chef, Alger,
  27 mai 1943" issue — a dated issue exists, the most likely publication
  slot for the order. OldNews La Depeche tunisienne title page confirmed
  (2,430 scans from 1896; keyword + day/month/year search form); Gallica
  holds the title but 1943 coverage unestablished text-side. JO tunisien
  chronological tables 1940-1943 in the F/60MLI inventory (physical).
- PASS C (Sudan / Egypt / Tangier, text): negative overall. Makuria
  CLOSED as a route (sitemap: only /, /laws, /cases, /principles,
  /abu-rannat; no gazette/resolutions section; only 2017 law is the
  Public Prosecution Act). Egypt: the four standing laws corroborated as
  to existence/content from Arabic press, but gazette issue numbers/dates
  NOT verified text-side; 141/1988 stands (no new evidence on the
  47/1988 conflict); the 1984 Ramadan break is unevidenced (tzdata
  encodes a single May-1 rule for 1984-1988 with no break rule;
  horlogeparlante lists 1984 as May 1-Oct 1 only; Ramadan exceptions
  documented as a lead only from 2006) — East View Al-Ahram June-July
  1984 remains the only route. Tangier: 675PO/D inventory text NOT
  retrievable text-side (1989 typescript, "Voir l'instrument de
  recherche" link target unexposed); sibling 675PO/E inventory PDF WAS
  retrieved and searched for "heure"/"GMT" — both negative; it records
  675PO/E/12 holding "Bulletin officiel de la zone, avril 1946-fevrier
  1956". FO 174 confirmed as the Tangier consular series (1785-1973,
  409 files/volumes; gaps 1897-1906 and 1935-1941; no item-level catalogue
  online; FO 1111 is the index series, not the Tangier series). Tangier
  Gazette 1913-26 confirmed NOT in the open-access East View/CRL MENA
  set (open runs 1927-33, 1934-40, 1949-50); pre-1927 runs exist on
  British Library microfilm (23 reels total for the title). Readex World
  Newspaper Archive does NOT list Morocco among its African Newspapers
  countries, so a Readex route is not confirmed. CRL FOG: www-apps.crl.edu
  loads text-side (cert failure GONE per text fetch) and the FOG index
  page 1 loads; the keys=Tanger search URL 404'd and was not retried, so
  FOG holdings for the Tangier-zone bulletin / BOZP 1918-1924 stay unknown
  text-side. BOZP identified as the Boletin Oficial de la Zona de
  Protectorado Espanol en Marruecos (founded 1912); OldNews scans start
  1925; Prensa Historica holds the title (idPublicacion=1000483) but
  returned HTTP 429 and was not retried. New Dutch-archive routes for the
  Tangier GMT window: Nationaal Archief 2.05.120 (Tangier Control
  Committee / Legislative Assembly minutes 1929-1940, 1945-1956) and
  2.05.69 (Consulate-General Tangier 1907-1957), physical only.
- BROWSER LEG 1 (OldNews El Correo de Cadiz, interim): the OldNews search
  form CAN be driven in the live browser. One search run (keyword "hora
  oficial", 6 Apr 1919): "No results were found" — whether the zero is a
  date-filter artefact, an OCR/keyword artefact, or a genuine absence is
  UNTESTED. Paywall untested (no results to open). No Ceuta evidence
  either way. Remaining (open leads): 7/8 Apr searches, keywords
  "adelanto de la hora" / "Ceuta", looser date filters, browse-by-date
  coverage check.
- BROWSER LEG 2 (OldNews + Gallica La Depeche tunisienne): NEGATIVE,
  DECISIVE — the mop-197 "never searched" lead is CLOSED. OldNews's
  2,430 scans are the title's 1896-1900 run (Tunisia browse page dates
  the run 1896-1900); Gallica ark:/12148/cb32756164v lists available years
  1896-1900 and 1949-1955 only — every year 1901-1948, including 1943,
  is greyed out. The Tunis daily cannot supply the hour or the order from
  either source. The deferral narrative is re-verified in outline from
  the previously known Moroccan/Algerian dailies (Le Petit Marocain 5 +
  19 May, L'Echo d'Oran 8 May) with no hour and no order number in any
  snippet. The 1943-05-23T01:00:00Z probable encoding stands unchanged.
  OldNews search quirks documented (case-sensitive publication filter:
  indexed name "La Dépêche tunisienne"; place filter returns zero even
  for the control keyword; month parameter ignored). Full-page viewing
  paywalled (no subscription taken).
- BROWSER LEG 3 (CRL FOG): HONEST NEGATIVE with a route-structure
  finding. www-apps.crl.edu still does NOT load in live Chrome
  (NET::ERR_CERT_COMMON_NAME_INVALID, retried twice incl. after an
  environment replacement) — this CONFLICTS with Pass C's text-fetch
  "reachable" finding; the certificate is invalid for the hostname in a
  real browser and text fetch apparently tolerates it. CRL's own Bulletin
  officiel holdings begin in 1956 (no pre-1952 volumes). NEW: the FOG
  central database appears RETIRED as a service — the CRL FOG page
  (updated 10/26/2026) says the database is now held by the five partner
  institutions (Harvard Law, LA County Law Library, LoC Law Library,
  NYPL, Michigan Law Library), each with its own catalog. Whether any
  partner holds BOZP 1918-1924 volumes is still unknown; check partner by
  partner.
- BROWSER LEG 4 (Makuria/Sudan): PARTIAL BREAKTHROUGH (see headline).
  Makuria is statutes + case law only (82 laws, 6,857 articles, 309
  judgments); searches for التوقيت / قرار 352 / مجلس الوزراء / 352 /
  2017 all negative or irrelevant. The follow-up web search found the
  CBOS corroboration (official Sudanese government source, read directly).

ENCODING:
- khartoum-sd: NEW provenance-annotation row 2017-10-31T21:00:00Z
  (10800 -> 7200, EAT -> CAT, kind decree, probable) restating the seed's
  Africa/Khartoum 2017 instant with the CBOS citation.
- Registry: +1 source (src_cbos_sudan_352_2017) + 1 note upgrade
  (src_sd_moj_gazette: Makuria closed, CBOS corroboration).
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
assert n_reg_before == 1664, n_reg_before

# ================= Registry: 1 new source =================
NEW_SOURCES = {
    "src_cbos_sudan_352_2017": {
        "id": "src_cbos_sudan_352_2017",
        "title": "Central Bank of Sudan — Governor's order for banks to work the new winter time from Wednesday 1 November 2017 (news item, 31/10/2017)",
        "url": "https://cbos.gov.sd/ar/news/%D9%85%D8%AD%D8%A7%D9%81%D8%B8-%D8%A8%D9%86%D9%83-%D8%A7%D9%84%D8%B3%D9%88%D8%AF%D8%A7%D9%86-%D8%A7%D9%84%D9%85%D8%B1%D9%83%D8%B2%D9%8A-%D9%8A%D8%B5%D8%AF%D8%B1-%D9%82%D8%B1%D8%A7%D8%B1%D8%A7-%D9%84%D8%AC%D9%85%D9%8A%D8%B9-%D8%A7%D9%84%D9%85%D8%B5%D8%A7%D8%B1%D9%81-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D9%84%D8%A9-%D8%A8%D8%A7%D9%84%D8%A8%D9%84%D8%A7%D8%AF-%D9%84%D9%84%D8%B9%D9%85%D9%84-%D8%A8%D8%A7%D9%84%D8%AA%D9%88%D9%82%D9%8A%D8%AA-%D8%A7%D9%84%D8%B4%D8%AA%D9%88%D9%8A-%D8%A7%D9%84%D8%AC%D8%AF%D9%8A%D8%AF",
        "license": "Sudanese government publication (Central Bank of Sudan official news); facts cited, no prose copied",
        "attribution": "Central Bank of Sudan (cbos.gov.sd)",
        "note": "Mop-up-198 (live-browser leg, 2026-11-07 16:16-16:18 UTC): CBOS news item dated 31/10/2017, headline 'محافظ بنك السودان المركزي يصدر قرارا لجميع المصارف العاملة بالبلاد للعمل بالتوقيت الشتوي الجديد ابتداء من يوم الاربعاء الاول من نوفمبر', body: 'عطفاً على قرار مجلس الوزراء رقم (352) لسنة 2017م والخاص بإعادة توقيت السودان إلى التوقيت الدولى فقد أصدر السيد/ محافظ بنك السودان المركزي...' — the first official Sudanese government source found naming Resolution 352/2017 by number and subject (return of Sudan's time to international time) and giving the effective date (Wednesday 1 November 2017). Read directly in the browser leg. Corroborated the same day by Radio Tamazuj (30 Oct 2017, 'السودان: بدء العمل بالتوقيت الشتوي اعتباراً من أول نوفمبر', 'بموجب قرار مجلس الوزراء') and a Telegram channel (2 Nov 2017, quoting decision #352/2017), and by IANA tz-list mail (NTC Sudan, Oct-Nov 2017). The full text of Resolution 352/2017 and any Sudan Gazette copy remain unlocated; the hour of the change is NOT stated in the CBOS text — the encoded 2017-10-31T21:00:00Z instant is the seed's (midnight local at +3), consistent with 'from Wednesday 1 November' but not pinned by this source. Makuria (Sudanese legal database) holds no gazette/decisions content and cannot supply the text (same leg).",
    },
}
for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    reg[sid] = entry

# ================= Registry note upgrade =================
def _upgrade(sid, marker, text):
    e = reg[sid]
    assert marker not in e.get("note", ""), sid
    e["note"] = e.get("note", "") + text

_upgrade("src_sd_moj_gazette", "Mop-up-198", (
    " Mop-up-198 (live-browser leg, 2026-11-07 16:16-16:18 UTC): Makuria"
    " (makuria-frontend.vercel.app) CLOSED as a route for Resolution"
    " 352/2017 — it holds statutes (82 laws) and case law (309"
    " judgments) only, with no gazette or Council of Ministers decisions"
    " index (searches for التوقيت / قرار 352 / مجلس الوزراء / 352 / 2017"
    " all negative or irrelevant; sitemap lists no gazette/resolutions"
    " route). BUT the same leg found the resolution corroborated by an"
    " official source: the Central Bank of Sudan (cbos.gov.sd,"
    " 31/10/2017) cites Council of Ministers Resolution No. 352 of 2017"
    " 'on returning Sudan's time to international time' as the basis for"
    " banks working the new winter time from Wednesday 1 November 2017"
    " (see src_cbos_sudan_352_2017; khartoum-sd provenance-annotation"
    " row). The full resolution text / gazette copy is still unlocated."
))

# ================= City changes =================
# --- khartoum-sd: provenance annotation restating the seed 2017 instant ---
khartoum = cities["khartoum-sd"]
assert not any(o["at_utc"] == "2017-10-31T21:00:00Z"
               for o in khartoum["overrides"])
khartoum["overrides"].append({
    "city": "khartoum-sd",
    "at_utc": "2017-10-31T21:00:00Z",
    "offset_before_s": 10800,
    "offset_after_s": 7200,
    "abbr_before": "EAT",
    "abbr_after": "CAT",
    "kind": "decree",
    "source": "src_cbos_sudan_352_2017",
    "certainty": "probable",
    "note": (
        "Mop-up-198 (live-browser leg, 2026-11-07 16:16-16:18 UTC):"
        " PROVENANCE ANNOTATION restating the seed's Africa/Khartoum 2017"
        " instant at unchanged offsets (no timeline change). Council of"
        " Ministers Resolution No. 352 of 2017 — 'on returning Sudan's"
        " time to international time' — is now corroborated by an official"
        " Sudanese government source: the Central Bank of Sudan"
        " (cbos.gov.sd, news item 31/10/2017) cites the resolution by"
        " number and subject as the basis for banks working the new winter"
        " time from Wednesday 1 November 2017. Radio Tamazuj (30 Oct 2017)"
        " and IANA tz-list mail (NTC Sudan, Oct-Nov 2017) corroborate the"
        " change itself. The full text of the resolution and any Sudan"
        " Gazette copy remain unlocated (moj.gov.sd has no 2017 issue at"
        " all — route closed mop-197; Makuria holds no gazette/decisions"
        " content — closed this run). HOUR NOT PINNED by the CBOS text:"
        " 'from Wednesday 1 November' is consistent with a midnight change"
        " (the seed's 2017-10-31T21:00:00Z = 00:00 local at +3) but no hour"
        " is stated, so certainty stays probable. (src_cbos_sudan_352_2017.)"
    ),
})
khartoum["overrides"].sort(key=lambda o: o["at_utc"])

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


chain_khartoum = merged_chain("Africa/Khartoum", cities["khartoum-sd"])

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
assert n_over == n_over_before + 1, (n_over, n_over_before)
assert len(reg2) == n_reg_before + 1, (len(reg2), n_reg_before)
k2 = cities2["khartoum-sd"]
row = next(o for o in k2["overrides"]
           if o["at_utc"] == "2017-10-31T21:00:00Z")
assert row["offset_before_s"] == 10800 and row["offset_after_s"] == 7200
assert row["certainty"] == "probable"
assert row["source"] == "src_cbos_sudan_352_2017"
assert "src_cbos_sudan_352_2017" in reg2
assert "Mop-up-198" in reg2["src_sd_moj_gazette"]["note"]
print("mop-up-198 encode OK: 1 new row (khartoum-sd 2017-10-31 provenance"
      " annotation) + 1 registry note upgrade; cities %d; sources %d;"
      " overrides %d; chain Khartoum %d"
      % (len(cities2), len(reg2), n_over, chain_khartoum))

# Regenerate ATTRIBUTIONS.md (registry changed by +1 source).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
