#!/usr/bin/env python3
"""Mop-up-252 encoder (Turkey pre-1978 follow-through from mop-up-251,
2026-11-14).

Via coordinator + 3 text-tier passes (RG recovery / 1942 hour + Izmir
occupation / 1880 IMT step + BNA route), all primary/PD/facts-only.
Headline: 2/14369 RECOVERED in RG 4618; 1880 step DEBUNKED; Izmir 1919-22
flagged; no seed instant changes.

Pass A (RG recovery): 2/14369 RECOVERED in RG 4618 (21 Sep 1940,
pp. 14727-14728) -- Koordinasyon Heyeti Karar 56, decided 13/9/1940,
verbatim 'saat 24' hour clause ('5 birincitesrin 1940 i 6 birincitesrin
1940 a baglayan gece saat 24'), so the 1940-10-05T21:00Z setback goes
probable -> certain, instant unchanged. Mop-251 C's 'probable RG 4627 by
elimination' is REFUTED: RG 4627 (2 Oct 1940) fetched in full is a clean
negative (appointment decrees only). Method lesson: Sep 1940 kararnameler
were published out of number order with 2-5-week lags, so elimination-by-
bracketing is unsafe in this window. 3/5049 STILL UNRECOVERED after 6 more
negative probes (6479/6481/6483/6485/6487/6488; cumulative 8 negatives);
prime suspects 6482/6484/6486 all timed out -- live-browser leg. Dustur-
only hypothesis untested, not refuted. Footers: RG 4916 '1716' and RG 4918
'1724' CONFIRMED (sequence 1708 -> 1716 -> 1724, no dropped digit); RG 4670
(~15188, not '88') and RG 5066 ('2512' plausible) still unverified.

Pass B (1942 hour + Izmir): 1942 hour NOT certified -- the Ulus 26 Mar
1942 citation traces to Kiranlar fn 83, whose quoted headline states a
date only, no hour; Vulas's '01.04.1942 saat 00.00' is her table
convention, not press evidence. Instant 1942-03-31T22:00Z stays probable.
Izmir 1919-22 UNRESOLVABLE, lean divergent -- Aydin absent from
Kiranlar's 1919 teblig list (p. 79, 14 places, BOA DH.I.UM 22-2/22 ek 1);
Kiranlar p. 82 says post-Mar-1920 application may have been
Istanbul-limited; Greece ran EET +2 flat with no DST 1919-22 (tzdata
lead-grade; FEK negative search still open). Nothing encoded on the
divergence itself; the izmir-tr 1919-1922 rows are flagged disputed on
territorial scope this run.

Pass C (1880 IMT + BNA): ARITHMETIC ERRATUM to mop-251: 1:55:52 = 6952s,
NOT 7012s (7012s = 1:56:52) -- struck in the 1910-row notes this run and
recorded in the mop252 summary; the mop-251 findings files are left as
written (dated research records) with the erratum documented here and in
the summary. The 1915 Takvim-i Vekayi announcement (EET 4m07s = 247s
ahead of Istanbul noon) implies a pre-+2 offset of 6953s = 1:55:53, i.e.
LMT, not IMT 7016s -- so the 1910-row notes' 'still on IMT in May 1915'
was backwards. The 1880 LMT->IMT step is UNATTESTED: no 1880 Istanbul
timekeeping event in Wishnitzer 2010, Karagedikli 2024, or Kiranlar 2006;
'1880' is a generic Shanks/tzdata placeholder year and tzdata itself
marks the row 'Istanbul Mean Time?'. BNA 1917/1918/1919: clean negative
firsthand (volumes located; babel 403, Google Books JS-gated); 1922
volume read firsthand, p. 596, Turkey +2 in the railway-zone table --
corroborates the railway story, cannot narrow the civil +2 bracket
(1915-05-29, 1919-04-09], unchanged.

PARENT DECISION (this run): apply the 1880-cancellation recommendation,
re-anchoring the pre-+2 offset to each city's existing T11 LMT (6957s
Istanbul, 6514s Izmir); REJECT the 6952s alternative (5s spread below
source precision; 6957/6514 are already the cities' initial states).

MECHANISM NOTE (deviation from the coordinator's literal wording): the
coordinator recommended 'delete row' for the 1879-12-31T22:04:08Z city
rows and 'change row' (new at_utc) for the 1910 rows. Literal deletion
would let the zone's seed rows resurface in the merged timeline, and
moving the 1910 city row off the seed instant would resurrect the seed's
1910 row -- so, per project convention (no-op + correction, cf. Caracas
1912, Suriname 1984, Crimea 2014), each is encoded as: (a) a NO-OP row
at the seed instant cancelling the seed row, plus (b) where a corrected
instant exists, a correction row at the recomputed instant. The 1879
cancellations are no-ops at the same instant (6957->6957 / 6514->6514).
The 1910 rows become a no-op at 1910-09-30T22:03:04Z plus a correction
row at 1910-09-30T22:04:03Z (Istanbul) / 22:11:26Z (Izmir), preserving
the disputed rows' 1910-10-01 00:00 local reading.

This run encodes:
  - 4 new registry sources (RG 4618; RG negative probes 1940; RG negative
    probes 1946; NA 1922 p. 596). Wishnitzer 2010 NOT re-registered
    (already src_wishnitzer2010). RG 4670/5066 page numbers NOT registered
    (still unverified).
  - 3 registry note/title amendments: src_mop44_rg4916 (footer 1716
    CONFIRMED, title gains p. 1716); src_mop44_rg4918 (pp. 1724-1725
    CONFIRMED); src_mop251_rg_negative_1940_46 (mop-251's 'probably in
    RG 4627' hypothesis REFUTED; 2/14369 recovered in RG 4618).
  - istanbul-tr (6 rows changed/added): 1879 no-op (6957->6957, probable);
    1910 no-op at seed instant (6957->6957, disputed) + correction row
    1910-09-30T22:04:03Z (6957->7200, disputed, note errata fixed);
    1940-10-05T21:00Z replicating row (10800->7200, certain, RG 4618);
    -9999 initial-row note extended (single LMT state until disputed +2).
  - izmir-tr (20 rows changed/added): 1879 no-op (6514->6514, probable);
    1910 no-op at seed instant (6514->6514, disputed) + correction row
    1910-09-30T22:11:26Z (6514->7200, disputed, Izmir-correct note);
    1940-10-05T21:00Z replicating row (certain, RG 4618 -- territory-wide
    instrument; coordinator listed istanbul-tr only, but both cities carry
    the identical 1940-46 replicating set and the kararname orders
    'butun memleket dahilinde');
    -9999 initial-row note extended; 14 rows 1919-1922 flagged disputed
    on territorial scope (certainty -> disputed + scope note appended;
    date/hour evidence unchanged, application to Izmir unproven).
  - 0 new cities; 0 seed-instant changes; small towns: none (all
    instruments territory-wide). zones.json Europe/Istanbul seed rows
    flagged for the seed-correction process (1880 row + 1910 offset_before
    7016 -> 6952); zones.json NOT hand-edited.
  - Open: 3/5049 RG ref (live-browser RG 6482/6484/6486 + index search);
    RG 4670/5066 footer images; 1942 hour (Ulus body, live browser);
    Izmir 1919-22 (Amaltheia/FEK, live browser); BNA 1917/18/19 firsthand;
    +2 civil adoption bracket unchanged (1915-05-29, 1919-04-09].
  - research_progress.json completed[] + lock clear; CHANGELOG 0.293.0;
    ATTRIBUTIONS.md regenerated; validate.py afterwards.
"""

import json
import os
import sys

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def dump_json(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)
        f.write("\n")


RG_LICENSE = (
    "public-domain (Turkish Law 5846 art. 31: officially published laws, "
    "decrees, regulations, notifications, circulars and court decisions "
    "may be reproduced/exploited)"
)

NEW_SOURCES = {
    "src_mop252_rg4618": {
        "id": "src_mop252_rg4618",
        "title": "Resmi Gazete no. 4618, 21 Sep 1940, pp. 14727-14728: kararname 2/14369 (decided 13/9/1940) -- fall-back -1h at 24:00 the night of 5->6 Oct 1940 (Koordinasyon Heyeti Karar 56)",
        "url": "https://www.resmigazete.gov.tr/arsiv/4618.pdf",
        "license": RG_LICENSE,
        "attribution": "Republic of Turkiye, Resmi Gazete",
        "note": "Read 2026-11-14 (mop-up-252 Pass A) VERBATIM: art. 1 '5 birincitesrin 1940 i 6 birincitesrin 1940 a baglayan gece saat 24 den itibaren yaz saatine nihayet verilecek ve butun memleket dahilinde saatler bir saat geri alinacaktir.' Kararname 2/14369 (BCA 92.90.9), an 'ek' to 2/13786, enacts Koordinasyon Heyeti Karar no. 56 (tezkere 5/9/1940 no. 1/343); adopted by Icra Vekilleri Heyeti 13/9/1940; published RG 4618, 8 days' lag. RECOVERS the RG ref mop-251 C had only as 'probable RG 4627 by elimination' -- RG 4627 fetched in full is a clean negative (see src_mop252_rg_negative_1940). Hour clause certain; instant 1940-10-05T21:00Z unchanged.",
    },
    "src_mop252_rg_negative_1940": {
        "id": "src_mop252_rg_negative_1940",
        "title": "T.C. Resmi Gazete archive PDFs, issues 4613, 4614, 4615, 4617, 4627 (Sep-Oct 1940) — negative probes for 2/14369",
        "url": "https://www.resmigazete.gov.tr/arsiv/4627.pdf",
        "license": RG_LICENSE,
        "attribution": "Republic of Turkiye, Resmi Gazete",
        "note": "Checked 2026-11-14 (mop-up-252 Pass A). RG 4627 (2 Oct 1940, pp. 14777-14780) fetched in full: NO 2/14369 and no saat item at all (Kararnameler section is appointment decrees only) -- this REFUTES mop-251 C's 'probable RG 4627 by elimination'. RG 4613/4614/4615/4617 (16-20 Sep 1940) also negative for 14369. Sep 1940 kararnameler were published out of number order (4615 carries 13570 alongside 14251/14268; 4626 tops at 14365; 4629 already carries 14440-14443), so elimination-by-bracketing is unsafe in this window. 2/14369 was recovered in RG 4618 (21 Sep 1940).",
    },
    "src_mop252_rg_negative_1946": {
        "id": "src_mop252_rg_negative_1946",
        "title": "T.C. Resmi Gazete archive PDFs, issues 6479, 6481, 6483, 6485, 6487, 6488 (Dec 1946) — negative probes for 3/5049",
        "url": "https://www.resmigazete.gov.tr/arsiv/6479.pdf",
        "license": RG_LICENSE,
        "attribution": "Republic of Turkiye, Resmi Gazete",
        "note": "Checked 2026-11-14 (mop-up-252 Pass A). None of RG 6479, 6481, 6483, 6485, 6487, 6488 (13-24 Dec 1946) contains kararname 3/5049 or any saat item; 6483/6485/6487/6488 carry no Bakanlar Kurulu Kararlari section at all. Cumulative negatives for 3/5049 now 8 issues (6477, 6479, 6480, 6481, 6483, 6485, 6487, 6488). Prime suspects RG 6482 (17 Dec), 6484 (19 Dec), 6486 (21 Dec) all timed out in the text tier -- live-browser leg. Dustur-only publication untested, not refuted.",
    },
    "src_mop252_na1922": {
        "id": "src_mop252_na1922",
        "title": "The Nautical Almanac and Astronomical Ephemeris for the Year 1922 (London: HMSO, MCMXIX), p. 596, 'STANDARD TIMES.'",
        "url": "https://archive.org/stream/nauticalalmanac1029244mbp/nauticalalmanac1029244mbp_djvu.txt",
        "license": "public-domain (HMSO 1919/1922; Crown copyright expired; Google scan of a public-domain book)",
        "attribution": "H.M. Nautical Almanac Office",
        "note": "Read firsthand 2026-11-14 (mop-up-252 Pass C). Contents list 'Times, Standard -- 596'. Preface by P. H. Cowell dated July 1919. p. 596 verbatim: 'The following Standard Times, referred to the Meridian of Greenwich, have been adopted for railway and other purposes: --' and the 2h 0m E entry '(East Europe). -- Roumania, Bulgaria, Turkey, Greece.' Caveat: whole-hour railway-zone table with country groupings; no LMT entries; cannot distinguish civil LMT from civil +2 and cannot narrow the civil +2 bracket (1915-05-29, 1919-04-09].",
    },
}

# Registry note/title amendments (footer confirmations + refutation record).
TITLE_AMENDMENTS = {
    "src_mop44_rg4916": (
        "Resmi Gazete no. 4916, 19 Sep 1941, p. 1716: kararname 2/16595 "
        "(decided 15/9/1941) -- fall-back -1h at 24:00 the night of 19->20 "
        "Sep 1941 (later amended by 2/16616)"
    ),
}
NOTE_ADDENDA = {
    "src_mop44_rg4916": (
        " Mop-up-252: footer p. 1716 CONFIRMED (Pass A: the 1708 -> 1716 -> "
        "1724 footer sequence across RG 4916/4918 shows no dropped leading "
        "digit; global p. 1716 now citable)."
    ),
    "src_mop44_rg4918": (
        " Mop-up-252: footer pp. 1724-1725 CONFIRMED (Pass A; sequence "
        "1708 -> 1716 -> 1724, no dropped digit)."
    ),
    "src_mop251_rg_negative_1940_46": (
        " Mop-up-252 CORRECTION: the 'probably in the unexamined RG 4627' "
        "hypothesis is REFUTED -- RG 4627 (2 Oct 1940) fetched in full is a "
        "clean negative for 2/14369 (see src_mop252_rg_negative_1940); "
        "2/14369 was recovered in RG 4618 (21 Sep 1940, pp. 14727-14728; "
        "see src_mop252_rg4618). Sep 1940 kararnameler were published out "
        "of number order, so elimination-by-bracketing is unsafe here."
    ),
}

SCOPE_NOTE_IZMIR = (
    " Mop-up-252: TERRITORIAL SCOPE DISPUTED -- this row's application to "
    "Izmir is unproven, not its date/hour (the ilan/press evidence for the "
    "dates is unchanged). Aydin is absent from Kiranlar's 1919 teblig list "
    "(14 places, BOA DH.I.UM 22-2/22 ek 1, Kiranlar p. 79); Kiranlar p. 82 "
    "says the post-Mar-1920 application may have been Istanbul-limited; "
    "Izmir was under Greek occupation May 1919-Sep 1922 and Greece ran "
    "EET +2 flat with no DST 1919-22. If divergent, Izmir was +2 flat "
    "from the occupation (or from the 1/2 Oct 1919 setback at latest) "
    "through 9 Sep 1922. Rows kept pending Smyrna-press / FEK evidence "
    "(see mop252-B findings); do not treat as settled."
)
SCOPE_NOTE_IZMIR_1922_END = (
    " Mop-up-252: TERRITORIAL SCOPE DISPUTED -- see the scope note on the "
    "other 1919-1922 izmir-tr rows. Caveat for this row: it postdates the "
    "9 Sep 1922 recapture of Izmir, so it could plausibly have applied "
    "even on the divergent reading."
)

ISTANBUL_1880_NOOP_NOTE = (
    "Mop-up-252: NO-OP cancelling the seed's 1879-12-31T22:04:08Z LMT->IMT "
    "row at the same instant. The 1880 step is UNATTESTED: no 1880 "
    "Istanbul timekeeping event exists in Wishnitzer 2010, Karagedikli "
    "2024, or Kiranlar 2006 (full texts read); '1880' is a generic "
    "Shanks/tzdata placeholder year and tzdata itself marks the row "
    "'Istanbul Mean Time?' with its own question mark. The IMT value "
    "7016s (+1:56:56) matches no contemporary civil witness -- Milne 1899 "
    "gives 6956s, and the 1915 Takvim-i Vekayi no. 2186 announcement (EET "
    "4m07s ahead of Istanbul noon) implies about 6953s (1:55:53), i.e. "
    "LMT. Istanbul therefore stayed on its LMT 6957s (+1:55:57) from the "
    "initial row until the disputed +2 row; the single-LMT-state note is "
    "also on the initial row. (src_wishnitzer2010; src_karagedikli2024; "
    "src_mop30_metu_horological.)"
)
IZMIR_1880_NOOP_NOTE = (
    "Mop-up-252: NO-OP cancelling the seed's 1879-12-31T22:04:08Z LMT->IMT "
    "row at the same instant. The 1880 step is UNATTESTED (see the "
    "istanbul-tr no-op note for the full reasoning: no 1880 event in "
    "Wishnitzer 2010, Karagedikli 2024, or Kiranlar 2006; '1880' is a "
    "generic Shanks/tzdata placeholder; tzdata marks the row 'Istanbul "
    "Mean Time?'). Doubly unattested for Izmir: no Izmir-specific basis "
    "for adopting Istanbul's IMT 7016s exists -- Izmir's own pre-+2 "
    "offset was its LMT 6514s (+1:48:34), which runs from the initial row "
    "until the disputed +2 row. (src_wishnitzer2010; src_karagedikli2024.)"
)

ISTANBUL_1910_NOOP_NOTE = (
    "Mop-up-252: NO-OP cancelling the seed's 1910-09-30T22:03:04Z IMT->EET "
    "row at the seed instant (the seed row asserted a switch from the "
    "unattested IMT 7016s). The disputed +2 adoption is re-anchored to "
    "the city's LMT 6957s in the correction row at 1910-09-30T22:04:03Z. "
    "Row stays disputed: no Takvim-i Vekayi notice, irade, or newspaper "
    "announcement found for a 1 Oct 1910 switch; true +2 adoption "
    "postdates May 1915 (bracket (13 Dec 1916, 9 Apr 1919])."
)
ISTANBUL_1910_CORRECTION_NOTE = (
    "Disputed annotation row (correction of the seed instant): no "
    "Takvim-i Vekayi notice, irade, or newspaper announcement found for "
    "a 1 Oct 1910 IMT->+2 switch. Counter-evidence: Takvim-i Vekayi 29 "
    "May 1915, Istanbul Port Authority time-ball announcement -- ball "
    "drop = 'noon in Eastern Europe', stated 4m07s ahead of Istanbul noon "
    "(= EET minus Istanbul LMT 1:55:52), i.e. Istanbul was still on LMT "
    "(about 1:55:53) in May 1915 (src_mop30_metu_horological). Mop-up-252 "
    "erratum to mop-up-251: 1:55:52 = 6952s, NOT 7012s (7012s = 1:56:52); "
    "the 1915 4m07s figure implies the pre-+2 offset was about 6953s, "
    "not the seed's IMT 1:56:56 (7016s). Related real instruments: "
    "Ottoman ratification of the 1913 Paris unification-of-time "
    "conference decisions (25 Tesrinievvel 1913, BOA MV 187/80 ek 1); "
    "the garp (+2)/sark (+3) two-zone scheme (BOA DH.I.UM E28/55 ek 4/3), "
    "whose Istanbul implementation is doubtful given the 1915 evidence. "
    "True +2 adoption postdates May 1915; date unresolved -- do not treat "
    "the seed instant as an adoption. Mop-up-44: window narrowed to "
    "(13 Dec 1916, 9 Apr 1919] -- Istanbul municipality memo (BOA MV "
    "204/86, 30 Tesrin-i Sani 1332 = 13 Dec 1916), cited in Wishnitzer "
    "2010, shows city-wide mean time still aspirational on that date; "
    "the 1919-04-09 DST ilan already assumes a +2 base "
    "(src_wishnitzer2010). TV no. 2186 (29 May 1915) time-ball citation "
    "confirmed via Karagedikli 2024 (src_karagedikli2024). Mop-up-252: "
    "the seed's 1880 LMT->IMT step is cancelled as unattested (no-op row "
    "at 1879-12-31T22:04:08Z), so the pre-+2 offset is the city's LMT "
    "6957s (+1:55:57); this row's at_utc is recomputed to preserve the "
    "1910-10-01 00:00 local reading (1910-10-01 00:00 minus 6957s = "
    "1910-09-30T22:04:03Z) and the seed instant is cancelled by the "
    "no-op at 1910-09-30T22:03:04Z. The garp/sark scheme (BOA DH.I.UM "
    "E28/55) was adopted 1913-14 for the official/technical sphere "
    "(railways, telegraph, observatory), not for civil clocks. "
    "zones.json Europe/Istanbul seed rows flagged for the seed-correction "
    "process (1880 row + 1910 offset_before 7016 -> 6952)."
)
IZMIR_1910_NOOP_NOTE = (
    "Mop-up-252: NO-OP cancelling the seed's 1910-09-30T22:03:04Z IMT->EET "
    "row at the seed instant (the seed row asserted a switch from the "
    "unattested IMT 7016s). The disputed +2 adoption is re-anchored to "
    "Izmir's own LMT 6514s in the correction row at "
    "1910-09-30T22:11:26Z. Row stays disputed: no Takvim-i Vekayi "
    "notice, irade, or newspaper announcement found for a 1 Oct 1910 "
    "switch; true +2 adoption postdates May 1915 (bracket (13 Dec 1916, "
    "9 Apr 1919])."
)
IZMIR_1910_CORRECTION_NOTE = (
    "Disputed annotation row (correction of the seed instant): no "
    "Takvim-i Vekayi notice, irade, or newspaper announcement found for "
    "a 1 Oct 1910 IMT->+2 switch. The 1915 4m07s figure is an Istanbul "
    "witness only (Takvim-i Vekayi 29 May 1915 time-ball announcement; "
    "src_mop30_metu_horological) and is not Izmir evidence; Izmir's "
    "pre-+2 offset is its own LMT 6514s (+1:48:34). Mop-up-252 erratum to "
    "mop-up-251: 1:55:52 = 6952s, NOT 7012s (7012s = 1:56:52). Related "
    "real instruments: Ottoman ratification of the 1913 Paris "
    "unification-of-time conference decisions (25 Tesrinievvel 1913, BOA "
    "MV 187/80 ek 1); the garp (+2)/sark (+3) two-zone scheme (BOA "
    "DH.I.UM E28/55 ek 4/3), adopted 1913-14 for the official/technical "
    "sphere (railways, telegraph, observatory), not for civil clocks. "
    "True +2 adoption postdates May 1915; date unresolved -- do not treat "
    "the seed instant as an adoption. Mop-up-44: window narrowed to "
    "(13 Dec 1916, 9 Apr 1919] (BOA MV 204/86, 13 Dec 1916; the "
    "1919-04-09 DST ilan already assumes a +2 base; src_wishnitzer2010). "
    "Mop-up-252: the seed's 1880 LMT->IMT step is cancelled as unattested "
    "(no-op row at 1879-12-31T22:04:08Z; no Izmir-specific basis for "
    "adopting Istanbul's IMT 7016s), so the pre-+2 offset is Izmir's LMT "
    "6514s; this row's at_utc is recomputed to preserve the 1910-10-01 "
    "00:00 local reading (1910-10-01 00:00 minus 6514s = "
    "1910-09-30T22:11:26Z) and the seed instant is cancelled by the "
    "no-op at 1910-09-30T22:03:04Z."
)

ROW_1940_10_05_NOTE = (
    "Bakanlar Kurulu kararnamesi 2/14369 (decided 13/9/1940), RG 4618 "
    "(21 Sep 1940, pp. 14727-14728): '5 birincitesrin 1940 i 6 "
    "birincitesrin 1940 a baglayan gece saat 24 den itibaren yaz saatine "
    "nihayet verilecek ve butun memleket dahilinde saatler bir saat geri "
    "alinacaktir' -- 'saat 24' hour clause read verbatim; fall-back at "
    "24:00 the night of Sat 5 -> Sun 6 Oct 1940. An 'ek' to 2/13786, "
    "enacting Koordinasyon Heyeti Karar no. 56. Mop-up-252: RG ref "
    "recovered (mop-251 C had only 'probable RG 4627 by elimination' -- "
    "RG 4627 fetched in full is a clean negative). Replicates the seed "
    "instant; raises it probable -> certain."
)

# Izmir 1919-1922 rows to flag disputed on territorial scope.
IZMIR_SCOPE_ROWS = [
    "1919-04-09T21:00:00Z",
    "1919-10-01T20:00:00Z",
    "1920-02-29T21:00:00Z",
    "1920-03-27T22:00:00Z",
    "1920-10-24T21:00:00Z",
    "1920-10-31T21:00:00Z",
    "1921-03-14T21:00:00Z",
    "1921-04-02T22:00:00Z",
    "1921-10-02T21:00:00Z",
    "1921-10-31T21:00:00Z",
    "1922-03-14T22:00:00Z",
    "1922-03-25T22:00:00Z",
    "1922-10-07T21:00:00Z",
    "1922-10-31T21:00:00Z",
]


def find_row(city, at_utc):
    for r in city["overrides"]:
        if r["at_utc"] == at_utc:
            return r
    return None


def replace_row(city, at_utc, new_row):
    ovs = city["overrides"]
    for i, r in enumerate(ovs):
        if r["at_utc"] == at_utc:
            ovs[i] = new_row
            return
    raise AssertionError(f"row {at_utc} not found in {city.get('name')}")


def main():
    cities_path = os.path.join(DB, "data", "cities.json")
    registry_path = os.path.join(DB, "sources", "registry.json")
    zones_path = os.path.join(DB, "data", "zones.json")

    cities = load_json(cities_path)
    registry = load_json(registry_path)
    zones = load_json(zones_path)
    n_keys_before = len(cities)
    n_sources_before = len(registry)

    # --- 1. Registry: new sources + amendments ---
    for sid, src in NEW_SOURCES.items():
        assert sid not in registry, f"registry already has {sid}"
        registry[sid] = src
    for sid, title in TITLE_AMENDMENTS.items():
        assert sid in registry, f"missing registry entry {sid}"
        registry[sid]["title"] = title
    for sid, add in NOTE_ADDENDA.items():
        assert sid in registry, f"missing registry entry {sid}"
        registry[sid]["note"] = registry[sid].get("note", "") + add
    print(f"registry: {n_sources_before} -> {len(registry)} sources")

    # --- 2. Istanbul ---
    ist = cities["istanbul-tr"]
    # 1879 row -> no-op at same instant
    old = find_row(ist, "1879-12-31T22:04:08Z")
    assert old is not None and old["offset_before_s"] == 6957 and old["offset_after_s"] == 7016
    replace_row(ist, "1879-12-31T22:04:08Z", {
        "at_utc": "1879-12-31T22:04:08Z",
        "offset_before_s": 6957, "offset_after_s": 6957,
        "abbr_before": "LMT", "abbr_after": "LMT",
        "kind": "lmt", "source": "src_wishnitzer2010",
        "certainty": "probable", "note": ISTANBUL_1880_NOOP_NOTE,
    })
    # 1910 row -> no-op at seed instant + correction row
    old = find_row(ist, "1910-09-30T22:03:04Z")
    assert old is not None and old["offset_before_s"] == 7016 and old["certainty"] == "disputed"
    replace_row(ist, "1910-09-30T22:03:04Z", {
        "at_utc": "1910-09-30T22:03:04Z",
        "offset_before_s": 6957, "offset_after_s": 6957,
        "abbr_before": "LMT", "abbr_after": "LMT",
        "kind": "standard", "source": "src_mop30_kiranlar2006",
        "certainty": "disputed", "note": ISTANBUL_1910_NOOP_NOTE,
    })
    assert find_row(ist, "1910-09-30T22:04:03Z") is None
    ist["overrides"].append({
        "at_utc": "1910-09-30T22:04:03Z",
        "offset_before_s": 6957, "offset_after_s": 7200,
        "abbr_before": "LMT", "abbr_after": "EET",
        "kind": "standard", "source": "src_mop30_kiranlar2006",
        "certainty": "disputed", "note": ISTANBUL_1910_CORRECTION_NOTE,
    })
    # 1940-10-05 replicating row
    assert find_row(ist, "1940-10-05T21:00:00Z") is None
    ist["overrides"].append({
        "at_utc": "1940-10-05T21:00:00Z",
        "offset_before_s": 10800, "offset_after_s": 7200,
        "abbr_before": "EEST", "abbr_after": "EET",
        "kind": "dst", "source": "src_mop252_rg4618",
        "certainty": "certain", "note": ROW_1940_10_05_NOTE,
    })
    # initial-row note extension
    init = find_row(ist, "-9999-01-01T00:00:00Z")
    assert init is not None
    init["note"] += (
        " Mop-up-252: the seed's 1880 LMT->IMT step (1879-12-31T22:04:08Z) "
        "is cancelled as unattested (no-op row at that instant), so this "
        "single LMT state 6957s (+1:55:57) runs from here until the "
        "disputed +2 row."
    )
    ist["overrides"].sort(key=lambda r: r["at_utc"])

    # --- 3. Izmir ---
    izm = cities["izmir-tr"]
    old = find_row(izm, "1879-12-31T22:04:08Z")
    assert old is not None and old["offset_before_s"] == 6514 and old["offset_after_s"] == 7016
    replace_row(izm, "1879-12-31T22:04:08Z", {
        "at_utc": "1879-12-31T22:04:08Z",
        "offset_before_s": 6514, "offset_after_s": 6514,
        "abbr_before": "LMT", "abbr_after": "LMT",
        "kind": "lmt", "source": "src_wishnitzer2010",
        "certainty": "probable", "note": IZMIR_1880_NOOP_NOTE,
    })
    old = find_row(izm, "1910-09-30T22:03:04Z")
    assert old is not None and old["offset_before_s"] == 7016 and old["certainty"] == "disputed"
    replace_row(izm, "1910-09-30T22:03:04Z", {
        "at_utc": "1910-09-30T22:03:04Z",
        "offset_before_s": 6514, "offset_after_s": 6514,
        "abbr_before": "LMT", "abbr_after": "LMT",
        "kind": "standard", "source": "src_mop30_kiranlar2006",
        "certainty": "disputed", "note": IZMIR_1910_NOOP_NOTE,
    })
    assert find_row(izm, "1910-09-30T22:11:26Z") is None
    izm["overrides"].append({
        "at_utc": "1910-09-30T22:11:26Z",
        "offset_before_s": 6514, "offset_after_s": 7200,
        "abbr_before": "LMT", "abbr_after": "EET",
        "kind": "standard", "source": "src_mop30_kiranlar2006",
        "certainty": "disputed", "note": IZMIR_1910_CORRECTION_NOTE,
    })
    assert find_row(izm, "1940-10-05T21:00:00Z") is None
    izm["overrides"].append({
        "at_utc": "1940-10-05T21:00:00Z",
        "offset_before_s": 10800, "offset_after_s": 7200,
        "abbr_before": "EEST", "abbr_after": "EET",
        "kind": "dst", "source": "src_mop252_rg4618",
        "certainty": "certain", "note": ROW_1940_10_05_NOTE,
    })
    init = find_row(izm, "-9999-01-01T00:00:00Z")
    assert init is not None
    init["note"] += (
        " Mop-up-252: the seed's 1880 LMT->IMT step (1879-12-31T22:04:08Z) "
        "is cancelled as unattested (no-op row at that instant), so this "
        "single LMT state 6514s (+1:48:34) runs from here until the "
        "disputed +2 row."
    )
    # flag 1919-1922 rows disputed on territorial scope
    for at in IZMIR_SCOPE_ROWS:
        r = find_row(izm, at)
        assert r is not None, f"izmir row {at} missing"
        assert "Mop-up-252" not in r["note"], f"already flagged {at}"
        r["certainty"] = "disputed"
        r["note"] += SCOPE_NOTE_IZMIR_1922_END if at == "1922-10-31T21:00:00Z" else SCOPE_NOTE_IZMIR
    izm["overrides"].sort(key=lambda r: r["at_utc"])

    # --- 4. City-key count guard + write ---
    assert len(cities) == n_keys_before, "city-key count changed!"
    dump_json(cities_path, cities)
    dump_json(registry_path, registry)
    print(f"cities keys: {n_keys_before} (unchanged); sources: {len(registry)}")

    # --- 5. Merged-chain check for the two touched cities ---
    zone = zones["Europe/Istanbul"]["transitions"]
    for key in ("istanbul-tr", "izmir-tr"):
        city = cities[key]
        by_instant = {t["at_utc"]: t for t in zone}
        for ov in city["overrides"]:
            by_instant[ov["at_utc"]] = ov
        merged = [by_instant[k] for k in sorted(by_instant)]
        assert merged[0]["at_utc"].startswith("-9999"), key
        prev_after = None
        for t in merged:
            if prev_after is not None:
                assert t["offset_before_s"] == prev_after, (
                    f"{key} chain break at {t['at_utc']}: "
                    f"before {t['offset_before_s']} != prev after {prev_after}"
                )
            prev_after = t["offset_after_s"]
        print(f"merged chain {key}: {len(merged)} rows, 0 breaks")

    # --- 6. CHANGELOG 0.293.0 at top ---
    cl_path = os.path.join(DB, "CHANGELOG.md")
    with open(cl_path, encoding="utf-8") as f:
        old_cl = f.read()
    entry = (
        "## [0.293.0] - 2026-11-14\n\n"
        "Mop-up-252 (Turkey pre-1978 follow-through from mop-up-251) via "
        "coordinator + 3 text-tier passes, all primary/PD/facts-only. 819 "
        "cities (+0), 2053 sources (+4), 24 city rows changed/added, validate "
        "13/13, 0 merged-chain breaks. HEADLINE — 2/14369 RECOVERED in RG "
        "4618 (21 Sep 1940, pp. 14727-14728; Koordinasyon Heyeti Karar 56, "
        "'saat 24' hour clause now CERTAIN, instant 1940-10-05T21:00Z "
        "unchanged); mop-251's 'probable RG 4627 by elimination' REFUTED "
        "(4627 is a clean negative; Sep 1940 kararnameler were published "
        "out of number order, so elimination-by-bracketing is unsafe in "
        "this window). 1880 LMT->IMT step DEBUNKED: no 1880 Istanbul "
        "timekeeping event in Wishnitzer 2010, Karagedikli 2024, or "
        "Kiranlar 2006; '1880' is a generic Shanks/tzdata placeholder and "
        "tzdata marks the row 'Istanbul Mean Time?' — encoded as no-op "
        "cancellations at the seed instant on istanbul-tr (6957->6957) and "
        "izmir-tr (6514->6514), with the disputed 1910 rows re-anchored to "
        "each city's LMT (no-op at the seed instant + correction row at "
        "1910-09-30T22:04:03Z Istanbul / 22:11:26Z Izmir, preserving the "
        "1910-10-01 00:00 local reading). ARITHMETIC ERRATUM to mop-251: "
        "1:55:52 = 6952s, NOT 7012s — struck in the 1910-row notes; the "
        "1915 4m07s evidence implies about 6953s, i.e. Istanbul was still "
        "on LMT (not IMT) in May 1915. The 6952s re-anchoring alternative "
        "was rejected (5s spread below source precision). Izmir 1919-22 "
        "flagged DISPUTED on territorial scope (14 rows): Aydin absent "
        "from the 1919 teblig list, Kiranlar p. 82 suggests post-Mar-1920 "
        "application may have been Istanbul-limited, Greece ran EET +2 "
        "flat with no DST 1919-22 under occupation — nothing encoded on "
        "the divergence itself. 1942 hour NOT certified (Ulus headline is "
        "date-only; instant stays probable). 3/5049 still unrecovered "
        "after 6 more negative probes (cumulative 8); prime suspects "
        "6482/6484/6486 need the live-browser leg. BNA 1917/18/19 clean "
        "negative firsthand; 1922 volume read (Turkey +2, railway-zone "
        "table, p. 596) — cannot narrow the civil +2 bracket "
        "(1915-05-29, 1919-04-09], unchanged. RG 4916 p. 1716 and RG 4918 "
        "pp. 1724-1725 footers CONFIRMED; RG 4670/5066 pages still "
        "unverified. zones.json Europe/Istanbul seed rows flagged for the "
        "seed-correction process (1880 row + 1910 offset_before 7016 -> "
        "6952); zones.json NOT hand-edited. Small towns: none — all "
        "instruments territory-wide. Findings: hidden_files/mop252-A/B/C-"
        "findings.json, mop252-summary.json; encoder: tools/mop252_encode.py.\n\n"
    )
    assert old_cl.startswith("## [0.292.0]"), "unexpected CHANGELOG head"
    with open(cl_path, "w", encoding="utf-8") as f:
        f.write(entry + old_cl)
    print("CHANGELOG 0.293.0 written at top")

    # --- 7. Regenerate ATTRIBUTIONS.md from the registry ---
    sys.path.insert(0, os.path.join(DB, "tools"))
    import compile_tzdata

    compile_tzdata.regenerate_attributions(DB)
    print("ATTRIBUTIONS.md regenerated")

    # --- 8. research_progress.json: complete mop-up-252, clear lock ---
    prog_path = os.path.join(DB, "research_progress.json")
    prog = load_json(prog_path)
    assert prog.get("current") == "mop-up-252", "lock mismatch"
    prog["completed"].append({
        "id": "mop-up-252",
        "date": "2026-11-14",
        "summary": (
            "Mop-up-252 (Turkey pre-1978 follow-through) via coordinator + 3 "
            "text-tier passes, all primary/PD/facts-only. 819 cities (+0), "
            "2053 sources (+4), 24 city rows changed/added, validate 13/13, "
            "0 merged-chain breaks. HEADLINE — 2/14369 RECOVERED in RG 4618 "
            "(21 Sep 1940, pp. 14727-14728; 'saat 24' certain, instant "
            "1940-10-05T21:00Z unchanged); mop-251's 'probable RG 4627' "
            "REFUTED (4627 clean negative). 1880 LMT->IMT step DEBUNKED "
            "(no 1880 event in Wishnitzer/Karagedikli/Kiranlar; Shanks "
            "placeholder; tzdata '?') — no-op cancellations on istanbul-tr "
            "(6957->6957) + izmir-tr (6514->6514) at the seed instant, "
            "disputed 1910 rows re-anchored to city LMTs (no-op + "
            "correction 1910-09-30T22:04:03Z / 22:11:26Z). ERRATUM: 1:55:52 "
            "= 6952s, NOT 7012s; Istanbul still on LMT (not IMT) May 1915. "
            "Izmir 1919-22 flagged DISPUTED on territorial scope (14 rows; "
            "Aydin absent from 1919 teblig list; Greece +2 flat, no DST, "
            "under occupation). 1942 hour NOT certified (Ulus date-only). "
            "3/5049 still open (8 cumulative negatives; 6482/6484/6486 "
            "live-browser leg). BNA 1917/18/19 clean negative; NA 1922 p. "
            "596 read (Turkey +2, railway table). RG 4916/4918 footers "
            "CONFIRMED; 4670/5066 unverified. Europe/Istanbul seed rows "
            "flagged for seed-correction. CHANGELOG 0.293.0."
        ),
    })
    prog["current"] = None
    prog.pop("current_started_at", None)
    prog["updated"] = "2026-11-14"
    dump_json(prog_path, prog)
    print("research_progress.json: mop-up-252 completed, lock cleared")


if __name__ == "__main__":
    main()
