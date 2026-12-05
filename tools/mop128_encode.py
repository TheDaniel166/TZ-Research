#!/usr/bin/env python3
"""Mop-up-128 encoder (m14-novosibirsk-1993-vedomosti, Wayback leg).

Live-browser read 2026-10-29 (harness-measured 22:18-22:19 UTC;
read-only, no sign-in/download/payment):
- CDX for vedomosti.sfo.ru/articles/?article=20345 returns 9 captures
  (2007, 2012, 2013, two in Mar 2016, then 301/revisit rows 2018-2023).
- The 2016-03-15 snapshot (20160315150738) loads and was read.
- CORRECTION to the mop-up-82 framing: website article id 20345 is
  NOT the 1993 Vedomosti publication. It is a 2005 retrospective
  chronicle article (issue No.43(770), 21.10.2005) whose time-zone
  item sits under the section heading 'Decisions of the Small
  Council' and cites the 1993 item as (No. 21, 22.05.1993). The
  item's operative clause re-confirms the seed instant
  1993-05-22T16:00Z exactly (23 May 00:00 at +08 DST).
- NOT recovered from this page: no act number, no fuller official
  name of the issuing body (section heading only), no act date
  (only the cited newspaper issue date 22.05.1993).
- WAYBACK ROUTE CLOSED for the act text: every capture of this URL
  serves the same 2005 retrospective, so no capture of article
  20345 can yield the 1993 act text. Remaining route: the original
  Vedomosti No.21 (22.05.1993) issue itself (physical archive /
  Novosibirsk Oblast library holdings), a decision for Daniel, not
  a remote leg.

ENCODED: registry note addendum + title correction on
src_mop82_nso_vedomosti_1993 only (key unchanged). No new rows, no
deletions, no value/certainty/instant changes, no new registry
source (the snapshot is the already-banked Wayback lead, now read).
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from compile_tzdata import regenerate_attributions  # noqa: E402

CITIES = os.path.join(DB, "data", "cities.json")
REGISTRY = os.path.join(DB, "sources", "registry.json")

NEW_TITLE = (
    "Vedomosti of the Legislative Assembly of Novosibirsk Oblast, "
    "2005 retrospective chronicle (issue No.43(770), 21.10.2005), "
    "website article id 20345, quoting the No.21 (22.05.1993) item "
    "-- hour clause via worldtimezone.com Russia time-change "
    "chronology"
)

ADDENDUM = (
    " [Mop-up-128, 2026-10-29] WAYBACK LEG READ, FRAMING "
    "CORRECTED, ROUTE CLOSED: the banked Wayback snapshot of "
    "website article id 20345 (2016-03-15, 15:07:38 UTC; "
    "web.archive.org/web/20160315150738/http://vedomosti.sfo.ru/"
    "articles/?article=20345; CDX lists 9 captures 2007-2023) was "
    "read via live browser (read-only). Article 20345 is NOT the "
    "1993 Vedomosti publication -- it is a 2005 retrospective "
    "chronicle (issue No.43(770), 21.10.2005) whose time-zone item "
    "sits under the section heading 'Decisions of the Small "
    "Council' and cites the 1993 item as (No. 21, 22.05.1993). "
    "The item's operative clause re-confirms the seed instant "
    "1993-05-22T16:00Z exactly (23 May 00:00 at +08 DST = 22 May "
    "16:00Z). NOT on this page: no act number, no fuller official "
    "name of the issuing body (section heading only), no act date "
    "(only the cited issue date 22.05.1993). The Wayback route to "
    "the act text is therefore CLOSED -- every capture of this URL "
    "serves the same 2005 retrospective, so no capture can yield "
    "the 1993 act text. Remaining route: the original Vedomosti "
    "No.21 (22.05.1993) issue itself (physical archive / NSO "
    "library holdings). Seed instant unchanged. Findings: "
    "hidden_files/mop128-browser-findings.json."
)


def main():
    cities = json.load(open(CITIES))
    before = len(cities) - 1  # '_note' key is not a city
    assert before == 808, before
    nsk_before = [(r["at_utc"], r["offset_before_s"],
                   r["offset_after_s"], r["certainty"])
                  for r in cities["novosibirsk-ru"]["overrides"]]
    assert len(nsk_before) == 7, len(nsk_before)

    reg = json.load(open(REGISTRY))
    reg_before = len(reg)
    assert reg_before == 1532, reg_before
    src = reg["src_mop82_nso_vedomosti_1993"]
    src["title"] = NEW_TITLE
    if "Mop-up-128" not in src["note"]:
        src["note"] += ADDENDUM
    json.dump(reg, open(REGISTRY, "w"), indent=2, ensure_ascii=False)

    cities_after = json.load(open(CITIES))
    after = len(cities_after) - 1
    assert before == after, (before, after)
    nsk_after = [(r["at_utc"], r["offset_before_s"],
                  r["offset_after_s"], r["certainty"])
                 for r in cities_after["novosibirsk-ru"]["overrides"]]
    assert nsk_before == nsk_after, (nsk_before, nsk_after)
    assert len(json.load(open(REGISTRY))) == reg_before
    regenerate_attributions(DB)
    assert len(json.load(open(REGISTRY))) == reg_before
    print(f"cities before={before} after={after} "
          f"novosibirsk-ru overrides unchanged (7) "
          f"registry unchanged at {reg_before} "
          f"(src_mop82_nso_vedomosti_1993 title+note corrected)")


if __name__ == "__main__":
    main()
