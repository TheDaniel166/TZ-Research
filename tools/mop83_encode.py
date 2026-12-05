#!/usr/bin/env python3
"""Mop-up-83 encoder (2026-10-24): mop15 Finland-adjacent / Soviet-NW cluster.

Research: coordinator + 4 passes (hidden_files/mop83-A/B/C/D-findings.json,
mop83-summary.json). All primary/PD/facts-only; db/ untouched by the passes.

MERGING-RUN DECISIONS (differs from pass proposals in noted places):
1. mop15-petrozavodsk-1941-44: ENCODED. New city petrozavodsk-ru, 4 rows.
   Capture/liberation rows re-sourced from the pass's 'tzdata-europe-pd' to a
   new registry source src_mop83_nw_occupation documenting the institutional
   case + honest negatives (citing tzdata for rows the seed never had would
   mislead). 1942 DST mirror pair stays on tzdata-europe-pd (Finnish 1942
   trial facts are PD via tzdata citing Oja). Certainties kept as proposed.
2. mop15-pskov-novgorod-1941-44: ENCODED. New cities pskov-ru (8 rows) +
   novgorod-ru (7 rows). TWO CHANGES vs the proposal:
   (a) The 1924-05-01 'anchor' row was proposed as 6801->7200 (LMT->EET) citing
       'geocode-session' (no URL, N/A license -- not registered). That breaks
       the merged chain (seed state at 1924-05-01 is already 7200 via the
       seed's 1922-09-30 row) and fabricates an LMT->EET transition the pass
       did not research. Rewritten as a NO-OP anchor 7200->7200 (EET->EET),
       sourced to src_ru_dec1924_0315 (SNK SSSR 15.03.1924 art.4, already in
       the registry); the per-city LMT values (6801s/7505s, round(lon*240)
       from geocode-verified longitudes) are documented in the note, and the
       note states the 1919-24 span is inherited from the seed unresearched.
   (b) Capture/liberation rows re-sourced to src_mop83_nw_occupation (same
       reasoning as item 1). 1930 decree row + German DST-law rows stay on
       tzdata-europe-pd (PD facts; 1930 instant verified by zic compilation).
3. mop15-samara-1991-instrument: BANKED, 0 rows. The Sept-1991 RSFSR act
   exists (AiF Samara archive) but is unnamed/undated; Res. 1790-I (Oct 23)
   post-dates Oct-20 so it is NOT the instrument; Oct-20 +1h now assessed
   probably Udmurtia-only. Seed row untouched per the bank item's own rule.
4. mop15-tallinn-riga-pre1988: ENCODED (partial). 16 rows each on tallinn-ee
   + riga-lv, all seed-identical restatements (asserted vs the seed below),
   probable, sourced to the USSR/Latvian-SSR decree primaries. Pre-1981 block
   (1921, 1926, 1940 day-precision, 1941-44 German) stays banked.
5. mop15-vyborg-1942-municipal: HONEST NEGATIVE, 0 rows. Falsification noted:
   the 'Oja notes not all municipalities adopted' premise is a Wikipedia
   misattribution (absent from Oja's Aikakirja) -- both 1942 row notes get a
   correction append; rows stay probable.

Not registered from the pass's proposals: 'geocode-session' (no URL/license),
'tzdata-europe' (redundant with src_iana_2026e), 'tz-ml-fi-dst-1942'
(corroboration only, cited by no row), the three no-URL book leads (banked in
the followups detail instead).
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HID = os.path.join(os.path.dirname(DB), "hidden_files")
cities_p = os.path.join(DB, "data/cities.json")
reg_p = os.path.join(DB, "sources/registry.json")
zones_p = os.path.join(DB, "data/zones.json")

cities = json.load(open(cities_p))
n_before = len(cities)
reg = json.load(open(reg_p))
n_reg_before = len(reg)
zones = json.load(open(zones_p))

# ---------- 1. registry ----------
new_sources = [
    {
        "id": "src_mop83_nw_occupation",
        "title": "Mop-up-83 occupation-era research synthesis: Petrozavodsk 1941-44 (Finnish military administration), Pskov/Novgorod 1941-44 (German military administration)",
        "url": "",
        "license": "research synthesis (facts-only; no text ingested)",
        "attribution": "Open-astro-tz research synthesis, 2026-10-24.",
        "note": ("Mop-up-83 (mop15 cluster), 2026-10-24. Documents the inference chains behind the "
                 "occupation-era city rows; the honest negatives are part of the source. PETROZAVODSK: no written "
                 "Finnish time order located despite FI/RU/EN search (digi.kansalliskirjasto.fi fetch failed; "
                 "'Vapaa Karjala' Apr/Oct 1942 issues remain the best next check, banked). EET imposition assessed "
                 "probable on the institutional case: the military administration was a Paamaja (Army) organ, HQ in "
                 "Finland until Nov 1943, Aunus Radio/railways/administration necessarily on Finnish time; "
                 "Fennicization policy (city renamed Aanislinna). Finland had no DST 1941/1943/1944. PSKOV/NOVGOROD: "
                 "no city-specific German time order located (Bundesarchiv Invenio, NARA T-501, 'Za Rodinu' scans "
                 "all banked). German-pattern rows probable per uniform documented practice in occupied USSR: Minsk "
                 "1941-06-28 MSK->CEST, Riga 1941-07-01 MSK->CEST, Tallinn 1941-09-15 MSK->CEST, Kyiv 1941-09-20 "
                 "(research leads); this run independently confirmed the Baltics followed CET/CEST 1941-44, not MSK. "
                 "German DST-law dates are PD facts (tzdata europe, C-Eur rules). Occupation/liberation dates are "
                 "certain; exact clock-change hours are not, rows dated to the day."),
    },
    {
        "id": "tzdata-europe-pd",
        "title": "IANA Time Zone Database, 'europe' source file (checked versions 2018e, 2023c, 2026e)",
        "url": "https://www.iana.org/time-zones",
        "license": "Public domain (see LICENSE file in the IANA tzdata distribution)",
        "attribution": "IANA Time Zone Database (public domain).",
        "note": ("Mop-up-83: cited only for PD facts actually present in the file -- the German 1940-44 C-Eur DST "
                 "rules, the Finnish 1942 DST trial dates (tzdata citing Oja/Aikakirja 1942-04-02 newspaper scan), "
                 "and the 1930-06-20T22:00Z EET->MSK instant (independently verified by compiling tzdata 2023c "
                 "with zic: EET 23:59:59 -> MSK 01:00:00). NOT cited for the occupation capture/liberation rows, "
                 "which the seed never had (those use src_mop83_nw_occupation)."),
    },
    {
        "id": "ussr-cm-925-1980",
        "title": "USSR Council of Ministers Decree No. 925 of 24 Oct 1980 'On the procedure for calculating time in the territory of the USSR'",
        "url": "https://mm.icann.org/pipermail/tz/1998-September/035314.html",
        "license": "public-domain (state normative act -- not subject to copyright)",
        "attribution": "USSR Council of Ministers (via IANA tz mailing-list archive quotation).",
        "note": ("Mop-up-83 (mop15-tallinn-riga-pre1988): decree text via the 1998 tz-list quotation; act scans "
                 "uninspected, so rows stay probable. Instituted USSR-wide summer time 1981-83 (1 Apr 00:00 -> "
                 "1 Oct 00:00 local)."),
    },
    {
        "id": "ussr-cm-967-1984",
        "title": "USSR Council of Ministers Decree No. 967 of 13 Sep 1984 (amending the 1980 time-counting order to last-Sunday-of-March/September)",
        "url": "https://mm.icann.org/pipermail/tz/1998-September/035314.html",
        "license": "public-domain (state normative act)",
        "attribution": "USSR Council of Ministers (via IANA tz mailing-list archive quotation).",
        "note": ("Mop-up-83 (mop15-tallinn-riga-pre1988): decree text via the 1998 tz-list quotation; act scans "
                 "uninspected, so rows stay probable. Moved summer time to last Sunday of March (02:00) -> last "
                 "Sunday of September (03:00) from 1984."),
    },
    {
        "id": "latvian-ssr-cm-35-1981",
        "title": "Act No. 35 of the Council of Ministers of the Latvian SSR of 22 Jan 1981 'on the order of counting of time on the territory of the Latvian SSR'",
        "url": "https://mm.icann.org/pipermail/tz/1998-September/035314.html",
        "license": "public-domain (state normative act)",
        "attribution": "Council of Ministers of the Latvian SSR (via IANA tz mailing-list archive quotation).",
        "note": ("Mop-up-83 (mop15-tallinn-riga-pre1988): Latvian SSR implementing act for USSR CM 925/1980; text "
                 "via the 1998 tz-list quotation; scans uninspected, rows probable. Estonian SSR implementing act "
                 "not located this pass."),
    },
    {
        "id": "latvian-ssr-cm-592-1984",
        "title": "Act No. 592 of the Council of Ministers of the Latvian SSR of 24 Sep 1984 (amending Act No. 35 per USSR CM No. 967)",
        "url": "https://mm.icann.org/pipermail/tz/1998-September/035314.html",
        "license": "public-domain (state normative act)",
        "attribution": "Council of Ministers of the Latvian SSR (via IANA tz mailing-list archive quotation).",
        "note": ("Mop-up-83 (mop15-tallinn-riga-pre1988): Latvian SSR implementing act for USSR CM 967/1984; text "
                 "via the 1998 tz-list quotation; scans uninspected, rows probable."),
    },
    {
        "id": "digar-dea-rt-1918-1944",
        "title": "Riigi Teataja 1918-1944 digitized run, National Library of Estonia DIGAR DEA collection",
        "url": "https://dea.digar.ee/publication/AKriigiteataja",
        "license": "public-domain (state gazette; Ministry of Justice / National Library digitization, free public access)",
        "attribution": "National Library of Estonia (DIGAR).",
        "note": ("Mop-up-83: registered as the live-browser route for the banked pre-1981 Tallinn/Riga block "
                 "(1921 No.33 EET adoption; 1940 SSR resolutions day-precision; interwar transitions). Not "
                 "text-fetchable from this environment."),
    },
    {
        "id": "oja-aikakirja-2013",
        "title": "Heikki Oja, Aikakirja 2013 (Helsingin yliopiston almanakkatoimisto; gratis web edition PDF)",
        "url": "http://almanakka.helsinki.fi/images/aikakirja/Aikakirja2013kokonaan.pdf",
        "license": "Copyrighted (Heikki Oja / University of Helsinki Almanac Office); factual dates extracted only, non-copyrightable",
        "attribution": "Heikki Oja / University of Helsinki Almanac Office.",
        "note": ("Mop-up-83 (mop15-vyborg-1942-municipal): FALSIFICATION -- the 'Oja notes not all municipalities "
                 "adopted the 1942 experiment' premise is a Wikipedia misattribution, absent from Oja's Aikakirja "
                 "(checked 2013 gratis edition). Viipuri 1942 observance is neither verified nor disproven; the "
                 "existing probable rows stand with the attribution withdrawn."),
    },
    {
        "id": "iana-tz-hypponen-2014",
        "title": "Konstantin Hypponen, 'Finnish daylight saving time 1942' (tz@iana.org, June 2014) citing Aikakirja 2013 pp. 104-105",
        "url": "https://lists.iana.org/hyperkitty/list/tz@iana.org/thread/LVFZB7MWCMKZ2B3UPDGYTXQA2B4GORFK",
        "license": "Public mailing-list archive; facts extracted, non-copyrightable",
        "attribution": "IANA tz mailing-list archive.",
        "note": ("Mop-up-83: corroboration for the Finnish 1942 DST trial dates; instrument date 1942-01-06 and "
                 "effective 1942-02-01 corroborated by Nanyo Gunto Nenpyo 1943 (secondary). Cited in notes only."),
    },
    {
        "id": "aif-chapaevsk-2012",
        "title": "AiF Samara: 'Deputies of Chapaevsk want to return Samara to the past' (2012; via Wayback 2015-09-24)",
        "url": "https://web.archive.org/web/20150924093928/http://www.samara.aif.ru/society/details/128294",
        "license": "newspaper (copyrighted); used as evidence of fact per legal-hygiene rule allowing newspapers; no article text ingested",
        "attribution": "Argumenty i Fakty (Samara).",
        "note": ("Mop-up-83 (mop15-samara-1991-instrument, BANKED): confirms a September-1991 RSFSR Council of "
                 "Ministers act on Samara time EXISTED (the 1991-10-20 +1h event's instrument) but does not name "
                 "its number, date, or hour clause. Do NOT change the Europe/Samara 1991-10-20 seed row until the "
                 "act is found; the Oct-20 +1h is now assessed probably Udmurtia-only."),
    },
    {
        "id": "rsfsr-1790-1",
        "title": "Resolution of the Council of the Republic of the Supreme Soviet of the RSFSR of 23 October 1991 No. 1790-I 'On ordering the calculation of time on the territory of the RSFSR'",
        "url": "https://za-nas-zakon.ru/files/ob-uporyadochenii-ischisleniya-vremeni-na-territorii-rsfsr.pdf",
        "license": "official act of a state authority; under RF Civil Code art. 1259 official documents of state bodies are not objects of copyright",
        "attribution": "Supreme Soviet of the RSFSR.",
        "note": ("Mop-up-83 (mop15-samara-1991-instrument, BANKED): dated 23 October 1991 -- POST-DATES the "
                 "1991-10-20 +1h event, so it is NOT the instrument behind the seed's 1991-10-20 row. Negative "
                 "finding; the true instrument is still unlocated."),
    },
]
for s in new_sources:
    assert s["id"] not in reg, "dup source " + s["id"]
    reg[s["id"]] = s
print("registered %d new sources" % len(new_sources))

# ---------- helpers ----------
def add_city(key, entry):
    assert key not in cities, "city exists " + key
    cities[key] = entry

def add_rows(city_key, rows):
    e = cities[city_key]
    for r in rows:
        assert r["at_utc"] not in [x["at_utc"] for x in e["overrides"]], \
            "dup instant %s %s" % (city_key, r["at_utc"])
        assert r["source"] in reg, "unregistered source " + r["source"]
        e["overrides"].append(dict(r))
    e["overrides"].sort(key=lambda r: r["at_utc"])
    at = [r["at_utc"] for r in e["overrides"]]
    assert at == sorted(at) and len(set(at)) == len(at), "sort/dup " + city_key

def mkrow(at, b, a, ab, aa, kind, src, cert, note):
    return {"at_utc": at, "offset_before_s": b, "offset_after_s": a,
            "abbr_before": ab, "abbr_after": aa, "kind": kind,
            "source": src, "certainty": cert, "note": note}

def merged_chain_ok(city):
    merged = {r["at_utc"]: r for r in zones[city["default_zone"]]["transitions"]}
    for r in city["overrides"]:
        merged[r["at_utc"]] = r
    seq = [merged[k] for k in sorted(merged)]
    prev = None
    for r in seq:
        if r["offset_before_s"] is not None and prev is not None:
            if r["offset_before_s"] != prev:
                return False, (r["at_utc"], r["offset_before_s"], prev)
        prev = r["offset_after_s"]
    return True, None

# ---------- 2. petrozavodsk-ru (new) ----------
add_city("petrozavodsk-ru", {
    "name": "Petrozavodsk", "country": "RU", "admin1": "Republic of Karelia",
    "default_zone": "Europe/Moscow", "lat": 61.784, "lon": 34.346,
    "geonames_id": None, "overrides": [],
})
add_rows("petrozavodsk-ru", [
    mkrow("1941-10-01T00:00:00Z", 10800, 7200, "MSK", "EET", "war",
          "src_mop83_nw_occupation", "probable",
          "[Mop-up-83 (mop15-petrozavodsk-1941-44), 2026-10-24] Finnish capture of Petrozavodsk 1941-10-01 "
          "(renamed Aanislinna). No written Finnish time order located despite FI/RU/EN search (see source note). "
          "EET imposition inferred: the military administration was a Paamaja (Army) organ, HQ in Finland until "
          "Nov 1943, Aunus Radio/railways/administration necessarily on Finnish time; Fennicization policy. Finland "
          "had no DST in 1941. Exact hour of change unknown; dated to capture day."),
    mkrow("1942-04-02T22:00:00Z", 7200, 10800, "EET", "EEST", "dst",
          "tzdata-europe-pd", "estimated",
          "[Mop-up-83 (mop15-petrozavodsk-1941-44), 2026-10-24] Mirrors the Finnish 1942 DST trial (Apr 2 24:00 "
          "local EET -> Apr 3 01:00 EEST; tzdata PD rule citing Oja/Aikakirja 1942-04-02 newspaper scan). The "
          "military administration answered to the Commander-in-Chief, so the Finnish government DST decision did "
          "not apply automatically; no mirroring order found, and the trial was not universal even inside Finland. "
          "Included as estimated hypothesis."),
    mkrow("1942-10-03T22:00:00Z", 10800, 7200, "EEST", "EET", "dst",
          "tzdata-europe-pd", "estimated",
          "[Mop-up-83 (mop15-petrozavodsk-1941-44), 2026-10-24] End of the mirrored 1942 DST trial (Oct 4 01:00 "
          "local EEST -> 00:00 EET). Same caveats as the 1942-04-02 row."),
    mkrow("1944-06-28T00:00:00Z", 7200, 10800, "EET", "MSK", "war",
          "src_mop83_nw_occupation", "probable",
          "[Mop-up-83 (mop15-petrozavodsk-1941-44), 2026-10-24] Soviet liberation 1944-06-28. Finland observed no "
          "DST in 1943-44, so EET(+2) in force at liberation; +1h restoration to MSK(+3) decree time. Conditional "
          "on the EET-imposition premise. Exact hour unknown; dated to liberation day."),
])
print("petrozavodsk-ru: 4 rows")

# ---------- 3. pskov-ru (new) ----------
anchor_note_pskov = (
    "[Mop-up-83 (mop15-pskov-novgorod-1941-44), 2026-10-24] Anchor no-op: Pskov researched at UTC+2 from the "
    "post-civil-war zone-time settlement (SNK SSSR 15.03.1924 art.4: zone time from midnight 01->02.05.1924). "
    "Per-city LMT +1:53:21 (6801s = round(28.33803*240); longitude geocode-verified) is documented but the "
    "pre-1924 era is NOT separately encoded: the city inherits the seed zone rows for 1919-24 (1919 zone decree, "
    "1921-22 DST experiments, and civil-war control changes -- Pskov under Estonian/White control until late Aug "
    "1919 -- unresearched). Pulkovo railway time (+2:01:19) noted, not encoded (railway, not city civil time)."
)
add_city("pskov-ru", {
    "name": "Pskov", "country": "RU", "admin1": "Pskov Oblast",
    "default_zone": "Europe/Moscow", "lat": 57.822, "lon": 28.338,
    "geonames_id": None, "overrides": [],
})
add_rows("pskov-ru", [
    mkrow("1924-05-01T00:00:00Z", 7200, 7200, "EET", "EET", "standard",
          "src_ru_dec1924_0315", "probable", anchor_note_pskov),
    mkrow("1930-06-20T22:00:00Z", 7200, 10800, "EET", "MSK", "decree",
          "tzdata-europe-pd", "certain",
          "[Mop-up-83 (mop15-pskov-novgorod-1941-44), 2026-10-24] SNK USSR decree 1930-06-16 ('decree time'): "
          "clocks +1h at 1930-06-21 00:00 local = 1930-06-20 22:00 UTC. Instant verified by compiling tzdata 2023c "
          "with zic (EET 23:59:59 -> MSK 01:00:00). Seed-identical restatement."),
    mkrow("1941-07-09T00:00:00Z", 10800, 7200, "MSK", "CEST", "war",
          "src_mop83_nw_occupation", "probable",
          "[Mop-up-83 (mop15-pskov-novgorod-1941-44), 2026-10-24] German occupation of Pskov begins 1941-07-09 "
          "('Pleskau'). No city-specific German time order located (see source note). -1h MSK(+3)->CEST(+2) per "
          "uniform German practice in occupied USSR (Minsk 1941-06-28, Riga 1941-07-01, Tallinn 1941-09-15, Kyiv "
          "1941-09-20 precedents; Baltics confirmed CET/CEST 1941-44 this run). Exact hour unknown; dated to "
          "occupation day."),
    mkrow("1942-11-02T01:00:00Z", 7200, 3600, "CEST", "CET", "dst",
          "tzdata-europe-pd", "probable",
          "[Mop-up-83 (mop15-pskov-novgorod-1941-44), 2026-10-24] German DST law (PD via tzdata C-Eur rules): end "
          "of continuous 1940-1942 'war time' CEST; at 03:00 CEST -> 02:00 CET (= 01:00 UTC). Application to the "
          "Heeresgebiet Nord military zone inferred from uniform precedents (Riga, Tallinn, Kyiv); no "
          "city-specific order located."),
    mkrow("1943-03-29T01:00:00Z", 3600, 7200, "CET", "CEST", "dst",
          "tzdata-europe-pd", "probable",
          "[Mop-up-83 (mop15-pskov-novgorod-1941-44), 2026-10-24] German DST law: 1943-03-29 02:00 CET -> 03:00 "
          "CEST. Application inferred as above; no city-specific order located."),
    mkrow("1943-10-04T01:00:00Z", 7200, 3600, "CEST", "CET", "dst",
          "tzdata-europe-pd", "probable",
          "[Mop-up-83 (mop15-pskov-novgorod-1941-44), 2026-10-24] German DST law: 1943-10-04 02:00 CEST -> 01:00 "
          "CET. Application inferred as above; no city-specific order located."),
    mkrow("1944-04-03T01:00:00Z", 3600, 7200, "CET", "CEST", "dst",
          "tzdata-europe-pd", "probable",
          "[Mop-up-83 (mop15-pskov-novgorod-1941-44), 2026-10-24] German DST law: 1944-04-03 02:00 CET -> 03:00 "
          "CEST. Application inferred as above; no city-specific order located."),
    mkrow("1944-07-23T00:00:00Z", 7200, 10800, "CEST", "MSK", "war",
          "src_mop83_nw_occupation", "probable",
          "[Mop-up-83 (mop15-pskov-novgorod-1941-44), 2026-10-24] Soviet liberation of Pskov 1944-07-23. +1h "
          "restoration to MSK(+3) decree time (CEST(+2) in force under German summer time). Exact hour unknown; "
          "dated to liberation day."),
])
print("pskov-ru: 8 rows")

# ---------- 4. novgorod-ru (new) ----------
anchor_note_novgorod = (
    "[Mop-up-83 (mop15-pskov-novgorod-1941-44), 2026-10-24] Anchor no-op: Novgorod researched at UTC+2 from the "
    "post-civil-war zone-time settlement (SNK SSSR 15.03.1924 art.4: zone time from midnight 01->02.05.1924). "
    "Per-city LMT +2:05:05 (7505s = round(31.27008*240); longitude geocode-verified) is documented but the "
    "pre-1924 era is NOT separately encoded: the city inherits the seed zone rows for 1919-24 (1919 zone decree, "
    "1921-22 DST experiments, civil-war control changes unresearched)."
)
add_city("novgorod-ru", {
    "name": "Veliky Novgorod", "country": "RU", "admin1": "Novgorod Oblast",
    "default_zone": "Europe/Moscow", "lat": 58.522, "lon": 31.270,
    "geonames_id": None, "overrides": [],
})
add_rows("novgorod-ru", [
    mkrow("1924-05-01T00:00:00Z", 7200, 7200, "EET", "EET", "standard",
          "src_ru_dec1924_0315", "probable", anchor_note_novgorod),
    mkrow("1930-06-20T22:00:00Z", 7200, 10800, "EET", "MSK", "decree",
          "tzdata-europe-pd", "certain",
          "[Mop-up-83 (mop15-pskov-novgorod-1941-44), 2026-10-24] SNK USSR decree 1930-06-16 ('decree time'): "
          "clocks +1h at 1930-06-21 00:00 local = 1930-06-20 22:00 UTC. Instant verified by compiling tzdata 2023c "
          "with zic (EET 23:59:59 -> MSK 01:00:00). Seed-identical restatement."),
    mkrow("1941-08-19T00:00:00Z", 10800, 7200, "MSK", "CEST", "war",
          "src_mop83_nw_occupation", "probable",
          "[Mop-up-83 (mop15-pskov-novgorod-1941-44), 2026-10-24] German occupation of Novgorod begins 1941-08-19. "
          "No city-specific German time order located (see source note). -1h MSK(+3)->CEST(+2) per uniform German "
          "practice in occupied USSR (precedents as in the Pskov note). Exact hour unknown; dated to occupation "
          "day."),
    mkrow("1942-11-02T01:00:00Z", 7200, 3600, "CEST", "CET", "dst",
          "tzdata-europe-pd", "probable",
          "[Mop-up-83 (mop15-pskov-novgorod-1941-44), 2026-10-24] German DST law (PD via tzdata C-Eur rules): end "
          "of continuous 1940-1942 'war time' CEST; at 03:00 CEST -> 02:00 CET (= 01:00 UTC). Application to the "
          "Heeresgebiet Nord military zone inferred from uniform precedents; no city-specific order located."),
    mkrow("1943-03-29T01:00:00Z", 3600, 7200, "CET", "CEST", "dst",
          "tzdata-europe-pd", "probable",
          "[Mop-up-83 (mop15-pskov-novgorod-1941-44), 2026-10-24] German DST law: 1943-03-29 02:00 CET -> 03:00 "
          "CEST. Application inferred as above; no city-specific order located."),
    mkrow("1943-10-04T01:00:00Z", 7200, 3600, "CEST", "CET", "dst",
          "tzdata-europe-pd", "probable",
          "[Mop-up-83 (mop15-pskov-novgorod-1941-44), 2026-10-24] German DST law: 1943-10-04 02:00 CEST -> 01:00 "
          "CET. Application inferred as above; no city-specific order located."),
    mkrow("1944-01-20T00:00:00Z", 3600, 10800, "CET", "MSK", "war",
          "src_mop83_nw_occupation", "probable",
          "[Mop-up-83 (mop15-pskov-novgorod-1941-44), 2026-10-24] Soviet liberation of Novgorod 1944-01-20 "
          "(883-day occupation ends). CET(+1) in force (winter) -> +2h restoration to MSK(+3) decree time. Exact "
          "hour unknown; dated to liberation day."),
])
print("novgorod-ru: 7 rows")

# ---------- 5. tallinn-ee + riga-lv 1981-88 (seed-identical restatements) ----------
pass_rows = json.load(open(os.path.join(HID, "mop83-summary.json")))["proposed_rows"]
tln_rows = [r for r in pass_rows if r["city"] == "tallinn-ee"]
riga_rows = [r for r in pass_rows if r["city"] == "riga-lv"]
assert len(tln_rows) == 16 and len(riga_rows) == 16, "expected 16+16"
# seed-identity check: every proposed instant must match a seed row exactly
for zone, rs in [("Europe/Tallinn", tln_rows), ("Europe/Riga", riga_rows)]:
    seed = {t["at_utc"]: (t["offset_before_s"], t["offset_after_s"])
            for t in zones[zone]["transitions"]}
    for r in rs:
        s = seed.get(r["at_utc"])
        assert s == (r["offset_before_s"], r["offset_after_s"]), \
            "not seed-identical: %s %s seed=%s row=%s" % (
                zone, r["at_utc"], s, (r["offset_before_s"], r["offset_after_s"]))
for ck, rs in [("tallinn-ee", tln_rows), ("riga-lv", riga_rows)]:
    e = cities[ck]
    assert e["default_zone"] in ("Europe/Tallinn", "Europe/Riga"), ck
    add_rows(ck, [{k: r[k] for k in
                   ("at_utc", "offset_before_s", "offset_after_s", "abbr_before",
                    "abbr_after", "kind", "source", "certainty", "note")} for r in rs])
    print(ck, ": 16 rows (seed-identical restatements)")

# ---------- 6. vyborg 1942 rows: Oja-attribution correction ----------
v = cities["vyborg"]
n_fixed = 0
for r in v["overrides"]:
    if r["at_utc"] in ("1942-04-02T22:00:00Z", "1942-10-03T22:00:00Z"):
        assert r["certainty"] == "probable", "unexpected certainty"
        r["note"] = r.get("note", "") + (
            " [Mop-up-83 (mop15-vyborg-1942-municipal), 2026-10-24] Attribution correction: the "
            "'Oja notes not all municipalities adopted the 1942 experiment' premise is a Wikipedia "
            "misattribution -- no such statement exists in Oja's Aikakirja (checked 2013 gratis edition). "
            "Viipuri 1942 observance remains neither verified nor disproven; municipal adoption leads banked "
            "(VR 1942 timetable; 'Karjala' Apr/Oct 1942; Viipuri city archives). Rows stay probable.")
        n_fixed += 1
assert n_fixed == 2, "expected 2 vyborg 1942 rows"
print("vyborg: 2 note corrections (Oja misattribution)")

# ---------- 7. merged-chain checks ----------
for ck in ["petrozavodsk-ru", "pskov-ru", "novgorod-ru", "tallinn-ee", "riga-lv"]:
    ok, info = merged_chain_ok(cities[ck])
    assert ok, "CHAIN BREAK %s: %s" % (ck, info)
    print(ck, ": merged chain OK")

# ---------- 8. write ----------
assert len(cities) == n_before + 3, "city count changed unexpectedly: %d -> %d" % (n_before, len(cities))
assert len(reg) == n_reg_before + 11, "registry count unexpected"
json.dump(cities, open(cities_p, "w"), indent=1, ensure_ascii=False)
json.dump(reg, open(reg_p, "w"), indent=1, ensure_ascii=False)
print("cities: %d -> %d (+3); sources: %d -> %d (+11)"
      % (n_before, len(cities), n_reg_before, len(reg)))

sys.path.insert(0, os.path.join(DB, "tools"))
from compile_tzdata import regenerate_attributions
regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")

import subprocess
r = subprocess.run([sys.executable, os.path.join(DB, "tools/validate.py")],
                   capture_output=True, text=True, cwd=DB)
print(r.stdout[-400:])
if r.returncode != 0:
    print(r.stderr[-600:])
    sys.exit(r.returncode)
print("validate exit", r.returncode)
