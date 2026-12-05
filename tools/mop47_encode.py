#!/usr/bin/env python3
"""mop47_encode.py — Mop-up-47: Soviet 1981 city-level DST, Pass A verdict.

Pass A (hidden_files/mop47-A-findings.json) REFUTED the banked plan
(mop15-bank-city-level-1981-dst): the five cities were NOT at +4/+6 before
Apr 1981. Nauka i Zhizn 1981-03 (contemporary) says the Oct-1981 "time
violators" skipped the fall-back "so that the districts ENTER their decree
time" — entering, not remaining in, decree time; Trud Feb 1982 (State
Commission) confirms the +04/+06 winter-1981-82 levels, which are
arithmetically impossible from a +4/+6 base under the universal Apr-1981
spring-forward ("strelki vsekh chasov"). The cities were at +3/+5, sprang
with the zone rows on 1981-04-01, skipped the 1981-10-01 fall-back (entering
decree time), skipped the 1982-04-01 forward, and fell back with the zone on
1982-10-01 (restoring the pre-Oct-1981 regime).

Therefore NO new 1981 rows are added. This script:
  - rewrites the five 1981 fall no-op notes to the corrected model and
    upgrades them probable -> certain (Nauka i Zhizn contemporary plan +
    State Commission retrospective confirmation = two independent
    contemporary sources);
  - upgrades tyumen-ru's 1982-03-31 no-op probable -> certain;
  - enriches the src_ni_zhizn_1981_03 registry note with the violator passage.
The pre-1981 +4->+3 / +6->+5 decree-hour abolition remains unlocated and is
banked as a new research item (m47-abolition-pre1981); the researched 1930/1957
rows stand, and the merged-chain breaks at the 1981 spring instants honestly
mark the missing abolition rows.
"""
import json
import os

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CITIES = os.path.join(DB, "data", "cities.json")
ZONES = os.path.join(DB, "data", "zones.json")
REG = os.path.join(DB, "sources", "registry.json")

NIZH = "src_ni_zhizn_1981_03"
TRUD = "src_trud_1982_popravka"

FALL_NOTE_TPL = (
    "Cancels the seed's 1981-10-01 fall-back row ({zfall}): no fall-back occurred — "
    "the city stayed at {summer}. CORRECTED MODEL (mop-up-47): the city was at {base} "
    "before 1981-04-01, sprang to {summer} with the seed's 1981-04-01 spring row "
    "({zspring}, universal per Nauka i Zhizn 1981-03: 'strelki vsekh chasov'), and skipped "
    "the fall-back, thereby ENTERING decree time (Nauka i Zhizn: the Oct-1981 'time "
    "violators' would not move hands back 'so that the districts enter their decree "
    "time' — entering, not remaining in, decree time). A {base} base with a universal "
    "spring would have put the city at {dst} in winter 1981-82, contradicting Trud Feb "
    "1982 (State Commission), which reports {summer}; the db's own post-1982 chain returns "
    "the city to {base} via the zone row, incoherent under a continuous-{summer} model. "
    "The {summer}->{base} decree-hour abolition between {since} and 1981 is UNLOCATED "
    "(banked research item m47-abolition-pre1981; tertiary 'by 1973' claim unverified) — "
    "the researched {since} {summer} row stands, and the merged-chain break at {zspring} "
    "honestly marks the missing row. Corroboration: the State Commission's updated "
    "violator list (Trud Feb 1982) names {region}; the 1982-04-01 forward was likewise "
    "skipped (existing no-op). Local form: 1981-10-01 00:00 at {summer}, no change; "
    "at_utc = {at} (seed's fall-back instant), replacing the seed row. "
    "[Supersedes the mop-up-15 note's 1981-spring premise (a {summer}->{dst} excursion "
    "and back), refuted by Pass A findings hidden_files/mop47-A-findings.json; the no-op "
    "itself is unchanged, certainty raised probable->certain.]"
)

CITIES_PLAN = {
    "kazan-ru": dict(region="Tatar ASSR", since="1930", base="+03", summer="+04",
                     dst="+05", zspring="1981-03-31T21:00:00Z",
                     zfall="14400->10800", at="1981-09-30T20:00:00Z"),
    "nizhny-novgorod-ru": dict(region="Gorky oblast", since="1930", base="+03",
                     summer="+04", dst="+05", zspring="1981-03-31T21:00:00Z",
                     zfall="14400->10800", at="1981-09-30T20:00:00Z"),
    "dzerzhinsk-ru": dict(region="Gorky oblast", since="1930", base="+03",
                     summer="+04", dst="+05", zspring="1981-03-31T21:00:00Z",
                     zfall="14400->10800", at="1981-09-30T20:00:00Z"),
    "penza-ru": dict(region="Penza oblast", since="1930", base="+03", summer="+04",
                     dst="+05", zspring="1981-03-31T21:00:00Z",
                     zfall="14400->10800", at="1981-09-30T20:00:00Z"),
    "tyumen-ru": dict(region="Tyumen oblast", since="1957", base="+05", summer="+06",
                     dst="+07", zspring="1981-03-31T19:00:00Z",
                     zfall="21600->18000", at="1981-09-30T18:00:00Z"),
}


def main():
    cities = json.load(open(CITIES))
    zones = json.load(open(ZONES))
    reg = json.load(open(REG))
    n_before = len(cities) - (1 if "_note" in cities else 0)

    for ck, p in CITIES_PLAN.items():
        c = cities[ck]
        o = next(r for r in c["overrides"] if r["at_utc"] == p["at"])
        assert o["offset_before_s"] == o["offset_after_s"], (ck, "not a no-op")
        assert o["certainty"] == "probable", (ck, o["certainty"])
        assert o["source"] == TRUD, (ck, o["source"])
        o["note"] = FALL_NOTE_TPL.format(**p)
        o["certainty"] = "certain"
        print(ck, p["at"], "note rewritten, probable->certain")

    # tyumen 1982 spring no-op: probable -> certain
    t = cities["tyumen-ru"]
    o82 = next(r for r in t["overrides"] if r["at_utc"] == "1982-03-31T19:00:00Z")
    assert o82["certainty"] == "probable"
    o82["certainty"] = "certain"
    o82["note"] = o82["note"].rstrip() + (
        " [Mop-up-47: upgraded probable->certain; the State Commission's updated list "
        "(Trud Feb 1982) names Tyumen oblast among the no-spring-forward-1982 regions, "
        "corroborating the no-change.]")
    print("tyumen-ru 1982-03-31T19:00:00Z probable->certain")

    # registry: enrich the Nauka i Zhizn note with the violator passage
    e = reg[NIZH]
    assert "1981" in e["title"]
    e["note"] = e["note"].rstrip() + (
        " [Mop-up-47: the violator passage ('1 oktyabrya nyneshnego goda strelki "
        "vozvrashchat ne budut, chtoby rayony voshli v svoe dekretnoe vremya') is the "
        "contemporary evidence for the Oct-1981 no-fall-back in Tatar ASSR, Gorky/Penza "
        "oblasts, Tyumen oblast and the other listed regions; the State Commission's "
        "updated list (Trud Feb 1982) confirms retrospectively. Used to correct the "
        "mop15 1981 model: the cities entered (not remained in) decree time in Oct 1981.]")
    print("registry src_ni_zhizn_1981_03 note enriched")

    # merged-chain check: no NEW breaks (the 1981-spring breaks are pre-existing
    # markers of the missing abolition rows; kazan et al keep their 1921 break)
    def breaks(city):
        merged = {r["at_utc"]: r for r in zones[city["default_zone"]]["transitions"]}
        for r in city["overrides"]:
            merged[r["at_utc"]] = r
        seq = [merged[k] for k in sorted(merged)]
        prev, out = None, []
        for r in seq:
            if r["offset_before_s"] is not None and prev is not None:
                if r["offset_before_s"] != prev:
                    out.append(r["at_utc"])
            prev = r["offset_after_s"]
        return out

    pre_existing = {
        "kazan-ru": ["1921-02-14T19:00:00Z", "1981-03-31T21:00:00Z"],
        "nizhny-novgorod-ru": ["1921-02-14T19:00:00Z", "1981-03-31T21:00:00Z"],
        "dzerzhinsk-ru": ["1921-02-14T19:00:00Z", "1981-03-31T21:00:00Z"],
        "penza-ru": ["1921-02-14T19:00:00Z", "1981-03-31T21:00:00Z"],
        "tyumen-ru": ["1981-03-31T19:00:00Z"],
    }
    for ck, allowed in pre_existing.items():
        b = breaks(cities[ck])
        new = [x for x in b if x not in allowed]
        assert not new, (ck, "NEW chain breaks:", new)
        print(ck, "breaks:", b)

    n_after = len(cities) - (1 if "_note" in cities else 0)
    assert n_after == n_before, (n_before, n_after)

    with open(CITIES, "w") as f:
        json.dump(cities, f, indent=1, ensure_ascii=False)
        f.write("\n")
    with open(REG, "w") as f:
        json.dump(reg, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("cities:", n_before, "->", n_after, "(no count change); registry note updated")

    entry = """## [0.88.0] - 2026-10-19

Mop-up-47 (forty-seventh small-town/uncertainty gap-filling chunk; Soviet 1981 city-level DST) via 1 research pass, all primary/PD/facts-only sources. 793 cities (+0), 1293 sources (+0). 0 new rows; 5 notes rewritten + 6 certainty upgrades (probable->certain); 0 new merged-chain breaks; validate 13/13.

- **Pass A REFUTED the banked plan — the bank item's premise was wrong, so nothing was encoded.** The bank (mop15-bank-city-level-1981-dst) assumed kazan/nizhny-novgorod/dzerzhinsk/penza sat at +4 and tyumen at +6 before Apr 1981, planning +4->+5/+6->+7 spring rows. The evidence says otherwise: Nauka i Zhizn No.3/1981 (contemporary) reports the Oct-1981 "time violators" would not move hands back "so that the districts ENTER their decree time" — entering, not remaining in, decree time; Trud Feb 1982 (State Commission) confirms the +04/+06 winter-1981-82 levels, which are arithmetically impossible from a +4/+6 base under the universal Apr-1981 spring-forward ("strelki vsekh chasov"); and the db's own post-1982 chain returns these cities to +3/+5 via the zone rows, incoherent under a continuous-+4/+6 model. Correct model: the cities were at +3/+5, sprang with the zone rows on 1981-04-01 (no city rows needed), skipped the 1981-10-01 fall-back (the existing no-ops, now certain), skipped the 1982-04-01 forward (existing no-ops), and fell back with the zone on 1982-10-01. Findings: hidden_files/mop47-A-findings.json. The bank item is closed as refuted-corrected.
- **New bank item: the pre-1981 decree-hour abolition is unlocated.** The cities held +4 (1930, SNK decree-time, probable) / +6 (1957, probable), but the 1981 evidence requires +3/+5 immediately before Apr 1981 — so +4->+3 (Tatar ASSR, Gorky oblast, Penza oblast) and +6->+5 (Tyumen oblast) abolition rows are missing, date and authority unknown (tertiary "by 1973" claim unverified). The researched 1930/1957 rows stand; the merged-chain breaks at 1981-03-31T21:00Z (Europe/Moscow +4 cities) and 1981-03-31T19:00Z (tyumen-ru) honestly mark the missing rows. Banked as m47-abolition-pre1981.
- **Certainty upgrades (6):** the five 1981-09-30 no-fall-back no-ops probable->certain — the no-fall-back fact now rests on two independent contemporary sources (Nauka i Zhizn pre-event plan + State Commission retrospective list naming Tatar ASSR, Gorky/Penza/Tyumen oblasts); tyumen-ru's 1982-03-31 no-op probable->certain (State Commission list names Tyumen oblast). Notes rewritten to the corrected model, superseding the mop-up-15 "1981-spring-premise" paragraphs.
- **Also verified:** the 1981-83 00:00-local hour convention (Nauka i Zhizn "rovno v 0 chasov"; Latvian SSR Act No.35: Apr 1 0:00 = Mar 31 21:00Z); the 2:00/3:00 in the surviving decree text is the 1984 amendment No.967, not 1981 practice. The ~24-city 1982 Trud sweep cities and the Evenk/Khatanga violators needed no changes (their +3/+7 bases were already correct). The single-sided 1981 Kazakhstan zone rows have no city-level divergences behind them.
- Encoder: tools/mop47_encode.py.

"""
    chlog = os.path.join(DB, "CHANGELOG.md")
    with open(chlog) as f:
        old = f.read()
    with open(chlog, "w") as f:
        f.write(entry + old)
    print("CHANGELOG 0.88.0 written")


if __name__ == "__main__":
    main()
