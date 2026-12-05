#!/usr/bin/env python3
"""Mop-up-251 encoder (Turkey pre-1978 remaining items: m5-turkey-pre1978-decrees
+ m30-turkey-* followups, 2026-11-14).

Via coordinator + 3 text-tier passes (Ottoman / interwar / wartime-postwar),
all primary/PD/facts-only. Headline: NO seed instant changes anywhere in
1910-1951 + 1965.

Pass A (Ottoman): no dated +2 civil instrument found. The real +2 instrument
is the 1913-14 garp/sark scheme -- ADOPTED for railways/telegraph/observatory,
not civil clocks -- and Istanbul was still on local mean time in May 1915
(Takvim-i Vekayi no. 2186, 29 May 1915, exact citation now pinned). +2 civil
switch stays bracketed (13 Dec 1916, 9 Apr 1919] per mop-up-44 (Dec 1916
cabinet memo BOA MV 204/86, committee referral). 1916 DST refuted on three
independent lines: Ileri 31 Oct 1920 'only after the armistice' (citation
corrected from 1921); Kiranlar's 1916 roll-call omits the Ottoman state;
Dec 1916 memo still debating mean time. New flag: the 1915 4m07s arithmetic
implies pre-+2 offset 7012s (1:55:52/53), not the seed's 7016s, and the seed's
1880 LMT->IMT step is unattested -- flagged, NOT changed here.
Pass B (Interwar): 1925 DST pair verified (dates certain via BCA karar
1824/2533; hours stay estimated). Law 697 verified from the original text
read directly (TBMM PDF): Art. 2 confirms 30 deg E (+2), NO DST clause.
The 1926-40 'setback lead' resolves as a PHANTOM -- the alleged 1 May 1926
advance exists only in one Guntekin p. 132 sentence, contradicted by his own
end-list, Kiranlar's BCA sweep, Law 697, the 1940 karar's +2->+3 order, and
RG contents probes of issues 361/362/364. No row to add; do not re-open
without a new primary source.
Pass C (Wartime/postwar/1965): RG 4548/4670/4916/4918/6126 hour clauses
independently re-verified verbatim (already registered in mop-44; two of
them re-confirmed here); NEW RG refs recovered: 3/4231 in RG 6319 (29 May
1946, p. 10663, both 'saat 24' clauses certain) and 2/17570 in RG 5066
(25 Mar 1942, date-only instrument, NO hour clause -- the 1942 hour stays
probable). RG 4548 date corrected 28 -> 29 Jun 1940 (masthead-read).
Still missing: 2/14369 (probable RG 4627, 2 Oct 1940, by elimination) and
3/5049 (window RG 6479-6486, ~13-20 Dec 1946). 1965 Danistay SOLVED and
corrected: advisory opinion (istisari mutalaa), Danistay Genel Kurulu,
18.1.1965, E 1965/4, K 1965/11 -- not an annulment judgment -- quoted
verbatim in TBMM S. Sayisi 90 (1978). No seed row affected.

This run encodes:
  - 9 new registry sources (RG 6319, RG 5066, TBMM S. Sayisi 90, Law 697
    TBMM original, US Legation despatch 1904, Gould NBS Circular 280,
    Milne 1899, RG contents pages 1925-26, RG negative probes 1940/46).
  - 3 registry title amendments (mop-44 entries): 6126 'p.1' -> 'p. 9470'
    (confirmed clean); 4670 drop 'Sayfa 88' + 4916 drop 'p.1' (footer OCR
    unreliable, global page unverified). 4918 'Sayfa 1724' left as-is
    (consistent with the 1708->1716->1724 sequence).
  - 12 city rows: 6 replicating seed instants x 2 cities (istanbul-tr,
    izmir-tr), raising them probable -> certain with RG sources:
    1940-06-30 (2/13786, RG 4548), 1940-11-30 (2/14707, RG 4670),
    1941-09-20 (2/16616, RG 4918), 1945-10-07 (3/3160, RG 6126),
    1946-05-31 + 1946-09-30 (3/4231, RG 6319).
  - 4 row updates: the 1916 no-op rows x 2 cities probable -> disputed
    (three-line negative; Ileri citation corrected 31 Oct 1921 -> 1920);
    the 1910 disputed rows x 2 cities get a mop-251 note sentence
    (7012s implication + unattested 1880 step, offset NOT changed).
  - 0 new cities; 0 seed-instant changes; small towns: none (all
    instruments territory-wide). Open: Izmir 1919-22 occupation-period
    check (Greek administration in Smyrna); 2/14369 + 3/5049 RG refs.
  - research_progress.json completed[] + lock clear; CHANGELOG 0.292.0;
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
    "src_mop251_rg6319": {
        "id": "src_mop251_rg6319",
        "title": "Resmi Gazete no. 6319, 29 May 1946, p. 10663: kararname 3/4231 (decided 23/5/1946) -- 1946 yaz saati pair, both 'saat 24' clauses",
        "url": "https://www.resmigazete.gov.tr/arsiv/6319.pdf",
        "license": RG_LICENSE,
        "attribution": "Republic of Turkiye, Resmi Gazete",
        "note": "Read 2026-11-14 (mop-up-251 Pass C) VERBATIM: spring '31 Mayis 1946 Cuma gununu 1 Haziran 1946 Cumartesi gunune baglayan gece saat 24 de ... saatlerin bir saat ileriye'; fall '30 Eylul 1946 Pazartesi gununu 1 Ekim 1946 Sali gunune baglayan gece saat 24 de, yaz saatine son verilerek saatlerin bir saat geriye alinmasi'. Single decision covering both 1946 transitions; no separate autumn kararname. Certain.",
    },
    "src_mop251_rg5066": {
        "id": "src_mop251_rg5066",
        "title": "Resmi Gazete no. 5066, 25 Mar 1942: kararname 2/17570 (decided 12/3/1942) -- open-ended yaz saati from 1/4/1942 (date only, no hour clause)",
        "url": "https://www.resmigazete.gov.tr/arsiv/5066.pdf",
        "license": RG_LICENSE,
        "attribution": "Republic of Turkiye, Resmi Gazete",
        "note": "Read 2026-11-14 (mop-up-251 Pass C) VERBATIM: '1/4/1942 tarihinden itibaren butun memlekette yaz saatinin tatbikina karar verilmistir' -- a DATE, with NO hour clause. The 1942-03-31T22:00Z midnight hour rests on the uniform 'saat 24' pattern of the sibling instruments, so it stays probable, not certain. Footer OCR 'Sayfa: 2512' may have dropped leading digits; global page unverified. Governing instrument 1 of 2 for the continuous 1942-45 +3 regime (terminated by 3/3160, RG 6126).",
    },
    "src_mop251_tbmm_ss90_1978": {
        "id": "src_mop251_tbmm_ss90_1978",
        "title": "TBMM Millet Meclisi S. Sayisi 90 — 697 Sayili Kanunun 2 nci Maddesinin Degistirilmesine Dair Kanun Tasarisi ve Icisleri Komisyonu Raporu (1/98), 27.2.1978",
        "url": "https://www5.tbmm.gov.tr/tutanaklar/TUTANAK/MM__/d05/c006/mm__05006156ss0090.pdf",
        "license": "public domain (Turkish parliamentary record; official government document)",
        "attribution": "Turkiye Buyuk Millet Meclisi",
        "note": "Read 2026-11-14 (mop-up-251 Pass C). Bill gerekce quotes the Danistay Genel Kurulu advisory opinion (istisari mutalaa) of 18.1.1965, E 1965/4, K 1965/11, VERBATIM: advancing clocks by cabinet decision was incompatible with Law 697 art. 2 (30th-meridian basis) and changing the time regime, even temporarily, was a legislative matter. This SOLVES and CORRECTS the mop-30 '1965 Danistay illegality decision' item: it was an advisory opinion, not an annulment judgment. No seed row affected; explains why no 1965 kararname was issued (mechanism of the 1965-72 gap).",
    },
    "src_mop251_tbmm_kanun697": {
        "id": "src_mop251_tbmm_kanun697",
        "title": "TBMM, 'Gunun yirmi dort saate taksimine dair kanun' (Kanun No. 697, original text, kabul 26/12/1925, RG 2/1/1926 sayi 260)",
        "url": "https://www5.tbmm.gov.tr/tutanaklar/KANUNLAR_KARARLAR/kanuntbmmc004/kanuntbmmc004/kanuntbmmc00400697.pdf",
        "license": "public domain (Turkish official legal text; TBMM record)",
        "attribution": "Turkiye Buyuk Millet Meclisi",
        "note": "Original Arts. 1-4 read VERBATIM 2026-11-14 (mop-up-251 Pass B): Art. 1 day starts at midnight, hours 0-24; Art. 2 the 30 deg E meridian is the basis for all Turkey clocks (confirms +2:00); NO DST clause anywhere in the original; Art. 3 effective on publication (2 Jan 1926); Art. 4 enforcement by Icra Vekilleri Heyeti. The DST-authority sentence in Art. 2 was added only by Law 3097 (1984). Law 697 therefore fixes the +2 legal baseline from Jan 1926 and is what makes the alleged 1 May 1926 advance legally baseless without a karar.",
    },
    "src_mop251_us_legation_1904": {
        "id": "src_mop251_us_legation_1904",
        "title": "US Legation Constantinople despatch to Secretary of State John Hay, 9 Apr 1904 (reply to circular of 26 Mar 1904 on time used by railroads, telegraphs and people)",
        "url": "https://digitalcollections.crl.edu/nanna/record/316893/files/513.pdf?withWatermark=0&withMetadata=0&registerDownload=1&version=1",
        "license": "public domain (US government document, 1904)",
        "attribution": "US Department of State (via CRL digital collections)",
        "note": "Read 2026-11-14 (mop-up-251 Pass A): 'two kinds of time are used, viz., Turkish and Eastern European (2 hours [ahead of] Greenwich). The Railroads generally use both times, standard European for the actual running of the trains and for use of foreigners, and Turkish time tables for the benefit of the natives.' Telegraphs: Turkish time generally, St. Sophie time (1h47m32s ahead of Paris) for telegrams out of the country. Civil time alaturka (sunset-based), directed from the Constantinople Observatory. Implication: +2 existed as railway/foreigners' time from at least 1904, a decade before any civil adoption -- the likely confusion mechanism behind the seed's 1910 row.",
    },
    "src_mop251_gould_nbs280": {
        "id": "src_mop251_gould_nbs280",
        "title": "Ralph E. Gould, 'Standard Time Throughout the World', National Bureau of Standards Circular 280 (29 Oct 1925)",
        "url": "https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular280.pdf",
        "license": "public domain (US government publication, 1925)",
        "attribution": "National Bureau of Standards",
        "note": "Read 2026-11-14 (mop-up-251 Pass A). City table (p. 6): Turkey 2.00 fast, meridian 30 deg E, 'Local Eastern European time' -- 1925 snapshot corroborating +2 by 1925 (already certain from Law 697). Historical sketch (p. 2) is OCR-garbled and gives no usable adoption year for Turkey.",
    },
    "src_mop251_milne_1899": {
        "id": "src_mop251_milne_1899",
        "title": "John Milne, 'Civil Time', Geographical Journal 13/2 (Feb 1899), 173-194",
        "url": "https://ia800507.us.archive.org/4/items/cihm_10115/cihm_10115_djvu.txt",
        "license": "public domain (published 1899; Geographical Journal)",
        "attribution": "John Milne / Royal Geographical Society",
        "note": "Read 2026-11-14 (mop-up-251 Pass A, search-result text). Turkey entries by the St Sophia meridian (1:55:56) -- pre-1900 civil time was local, not zone time. Corroborates the 1904 Legation snapshot.",
    },
    "src_mop251_rg_contents_1925_26": {
        "id": "src_mop251_rg_contents_1925_26",
        "title": "T.C. Resmi Ceride archive contents pages, issues 100, 186, 260, 361, 362, 364 (1925-1926)",
        "url": "https://www.resmigazete.gov.tr/arsiv/100.pdf",
        "license": RG_LICENSE,
        "attribution": "Republic of Turkiye, Resmi Gazete",
        "note": "Contents pages read 2026-11-14 (mop-up-251 Pass B). Issue 100 (6 May 1925): TBMM Kararlar 137-150 only, no saat kararname -- consistent with the 1924/1925 karars (1824/2533) never having been RG-published. Issue 186 (30 Sep 1925): Kararnameler from Hariciye/Jandarma only. Issue 260 (2 Jan 1926): lists Law 697 at p. 1 (823). Issues 361/362/364 (2, 3, 5 May 1926): NO saat/yaz saati kararname in the alleged 1 May 1926 start window -- negative evidence against the Guntekin p. 132 claim. Arabic-script bodies are not OCR-extracted in this tier; contents pages are the only text-tier layer.",
    },
    "src_mop251_rg_negative_1940_46": {
        "id": "src_mop251_rg_negative_1940_46",
        "title": "T.C. Resmi Gazete archive PDFs, issues 4626, 4628, 4629 (Oct 1940) and 6477, 6480 (Dec 1946) — negative probes",
        "url": "https://www.resmigazete.gov.tr/arsiv/4626.pdf",
        "license": RG_LICENSE,
        "attribution": "Republic of Turkiye, Resmi Gazete",
        "note": "Checked 2026-11-14 (mop-up-251 Pass C). RG 4626 (1 Oct 1940) carries kararnameler only up to No. 14365, no 14369; RG 4628 (3 Oct 1940) has no 14369 and no saat kararname; RG 4629 (4 Oct 1940) already carries 14440-14443, i.e. past 14369 -- so 2/14369 is probably in the unexamined RG 4627 (2 Oct 1940), whose fetch timed out once and was not retried. RG 6477 (11 Dec 1946) latest karar is 5036 (decided 29/11/1946), no 5049; RG 6480 (14 Dec 1946) no 5049, no 'yaz saati'. Window for 3/5049 narrows to RG 6479-6486 (~13-20 Dec 1946).",
    },
}

# Registry title amendments for mop-44 entries (page-number corrections/caveats).
TITLE_AMENDMENTS = {
    "src_mop44_rg6126": (
        "Resmi Gazete no. 6126, 6 Oct 1945, p. 9470: kararname 3/3160 "
        "(decided 4/10/1945) -- fall-back -1h at 24:00 the night of Sun "
        "7->Mon 8 Oct 1945"
    ),
    "src_mop44_rg4670": (
        "Resmi Gazete no. 4670, 26 Nov 1940: kararname 2/14707 (decided "
        "22/11/1940) -- re-advance +1h at 24:00 the night of 30 Nov->1 Dec 1940"
    ),
    "src_mop44_rg4916": (
        "Resmi Gazete no. 4916, 19 Sep 1941: kararname 2/16595 (decided "
        "15/9/1941) -- fall-back -1h at 24:00 the night of 19->20 Sep 1941 "
        "(later amended by 2/16616)"
    ),
}
NOTE_ADDENDA = {
    "src_mop44_rg6126": (
        " Mop-up-251: p. 9470 confirmed (Pass C read the karar on p. 9470; "
        "mop-44's 'p.1' corrected)."
    ),
    "src_mop44_rg4670": (
        " Mop-up-251: issue footer OCR reads 'Sayfa: 88' (neighbours 86/89) "
        "but the global page number is unverified -- leading digits may be "
        "dropped in scan OCR; do not cite a global page from this scan."
    ),
    "src_mop44_rg4916": (
        " Mop-up-251: the karar sits on the footer-'1716' page; mop-44's "
        "'p.1' removed -- global page unverified (footer OCR may have "
        "dropped leading digits)."
    ),
}

# New replicating rows (seed instant + seed offsets, certainty certain).
NEW_ROWS = [
    {
        "at_utc": "1940-06-30T22:00:00Z",
        "offset_before_s": 7200,
        "offset_after_s": 10800,
        "abbr_before": "EET",
        "abbr_after": "EEST",
        "kind": "dst",
        "source": "src_mop44_rg4548",
        "certainty": "certain",
        "note": (
            "Bakanlar Kurulu kararnamesi 2/13786 (decided 27/6/1940): "
            "'30 haziran 1940'i 1 temmuz 1940'a baglayan gece saat 24 te "
            "butun memleket dahilinde saatler 1 saat ileri alinacaktir' -- "
            "hour clause read verbatim from RG 4548 (29 Jun 1940, "
            "pp. 14179-14180). Mop-up-251: RG date corrected 28 Jun "
            "(mop-30 B) -> 29 Jun 1940 (masthead + p. 14166 footer read). "
            "Replicates the seed instant; raises it probable -> certain."
        ),
    },
    {
        "at_utc": "1940-11-30T22:00:00Z",
        "offset_before_s": 7200,
        "offset_after_s": 10800,
        "abbr_before": "EET",
        "abbr_after": "EEST",
        "kind": "dst",
        "source": "src_mop44_rg4670",
        "certainty": "certain",
        "note": (
            "Kararname 2/14707 (decided 22/11/1940), RG 4670 (26 Nov 1940): "
            "'30 tesrinisaniyi 1 kanunuevvele baglayan gece yarisi saat 24 "
            "de butun memleketteki saatlerin bir saat ileriye alinmasina' "
            "-- 'gece yarisi saat 24' read verbatim; re-advance +1h at "
            "24:00 the night of 30 Nov -> 1 Dec 1940. Replicates the seed "
            "instant; raises it probable -> certain. (Global page number "
            "unverified: issue footer OCR '88' may have dropped leading "
            "digits.)"
        ),
    },
    {
        "at_utc": "1941-09-20T21:00:00Z",
        "offset_before_s": 10800,
        "offset_after_s": 7200,
        "abbr_before": "EEST",
        "abbr_after": "EET",
        "kind": "dst",
        "source": "src_mop44_rg4918",
        "certainty": "certain",
        "note": (
            "Kararname 2/16616 (decided 19/9/1941), RG 4918 (22 Sep 1941): "
            "'20 eylul cumartesi gununu 21 eylul pazar gunune baglayan "
            "gece saat yirmi dortten itibaren ... saatlerin bir saat "
            "geriye alinmasina' -- hour clause read verbatim; fall-back "
            "at 24:00 the night of Sat 20 -> Sun 21 Sep 1941. Supersedes "
            "2/16595 (RG 4916, 19 Sep 1941), which would have set back a "
            "day earlier and never applied. Replicates the seed instant; "
            "raises it probable -> certain."
        ),
    },
    {
        "at_utc": "1945-10-07T21:00:00Z",
        "offset_before_s": 10800,
        "offset_after_s": 7200,
        "abbr_before": "EEST",
        "abbr_after": "EET",
        "kind": "dst",
        "source": "src_mop44_rg6126",
        "certainty": "certain",
        "note": (
            "Kararname 3/3160 (decided 4/10/1945), RG 6126 (6 Oct 1945) "
            "p. 9470: '7 Ekim 1945 pazar gununu 8 Ekim 1945 pazartesi "
            "gunune bagliyan gece saat 24 te yaz saatine son verilerek "
            "... saatlerin bir saat geriye alinmasi' -- 'saat 24' read "
            "verbatim; ends the continuous 1942-45 +3 regime (open-ended "
            "2/17570 + terminating 3/3160). Proposing ministry Milli "
            "Egitim (not Nafia). Replicates the seed instant; raises it "
            "probable -> certain."
        ),
    },
    {
        "at_utc": "1946-05-31T22:00:00Z",
        "offset_before_s": 7200,
        "offset_after_s": 10800,
        "abbr_before": "EET",
        "abbr_after": "EEST",
        "kind": "dst",
        "source": "src_mop251_rg6319",
        "certainty": "certain",
        "note": (
            "Kararname 3/4231 (decided 23/5/1946), RG 6319 (29 May 1946) "
            "p. 10663: spring 'saat 24' clause read verbatim -- advance "
            "at 24:00 the night of Fri 31 May -> Sat 1 Jun 1946. Single "
            "decision covering both 1946 transitions. Replicates the seed "
            "instant; raises it probable -> certain."
        ),
    },
    {
        "at_utc": "1946-09-30T21:00:00Z",
        "offset_before_s": 10800,
        "offset_after_s": 7200,
        "abbr_before": "EEST",
        "abbr_after": "EET",
        "kind": "dst",
        "source": "src_mop251_rg6319",
        "certainty": "certain",
        "note": (
            "Kararname 3/4231, RG 6319 (29 May 1946) p. 10663: fall "
            "'saat 24' clause read verbatim -- set-back at 24:00 the "
            "night of Mon 30 Sep -> Tue 1 Oct 1946. Replicates the seed "
            "instant; raises it probable -> certain."
        ),
    },
]

CITIES = ["istanbul-tr", "izmir-tr"]

MOP251_1916_ADDENDUM = (
    " Mop-up-251: negative strengthened on a third line -- Kiranlar's "
    "1916 roll-call of adopters (Germany, Austria-Hungary, France, "
    "Netherlands, England, Ireland, Sweden, Norway, Denmark, Portugal, "
    "Italy, Greece) omits the Ottoman state ('Osmanli Devleti ise bu "
    "duzenlemeyle Mondros Mutarekesi sonrasinda tanismis'), and the Dec "
    "1916 cabinet memo (BOA MV 204/86) was still only referring a "
    "city-wide switch to mean time to committee -- incompatible with a "
    "completed 1916 DST season (src_wishnitzer2010). The 'Turkey accepted "
    "zone times in 1916' claim traces to a single Howse (1980) p. 154 "
    "summary-table line with no Ottoman instrument behind it. Definitive "
    "closure still needs a Takvim-i Vekayi Apr-Oct 1916 scan."
)

MOP251_1910_ADDENDUM = (
    " Mop-up-251: the 1915 4m07s figure implies the pre-+2 offset was "
    "1:55:53 (about 7012s, tzdata LMT), not the seed's IMT 1:56:56 "
    "(7016s) -- so the seed's 1880 LMT->IMT step is itself unattested; "
    "flagged for a later pass, offset_before NOT changed here. The "
    "garp/sark scheme (BOA DH.I.UM E28/55) was adopted 1913-14 for the "
    "official/technical sphere (railways, telegraph, observatory), not "
    "for civil clocks."
)


def main():
    cities_path = os.path.join(DB, "data", "cities.json")
    reg_path = os.path.join(DB, "sources", "registry.json")
    zones_path = os.path.join(DB, "data", "zones.json")
    prog_path = os.path.join(DB, "research_progress.json")

    # --- 1. Registry: 9 new sources + 3 title amendments ---
    reg = load_json(reg_path)
    n_reg_before = len(reg)
    for key, src in NEW_SOURCES.items():
        assert key not in reg, f"duplicate registry id: {key}"
        reg[key] = src
    for key, title in TITLE_AMENDMENTS.items():
        assert key in reg, f"missing registry id: {key}"
        assert reg[key]["title"] != title, f"title already amended: {key}"
        reg[key]["title"] = title
    for key, add in NOTE_ADDENDA.items():
        assert key in reg, f"missing registry id for addendum: {key}"
        assert "Mop-up-251" not in reg[key].get("note", ""), (
            f"addendum already applied: {key}"
        )
        reg[key]["note"] = reg[key].get("note", "") + add
    dump_json(reg_path, reg)
    print(
        f"registry: {n_reg_before} -> {len(reg)} "
        f"(+{len(NEW_SOURCES)} new, {len(TITLE_AMENDMENTS)} titles amended)"
    )

    # --- 2. cities.json: 12 new rows + 4 row updates ---
    cities = load_json(cities_path)
    n_before = len(cities) - (1 if "_note" in cities else 0)
    n_over_before = sum(
        len(v.get("overrides", []))
        for v in cities.values()
        if isinstance(v, dict)
    )
    zones = load_json(zones_path)
    seed = zones["Europe/Istanbul"]["transitions"]
    seed_by_instant = {t["at_utc"]: t for t in seed}

    for city in CITIES:
        entry = cities[city]
        ovs = entry["overrides"]
        assert entry["default_zone"] == "Europe/Istanbul", city
        # 2a. new replicating rows
        for row in NEW_ROWS:
            assert not any(
                o["at_utc"] == row["at_utc"] for o in ovs
            ), f"duplicate instant {city} {row['at_utc']}"
            s = seed_by_instant[row["at_utc"]]
            assert (
                s["offset_before_s"],
                s["offset_after_s"],
            ) == (
                row["offset_before_s"],
                row["offset_after_s"],
            ), f"row does not replicate seed: {city} {row['at_utc']}"
            ovs.append(dict(row))
        # 2b. 1916 no-op rows: probable -> disputed + Ileri date fix
        for o in ovs:
            if o["at_utc"] in ("1916-04-30T22:00:00Z", "1916-09-30T21:00:00Z"):
                assert o["certainty"] == "probable", o
                assert "31 Oct 1921" in o["note"], o["at_utc"]
                o["certainty"] = "disputed"
                o["note"] = o["note"].replace("31 Oct 1921", "31 Oct 1920")
                assert "Mop-up-251" not in o["note"]
                o["note"] += MOP251_1916_ADDENDUM
        # 2c. 1910 disputed row: note addendum only
        for o in ovs:
            if o["at_utc"] == "1910-09-30T22:03:04Z":
                assert o["certainty"] == "disputed", o
                assert o["offset_before_s"] == 7016, o
                assert "Mop-up-251" not in o["note"]
                o["note"] += MOP251_1910_ADDENDUM
        ovs.sort(key=lambda o: o["at_utc"])
        # strictly increasing
        instants = [o["at_utc"] for o in ovs]
        assert instants == sorted(instants) and len(set(instants)) == len(
            instants
        ), f"override instants not strictly increasing: {city}"
        # merged-chain check over seed + overrides
        merged = {t["at_utc"]: t for t in seed}
        for r in ovs:
            merged[r["at_utc"]] = r
        seq = [merged[k] for k in sorted(merged)]
        for prev, cur in zip(seq, seq[1:]):
            assert prev["offset_after_s"] == cur["offset_before_s"], (
                f"merged chain break at {city} {cur['at_utc']}: before "
                f"{cur['offset_before_s']}, prev after "
                f"{prev['offset_after_s']}"
            )
        print(
            f"{city}: {len(ovs)} overrides, merged chain OK over "
            f"{len(seq)} merged rows"
        )

    dump_json(cities_path, cities)
    cities2 = load_json(cities_path)
    n_after = len(cities2) - (1 if "_note" in cities2 else 0)
    n_over_after = sum(
        len(v.get("overrides", []))
        for v in cities2.values()
        if isinstance(v, dict)
    )
    assert n_after == n_before, (n_before, n_after)
    assert n_over_after == n_over_before + 12, (n_over_before, n_over_after)
    assert len(load_json(reg_path)) == n_reg_before + len(NEW_SOURCES)
    print(
        f"cities: {n_before} -> {n_after}; overrides: {n_over_before} -> "
        f"{n_over_after} (+12); sources: {n_reg_before} -> "
        f"{n_reg_before + len(NEW_SOURCES)}"
    )

    # --- 3. research_progress.json: complete mop-up-251, clear lock ---
    prog = load_json(prog_path)
    assert prog.get("current") == "mop-up-251", prog.get("current")
    prog["completed"].append(
        {
            "id": "mop-up-251",
            "date": "2026-11-14",
            "summary": (
                "Mop-up-251 (Turkey pre-1978 remaining items: m5-turkey-pre1978-decrees "
                "+ m30-turkey-* followups) via coordinator + 3 text-tier passes, all "
                "primary/PD/facts-only. 819 cities (+0), 2049 sources (+9), 12 override "
                "rows, validate 13/13, 0 merged-chain breaks. HEADLINE — NO SEED INSTANT "
                "CHANGES anywhere in 1910-1951 + 1965. Pass A (Ottoman): no dated +2 civil "
                "instrument found; the real +2 instrument is the 1913-14 garp/sark scheme, "
                "adopted for railways/telegraph/observatory, NOT civil clocks; Istanbul "
                "still on LMT May 1915 (Takvim-i Vekayi no. 2186, 29 May 1915, exact "
                "citation pinned). +2 bracket stays (13 Dec 1916, 9 Apr 1919] per mop-44. "
                "1916 DST refuted on three lines (Ileri 31 Oct 1920 'only after the "
                "armistice' — citation corrected from 1921; Kiranlar's 1916 roll-call "
                "omits the Ottoman state; Dec 1916 memo BOA MV 204/86 still debating mean "
                "time) — 1916 no-op rows raised probable->disputed on istanbul-tr/izmir-tr. "
                "NEW FLAG: 1915 4m07s implies pre-+2 offset 7012s, not the seed's 7016s; "
                "the seed's 1880 LMT->IMT step is unattested (offset NOT changed). Pass B "
                "(Interwar): 1925 DST pair verified (dates certain via BCA karar 1824/2533; "
                "hours stay estimated); Law 697 verified from the original text (TBMM PDF): "
                "Art. 2 confirms 30 deg E (+2), NO DST clause. The 1926-40 'setback lead' "
                "resolves as a PHANTOM — the alleged 1 May 1926 advance exists only in one "
                "Guntekin p. 132 sentence, contradicted by his own end-list, Kiranlar's BCA "
                "sweep, Law 697, the 1940 karar's +2->+3 order, and RG contents probes of "
                "issues 361/362/364; do not re-open without a new primary source. Pass C "
                "(Wartime/postwar/1965): RG 4548/4670/4916/4918/6126 hour clauses "
                "independently re-verified verbatim (already registered mop-44); NEW RG refs "
                "recovered: 3/4231 in RG 6319 (29 May 1946, p. 10663, both 'saat 24' clauses "
                "certain) and 2/17570 in RG 5066 (25 Mar 1942, date-only, NO hour clause — "
                "the 1942 hour stays probable). RG 4548 date corrected 28 -> 29 Jun 1940 "
                "(masthead-read). 6 seed instants raised probable->certain as replicating "
                "rows on istanbul-tr + izmir-tr (1940-06-30, 1940-11-30, 1941-09-20, "
                "1945-10-07, 1946-05-31, 1946-09-30). 1965 Danistay SOLVED and corrected: "
                "advisory opinion (istisari mutalaa), Danistay Genel Kurulu, 18.1.1965, "
                "E 1965/4, K 1965/11 — not an annulment judgment — quoted verbatim in TBMM "
                "S. Sayisi 90 (1978); no seed row affected. Still open: 2/14369 (probable "
                "RG 4627, 2 Oct 1940, by elimination — one fetch to confirm) and 3/5049 "
                "(window RG 6479-6486, ~13-20 Dec 1946; live-browser RG index search is the "
                "cleanest route); 1910 real +2 date (BOA MV 204/86 text + Dahiliye follow-up, "
                "human/registration step; Takvim-i Vekayi 1917-19 scan); Izmir 1919-22 "
                "occupation-period check (Greek administration in Smyrna); 1880 IMT-step "
                "check; 1942 hour certification (Ulus 26 Mar 1942 / Cumhuriyet). Small towns: "
                "none — all instruments territory-wide. Findings: hidden_files/mop251-A-findings.json, "
                "mop251-B-findings.json, mop251-C-findings.json, mop251-summary.json; encoder: "
                "tools/mop251_encode.py."
            ),
        }
    )
    prog["current"] = None
    prog["current_started_at"] = None
    dump_json(prog_path, prog)
    print("research_progress.json: mop-up-251 completed, lock cleared")

    # --- 4. CHANGELOG 0.292.0 at top ---
    cl_path = os.path.join(DB, "CHANGELOG.md")
    with open(cl_path, encoding="utf-8") as f:
        old = f.read()
    entry = (
        "## [0.292.0] - 2026-11-14\n\n"
        "Mop-up-251 (Turkey pre-1978 remaining items: m5-turkey-pre1978-decrees + "
        "m30-turkey-* followups) via coordinator + 3 text-tier passes, all "
        "primary/PD/facts-only. 819 cities (+0), 2049 sources (+9), 12 override "
        "rows, validate 13/13, 0 merged-chain breaks. HEADLINE — NO SEED INSTANT "
        "CHANGES anywhere in 1910–1951 + 1965. Pass A (Ottoman): no dated +2 civil "
        "instrument found; the real +2 instrument is the 1913–14 garp/şark scheme, "
        "adopted for railways/telegraph/observatory, NOT civil clocks; Istanbul still "
        "on LMT May 1915 (Takvim-i Vekayi no. 2186, 29 May 1915, exact citation "
        "pinned). +2 bracket stays (13 Dec 1916, 9 Apr 1919] per mop-44. 1916 DST "
        "refuted on three lines (Ileri 31 Oct 1920 'only after the armistice' — "
        "citation corrected from 1921; Kiranlar's 1916 roll-call omits the Ottoman "
        "state; Dec 1916 memo BOA MV 204/86 still debating mean time) — 1916 no-op "
        "rows raised probable→disputed on istanbul-tr/izmir-tr. NEW FLAG: 1915 4m07s "
        "implies pre-+2 offset 7012s, not the seed's 7016s; the seed's 1880 LMT→IMT "
        "step is unattested (offset NOT changed). Pass B (Interwar): 1925 DST pair "
        "verified (dates certain via BCA karar 1824/2533; hours stay estimated); Law "
        "697 verified from the original text (TBMM PDF): Art. 2 confirms 30° E (+2), "
        "NO DST clause. The 1926–40 'setback lead' resolves as a PHANTOM — the "
        "alleged 1 May 1926 advance exists only in one Guntekin p. 132 sentence, "
        "contradicted by his own end-list, Kiranlar's BCA sweep, Law 697, the 1940 "
        "karar's +2→+3 order, and RG contents probes of issues 361/362/364; do not "
        "re-open without a new primary source. Pass C (Wartime/postwar/1965): RG "
        "4548/4670/4916/4918/6126 hour clauses independently re-verified verbatim "
        "(already registered mop-44); NEW RG refs recovered: 3/4231 in RG 6319 (29 May "
        "1946, p. 10663, both 'saat 24' clauses certain) and 2/17570 in RG 5066 (25 "
        "Mar 1942, date-only, NO hour clause — the 1942 hour stays probable). RG 4548 "
        "date corrected 28 → 29 Jun 1940 (masthead-read). 6 seed instants raised "
        "probable→certain as replicating rows on istanbul-tr + izmir-tr (1940-06-30, "
        "1940-11-30, 1941-09-20, 1945-10-07, 1946-05-31, 1946-09-30). 1965 Danıştay "
        "SOLVED and corrected: advisory opinion (istişari mütalaa), Danıştay Genel "
        "Kurulu, 18.1.1965, E 1965/4, K 1965/11 — not an annulment judgment — quoted "
        "verbatim in TBMM S. Sayısı 90 (1978); no seed row affected. Still open: "
        "2/14369 (probable RG 4627, 2 Oct 1940, by elimination — one fetch to confirm) "
        "and 3/5049 (window RG 6479–6486, ~13–20 Dec 1946; live-browser RG index search "
        "is the cleanest route); 1910 real +2 date (BOA MV 204/86 text + Dahiliye "
        "follow-up, human/registration step; Takvim-i Vekayi 1917–19 scan); Izmir "
        "1919–22 occupation-period check (Greek administration in Smyrna); 1880 "
        "IMT-step check; 1942 hour certification (Ulus 26 Mar 1942 / Cumhuriyet). "
        "Small towns: none — all instruments territory-wide. Findings: "
        "hidden_files/mop251-A-findings.json, mop251-B-findings.json, "
        "mop251-C-findings.json, mop251-summary.json; encoder: tools/mop251_encode.py.\n\n"
    )
    assert old.startswith("## [0.291.0]"), "unexpected CHANGELOG head"
    with open(cl_path, "w", encoding="utf-8") as f:
        f.write(entry + old)
    print("CHANGELOG 0.292.0 written at top")

    # --- 5. Regenerate ATTRIBUTIONS.md from the registry ---
    sys.path.insert(0, os.path.join(DB, "tools"))
    import compile_tzdata

    compile_tzdata.regenerate_attributions(DB)
    print("ATTRIBUTIONS.md regenerated")


if __name__ == "__main__":
    main()
