#!/usr/bin/env python3
"""Mop-up-109 encoder (2026-10-27): Sudan 1931 standard-time adoption
(bank item t9b-m4-sudan-1931; priority continuation of mop-up-108).

RESULT: 1929/1928 Almanac manifests identified firsthand, but their
page wording was NOT read this run; Hill rule-book bracket refined;
African World review lead downgraded to unverified citation.

- (1) MANIFESTS PINNED, PAGES UNREAD: Durham IIIF manifest labels
  verified firsthand from the manifest JSON itself -- 1929:
  'Sudan almanac / prepared at the Intelligence Department, War
  Office. - 1929 (SudA PK1500 SUD)', manifest t2mn870zr23n; 1928:
  same series label with 1928, manifest t1mf4752h215 (both SudA
  PK1500 SUD; digitised copy CC BY-NC-ND 4.0 per manifest). A
  live-browser session opened 1929 spreads including p.6-7 and
  p.20-21 plus crops, and the 1928 p.6-7 spread, but the browser
  window closed without delivering its reading to this run, so NO
  1929/1928 page wording is quoted or relied on here. The
  pre-adoption control question (do 1929/1928 also head 'Time =
  Sudan mean time'?) stays open, with manifests now pinned for
  the next run.
- (2) HILL BRACKET REFINED: Durham Hill catalogue (reed.dur.ac.uk)
  places SAD.969/13/28-30 -- Hill to Willoughby and Bayley to
  Dumbell concerning publication of a revised General Rule Book
  -- inside the SAD.969/13/17-31 correspondence span 1929 Feb 1 -
  1930 Jul 18. The catalogue gives NO individual date for 28-30
  and states NO time content, so the revision brackets to Feb
  1929 - Jul 1930 but is not pre-adoption time evidence; the
  1 May 1931 rule book (SAD.983/9/1) remains the later edition.
- (3) AFRICAN WORLD LEAD DOWNGRADED: web searches for the Feb
  1931 review (Vol. 114 (1476), p. 181) retrieved nothing, and one
  secondary source dates the periodical's run 1905-1913, which
  conflicts with a Feb 1931 Vol. 114 citation -- so the citation
  itself is unverified, not merely unread. Do not rely on it
  until the issue is located.

ENCODED: mop-up-109 addendum appended to the 1930-12-31 rows of
the 5 Sudan/South Sudan cities + 3 new registry sources (1929
IIIF manifest, 1928 IIIF manifest, Hill catalogue SAD.969/13)
+ a mop-up-109 note appended to the existing African World
review-lead entry. No new rows, no deletions, no value /
certainty changes. Seed instants unchanged (chain continuity).
Next, in order: (1) 1929/1928 Almanac page-wording read
(manifests pinned); (2) FO 867/16-17 Council Minutes inspection
(decisive for the hour, if a Council act); (3) remaining unread
1931 Almanac pages; (4) African World Feb 1931 issue location;
(5) SAD.969/13/28-30 inspection.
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

TARGETS = ["khartoum-sd", "omdurman-sd", "port-sudan-sd",
           "wad-medani-sd", "juba-ss"]

ADDENDUM = (
    " Mop-up-109 addendum (2026-10-27): (1) 1929/1928 ALMANAC "
    "MANIFESTS PINNED, PAGE WORDING NOT READ: Durham IIIF manifest "
    "labels verified firsthand from the manifest JSON -- 1929: "
    "'Sudan almanac / prepared at the Intelligence Department, War "
    "Office. - 1929 (SudA PK1500 SUD)', manifest t2mn870zr23n; "
    "1928: same series label with 1928, manifest t1mf4752h215 "
    "(both SudA PK1500 SUD; digitised copy CC BY-NC-ND 4.0 per "
    "manifest). A live-browser session opened 1929 spreads "
    "including p.6-7 and p.20-21 plus crops, and the 1928 p.6-7 "
    "spread, but the browser window closed without delivering its "
    "reading to this run, so NO 1929/1928 page wording is quoted "
    "or relied on here -- the pre-adoption control question (do "
    "1929/1928 also head 'Time = Sudan mean time'?) stays open, "
    "with manifests now pinned for the next run. (2) HILL "
    "RULE-BOOK BRACKET REFINED: Durham Hill catalogue "
    "(reed.dur.ac.uk) places SAD.969/13/28-30 -- Hill to Willoughby "
    "and Bayley to Dumbell concerning publication of a revised "
    "General Rule Book -- inside the SAD.969/13/17-31 correspondence "
    "span 1929 Feb 1 - 1930 Jul 18; the catalogue gives NO "
    "individual date for 28-30 and states NO time content, so the "
    "revision brackets to Feb 1929 - Jul 1930 but is not "
    "pre-adoption time evidence; the 1 May 1931 rule book "
    "(SAD.983/9/1) remains the later edition. (3) AFRICAN WORLD "
    "REVIEW LEAD DOWNGRADED: web searches for the Feb 1931 review "
    "(Vol. 114 (1476), p. 181) retrieved nothing, and one secondary "
    "source dates the periodical's run 1905-1913, conflicting with "
    "a Feb 1931 Vol. 114 citation -- the citation itself is "
    "unverified, not merely unread; do not rely on it until the "
    "issue is located. Row stays estimated; instant unchanged for "
    "chain continuity. Still open, in order: (1) 1929/1928 Almanac "
    "page-wording read (manifests pinned); (2) FO 867/16-17 "
    "Council Minutes inspection (decisive for the hour, if a "
    "Council act); (3) remaining unread 1931 Almanac pages; "
    "(4) African World Feb 1931 issue location; (5) "
    "SAD.969/13/28-30 inspection."
)

AFRICAN_WORLD_NOTE = (
    " Mop-up-109 note (2026-10-27): web searches for this review "
    "retrieved nothing, and one secondary source dates the "
    "periodical's run 1905-1913, conflicting with a Feb 1931 "
    "Vol. 114 citation -- the citation itself is now unverified, "
    "not merely unread; do not rely on it until the issue is "
    "located."
)

NEW_SOURCES = {
    "src_mop109_durham_iiif_almanac1929": {
        "id": "src_mop109_durham_iiif_almanac1929",
        "title": "Sudan Almanac 1929 (prepared at the Intelligence Department, War Office), Durham Digital Collections IIIF manifest (SudA PK1500 SUD)",
        "url": "https://iiif.durham.ac.uk/manifests/trifle/32150/t2/mn/87/t2mn870zr23n/manifest",
        "license": "Public domain (UK Crown publication, 1929)",
        "attribution": "Durham University Library, Sudan Archive (digitised copy)",
        "note": "Mop-up-109 (2026-10-27, firsthand manifest-JSON check): issue label 'Sudan almanac / prepared at the Intelligence Department, War Office. - 1929 (SudA PK1500 SUD)'; manifest licence line CC BY-NC-ND 4.0 (digitised copy). PAGE WORDING NOT READ: a live-browser session opened 1929 spreads including p.6-7 and p.20-21 plus crops, but the window closed without delivering its reading to this run, so no 1929 page wording is recorded here. The pre-adoption control question (do 1929 monthly pages also head 'Time = Sudan mean time'?) stays open; this manifest pins the issue for the next run.",
    },
    "src_mop109_durham_iiif_almanac1928": {
        "id": "src_mop109_durham_iiif_almanac1928",
        "title": "Sudan Almanac 1928 (prepared at the Intelligence Department, War Office), Durham Digital Collections IIIF manifest (SudA PK1500 SUD)",
        "url": "https://iiif.durham.ac.uk/manifests/trifle/32150/t1/mf/47/t1mf4752h215/manifest",
        "license": "Public domain (UK Crown publication, 1928)",
        "attribution": "Durham University Library, Sudan Archive (digitised copy)",
        "note": "Mop-up-109 (2026-10-27, firsthand manifest-JSON check): issue label 'Sudan almanac / prepared at the Intelligence Department, War Office. - 1928 (SudA PK1500 SUD)'; manifest licence line CC BY-NC-ND 4.0 (digitised copy). PAGE WORDING NOT READ: a live-browser session opened the 1928 p.6-7 spread plus a crop, but the window closed without delivering its reading to this run, so no 1928 page wording is recorded here. Same open control question as the 1929 issue; this manifest pins the issue for the next run.",
    },
    "src_mop109_durham_hill_catalogue_969_13": {
        "id": "src_mop109_durham_hill_catalogue_969_13",
        "title": "Durham University Library, Sudan Archive catalogue of the papers of R.L. Hill: SAD.969/13/17-31 correspondence, 1929-1930 (incl. SAD.969/13/28-30, revised General Rule Book)",
        "url": "https://reed.dur.ac.uk/xtf/view?docId=ark%2F32150_s13r074t98s.xml",
        "license": "Durham catalogue record (facts cited; no prose copied)",
        "attribution": "Durham University Library, Archives and Special Collections",
        "note": "Mop-up-109 (2026-10-27, catalogue text read): SAD.969/13/17-31 spans '1929 Feb 1-1930 Jul 18' (Hill as Assistant to the General Manager, Sudan Railways); within it, SAD.969/13/28-30 is 'Hill to Willoughby, and L.B. Bayley to H.E. Dumbell, Controller of Stores, concerning the publication of a revised General Rule Book'. The catalogue gives NO individual date for 28-30 and states NO time content, so the revision brackets to Feb 1929-Jul 1930 but is not pre-adoption time evidence; the 1 May 1931 rule book (SAD.983/9/1) remains the later edition. Inspection of 28-30 itself (reading room / copy) stays open.",
    },
}


def main():
    cities = json.load(open(CITIES))
    before = len(cities) - 1  # '_note' key is not a city
    updated = []
    for key in TARGETS:
        city = cities[key]
        row = next(r for r in city["overrides"]
                   if r["at_utc"].startswith("1930-12-31"))
        before_vals = (row["at_utc"], row["offset_before_s"],
                       row["offset_after_s"], row["certainty"])
        if "Mop-up-109" not in row["note"]:
            row["note"] += ADDENDUM
        after_vals = (row["at_utc"], row["offset_before_s"],
                      row["offset_after_s"], row["certainty"])
        assert before_vals == after_vals, (key, before_vals, after_vals)
        updated.append(key)
    json.dump(cities, open(CITIES, "w"), indent=2, ensure_ascii=False)
    after = len(json.load(open(CITIES))) - 1
    assert before == after, (before, after)

    reg = json.load(open(REGISTRY))
    reg_before = len(reg)
    for k, v in NEW_SOURCES.items():
        assert k not in reg, k
        reg[k] = v
    aw = reg["src_mop107_african_world_review_lead"]
    if "Mop-up-109" not in aw["note"]:
        aw["note"] += AFRICAN_WORLD_NOTE
    json.dump(reg, open(REGISTRY, "w"), indent=2, ensure_ascii=False)
    assert len(reg) == reg_before + 3
    regenerate_attributions(DB)
    print(f"cities before={before} after={after} rows_updated={updated} "
          f"registry {reg_before}->{len(reg)}")


if __name__ == "__main__":
    main()
