"""Mop-up-181 encoder (2026-11-05): t9b-m4 Spanish protectorate.

Two text passes + 1 live-browser GPA leg + parent firsthand checks, all
primary/PD/facts-only. BVPH deliberately NOT visited (5th consecutive 429
was 05:14 AM EST today; mop-up-180 said retry after days, not hours).

HEADLINE -- SEED CORRECTION, Atlantic/Canary 1940-1949: the seed models the
Canaries at -01 continuously from 1922-03-01 to a spurious 1946-09-30T02:00Z
-01 -> WET row. That row is FALSIFIED firsthand: there is no 1946-09-30
Canary instrument; the date is a timeanddate artifact (via Wikipedia fn. 8).
The operative instrument is the Orden de 4 de septiembre de 1946 (BOE num.
250, 7 Sept 1946, p. 6743, read firsthand), a FALLBACK on 29 Sept 1946,
+1 -> 0 at 1946-09-28T23:00Z, paired with the Orden de 23 de marzo de 1946
(BOE num. 84, 25 Mar 1946, p. 2296, read firsthand), advance 13 Apr 23:00.
The Canaries were at zone 0/+1 since 1940, not -01: Planesas (IGN 2013,
read firsthand by the parent this run) states the Orden de 7 de marzo de
1940 "no se hacia mencion explicita a la peninsula o a las islas Canarias,
por lo que se sobreentendia que era de aplicacion a todo el territorio
espanol" and "desde entonces, la hora normal en Canarias esta adelantada
con respecto a su huso horario, correspondiendo en su lugar al huso 0".
The table footnote states the Canary hour differs from the peninsular table
by one hour since 1 Mar 1922 (RD 11 Feb 1922). So the Canaries mirror the
peninsular DST cycle at one hour less, at the same UTC instants. ENCODED
(14 rows each, probable, on las-palmas-es + santa-cruz-de-tenerife-es):
1940-03-16T23:00Z -01 -> WET; DST pairs 1942-05-02/1942-08-31,
1943-04-17/1943-10-02, 1944-04-15/1944-09-30 (spring uses the rectified
15 Apr 23:00, BOE 22 Mar, not the original 16 Apr 00:00), 1945-04-14/
1945-09-29, 1946-04-13/1946-09-28, 1949-04-30/1949-10-01; plus a no-op at
the seed's 1946-09-30T02:00Z instant cancelling the spurious row. The
1942-45 and 1949 pairs rest on Planesas's table + the standing one-hour
rule (probable, not certain: the orders carry no territorial clause).

PASS A: 1919 DST decree's BOE-A identifier SOLVED: BOE-A-1919-2092
(Gaceta num. 88, 29 Mar 1919, pp. 1217-1218; Ministerio de Abastecimientos;
Leonardo Rodriguez). Start 6 Apr 1919 23:00 certain from the decree; end
6 Oct, no hour in the decree -- return hour (25:00 -> 24:00, i.e.
1919-10-07T00:00Z) from the separate RO of 22 Sept 1919 (Gaceta 23 Sept)
as tabulated by Planesas; that RO's BOE-A identifier is still unrecovered.
The decree contains no territorial-scope wording. The seed's Europe/Madrid
1919 pair already matches both instants exactly, so no city rows follow;
the registry entry is corrected instead. Ceuta 1918-19 practice: UNDECIDED
(honest negative) -- no Ceuta-specific clock evidence via any non-BVPH
text route; BOP Cadiz (Diputacion Archivo Digital) and BNE Diario de
Cadiz need live-browser reads (handoffs in mop181-A-findings.json).

PASS B: Orden de 12 de febrero de 1947 (BOE num. 50, 19 Feb 1947,
pp. 1188-1190) read FIRSTHAND -- art. 13 specialty rule: peninsular
dispositions applied in the AOE only where the Presidency determined it,
effective 20 days after publication in the Boletin Oficial del AOE. The
enabling Decreto de 20 de julio de 1946 (BOE num. 205) art. 6 is only a
generic enabling clause, not itself a specialty rule. Ifni: NO encoding
justified -- neither the Boletin Oficial del AOE (1946-58) nor the
Boletin Oficial de la Provincia de Ifni (1958-69) is readable online and
no call numbers were established (BNE Seccion de Africa / AGA Fondo Africa
leads). NEW ROUTE: the AOE weekly magazine is digitized in Jable (647 of
1245 issues, OCR'd PDFs) -- registered as a lead-only source. The
1946-09-30 Canary premise is falsified (see headline). The 1969-06-30
flag cannot be an AOE weekly notice (weekly ceased 31 Dec 1968).

GPA LEG (live browser 2026-11-05 08:14-08:26 AM EST): all eight remaining
Tangier candidate pages read from page image + OCR -- 1950.09.15 p. 2,
1950.09.22 p. 2, 1950.10.13 p. 4, 1950.12.08 p. 6, 1949.12.09 p. 6,
1949.12.16 pp. 4 and 9, 1950.07.14 p. 3 -- NO clock-change notice on any.
The September 'advance' + 'clock' hits are false hits from one Korea-war
editorial (Inchon; 'clock' as idiom, 'advance' as troop advance). KEY:
Eastview's 1950.09.15 and 1950.09.22 folders contain the SAME issue
(No. 4307, 22 Sept 1950); the 15 Sept issue as such was not found.
Tangier's 1950 spring advance (seed 1950-06-11) stays unverified. 0 rows.

ENCODED: 28 rows (14 x 2 Canary cities) + 3 new registry sources
(1947 Orden, 1946 Decreto, Jable AOE weekly lead-only) + note updates on
6 existing registry entries (1919 Gaceta, 1946 Mar orden, 1946 Sept orden,
Planesas, 1940 Orden, GPA clock-pages). 0 rows deleted, 0 cities added.
Still open: 1939 Canary DST (Civil-War two-zone complication, unencoded);
1919 RO 22 Sept BOE-A identifier; Ceuta 1918-19 via BOP Cadiz / BNE live
browser; Ifni bulletins (BNE/AGA catalog queries; Jable live search);
BVPH 1925 completion + 1956 nos. 1-26 (retry after days, not hours);
Tetouan 1956 gazette via any holding.
See hidden_files/mop181-A/B-findings.json, mop181-browser-findings.json,
mop181-summary.json.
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
assert n_keys_before == 811 and n_cities_before == 810, (n_keys_before, n_cities_before)
assert n_reg_before == 1604, n_reg_before
assert "src_iana_2026e" in reg

# Seed sanity: Atlantic/Canary must carry the spurious 1946-09-30 row.
can_zone = zones["Atlantic/Canary"]["transitions"]
spur = [t for t in can_zone if t["at_utc"] == "1946-09-30T02:00:00Z"]
assert len(spur) == 1, spur
r = spur[0]
assert (r["offset_before_s"], r["offset_after_s"], r["abbr_before"],
        r["abbr_after"], r["kind"]) == (-3600, 0, "-01", "WET", "decree"), r
assert [t for t in can_zone if "1940" <= t["at_utc"][:4] <= "1949"] == spur, \
    "seed has other 1940-49 Canary rows"

# Seed sanity: Europe/Madrid peninsular instants (Planesas-verified).
mad_zone = zones["Europe/Madrid"]["transitions"]
expected_mad = {
    "1940-03-16T23:00:00Z": (0, 3600),
    "1942-05-02T22:00:00Z": (3600, 7200),
    "1942-08-31T23:00:00Z": (7200, 3600),
    "1943-04-17T22:00:00Z": (3600, 7200),
    "1943-10-02T23:00:00Z": (7200, 3600),
    "1944-04-15T22:00:00Z": (3600, 7200),
    "1944-09-30T23:00:00Z": (7200, 3600),
    "1945-04-14T22:00:00Z": (3600, 7200),
    "1945-09-29T23:00:00Z": (7200, 3600),
    "1946-04-13T22:00:00Z": (3600, 7200),
    "1946-09-28T23:00:00Z": (7200, 3600),
    "1949-04-30T22:00:00Z": (3600, 7200),
    "1949-10-01T23:00:00Z": (7200, 3600),
}
for at, (ob, oa) in expected_mad.items():
    rows = [t for t in mad_zone if t["at_utc"] == at]
    assert len(rows) == 1, (at, rows)
    assert (rows[0]["offset_before_s"], rows[0]["offset_after_s"]) == (ob, oa), rows[0]

MIRROR_NOTE = (
    "Canary mirror of the peninsular change (Planesas table; the Canary hour "
    "differs from the peninsular table by one hour since 1 Mar 1922, RD 11 Feb "
    "1922): the general national order set the peninsular change at {pen_local} "
    "(seed Europe/Madrid {pen_utc}); the Canaries, one hour behind by the "
    "standing rule, changed {ob} -> {oa} at the same UTC instant. Probable: "
    "the order carries no territorial clause; the mirror follows the standing "
    "one-hour rule, not a Canary-specific text."
)

ROWS = [
    ("1940-03-16T23:00:00Z", -3600, 0, "-01", "WET", "decree",
     "src_es_boe_orden_1940_03_07",
     "Canary correction: the Orden de 7 de marzo de 1940 advanced legal time "
     "60 min on Sat 16 Mar at 23:00 (BOE num. 68, 8 Mar 1940, read firsthand "
     "in mop-up-131/147). Planesas (IGN 2013, read firsthand this run) states "
     "the order made no explicit mention of the peninsula or the Canaries and "
     "was understood to apply to the whole Spanish territory, so Canary "
     "normal time is zone 0 from here, not -01 as the seed models it. The "
     "Canaries moved -01 -> WET at the same UTC instant as the peninsular "
     "0 -> +1 (seed Europe/Madrid 1940-03-16T23:00Z). Probable: the Orden "
     "carries no territorial clause; the whole-territory reading is "
     "Planesas's. The one-hour peninsular/Canary difference follows RD 11 Feb "
     "1922."),
    ("1942-05-02T22:00:00Z", 0, 3600, "WET", "WEST", "dst",
     "src_ign_planesas_hora_oficial",
     MIRROR_NOTE.format(pen_local="2 May 1942 23:00 -> 24:00 (O. 1 de mayo "
                        "de 1942, BOE 2 de mayo)",
                        pen_utc="1942-05-02T22:00Z", ob="0", oa="+1")),
    ("1942-08-31T23:00:00Z", 3600, 0, "WEST", "WET", "standard",
     "src_ign_planesas_hora_oficial",
     MIRROR_NOTE.format(pen_local="1 Sept 1942 01:00 -> 00:00 (O. 28 de "
                        "agosto de 1942, BOE 29 de agosto)",
                        pen_utc="1942-08-31T23:00Z", ob="+1", oa="0")),
    ("1943-04-17T22:00:00Z", 0, 3600, "WET", "WEST", "dst",
     "src_ign_planesas_hora_oficial",
     MIRROR_NOTE.format(pen_local="17 Apr 1943 23:00 -> 24:00 (O. 24 de "
                        "marzo de 1943, BOE 25 de marzo)",
                        pen_utc="1943-04-17T22:00Z", ob="0", oa="+1")),
    ("1943-10-02T23:00:00Z", 3600, 0, "WEST", "WET", "standard",
     "src_ign_planesas_hora_oficial",
     MIRROR_NOTE.format(pen_local="3 Oct 1943 01:00 -> 00:00 (O. 8 de "
                        "septiembre de 1943, BOE 10 de septiembre)",
                        pen_utc="1943-10-02T23:00Z", ob="+1", oa="0")),
    ("1944-04-15T22:00:00Z", 0, 3600, "WET", "WEST", "dst",
     "src_ign_planesas_hora_oficial",
     "Canary mirror of the peninsular DST advance (Planesas table; the "
     "Canary hour differs from the peninsular table by one hour since 1 Mar "
     "1922, RD 11 Feb 1922). O. 20 de marzo de 1944 (BOE 21 Mar) first set "
     "16 Apr 00:00 -> 01:00; RECTIFIED BOE 22 Mar to 15 Apr 23:00 -> 24:00 "
     "(seed Europe/Madrid 1944-04-15T22:00Z). The Canaries advanced 0 -> +1 "
     "at the same UTC instant. Probable: the order carries no territorial "
     "clause; the mirror follows the standing one-hour rule."),
    ("1944-09-30T23:00:00Z", 3600, 0, "WEST", "WET", "standard",
     "src_ign_planesas_hora_oficial",
     MIRROR_NOTE.format(pen_local="1 Oct 1944 01:00 -> 00:00 (O. 13 de "
                        "septiembre de 1944, BOE 14 de septiembre)",
                        pen_utc="1944-09-30T23:00Z", ob="+1", oa="0")),
    ("1945-04-14T22:00:00Z", 0, 3600, "WET", "WEST", "dst",
     "src_ign_planesas_hora_oficial",
     MIRROR_NOTE.format(pen_local="14 Apr 1945 23:00 -> 24:00 (O. 22 de "
                        "marzo de 1945, BOE 24 de marzo)",
                        pen_utc="1945-04-14T22:00Z", ob="0", oa="+1")),
    ("1945-09-29T23:00:00Z", 3600, 0, "WEST", "WET", "standard",
     "src_ign_planesas_hora_oficial",
     MIRROR_NOTE.format(pen_local="30 Sept 1945 01:00 -> 00:00 (O. 7 de "
                        "septiembre de 1945, BOE 12 de septiembre)",
                        pen_utc="1945-09-29T23:00Z", ob="+1", oa="0")),
    ("1946-04-13T22:00:00Z", 0, 3600, "WET", "WEST", "dst",
     "src_es_boe_1946_orden_23marzo",
     "Orden de 23 de marzo de 1946 (BOE num. 84, 25 Mar 1946, p. 2296), "
     "read firsthand: advance Sat 13 Apr 1946 at 23:00. The order carries no "
     "territorial clause; the Canaries, one hour behind the peninsula by RD "
     "11 Feb 1922, advanced 0 -> +1 at the same UTC instant as the "
     "peninsular 1946-04-13T22:00Z row (seed Europe/Madrid). Probable "
     "(Canary application by the standing one-hour rule, not by text)."),
    ("1946-09-28T23:00:00Z", 3600, 0, "WEST", "WET", "standard",
     "src_es_boe_1946_orden_4sept",
     "Orden de 4 de septiembre de 1946 (BOE num. 250, 7 Sept 1946, "
     "p. 6743), read firsthand: 28 Sept 1946 is a 25-hour day; at 01:00 on "
     "29 Sept clocks go back to 24:00. The Canaries fell back +1 -> 0 at the "
     "same UTC instant as the peninsular 1946-09-28T23:00Z row (seed "
     "Europe/Madrid). Probable (Canary application by the standing "
     "one-hour rule, not by text)."),
    ("1946-09-30T02:00:00Z", 0, 0, "WET", "WET", "decree",
     "src_es_boe_1946_orden_4sept",
     "No-op cancelling the seed's 1946-09-30T02:00:00Z -01 -> WET row: no "
     "30 September 1946 Canary change happened. The date is a timeanddate "
     "artifact (via Wikipedia fn. 8); no instrument exists. The operative "
     "instrument is the Orden de 4 de septiembre de 1946 (BOE num. 250, "
     "7 Sept 1946, p. 6743, read firsthand), whose fallback was 29 Sept "
     "(1946-09-28T23:00Z, encoded above). The Canaries were already at WET "
     "(0) -- zone 0 since the 1940 Orden -- so the city stays 0 here."),
    ("1949-04-30T22:00:00Z", 0, 3600, "WET", "WEST", "dst",
     "src_ign_planesas_hora_oficial",
     MIRROR_NOTE.format(pen_local="30 Apr 1949 23:00 -> 24:00 (O. 25 de "
                        "abril de 1949, BOE 26 de abril)",
                        pen_utc="1949-04-30T22:00Z", ob="0", oa="+1")),
    ("1949-10-01T23:00:00Z", 3600, 0, "WEST", "WET", "standard",
     "src_ign_planesas_hora_oficial",
     MIRROR_NOTE.format(pen_local="2 Oct 1949 01:00 -> 00:00 (O. 18 de "
                        "septiembre de 1949, BOE 20 de septiembre)",
                        pen_utc="1949-10-01T23:00Z", ob="+1", oa="0")),
]

for key in ("las-palmas-es", "santa-cruz-de-tenerife-es"):
    city = cities[key]
    assert city["overrides"][0]["at_utc"] == "-9999-01-01T00:00:00Z"
    for at, *_ in ROWS:
        assert not [o for o in city["overrides"] if o["at_utc"] == at], (key, at)
    for at, ob, oa, ab, aa, kind, src, note in ROWS:
        assert src in reg, src
        city["overrides"].append({
            "at_utc": at, "offset_before_s": ob, "offset_after_s": oa,
            "abbr_before": ab, "abbr_after": aa, "kind": kind,
            "source": src, "certainty": "probable", "note": note,
        })
    ats = [o["at_utc"] for o in city["overrides"]]
    assert ats == sorted(ats), key

# ---- registry: 3 new sources ----
ATT = ("España, Boletín Oficial del Estado / Gaceta de Madrid "
       "(public domain: edict of government, Ley de Propiedad Intelectual "
       "Art. 13)")
reg["src_es_orden_1947_aoe"] = {
    "id": "src_es_orden_1947_aoe",
    "title": ("Orden de 12 de febrero de 1947 sobre organizacion de los "
               "territorios del Africa Occidental Espanola (BOE num. 50, "
               "19 de febrero de 1947, pp. 1188-1190)"),
    "url": "https://www.boe.es/gazeta/dias/1947/02/19/pdfs/BOE-1947-50.pdf",
    "license": "public-domain",
    "attribution": ATT,
    "note": ("Mop-up-181: read firsthand from the BOE PDF. Art. 13 "
             "(principio de especialidad reglamentaria): laws, decrees, "
             "ordinances and dispositions apply in the AOE territories only "
             "where the Presidency of the Government determines their "
             "application, taking effect 20 days after publication in the "
             "Boletin Oficial del Africa Occidental Espanola unless "
             "otherwise stated. Art. 2: the Presidency alone governs the "
             "AOE. Consequence: no peninsular time decree can be assumed to "
             "have applied in Ifni; application turns on the still-unread "
             "AOE boletin. No Ifni encoding follows from this Orden."),
}
reg["src_es_decreto_1946_07_20"] = {
    "id": "src_es_decreto_1946_07_20",
    "title": ("Decreto de 20 de julio de 1946 (BOE num. 205, 24 de julio "
               "de 1946, pp. 5850-5851)"),
    "url": "https://www.boe.es/gazeta/dias/1946/07/24/pdfs/BOE-1946-205.pdf",
    "license": "public-domain",
    "attribution": ATT,
    "note": ("Mop-up-181: read firsthand. Creates the Gobierno del Africa "
             "Occidental Espanola from Ifni + Spanish Sahara (arts. 1-2) "
             "and puts government/administration in the Presidency's hands; "
             "art. 6 is a generic enabling clause (the Presidency will "
             "issue the provisions needed to execute the decree), NOT itself "
             "a specialty rule -- the written specialty rule dates from the "
             "Orden of 12 Feb 1947. Timing note: the Sept 1946 time order "
             "therefore predates the written specialty rule; its application "
             "in Ifni is undocumented either way."),
}
reg["src_mop181_jable_aoe_weekly"] = {
    "id": "src_mop181_jable_aoe_weekly",
    "title": ("A.O.E. : revista ilustrada del Africa Occidental Espanola "
               "(weekly magazine, 1945-1968), Jable / ULPGC"),
    "url": "https://jable.ulpgc.es/buscar?id=0009755624",
    "license": ("magazine (copyrighted); used as evidence of fact / search "
                "counts only; no article text ingested"),
    "attribution": ("A.O.E. revista ilustrada, via Jable (Biblioteca "
                    "Universitaria, Universidad de Las Palmas de Gran "
                    "Canaria)"),
    "note": ("Mop-up-181, LEAD ONLY: the Boletin Oficial del AOE itself is "
             "not readable online; this weekly magazine (a different "
             "publication, 647 of 1245 issues digitized, OCR'd PDFs) is the "
             "only AOE-period source readable online found this run -- it "
             "reprinted some boletin content (e.g. the 1955 health "
             "ordinance), so it may carry clock notices. Live Jable "
             "full-text search still needed around 1949-04-30 (issue 1 May "
             "1949) and 1967-06-03 (issue 4 June 1967). No rows cite this "
             "source."),
}

# ---- registry: note updates on existing entries ----
reg["src_es_gaceta_1919_rd_hora_verano"]["note"] += (
    " CORRECTION (Mop-up-181, 2026-11-05): the DST decree's own BOE-A "
    "identifier is BOE-A-1919-2092 (BOE doc page; per-disposition PDF "
    "https://www.boe.es/datos/pdfs/BOE//1919/088/A01217-01218.pdf). Start "
    "6 Apr 1919 23:00 certain from the decree text (Ministerio de "
    "Abastecimientos; Leonardo Rodriguez); end 6 Oct 1919, no hour in the "
    "decree -- the return hour (25:00 -> 24:00, i.e. 1919-10-07T00:00Z) "
    "comes from the separate RO of 22 Sept 1919 (Gaceta 23 Sept) as "
    "tabulated by Planesas; that RO's BOE-A identifier is still "
    "unrecovered. The decree contains no territorial-scope wording. The "
    "seed's Europe/Madrid 1919 pair already matches both instants exactly, "
    "so no city rows follow.")
reg["src_es_boe_1946_orden_23marzo"]["note"] += (
    " Mop-up-181: read firsthand from the BOE PDF "
    "(https://www.boe.es/gazeta/dias/1946/03/25/pdfs/BOE-1946-84.pdf). "
    "Art. 1: advance Sat 13 Apr 1946 at 23:00. No territorial clause. "
    "Canary application: the Canaries advanced 0 -> +1 at the same UTC "
    "instant (1946-04-13T22:00Z) by the standing one-hour rule (RD 11 Feb "
    "1922); encoded probable on las-palmas-es + santa-cruz-de-tenerife-es.")
reg["src_es_boe_1946_orden_23marzo"]["url"] = \
    "https://www.boe.es/gazeta/dias/1946/03/25/pdfs/BOE-1946-84.pdf"
reg["src_es_boe_1946_orden_4sept"]["note"] += (
    " Mop-up-181: re-read firsthand from the BOE PDF. The 29 Sept fallback "
    "(1946-09-28T23:00Z) governed the Canaries too, by the standing "
    "one-hour rule -- the earlier note's claim that 'the Canarian 1946 "
    "instrument is separate and unlocated' is WITHDRAWN: no separate "
    "Canarian instrument exists; the 1946-09-30 date is a timeanddate "
    "artifact (via Wikipedia), and the seed's Atlantic/Canary "
    "1946-09-30T02:00Z -01 -> WET row is falsified. Encoded probable on "
    "las-palmas-es + santa-cruz-de-tenerife-es (fallback + no-op cancelling "
    "the spurious seed row).")
reg["src_ign_planesas_hora_oficial"]["note"] += (
    " Mop-up-181: parent read the full text + 1939-1949 table firsthand "
    "(IGN PDF via mirror). Table footnote states the Canary hour differs "
    "from the table by one hour since 1 Mar 1922 (RD 11 Feb 1922); text: "
    "the 1940 Orden was understood to apply to the whole territory, so "
    "Canary normal time is zone 0 from 1940. Used as the basis (probable) "
    "for the Canary mirror rows 1940-1949 on las-palmas-es + "
    "santa-cruz-de-tenerife-es. 1944 spring uses the rectified 15 Apr 23:00 "
    "(BOE 22 Mar), not the original 16 Apr 00:00.")
reg["src_es_boe_orden_1940_03_07"]["note"] += (
    " Mop-up-181: Canary application now encoded (probable) on "
    "las-palmas-es + santa-cruz-de-tenerife-es: -01 -> WET "
    "1940-03-16T23:00Z, per Planesas's whole-territory understanding + RD "
    "11 Feb 1922 one-hour rule. The scope limit in the note above (no "
    "territorial clause; does not prove protectorate application) still "
    "stands for Morocco/Ifni -- this encoding is Canaries-only.")
reg["src_gpa_tangier_gazette_1949_1950_clock_pages"]["note"] += (
    " Mop-up-181 (live GPA leg, 2026-11-05 08:14-08:26 AM EST): all eight "
    "remaining candidate pages read from page image + OCR -- 1950.09.15 "
    "p. 2, 1950.09.22 p. 2, 1950.10.13 p. 4, 1950.12.08 p. 6, 1949.12.09 "
    "p. 6, 1949.12.16 pp. 4 and 9, 1950.07.14 p. 3 -- NO clock-change "
    "notice on any. The September 'advance' + 'clock' hits are false hits "
    "from one Korea-war editorial (Inchon; 'clock' as idiom, 'advance' as "
    "troop advance). KEY: Eastview's 1950.09.15 and 1950.09.22 folders "
    "contain the SAME issue (No. 4307, 22 Sept 1950); the 15 Sept issue as "
    "such was not found. Other 'clock' hits: Christmas-gift ads, a UNESCO "
    "space-travel column, church service times. Tangier's 1950 spring "
    "advance (seed 1950-06-11) stays unverified.")


def merged_chain(zone_name, city):
    merged = {}
    for t in zones[zone_name]["transitions"]:
        merged[t["at_utc"]] = dict(t)
    for o in city["overrides"]:
        merged[o["at_utc"]] = dict(o)
    rows = [merged[k] for k in sorted(merged)]
    prev = None
    for r in rows:
        if prev is not None:
            assert r["at_utc"] > prev["at_utc"], r
            assert r["offset_before_s"] == prev["offset_after_s"], (
                r["at_utc"], r["offset_before_s"], prev["offset_after_s"])
        prev = r
    return len(rows)


n_merged = {}
for key in ("las-palmas-es", "santa-cruz-de-tenerife-es"):
    n_merged[key] = merged_chain("Atlantic/Canary", cities[key])

with open(cities_p, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=2)
with open(reg_p, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=2)

# Re-verify on disk.
cities2 = json.load(open(cities_p))
reg2 = json.load(open(reg_p))
assert len(cities2) == n_keys_before, (len(cities2), n_keys_before)
assert sum(1 for v in cities2.values() if isinstance(v, dict)) == n_cities_before
assert len(reg2) == n_reg_before + 3, len(reg2)
assert len(cities2["las-palmas-es"]["overrides"]) == 2 + 14
assert len(cities2["santa-cruz-de-tenerife-es"]["overrides"]) == 2 + 14
print("mop-up-181: 28 Canary rows (14 x 2 cities); keys %d; cities %d; "
      "registry %d (+3); merged rows %s; chains OK"
      % (len(cities2), n_cities_before, len(reg2), n_merged))

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.222.0] - 2026-11-05

Mop-up-181 (t9b-m4-spanish-protectorate: Canary 1940-49 seed correction + 1919 BOE-A recovery + Ifni Orden 1947 + Tangier GPA completion) via 2 research passes + 1 live-browser GPA leg + parent firsthand checks, all primary/PD/facts-only. 810 cities (+0), 1607 sources (+3), 28 new rows, validate 13/13, 0 merged-chain breaks. HEADLINE -- SEED CORRECTION, Atlantic/Canary 1940-1949: the seed models the Canaries at -01 continuously from 1922-03-01 to a spurious 1946-09-30T02:00Z -01 -> WET row. That row is FALSIFIED firsthand: there is no 1946-09-30 Canary instrument; the date is a timeanddate artifact (via Wikipedia fn. 8). The operative instrument is the Orden de 4 de septiembre de 1946 (BOE num. 250, 7 Sept 1946, p. 6743, read firsthand), a FALLBACK on 29 Sept 1946, +1 -> 0 at 1946-09-28T23:00Z, paired with the Orden de 23 de marzo de 1946 (BOE num. 84, 25 Mar 1946, p. 2296, read firsthand), advance 13 Apr 23:00. The Canaries were at zone 0/+1 since 1940, not -01: Planesas (IGN 2013, read firsthand by the parent this run) states the Orden de 7 de marzo de 1940 was understood to apply to the whole Spanish territory and Canary normal time has been zone 0 since, and the table footnote states the Canary hour differs from the peninsular table by one hour since 1 Mar 1922 (RD 11 Feb 1922). So the Canaries mirror the peninsular DST cycle at one hour less, at the same UTC instants. ENCODED (14 rows each, probable, on las-palmas-es + santa-cruz-de-tenerife-es): 1940-03-16T23:00Z -01 -> WET; DST pairs 1942-05-02/1942-08-31, 1943-04-17/1943-10-02, 1944-04-15/1944-09-30 (spring uses the rectified 15 Apr 23:00, BOE 22 Mar), 1945-04-14/1945-09-29, 1946-04-13/1946-09-28, 1949-04-30/1949-10-01; plus a no-op at the seed's 1946-09-30T02:00Z instant cancelling the spurious row. The earlier registry claim that 'the Canarian 1946 instrument is separate and unlocated' is WITHDRAWN. 1919: the DST decree's BOE-A identifier is SOLVED -- BOE-A-1919-2092 (Gaceta num. 88, 29 Mar 1919, pp. 1217-1218; start 6 Apr 23:00 certain; end 6 Oct, hour from the separate RO of 22 Sept 1919 per Planesas, BOE-A still unrecovered; decree scope-silent). The seed's Europe/Madrid 1919 pair already matches both instants exactly, so no rows; registry entry corrected. IFNI: Orden de 12 de febrero de 1947 (BOE num. 50, 19 Feb 1947) read FIRSTHAND -- art. 13 specialty rule (peninsular dispositions applied in the AOE only where the Presidency determined it, 20 days after publication in the AOE boletin); the enabling Decreto de 20 de julio de 1946 art. 6 is only a generic enabling clause. No Ifni encoding justified -- neither AOE nor Ifni boletin is readable online and no call numbers were established (BNE Seccion de Africa / AGA Fondo Africa leads); NEW ROUTE: the AOE weekly magazine is digitized in Jable (647 of 1245 issues, OCR'd PDFs), registered lead-only. TANGIER GPA leg COMPLETE (live browser 08:14-08:26 AM EST): all eight remaining candidate pages read -- 1950.09.15 p. 2, 1950.09.22 p. 2, 1950.10.13 p. 4, 1950.12.08 p. 6, 1949.12.09 p. 6, 1949.12.16 pp. 4 and 9, 1950.07.14 p. 3 -- NO clock-change notice on any; the September 'advance' + 'clock' hits are false hits from one Korea-war editorial, and Eastview's 1950.09.15 and 1950.09.22 folders contain the SAME issue (No. 4307, 22 Sept 1950). Tangier's 1950 spring advance (seed 1950-06-11) stays unverified. CEUTA 1918-19: UNDECIDED (honest negative, no non-BVPH evidence; BOP Cadiz / BNE Diario de Cadiz live-browser reads still open). BVPH NOT visited this run (429 block; retry after days, not hours). Still open: 1939 Canary DST (Civil-War two-zone complication, unencoded); 1919 RO 22 Sept BOE-A identifier; Ceuta 1918-19 via BOP Cadiz/BNE; Ifni bulletins (BNE/AGA catalog queries; Jable live search); BVPH 1925 completion + 1956 nos. 1-26; Tetouan 1956 gazette via any holding.
- Findings: hidden_files/mop181-A-findings.json + hidden_files/mop181-B-findings.json + hidden_files/mop181-browser-findings.json + hidden_files/mop181-summary.json; encoder: tools/mop181_encode.py.

"""
with open(os.path.join(DB, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.221.0]"), old[:40]
with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.222.0 prepended")
