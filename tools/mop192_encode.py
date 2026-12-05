"""Mop-up-192 encoder (2026-11-06): t9b-m4 live-browser legs (6 sessions).

All primary/PD/facts-only. Six live-browser legs, all delegated by the
parent; findings JSON in hidden_files/mop192-*-findings.json.

HEADLINES
- EGYPT 1940 ORDER -- PRIMARY-RECOVERED: Proclamation No. 69, Hassan
  Sabry pacha, Cairo 10 July 1940 (Journal Officiel, Extraordinary
  No. 92), read verbatim from the Gazette des Tribunaux Mixtes
  (30e annee, No 357, Juillet 1940, p. 354) via CRL Digital Collections
  (record 710535; catalog 292013). Summer time 15 July to end of
  September 1940; clocks advanced 60 minutes at 23:00 on the night of
  14-15 July 1940 = 1940-07-14T21:00:00Z. The seed's spring
  (1940-07-14T22:00:00Z) is ONE HOUR LATE -- corrected on all 7 Egypt
  cities (no-op + correction, certain). Two flags: (1) it is NOT a
  British military order on its face -- an Egyptian PM proclamation
  under the decree of 30 June 1940, correcting the OCO premise;
  (2) the printed text is internally inconsistent ('retardee' in the
  first sentence vs 'avancee' in the operative sentence, verified at
  4x zoom) -- the advance is operative, but the JO original should be
  checked. The fall-back hour is unstated ('until the end of
  September'), so the seed's fall-back instant is NOT re-timed.
- TUNISIA 1943 -- DOUBLE-FLIP REFUTED, FALL CORRECTED: Decret n. 789
  du 19 mars 1943 (JORF Vichy n. 0070, 23 Mar 1943, p. 834;
  JORFTEXT000000843812) orders a single advance 29 Mar 1943 at 2h
  (01:00Z -- the seed spring instant is exact). Decret du 15 septembre
  1943 (JORF Alger n. 0019, 16 Sep 1943, p. 129; JORFTEXT000000841227)
  orders the return to winter time in ALGERIA AND TUNISIA on
  26 September 1943 at 2h = 1943-09-26T00:00:00Z -- the seed's 4 Oct
  fall-back is metropolitan France's date (separate 13 Sep 1943 decree,
  unread), wrong for Tunisia; corrected on tunis-tn (no-op + correction,
  certain). No 17 April fall-back or 25 April resumption decree exists
  in the Legifrance 1943 'heure legale' index (only the March and
  September decrees) and no April press report was found -- both April
  seed rows are cancelled with no-ops (probable), replacing the
  mop-up-190 disputed annotation at 17 Apr. CAVEATS: the Alger-edition
  April 1943 issues themselves were not opened (OldNews viewer
  paywalled, Gallica Cloudflare-blocked); JOT April-May 1943 (paper)
  unchecked; press OCR reports a further advance on the night of
  22-23 May 1943 (Le Petit Marocain 19 May; Le Tell 22 May) with no
  decree text -- the May text is the remaining gap, and the 29 Mar
  spring is left standing with a disputed annotation recording the
  scope question (the March decree does not name Tunisia) and the May
  lead. No May row encoded.
- MANSHURAT -- TAXONOMY RESOLVED, OPERATIVE TEXTS READ: live
  taxonomy/term/1542 shows ELEVEN acts on one page, no pagination, no
  active filters -- the 6-vs-10 fetch counts were text-fetch artifacts.
  Law 141/1988 and Law 51/1982 PDFs read in full: NEITHER names a
  1983/1989 start date NOR any clock hour -- OCO grade-B readings
  independently confirmed firsthand. Law 4/1985 (cancels 51/1982,
  effective 1 May 1985) and Law 14/1995 (last-Friday-April to
  end-of-last-Thursday-September rule) read in full; Law 41/2011
  abolition read. Law 14/1995 cross-check: the seed's 1995-2005
  instants match the rule exactly (midnight-local convention);
  2006-2010 falls deviate for Ramadan per Art. 2 -- verification only,
  no rows. The 1985-87 no-op rows' stale 'effective date not yet
  recovered' sentence is corrected in place (42 rows). The 1983/1989
  row notes gain the Manshurat firsthand confirmation (14 rows).
- CEDEJ -- BLOCKED, NOT NEGATIVE: catalogue searches verified live
  (exactly 2 hits in 1984, 0 in 1983, 0 in 1989; broader 1983 searches
  find no adoption/deferral article), but the DocumentFrm.aspx viewer
  fails systemically (ERR_EMPTY_RESPONSE on every article incl. a 2004
  control), so neither 1984 article's text was read and the 1984
  Ramadan-break question stays open. Method note: use Simple search +
  Timeline filter, not the Advanced date-range form (falsely zero).
- SUDAN RES. 352/2017 -- STILL UNLOCATED: Wikipedia citation verified
  bare from raw wikitext (rev 1036095324, never changed in 14
  revisions). SUNA homepage captures bracket the window but miss
  30 Oct-8 Nov; article-level wildcard CDX blocked by Wayback 504s
  (not a negative -- retry later). Makuria has no cabinet-resolution
  category and no 2017 resolution text.
- JPRESS -- 17 Apr 1950 article READ: an Egged Israeli-bus notice
  (Israel DST from 16 Apr 1950), NOT Egypt evidence. Exact-phrase
  'summer time in Egypt' 1946-56 = zero hits across the whole JPress
  collection; unfiltered = exactly one hit, 29 Sep 1943 'EGYPT'S
  SUMMER TIME EXTENDED'. Corroborates the 1946-56 no-DST interval as
  probable (decisive al-Waqa'i' series still unsearched, on-site only).

Small towns: none -- no documented sub-zone divergence anywhere in
this chunk (Tunisia/Egypt/Sudan national instruments).

See hidden_files/mop192-summary.json, mop192-manshurat-findings.json,
mop192-cedej-findings.json, mop192-sudan-findings.json,
mop192-jpress-findings.json, mop192-crl-findings.json,
mop192-oldnews-findings.json; decree PDFs
mop192-JODEF_19430323_70.pdf + mop192-JORFA_19430916_19.pdf.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, "data/cities.json")
zones_p = os.path.join(DB, "data/zones.json")
reg_p = os.path.join(DB, "sources/registry.json")

cities = json.load(open(cities_p))
zones = json.load(open(zones_p))
reg = json.load(open(reg_p))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
n_over_before = sum(len(v.get("overrides", [])) for k, v in cities.items()
                    if k != "_note")

assert "tunis-tn" in cities
assert cities["tunis-tn"]["default_zone"] == "Africa/Tunis"
EGYPT_CITIES = ["alexandria-eg", "aswan-eg", "cairo-eg", "giza-eg",
                "luxor-eg", "port-said-eg", "suez-eg"]
for k in EGYPT_CITIES:
    assert cities[k]["default_zone"] == "Africa/Cairo", k

# Seed assertions.
seed_cairo = {t["at_utc"]: t for t in zones["Africa/Cairo"]["transitions"]}
assert seed_cairo["1940-07-14T22:00:00Z"]["offset_before_s"] == 7200
assert seed_cairo["1940-07-14T22:00:00Z"]["offset_after_s"] == 10800
assert seed_cairo["1940-09-30T21:00:00Z"]["offset_before_s"] == 10800
assert seed_cairo["1940-09-30T21:00:00Z"]["offset_after_s"] == 7200
assert "1940-07-14T21:00:00Z" not in seed_cairo
seed_tunis = {t["at_utc"]: t for t in zones["Africa/Tunis"]["transitions"]}
assert seed_tunis["1943-03-29T01:00:00Z"]["offset_after_s"] == 7200
assert seed_tunis["1943-04-17T00:00:00Z"]["offset_before_s"] == 7200
assert seed_tunis["1943-04-17T00:00:00Z"]["offset_after_s"] == 3600
assert seed_tunis["1943-04-25T01:00:00Z"]["offset_before_s"] == 3600
assert seed_tunis["1943-04-25T01:00:00Z"]["offset_after_s"] == 7200
assert seed_tunis["1943-10-04T00:00:00Z"]["offset_before_s"] == 7200
assert seed_tunis["1943-10-04T00:00:00Z"]["offset_after_s"] == 3600
assert "1943-09-26T00:00:00Z" not in seed_tunis

# ================= New registry sources =================
NEW_SOURCES = {
    "src_mop192_crl_gazette_tribunaux_mixtes": {
        "id": "src_mop192_crl_gazette_tribunaux_mixtes",
        "title": "Gazette des Tribunaux Mixtes d'Egypte, 30e annee, No 357 "
                 "(Juillet 1940), p. 354: Proclamation No. 69 etablissant "
                 "l'heure d'ete (CRL Digital Collections)",
        "url": "https://digitalcollections.crl.edu/record/710535?ln=en",
        "license": "Public domain (1940 Egyptian official-gazette "
                   "reprint; CRL Digital Collections public no-login "
                   "viewer).",
        "attribution": "Gazette des Tribunaux Mixtes d'Egypte, No 357, "
                       "Juillet 1940, p. 354 (CRL Digital Collections).",
        "note": "Mop-up-192 live-browser leg (2026-11-06): Proclamation "
                "No. 69 read verbatim from the full-resolution IIIF page "
                "image (the viewer's 'Search within this item' has no "
                "usable OCR index for this volume -- found by visual "
                "browsing of the July fascicle's official-texts section, "
                "pp. 353-354). Text: Hassan Sabry pacha, under the decree "
                "of 30 June 1940, orders summer time 15 July to end of "
                "September 1940, clocks advanced 60 minutes at 23:00 on "
                "the night of 14-15 July 1940; published in the Journal "
                "Officiel, Extraordinary No. [92] of 10 July 1940. "
                "INVENTORY CORRECTION: CRL catalog record 710535 is a "
                "different book ('Une visite a l'empereur Menelick', "
                "1898); the Gazette's CRL catalog record is 292013 "
                "(https://catalog.crl.edu/record/292013?ln=en; 35 "
                "volumes, Nov 1910-Jul 1945, OCoLC 769698005); record "
                "710535 is the Gazette only in CRL Digital Collections "
                "(30th Year, Nov 1939/Oct 1940, 551 images; July "
                "fascicle No. 357, pp. 337-362). GAP: no digital record "
                "for the 33rd Year (Nov 1942/Oct 1943) among the 34 "
                "annual-volume records. HathiTrust (010427604) covers "
                "only v. 1-14 (1910/11-1923/24) -- no 1940 volume. "
                "FOLLOW-UPS: the JO Extraordinary No. 92 original and "
                "the 30 June 1940 enabling decree are still unlocated.",
    },
    "src_mop192_jorf_1943_789": {
        "id": "src_mop192_jorf_1943_789",
        "title": "Decret n. 789 du 19 mars 1943 relatif a l'avance de "
                 "l'heure legale pour l'ete 1943, Journal officiel de "
                 "l'Etat francais (imprime a Vichy), n. 0070, 23 mars "
                 "1943, p. 834",
        "url": "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000843812",
        "license": "Licence Ouverte 2.0 (Legifrance/JORF).",
        "attribution": "Journal officiel de l'Etat francais, 23 mars "
                       "1943, p. 834 (Legifrance).",
        "note": "Mop-up-192 live-browser leg (2026-11-06): read verbatim "
                "from the Legifrance scanned JORF PDF (11.8 MB; copy in "
                "hidden_files/mop192-JODEF_19430323_70.pdf). Art. 1er: "
                "'L'heure legale fixee par le decret du 26 octobre 1942 "
                "sera avancee d'une heure le 29 mars 1943, a deux "
                "heures.' Signed Vichy, 19 mars 1943, Pierre Laval; "
                "Jean Bichelonne. Contains NO mention of Algeria, "
                "Tunisia, April, or a return date -- the Tunisian scope "
                "of the 29 March advance is unproven from this text "
                "alone. The Legifrance page offers only the "
                "Vichy-printed JORF PDF; no separate March Alger-edition "
                "decree text was found.",
    },
    "src_mop192_jorf_1943_retour_hiver": {
        "id": "src_mop192_jorf_1943_retour_hiver",
        "title": "Decret du 15 septembre 1943 relatif au retour a "
                 "l'heure d'hiver, Journal officiel de la Republique "
                 "francaise (imprime a Alger), n. 0019, 16 septembre "
                 "1943, p. 129",
        "url": "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000841227",
        "license": "Licence Ouverte 2.0 (Legifrance/JORF).",
        "attribution": "Journal officiel de la Republique francaise "
                       "(imprime a Alger), 16 septembre 1943, p. 129 "
                       "(Legifrance).",
        "note": "Mop-up-192 live-browser leg (2026-11-06): read verbatim "
                "from the Legifrance scanned JORF PDF (2.7 MB; copy in "
                "hidden_files/mop192-JORFA_19430916_19.pdf). Art. 1er: "
                "'Le retour a l'heure d'hiver aura lieu en Algerie et "
                "en Tunisie le 26 septembre 1943 a 2 heures. En "
                "consequence, l'heure sera retardee de 60 minutes.' "
                "Signed Alger, 15 septembre 1943, de Gaulle, Giraud; "
                "Rene Mayer. The 4 October date in the seed's Africa/"
                "Tunis fall-back is metropolitan France's return date "
                "(separate 13 September 1943 decree, not read in full). "
                "The same leg searched Legifrance's 1943 'heure legale' "
                "JORF texts, OldNews OCR and web search: the 1943 index "
                "returns ONLY the 19 March and 15 September decrees -- "
                "no 17 April fall-back or 25 April resumption decree "
                "exists in the index. CAVEAT: the Alger-edition April "
                "1943 issues themselves were not opened (OldNews viewer "
                "paywalled, Gallica Cloudflare-blocked); JOT April-May "
                "1943 (paper) unchecked.",
    },
}
for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    reg[sid] = entry

# ================= Egypt 1940 spring correction (7 cities x 2 rows) =====
EG1940_CORRECTION_NOTE = (
    "Mop-up-192 (2026-11-06): Proclamation No. 69, Hassan Sabry pacha, "
    "Cairo 10 July 1940 (Journal Officiel, Extraordinary No. 92), read "
    "verbatim from the Gazette des Tribunaux Mixtes (30e annee, No 357, "
    "Juillet 1940, p. 354) via CRL Digital Collections: summer time 15 "
    "July to the end of September 1940, 'a 23 heures de la nuit du 14 au "
    "15 Juillet 1940, l'heure actuelle sera avancee de soixante minutes' "
    "= 1940-07-14T21:00:00Z -- ONE HOUR EARLIER than the seed's "
    "1940-07-14T22:00:00Z (see no-op row). Corrects the seed instant. "
    "TWO FLAGS: (1) the order is NOT a British military order on its "
    "face -- an Egyptian Prime Minister's proclamation under the decree "
    "of 30 June 1940 (corrects the OCO-derived premise in mop-186/191); "
    "(2) the printed text is internally inconsistent -- the first "
    "sentence says legal time will be 'retardee de soixante minutes' "
    "while the operative sentence says 'avancee' (both verified at 4x "
    "zoom); the advance is operative and 'retardee' looks like a "
    "Gazette misprint, but the JO original should be checked before the "
    "rule is treated as settled. The fall-back hour is UNSTATED ('until "
    "the end of September'), so the seed's 1940-09-30T21:00:00Z "
    "fall-back instant is NOT re-timed from this text."
)
EG1940_NOOP_NOTE = (
    "No transition here: the 1940 spring advance happened at "
    "1940-07-14T21:00:00Z (preceding row), not at the seed's "
    "1940-07-14T22:00:00Z -- Proclamation No. 69, Hassan Sabry, Cairo "
    "10 July 1940 (JO Extraordinary No. 92), clocks advanced 60 minutes "
    "at 23:00 local on the night of 14-15 July 1940."
)
n_eg1940 = 0
for k in EGYPT_CITIES:
    ovs = cities[k]["overrides"]
    for r in (
        {
            "city": k,
            "at_utc": "1940-07-14T21:00:00Z",
            "offset_before_s": 7200,
            "offset_after_s": 10800,
            "abbr_before": "EET",
            "abbr_after": "EEST",
            "kind": "dst",
            "source": "src_mop192_crl_gazette_tribunaux_mixtes",
            "certainty": "certain",
            "note": EG1940_CORRECTION_NOTE,
        },
        {
            "city": k,
            "at_utc": "1940-07-14T22:00:00Z",
            "offset_before_s": 10800,
            "offset_after_s": 10800,
            "abbr_before": "EEST",
            "abbr_after": "EEST",
            "kind": "dst",
            "source": "src_mop192_crl_gazette_tribunaux_mixtes",
            "certainty": "certain",
            "note": EG1940_NOOP_NOTE,
        },
    ):
        assert all(o["at_utc"] != r["at_utc"] for o in ovs), (k, r["at_utc"])
        ovs.append(r)
        n_eg1940 += 1
    ovs.sort(key=lambda o: o["at_utc"])
assert n_eg1940 == 14, n_eg1940

# ================= Tunisia 1943 (tunis-tn) ==============================
tunis = cities["tunis-tn"]
ovs = tunis["overrides"]

# (a) Spring annotation at the seed instant (restates seed values):
# the 29 Mar advance hour is decree-verified, but the decree does not
# name Tunisia and press OCR reports a further advance 22-23 May 1943.
SPRING_NOTE = (
    "ANNOTATION, NOT A CORRECTION: values restate the seed's Africa/"
    "Tunis 1943-03-29 spring (CET +1 -> CEST +2) at the seed instant; "
    "the merged timeline is unchanged. Decret n. 789 du 19 mars 1943 "
    "(JORF Vichy n. 0070, 23 Mar 1943, p. 834) orders the advance 'le "
    "29 mars 1943, a deux heures' = 1943-03-29T01:00:00Z -- the seed "
    "instant is EXACT -- but the decree does NOT name Algeria or "
    "Tunisia, so its Tunisian scope is unproven (Tunis was under Axis "
    "occupation until 7 May 1943). OPEN QUESTION: contemporary press "
    "OCR reports a further advance in Algeria-Tunisia on the night of "
    "22-23 May 1943 (Le Petit Marocain, 19 May 1943: 'L'AVANCE DE "
    "L'HEURE EN ALGERIE - TUNISIE'; Le Tell, Blida, 22 May 1943: "
    "'AVANCE DE L'HEURE pendant la nuit du samedi 22 au dimanche 23 "
    "Mai') -- no decree text located, so it is unknown whether this "
    "was a second advance on top of 29 March or a Tunisia-only catch-up "
    "to Algeria's time after liberation. No May row is encoded. If a "
    "May decree is ever located, the spring timeline needs revisiting. "
    "(Mop-up-192 live-browser leg, 2026-11-06.)"
)
assert all(o["at_utc"] != "1943-03-29T01:00:00Z" for o in ovs)
ovs.append({
    "city": "tunis-tn",
    "at_utc": "1943-03-29T01:00:00Z",
    "offset_before_s": 3600,
    "offset_after_s": 7200,
    "abbr_before": "CET",
    "abbr_after": "CEST",
    "kind": "dst",
    "source": "src_mop192_jorf_1943_789",
    "certainty": "disputed",
    "note": SPRING_NOTE,
})

# (b) Replace the mop-up-190 disputed annotation at 17 Apr with a no-op
# cancelling the seed's 17 Apr fall-back.
APRIL_NOTE = (
    "No transition here: the seed's 17 Apr 1943 fall-back (CEST +2 -> "
    "CET +1) is CANCELLED. No instrument for it exists in the "
    "Legifrance 1943 'heure legale' JORF index, which returns only the "
    "19 March and 15 September 1943 decrees; no April press report of "
    "a fall-back or resumption was found in OldNews OCR or web search. "
    "The 15 September 1943 decree legislates a single season for "
    "Algeria and Tunisia (advance 29 Mar, return 26 Sep). REPLACES the "
    "mop-up-190 disputed annotation at this instant: the index negative "
    "+ the September decree + the May-advance press reports now support "
    "cancellation at probable. CAVEATS: the Alger-edition April 1943 "
    "issues themselves were not opened (OldNews viewer paywalled, "
    "Gallica Cloudflare-blocked); JOT April-May 1943 (paper) unchecked; "
    "press OCR reports a further advance on the night of 22-23 May 1943 "
    "with no decree text -- the May text is the remaining gap. Do not "
    "upgrade to certain until the April JOT/Alger issues are checked. "
    "(Mop-up-192 live-browser leg, 2026-11-06.)"
)
row_17apr = [o for o in ovs if o["at_utc"] == "1943-04-17T00:00:00Z"]
assert len(row_17apr) == 1, row_17apr
assert row_17apr[0]["certainty"] == "disputed"
assert row_17apr[0]["offset_before_s"] == 7200
assert row_17apr[0]["offset_after_s"] == 3600
row_17apr[0].update({
    "offset_before_s": 7200,
    "offset_after_s": 7200,
    "abbr_before": "CEST",
    "abbr_after": "CEST",
    "kind": "standard",
    "source": "src_mop192_jorf_1943_retour_hiver",
    "certainty": "probable",
    "note": APRIL_NOTE,
})

# (c) No-op cancelling the seed's 25 Apr resumption.
assert all(o["at_utc"] != "1943-04-25T01:00:00Z" for o in ovs)
ovs.append({
    "city": "tunis-tn",
    "at_utc": "1943-04-25T01:00:00Z",
    "offset_before_s": 7200,
    "offset_after_s": 7200,
    "abbr_before": "CEST",
    "abbr_after": "CEST",
    "kind": "dst",
    "source": "src_mop192_jorf_1943_retour_hiver",
    "certainty": "probable",
    "note": "No transition here: the seed's 25 Apr 1943 resumption "
            "(CET +1 -> CEST +2) is CANCELLED, for the same reasons as "
            "the 17 Apr fall-back (preceding row): no instrument in the "
            "Legifrance 1943 index, no April press report; the 15 "
            "September 1943 decree legislates a single season for "
            "Algeria and Tunisia. Same caveats apply (Alger April "
            "issues unopened; JOT April-May 1943 unchecked; 22-23 May "
            "advance press reports unresolved). (Mop-up-192 live-browser "
            "leg, 2026-11-06.)",
})

# (d) Fall correction: 26 Sep 1943 at 2h local CEST = 00:00Z.
FALL_NOTE = (
    "Mop-up-192 (2026-11-06): Decret du 15 septembre 1943 relatif au "
    "retour a l'heure d'hiver (JORF Alger n. 0019, 16 Sep 1943, "
    "p. 129), read verbatim from the Legifrance scanned JORF PDF: "
    "'Le retour a l'heure d'hiver aura lieu en Algerie et en Tunisie "
    "le 26 septembre 1943 a 2 heures. En consequence, l'heure sera "
    "retardee de 60 minutes.' 2h local (CEST, +2) = "
    "1943-09-26T00:00:00Z. Corrects the seed's 1943-10-04T00:00:00Z "
    "fall-back (see no-op row): 4 October is metropolitan France's "
    "return date (separate 13 September 1943 decree, not read in "
    "full), wrong for Tunisia. The same error pattern may affect the "
    "seed's Africa/Algiers 1943 fall row -- flagged for a future "
    "Algeria chunk; no algiers-dz city entry exists in this db."
)
assert all(o["at_utc"] != "1943-09-26T00:00:00Z" for o in ovs)
ovs.append({
    "city": "tunis-tn",
    "at_utc": "1943-09-26T00:00:00Z",
    "offset_before_s": 7200,
    "offset_after_s": 3600,
    "abbr_before": "CEST",
    "abbr_after": "CET",
    "kind": "standard",
    "source": "src_mop192_jorf_1943_retour_hiver",
    "certainty": "certain",
    "note": FALL_NOTE,
})
assert all(o["at_utc"] != "1943-10-04T00:00:00Z" for o in ovs)
ovs.append({
    "city": "tunis-tn",
    "at_utc": "1943-10-04T00:00:00Z",
    "offset_before_s": 3600,
    "offset_after_s": 3600,
    "abbr_before": "CET",
    "abbr_after": "CET",
    "kind": "standard",
    "source": "src_mop192_jorf_1943_retour_hiver",
    "certainty": "certain",
    "note": "No transition here: the 1943 return to winter time "
            "happened at 1943-09-26T00:00:00Z (preceding row), not at "
            "the seed's 1943-10-04T00:00:00Z -- Decret du 15 septembre "
            "1943 (JORF Alger n. 0019, 16 Sep 1943, p. 129) sets the "
            "Algeria/Tunisia return at 26 September, 2h local.",
})
ovs.sort(key=lambda o: o["at_utc"])

# ================= Manshurat note appends (Egypt cities) =================
# The 1983/1989 rows keep their seed instants (inference-only); the
# Manshurat PDFs read in full this run confirm no date/hour exists.
ADD_1983 = (
    " [Mop-up-192 addendum, 2026-11-06: the Manshurat PDF of Law "
    "51/1982 was read in full from the live browser (node/32831): it "
    "contains NO 12 July 1983 date and NO clock hour -- confirms the "
    "inference-only status. The live taxonomy/term/1542 listing shows "
    "11 acts on one page with no pagination; the earlier 6-vs-10 fetch "
    "counts were text-fetch artifacts.]"
)
ADD_1989 = (
    " [Mop-up-192 addendum, 2026-11-06: the Manshurat PDF of Law "
    "141/1988 was read in full from the live browser (node/31631): it "
    "contains NO 6 May 1989 date and NO clock hour -- confirms the "
    "inference-only status. Art. 1: 1 May to end of September, +60 min; "
    "Art. 2: Ramadan excepted each year.]"
)
STALE_1985 = ("The exact effective date of Law 4/1985 is not yet "
              "recovered - if it fell after 1 May 1985, the 1985 spring "
              "retraction needs review; encoded as probable.")
FIX_1985 = ("Mop-up-192 (2026-11-06): Law 4/1985's effective date is "
            "now confirmed as 1 May 1985 -- the Manshurat PDF "
            "(node/32973) read in full from the live browser (issued 23 "
            "Apr 1985, published 30 Apr 1985, in force 1 May 1985), "
            "independently corroborating the Gazette-plate read in "
            "mop-up-186; the 1985 spring retraction stands. Encoded as "
            "probable.")
n_1983 = n_1989 = n_1985 = 0
for k in EGYPT_CITIES:
    for o in cities[k]["overrides"]:
        if o["at_utc"] == "1983-07-11T23:00:00Z":
            assert o["source"] == "src-eg-law51-1982", (k, o)
            assert ADD_1983 not in o["note"]
            o["note"] += ADD_1983
            n_1983 += 1
        elif o["at_utc"] == "1989-05-05T23:00:00Z":
            assert o["source"] == "src-eg-law141-1988", (k, o)
            assert ADD_1989 not in o["note"]
            o["note"] += ADD_1989
            n_1989 += 1
        elif o["at_utc"] in ("1985-04-30T23:00:00Z", "1985-10-01T00:00:00Z",
                             "1986-04-30T23:00:00Z", "1986-10-01T00:00:00Z",
                             "1987-04-30T23:00:00Z", "1987-10-01T00:00:00Z"):
            assert STALE_1985 in o["note"], (k, o["at_utc"])
            o["note"] = o["note"].replace(STALE_1985, FIX_1985)
            n_1985 += 1
assert (n_1983, n_1989, n_1985) == (7, 7, 42), (n_1983, n_1989, n_1985)

# ================= Registry note appends (Manshurat re-reads) ============
ADD_REG_51 = (
    " [Mop-up-192 addendum, 2026-11-06: the Manshurat PDF was read in "
    "full again from the live browser (node/32831; Gazette No. 26 "
    "(repeated), 5 July 1982, p. 2): Art. 1 the 1 May-end September "
    "+60 min rule; Art. 2 Ramadan excepted; Art. 3 effective Sunday 25 "
    "July 1982. It contains NO 12 July 1983 date and NO clock hour -- "
    "independent confirmation of the mop-up-186 Gazette-plate read.]"
)
ADD_REG_141 = (
    " [Mop-up-192 addendum, 2026-11-06: the Manshurat PDF was read in "
    "full again from the live browser (node/31631; Gazette No. 19, 12 "
    "May 1988, p. 751): Art. 1 the 1 May-end September +60 min rule; "
    "Art. 2 Ramadan excepted; Art. 3 in force the day after "
    "publication. It contains NO 6 May 1989 date and NO clock hour -- "
    "independent confirmation of the mop-up-186 Gazette-plate read.]"
)
ADD_REG_4 = (
    " [Mop-up-192 addendum, 2026-11-06: the Manshurat PDF was read in "
    "full again from the live browser (node/32973): Art. 1 cancels Law "
    "51/1982; Art. 2 publication/effective day after publication; "
    "signed 3 Shaaban 1405 / 23 April 1985; issue 23 April 1985, "
    "publication 30 April 1985, effective 1 May 1985. Confirms the "
    "mop-up-186 Gazette-plate read and settles the effective date.]"
)
for sid, add in (("src-eg-law51-1982", ADD_REG_51),
                 ("src-eg-law141-1988", ADD_REG_141),
                 ("src-eg-law4-1985", ADD_REG_4)):
    assert sid in reg, sid
    assert "Mop-up-192 addendum" not in reg[sid].get("note", "")
    reg[sid]["note"] = reg[sid].get("note", "") + add
# Law 14/1995: no 'note' key yet; add the seed cross-check verification.
assert "src-eg-law14-1995" in reg
assert "note" not in reg["src-eg-law14-1995"]
reg["src-eg-law14-1995"]["note"] = (
    "Mop-up-192 (2026-11-06): the Manshurat PDF was read in full from "
    "the live browser (node/28713; Gazette No. 15 (repeated), 17 April "
    "1995): Art. 1 replaces Art. 1 of Law 141/1988 so DST runs from the "
    "last Friday of April until the end of the last Thursday of "
    "September each year, +60 minutes. Seed cross-check: the seed's "
    "Africa/Cairo 1995-2005 instants match this rule exactly under the "
    "midnight-local convention (springs 22:00Z the day before the last "
    "Friday; falls 21:00Z on the last Thursday); 2006-2010 falls deviate "
    "for Ramadan per Art. 2 of Law 141/1988. Verification only, no rows."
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
                r["at_utc"], r["offset_before_s"], prev["offset_after_s"])
        prev = r
    return len(rows_sorted)


chain_tunis = merged_chain("Africa/Tunis", cities["tunis-tn"])
for k in EGYPT_CITIES:
    merged_chain("Africa/Cairo", cities[k])

with open(cities_p, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=1)
with open(reg_p, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=1)

# Re-verify on disk.
cities2 = json.load(open(cities_p))
reg2 = json.load(open(reg_p))
assert len(cities2) == n_keys_before, (len(cities2), n_keys_before)
assert sum(1 for v in cities2.values() if isinstance(v, dict)) == n_cities_before
assert len(reg2) == n_reg_before + 3, len(reg2)
for sid in NEW_SOURCES:
    assert sid in reg2, sid
n_over = sum(len(v.get("overrides", [])) for k, v in cities2.items()
             if k != "_note")
assert n_over == n_over_before + 18, (n_over, n_over_before)
assert len(cities2["tunis-tn"]["overrides"]) == 9
print("mop-up-192 encode OK: 18 new rows (14 Egypt 1940 + 4 Tunisia "
      "1943) + 1 rewrite (17 Apr annotation -> no-op) + 56 note updates "
      "(Egypt 1983/1989/1985-87) + 4 registry notes; cities %d; sources "
      "%d (+3); overrides %d; Tunis merged chain %d rows"
      % (len(cities2), len(reg2), n_over, chain_tunis))

# Regenerate ATTRIBUTIONS.md (attributions only -- no zone recompile).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
