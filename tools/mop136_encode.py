#!/usr/bin/env python3
"""Mop-up-136 encoder (t9b-m4-spanish-protectorate, 1956 reversion leg).

NOTE-ONLY chunk: the exact day/hour of Tetouan's July-1956 reversion
(+01 -> +00) was NOT pinned this run, so the estimated 1956-07-01 row
instant is left untouched. What changes is the row's documentation:
- A/C.4/375 re-read firsthand from the UN PDF: the transfer wording is
  'during the month of July 1956' -- a month bracket, no day, no clock
  mention. The July bracket stands; the day/hour remains unlocated.
- Transfer execution dated to its START: Patria (Granada), 5 July 1956,
  CIFRA dispatch datelined Tetouan 4 July, reports the Hispano-Moroccan
  transfer-of-powers talks opening at 12:30 in Tetouan (commissions
  presided by Bermejo for Spain, Torres for Morocco). New registry
  source src_mop136_patria_19560705 (facts cited; no text copied).
- Caution recorded: the transfer was not a single-day act. Secondary
  summaries disagree on the last High Commissioner Garcia Valino's
  cessation (6 vs 8 Aug 1956, unverified), so NO clock instant is
  inferred from any transfer ceremony.
- Leg B (research subagent) DELIVERED negative before commit: Rabat
  BO nos. 2283/2284/2286 searched, no clock/northern text; nos.
  2280-2282 and the final 1956 BOZP issues still unsearched.
- Leg C (live browser: SGG BO July 1956 + last BOZP issue) was still
  running at commit; if it lands a clock text, this row is corrected
  in a mop-up-136 supplement (established mop131-134 pattern).

Read-modify-write only: cities.json is never reconstructed.
"""
import json
import sys

BASE = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"
PATRIA = "src_mop136_patria_19560705"


def main():
    cities_path = f"{BASE}/data/cities.json"
    cities = json.load(open(cities_path))
    n_before = len(cities) - (1 if "_note" in cities else 0)
    registry = json.load(open(f"{BASE}/sources/registry.json"))
    n_reg_before = len(registry)

    registry[PATRIA] = {
        "id": PATRIA,
        "title": "Patria (Granada), 5 July 1956, p. 1: CIFRA dispatch datelined "
                 "Tetouan, 4 July 1956, on the opening of the "
                 "Hispano-Moroccan transfer-of-powers talks",
        "url": "https://www.bibliotecadigitaldeandalucia.es/catalogo/es/"
               "catalogo_imagenes/imagen.do?path=214113&posicion=1"
               "&registrardownload=1",
        "license": "copyrighted newspaper (1956); facts cited, no text copied",
        "attribution": "Patria (Granada), 5 July 1956, via Biblioteca Digital "
                       "de Andalucia",
        "note": "Mop-up-136: contemporary CIFRA dispatch (OCR, noisy but "
                "dateline/headline clear) reports that at 12:30 on 4 July "
                "1956 the Hispano-Moroccan commissions for the transfer "
                "of powers in the northern zone began their talks in "
                "Tetouan, presided by Jose Maria Bermejo Gomez "
                "(delegate-general of the Spanish High Commission) for "
                "Spain and Abdeljalak Torres (Moroccan ambassador in "
                "Madrid) for Morocco. Dates the START of the transfer "
                "execution; no clock/time mention, so it does not pin "
                "the Tetouan clock-change instant.",
    }

    tet = cities["tetouan-ma"]
    rows = tet["overrides"]
    target = [r for r in rows if r["at_utc"] == "1956-07-01T00:00:00Z"]
    assert len(target) == 1, len(target)
    row = target[0]
    assert row["offset_before_s"] == 3600 and row["offset_after_s"] == 0
    assert row["certainty"] == "estimated"
    old_note = row["note"]
    row["note"] = old_note + (
        " Mop-up-136 update: A/C.4/375 re-read firsthand from the UN PDF "
        "-- its transfer wording is 'during the month of July 1956', a "
        "month bracket with no day and no clock mention, so the July "
        "bracket stands but the day/hour is still unlocated. Transfer "
        "execution began in Tetouan on 4 July 1956: Patria (Granada), "
        "5 July 1956, CIFRA dispatch datelined Tetouan 4 July, reports "
        "the Hispano-Moroccan transfer-of-powers talks opening at "
        "12:30 in Tetouan (commissions presided by Bermejo for Spain "
        "and Torres for Morocco; " + PATRIA + "). An April clock "
        "change is REFUTED: the 7 April Declaration ended the "
        "protectorate legally, but transfer negotiations only opened "
        "11 June and commissions were still prospective at 15 July "
        "(Iberica, 15 July 1956). Rabat Bulletin officiel negatives "
        "(leg B, gazettes.africa full-issue OCR search): no 'heure' "
        "or Tetouan hit in no. 2283 (27 July 1956), no. 2284 (3 Aug "
        "1956), or no. 2286 (17 Aug 1956) -- but nos. 2280-2282 "
        "(6/13/20 July) were NOT searched this run and remain the "
        "nearest Rabat-BO check, and the final 1956 BOZP issues "
        "(the decisive protectorate source) are still unsearched "
        "pending the live-browser leg. Caution: the transfer was "
        "not a single-day act -- secondary summaries disagree on "
        "the last High Commissioner Garcia Valino's cessation (6 vs "
        "8 Aug 1956, unverified), and a secondary scholarly source "
        "(INAP/REALA 1962) puts the municipal handover in August "
        "1956 -- so the July bracket is a ZONE-TRANSFER bracket per "
        "A/C.4/375, not a proven clock-change month, and an early-"
        "August completion cannot be excluded on current evidence. "
        "No clock instant is inferred from any transfer ceremony. "
        "If the live-browser leg lands a clock text, this row is "
        "corrected in a supplement."
    )

    with open(cities_path, "w", encoding="utf-8") as f:
        json.dump(cities, f, indent=2, ensure_ascii=False)
        f.write("\n")
    with open(f"{BASE}/sources/registry.json", "w",
              encoding="utf-8") as f:
        json.dump(registry, f, indent=2, ensure_ascii=False)
        f.write("\n")

    sys.path.insert(0, f"{BASE}/tools")
    from compile_tzdata import regenerate_attributions
    regenerate_attributions(BASE)

    cities2 = json.load(open(cities_path))
    n_after = len(cities2) - (1 if "_note" in cities2 else 0)
    reg2 = json.load(open(f"{BASE}/sources/registry.json"))
    assert n_after == n_before, (n_before, n_after)
    assert len(reg2) == n_reg_before + 1, len(reg2)
    assert len(cities2["tetouan-ma"]["overrides"]) == len(rows)
    print("cities: %d -> %d (note-only, 0 rows)" % (n_before, n_after))
    print("sources: %d -> %d (+1 %s)" % (n_reg_before, len(reg2), PATRIA))
    print("mop-up-136: encode OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
