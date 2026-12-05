# open-astro-tz

An MIT-licensed historical timezone database for astrology software — and
anyone else who needs to know what the clock said, anywhere, at any moment.

Astrology needs exact local-time history: UTC offsets with minute or
sub-minute precision, pre-standard-time local mean time, and every DST or
offset change, per city, as far back as records go. The existing datasets that
reach this depth are AGPL-licensed, commercial, or closed. This project fills
that gap with an openly licensed database, and aims to **beat Shanks** — not
just match him under a freer license, but exceed him in openness, provenance,
and precision.

## How it beats Shanks

- **Open and living.** MIT-licensed, machine-readable, versioned. When a
  county changes its rule, the database updates; print never does.
- **Every fact cited.** A source registry; every transition carries a
  per-transition citation. The answer *and* the law it came from.
- **Honest uncertainty.** Every transition is marked
  `certain` / `probable` / `estimated` / `disputed`. Guesses are labeled as
  guesses.
- **Finer precision.** Offsets in seconds, decimals allowed — sub-second
  history (e.g. the old Dutch `0:19:32.13`) is representable.
- **Global by design.** Researched region by region, systematically.

## Layout

```
db/
  LICENSE            MIT license
  README.md            this file
  CONTRIBUTING.md      contribution and legal-hygiene rules (read before touching data)
  ATTRIBUTIONS.md      generated from sources/registry.json — required attributions
  CHANGELOG.md         append-only release notes
  database.json        top-level metadata: name, license, version, tzdata pin
  schema/
    database.schema.json   JSON Schema (draft 2020-12) for the format
  sources/
    registry.json      every source that feeds the database, with its license
  tools/
    compile_tzdata.py  builds the zones layer from a pinned IANA tzdata release
    validate.py        spot-checks the compiled output (run after every build)
    .cache/            downloaded tzdata tarballs (not committed)
  data/
    zones.json         the default layer: explicit UTC transitions per zone
    cities.json        city-level overrides (human-researched gap filling)
    _meta.json         build provenance: tzdata version, sha256, horizon, counts
```

## The two-layer model

- **`zones` (compiled, do not hand-edit).** Generated 1:1 from the IANA Time
  Zone Database by `tools/compile_tzdata.py`. Every tzdata Zone and Rule is
  expanded into explicit transitions at UTC instants. This is the default
  layer: correct post-1970, thin before it — exactly tzdata's documented
  limits.
- **`cities.*.overrides` (human-researched).** Where a city diverged from its
  zone — a county that ignored DST, a wartime decree, a pre-1911 local mean
  time — a researched override replaces the interval. This is where the
  research loop works, tranche by tranche. Overrides always cite a source.

Consumers resolve a city by taking `zones[default_zone].transitions` and
applying that city's `overrides` in chronological order.

## Building

Requires Python 3 (stdlib only — no dependencies).

```sh
cd db
python3 tools/compile_tzdata.py            # downloads tzdata-latest, builds data/zones.json
python3 tools/compile_tzdata.py --tzdata-version 2026e --refresh
python3 tools/validate.py                  # spot-checks; exits non-zero on failure
```

The compiler records the exact tzdata release (from the `version` file inside
the tarball) and its sha256 in `data/_meta.json`, pins it in `database.json`
and `sources/registry.json`, regenerates `ATTRIBUTIONS.md`, and appends to
`CHANGELOG.md`. Re-running with the same tarball is idempotent.

DST rules are expanded through a horizon year (default 2100), recorded in
`_meta.json` as `horizon_year`. Transitions at or after 1970-01-01 are marked
`certain`; earlier tzdata-derived transitions are `probable`, reflecting
tzdata's own documented pre-1970 caveat.

## Legal hygiene (short version)

Facts are not copyrightable; compiled databases are. So: **re-derive facts
from primary sources, never ingest compilations.** Shanks, Doane, Gabriel,
Le Corré, AstroDienst's atlas, timeanddate.com, and Google's Time Zone API are
off-limits as data. Wikipedia (CC BY-SA) and OpenStreetMap-derived data
(ODbL) may be used as *research leads only* — every fact must be verified
against a primary source before it enters the database. CC-BY, OGL, and
Licence Ouverte sources are fine with attribution recorded in
`sources/registry.json`. Full rules: **CONTRIBUTING.md**.
