"""Mop-up-199 supplement encoder (2026-11-07): register the two
browser-leg sources (no city changes; the main encoder already ran).

- src_francearchives_675po_d: CADN inventory 675PO/D (Tangier
  legation/consulate, 1886-1961) — 52-page PDF retrieved from the
  CADN site; full text-layer search (parent, pdftotext) returns zero
  hits for "heure"/"GMT"/"Greenwich"/"temps", corroborating the
  browser leg's page-by-page visual scan. Inventory-level negative
  for a legal-time entry; a time notice could in principle hide
  inside the generically-titled chronos (D/110-158, 1929-1958)
  without an inventory entry — that caveat stands.
- src_hollis_harvard_bozp: HOLLIS record 990063530540203941 —
  Harvard Law Library holds BOZP v.1 (1913)-v.3 (1915), v.40 (1952)-
  only; no 1918 or 1924 volume. The ReCAP record 99160248879303941
  carries NYPL holdings v.43-44 (May 1955-Apr 1956) — a lead for
  later 1935-55 work, not a Harvard holding.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
reg_p = os.path.join(DB, "sources/registry.json")
cities_p = os.path.join(DB, "data/cities.json")

reg = json.load(open(reg_p, encoding="utf-8"))
cities = json.load(open(cities_p, encoding="utf-8"))

assert len(reg) == 1666, len(reg)
assert len(cities) == 811, len(cities)
n_over = sum(len(v.get("overrides", [])) for k, v in cities.items()
             if k != "_note")
assert n_over == 5599, n_over

NEW_SOURCES = {
    "src_francearchives_675po_d": {
        "id": "src_francearchives_675po_d",
        "title": "CADN inventory 675PO/D — Légation de France au Maroc, agence puis consulat général de France à Tanger, 1886-1961 (état de versement, Guyot & Even, Oct 1989)",
        "url": "https://francearchives.gouv.fr/fr/findingaid/9d9abd0603e9d4f9c64fdacb8b714824825bf418",
        "license": "French Ministry for Europe and Foreign Affairs archive finding aid (public inventory, Licence Ouverte); facts cited, no prose copied",
        "attribution": "Centre des Archives diplomatiques de Nantes (CADN); FranceArchives",
        "note": (
            "Mop-up-199 (live-browser leg, 2026-11-07 19:34-19:57 UTC):"
            " the 675PO/D inventory was located (FranceArchives finding"
            " aid 'TANGER (consulat et légation)'; Série D component"
            " 675PO/D/1-158, 1886-1961) and its 52-page PDF read in full"
            " from the CADN site"
            " (https://archivesdiplomatiques.diplomatie.gouv.fr/media/"
            "29f53692-ae97-4447-b222-41ab987f0755.pdf; copy in"
            " hidden_files/mop199-675po-d-inventory.pdf). No literal"
            " 'Voir l'instrument de recherche' link exists on the"
            " FranceArchives pages; the PDF was found via search-engine"
            " indexing. Browser leg scanned all 52 pages visually;"
            " parent corroborated with a full text-layer search"
            " (pdftotext, 2677 lines): zero hits for 'heure', 'GMT',"
            " 'Greenwich' or 'temps'. INVENTORY-LEVEL NEGATIVE for a"
            " legal-time entry on Tangier. Caveat: a time notice could"
            " in principle hide inside the generically-titled chronos"
            " (D/110-158, correspondence 1929-1958) without an inventory"
            " entry — that cannot be excluded without reading the"
            " chronos. Closest near-misses, none about legal time:"
            " D/14 'Législation du travail', D/24 PTT/TSF/téléphone,"
            " D/30 'Phare du Cap Spartel', D/58 'Poste de météorologie',"
            " D/79 'Avis aux navigateurs'. Nota (p. 3): 'La série D"
            " contient l'essentiel des dossiers antérieurs à la Seconde"
            " Guerre mondiale et à l'occupation de Tanger et de la zone"
            " internationale par les troupes espagnoles en 1940.'"
        ),
    },
    "src_hollis_harvard_bozp": {
        "id": "src_hollis_harvard_bozp",
        "title": "HOLLIS catalogue record — Boletín oficial de la Zona protectorado español en Marruecos (Harvard Law Library holdings)",
        "url": "https://hollis.harvard.edu/discovery/fulldisplay?docid=alma990063530540203941&context=L&vid=01HVD_INST:HVD2&lang=en&search_scope=MyInstitution&adaptor=Local%20Search%20Engine&tab=LibraryCatalog&query=any,contains,Bolet%C3%ADn%20oficial%20de%20la%20Zona%20de%20Protectorado%20en%20Marruecos&offset=0",
        "license": "Library catalogue record (facts); no prose copied",
        "attribution": "Harvard Law Library (HOLLIS)",
        "note": (
            "Mop-up-199 (live-browser leg, 2026-11-07 19:34-19:57 UTC):"
            " HOLLIS Library Catalog searched directly (twice) for the"
            " Boletín oficial de la Zona de Protectorado en Marruecos"
            " and the alternate title '...Zona de Influencia Española en"
            " Marruecos'. Harvard Law Library record 990063530540203941"
            " ('Año I, no. 1- ; 10 abril 1913-'): holdings 'v. 1 (1913)-"
            " v. 3 (1915), v. 40 (1952)-', Offsite Storage, MOR 201 — it"
            " does NOT hold 1918 or 1924. Alternate-title search found"
            " only a single 1913 issue. A second HOLLIS record"
            " (99160248879303941, 1913-1956, 44 v.) is a ReCAP"
            " shared-collection record whose MARC 852 holdings are"
            " NYPL's, not Harvard's ('$h*ZAN-T126 v. 43-44 (May 27,"
            " 1955-April 6, 1956) $bcsbnypl') — a lead for later"
            " 1935-55 work. No second FOG partner catalogue was"
            " consulted (HOLLIS gave usable results, per the leg's"
            " rule); LA County Law Library, LoC Law Library, NYPL and"
            " Michigan Law Library catalogues remain unchecked for"
            " BOZP 1918/1924."
        ),
    },
}
for sid, entry in NEW_SOURCES.items():
    assert sid not in reg, sid
    reg[sid] = entry

with open(reg_p, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=1)

reg2 = json.load(open(reg_p))
assert len(reg2) == 1668, len(reg2)
assert "src_francearchives_675po_d" in reg2
assert "src_hollis_harvard_bozp" in reg2
print("mop-up-199 supplement encode OK: +2 registry sources; sources"
      " %d; cities/overrides unchanged" % len(reg2))

sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
