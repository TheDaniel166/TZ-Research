#!/usr/bin/env python3
"""Mop-up-35 encoder: T6d South America followups (Ecuador, Bolivia/Venezuela/Colombia, Suriname/French Guiana, Peru).

All four research passes this run returned honest negatives, corroborations, or
provenance upgrades -- no new city divergences. Encoded:
- caracas-ve: Gaceta No. 11.537 masthead corroboration appended to the 1912-02-12 no-op note.
- lapaz-bo: full DS s/n 31-10-1922 text re-read appended to the 1922-11-15 note (already certain).
- puerto-baquerizo-moreno-ec: 1986 note enriched (1810-A anchor refuted); 2 DISPUTED
  annotation rows for the 1992/93 "Hora de Sixto" Galapagos-scope dispute (values match seed).
- bogota-co: 1 PROBABLE annotation row at 1914-11-23T04:56:16Z (seed instant = Ley 91/1914
  sanction date; law text carries no GMT-5 clause; effective hour is a modeling convention).
Read-modify-write only; never reconstructs cities.json from scratch.
"""
import json, os, sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CITIES = os.path.join(DB, "data", "cities.json")
REG = os.path.join(DB, "sources", "registry.json")

NEW_SOURCES = {
    "src_mop35_ucv_gaceta_register": {
        "title": "UCV doctoral thesis, 'Oficial Legal' register of dispositions keyed by Gaceta number and date",
        "url": "https://saber.ucv.ve/bitstream/10872/20991/1/cony%20DEF.pdf",
        "license": "copyrighted (facts cited; research lead only, not data)",
        "track": "venezuela",
        "attribution": "UCV thesis (bibliographic facts cited; table of Gaceta-number-to-date anchors)",
        "note": "Table header 'N de entrada / N de Gaceta Oficial / Fecha de Gaceta Oficial / Tipo de Disposicion Legal'. Anchors read 2026-10-18: No. 11534 = 08-02-1912; No. 11643 = 18-06-1912; No. 11689 = 13-08-1912; No. 11692 = 16-08-1912; No. 11706 = 02-09-1912; No. 11753 = 26-10-1912; No. 11798 = 19-12-1912. Consistent Mon-Sat rate 5.8-6.1/wk interpolates No. 11,537 to Mon 12-02-1912 (probable+). Used only for the masthead-date anchor."
    },
    "src_mop35_co_suin_ley91": {
        "title": "SUIN-Juriscol: Ley 91 de 1914 (official repository, Colombian statutory text)",
        "url": "https://www.suin-juriscol.gov.co/viewDocument.asp?ruta=Leyes/1631589",
        "license": "public-domain (Colombian statutory text, official repository)",
        "track": "colombia",
        "attribution": "SUIN-Juriscol, Ley 91 de 1914",
        "note": "Sanctioned Bogota 23 Nov 1914 (Jose Vicente Concha / Marco Fidel Suarez). Articulo unico approves the 25-Oct-1913 Paris convention creating an International Time Association (Arts 1-6: founding, funding, amendments) -- NO hour clause, NO meridian, NO offset. DO No. 15353, 26 Nov 1914. Read 2026-10-18 via official indexed snippet (direct page unrenderable from research network). Pinpoints the seed's America/Bogota 1914-11-23 date to the sanction date; effective hour unpinned (1914 laws took effect on Diario Oficial publication)."
    },
    "src_mop35_co_cepeda_1992": {
        "title": "Cepeda W. (1992), 'Analisis del Adelanto de la Hora y Duracion del Dia-Luz en Colombia' (thesis)",
        "url": "https://es.slideshare.net/slideshow/analisis-del-adelanto-de-la-hora-y-duracion-del-dia-luz-en-colombia/288654445",
        "license": "copyrighted (facts cited; research lead only, not data)",
        "track": "colombia",
        "attribution": "Cepeda W. (1992) thesis (indexed snippet; legal-theory linkage)",
        "note": "Legal-theory linkage (lead): 'Como Colombia esta localizada dentro de los meridianos 4h 27m 24s y 5h 10m 06s le corresponde la hora del meridiano central del Huso 5... Esta hora fue adoptada mediante la ley 91 de 1914, por la cual adhirio a las decisiones de la Asociacion Internacional de la Hora.' Same reception in Corte Constitucional T-451/93 and Juzgado 2 Civil Municipal de Manizales auto 2023-059. Explains WHY the seed carries the Ley 91 sanction date: jurisprudential/doctrinal adoption, not textual."
    },
    "src_mop35_ec_inocar_lotaip": {
        "title": "INOCAR LOTAIP literal a2) base legal (2016)",
        "url": "https://www.inocar.mil.ec/web/images/lotaip/2016/literal_a/literal_a2_MAY_2016.pdf",
        "license": "public-domain (Ecuadorian state publication)",
        "track": "ecuador",
        "attribution": "INOCAR, LOTAIP 2016 (facts cited)",
        "note": "Cites 'Decreto No. 958, 17 Dec 1976, R.O. No. 235' designating INOCAR sole disseminator of official time. CONFLICTS with the INOCAR derrotero's 'Decreto Supremo No. 956' for the same mandate (one is a typo) -- any future 1976 row must verify against R.O. No. 235 itself. Lead for the 1931 hora-legal instrument via the R.O. 235 considerandos."
    },
    "src_mop35_ec_inocar_derrotero": {
        "title": "INOCAR Derrotero, Cap. I (2011/2012), section 1.15 'La hora oficial'",
        "url": "https://www.guayaquil.gob.ec/wp-content/uploads/Documentos/Dragado/9)%20DERROTERO%20INOCAR%202011/derrotero_cap_I.pdf",
        "license": "public-domain (Ecuadorian state publication, via Guayaquil municipality)",
        "track": "ecuador",
        "attribution": "INOCAR Derrotero (facts cited)",
        "note": "INOCAR time-signal service since 25 Jul 1977; cites 'Decreto Supremo No. 956' of 17 Dec 1976 for the INOCAR mandate -- conflicts with the LOTAIP's 'Decreto No. 958' (flagged, one is a typo). Neither source recites the 1931 hora-legal decree number."
    },
    "src_mop35_ec_bnee_koha_1931": {
        "title": "BNEE Koha OPAC record: 'Indice de Leyes, Decretos... Publicados Durante el ano de 1931' (biblionumber=162)",
        "url": "https://biblioteca.bne.gob.ec/cgi-bin/koha/opac-detail.pl?biblionumber=162",
        "license": "other (library catalog record; facts only)",
        "track": "ecuador",
        "attribution": "Biblioteca Nacional del Ecuador (catalog record)",
        "note": "Imprenta Nacional, Quito, 1932; signatura 340.8866 E1995, Fondo Ecuatoriano Republicano 2, barcode E0042134, status Disponible. PHYSICAL ONLY, not digitized (verified 2026-10-18). The authoritative index for locating the 1931 hora-legal instrument."
    },
    "src_mop35_ec_hart_1975": {
        "title": "Hart (1975), 'A Bibliography and Subject Index to the Ecuadorian Laws...'",
        "url": "https://hdl.handle.net/2022/1038",
        "license": "other (bibliography; used as finding aid only)",
        "track": "ecuador",
        "attribution": "Indiana University Wells Library (finding aid)",
        "note": "Lists the 1931 legal index as entry #409 (P-457), held at IU Wells Library -- interlibrary-loan possible. Its subject index has no 'hora/time' entry (checked 2026-10-18)."
    },
    "src_mop35_ec_clagett_1947": {
        "title": "Clagett (1947), 'A Guide to the Law and Legal Literature of Ecuador' (LoC)",
        "url": "https://tile.loc.gov/storage-services/service/ll/llglrdppub/2019668534/2019668534.pdf",
        "license": "public-domain (U.S. Government Printing Office)",
        "track": "ecuador",
        "attribution": "U.S. Library of Congress (facts cited)",
        "note": "Negative: searched 'hora'/'meridiano' 2026-10-18 -- no reference to the 1931 Ecuadorian time decree."
    },
    "src_mop35_ec_utn_thesis": {
        "title": "UTN thesis (repositorio.utn.edu.ec), 'Crisis Energetica...' (ECO 114)",
        "url": "https://repositorio.utn.edu.ec/jspui/bitstream/123456789/18543/2/02%20ECO%20114%20TRABAJO%20GRADO.pdf",
        "license": "copyrighted (facts cited; research lead only, not data)",
        "track": "ecuador",
        "attribution": "Universidad Tecnica del Norte thesis (discrepancy flagged only)",
        "note": "States the 'hora de Sixto' was imposed by 'Decreto Presidencial No. 887' -- contradicting the No. 285 press consensus (El Comercio). Decree number now DISPUTED until the Registro Oficial text (RO No. 73-77, 25-30 Nov 1992) is read. Used only to flag the dispute."
    },
    "src_mop35_ec_asamblea_cile": {
        "title": "Asamblea Nacional -- Archivo Biblioteca / CILE description",
        "url": "http://archivobiblioteca.asambleanacional.gob.ec/archivo-biblioteca",
        "license": "public-domain (Ecuadorian state site)",
        "track": "ecuador",
        "attribution": "Asamblea Nacional del Ecuador (site facts)",
        "note": "CILE (Clave e Indice de la Legislacion Ecuatoriana) indexes all legislation 1830-present but has NO public web query interface (verified 2026-10-18) -- consultation is in-person/email. Route for the 1992 'hora de Sixto' decree text and the 1986 Galapagos time instrument."
    },
    "src_mop35_sr_almanak1913": {
        "title": "Surinaamsche Almanak voor het Jaar 1913, 'Jaaroverzicht. Juli 1911 tot Juli 1912' (DBNL)",
        "url": "https://www.dbnl.org/tekst/_sur001191301_01/_sur001191301_01_0051.php",
        "license": "public-domain (published 1912)",
        "track": "suriname",
        "attribution": "DBNL (negative evidence)",
        "note": "Enumerates G.B. 1911 Nos. 49, 50, 52, 54, 56, 57, 67, 68, 71, 72, 74 and dated resolutions/verordeningen with subjects, July 1911-July 1912 -- NONE concerns time. Strengthens the negative on a 1911 Suriname time instrument (H1-1911 gap covered by the COLBIB check and the annual Alphabetisch Register)."
    },
    "src_mop35_sr_metamorfoze_gb": {
        "title": "Metamorfoze conserveringslijst: 'Gouvernementsblad van de kolonie Suriname 1816-1950 digitalisering'",
        "url": "https://www.metamorfoze.nl/sites/default/files/documents/Tijdschrifttitels_geconserveerd_2018.pdf",
        "license": "other (finding aid; research lead)",
        "track": "suriname",
        "attribution": "Metamorfoze (finding aid)",
        "note": "Proves the KB digitized the full Gouvernementsblad van Suriname run 1816-1950; access via Delpher (bot-walled -- live-browser target) or KB reading room. Route for the 1935/1945 Suriname instruments."
    },
    "src_mop35_sr_nas_online": {
        "title": "Nationaal Archief Suriname 'Archieven online' -- digitized holdings portal",
        "url": "http://www.rechtshistorie.nl/digitale-collecties/digitale-archieven",
        "license": "other (research lead)",
        "track": "suriname",
        "attribution": "NAS / rechtshistorie.nl (digitization status)",
        "note": "NAS 'Archieven online' = 35 online inventories with digitized archivalia, but the digitized holdings are genealogical (slavenregisters 1830-1863, Paramaribo birth/death registers) plus a 1975-2025 interactive timeline -- NO digitized government gazettes, G.B. registers, or de Niet register. The Suriname DST/government-gazette route must go through Delpher (KB) or physical archives."
    },
    "src_mop35_pe_anuario_tomo31": {
        "title": "Ministerio de Cultura (Peru), 'Anuario de la Legislacion Peruana -- Tomo XXXI' (1939), CC BY 4.0 OCR PDF",
        "url": "https://repositorio.cultura.gob.pe/backend/api/core/bitstreams/ad60603d-5fc0-49e7-b764-6cb9951246cd/content",
        "license": "CC BY 4.0",
        "track": "peru",
        "attribution": "Ministerio de Cultura, Peru (CC BY 4.0; download date 2026-10-18)",
        "note": "Full-text index search 2026-10-18 (live browser): 'hora oficial' MATCHES in Tomo XXXI (1939); Tomos XXIX (1937) and XXX (1938) have NO 'hora oficial'/'relojes'/'adelanto de la hora' hits. No Tomo XXXII (1940) exists (collection = Tomos I-XXXI). The 856 MB PDF's decree texts were not extracted this run. Relevant to the Mar/Sep 1939 Peru windows."
    },
    "src_mop35_pe_bnp_hemeroteca": {
        "title": "BNP Biblioteca Digital, 'Diarios y periodicos' collection",
        "url": "https://n2bibliotecadigital.bnp.gob.pe/collections/b52835f3-33f8-445e-99d5-0ae7f33b0a4e",
        "license": "other (research lead)",
        "track": "peru",
        "attribution": "Biblioteca Nacional del Peru (collection facts)",
        "note": "'El Peruano' is digitized and searchable here, but 1908 issues are NOT digitized (year-1908 filter returns zero items; filter validated against 1839/1890/1900). Closest observed coverage: daily 1839 issues. Physical hemeroteca remains the route for Jul-Aug 1908."
    },
}


def row(at, before, after, ab, aa, kind, source, certainty, note):
    return {"at_utc": at, "offset_before_s": before, "offset_after_s": after,
            "abbr_before": ab, "abbr_after": aa, "kind": kind,
            "source": source, "certainty": certainty, "note": note}


def main():
    cities = json.load(open(CITIES, encoding="utf-8"))
    reg = json.load(open(REG, encoding="utf-8"))
    n_cities_before = len(cities)
    assert "caracas-ve" in cities and "lapaz-bo" in cities
    assert "puerto-baquerizo-moreno-ec" in cities and "bogota-co" in cities

    for k, v in NEW_SOURCES.items():
        assert k not in reg, "registry collision: " + k
        reg[k] = v

    # 1. caracas-ve: masthead corroboration on the 1912-02-12 no-op
    ov = cities["caracas-ve"]["overrides"]
    r12 = [r for r in ov if r["at_utc"] == "1912-02-12T04:27:40Z"][0]
    r12["note"] += (" Masthead corroboration 2026-10-18 (src_mop35_ucv_gaceta_register): a UCV "
        "doctoral thesis's 'Oficial Legal' register anchors No. 11534 = 08-02-1912, No. 11643 = "
        "18-06-1912, No. 11689 = 13-08-1912, No. 11753 = 26-10-1912, No. 11798 = 19-12-1912 "
        "(consistent Mon-Sat rate 5.8-6.1/wk), interpolating No. 11,537 to Mon 12-02-1912 "
        "(probable+). The decree was thus signed, dated, and published on 12 Feb 1912, "
        "effective 'desde el dia 13'.")

    # 2. lapaz-bo: full-text re-read detail on the 1922-11-15 row
    ov = cities["lapaz-bo"]["overrides"]
    r22 = [r for r in ov if r["at_utc"] == "1922-11-15T04:32:36Z"][0]
    r22["note"] += (" Full operative text re-read 2026-10-18 via the Infoleyes transcription "
        "(facts only): Art. 1 -- the San Calixto Observatory gives official time, adopting the "
        "20th time zone (12:00 Bolivia = 16:00 GMT, i.e. UTC-4); Art. 2 -- Greenwich is the "
        "official initial meridian; Art. 3 -- nationwide public services, effective on the "
        "observatory's announcement of the start of 15 Nov 1922; Art. 4 -- 24-hour clock, "
        "midnight to midnight. Signed La Paz, 31 Oct 1922: B. Saavedra -- David Alvestegui "
        "(Infoleyes renders 'Alrestegui', OCR variant). Infoleyes marks it 'Vigente'. "
        "Gaceta scan still unlocated; the observatory's implementation announcement "
        "unverified (banked).")

    # 3. puerto-baquerizo-moreno-ec: 1986 note enrichment + 2 disputed annotation rows
    ov = cities["puerto-baquerizo-moreno-ec"]["overrides"]
    r86 = [r for r in ov if r["at_utc"] == "1986-01-01T05:00:00Z"][0]
    r86["note"] += (" Anchor correction 2026-10-18: the prior candidate Decreto No. 1810-A is "
        "the MARINE RESERVE decree (per the Ley Organica de Galapagos, RO No. 278/1998 "
        "recitals), not a time instrument. The 1986 time decree remains unidentified -- "
        "likely a Febres Cordero executive decree in RO No. 434 (13 May 1986) or adjacent "
        "issues; CILE/Asamblea route banked.")
    gal_rows = [
        row("1992-11-28T06:00:00Z", -21600, -18000, "-06", "-05", "dst",
            "src_ec_elcomercio_hora_sixto_2009", "disputed",
            "Annotation, not a correction: values match the seed's Pacific/Galapagos 1992/93 rows. "
            "The territorial SCOPE is disputed -- the 1992 executive decree's text is unlocated "
            "(Registro Oficial issues of late Nov 1992 undigitized). Press (El Comercio 2009/2016) "
            "reports the decree obliged 'todos los ecuatorianos' to advance clocks (28 Nov 1992 - "
            "5 Feb 1993), but no source mentions the Galapagos explicitly; tzdata's own Treindl "
            "comment: 'Whether the law applied also to Galapagos, I do not know.' The decree NUMBER "
            "is also disputed: No. 285 (press consensus) vs No. 887 (UTN thesis, src_mop35_ec_utn_thesis). "
            "Keep seed rows at no more than probable; do not cancel without the RO text."),
        row("1993-02-05T05:00:00Z", -18000, -21600, "-05", "-06", "dst",
            "src_ec_elcomercio_husohorario_2016", "disputed",
            "Annotation, not a correction: values match the seed. Scope dispute as in the "
            "1992-11-28 row. End date itself is disputed: 5 Feb 1993 (El Comercio press-of-record) "
            "vs 2 Feb 1993 (DatosMundial via es.wikipedia, CC BY-SA lead only). Hour clause is "
            "tzdata's 00:00-local assumption; the decree text (RO No. 73-77, 25-30 Nov 1992) is unlocated."),
    ]
    have = {r["at_utc"] for r in ov}
    for r_ in gal_rows:
        if r_["at_utc"] not in have:
            ov.append(r_)

    # 4. bogota-co: provenance annotation row at the seed instant
    ov = cities["bogota-co"]["overrides"]
    bog_row = row("1914-11-23T04:56:16Z", -17776, -18000, "LMT", "-05", "standard",
        "src_mop35_co_suin_ley91", "probable",
        "Annotation: values match the seed's America/Bogota 1914-11-23T04:56:16Z row. PROVENANCE PINNED "
        "2026-10-18: the seed date is EXACTLY the sanction date of Ley 91 de 1914 (Bogota, 23 Nov 1914; "
        "DO No. 15353, 26 Nov 1914; Jose Vicente Concha / Marco Fidel Suarez). The law's operative text "
        "(Art. unico) only ratifies the 25-Oct-1913 Paris convention creating an International Time "
        "Association -- it carries NO hour clause, NO meridian, NO offset. Colombian legal tradition "
        "nevertheless reads the convention adhesion as the zone-hour adoption (Cepeda 1992 thesis; "
        "Corte Constitucional T-451/93; Juzgado 2 Civil Municipal de Manizales auto 2023-059) -- see "
        "src_mop35_co_cepeda_1992. IANA tzdata 2026e cites no source for this row. Effective HOUR is a "
        "modeling convention (local midnight): 1914 laws took effect on Diario Oficial publication, "
        "not on sanction, and Ley 91's DO number was not recovered this run.")
    if bog_row["at_utc"] not in {r["at_utc"] for r in ov}:
        ov.append(bog_row)

    # chain-continuity sanity: strictly increasing within each touched city
    for k in ("caracas-ve", "lapaz-bo", "puerto-baquerizo-moreno-ec", "bogota-co"):
        seq = [r["at_utc"] for r in cities[k]["overrides"]]
        assert seq == sorted(seq), "not strictly increasing: " + k
        assert len(seq) == len(set(seq)), "duplicate instants: " + k

    json.dump(reg, open(REG, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    json.dump(cities, open(CITIES, "w", encoding="utf-8"), indent=1, ensure_ascii=False)

    n_cities_after = len(cities)
    print("cities before/after:", n_cities_before, n_cities_after)
    print("sources before/after: 1191 ->", len(reg))
    assert n_cities_after == n_cities_before, "CITY COUNT CHANGED"
    print("mop-up-35 encode OK: +3 rows (2 galapagos, 1 bogota), 3 note enrichments, +15 sources")


if __name__ == "__main__":
    main()
