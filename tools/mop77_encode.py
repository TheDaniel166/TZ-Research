#!/usr/bin/env python3
"""mop-up-77: Honduras cluster (m45) followups via coordinator + 4 research
passes + 2 live-browser sessions, all primary/PD/facts-only.

0 new rows this run. Findings:
- m45-hn-2006-decree-text: decree IDENTITY pinned at lead level -- 'Decreto
  18-2006' shorthand = Decreto Ejecutivo No. PCM-18-2006, issued 2006-05-02,
  published La Gaceta No. 30,994 of 2006-05-06 ('Declarar de interes nacional
  el uso racional de la energia'); Decreto Legislativo 18-2006 is a DIFFERENT
  instrument (UNESCO intangible-heritage convention). leyes.hn/gaceta checked
  LIVE: continuous coverage only ~Jan 2017 - Oct 2026, No. 30,994 = 404, no
  1987 issues; decree full text still unlocated. Note-appended on both cities'
  2006 spring rows (7 new sources registered).
- m45-hn-1987-88-base: PROVENANCE CORRECTION -- the Rule Hond 1987/88 lines
  were created in Eggert's 2006-05-05 tz patch, copied verbatim from El
  Salvador's rules, basis 'For lack of better info, assume.' -- NOT
  Shanks-derived (Shanks never named; bank shorthand corrected). Base offset
  verdict stands (probable -6->-5). Tz'ibalNaah 1987 = only No. 25,406
  (1987-12-18); 1988 = only No. 25,657 (1988-10-17, item 3196). Live browser:
  the 1988-10-17 PDF could NOT be keyword-searched -- the repository returns
  'java.io.IOException: No space left on device' on every download (site-side,
  transient; retry route banked).
- m45-hn-return-to-minus6: BRACKET CORRECTION -- under the probable -6-based
  1987/88 verdict, the -5:30->-6 return falls in (1947-11-25, 1987-05-03], not
  (1988-09-25, 2006-05-06] (that is the complement case). Gobernacion Memoria
  1948-55 route is DEAD (series ends with the 1947-48 edition; Cardona Amaya
  bibliography, CC BY 4.0, read in full). ECA identity confirmed (Estudios
  Centroamericanos, UCA; CRONICA DEL MES 1948-1988 online); Google-indexed
  sweep for reloj/hora oficial = zero (qualified; OJS interactive search
  banked).

Read-modify-write of cities.json; asserts city-key count never drops.
"""
import json, os, sys, subprocess

DB = os.path.expanduser('~/workspace/goals/mit-licensed-timezone-history-database/db')
cities_p = os.path.join(DB, 'data/cities.json')
reg_p = os.path.join(DB, 'sources/registry.json')

cities = json.load(open(cities_p))
reg = json.load(open(reg_p))
n_before = len(cities)

def add_src(sid, title, url, license_, note):
    assert sid not in reg, f'{sid} already registered'
    reg[sid] = {"id": sid, "title": title, "url": url,
                "license": license_, "note": note}
    print('registered', sid)

add_src(
    "src_mop77_1library_pcm18",
    "1library.co reproduction of a Honduran public-finance legal-instruments listing (cites La Gaceta No. 30,994)",
    "https://1library.co/article/sobre-asuntos-presupuestarios-enero-diciembre-de.zpx2ll0q",
    "Lead only: tertiary reproduction citing official Gaceta numbers; never data",
    "Mop-up-77 (m45-hn-2006-decree-text): pins the 2006 DST instrument's identity at LEAD level: Decreto Ejecutivo No. PCM-18-2006, issued 2006-05-02, published La Gaceta No. 30,994 of 2006-05-06, object 'Declarar de interes nacional el uso racional de la energia, considerandose su aplicacion una prioridad nacional'. CRITICAL disambiguation: 'Decreto Legislativo 18-2006' is a different instrument (UNESCO intangible-heritage convention). Full text still unlocated.",
)
add_src(
    "src_mop77_leyes_hn_gaceta",
    "Leyes.HN -- La Gaceta archive (independent Honduran legal archive, leyes.hn/gaceta), browsed live 2026-10-23",
    "https://leyes.hn/gaceta",
    "Independent archive; coverage observed only, no content ingested",
    "Mop-up-77: continuous coverage only ~Jan 2017 (No. 34,250) to Oct 2026 (No. 37,274); No. 30,994 (2006-05-06, the PCM-18-2006 issue) returns 404 'Edition not found'; no 1987 issues at all; site searches for 'adelanto de hora'/'hora de verano'/'horario de verano' return only fuzzy unrelated matches. Per-issue PDFs hosted on Supabase.",
)
add_src(
    "src_mop77_tzibalnaah_1988_issue",
    "UNAH Tz'ibalNaah item 3196: Diario Oficial La Gaceta No. 25,657 (1988-10-17), Tipografia Nacional",
    "https://tzibalnaah.unah.edu.hn/xmlui/handle/123456789/3196",
    "Honduran state normative act (public domain)",
    "Mop-up-77: 1988 community holds exactly this one issue (verified live). PDF download FAILED server-side ('java.io.IOException: No space left on device', repo disk full) -- keyword search for a September-1988 fall-back NOT performed (neither verbatim nor negative). Retry route banked: re-download 19881017.pdf once the repository recovers, search 'hora'/'reloj'/'adelanto'/'horario de verano'.",
)
add_src(
    "src_mop77_rmh_cardona_amaya",
    "Jose Manuel Cardona Amaya, 'El Hospital Santa Teresa de Comayagua: sus primeros anos (1931-1945)', Revista Medica Hondurena 91(2), 2023 (DOI 10.5377/rmh.v91i2.16615)",
    "https://revistamedicahondurena.hn/dmsdocument/372-rmh-historia-el-hospital-santa-teresa-vol-91-numero2-2023-pdf",
    "CC BY 4.0 (stated on PDF)",
    "Mop-up-77 (m45-hn-return-to-minus6): read in full for the bibliography of the 'Memoria de la labor administrativa del Poder Ejecutivo en los ramos de Gobernacion, Justicia, Sanidad y Beneficencia' series -- 16 editions 1932-33 through 1947-48 (Talleres Tipograficos Nacionales, Tegucigalpa); LAST edition 1947-48. No post-1948 editions locatable (honest negative with receipts): the 1948-55 reversion instrument, if any, must be sought in La Gaceta itself (physical, Hemeroteca Nacional).",
)
add_src(
    "src_mop77_eca_uca",
    "ECA (Estudios Centroamericanos), UCA El Salvador journal archive (revistas.uca.edu.sv/index.php/eca)",
    "https://revistas.uca.edu.sv/index.php/eca",
    "Open-access university archive",
    "Mop-up-77 (m45-hn-return-to-minus6): identity CONFIRMED (founded Jan 1946 by Jesuit fathers; passed to UCA El Salvador; per-country 'CRONICA DEL MES' incl. Honduras; 1948-1988 online). Google-indexed text sweep for 'hora de verano'/'adelantar'/'atrasar'/'relojes'/'media hora'/'hora oficial' in Honduras chronicles: ZERO (qualified negative -- OJS interactive site search at the journal page banked). Revista Envio (1981-1987) also negative.",
)
add_src(
    "src_mop77_azcona_erandique",
    "Jose Simon Azcona blog -- Hemeroteca Virtual Erandique project announcement",
    "https://www.josesimonazcona.com/articulos/hemeroteca-virtual-erandique",
    "Copyrighted secondary; announcement facts only (lead)",
    "Mop-up-77 (m45-hn-1987-88-base): Erandique (www.erandique.com) holds 20,000+ digitized Honduran newspapers/magazines searchable by fuente and fecha -- interactive route banked for May-1987 press around the 1987-05-03 clock change.",
)
add_src(
    "src_mop77_faolex_hon214843",
    "FAOLEX PDF: La Gaceta No. 32,442 (2011-02-14) -- executive-instrument style example (DECRETO EJECUTIVO NUMERO PCM-051-2010)",
    "https://faolex.fao.org/docs/pdf/hon214843.pdf",
    "Honduran state normative act (public domain); FAO document serving",
    "Mop-up-77 (m45-hn-1987-88-base): opened verbatim; corrects the prior 'FAOLEX bot-wall' observation (the block was the JS front end; direct PDF URLs open freely). FAOLEX scope = food/agriculture, so a DST decree is unlikely to be indexed there. Instrument-class hypothesis: the 1987 order was likely an executive instrument (Acuerdo/Decreto Ejecutivo), not an NN-87 legislative decree -- search CEDIJ executive instruments Apr-May 1987.",
)

NOTE_APPEND = (
    " Mop-up-77 (2026-10-23): decree IDENTITY corrected -- 'Decreto 18-2006' "
    "shorthand = Decreto Ejecutivo No. PCM-18-2006, issued 2006-05-02, "
    "published La Gaceta No. 30,994 of 2006-05-06 (lead-level, tertiary "
    "reproduction citing Gaceta numbers; src_mop77_1library_pcm18); 'Decreto "
    "Legislativo 18-2006' is a DIFFERENT instrument (UNESCO convention). "
    "leyes.hn/gaceta archive checked LIVE: continuous coverage only from ~Jan "
    "2017; No. 30,994 = 404; no 1987 issues -- decree full text still "
    "unlocated (src_mop77_leyes_hn_gaceta). ALSO: -5:30->-6 return bracket "
    "corrected to (1947-11-25, 1987-05-03] under the probable -6-based "
    "1987/88 verdict (the (1988-09-25, 2006-05-06] bracket was the complement "
    "case under the negated -5:30-base hypothesis)."
)

n_append = 0
for key in ('tegucigalpa-hn', 'comayagua-hn'):
    city = cities[key]
    rows = [o for o in city['overrides'] if o['at_utc'] == '2006-05-07T06:00:00Z']
    assert len(rows) == 1, f'{key}: expected 1 spring-2006 row, got {len(rows)}'
    row = rows[0]
    assert NOTE_APPEND not in row['note']
    row['note'] = row['note'] + NOTE_APPEND
    n_append += 1
print('note-appends:', n_append)

json.dump(reg, open(reg_p, 'w'), ensure_ascii=False, indent=1)
open(reg_p, 'a').write('\n')
json.dump(cities, open(cities_p, 'w'), ensure_ascii=False, indent=1)
open(cities_p, 'a').write('\n')

cities2 = json.load(open(cities_p))
assert len(cities2) == n_before, f'city count dropped {n_before} -> {len(cities2)}'
for key in ('tegucigalpa-hn', 'comayagua-hn'):
    ov = cities2[key]['overrides']
    assert [o['at_utc'] for o in ov] == sorted(o['at_utc'] for o in ov), key
print('city count OK:', n_before, '->', len(cities2))

from compile_tzdata import regenerate_attributions
regenerate_attributions(DB)
print('ATTRIBUTIONS.md regenerated')

r = subprocess.run([sys.executable, os.path.join(DB, 'tools/validate.py')],
                   capture_output=True, text=True, cwd=DB)
print(r.stdout[-600:])
if r.returncode != 0:
    print(r.stderr[-600:]); sys.exit(r.returncode)
print('validate exit', r.returncode)
