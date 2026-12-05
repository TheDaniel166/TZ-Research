"""Mop-up-199 encoder (2026-11-07): t9b-m4 remainder, online legs
(continuation of mop-up-198's ranked open list, items 1-6).

All primary/PD/facts-only. Coordinator + 3 research passes (text);
parent verified the headline finding firsthand from the scanned
resolution before encoding.

RESULT: 0 new rows; 1 certainty upgrade (khartoum-sd 2017-10-31
probable -> certain); 811 keys (810 cities, +0); sources 1665 -> 1666
(+1); 1 registry note append.

HEADLINE -- SUDAN RESOLUTION 352/2017 FULL TEXT RECOVERED: the
resolution had sat in the public IANA tz-list archive since 18 Oct
2017 as a RAR attachment to NTC Director-General Yahia Abdalla's
email (message 025333, cited in tzdata all along; prior passes never
extracted the RAR). Parent downloaded the RAR, extracted the 5 PDFs
(the resolution + NTC letters 862-865) and read the resolution scan
firsthand (rendered page image + Arabic OCR cross-check). Dated
28 Sep 2017 (8 Muharram 1439), session 19/2017, citing Transitional
Constitution 2005 Art. 72 (amended 2016), Republican Decree 21/2017,
National Dialogue recommendation 67. Clause 1: delay the clock 60
minutes (+03 to +02). Clause 2: effective "from 12:00 midnight on
the evening of the thirty-first of October 2017" — i.e.
2017-10-31T21:00:00Z, exactly the instant already encoded on
khartoum-sd — so the "hour unpinned" caveat from mop-198 is resolved
by primary source. NTC letter 862 (11 Oct 2017, to the operators)
independently states the same instant ("from 12 o'clock in the
evening of 31/10/2017") — the second official attestation beyond
CBOS. Clause 3 (summer/winter time in government offices) is
unimplemented boilerplate: no dates, no mechanism, no evidence of
implementation — NOT encoded. Sudan Gazette issue number/date still
unlocated (low priority now — the resolution text itself is the
primary source).

- PASS A (Sudan + Egypt, text): breakthrough above. Egypt: no
  standing-law gazette issue number/date verified for any of
  51/1982, 4/1985, 141/1988 or 14/1995; the 47/1988-vs-141/1988
  conflict produced no new evidence, mop-197 stands; press is
  unreliable on law numbers (the 2023 DST law is cited as both
  No. 24 and No. 34 in different outlets). Egypt 1984 Ramadan break
  still unevidenced; CEDEJ docs 824028/11341 article text still not
  openly served (5th consecutive blocked run).
- PASS B (Tunisia May 1943 + FOG partners, text): honest negative.
  The Journal officiel du commandement en chef francais (Feb-May
  1943) is not digitised anywhere found; the only located copy is
  the photocopy recueil in F/60MLI/23 boite 26, physical at
  Pierrefitte-sur-Seine (27 May 1943 issue anchor re-confirmed).
  Gallica holds only the successor CFLN JORF from 10 Jun 1943; JORT
  online coverage starts 1957. BOZP 1918/1924: no FOG partner
  catalogue returned an indexed record (search-index negatives only
  — live-browser direct searches still needed). Bonus: Fondation
  Casablanca holds BOZP vols 23-43 only — definitive negative for
  1918/1924 there (vol.1=1913 year mapping remains an inference from
  a Wikipedia lead — verify against a physical V.23 cover date
  before relying on it).
- PASS C (Tangier + Ceuta support, text): honest negative with
  verifications. AHP Cadiz email informacion.ahp.ca.ccul@
  juntadeandalucia.es now VERIFIED on the current Junta page
  (mop-198's caveat discharged); the draft enquiry is carried
  unchanged, still unsent, awaiting Daniel's approval. Dutch
  2.05.120 verified with full finding-aid PDF (Tangier Control
  Committee / Legislative Assembly minutes, inv.nrs. 2-62,
  physical-only; "heure"/"GMT"/"Greenwich"/"zomertijd" all
  negative). 675PO/D inventory text still unrecovered (link target
  unexposed on a second crawl — needs a live-browser leg).
  675PO/E/12 confirmed (Bulletin officiel de la zone, Apr 1946-Feb
  1956, physical-only; E inventory searched, zero "heure"/"GMT").
  Corrections: 2.05.69 is a broader access (the Tangier consulate
  is one section, not the whole); BVPH path 223607 is an
  unidentified Catholic periodical, not El Correo de Cadiz. BNE
  Hemeroteca Digital re-verified negative for El Correo de Cadiz.
  New leads: Kew FO 174/348-359 (1946-1948, ex-FO 994); Dutch
  2.05.119 and 2.05.211. Distractor flag: the French-Protectorate
  June 1950 DST decree is not Tangier evidence.

ENCODING:
- khartoum-sd: 2017-10-31T21:00:00Z row (10800 -> 7200, EAT -> CAT,
  kind decree) certainty probable -> certain, source ->
  src_sudan_resolution_352_2017, note rewritten with the primary
  recovery. No timeline change.
- Registry: +1 source (src_sudan_resolution_352_2017) + 1 note
  append (src_cbos_sudan_352_2017: full text now located, hour
  pinned).
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, "data/cities.json")
reg_p = os.path.join(DB, "sources/registry.json")
zones_p = os.path.join(DB, "data/zones.json")

cities = json.load(open(cities_p, encoding="utf-8"))
reg = json.load(open(reg_p, encoding="utf-8"))
zones = json.load(open(zones_p, encoding="utf-8"))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
n_over_before = sum(len(v.get("overrides", [])) for k, v in cities.items()
                    if k != "_note")
assert n_keys_before == 811, n_keys_before
assert n_cities_before == 810, n_cities_before
assert n_reg_before == 1665, n_reg_before
print("pre-run: keys %d cities %d sources %d overrides %d"
      % (n_keys_before, n_cities_before, n_reg_before, n_over_before))

# ================= Registry: 1 new source =================
NEW_SOURCES = {
    "src_sudan_resolution_352_2017": {
        "id": "src_sudan_resolution_352_2017",
        "title": "Sudan Cabinet Resolution No. 352 of 2017 (full text) and NTC implementation letters 862-865, via IANA tz-list archive",
        "url": "https://mm.icann.org/pipermail/tz/2017-October/025333.html",
        "license": "Sudanese government document (Cabinet resolution + NTC regulator correspondence), reproduced via the public IANA tz mailing-list archive (mm.icann.org, public mailing-list archive). The tzdata africa file itself is public domain (IANA tzdb). Facts cited, no prose copied",
        "attribution": "Republic of the Sudan, Presidency of the Cabinet; IANA tz mailing-list archive",
        "note": (
            "Mop-up-199 (2026-11-07): full text of Cabinet Resolution No. 352"
            " of 2017 recovered from the public IANA tz-list archive —"
            " message 18 Oct 2017 from NTC Director-General Yahia Abdalla"
            " (https://mm.icann.org/pipermail/tz/2017-October/025333.html),"
            " RAR attachment"
            " 'SudanGovdecisionforchangeoftimetobeGMT2-0001.rar' ("
            "http://mm.icann.org/pipermail/tz/attachments/20171018/a9cc744d/"
            "SudanGovdecisionforchangeoftimetobeGMT2-0001.rar). Parent"
            " downloaded the RAR, extracted the 5 PDFs (the resolution +"
            " NTC letters 862-865 to Sudatel/MTN/Canar/Zain) and read the"
            " resolution scan firsthand (page image + Arabic OCR"
            " cross-check). Dated 28 Sep 2017 (8 Muharram 1439), session"
            " 19/2017, citing Transitional Constitution 2005 Art. 72"
            " (amended 2016), Republican Decree 21/2017, National Dialogue"
            " recommendation 67. Clause 1: delay the clock 60 minutes"
            " (+03 to +02). Clause 2: effective 'from 12:00 midnight on"
            " the evening of the thirty-first of October 2017'"
            " (من الساعة الثانية عشرة من مساء الحادي والثلاثين من أكتوبر"
            " ٢٠١٧م) = 2017-10-31T21:00:00Z. NTC letter 862 (11 Oct 2017)"
            " independently states the same instant (من الساعة الثانية"
            " عشرة من مساء يوم 2017/10/31م). Clause 3 (summer/winter time"
            " in government offices) is unimplemented boilerplate — no"
            " dates, no mechanism, no evidence of implementation, NOT"
            " encoded. Sudan Gazette issue number/date still unlocated"
            " (low priority now). This source supersedes the 'hour not"
            " pinned' caveat on src_cbos_sudan_352_2017."
        ),
    },
}
for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    reg[sid] = entry

# ================= Registry note append =================
def _upgrade(sid, marker, text):
    e = reg[sid]
    assert marker not in e.get("note", ""), sid
    e["note"] = e.get("note", "") + text

_upgrade("src_cbos_sudan_352_2017", "Mop-up-199", (
    " Mop-up-199 (2026-11-07): the full text of Resolution 352/2017 has"
    " now been located — see src_sudan_resolution_352_2017 (IANA tz-list"
    " RAR attachment, read firsthand from the scan). Clause 2 pins the"
    " hour: 12:00 midnight on the evening of 31 October 2017 ="
    " 2017-10-31T21:00:00Z, exactly the seed instant. The 'hour NOT"
    " pinned' caveat in this note is therefore superseded; the"
    " khartoum-sd row is now certain. The Sudan Gazette issue"
    " number/date remains unlocated."
))

# ================= City change =================
# --- khartoum-sd: certainty upgrade on the 2017 provenance row ---
khartoum = cities["khartoum-sd"]
row = next(o for o in khartoum["overrides"]
           if o["at_utc"] == "2017-10-31T21:00:00Z")
assert row["certainty"] == "probable", row["certainty"]
assert row["source"] == "src_cbos_sudan_352_2017", row["source"]
assert row["offset_before_s"] == 10800 and row["offset_after_s"] == 7200
row["certainty"] = "certain"
row["source"] = "src_sudan_resolution_352_2017"
row["note"] = (
    "Mop-up-199 (coordinator + 3 research passes, 2026-11-07; parent"
    " verified firsthand from the scan): CERTAINTY UPGRADE, not a new"
    " row. The mop-198 probable provenance-annotation row is promoted"
    " to certain. Full text of Cabinet Resolution No. 352 of 2017"
    " recovered from the public IANA tz-list archive (message 18 Oct"
    " 2017, NTC Director-General Yahia Abdalla; RAR attachment). Dated"
    " 28 Sep 2017 (8 Muharram 1439), session 19/2017, citing"
    " Transitional Constitution 2005 Art. 72 (amended 2016), Republican"
    " Decree 21/2017, National Dialogue recommendation 67. Clause 1:"
    " delay the clock 60 minutes (+03 to +02). Clause 2: effective"
    " 'from 12:00 midnight on the evening of the thirty-first of"
    " October 2017' = 2017-10-31T21:00:00Z — exactly the already-encoded"
    " instant, so the 'hour unpinned' caveat is resolved by primary"
    " source (clause-2 line read directly from the scanned resolution:"
    " من الساعة الثانية عشرة من مساء الحادي والثلاثين من أكتوبر"
    " ٢٠١٧م). NTC letters 862-865 (11 Oct 2017, to Sudatel/MTN/Canar/"
    " Zain) independently state the same instant — the second official"
    " attestation beyond CBOS. Clause 3 (summer/winter time in"
    " government offices) is unimplemented boilerplate: no dates, no"
    " mechanism, no evidence of implementation — NOT encoded. Sudan"
    " Gazette issue number/date still unlocated (low priority now)."
    " (src_sudan_resolution_352_2017.)"
)

# ================= Validation =================
for k, v in cities.items():
    if not isinstance(v, dict):
        continue
    ovs2 = v.get("overrides", [])
    ats = [o["at_utc"] for o in ovs2]
    assert len(ats) == len(set(ats)), (k, "duplicate at_utc")
    assert ats == sorted(ats), (k, "overrides not sorted")
    for o in ovs2:
        srcs = o["source"] if isinstance(o["source"], list) else [o["source"]]
        for s in srcs:
            assert s in reg, (k, o["at_utc"], s)
        assert o["certainty"] in ("certain", "probable", "estimated",
                                  "disputed"), o
        assert o["kind"] in ("lmt", "standard", "dst", "double_dst", "war",
                             "decree", "admin"), o


def merged_chain(zone_name, city):
    merged = {}
    for t in zones[zone_name]["transitions"]:
        merged[t["at_utc"]] = dict(t)
    for o in city["overrides"]:
        merged[o["at_utc"]] = dict(o)
    rows_sorted = [merged[k] for k in sorted(merged)]
    prev = None
    for r in rows_sorted:
        if prev is not None:
            assert r["at_utc"] > prev["at_utc"], r
            assert r["offset_before_s"] == prev["offset_after_s"], (
                zone_name, r["at_utc"], r["offset_before_s"],
                prev["offset_after_s"])
        prev = r
    return len(rows_sorted)


chain_khartoum = merged_chain("Africa/Khartoum", cities["khartoum-sd"])

with open(cities_p, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=1)
with open(reg_p, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=1)

# Re-verify on disk.
cities2 = json.load(open(cities_p))
reg2 = json.load(open(reg_p))
assert len(cities2) == n_keys_before, (len(cities2), n_keys_before)
assert sum(1 for v in cities2.values() if isinstance(v, dict)) == n_cities_before
n_over = sum(len(v.get("overrides", [])) for k, v in cities2.items()
             if k != "_note")
assert n_over == n_over_before, (n_over, n_over_before)
assert len(reg2) == n_reg_before + 1, (len(reg2), n_reg_before)
k2 = cities2["khartoum-sd"]
row2 = next(o for o in k2["overrides"]
            if o["at_utc"] == "2017-10-31T21:00:00Z")
assert row2["offset_before_s"] == 10800 and row2["offset_after_s"] == 7200
assert row2["certainty"] == "certain"
assert row2["source"] == "src_sudan_resolution_352_2017"
assert "src_sudan_resolution_352_2017" in reg2
assert "Mop-up-199" in reg2["src_cbos_sudan_352_2017"]["note"]
print("mop-up-199 encode OK: 0 new rows; 1 certainty upgrade (khartoum-sd"
      " 2017-10-31 probable->certain) + 1 registry note append; cities"
      " %d; sources %d; overrides %d; chain Khartoum %d"
      % (len(cities2), len(reg2), n_over, chain_khartoum))

# Regenerate ATTRIBUTIONS.md (registry changed by +1 source).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
