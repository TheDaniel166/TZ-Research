#!/usr/bin/env python3
"""Mop-up-72 encoder: dedicated t10c-16 small-town chunk.

Ten Pacific small towns added (verified-matching vs their zone histories;
empty overrides where no divergence documented), PLUS a load-bearing
correction surfaced by the research: Yap stayed +9 (135E) from 1919-02-01
to 1941-04-01 while the Pacific/Chuuk zone (Truk) was +10 — the IANA
Pacific/Yap->Pacific/Chuuk Link does not survive the Japanese era.
Two no-op decree overrides per Yap city (rull-fm, gagil-fm, and the
existing colonia-fm) cancel the zone's 1919-01-31T15:00:00Z +9->+10 and
1941-03-31T14:00:00Z +10->+9 rows. The 1914 (+10->+9) and 1945 (+9->+10)
zone rows apply to Yap unchanged.

Also: note enrichment on koror-pw recording the NBS C496 (1950) Palau +10
episode (bracketed c.Sep 1944-Feb 1946); the +10->+9 return instant is
UNLOCATED, so no fabricated rows are encoded.

Coordinates: GeoNames (CC BY 4.0) search pages, 2-decimal convention for
these entries (matches existing FM/PW entries).
"""
import json, os, subprocess, sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, 'data', 'cities.json')
reg_p = os.path.join(DB, 'sources', 'registry.json')

cities = json.load(open(cities_p))
reg = json.load(open(reg_p))
n_before = len(cities)
assert n_before == 794, f'city count {n_before} != 794'

# ---------------- new registry entries ----------------
reg['src_mop72_nbs_c496_palau'] = {
    "id": "src_mop72_nbs_c496_palau",
    "title": "NBS Circular 496, 'Standard Time Throughout the World' (1950), Table 1, printed p.23: 'Palau Islands -- North Pacific -- meridian 150 -- zone K -- 10f vs Greenwich -- 15f vs Washington' = UTC+10, read directly from the page image",
    "url": "https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular496.pdf",
    "license": "Public domain (US federal government work)",
    "attribution": "National Bureau of Standards (R.E. Gould)",
    "note": "Mop-up-72: +9 in NBS C406 (1935, 135E/+9) -> +10 by 1950 => a US Navy-imposed +9->+10 change bracketed Sep 1944 (Peleliu/Angaur captured) to Feb 1946 (Japanese personnel document, lead-only). The +10->+9 return date is UNLOCATED (no TTPI Code provision, no High Commissioner directive; leads: TTPI Highlights 1951-52, High Commissioner annual reports 1951-75, Pacific Islands Monthly 1950s).",
}
reg['src_mop72_geonames_coords'] = {
    "id": "src_mop72_geonames_coords",
    "title": "GeoNames fulltext search pages (geonames.org/search.html) for Melekeok, Lelu, Malem, Utwe, Nett, Sokehs, Tol, Fefan, Rull, Gagil — municipality/town coordinates",
    "url": "https://www.geonames.org/",
    "license": "Creative Commons Attribution 4.0 (CC BY 4.0)",
    "attribution": "GeoNames (https://www.geonames.org), licensed under CC BY 4.0",
    "note": "Mop-up-72: used for city identity and coordinates only, never for offsets (per CONTRIBUTING.md). Coordinates rounded to 2 decimals per the existing FM/PW entry convention; geonames_id left null.",
}

ANN38 = 'src_mop65_nanyo1937_ann38'

# ---------------- the ten new small towns ----------------
# (key, name, country, admin1, lat, lon, zone)
towns = [
    ('melekeok-pw', 'Melekeok', 'PW', 'Melekeok', 7.49, 134.63, 'Pacific/Palau'),
    ('lelu-fm', 'Lelu', 'FM', 'Kosrae', 5.33, 163.02, 'Pacific/Kosrae'),
    ('malem-fm', 'Malem', 'FM', 'Kosrae', 5.29, 163.03, 'Pacific/Kosrae'),
    ('utwe-fm', 'Utwe', 'FM', 'Kosrae', 5.27, 162.98, 'Pacific/Kosrae'),
    ('nett-fm', 'Nett', 'FM', 'Pohnpei', 6.95, 158.22, 'Pacific/Pohnpei'),
    ('sokehs-fm', 'Sokehs', 'FM', 'Pohnpei', 6.93, 158.14, 'Pacific/Pohnpei'),
    ('tol-fm', 'Tol', 'FM', 'Chuuk', 7.33, 151.62, 'Pacific/Chuuk'),
    ('fefan-fm', 'Fefan', 'FM', 'Chuuk', 7.35, 151.83, 'Pacific/Chuuk'),
    ('rull-fm', 'Rull', 'FM', 'Yap', 9.51, 138.12, 'Pacific/Chuuk'),
    ('gagil-fm', 'Gagil', 'FM', 'Yap', 9.55, 138.19, 'Pacific/Chuuk'),
]

NOTE_1919 = ("Mop-up-72 (t10c-16 Yap pass): Yap non-observance of the zone's 1919 "
    "+9->+10. The Rin-nan-bo Horei No.1 (1919-01-06, eff. 1919-02-01) three-zone "
    "scheme put Palau/Yap in the western 135E (+9) bucket vs Truk/Saipan central "
    "150E (+10) -- secondary-attested (suikawiki citing the naval gazette; Nov 2018 "
    "tz-list; Horei primary unrecovered, honest negative banked mop-up-65); "
    "certain-grade continuity from 1938 (Nan'yo-cho Announcement No.38, "
    "1937-11-16, eff. 1938-01-01, primary-verified verbatim: western +9 incl. Yap "
    "subprefecture, eastern +10 incl. Truk); 1933 Ann. No.42 assignments inferred. "
    "The 1914 (+10->+9) and 1945 (+9->+10) zone rows apply to Yap unchanged.")
NOTE_1941 = ("Mop-up-72 (t10c-16 Yap pass): Yap non-observance of the zone's 1941 "
    "+10->+9. Nan'yo-cho Announcement No.38 kept Yap at western +9 through "
    "1941-03-31 (certain, primary-verified verbatim); the 1941-04-01 mandate-wide "
    "unification to 135E/+9 (Announcement No.11 of 1941-03-10, identity from "
    "secondary + the 1942 statute compilation, gazette text unrecovered) was a "
    "no-op for Yap.")

def yap_noops():
    return [
        {"at_utc": "1919-01-31T15:00:00Z", "offset_before_s": 32400,
         "offset_after_s": 32400, "abbr_before": "+09", "abbr_after": "+09",
         "kind": "decree", "source": ANN38, "certainty": "estimated",
         "note": NOTE_1919},
        {"at_utc": "1941-03-31T14:00:00Z", "offset_before_s": 32400,
         "offset_after_s": 32400, "abbr_before": "+09", "abbr_after": "+09",
         "kind": "decree", "source": ANN38, "certainty": "probable",
         "note": NOTE_1941},
    ]

for key, name, country, admin1, lat, lon, zone in towns:
    assert key not in cities, f'{key} already exists!'
    overrides = yap_noops() if key in ('rull-fm', 'gagil-fm') else []
    cities[key] = {
        "name": name, "country": country, "admin1": admin1,
        "lat": lat, "lon": lon, "geonames_id": None,
        "default_zone": zone, "overrides": overrides,
    }
print('10 small towns added:', ', '.join(k for k, *_ in towns))

# ---------------- colonia-fm: the unwritten Yap correction ----------------
col = cities['colonia-fm']
assert col['default_zone'] == 'Pacific/Chuuk'
assert len(col['overrides']) == 3, f"colonia-fm overrides changed: {len(col['overrides'])}"
assert col['overrides'][-1]['at_utc'] == '1900-12-31T13:52:52Z'
col['overrides'].extend(yap_noops())
print('colonia-fm: 3 ->', len(col['overrides']), 'overrides (2 Yap no-ops added)')

# ---------------- koror-pw: Palau +10 episode note enrichment ----------------
ko = cities['koror-pw']
last = ko['overrides'][-1]
assert last['at_utc'] == '1900-12-31T15:02:04Z'
assert 'Mop-up-72' not in last['note']
last['note'] += (" Mop-up-72 (t10c-16 Melekeok pass): TENSION — the seed's "
    "+9-continuous-from-1901 is contradicted by NBS Circular 496 (1950), Table 1 "
    "p.23, read from the page image: 'Palau Islands -- meridian 150 -- zone K -- "
    "10f' = UTC+10 (src_mop72_nbs_c496_palau); NBS C406 (1935) had Palau at "
    "135E/+9, so a Navy-imposed +9->+10 occurred bracketed Sep 1944-Feb 1946 "
    "(parallels the Marshalls -10 episode, mop-up-71). The +10->+9 return date "
    "is UNLOCATED (no TTPI Code provision, no High Commissioner directive "
    "found; leads: TTPI Highlights 1951-52, High Commissioner annual reports "
    "1951-75, Pacific Islands Monthly 1950s). No fabricated return instant is "
    "encoded; this row stands until the return is primary-pinned.")
print('koror-pw note enriched')

json.dump(cities, open(cities_p, 'w'), indent=1, ensure_ascii=False)
json.dump(reg, open(reg_p, 'w'), indent=1, ensure_ascii=False)
assert len(cities) == n_before + 10, f'CITY COUNT {len(cities)} != {n_before + 10}'
print(f'city keys: {n_before} -> {len(cities)} (+10, none removed)')

# ---------------- attributions + validate ----------------
sys.path.insert(0, os.path.join(DB, 'tools'))
from compile_tzdata import regenerate_attributions
regenerate_attributions(DB)
print('ATTRIBUTIONS.md regenerated')

r = subprocess.run([sys.executable, os.path.join(DB, 'tools/validate.py')],
                   capture_output=True, text=True, cwd=DB)
print(r.stdout[-800:])
if r.returncode != 0:
    print(r.stderr[-800:]); sys.exit(r.returncode)
print('validate exit', r.returncode)
