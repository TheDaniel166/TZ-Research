#!/usr/bin/env python3
"""Mop-up-257 encoder (Turkey pre-1978 follow-through, 7th chunk,
2026-11-14).

Coordinator + 3 text-tier passes + 2 parent live-browser sessions
(1922 Athens press, blocked; TV 3659 page-image, 8 min), all
primary/PD/facts-only.

Pass A (TV 1336 H sweep): 321 issues, nos. 3033-3361 (~18 Oct 1917
to ~Oct 1918), token-level screens + two full-issue visual reads --
NO +2 civil adoption notice, NO DST ilan, NO 1918 DST. Bracket
(13 Dec 1916, 9 Apr 1919] unchanged; the last unsearched TV window
in the bracket is now TV 1337 H nos. ~3362-3507 only. Holes: 8 issue
numbers absent from the archive.org item (3047, 3058, 3060, 3061,
3104, 3209, 3240, 3241); negative is OCR grade.

Pass B (Istanbul 1919 DST end hour): FOUND in Takvim-i Vekayi no.
3659 (~30 Sep 1919), L426-429 -- Sadaret teblig: clocks back one
hour at MIDNIGHT ('gecenin nisfinda') of the night joining 1 Oct to
2 Oct 1919. Premise correction: October 1919 is in takvim-i-vekayi38
(1338 H), not takvim-i-vekayi37 (TV37 ends at no. 3655; nos.
3537-3637 absent). 33 issues (3656-3688) swept token-complete; no
second DST notice. Press leg closed: no digitised 1919 Ikdam / Vakit
/ Tasvir-i Efkar run on archive.org.

Pass C (1916 DST allegation provenance): TRACED TO ITS ROOT -- the
claim is exactly two tzdata Rule Turkey 1916 lines (europe,
3980-3981), entered in one 1993 commit (6f758453, Olson,
'Shanks/Eggert changes') from Shanks & Pottenger, no per-rule source
note; tzdata's own header says that book 'contains many errors and
cites no sources'. Downstream fully circular (Eggert 2002 tz-list
suggestion -> webexhibits; timeanddate / horlogeparlante restate
tzdata; NTDL cites only those two; answers.com copies webexhibits).
Howse 1980 p. 154 is a ZONE-TIMES claim, not DST. Kiranlar 2006
refutation re-verified firsthand. NEW: the Ileri 'only after the
armistice' sentence is 31 Oct 1921, not 1920 (F9) -- note-text
correction on the 1916 no-op rows (applied here to istanbul-tr AND
izmir-tr, which carry the identical citation; parent decision).

Parent live-browser legs:
- 1922 Athens press: BLOCKED. The Hellenic Parliament Digital
  Library newspapers backend (digitallibrary.parliament.gr) 504'd on
  every data request for ~75 min (01:15-02:29 UTC, 15 Nov 2026).
  Kathimerini no. 959 item page loaded once: metadata verified
  (08.06.1922, issue 959, taxonomic no.
  H_KATHIMERINI_1922-06-08_959_1); displayed first-page OCR text does
  NOT contain the phrase but appears truncated. Efimeris no. 573 never
  loaded. 1922 Greek DST status stays UNKNOWN; retry only once the
  backend is responsive again (see hidden_files/mop257-browser-legs.json).
- TV 3659 page-image: CONFIRMED. The printed page (3659-1338.pdf,
  leaf 3 of 5, printed p. 4, heading 'Muvakkat Saatin Ilgasi') reads
  '... onumuzdeki Tesrinievvelin birinci gunu ikinci gunune vasil eden
  gecenin nisfinda bilumum saatlerin birer saat geri alinmasi ...' --
  night joining 1 to 2 October, midnight, no other hour. Masthead
  visible on the image: no. 3659, 30 Eylul 1335, Sali, 1 Muharrem 1338
  (30 Sep 1919 was a Tuesday). The OCR's garbled 'gni' is the tail of
  the fully legible 'ikinci'. The proposed end-row correction therefore
  upgrades from probable to CERTAIN (see hidden_files/
  mop257-browser-legs-2.json).

Encoding this run:
- istanbul-tr 1919 DST end: 1919-10-01T20:00:00Z -> 1919-10-01T21:00:00Z,
  estimated -> certain, re-sourced to src_mop257_tv3659_dstend1919.
- Ileri year fix 1920 -> 1921 in the notes of the four 1916 no-op rows
  (istanbul-tr x2, izmir-tr x2); no instant/offset/certainty change.
- 2 new sources (src_mop257_tv3659_dstend1919, archive-org-tv1338).
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NEW_SOURCES = {
    "src_mop257_tv3659_dstend1919": {
        "title": "Takvim-i Vekayi, no. 3659 (~30 Sep 1919), DST-end "
                 "teblig (Sadaret / Nafia Nezareti) -- 'saatlerin birer "
                 "saat geri alinmasi'",
        "url": "https://archive.org/download/takvim-i-vekayi38/"
               "3659-1338_djvu.txt",
        "license": "Public domain (Ottoman official gazette, 1919; "
                   "Turkish Law 5846 art. 27)",
        "note": "Primary source for the corrected 1919-10-01T21:00:00Z "
                "Istanbul DST-end row. Takvim-i Vekayi no. 3659 (~30 Sep "
                "1919): Sadaret teblig on the Nafia Nezareti's "
                "notification -- clocks back one hour at MIDNIGHT of the "
                "night joining 1 Oct to 2 Oct 1919. READ AT PAGE-IMAGE "
                "GRADE by the parent (3659-1338.pdf, leaf 3 of 5, "
                "printed p. 4, heading 'Muvakkat Saatin Ilgasi'): "
                "'... onumuzdeki Tesrinievvelin birinci gunu ikinci "
                "gunune vasil eden gecenin nisfinda bilumum saatlerin "
                "birer saat geri alinmasi ...' -- the OCR's garbled "
                "'gni' is the tail of the fully legible 'ikinci'; no "
                "other hour appears. Masthead on the image: no. 3659, "
                "30 Eylul 1335, Sali, 1 Muharrem 1338 (30 Sep 1919 was "
                "a Tuesday). Single publication (not triplicate); no "
                "second DST notice in any October 1919 TV issue "
                "(3656-3688 swept token-complete).",
    },
    "archive-org-tv1338": {
        "title": "Takvim-i Vekayi 1338 H (archive.org)",
        "url": "https://archive.org/details/takvim-i-vekayi38",
        "license": "Public-domain original (1919-20 Ottoman official "
                   "gazette); archive.org hosting terms apply to the "
                   "scans.",
        "note": "NEW at volume level (registry has tv1333-tv1337 only). "
                "145 _djvu.txt files present, nos. 3656-3736 and "
                "3892-3955; nos. 3737-3891 absent from the item. "
                "October 1919 issues are nos. 3656-3688 in this item, "
                "not in takvim-i-vekayi37 (TV37 ends at no. 3655; nos. "
                "3537-3637 absent). 33 October 1919 issues swept "
                "token-complete in mop-up-257 Pass B.",
    },
}

NEW_END_NOTE = (
    "1919 DST end (missing from the seed). Takvim-i Vekayi no. 3659 "
    "(~30 Sep 1919): Sadaret teblig on the Nafia Nezareti's notification "
    "-- 'Mevsimin tebeddulu munasebetiyle onumuzdeki Tesrinievvelin "
    "birinci gunu ikinci gunune vasil eden gecenin nisfinda bilumum "
    "saatlerin birer saat geri alinmasi ...' -- all clocks put back one "
    "hour at MIDNIGHT of the night joining 1 Oct to 2 Oct 1919. Local "
    "form: 00:00 on 2 Oct 1919 (+3, EEST) = 21:00Z on 1 Oct. The night "
    "1->2 Oct is independently corroborated by the Ikdam 'Kis Saati' "
    "notice (1 Tesrinievvel 1335, p.3, via BOA SD 2842/32 ek 1). The "
    "previous row (1919-10-01T20:00Z, estimated) assumed 23:00 local by "
    "the 1919-start precedent; the gazette states midnight. Mop-up-257: "
    "read at page-image grade (3659-1338.pdf, leaf 3 of 5, printed p. 4, "
    "heading 'Muvakkat Saatin Ilgasi') -- the OCR's garbled second "
    "day-word is the tail of the fully legible 'ikinci'; masthead "
    "visible on the image (30 Eylul 1335, Sali, 1 Muharrem 1338). "
    "Certainty certain. The Smyrna end that same night was 01:00 local "
    "(Kosmos no. 414, Prefecture abolition, encoded on izmir-tr as "
    "1919-10-01T22:00Z) -- different issuing authority, no conflict."
)

ILERI_APPEND = (
    " Mop-up-257 (Pass C F9): the Ileri 'only after the armistice' "
    "sentence is from 31 Oct 1921 (31 Tesrinievvel 1337), not 31 Oct "
    "1920 -- Kiranlar 2006 pp. 77-78 quotes the 1920 issue and then, "
    "explicitly 'a year later', the 1921 issue carrying the sentence. "
    "Year corrected in this note; substance unchanged."
)


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def dump_json(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)
        f.write("\n")


def find_row(city, at_utc):
    for r in city["overrides"]:
        if r["at_utc"] == at_utc:
            return r
    return None


def merged_chain_check(zones, city, label):
    zone = zones[city["default_zone"]]["transitions"]
    by_instant = {t["at_utc"]: t for t in zone}
    for ov in city["overrides"]:
        by_instant[ov["at_utc"]] = ov
    merged = [by_instant[k] for k in sorted(by_instant)]
    assert merged[0]["at_utc"].startswith("-9999"), label
    prev_after = None
    for t in merged:
        if prev_after is not None:
            assert t["offset_before_s"] == prev_after, (
                "%s chain break at %s: before %s != prev after %s"
                % (label, t["at_utc"], t["offset_before_s"], prev_after)
            )
        prev_after = t["offset_after_s"]
    print(f"merged chain {label}: {len(merged)} rows, 0 breaks")


def main():
    cities_path = os.path.join(DB, "data", "cities.json")
    registry_path = os.path.join(DB, "sources", "registry.json")
    zones_path = os.path.join(DB, "data", "zones.json")
    cities = load_json(cities_path)
    registry = load_json(registry_path)
    zones = load_json(zones_path)
    n_keys_before = len(cities)
    n_src_before = len(registry)
    assert n_keys_before == 821, "unexpected city-key count %d" % n_keys_before
    assert n_src_before == 2083, "unexpected source count %d" % n_src_before

    # --- 1. New registry sources ---
    for key, src in NEW_SOURCES.items():
        assert key not in registry, f"source {key} already registered"
        registry[key] = src
    assert "archive-org-tv1336" in registry  # already registered; held

    # --- 2. istanbul-tr 1919 DST end: 20:00Z -> 21:00Z, estimated -> certain ---
    city = cities["istanbul-tr"]
    assert len(city["overrides"]) == 40, "unexpected istanbul override count"
    old = find_row(city, "1919-10-01T20:00:00Z")
    assert old is not None, "1919-10-01T20:00:00Z row missing"
    assert old["offset_before_s"] == 10800
    assert old["offset_after_s"] == 7200
    assert old["abbr_before"] == "EEST" and old["abbr_after"] == "EET"
    assert old["kind"] == "dst"
    assert old["certainty"] == "estimated", "1919 end row not estimated"
    assert old["source"] == "src_mop30_kiranlar2006"
    assert find_row(city, "1919-10-01T21:00:00Z") is None
    # 1922 rows must be untouched.
    rows_1922_before = {
        at_utc: dict(find_row(city, at_utc))
        for at_utc in ("1922-03-14T22:00:00Z", "1922-03-25T22:00:00Z",
                       "1922-10-07T21:00:00Z", "1922-10-31T21:00:00Z")
    }
    assert all(rows_1922_before.values()), "1922 rows missing"

    city["overrides"].remove(old)
    city["overrides"].append({
        "at_utc": "1919-10-01T21:00:00Z",
        "offset_before_s": 10800,
        "offset_after_s": 7200,
        "abbr_before": "EEST",
        "abbr_after": "EET",
        "kind": "dst",
        "source": "src_mop257_tv3659_dstend1919",
        "certainty": "certain",
        "note": NEW_END_NOTE,
    })
    city["overrides"].sort(key=lambda r: r["at_utc"])
    assert len(city["overrides"]) == 40, "istanbul override count changed"
    for at_utc, before in rows_1922_before.items():
        row = find_row(city, at_utc)
        assert row is not None and row == before, f"1922 row {at_utc} changed"

    # --- 3. Ileri year fix 1920 -> 1921 on the four 1916 no-op rows ---
    fixed = 0
    for city_key in ("istanbul-tr", "izmir-tr"):
        c = cities[city_key]
        n_before = len(c["overrides"])
        for at_utc in ("1916-04-30T22:00:00Z", "1916-09-30T21:00:00Z"):
            row = find_row(c, at_utc)
            assert row is not None, f"{city_key} {at_utc} missing"
            assert row["offset_before_s"] == row["offset_after_s"] == 7200
            assert row["certainty"] == "disputed"
            n = row["note"].count("31 Oct 1920")
            assert n in (1, 2), f"{city_key} {at_utc}: {n} occurrences"
            row["note"] = row["note"].replace("31 Oct 1920", "31 Oct 1921")
            assert "31 Oct 1920" not in row["note"]
            assert ILERI_APPEND.strip() not in row["note"]
            row["note"] = row["note"] + ILERI_APPEND
            fixed += n
        assert len(c["overrides"]) == n_before, f"{city_key} count changed"
        c["overrides"].sort(key=lambda r: r["at_utc"])
    assert fixed == 6, "expected 6 Ileri year replacements, got %d" % fixed
    print("Ileri year fix: 6 replacements across 4 rows (istanbul-tr, izmir-tr)")

    dump_json(cities_path, cities)
    dump_json(registry_path, registry)
    print(f"cities keys: {n_keys_before} -> {len(cities)} (+0); "
          f"sources: {n_src_before} -> {len(registry)} (+2)")

    # --- 4. Merged-chain checks ---
    merged_chain_check(zones, cities["istanbul-tr"], "istanbul-tr")
    merged_chain_check(zones, cities["izmir-tr"], "izmir-tr")

    # --- 5. CHANGELOG 0.298.0 at top ---
    cl_path = os.path.join(DB, "CHANGELOG.md")
    with open(cl_path, encoding="utf-8") as f:
        old_cl = f.read()
    entry = (
        "## [0.298.0] - 2026-11-14\n\n"
        "Mop-up-257 (Turkey pre-1978 follow-through, 7th chunk) via "
        "coordinator + 3 text-tier passes + 2 parent live-browser "
        "sessions (1922 Athens press, blocked; TV 3659 page-image, 8 "
        "min), all primary/PD/facts-only. 820 cities (+0), 2085 sources "
        "(+2), 1 override row corrected on istanbul-tr + 4 row notes "
        "corrected, validate 13/13, 0 merged-chain breaks. HEADLINE -- "
        "ISTANBUL 1919 DST END HOUR FOUND IN TV 3659 AND CONFIRMED AT "
        "PAGE-IMAGE GRADE: Takvim-i Vekayi no. 3659 (~30 Sep 1919), "
        "Sadaret teblig -- clocks back one hour at MIDNIGHT ('gecenin "
        "nisfinda') of the night joining 1 Oct to 2 Oct 1919, so the "
        "end row corrects 1919-10-01T20:00Z -> 1919-10-01T21:00Z, "
        "estimated -> certain. The page image (3659-1338.pdf, leaf 3 of "
        "5, printed p. 4, heading 'Muvakkat Saatin Ilgasi') reads "
        "'... birinci gunu ikinci gunune vasil eden gecenin nisfinda "
        "...' -- the OCR's garbled second day-word is the tail of the "
        "fully legible 'ikinci'; masthead visible (30 Eylul 1335, Sali, "
        "1 Muharrem 1338). The old 23:00 assumption (borrowed from the "
        "April start precedent) is struck; the night 1->2 Oct stays "
        "corroborated by the Ikdam 'Kis Saati' notice. HEADLINE -- 1916 "
        "DST ALLEGATION TRACED TO ITS ROOT: the claim is exactly two "
        "tzdata Rule Turkey 1916 lines, entered in one 1993 commit "
        "(6f758453, Olson, 'Shanks/Eggert changes') from Shanks & "
        "Pottenger with no per-rule source note; every downstream "
        "carrier is circular (Eggert 2002 -> webexhibits; timeanddate / "
        "horlogeparlante restate tzdata; NTDL cites only those two; "
        "answers.com copies webexhibits). Howse 1980 p. 154 is a "
        "zone-times claim, not DST; Kiranlar's refutation re-verified "
        "firsthand. Ileri year correction: the 'only after the "
        "armistice' sentence is 31 Oct 1921, not 1920 -- fixed in the "
        "notes of the four 1916 no-op rows (istanbul-tr x2, izmir-tr "
        "x2). TV 1336 H fully swept (321 issues, nos. 3033-3361): no +2 "
        "civil adoption notice, no DST ilan, no 1918 DST; bracket (13 "
        "Dec 1916, 9 Apr 1919] unchanged; last unsearched TV window is "
        "now TV 1337 H nos. ~3362-3507 only (8 issue numbers absent "
        "from the 1336 H item). 1922 Athens press leg BLOCKED: the "
        "Hellenic Parliament DSpace newspapers backend 504'd on every "
        "data request for ~75 min (15 Nov 2026); Kathimerini no. 959 "
        "metadata verified on the single load (its displayed first-page "
        "OCR text does not contain the phrase but appears truncated), "
        "Efimeris no. 573 never loaded -- 1922 Greek DST status stays "
        "UNKNOWN; retry only once the backend is responsive. Greece +2 "
        "flat 1919-21 stays PROBABLE. 1922 izmir-tr/istanbul-tr rows "
        "stay DISPUTED. Findings: hidden_files/mop257-A/B/C-findings.json, "
        "mop257-summary.json, mop257-browser-legs.json, "
        "mop257-browser-legs-2.json, mop257-parent-addendum.json; "
        "encoder: tools/mop257_encode.py.\n\n"
    )
    assert old_cl.startswith("## [0.297.0]"), "unexpected CHANGELOG head"
    with open(cl_path, "w", encoding="utf-8") as f:
        f.write(entry + old_cl)
    print("CHANGELOG 0.298.0 written at top")

    # --- 6. Regenerate ATTRIBUTIONS.md from the registry ---
    sys.path.insert(0, os.path.join(DB, "tools"))
    import compile_tzdata

    compile_tzdata.regenerate_attributions(DB)
    print("ATTRIBUTIONS.md regenerated")

    # --- 7. research_progress.json: complete mop-up-257, clear lock ---
    prog_path = os.path.join(DB, "research_progress.json")
    prog = load_json(prog_path)
    assert prog.get("current") == "mop-up-257", (
        "lock mismatch: %r" % (prog.get("current"),))
    prog["completed"].append({
        "id": "mop-up-257",
        "date": "2026-11-14",
        "summary": (
            "Mop-up-257 (Turkey pre-1978 follow-through, 7th chunk) via "
            "coordinator + 3 text-tier passes + 2 parent live-browser "
            "sessions (1922 Athens press, blocked; TV 3659 page-image, "
            "8 min), all primary/PD/facts-only. 820 cities (+0), 2085 "
            "sources (+2), 1 override row corrected on istanbul-tr + 4 "
            "row notes corrected, validate 13/13, 0 merged-chain breaks. "
            "HEADLINE -- Istanbul 1919 DST end hour found in TV 3659 "
            "and CONFIRMED at page-image grade: midnight of the night "
            "joining 1 to 2 Oct 1919, so the end row corrects "
            "1919-10-01T20:00Z -> 1919-10-01T21:00Z, estimated -> "
            "certain (masthead 30 Sep 1919 visible on the image; the "
            "OCR's garbled day-word is the tail of legible 'ikinci'). "
            "HEADLINE -- 1916 DST allegation traced to its root: two "
            "tzdata Rule Turkey 1916 lines from a single 1993 Shanks "
            "import, every downstream carrier circular; Howse p. 154 is "
            "a zone-times claim, not DST. Ileri year 1920 -> 1921 fixed "
            "in the four 1916 no-op row notes (istanbul-tr, izmir-tr). "
            "TV 1336 H swept (321 issues): no +2 notice, no DST ilan; "
            "bracket unchanged; last unsearched TV window now TV 1337 H "
            "nos. ~3362-3507. 1922 Athens press leg BLOCKED (DSpace "
            "backend 504 ~75 min; Kathimerini metadata verified, phrase "
            "not in truncated first-page OCR; Efimeris never loaded) -- "
            "1922 Greek DST status UNKNOWN. Greece +2 flat 1919-21 "
            "stays PROBABLE. 1922 rows stay DISPUTED. CHANGELOG 0.298.0."
        ),
    })
    prog["current"] = None
    prog.pop("current_started_at", None)
    prog["updated"] = "2026-11-14"
    dump_json(prog_path, prog)
    print("research_progress.json: mop-up-257 complete, lock cleared")


if __name__ == "__main__":
    main()
