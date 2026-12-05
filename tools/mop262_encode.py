#!/usr/bin/env python3
"""Mop-up-262 encoder (2026-11-15).

Parent encoding of the coordinator's findings (hidden_files/mop262-*.json)
plus the parent's own live-browser legs (mop262-browser-legs-1/2.json)
and firsthand verification reads.

NEW CITIES (2, 12 overrides each = 24 rows):
- kulunda-ru (Asia/Barnaul): V belt before 1957, +06 -> +07 at
  1957-02-28T21:00:00Z (probable, admin, src_ru_dec1956_0528).
  Full 1956 decision text re-read FIRSTHAND by the parent from the
  registered mirror (worldtimezone.com/dst_news_russia-1956-05-28.html,
  2026-11-15): clause 2 (1 Dec 1956 00:00 MSK), App. 1 V/VI boundary
  "...Kazakhskoy SSR i Altayskim kraem do gosudarstvennoy granitsy",
  App. 2 "Altayskiy kray" wholly in the 6th belt. Coordinates
  GeoNames-verified (52d33'53.78"N, 78d56'20.80"E); LMT 18945s.
- slavgorod-ru (Asia/Barnaul): same chain, per-city LMT. Coordinates
  Wikipedia 52d59'N 78d40'E (52.983, 78.667); GeoNames unreachable at
  merge (503/timeout), geonames_id null. LMT round(78.667*240)=18880s
  (proposal's rounded 78.65E/18876s corrected to the finer figure).

OTHER CHANGES:
- okha-ru 1945 DISPUTED row: note addendum only (row unchanged).
  Decree No.59 (1919-02-08) read in full FIRSTHAND by the parent via
  live browser (istmat.org node 35567): the 9th/10th boundary traces
  Sakhalin's north and east coasts, so the whole island is belt 9;
  pre-step +10 is now primary-verified. Row stays DISPUTED (1945
  mechanism still unattested).
- Registry: +5 sources (istmat decree 59 + 147, INION library
  verified-negative, GASO EAIS index, worldtimezone El Kurultai
  reproduction). src_ru_dec1956_0528 note: blog alternate host added.
- No rows on anadyr-ru (1982 rows stay estimated; NDL atlas holding
  recorded in findings, NOT registered -- map unread).

Read-modify-write; counts verified before/after; merged chains checked.
"""
import json
import os
import sys

sys.path.insert(0, "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db/tools")
import compile_tzdata  # noqa: E402

DB = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"
cities_path = DB + "/data/cities.json"
reg_path = DB + "/sources/registry.json"
zones_path = DB + "/data/zones.json"

with open(cities_path, encoding="utf-8") as f:
    cities = json.load(f)
with open(reg_path, encoding="utf-8") as f:
    reg = json.load(f)
with open(zones_path, encoding="utf-8") as f:
    zones = json.load(f)

n_cities_before = len(cities)
n_reg_before = len(reg)
n_over_before = sum(len(v.get("overrides", [])) for k, v in cities.items()
                    if k != "_note")
assert "kulunda-ru" not in cities and "slavgorod-ru" not in cities

# --- 1. New registry sources -------------------------------------------
new_sources = {
    "src_istmat_org_decree59": {
        "id": "src_istmat_org_decree59",
        "title": "istmat.org \u2014 \u2116 59. Dekret SNK. O vvedenii scheta vremeni po mezhdunarodnoy sisteme chasovykh poyasov (node 35567)",
        "url": "https://istmat.org/node/35567",
        "license": "public domain \u2014 edict of government (SNK RSFSR decree, 1919; published in Izvestia VTsIK No.37, 18 Feb 1919). The istmat.org page is a transcription of that public-domain text.",
        "note": "FULL TEXT READ 2026-11-15 (research pass, text tier; PARENT-VERIFIED firsthand via live browser the same day, browser-task 2bd67dbf-e362-584b-90b3-4e7bc75a1438). Decree No.59, SNK RSFSR, 8 Feb 1919, 'O vvedenii scheta vremeni po mezhdunarodnoy sisteme chasovykh poyasov' (Sobr. Uzak. 1919 No.6, art.59; Sobranie uzakoneniy 1943 pp.92-95). Belt 9/10 boundary, verbatim: 'Meridian 142 1/2 gradusa do berega Okhotskogo morya. Bereg morya k yugu do Tatarskogo proliva. Parallel, otdelyayushchaya Tatarskiy proliv ot Okhotskogo morya do o. Sakhalina, Severnyy i vostochnyy bereg Sakhalina do gosudarstvennoy granitsy' \u2014 the whole island is belt 9 (+9). Original implementation 1 Apr 1919 at mean Greenwich midnight (clause 1, read verbatim); no postponement language on this page (postponement is No.147). Decides the okha-ru 1945 question: pre-step +10 is primary-verified; the 1945 mechanism stays unattested, so the row stays DISPUTED.",
    },
    "src_istmat_org_decree147": {
        "id": "src_istmat_org_decree147",
        "title": "istmat.org \u2014 \u2116 147. Dekret SNK. Ob otsrochke vvedeniya v deystvie dekreta ob ischislenii vremeni po mezhdunarodnoy sisteme chasovykh poyasov (node 35854)",
        "url": "https://istmat.org/node/35854",
        "license": "public domain \u2014 edict of government (SNK RSFSR decree, 1919; published in Izvestia VTsIK No.69, 30 Mar 1919). Transcription on istmat.org.",
        "note": "FULL TEXT READ 2026-11-15 by the research pass (text tier; NOT parent-verified firsthand). Decree No.147, SNK RSFSR, 29 Mar 1919, postpones the 8 Feb decree 'do 1 iyulya sego goda'. Source line on the page: 'Sobranie uzakoneniy i rasporyazheniy pravitelstva za 1919 g. Upravlenie delami Sovnarkoma SSSR M. 1943 str. 207'. Note the text's internal slip citing the 8 Feb decree as 'ot 14 fevralya'.",
    },
    "src_inion_news": {
        "id": "src_inion_news",
        "title": "INION RAN \u2014 'Gazety perioda Pervoy mirovoy i Grazhdanskoy voyn 1914-1922' newspaper library (newspapers.historyrussia.org)",
        "url": "https://newspapers.historyrussia.org/ru/nodes/65187-glavnaya",
        "license": "Public (library catalogue/index)",
        "note": "Mop-up-262 parent live-browser leg (2026-11-15, 11:15-11:24 AM EST, browser-task 258d0e30-5f5e-59de-b253-8128961c3983): VERIFIED NEGATIVE \u2014 neither 'Vestnik Dalne-Vostochnoy respubliki' nor 'Dalne-Vostochnaya Respublika' (Chita, 1920-1922) is listed among the library's 499 titles (all 3 pagination pages + title index + Chita place index searched). Nearest Far East titles: 'Dalniy vostok' (Vladivostok, 1917 bundle) and 'Russkiy vostok' (Chita, 1918 bundles); the page viewer renders scans freely, no login. FER gazette route via INION is exhausted. (Supersedes the mop-261-era expectation that FER titles might be reachable here.)",
    },
    "src_gaso_eais_index": {
        "id": "src_gaso_eais_index",
        "title": "Ukazatel spiskov fondov i AIS regionalnykh arkhivov Rossii \u2014 GASO row",
        "url": "https://metrics.tilda.ws/archives-russia",
        "license": "public (independent index page)",
        "note": "Regional-archives index, updated 09.11.2026 (research pass, mop-up-262). GASO row: 'Na sayte arkhiva yest obshchiy spisok fondov arkhiva, opisey fondov net. V parallelno deystvuyushchem AIS arkhiva eais.sakhalin.gov.ru vylozheno bolshinstvo opisey istoricheskogo arkhiva Sakhalinskoy oblasti i rayonnykh arkhivov.' Pins the EAIS (eais.sakhalin.gov.ru) as the inventory route for GASO fond R-171 (Aug-Sep 1945 military time orders) \u2014 next leg, live browser.",
    },
    "src_mop262_wtz_elkurultai_8_11": {
        "id": "src_mop262_wtz_elkurultai_8_11",
        "title": "El Kurultai Resolution No. 8-11 of 6 April 1995 'O perevode Respubliki Altay v pyatyy chasovoy poyas' (worldtimezone.com reproduction)",
        "url": "https://www.worldtimezone.com/dst_news/dst_news_russia-1995-04-06.html",
        "license": "Public domain \u2014 edict of government (Russian State Assembly resolution); third-party reproduction, not the canonical text",
        "note": "Mop-up-262 parent live-browser leg + text-tier verification (2026-11-15; browser-task 7210e1b5-23d9-53a8-9e1c-a63c9992ce11): full text read firsthand twice. Preamble confirms AKZS Resolution No.35 of 03.03.1995 ('O perekhode Altayskogo kraya v pyatyy chasovoy poyas'); clause 1 verbatim: 'Ischislenie vremeni, deystvuyushchego dlya etogo poyasa, na territorii respubliki vvesti s 28 maya 1995 goda odnovremenno s perekhodom na novyy rezhim Altayskogo kraya' \u2014 effective DATE 28 May 1995, NO HOUR stated anywhere in the text. CAUTION: clauses 2-3 wording differs slightly between the two reads, so quote only clause 1 verbatim without the canonical cntd.ru text (docs.cntd.ru/document/802024434, unread \u2014 cntd.ru DNS-blocked in this environment; Garant likewise DNS-blocked). The 04:00-local claim remains unconfirmed by any primary; seed instant 1995-05-27T16:00:00Z stands. Registered as a citable pointer for the next Garant/cntd leg; no row cites it yet.",
    },
}
for k, v in new_sources.items():
    assert k not in reg, f"registry id already exists: {k}"
    reg[k] = v

# --- 2. src_ru_dec1956_0528 note: blog alternate host + firsthand read ---
old_note = reg["src_ru_dec1956_0528"]["note"]
reg["src_ru_dec1956_0528"]["note"] = old_note + (
    " [Mop-up-262, 2026-11-15] Full decision text re-read FIRSTHAND by the parent "
    "from this mirror (page crawled 2026-11-15 16:47 UTC): clause 2 prescribes "
    "1 Dec 1956 00:00 Moscow time; App. 1 V/VI boundary runs '...Kazakhskoy SSR i "
    "Altayskim kraem do gosudarstvennoy granitsy'; App. 2 lists 'Altayskiy kray' "
    "wholly in the 6th belt and East Kazakhstan Oblast wholly in the 5th. Alternate "
    "host (live 2026-11-15, read by the research pass): "
    "http://astro.uni-altai.ru/~orion/blog/2011/11/novyie-granitsyi-chasovyih-poyasov-v-sssr/ "
    "\u2014 the Nepriyatel blog transcription from the 1956 Dolgov/Burdun booklet; the "
    "parent could not load the blog in either tier (DNS), so the mirror above is the "
    "verified read. Kulunda/Slavgorod 1957 rows added on this source (mop-up-262)."
)

# --- 3. New cities --------------------------------------------------------
# Chains as proposed in hidden_files/mop262-A-findings.json, with parent
# coordinate corrections (see module docstring). All sources verified
# present in the registry above.
KULUNDA_OVERRIDES = [
    {"at_utc": "-9999-01-01T00:00:00Z", "offset_before_s": None, "offset_after_s": 18945, "abbr_before": None, "abbr_after": "LMT", "kind": "lmt", "source": "src_t11_lmt_longitude", "certainty": "estimated", "note": "T11 longitude-derived LMT backfill: Kulunda initial state +5:15:45 (lon 78.93911E; method round(lon x 240) s). Estimated fallback. Coordinates GeoNames-verified 2026-11-15 (52d33'53.78\"N, 78d56'20.80\"E)."},
    {"at_utc": "1919-12-09T18:25:00Z", "offset_before_s": 18945, "offset_after_s": 21600, "abbr_before": "LMT", "abbr_after": "+06", "kind": "lmt", "source": "src_ru_dec1919_59", "certainty": "estimated", "note": "Replaces the seed's LMT->+06 row (seed LMT is Barnaul-meridian 20100s; Kulunda LMT is 18945s). Belt+1h at the Barnaul Red-takeover instant; the Kulunda-area takeover date itself is unverified, so estimated. Mirrors barnaul-ru's 1919 row at -1h (V belt +1h = +06)."},
    {"at_utc": "1921-02-14T17:00:00Z", "offset_before_s": 21600, "offset_after_s": 25200, "abbr_before": "+06", "abbr_after": "+07", "kind": "dst", "source": "src_ru_dec1921_63", "certainty": "estimated", "note": "SNK RSFSR No.63 (03.02.1921): +1h at 23:00 night 14->15.02, RSFSR-wide by telegraph. at_utc = 23:00 at GMT+6. Local Siberian observance unattested; estimated. Mirrors barnaul-ru at -1h / +1h later in UTC."},
    {"at_utc": "1921-03-20T16:00:00Z", "offset_before_s": 25200, "offset_after_s": 28800, "abbr_before": "+07", "abbr_after": "+08", "kind": "dst", "source": "src_ru_dec1921_121", "certainty": "estimated", "note": "SNK RSFSR No.121 (07.03.1921): +1h at 23:00 night 20->21.03. at_utc = 23:00 at GMT+7. Local observance unattested; estimated."},
    {"at_utc": "1921-08-31T16:00:00Z", "offset_before_s": 28800, "offset_after_s": 25200, "abbr_before": "+08", "abbr_after": "+07", "kind": "dst", "source": "src_ru_dec1921_433", "certainty": "estimated", "note": "SNK RSFSR No.433 (22.08.1921): -1h at 24:00 31.08. at_utc = 24:00 at GMT+8. Local observance unattested; estimated."},
    {"at_utc": "1921-09-30T17:00:00Z", "offset_before_s": 25200, "offset_after_s": 21600, "abbr_before": "+07", "abbr_after": "+06", "kind": "standard", "source": "src_ru_dec1921_433", "certainty": "estimated", "note": "SNK RSFSR No.433 (22.08.1921): -1h at 24:00 30.09. at_utc = 24:00 at GMT+7. Returns to belt+1h base. Local observance unattested; estimated."},
    {"at_utc": "1924-05-01T18:00:00Z", "offset_before_s": 21600, "offset_after_s": 18000, "abbr_before": "+06", "abbr_after": "+05", "kind": "decree", "source": "src_ru_dec1924_0315", "certainty": "probable", "note": "SNK SSSR 15.03.1924 art.4: all clocks to zone time at 00:00 local 01->02.05.1924. at_utc = 00:00 at GMT+6. Identical to omsk-ru's 1924 row (Omsk also V belt)."},
    {"at_utc": "1930-06-20T18:00:00Z", "offset_before_s": 18000, "offset_after_s": 18000, "abbr_before": "+05", "abbr_after": "+05", "kind": "decree", "source": "src_ru_dec1930_60", "certainty": "probable", "note": "No-op cancels the seed's +06->+07 row at this instant (Kulunda was at +05, not +06); the real decree step is the 19:00Z row below. SNK SSSR 16.06.1930 No.60: +1h at 00:00 21.06 local."},
    {"at_utc": "1930-06-20T19:00:00Z", "offset_before_s": 18000, "offset_after_s": 21600, "abbr_before": "+05", "abbr_after": "+06", "kind": "decree", "source": "src_ru_dec1930_60", "certainty": "probable", "note": "SNK SSSR 16.06.1930 No.60: +1h at 00:00 local 21.06.1930. at_utc = 00:00 at GMT+5. Decree time begins: V belt +1h = +06."},
    {"at_utc": "1957-02-28T21:00:00Z", "offset_before_s": 21600, "offset_after_s": 25200, "abbr_before": "+06", "abbr_after": "+07", "kind": "admin", "source": "src_ru_dec1956_0528", "certainty": "probable", "note": "[CORE ROW] 1956-05-28 Interdepartmental Commission decision, App.1/2: V/VI boundary moved from the Barnaul\u2013Semipalatinsk railway to the Kazakh SSR / Altai Krai border; whole of Altai Krai in the VI belt. Kulunda V -> VI belt: clocks +1h on 1957-03-01 00:00 MSK (=1957-02-28T21:00Z). 6th belt + decree time = +7. Same instant/source/certainty/kind as the tyumen-ru 1957 precedent. Postponed from the decision's planned 1 Dec 1956 (blog, May 2015 post, citing the 1962 calendar App. III)."},
    {"at_utc": "1995-05-27T16:00:00Z", "offset_before_s": 28800, "offset_after_s": 28800, "abbr_before": "+08", "abbr_after": "+08", "kind": "decree", "source": "src_mop82_bankfax_altai1995", "certainty": "probable", "note": "Cancels the seed instant 1995-05-27T16:00:00Z (tzdata date-only UNTIL, a compiler default, not a researched hour) \u2014 identical to the barnaul-ru cancel row. The krai-wide 1995 move happened at 00:00 MSK 28 May; see the 20:00Z row below."},
    {"at_utc": "1995-05-27T20:00:00Z", "offset_before_s": 28800, "offset_after_s": 25200, "abbr_before": "+08", "abbr_after": "+07", "kind": "decree", "source": "src_mop82_bankfax_altai1995", "certainty": "probable", "note": "Altai Krai 6th->5th belt move, krai-wide (incl. Kulunda, which had tracked Barnaul since 1957). Bankfax 26.05.1995: 00:00 MSK 28 May; Moscow on summer time (+4), so 00:00 MSK = 1995-05-27T20:00Z. Identical to the barnaul-ru row."},
]

SLAVGOROD_OVERRIDES = [
    {"at_utc": "-9999-01-01T00:00:00Z", "offset_before_s": None, "offset_after_s": 18880, "abbr_before": None, "abbr_after": "LMT", "kind": "lmt", "source": "src_t11_lmt_longitude", "certainty": "estimated", "note": "T11 longitude-derived LMT backfill: Slavgorod initial state +5:14:40 (lon 78.667E; method round(lon x 240) s). Estimated fallback. Coordinates Wikipedia 52d59'N 78d40'E (52.983, 78.667); GeoNames unreachable at merge (503/timeout 2026-11-15); 'My City' encyclopedia gives 53d00', 78d39'."},
    {"at_utc": "1919-12-09T18:25:00Z", "offset_before_s": 18880, "offset_after_s": 21600, "abbr_before": "LMT", "abbr_after": "+06", "kind": "lmt", "source": "src_ru_dec1919_59", "certainty": "estimated", "note": "Replaces the seed's LMT->+06 row (seed LMT is Barnaul-meridian 20100s; Slavgorod LMT is 18880s). Belt+1h at the Barnaul Red-takeover instant; the Slavgorod-area takeover date itself is unverified, so estimated."},
    {"at_utc": "1921-02-14T17:00:00Z", "offset_before_s": 21600, "offset_after_s": 25200, "abbr_before": "+06", "abbr_after": "+07", "kind": "dst", "source": "src_ru_dec1921_63", "certainty": "estimated", "note": "SNK RSFSR No.63 (03.02.1921): +1h at 23:00 night 14->15.02. at_utc = 23:00 at GMT+6. Local observance unattested; estimated."},
    {"at_utc": "1921-03-20T16:00:00Z", "offset_before_s": 25200, "offset_after_s": 28800, "abbr_before": "+07", "abbr_after": "+08", "kind": "dst", "source": "src_ru_dec1921_121", "certainty": "estimated", "note": "SNK RSFSR No.121 (07.03.1921): +1h at 23:00 night 20->21.03. at_utc = 23:00 at GMT+7. Local observance unattested; estimated."},
    {"at_utc": "1921-08-31T16:00:00Z", "offset_before_s": 28800, "offset_after_s": 25200, "abbr_before": "+08", "abbr_after": "+07", "kind": "dst", "source": "src_ru_dec1921_433", "certainty": "estimated", "note": "SNK RSFSR No.433 (22.08.1921): -1h at 24:00 31.08. at_utc = 24:00 at GMT+8. Local observance unattested; estimated."},
    {"at_utc": "1921-09-30T17:00:00Z", "offset_before_s": 25200, "offset_after_s": 21600, "abbr_before": "+07", "abbr_after": "+06", "kind": "standard", "source": "src_ru_dec1921_433", "certainty": "estimated", "note": "SNK RSFSR No.433 (22.08.1921): -1h at 24:00 30.09. at_utc = 24:00 at GMT+7. Returns to belt+1h base. Local observance unattested; estimated."},
    {"at_utc": "1924-05-01T18:00:00Z", "offset_before_s": 21600, "offset_after_s": 18000, "abbr_before": "+06", "abbr_after": "+05", "kind": "decree", "source": "src_ru_dec1924_0315", "certainty": "probable", "note": "SNK SSSR 15.03.1924 art.4: all clocks to zone time at 00:00 local 01->02.05.1924. at_utc = 00:00 at GMT+6. Identical to omsk-ru's 1924 row (Omsk also V belt)."},
    {"at_utc": "1930-06-20T18:00:00Z", "offset_before_s": 18000, "offset_after_s": 18000, "abbr_before": "+05", "abbr_after": "+05", "kind": "decree", "source": "src_ru_dec1930_60", "certainty": "probable", "note": "No-op cancels the seed's +06->+07 row at this instant (Slavgorod was at +05); the real decree step is the 19:00Z row below."},
    {"at_utc": "1930-06-20T19:00:00Z", "offset_before_s": 18000, "offset_after_s": 21600, "abbr_before": "+05", "abbr_after": "+06", "kind": "decree", "source": "src_ru_dec1930_60", "certainty": "probable", "note": "SNK SSSR 16.06.1930 No.60: +1h at 00:00 local 21.06.1930. at_utc = 00:00 at GMT+5. Decree time begins: V belt +1h = +06."},
    {"at_utc": "1957-02-28T21:00:00Z", "offset_before_s": 21600, "offset_after_s": 25200, "abbr_before": "+06", "abbr_after": "+07", "kind": "admin", "source": "src_ru_dec1956_0528", "certainty": "probable", "note": "[CORE ROW] 1956-05-28 Interdepartmental Commission decision, App.1/2: V/VI boundary moved from the Barnaul\u2013Semipalatinsk railway to the Kazakh SSR / Altai Krai border; whole of Altai Krai in the VI belt. Slavgorod V -> VI belt: clocks +1h on 1957-03-01 00:00 MSK (=1957-02-28T21:00Z). Same instant/source/certainty/kind as the tyumen-ru 1957 precedent."},
    {"at_utc": "1995-05-27T16:00:00Z", "offset_before_s": 28800, "offset_after_s": 28800, "abbr_before": "+08", "abbr_after": "+08", "kind": "decree", "source": "src_mop82_bankfax_altai1995", "certainty": "probable", "note": "Cancels the seed instant 1995-05-27T16:00:00Z \u2014 identical to the barnaul-ru cancel row."},
    {"at_utc": "1995-05-27T20:00:00Z", "offset_before_s": 28800, "offset_after_s": 25200, "abbr_before": "+08", "abbr_after": "+07", "kind": "decree", "source": "src_mop82_bankfax_altai1995", "certainty": "probable", "note": "Altai Krai 6th->5th belt move, krai-wide (incl. Slavgorod). Bankfax 26.05.1995: 00:00 MSK 28 May = 1995-05-27T20:00Z. Identical to the barnaul-ru row."},
]

cities["kulunda-ru"] = {
    "admin1": "Altai Krai",
    "ascii_name": "Kulunda",
    "country": "RU",
    "default_zone": "Asia/Barnaul",
    "geonames_id": None,
    "lat": 52.56494,
    "lon": 78.93911,
    "name": "Kulunda",
    "note": "New city (mop-up-262). Selo, admin centre of Kulundinsky District, Altai Krai, on the Kulunda steppe west of the Barnaul\u2013Semipalatinsk railway. Pre-1957 it was V belt (+06 with decree time) while Barnaul was VI (+07); the 1956-05-28 Interdepartmental Commission decision (App. 1/2) moved the V/VI boundary to the Kazakh SSR / Altai Krai border, putting the whole of Altai Krai in the VI belt, so Kulunda went +06 -> +07 on 1 Mar 1957. After 1957 it tracks Barnaul exactly. Coordinates GeoNames-verified 2026-11-15; geonames_id left null (ID not recovered from the search page). Rubtsovsk (on the railway line) deliberately NOT encoded here \u2014 its pre-1957 belt depends on the 1919 decree's 10-verst strip rule and the 1947 map (open leg).",
    "overrides": KULUNDA_OVERRIDES,
}
cities["slavgorod-ru"] = {
    "admin1": "Altai Krai",
    "ascii_name": "Slavgorod",
    "country": "RU",
    "default_zone": "Asia/Barnaul",
    "geonames_id": None,
    "lat": 52.983,
    "lon": 78.667,
    "name": "Slavgorod",
    "note": "New city (mop-up-262). Town, admin centre of Slavgorodsky District (city of krai significance), Altai Krai, on the Kulunda steppe west of the Barnaul\u2013Semipalatinsk railway. Same history as kulunda-ru (V belt before 1957, +06 -> +07 on 1 Mar 1957 per the 1956-05-28 decision). After 1957 it tracks Barnaul exactly. Coordinates Wikipedia 52d59'N 78d40'E; GeoNames unreachable at merge (503/timeout 2026-11-15), geonames_id null.",
    "overrides": SLAVGOROD_OVERRIDES,
}

# --- 4. okha-ru 1945 row: note addendum only (row unchanged) -----------
okha_rows = cities["okha-ru"]["overrides"]
target = [r for r in okha_rows if r["at_utc"] == "1945-08-24T15:00:00Z"]
assert len(target) == 1
row = target[0]
assert row["offset_before_s"] == 36000 and row["offset_after_s"] == 39600
assert row["certainty"] == "disputed" and row["source"] == "src_iana_2026e"
row["note"] = row["note"] + (
    " [Mop-up-262, 2026-11-15] Belt question SETTLED by the primary: Decree No.59 "
    "(SNK RSFSR, 8 Feb 1919), read in full firsthand via live browser on istmat.org "
    "node 35567 (src_istmat_org_decree59), traces the 9th/10th boundary along "
    "Sakhalin's north and east coasts ('Severnyy i vostochnyy bereg Sakhalina do "
    "gosudarstvennoy granitsy'), so the whole island is belt 9 (+9); with the 1930 "
    "+1h decree the pre-1945 northern offset is +10, so the +10->+11 step is real, "
    "not an error. Row stays DISPUTED only because the 1945 mechanism (military "
    "order) is still unattested. Next legs: GASO EAIS fond R-171 inventory "
    "(eais.sakhalin.gov.ru); 1924 decree via istmat.org internal search."
)

# --- 5. Write back, verify counts ---------------------------------------
with open(cities_path, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(reg_path, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=1)
    f.write("\n")

cities2 = json.load(open(cities_path))
reg2 = json.load(open(reg_path))
n_over2 = sum(len(v.get("overrides", [])) for k, v in cities2.items()
              if k != "_note")
assert len(cities2) == n_cities_before + 2, (len(cities2), n_cities_before)
assert len(reg2) == n_reg_before + 5, (len(reg2), n_reg_before)
assert n_over2 == n_over_before + 24, (n_over2, n_over_before)
for sid in new_sources:
    assert sid in reg2, sid

# --- 6. Merged-chain checks on disk --------------------------------------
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
                r["at_utc"], r["offset_before_s"], prev["offset_after_s"])
        prev = r
    return len(rows_sorted)

for k in ("kulunda-ru", "slavgorod-ru", "okha-ru", "barnaul-ru"):
    n = merged_chain(cities2[k]["default_zone"], cities2[k])
    print(f"merged chain {k}: {n} rows, 0 breaks")

# Schema spot-checks: overrides sorted, sources exist, vocab valid.
for k, v in cities2.items():
    if k == "_note" or not isinstance(v, dict):
        continue
    ovs = v.get("overrides", [])
    ats = [o["at_utc"] for o in ovs]
    assert ats == sorted(ats), (k, "overrides not sorted")
    for o in ovs:
        srcs = o["source"] if isinstance(o["source"], list) else [o["source"]]
        for s in srcs:
            assert s in reg2, (k, o["at_utc"], s)
        assert o["certainty"] in ("certain", "probable", "estimated", "disputed"), o
        assert o["kind"] in ("lmt", "standard", "dst", "double_dst", "war", "decree", "admin"), o

print(f"mop-up-262 encode OK: cities {n_cities_before} -> {len(cities2)} (+2); "
      f"sources {n_reg_before} -> {len(reg2)} (+5); overrides {n_over_before} -> {n_over2} (+24)")

# --- 7. Regenerate ATTRIBUTIONS.md ---------------------------------------
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
