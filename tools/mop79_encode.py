#!/usr/bin/env python3
"""mop-up-79: Melanesia/Pacific cluster (t10b-1/3/5/6/7/9/12/14/19/21) via
coordinator + 3 research passes, all primary/PD/facts-only.

Decisions by the merging run (not the passes):
- t10b-19 (Norfolk): NEW CITY norfolk-island-au with the +11:12->+11:30 row
  restated at the seed instant, but certainty DOWNGRADED probable->estimated:
  the 1951-01-01 date and clock-face instant are lead-only (three agreeing
  compilations); only the +11:30 endpoint is official (2015 ES). Instrument
  still unlocated; item stays open.
- t10b-6 (Vanuatu 1991): 3 restating overrides on port-vila-vu pinning the
  verbatim Summer Time (Amendment) Act No. 6 of 1991 (PD, PacLII). Seed rows
  were already certain; this is a provenance upgrade, seed-identical values.
- t10b-9 (PNG 1895): HONEST NEGATIVE after two passes -- no BNG-side
  1894/95 instrument exists; +10:00 arrived by practice aligned with
  Queensland's 1 Jan 1895 commencement. Restated on ALL FOUR inheriting
  cities (port-moresby-pg, rabaul-pg, arawa-pg, buka-pg) with city-consistent
  before-states and kind corrected decree->standard. This also repairs TWO
  PRE-EXISTING merged-chain breaks in the committed tree (port-moresby-pg
  and arawa-pg both had an 8s discontinuity at the seed's 1894 row, which
  presumed a PMMT before-state the city LMT rows had already cancelled).
- t10b-12 (Bougainville 2014): re-source DECLINED -- the ABG index verifies
  instrument existence (Act No. 8 of 2014, scanned PDF, no text layer) but
  not the operative instant; re-sourcing the already-certain seed row to it
  would weaken instant provenance. Registered as a PD lead; live-browser
  text extraction banked as the follow-up.
- 9 no-op verifications (t10b-1/3/5/7/14/21, Fiji/Vanuatu/Solomons/PNG/
  Legifrance): bank + changelog only, no data change.

Read-modify-write of cities.json; asserts city-key count never drops.
"""
import json, os, sys

DB = os.path.expanduser('~/workspace/goals/mit-licensed-timezone-history-database/db')
cities_p = os.path.join(DB, 'data/cities.json')
reg_p = os.path.join(DB, 'sources/registry.json')
zones_p = os.path.join(DB, 'data/zones.json')

cities = json.load(open(cities_p))
reg = json.load(open(reg_p))
zones = json.load(open(zones_p))
n_before = len(cities)
s_before = len(reg)


def add_src(sid, title, url, license_, attribution, note):
    assert sid not in reg, f'{sid} already registered'
    reg[sid] = {"id": sid, "title": title, "url": url,
                "license": license_, "attribution": attribution, "note": note}
    print('registered', sid)


add_src(
    "src_mop79a_hathitrust_fiji_gazette",
    "HathiTrust Catalog Record 012407321: Fiji royal gazette -- full-view volumes 1907-1910, 1917-1919 (Chicago); 1885/1905/1908/1910/1921/1922/1926/1929/1930 (California); no 1915 or 1916 volume digitized",
    "https://catalog.hathitrust.org/Record/012407321",
    "lead-only (catalog metadata: holdings information only, not data)",
    "HathiTrust Digital Library",
    "Mop-up-79 (t10b-1): the Fiji Royal Gazette run mapped at holding level -- NO 1915 or 1916 volume digitized. The t10b-1 gap is a holdings gap, not a search failure. Auckland Museum Fiji Times physical holdings include the 17 Jul 1915 issue only (no Oct 1915); Fiji Times and Herald not on Trove (microfilm at NLA/Fiji National Archives). Standing leads: SLNSW Gazette microfilm, UK NA CO 83/1915, WPHC MP files 1915 at Auckland Univ Archives (MSS Archives-2003/01-WPHC 4/IV, files 1/1915-3302/1915, UK OGL).",
)

add_src(
    "src_mop79a_pim_corpus",
    "pacificislandsmonthly.com full-OCR corpus of Pacific Islands Monthly (e.g. Feb 1943 issue fetched; no Fiji time-change mention)",
    "https://www.pacificislandsmonthly.com/issues/1943-02-17-nla.obj-312977398.html",
    "lead-only (period newspaper OCR; PD-era but reuse terms not verified on page)",
    "Pacific Islands Monthly (via pacificislandsmonthly.com)",
    "Mop-up-79 (t10b-3): full-OCR corpus searched; no Fiji wartime DST/war-time measure 1941-45 (absence strengthened). British Guiana 'War Time Order 1942' false positive re-checked and rejected. HathiTrust 1942-45 Gazette volumes are 'Limited (search only)' and 403-blocked -- documented as a future live-session route.",
)

add_src(
    "src_mop79a_norfolk_2015_es",
    "Explanatory Statement, Norfolk Island Standard Time Ordinance 2015 (F2015L01483): pre-2015 standard was UTC+11.5; repeals Standard Time and Daylight Saving Act 1974 (NI) as 'the previous time setting enactment'",
    "https://www.legislation.gov.au/F2015L01483/asmade/2015-09-23/es/original/pdf",
    "lead-only (official Australian government document; facts extracted only, reuse terms not verified on page)",
    "Australian Government (Federal Register of Legislation)",
    "Mop-up-79 (t10b-19): official confirmation that UTC+11:30 was the pre-2015 standard; names the 1974 NI Act as 'the previous time setting enactment', bracketing the 1951 instrument as an earlier Administrator-level notice. YEAR CORRECTED 1950 -> 1951 (three independent compilations agree: 1951-01-01, +18 min). The gazetted instrument (likely an Administrator's notice under the Norfolk Island Act 1913, Commonwealth Gazette 1950/51) is STILL UNLOCATED; concrete lead: FRL historic Commonwealth Gazette PDFs via a live-browser pass.",
)

add_src(
    "src_mop79a_79896_jorftext_lead",
    "webastro.net forum thread citing decret 79-896 (JORF 19/10/1979 p.2623) with Legifrance text id JORFTEXT000000519351 -- lead for live-browser text recovery",
    "https://www.webastro.net/forums/topic/141637-incroyable-mais-vrai-la-france-n%E2%80%99a-plus-d%E2%80%99heure-l%C3%A9gale-depuis-1978-%E2%80%A6/",
    "lead-only (forum citation of the decree's Legifrance text id; not a text source)",
    "webastro.net forum",
    "Mop-up-79 (t10b-21): Legifrance text id JORFTEXT000000519351 for decret 79-896 -- lead for a live-browser text-recovery pass. Both decrets' articles are already certain in the registry (78-855 Art.3 via mop-57's JORF-scan read; 79-896 Art.4 via mop-12C's JONC republication); 79-896 confirms the +11 base with NO offset change, so no noumea-nc rows were needed. Automated re-fetch still blocked (Legifrance 403, mobi-juridoc timeout).",
)

add_src(
    "src_mop79b_vanuatu_sta_amend_1991",
    "Summer Time (Amendment) Act No. 6 of 1991, Republic of Vanuatu (PacLII, assent 23/10/91, commenced 11/11/91)",
    "http://www.paclii.org/vu/legis/num_act/sta1991227/",
    "public-domain",
    "Republic of Vanuatu (via PacLII)",
    "Mop-up-79 (t10b-6) RESOLVED: Act text read VERBATIM on PacLII sessional legislation -- replaces Cap 157 s1(3) with 'midnight local time on the fourth Saturday in October ... [to] the fourth Saturday in January.' All three seed rows (1992-01-25T12:00Z, 1992-10-24T13:00Z, 1993-01-23T12:00Z) match exactly (fourth-Saturday dates re-verified). The pre-amendment Sept->Mar regime text was already read verbatim from Vanuatu Gazette Ext. No. 32 (29 Dec 1982) in T10b. Vanuatu statutes are edicts of government (public domain).",
)

add_src(
    "src_mop79b_odsas_nhb_jointregs_tome1",
    "ODSAS transcription of Reglementation Conjointe des Nouvelles-Hebrides, Tome 1 (1976-79) -- full text not text-fetchable from this environment; lead only for future sweep",
    "https://www.odsas.net/object/197679",
    "lead-only",
    "ODSAS",
    "Mop-up-79 (t10b-5): NEW LEAD for the Vanuatu 1975-82 gap -- the exact book a 1976-79 joint regulation would appear in; only an 84-line preview is text-fetchable from this environment. Direct gazette inspection STILL BLOCKED: PacLII VUNHGovGaz 1975-80 and VUGovGaz 1981-82 returned HTTP 403 on every path variant. French-side Condominium journal route still uninspected. Verdict stays probable-by-absence.",
)

add_src(
    "src_mop79c_bnggg_biblio",
    "Journal de la Societe des Oceanistes bibliography citing BNG Government Gazette 1894-95 issues (existence only, not full text)",
    "https://www.cairn.info/revue-journal-de-la-societe-des-oceanistes-2020-1-page-63.htm",
    "lead-only",
    "Journal de la Societe des Oceanistes (via Cairn.info)",
    "Mop-up-79 (t10b-9): bibliography cites BNG Government Gazette 1894-95 issues (bnggg 1894a-c, 1895a-b -- existence only). Bookseller inventory of BNG Ordinances 1888-1894 shows no time ordinance; Google Books holds only the 1906 Gazette volume. Supports the honest-negative: no BNG-side 1894/95 standard-time instrument.",
)

add_src(
    "src_mop79c_nla_bngar_189495",
    "NLA: Annual report on British New Guinea 1894/95 (nla.obj-82675399, digitized but access-blocked from this environment)",
    "https://nla.gov.au/nla.obj-82675399",
    "lead-only",
    "National Library of Australia",
    "Mop-up-79 (t10b-9): NLA-digitized 1894/95 BNG Annual Report is access-blocked from this environment (Anubis wall) -- unchecked route for any time-adoption mention.",
)

add_src(
    "src_mop79c_abg_legislation",
    "ABG Legislation index -- Acts Passed 2014: No. 8, Bougainville Standard Time Act (government legislative record)",
    "https://abg.gov.pg/index.php/acts-laws",
    "public-domain",
    "Autonomous Bougainville Government",
    "Mop-up-79 (t10b-12): instrument IDENTIFIED -- Bougainville Standard Time Act 2014 (Act No. 8 of 2014), listed on the ABG legislation index. Linked PDF is scanned with no text layer; operative clauses not yet extracted (live-browser follow-up banked). The Pacific/Bougainville 2014-12-27T16:00Z seed row was NOT re-sourced this run: the index verifies instrument existence but not the operative instant (seed stays certain on press/tzdata).",
)

add_src(
    "src_mop79c_timeanddate_bougainville",
    "timeanddate: Bougainville time change 28 Dec 2014 (press-fact corroboration of instant; commercial site, not data)",
    "https://www.timeanddate.com/news/time/papua-new-guinea-bougainville-time-zone.html",
    "lead-only",
    "timeanddate.com",
    "Mop-up-79 (t10b-12): commercial-site corroboration of the 28 Dec 2014 Bougainville change instant; never data.",
)

add_src(
    "src_mop79c_paclii_png_consol",
    "PacLII PNG Consolidated Legislation index (351 documents; searched for Standard Time / Time Act -- negative result)",
    "http://www.paclii.org/pg/legis/consol_act/",
    "lead-only",
    "PacLII",
    "Mop-up-79 (t10b-14): documented negative -- the PacLII PNG Consolidated Legislation index (351 docs, updated Jan 2026) contains NO time statute (unlike Nauru/Cook Islands, which do have Time Acts on PacLII). PNG Constitution has no time provision; PNG Independence Act 1975 (Cth No.98) silent. PNG's +10:00 continues by inherited practice; the ONLY PNG time instrument in existence is the subnational 2014 Bougainville Act.",
)

print('sources: %d -> %d (+%d)' % (s_before, len(reg), len(reg) - s_before))


def row(at, b, a, abb, aba, kind, src, cert, note):
    return {"at_utc": at, "offset_before_s": b, "offset_after_s": a,
            "abbr_before": abb, "abbr_after": aba, "kind": kind,
            "source": src, "certainty": cert, "note": note}


def merged_chain_ok(zones, city):
    merged = {r["at_utc"]: r for r in zones[city["default_zone"]]["transitions"]}
    for r in city["overrides"]:
        merged[r["at_utc"]] = r
    seq = [merged[k] for k in sorted(merged)]
    prev = None
    for r in seq:
        if r["offset_before_s"] is not None and prev is not None:
            if r["offset_before_s"] != prev:
                return False, (r["at_utc"], r["offset_before_s"], prev)
        prev = r["offset_after_s"]
    return True, None


SRC_VU91 = "src_mop79b_vanuatu_sta_amend_1991"
SRC_BNG = "src_mop79c_bnggg_biblio"
SRC_NI = "src_mop79a_norfolk_2015_es"
SRC_QLD = "src_au_qld_std_time_act_1894"
T1894 = "1894-12-31T14:11:28Z"

# --- 1. NEW CITY: norfolk-island-au ---
assert "norfolk-island-au" not in cities, "norfolk key already exists"
cities["norfolk-island-au"] = {
    "name": "Kingston (Norfolk Island)",
    "country": "Australia",
    "admin1": "Norfolk Island",
    "lat": -29.033,
    "lon": 167.95,
    "geonames_id": None,
    "default_zone": "Pacific/Norfolk",
    "overrides": [
        row("1950-12-31T12:48:00Z", 40320, 41400, "+1112", "+1130",
            "standard", SRC_NI, "estimated",
            "[Mop-up-79 (t10b-19), 2026-10-23] Norfolk Island +11:12 -> +11:30 "
            "(clocks forward 18 min). The +11:30 ENDPOINT is official: the "
            "Explanatory Statement to the Norfolk Island Standard Time Ordinance "
            "2015 (F2015L01483) states the pre-2015 standard was UTC+11.5 and "
            "names the 1974 Standard Time and Daylight Saving Act (NI) as 'the "
            "previous time setting enactment', bracketing the 1951 instrument as "
            "an earlier Administrator-level notice. The 1951-01-01 DATE and "
            "18-minute jump are LEAD-ONLY (three independent compilations agree: "
            "1951, +18 min -- timeanddate.com citing the Norfolk Island Museum + "
            "BOM station record, timezones.de, tzdata) -- the gazetted instrument "
            "(likely an Administrator's notice under the Norfolk Island Act 1913, "
            "Commonwealth Gazette 1950/51) is STILL UNLOCATED; lead: FRL historic "
            "Commonwealth Gazette PDFs via a live-browser pass. Instant modeled at "
            "local midnight 1951-01-01 (+11:12 = 1950-12-31T12:48Z). ESTIMATED: "
            "date and clock-face instant are lead-derived, not primary-verified "
            "(certainty downgraded from the pass's probable by the merging run). "
            "The year is corrected from the bank's earlier '1950' shorthand. "
            "Restates the seed row at the identical instant (seed: kind=decree, "
            "probable -- no decree instrument has been found, so the kind is the "
            "honest 'standard'). Item t10b-19 stays OPEN. Findings: "
            "hidden_files/mop79-A-findings.json.")
    ]
}
print("added norfolk-island-au (+1 city)")

# --- 2. port-vila-vu: 3 provenance restatements (seed-identical values) ---
pv = cities["port-vila-vu"]
assert pv["default_zone"] == "Pacific/Efate"
assert len(pv["overrides"]) == 0
pv["overrides"] = [
    row("1992-01-25T12:00:00Z", 43200, 39600, "+12", "+11", "standard",
        SRC_VU91, "certain",
        "[Mop-up-79 (t10b-6), 2026-10-23] Restates the seed row at the identical "
        "instant with PRIMARY-SOURCE provenance (was src_iana_2026e): Summer Time "
        "(Amendment) Act No. 6 of 1991 (Republic of Vanuatu, assent 23/10/91, "
        "commenced 11/11/91) read VERBATIM on PacLII (src_mop79b_vanuatu_sta_amend_1991) "
        "-- replaces Cap 157 s1(3) with 'midnight local time on the fourth Saturday "
        "in October ... [to] the fourth Saturday in January'. Instant re-verified: "
        "fourth Saturday of Jan 1992 = Jan 25; midnight end-of-Saturday local "
        "(00:00 Sun Jan 26, +12) = Jan 25 12:00Z. The pre-amendment Sept->Mar "
        "regime text was already read verbatim from Vanuatu Gazette Ext. No. 32 "
        "(29 Dec 1982) in T10b. Findings: hidden_files/mop79-B-findings.json."),
    row("1992-10-24T13:00:00Z", 39600, 43200, "+11", "+12", "dst",
        SRC_VU91, "certain",
        "[Mop-up-79 (t10b-6), 2026-10-23] Restates the seed row at the identical "
        "instant with primary-source provenance (was src_iana_2026e): per Act No. 6 "
        "of 1991. Fourth Saturday of Oct 1992 = Oct 24; 00:00 Sun Oct 25 (+11) = "
        "Oct 24 13:00Z. Findings: hidden_files/mop79-B-findings.json."),
    row("1993-01-23T12:00:00Z", 43200, 39600, "+12", "+11", "standard",
        SRC_VU91, "certain",
        "[Mop-up-79 (t10b-6), 2026-10-23] Restates the seed row at the identical "
        "instant with primary-source provenance (was src_iana_2026e): per Act No. 6 "
        "of 1991. Fourth Saturday of Jan 1993 = Jan 23; 00:00 Sun Jan 24 (+12) = "
        "Jan 23 12:00Z. Last transition under the amended regime. Findings: "
        "hidden_files/mop79-B-findings.json."),
]
print("port-vila-vu: 3 provenance restatements")

# --- 3. PNG 1895 honest negative on all four inheriting cities ---
BNG_NOTE_PM = ("[Mop-up-79 (t10b-9), 2026-10-23] HONEST NEGATIVE after two full "
    "research passes (mop27-A 2026-10-17 + mop79 2026-10-23): NO British New "
    "Guinea-side 1894/95 standard-time instrument was located. BNG Ordinances "
    "lists 1888-1894 show no time ordinance; the BNG Government Gazette 1894-95 "
    "volumes exist only in print (French journal bibliography cites issues "
    "1894a-c, 1895a-b; src_mop79c_bnggg_biblio); Google Books holds only the 1906 "
    "volume; the NLA-digitized 1894/95 Annual Report is access-blocked "
    "(src_mop79c_nla_bngar_189495). Conclusion: +10:00 arrived BY PRACTICE -- "
    "administrative/shipping/telegraph alignment with Queensland, whose Standard "
    "Time Act 1894 commenced 1 Jan 1895 (PD, src_au_qld_std_time_act_1894). The "
    "seed's midnight instant is conventional and retained; the before-offset/abbr "
    "follow this city's 1879 LMT row (+9:48:40 LMT), NOT the seed's PMMT 9:48:32 "
    "fiction. Kind corrected seed-decree -> standard (no decree exists). CHAIN "
    "REPAIR: this also fixes the 8-second discontinuity the committed tree had at "
    "this instant. Findings: hidden_files/mop79-C-findings.json.")

BNG_NOTE_RB = ("[Mop-up-79 (t10b-9), 2026-10-23] Same honest negative as "
    "port-moresby-pg: no BNG-side 1894/95 standard-time instrument located after "
    "two passes; +10:00 arrived by practice aligned with Queensland's 1 Jan 1895 "
    "commencement (src_au_qld_std_time_act_1894). The seed's midnight instant is "
    "conventional and retained; the before-offset/abbr follow this city's 1879 "
    "LMT row (PMMT 9:48:32). Kind corrected seed-decree -> standard (no decree "
    "exists). Findings: hidden_files/mop79-C-findings.json.")

BNG_NOTE_AR = ("[Mop-up-79 (t10b-9), 2026-10-23] Same honest negative as "
    "port-moresby-pg, extended to the Bougainville side: no 1894/95 standard-time "
    "instrument located (two passes); +10:00 arrived by practice aligned with "
    "Queensland's 1 Jan 1895 commencement (src_au_qld_std_time_act_1894). Restates "
    "the seed row at the identical instant with this city's Arawa-meridian LMT "
    "before-state (+10:22:16). CHAIN REPAIR: the committed tree had an 8-second "
    "discontinuity here (seed presumed PMMT 9:48:32 before, which this city's "
    "1879 row had already cancelled as nonsensical for Bougainville). Kind "
    "corrected seed-decree -> standard (no decree exists). Findings: "
    "hidden_files/mop79-C-findings.json.")

BNG_NOTE_BU = ("[Mop-up-79 (t10b-9), 2026-10-23] Same honest negative as "
    "port-moresby-pg, extended to the German New Guinea side: no 1894/95 "
    "standard-time instrument located (two passes); +10:00 arrived by practice "
    "aligned with Queensland's 1 Jan 1895 commencement (src_au_qld_std_time_act_1894). "
    "Instant/offsets/abbrs unchanged from the seed (this city's T11 LMT row "
    "already carries the PMMT before-state, so the chain was already continuous); "
    "kind corrected seed-decree -> standard (no decree exists). Findings: "
    "hidden_files/mop79-C-findings.json.")

plan = {
    "port-moresby-pg": (35320, "LMT", BNG_NOTE_PM),
    "rabaul-pg": (35312, "PMMT", BNG_NOTE_RB),
    "arawa-pg": (37336, "LMT", BNG_NOTE_AR),
    "buka-pg": (35312, "PMMT", BNG_NOTE_BU),
}
for key, (before, abbr_b, note) in plan.items():
    e = cities[key]
    assert not any(r["at_utc"] == T1894 for r in e["overrides"]), \
        "1894 row already present on %s" % key
    e["overrides"].append(
        row(T1894, before, 36000, abbr_b, "+10", "standard",
            SRC_BNG, "probable", note))
    e["overrides"].sort(key=lambda r: r["at_utc"])
    ats = [r["at_utc"] for r in e["overrides"]]
    assert len(ats) == len(set(ats)), "duplicate at_utc on %s" % key
    assert ats == sorted(ats), "not sorted on %s" % key
    ok, info = merged_chain_ok(zones, e)
    assert ok, "merged chain break on %s: %r" % (key, info)
    print(key, "1894 restatement added, merged-chain OK")

# --- checks ---
ok, info = merged_chain_ok(zones, cities["norfolk-island-au"])
assert ok, "merged chain break on norfolk-island-au: %r" % (info,)
ok, info = merged_chain_ok(zones, cities["port-vila-vu"])
assert ok, "merged chain break on port-vila-vu: %r" % (info,)
print("norfolk-island-au, port-vila-vu merged-chain OK")

assert len(cities) == n_before + 1, \
    "CITY COUNT WRONG: %d -> %d (expected +1)" % (n_before, len(cities))
json.dump(cities, open(cities_p, 'w'), indent=1, ensure_ascii=False)
json.dump(reg, open(reg_p, 'w'), indent=1, ensure_ascii=False)
print('cities=%d (+1), sources=%d (+%d)' % (len(cities), len(reg), len(reg) - s_before))

sys.path.insert(0, os.path.join(DB, 'tools'))
from compile_tzdata import regenerate_attributions
regenerate_attributions(DB)
print('ATTRIBUTIONS.md regenerated')
