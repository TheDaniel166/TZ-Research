#!/usr/bin/env python3
"""Mop-up-146: Ifni scope leg part 3 (t9b-m4-spanish-protectorate).

No city rows change: no Ifni clock evidence was found anywhere, so no
sidi-ifni entry is created (creating one on the Africa/Casablanca seed
would silently assert seed-equality, including the unproven 1956
retention and 1967-69 years) and tetouan-ma is untouched (its track must
not be transferred to Ifni by analogy). This encoder only registers the
four sources actually read/used this run: the JABLE AOE holding + about
pages, the Planesas IGN table (read firsthand by the parent), and the
Cuadernos de Futbol article that supplies dated AOE issue anchors
(lead only, for targeting). The JABLE live-browser search leg was
dispatched, observed working, but UNDELIVERED at commit; if its report
arrives it is reconciled via a supplement, otherwise the next chunk
re-dispatches the same search list.
"""
import json
import sys

BASE = "/home/hatch/workspace/goals/mit-licensed-timezone-history-database/db"
cities_path = f"{BASE}/data/cities.json"
reg_path = f"{BASE}/sources/registry.json"

cities = json.load(open(cities_path))
reg = json.load(open(reg_path))
n_before = len(cities) - (1 if "_note" in cities else 0)
n_reg_before = len(reg)
assert "ifni-ma" not in cities and "sidi-ifni-ma" not in cities
assert len(cities["tetouan-ma"]["overrides"]) == 34

NEW_SOURCES = [
    ("src_es_jable_aoe_holding",
     "JABLE (ULPGC Archivo de Prensa Digital): AOE title-list entry",
     "https://jable.ulpgc.es/buscar?id=0009755624",
     "Archive holding page; reuse terms unverified — cited for the holding fact only, no content reproduced.",
     "JABLE, Biblioteca Universitaria, ULPGC",
     "Mop-up-146 leg A: holding confirmed firsthand (title list opened 2026-11-01). AOE is a magazine, not a gazette — any future notice found in it is corroboration only, never an instrument. The AOE corpus itself was NOT searched by the text legs (JavaScript search UI invisible to text fetch; issue viewer returned HTTP 403) — an access failure, not a negative."),
    ("src_es_jable_about",
     "JABLE (ULPGC Archivo de Prensa Digital): about page (search capability)",
     "https://jable.ulpgc.es/acercade",
     "Archive about page; reuse terms unverified — cited for the search-capability fact only.",
     "JABLE, Biblioteca Universitaria, ULPGC",
     "Mop-up-146 leg A: about page states the platform supports full-text search across one, several or all publications, with date-range/title filters — an in-site AOE text search is possible in principle. Also warns some titles are restricted to the ULPGC network; whether AOE is open-access or restricted was NOT determined."),
    ("src_es_planesas_2013",
     "Pere Planesas, 'La hora oficial en España y sus cambios', Anuario del Observatorio Astronómico de Madrid 2013 (IGN)",
     "https://pengen.diewe.workers.dev/nevulo/ive-http-astronomia.ign.es/rknowsys-theme/images/webAstro/paginas/documentos/Anuario/lahoraoficialenespana.pdf",
     "Spanish government publication (IGN, Ministerio de Fomento); cited for facts (dates/instruments) only, no text reproduced.",
     "Instituto Geográfico Nacional, Anuario del Observatorio Astronómico de Madrid 2013",
     "Mop-up-146 parent read firsthand (table pp. 386-387), NOT snippets: peninsular DST 1946 advance Sat 13 Apr 23:00->24:00 (Orden 23 Mar, BOE 25 Mar), restore Sun 29 Sep 25:00->24:00 (Orden 4 Sep, BOE 7 Sep); 1949 advance Sat 30 Apr 23:00->24:00 (Orden 25 Apr, BOE 26 Apr), restore Sun 2 Oct 25:00->24:00 (Orden 18 Sep, BOE 20 Sep); no DST 1947, 1948, 1950-1973; table footnote: changes except Canaries (1h behind peninsula since 1 Mar 1922). Scope: RD 26 Jul 1900 covered Peninsula + Balearics only; RD 11 Feb 1922 fixed Canaries only; Orden 7 Mar 1940 made no explicit peninsula/Canary mention yet the Canaries kept their 1h difference — 'whole national territory' did not homogenise, and Ifni's status under it is nowhere stated. Read via a mirror copy of the IGN PDF (URL as opened); canonical IGN host not re-verified this run."),
    ("src_es_cuadernos_aoe_anchors",
     "Cuadernos de Fútbol, 'Un partido memorable: Selección de Ifni – Marino F.C., 18 de julio de 1946' (article citing AOE issues)",
     "https://www.cuadernosdefutbol.com/2023/09/un-partido-memorable-seleccion-de-ifni-marino-f-c-18-de-julio-de-1946/?print=print",
     "Secondary article; lead only, reuse terms unverified.",
     "Cuadernos de Fútbol (CIHEFE)",
     "Mop-up-146 leg A: supplies dated AOE issue anchors for targeting a JABLE search — n. 48 (3 Mar 1946), n. 53-58 (Jun-Jul 1946), n. 63 (18 Aug 1946, JABLE record id 670), n. 68 (22 Sep 1946, id 685). No clock-change content in the portions read; event times cited are ordinary schedule times, not clock-change evidence."),
]
for sid, title, url, license, attribution, note in NEW_SOURCES:
    assert sid not in reg, sid
    reg[sid] = {
        "id": sid,
        "title": title,
        "url": url,
        "license": license,
        "attribution": attribution,
        "note": note,
    }

with open(reg_path, "w", encoding="utf-8") as f:
    json.dump(reg, f, indent=2, ensure_ascii=False)
    f.write("\n")
sys.path.insert(0, f"{BASE}/tools")
from compile_tzdata import regenerate_attributions
regenerate_attributions(BASE)

cities2 = json.load(open(cities_path))
n_after = len(cities2) - (1 if "_note" in cities2 else 0)
assert n_after == n_before, (n_before, n_after)
assert len(json.load(open(reg_path))) == n_reg_before + 4
print("cities: %d -> %d (unchanged); sources: %d -> %d"
      % (n_before, n_after, n_reg_before, n_reg_before + 4))
print("mop-up-146: encode OK")
