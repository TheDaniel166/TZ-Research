"""Mop-up-81 encoder (2026-10-23): Pacific mandate-era instrument recovery.

Items:
  A  t10c-5  German-era Marshall Islands 1885-1914: NO instrument (Kolisch 1896
                 corpus negative) -- keep rows estimated, strengthen notes.
  B1 t10c-6  1919 Rin-nan-bo Horei No.1: primary text not recovered; instrument
                 date (1919-01-06) / effective date (1919-02-01) corroborated by
                 an independent secondary (Nanyo Gunto Nenpyo 1943). No rows.
  B2 t10c-6  1941 Nan'yo-cho Announcement No.11: RECOVERED verbatim (1941-03-10;
                 mandate-wide 135E +09:00 from 1941-04-01, date only, no hour;
                 abolishes No.38 of 1937). 6 provenance restatements.
  C  t10b-12 follow-up: Bougainville Standard Time Act 2014 (Act No.8) read
                 verbatim via live browser; seed instant CONFIRMED exactly.
                 2 provenance restatements (arawa-pg, buka-pg).
  D  t10b-19 follow-up: exhaustive Trove Commonwealth-Gazette search found NO
                 1950/1951 Norfolk notice, but recovered Standard Time Ordinance
                 1934 (No.11 of 1934) prescribing +11:30 already. Reframes the
                 1951 row as de facto adoption (no-op).
Findings: hidden_files/mop81-A-findings.json, mop81-B-findings.json, mop81-summary.json
"""
import json, os, sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, 'data/cities.json')
reg_p = os.path.join(DB, 'sources/registry.json')

cities = json.load(open(cities_p))
n_before = len(cities)
reg = json.load(open(reg_p))

# ---------- 1. registry ----------
new_sources = [
  {
    "id": "src_mop81_nanyo1941_ann11_primary",
    "title": "\u300e\u73fe\u884c\u6cd5\u4ee4\u8f2f\u89a7 \u662d\u548c17\u5e742\u6708\u73fe\u5728\u300f\uff08\u5185\u95a3\u5b98\u623f\u8a18\u9332\u8ab2\u7de8\u3001\u5e1d\u56fd\u5730\u65b9\u884c\u653f\u5b66\u4f1a\u30011942\uff09\u6240\u53ce\u300c\u662d\u548c\u5341\u516d\u5e74\u5357\u6d0b\u5ef3\u544a\u793a\u7b2c\u5341\u4e00\u865f\u300d\u5168\u6587\u8ee2\u8f09 \u2014 Nan'yo-cho Announcement No. 11 (issued 1941-03-10): mandate-wide unification to \u5357\u6d0b\u7fa4\u5cf6\u6a19\u6e96\u6642 (+09:00, 135\u00b0E), effective 1941-04-01 (date only, no hour); abolishes Announcement No. 38 of 1937. NDL Digital pid 1449984 / NDL Lab id 1449984, section 1072.",
    "url": "https://lab.ndl.go.jp/dl/api/book/search?searchfield=contentonly&keyword=%E5%8D%97%E6%B4%8B%E5%BB%B3%E5%91%8A%E7%A4%BA%E7%AC%AC%E5%8D%81%E4%B8%80%E8%99%9F",
    "license": "public-domain",
    "attribution": "Operative text recovered via NDL Lab Next Digital Library full-text API (auto-OCR, uncorrected; two overlapping fragments agree; NOT visually verified against page images). Edict text public domain per Japan Copyright Act Art. 13; 1942 compilation in the NDL Lab PD corpus.",
    "note": "Mop-up-81 (t10c-6 B2), 2026-10-23. RECOVERED. Operative substance: issued 1941-03-10; 'the time of the 135\u00b0E meridian is fixed as the standard time observed in the South Seas Islands', to take effect from 1941-04-01; 'Announcement No. 38 of 1937 is hereby abolished'. Effective DATE only \u2014 no hour stated; the db instant 1941-03-31T14:00Z (midnight 04-01 at pre-change +10) stays a convention inference, not certain. Gazette-level check (Nan'yo-cho Gazette vol. 22 / LoC MOJ-5017-2) banked to lift the OCR caveat."
  },
  {
    "id": "src_mop81_nanyo_nenpyo_1943",
    "title": "\u300e\u5357\u6d0b\u7fa4\u5cf6\u5e74\u8868\u300f\uff08\u5357\u6d0b\u7d4c\u6e08\u7814\u7a76\u6240\u51fa\u7248\u90e8\u30011943\uff09\u2014 corroborates 1919-01-06 instrument date and 1919-02-01 effective date for the \u81e8\u6642\u5357\u6d0b\u7fa4\u5cf6\u9632\u5099\u968a\u6a19\u6e96\u6642 (independent of the suikawiki/tz-list chain); also corroborates 1933-12-28/1934-01-01 and 1937-11-16/1938-01-01 standard-time instruments. NDL Lab id 1095648.",
    "url": "https://lab.ndl.go.jp/dl/api/book/fulltext-json/1095648",
    "license": "public-domain",
    "attribution": "Entries read from NDL Lab per-page OCR JSON (auto-OCR, uncorrected). 1943 publication in the NDL Lab PD corpus. Secondary \u2014 corroboration only, not data.",
    "note": "Mop-up-81 (t10c-6 B1), 2026-10-23. STRENGTHENED (not recovered): instrument existence/date/effect of the 1919 Rin-nan-bo Horei No. 1 graduate to probable via this independent secondary; the three-zone scheme itself stays single-chain (suikawiki/tz-list). Primary text routes banked: JACAR \u6d77\u8ecd\u516c\u5831 C1207 (live browser needed for search); HathiTrust \u5b98\u5831 1919-03 item mdp.39015081964242 (page-turner 403 on text fetch)."
  },
  {
    "id": "src_mop81_kolisch_1896",
    "title": "Otto Kolisch, 'Die Kolonialgesetzgebung des deutschen Reichs mit dem Gesetze ueber die Konsulargerichtsbarkeit' (Hannover: Helwing, 1896) \u2014 full table of contents, section XIII (Marshall Islands Schutzgebiet instruments), DSDK (SuUB Bremen)",
    "url": "https://brema.suub.uni-bremen.de/dsdk/content/structure/2048176",
    "license": "public-domain",
    "attribution": "SuUB Bremen DSDK, Public Domain Mark 1.0. German statutes/decrees PD per UrhG s.5(1); the 1896 compilation additionally PD by age.",
    "note": "Mop-up-81 (t10c-5), 2026-10-23. PRIMARY-SOURCE NEGATIVE: section XIII enumerates the complete known corpus of Marshall Islands Schutzgebiet instruments (31 numbered items, 1886-1895): administration, customs/tax, harbor/shipping, police, weapons, quarantine, coconut planting, native-flag ordinance \u2014 NONE concerns time, meridians, Normalzeit, or Zeitbestimmung. Whole-volume TOC search for 'Normalzeit'/'Zeitbestimmung'/'Greenwich': zero hits. Coverage bounded to mid-1896 (latest instrument: 7 July 1896). Combined with banked evidence (Jaluit wireless on 170E-meridian time until 1915-02-09; the 1919 Japanese ordinance cites no German predecessor), the German administration kept local-meridian practice: no German standard-time instrument exists for the Marshalls."
  },
  {
    "id": "src_mop81_abg_act8_2014",
    "title": "Bougainville Standard Time Act 2014 (Act No. 8 of 2014), Autonomous Region of Bougainville \u2014 PDF via the ABG legislation index (Acts Passed 2014)",
    "url": "https://abg.gov.pg/uploads/acts/Act_2014-8-Bougainvile_Standard_Time.compressed.pdf",
    "license": "public-domain",
    "attribution": "Autonomous Bougainville Government. Edict of government (statute), public domain. Read verbatim from the scanned PDF (no text layer) via live-browser visual reading, 2026-10-23.",
    "note": "Mop-up-81 (t10b-12 follow-up), 2026-10-23. RESOLVED: s.2 'This Act commences at 2:00am on 28 December 2014' (= 2014-12-27T16:00Z in the pre-change +10) \u2014 the seed instant is CONFIRMED EXACTLY, no correction. s.4: 'Standard time throughout the Autonomous Region of Bougainville is 11 hours in advance of Co-ordinated Universal Time.' Passed 11 Sep 2014; certified by Speaker Hon. Andrew Miriki 24 Sep 2014. s.7: the national Standard Time Act (Ch.7) does not apply in the Autonomous Region."
  },
  {
    "id": "src_mop81_ni_ord1934",
    "title": "Commonwealth of Australia Gazette No. 64, 27 September 1934, p. 1640 \u2014 Standard Time Ordinance 1934 (No. 11 of 1934), Territory of Norfolk Island (dated 20 Sep 1934; verbatim operative clause read on Trove)",
    "url": "https://trove.nla.gov.au/newspaper/article/232622022",
    "license": "public-domain",
    "attribution": "Commonwealth of Australia (government edict), public domain. Read verbatim via live browser on the National Library of Australia's Trove Gazette archive, 2026-10-23.",
    "note": "Mop-up-81 (t10b-19 follow-up), 2026-10-23. KEY FINDING: s.2(1) \u2014 'The mean time of the meridian of longitude of one hundred and seventy-two degrees thirty minutes east of Greenwich in England, being eleven and a half hours in advance of Greenwich mean time, shall be the standard time throughout Norfolk Island.' Made under the Norfolk Island Act 1913; dated 20 Sep 1934; signed Isaac A. Isaacs, Governor-General. +11:30 was LEGAL standard time from 1934 \u2014 reframes the db's 1951 story (the 1951-01-01 +11:12->+11:30 compilation-consensus instant is now understood as de facto practice catching up with law). Exhaustive live-browser search of the Commonwealth Gazette 1950-51 (both annual indexes + full-text queries) found NO 1950/1951 standard-time notice for Norfolk Island."
  },
]
for s in new_sources:
    assert s['id'] not in reg, 'registry id collision: ' + s['id']
    reg[s['id']] = s

# ---------- 2. 1941 restatements (6 cities, seed-identical values) ----------
note_1941 = ("[Mop-up-81 (t10c-6 B2), 2026-10-23] Restates the seed row at the identical instant with "
  "PRIMARY-SOURCE provenance (was src_iana_2026e): Nan'yo-cho Announcement No. 11, issued 1941-03-10, "
  "recovered verbatim via the contemporary official compilation Genko Horei Shuran Showa-17-2-genzai (1942), "
  "NDL pid 1449984 sec. 1072, via the NDL Lab Next Digital Library full-text API (auto-OCR, two overlapping "
  "fragments agree \u2014 NOT visually verified against page images; gazette-level check banked). Operative "
  "substance: mandate-wide standard time = the time of the 135E meridian (+09:00), effective 1941-04-01 "
  "(DATE ONLY, no hour stated); abolishes Nan'yo-cho Announcement No. 38 of 1937. Instant kept at the db's "
  "midnight-at-old-offset convention (1941-04-01 00:00 at pre-change +10 = 1941-03-31T14:00Z); the "
  "midnight-at-new-+9 reading would be 1941-03-31T15:00Z. NOT promoted to certain: the text states no hour. "
  "Findings: hidden_files/mop81-B-findings.json.")
row_1941 = {
  "at_utc": "1941-03-31T14:00:00Z", "offset_before_s": 36000, "offset_after_s": 32400,
  "abbr_before": "+10", "abbr_after": "+09", "kind": "decree",
  "source": "src_mop81_nanyo1941_ann11_primary", "certainty": "probable", "note": note_1941,
}
cities_1941 = ['majuro-mh', 'ebeye-mh', 'jaluit-mh', 'weno-fm', 'kolonia-fm', 'tofol-fm']

# ---------- 3. Bougainville 2014 restatements (2 cities) ----------
note_2014 = ("[Mop-up-81 (t10b-12 follow-up), 2026-10-23] Restates the seed row at the identical instant with "
  "PRIMARY-SOURCE provenance (was src_iana_2026e): Bougainville Standard Time Act 2014 (Act No. 8 of 2014), "
  "read VERBATIM from the ABG legislation-index PDF (scanned, no text layer; read visually via live browser). "
  "s.2: 'This Act commences at 2:00am on 28 December 2014' (= 2014-12-27T16:00Z in the pre-change +10); s.4: "
  "'Standard time throughout the Autonomous Region of Bougainville is 11 hours in advance of Co-ordinated "
  "Universal Time.' Seed instant CONFIRMED exactly; no correction. Passed 11 Sep 2014; certified 24 Sep 2014.")
row_2014 = {
  "at_utc": "2014-12-27T16:00:00Z", "offset_before_s": 36000, "offset_after_s": 39600,
  "abbr_before": "+10", "abbr_after": "+11", "kind": "decree",
  "source": "src_mop81_abg_act8_2014", "certainty": "certain", "note": note_2014,
}
cities_2014 = ['arawa-pg', 'buka-pg']

def add_row(city_key, row):
    e = cities[city_key]
    assert row['at_utc'] not in [r['at_utc'] for r in e['overrides']], 'dup instant ' + city_key + ' ' + row['at_utc']
    e['overrides'].append(dict(row))
    e['overrides'].sort(key=lambda r: r['at_utc'])
    # chain check: strictly increasing instants
    at = [r['at_utc'] for r in e['overrides']]
    assert at == sorted(at) and len(set(at)) == len(at), 'chain break ' + city_key

for k in cities_1941:
    add_row(k, row_1941)
for k in cities_2014:
    add_row(k, row_2014)

# ---------- 4. Norfolk 1934 row + 1951 row conversion ----------
ni = cities['norfolk-island-au']
rows = ni['overrides']
assert len(rows) == 1 and rows[0]['at_utc'] == '1950-12-31T12:48:00Z', 'unexpected norfolk state'
r1934 = {
  "at_utc": "1934-09-26T12:48:00Z", "offset_before_s": 40320, "offset_after_s": 41400,
  "abbr_before": "+1112", "abbr_after": "+1130", "kind": "decree",
  "source": "src_mop81_ni_ord1934", "certainty": "probable",
  "note": ("[Mop-up-81 (t10b-19 follow-up), 2026-10-23] NEW: Standard Time Ordinance 1934 (No. 11 of 1934), "
    "Territory of Norfolk Island, made under the Norfolk Island Act 1913, dated 20 Sep 1934, gazetted "
    "Commonwealth of Australia Gazette No. 64, 27 Sep 1934, p. 1640 (read verbatim on Trove). s.2(1): "
    "'The mean time of the meridian of longitude of one hundred and seventy-two degrees thirty minutes east "
    "of Greenwich in England, being eleven and a half hours in advance of Greenwich mean time, shall be the "
    "standard time throughout Norfolk Island.' Signed Isaac A. Isaacs, Governor-General. REFRAMES the db's "
    "1951 story: +11:30 was LEGAL standard time from 1934; the 1951-01-01 +11:12->+11:30 compilation-consensus "
    "instant is now understood as de facto practice catching up with law (see the 1951 no-op row). Instant = "
    "local midnight on the Gazette-notification date (1934-09-27 00:00 at +11:12 = 1934-09-26T12:48Z); the "
    "ordinance states no hour, hence probable not certain."),
}
r1951 = rows[0]
r1951['offset_before_s'] = 41400
r1951['offset_after_s'] = 41400
r1951['abbr_before'] = "+1130"
r1951['abbr_after'] = "+1130"
r1951['kind'] = "admin"
r1951['note'] = ("[Mop-up-81 (t10b-19 follow-up), 2026-10-23] CONVERTED to no-op (was +11:12->+11:30, estimated): "
  "an exhaustive live-browser search of the Commonwealth of Australia Gazette on Trove found NO 1950/1951 "
  "standard-time notice for Norfolk Island (both 1950 and 1951 annual indexes enumerated in full; "
  "Commonwealth-Gazette-filtered full-text queries for 'standard time'/'mean time'/'eleven and a half hours' "
  "1950-1959 all negative \u2014 the only 'Standard Time Ordinance 1951' hit is Territory of Papua and New "
  "Guinea). Since the 1934 Ordinance had already made +11:30 the legal standard time (see 1934 row), there "
  "was no legal change left to make: the 1951-01-01 date on which three independent compilations agree is now "
  "understood as DE FACTO adoption \u2014 island practice finally moving from +11:12 to the long-prescribed "
  "+11:30. Instant kept at the modeled local midnight. The 2015 Ordinance Explanatory Statement still brackets: "
  "pre-2015 standard was UTC+11.5.")
ni['overrides'] = [r1934, r1951]

# ---------- 5. Kolisch note appends on Marshalls 1900 rows ----------
kolisch_note = (" [Mop-up-81 (t10c-5)] Kolisch 'Die Kolonialgesetzgebung des deutschen Reichs' (1896), "
  "sec. XIII: the complete known Marshall Islands Schutzgebiet ordinance corpus 1886-1895 (31 instruments) "
  "contains NO time/Normalzeit ordinance (whole-volume TOC search for Normalzeit/Zeitbestimmung/Greenwich: "
  "zero hits); the 1919 Japanese standard-time ordinance cites no German predecessor. The 1900/1901 instant "
  "remains Shanks's blanket placeholder, not a German enactment (plausibly a backward projection of the later "
  "Japanese 165E meridian). Row kept estimated.")
for k in ['jaluit-mh', 'majuro-mh', 'ebeye-mh']:
    e = cities[k]
    target = [r for r in e['overrides'] if r['at_utc'].startswith('1900-12-31')]
    assert len(target) == 1, 'expected one 1900 row in ' + k
    target[0]['note'] = target[0].get('note', '') + kolisch_note

# ---------- write ----------
assert len(cities) == n_before, 'CITY COUNT CHANGED \u2014 abort'
json.dump(cities, open(cities_p, 'w'), indent=1, ensure_ascii=False)
json.dump(reg, open(reg_p, 'w'), indent=1, ensure_ascii=False)
print('rows added: 1941 x6, 2014 x2, norfolk 1934 x1, norfolk 1951 converted, kolisch notes x3')
print('city keys unchanged:', len(cities) == n_before)

sys.path.insert(0, os.path.join(DB, 'tools'))
from compile_tzdata import regenerate_attributions
regenerate_attributions(DB)
print('ATTRIBUTIONS.md regenerated')

import subprocess
r = subprocess.run([sys.executable, os.path.join(DB, 'tools/validate.py')],
                   capture_output=True, text=True, cwd=DB)
print(r.stdout[-800:])
if r.returncode != 0:
    print(r.stderr[-800:]); sys.exit(r.returncode)
print('validate exit', r.returncode)
