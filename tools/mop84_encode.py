"""Mop-up-84: add uniao-da-vitoria-pr (twin city of porto-uniao-sc).

União da Vitória (PR) and Porto União (SC) were a single settlement split
on 5 Sep 1917 after the Contestado War; they form one urban nucleus across
the Iguaçu. Both sit in the America/Sao_Paulo seed zone, so União da
Vitória takes Porto União's override set, with its own T11 longitude LMT
(lon -51.086 -> round(-51.086*240) = -12261s) and a Paraná-adapted scope
note on the 1963 cancel row (Decreto 52.700/1963 covered SP, RJ, Guanabara,
MG, ES only; Paraná, like Santa Catarina, was not covered). No new
sources: all four citations are already in the registry.
"""
import json, os

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CITIES = os.path.join(DB, "data", "cities.json")

with open(CITIES, encoding="utf-8") as f:
    data = json.load(f)

before = len([k for k in data if k != "_note"])
assert "uniao-da-vitoria-pr" not in data, "city already exists"
assert "porto-uniao-sc" in data

pu = data["porto-uniao-sc"]["overrides"]
assert len(pu) == 6, f"porto-uniao-sc row count changed: {len(pu)}"

def row(at, ob, oa, ab, aa, kind, cert, src, note):
    return {"at_utc": at, "offset_before_s": ob, "offset_after_s": oa,
            "abbr_before": ab, "abbr_after": aa, "kind": kind,
            "certainty": cert, "source": src, "note": note}

overrides = [
    row("-9999-01-01T00:00:00Z", None, -12261, None, "LMT", "lmt",
        "estimated", "src_t11_lmt_longitude",
        "T11 longitude-derived LMT backfill: União da Vitória initial state set "
        "to per-city LMT -3:24:21 (longitude 51.086°W; method: round(lon x 240) s); "
        "the seed's America/Sao_Paulo reference-meridian LMT is -3:06:28; replaces "
        "the seed's initial state. Estimated fallback."),
    row("1914-01-01T03:06:28Z", -12261, -10800, "LMT", "-03", "lmt",
        "estimated", "src_t11_lmt_longitude",
        "T11: União da Vitória LMT -3:24:21 -> -3:00:00 -03 at the seed's "
        "America/Sao_Paulo instant 1914-01-01T03:06:28Z (the seed's local "
        "wall-clock time there was 00:00:00; replaces the seed's "
        "reference-meridian row; the seed instant is kept for chain continuity). "
        "Estimated fallback."),
    row("1963-10-23T03:00:00Z", -10800, -10800, "-03", "-03", "dst",
        "certain", "src_br_decree_52700_1963",
        "Seed starts DST here per tzdata America/Sao_Paulo modeling of Decreto "
        "52.700/1963. Cancelled: 52.700 art. 1 limited the 23 Oct 1963 start to "
        "SP, RJ, Guanabara, MG, ES; Paraná was not covered, so no transition "
        "occurred here. True start emitted at 1963-12-09T03:00:00Z per Decreto "
        "53.071/1963. Mirrors porto-uniao-sc (twin city across the Iguaçu)."),
    row("1963-12-09T03:00:00Z", -10800, -7200, "-03", "-02", "dst",
        "certain", "src_br_decree_53071_1963",
        "Decreto 53.071/1963 art. 1: 'hora de verao' national from 0h 9 Dec 1963 "
        "(local -03:00), clocks +60 min. 0:00 Dec 9 at -03:00 = "
        "1963-12-09T03:00:00Z."),
    row("1966-03-01T02:00:00Z", -7200, -7200, "-02", "-02", "standard",
        "disputed", "src_br_decree_57843_1966",
        "Seed ends 1965/66 DST here (midnight local). Decreto 57.843/1966 art. 2 "
        "sets the 1966 end 'a uma hora' (1:00 local DST = 03:00Z), so this seed "
        "transition is cancelled; the true end is emitted at "
        "1966-03-01T03:00:00Z. Disputed: decree literal reading vs tzdata "
        "modeling (Rule Brazil 1966 Mar 1 0:00); tzdata is internally "
        "inconsistent, modeling the identical 'a uma hora' formula of Decreto "
        "27.998/1950 as 1:00 wall (03:00Z)."),
    row("1966-03-01T03:00:00Z", -7200, -10800, "-02", "-03", "standard",
        "disputed", "src_br_decree_57843_1966",
        "Decreto 57.843/1966 art. 2: 1965/66 'hora de verao' ends 1 Mar 1966 "
        "'a uma hora' (1:00 local DST, UTC-2), clocks back 60 min to 0:00 legal "
        "time. Local 1:00 Mar 1 at -02:00 = 1966-03-01T03:00:00Z. Disputed vs "
        "seed 02:00Z; see cancel note."),
]

data["uniao-da-vitoria-pr"] = {
    "name": "União da Vitória",
    "country": "BR",
    "admin1": "Paraná",
    "lat": -26.230,
    "lon": -51.086,
    "geonames_id": None,
    "default_zone": "America/Sao_Paulo",
    "overrides": overrides,
}

with open(CITIES, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)

after = len([k for k in data if k != "_note"])
print(f"cities before={before} after={after} new_rows={len(overrides)}")
assert after == before + 1
