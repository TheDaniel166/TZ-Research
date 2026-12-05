#!/usr/bin/env python3
"""compile_tzdata.py — build the open-astro-tz `zones` layer from IANA tzdata.

Reads the tz source files (Zone/Rule/Link lines) from a pinned IANA tzdata
release and expands every era's rules into explicit transitions at UTC
instants, written to data/zones.json in the open-astro-tz schema shape.

Stdlib only. Idempotent for a given tarball: same input -> byte-identical
output (zone names sorted, transitions chronological).

Approximations (documented honestly; see README/CONTRIBUTING):
  * UNTIL in wall time ('w' or no suffix) is resolved using this era's own
    rule expansion, mirroring zic's intent.
  * A rule-based era's initial state (before its first transition) comes from
    evaluating its rule set over the preceding year, mirroring zic.
  * Two rule rows producing the same instant: first in file order wins.
  * FORMAT '%z' truncates fractional offsets toward zero (no fractional
    offsets exist in current tzdata data lines, so this is moot in practice).
  * FORMAT 'a/b': the part after '/' is used when SAVE != 0.
  * Rule years 'max' are capped at --horizon-year (default 2100); the final
    era is clipped at (horizon+1)-01-01T00:00Z and the horizon is recorded
    in data/_meta.json.
  * 'backzone' is parsed (its zone names are disjoint from the main files);
    'backward' links are resolved transitively and materialised in the zones
    map so alias names work directly.
  * Fractional-second offsets are parsed exactly (Decimal) and emitted
    rounded to 6 decimals (integral values emitted as ints).
  * Certainty heuristic: transitions at/after 1970-01-01 are 'certain',
    earlier tzdata-derived ones 'probable' (tzdata's documented pre-1970
    caveat). Every transition cites src_iana_<version>.
"""

import argparse
import calendar
import datetime as dtmod
import hashlib
import json
import os
import re
import shutil
import sys
import tarfile
import urllib.request
from decimal import Decimal

HERE = os.path.dirname(os.path.abspath(__file__))
DB_DIR = os.path.dirname(HERE)

SOURCE_FILES = ["africa", "antarctica", "asia", "australasia", "europe",
                "northamerica", "southamerica", "etcetera", "factory",
                "backward", "backzone"]
SKIP_FILES = {"iso3166.tab", "zone.tab", "zone1970.tab", "zonenow.tab",
              "leapseconds", "leap-seconds.list", "calendars",
              "CONTRIBUTING", "LICENSE", "Makefile", "NEWS", "README",
              "SECURITY", "theory.html", "version"}

MONTHS = {m: i + 1 for i, m in enumerate(
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
     "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])}
WDAYS = {"Mon": 0, "Tue": 1, "Wed": 2, "Thu": 3,
         "Fri": 4, "Sat": 5, "Sun": 6}
CERTAIN_FROM = dtmod.datetime(1970, 1, 1)
MARKER_AT = "-9999-01-01T00:00:00Z"


class TzError(Exception):
    """Raised on any parse failure; the script exits non-zero."""


# --------------------------------------------------------------------------
# low-level parsing
# --------------------------------------------------------------------------

def strip_comment(line):
    # In tzdata, '#' always begins a comment on data lines.
    idx = line.find("#")
    return line[:idx] if idx >= 0 else line


def parse_hms(s):
    """Parse [-]h[:mm[:ss[.frac]]] -> Decimal seconds (signed)."""
    m = re.fullmatch(r"\s*([+-]?)(\d+)(?::(\d{1,2})(?::(\d{1,2}(?:\.\d+)?))?)?\s*", s)
    if not m:
        raise TzError("bad time value %r" % s)
    sign = -1 if m.group(1) == "-" else 1
    secs = (Decimal(m.group(2)) * 3600
            + Decimal(m.group(3) or 0) * 60
            + Decimal(m.group(4) or 0))
    return sign * secs


def parse_at(s):
    """Parse Rule AT field -> ((h, mi, sec Decimal), suffix)."""
    m = re.fullmatch(r"\s*(\d+)(?::(\d{1,2})(?::(\d{1,2}))?)?([wguzs])?\s*", s)
    if not m:
        raise TzError("bad AT value %r" % s)
    sec = Decimal(m.group(3) or 0)
    return (int(m.group(1)), int(m.group(2) or 0), sec), (m.group(4) or "w")


def parse_on(on, year, month):
    """Parse Rule ON field -> datetime.date (may roll into an adjacent
    month, e.g. 'Sun>=25' in September can yield October 1, as zic does)."""
    on = on.strip()
    base = dtmod.date(year, month, 1)
    if on.startswith("last"):
        wd = WDAYS.get(on[4:])
        if wd is None:
            raise TzError("bad ON value %r" % on)
        last = calendar.monthrange(year, month)[1]
        d = dtmod.date(year, month, last)
        return d - dtmod.timedelta(days=(d.weekday() - wd) % 7)
    m = re.fullmatch(r"([A-Za-z]+)>=(\d+)", on)
    if m:
        wd = WDAYS.get(m.group(1))
        if wd is None:
            raise TzError("bad ON value %r" % on)
        d = base + dtmod.timedelta(days=int(m.group(2)) - 1)
        return d + dtmod.timedelta(days=(wd - d.weekday()) % 7)
    m = re.fullmatch(r"([A-Za-z]+)<=(\d+)", on)
    if m:
        wd = WDAYS.get(m.group(1))
        if wd is None:
            raise TzError("bad ON value %r" % on)
        d = base + dtmod.timedelta(days=int(m.group(2)) - 1)
        return d - dtmod.timedelta(days=(d.weekday() - wd) % 7)
    try:
        return base + dtmod.timedelta(days=int(on) - 1)
    except ValueError:
        raise TzError("bad ON value %r" % on)


def parse_until(fields):
    """Parse Zone UNTIL fields -> (y, mo, d, h, mi, sec, suffix) or None."""
    if not fields:
        return None
    if len(fields) > 4:
        raise TzError("bad UNTIL %r" % " ".join(fields))
    try:
        y = int(fields[0])
    except ValueError:
        raise TzError("bad UNTIL year %r" % fields[0])
    mo = MONTHS.get(fields[1], 1) if len(fields) > 1 else 1
    if len(fields) > 2:
        dd = parse_on(fields[2], y, mo)
        y, mo, d = dd.year, dd.month, dd.day
    else:
        d = 1
    if len(fields) > 3:
        (h, mi, sec), suffix = parse_at(fields[3])
    else:
        (h, mi, sec), suffix = (0, 0, Decimal(0)), "w"
    return (y, mo, d, h, mi, sec, suffix)


# --------------------------------------------------------------------------
# data model
# --------------------------------------------------------------------------

class Rule(object):
    __slots__ = ("name", "from_y", "to_y", "month", "on",
                 "at_h", "at_mi", "at_s", "at_suffix", "save", "letter")

    def __init__(self, fields):
        if len(fields) < 9:
            raise TzError("bad Rule line: %r" % " ".join(fields))
        self.name = fields[1]
        self.from_y = None if fields[2] == "min" else int(fields[2])
        if fields[3] == "only":
            self.to_y = self.from_y
        elif fields[3] == "max":
            self.to_y = None
        else:
            self.to_y = int(fields[3])
        # fields[4] is TYPE, always '-' in modern tzdata; ignored
        self.month = MONTHS.get(fields[5])
        if self.month is None:
            raise TzError("bad Rule month %r" % fields[5])
        self.on = fields[6]
        (self.at_h, self.at_mi, self.at_s), self.at_suffix = parse_at(fields[7])
        self.save = parse_hms(fields[8])
        self.letter = fields[9] if len(fields) > 9 else "-"


class Era(object):
    __slots__ = ("stdoff", "rules_spec", "fmt", "until")

    def __init__(self, fields):
        # fields: [STDOFF, RULES, FORMAT, (UNTIL...)]
        if len(fields) < 3:
            raise TzError("bad Zone line: %r" % " ".join(fields))
        self.stdoff = parse_hms(fields[0])
        self.rules_spec = fields[1]
        self.fmt = fields[2]
        self.until = parse_until(fields[3:])

    def fixed_save(self):
        """RULES given as a fixed offset -> that offset; else None."""
        try:
            return parse_hms(self.rules_spec)
        except TzError:
            return None


def parse_tzdata(src_dir):
    zones = {}   # name -> [Era]
    rules = {}   # name -> [Rule]
    links = {}   # alias -> target (reconciled later)
    link_defs = []  # (alias, target, fname, lineno) in file order
    for fname in SOURCE_FILES:
        path = os.path.join(src_dir, fname)
        if not os.path.exists(path):
            raise TzError("expected tzdata file missing: %s" % fname)
        cur_zone = None
        with open(path, encoding="utf-8") as f:
            for lineno, raw in enumerate(f, 1):
                line = strip_comment(raw)
                if not line.strip():
                    continue
                if line[0] in (" ", "\t"):
                    fields = line.split()
                    if cur_zone is None:
                        raise TzError("%s:%d: continuation with no Zone"
                                      % (fname, lineno))
                    zones[cur_zone].append(Era(fields))
                    continue
                fields = line.split()
                cur_zone = None
                if fields[0] == "Zone":
                    if len(fields) < 5:
                        raise TzError("%s:%d: bad Zone line" % (fname, lineno))
                    name = fields[1]
                    if name in zones:
                        raise TzError("duplicate Zone %s (%s:%d)"
                                      % (name, fname, lineno))
                    zones[name] = [Era(fields[2:])]
                    cur_zone = name
                elif fields[0] == "Rule":
                    r = Rule(fields)
                    rules.setdefault(r.name, []).append(r)
                elif fields[0] == "Link":
                    if len(fields) != 3:
                        raise TzError("%s:%d: bad Link line" % (fname, lineno))
                    target, alias = fields[1], fields[2]
                    if alias in zones:
                        raise TzError("Link alias %r collides with a zone "
                                      "(%s:%d)" % (alias, fname, lineno))
                    # Duplicate aliases exist deliberately in tzdata (the
                    # '#=' comments in backward/backzone mark the
                    # parser-compatibility workaround form); they are
                    # reconciled in resolve_links().
                    link_defs.append((alias, target, fname, lineno))
                else:
                    raise TzError("%s:%d: unexpected line: %r"
                                  % (fname, lineno, raw.strip()))
    # Reconcile duplicate link aliases: tzdata deliberately repeats some
    # aliases (see the '#=' comments) with targets that must resolve to the
    # same zone. First definition wins; a genuinely conflicting duplicate
    # is an error.
    pending = {}
    for alias, target, fname, lineno in link_defs:
        pending.setdefault(alias, []).append((target, fname, lineno))
    for alias in sorted(pending):
        links[alias] = pending[alias][0][0]

    def resolve_raw(name):
        seen = set()
        while name in links:
            if name in seen:
                raise TzError("link loop involving %r" % name)
            seen.add(name)
            name = links[name]
        return name

    for alias in sorted(pending):
        defs = pending[alias]
        if len(defs) < 2:
            continue
        first_target = defs[0][0]
        for target, fname, lineno in defs[1:]:
            saved = links[alias]
            links[alias] = target
            alt = resolve_raw(alias)
            links[alias] = saved
            if alt != resolve_raw(alias):
                raise TzError(
                    "conflicting duplicate Link alias %r: %r vs %r (%s:%d)"
                    % (alias, first_target, target, fname, lineno))
            print("note: duplicate Link alias %r resolves identically; "
                  "keeping first (%s:%d)" % (alias, defs[0][1], defs[0][2]))
    return zones, rules, links


# --------------------------------------------------------------------------
# expansion
# --------------------------------------------------------------------------

def wall_datetime(y, mo, d, h, mi, sec):
    # timedelta accepts hour=24 etc., folding into the next day.
    return dtmod.datetime(y, mo, d) + dtmod.timedelta(
        hours=h, minutes=mi, seconds=float(sec))


def format_abbr(fmt, letter, total_offset):
    if "%s" in fmt:
        return fmt.replace("%s", "" if letter == "-" else letter)
    if "%z" in fmt:
        # zic: whole hours -> "+HH"/"-HH"; otherwise -> "+HHMM"/"-HHMM"
        # (sub-minute %z does not occur in tzdata data lines)
        secs = int(total_offset)
        if secs % 3600 == 0:
            return "%+03d" % (secs // 3600)
        a = abs(secs)
        sign = "+" if secs >= 0 else "-"
        return "%s%02d%02d" % (sign, a // 3600, (a % 3600) // 60)
    if "/" in fmt:
        std, dst = fmt.split("/", 1)
        # heuristic: the second variant is the DST one
        return dst if letter not in ("", "-") else std
    return fmt


def iso_utc(instant):
    s = instant.strftime("%Y-%m-%dT%H:%M:%S")
    if instant.microsecond:
        s += (".%06d" % instant.microsecond).rstrip("0")
    return s + "Z"


def num(seconds):
    """Decimal seconds -> int when integral, else float rounded to 6dp."""
    if seconds == int(seconds):
        return int(seconds)
    return float(round(seconds, 6))


def expand_zone(name, eras, rules_by_name, horizon, source_id):
    """Expand one zone's eras into explicit transitions.

    Returns a list of dicts in schema shape, beginning with the initial-state
    marker. Raises TzError on internal inconsistency.

    Two-phase: first compute each era's (until_utc, init_save, init_letter),
    then emit.

    Initial-state rule (mirroring zic, verified empirically): an era's
    initial (save, letter) is the state of the last rule firing at or before
    the era start -- comparing nominal wall readings, so a rule firing at
    the same civil instant as the boundary is absorbed into it (e.g.
    America/Santiago 1927, Europe/Moscow 1991). Failing that, save=0 and the
    letter of the first SAVE-0 rule in the set (zic errors without one; we
    fall back to "").

    An era boundary that changes neither offset, abbreviation, nor DST flag
    is not emitted. A rule firing exactly at an era's end instant is
    superseded by the boundary.
    """
    horizon_end = dtmod.datetime(horizon + 1, 1, 1)

    # ---- phase 1: per-era data ----
    # era_data[i] = (era, base, until_utc, until_wall_nominal,
    #                init_save, init_letter, era_cands)
    era_data = []
    prev_until_utc = None
    prev_until_wall = None  # nominal wall reading of previous until
    for era in eras:
        base = era.stdoff + (era.fixed_save() or Decimal(0))
        rule_list = []
        if era.fixed_save() is None and era.rules_spec != "-":
            rule_list = rules_by_name.get(era.rules_spec)
            if rule_list is None:
                raise TzError("zone %s: unknown rules %r"
                              % (name, era.rules_spec))

        # candidate rule transitions over the full rule range (wall order),
        # so the initial-state lookback sees every firing before the era
        cands = []  # (wall_dt, instant_utc, save_before, letter_before,
                    #  save_after, letter_after)
        if rule_list:
            raw = []
            for r in rule_list:
                lo = r.from_y if r.from_y is not None else 1800
                hi = r.to_y if r.to_y is not None else horizon
                if era.until is not None:
                    hi = min(hi, era.until[0] + 1)
                for y in range(lo, hi + 1):
                    rdate = parse_on(r.on, y, r.month)
                    wall = wall_datetime(rdate.year, rdate.month, rdate.day,
                                         r.at_h, r.at_mi, r.at_s)
                    raw.append((wall, r))
            raw.sort(key=lambda c: c[0])
            save_before = Decimal(0)
            letter_before = ""
            for wall, r in raw:
                if r.at_suffix in ("u", "g", "z"):
                    instant = wall
                elif r.at_suffix == "s":
                    instant = wall - dtmod.timedelta(seconds=float(base))
                else:  # wall time
                    instant = wall - dtmod.timedelta(
                        seconds=float(base + save_before))
                cands.append((wall, instant, save_before, letter_before,
                              r.save, r.letter))
                save_before, letter_before = r.save, r.letter

        def absorbed(c):
            wall, inst = c[0], c[1]
            if prev_until_wall is not None and wall <= prev_until_wall:
                return True
            if prev_until_utc is not None and inst <= prev_until_utc:
                return True
            return False

        # initial state: last firing at/before the era start
        init_save, init_letter = Decimal(0), ""
        fired = False
        for c in cands:
            if absorbed(c):
                init_save, init_letter = c[4], c[5]
                fired = True
        if not fired and rule_list:
            # no firing before the era: zic uses the first SAVE-0 rule's
            # letter (and errors if there is none)
            for r in rule_list:
                if r.save == 0:
                    init_letter = r.letter
                    break

        era_cands = [c for c in cands if not absorbed(c)]

        # era end instant
        until_wall_nominal = None
        if era.until is None:
            until_utc = horizon_end
        else:
            (uy, umo, ud, uh, umi, usec, suffix) = era.until
            uwall = wall_datetime(uy, umo, ud, uh, umi, usec)
            until_wall_nominal = uwall
            if suffix in ("u", "g", "z"):
                until_utc = uwall
            elif suffix == "s":
                until_utc = uwall - dtmod.timedelta(seconds=float(base))
            else:
                # wall time: offset in effect just *before* uwall
                eff = base + init_save
                for (w, _inst, _sb, _lb, sa, _la) in era_cands:
                    if w < uwall:
                        eff = base + sa
                    else:
                        break
                until_utc = uwall - dtmod.timedelta(seconds=float(eff))

        era_data.append((era, base, until_utc, until_wall_nominal,
                         init_save, init_letter, era_cands))
        prev_until_utc = until_utc
        prev_until_wall = until_wall_nominal

    # ---- phase 2: emit ----
    out = []
    for era_i, (era, base, until_utc, _uw, init_save, init_letter,
                era_cands) in enumerate(era_data):
        if era_i == 0:
            off0 = base + init_save
            abbr0 = format_abbr(era.fmt, init_letter, off0)
            out.append({
                "at_utc": MARKER_AT,
                "offset_before_s": None,
                "offset_after_s": num(off0),
                "abbr_before": None,
                "abbr_after": abbr0,
                "kind": "lmt" if abbr0 == "LMT" else "standard",
                "source": source_id,
                "certainty": "probable",
                "note": "Initial state marker derived from the first tzdata "
                        "era; not a real transition.",
            })

        # rule transitions strictly before the era end instant
        seen_instants = set()
        save_now, letter_now = init_save, init_letter
        for (wall, inst, _sb, _lb, sa, la) in era_cands:
            if inst >= until_utc:
                continue
            if inst in seen_instants:
                continue  # first in file order wins
            seen_instants.add(inst)
            off_before = base + save_now
            off_after = base + sa
            abbr_before = format_abbr(era.fmt, letter_now, off_before)
            abbr_after = format_abbr(era.fmt, la, off_after)
            if sa > save_now:
                kind = "double_dst" if sa > 3600 else "dst"
            else:
                kind = "standard"
            out.append({
                "at_utc": iso_utc(inst),
                "offset_before_s": num(off_before),
                "offset_after_s": num(off_after),
                "abbr_before": abbr_before,
                "abbr_after": abbr_after,
                "kind": kind,
                "source": source_id,
                "certainty": ("certain" if inst >= CERTAIN_FROM
                              else "probable"),
            })
            save_now, letter_now = sa, la

        # era boundary (except after the last era), using the next era's
        # initial state; skipped when nothing changes
        if era_i < len(era_data) - 1:
            n_era, n_base, _n_until, _n_uw, n_init_save, n_init_letter, \
                _n_c = era_data[era_i + 1]
            off_before = base + save_now
            off_after = n_base + n_init_save
            abbr_before = format_abbr(era.fmt, letter_now, off_before)
            abbr_after = format_abbr(n_era.fmt, n_init_letter, off_after)
            isdst_before = save_now != 0
            isdst_after = n_init_save != 0
            if off_before == off_after and abbr_before == abbr_after \
                    and isdst_before == isdst_after:
                continue  # no-op boundary
            out.append({
                "at_utc": iso_utc(until_utc),
                "offset_before_s": num(off_before),
                "offset_after_s": num(off_after),
                "abbr_before": abbr_before,
                "abbr_after": abbr_after,
                "kind": "lmt" if abbr_before == "LMT" else "decree",
                "source": source_id,
                "certainty": ("certain" if until_utc >= CERTAIN_FROM
                              else "probable"),
            })

    return out

def resolve_links(zones, links):
    """Resolve Link aliases transitively; materialise them in the zones map.

    Precedence: a real Zone always wins over a Link alias with the same name.
    This matches backzone's documented intent ("Links in this file point to
    zones in this file, superseding links in the file 'backward'") and keeps
    the richer pre-1970 record. (Feeding both files to zic naively lets the
    link win, which is an artifact of file order, not intent.)
    """
    def resolve(name):
        seen = set()
        while name in links:
            if name in seen:
                raise TzError("link loop involving %r" % name)
            seen.add(name)
            name = links[name]
        if name not in zones:
            raise TzError("link target %r is not a known zone" % name)
        return name

    for alias in sorted(links):
        target = resolve(alias)
        if alias in zones:
            # A backzone Zone legitimately shadows a backward-compat Link
            # (e.g. Africa/Accra): the fuller zone record wins.
            print("note: link alias %r shadows a real zone; keeping the zone"
                  % alias)
            continue
        zones[alias] = {"seed": "tzdata",
                        "transitions": zones[target]["transitions"]}
    return zones


# --------------------------------------------------------------------------
# fetching
# --------------------------------------------------------------------------

def download_tarball(version, cache_dir, refresh):
    fname = ("tzdata-%s.tar.gz" % version) if version != "latest" \
        else "tzdata-latest.tar.gz"
    dest = os.path.join(cache_dir, fname)
    if os.path.exists(dest) and not refresh:
        print("reusing cached %s" % dest)
    else:
        url = "https://data.iana.org/time-zones/" + fname
        print("downloading %s" % url)
        try:
            with urllib.request.urlopen(url, timeout=120) as r, \
                    open(dest, "wb") as f:
                shutil.copyfileobj(r, f)
        except Exception as e:
            raise TzError("download failed for %s: %s" % (url, e))
    sha = hashlib.sha256()
    with open(dest, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            sha.update(chunk)
    return dest, sha.hexdigest()


def extract_tarball(tarball, cache_dir):
    src = os.path.join(cache_dir, "src")
    if os.path.isdir(src):
        shutil.rmtree(src)
    os.makedirs(src)
    with tarfile.open(tarball, "r:gz") as tf:
        tf.extractall(src)
    with open(os.path.join(src, "version"), encoding="utf-8") as f:
        actual_version = f.read().strip()
    return src, actual_version


# --------------------------------------------------------------------------
# outputs
# --------------------------------------------------------------------------

def write_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, allow_nan=False,
                  separators=(",", ":"))
        f.write("\n")
    os.replace(tmp, path)


def update_registry(db_dir, version):
    path = os.path.join(db_dir, "sources", "registry.json")
    with open(path, encoding="utf-8") as f:
        reg = json.load(f)
    key = "src_iana_" + version
    reg[key] = {
        "title": "IANA Time Zone Database, release " + version,
        "url": "https://www.iana.org/time-zones",
        "license": "public-domain",
        "attribution": "IANA Time Zone Database (public domain)",
        "note": ("Seed for the compiled zones layer. All files in the tz "
                 "code and data are in the public domain per the LICENSE "
                 "file shipped in the release tarball."),
    }
    write_json(path, reg)
    return key


def update_database_json(db_dir, version, generated_utc):
    path = os.path.join(db_dir, "database.json")
    with open(path, encoding="utf-8") as f:
        doc = json.load(f)
    db = doc["database"]
    db["tzdata_version"] = version
    db["generated_utc"] = generated_utc
    attr = "IANA Time Zone Database (public domain)"
    if attr not in db["attribution"]:
        db["attribution"].append(attr)
    write_json(path, doc)


def regenerate_attributions(db_dir):
    with open(os.path.join(db_dir, "sources", "registry.json"),
              encoding="utf-8") as f:
        reg = json.load(f)
    lines = ["# Attributions",
             "",
             "Generated from `sources/registry.json` by "
             "`tools/compile_tzdata.py`. Do not hand-edit.",
             ""]
    for key in sorted(reg):
        e = reg[key]
        lines.append("## %s" % e.get("title", key))
        lines.append("")
        lines.append("- Registry id: `%s`" % key)
        lines.append("- URL: %s" % e.get("url", ""))
        lines.append("- License: %s" % e.get("license", ""))
        if e.get("attribution"):
            lines.append("- Required attribution: %s" % e["attribution"])
        if e.get("note"):
            lines.append("- Note: %s" % e["note"])
        lines.append("")
    with open(os.path.join(db_dir, "ATTRIBUTIONS.md"), "w",
              encoding="utf-8") as f:
        f.write("\n".join(lines))


def append_changelog(db_dir, version, sha256, zone_count, trans_count,
                     horizon, generated_utc):
    path = os.path.join(db_dir, "CHANGELOG.md")
    entry_head = "tzdata " + version
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            if entry_head in f.read():
                print("CHANGELOG already mentions %s; not duplicating"
                      % entry_head)
                return
    else:
        with open(path, "w", encoding="utf-8") as f:
            f.write("# Changelog\n\n")
    date = generated_utc[:10]
    with open(path, "a", encoding="utf-8") as f:
        f.write("## [0.1.0] - %s\n\n" % date)
        f.write("Seeded the zones layer from IANA %s " % entry_head)
        f.write("(sha256 `%s`, " % sha256[:16])
        f.write("%d zone names incl. resolved links, " % zone_count)
        f.write("%d transitions). " % trans_count)
        f.write("DST rules expanded through horizon year %d. " % horizon)
        f.write("Transitions at/after 1970-01-01 marked certain, earlier "
                "ones probable.\n\n")


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------

def build(args):
    cache_dir = args.cache_dir
    os.makedirs(cache_dir, exist_ok=True)
    tarball, sha256 = download_tarball(args.tzdata_version, cache_dir,
                                       args.refresh)
    src_dir, actual_version = extract_tarball(tarball, cache_dir)
    print("tzdata version: %s  sha256: %s" % (actual_version, sha256[:16]))

    zones, rules_by_name, links = parse_tzdata(src_dir)
    print("parsed %d zones, %d rule sets, %d links"
          % (len(zones), len(rules_by_name), len(links)))

    source_id = "src_iana_" + actual_version
    horizon = args.horizon_year
    zones_out = {}
    for name in sorted(zones):
        zones_out[name] = {
            "seed": "tzdata",
            "transitions": expand_zone(name, zones[name], rules_by_name,
                                       horizon, source_id),
        }
    zones_out = resolve_links(zones_out, links)

    generated_utc = (dtmod.datetime.now(dtmod.timezone.utc)
                     .strftime("%Y-%m-%dT%H:%M:%SZ"))
    trans_count = sum(len(z["transitions"]) for z in zones_out.values())

    write_json(os.path.join(DB_DIR, "data", "zones.json"), zones_out)
    write_json(os.path.join(DB_DIR, "data", "_meta.json"), {
        "tzdata_version": actual_version,
        "sha256": sha256,
        "generated_utc": generated_utc,
        "horizon_year": horizon,
        "zone_count": len(zones_out),
        "canonical_zone_count": len(zones),
        "link_count": len(links),
        "transition_count": trans_count,
        "source_files": SOURCE_FILES,
    })
    update_registry(DB_DIR, actual_version)
    update_database_json(DB_DIR, actual_version, generated_utc)
    regenerate_attributions(DB_DIR)
    append_changelog(DB_DIR, actual_version, sha256, len(zones_out),
                     trans_count, horizon, generated_utc)
    print("wrote data/zones.json: %d names, %d transitions"
          % (len(zones_out), trans_count))
    return actual_version, sha256


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Compile the open-astro-tz zones layer from IANA tzdata.")
    ap.add_argument("--tzdata-version", default="latest",
                    help="tzdata release (default: latest)")
    ap.add_argument("--horizon-year", type=int, default=2100,
                    help="expand DST rules through this year")
    ap.add_argument("--cache-dir",
                    default=os.path.join(HERE, ".cache", "tzdata"),
                    help="download/extract cache directory")
    ap.add_argument("--refresh", action="store_true",
                    help="re-download the tarball even if cached")
    ap.add_argument("--use-cache", action="store_true",
                    help="alias: reuse the cached tarball (default behaviour)")
    args = ap.parse_args(argv)
    try:
        build(args)
    except TzError as e:
        print("compile_tzdata: ERROR: %s" % e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
