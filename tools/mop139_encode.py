#!/usr/bin/env python3
"""Mop-up-139 encoder (t9b-m4-spanish-protectorate, Tangier/Ifni scope leg).

Parent firsthand research only; the read-only BVPH live-browser leg
(browser-task:8ad094da-f9bd-5bf3-81a2-9fbbe82a5aae) was still running
at commit, so NO city row is created or changed on its account --
the supplement pattern of mop-up-131/134/137/138 applies.

This run's data changes are registry-only:
- src_un_tangier_statute_1923: Convention on the Organization of the
  Statute of the Tangier Zone (18 Dec 1923, as revised 25 Jul 1928),
  UN UNISPAL text. Article 8 (as excerpted in the UNISPAL listing):
  international agreements concluded by the Sultan extend to the
  Tangier Zone only with the consent of the Zone's International
  Legislative Assembly -- so French-zone Moroccan dahirs did NOT
  automatically apply to Tangier, and Tangier's pre-1940 clock history
  cannot be assumed from the Africa/Casablanca seed. Evidence grade:
  excerpt-level (UNISPAL listing read via search results, full text
  not yet read firsthand); no city row cites this source yet.
- src_un_tangier_agreement_1945: Anglo-French agreement for the
  re-establishment of the international administration of Tangier
  (Paris, Aug 1945). Handover of the Zone's administration from Spain
  to the Committee of Control on 11 Oct 1945, and a Committee review
  of all decrees/laws enacted 13 Jun 1940 - 11 Oct 1945 (repeal, amend
  or maintain) -- the archival route to deciding whether any
  Spanish-era Tangier clock decree survived. Same excerpt-level grade.

Also recorded (findings file only, NOT registered -- compiled tables
are leads only, never data):
- horlogeparlante/timeanddate list Tangier 1939/1940 transitions
  identical to the Africa/Casablanca seed (12 Sep 1939, 18 Nov 1939,
  25 Feb 1940). Consistent with Tangier tracking French Morocco
  pre-occupation, but both sites compile tzdata-derived tables, so
  this proves nothing and no row is written on it.
- Planesas (IGN Anuario 2013), read firsthand this run: zero mentions
  of Ifni, Tanger or protectorado (full-text find over the PDF) --
  confirming mop-up-132: its scope is peninsula + Balearics +
  Canaries only. Already registered (src_mop22d_planesas_ign_2013);
  no new source.

Encoding scaffold computed this run (findings file; NOT encoded --
it needs the BVPH leg's scope evidence first):
- IF Tangier followed the protectorate during the Spanish occupation
  (troops entered June 1940; annexation law Nov 1940; handover
  11 Oct 1945), its divergence from the Africa/Casablanca seed is
  exactly the four protectorate summer pairs 1942-1945 (advances
  1942-05-02T22:00Z, 1943-04-17T22:00Z, 1944-04-15T22:00Z,
  1945-04-14T22:00Z; restorations 1942-08-31T23:00Z,
  1943-10-01T23:00Z, 1944-09-30T23:00Z, 1945-09-29T23:00Z, all
  +01<->+02 on the tetouan-ma timeline). No entry/exit step is
  needed: both tracks were +01 at annexation (Casablanca from
  1940-02-25, Tetouan from 1940-03-16) and both were +01 after the
  Sep 1945 restoration, so Tangier would simply rejoin the seed at
  the seed's 1945-11-17T23:00Z +01->+00 row (which tetouan-ma
  cancels with a no-op, but tangier-ma would NOT cancel).
- Ifni (Spanish 6 Apr 1934 - 30 Jun 1969 retrocession) has no
  located time disposition in this run's web searches: no BOE/BOZP
  time order surfaced; its candidate tracks (peninsular
  Europe/Madrid, Canary Atlantic/Canary, Moroccan
  Africa/Casablanca) diverge from each other by up to 2h in
  1942-1946, so nothing is encoded on speculation. The BVPH leg
  was asked for any Ifni bulletin/disposition; the AOE's own
  bulletin (if digitized) is the remaining route.
"""
import json
import sys

BASE = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"


def main():
    cities_path = f"{BASE}/data/cities.json"
    before = json.load(open(cities_path))
    n_before = len(before)

    reg_path = f"{BASE}/sources/registry.json"
    reg = json.load(open(reg_path))
    new_sources = {
        "src_un_tangier_statute_1923": {
            "id": "src_un_tangier_statute_1923",
            "title": "Convention regarding the Organization of the Statute of the Tangier Zone (18 December 1923, as revised by the Agreement of 25 July 1928), UN UNISPAL text",
            "url": "https://www.un.org/unispal/document/auto-insert-211524/",
            "license": "United Nations official document; facts extracted, no prose copied",
            "attribution": "United Nations",
            "note": "Mop-up-139 (t9b-m4-spanish-protectorate, Tangier scope): Article 8 -- international agreements concluded by His Sharifian Majesty extend to the Tangier Zone only with the consent of the Zone's International Legislative Assembly (with the Algeciras-signatory exception). Consequence for this database: French-zone Moroccan time dahirs did NOT automatically apply to Tangier, so Tangier's pre-occupation clock history cannot be assumed from the Africa/Casablanca seed; it needs the Zone's own Assembly enactments. Evidence grade: UNISPAL listing excerpt read via search results; full statute text not yet read firsthand, so no city row cites this source yet. Tangier Statute in force 1 June 1925; Spain's dissatisfaction and the 1928 revision noted in the accompanying AJIL history.",
        },
        "src_un_tangier_agreement_1945": {
            "id": "src_un_tangier_agreement_1945",
            "title": "Anglo-French agreement for the re-establishment of the international administration of Tangier (Paris, August 1945), UN UNISPAL text",
            "url": "https://www.un.org/unispal/document/auto-insert-210697/",
            "license": "United Nations official document; facts extracted, no prose copied",
            "attribution": "United Nations",
            "note": "Mop-up-139 (t9b-m4-spanish-protectorate, Tangier scope): Spain hands the Zone's administration and archives to the Committee of Control on 11 October 1945; the Committee is to determine which decrees, laws and regulations enacted between 13 June 1940 and 11 October 1945 shall be repealed, amended or maintained. That Committee review is the archival route to deciding whether any Spanish-era Tangier clock decree survived into the restored international regime. Evidence grade: UNISPAL listing excerpt read via search results; full text not yet read firsthand, so no city row cites this source yet.",
        },
    }
    for k, v in new_sources.items():
        assert k not in reg, f"registry collision: {k}"
        reg[k] = v
    with open(reg_path, "w", encoding="utf-8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")

    # cities.json untouched: verify count did not move
    after = json.load(open(cities_path))
    assert len(after) == n_before, (n_before, len(after))

    sys.path.insert(0, f"{BASE}/tools")
    from compile_tzdata import regenerate_attributions
    regenerate_attributions(BASE)
    print(f"cities unchanged: {n_before}; registry {len(reg) - len(new_sources)} -> {len(reg)} (+{len(new_sources)})")


if __name__ == "__main__":
    main()
