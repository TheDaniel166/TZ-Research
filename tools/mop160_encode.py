#!/usr/bin/env python3
"""Mop-up-160: t9b-m4 Spanish protectorate, no.40/no.38 explanation check.
Appends a note-only update to the tetouan-ma 1956-07-01 estimated row.
No instant/offset/certainty change, no new rows, no new sources
(no. 40/38 sit inside the already-registered BVPH Sept-Oct 1956 source).
"""
import json

CITIES = 'data/cities.json'

with open(CITIES) as f:
    data = json.load(f)

before = len([k for k in data if k != '_note'])
rows = [r for r in data['tetouan-ma']['overrides']
        if r['at_utc'] == '1956-07-01T00:00:00Z']
assert len(rows) == 1, f'expected 1 row, got {len(rows)}'
row = rows[0]
assert row['certainty'] == 'estimated' and row['offset_after_s'] == 0

add = (" Mop-up-160 (2 Nov 2026): the mop-up-159 'does no. 40 explain no. 39?' check LANDS as a "
       "clean negative -- row UNCHANGED. Live BVPH 22:15-22:26 UTC, publication 1000485, no access "
       "failure, verification wall, or backend error. Issue listing re-confirmed: September 1956 (3) "
       "nos. 36 (7 Sep), 37 (14 Sep), 38 (21 Sep); October 1956 (4) nos. 40 (5 Oct), 41 (12 Oct), "
       "42 (19 Oct), 43 (26 Oct) -- no. 39 appears nowhere, the sequence jumps no. 38 directly to "
       "no. 40. No. 40 (5 Oct, 20 viewer pp.): p. 1 masthead ('Ano XLIV. Tetuan, 5 de Octubre de 1956. "
       "Num. 40', 'IMPERIO CHERIFIANO / BOLETIN OFICIAL (DE LA ZONA NORTE DE MARRUECOS)') inspected; "
       "p. 2 blank verso; p. 3 SUMARIO (pp. 859-873) inspected top and bottom, no correction/erratum/"
       "numbering-explanation heading; in-viewer text searches 'rectificacion', 'errata', 'fe de erratas', "
       "'numero anterior', 'suplemento' all 'No se han obtenido resultados'; '39' exactly 1 hit, viewer "
       "p. 20, a personnel list ('... 37 a 39', SERIE B), not about the missing issue. The p. 1 "
       "provisional-publication note (bulletin to continue provisionally pending its merger into the "
       "Boletin Oficial del Imperio Cherifiano) is NOT an explanation for no. 39. No. 38 (21 Sep, 10 "
       "viewer pp.): p. 1 masthead with the same provisional note; p. 2 SUMARIO (incl. 'Anexo al numero 38' "
       "and a personnel 'rectificacion de trienios' entry, unrelated to issue numbering); p. 3 first content "
       "page inspected; text searches 'errata', 'fe de erratas', 'numero anterior', 'suplemento', '39', "
       "'suspension' all zero, 'rectificacion' only the trienios sumario entry. CONCLUSION: neither issue, "
       "in its first pages or its OCR text searches, says anything explaining a skipped, unissued, delayed, "
       "or merged no. 39 -- a searched-and-found-nothing result, not a failed page. The no. 39 question "
       "therefore narrows to the two inquiry routes (BNE issue-level check of Z/1153; BGAT / Moroccan "
       "national collections), since no gazette-internal explanation exists in nos. 38 or 40. This "
       "estimated row stands.")
row['note'] += add

with open(CITIES, 'w') as f:
    json.dump(data, f, indent=1, ensure_ascii=False)
    f.write('\n')

after = len([k for k in json.load(open(CITIES)) if k != '_note'])
assert before == after == 809, (before, after)
print(f'note-only update OK; cities {before} -> {after}; 0 rows changed')
