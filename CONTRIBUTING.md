# Contributing to open-astro-tz

The whole point of this database is that it is MIT-licensed and stays that
way. One careless paste from a copyrighted atlas poisons the entire dataset.
These rules are load-bearing. Read all of them before touching data.

## The one rule

**Re-derive facts from primary sources. Never ingest a compiled database.**

Facts (a statute said clocks move on March 9) are not copyrightable.
Expressions and compiled databases (Shanks' tables, Wikipedia's DST
articles, OSM-derived polygons) are. We always go back to the primary.

## NEVER usable as data

- **Shanks** *American Atlas* / *International Atlas* (copyrighted, ACS)
- **Doane** *Time Changes in the U.S.A. / Canada and Mexico / in the World*
  (copyrighted, AFA)
- **Gabriel** (1990), **Le Corré** (1982), **Mayeres** (2006),
  **Zaitsev & Kutalev** (2015) — copyrighted secondary compilations
- **AstroDienst atlas** (proprietary) — but its *published source
  bibliography* is the best gap-filling reading list we have; use it to find
  primaries
- **timeanddate.com**, **Google Time Zone API** — proprietary; their terms
  forbid compiling data into third-party databases
- **Wikipedia DST-by-country articles** (CC BY-SA 4.0) — share-alike attaches
  to adaptations and v4.0 covers database rights. Use **only as a research
  lead**: read it to know what to look for, then verify every fact against a
  primary source before it enters the database. Keep Wikipedia-derived notes
  in a separate "research leads" file, never in the data pipeline.
- **ODbL data** (e.g. timezone-boundary-builder polygons) — copyleft, cannot
  be absorbed into an MIT dataset. Not needed anyway: we store no polygons.

## Usable sources

- **IANA tzdata** — public domain. The seed (compiled, not hand-edited).
- **US federal law and NIST/DOT pages** — public domain (US government works):
  15 U.S.C. §§260–267, state statutes and session laws (edicts of government).
- **UK legislation.gov.uk** — Open Government Licence v3.0 (attribute:
  "Contains public sector information licensed under the Open Government
  Licence v3.0").
- **Germany** — public domain by UrhG §5(1) (statutes, decrees, official
  notices have no copyright).
- **France (Légifrance/JORF)** — Licence Ouverte 2.0 (compatible with CC-BY,
  not copyleft; attribute source + last update).
- **Australia (Federal Register of Legislation)** — CC BY 4.0 (attribute with
  download date + link back). DST is state-based: state gazettes likewise.
- **GeoNames** — CC BY 4.0; for city identity and coordinates only, never for
  offsets. Attribution required.
- **Expired-copyright compilations** — 19th/early-20th-century almanacs,
  railway timetables, newspapers. Check per work (US: published before 1931;
  EU/UK: life+70).
- **tz mailing-list archive** — public discussion; research leads and
  cross-checks only.

Every source used gets an entry in `sources/registry.json` with its license
and required attribution string. `ATTRIBUTIONS.md` is generated from the
registry — never hand-edit it.

## Every transition must be auditable

- Each transition (or override) cites **at least one** `source` id from the
  registry.
- If no primary source exists (e.g. longitude-derived LMT fallback), set
  `certainty: "estimated"` and describe the method in `note`.
- `certainty`: `certain` (primary source, exact instant) · `probable`
  (primary source, instant inferred, or reputable secondary) · `estimated`
  (computed fallback, method noted) · `disputed` (sources disagree — say so
  in `note`).
- `kind`: `lmt` (local mean time era) · `standard` · `dst` · `double_dst` ·
  `war` (wartime decree) · `decree` (other legal change) · `admin`
  (administrative/boundary change).
- Offsets in **seconds**, decimals allowed for sub-second history
  (e.g. `1172.13`).
- `at_utc`: ISO-8601 instant in UTC (`2026-10-07T12:00:00Z`). If the legal
  text gives local time, record the local form in `note` and the computed UTC
  instant in `at_utc`.
- Transitions within a zone/city list must be strictly increasing in
  `at_utc`.

## What humans edit vs what machines generate

- **Generated, do not hand-edit:** `data/zones.json`, `data/_meta.json`,
  `database.json` (tzdata pin fields), `ATTRIBUTIONS.md`.
- **Human-researched:** `data/cities.json` (`overrides` arrays),
  `sources/registry.json` (new sources), `CHANGELOG.md` (tranche notes).
- The compiler regenerates the zones layer from the pinned tzdata release;
  human research only ever touches `cities.*.overrides` and `sources`.

## Tranche workflow (research loop)

Tranches run in order of (astrology value × gap severity) ÷ research cost:

1. **T0** infrastructure (this) → **T1** United States (pre-1966 county chaos
   is the biggest gap) → **T2** UK + Ireland → **T3** Western Europe →
   **T4** Canada → **T5** Australia + NZ → **T6** Latin America → **T7**
   Russia/CIS → **T8** Japan/China/India/SE Asia → **T9** Middle East/Africa →
   **T10** Pacific → **T11** global longitude-derived LMT backfill
   (`estimated`, always).

Per tranche: (1) harvest statute/gazette texts; (2) record each transition
with UTC instant + legal citation; (3) cross-check against tzdata and
Wikipedia-as-lead; (4) record sub-city divergences as city overrides;
(5) peer-review pass before release. Target bar: every transition ≥1
primary-source citation, or `certainty: estimated` with method noted.
Run `python3 tools/validate.py` after every data change.
