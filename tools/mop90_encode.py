"""Mop-up-90 encoder (2026-10-25): Palestine 1940-46 Summer Time Orders hour clause.

Bank item: m5-palestine-1940-46-hour-clause. Text pass (mop90-A) verified the
Colonial Office template form from a readable primary (Cyprus Gazette Summer
Time Orders 1942/1943); live-browser PINPOINT pass (mop90-B) verified the
Palestine orders' own Schedule wording from OCR snippets of the Israel State
Archives Palestine Gazette collection (collection 7ded851a300df5a6).

RESULT: the seed's 1940-46 Asia/Jerusalem (and Asia/Hebron, Asia/Gaza)
instants STAND UNCHANGED -- no corrections. The 12 seed transitions are
restated here, seed-identical in instant and offsets, at certainty probable,
with primary-source provenance (was src_iana_2026e), on 4 cities:
jerusalem-il, haifa-il (Asia/Jerusalem, IST/IDT), hebron-ps (Asia/Hebron),
gaza-ps (Asia/Gaza) -- the latter two carry the seed's own EEST/EEST abbrs.

Evidence limits, stated in every row note: verification rests on PINPOINT OCR
search snippets, NOT on rendered page images (the one document view opened
directly rendered blank); gazette/supplement/printed-page numbers were not
independently confirmed from snippets (except index consistency for 19/1944
p.249 and 14/1946 p.596); no Made-at-Jerusalem lines or signatories captured.
196/1940 is the weakest link: its captured operative clause does NOT include
the '(Greenwich Mean Time)' qualifier -- its GMT reading follows the series
convention and is inferred. 19/1944's full Schedule sentence was not captured
in one snippet (start verified, end via main-issues description). Hence
probable, never certain.

Date-boundary reading (all rows): 'midnight (Greenwich Mean Time) on [date]'
is read as the END of that day = 00:00Z on the following day = the seed's
24:00u instant. Corroborated by the gazette indexes themselves, which list
the EFFECTIVE dates as the following day (1 Apr 1944; 16 Apr 1945; 16 Apr 1946).

Findings: hidden_files/mop90-A-findings.json, mop90-summary.json,
mop90-B-browser.json.
"""
import json, os, sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, 'data/cities.json')
reg_p = os.path.join(DB, 'sources/registry.json')
zones_p = os.path.join(DB, 'data/zones.json')

cities = json.load(open(cities_p))
reg = json.load(open(reg_p))
zones = json.load(open(zones_p))
n_before = len(cities)
n_reg_before = len(reg)
assert n_before == 809, n_before
assert n_reg_before == 1477, n_reg_before

# ---------- 1. registry: new PINPOINT-route source ----------
new_source = {
  "id": "src_mop90_pinpoint_palestine_gazette",
  "title": "Google Pinpoint mirror of the Israel State Archives Palestine Gazette digital collection (1921-1948), collection 7ded851a300df5a6 (994 documents, OCR-searchable)",
  "url": "https://journaliststudio.google.com/pinpoint/",
  "license": "public-domain",
  "attribution": "Palestine Gazette, Government of Palestine (expired Crown copyright); digitization by the Israel State Archives; OCR search via Google Pinpoint (Journalist Studio).",
  "note": ("Mop-up-90 (m5-palestine-1940-46-hour-clause), 2026-10-25. Live-browser "
    "PINPOINT pass, signed-out, no account: Schedule wording verified from "
    "Pinpoint OCR search snippets for Orders 73/1940, 208/1940, 21/1943, "
    "20/1945, 14/1946 (full sentences), 19/1944 (Schedule start + main-issues "
    "period description), 86/1942 (amended Schedule of Order 116/1941), and "
    "196/1940 (direct operative clause, GMT qualifier NOT captured). LIMIT: "
    "the one document view opened directly did not render a page image or OCR "
    "text (blank white area, no error, no login wall); verification rests on "
    "OCR snippets, not rendered pages. Gazette/supplement/printed-page numbers "
    "not independently confirmed from snippets (except index consistency for "
    "19/1944 p.249 and 14/1946 p.596); no Made-at-Jerusalem lines or signatories "
    "captured. Collection reached via Pinpoint's own collection search with id "
    "7ded851a300df5a6 -- no collection URL is asserted here because Pinpoint "
    "collection URLs are not search-indexed. See hidden_files/mop90-B-browser.json.")
}
assert new_source["id"] not in reg
reg[new_source["id"]] = new_source

# ---------- 2. registry: addendum to the ISA collection entry ----------
isa = reg["src_isa_palestine_gazette"]
isa["note"] += (" [Mop-up-90 addendum, 2026-10-25] Hour-clause question RESOLVED "
  "via this collection's Pinpoint mirror (src_mop90_pinpoint_palestine_gazette): "
  "the 1940-46 orders use the 'midnight (Greenwich Mean Time)' Schedule form, "
  "so the seed's 00:00Z instants stand unchanged (midnight GMT at the end of "
  "the named day = the seed's 24:00u instant); the local-midnight readings "
  "(22:00Z/21:00Z) are excluded for the Schedule-form orders. 196/1940 remains "
  "the weakest link (GMT qualifier not captured for that order). Evidence is "
  "Pinpoint OCR snippets, not rendered page images; see the per-row notes.")

# ---------- 3. restatement rows ----------
CAVEAT = (" Evidence: Google Pinpoint OCR snippets of the ISA Palestine Gazette "
  "collection (7ded851a300df5a6), live-browser pass 2026-10-25, signed-out. "
  "The document view opened directly did not render a page image or OCR text, "
  "so this rests on OCR snippets, not rendered pages; gazette/supplement/page "
  "numbers not independently confirmed from snippets; no Made-at-Jerusalem "
  "line or signatory captured. Certainty probable, not certain. "
  "'Midnight (Greenwich Mean Time) on [date]' is read as the end of that day "
  "= 00:00Z on the following day = the seed's 24:00u instant (gazette indexes "
  "list effective dates as the following day: 1 Apr 1944, 16 Apr 1945, "
  "16 Apr 1946). Findings: hidden_files/mop90-B-browser.json.")

# (at_utc, kind, order, schedule/operative text, extra note)
TRANSITIONS = [
  ("1940-06-01T00:00:00Z", "dst", "73/1940",
   "SCHEDULE: 'From midnight (Greenwich Mean Time) on the 31st May, 1940, to midnight (Greenwich Mean Time) on the 30th September, 1940.'", ""),
  ("1940-10-01T00:00:00Z", "standard", "73/1940",
   "SCHEDULE: 'From midnight (Greenwich Mean Time) on the 31st May, 1940, to midnight (Greenwich Mean Time) on the 30th September, 1940.'", ""),
  ("1940-11-17T00:00:00Z", "dst", "196/1940",
   "Operative clause (direct form, no Schedule captured): 'ordering that from Midnight on 16th November, 1940, to Midnight on 31st December, 1940, the Time for Legal and General Purposes shall be Three Hours in Advance of Greenwich Mean Time.'",
   " CAVEAT FOR THIS ORDER: the captured clause does NOT include the '(Greenwich Mean Time)' qualifier after 'Midnight'; the GMT reading follows the series convention and is inferred, not snippet-verified."),
  ("1942-11-01T00:00:00Z", "standard", "86/1942 (amending 116/1941)",
   "Amended Schedule of Order 116/1941: 'From midnight (Greenwich Mean Time) on the 31st December, 1941 to midnight (Greenwich Mean Time) on the 31st October, 1942.' Order 86/1942 substitutes 31 Oct 1942 for the original 31 Dec 1942 end; it has no Schedule of its own.", ""),
  ("1943-04-01T00:00:00Z", "dst", "21/1943",
   "SCHEDULE: 'From midnight (Greenwich Mean Time) on the 31st March, 1943, to midnight (Greenwich Mean Time) on the 31st October, 1943.'", ""),
  ("1943-11-01T00:00:00Z", "standard", "21/1943",
   "SCHEDULE: 'From midnight (Greenwich Mean Time) on the 31st March, 1943, to midnight (Greenwich Mean Time) on the 31st October, 1943.'", ""),
  ("1944-04-01T00:00:00Z", "dst", "19/1944",
   "SCHEDULE start: 'SCHEDULE. From midnight (Greenwich Mean Time) on the 31st March, 1944, to midnight (Greenwich Mean Time) on the' (snippet truncated here); end confirmed by the main-issues description (Period 31st March, 1944-31st October, 1944). Index entry '1st April, 1944' is the effective date after the Schedule's midnight start; index p.249 consistent with the assignment citation.",
   " Full Schedule sentence NOT captured in one snippet."),
  ("1944-11-01T00:00:00Z", "standard", "19/1944",
   "SCHEDULE start: 'SCHEDULE. From midnight (Greenwich Mean Time) on the 31st March, 1944, to midnight (Greenwich Mean Time) on the' (snippet truncated here); end confirmed by the main-issues description (Period 31st March, 1944-31st October, 1944).",
   " Full Schedule sentence NOT captured in one snippet."),
  ("1945-04-16T00:00:00Z", "dst", "20/1945",
   "SCHEDULE: 'From midnight (Greenwich Mean Time) on the 15th April, 1945, to midnight (Greenwich Mean Time) on the 31st October, 1945.' Index entry '16.4.45' is the effective date after the Schedule's midnight start.", ""),
  ("1945-11-01T00:00:00Z", "standard", "20/1945",
   "SCHEDULE: 'From midnight (Greenwich Mean Time) on the 15th April, 1945, to midnight (Greenwich Mean Time) on the 31st October, 1945.'", ""),
  ("1946-04-16T00:00:00Z", "dst", "14/1946",
   "SCHEDULE: 'From midnight (Greenwich Mean Time) on the 15th April, 1946, to midnight (Greenwich Mean Time) on the 31st October, 1946.' Index entry '15.4.46-31.10.46 determined Page 901 596' consistent with the assignment p.596.", ""),
  ("1946-11-01T00:00:00Z", "standard", "14/1946",
   "SCHEDULE: 'From midnight (Greenwich Mean Time) on the 15th April, 1946, to midnight (Greenwich Mean Time) on the 31st October, 1946.'", ""),
]

# zone -> (cities, abbr_before/after pairs per transition are seed-derived)
CITY_ZONES = {
  "Asia/Jerusalem": ["jerusalem-il", "haifa-il"],
  "Asia/Hebron": ["hebron-ps"],
  "Asia/Gaza": ["gaza-ps"],
}

def seed_row(zone, at_utc):
    for t in zones[zone]["transitions"]:
        if t["at_utc"] == at_utc:
            return t
    raise AssertionError("seed row missing " + zone + " " + at_utc)

n_rows = 0
for zone, city_keys in CITY_ZONES.items():
    for city_key in city_keys:
        e = cities[city_key]
        assert e["default_zone"] == zone, city_key
        have = {r["at_utc"] for r in e["overrides"]}
        for at_utc, kind, order, sched, extra in TRANSITIONS:
            assert at_utc not in have, "dup instant " + city_key + " " + at_utc
            s = seed_row(zone, at_utc)
            note = ("[Mop-up-90 (m5-palestine-1940-46-hour-clause), 2026-10-25] "
              "Restates the seed row at the identical instant with PRIMARY-SOURCE "
              "provenance (was src_iana_2026e): Summer Time Order %s under the Time "
              "Determination Ordinance, 1940 (High Commissioner, s.2). %s "
              "Common scope clause: 'in the period specified in the Schedule hereto "
              "the time for legal and general purposes in Palestine shall be three "
              "hours in advance of Greenwich Mean Time.'%s%s"
              % (order, sched, extra, CAVEAT))
            e["overrides"].append({
              "at_utc": at_utc,
              "offset_before_s": s["offset_before_s"],
              "offset_after_s": s["offset_after_s"],
              "abbr_before": s["abbr_before"],
              "abbr_after": s["abbr_after"],
              "kind": kind,
              "source": "src_mop90_pinpoint_palestine_gazette",
              "certainty": "probable",
              "note": note,
            })
            n_rows += 1
        e["overrides"].sort(key=lambda r: r["at_utc"])
        ats = [r["at_utc"] for r in e["overrides"]]
        assert ats == sorted(ats) and len(set(ats)) == len(ats), "chain " + city_key

# ---------- 4. merged-chain check per touched city (seed minus overridden + overrides) ----------
for zone, city_keys in CITY_ZONES.items():
    seed_rows = zones[zone]["transitions"]
    for city_key in city_keys:
        ovs = cities[city_key]["overrides"]
        ov_instants = {r["at_utc"] for r in ovs}
        merged = sorted([r for r in seed_rows if r["at_utc"] not in ov_instants] + ovs,
                        key=lambda r: r["at_utc"])
        off = None
        for r in merged:
            if r["at_utc"] == "-9999-01-01T00:00:00Z":
                off = r["offset_after_s"]
                continue
            assert r["offset_before_s"] == off, (
                "merged chain break %s at %s: %s != %s" % (city_key, r["at_utc"], r["offset_before_s"], off))
            off = r["offset_after_s"]
        print("merged chain OK:", city_key)

assert len(cities) == n_before, "city count changed!"
assert len(reg) == n_reg_before + 1, "registry count wrong"
print("rows added:", n_rows)
print("cities:", len(cities), "sources:", len(reg))

json.dump(cities, open(cities_p, "w"), indent=1, ensure_ascii=False)
json.dump(reg, open(reg_p, "w"), indent=1, ensure_ascii=False)
print("wrote cities.json + registry.json")

sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
print("OK")
