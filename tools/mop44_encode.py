#!/usr/bin/env python3
"""mop-up-44 merge: Turkey 1910-1940 followups (m30 items) into db/."""
import json, copy, sys

DB = '/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db'
cities_path = f'{DB}/data/cities.json'
reg_path = f'{DB}/sources/registry.json'

cities = json.load(open(cities_path))
reg = json.load(open(reg_path))
before_count = len(cities)

# ---- 1. new registry sources ----
RG_LICENSE = "public-domain (Turkish Law 5846 art. 31: officially published laws, decrees, regulations, notifications, circulars and court decisions may be reproduced/exploited)"
new_sources = [
 # subagent A
 {"id": "src_wishnitzer2010",
  "title": "Avner Wishnitzer, 'Our Time: On the Durability of the Alaturka Hour System in the Late Ottoman Empire', Int. J. Turkish Studies 16, nos. 1&2 (2010), 47-69",
  "url": "https://www.academia.edu/10068187/_Our_Time_On_the_Durability_of_the_Alaturka_Hour_System_in_the_Late_Ottoman_Empire_International_Journal_of_Turkish_Studies_16_2010_47_69",
  "license": "Academic article (academia.edu mirror of peer-reviewed Int. J. Turkish Studies 16); facts and BOA citations only, no prose copied",
  "attribution": "Avner Wishnitzer"},
 {"id": "src_karagedikli2024",
  "title": "Tugce Kanci Karagedikli, 'Horological Connections: Salih Zeki and the Standardization of Clocks in the Late Ottoman Empire', METU MA thesis, May 2024",
  "url": "https://open.metu.edu.tr/bitstream/handle/11511/109552/10638269.pdf",
  "license": "Open-access METU thesis repository; used for the quoted Takvim-i Vekayi 2186 (29 May 1915) time-ball fact only",
  "attribution": "Tugce Kanci Karagedikli, METU"},
 # subagent B
 {"id": "src_mop44_tv4409",
  "title": "Takvim-i Vekayi, no. 4409 (9 Mart 1338), p.1 masthead -- scan",
  "url": "https://dspace.ankara.edu.tr/xmlui/handle/20.500.12575/18027",
  "license": "public domain (Ottoman official gazette, 1922; Turkish Law 5846 art. 27)",
  "attribution": "Takvim-i Vekayi (Ottoman official gazette)"},
 {"id": "src_mop44_ileri_1920_end",
  "title": "Ileri, 31 Tesrinievvel 1336, p.1: 'Kis Saati-Bu Gece Nisfelleylden Sonra Saatleri Bir Saat Geriye Alacagiz' (quoted in Kiranlar 2006, fn 40)",
  "url": "https://dergipark.org.tr/tr/download/article-file/3172711",
  "license": "public domain (1920 Ottoman press; facts extracted, no prose copied)",
  "attribution": "Ileri gazetesi, quoted in Kiranlar 2006"},
 {"id": "src_mop44_ileri_1921_end",
  "title": "Ileri, 31 Tesrinievvel 1337, p.1: 'Bu Gece Saatlerimizi Bir Saat Geri Alacagiz' (quoted in Kiranlar 2006, fn 53)",
  "url": "https://dergipark.org.tr/tr/download/article-file/3172711",
  "license": "public domain (1921 Ottoman press; facts extracted, no prose copied)",
  "attribution": "Ileri gazetesi, quoted in Kiranlar 2006"},
 {"id": "src_mop44_ileri_1922_start",
  "title": "Ileri, 14 Mart 1338, p.1: 'Yaz Saati Basliyor' (quoted in Kiranlar 2006, fn 36/53)",
  "url": "https://dergipark.org.tr/tr/download/article-file/3172711",
  "license": "public domain (1922 Ottoman press; facts extracted, no prose copied)",
  "attribution": "Ileri gazetesi, quoted in Kiranlar 2006"},
 # subagent C
 {"id": "src_mop44_rg_title_index",
  "title": "T.C. Resmi Gazete official title/issue index (Genel Arama, searchtype=1) -- title-index searches 1926-1940 and 1965-1973; located RG refs for 2/14369 (issue 4618, 21.09.1940) and 2/14707 (issue 4670, 26.11.1940)",
  "url": "https://www.resmigazete.gov.tr/",
  "license": RG_LICENSE,
  "attribution": "Republic of Turkiye (public domain per Law 5846 art. 31)"},
 # live-browser RG PDFs (mop-up-44)
 {"id": "src_mop44_rg260",
  "title": "Resmi Gazete no. 260, 2 Jan 1926: Law 697 (Kanun 697) -- Art.1 day begins at midnight (0-24h count); Art.2 the 30th-degree-east meridian (near Izmit) is the basis of all time in the Republic (= GMT+2)",
  "url": "https://www.resmigazete.gov.tr/arsiv/260.pdf",
  "license": RG_LICENSE,
  "attribution": "Republic of Turkiye, Resmi Gazete"},
 {"id": "src_mop44_rg4548",
  "title": "Resmi Gazete no. 4548: kararname 2/13786 (spring 1940 DST advance, +1h from 1 July 1940)",
  "url": "https://www.resmigazete.gov.tr/arsiv/4548.pdf",
  "license": RG_LICENSE,
  "attribution": "Republic of Turkiye, Resmi Gazete"},
 {"id": "src_mop44_rg4618",
  "title": "Resmi Gazete no. 4618, 21 Sep 1940, Sayfa 14727: kararname 2/14369 (decided 13/9/1940) -- fall-back, -1h at 24:00 the night of 5->6 Oct 1940, 'yaz saatine nihayet verilerek'",
  "url": "https://www.resmigazete.gov.tr/arsiv/4618.pdf",
  "license": RG_LICENSE,
  "attribution": "Republic of Turkiye, Resmi Gazete"},
 {"id": "src_mop44_rg4670",
  "title": "Resmi Gazete no. 4670, 26 Nov 1940, Sayfa 88: kararname 2/14707 (decided 22/11/1940) -- re-advance +1h at 24:00 the night of 30 Nov->1 Dec 1940",
  "url": "https://www.resmigazete.gov.tr/arsiv/4670.pdf",
  "license": RG_LICENSE,
  "attribution": "Republic of Turkiye, Resmi Gazete"},
 {"id": "src_mop44_rg4916",
  "title": "Resmi Gazete no. 4916, 19 Sep 1941, p.1: kararname 2/16595 (decided 15/9/1941) -- fall-back -1h at 24:00 the night of 19->20 Sep 1941 (later amended by 2/16616)",
  "url": "https://www.resmigazete.gov.tr/arsiv/4916.pdf",
  "license": RG_LICENSE,
  "attribution": "Republic of Turkiye, Resmi Gazete"},
 {"id": "src_mop44_rg4918",
  "title": "Resmi Gazete no. 4918, 22 Sep 1941, Sayfa 1724: kararname 2/16616 (decided 19/9/1941) -- fall-back -1h at 24:00 the night of Sat 20->Sun 21 Sep 1941, amending 2/16595",
  "url": "https://www.resmigazete.gov.tr/arsiv/4918.pdf",
  "license": RG_LICENSE,
  "attribution": "Republic of Turkiye, Resmi Gazete"},
 {"id": "src_mop44_rg6126",
  "title": "Resmi Gazete no. 6126, 6 Oct 1945, p.1: kararname 3/3160 (decided 4/10/1945) -- fall-back -1h at 24:00 the night of Sun 7->Mon 8 Oct 1945",
  "url": "https://www.resmigazete.gov.tr/arsiv/6126.pdf",
  "license": RG_LICENSE,
  "attribution": "Republic of Turkiye, Resmi Gazete"},
 {"id": "src_mop44_rg6492",
  "title": "Resmi Gazete no. 6492, 28 Dec 1946, p.1: kararname 3/5049 (decided 5/12/1946) -- framework adopting Montreux-conference (10/10/1946) uniform DST dates (spring: Sunday after the third Saturday of April; autumn: Sunday after the first Saturday of October); no hour clause",
  "url": "https://www.resmigazete.gov.tr/arsiv/6492.pdf",
  "license": RG_LICENSE,
  "attribution": "Republic of Turkiye, Resmi Gazete"},
]
for s in new_sources:
    assert s['id'] not in reg, f"duplicate source {s['id']}"
    reg[s['id']] = s
print(f"registered {len(new_sources)} sources ({len(reg)} total)")

# ---- 2. city row edits ----
def by_at(city):
    return {r['at_utc']: r for r in city['overrides']}

for key in ['istanbul-tr', 'izmir-tr']:
    c = cities[key]
    rows = by_at(c)

    # A. 1910 annotation: append narrowed window
    r = rows['1910-09-30T22:03:04Z']
    assert 'True +2 adoption postdates May 1915' in r['note']
    r['note'] += (" Mop-up-44: window narrowed to (13 Dec 1916, 9 Apr 1919] -- Istanbul municipality memo "
                  "(BOA MV 204/86, 30 Tesrin-i Sani 1332 = 13 Dec 1916), cited in Wishnitzer 2010, shows city-wide "
                  "mean time still aspirational on that date; the 1919-04-09 DST ilan already assumes a +2 base "
                  "(src_wishnitzer2010). TV no. 2186 (29 May 1915) time-ball citation confirmed via Karagedikli 2024 "
                  "(src_karagedikli2024).")

    # B. 1916 no-ops: disputed -> probable + enriched notes
    for at, tag in [('1916-04-30T22:00:00Z', 'spring'), ('1916-09-30T21:00:00Z', 'fall')]:
        r = rows[at]
        assert r['certainty'] == 'disputed', at
        r['certainty'] = 'probable'
        r['note'] += (" Definitive refutation (mop-up-44): Kiranlar (BOA-based) records the Ottoman government 'first "
                      "encountered clock-changing' on 10 Apr 1919; contemporary Ileri, 31 Oct 1921: the summer/winter split "
                      "'was seen in Turkey only after the armistice' -- no 1916 instrument exists. A direct TV Apr-Sep 1916 "
                      "scan was not performed; it would lift this to certain.")

    # C. hour-clause replacements (B findings)
    repl = [
        ('1920-10-31T20:00:00Z', '1920-10-31T21:00:00Z', 'certain', 'src_mop44_ileri_1920_end',
         "1920 DST end (seed's Oct 25 is Shanks-derived). BEO 349444 (Hariciye->Sadaret 17 Tesrinievvel 1336; "
         "Nafia->Sadaret 19 Tesrinievvel 1336); DH.I.UM 19-14/1-29 ek 2. Hour certain: Ileri, 31 Tesrinievvel 1336, p.1 "
         "('Kis Saati -- Bu Gece Nisfelleylde'): change at local midnight 31 Oct -> 1 Nov = 1920-10-31T21:00Z."),
        ('1921-10-31T20:00:00Z', '1921-10-31T21:00:00Z', 'certain', 'src_mop44_ileri_1921_end',
         "1921 DST end (seed's Oct 3 is Shanks-derived). BOA BEO 352180 (Hariciye->Sadaret 18 Tesrinievvel 1337); "
         "press 'Kis Saati', Ikdam, 31 Tesrinievvel 1337, p.4. Hour certain: Ileri, 31 Tesrinievvel 1337, p.1 "
         "('Bu Gece Saatlerimizi Bir Saat Geri Alacagiz'): local midnight = 1921-10-31T21:00Z."),
        ('1922-03-14T21:00:00Z', '1922-03-14T22:00:00Z', 'certain', 'src_mop44_ileri_1922_start',
         "1922 DST start (seed's Mar 26 is Shanks-derived). BOA SD 2845/18 ek 1; 2847/29 ek 1; DH.I.UM 19-20/1-20 ek 2. "
         "TV notice 13 Mart 1338, no. 4413, p.3. Hour certain: Ileri, 14 Mart 1338, p.1 ('Yaz Saati Basliyor', 'bu gece "
         "yarisindan itibaren'): local midnight 14 -> 15 Mar = 1922-03-14T22:00Z. Rumi/Gregorian ambiguity RESOLVED "
         "(mop-up-44): TV no. 4409 masthead (Thursday 9 Mart 1338; 9 Mar 1922 was a Thursday) proves the dates are "
         "Gregorian day/month with Rumi year -- no 13-day lag (src_mop44_tv4409)."),
        ('1922-10-31T20:00:00Z', '1922-10-31T21:00:00Z', 'probable', 'src_mop30_kiranlar2006',
         "1922 DST end (seed's Oct 8 is Shanks-derived). BOA SD 2848/39 ek 1; 2847/2 ek 1. Night of 31 Oct -> 1 Nov; "
         "hour probable at local midnight by the direct 1920/1921 midnight precedent; no 1922 hour clause located."),
    ]
    for old_at, new_at, cert, src, note in repl:
        r = rows[old_at]
        r['at_utc'] = new_at
        r['certainty'] = cert
        r['source'] = src
        r['note'] = note

    # D. no-op note refreshes
    rows['1920-10-24T21:00:00Z']['note'] = (
        "No-op cancelling the seed's 1920-10-24T21:00Z fall row (Shanks date): still +3 at the seed instant; "
        "actual setback 1920-10-31T21:00Z (certain; Ileri midnight clause, src_mop44_ileri_1920_end).")
    rows['1921-10-02T21:00:00Z']['note'] = (
        "No-op cancelling the seed's 1921-10-02T21:00Z fall row (Shanks date); still +3 at the seed instant; "
        "actual setback 1921-10-31T21:00Z (certain; Ileri midnight clause, src_mop44_ileri_1921_end).")
    rows['1922-10-07T21:00:00Z']['note'] = (
        "No-op cancelling the seed's 1922-10-07T21:00Z fall row (Shanks date); still +3 at the seed instant; "
        "actual setback 1922-10-31T21:00Z (probable, midnight by 1920/21 precedent).")
    rows['1922-03-25T22:00:00Z']['note'] = (
        "No-op cancelling the seed's 1922-03-25T22:00Z spring row; already +3 since 1922-03-14T22:00Z (certain; "
        "Ileri midnight clause). Rumi/Gregorian resolved: 13 Mart 1338 = 13 Mar 1922 Gregorian (TV no. 4409 masthead "
        "weekday check; src_mop44_tv4409).")

    # sort check
    ats = [r['at_utc'] for r in c['overrides']]
    assert ats == sorted(ats), f"order broken in {key}"
    print(f"{key}: {len(c['overrides'])} rows, order OK")

assert len(cities) == before_count, f"CITY COUNT CHANGED: {before_count} -> {len(cities)}"

json.dump(reg, open(reg_path, 'w'), indent=1, ensure_ascii=False)
json.dump(cities, open(cities_path, 'w'), indent=1, ensure_ascii=False)
print("cities.json + registry.json written; city count", before_count, "unchanged")
