"""Mop-up-183 encoder (2026-11-05): t9b-m4 Spanish protectorate.

Three text passes (A/B/C), all primary/PD/facts-only. No live-browser
leg this run (BVPH deliberately NOT visited: 429 backoff, retry after
days; last 429 was 05:14 AM EST 2026-11-05).

HEADLINE -- 1937/1938 NATIONALIST DST PAIRS RESOLVED (Pass A): both
BOE texts read in full and re-verified firsthand by the parent from
the BOE PDFs this run.
- Orden de la Presidencia de la Junta Tecnica del Estado, Burgos
  17 May 1937 (BOE num. 210, 18 May 1937, p. 1490), art. 1: advance
  Sat 22 May at 23:00; art. 2: restore normal time Sat 2 Oct (no
  clock hour stated). Parent firsthand read: "El sabado del corriente
  mes de mayo, a las veintitres horas, sera adelantada la legal en
  sesenta minutos" / "El sabado 2 de octubre proximo se restablecera
  la hora normal", signed Fidel Davila.
- Decreto de la Vicepresidencia del Gobierno, Burgos 19 Mar 1938
  (BOE num. 516, 21 Mar 1938, pp. 6353-6354), art. 1: advance Sat
  26 Mar at 23:00; art. 2: restore normal time Sat 1 Oct (no clock
  hour stated). Parent firsthand read of the sumario + arts. 1-2.
Fallback hour rests on the 1918-1938 25:00 Saturday convention
(corroborated by the 1919 RO operative text read in mop-up-182),
so the fall instants are 1937-10-03T00:00Z and 1938-10-02T00:00Z.
ENCODED: 8 rows (4 instants x las-palmas-es + santa-cruz-de-
tenerife-es), probable, kind dst/standard matching the 1939 pair
(mop-up-182). The Canary mirror inference: both orders advance
'la hora legal' with no territorial exception; the Canaries were
Nationalist-held from Jul 1936 and one hour behind the peninsula
since RD 11 Feb 1922, so the Canary change lands at the same UTC
instant. No direct Canarian receipt located (El Dia 15-16 Apr 1939
honest negative; BOP 1939 archives not online) -- rows stay
probable. Republican context is lead-only (1937 advance 16 Jun;
1938 double summer time) and NOT encoded: the Nationalist pair is
not whole-Spain.
No new registry sources: both BOE instruments were already
registered (src_es_boe_1937_orden_17mayo,
src_es_boe_1938_dec_19marzo).

PASS B (Ifni bulletins): 0 rows. Terminology correction verified
from Jable's own title list: Jable's 'A.O.E.' is the weekly
NEWSPAPER (A.O.E. Semanario Grafico / Revista Ilustrada), not the
official gazette -- no Boletin Oficial del AOE title exists in
Jable, so mop-up-182's zero 'Ifni' hits were in the newspaper
corpus and say nothing about the gazette. BNE Digital title search
blocked, not answered (static landing only; no URL search pattern)
-- live-browser leg LIVE-B1 banked. No call number in BNE/AECID/
PARES catalogs. Sharpest next step: the Ifni twin of Decreto
2604/1961 (Sahara) in BOE num. 307, 25 Dec 1961 (LIVE-B6). Ifni
stays out of the database. Registry note appended to
src_mop181_jable_aoe_weekly recording the Jable title-list
verification.

PASS C (Ceuta 1918-19 + Tetouan 1956): 0 rows. Ceuta still
UNDECIDED: the historical Diario de Cadiz (1867-1998) is NOT in
BNE Hemeroteca Digital at all (full 10,584-line title list fetched)
-- route closed, not just blocked; El Telegrama del Rif has no
digitised copy (physical holdings only). Best route now:
Diputacion de Cadiz Archivo Digital, BOP Cadiz (live-browser leg
LIVE-C1). Scope fact (Gamez Mejias, secondary): the 1900 legal-
time decree applied only to peninsula + Balearics, not African
possessions -- the 1918 RD's territorial scope still needs reading
from the Gaceta text. Tetouan 1956 still open: CRL Digital
Collections' earliest indexed bilingual Bulletin officiel issue is
No 2381 (13-6-58); 1956 issues not indexed (index negative, not
proof of absence); FOG detail pages still unreachable by text
fetch. The 1956-07-01 estimated reversion row stays estimated.

See hidden_files/mop183-A/B/C-findings.json, mop183-summary.json.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, "data/cities.json")
zones_p = os.path.join(DB, "data/zones.json")
reg_p = os.path.join(DB, "sources/registry.json")

cities = json.load(open(cities_p))
zones = json.load(open(zones_p))
reg = json.load(open(reg_p))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
assert n_keys_before == 811 and n_cities_before == 810, (n_keys_before, n_cities_before)
assert n_reg_before == 1608, n_reg_before
assert "src_iana_2026e" in reg

# Seed sanity: Atlantic/Canary has NO 1937/1938 rows (flat -01 from
# 1922-03-01 to the spurious 1946-09-30 row, which mop-up-181
# cancels with a no-op). The 1939/1940 overrides already encoded
# chain from the same flat base.
can_zone = zones["Atlantic/Canary"]["transitions"]
assert [t for t in can_zone if t["at_utc"].startswith("193")] == [], can_zone

ROWS = [
    ("1937-05-22T23:00:00Z", -3600, 0, "-01", "WET", "dst",
     "src_es_boe_1937_orden_17mayo",
     "Canary mirror of the Nationalist 1937 spring advance: Orden de la "
     "Presidencia de la Junta Tecnica del Estado de 17 de mayo de 1937 "
     "(BOE num. 210, 18 May 1937, p. 1490), art. 1 -- 'El sabado del "
     "corriente mes de mayo, a las veintitres horas, sera adelantada la "
     "legal en sesenta minutos' (Sat 22 May 1937, verified weekday). The "
     "order advances 'la hora legal' with no territorial exception; the "
     "Canaries were Nationalist-held from Jul 1936 and one hour behind "
     "the peninsula since RD 11 Feb 1922, so the Canary change is 22:00 "
     "-> 23:00 local (-01 -> WET) at the same UTC instant as the "
     "peninsular advance 1937-05-22T23:00Z. Probable: no direct Canarian "
     "press/bulletin receipt located for 1937/1938 (open item). The "
     "Republican zone did NOT follow this date (advanced 16 Jun 1937 "
     "per Planesas/Gamez Mejias, lead-only) -- the Nationalist pair is "
     "not whole-Spain."),
    ("1937-10-03T00:00:00Z", 0, -3600, "WET", "-01", "standard",
     "src_es_boe_1937_orden_17mayo",
     "Canary mirror of the 1937 fall-back: same Orden, art. 2 (Sat 2 Oct "
     "1937, restore normal time; no clock hour stated -- hour by the "
     "1918-1938 25:00 Saturday convention, corroborated by the 1919 RO "
     "operative text read in mop-up-182: the fall day 'sera de "
     "veinticinco horas'). Peninsular 25:00 Sat 2 Oct (+1) = 00:00Z Sun "
     "3 Oct; Canary 01:00 (WET) -> 00:00 (-01). Probable (same basis as "
     "the spring row)."),
    ("1938-03-26T23:00:00Z", -3600, 0, "-01", "WET", "dst",
     "src_es_boe_1938_dec_19marzo",
     "Canary mirror of the Nationalist 1938 spring advance: Decreto de "
     "la Vicepresidencia del Gobierno de 19 de marzo de 1938 (BOE num. "
     "516, 21 Mar 1938, pp. 6353-6354), art. 1 -- 'El sabado, veintiseis "
     "de marzo, a las veintitres horas, sera adelantada la legal en "
     "sesenta minutos.' Same mirror basis as 1937 (no territorial "
     "exception; Canaries Nationalist-held; one hour behind since RD 11 "
     "Feb 1922): Canary 22:00 -> 23:00 local (-01 -> WET) at "
     "1938-03-26T23:00Z. Probable: no direct Canarian receipt located. "
     "The Republican zone advanced 2 Apr 1938 and added a second hour "
     "30 Apr 1938 (lead-only) -- not encoded here."),
    ("1938-10-02T00:00:00Z", 0, -3600, "WET", "-01", "standard",
     "src_es_boe_1938_dec_19marzo",
     "Canary mirror of the 1938 fall-back: same Decreto, art. 2 (Sat 1 "
     "Oct 1938, restore normal time; no clock hour stated -- hour by the "
     "1918-1938 25:00 Saturday convention). Peninsular 25:00 Sat 1 Oct "
     "(+1) = 00:00Z Sun 2 Oct; Canary 01:00 (WET) -> 00:00 (-01). "
     "Probable (same basis as the spring row)."),
]

for key in ("las-palmas-es", "santa-cruz-de-tenerife-es"):
    city = cities[key]
    assert city["overrides"][0]["at_utc"] == "-9999-01-01T00:00:00Z"
    for at, *_ in ROWS:
        assert not [o for o in city["overrides"] if o["at_utc"] == at], (key, at)
    for at, ob, oa, ab, aa, kind, src, note in ROWS:
        assert src in reg, src
        city["overrides"].append({
            "at_utc": at, "offset_before_s": ob, "offset_after_s": oa,
            "abbr_before": ab, "abbr_after": aa, "kind": kind,
            "source": src, "certainty": "probable", "note": note,
        })
    city["overrides"].sort(key=lambda o: o["at_utc"])
    ats = [o["at_utc"] for o in city["overrides"]]
    assert ats == sorted(ats), key
    assert len(set(ats)) == len(ats), key
    # Chain continuity vs the flat -01 seed base: offsets must walk
    # -3600 -> 0 -> -3600 -> 0 -> -3600 across the four new rows and
    # into the existing 1939-04-15 spring row (-3600 -> 0).
    seq = [(o["at_utc"], o["offset_before_s"], o["offset_after_s"])
           for o in city["overrides"]
           if "1937" in o["at_utc"] or "1938" in o["at_utc"]
           or o["at_utc"] == "1939-04-15T23:00:00Z"]
    assert seq == [
        ("1937-05-22T23:00:00Z", -3600, 0),
        ("1937-10-03T00:00:00Z", 0, -3600),
        ("1938-03-26T23:00:00Z", -3600, 0),
        ("1938-10-02T00:00:00Z", 0, -3600),
        ("1939-04-15T23:00:00Z", -3600, 0),
    ], (key, seq)

# ---- Pass B terminology correction: record on the registry ----
ADDENDUM = (
    " Mop-up-183 verification (Pass B, from Jable's own title list): "
    "no Boletin Oficial del AOE title exists in Jable at all -- the "
    "'A.O.E.' title held there is only this weekly newspaper, so "
    "earlier zero 'Ifni' hits in Jable searched the newspaper corpus, "
    "never the gazette. The gazette (full title: Boletin Oficial del "
    "Gobierno General del Africa Occidental Espanola) remains unread "
    "anywhere online; sharpest next step is the Ifni twin of Decreto "
    "2604/1961 in BOE num. 307, 25 Dec 1961.")
note = reg["src_mop181_jable_aoe_weekly"]["note"]
assert "Mop-up-183 verification" not in note
reg["src_mop181_jable_aoe_weekly"]["note"] = note + ADDENDUM

json.dump(cities, open(cities_p, "w"), indent=1, ensure_ascii=False)
json.dump(reg, open(reg_p, "w"), indent=1, ensure_ascii=False)

n_keys_after = len(cities)
assert n_keys_after == n_keys_before, (n_keys_before, n_keys_after)
assert len(reg) == n_reg_before, (n_reg_before, len(reg))
print("mop183 encode OK: 8 rows added (4 instants x 2 Canary cities); "
      "cities %d -> %d; sources %d (0 new, 1 note appended)" % (
          n_keys_before, n_keys_after, n_reg_before))
