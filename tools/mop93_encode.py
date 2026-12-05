"""Mop-up-93 encoder (2026-10-25): Andorra 1940-46 (bank item m29-andorra-archives).

RESULT: HONEST NEGATIVE, 0 new facts, 1 disputed annotation row.
No primary or contemporary evidence was found for Andorra adopting CET on
1946-09-30, or for whether Andorra followed Spain's 1940 CET switch,
France's wartime changes, or stayed on WET through 1940-46:

- Text research (this run): web searches EN/FR/CA/ES returned only
  seed-derived compilations (Wikipedia 'Time in Andorra', 'adopted CET
  after WWII', sourced to TheTimeNow; timeanddate/timezones.de tables,
  both banned as data and both merely restating the seed) plus general
  WWII histories with no time content. The tzdata europe file carries NO
  comment, source, or Shanks note for Europe/Andorra at all (verified
  against the local tzdata cache, lines 815-820); per the tzdata header
  convention, pre-1990 data defaults to Shanks & Pottenger, which cites
  no sources. The seed's 1946-09-30 date matches no French 1946 change
  (France had none) and not Spain's 1946 DST end (1946-09-29); it
  coincides with the Canary Islands' -1->WET date, noted as coincidence,
  not mechanism.
- Live-browser pass (browser task, 2026-10-25 13:15-13:17 UTC):
  Aqui Radio Andorra year pages 1940/1941/1944/1945/1946 were read; they
  give programme clock times but NEVER state the reference meridian or
  time zone, so they cannot prove WET vs CET. The 1946 page's chronology
  jumps from 16 May 1946 to 2 Oct 1946 -- no 30 Sep 1946 entry. Gallica
  was Cloudflare-blocked (both SRU search and home page) and La
  Vanguardia's hemeroteca stopped at a human-verification check; both
  routes were stopped, not bypassed, and remain open for a future pass
  with non-bot-walled access.
- No Andorran legal instrument can exist for 1946: no Andorran gazette
  before BOPA 1989. Any adoption would have to be a General Council
  minute, a co-prince viguier act, or de-facto practice -- none located.

ENCODED (following the mop-up-85 Tunis precedent): 1 DISPUTED annotation
row on andorra-la-vella-ad restating the seed's 1946-09-30T00:00:00Z
WET->CET values exactly. Merged timeline UNCHANGED; this is NOT a
correction, it makes the doubt machine-readable: the seed instant is
unattested, not verified fact. No new registry sources (the row cites
the already-registered seed source src_iana_2026e; the negative evidence
lives in hidden_files/mop93-findings.json).

Small towns: no other Andorran locality encoded -- no divergence evidence
for any parish (Encamp, where Radio Andorra broadcast from, included);
all of Andorra is one time story, and it is unattested.

Findings: hidden_files/mop93-findings.json, mop93-summary.json.
"""

import json, os

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, 'data/cities.json')
reg_p = os.path.join(DB, 'sources/registry.json')

cities = json.load(open(cities_p))
reg = json.load(open(reg_p))
n_before = len(cities)
n_reg_before = len(reg)
assert n_before == 809, n_before
assert n_reg_before == 1478, n_reg_before
assert 'src_iana_2026e' in reg

entry = cities['andorra-la-vella-ad']
assert len(entry['overrides']) == 2, len(entry['overrides'])
# Existing rows end at 1900-12-31; the new row keeps strictly increasing order.
assert entry['overrides'][-1]['at_utc'] == '1900-12-31T23:53:56Z'

row = {
    "at_utc": "1946-09-30T00:00:00Z",
    "offset_before_s": 0,
    "offset_after_s": 3600,
    "abbr_before": "WET",
    "abbr_after": "CET",
    "kind": "decree",
    "source": "src_iana_2026e",
    "certainty": "disputed",
    "note": (
        "Mop-up-93 (m29-andorra-archives), 2026-10-25: DISPUTED annotation "
        "row restating the seed's Europe/Andorra 1946-09-30 WET->CET values "
        "exactly; merged timeline unchanged, NOT a correction. The seed "
        "instant is UNATTESTED: the tzdata europe file carries no comment, "
        "source, or Shanks note for Europe/Andorra (local tzdata cache, "
        "lines 815-820), so by the tzdata header convention it defaults to "
        "Shanks & Pottenger, which cites no sources. No Andorran legal "
        "instrument can exist for 1946 (no Andorran gazette before BOPA "
        "1989). The date matches no French 1946 change (France had none) "
        "and not Spain's 1946 DST end (1946-09-29); its coincidence with "
        "the Canary Islands' -1->WET date is noted, not a mechanism. "
        "Evidence checked this run: Aqui Radio Andorra year pages "
        "1940/1941/1944/1945/1946 give programme clock times but never "
        "state the reference meridian/time zone (1946 chronology jumps "
        "16 May -> 2 Oct 1946, no 30 Sep entry), so they prove neither "
        "WET nor CET; Gallica was Cloudflare-blocked and La Vanguardia's "
        "hemeroteca stopped at a human-verification check, both routes "
        "stopped not bypassed. OPEN ROUTES: Gallica French-press grids "
        "via non-bot-walled access, La Vanguardia Sep 1946, Arxiu "
        "Nacional / pre-1946 General Council minutes in person. "
        "See hidden_files/mop93-findings.json."
    ),
}
entry['overrides'].append(row)

json.dump(cities, open(cities_p, 'w'), indent=2, ensure_ascii=False)
open(cities_p, 'a').write('\n')

after = json.load(open(cities_p))
assert len(after) == n_before, (len(after), n_before)
assert len(after['andorra-la-vella-ad']['overrides']) == 3
print('mop93 encode OK: cities', n_before, '->', len(after),
      '; andorra overrides 2 -> 3; registry unchanged', n_reg_before)
