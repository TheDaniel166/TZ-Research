#!/usr/bin/env python3
"""Mop-up-150: t9b-m4-spanish-protectorate, 1956 Tetouan reversion, third leg.

No row changes: no clock disposition was found on any leg.
- Leg A (BVPH renamed gazette): BLOCKED, not negative. The BVPH item page
  for the one known renamed-title issue (no. 17, 27 Apr 1956) returned HTTP
  429 again (second consecutive leg), so July 1956 holdings, OCR status,
  and any within-issue search are all still unestablished. The 13 July
  rename-date citation is WEAKER than briefed: re-reading the Arabic
  Wikipedia article firsthand, the footnote attached to the rename
  paragraph does not support any 1956/1957 rename date, and noor-book.com
  is a verbatim mirror, not corroboration. Disambiguation: the 15 July
  1956 rename in that article belongs to Tangier's gazette, not Tetouan's.
- Leg B (Rabat BO gaps / BOE / press): gaps 2289 (7 Sep), 2290 (14 Sep),
  2305 (28 Dec) 1956 still unlocated in any other copy (indirect contents
  only: a manganism arrete in 2289, a Tangier dahir in 2305). BO 2299 bis
  existence re-confirmed from BO 2300's notice (hors-serie published
  24 Nov 1956) but its contents are NOT re-verified -- the prior leg's
  'contents-identified, subject matter excludes a clock disposition'
  description is neither confirmed nor refuted here and must no longer be
  treated as established; no time item in 2299 bis can be confirmed or
  excluded. BOE Gazeta num. 263 scan still not opened (interactive form,
  text fetch cannot drive it; live-browser item). Garcia Valino cese 6 vs
  8 Aug 1956 discrepancy located in Wikipedia only (lead, not primary).
  Iberica numbering corrected: nos. 7-8 are the combined July-August
  issue, so no. 10 is 15 Oct 1956 (checked negative) and no. 11 is 15 Nov
  1956 (checked negative); no. 9 (15 Sep 1956) was not surfaced and needs
  a catalogue/browse check. Diario de Africa July-Sep 1956: no searchable
  copy located; holdings leads are BGAT Tetouan and Hemeroteca Municipal
  de Madrid.
- Leg C (live browser, ABC hemeroteca): STRONG INDEX NEGATIVE with a
  body-text caveat. Archive search, ABC Madrid + Sevilla, 1 Jul-30 Sep
  1956: 375 Tetuan pages indexed (Jul 146, Aug 125, Sep 104). Exact-phrase
  'cambio de hora' and 'hora legal' return 0 results for the quarter;
  Tetuan + 'cambio hora' co-occurs on 16 pages and Tetuan + 'hora legal'
  on 5 pages, but the closest candidate pages inspected show no
  clock-change headline. Caveat: the archive gives no text snippets and
  full page body text is not reliably legible without a subscription, so
  a small body-text mention on a co-occurrence page cannot be excluded.
  No payment, subscription, or sign-in was made.
"""
import json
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
assert "Mop-up-150" not in row["note"]

ADDENDUM = (
    " Mop-up-150 (1 Nov 2026): three legs, no clock disposition anywhere, "
    "row UNCHANGED. (A) BVPH renamed gazette BLOCKED, not negative: the "
    "BVPH item page for the one known renamed-title issue (no. 17, "
    "27 Apr 1956) returned HTTP 429 again (second consecutive leg), so "
    "July 1956 holdings, OCR status, and any within-issue 'hora' search "
    "are all still unestablished -- no July issue was read, so this leg "
    "neither finds nor excludes a July 1956 clock disposition. CITATION "
    "WEAKENING: re-reading the Arabic Wikipedia article firsthand, the "
    "footnote attached to the rename paragraph does not support any "
    "1956/1957 rename date, and noor-book.com is a verbatim mirror, not "
    "corroboration -- the 13 Apr / 13 July 1956 rename dates are "
    "unverified claims, and the Spanish wording of any July masthead is "
    "unattested. DISAMBIGUATION: the 15 July 1956 rename in that article "
    "belongs to Tangier's gazette, not Tetouan's; keep the two apart in "
    "future searches. (B) Rabat BO gaps still open: nos. 2289 (7 Sep), "
    "2290 (14 Sep), 2305 (28 Dec) 1956 unlocated in any other copy "
    "(indirect contents only: a manganism arrete in 2289, a Tangier dahir "
    "in 2305). CORRECTION: BO 2299 bis existence is re-confirmed from BO "
    "2300's own notice (hors-serie published 24 Nov 1956), but its "
    "contents are NOT re-verified -- the prior leg's 'contents-identified, "
    "subject matter excludes a clock disposition' description is neither "
    "confirmed nor refuted here and must no longer be treated as "
    "established; no time item in 2299 bis can be confirmed or excluded. "
    "BOE Gazeta num. 263 (19 Sep 1956, p. 6031) scan still not opened "
    "(interactive pre-1960 Gazeta form; live-browser item). Garcia Valino "
    "cese 6 vs 8 Aug 1956 discrepancy located in Wikipedia only (lead, "
    "not primary). Iberica numbering corrected: nos. 7-8 are the combined "
    "July-August issue, so no. 10 is 15 Oct 1956 (checked negative) and "
    "no. 11 is 15 Nov 1956 (checked negative); no. 9 (15 Sep 1956) was not "
    "surfaced and needs a catalogue/browse check. Diario de Africa "
    "July-Sep 1956: no searchable copy located; holdings leads are the "
    "Biblioteca General y Archivo de Tetuan and the Hemeroteca Municipal "
    "de Madrid. (C) ABC hemeroteca, live browser, STRONG INDEX NEGATIVE "
    "with a body-text caveat: ABC Madrid + Sevilla archive search, "
    "1 Jul-30 Sep 1956, 375 Tetuan pages indexed (Jul 146, Aug 125, Sep "
    "104); exact-phrase 'cambio de hora' and 'hora legal' return 0 results "
    "for the quarter, and the closest candidate pages inspected show no "
    "clock-change headline. Caveat: the archive gives no text snippets "
    "and full page body text is not reliably legible without a "
    "subscription, so a small body-text mention on a co-occurrence page "
    "cannot be excluded; no payment, subscription, or sign-in was made. "
    "This estimated row stands."
)
row["note"] = row["note"] + ADDENDUM

NEW_SOURCES = [
    ("src_es_abc_heme_1956q3",
     "ABC hemeroteca archive search, ABC Madrid + ABC Sevilla, 1 July - 30 September 1956",
     "https://www.abc.es/archivo/buscador/",
     "Mop-up-150 leg C (live browser): 375 Tetuan pages indexed for the quarter (Jul 146, Aug 125, Sep 104); exact-phrase 'cambio de hora' and 'hora legal' 0 results; closest candidate pages inspected, no clock-change headline visible. Caveat: no text snippets, and full page body text not reliably legible without a subscription, so a small body-text mention on a co-occurrence page cannot be excluded. Copyrighted newspaper archive; used as search-index negative evidence only, no article text ingested."),
]
for sid, title, url, note in NEW_SOURCES:
    assert sid not in reg, sid
    reg[sid] = {
        "id": sid,
        "title": title,
        "url": url,
        "license": "Copyrighted newspaper archive; search-index evidence of fact only, no article text ingested",
        "attribution": "ABC (Vocento), hemeroteca archive search.",
        "note": note,
    }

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
