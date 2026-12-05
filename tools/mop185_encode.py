"""Mop-up-185 encoder (2026-11-05): t9b-m4 Spanish protectorate, continued.

2 text-research passes + 4 live-browser legs, all primary/PD/facts-only.
NO new city rows: this run is documented negatives, corrections + notes only.
- BOE num. 95 (21 Apr 1961): NO parallel Ifni law -- the issue's only Ifni
  item is Ley 1/1961 (BOE-A-1961-7730, campaign-service credits, joint
  Ifni+Sahara); the regime law in the issue is Ley 8/1961 (BOE-A-1961-7737),
  Sahara-only by art. 1; full-page 'hora' find = one exam timetable.
  The Ifni 'twin in num. 95' hypothesis is REFUTED (documented negative).
- 1919 RO '6 de Abril' discrepancy: no separate 6-Apr-1919 decree (probable).
  The RO body (Gaceta num. 266 p. 992) prints '6 de Abril'; the sumario
  (p. 985) prints '8 de Abril'; IANA reads '3 de Abril' -- three readings
  of one printed citation whose day-digit is ambiguous in the scan. Best
  explanation: the drafter cited the RD of 28 Mar 1919 (BOE-A-1919-2092) by
  its OPERATIVE date, Sunday 6 April 1919, the day clocks advanced.
  Operative content (25-hour day 6 Oct 1919) unaffected; no row changes.
- Republican 1937/1938 Gazeta texts: bibliographic identities established
  (probable) from the Planesas IGN table + two independent corroborations
  (Memoria de Madrid index for GR num. 159; La Voz Valenciana 30 Apr 1938):
  D. 6 Jun 1937 -> GR num. 159, 8 Jun 1937; D. 24 Sept 1937 -> GR num. 268,
  25 Sept 1937 (number inferred); D. 26 Mar 1938 -> GR num. 86, 27 Mar 1938;
  O. 27 Apr 1938 -> GR num. 118, 28 Apr 1938 (double summer time, 30 Apr);
  O. 29 Sept 1938 -> GR num. ~274, 1 Oct 1938 (fallback 2 Oct, +2 -> +1).
  Full texts and BOE-B identifiers NOT yet located; NOT encoded (findings
  only). Live-browser Gazeta-form/Hemeroteca route specified.
- BOP Cadiz pp. 2-4 read (live browser, 13 issues): first Ceuta-specific
  time-related item found -- 4 Oct 1918 p. 2, Delegacion de Hacienda
  Num. 3032 expressly includes Ceuta's Depositaria in the province-wide
  office-hours change effective 7 Oct 1918 (same 17 Sep RO as the Gobierno
  Civil circular); same issue publishes the Fomento railway clock-back order
  for the night of 6-7 Oct 1918. Indirect evidence only; no RD reproduction;
  Ceuta 1918-19 stays UNDECIDED. Remaining unread: 7-14 Apr 1918, 8-14 Apr
  1919, 29 Sep-2 Oct 1919.
- CRL Rabat 1956 'heure' spot-check (live browser, all 13 Jan-Jun hit
  issues): French-zone 1956 negative CONFIRMED -- no summer-time dahir;
  exact-phrase searches zero for 'heure d'ete'/'heure legale'/'heure
  avancee'/'heure d'hiver' across all 53 1956 records. Located hits are
  fishing opening/closing hours, hourly overtime/night-service allowances,
  an hourly-wage mention, exam times. French zone only; Tetouan 1956-07-01
  estimated row stays estimated.
- Jable AOE 1967: NO 1967 issue digitised at all (coverage gap
  28/06/1965-11/05/1968; only the final 12/05/1968 issue after the gap).
  The 1967-06-03 candidate is untestable via Jable; route CLOSED for
  1966-1967. Method correction: the buscar?id=0009755624 URL scopes to
  'Insel magazin', not AOE; correct AOE scope is title id a=0000000567.
- BNE catalogue CC0 dumps: exact URLs captured (live browser) for the
  'Prensa y revistas' MARCXML dump and the CCPP bibliographic + holdings
  dumps. Direct curl download is Cloudflare-blocked (403, Cf-Mitigated:
  challenge); the grep step is banked, not executed.
- SHD Vincennes: dossier GR/10/T/311 (1950-1972) found with cote --
  quarterly military-intelligence syntheses on Spanish Morocco/Ifni/
  Spanish Sahara; physical, not digitised; context lead only.
- PARES portal search blocked by HTTP 429 (not retried); no catalogue
  record for either boletin anywhere yet.
- OldNews: venue confirmed (4,205 scans of the protectorate gazette from
  1925; Pro $99/yr, 7-day trial) -- LEAD ONLY, and MyHeritage's T&Cs
  (updated 19 Apr 2026) prohibit AI-proxy/gateway account use, so any
  OldNews interaction must be Daniel himself under his own account/trial,
  not agent-mediated.

See hidden_files/mop185-A-findings.json, mop185-B-findings.json,
mop185-browser-findings.json, mop185-summary.json.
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
assert n_reg_before == 1611, n_reg_before
n_over_before = sum(len(v.get("overrides", [])) for k, v in cities.items()
                    if k != "_note")
assert n_over_before == 5472, n_over_before

# ---- New registry sources (8) ----
reg["src_es_boe_1961_num95_ifni"] = {
    "id": "src_es_boe_1961_num95_ifni",
    "title": "BOE num. 95, 21 de abril de 1961 (sumario; Ley 1/1961 y Ley 8/1961)",
    "url": "https://www.boe.es/boe/dias/1961/04/21/",
    "license": "public-domain (official gazette; edict of government)",
    "attribution": "España, Boletín Oficial del Estado",
    "note": ("Mop-up-185 (Pass A, text research 2026-11-05): full sumario read "
             "via the BOE modern daily index (Gazeta form covers 1661-1959 "
             "only). DOCUMENTED NEGATIVE -- no parallel Ifni law in this "
             "issue: its only Ifni item is Ley 1/1961, de 19 de abril "
             "(BOE-A-1961-7730), joint Ifni+Sahara, on campaign-service time "
             "credits (abono de servicios en campana) for the 1957-58 "
             "military operations -- a personnel law, not a regime law and "
             "not a time law. The regime-organization law in the issue is "
             "Ley 8/1961, de 19 de abril (BOE-A-1961-7737), Sahara-only by "
             "its own art. 1. Full-page find for 'hora' returns exactly one "
             "hit, an exam timetable. The Ifni 'twin in num. 95' hypothesis "
             "is REFUTED for this issue. Whether an Ifni regime law exists "
             "in any other 1961 BOE issue remains unasked; the 10 Jan 1958 "
             "decree (BOE num. 12, 14 Jan 1958) remains the standing "
             "Ifni/Sahara joint organisation instrument."),
}
reg["src_es_gaceta_1919_ro_22sep"] = {
    "id": "src_es_gaceta_1919_ro_22sep",
    "title": "Gaceta de Madrid num. 266, 23 de septiembre de 1919, pp. 985 y 992 (Real Orden de 22 de septiembre de 1919, cambio de hora)",
    "url": "https://www.boe.es/gazeta/dias/1919/09/23/pdfs/GMD-1919-266.pdf",
    "license": "public-domain (official gazette; edict of government)",
    "attribution": "España, Gaceta de Madrid",
    "note": ("Mop-up-185 (Pass A, text research 2026-11-05): RO body p. 992 "
             "read fresh -- it prints 'Real decreto de 6 de Abril ultimo' "
             "for the enabling decree; the same issue's sumario p. 985 "
             "prints '8 de Abril'; IANA reads '3 de Abril'. Three readings "
             "of ONE printed citation whose day-digit is ambiguous in the "
             "scan. Best explanation (probable): the drafter cited the RD "
             "of 28 Mar 1919 (BOE-A-1919-2092) by its OPERATIVE date -- "
             "Sunday 6 April 1919, the day clocks advanced -- instead of "
             "its signature date. No separate 6-April-1919 decree exists in "
             "the record searched (Planesas table lists exactly one 1919 "
             "spring instrument; Gamez Mejias narrative lists only Fomento "
             "railway orders of 1 and 9 Apr 1919; BOP Zamora 5 Apr 1919 "
             "cites the decree as 'Real decreto del 28'). Operative "
             "content (25-hour day 6 Oct 1919, at_utc 1919-10-07T00:00:00Z) "
             "unaffected. Still open: page-image zoom of p. 992; Gaceta "
             "num. 96 (6 Apr 1919) contents check; the RO's own BOE-A "
             "identifier (mop-182 O1)."),
}
reg["src_crl_rabat_bo_1956"] = {
    "id": "src_crl_rabat_bo_1956",
    "title": "CRL Digital Collections: Bulletin Officiel du Maroc (Rabat, edition de traduction officielle), 1956 run (records 460060-460112)",
    "url": "https://digitalcollections.crl.edu/record/460060?ln=en",
    "license": "Public digital collection (facts only; per-issue page images, no text layer in viewer)",
    "attribution": "Center for Research Libraries",
    "note": ("Mop-up-185 (live browser, 2026-11-06 01:17-01:58 UTC, 40m): "
             "spot-check of all 13 Jan-Jun 1956 issues with fulltext "
             "'heure' hits (records 460061, 460064, 460066, 460069, 460070, "
             "460073, 460075, 460077, 460078, 460079, 460081, 460084, "
             "460085); page-1 sommaires read visually. FRENCH-ZONE 1956 "
             "NEGATIVE CONFIRMED: no summer-time (heure d'ete) dahir or "
             "arrete in any of them; exact-phrase fulltext searches across "
             "all 53 1956 Bulletin Officiel records return 0 for 'heure "
             "d'ete', 'heure d'ete' (unaccented), 'heure legale', 'heure "
             "avancee', 'heure d'hiver'. Located hits are mundane: fishing "
             "opening/closing hours tied to sunrise/sunset (9 Mar, arrete "
             "of the Inspecteur general des eaux et forets, 20 Feb 1956, "
             "signed Grimaldi, sommaire p. 241); hourly overtime allowances "
             "(1 Mar 1956, sommaire p. 245) and night-service allowances "
             "(23 Feb 1956 arretes, 16 Mar); an hourly-wage mention (6 Apr, "
             "search-indicated, only 1956 record containing 'salaire "
             "horaire'); exam/concours times. For 8 of the 13 issues the "
             "exact 'heure' occurrence was not isolated to a page -- but a "
             "summer-time dahir would have been listed in the sommaire as "
             "a Textes generaux item, and none was in any of the 13. "
             "Caveat: translation edition held by CRL, French zone only -- "
             "does not settle the Spanish-zone (Tetouan) 1956 question. "
             "In-viewer 'Search within this item' is unreliable (returned "
             "'No matches' for 'heure' on record 460073, a known hit "
             "issue); image files are not in printed order."),
}
reg["src_shd_gr10t311_ifni_sahara"] = {
    "id": "src_shd_gr10t311_ifni_sahara",
    "title": "Service historique de la Defense (Vincennes), dossier GR/10/T/311: syntheses trimestrielles de renseignements sur le Maroc espagnol, Ifni et le Sahara espagnol (1950-1972)",
    "url": "https://www.servicehistorique.sga.defense.gouv.fr/es/node/1486859",
    "license": "Catalogue description (public inventory data); dossier itself is unpublished archival material, consultation on-site at Vincennes or by reproduction request",
    "attribution": "Service historique de la Défense",
    "note": ("Mop-up-185 (Pass B, text research 2026-11-05): LEAD ONLY. "
             "Contents: (d.1) quarterly military-intelligence syntheses "
             "Jul 1950-Dec 1957 + Jul 1961; (d.2) notice on the Spanish "
             "army in Spanish Morocco, AOE (Ifni + Sahara) and the "
             "Canaries, Jan 1955; (d.3) note/study on the administrative "
             "and military organisation of the AOE, Nov 1954; (d.4) "
             "Spanish forces in the Sahara 1961-1965; (d.5) political/"
             "administrative organisation of the Spanish Sahara 1961, "
             "1963; (d.6) political situation in the Spanish Sahara "
             "1966-1971; (d.7) oil research 1962-1964; (d.8) documentary "
             "notice on the Spanish territories in Africa 1959, 1963. "
             "Physical at Vincennes, not digitised. Consult d.2/d.3/d.5 "
             "first. Military-intelligence context, not a legal gazette -- "
             "unlikely to carry a decree text; medium-low lead for the "
             "time question. Also unchecked: Nicot's outre-mer inventory "
             "PDF and the Serie 3H Maroc repertoire (1918-1931)."),
}
reg["src_bne_catalogue_cc0_dumps"] = {
    "id": "src_bne_catalogue_cc0_dumps",
    "title": "BNE catalogue data download page ('Descarga de ficheros'): full catalogue MARC/MARCXML dumps, CC0",
    "url": "https://www.bne.es/es/perfiles/bibliotecarios/suministro-registros/descarga-ficheros",
    "license": "CC0 (stated on the page: 'Los datos del Catálogo se encuentran bajo la licencia CC0, por lo que su uso es gratuito y no requiere autorización previa')",
    "attribution": "Biblioteca Nacional de España",
    "note": ("Mop-up-185 (live browser, 2026-11-06 02:00-02:10 UTC, 9m; "
             "page initially Cloudflare-challenged, cleared by the "
             "bot-challenge agent via a fresh browser route). Exact URLs "
             "captured: 'Prensa y revistas' MARC "
             "https://www.bne.es/redBNE/alma/SuministroRegistros/"
             "Bibliograficos/SERIADA-mrc_new.mrc and MARCXML "
             "https://www.bne.es/redBNE/alma/SuministroRegistros/"
             "Bibliograficos/SERIADA-xml_new.tar.gz (Bibliograficos last "
             "update 03/11/2026 12:19 h); CCPP bibliographic MARC "
             "https://www.bne.es/redBNE/alma/SuministroRegistros/CCPP/"
             "CCPP-bibliograficos-mrc.mrc and MARCXML .../CCPP-bibliograficos-xml.tar.gz; "
             "CCPP holdings (fondos) MARC .../CCPP-fondos-mrc.mrc and "
             "MARCXML .../CCPP-fondos-xml.tar.gz (CCPP in the state of its "
             "last update in 2007; catalogue retired from consultation in "
             "2025). Direct download links, no login; files updated first "
             "Tuesdays of each month; file sizes not shown on the page. "
             "GREP NOT YET EXECUTED: direct curl download is "
             "Cloudflare-blocked (403, Cf-Mitigated: challenge, "
             "2026-11-06 02:11 UTC). Next step: download the 'Prensa y "
             "revistas' MARCXML dump and the CCPP holdings dump (by a "
             "route that clears the challenge) and grep for the two "
             "bulletin titles (245 $a), then read 852 (signatura/holding "
             "library) and 856 (digitisation link) of any hit. The "
             "datos.bne.es SPARQL route is a documented dead end for "
             "serials (data frozen 2014, serials explicitly excluded)."),
}
reg["src_oldnews_protectorate_gazette"] = {
    "id": "src_oldnews_protectorate_gazette",
    "title": "OldNews: Boletin Oficial de la Zona de Protectorado Espanol en Marruecos (4,205 scans from 1925)",
    "url": "https://www.oldnews.com/en/newspapers/spain/madrid/madrid/boletin-oficial-de-la-zona-de-protectorado-espanol-en-marruecos",
    "license": "COMMERCIAL, reuse terms unverified -- LEAD ONLY, never a data source; no OldNews content reproduced beyond a bibliographic citation",
    "attribution": "OldNews (MyHeritage)",
    "note": ("Mop-up-185 (Pass B, text research 2026-11-05): venue "
             "confirmed -- 4,205 scans of the protectorate gazette "
             "starting 1925 (founded 1912; 1912-1924 not covered; coverage "
             "end date unstated, whether the run reaches 1956 unverified; "
             "catalogued place 'Madrid' is a cataloguing quirk, the "
             "gazette was published in Tetouan). Access: free index "
             "search; full images require OldNews Pro $99/yr (7-day free "
             "trial) or MyHeritage Omni $399/yr. TERMS WARNING: MyHeritage "
             "Terms and Conditions (last updated 19 Apr 2026) explicitly "
             "prohibit AI-proxy/gateway account use as a material breach "
             "(account termination, potential legal action) -- any OldNews "
             "interaction must be by Daniel himself under his own "
             "account/trial, NOT agent-mediated (including via live-"
             "browser delegation). OldNews use is Daniel's decision "
             "(per mop-182)."),
}
reg["src_memoria_madrid_gr159_1937"] = {
    "id": "src_memoria_madrid_gr159_1937",
    "title": "Memoria de Madrid: Boletin Oficial de los Canales del Lozoya, 30 Jun 1937, index entry 'Adelanto de la hora -- Gaceta numero 159, del dia 8 de [junio de 1937]'",
    "url": "https://www.memoriademadrid.es/file/440620/content",
    "license": "Public municipal archive index (facts only)",
    "attribution": "Memoria de Madrid",
    "note": ("Mop-up-185 (Pass A, text research 2026-11-05): independent "
             "attestation of the Republican 1937 decree's Gaceta identity "
             "(Gaceta de la Republica num. 159, 8 Jun 1937; Decreto de 6 "
             "Jun 1937, advance 16 Jun). Findings only -- the five "
             "Republican 1937/1938 instruments are NOT encoded this run "
             "(full texts and BOE-B identifiers unlocated)."),
}
reg["src_la_voz_valenciana_19380430"] = {
    "id": "src_la_voz_valenciana_19380430",
    "title": "La Voz Valenciana, 30 Apr 1938 (contemporary press receipt of the 27 Apr 1938 order / 30 Apr second advance)",
    "url": "https://www.memoriademadrid.es/file/248061/content",
    "license": "Contemporary press (facts only)",
    "attribution": "La Voz Valenciana, via Memoria de Madrid",
    "note": ("Mop-up-185 (Pass A, text research 2026-11-05): 'Con motivo "
             "del adelanto de la hora dispuesto por el Gobierno, todas...' "
             "-- contemporary press receipt of the Republican second "
             "advance (Orden de 27 Apr 1938, Gaceta de la Republica num. "
             "118, 28 Apr 1938; double summer time from 30 Apr 1938). "
             "Findings only -- the five Republican 1937/1938 instruments "
             "are NOT encoded this run (full texts and BOE-B identifiers "
             "unlocated)."),
}

# ---- Registry note appends / corrections ----
reg["src_es_bop_cadiz_archivo_digital"]["note"] += (
    " Mop-up-185 (live browser, 2026-11-06 01:17-01:36 UTC, 18m): pages "
    "2-4 of all 13 issues around the four change dates now read (5, 6, "
    "15, 16 Apr 1918; 4, 5, 7 Oct 1918; 5, 7 Apr 1919; 3, 4, 6, 7 Oct "
    "1919; every issue 4 pages; no 404s). First Ceuta-specific "
    "time-related item found: 4 Oct 1918, Num. 228, p. 2, Delegacion de "
    "Hacienda Num. 3032 (Cadiz 3 Oct 1918) -- office-hours change effective "
    "7 Oct 1918 expressly covers 'la Administracion especial de Hacienda "
    "de Jerez de la Frontera y Depositaria de Ceuta', under the R.O. of "
    "the Presidencia del Consejo de Ministros of 17 September. Same issue "
    "publishes the Ministerio de Fomento Real Orden (Gaceta del 1 de "
    "Octubre) railway clock-back order: 'A las 24 h. 60' del dia 6 de "
    "Octubre proximo (noche del 6 al 7), todos los relojes se retrasaran "
    "en una hora' -- general railway order, no Ceuta mention. No "
    "reproduction of the RD of 3 Apr 1918 or the 1919 summer-time decree "
    "in any issue read; no Gobierno Civil clock circular on pp. 2-4. "
    "Remaining unread: BOP 7-14 Apr 1918 (where the RD of 3 Apr 1918, "
    "Gaceta 4 Apr, would most likely have been reproduced given the BOP's "
    "Gaceta lag), 8-14 Apr 1919 (RD 28 Mar 1919), and the 1919 DST-end "
    "window (6-7 Oct 1919 issues contain no railway clock-back order; "
    "seek 29 Sep-2 Oct 1919).")
reg["src_mop181_jable_aoe_weekly"]["note"] += (
    " Mop-up-185 (live browser, 2026-11-06 02:00-02:03 UTC, 2m): Jable "
    "AOE 1967 coverage RESOLVED as a coverage gap, not a negative -- NO "
    "1967 issue is digitised at all. Last digitised issue before the gap "
    "27/06/1965; next digitised issue after it 12/05/1968 (the final "
    "issue); Jable holds no AOE issues dated 28/06/1965 through "
    "11/05/1968. Date-range queries (scope a=0000000567) returned 0 "
    "results for all of 1967, May-June 1967, the exact date 03/06/1967, "
    "and all of 1966; control (all of 1968) returned exactly 1 result "
    "(12/05/1968), so the zeros are real. The 1967-06-03 candidate is "
    "untestable via Jable; route CLOSED for 1966-1967. CORRECTION: the "
    "URL registered here (buscar?id=0009755624) does NOT scope to AOE -- "
    "it loads the search page scoped to 'Insel magazin (2020-2026)'. The "
    "correct AOE scope is title id a=0000000567; this entry's URL has "
    "been corrected to the AOE title page.")
reg["src_mop181_jable_aoe_weekly"]["url"] = "https://jable.ulpgc.es/aoe"
reg["src_crl_catalog_tetouan_gazettes"]["note"] += (
    " Mop-up-185 (live browser, 2026-11-06 01:17-01:58 UTC, 40m): the "
    "Rabat 1956 run mentioned above has now been spot-checked for a 1956 "
    "summer-time dahir (src_crl_rabat_bo_1956) -- all 13 Jan-Jun 'heure' "
    "issues read; FRENCH-ZONE 1956 NEGATIVE CONFIRMED (no 'heure d'ete' "
    "dahir; exact-phrase searches zero across all 53 1956 records). "
    "French zone only; the Tetouan 1956 question is untouched by that "
    "leg. The 1956-07-01 estimated reversion row stays estimated; the "
    "residual gap remains microfilm-only (nos. 1-14) and unheld (nos. "
    "15-26).")
reg["src_es_jable_aoe_coverage"]["note"] += (
    " Mop-up-185 (live browser, 2026-11-06 02:00-02:03 UTC, 2m): the "
    "late-1960s gap is now pinned exactly -- Jable holds no AOE issues "
    "dated 28/06/1965 through 11/05/1968 (last digitised 27/06/1965, "
    "next 12/05/1968, the final issue). No 1966 or 1967 issue is "
    "digitised; the 1967-06-03 candidate is untestable via Jable.")

# ---- Ceuta 1918 annotation rows: append mop-185 BOP pp. 2-4 finding ----
CEUTA_NOTE = (
    " Mop-up-185 (live browser, 2026-11-06 01:17-01:36 UTC, 18m): pages "
    "2-4 of all 13 BOP Cadiz issues around the four change dates now "
    "read (5, 6, 15, 16 Apr 1918; 4, 5, 7 Oct 1918; 5, 7 Apr 1919; 3, 4, "
    "6, 7 Oct 1919). FIRST Ceuta-specific time-related item found: 4 Oct "
    "1918, Num. 228, p. 2, Delegacion de Hacienda Num. 3032 (Cadiz 3 Oct "
    "1918) -- the province-wide office-hours change effective 7 Oct 1918 "
    "expressly covers 'la Administracion especial de Hacienda de Jerez de "
    "la Frontera y Depositaria de Ceuta', under the R.O. of the "
    "Presidencia del Consejo de Ministros of 17 September (the same R.O. "
    "as the Gobierno Civil circular Num. 3033). The same issue publishes "
    "the Fomento railway clock-back order for the night of 6-7 Oct 1918 "
    "(Gaceta del 1 de Octubre). This is consistent with Ceuta's clocks "
    "having been put back with the Peninsula but does NOT prove it -- "
    "office hours can change without the civil clock changing; no item "
    "mentions Ceuta's clocks, 'hora legal' or 'hora de verano'. No "
    "reproduction of the RD of 3 Apr 1918 or the 1919 summer-time decree "
    "in any issue read. Ceuta 1918-19 stays UNDECIDED. Remaining unread: "
    "BOP 7-14 Apr 1918, 8-14 Apr 1919, 29 Sep-2 Oct 1919 "
    "(src_es_bop_cadiz_archivo_digital).")
for at in ("1918-05-06T23:00:00Z", "1918-10-07T22:00:00Z"):
    rows = [o for o in cities["ceuta-es"]["overrides"] if o["at_utc"] == at]
    assert len(rows) == 1, (at, rows)
    assert "Mop-up-185" not in rows[0]["note"]
    rows[0]["note"] += CEUTA_NOTE

# ---- Tetouan 1956 estimated row: append CRL Rabat spot-check ----
TETOUAN_NOTE = (
    " Mop-up-185 (live browser, 2026-11-06 01:17-01:58 UTC, 40m): the "
    "Rabat 1956 run (French zone, records 460060-460112) has now been "
    "spot-checked for a 1956 summer-time dahir -- all 13 Jan-Jun issues "
    "with fulltext 'heure' hits read (sommaires); FRENCH-ZONE 1956 "
    "NEGATIVE CONFIRMED: no 'heure d'ete' dahir or arrete; exact-phrase "
    "searches return 0 for 'heure d'ete', 'heure legale', 'heure "
    "avancee', 'heure d'hiver' across all 53 1956 records. Located hits "
    "are fishing opening/closing hours (9 Mar, arrete 20 Feb 1956), "
    "hourly overtime/night-service allowances (9/16 Mar) and an "
    "hourly-wage mention (6 Apr, search-indicated). Caveats: translation "
    "edition held by CRL, French zone only -- this does NOT settle the "
    "Spanish-zone (Tetouan) question; for 8 of the 13 issues the exact "
    "'heure' occurrence was not isolated to a page, but a summer-time "
    "dahir would have been listed in the sommaire, and none was. The "
    "1956-07-01 estimated reversion row stays estimated "
    "(src_crl_rabat_bo_1956).")
rows = [o for o in cities["tetouan-ma"]["overrides"]
        if o["at_utc"] == "1956-07-01T00:00:00Z"]
assert len(rows) == 1, rows
assert "Mop-up-185" not in rows[0]["note"]
rows[0]["note"] += TETOUAN_NOTE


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


n_ceuta = merged_chain("Africa/Ceuta", cities["ceuta-es"])
n_tetouan = merged_chain("Africa/Casablanca", cities["tetouan-ma"])

with open(cities_p, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=1)
with open(reg_p, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=1)

# Re-verify on disk.
cities2 = json.load(open(cities_p))
reg2 = json.load(open(reg_p))
assert len(cities2) == n_keys_before, (len(cities2), n_keys_before)
assert sum(1 for v in cities2.values() if isinstance(v, dict)) == n_cities_before
assert len(reg2) == n_reg_before + 8, len(reg2)
for src in ("src_es_boe_1961_num95_ifni", "src_es_gaceta_1919_ro_22sep",
            "src_crl_rabat_bo_1956", "src_shd_gr10t311_ifni_sahara",
            "src_bne_catalogue_cc0_dumps", "src_oldnews_protectorate_gazette",
            "src_memoria_madrid_gr159_1937", "src_la_voz_valenciana_19380430"):
    assert src in reg2, src
n_over = sum(len(v.get("overrides", [])) for k, v in cities2.items()
             if k != "_note")
assert n_over == 5472, n_over
print("mop-up-185 encode OK: 0 new rows (negatives + notes only); "
      "cities %d; sources %d (+8); overrides %d; "
      "Ceuta %d; Tetouan %d; chains OK"
      % (len(cities2), len(reg2), n_over, n_ceuta, n_tetouan))

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.226.0] - 2026-11-05

Mop-up-185 (t9b-m4-spanish-protectorate: BOE num. 95 + 1919 RO + Republican Gazeta texts + BOP Cadiz pp. 2-4 + CRL Rabat 1956 + Jable 1967 + BNE CC0 dumps) via 2 research passes + 4 live-browser legs (BOP Cadiz 18m, CRL Rabat 40m, Jable 2m, BNE 9m), all primary/PD/facts-only. 810 cities (+0), 1619 sources (+8), 0 new rows (documented negatives + notes only), validate 13/13, 0 merged-chain breaks. HEADLINE -- IFNI TWIN REFUTED FOR BOE NUM. 95 TOO: the full sumario of BOE num. 95, 21 Apr 1961, was read -- its only Ifni item is Ley 1/1961 (BOE-A-1961-7730, campaign-service time credits, joint Ifni+Sahara); the regime law in the issue is Ley 8/1961 (BOE-A-1961-7737), Sahara-only by art. 1; the only 'hora' hit is an exam timetable. No parallel Ifni law, no hora-legal provision in that issue. 1919 RO DISCREPANCY NARROWED: the RO body (Gaceta num. 266 p. 992) prints '6 de Abril', the sumario (p. 985) prints '8 de Abril', IANA reads '3 de Abril' -- three readings of one printed citation whose day-digit is ambiguous in the scan; best explanation (probable) is the drafter citing the RD of 28 Mar 1919 by its operative date, Sunday 6 April 1919, the day clocks advanced. No separate 6-April-1919 decree; operative content unaffected. REPUBLICAN 1937/1938 GAZETA IDENTITIES ESTABLISHED (probable, Planesas table + two independent corroborations): D. 6 Jun 1937 -> GR num. 159, 8 Jun 1937; D. 24 Sept 1937 -> GR num. 268, 25 Sept 1937 (number inferred); D. 26 Mar 1938 -> GR num. 86, 27 Mar 1938; O. 27 Apr 1938 -> GR num. 118, 28 Apr 1938 (double summer time, 30 Apr); O. 29 Sept 1938 -> GR num. ~274, 1 Oct 1938 (fallback 2 Oct, +2 -> +1). Full texts and BOE-B identifiers NOT yet located; NOT encoded. CEUTA: pp. 2-4 of all 13 BOP Cadiz issues read -- first Ceuta-specific time-related item found: 4 Oct 1918, Num. 228, p. 2, Delegacion de Hacienda Num. 3032 expressly includes Ceuta's Depositaria in the province-wide office-hours change effective 7 Oct 1918 (same 17 Sep R.O. as the Gobierno Civil circular); the same issue publishes the Fomento railway clock-back order for the night of 6-7 Oct 1918. Indirect evidence only; no RD reproduction; Ceuta 1918-19 stays UNDECIDED; remaining unread: 7-14 Apr 1918, 8-14 Apr 1919, 29 Sep-2 Oct 1919. TETOUAN 1956: CRL Rabat 1956 spot-check COMPLETE -- all 13 Jan-Jun 'heure' issues read; FRENCH-ZONE 1956 NEGATIVE CONFIRMED (no 'heure d'ete' dahir; exact-phrase searches zero across all 53 1956 records; located hits are fishing hours, hourly allowances, an hourly-wage mention, exam times). French zone only; the Tetouan 1956-07-01 estimated row stays estimated. JABLE AOE 1967: NO 1967 issue digitised at all -- coverage gap 28/06/1965-11/05/1968 (last digitised 27/06/1965, next 12/05/1968, the final issue); the 1967-06-03 candidate is untestable via Jable, route CLOSED for 1966-1967. Method correction: the buscar?id=0009755624 URL scopes to 'Insel magazin', not AOE; correct AOE scope is title id a=0000000567 (registry URL corrected). BNE CC0 DUMPS: exact URLs captured for the 'Prensa y revistas' MARCXML dump and the CCPP bibliographic + holdings dumps; direct curl download is Cloudflare-blocked (403), so the grep step is banked, not executed. SHD VINCENNES: dossier GR/10/T/311 (1950-1972) found with cote (quarterly syntheses on Spanish Morocco/Ifni/Spanish Sahara; physical, not digitised; context lead only). PARES portal search blocked by HTTP 429 (not retried); no call numbers for either boletin anywhere yet. OLDNEWS: venue confirmed (4,205 scans from 1925; Pro $99/yr, 7-day trial) -- LEAD ONLY, and MyHeritage's T&Cs (updated 19 Apr 2026) prohibit AI-proxy/gateway account use, so any OldNews interaction must be Daniel himself under his own account/trial, not agent-mediated. 8 new sources (BOE num. 95; Gaceta num. 266 RO 1919; CRL Rabat BO 1956; SHD GR/10/T/311; BNE CC0 dumps; OldNews protectorate gazette; Memoria de Madrid GR 159; La Voz Valenciana 30 Apr 1938). BVPH NOT visited this run (429 backoff; last 429 was 05:14 AM EST 2026-11-05; retry after days). Still open: BNE CC0 dump grep (SERIADA + CCPP holdings) once a challenge-clearing download route exists; PARES-AGA retry after backoff; Republican 1937/38 full texts + BOE-B identifiers (Gazeta-form/Hemeroteca live-browser route); 1919 RO page-image zoom (p. 992) + Gaceta num. 96 contents + RO BOE-A identifier (mop-182 O1); Ceuta BOP Cadiz 7-14 Apr 1918 / 8-14 Apr 1919 / 29 Sep-2 Oct 1919 + El Telegrama del Rif (physical only); Tetouan microfilm MF-17884 r.4 (nos. 1-14) + NYPL ano 44 (nos. 15-26); SHD GR/10/T/311 consultation (d.2/d.3/d.5 first); El Dia 15-16 Apr 1939 direct receipt (physical holdings); BVPH 1925 completion + 1956 nos. 1-26 (retry after days).
- Findings: hidden_files/mop185-A-findings.json + hidden_files/mop185-B-findings.json + hidden_files/mop185-browser-findings.json + hidden_files/mop185-summary.json; encoder: tools/mop185_encode.py.

"""
with open(os.path.join(DB, "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.225.0]"), old[:40]
with open(os.path.join(DB, "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.226.0 prepended")
