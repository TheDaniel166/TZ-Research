#!/usr/bin/env python3
"""Mop-up-82 encoder (2026-10-24): T7b Siberia act-text followups (m14 cluster).

Items (coordinator: hidden_files/mop82-summary.json + mop82-{A,B,C,D}-findings.json;
live-browser passes by parent for the JS-walled vedomosti.sfo.ru / akzs.ru):

  1  m14-novosibirsk-1993-vedomosti: VERIFIED-NO-CHANGE. Hour clause recovered
     verbatim via restatements: 23 May 1993 at 00:00 local (Vedomosti ZS NSO
     No.21, 22.05.1993, art. 20345) = seed 1993-05-22T16:00Z exactly (Novosibirsk
     was on +8 DST). Premise corrected: the move was +08->+07 (back), not
     +06->+07. vedomosti.sfo.ru is DNS-dead; current site connection-reset.
     No rows. Source registered lead-only.
  2  m14-altai-krai-1995-no35: ENCODED (new live-browser evidence). Bankfax
     26.05.1995: transfer "at midnight Moscow time 28 May", clocks back 1h.
     Moscow was +4 (summer) -> 1995-05-27T20:00Z. The seed's 16:00Z is tzdata
     2026e's date-only UNTIL ("1995 May 28" -> 00:00 wall default), not a
     researched hour (verified against system tzdata.zi). The 21:00Z candidate
     is Wikipedia-derived (IANA 2012 patch thread) -> not used. Res. No.35
     identity confirmed (03.03.1995, "O perevode Altaiskogo kraya v pyatyi
     chasovoi poyas") via follow-up Res. No.110 (29.05.1995); implementing act
     was the federal Interdepartmental Commission decision; No.35's own text
     unrecovered (akzs.ru/pravo.gov.ru unreachable) -> probable.
     3 cities x (no-op + correction), probable.
  3  m14-kulunda-slavgorod-1957: NOT ENCODED -- banked as lead. The
     western-Altai-+6-until-1957 claim rests on tertiary sources (Wikipedia
     lead-only; priroda.inc.ru, license unverifiable -> per CONTRIBUTING
     lead-only, do not ingest; tz-list/Kremlin-blog table). Primary (1956
     commission decision text + district appendix; 1947 Officer's Atlas map
     direct view) unviewed; encoding would require fabricating an anchor
     instant for the pre-1957 +6 period. Banked with primary targets.
  4  m14-okha-1945-step: HONEST NEGATIVE. No primary pins a Soviet +11 step on
     South Sakhalin in Aug 1945; tzdb's own europe file documents the
     1945-08-25 row as resting on Shanks & Pottenger (2003) ("contains many
     errors and cites no sources") with no Sakhalin-specific source comment.
     Chronologically implausible (civil administration from 1945-09-23).
     Row stays disputed; note strengthened.
"""
import json, os, sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, 'data/cities.json')
reg_p = os.path.join(DB, 'sources/registry.json')

cities = json.load(open(cities_p))
n_before = len(cities)
reg = json.load(open(reg_p))
n_reg_before = len(reg)

# ---------- 1. registry ----------
new_sources = [
    {
        "id": "src_mop82_bankfax_altai1995",
        "title": "Bankfax news report, 26.05.1995 18:00: mechanics of the Altai Krai 6th->5th belt transfer (midnight Moscow time 28 May, clocks back one hour)",
        "url": "https://www.bankfax.ru/news/112086/",
        "license": "facts-cited (news prose not reproduced; short operative phrase quoted)",
        "attribution": "Contemporary regional news report read via live browser, 2026-10-24. Facts extracted; no article text ingested.",
        "note": ("Mop-up-82 (m14-altai-krai-1995-no35), 2026-10-24. KEY FINDING: 'V nol chasov "
                 "moskovskogo vremeni 28 maya Altaisky krai perekhodit v novyi, pyatyi chasovoi poyas. "
                 "Zhiteli kraya perevedut strelki chasov na odin chas nazad.' Moscow was on summer time "
                 "(+4) on 28 May 1995 (Europe/Moscow seed rows 1995-03-25T23:00Z -> +4), so the instant is "
                 "1995-05-27T20:00Z. Also confirms the resolution identity via the adoption report "
                 "(bankfax.ru/news/110757/, 03.03.1995): AKZS Resolution No.35 of 03.03.1995 'O perevode "
                 "Altaiskogo kraya v pyatyi chasovoi poyas', adopted at the 2 Mar 1995 session; the "
                 "implementing decision was the federal Interdepartmental Commission on Time and Reference "
                 "Frequencies (per follow-up AKZS Res. No.110 of 29.05.1995, 'O khode vypolneniya "
                 "postanovleniya ... ot 03.03.95 g. N 35'). Res. No.35's own text unrecovered "
                 "(akzs.ru SAZD in testing, delegates to pravo.gov.ru; pravo.gov.ru connection-reset; "
                 "docs.cntd.ru/base.garant.ru DNS failures; old.akzs.ru disabled). The older 21:00Z "
                 "candidate (IANA 2012 '1995 May 28 4:00s') is Wikipedia-derived per the 2012 patch thread "
                 "and is not used."),
    },
    {
        "id": "src_mop82_nso_vedomosti_1993",
        "title": "Vedomosti of the Legislative Assembly of Novosibirsk Oblast, No.21 (22.05.1993), article id 20345 -- hour clause via worldtimezone.com Russia time-change chronology (verbatim row quoting the Vedomosti)",
        "url": "https://www.worldtimezone.com/dst_news/dst_news_russia-history.html",
        "license": "lead-only (copyrighted compilation; facts not ingested as data)",
        "attribution": "worldtimezone.com chronology page read via live browser, 2026-10-24; quotes the Vedomosti publication. Used as research lead only per CONTRIBUTING.md.",
        "note": ("Mop-up-82 (m14-novosibirsk-1993-vedomosti), 2026-10-24. VERIFIED-NO-CHANGE: the verbatim "
                 "row '23.05.1993 NOVOSIBIRSKAYA OBLAST PEREVODITSYA IZ SHESTOGO CHASOVOGO POYASA V PYATYI "
                 "23 MAYA V 00 CHASOV 00 MINUT, VEDOMOSTI ZAKONODATELNOGO SOBRANIYA NOVOSIBIRSKOI OBLASTI, "
                 "(No. 21, 22.05.1993)' confirms the seed instant 1993-05-22T16:00Z exactly (Novosibirsk was "
                 "on +8 DST in May 1993, so 23 May 00:00 local = 22 May 16:00Z). Closes the tzdata provenance "
                 "gap ('Shanks & P.'). Corrects the assignment premise: the move was +08->+07 (clocks BACK), "
                 "not +06->+07. The Vedomosti article itself is unreachable (vedomosti.sfo.ru DNS-dead; "
                 "xn--b1aecnthebc1acj.xn--p1ai connection-reset on all routes); act number/issuing body "
                 "still unrecovered -- banked lead: Wayback 2016-03-15 snapshot of article 20345."),
    },
]
for s in new_sources:
    assert s["id"] not in reg, 'dup source ' + s["id"]
    reg[s["id"]] = s

# ---------- 2. Altai 1995: no-op + correction on the 3 Asia/Barnaul cities ----------
noop_note = (
    "[Mop-up-82 (m14-altai-krai-1995-no35), 2026-10-24] Cancels the seed instant "
    "1995-05-27T16:00:00Z: tzdata 2026e's Asia/Barnaul UNTIL for this change is date-only "
    "('1995 May 28'), which zic resolves to 00:00 wall time (=16:00Z at the +8 then in effect) "
    "-- a compiler default, not a researched hour (verified against the rearguard tzdata.zi). "
    "Contemporary press (Bankfax 26.05.1995, src_mop82_bankfax_altai1995) reports the move at "
    "midnight Moscow time on 28 May; see the correction row at 20:00Z. The older 21:00Z candidate "
    "(IANA 2012 '1995 May 28 4:00s') is Wikipedia-derived and is not used."
)
corr_note = (
    "[Mop-up-82 (m14-altai-krai-1995-no35), 2026-10-24] Altai Krai 6th->5th belt move. Bankfax "
    "26.05.1995: 'V nol chasov moskovskogo vremeni 28 maya Altaisky krai perekhodit v novyi, pyatyi "
    "chasovoi poyas. Zhiteli kraya perevedut strelki chasov na odin chas nazad.' Moscow was on summer "
    "time (+4) on 28 May 1995 (Europe/Moscow seed: 1995-03-25T23:00Z 10800->14400), so 00:00 MSK = "
    "1995-05-27T20:00Z. Resolution identity: AKZS Resolution No.35 of 03.03.1995 'O perevode Altaiskogo "
    "kraya v pyatyi chasovoi poyas' (adopted 2 Mar 1995 session; confirmed via follow-up AKZS Res. No.110 "
    "of 29.05.1995 'O khode vypolneniya postanovleniya ... ot 03.03.95 g. N 35'); the implementing "
    "decision was the federal Interdepartmental Commission on Time and Reference Frequencies. Res. "
    "No.35's own text is unrecovered (akzs.ru/pravo.gov.ru unreachable), so certainty is probable, "
    "not certain."
)
row_noop = {
    "at_utc": "1995-05-27T16:00:00Z", "offset_before_s": 28800, "offset_after_s": 28800,
    "abbr_before": "+08", "abbr_after": "+08", "kind": "decree",
    "source": "src_mop82_bankfax_altai1995", "certainty": "probable", "note": noop_note,
}
row_corr = {
    "at_utc": "1995-05-27T20:00:00Z", "offset_before_s": 28800, "offset_after_s": 25200,
    "abbr_before": "+08", "abbr_after": "+07", "kind": "decree",
    "source": "src_mop82_bankfax_altai1995", "certainty": "probable", "note": corr_note,
}

def add_row(city_key, row):
    e = cities[city_key]
    assert row['at_utc'] not in [r['at_utc'] for r in e['overrides']], 'dup instant ' + city_key
    e['overrides'].append(dict(row))
    e['overrides'].sort(key=lambda r: r['at_utc'])
    at = [r['at_utc'] for r in e['overrides']]
    assert at == sorted(at) and len(set(at)) == len(at), 'chain break ' + city_key

for k in ['barnaul-ru', 'biysk-ru', 'rubtsovsk-ru']:
    e = cities[k]
    assert e['default_zone'] == 'Asia/Barnaul', 'unexpected zone ' + k
    assert not [r for r in e['overrides'] if r['at_utc'].startswith('1995')], 'unexpected 1995 row in ' + k
    add_row(k, row_noop)
    add_row(k, row_corr)
print('altai 1995: 3 cities x (no-op + correction)')

# ---------- 3. Okha 1945: strengthen the disputed row's note ----------
okha = cities['okha-ru']
targets = [r for r in okha['overrides'] if r['at_utc'] == '1945-08-24T15:00:00Z']
assert len(targets) == 1, 'expected one 1945 okha row, got %d' % len(targets)
targets[0]['note'] = targets[0].get('note', '') + (
    " [Mop-up-82 (m14-okha-1945-step), 2026-10-24] Falsification strengthened: tzdb's own europe file "
    "(public domain) documents that the 1945-08-25 Asia/Sakhalin +9->+11 row rests on Shanks & Pottenger, "
    "The International Atlas (6th ed., 2003) -- 'Unfortunately this book contains many errors and cites no "
    "sources' -- with NO Sakhalin-specific source comment anywhere in the file. The premise is "
    "chronologically implausible: the Civil Administration of South Sakhalin was created 1945-09-23 "
    "(Soviet military commandants only from 1945-08-27), and no RU/EN/JA source attests any Soviet "
    "clock-change order in Aug 1945 (web/istmat/militera/cyberleninka negative; RSL/NEB newspaper scans "
    "and the GASO catalog unrecovered). Row stays disputed."
)
print('okha 1945: note strengthened')

# ---------- 4. item 3 banked (no encoding) ----------
print('kulunda/slavgorod 1957: NOT encoded -- banked as lead (see changelog)')

# ---------- write ----------
assert len(cities) == n_before, 'CITY COUNT CHANGED -- abort'
assert len(reg) == n_reg_before + 2, 'registry count unexpected'
json.dump(cities, open(cities_p, 'w'), indent=1, ensure_ascii=False)
json.dump(reg, open(reg_p, 'w'), indent=1, ensure_ascii=False)
print('rows added: altai 1995 x6; notes: okha x1')
print('city keys unchanged:', len(cities) == n_before)

sys.path.insert(0, os.path.join(DB, 'tools'))
from compile_tzdata import regenerate_attributions
regenerate_attributions(DB)
print('ATTRIBUTIONS.md regenerated')

import subprocess
r = subprocess.run([sys.executable, os.path.join(DB, 'tools/validate.py')],
                   capture_output=True, text=True, cwd=DB)
print(r.stdout[-600:])
if r.returncode != 0:
    print(r.stderr[-600:]); sys.exit(r.returncode)
print('validate exit', r.returncode)
