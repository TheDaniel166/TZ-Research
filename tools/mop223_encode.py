#!/usr/bin/env python3
"""Mop-up-223 encoder (parent). Bank item mop99 follow-through: AOF
post-1912 zone changes (Dahomey/Niger +1 adoptions, French-Sudan return to
GMT, JO AOF republication, Recueil Tableau 18b).

HEADLINE: THE 1934 INSTRUMENT IS FOUND AND READ VERBATIM (parent leg 4,
Gallica): Arrêté of the Governor-General (Dakar, 26 Feb 1934, Brévié)
amending Nº 1077 of 22 Sep 1911, JO du Soudan français, 15 May 1934, A29
N671, pp. 246-247 (Gallica ark bpt6k9646052z). Art. 1er re-states the three
zones with slightly redrawn boundaries: 1° Fuseau nº 23 (-1) for Mauritania,
Senegal, Dakar, Guinea, western Sudan to the eastern limit of the Bamako,
Nara and Néma cercles; 2° Fuseau nº 0 (GMT) for Côte d'Ivoire, Dahomey,
Sudan east of that limit, and Niger except Agadès/Bilma/Zinder/Manga/
N'Guigmi; 3° Fuseau nº 1 (+1) for Agadès/Bilma/Zinder/Manga/N'Guigmi.
NO city offset changes in 1934: every AOF city keeps its 1911 zone. The
seed's 1934-02-26 rows are therefore refuted AS STATED for all eight AOF
cities that carry them — the mop-up-222 no-ops are confirmed and the three
remaining disputed annotations (Porto-Novo, Cotonou, Timbuktu) become
no-ops this run.

ALMANAC FIRSTHAND (parent leg 1, HathiTrust Record 006085044): The American
Nautical Almanac for the Year 1959, List II p. 264 ("STANDARD TIMES
(Corrected to December 1956)"), read from the UC copy (seq 278) cross-
checked against the Ohio State copy (seq 268): "French West Africa²" is in
List II (places normally keeping G.M.T.); footnote ² comprises French
Guinea, Ivory Coast, Mauritania, Niger, Senegal, French Sudan and Upper
Volta. List I p. 262 lists "Dahomey (French West Africa) ... 01" (GMT+1).
So French Sudan was already GMT by Dec 1956 (Elz's second-hand report
confirmed firsthand) and Dahomey was already +1 by Dec 1956.

1936 TEMPORARY DST (parent leg 9, Gallica): Decision of the Lieutenant-
Governor (Koulouba, 29 Oct 1936, Alfasssa), JO du Soudan français, 1 Nov
1936, A31 Nº 736, p. 729 — legal time advanced 60 minutes in the
Bamako-Koulouba-Point G-Kati-Koulikoro agglomeration from 2 Nov 1936 to
3 Apr 1937 (return to legal time on the night of 3-4 Apr 1937); railway and
post offices excepted. Encoded as a DST pair on bamako-ml only (certain):
1936-11-02T01:00:00Z -3600->0 and 1937-04-04T00:00:00Z 0->-3600. Kayes is
NOT covered (agglomeration only). Koulikoro is named in the agglomeration
but no koulikoro-ml entry is created this run (needs verified
coordinates/geonames + full chain; banked as a small-town followup).

RETURN BRACKET NARROWED (parent leg 9): all 25 "heure légale"/"fuseau" hits
in JO du Soudan français 1921-1958 were classified — NO permanent
French-Sudan return-to-GMT instrument exists in this title. The 1936
decision proves -1 was still legal time in Oct 1936 (restored 3-4 Apr
1937); a P&T concours arrêté of 25 Feb 1956 already states exam hours in
GMT with adjustment required only for Dahomey and Niger (OCR-grade), so
Sudan was GMT by 25 Feb 1956. Bracket: (3 Apr 1937, 25 Feb 1956], with the
Almanac Dec-1956 reading as the certain backstop. The return was evidently
not published as a Sudan-local arrêté — the lead is a Governor-General /
general AOF instrument (JO AOF is not in Gallica).

RECUEIL TABLEAU 18b (parent leg 3, HathiTrust mdp.39015075059421): printed
p. 752 is sequence 784, NOT 766 (seq 766 is p. 734 — correcting the brief's
sequence). §18b prose + full 16-row Tableau 18b read verbatim from the page
images; prose and table agree; Guinée appears only in AOF row 1° at -1,
effective 1 Jan 1912; "Niger limite..." is a boundary clause inside row 1°,
not a separate row. First full Tableau 18b reading for the project.

GOULD (Pass A, text layer + Circular 399 cross-check; page-image
confirmation DONE, parent leg 5): Table 4 verified row by row; the text-layer
search missed the Sudan group, but the PAGE IMAGES show French Sudan on
printed p. 22 as Sudan/French/Eastern 0 (GMT) / Western -1 — corroborating
the 1934 arrêté's Sudan zones as of 1935. Niger Territory split Western GMT /
Eastern +1; Senegal -1; French Guinea -1; Ivory Coast 0. Table 1 Dahomey is
paired with 1 January 1911 (NOT 1 July 1911 — the July-1 pairing was a
text-layer misreading; July 1 belongs to French Somali Coast/Madagascar);
the whole AOF group in Table 1 is dated a year early vs the Ponty arrêté
(effective 1 Jan 1912). Ivory Coast Table 1 prints 1 Jan 1911, same pattern;
the true date is 1 Jan 1912 per the arrêté/Recueil.

ENCODING (rows changed/added):
- bamako-ml, kayes-ml, conakry-gn, nouakchott-mr, niamey-ne 1934 no-ops:
  probable -> certain, notes updated to cite the 1934 arrêté (5 rows).
- timbuktu-ml 1934 row: disputed annotation (0->-3600) -> no-op (0->0)
  certain, citing the 1934 arrêté; ADD 1960 no-op (0->0) certain at
  1960-06-20T01:00:00Z cancelling the zone's 1960 -1->GMT row (Timbuktu
  never was -1; French Sudan GMT by Dec 1956).
- porto-novo-bj, cotonou-bj 1934 rows: disputed annotations (0->+3600) ->
  no-ops (0->0) certain, citing the 1934 arrêté (Dahomey GMT in 1934 and
  1935). KNOWN GAP: the Dahomey +1 adoption is bracketed (1935, 1956-12]
  and unencoded, so the merged timelines stay GMT after 1934 until the
  adoption instrument is found; documented in the row notes + followups.
- bamako-ml, kayes-ml 1960 disputed annotations: notes enriched with the
  Almanac firsthand read AND the narrowed return bracket (1937-04-03,
  1956-02-25] (leg 9). niamey-ne 1960 annotation: note enriched (Niger whole
  under GMT Dec 1956; western +1 adoption bracketed (1956-12, 1960-01-01];
  eastern +1 since 1912, only the western move open).
- bamako-ml: ADD the 1936 temporary DST pair (certain, new source):
  1936-11-02T01:00:00Z -3600->0 and 1937-04-04T00:00:00Z 0->-3600
  (Bamako agglomeration only; railway/post excepted).
- conakry-gn, nouakchott-mr: ADD 1960 disputed annotation rows restating
  the zone rows (-3600->0), citing the Almanac firsthand read (French
  Guinea / Mauritania GMT by Dec 1956, so the 1960 instants are too late);
  mirrors the mop-up-222 Bamako/Kayes annotations.

New sources: 3 (1934 Brévié arrêté; American Nautical Almanac 1959; 1936
Bamako DST decision).
Registry note updates: Recueil (image-verified read), Gould 406 (Pass A +
leg-5 corrections), Ponty arrêté (22-vs-24-Sep flag REFUTED), Elz Almanac
(firsthand read now), Whitman (Pass B status), 1934 arrêté (full verbatim
text + JO Soudan enumeration result).
Read-modify-write of the actual files; city count verified before (811)
and after (811, +0).
"""
import json
import os
import sys
from pathlib import Path

DB = Path(__file__).resolve().parents[1]
HIDDEN = DB.parent / "hidden_files"
CITIES = DB / "data" / "cities.json"
ZONES = DB / "data" / "zones.json"
REG = DB / "sources" / "registry.json"

cities = json.load(open(CITIES))
zones = json.load(open(ZONES))
reg = json.load(open(REG))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
assert n_keys_before == 812 and n_cities_before == 811, (n_keys_before, n_cities_before)
assert n_reg_before == 1830, n_reg_before

ARRETE34 = "src_jo_soudan_1934_brevie_arrete_19340226"
ALMANAC = "src_american_nautical_almanac_1959"
DST1936 = "src_jo_soudan_1936_dst_decision_19361029"
ARRETE11 = "src_jo_guinee_1911_ponty_arrete_19110922"
IANA = "src_iana_2026e"
RECUEIL = "src_sfp_recueil_1913_18b"
GOULD = "src_us_nbs_circ406_gould_1935"

# ---- Seed sanity: zone rows being corrected must match the seed exactly.
def zone_row(zone, at):
    rows = [t for t in zones[zone]["transitions"] if t["at_utc"] == at]
    assert len(rows) == 1, (zone, at, rows)
    return rows[0]

assert zone_row("Africa/Bamako", "1934-02-26T00:00:00Z")["offset_after_s"] == -3600
assert zone_row("Africa/Bamako", "1960-06-20T01:00:00Z")["offset_after_s"] == 0
assert zone_row("Africa/Porto-Novo", "1934-02-26T00:00:00Z")["offset_after_s"] == 3600
assert zone_row("Africa/Conakry", "1960-01-01T01:00:00Z")["offset_after_s"] == 0
assert zone_row("Africa/Nouakchott", "1960-11-28T01:00:00Z")["offset_after_s"] == 0
assert zone_row("Africa/Niamey", "1934-02-26T01:00:00Z")["offset_after_s"] == 0

# ---- City sanity: rows being replaced must be the expected current rows.
def city_row(key, at):
    rows = [r for r in cities[key]["overrides"] if r["at_utc"] == at]
    assert len(rows) == 1, (key, at, rows)
    return rows[0]

assert city_row("bamako-ml", "1934-02-26T00:00:00Z")["certainty"] == "probable"
assert city_row("kayes-ml", "1934-02-26T00:00:00Z")["certainty"] == "probable"
assert city_row("conakry-gn", "1934-02-26T00:00:00Z")["certainty"] == "probable"
assert city_row("nouakchott-mr", "1934-02-26T00:00:00Z")["certainty"] == "probable"
assert city_row("niamey-ne", "1934-02-26T01:00:00Z")["certainty"] == "probable"
assert city_row("timbuktu-ml", "1934-02-26T00:00:00Z")["certainty"] == "disputed"
assert city_row("timbuktu-ml", "1934-02-26T00:00:00Z")["offset_after_s"] == -3600
assert not any(r["at_utc"] == "1960-06-20T01:00:00Z" for r in cities["timbuktu-ml"]["overrides"])
assert city_row("porto-novo-bj", "1934-02-26T00:00:00Z")["certainty"] == "disputed"
assert city_row("porto-novo-bj", "1934-02-26T00:00:00Z")["offset_after_s"] == 3600
assert city_row("cotonou-bj", "1934-02-26T00:00:00Z")["certainty"] == "disputed"
assert city_row("cotonou-bj", "1934-02-26T00:00:00Z")["offset_after_s"] == 3600
assert city_row("bamako-ml", "1960-06-20T01:00:00Z")["certainty"] == "disputed"
assert city_row("kayes-ml", "1960-06-20T01:00:00Z")["certainty"] == "disputed"
assert city_row("niamey-ne", "1960-01-01T00:00:00Z")["certainty"] == "disputed"
assert not any(r["at_utc"] in ("1936-11-02T01:00:00Z", "1937-04-04T00:00:00Z") for r in cities["bamako-ml"]["overrides"])
assert not any(r["at_utc"] == "1960-01-01T01:00:00Z" for r in cities["conakry-gn"]["overrides"])
assert not any(r["at_utc"] == "1960-11-28T01:00:00Z" for r in cities["nouakchott-mr"]["overrides"])

# ---- New registry sources.
NEW_SOURCES = [
    {
        "id": ARRETE34,
        "title": "Journal officiel du Soudan français, 15 mai 1934, A29 Nº 671, pp. 246-247: Arrêté du Gouverneur général (Dakar, 26 février 1934, Brévié) modifiant celui du 22 septembre 1911, fixant l'heure légale en Afrique occidentale française",
        "url": "https://gallica.bnf.fr/ark:/12148/bpt6k9646052z",
        "license": "public domain (French colonial official journal, 1934; official text)",
        "attribution": "République française / Journal officiel du Soudan français",
        "note": "Mop-up-223 (2026-11-10): the 1934 AOF time instrument, FOUND and read from the Gallica page images (JO Soudan title ark cb32802175p/date; issue ark bpt6k9646052z, pp. 246-247; parent live-browser leg 4). Sommaire (p. 245): '26 fév. 1934. 396 c. M. — Arrêté du Gouverneur général modifiant celui du 22 septembre 1911, fixant l'heure légale en Afrique occidentale française..... 246'. Full verbatim text (parent leg 9, enlarged-crop checked): '396 C. M. — Arrêté modifiant celui du 22 septembre 1911, fixant l'heure légale en Afrique occidentale française. LE GOUVERNEUR GÉNÉRAL DE L'AFRIQUE OCCIDENTALE FRANÇAISE, COMMANDEUR DE LA LÉGION D'HONNEUR, Vu le décret du 18 octobre 1904 ...; Vu la loi du 9 mars 1911 ...; Vu l'arrêté nº 1077 du 22 septembre 1911; Vu le procès-verbal de la séance de la Commission de coordination des Services de Météorologie et de Physique du globe, en date du 20 mai 1933, ARRÊTE : Article premier. — L'article 1er de l'arrêté du 22 septembre 1911 susvisé est modifié comme suit : ... [three zones as in the title] ... Art. 2. — Le Secrétaire général du Gouvernement général, les Lieutenants-Gouverneurs des Colonies du groupe, l'Administrateur de la Circonscription de Dakar, sont chargés, chacun en ce qui le concerne, de l'exécution du présent arrêté qui sera enregistré, publié et communiqué partout où besoin sera. Dakar, le 26 février 1934. BRÉVIÉ.' NO separate effective-date article — the arrêté is dated 26 Feb 1934. Corroboration in force: the 1 Jun 1934 post-office opening-hours arrêté (JO Soudan p. 275, image-verified) applies it — Zone occidentale 7h-11h/13h45-16h45 vs Zone orientale 8h-12h/14h45-17h45, exactly the Fuseau 23 vs Fuseau 0 split. JO Soudan all-years enumeration (parent leg 9, 2026-11-10): all 13 'heure légale' + 12 'fuseau' hits in JO Soudan 1921-1958 classified — NO permanent French-Sudan return-to-GMT instrument exists in this title; the return was evidently not published as a Sudan-local arrêté (lead: a Governor-General / general AOF instrument; JO AOF is not in Gallica). The instrument is dated INSIDE the Feb-Apr 1934 window but published 15 May 1934 (outside it by issue date); zero Feb-Apr 1934 JO Soudan issues contain 'heure légale' or 'fuseau' by issue date (genuine negative — the issues exist). No city offset changes in 1934: every AOF city keeps its 1911 zone, so the seed's 1934-02-26 rows are refuted as stated for all eight AOF cities. The JO AOF (Dakar) republication is still unlocated — JO AOF is NOT in Gallica's digitised press corpus (title search 0 results, same leg). The 1934/06/01 (N672) and 1934/12/15 (N685) JO Soudan hits are secondary (a citation of the 26 Feb arrêté; index extracts pointing back to p. 246).",
    },
    {
        "id": ALMANAC,
        "title": "The American Nautical Almanac for the Year 1959, List I p. 262 and List II p. 264 ('STANDARD TIMES (Corrected to December 1956)')",
        "url": "https://catalog.hathitrust.org/Record/006085044",
        "license": "public domain (US government work; US GPO 1957)",
        "attribution": "United States Naval Observatory / US Government Printing Office",
        "note": "Mop-up-223 (2026-11-10): List II p. 264 read FIRSTHAND from the HathiTrust page images (Record 006085044; UC copy uc1.$b524967 seq 278, cross-checked verbatim against the Ohio State copy osu.32435061406971 seq 268; the British copy Record 000552896 was not used — its 1959 volume is Limited search-only; parent live-browser leg 1). List II 'PLACES NORMALLY KEEPING G.M.T.' includes 'French West Africa²'; footnote ²: 'Comprises: French Guinea, Ivory Coast, Mauritania, Niger, Senegal, French Sudan and Upper Volta; for Dahomey see List I.' List I p. 262 ('PLACES FAST ON G.M.T. (EAST OF GREENWICH)') lists 'Dahomey (French West Africa) ... 01' (GMT+1). Imprint: LONDON: Published by order of the Lords Commissioners of the Admiralty under the title The Abridged Nautical Almanac; WASHINGTON: Issued by the Nautical Almanac Office United States Naval Observatory; UNITED STATES GOVERNMENT PRINTING OFFICE WASHINGTON : 1957. The table states the position as of Dec 1956 only; it gives no adoption/return instant. Consequences: French Sudan (Bamako/Kayes) already GMT by Dec 1956 — Elz's second-hand report (src_elz_2021_almanac) confirmed firsthand; Dahomey already +1 by Dec 1956, so the Dahomey +1 adoption bracket is (1935, 1956-12]; Niger is listed whole under GMT (no east/west split shown).",
    },
    {
        "id": DST1936,
        "title": "Journal officiel du Soudan français, 1er novembre 1936, A31 Nº 736, p. 729: Décision du Lieutenant-Gouverneur (Koulouba, 29 octobre 1936, Alfasssa) prescrivant l'avance de l'heure légale de soixante minutes du 2 novembre 1936 au 3 avril 1937 dans l'agglomération urbaine de Bamako-Koulouba-Point G-Kati-Koulikoro",
        "url": "https://gallica.bnf.fr/ark:/12148/bpt6k96565482",
        "license": "public domain (French colonial official journal, 1936; official text)",
        "attribution": "République française / Journal officiel du Soudan français",
        "note": "Mop-up-223 (2026-11-10): the 1936 temporary Bamako daylight-saving decision, read VERBATIM from the Gallica page image (JO Soudan title ark cb32802175p/date; issue ark bpt6k96565482, p. 729; parent live-browser leg 9). 'DÉCISION du Lieutenant-Gouverneur prescrivant l'avance de l'heure légale de soixante minutes du 2 novembre 1936 au 3 avril 1937 dans l'agglomération urbaine de Bamako-Koulouba-Point G-Kati-Koulikoro. ... Vu l'arrêté du 22 septembre 1911, concernant l'heure légale en Afrique occidentale française, modifié par celui du 26 février 1934; Attendu qu'il y a intérêt à avancer pendant la période des journées de courte durée, l'heure légale de soixante minutes dans l'agglomération urbaine de Bamako-Koulouba-Point G-Kati-Koulikoro, DÉCIDE : Article premier. — A partir de lundi 2 novembre 1936 jusqu'au samedi 3 avril 1937 inclus, l'heure légale sera avancée de soixante minutes dans l'agglomération urbaine de Bamako-Koulouba-Point G-Kati-Koulikoro. Art. 2. — L'avance de soixante minutes se fera dans la nuit du 1er au 2 novembre 1936 à minuit. Art. 3. — Les effets de la présente décision ne s'étendent pas aux Services du Chemin de fer de Dakar-Niger, ni aux bureaux de poste de Bamako, Koulouba, Kati et Koulikoro, lesquels continuent à fonctionner sous le régime de l'heure légale telle qu'elle est prévue à l'arrêté général du 26 février 1934. Art. 4. — La nouvelle heure sera annoncée chaque jour à Bamako par un coup de canon tiré à 11 heures. Art. 5. — Dans la nuit du 3 au 4 avril 1937, l'heure sera retardée de soixante minutes à minuit pour revenir à l'heure légale. Art. 6. — La présente décision sera enregistrée et communiquée partout où besoin sera. Koulouba, le 29 octobre 1936. ALFASSA.' Encoded as a DST pair on bamako-ml only (certain): 1936-11-02T01:00:00Z -3600->0 (midnight local Nov 1-2, offset -1) and 1937-04-04T00:00:00Z 0->-3600 (midnight local Apr 3-4, offset 0). Scope is the agglomeration only — Kayes is NOT covered. Koulikoro is named in the agglomeration but no koulikoro-ml entry is created this run (needs verified coordinates/geonames + full chain; banked as a small-town followup). The decision confirms GMT-1 was still the legal time in Oct 1936, narrowing the permanent-return bracket to (1937-04-03, 1956-02-25].",
    },
]
for s in NEW_SOURCES:
    assert s["id"] not in reg, "duplicate id: " + s["id"]
    reg[s["id"]] = s

# ---- Registry note updates.
# 1. Recueil: image-verified read (seq 784 = p. 752).
reg[RECUEIL]["note"] += (" [Mop-up-223 parent live-browser leg 3 (2026-11-10): §18b prose + "
    "full 16-row Tableau 18b read VERBATIM from the HathiTrust page images (item "
    "mdp.39015075059421; HathiTrust Record 001987379; Univ. of Michigan digitisation; "
    "Public Domain in the US; Full view). SEQUENCE CORRECTION: printed p. 752 is sequence "
    "784, NOT 766 (seq 766 is printed p. 734); sequences read 766 (p. 734), 783 (p. 751), "
    "784 (p. 752, ERRATA ET ADDENDA, §18b + Tableau 18b), 785 (p. 753). Prose and table "
    "AGREE, no contradiction: the prose defers entirely to Tableau 18b. Guinée appears only "
    "in AOF row 1° at a = -1 h, a' = -1 h 9 m 21 s, effective 1er janvier 1912; the 'Niger "
    "limite...' wording is a boundary clause inside row 1°, NOT a separate row; rows 2° and "
    "3° partition the remainder of Haut-Sénégal-Niger by the Niamey/Zinder limit (a = 0 and "
    "a = +1). Distinct print spellings: 'Nyamina' in row 1° vs 'Niamey' in rows 2°/3°. "
    "Internal check: every a' equals a minus 9 m 21 s (Paris-Greenwich), consistent across "
    "all 16 rows. This is the first full Tableau 18b reading for the project; the mop-up-31 "
    "transcription is corroborated. The 1911 Ponty arrêté (and now the 1934 Brévié arrêté) "
    "still supersede this Recueil for the cities in this chunk.]")
# 2. Gould 406: Pass A text-layer verification, CORRECTED by the leg-5
# page-image read (the text-layer search missed the Sudan group, and the
# Table 1 July-1 pairing was a text-layer misreading).
reg[GOULD]["note"] += (" [Mop-up-223 Pass A (2026-11-10), CORRECTED by the parent leg-5 "
    "page-image read (2026-11-10, NIST PDF, 100-200% zoom): Table 4 verified row by row from "
    "the text layer, cross-checked against Circular 399 (1932): Dahomey 0/GMT (p. 16), French "
    "Guinea 15W/-1 (p. 17), Ivory Coast 0 (p. 18), Mauritania 15W/-1 (p. 18), Niger Territory "
    "split Western GMT / Eastern +1 (p. 19), Senegal 15W/-1 (p. 20), Chad +1 (p. 16). CORRECTION "
    "1: French Sudan IS in Table 4 — printed p. 22 (PDF 26) has a Sudan group with a French "
    "sub-entry: 'Sudan — Africa / Anglo-Egyptian — 30° E. — 2 fast / French — Eastern — 0° — 0 / "
    "Western — 15° W. — 1 slow' (same sub-entry style as Congo on p. 16). The text-layer search "
    "missed it (no row literally headed 'French Sudan'); the mop-99 'Gould neither confirms nor "
    "refutes a French-Sudan -1' and the mop-222 'Gould is silent on French Sudan' records are "
    "superseded. Gould 1935 DOES show French Sudan split Western -1 / Eastern 0, corroborating "
    "the 1934 arrêté's Sudan zones as of 1935 (Bamako -1, Timbuktu GMT). CORRECTION 2: Table 1 "
    "does NOT pair Dahomey with 1 July 1911 — the July 1 line belongs to 'French Somali Coast, "
    "Madagascar'; Dahomey is on a 'January 1' line, verbatim '1911 — January 1 — Dahomey, French "
    "Cameroon, French Congo, French Guinea, Mauretania, Niger Territory, Senegal.' The July-1 "
    "mechanism is withdrawn. Table 1 dates the WHOLE AOF group a year early vs the Ponty arrêté "
    "(effective 1 Jan 1912; Recueil agrees), so the 'Gould error' verdict stands in substance "
    "with a different mechanism. Ivory Coast: Table 1 prints '1911 — January 1 — French Guiana. "
    "Ivory Coast' (same year-early pattern; the true adoption is 1 Jan 1912 per the arrêté/Recueil), "
    "and Table 4 p. 18 corroborates Ivory Coast at 0. PDF/printed mapping (verified from the printed "
    "numbers): PDF 5 = p. 3; PDF 18-27 = pp. 14-23. Page-image confirmation of Table 4 now DONE.]")
# 3. Ponty arrêté: 22-vs-24-Sep flag REFUTED.
reg[ARRETE11]["note"] += (" [Mop-up-223 (2026-11-10): DATE FLAG RESOLVED — Pass A flagged a "
    "text-layer reading 'ARRÊTÉ Nº 1077. Dakar, le 24 septembre 1911' (the covering circular "
    "is dated 22 Sep) and proposed 24 Sep. REFUTED by the parent's mop-up-222 leg-1 verbatim "
    "image read: the arrêté's signature reads 'Dakar, le 22 septembre 1911. W. PONTY.' from "
    "the Gallica page images, and the circular 'transmits the arrêté of 22 September 1911'. "
    "The 24-Sep reading was OCR column interleaving in the text layer. The 22 Sep 1911 date "
    "and this source's id/title stand unchanged.]")
# 4. Elz Almanac report: firsthand read now.
reg["src_elz_2021_almanac"]["note"] += (" [Mop-up-223 (2026-11-10): the Almanac page has now been "
    "read FIRSTHAND (src_american_nautical_almanac_1959, parent live-browser leg 1): French "
    "Sudan is in List II via footnote ² ('French West Africa ... comprises ... French Sudan') "
    "— places normally keeping G.M.T. as corrected to Dec 1956. Elz's report is confirmed; "
    "this source remains the second-hand record.]")
# 5. Whitman: Pass B status.
reg["src_whitman_wtd_biblio"]["note"] += (" [Mop-up-223 Pass B (2026-11-10): still unlocated — no OCLC "
    "number, call number, or digitised copy found anywhere. Only witness remains Eggert's IANA "
    "backzone comment (read verbatim in tzdb-2019c backzone): 'Whitman says they switched to "
    "1:00 in 1946, not 1934' — 1946 presented as adoption year, but no day/month exists in the "
    "second-hand record; Eggert's Sierra Leone note shows Whitman does give day/month ranges "
    "for DST, so a Dahomey day/month may exist in the pamphlet. Sole holding evidence: Eggert "
    "'found [it] in the UCLA library' (c. 1993). Precise ILL leg staged (UCLA catalogue + ILL; "
    "no enquiry sent). The Dahomey +1 bracket is now (1935, 1956-12] firsthand via the Almanac, "
    "so 1946 sits inside it but remains unverified.]")

# ---- Row helpers.
def row(at, before, after, abbr_b, abbr_a, kind, source, certainty, note):
    return {"at_utc": at, "offset_before_s": before, "offset_after_s": after,
            "abbr_before": abbr_b, "abbr_after": abbr_a, "kind": kind,
            "source": source, "certainty": certainty, "note": note}

def replace_row(key, at, new):
    ovs = cities[key]["overrides"]
    for i, r in enumerate(ovs):
        if r["at_utc"] == at:
            ovs[i] = new
            return
    raise AssertionError("no row %s on %s" % (at, key))

ARRETE34_SENT = {
    "bamako-ml": " [Mop-up-223 (2026-11-10): CONFIRMED by the 1934 instrument itself — Arrêté du Gouverneur général (Dakar, 26 février 1934, Brévié) modifiant celui du 22 septembre 1911, JO du Soudan français, 15 mai 1934, A29 Nº 671, pp. 246-247 (src_jo_soudan_1934_brevie_arrete_19340226), read from the Gallica page images: Art. 1er 1° puts the western Sudan 'limitée à l'Est, par la limite orientale des cercles de Bamako, Nara et Néma' at Fuseau nº 23 (-1). The zones were re-stated unchanged, so no transition occurred at this instant. Certainty probable->certain. The mop-up-222 note's 'no 1934 instrument located' is superseded.]",
    "kayes-ml": " [Mop-up-223 (2026-11-10): CONFIRMED by the 1934 instrument itself — Arrêté du Gouverneur général (Dakar, 26 février 1934, Brévié), JO du Soudan français, 15 mai 1934, A29 Nº 671, pp. 246-247 (src_jo_soudan_1934_brevie_arrete_19340226), read from the Gallica page images: Art. 1er 1° puts the western Sudan (Bamako/Nara/Néma limit) at Fuseau nº 23 (-1). The zones were re-stated unchanged, so no transition occurred at this instant. Certainty probable->certain. The mop-up-222 note's 'no instrument' is superseded.]",
    "conakry-gn": " [Mop-up-223 (2026-11-10): CONFIRMED by the 1934 instrument itself — Arrêté du Gouverneur général (Dakar, 26 février 1934, Brévié), JO du Soudan français, 15 mai 1934, A29 Nº 671, pp. 246-247 (src_jo_soudan_1934_brevie_arrete_19340226), read from the Gallica page images: Art. 1er 1° puts 'la Guinée' at Fuseau nº 23 (-1). The zones were re-stated unchanged, so no transition occurred at this instant. Certainty probable->certain. The mop-up-222 note's 'no 1934 AOF instrument was located' is superseded.]",
    "nouakchott-mr": " [Mop-up-223 (2026-11-10): CONFIRMED by the 1934 instrument itself — Arrêté du Gouverneur général (Dakar, 26 février 1934, Brévié), JO du Soudan français, 15 mai 1934, A29 Nº 671, pp. 246-247 (src_jo_soudan_1934_brevie_arrete_19340226), read from the Gallica page images: Art. 1er 1° puts 'la Mauritanie' at Fuseau nº 23 (-1). The zones were re-stated unchanged, so no transition occurred at this instant. Certainty probable->certain. The mop-up-222 note's 'no 1934 AOF instrument was located' is superseded.]",
    "niamey-ne": " [Mop-up-223 (2026-11-10): CONFIRMED by the 1934 instrument itself — Arrêté du Gouverneur général (Dakar, 26 février 1934, Brévié), JO du Soudan français, 15 mai 1934, A29 Nº 671, pp. 246-247 (src_jo_soudan_1934_brevie_arrete_19340226), read from the Gallica page images: Art. 1er 2° puts the Colonie du Niger 'à l'exception des cercles d'Agadès, de Bilma, de Zinder, du Manga et de N'Guigmi' at Fuseau nº 0 (GMT). The zones were re-stated unchanged, so no transition occurred at this instant. Certainty probable->certain. The mop-up-222 note's 'no 1934 AOF instrument was located' is superseded.]",
}

# ---- 1. Five no-op upgrades: probable -> certain, notes appended.
for key, at in [("bamako-ml", "1934-02-26T00:00:00Z"),
                ("kayes-ml", "1934-02-26T00:00:00Z"),
                ("conakry-gn", "1934-02-26T00:00:00Z"),
                ("nouakchott-mr", "1934-02-26T00:00:00Z"),
                ("niamey-ne", "1934-02-26T01:00:00Z")]:
    r = city_row(key, at)
    r["certainty"] = "certain"
    r["note"] = r["note"] + ARRETE34_SENT[key]

# ---- 2. Timbuktu: 1934 disputed annotation -> no-op (certain); ADD 1960 no-op.
TIMB_NOOP_NOTE = (
    "Mop-up-223 (2026-11-10): NO-OP cancelling the seed's 1934-02-26T00:00:00Z GMT->-01 row: "
    "Timbuktu was already on GMT since 1 Jan 1912 (Arrêté Nº 1077, Tableau de concordance 2e "
    "ZONE; see the 1912 row) and the 1934 instrument re-states it — Arrêté du Gouverneur "
    "général (Dakar, 26 février 1934, Brévié), JO du Soudan français, 15 mai 1934, A29 Nº 671, "
    "pp. 246-247 (src_jo_soudan_1934_brevie_arrete_19340226), read from the Gallica page images: "
    "Art. 1er 2° puts 'la partie du Soudan située à l'Est de la limite orientale des cercles de "
    "Bamako, Nara et Néma' at Fuseau nº 0 (GMT); Timbuktu lies east of that limit. Replaces the "
    "mop-99 disputed annotation row. ZONE-MAPPING VERDICT (mop-99, unchanged): mapping RETAINED, "
    "not remapped to backzone Africa/Timbuktu — both candidate zones are Shanks-derived with no "
    "comment/citation, and a within-colony north/south split needs positive evidence; the 1934 "
    "arrêté now supplies the positive evidence the other way (one colony, GMT in the north). "
    "The 1960 zone row is cancelled by a no-op at the same instant (this city, same run): "
    "Timbuktu never was -1, so no -01->GMT transition occurred in 1960 either (French Sudan "
    "already GMT as corrected to Dec 1956 per the Almanac firsthand read, "
    "src_american_nautical_almanac_1959). Precedent: tetouan-ma 1939-09-12, cordoba-ar "
    "1991-10-20 (certain).")
replace_row("timbuktu-ml", "1934-02-26T00:00:00Z",
            row("1934-02-26T00:00:00Z", 0, 0, "GMT", "GMT", "decree",
                ARRETE34, "certain", TIMB_NOOP_NOTE))
cities["timbuktu-ml"]["overrides"].append(
    row("1960-06-20T01:00:00Z", 0, 0, "GMT", "GMT", "decree",
        ARRETE34, "certain",
        "Mop-up-223 (2026-11-10): NO-OP cancelling the seed's Africa/Bamako "
        "1960-06-20T01:00:00Z -01->GMT row for this city: Timbuktu was already on GMT (see the "
        "1912 row and the 1934 no-op, same run) and never was -1, so no transition occurred at "
        "this instant. French Sudan already GMT as corrected to Dec 1956 per the 1959 American "
        "Nautical Almanac, List II p. 264, read firsthand "
        "(src_american_nautical_almanac_1959). The zone row presupposes the -1 interval, which "
        "applies to Bamako/Kayes, not to Timbuktu."))
cities["timbuktu-ml"]["overrides"].sort(key=lambda r: r["at_utc"])

# ---- 3. Porto-Novo + Cotonou: 1934 disputed annotations -> no-ops (certain).
DAHOMEY_NOOP_NOTE = (
    "Mop-up-223 (2026-11-10): NO-OP cancelling the seed's 1934-02-26T00:00:00Z GMT->WAT row: "
    "Dahomey was on GMT in 1934 — Arrêté du Gouverneur général (Dakar, 26 février 1934, "
    "Brévié), JO du Soudan français, 15 mai 1934, A29 Nº 671, pp. 246-247 "
    "(src_jo_soudan_1934_brevie_arrete_19340226), read from the Gallica page images: Art. 1er "
    "2° puts 'le Dahomey' at Fuseau nº 0 (GMT) — and still GMT in 1935 (Gould, NBS Circular "
    "406, Table 4; src_us_nbs_circ406_gould_1935). Replaces the mop-98 disputed annotation row. "
    "KNOWN GAP: the Dahomey +1 adoption happened AFTER 1935 and BY Dec 1956 (the 1959 American "
    "Nautical Almanac, List I p. 262, read firsthand, lists 'Dahomey (French West Africa) ... 01'; "
    "src_american_nautical_almanac_1959), so the adoption is bracketed (1935, 1956-12] and NO "
    "replacement instant is encodable — the merged timeline stays GMT after 1934 until the "
    "adoption instrument is found. Whitman's '1946' sits inside the bracket but is unverified "
    "(the pamphlet is unlocated; src_whitman_wtd_biblio). ROUTE: JO du Dahomey 1936-1956 "
    "(ProQuest 23-reel microfilm, 1894-1937 + 1945-1950 runs; src_dahomey_jo_microfilm).")
for key in ["porto-novo-bj", "cotonou-bj"]:
    replace_row(key, "1934-02-26T00:00:00Z",
                row("1934-02-26T00:00:00Z", 0, 0, "GMT", "GMT", "decree",
                    ARRETE34, "certain", DAHOMEY_NOOP_NOTE))

# ---- 4. Bamako/Kayes 1960 annotations: enrich with the Almanac firsthand read.
ALMANAC_1960_SENT = (" [Mop-up-223 (2026-11-10): the Almanac page has now been read FIRSTHAND "
    "(src_american_nautical_almanac_1959, parent live-browser leg 1): the 1959 American Nautical "
    "Almanac, List II p. 264 ('STANDARD TIMES (Corrected to December 1956)'), footnote ² "
    "comprises French Sudan among the places normally keeping G.M.T. So the -1->GMT return "
    "happened BY Dec 1956; the true return date is bracketed (1937-04-03, 1956-02-25] and the "
    "seed's 1960-06-20 instant is too late. BRACKET NARROWED (parent leg 9): the 29 Oct 1936 "
    "Bamako DST decision (src_jo_soudan_1936_dst_decision_19361029) proves -1 was still the "
    "legal time in Oct 1936 and restored it on the night of 3-4 Apr 1937; a P&T concours arrêté "
    "of 25 Feb 1956 (cited in JO Soudan 15 Sep 1956, pp. 771/773; OCR-grade) already states exam "
    "hours in G.M.T. with adjustment required only for Dahomey and Niger — so Sudan was GMT by "
    "25 Feb 1956. All 25 'heure légale'/'fuseau' hits in JO Soudan 1921-1958 were enumerated and "
    "classified (leg 9): NO permanent return instrument exists in this title — the return was "
    "evidently a Governor-General / general AOF act (JO AOF is not in Gallica; ANOM/physical).]")
for key in ["bamako-ml", "kayes-ml"]:
    r = city_row(key, "1960-06-20T01:00:00Z")
    assert "was not read directly this run" in r["note"]
    r["note"] = r["note"] + ALMANAC_1960_SENT

# ---- 4b. Bamako 1912 row note: correct the "no Gould 1935 French Sudan
# row" claim (superseded by the leg-5 page-image read).
_bam_1912 = city_row("bamako-ml", "1912-01-01T00:32:00Z")
assert "no Gould 1935 French Sudan row was located (OCR)" in _bam_1912["note"]
_bam_1912["note"] = _bam_1912["note"] + (" [Mop-up-223 (2026-11-10): CORRECTION — a Gould 1935 "
    "French Sudan row DOES exist: NBS Circular 406, Table 4, printed p. 22 (page images, parent "
    "live-browser leg 5) shows Sudan/French/Eastern 0 (GMT) / Western -1 — so there IS a 1935 "
    "endpoint check, and it CONFIRMS Bamako at -1 in 1935, corroborating the 1934 arrêté's Sudan "
    "zones. The mop-up-222 'no Gould 1935 French Sudan row was located (OCR)' is superseded; the "
    "text-layer search missed the Sudan group (no row literally headed 'French Sudan').]")

# ---- 4c. Bamako 1936 temporary DST pair (certain, new source).
# Decision of the Lieutenant-Governor (Koulouba, 29 Oct 1936, Alfasssa), JO du
# Soudan français, 1 Nov 1936, p. 729: legal time advanced 60 minutes in the
# Bamako-Koulouba-Point G-Kati-Koulikoro agglomeration from 2 Nov 1936 to
# 3 Apr 1937. Instants: advance at midnight local Nov 1-2 (offset -1, so
# 00:00 local = 01:00Z Nov 2); retard at midnight local Apr 3-4 (offset 0,
# so 00:00 local = 00:00Z Apr 4). Scope is the agglomeration only — Kayes is
# NOT covered. Railway and post offices excepted (Art. 3) — institutions
# within Bamako, not a city-level split; noted here, not encoded.
cities["bamako-ml"]["overrides"].append(
    row("1936-11-02T01:00:00Z", -3600, 0, "-01", "GMT", "dst",
        DST1936, "certain",
        "Mop-up-223 (2026-11-10): TEMPORARY daylight-saving advance — Decision of the "
        "Lieutenant-Governor (Koulouba, 29 octobre 1936, Alfasssa), JO du Soudan français, "
        "1er novembre 1936, A31 Nº 736, p. 729 (src_jo_soudan_1936_dst_decision_19361029), "
        "read from the Gallica page image: 'A partir de lundi 2 novembre 1936 jusqu'au samedi "
        "3 avril 1937 inclus, l'heure légale sera avancée de soixante minutes dans "
        "l'agglomération urbaine de Bamako-Koulouba-Point G-Kati-Koulikoro.' Art. 2: the "
        "advance happens 'dans la nuit du 1er au 2 novembre 1936 à minuit' — midnight local "
        "under the -1 offset, i.e. 01:00Z on 2 Nov. Scope is the agglomeration only (Kayes "
        "NOT covered). Art. 3 excepts the Dakar-Niger railway services and the Bamako, "
        "Koulouba, Kati and Koulikoro post offices, which stay on the 1934 arrêté time. "
        "Art. 4: the new hour is announced daily in Bamako by a cannon shot at 11h. "
        "Koulikoro is named in the agglomeration but no koulikoro-ml entry is created this "
        "run (needs verified coordinates/geonames + full chain; banked as a small-town "
        "followup)."))
cities["bamako-ml"]["overrides"].append(
    row("1937-04-04T00:00:00Z", 0, -3600, "GMT", "-01", "dst",
        DST1936, "certain",
        "Mop-up-223 (2026-11-10): Return to legal time — same 29 Oct 1936 decision "
        "(src_jo_soudan_1936_dst_decision_19361029), Art. 5: 'Dans la nuit du 3 au 4 avril "
        "1937, l'heure sera retardée de soixante minutes à minuit pour revenir à l'heure "
        "légale.' Midnight local under the DST (GMT) offset, i.e. 00:00Z on 4 Apr. This "
        "restoration is the lower bound of the permanent-return bracket (1937-04-03, "
        "1956-02-25] (see the 1960 annotation note)."))
cities["bamako-ml"]["overrides"].sort(key=lambda r: r["at_utc"])

# ---- 5. Niamey 1960 annotation: enrich (Almanac firsthand + Pass A reframe).
r = city_row("niamey-ne", "1960-01-01T00:00:00Z")
r["note"] = r["note"] + (" [Mop-up-223 (2026-11-10): the Almanac page has now been read FIRSTHAND "
    "(src_american_nautical_almanac_1959, parent live-browser leg 1): the 1959 American Nautical "
    "Almanac, List II p. 264, footnote ² comprises Niger (whole, no east/west split shown) among "
    "the places normally keeping G.M.T. as corrected to Dec 1956. So the western (Niamey) GMT->+1 "
    "adoption is bracketed (1956-12, 1960-01-01] — the seed's 1960-01-01 instant sits at the "
    "bracket's end, still unverified. REFRAME (Pass A): eastern Niger was +1 since 1 Jan 1912 "
    "(Ponty arrêté Art. 1er 3° + Gould C399 remarks); only the western Niamey move is open. "
    "OPEN: JO du Niger continuation holdings 1957-1959; JO du Soudan 1935-1956 is not the venue "
    "for Niger.]")

# ---- 6. Conakry + Nouakchott: ADD 1960 disputed annotations (mirror Bamako/Kayes).
cities["conakry-gn"]["overrides"].append(
    row("1960-01-01T01:00:00Z", -3600, 0, "-01", "GMT", "decree",
        IANA, "disputed",
        "Mop-up-223 (2026-11-10): DISPUTED annotation row restating the seed's Africa/Conakry "
        "1960-01-01T01:00:00Z -01->GMT values exactly; merged timeline unchanged, NOT a "
        "correction. Doubtful as stated: the 1959 American Nautical Almanac (corrected to Dec "
        "1956), List II p. 264, footnote ² comprises French Guinea among the places normally "
        "keeping G.M.T. — read FIRSTHAND this run (src_american_nautical_almanac_1959, parent "
        "live-browser leg 1) — so the return to GMT happened BY Dec 1956 and the seed's "
        "1960-01-01 instant is too late; the true return date is bracketed (1934-02-26, "
        "1956-12-31]. Mirrors the mop-up-222 Bamako/Kayes 1960 annotations (same convention). "
        "OPEN: JO de la Guinée française 1935-1956 for the return instrument."))
cities["conakry-gn"]["overrides"].sort(key=lambda r: r["at_utc"])
cities["nouakchott-mr"]["overrides"].append(
    row("1960-11-28T01:00:00Z", -3600, 0, "-01", "GMT", "decree",
        IANA, "disputed",
        "Mop-up-223 (2026-11-10): DISPUTED annotation row restating the seed's Africa/Nouakchott "
        "1960-11-28T01:00:00Z -01->GMT values exactly; merged timeline unchanged, NOT a "
        "correction. Doubtful as stated: the 1959 American Nautical Almanac (corrected to Dec "
        "1956), List II p. 264, footnote ² comprises Mauritania among the places normally "
        "keeping G.M.T. — read FIRSTHAND this run (src_american_nautical_almanac_1959, parent "
        "live-browser leg 1) — so the return to GMT happened BY Dec 1956 and the seed's "
        "1960-11-28 instant is too late; the true return date is bracketed (1934-02-26, "
        "1956-12-31]. Mirrors the mop-up-222 Bamako/Kayes 1960 annotations (same convention). "
        "OPEN: JO de la Mauritanie / JO AOF 1935-1956 for the return instrument (JO AOF is not "
        "in Gallica; ANOM/physical)."))
cities["nouakchott-mr"]["overrides"].sort(key=lambda r: r["at_utc"])

# ---- Merged-timeline check for every touched city.
def merged(key):
    zone = zones[cities[key]["default_zone"]]["transitions"]
    ovs = {r["at_utc"]: r for r in cities[key]["overrides"]}
    out = []
    for t in zone:
        out.append(ovs.get(t["at_utc"], t))
    for r in cities[key]["overrides"]:
        if r["at_utc"] not in {t["at_utc"] for t in zone}:
            out.append(r)
    out.sort(key=lambda r: r["at_utc"])
    return out

breaks = []
for key in ["bamako-ml", "kayes-ml", "timbuktu-ml", "conakry-gn",
            "nouakchott-mr", "niamey-ne", "porto-novo-bj", "cotonou-bj",
            "dakar-sn", "abidjan-ci"]:
    tl = merged(key)
    prev = None
    for i, r in enumerate(tl):
        if i and r["at_utc"] <= tl[i - 1]["at_utc"]:
            breaks.append((key, "order", r["at_utc"]))
        if prev is not None and r["offset_before_s"] != prev:
            breaks.append((key, "chain", r["at_utc"],
                           r["offset_before_s"], prev))
        prev = r["offset_after_s"]
assert not breaks, breaks

# Spot-check merged values.
assert [(r["at_utc"], r["offset_after_s"]) for r in merged("timbuktu-ml")] == [
    ("-9999-01-01T00:00:00Z", -722), ("1912-01-01T00:32:00Z", 0),
    ("1934-02-26T00:00:00Z", 0), ("1960-06-20T01:00:00Z", 0)]
assert [(r["at_utc"], r["offset_after_s"]) for r in merged("porto-novo-bj")] == [
    ("-9999-01-01T00:00:00Z", 625), ("1911-12-31T23:49:32Z", 0),
    ("1934-02-26T00:00:00Z", 0)]
assert [(r["at_utc"], r["offset_after_s"]) for r in merged("cotonou-bj")] == [
    ("-9999-01-01T00:00:00Z", 580), ("1911-12-31T23:49:32Z", 0),
    ("1934-02-26T00:00:00Z", 0)]
assert [(r["at_utc"], r["offset_after_s"]) for r in merged("conakry-gn")] == [
    ("-9999-01-01T00:00:00Z", -3283), ("1912-01-01T00:54:52Z", -3600),
    ("1934-02-26T00:00:00Z", -3600), ("1960-01-01T01:00:00Z", 0)]
assert [(r["at_utc"], r["offset_after_s"]) for r in merged("nouakchott-mr")] == [
    ("-9999-01-01T00:00:00Z", -3835), ("1912-01-01T01:03:48Z", -3600),
    ("1934-02-26T00:00:00Z", -3600), ("1960-11-28T01:00:00Z", 0)]
assert [(r["at_utc"], r["offset_after_s"]) for r in merged("bamako-ml")] == [
    ("-9999-01-01T00:00:00Z", -1920), ("1912-01-01T00:32:00Z", -3600),
    ("1934-02-26T00:00:00Z", -3600), ("1936-11-02T01:00:00Z", 0),
    ("1937-04-04T00:00:00Z", -3600), ("1960-06-20T01:00:00Z", 0)]
assert [(r["at_utc"], r["offset_after_s"]) for r in merged("niamey-ne")] == [
    ("-9999-01-01T00:00:00Z", 506), ("1911-12-31T23:51:32Z", 0),
    ("1934-02-26T01:00:00Z", 0), ("1960-01-01T00:00:00Z", 3600)]

# ---- Write back.
json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
open(CITIES, "a").write("\n")
json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
open(REG, "a").write("\n")

after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
after_sources = len(json.load(open(REG)))
assert after_keys == 812 and after_cities == 811, (after_keys, after_cities)
assert after_sources == 1833, after_sources
print(f"OK: cities {n_cities_before}->{after_cities} (+0), "
      f"sources {n_reg_before}->{after_sources} (+3), "
      f"5 no-op certainty upgrades + 3 disputed->no-op conversions + 1 new no-op + "
      f"2 new DST rows (Bamako 1936-37) + 2 new disputed annotations + 3 note "
      f"enrichments + 1 Bamako-1912 note correction, 0 merged-chain breaks")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.264.0] - 2026-11-10

Mop-up-223 (mop99 follow-through: AOF post-1912 zone changes) via coordinator + 3 research passes + 6 parent live-browser legs, all primary/PD/facts-only. 811 cities (+0), 1833 sources (+3), validate 13/13, 0 merged-chain breaks. HEADLINE — THE 1934 INSTRUMENT IS FOUND AND READ VERBATIM: Arrêté of the Governor-General (Dakar, 26 Feb 1934, Brévié) amending Nº 1077 of 22 Sep 1911, JO du Soudan français, 15 May 1934, A29 Nº 671, pp. 246-247 (Gallica ark bpt6k9646052z) — Art. 1er re-states the three zones with redrawn boundaries: 1° Fuseau nº 23 (-1) for Mauritania, Senegal, Dakar, Guinea, western Sudan to the eastern limit of the Bamako/Nara/Néma cercles; 2° Fuseau nº 0 (GMT) for Côte d'Ivoire, Dahomey, Sudan east of that limit, Niger except Agadès/Bilma/Zinder/Manga/N'Guigmi; 3° Fuseau nº 1 (+1) for Agadès/Bilma/Zinder/Manga/N'Guigmi. NO city offset changes in 1934: every AOF city keeps its 1911 zone, so the seed's 1934-02-26 rows are refuted as stated for all eight AOF cities. HEADLINE — 1936 TEMPORARY BAMAKO DST FOUND: Decision of the Lieutenant-Governor (Koulouba, 29 Oct 1936, Alfasssa), JO du Soudan français, 1 Nov 1936, A31 Nº 736, p. 729 — legal time advanced 60 minutes in the Bamako-Koulouba-Point G-Kati-Koulikoro agglomeration from 2 Nov 1936 to 3 Apr 1937 (railway and post offices excepted), encoded as a DST pair on bamako-ml only (certain): 1936-11-02T01:00:00Z -3600->0 and 1937-04-04T00:00:00Z 0->-3600. Koulikoro is named in the agglomeration but no koulikoro-ml entry is created this run (needs verified coordinates/geonames + full chain; banked as a small-town followup). HEADLINE — RETURN BRACKET NARROWED: all 25 'heure légale'/'fuseau' hits in JO du Soudan français 1921-1958 were enumerated and classified (parent leg 9) — NO permanent French-Sudan return-to-GMT instrument exists in this title; the 1936 decision proves -1 was still the legal time in Oct 1936 (restored 3-4 Apr 1937), and a P&T concours arrêté of 25 Feb 1956 (cited in JO Soudan 15 Sep 1956, pp. 771/773; OCR-grade) already states exam hours in G.M.T. with adjustment required only for Dahomey and Niger, so Sudan was GMT by 25 Feb 1956. The return was evidently a Governor-General / general AOF act (JO AOF is not in Gallica; ANOM/physical). ENCODING: the five mop-up-222 1934 no-ops (bamako-ml, kayes-ml, conakry-gn, nouakchott-mr, niamey-ne) upgraded probable->certain, now citing the 1934 instrument; the three remaining disputed annotations converted to no-ops (timbuktu-ml 0->0 certain + a new 1960 no-op 0->0 certain cancelling the zone's 1960 -1->GMT row, which presupposes a -1 Timbuktu never had; porto-novo-bj + cotonou-bj 0->0 certain — Dahomey was GMT in 1934 and 1935). KNOWN GAP: the Dahomey +1 adoption is bracketed (1935, 1956-12] and unencoded, so the Porto-Novo/Cotonou merged timelines stay GMT after 1934 until the adoption instrument is found (route: JO du Dahomey microfilm). HEADLINE — ALMANAC READ FIRSTHAND: The American Nautical Almanac for the Year 1959, List II p. 264 (HathiTrust Record 006085044; UC seq 278 cross-checked vs Ohio State seq 268) — 'French West Africa²' among places normally keeping G.M.T. as corrected to Dec 1956 (footnote ²: French Guinea, Ivory Coast, Mauritania, Niger, Senegal, French Sudan, Upper Volta), while List I p. 262 lists Dahomey at +1. Elz's second-hand report confirmed. BRACKETS TIGHTENED: French-Sudan -1->GMT return (1937-04-03, 1956-02-25] (was (1934-02-26, 1956-12-31]); Dahomey 0->+1 (1935, 1956-12]; western Niger GMT->+1 (1956-12, 1960-01-01]. New disputed annotations for conakry-gn (1960-01-01) + nouakchott-mr (1960-11-28), mirroring the mop-up-222 Bamako/Kayes annotations — the 1960 return instants are too late. HEADLINE — RECUEIL TABLEAU 18b READ IN FULL: §18b prose + all 16 rows from the HathiTrust page images (printed p. 752 = seq 784, NOT 766 — sequence corrected); prose and table agree; Guinée only in row 1° at -1; 'Niger limite...' is a boundary clause in row 1°, not a separate row. GOULD: Table 4 verified row by row from the page images (parent leg 5): French Guinea -1, Niger Territory split Western GMT / Eastern +1, Senegal -1, Ivory Coast 0, and French Sudan split Western -1 / Eastern 0 (printed p. 22, Sudan/French sub-entry) — corroborating the 1934 arrêté's Sudan zones as of 1935 and superseding the 'Gould is silent on French Sudan' record. Table 1 Dahomey is paired with 1 January 1911, NOT 1 July 1911 (the July-1 pairing was a text-layer misreading; July 1 belongs to French Somali Coast/Madagascar); the whole AOF group in Table 1 is dated a year early vs the Ponty arrêté (effective 1 Jan 1912). NEGATIVES: JO AOF is NOT in Gallica's digitised press corpus (title search 0 results), so the Nº 1077 republication + Art. 5 approval notices stay unlocated; Whitman pamphlet still unlocated (no OCLC/call number/digitised copy; ILL leg staged, no enquiry sent); JO Soudan all-years enumeration (parent leg 9) DONE — see above. CORRECTION: the Pass A 24-Sep-1911 arrêté-date flag is REFUTED — mop-up-222 leg 1 read the signature 'Dakar, le 22 septembre 1911. W. PONTY.' verbatim from the page images; the 24-Sep reading was OCR column interleaving. Findings: hidden_files/mop223-{A,B,C}-findings.json, mop223-summary.json, mop223-browser1/3/4/5/9-findings.json; encoder: tools/mop223_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.263.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.264.0 prepended")
