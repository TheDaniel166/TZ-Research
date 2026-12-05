#!/usr/bin/env python3
"""Mop-up-153: t9b-m4-spanish-protectorate, BVPH renamed-gazette retry +
BOE Gazeta num. 263 scan firsthand + Garcia Valino cese resolution.

Outcome: NO row changes; the tetouan-ma 1956-07-01 estimated +01 -> +00
row is UNCHANGED (instant, offsets, certainty); only its note is
extended, one registry entry is corrected to its firsthand scan URL,
and one registry entry is added (Garcia Valino cese decree).

- Leg B (live browser + parent firsthand verification): BOE Gazeta
  num. 263, 19 Sep 1956, p. 6031 READ FIRSTHAND. The decree is the
  21 Aug 1956 renaming of the Direccion General de Marruecos y
  Colonias to Direccion General de Plazas y Provincias Africanas
  (BOE-A-1956-13215). It contains NO time/clock clause and no Tetouan
  transfer provision; the only "Norte" reference is the section name
  for the Spanish plazas. The mop-up-149 reproduction characterization
  (Madrid-side renaming for remaining territories) is CONFIRMED, and
  the registry URL for this decree is corrected from the Oct 1956
  monthly index to the firsthand scan PDF.
- Garcia Valino lead RESOLVED (BOE title search + parent firsthand
  verification of the BOE document page): the cese decree is dated
  4 Aug 1956, published 6 Aug 1956 in BOE num. 219, p. 5144
  (BOE-A-1956-11046, Presidencia del Gobierno; a duplicate Ministerio
  del Ejercito entry BOE-A-1956-11050 and a same-day Gran Cruz decree
  BOE-A-1956-11048 also appear). This explains the "6" in secondary
  sources as the publication date; no 8 Aug cese decree was found in
  the August title search. Lead only, not a clock finding; the decree
  PDF itself was not opened, and nothing about a clock change follows
  from a High Commissioner's cessation date.
- Leg A (live browser): BVPH BLOCKED, not negative -- a NEW failure
  mode, not the earlier HTTP 429. The renamed-title publication URL
  (idPublicacion=1000483) returned a Hibernate session-connection
  error on repeated loads; the advanced search and the title-works
  view failed with backend errors (empty response, "Error cargando
  numeros por una lista de Ids", RegistroImagen object errors, HTTP
  500, search-engine error). No July 1956 issue under the renamed
  title was opened or read, so no clock item was found or excluded.
  One partial, non-decisive observation: a single successful first
  search's "Pertenece a" facet listed the MADRID edition (Boletin
  oficial de la zona de Protectorado espanol en Marruecos,
  1918-1956, ISSN 1888-8100, 347 hits), a different edition from the
  Tetouan renamed title -- it establishes nothing about the renamed
  title's July 1956 holdings, OCR status, or any clock disposition.
  The unconfirmed control number BVPH20110072339 is NOT asserted to
  be the renamed title. Next step remains a BVPH retry once its
  backend responds; no sign-in was requested or used.
"""
import json
import os
import sys

BASE = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"
cities_path = f"{BASE}/data/cities.json"
reg_path = f"{BASE}/sources/registry.json"
zones_path = f"{BASE}/data/zones.json"

cities = json.load(open(cities_path))
reg = json.load(open(reg_path))
n_before = len(cities) - (1 if "_note" in cities else 0)
n_reg_before = len(reg)
tet = cities["tetouan-ma"]
row = [o for o in tet["overrides"] if o["at_utc"].startswith("1956-07-01")][0]
assert row["certainty"] == "estimated" and row["offset_before_s"] == 3600
assert "Mop-up-153" not in row["note"]

ADDENDUM = (
    " Mop-up-153 (1 Nov 2026): two legs closed, one blocked -- row "
    "UNCHANGED. (A) BVPH renamed-gazette leg BLOCKED, not negative, "
    "with a NEW failure mode (not the earlier HTTP 429): the renamed-"
    "title publication URL (idPublicacion=1000483) returned a Hibernate "
    "session-connection error on repeated loads 01:17-01:39 UTC 2 Nov "
    "2026, and the advanced search / title-works view failed with "
    "backend errors (empty response, 'Error cargando numeros por una "
    "lista de Ids', RegistroImagen object errors, HTTP 500, search-"
    "engine error) -- no July 1956 issue under the renamed title was "
    "opened or read, so no clock item was found or excluded. One "
    "partial, non-decisive observation: a single successful first "
    "search's facet listed the MADRID edition (Boletin oficial de la "
    "zona de Protectorado espanol en Marruecos, 1918-1956, ISSN "
    "1888-8100, 347 hits), a different edition from the Tetouan "
    "renamed title; it establishes nothing about the renamed title's "
    "July 1956 holdings, OCR status, or any clock disposition, and "
    "the unconfirmed control number BVPH20110072339 is NOT asserted "
    "to be the renamed title. (B) BOE Gazeta num. 263, 19 Sep 1956, "
    "p. 6031 READ FIRSTHAND (live browser + parent verification of "
    "the scan PDF, BOE-A-1956-13215): the Decreto de 21 de agosto de "
    "1956 renames the Direccion General de Marruecos y Colonias to "
    "Direccion General de Plazas y Provincias Africanas -- sections, "
    "staff, funds and credits carried over, Hacienda to adopt credit "
    "measures -- with NO time/clock clause and NO Tetouan transfer "
    "provision; the only 'Norte' reference is the section name for "
    "the Spanish plazas. The mop-up-149 reproduction characterization "
    "(Madrid-side renaming for remaining territories) is CONFIRMED, "
    "and the registry URL for this decree is corrected to the "
    "firsthand scan. (C) Garcia Valino cese RESOLVED from BOE search "
    "results (title search, August 1956) + parent verification of "
    "the BOE document page: Decreto de 4 de agosto de 1956, published "
    "6 Aug 1956 in BOE num. 219, p. 5144 (BOE-A-1956-11046) -- the '6' "
    "in secondary sources is the publication date; no 8 Aug cese "
    "decree was found in the August title search. Lead only, not a "
    "clock finding (the decree PDF was not opened, and a cessation "
    "date implies nothing about clocks). No payment, subscription, or "
    "sign-in anywhere. This estimated row stands."
)
row["note"] = row["note"] + ADDENDUM

# Correct the 21 Aug 1956 decree registry entry to the firsthand scan.
dec = reg["src_es_boe_decreto_1956_08_21"]
assert dec["url"].endswith("A06895-06934.pdf"), dec["url"]
assert "Mop-up-153" not in dec["note"]
dec["url"] = "https://www.boe.es/datos/pdfs/BOE//1956/263/A06031-06031.pdf"
dec["note"] = dec["note"] + (
    " Mop-up-153 (1 Nov 2026): BOE Gazeta num. 263 scan READ FIRSTHAND "
    "(live browser + parent verification of the PDF): the decree "
    "renames the Direccion General de Marruecos y Colonias to "
    "Direccion General de Plazas y Provincias Africanas; NO time/clock "
    "clause, NO Tetouan transfer provision. The previously registered "
    "URL was the Oct 1956 BOE monthly index, not the decree scan; "
    "the URL is now corrected to the firsthand scan PDF "
    "(BOE-A-1956-13215, num. 263, 19 Sep 1956, p. 6031)."
)

NEW_SOURCES = [
    ("src_es_boe_decreto_1956_08_04_garcia_valino_cese",
     "Decreto de 4 de agosto de 1956 por el que se dispone cese en el cargo de Alto Comisario de Espana en la Zona Norte de Marruecos don Rafael Garcia-Valino y Marcen (BOE num. 219, 6 Aug 1956, p. 5144)",
     "https://www.boe.es/buscar/doc.php?id=BOE-A-1956-11046",
     "Mop-up-153: resolved from a BOE title search (August 1956, 3 "
     "results) + parent firsthand verification of the BOE document "
     "page (BOE-A-1956-11046, Presidencia del Gobierno; duplicate "
     "Ministerio del Ejercito entry BOE-A-1956-11050; same-day Gran "
     "Cruz decree BOE-A-1956-11048). The '6' in secondary sources is "
     "the 6 Aug 1956 publication date; no 8 Aug cese decree was found "
     "in the August title search. Lead only, not a clock finding: "
     "the decree PDF was not opened, and a cessation date implies "
     "nothing about Tetouan clocks.",
     "Public domain \u2014 official government gazette.",
     "Boletin Oficial del Estado (Spain)"),
]
for sid, title, url, note, lic, attr in NEW_SOURCES:
    assert sid not in reg, sid
    reg[sid] = {
        "id": sid,
        "title": title,
        "url": url,
        "license": lic,
        "attribution": attr,
        "note": note,
    }

# Annotate the BVPH renamed-title entry with the blocked retry.
bvph = reg["src_es_bvph_boznm_1956_04_27"]
assert "Mop-up-153" not in bvph["note"]
bvph["note"] = bvph["note"] + (
    " Mop-up-153 (1 Nov 2026): retry BLOCKED with a new failure mode "
    "(not HTTP 429): BVPH publication URL idPublicacion=1000483 "
    "returned a Hibernate session-connection error on repeated loads "
    "01:17-01:39 UTC 2 Nov 2026; advanced search and title-works view "
    "failed with backend errors (empty response, RegistroImagen "
    "errors, HTTP 500, search-engine error). No July 1956 renamed-"
    "title issue was opened or read; holdings range and OCR status "
    "for July 1956 remain unestablished. Retry once BVPH responds."
)

# Merged-chain check for tetouan-ma vs the Africa/Casablanca seed.
zones = json.load(open(zones_path))
seed = zones["Africa/Casablanca"]["transitions"]
merged = {t["at_utc"]: t for t in seed}
for r in tet["overrides"]:
    merged[r["at_utc"]] = r
seq = [merged[k] for k in sorted(merged)]
for prev, cur in zip(seq, seq[1:]):
    if prev["offset_after_s"] != cur["offset_before_s"]:
        raise AssertionError(
            "merged chain break at %s: before %r, prev after %r"
            % (cur["at_utc"], cur["offset_before_s"], prev["offset_after_s"]))

with open(cities_path, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=2)
    f.write("\n")
with open(reg_path, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=2)
    f.write("\n")

cities2 = json.load(open(cities_path))
n_after = len(cities2) - (1 if "_note" in cities2 else 0)
assert n_after == n_before, (n_before, n_after)
print("cities %d -> %d; registry %d -> %d; 0 new rows; merged chain OK"
      % (n_before, n_after, n_reg_before, len(reg)))

# Regenerate ATTRIBUTIONS.md (attributions only -- no zone recompile).
sys.path.insert(0, os.path.join(BASE, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(BASE)
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.194.0] - 2026-11-01

Mop-up-153 (t9b-m4-spanish-protectorate, BVPH renamed-gazette retry + BOE Gazeta num. 263 scan firsthand + Garcia Valino cese): the tetouan-ma 1956-07-01 estimated +01 -> +00 row is UNCHANGED (instant, offsets, certainty); 809 cities (+0), 1576 sources (+1, 1 URL corrected), 0 new rows, validate 13/13, merged chain unchanged. CLOSED: BOE Gazeta num. 263 (19 Sep 1956, p. 6031) read firsthand -- the Decreto de 21 de agosto de 1956 only renames the Direccion General de Marruecos y Colonias to Direccion General de Plazas y Provincias Africanas, with NO time/clock clause and NO Tetouan transfer provision (only 'Norte' reference is the Spanish-plazas section name); the mop-up-149 reproduction characterization is confirmed and the registry URL is corrected to the firsthand scan PDF (BOE-A-1956-13215). CLOSED: Garcia Valino cese -- Decreto de 4 de agosto de 1956, published 6 Aug 1956 in BOE num. 219, p. 5144 (BOE-A-1956-11046); the '6' in secondary sources is the publication date, no 8 Aug cese decree found in the August title search; lead only, not a clock finding. BLOCKED, not negative: BVPH renamed-title leg failed with a NEW backend failure mode (Hibernate session-connection error on idPublicacion=1000483, plus advanced-search/title-works backend errors, HTTP 500, search-engine error; no HTTP 429 this run) -- no July 1956 renamed-title issue was opened or read, so its holdings range, OCR status, and any clock disposition remain unestablished; the single successful search's Madrid-edition facet (1918-1956, ISSN 1888-8100, 347 hits) is a different edition and proves nothing about the Tetouan renamed title. Bank item t9b-m4-spanish-protectorate worked, still open (1956 Tetouan day/hour; BVPH renamed-title July 1956 issues once its backend responds; SGG 'heure legale' item-level inspection for 2278/2300/2301 after the site responds; SGG gap-issue full-text OCR; Diario de Africa via BGAT/Hemeroteca Municipal; Tangier practice test; Ifni tracks; 1918-25 via non-BVPH holdings). No payment, subscription, or sign-in anywhere.
- Findings: hidden_files/mop153-summary.json; encoder: tools/mop153_encode.py.

"""
with open(os.path.join(BASE, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.193.0]"), old[:40]
with open(os.path.join(BASE, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.194.0 prepended")
