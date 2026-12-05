#!/usr/bin/env python3
"""Mop-up-74 encoder: m17 Latin America decree-text cluster (Argentina/Chile/Uruguay/Paraguay).

Findings: hidden_files/mop74-{A,B,C}-findings.json (valid JSON, verified by parent run).
12 items: 4 RESOLVED, 2 VERIFIED-NO-CHANGE, 6 HONEST NEGATIVE.
6 new registry sources; 15 row actions total:
  - mendoza-ar: 4 adds (1991 Shanks-date corrections, probable, Micro Semanario contemporary press)
  - san-luis-ar: 1 add + 1 replace + 1 add (winter-1991 -4 regime, probable)
  - santiago-cl / valparaiso-cl: 1918 pair restructured per Aviso 129/1918 operative date 1918-09-10
    (findings proposed delete+replace; encoder instead replaces 09-01 with a no-op and 09-10
    with the real transition -- deleting 09-01 would leave the seed's SMT->-04 row applying
    and break the chain at 09-10)
  - santiago-cl: 5 source-only mirror rows (certain; findings had before/after flipped on
    3 of them -- corrected here to match the zone row values: 1987-04-12, 1997-03-30 are
    -03->-04 fall-backs; 1973-09-30 is a -04->-03 advance)
No Uruguay/Paraguay rows (0 proposed).
"""
import json, os

DB = '/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db'
cities_p = DB + '/data/cities.json'
reg_p = DB + '/sources/registry.json'

d = json.load(open(cities_p))
cities = d.get('cities', d)
before_keys = len(cities)

def ovrs(key):
    return cities[key]['overrides']

def add_row(key, row):
    o = ovrs(key)
    assert all(r['at_utc'] != row['at_utc'] for r in o), f'{key}: dup instant {row["at_utc"]}'
    o.append(row)
    o.sort(key=lambda r: r['at_utc'])
    for i in range(1, len(o)):
        assert o[i]['at_utc'] > o[i-1]['at_utc'], f'{key}: order break at {o[i]["at_utc"]}'
    print(f'add {key}@{row["at_utc"]}')

def replace_row(key, at, row):
    o = ovrs(key)
    idx = [i for i, r in enumerate(o) if r['at_utc'] == at]
    assert len(idx) == 1, f'{key}: {len(idx)} rows at {at}'
    o[idx[0]] = row
    print(f'replace {key}@{at}')

# ---------------- registry ----------------
reg = json.load(open(reg_p))
new_sources = {
 'src_ar_microsemanario_1990_1992': {
  'title': 'Micro Semanario (FCEN-UBA) 1990-1992 provincial clock-time reports: #6 (10 Dec 1990), #9 (18 Feb-10 Mar 1991), #37 (15 Oct 1991), #52 (3 Mar 1992), #83 (12 Oct 1992)',
  'url': 'http://www.fcen.uba.ar/prensa/micro/1991/ms9.htm',
  'license': 'Contemporary press (FCEN-UBA university weekly); facts only recorded, no expression ingested',
  'attribution': 'FCEN-UBA'},
 'src_cl_bcn_mocion10181': {
  'title': "Moción 10.181-06 (Senadores Coloma, Espina, García-Huidobro, Guillier, Zaldívar): 'HISTORIA DE LA HORA OFICIAL EN CHILE' chronology; states 1918-09-10 adoption via Boletín No.22, Aviso No.129/1918 (1918-08-23)",
  'url': 'https://datos.bcn.cl/recurso/cl/documento/641099/seccion/entityWI0GVSHQ/datos.html',
  'license': 'Official Chilean parliamentary record (BCN) -- edict of government, no copyright',
  'attribution': 'Biblioteca del Congreso Nacional de Chile'},
 'src_cl_dto326_1987': {
  'title': 'Decreto 326 (Interior, 2 Mar 1987): summer-time advance extended to 24:00 Sat 11 Apr 1987 (continental + insular occidental)',
  'url': 'http://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=143708',
  'license': 'Ley 17.336 art. 22 -- official Chilean legal text, no copyright',
  'attribution': 'Gobierno de Chile (leychile.cl)'},
 'src_cl_dto482_1997': {
  'title': 'Decreto 482 (Interior, 4 Mar 1997): 1997 fall-back at 24:00 fifth Saturday of March (Sat 1997-03-29)',
  'url': 'http://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=61407',
  'license': 'Ley 17.336 art. 22 -- official Chilean legal text, no copyright',
  'attribution': 'Gobierno de Chile (leychile.cl)'},
 'src_cl_anuario_hidro_42': {
  'title': 'Anuario Hidrográfico de la Marina de Chile, Tomo 42 (años 1964-1969), Armada de Chile, Valparaíso 1984, §1.5.2 Resumen cronológico -- Decretos 1474/1968, 367/1969, 1587/1969',
  'url': 'http://arhisar.infodi.cl/dspace-export/documentos/e4cf0d8f-752c-446f-9ed9-9518aaf267f2-V.421964-1969.pdf',
  'license': 'Official Chilean Navy publication (Armada de Chile) -- facts only recorded, no prose copied',
  'attribution': 'Armada de Chile / SHOA'},
 'src_cl_mmdh_bando41_1973': {
  'title': 'Archivo Museo de la Memoria y los Derechos Humanos, Bando No.41 (Cambio de Hora, Sep 1973): advance 60 min at 24:00 Sat 29 Sep 1973',
  'url': 'https://archivommdh.cl/index.php/informationobject/browse?repos=87620&sort=alphabetic&levels=87630&sf_culture=es&sortDir=asc&topLod=0&query=la+hora+de+la+1&sq0=la+hora+de+la+1&media=print',
  'license': 'Official Chilean state archive document -- facts only recorded',
  'attribution': 'Museo de la Memoria y los Derechos Humanos, Chile'},
}
for k, v in new_sources.items():
    assert k not in reg, f'duplicate registry key {k}'
    reg[k] = v
    print('registry +', k)

MS = 'src_ar_microsemanario_1990_1992'

# ---------------- mendoza-ar: 4 rows (1991 Shanks-date corrections) ----------------
add_row('mendoza-ar', {
 'at_utc': '1991-03-01T03:00:00Z', 'offset_before_s': -10800, 'offset_after_s': -10800,
 'abbr_before': '-03', 'abbr_after': '-03', 'kind': 'decree', 'source': MS, 'certainty': 'probable',
 'note': 'No-op cancelling the seed\'s 1991-03-01T03:00Z -03->-04 row: the real -03->-04 (Ley 5566 winter regime) happened on the March 2/3 weekend (Micro Semanario #9, contemporary).'})
add_row('mendoza-ar', {
 'at_utc': '1991-03-03T03:00:00Z', 'offset_before_s': -10800, 'offset_after_s': -14400,
 'abbr_before': '-03', 'abbr_after': '-04', 'kind': 'decree', 'source': MS, 'certainty': 'probable',
 'note': 'Mendoza -03->-04 for winter 1991 (Ley 5566/90 scheme "-4 de marzo a octubre"; Micro Semanario #83). Contemporary Micro Semanario #9 (retrospective, Feb-Mar 1991 issue): Cuyo provinces, on -3, "retrasaron una hora sus relojes, ubicandose en el -4" on the March 2/3 weekend. 0h Sun Mar 3 local (-03) = 03:00Z.'})
add_row('mendoza-ar', {
 'at_utc': '1991-10-15T04:00:00Z', 'offset_before_s': -14400, 'offset_after_s': -14400,
 'abbr_before': '-04', 'abbr_after': '-04', 'kind': 'decree', 'source': MS, 'certainty': 'probable',
 'note': 'No-op cancelling the seed\'s 1991-10-15T04:00Z -04->-03 row (Shanks weekday artifact; Tue Oct 15): the real -04->-03 spring-back under Ley 5566 was 0h Sun Oct 20.'})
add_row('mendoza-ar', {
 'at_utc': '1991-10-20T04:00:00Z', 'offset_before_s': -14400, 'offset_after_s': -10800,
 'abbr_before': '-04', 'abbr_after': '-03', 'kind': 'decree', 'source': MS, 'certainty': 'probable',
 'note': 'Mendoza -04->-03 spring 1991 (Ley 5566/90: "-3 de octubre a marzo"; Micro Semanario #83). Date inferred: 0h Sun Oct 20 (national spring-forward date; #37), local -04 = 04:00Z. Instant inferred from scheme + national date.'})

# ---------------- san-luis-ar: 1 add + 1 replace + 1 add ----------------
add_row('san-luis-ar', {
 'at_utc': '1991-03-03T03:00:00Z', 'offset_before_s': -10800, 'offset_after_s': -14400,
 'abbr_before': '-03', 'abbr_after': '-04', 'kind': 'decree', 'source': MS, 'certainty': 'probable',
 'note': 'San Luis -03->-04, winter -4 regime March-Oct 1991. Contemporary Micro Semanario #9 (retrospective, Feb-Mar 1991 issue): "Las provincias de Cuyo mas la de La Rioja, que ya estaban el Huso -3, retrasaron una hora sus relojes, ubicandose en el -4" on the March 2/3 weekend. 0h Sun Mar 3 local (-03) = 03:00Z. No provincial instrument located; de facto change, sided with contemporary press over the Naval Observatory omission.'})
replace_row('san-luis-ar', '1991-06-01T04:00:00Z', {
 'at_utc': '1991-06-01T04:00:00Z', 'offset_before_s': -14400, 'offset_after_s': -14400,
 'abbr_before': '-04', 'abbr_after': '-04', 'kind': 'decree', 'source': MS, 'certainty': 'probable',
 'note': 'No-op cancelling the seed\'s 1991-06-01T04:00Z -04->-03 phantom row (Shanks-derived): San Luis was already -04 (since 1991-03-03, Micro Semanario #9) and stayed -04 until the Oct 1991 spring-back. Replaces the earlier no-op whose -03->-03 offsets and "continuous -03" note are superseded by the winter-1991 -4 finding.'})
add_row('san-luis-ar', {
 'at_utc': '1991-10-20T04:00:00Z', 'offset_before_s': -14400, 'offset_after_s': -10800,
 'abbr_before': '-04', 'abbr_after': '-03', 'kind': 'decree', 'source': MS, 'certainty': 'probable',
 'note': 'San Luis -04->-03 spring-back 1991 (inferred). San Luis was -04 per Micro Semanario #9 and is on -3 for summer 91/92 per #37 ("provincias reacias" not going to -2 on Oct 20) and on -3 in Mar 1992 per #52; date inferred as 0h Sun Oct 20 (national spring-forward date), local -04 = 04:00Z.'})

# ---------------- santiago-cl + valparaiso-cl: 1918 pair restructure ----------------
AVISO = 'src_cl_bcn_mocion10181'
for city in ('santiago-cl', 'valparaiso-cl'):
    replace_row(city, '1918-09-01T04:42:45Z', {
     'at_utc': '1918-09-01T04:42:45Z', 'offset_before_s': -16965, 'offset_after_s': -16965,
     'abbr_before': 'SMT', 'abbr_after': 'SMT', 'kind': 'decree', 'source': AVISO, 'certainty': 'probable',
     'note': 'No-op cancelling the seed\'s 1918-09-01T04:42:45Z SMT->-04 row: Decreto 3394 (1918-08-16) gave a nominal 1918-09-01 date, but the operative instrument -- SHOA Boletín No.22, Aviso No.129/1918 (1918-08-23) -- adopted -04 on 1918-09-10 (BCN Moción 10.181-06 official chronology citing the Aviso verbatim).'})
    replace_row(city, '1918-09-10T04:42:45Z', {
     'at_utc': '1918-09-10T04:42:45Z', 'offset_before_s': -16965, 'offset_after_s': -14400,
     'abbr_before': 'SMT', 'abbr_after': '-04', 'kind': 'decree', 'source': AVISO, 'certainty': 'probable',
     'note': 'Single consolidated row: SMT->-04 adopted 1918-09-10 per Boletín No.22, Aviso No.129/1918 (1918-08-23), cited in the BCN official chronology. Instant kept as local-midnight form (04:42:45Z); the Aviso\'s exact hour unrecovered.'})

# ---------------- santiago-cl: 5 source-only mirror rows (certain) ----------------
# NOTE: the mop74-B findings had before/after flipped on 3 of these; corrected here
# to match the zone row values (fall-backs are -03->-04; advances are -04->-03).
add_row('santiago-cl', {
 'at_utc': '1987-04-12T03:00:00Z', 'offset_before_s': -10800, 'offset_after_s': -14400,
 'abbr_before': '-03', 'abbr_after': '-04', 'kind': 'standard', 'source': 'src_cl_dto326_1987', 'certainty': 'certain',
 'note': 'Seed row primary-verified, source attached: Decreto 326 (Interior, 2 Mar 1987), leychile idNorma=143708 -- summer-time advance maintained "hasta las 24.00 horas del día sábado 11 de Abril de 1987" (Papal-visit extension), then -03->-04. No instant change.'})
add_row('santiago-cl', {
 'at_utc': '1997-03-30T03:00:00Z', 'offset_before_s': -10800, 'offset_after_s': -14400,
 'abbr_before': '-03', 'abbr_after': '-04', 'kind': 'standard', 'source': 'src_cl_dto482_1997', 'certainty': 'certain',
 'note': 'Seed row primary-verified, source attached: Decreto 482 (Interior, 4 Mar 1997), leychile idNorma=61407 -- fall-back "a contar de las 24:00 horas del quinto sábado del mes de marzo" (= Sat 1997-03-29). No instant change.'})
add_row('santiago-cl', {
 'at_utc': '1973-09-30T04:00:00Z', 'offset_before_s': -14400, 'offset_after_s': -10800,
 'abbr_before': '-04', 'abbr_after': '-03', 'kind': 'dst', 'source': 'src_cl_mmdh_bando41_1973', 'certainty': 'certain',
 'note': 'Seed row primary-verified, source attached: Archivo MMDH Bando No.41 -- Subsecretaría del Interior instructions, "sábado 29 de septiembre de 1973 a las 24:00 horas deberán adelantar los relojes en 60 minutos en todo el territorio". No numbered decree located (Junta-era implementation). No instant change.'})
add_row('santiago-cl', {
 'at_utc': '1968-11-03T04:00:00Z', 'offset_before_s': -14400, 'offset_after_s': -10800,
 'abbr_before': '-04', 'abbr_after': '-03', 'kind': 'dst', 'source': 'src_cl_anuario_hidro_42', 'certainty': 'certain',
 'note': 'Seed row primary-verified, source attached: Anuario Hidrográfico Tomo 42 (Armada, 1984) -- Decreto 1474 (Interior, 31 Oct 1968), +60min "a contar del 2 de Noviembre de 1968" to 45°W/-03. No instant change.'})
add_row('santiago-cl', {
 'at_utc': '1969-03-30T03:00:00Z', 'offset_before_s': -10800, 'offset_after_s': -14400,
 'abbr_before': '-03', 'abbr_after': '-04', 'kind': 'standard', 'source': 'src_cl_anuario_hidro_42', 'certainty': 'certain',
 'note': 'Seed row primary-verified, source attached: Anuario Hidrográfico Tomo 42 -- Decreto 367 (Interior, 25 Mar 1969), back to 60°W/-04 "a contar del 29 de Marzo de 1969". No instant change.'})

# ---------------- merged-chain check on touched cities ----------------
zones = json.load(open(DB + '/data/zones.json'))
def merged_chain(key):
    z = zones[cities[key]['default_zone']]['transitions']
    m = {t['at_utc']: (t['offset_before_s'], t['offset_after_s']) for t in z}
    for r in cities[key]['overrides']:
        m[r['at_utc']] = (r['offset_before_s'], r['offset_after_s'])
    return m

touched = ['mendoza-ar', 'san-luis-ar', 'santiago-cl', 'valparaiso-cl']
bad = []
for key in touched:
    m = merged_chain(key)
    prev = None
    for at in sorted(m):
        b, a = m[at]
        if prev is not None and b != prev:
            bad.append((key, at, prev, b)); break
        prev = a
assert not bad, f'merged-chain breaks: {bad}'
print('merged-chain OK on touched cities')

# ---------------- write ----------------
json.dump(d, open(cities_p, 'w'), indent=1, ensure_ascii=False)
json.dump(reg, open(reg_p, 'w'), indent=1, ensure_ascii=False)
after_keys = len(cities)
assert after_keys == before_keys, f'city count changed {before_keys} -> {after_keys}'
print(f'cities: {before_keys} keys, unchanged; +6 sources')
