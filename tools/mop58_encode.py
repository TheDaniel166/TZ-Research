#!/usr/bin/env python3
"""Mop-up-58 encoder: T7b Siberia/Far East followups
(m14-novosibirsk-1993-vedomosti, m14-novosibirsk-adoption-hour,
 m14-chukotka-1982-primary, m14-okha-1945-step,
 m14-sakha-2011-implementation-act, m14-tomponsky-2003-act,
 m14-altai-krai-1995-no35, m14-fer-kolchak-time,
 m14-kulunda-slavgorod-1957).

Research: 1 coordinator + 3 research subagents (findings:
hidden_files/mop58-A/B/C-findings.json, mop58-findings.json) + 3
live-browser sessions by the run agent (vedomosti.sfo.ru DNS dead;
docs.cntd.ru network-blocked; akzs.ru reachable but no 1995 documents).

Changes:
- novosibirsk-ru: replace the 1919-12-14T00:28:20Z override (admitted
  Shanks-artifact 06:00 framing) with 1919-12-13T22:28:20Z (04:00 local at
  LMT 5:31:40 = 19900s -> 13 Dec 22:28:20Z; the State Archive of Novosibirsk
  Oblast's verified capture time "by 4:00 AM on 14 December 1919").
  Add a +07->+07 no-op at 1919-12-14T00:28:20Z neutralizing zone row
  Asia/Novosibirsk transitions/1 for this city (replacement semantics).
  Certainty stays estimated; no civil-time decree exists.
- khandyga-ru: add a city-level override at 2003-12-31T15:00:00Z (+09->+10)
  downgrading the instant from the zone's 'certain' to 'estimated': it is
  Eggert's self-described 'wild guess' ("no doubt wrong, but we have no
  better info"); the Sakha Government resolution is still unlocated.
- Register 3 sources: src_mop58_nso_archive100 (PD, archive centenary
  publication), src_tzdata_europe (PD, tzdata europe file), and
  src_mop58_akzs_protocol2015 (PD, AKZS protocol corroborating the
  post-1995 summer/winter regime; resolution text still a live-browser lead).

Everything else: keep (Novosibirsk 1993 hour arithmetic now verified against
secondaries; Chukotka 1982 negative; Okha 1945 disputed row stands; Sakha
2011 instants/offsets already correct; Altai 1995 keeps seed instant;
FER/Kolchak negative; Kulunda/Slavgorod no primary — no rows).

Read-modify-write only. Verifies city-key count before/after and the
merged city timelines (replacement semantics) for the two touched cities.
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from compile_tzdata import regenerate_attributions  # noqa: E402

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CITIES = os.path.join(DB, "data", "cities.json")
ZONES = os.path.join(DB, "data", "zones.json")
REG = os.path.join(DB, "sources", "registry.json")

cities = json.load(open(CITIES, encoding="utf-8"))
zones = json.load(open(ZONES, encoding="utf-8"))
reg = json.load(open(REG, encoding="utf-8"))
n_cities_before = len([k for k in cities if not k.startswith("_")])
n_reg_before = len(reg)

# --- new sources -----------------------------------------------------------
reg["src_mop58_nso_archive100"] = {
    "id": "src_mop58_nso_archive100",
    "title": "Gosudarstvenny arkhiv Novosibirskoy oblasti — centenary publication (3rd brigade, 27th division entered Novo-Nikolayevsk by 4:00 AM 14.12.1919)",
    "url": "https://archive.nso.ru/sites/archive.nso.ru/wodby_files/files/page_100/100-letie",
    "license": "public-domain (RU Civ.Code art.1259) — official publication of a state archive; facts re-derived in own words",
    "attribution": "State Archive of Novosibirsk Oblast (Gosudarstvenny arkhiv Novosibirskoy oblasti), centenary publication",
    "note": (
        "Verified 2026-10-21 (mop-up-58): the publication states the 3rd brigade of the "
        "27th division entered Novo-Nikolayevsk 'by 4:00 AM on 14 December 1919'. Used to "
        "re-anchor the city's belt-time adoption estimate to 1919-12-13T22:28:20Z (04:00 "
        "at LMT 5:31:40 = 19900s). No civil-time decree located (Sibrevkom/press "
        "negative); certainty stays 'estimated'."
    ),
}
reg["src_tzdata_europe"] = {
    "id": "src_tzdata_europe",
    "title": "IANA tzdata 'europe' file — Asia/Khandyga and Asia/Ust-Nera sections (Eggert 'wild guess' comment on the 2003 Tomponsky move)",
    "url": "https://raw.githubusercontent.com/eggert/tz/main/europe",
    "license": "public domain (IANA tzdata)",
    "attribution": "IANA Time Zone Database ('europe' file)",
    "note": (
        "Used in mop-up-58 to downgrade the DB's 2003-12-31T15:00:00Z Tomponsky "
        "(Asia/Khandyga) +09->+10 instant from 'certain' to 'estimated': the file's own "
        "comment calls it Eggert's 'wild guess' ('no doubt wrong, but we have no better "
        "info'). Current upstream tzdata has since softened the guess further to "
        "year-precision '2004'. The Sakha Republic Government resolution behind the move "
        "remains unlocated (docs.cntd.ru, sakha.gov.ru, RSL, Garant, web.archive.org "
        "all negative)."
    ),
}
reg["src_mop58_akzs_protocol2015"] = {
    "id": "src_mop58_akzs_protocol2015",
    "title": "Altai Krai Legislative Assembly — protocol of the health-committee meeting of 24.11.2015 (protocol No. 02/4-01/15), historical overview of the krai's time regime",
    "url": "https://akzs.ru/news/100/62775",
    "license": "public-domain (RU Civ.Code art.1259) — official legislative-assembly publication; facts re-derived in own words",
    "attribution": "Altai Krai Legislative Assembly (akzs.ru)",
    "note": (
        "Verified 2026-10-21 via live browser (mop-up-58): the protocol's historical "
        "overview states Altai Krai has used summer/winter clock changes (UTC+7 summer, "
        "UTC+6 winter) since 1995. It does not give Resolution No.35's text, number, or "
        "hour clause — the 1995-05-27T16:00Z vs 1995-05-27T21:00Z hour dispute is NOT "
        "resolved. Corroborates the post-1995 season regime only."
    ),
}

# --- novosibirsk-ru: replace the 1919 adoption row ---------------------------
novo = cities["novosibirsk-ru"]
old = [o for o in novo["overrides"] if o["at_utc"] == "1919-12-14T00:28:20Z"]
assert len(old) == 1, old
o0 = old[0]
assert (o0["offset_before_s"], o0["offset_after_s"]) == (19900, 25200), o0
assert o0["certainty"] == "estimated" and o0["source"] == "src_ru_dec1919_59", o0

row_A = {
    "at_utc": "1919-12-13T22:28:20Z",
    "offset_before_s": 19900,
    "offset_after_s": 25200,
    "abbr_before": "LMT",
    "abbr_after": "+07",
    "kind": "lmt",
    "certainty": "estimated",
    "source": "src_mop58_nso_archive100",
    "note": (
        "Mop-up-58 (2026-10-21): re-anchored estimate. The State Archive of "
        "Novosibirsk Oblast's centenary publication verifies the 3rd brigade of the "
        "27th division entered Novo-Nikolayevsk 'by 4:00 AM on 14 December 1919'. "
        "Framed at the time then in use (LMT 5:31:40 = 19900s): 04:00 local = "
        "1919-12-13T22:28:20Z. Replaces the old 1919-12-14T00:28:20Z row whose 06:00 "
        "framing was an admitted Shanks artifact. No civil-time decree located "
        "(Sibrevkom/press searches negative), so certainty stays 'estimated'. T7b "
        "belt+1h framework unchanged: adoption is belt(+06)+1h = +07. In the merged "
        "chain this row precedes the zone's 1919-12-14T00:28:20Z row, which is "
        "neutralized by the +07->+07 no-op below (the city already adopted +07 at "
        "04:00, so the zone instant caused no change)."
    ),
}
row_B = {
    "at_utc": "1919-12-14T00:28:20Z",
    "offset_before_s": 25200,
    "offset_after_s": 25200,
    "abbr_before": "+07",
    "abbr_after": "+07",
    "kind": "lmt",
    "certainty": "estimated",
    "source": "src_mop58_nso_archive100",
    "note": (
        "Mop-up-58 (2026-10-21): no-op neutralizing zone row Asia/Novosibirsk "
        "transitions/1 (1919-12-14T00:28:20Z LMT->+06, the seed's Shanks-derived "
        "modeling of the SNK belt decree for the zone) for novosibirsk-ru: the city "
        "adopted belt+1h (+07) at 04:00 local on 14.12.1919 (row above), so no clock "
        "change occurred here at the zone instant. Kolchak-era civil time remains "
        "unattested."
    ),
}
novo["overrides"] = [o for o in novo["overrides"]
                     if o["at_utc"] != "1919-12-14T00:28:20Z"] + [row_A, row_B]
novo["overrides"].sort(key=lambda r: r["at_utc"])

# --- khandyga-ru: city-level certainty downgrade of the 2003 instant ---------
khand = cities["khandyga-ru"]
assert not any(o["at_utc"] == "2003-12-31T15:00:00Z" for o in khand["overrides"]), \
    "khandyga 2003 row already present"
khand["overrides"].append({
    "at_utc": "2003-12-31T15:00:00Z",
    "offset_before_s": 32400,
    "offset_after_s": 36000,
    "abbr_before": "+09",
    "abbr_after": "+10",
    "kind": "decree",
    "certainty": "estimated",
    "source": "src_iana_2026e",
    "note": (
        "Mop-up-58 (2026-10-21): HONEST CERTAINTY CORRECTION — the zone layer's "
        "'certain' on this +09->+10 Tomponsky-district instant is Paul Eggert's "
        "self-described 'wild guess' ('no doubt wrong, but we have no better info'; "
        "IANA tzdata 'europe' file, Asia/Khandyga section — src_tzdata_europe). The "
        "Sakha Republic Government resolution behind the move is still unlocated "
        "(docs.cntd.ru, sakha.gov.ru, RSL, Garant/ConsultantPlus excerpts, "
        "web.archive.org all negative). Instant and offsets kept unchanged; do NOT "
        "upgrade without the primary. Flag: current upstream tzdata has since "
        "softened the guess further, to year-precision '2004'."
    ),
})
khand["overrides"].sort(key=lambda r: r["at_utc"])

# --- verify ------------------------------------------------------------------
n_cities_after = len([k for k in cities if not k.startswith("_")])
assert n_cities_after == n_cities_before, (n_cities_before, n_cities_after)
for key in ("novosibirsk-ru", "khandyga-ru"):
    ats = [o["at_utc"] for o in cities[key]["overrides"]]
    assert len(ats) == len(set(ats)) and ats == sorted(ats), (key, ats)
    for o in cities[key]["overrides"]:
        for f in ("at_utc", "offset_before_s", "offset_after_s",
                  "abbr_before", "abbr_after", "kind", "source", "certainty"):
            assert f in o, (key, o["at_utc"], f)
        assert o["source"] in reg, (key, o["at_utc"], o["source"])


def merged_chain(city_key):
    """Replacement semantics: a city override at a zone instant replaces the
    zone row; otherwise the zone rows apply. Returns (at_utc, before, after,
    origin) sorted; None instant first."""
    items = {}
    for t in zones[cities[city_key]["default_zone"]]["transitions"]:
        items[t["at_utc"]] = (t["at_utc"], t["offset_before_s"],
                              t["offset_after_s"], "seed")
    for r in cities[city_key]["overrides"]:
        items[r["at_utc"]] = (r["at_utc"], r["offset_before_s"],
                              r["offset_after_s"], "ovr")
    return [items[k] for k in sorted(items)]


for key in ("novosibirsk-ru", "khandyga-ru"):
    chain = merged_chain(key)
    prev = None
    for at, before, after, origin in chain:
        if at == "-9999-01-01T00:00:00Z":
            prev = after
            continue
        assert before == prev, \
            f"{key} {at}: chain break, prev effective {prev} != offset_before {before}"
        prev = after
print("merged-chain checks: 0 breaks (novosibirsk-ru, khandyga-ru)")
print(f"cities: {n_cities_before} -> {n_cities_after}; "
      f"sources: {n_reg_before} -> {len(reg)}")
print(f"novosibirsk-ru overrides: 7 (1 replaced, 1 no-op added); "
      f"khandyga-ru overrides: 3 (1 downgrade added)")

# --- write -------------------------------------------------------------------
json.dump(reg, open(REG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(REG, "a", encoding="utf-8").write("\n")
json.dump(cities, open(CITIES, "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
open(CITIES, "a", encoding="utf-8").write("\n")
regenerate_attributions(DB)
print("wrote registry + cities; ATTRIBUTIONS.md regenerated")
