#!/usr/bin/env python3
"""mop-up-36 stage 1: BMO 15 June 1940 direct primary read.

Registers src_fr_bmo_1940_06_15 (Gallica ARK bpt6k6356823x, official municipal
bulletin, public domain) and upgrades the 9 free-zone cities'
1940-06-14T22:00:00Z no-op rows from probable to certain, with the verbatim
notice clause in the note. The 1940-06-14 instant is now primary-verified for
the occupied zone (the change the seed encodes zone-wide); the free-zone
refusal half stays documented via Poulle (1999, lead-only secondary).

Read-modify-write of cities.json; asserts the city-key count never drops.
"""
import json, sys, os

DB = os.path.expanduser('~/workspace/goals/mit-licensed-timezone-history-database/db')
cities_p = os.path.join(DB, 'data/cities.json')
reg_p = os.path.join(DB, 'sources/registry.json')

FREE_ZONE = ['aurillac-fr', 'clermont-ferrand-fr', 'limoges-fr', 'lyon-fr',
             'marseille-fr', 'moulins-fr', 'rodez-fr', 'toulouse-fr', 'vichy-fr']
TARGET = '1940-06-14T22:00:00Z'
NEW_SRC = 'src_fr_bmo_1940_06_15'

cities = json.load(open(cities_p))
n_before = len(cities)

reg = json.load(open(reg_p))
if NEW_SRC not in reg:
    reg[NEW_SRC] = {
        "title": "Bulletin municipal officiel de la Ville de Paris, 15 juin 1940 (numéro unique d'une feuille) — avis des préfectures de la Seine et de police sur l'avance de l'heure",
        "url": "https://gallica.bnf.fr/ark:/12148/bpt6k6356823x",
        "license": "Public domain (French official municipal bulletin; official act)",
        "attribution": "Source : Gallica / BnF (Bulletin municipal officiel de la Ville de Paris).",
        "note": "Verified 2026-10-18 via Gallica scan (ARK bpt6k6356823x, pp. 267-268). Avis: 'La Préfecture de la Seine et la Préfecture de police communiquent: 1° La population est invitée à avancer d'une heure les horloges, pendules et montres, le 14 juin, à 23 heures, de façon à les porter à minuit.' Confirms the occupied-zone 14 June 1940 23:00->midnight change = the seed's 1940-06-14T22:00Z instant. (Viewer chrome mislabels the issue 'Journal officiel'; masthead is unambiguously the BMO.)"
    }
    json.dump(reg, open(reg_p, 'w'), indent=1, ensure_ascii=False)
    print('registered', NEW_SRC)
else:
    print(NEW_SRC, 'already registered')

bmo_clause = ("BMO 15 June 1940 (single-sheet issue, Gallica ARK bpt6k6356823x, "
              "pp. 267-268), read verbatim from the scan 2026-10-18: the joint "
              "communiqué of the Préfecture de la Seine and the Préfecture de "
              "police states 'La population est invitée à avancer d'une heure "
              "les horloges, pendules et montres, le 14 juin, à 23 heures, de "
              "façon à les porter à minuit' — i.e. 14 June 1940 23:00 advanced "
              "to midnight = 1940-06-14T22:00Z. This is the direct primary for "
              "the seed's Europe/Paris occupied-zone instant.")

changed = 0
for key in FREE_ZONE:
    c = cities[key]
    rows = [r for r in c['overrides'] if r['at_utc'] == TARGET]
    assert len(rows) == 1, f'{key}: expected 1 row, found {len(rows)}'
    row = rows[0]
    assert row['certainty'] == 'probable', f'{key}: unexpected certainty {row["certainty"]}'
    row['certainty'] = 'certain'
    row['source'] = NEW_SRC
    old_note = row['note']
    row['note'] = old_note + ' ' + bmo_clause + ' Vichy\'s refusal to change legal time in the unoccupied zone (Oct-Dec 1940) remains documented via Poulle (1999, research lead only).'
    changed += 1

json.dump(cities, open(cities_p, 'w'), indent=1, ensure_ascii=False)
assert len(cities) == n_before, 'CITY COUNT CHANGED — abort'
print(f'upgraded {changed} rows to certain; city keys {n_before} unchanged')
