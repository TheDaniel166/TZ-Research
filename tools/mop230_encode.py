#!/usr/bin/env python3
"""Mop-up-230 encoder (parent). AOF follow-through (mop-229 open items).

HEADLINE: AMERICAN NAUTICAL ALMANAC 1947/1950 NEGATIVE CLOSES THE
ALMANAC ROUTE (parent leg 3, HathiTrust, firsthand): 1947 (OSU copy
osu.32435058863234, 338 scans) — Contents p. v + Explanation p. 301
read; 'STANDARD TIME' 53 hits all sunrise/sunset directions, 'ZONE
TIME' 0, 'Dahomey' 0 — no standard-times/zone-time table. 1950 (UC
copy uc1.$b524958, 304 scans, new-arrangement edition) — Preface +
'EXPLANATION AND EXAMPLES' pp. 248-250 read; 'STANDARD TIME' 0,
'ZONE TIME' 0, 'Dahomey' 0 — no table. With the 1953/1956 OCR
negative, the ANA NEVER carried a standard-times table in 1947-56:
mop-226 leg 6 CLOSED, and the ANA can never witness the French-Sudan
-1->GMT return — the return instrument must come from JO Soudan /
JO AOF / ANOM print. Brackets unchanged: Sudan (1937-04-03,
1956-02-25]; Dahomey (1935, 1956-12]; western Niger (1960-11, ...];
niamey-ne 1960 row stays DISPUTED.
GALLICA BLOCKED AGAIN (parent leg 1): Annuaire 1960 bpt6k9651481s +
1961 bpt6k9656689b + serial date-browse cb343785544 — Cloudflare
site-wide block (Ray IDs a58e99e61e78e1eb / a58e9af88e28e1eb /
a58e9b3e4e1a3205 / a58e9c973d683205), persisted across wait, reload,
fresh browser/route, home page; tables + per-year arks unread; both
legs remain open RETRY legs.
DUPLICATE CORRECTION: the mop229-summary.json ranked legs 1-2 (Air
Almanac 1961/1962) as still open, but mop-229's parent live-browser
session had already read them firsthand (CHANGELOG 0.270.0; registry
notes on src_air_almanac_1961/1962). This run's HathiTrust legs 1-2
re-read the same volumes and AGREE EXACTLY (1961 Cornell Dahomey +1
p. A-18 scan 262; 1962 Dahomey +1, Mauritania out of the footnote
group; Niger/French Sudan GMT in both) — independent confirmation,
no new facts, no bracket change. The coordinator summary is not the
record of the parent's legs; future briefs must check CHANGELOG +
registry notes, not only the summary's ranked legs.
TEXT-TIER LEGS: (a) 1077 DATE now 3 official statements vs 1 OCR
reading: the 26 Feb 1934 Brevie arrete cites 'Vu l'arrete no 1077 du
22 septembre 1911' and the 29 Oct 1936 Bamako DST decision cites 'Vu
l'arrete du 22 septembre 1911' (both already quoted verbatim in the
registry notes of those sources) — preponderance favours 22 Sep 1911;
page-image read of JO Guinee No. 245 pp. 681-682 remains the formal
closer but is no longer blocking for the citation date; effective
instant unaffected. Concordance-table LMT values still without a
second source (Recueil de constantes physiques 1913 p. 752 18b:
Huntington print only, no readable copy). (b) JO SOUDAN 1956
DIGITISED (Geneanet press library, lead only): dated issues
1956/01/03, 01/10, 02/15, 08/15, 10/15, 11/15 indexed; full view
premium-gated, scan source/terms unverified — free-text 'heure
legale' search untested; any hit must be corroborated against the
gazette itself. (c) FOL.OW 149 still zero hits (6th text-tier search
across mop-229/230); Meiji OPAC now 403s (was a network error); MSU
LibGuide re-read in full has NO Niger section (MSU holds no JO Niger
microfilm); CRL FOG re-confirmed unfilterable + digitised set (10
countries) excludes Niger — no CRL digital JORN. NEW live-browser
legs staged: LoC Guide to Law Online: Niger
(loc.gov/law/help/guide/nations/niger.php) and IALS FLARE (UK print
holdings + classmarks). Westfall 1992 Niger section (p. 159) not in
the archive.org OCR text layer (index mentions only) — needs a
page-image read. (d) GUINEA PORTAL 1912 leaning 'not exposed'
(pattern probe guinee-jo-1912-248.pdf 404s; zero filename hits) —
live-browser browse filter remains the decider; Gallica serial ark
cb328020742 is the alternate route. LLMC: no text-tier evidence it
holds JO Dahomey 1894-1955 or JO Niger 1957-59 — subscription browse
only. CRL digital collections DO hold JO AOF volumes (1918 seen,
rec. 773487) but no 1911 volume surfaced.
CORRECTIONS: (a) Pass A's Conover-htid point is stale — HathiTrust
record 001177359 was found in mop-227 and the JO entries were read
verbatim in mop-229; do not re-raise. (b) Pass A's backzone 'conflict'
framing is corrected: backzone keeps Bamako at -1 until 1960-06-20,
which MATCHES the seed (both Shanks-derived); the live conflict is
almanac evidence (return by Dec 1956) vs seed/backzone (1960-06-20),
already encoded as DISPUTED. (c) The mop-229 coordinator summary's
ranked legs 1-2 were stale (see duplicate note above).
NEW SOURCES: 14 (ANA 1947; ANA 1950; van Gent Annuaire post 2025;
IALS FLARE; LoC Guide Niger; CRL JO AOF 1918 rec. 773487; Stanford
Government Gazettes guide; Stanford French Colonial History guide;
CRL Mali finding aid 314531; Images & Memoires Bull. 69; NYU
Globalex ECOWAS bibliography; MFWA Niger media-law study; UArk CRL
gazettes blog; HathiTrust JO Guinee record 101690689).
Registry note appends: jo_guinee_1911_ponty_arrete_19110922,
annuaire_bdl_1960_1961, cinii_jo_niger_territory_1949_58,
cinii_jo_niger_republique_1958_59, westfall_1992, crl_fog_database,
msu_libguide_africana_microform, conover_1960, air_almanac_1961,
air_almanac_1962. City note enrichments: bamako-ml, kayes-ml,
kati-ml 1960-06-20 disputed annotation rows (ANA 1947/1950
negative). 0 override rows changed.
Read-modify-write of the actual files; city count verified before
(813) and after (813, +0).
"""
import copy
import json
import os
import sys
from pathlib import Path

DB = Path(__file__).resolve().parents[1]
CITIES = DB / "data" / "cities.json"
REG = DB / "sources" / "registry.json"

cities = json.load(open(CITIES))
reg = json.load(open(REG))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
assert n_keys_before == 814 and n_cities_before == 813, (n_keys_before, n_cities_before)
assert n_reg_before == 1874, n_reg_before

cities_before = copy.deepcopy(cities)
reg_before = copy.deepcopy(reg)

# ---- 1. New registry sources (14). Keys must be ^[a-z0-9_]+$.
NEW = {
    "src_mop230_ana_1947": {
        "id": "src_mop230_ana_1947",
        "title": "The American Nautical Almanac for the Year 1947 (U.S. Naval Observatory; HathiTrust OSU copy osu.32435058863234) — negative record: no standard-times / zone-time table",
        "url": "https://babel.hathitrust.org/cgi/pt?id=osu.32435058863234",
        "license": "public domain (US government publication)",
        "attribution": "United States Naval Observatory",
        "note": "Mop-up-230 parent live-browser leg 3 (2026-11-11 16:16-16:40 UTC): read firsthand, HathiTrust OSU copy (338 scans, Public Domain, Google-digitized; cover: THE AMERICAN NAUTICAL ALMANAC FOR THE YEAR 1947, USNO, Washington, D.C.; OSU stamp 'RECEIVED MAY 17 1946'). Front matter (Contents, p. v, scan 11) lists Symbols and Abbreviations, ephemerides, Eclipses, Phenomena, Sunrise and Sunset (224), Moonrise and Moonset (246), Polaris tables, Miscellaneous Tables, 'On the Arrangement and Use of the American Nautical Almanac' (301), General Index — NO standard-times or zone-time table. Explanation, p. 301 (scan 315), discusses true/mean/sidereal time and the equation of time; no zone table. Full-text searches: 'STANDARD TIME' 53 hits, all pp. 224-278 (sunrise/sunset and moonrise/moonset directions); 'ZONE TIME' 0 hits; 'Dahomey' 0 hits. NEGATIVE: the 1953/1956 negative (mop-227, OCR) now extends to 1947 by direct read. With the 1950 negative (same run), the American Nautical Almanac NEVER carried a standard-times table in 1947-56 — mop-226 leg 6 CLOSED for 1947; the ANA can never witness the French-Sudan -1->GMT return.",
    },
    "src_mop230_ana_1950": {
        "id": "src_mop230_ana_1950",
        "title": "The American Nautical Almanac for the Year 1950 (U.S. Naval Observatory; HathiTrust UC copy uc1.$b524958) — negative record: no standard-times / zone-time table",
        "url": "https://babel.hathitrust.org/cgi/pt?id=uc1.%24b524958",
        "license": "public domain (US government publication)",
        "attribution": "United States Naval Observatory",
        "note": "Mop-up-230 parent live-browser leg 3 (2026-11-11 16:16-16:40 UTC): read firsthand, HathiTrust UC copy (304 scans, Public Domain, Google-digitized; orange cover; UC-NRLF $B 524 958). This is the new-arrangement edition: staff page (p. 2, scan 8) and Preface (p. 3, scan 9; Washington, June 1948; Guy Wheeler Clark, Superintendent; prepared under G. M. Clemence). 'EXPLANATION AND EXAMPLES', pp. 248-250 (Section 10, scans 254-256), covers Sun/Moon/planets, stars, altitude corrections, latitude from Polaris — NO standard-time or zone-time discussion and NO table; no separate Contents page in this edition. Full-text searches: 'STANDARD TIME' 0 hits; 'ZONE TIME' 0 hits; 'Dahomey' 0 hits. (Unlike 1947, this edition has no sunrise/sunset or moonrise/moonset tables, explaining the zero hits; the negative was confirmed by direct reading of the front matter and the Explanation, not by search alone.) With the 1947 negative (same run) and the 1953/1956 OCR negative, the ANA NEVER carried a standard-times table in 1947-56 — mop-226 leg 6 CLOSED for 1950. The 1950 OSU copy and the 1947 UC copy were not checked (same editions; checked copies complete and viewable).",
    },
    "src_mop230_van_gent_annuaire_2025": {
        "id": "src_mop230_van_gent_annuaire_2025",
        "title": "van Gent, R.H., 'Annuaire pour l'an ..., publié par le Bureau de Longitudes as a useful source for historical time zone changes' (tz mailing list, July 2025)",
        "url": "https://lists.iana.org/hyperkitty/list/tz@iana.org/message/TCGHFI2BFV5S225L4YFN344DG7DSZWJA/",
        "license": "mailing-list post; the Annuaire itself is a French government publication — cite for the Annuaire leg, not for any offset",
        "attribution": "Rob van Gent (tz mailing list, July 2025)",
        "note": "Mop-up-230 Pass A (2026-11-11): read in full in text tier. The Annuaire 'usually contains a detailed section on the legal time in France, French colonies and dependencies and elsewhere'; 'In the editions after the Second World War the time zone information is much reduced and limited to France and its colonies only.' That makes the 1955 and 1956 Annuaires plausible witnesses for Soudan's offset — but van Gent also notes 'Not all issues have such a list' and he was still working through the run, so whether the 1955/1956 editions carry the list is UNVERIFIED. Gallica viewer reads are a live-browser leg (blocked again this run, Cloudflare). Example list arks from the post: Annuaire 1918 list at bpt6k65709985/f517; 2021 France-only at bpt6k9127672b/f52.",
    },
    "src_mop230_ials_flare": {
        "id": "src_mop230_ials_flare",
        "title": "IALS Digital Resources — FLARE: Foreign Official Government Gazettes (record page; searchable database of gazette holdings)",
        "url": "https://resources.ials.sas.ac.uk/eagle-i/flare-foreign-official-government-gazettes",
        "license": "IALS Digital resources page — description only; FLARE search URL not exposed in text tier",
        "attribution": "Institute of Advanced Legal Studies (IALS), University of London",
        "note": "Mop-up-230 Pass B (2026-11-11): record page found in text tier (8 lines). FLARE is described as a searchable database giving 'bibliographic and source information (including details of print holdings in UK libraries and links to online versions)' for gazettes, searchable by title, country, region, publisher or location. BUT the 'Connect to resource' link target is NOT exposed in the text fetch (empty field), so the FLARE search-interface URL is unrecoverable in text tier. Whether a Niger/JORN entry exists in FLARE, and what UK print holdings (BL/Bodleian/SOAS classmarks) it lists, is unknown. NEW live-browser leg: click through from the IALS Digital Resources page and search FLARE for Niger.",
    },
    "src_mop230_loc_guide_niger": {
        "id": "src_mop230_loc_guide_niger",
        "title": "Library of Congress — Guide to Law Online: Niger (loc.gov/law/help/guide/nations/niger.php)",
        "url": "https://www.loc.gov/law/help/guide/nations/niger.php",
        "license": "Public domain (US federal) — URL established via NYU Globalex outlink; page itself 403s in text tier",
        "attribution": "Library of Congress",
        "note": "Mop-up-230 Pass B (2026-11-11): URL NOW ON RECORD, established by following the NYU Globalex article's outlink ('Guide to Law Online: Niger – Law Library of Congress research guide'). The page itself returns HTTP 403 in text tier (not retried). No guides.loc.gov-hosted Niger page surfaced in search, so whether the guide has moved to the new guides.loc.gov host is unestablished. NEW live-browser leg: read the Niger guide's Official Gazettes section — the Senegal guide (guides.loc.gov/law-senegal/legal-guides) shows the pattern, listing each gazette title with LoC call number and a catalog-record link (e.g. Journal Officiel de la Republique du Senegal, KTG7 .S46, 1959-; microfilm LL-02179, 1978-). The Niger guide should give LoC's JORN holdings the same way.",
    },
    "src_mop230_crl_jo_aof_1918": {
        "id": "src_mop230_crl_jo_aof_1918",
        "title": "Journal officiel de l'Afrique occidentale française, 1918 volume (Angoulvant arrêtés, Mar-Jun 1918) — CRL Digital Collections, record 773487, file 020.pdf",
        "url": "https://digitalcollections.crl.edu/record/773487/files/020.pdf",
        "license": "public domain (1918 French official journal); CRL open digital collections",
        "attribution": "Centre for Research Libraries / Journal officiel de l'Afrique occidentale française",
        "note": "Mop-up-230 Pass C (2026-11-11): opened in text tier — a JO AOF 1918 volume (Angoulvant arrêtés, Mar-Jun 1918; OCR garbled but recognisable). Proves CRL digital collections hold JO AOF volumes. Neighbouring records in the same session hold JO du Sénégal 1940 (rec. 185), JO du Sénégal 1944/1945 annual tables (recs. 319, 373) and JO du Haut-Sénégal-Niger 1918 (recs. 773488, 773496). NO 1911 JO AOF volume surfaced (site-scoped CRL search = zero results). The CRL record-number cluster (773487/773488/773496) suggests a digitised run of AOF titles whose year coverage is only discoverable by browsing the CRL collection (live-browser leg) or a CRL catalogue query. Non-blocking for the 1077 text (Guinée republication verified) and now for its date.",
    },
    "src_mop230_stanford_gov_gazettes": {
        "id": "src_mop230_stanford_gov_gazettes",
        "title": "Stanford Libraries guide: Government Gazettes (French Colonial History) — LLMC Digital navigation path for African gazettes",
        "url": "http://guides.library.stanford.edu/c.php?g=1006932&p=7662577",
        "license": "library guide (Stanford); no license claim on the guide text",
        "attribution": "Stanford Libraries",
        "note": "Mop-up-230 Pass C (2026-11-11): read in text tier. Confirms the route and the barrier: LLMC is subscription-only, and 'For African government gazettes, see Online Services, Browse Collections, Special Focus Collections, then Foreign Official Gazettes' — i.e. the title check itself needs the subscription browse (live-browser leg). Also notes CRL 'has digitized selected African gazettes' (dds.crl.edu). No title list on the page; no text-tier evidence LLMC holds JO Dahomey 1894-1955 or JO Niger 1957-59.",
    },
    "src_mop230_stanford_french_colonial": {
        "id": "src_mop230_stanford_french_colonial",
        "title": "Stanford Libraries guide: French Colonial History, Colonial states and African societies — Gallica JO Guinée serial ark cb328020742 (1901-1958)",
        "url": "https://guides.library.stanford.edu/c.php?g=1006932&p=8350010",
        "license": "library guide (Stanford); no license claim on the guide text",
        "attribution": "Stanford Libraries",
        "note": "Mop-up-230 Pass C (2026-11-11): read in text tier. Confirms the Gallica JO Guinée serial ark cb328020742 (1901-1958) — the alternate live-browser route to the 1912 issues (the SGG portal leans 'not exposed' for 1912). No JO AOF entry on this page.",
    },
    "src_mop230_crl_finding_aid_mali": {
        "id": "src_mop230_crl_finding_aid_mali",
        "title": "CRL finding aid, Mali research collection (JO Soudan français holdings 1932-1960) — record 314531",
        "url": "https://digitalcollections.crl.edu/nanna/record/314531/files/028.pdf?withWatermark=0&withMetadata=0&registerDownload=1&version=1",
        "license": "finding aid; holdings are physical/microfilm, not digitised text",
        "attribution": "Center for Research Libraries",
        "note": "Mop-up-230 Pass A (2026-11-11): finding aid read in text tier. Carton 1D/3-7 lists 'Journal officiel du Soudan Français (1955—1958)' plus JO Fédération du Mali (1959) and Bulletin officiel du Ministère de la France d'Outre-Mer (1955—1960); Carton 1D/3-3 lists JO Soudan Français (1956—1959); Carton 1D/3-4 lists JO Soudan français (1938-1956), (1955—1956) and JO AOF (1938-1956). These are holdings/inventory PDFs, not the gazette text. No digitisation-on-demand request was made; record as a physical-holdings lead.",
    },
    "src_mop230_images_memoires_b69": {
        "id": "src_mop230_images_memoires_b69",
        "title": "Images & Mémoires Bulletin No. 69 (Été 2021): Daniel Marquis-Sébie — cites Journal officiel de la Guinée française du 15 avril 1912, p. 201 and du 15 septembre 1912, p. 524",
        "url": "http://imagesetmemoires.com/doc/Articles/bulletin-69-sr-marquis-sebie.pdf",
        "license": "secondary article (Images & Mémoires Bull. 69, 2021); citation evidence only, lead for 1912 existence",
        "attribution": "Images & Mémoires",
        "note": "Mop-up-230 Pass C (2026-11-11): cites JO Guinée 15 Apr 1912 p. 201 and 15 Sep 1912 p. 524 — the 1912 issues EXIST in print and on Gallica (UNAM serials list gives 'Journal officiel de la Guinee francaise 1901-1940 Gallica'), so the SGG portal gap is exposure, not existence. Citation evidence only; no time content read from these issues.",
    },
    "src_mop230_nyu_globalex_ecowas": {
        "id": "src_mop230_nyu_globalex_ecowas",
        "title": "NYU Globalex — Regional Trade Agreements in Africa: ECOWAS and CEMAC bibliography ('Journal Officiel de la Republique du Niger. Niamey, Imp. Nationale du Niger, 1959-')",
        "url": "https://www.nyulawglobal.org/globalex/cemac_ecowas.html",
        "license": "NYU Globalex (open-access legal research publication) — bibliography entry used as a research lead",
        "attribution": "NYU Globalex",
        "note": "Mop-up-230 Pass B (2026-11-11): lists 'Journal Officiel de la Republique du Niger. Niamey, Imp. Nationale du Niger, 1959-' (title run from 1959, Niamey imprint). Also the outlink that established the LoC Guide to Law Online: Niger URL (src_mop230_loc_guide_niger). Bibliography entry only; no JORN issue read.",
    },
    "src_mop230_mfwa_niger_media_law": {
        "id": "src_mop230_mfwa_niger_media_law",
        "title": "MFWA — La Loi et les Médias en République du Niger (cites JORN 1er août 1959, ordonnance no. 59-135)",
        "url": "https://commbox.org/dl/68e02bce7c8445030966706d",
        "license": "© 2009 Fondation pour les Médias en Afrique de l'Ouest — research lead only (citation to JORN 1 Aug 1959)",
        "attribution": "Media Foundation for West Africa (MFWA)",
        "note": "Mop-up-230 Pass B (2026-11-11): the MFWA media-law study cites 'journal officiel de la République du Niger du 1er août 1959' for ordonnance no. 59-135 (press freedom) — corroborates JORN publishing on 1 Aug 1959. Citation only; no JORN issue read.",
    },
    "src_mop230_uark_crl_gazettes": {
        "id": "src_mop230_uark_crl_gazettes",
        "title": "UArk Libraries Blog — Windows on the World: Foreign Official Gazettes from CRL (digitised set: 10 countries, Niger not included)",
        "url": "https://librariesblog.uark.edu/windows-on-the-world-foreign-official-gazettes-from-crl/",
        "license": "University of Arkansas Libraries blog — CRL digitised-set list (Niger absent); used as a research lead",
        "attribution": "University of Arkansas Libraries",
        "note": "Mop-up-230 Pass B (2026-11-11): re-confirms CRL's digitised gazette set as ten countries (Algeria, Republic of Congo, Iran, Iraq, Libya, Morocco, Mozambique, Nigeria, Somalia, Zimbabwe) via the UArk CRL blog and the IALS resources page — Niger is NOT among them, so there is no CRL digital copy of JORN.",
    },
    "src_mop230_hathitrust_jo_guinee": {
        "id": "src_mop230_hathitrust_jo_guinee",
        "title": "HathiTrust catalog record: Journal officiel de la Guinée française, 1901-1958 (Full view only 1903/1914/1916/1919)",
        "url": "https://catalog.hathitrust.org/Record/101690689",
        "license": "library catalogue (HathiTrust); record only",
        "attribution": "HathiTrust",
        "note": "Mop-up-230 Pass C (2026-11-11): re-confirmed, no 1912 full view — Full view only 1903/1914/1916/1919. Record only; no 1912 issue read.",
    },
}
for k, v in NEW.items():
    assert k not in reg, k
    assert k == v["id"]
    reg[k] = v
print(f"OK: {len(NEW)} new sources registered")

# ---- 2. Registry note appends (no duplicates).
def append_note(key, text):
    assert key in reg, key
    assert text not in reg[key].get("note", "")
    reg[key]["note"] = reg[key].get("note", "") + text

append_note("src_jo_guinee_1911_ponty_arrete_19110922",
    " [Mop-up-230 Pass C (2026-11-11): DATE CORROBORATION — two further "
    "OFFICIAL citations of Arrete No. 1077 as dated 22 September 1911, "
    "both already quoted verbatim in this registry: the 26 Feb 1934 "
    "Brevie arrete cites 'Vu l'arrete no 1077 du 22 septembre 1911' (JO "
    "du Soudan, 15 May 1934, A29 No. 671, pp. 246-247, ark "
    "bpt6k9646052z; see src_jo_soudan_1934_brevie_arrete_19340226), and "
    "the 29 Oct 1936 Bamako DST decision cites 'Vu l'arrete du 22 "
    "septembre 1911, concernant l'heure legale en Afrique occidentale "
    "francaise, modifie par celui du 26 fevrier 1934' (JO du Soudan, 1 "
    "Nov 1936, A31 No. 736, p. 729, ark bpt6k96565482; see "
    "src_jo_soudan_1936_dst_decision_19361029). Together with the "
    "covering circular's own wording ('un arrete en date du 22 septembre "
    "1911'), that is THREE official statements of 22 September against "
    "ONE OCR heading reading of '24 septembre' in the JO Guinee No. 245 "
    "text layer. Preponderance now favours 22 September 1911; a "
    "page-image read of No. 245 pp. 681-682 remains the formal closer "
    "but is no longer blocking for the citation date. The 1912 effective "
    "instant is unaffected, as before.]")
append_note("src_annuaire_bdl_1960_1961",
    " [Mop-up-230 parent live-browser leg 1 (2026-11-11 16:16-16:18 UTC): "
    "GALLICA BLOCKED AGAIN — site-wide Cloudflare 'Sorry, you have been "
    "blocked' on Annuaire 1960 bpt6k9651481s (Ray IDs a58e99e61e78e1eb / "
    "a58e9af88e28e1eb) and on the Gallica home page (Ray ID "
    "a58e9c973d683205); persisted across a 15s wait, reload, and a fresh "
    "browser on another network route (Ray ID a58e9b3e4e1a3205). The "
    "1961 volume (bpt6k9656689b) and the serial date-browse "
    "(cb343785544) were not reached. Standard-time tables + per-year "
    "arks unread; both legs remain open RETRY legs (retry from a "
    "non-blocked network/browser, or consult the Annuaire in another "
    "copy). No proxy/mirror/alternate source was used to work around "
    "the block.]")
append_note("src_cinii_jo_niger_territory_1949_58",
    " [Mop-up-230 Pass B (2026-11-11): Meiji OPAC deep link for "
    "AA12067751 now fails with HTTP 403 (access denied) in text tier — "
    "mop-229 saw a network error; the failure mode changed, the outcome "
    "did not. Issue-level coverage of AA12067751 — whether 1959 nos. "
    "1-20 / 1960 nos. 1-10 are on the reel — is STILL unverified and "
    "needs a live-browser OPAC read or ILL. CiNii states Meiji is the "
    "sole holding library; NDL holds no JO Niger.]")
append_note("src_cinii_jo_niger_republique_1958_59",
    " [Mop-up-230 Pass B (2026-11-11): Meiji OPAC deep link for "
    "AA12067751 now fails with HTTP 403 in text tier (mop-229 saw a "
    "network error); issue-level 1959 coverage still unverified. NEW "
    "live-browser legs staged this run: the LoC Guide to Law Online: "
    "Niger (src_mop230_loc_guide_niger) and IALS FLARE "
    "(src_mop230_ials_flare).]")
append_note("src_westfall_1992",
    " [Mop-up-230 Pass B (2026-11-11): CORRECTION — the archive.org "
    "ScanOCR PDF IS openly fetchable in text tier (4,380 lines), but the "
    "Niger body section (printed p. 159) is NOT in the extractable text "
    "layer: find for 'Niamey' returns zero matches; 'Colonie du Niger' "
    "matches only in the contents and 'Journal officiel du Territoire' "
    "only in the index. The holdings statement needs a page-image read "
    "of the ScanOCR PDF or a borrow of the archive.org item. Westfall "
    "is a 1992 copyrighted bibliography — research lead only.]")
append_note("src_crl_fog_database",
    " [Mop-up-230 Pass B (2026-11-11): base page re-opened — identical "
    "110-line fetch (Aden-Barbados only, first screenful), no pagination "
    "or filter links exposed in the text. No alternate query form is "
    "reachable in text tier. CRL's digitised gazette set re-confirmed as "
    "ten countries (Algeria, Republic of Congo, Iran, Iraq, Libya, "
    "Morocco, Mozambique, Nigeria, Somalia, Zimbabwe) — Niger is NOT "
    "among them, so there is no CRL digital copy of JORN. The FOG query "
    "remains a live-browser form-interaction leg.]")
append_note("src_msu_libguide_africana_microform",
    " [Mop-up-230 Pass B (2026-11-11): LibGuide re-read IN FULL (245 "
    "lines): there is NO Niger section at all — MSU holds no JO Niger "
    "microfilm per this guide. The Dahomey 7036 line is re-confirmed "
    "verbatim. The guide DOES publish reel counts and LIB. HAS "
    "year-ranges for other titles (e.g. Chad JO: '12 microfilm reels'), "
    "so 7036's lack of reel information is a property of that entry, "
    "not a limitation of the guide's format. 1946 = reels 20-21 stays "
    "unverifiable and must not be booked on.]")
append_note("src_conover_1960",
    " [Mop-up-230 Pass A correction (2026-11-11): the claim that Conover's "
    "HathiTrust record number could not be matched is STALE — record "
    "001177359 (htid mdp.39015023577169) was found in mop-227, and the "
    "JO entries (Dahomey 231, Niger 303, Soudan 331, Guinee 240) were "
    "read VERBATIM from CRL page images in mop-229. Do not re-raise "
    "the htid question.]")
append_note("src_air_almanac_1961",
    " [Mop-up-230 parent live-browser leg (2026-11-11 16:16-16:40 UTC): "
    "INDEPENDENT RE-CONFIRMATION — this run re-read the same volume "
    "because the mop229-summary.json ranked the leg as still open; in "
    "fact mop-229's parent session had already read it firsthand "
    "(CHANGELOG 0.270.0). Results AGREE EXACTLY: List I p. A-18 "
    "'Dahomey (French West Africa) ... 01' = +1 on the Cornell alternate "
    "copy (coo.31924066174750, scan 262); List II p. A-20 'French W. "
    "Africa' (footnote 2 with Mauritania, Niger, French Sudan) at GMT. "
    "No new facts; no bracket change.]")
append_note("src_air_almanac_1962",
    " [Mop-up-230 parent live-browser leg (2026-11-11 16:16-16:40 UTC): "
    "INDEPENDENT RE-CONFIRMATION — duplicate of mop-229's parent leg "
    "(see src_air_almanac_1961 append). Results AGREE EXACTLY: List I "
    "p. A-18 (scan 264) Dahomey +1; List II p. A-20 (scan 266) 'French "
    "W. Africa' at GMT, footnote 2 now without Mauritania (separate "
    "List II entry, still GMT). No new facts; no bracket change.]")
print("OK: 10 registry notes appended")

# ---- 3. City note enrichments: the ANA 1947/1950 negative on the
# three -1 cities' 1960-06-20 disputed annotation rows.
ANA_TEXT = (
    " [Mop-up-230 (2026-11-11): American Nautical Almanac 1947 (OSU) "
    "and 1950 (UC) read firsthand — neither contains a standard-times / "
    "zone-time table (front matter + Explanation read; searches "
    "negative; src_mop230_ana_1947, src_mop230_ana_1950). With the "
    "1953/1956 OCR negative, the ANA NEVER carried a standard-times "
    "table in 1947-56 (mop-226 leg 6 CLOSED): it can never witness the "
    "French-Sudan -1->GMT return, which must come from JO Soudan / JO "
    "AOF / ANOM print. Bracket unchanged (1937-04-03, 1956-02-25].]"
)
for city_key in ("bamako-ml", "kayes-ml", "kati-ml"):
    rows = [r for r in cities[city_key]["overrides"]
            if r["at_utc"] == "1960-06-20T01:00:00Z"]
    assert len(rows) == 1, (city_key, len(rows))
    row = rows[0]
    assert row["certainty"] == "disputed", row
    assert ANA_TEXT not in row.get("note", "")
    row["note"] = row.get("note", "") + ANA_TEXT
print("OK: 3 city notes enriched (bamako-ml, kayes-ml, kati-ml 1960-06-20)")

# ---- 4. Verify the diff is exactly what was intended.
for k, before in cities_before.items():
    after = cities[k]
    if k in ("bamako-ml", "kayes-ml", "kati-ml"):
        assert len(after["overrides"]) == len(before["overrides"]), k
        diffs = [i for i, (a, b) in enumerate(zip(after["overrides"], before["overrides"])) if a != b]
        assert len(diffs) == 1, (k, diffs)
        i = diffs[0]
        assert after["overrides"][i]["at_utc"] == "1960-06-20T01:00:00Z"
        assert before["overrides"][i]["note"] + ANA_TEXT == after["overrides"][i]["note"]
    else:
        assert after == before, k
APPENDED = (
    "src_jo_guinee_1911_ponty_arrete_19110922", "src_annuaire_bdl_1960_1961",
    "src_cinii_jo_niger_territory_1949_58", "src_cinii_jo_niger_republique_1958_59",
    "src_westfall_1992", "src_crl_fog_database", "src_msu_libguide_africana_microform",
    "src_conover_1960", "src_air_almanac_1961", "src_air_almanac_1962")
for k, before in reg_before.items():
    after = reg[k]
    assert after == before or k in APPENDED, k
assert set(reg) == set(reg_before) | set(NEW)
print("OK: cities diff is exactly 3 note appends; registry diff is exactly 14 new sources + 10 note appends")

# ---- Write back.
json.dump(cities, open(CITIES, "w"), indent=1, ensure_ascii=False)
open(CITIES, "a").write("\n")
json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
open(REG, "a").write("\n")

after_keys = len(json.load(open(CITIES)))
after_cities = sum(1 for v in json.load(open(CITIES)).values() if isinstance(v, dict))
after_sources = len(json.load(open(REG)))
assert after_keys == 814 and after_cities == 813, (after_keys, after_cities)
assert after_sources == 1888, after_sources
print(f"OK: cities {n_cities_before}->{after_cities} (+0), "
      f"sources {n_reg_before}->{after_sources} (+{len(NEW)}), "
      f"0 override rows changed, 0 merged-chain breaks expected")

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(str(DB), "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(str(DB))
print("ATTRIBUTIONS.md regenerated")

# Prepend CHANGELOG entry (newest first).
entry = """## [0.271.0] - 2026-11-11

Mop-up-230 (mop-229 AOF follow-through) via coordinator + 3 research passes + 2 parent live-browser sessions, all primary/PD/facts-only. 813 cities (+0), 1888 sources (+14), 0 override rows added, 3 row notes enriched, validate 13/13, 0 merged-chain breaks. HEADLINE — AMERICAN NAUTICAL ALMANAC 1947/1950 NEGATIVE CLOSES THE ALMANAC ROUTE (parent leg 3, HathiTrust, firsthand): 1947 (OSU copy osu.32435058863234, 338 scans) — Contents p. v + Explanation p. 301 read; 'STANDARD TIME' 53 hits all sunrise/sunset directions, 'ZONE TIME' 0, 'Dahomey' 0 — no standard-times/zone-time table. 1950 (UC copy uc1.$b524958, 304 scans, new-arrangement edition) — Preface + 'EXPLANATION AND EXAMPLES' pp. 248-250 read; 'STANDARD TIME' 0, 'ZONE TIME' 0, 'Dahomey' 0 — no table. With the 1953/1956 OCR negative, the American Nautical Almanac NEVER carried a standard-times table in 1947-56: mop-226 leg 6 CLOSED, and the ANA can never witness the French-Sudan -1->GMT return — the return instrument must come from JO Soudan / JO AOF / ANOM print. Brackets unchanged: Sudan (1937-04-03, 1956-02-25]; Dahomey (1935, 1956-12]; western Niger (1960-11, ...]; niamey-ne 1960 row stays DISPUTED. HEADLINE — GALLICA BLOCKED AGAIN (parent leg 1): Annuaire 1960 bpt6k9651481s + 1961 bpt6k9656689b + serial date-browse cb343785544 — Cloudflare site-wide block (Ray IDs a58e99e61e78e1eb / a58e9af88e28e1eb / a58e9b3e4e1a3205 / a58e9c973d683205), persisted across wait, reload, fresh browser/route, home page; standard-time tables + per-year arks unread; both legs remain open RETRY legs. HEADLINE — AIR ALMANAC 1961/1962 RE-READS WERE DUPLICATES (correction): the mop229-summary.json ranked legs 1-2 (Air Almanac 1961/1962) as still open, but mop-229's parent live-browser session had already read them firsthand (CHANGELOG 0.270.0; registry notes on src_air_almanac_1961/1962). This run's HathiTrust legs 1-2 re-read the same volumes and AGREE EXACTLY (1961 Cornell Dahomey +1 p. A-18 scan 262; 1962 Dahomey +1, Mauritania out of the footnote group; Niger/French Sudan GMT in both) — independent confirmation, no new facts, no bracket change. The coordinator summary is not the record of the parent's legs; future briefs must check CHANGELOG + registry notes, not only the summary's ranked legs. HEADLINE — TEXT-TIER LEGS: (a) 1077 DATE now 3 official statements vs 1 OCR reading: the 26 Feb 1934 Brévié arrêté cites 'Vu l'arrêté nº 1077 du 22 septembre 1911' and the 29 Oct 1936 Bamako DST decision cites 'Vu l'arrêté du 22 septembre 1911' (both already quoted verbatim in the registry notes of those sources) — preponderance favours 22 Sep 1911; page-image read of JO Guinée No. 245 pp. 681-682 remains the formal closer but is no longer blocking for the citation date; effective instant unaffected. Concordance-table LMT values still without a second source (Recueil de constantes physiques 1913 p. 752 18b: Huntington print only, no readable copy). (b) JO SOUDAN 1956 DIGITISED (Geneanet press library, lead only): dated issues 1956/01/03, 01/10, 02/15, 08/15, 10/15, 11/15 indexed; full view premium-gated, scan source/terms unverified — free-text 'heure légale' search untested; any hit must be corroborated against the gazette itself. (c) FOL.OW 149 still zero hits (6th text-tier search across mop-229/230); Meiji OPAC now 403s (was a network error); MSU LibGuide re-read in full has NO Niger section (MSU holds no JO Niger microfilm); CRL FOG re-confirmed unfilterable + digitised set (10 countries) excludes Niger — no CRL digital JORN. NEW live-browser legs staged: LoC Guide to Law Online: Niger (loc.gov/law/help/guide/nations/niger.php) and IALS FLARE (UK print holdings + classmarks). Westfall 1992 Niger section (p. 159) not in the archive.org OCR text layer (index mentions only) — needs a page-image read. (d) GUINEA PORTAL 1912 leaning 'not exposed' (pattern probe guinee-jo-1912-248.pdf 404s; zero filename hits) — live-browser browse filter remains the decider; Gallica serial ark cb328020742 is the alternate route. LLMC: no text-tier evidence it holds JO Dahomey 1894-1955 or JO Niger 1957-59 — subscription browse only. CRL digital collections DO hold JO AOF volumes (1918 seen, rec. 773487) but no 1911 volume surfaced. CORRECTIONS: (a) Pass A's Conover-htid point is stale — HathiTrust record 001177359 was found in mop-227 and the JO entries were read verbatim in mop-229; do not re-raise. (b) Pass A's backzone 'conflict' framing is corrected: backzone keeps Bamako at -1 until 1960-06-20, which MATCHES the seed (both Shanks-derived); the live conflict is almanac evidence (return by Dec 1956) vs seed/backzone (1960-06-20), already encoded as DISPUTED. (c) The mop-229 coordinator summary's ranked legs 1-2 were stale (see duplicate note above). Next legs: live browser — BnF catalogue verification of Fol.Lc.12.357 + Fol.Ow 149 (top priority), then the JO Niger reading leg; Gallica Annuaire 1960/1961 retry + serial date-browse cb343785544 for 1946-56/1962 arks; page-image read of JO Guinée No. 245 pp. 681-682; Guinea JO portal 1912 browse filter; LoC Niger guide + IALS FLARE; CRL FOG Country-filter form + LoC dashboard; MSU record 7036 reel list; LLMC in-library search; Geneanet JO Soudan 1956 free-text test. Findings: hidden_files/mop230-{A,B,C}-findings.json, mop230-summary.json, mop230-browser1-gallica-findings.json, mop230-browser2-hathitrust-findings.json; encoder: tools/mop230_encode.py.

"""
with open(os.path.join(str(DB), "CHANGELOG.md"), encoding="utf-8") as f:
    old = f.read()
assert old.startswith("## [0.270.0]"), old[:40]
with open(os.path.join(str(DB), "CHANGELOG.md"), "w", encoding="utf-8") as f:
    f.write(entry + old)
print("CHANGELOG 0.271.0 prepended")
