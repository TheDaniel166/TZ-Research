#!/usr/bin/env python3
"""Mop-up-271 encoder: registry-only pass (0 city rows).

Resolves:
- L271-1: both Vestnik locators PINNED (17 Jan 1924 = Vestnik No.1 art.10;
  15 Mar 1924 = Vestnik No.4 art.132). Updates the three EBID source notes;
  registers the Wayback libussr copy as a source.
- L271-3: GAAK kraiispolkom main fond = R834; f.1041 = Ministry of Culture
  (hypothesis confirmed); 1957 decision NOT in the decisions DB.
- L271-5: Sibrevkom fond = GANO F. R-1 (two published sources).
- L271-4/L271-7: Shokalsky 1925 booklet imprint (RSL record 01009112258,
  Yandex-index confirmation); Biografika entry URL first surfaced.
- L270-9: 158 'kraiispolkom' Electronic Library hits reviewed, no 1957 item.
- L269-11: Altaiskaya pravda 1957 full year live on elib.altlib.ru.
- L271-8: Zvezda (Perm) 1 Mar 1957 citation pinned at lead grade.
- L271-4 side find: a distinct 1925 NLB item on zone time / new boundaries.

No cities.json changes. Read-modify-write registry.json only.
"""
import json, sys

REG = "sources/registry.json"

with open(REG, encoding="utf-8") as f:
    reg = json.load(f)

assert len(reg) == 2107, f"expected 2107 sources, got {len(reg)}"

# --- 1. EBID note updates: Vestnik pins confirmed -------------------------
old_1931 = (
    "HYPOTHESIS ONLY (mop-270 Pass A, strengthened by three new bracketing "
    "anchors No.2 art.24 / No.2 art.31 / No.6 art.208): No.1 art.10 = 17 Jan "
    "1924 decree (node 357821) and No.4 art.132 = 15 Mar 1924 decree "
    "(node 357955); no source yet names either decree beside its Vestnik "
    "locator \u2014 do NOT cite either locator as verified. EBID was "
    "unreachable in mop-270 (search DNS/timeout; node 357821 HTTP 502 x3 "
    "\u2014 transient outages, not negatives)."
)
new_1931 = (
    "CONFIRMED (mop-up-271 L271-1, live browser, page-image grade): No.4 "
    "art.132 = the 15 Mar 1924 decree (node 357955) \u2014 the 9 Feb 1931 "
    "decree's repeal list, item 4, cites it as 'Vest. TsIK, SNK i STO SSSR "
    "1924 g. No. 4, st. 132' (scan clearly reads 'SNK'; viewer OCR "
    "misreads 'SNE'). The companion pin \u2014 No.1 art.10 = the 17 Jan "
    "1924 decree \u2014 was confirmed the same run from the 15 Mar decree's "
    "preamble in the Wayback libussr copy "
    "(src_libussr_ussr_1984_wayback). Both pins close mop-270's L270-2 "
    "hypothesis (the three bracketing anchors No.2 art.24/31, No.6 "
    "art.208 are superseded as evidence). EBID was back up in mop-271 "
    "(no 502s); the mop-270 outage was transient."
)
n1931 = reg["src_ebid_decree_1931_no107"]["note"]
assert old_1931 in n1931, "1931 note hypothesis text not found verbatim"
reg["src_ebid_decree_1931_no107"]["note"] = n1931.replace(old_1931, new_1931)

reg["src_ebid_decree_17jan1924"]["note"] += (
    " VESTNIK LOCATOR CONFIRMED (mop-up-271 L271-1): Vestnik TsIK, SNK i "
    "STO SSSR, 1924, No.1, art.10 \u2014 cited in the preamble of the 15 "
    "Mar 1924 decree as reproduced in the Wayback libussr copy "
    "(src_libussr_ussr_1984_wayback). Closes the mop-269/270 hypothesis."
)
reg["src_ebid_decree_15mar1924"]["note"] += (
    " VESTNIK LOCATOR CONFIRMED (mop-up-271 L271-1): Vestnik TsIK, SNK i "
    "STO SSSR, 1924, No.4, art.132 \u2014 cited in the 9 Feb 1931 decree "
    "(SZ 1931 No.10 art.113) repeal list, item 4, read at page-image "
    "grade in EBID node 395406 (src_ebid_decree_1931_no107). Closes the "
    "mop-269/270 hypothesis."
)

# --- 2. New sources --------------------------------------------------------
new_sources = {
    "src_libussr_ussr_1984_wayback": {
        "title": "Postanovlenie SNK SSSR ot 15 marta 1924 goda (libussr.ru doc_ussr/ussr_1984.htm) \u2014 Wayback capture 2014-11-08 19:18:23",
        "url": "https://web.archive.org/web/20141108191823/http://www.libussr.ru/doc_ussr/ussr_1984.htm",
        "license": "Public domain (official document of the USSR; Wayback capture of a defunct legal-acts site)",
        "attribution": "libussr.ru via the Internet Archive (Wayback Machine)",
        "note": "Read in the live browser 2026-11-16 (mop-up-271 L271-1): the decree's preamble cites the 17 Jan 1924 decree as published in 'Vestnik TsIK, SNK i STO, 1924, N 1, st. 10' \u2014 PINNING the 17 Jan decree's Vestnik locator (hypothesis from mop-269/270 confirmed). The page gives no Vestnik locator for the 15 Mar decree itself. Live libussr.ru is now a repurposed fiction e-book site; use only this Wayback capture (86 captures, 22 May 2013\u201315 May 2026).",
    },
    "src_gaak_fond_db": {
        "title": "GAAK \u2014 'Arkhivnyy fond' database (State Archive of Altai Krai fond catalogue)",
        "url": "https://www.archiv.ab.ru/catalog/search_org/",
        "license": "Archival finding aid (facts only)",
        "attribution": "State Archive of Altai Krai (GAAK)",
        "note": "Searched in the live browser 2026-11-16 (mop-up-271 L271-3): the Altai kraiispolkom's MAIN fond is \u0420834, listed under its successor name 'Administratsiya Altayskogo kraya' (16 opisi, 1931\u20132020; op.4 1931\u20131966 holds the 1957 decisions); every 1957 kraiispolkom decision is filed in f.834 op.4. Fond f.1041 = \u04201041 'Ministerstvo kultury Altayskogo kraya' (1937\u20132018, 13 opisi) \u2014 the culture-administration hypothesis is CONFIRMED: f.1041 is the continuous fond of the krai culture authority, not another body. Search behaviour: the DB contains no fond name with 'ispolnitelnyy' or 'trudyashchikhsya' (0 hits); the Soviet-era full name returns 0 \u2014 the fond is only findable under the successor name. Closes mop-270 L270-4 (main fond) and the f.1041 identity question.",
    },
    "src_gaak_decisions_db": {
        "title": "GAAK \u2014 'Resheniya, rasporyazheniya organov vlasti' decisions database",
        "url": "https://www.archiv.ab.ru/fond_info/catalog/search_doc/",
        "license": "Archival finding aid (facts only)",
        "attribution": "State Archive of Altai Krai (GAAK)",
        "note": "Searched in the live browser 2026-11-16 (mop-up-271 L271-3): 1957 kraiispolkom decisions (386 records, ~193 unique) plus 1956\u201357 title searches on every time-related stem ('chasovogo poyasa', 'poyas', 'chasov', 'chasovogo', 'vremeni', 'perevod', 'granits', 'ischislenii', 'perekhod', 'novogo', 'vvedenii', 'strelok', 'poyasnogo', 'dekretnogo') \u2014 NO time-zone decision found; 'poyas' over all years 1933\u20132010 gives only 10 records, all sanitary-protection zones of water sources. The DB holds no USSR-level decisions for 1956\u201357 at all (Sovet Ministrov SSSR listing = 0 records), so the 1957 implementation decision is either not indexed, USSR/RSFSR-level, or titled without any time word. Next step: inventory scan of f.834 op.4 delo ~405\u2013425 (Feb\u2013Mar 1957 decisions). Negative evidence; no rows.",
    },
    "src_samarin_sibrevkom_2021": {
        "title": "Samarin I.V., 'Sibirskiy revolyutsionnyy komitet cherez arkhivnye dokumenty' (Novosibirsk, 2021), p. 26",
        "url": "https://archivesiberia-journal.nso.ru/sites/archivesiberia-journal.nso.ru/wodby_files/files/page_218/k_100-letiyu_obrazovaniya_novonikolaevskoy_gubernii.pdf",
        "license": "Published proceedings (facts only; PDF unopenable in text tier \u2014 quoted from search-result text)",
        "note": "Mop-up-271 Pass A (L271-5): verbatim 'Dokumenty nakhodyatsya na khranenii v Gosudarstvennom arkhive Novosibirskoy oblasti v sostave arkhivnogo fonda Sibirskogo revolyutsionnogo komiteta (F. R-1)'; cites 'GANO. F. R-1. Op. 1. D. 581.' Confirmed independently by the Gavrilov dissertation source list (dissercat.com): 'GANO F.1. Op. 1. D.95, 96, 97. \u2014 Sibirskiy revolyutsionnyy komitet (1919\u20131925)'. Establishes the Sibrevkom fond as GANO \u0424. \u0420-1 (1919\u20131925). Same dissertation list: Novonikolaevsk gubispolkom = GANO \u0424. \u0420-1133 (1921\u20131925, 802 units, op.1\u20132); Tomsk gubispolkom = GATO \u0424. \u0420-173 (1918\u20131925, 1702 units). Related: Sibrevkom justice dept \u0424. \u0420-467; Novonikolaevsk gubispolkom admin dept \u0424. \u0420-1127. Altai gubispolkom fond number still NOT found.",
    },
    "src_priroda_vremya_rossii": {
        "title": "'Vremya v Rossii' (priroda.inc.ru) \u2014 1919 zone-time introduction dates; 1957 reform summary",
        "url": "http://priroda.inc.ru/time/time.html",
        "license": "Private reference site (facts only; lead grade)",
        "note": "Mop-up-271 Pass A (L271-5): 1919 zone-time introduction dates \u2014 Omsk 14.11.1919, Barnaul 10.12.1919, Novosibirsk (Novonikolaevsk) 14.12.1919, Tomsk 22.12.1919, Chelyabinsk guberniya night of 31 Dec 1919 / 1 Jan 1920 (consistent with existing encodings; no rows). States a Novonikolaevsk gubispolkom decree regulated the 1924 transition (footnote 14) \u2014 date/number unrecovered, footnote target did not render in the text tier. On 1957: 'V sootvetstvii s resheniem Mezhvedomstvennoy komissii edinoy sluzhby vremeni, 1 marta 1957 goda (dokument ustanavlival datu 1 dekabrya 1956) byli ustanovleny novye granitsy chasovykh poyasov'; by 1962 the +1h advance time acted on parts of Altai Krai, Novosibirsk, Perm, Tomsk, Chita oblasts and others. Barnaul/Gorno-Altaisk city list shows no 1957 step (consistent with Barnaul staying VI); Rubtsovsk and Loktevsky do not appear on the page.",
    },
    "src_rsl_shokalsky_1925": {
        "title": "Shokalsky, Yu. M., 'Poyasnoe vremya: S kartoy chasovykh poyasov' (Leningrad: Nauch. kn-vo, 1925) \u2014 RSL record 01009112258",
        "url": "https://search.rsl.ru/ru/record/01009112258",
        "license": "Library catalogue record (facts only; record confirmed via search-index snippet only)",
        "note": "Mop-up-271 live browser (L271-4): RSL record CONFIRMED to exist via Yandex's index of the RSL catalogue (direct open DNS-blocked, 5 attempts). Imprint corroborated from the Mezhdunarodnyy svodnyy katalog russkoy knigi (1918\u20131926) via rusist.info/book/10675351: Leningrad: Nauch. kn-vo (Nauchnoe knigoizdatelstvo), 1925. \u2014 15 s., 1 l. kart; 17 sm; holding siglum RNB. Pagination discrepancy: a bookseller copy (alib.ru) lists '16 s. karta'. NEB record https://rusneb.ru/catalog/000200_000018_RU_NLR_A1SV_133950/ exists and Yandex states NEB holds a digitised version readable online \u2014 UNVERIFIED (rusneb.ru DNS-blocked here). GPNTB e-catalogue + image catalogue both live on cat.gpntb.ru (timed out / connection reset; transport failure, not 'not held'). Whether the booklet's text mentions the 1919 commission is still untested \u2014 needs the NEB scan or a physical copy.",
    },
    "src_nlb_poyasnoe_1925": {
        "title": "'Poyasnoe vremya i novye granitsy chasovykh poyasov' (Komitet standartov \u2026 Mezhvedomstvennaya komissiya edinoy sluzhby vremeni), 1925 \u2014 National Library of Belarus e-library",
        "url": None,
        "license": "Library catalogue record (facts only; lead grade \u2014 not directly viewed)",
        "note": "Mop-up-271 live browser (L271-4): a DIFFERENT 1925 item from Shokalsky's booklet \u2014 'Poyasnoe vremya i novye granitsy chasovykh poyasov' (15 pp., 1 map, 1925), issued by the Committee of Standards / Interdepartmental Commission of the Unified Time Service itself, held in the National Library of Belarus e-library (record BY-NLB-rr34838530000); elib.nlb.by timed out in this browser, so the record was not read directly. If its text carries the 1925 boundary list it is a primary for the pre-1956 boundaries. Next leg: open the NLB record from a resolving network.",
    },
    "src_biografika_shokalsky": {
        "title": "Biografika SPbGU \u2014 'Shokalsky Yuliy Mikhaylovich (1856\u20131940)' entry (bioslovhist.spbu.ru)",
        "url": "https://bioslovhist.spbu.ru/univers14-34/sokalskij-ulij-mihajlovic",
        "license": "University biographical database (facts only; entry located, not yet read)",
        "note": "Mop-up-271 live browser (L271-7): first URL ever surfaced for the SPbGU Biografika Shokalsky entry (database 'Prepodavatelskiy korpus Petrogradskogo-Leningradskogo universiteta, 1914\u2013\u2026'); biografika.spbu.ru, spbu.ru and bioslovhist.spbu.ru all DNS-fail in this browser, so the entry text is UNREAD. Next leg: read it in full and check for any mention of the time commission, time zones or the 1919 decree. Cross-check (lead only): ru.wikipedia biography states Shokalsky participated in the Interdepartmental Commission 1918\u20131924 (fn 3 cites Aprelev 2006); the BRE entry (already read) has no such mention.",
    },
    "src_akunb_altpravda_1957": {
        "title": "AKUNB Electronic Library \u2014 'Altaiskaya pravda' 1957 collection (Nos. 1\u2013306, full year)",
        "url": "https://elib.altlib.ru/arkhiv-gazet/15-altajskaya-pravda/121-gazeta-altajskaya-pravda-1957",
        "license": "Newspaper collection (facts only; Soviet newspaper, 1957)",
        "note": "Mop-up-271 live browser (L269-11): the collection states 'numbers of Altaiskaya pravda for 1937\u20132026' (28 documents); the 1957 page holds the full year, '1957; \u2116 1\u2013306', with monthly links January\u2013December. LIVE ROUTE for mop-272's top leg: read the Feb\u2013Mar 1957 issues for the 1 Mar 1957 time-zone reform coverage (the Rubtsovsk/Loktevsky change-list test). Rayon titles in the same project ('Periodika Altayskogo kraya', 60 titles, ~30,000 issues) show no 1957 coverage in the sampled titles (Biysky rabochy 1984+; Mayak truda, Aleysk 2021\u20132025; Rubtsovsk titles 1946/1954/1955/2019\u20132026).",
    },
    "src_akunb_elib_kraiispolkom_158": {
        "title": "AKUNB Electronic Library \u2014 'kraiispolkom' full-text search (158 documents)",
        "url": "https://elib.altlib.ru/",
        "license": "Archival finding aid (facts only)",
        "note": "Mop-up-271 live browser (L270-9): the quoted full-text search 'kraiispolkom' in the AKUNB Electronic Library (IRBIS64+, ELIB_FULLTEXT) reproduces exactly 158 documents; all 158 printed sorted by year and every title/year read \u2014 items 1\u2013100 run 1945, 1948, 1948, 1951, then 1962\u20131990; items 101\u2013158 run 1991\u20132025. The string '1957' occurs nowhere. No 1957 time-change item exists in the set (review by title/year, not by opening each full text; no hit is dated 1957). CLOSES L270-9. The Periodika DB 'kraiispolkom' search was NOT re-run (mop-269 closed negative, 4 hits).",
    },
    "src_zvezda_1957_03_01": {
        "title": "'Po novomu vremeni', Zvezda (Perm), 1 March 1957 \u2014 citation (lead grade)",
        "url": "https://ru.wikipedia.org/wiki/%D0%97%D0%B2%D0%B5%D0%B7%D0%B4%D0%B0_(%D0%B3%D0%B0%D0%B7%D0%B5%D1%82%D0%B0,_%D0%9F%D0%B5%D1%80%D0%BC%D1%8C)",
        "license": "CC BY-SA 4.0 \u2014 research lead only, not data",
        "note": "Mop-up-271 Pass B (L271-8): exact citation pinned at lead grade from the Wikipedia reference lists: 'Po novomu vremeni // Zvezda: gazeta. \u2014 1957. (1 marta).' Companion citations: 'S 1 marta 1957 goda: Novye granitsy chasovykh poyasov // Sovetskaya Rossiya. \u2014 1957. (1 marta)' and 'Izobrazhenie chasovykh poyasov (bez zagolovka) // Gudok. \u2014 1957. (2 marta).' Quoted Molotov-oblast content (Karagaysky, Ochyorsky, Sivinsky, Vereshchaginsky districts moved an hour earlier; oblast now MSK+2) is lead-grade only \u2014 the issue was not read. No digitised copy located: the 'digitised issues since 1920' collection link target and the RNL guide numeric page ID are unrecoverable in the text tier; Perm Digital Library confirmed to exist but no URL/issue listing obtained. Print/microfilm route: Perm Gorky Library (14,500 newspaper sets from 1836).",
    },
}

for k, v in new_sources.items():
    assert k not in reg, f"duplicate source id: {k}"
    v["id"] = k
    reg[k] = v

with open(REG, "w", encoding="utf-8") as f:
    json.dump(reg, f, indent=1, ensure_ascii=False)
    f.write("\n")

print(f"registry: 2107 -> {len(reg)} sources (+{len(new_sources)})")
print("EBID notes updated: src_ebid_decree_1931_no107, src_ebid_decree_17jan1924, src_ebid_decree_15mar1924")
print("new sources:", ", ".join(new_sources))
