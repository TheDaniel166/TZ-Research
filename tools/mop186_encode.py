"""Mop-up-186 encoder (2026-11-06): Egypt instruments — 1900 adoption,
1940-45 wartime seasons, 1957-90 framework laws. 3 research passes + 1 live
browser leg (Palestine Post JPress), all primary/PD/facts-only.

HEADLINES
- 1900 ADOPTION IS 1 SEP, NOT 1 OCT (Pass A): Nature vol. 62 no. 1617
  (25 Oct 1900) p. 626 reports a notice in the official journal that "on
  and after September 1 universal time will be adopted in Egypt"; 1 Oct is
  only the Alexandria/Port Said harbour time-ball switch. The later tables
  (NIE 1905; Gould/NIST Circular 406, 1935) repeat the harbour date. The
  instrument itself (notice text/number/gazette issue) is still unlocated.
  ENCODED on all 7 Egypt cities: correction row 1900-08-31T21:54:51Z
  (city LMT -> +2:00, kind standard, probable — midnight is the natural
  reading of "on and after September 1", no hour stated) + the existing T11
  row at the seed's 1900-09-30T21:54:51Z rewritten in place as a no-op.
  NOT encoded: the proposed Alexandria/Port Said 1-Oct harbour-ball rows —
  the Nature text documents a harbour time-ball SIGNAL, while the Sep-1
  notice adopted universal time "in Egypt" generally; encoding them as
  civil transitions would fabricate a month-long sub-zone divergence. The
  ball switch is documented in those cities' correction-row notes instead.
- 1942 START HOUR CORRECTED (Pass B, certain): Proclamation No. 237
  (JO No. 54 extraordinaire, 23 Mar 1942), read in full + visually verified
  from the CEAlex scan: clocks advanced at 23:00 local 31 Mar 1942 =
  1942-03-31T21:00Z, one hour earlier than the seed's midnight.
- 1942 END DATE CORRECTED (Pass B, probable): the seed's 1942-10-27 return
  matches no document — the season (to 10 Sep per Proc. 237) was extended
  to 10 Oct (Palestine Post 1942-09-03), the return postponed (1942-10-13),
  and the return finally took place at midnight 31 Oct/1 Nov (Palestine
  Post 1942-10-29/30 railway notice: "RETURN TO STANDARD TIME ON NOVEMBER
  1, 1942 ... in Palestine, Egypt and Trans-Jordan"). 1942 joins the
  1943-45 Nov-1 rule.
- 1945 REVERSION — MISSING LINK FOUND (Pass B + live-browser leg, JPress,
  27m): Palestine Post 1945-10-23, Palestine Railways notice (signed A. F.
  Kirby, Haifa 19 Oct 1945): "RETURN TO STANDARD TIME ON NOVEMBER 1, 1945
  ... at midnight on October 31 / November 1 1945 in Palestine, Egypt,
  Syria, Lebanon and Trans-Jordan". The 1945-10-31 issue's "PUT YOUR CLOCK
  BACK TONIGHT" item covers Palestine only and no Egypt item appears in the
  31 Oct-1 Nov issues, but the 23 Oct railway notice names Egypt explicitly
  and fixes the instant — timeofdate's +3-through-1949 claim is REFUTED.
  The row stays probable (the Egyptian Council decision's own text is still
  unlocated). Decree-Law 113/1945 Art. 1-2 read FIRSTHAND from the Gazette
  PDF scan: the participle IS مؤخرة ("put back") — confirmed, not a
  transcription error; issued 28 Shawwal 1364 (4 Oct 1945), countersigned
  by PM Mahmoud Fahmy El Nokrashy.
- 1957-90 FRAMEWORK VERIFIED (Pass C): Law 108/1957 (Art. 1: 1 May-end
  Sep annually; Art. 2 in force 10 May 1957 — the irregular 1957 start is
  the law's own commencement, NOT a Ramadan deferral; no Ramadan clause),
  Law 87/1975 + Law 51/1982 anchors re-verified firsthand from the plates,
  Law 4/1985 (repeals 51/1982; 1985-87 phantom seasons — ALREADY encoded
  as no-ops by mop-up-22, independently re-derived here), Law 141/1988
  (in force 13 May 1988; Art. 2 excepts Ramadan). 1988 season started
  17 May, not 1 May (USNO 1989-01-19: "MAY 17 - SEP 30 (AFTER RAMADAN)").
  1966 fall-back shift (Sep 30 -> Oct 1) is a Shanks/tzdb artifact, not a
  decree change — Law 108/1957 says "end of September" throughout; no
  rows. 1983 Jul 12 / 1989 May 6 are Ramadan-deferral inferences only, no
  instrument located — seed rows kept, flagged probable. 1984 mid-season
  Ramadan break UNKNOWN (Ramadan 1404 fell wholly inside the window) —
  no rows. 1946-56 no-DST is now "by absence, with a standing enabling
  law" (Decree-Law 113/1945 delegates season dates; Cabinet-decision
  series unsearched) — the largest open item from this run.

See hidden_files/mop186-A-findings.json, mop186-B-findings.json,
mop186-C-findings.json, mop186-browser-findings.json, mop186-summary.json.
"""

import json
import os
import sys

# ---- Live-browser leg outcome (filled in from the browser handoff) ----
# BROWSER_1942_END: "confirmed" | "blocked" | "refuted"
# BROWSER_1945: "found" | "not-found" | "blocked"
BROWSER_1942_END = "confirmed"
BROWSER_1945 = "not-found"

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_p = os.path.join(DB, "data/cities.json")
zones_p = os.path.join(DB, "data/zones.json")
reg_p = os.path.join(DB, "sources/registry.json")

cities = json.load(open(cities_p))
zones = json.load(open(zones_p))
reg = json.load(open(reg_p))

n_keys_before = len(cities)
n_cities_before = sum(1 for v in cities.values() if isinstance(v, dict))
n_reg_before = len(reg)
assert n_keys_before == 811 and n_cities_before == 810, (n_keys_before, n_cities_before)
assert n_reg_before == 1619, n_reg_before
n_over_before = sum(len(v.get("overrides", [])) for k, v in cities.items()
                    if k != "_note")
assert n_over_before == 5472, n_over_before

EG = ["cairo-eg", "alexandria-eg", "giza-eg", "luxor-eg", "aswan-eg",
      "port-said-eg", "suez-eg"]
for k in EG:
    assert cities[k]["default_zone"] == "Africa/Cairo", k

# ================= New registry sources =================
# --- Pass A: 1900 ---
reg["src_mop186_nature_1900"] = {
    "id": "src_mop186_nature_1900",
    "title": "Nature, vol. 62, no. 1617 (25 October 1900), 'Notes', p. 626 (DOI 10.1038/062626a0)",
    "url": "https://archive.org/download/sim_nature-uk_1900-10-25_62_1617/sim_nature-uk_1900-10-25_62_1617_djvu.txt",
    "license": "Public domain — published 25 October 1900 (Nature, vol. 62, no. 1617).",
    "attribution": "Nature",
    "note": ("Mop-up-186 Pass A (text research 2026-11-06), VERIFIED FIRSTHAND "
             "from the archive.org scan OCR, p. 626, 'Notes': 'A notice has "
             "been published in the official journal that on and after "
             "September 1 universal time will be adopted in Egypt, and the "
             "noonday signal given at mean noon of the \"30th Meridian East "
             "of Greenwich, i.e. East European time. The Ports and Lights "
             "Administration have also notified that the time balls at "
             "Alexandria and Port Said will on and after October 1 be "
             "dropped according to the same time, and not local time as "
             "heretofore.' KEY RESULT: general adoption 1 Sep 1900; 1 Oct "
             "1900 is only the Alexandria/Port Said harbour time-ball "
             "switch. No decree number, gazette issue, or hour of change "
             "stated. Independently corroborated by Pass B via OCO's "
             "quotation of the same note."),
}
reg["src_mop186_nature_1908"] = {
    "id": "src_mop186_nature_1908",
    "title": "Nature, vol. 77, no. 2004 (26 March 1908), 'Distribution of Standard Time in Egypt', p. 497 (DOI 10.1038/077497a0)",
    "url": "https://archive.org/download/sim_nature-uk_1908-03-26_77_2004/sim_nature-uk_1908-03-26_77_2004_djvu.txt",
    "license": "Public domain — published 26 March 1908 (Nature, vol. 77, no. 2004).",
    "attribution": "Nature",
    "note": ("Mop-up-186 Pass A (text research 2026-11-06), VERIFIED FIRSTHAND "
             "from the archive.org scan OCR, p. 497: 'The February number of "
             "the Cairo Scientific Journal (vol. ii., No. 17, p. 50) "
             "contains a very interesting account, by Captain H. G. Lyons, "
             "of the methods of determining and distributing standard civil "
             "time in Egypt ... Captain Lyons's history of the long sequence "
             "of events which led to its adoption is of great interest.' "
             "Pointer to the Lyons 1908 article — the best remaining route "
             "to the 1900 instrument's history. The Lyons article itself "
             "was NOT read (see src_mop186_lyons_1908)."),
}
reg["src_mop186_nist_1935"] = {
    "id": "src_mop186_nist_1935",
    "title": "Ralph E. Gould, 'Standard Time Throughout the World', National Bureau of Standards Circular 406 (U.S. Government Printing Office, 1935), Table 1, p. 3",
    "url": "https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular406.pdf",
    "license": "Public domain — U.S. Government work (National Bureau of Standards Circular 406, 1935).",
    "attribution": "National Bureau of Standards",
    "note": ("Mop-up-186 Pass A (text research 2026-11-06), VERIFIED FIRSTHAND "
             "from the NIST PDF: Table 1 lists '1900 | October | 1 | "
             "Egypt.' CONFLICT, now resolved: the later official "
             "compilation records the 1 October date — the harbour "
             "time-ball date per the contemporary Nature note — while the "
             "general adoption was 1 September 1900. The contemporary "
             "(Oct 1900) Nature report, which distinguishes the two dates "
             "explicitly, outranks the 1935 table. Also explains the NIE "
             "1905 'October, 1900' (src_eg_nie_1905) and the tzdb/Shanks "
             "'1900 Oct' line: all descend from the October date."),
}
reg["src_mop186_lyons_1908"] = {
    "id": "src_mop186_lyons_1908",
    "title": "H. G. Lyons, Cairo Scientific Journal, vol. ii, No. 17 (February 1908), p. 50",
    "url": "https://onlinebooks.library.upenn.edu/webbin/serial?id=cairoscijnl",
    "license": "Public domain if read (published February 1908) — NOT READ; research lead only.",
    "attribution": "Cairo Scientific Journal",
    "note": ("Mop-up-186 Pass A (text research 2026-11-06): LEAD ONLY. Capt. "
             "H. G. Lyons's account of the methods of determining and "
             "distributing standard civil time in Egypt; per Nature 1908 it "
             "contains 'the history of the long sequence of events which led "
             "to its adoption' — the most promising route to identifying "
             "the 1900 instrument. NOT READ: the journal survives only at "
             "HathiTrust (vols 2-8, 1908-1914; 'access may be restricted "
             "outside the United States' per the Online Books Page) and in "
             "print at Oxford MECA (four vols 1906-1910). No archive.org "
             "copy found. Needs a HathiTrust/live-browser leg or a library "
             "leg."),
}
reg["src_mop186_cealex_pfe"] = {
    "id": "src_mop186_cealex_pfe",
    "title": "CEAlex PFE — 'Journal Officiel de Gouvernement Egyptien' title listing and Bulletin de législation holdings",
    "url": "https://pfe.cealex.org/diffusion/collection_reponse_liste.php",
    "license": "Public domain for 1900 content (contemporary scans) — holdings for 1900 NOT located; research lead only.",
    "attribution": "Centre d'études alexandrines (CEAlex)",
    "note": ("Mop-up-186 Pass A (text research 2026-11-06): LEAD ONLY. CEAlex "
             "PFE digitised-press collection lists 'Journal Officiel de "
             "Gouvernement Egyptien' (bi-hebdomadaire, from 1885) as a held "
             "title, and holds the Bulletin de législation et de "
             "jurisprudence égyptiennes (1889-1948) — 1901 and 1903 issues "
             "were found and cite Journal Officiel issue numbers (e.g. "
             "No. 72 = 30 June 1900; No. 138 = 3 Dec 1900), so Sep 1900 "
             "issues would be ~No. 95-108. But NO 1900 Journal Officiel "
             "issue surfaced in search and no 1900 Bulletin issue mentioning "
             "the time notice was found. Whether PFE holds digitised Sep "
             "1900 JO issues is unknown; the collection search interface "
             "needs a live-browser leg. Gallica: site search for the title "
             "returned nothing — no JO holdings found there. (Pass B adds: "
             "only 1942 Journal officiel issues were found indexed at "
             "CEAlex, collection pfe_064; whether the 1940/41/43/44/45 runs "
             "are digitised there under other collection numbers was not "
             "established.)"),
}
reg["src_mop186_digegaz"] = {
    "id": "src_mop186_digegaz",
    "title": "Digital Egyptian Gazette (Florida State University), coverage 1905-1908",
    "url": "https://amirmideast.blogspot.com/2020/06/",
    "license": "Public domain (1905-1908 newspaper scans) — negative evidence only.",
    "attribution": "Florida State University",
    "note": ("Mop-up-186 Pass A (text research 2026-11-06): NEGATIVE. The "
             "openly digitised Egyptian Gazette run (900+ issues on "
             "archive.org) covers 1905-1908 ONLY — no October 1900 issues "
             "exist in it. Earliest issue found is 1905-01-14 (No. 7,097). "
             "The British Library holds ~15 years on microfilm (per FSU), "
             "so 1900 issues exist on microfilm but are not openly "
             "digitised. Route closed for text work; microfilm/library leg "
             "only."),
}
# --- Pass B: 1940-45 ---
reg["src_eg_proc237_1942"] = {
    "id": "src_eg_proc237_1942",
    "title": "Proclamation No. 237 établissant l'heure d'été, Journal officiel du gouvernement égyptien, 69e année, No. 54 (extraordinaire), 23 Mar 1942 (CEAlex PFE scan)",
    "url": "https://pfe.cealex.org/diffusion/PFEWeb/pfe_064/PFE_064_053_w.pdf",
    "license": "Public domain — Egyptian government edict (Journal officiel, published 23 Mar 1942).",
    "attribution": "Journal officiel du gouvernement égyptien, via CEAlex PFE",
    "note": ("Mop-up-186 Pass B (text research 2026-11-06): PRIMARY, read in "
             "full and visually verified from the page image. Proclamation "
             "No. 237 'établissant l'heure d'été', by Moustapha El-Nahas "
             "Pacha under the 1 Sep 1939 state-of-siege decree and the 7 Feb "
             "1942 decree. Article unique: 'A partir du 1er avril jusqu'au "
             "10 septembre 1942, l'heure légale en Egypte sera l'heure "
             "actuelle retardée de soixante minutes. A cet effet, à 23 "
             "heures de la nuit du 31 mars au 1er avril 1942, l'heure "
             "actuelle sera avancée de soixante minutes.' The printed text "
             "is internally contradictory ('retardée' in the first sentence, "
             "'avancée' in the operative second sentence; the French is "
             "marked '(Traduction.)'); the operative instruction is "
             "unambiguous: clocks advanced 60 min at 23:00 local on the "
             "night of 31 Mar-1 Apr 1942 (= 1942-03-31T21:00Z), one hour "
             "earlier than the seed's midnight. The original end date is "
             "10 Sep 1942 — later superseded by extension (see Palestine "
             "Post 1942-09-03) and postponement (1942-10-13), ending "
             "1 Nov 1942."),
}
reg["src_eg_gtm_1942"] = {
    "id": "src_eg_gtm_1942",
    "title": "Gazette des Tribunaux Mixtes d'Égypte, 1942, reprinting Journal officiel No. 54 extraordinaire du 23 mars 1942 (CRL digital collections)",
    "url": "https://digitalcollections.crl.edu/record/710537/files/039.pdf",
    "license": "Public domain — Gazette des Tribunaux Mixtes d'Égypte, published 1942 (CRL scan of a public-domain work).",
    "attribution": "Gazette des Tribunaux Mixtes d'Égypte, via CRL",
    "note": ("Mop-up-186 Pass B (text research 2026-11-06): independent "
             "second witness to Proclamation 237 — the Gazette reprints the "
             "Journal officiel text verbatim (same '10 septembre 1942' and "
             "'23 heures' readings). Read via text fetch this pass."),
}
reg["src_eg_law113_1945"] = {
    "id": "src_eg_law113_1945",
    "title": "Decree-Law 113 of 1945 (al-Waqa'i' al-Misriyya, 6 Oct 1945)",
    "url": "https://manshurat.org/node/72128",
    "license": "Public domain — Egyptian government edict (al-Waqa'i' al-Misriyya, published 6 Oct 1945).",
    "attribution": "al-Waqa'i' al-Misriyya, via manshurat.org",
    "note": ("Mop-up-186 Pass B (text research 2026-11-06) + live-browser leg "
             "(2026-11-06): Decree-Law 113/1945, 'تقرير ساعة لفصل الصيف' "
             "(establishing an hour for the summer season), signed 4 Oct 1945 "
             "by Farouk I under art. 41 of the Constitution; published "
             "al-Waqa'i' al-Misriyya No. 145 bis (A), extraordinary, 6 Oct "
             "1945, p. 99. Art. 1 and Art. 2 READ FIRSTHAND from the Gazette "
             "PDF scan (manshurat.org, scanned image, no text layer) by the "
             "live-browser leg. Art. 1 in full: 'تكون الساعة القانونية في "
             "المملكة المصرية خلال فصل الصيف هي الساعة بحسب التوقيت المتبع "
             "مؤخرة بقدر ستين دقيقة. ويُحدد، بقرار من مجلس الوزراء كل عام، "
             "التاريخ الذي يبدأ فيه العمل بالتوقيت الصيفي والتاريخ الذي ينتهي "
             "فيه.' — the participle IS مؤخرة ('put back'), confirmed from "
             "the scan (both OCO readings had agreed); no claim rests on it. "
             "Art. 2: the Prime Minister executes the decree-law; in force "
             "from publication. Issued 28 Shawwal 1364 (4 Oct 1945), "
             "countersigned by Prime Minister Mahmoud Fahmy El Nokrashy. "
             "The popular-press 'Law 113 of 1945' is correct; the "
             "social-media claim of a 'Decree-Law 113 of 1940' is WRONG — "
             "113 is 1945."),
}
reg["src_eg_hkdp_1940"] = {
    "id": "src_eg_hkdp_1940",
    "title": "Hong Kong Daily Press, 12 Jul 1940, 'Summer Time in Egypt' (Reuter, Cairo, July 11)",
    "url": "https://archive.org/download/NPDP19400712/page/n6_w2000.jpg",
    "license": "Public domain — published 12 Jul 1940.",
    "attribution": "Hong Kong Daily Press",
    "note": ("Mop-up-186 Pass B (text research 2026-11-06): Reuter, Cairo, "
             "July 11: 'Summer time will be instituted in Egypt for the "
             "first time on July 15, when clocks will be advanced one "
             "hour.' Read by OCO by eye from the Hong Kong Public Libraries "
             "scan (archive.org item NPDP19400712, leaf n6); NOT re-read "
             "firsthand this pass (OCR illegible; headline in the item "
             "index). Corroborates the 1940-07-15 seed date."),
}
reg["src_eg_railgaz_1940"] = {
    "id": "src_eg_railgaz_1940",
    "title": "The Railway Gazette, vol. 73, no. 4, 26 Jul 1940, p. 104, 'Summer Time in Egypt'",
    "url": "https://archive.org/download/sim_railway-gazette-international_1940-07-26_73_4/page/n19_w1600.jpg",
    "license": "Public domain — published 26 Jul 1940.",
    "attribution": "The Railway Gazette",
    "note": ("Mop-up-186 Pass B (text research 2026-11-06): after the fact: "
             "'Summer time was introduced in Egypt on July 15, for the "
             "first time in Egyptian history. Clocks were advanced one hour, "
             "thus being two hours ahead of British Summer Time' (= GMT+3, "
             "since BST was GMT+1). Read by OCO by eye; NOT re-read "
             "firsthand this pass. Corroborates the 1940-07-15 seed date."),
}
reg["src_eg_volkskrant_1941"] = {
    "id": "src_eg_volkskrant_1941",
    "title": "De Volkskrant, 12 Apr 1941, 'Engelse eis aan Egypte' (Delpher, KB)",
    "url": "https://resolver.kb.nl/resolve?urn=ABCDDD:010843995:mpeg21:a0096:ocr",
    "license": "Contemporary press (1941) — facts cited only; reuse terms for the text not verified. Research-lead-only for text.",
    "attribution": "De Volkskrant, via Delpher",
    "note": ("Mop-up-186 Pass B (text research 2026-11-06): five Dutch "
             "dailies of 12 Apr 1941 carry the same wire: 'Op bevel van de "
             "Engelse militaire autoriteiten wordt in Egypte van 15 April "
             "tot 15 September de zomertijd ingevoerd' — by order of the "
             "British military authorities, summer time is introduced in "
             "Egypt from 15 April to 15 September [1941]. A witness to the "
             "military order, not the order. Read by OCO on Delpher; "
             "Delpher text fetch returned HTTP 403 this pass, so NOT "
             "re-read firsthand. Corroborates the 1941-04-15 seed date."),
}
reg["src_eg_bataviaasch_1941"] = {
    "id": "src_eg_bataviaasch_1941",
    "title": "Bataviaasch Nieuwsblad, 16 Sep 1941, 'Egyptische Zomertijd eindigt' (Delpher, KB)",
    "url": "https://resolver.kb.nl/resolve?urn=ddd:011222007:mpeg21:a0110:ocr",
    "license": "Contemporary press (1941) — facts cited only; reuse terms for the text not verified. Research-lead-only for text.",
    "attribution": "Bataviaasch Nieuwsblad, via Delpher",
    "note": ("Mop-up-186 Pass B (text research 2026-11-06): Reuter, Cairo, "
             "15 Sep 1941: 'De Egyptische zomertijd eindigt hedennacht. De "
             "klokken zullen te middernacht een uur worden teruggezet.' — "
             "Egyptian summer time ends tonight; the clocks will be put back "
             "one hour at midnight. The one wartime item that states the "
             "hour. Read by OCO on Delpher; Delpher text fetch returned HTTP "
             "403 this pass, so NOT re-read firsthand. Corroborates the "
             "1941-09-16 seed date and hour."),
}
reg["src_eg_vaderland_1942"] = {
    "id": "src_eg_vaderland_1942",
    "title": "Het Vaderland, 25 Mar 1942, 'Zomertijd in Egypte' (Delpher, KB)",
    "url": "https://resolver.kb.nl/resolve?urn=ddd:010020196:mpeg21:a0062:ocr",
    "license": "Contemporary press (1942) — facts cited only; reuse terms for the text not verified. Research-lead-only for text.",
    "attribution": "Het Vaderland, via Delpher",
    "note": ("Mop-up-186 Pass B (text research 2026-11-06): Radio Cairo, "
             "relayed 25 Mar 1942: an ordinance reintroduces summer time on "
             "1 April; 'Hij zal van kracht zijn tot 10 December' — the end "
             "as the OCR reads it ('10 December') disagrees with "
             "Proclamation 237's printed '10 septembre 1942' and with "
             "tzdb's 27 October; OCO left it open and so do I. The "
             "proclamation itself (src_eg_proc237_1942, visually verified) "
             "governs: 10 September. Read by OCO on Delpher; Delpher text "
             "fetch returned HTTP 403 this pass, so NOT re-read firsthand."),
}
reg["src_eg_palpost_1942_1945"] = {
    "id": "src_eg_palpost_1942_1945",
    "title": "The Palestine Post (Jerusalem), 1942-09-03 to 1945-04-01, 12 articles (JPress / National Library of Israel)",
    "url": "https://www.nli.org.il/en/newspapers/?a=d&d=pls19421029-01.2.87",
    "license": "Contemporary press (1942-45) — facts cited only. Presumed public domain in Israel (anonymous press work, 70-year term expired); verify before reproducing text. Research-lead-only for text.",
    "attribution": "The Palestine Post, via JPress (NLI)",
    "note": ("Mop-up-186 Pass B (text research 2026-11-06): twelve articles "
             "in The Palestine Post (Jerusalem). The 1942 items were read "
             "FIRSTHAND in JPress by the live-browser leg (2026-11-06, 27m; "
             "see mop186-browser-findings.json): 1942-10-29 p. 2, Palestine "
             "Railways notice, verbatim — 'RETURN TO STANDARD TIME ON "
             "NOVEMBER 1, 1942. In consequence of the return to Standard "
             "time which will be effected at midnight on the 31st "
             "October/1st November, 1942, in Palestine, Egypt and "
             "Trans-Jordan ...'; 1942-10-30 same notice (Syria added); "
             "1942-09-03 'EGYPTIAN SUMMER TIME EXTENDED ... extending Summer "
             "Time until October 10'; 1942-10-13 postponement note ('deferred "
             "owing to a decision to postpone the return to standard time in "
             "Egypt'). The 1945 items: the 1945-10-23 Palestine Railways "
             "notice was read FIRSTHAND in JPress — 'RETURN TO STANDARD TIME "
             "ON NOVEMBER 1, 1945 ... at midnight on October 31 / November 1 "
             "1945 in Palestine, Egypt, Syria, Lebanon and Trans-Jordan' "
             "(signed A. F. Kirby, Haifa 19 Oct 1945); the 1945-10-31 "
             "'PUT YOUR CLOCK BACK TONIGHT' item covers Palestine only, and "
             "JPress searches found no Egypt return report in the 31 Oct-1 "
             "Nov 1945 issues. Other items (1943-03-31 'at 0001 hours on "
             "April 1, 1943'; 1943-09-29 Military Governor's Order; "
             "1943-10-26/28 and 1944-10-29 railway notices; 1944-03-31; "
             "1945-04-01) were read by OCO in a signed-in JPress session "
             "(NLI text fetch 403'd for the text passes) and are quoted "
             "verbatim in OCO's patch/README/EG.json (src-eg-oco-2026)."),
}
reg["src_eg_ahram_2025"] = {
    "id": "src_eg_ahram_2025",
    "title": "Al-Ahram (daily), 25 Apr 2025, '85 عاما على أول عمل بالتوقيت الصيفى.. طاهر اللوزى يقترح ساعة الصيف عام 1940'",
    "url": "https://gate.ahram.org.eg/daily/News/205203/1180/978558/",
    "license": "Contemporary press (Al-Ahram, 2025) — facts cited only; reuse terms not verified. Research-lead-only for text.",
    "attribution": "Al-Ahram",
    "note": ("Mop-up-186 Pass B (text research 2026-11-06): Al-Ahram history "
             "column (Yusra El-Sharkawy, 25 Apr 2025) reprinting Al-Ahram of "
             "14-16 July 1940: the notice 'قدم ساعتك ستين دقيقة' (advance "
             "your clock sixty minutes) appeared 14 July 1940; the change "
             "was made 'بطريق الأمر العسكري' (by way of a military order) "
             "under the Hassan Sabry government, with an explanatory "
             "memorandum; the first summer hour ran until its end on 30 Sep "
             "1940, with a promise that 'another order will be issued at "
             "the end of summer restoring the time'. The 1940 issues "
             "themselves are behind Al-Ahram's paid archive and were NOT "
             "read (by OCO or this pass). gate.ahram.org.eg text fetch is "
             "blocked by policy this pass; OCO read the 2025 column in a "
             "real browser. Corroborates the 1940-07-15 and 1940-10-01 seed "
             "dates. The same column is the source of the 1904 "
             "'unification' hint (a 1940 explanatory memorandum dates a "
             "further unification of Egyptian time to 1904, without a law) "
             "— open lead, see mop186-A-findings.json."),
}
# --- Pass C: 1957-90 ---
reg["src-eg-usno-1989"] = {
    "id": "src-eg-usno-1989",
    "title": "U.S. Naval Observatory worldwide time list, 1989-01-19: 'EGYPT 3 H AHEAD OF UTC MAY 17 - SEP 30 (AFTER RAMADAN)' — as printed in IANA tzdata 1997h, africa file",
    "url": "https://data.iana.org/time-zones/releases/tzdata1997h.tar.gz",
    "license": "Public domain — U.S. government work, as carried in the public-domain IANA tz database (tzdata1997h).",
    "attribution": "U.S. Naval Observatory, via IANA tzdata",
    "note": ("Mop-up-186 Pass C (text research 2026-11-06): verified "
             "independently this pass — downloaded tzdata1997h.tar.gz from "
             "data.iana.org and read the africa file; the USNO note appears "
             "verbatim in the Egypt section ('From U. S. Naval Observatory "
             "(1989-01-19)'). Contemporaneous non-astronomical observation "
             "corroborating the 17 May 1988 start. The note was dropped from "
             "tzdb in release 1997i."),
}
reg["src-eg-oco-2026"] = {
    "id": "src-eg-oco-2026",
    "title": "Ivan Petrov Ivanov, 'Egypt's clocks', tzOCO (OCO Time Zone Database), Zenodo record 22727268, version 2026e+oco.2026-10-06",
    "url": "https://zenodo.org/records/22727268",
    "license": "CC BY 4.0 (transcriptions, translations, grades, arrangement and analysis; facts/dates/hours are public-domain facts). Companion page https://oco.bg/tz/egypt.",
    "attribution": "Ivan Petrov Ivanov (OCO)",
    "note": ("Mop-up-186 Passes B and C (text research 2026-11-06): "
             "secondary source that NAMED the five framework laws and "
             "supplied the Gazette plate scans + the "
             "africa-cairo-1900-1988.patch; used as a finding aid and "
             "corroboration. Every plate was re-read firsthand by Pass C, "
             "the USNO note was re-verified in tzdata1997h, and the "
             "manshurat node metadata was checked directly. Pass B used it "
             "as the route to the 1940-45 press sources (Hong Kong Daily "
             "Press, Railway Gazette, Dutch dailies, Palestine Post), whose "
             "transcriptions it quotes verbatim; those items were NOT "
             "re-read firsthand by the text passes (Delpher/JPress 403). "
             "OCO's own caveats adopted here: instruments read off "
             "manshurat.org (third-party host), not the state printer "
             "alamiria.com; no clock hour in any statute; 1983/1984/1989 "
             "still open in OCO's record."),
}
reg["src-eg-tzdb-2026"] = {
    "id": "src-eg-tzdb-2026",
    "title": "IANA Time Zone Database, africa file, main branch (fetched 2026-11-06)",
    "url": "https://raw.githubusercontent.com/eggert/tz/main/africa",
    "license": "Public domain (IANA tz database).",
    "attribution": "IANA Time Zone Database",
    "note": ("Mop-up-186 Pass C (text research 2026-11-06): negative "
             "evidence — the Egypt rules 1957-1994 carry NO source comment; "
             "the file header states the source for data through 1990 is "
             "Shanks, 'contains many errors and cites no sources'. The "
             "Sep 30 3:00 (1959-1965) vs Oct 1 3:00 (1966-1994) split is "
             "therefore an uncited Shanks convention, not a decree change. "
             "Also confirms tzdb still carries the phantom 1976-1981 and "
             "1985-1987 seasons and the wrong 1988 May 1 start — OCO's "
             "patch is not yet upstream."),
}
reg["src-eg-manshurat-tax1542"] = {
    "id": "src-eg-manshurat-tax1542",
    "title": "منشورات قانونية (manshurat.org) — التوقيت الصيفي taxonomy index (term 1542)",
    "url": "https://manshurat.org/taxonomy/term/1542",
    "license": "Free legal database; index listing consulted 2026-11-06. Listing itself is a finding aid, not data.",
    "attribution": "manshurat.org",
    "note": ("Mop-up-186 Pass C (text research 2026-11-06): negative "
             "evidence — the index lists Laws 113/1945, 108/1957, 51/1982, "
             "4/1985, 141/1988, 14/1995, 41/2011, 35/2014, 24/2015, 24/2023 "
             "— and NOTHING between 1957 and 1982, and no 1983, 1984 or "
             "1989 instrument of any kind. The per-year Ramadan-deferral "
             "decisions, if published, are not in this index; they would be "
             "in the Gazette's Cabinet/ministerial-decision series, which "
             "was not searched."),
}
reg["src-eg-banker-2023"] = {
    "id": "src-eg-banker-2023",
    "title": "ما هي قصة التوقيت الصيفي في مصر؟ (What is the story of summer time in Egypt?) — banker.news, 28 Apr 2023",
    "url": "https://www.banker.news/46962",
    "license": "Unknown/proprietary — RESEARCH LEAD ONLY, do not ingest.",
    "attribution": "banker.news",
    "note": ("Mop-up-186 Pass C (text research 2026-11-06): contemporary "
             "Egyptian press summary of the law sequence (Law 113/1945; Law "
             "108/1957 May-Sep; Law 87/1975 abolition; 1982 return; 1985 "
             "abolition; Law 141/1988 May-Sep except Ramadan; Law 14/1995). "
             "Matches the instruments exactly; mild corroboration only, "
             "adds no dates."),
}

# ================= Registry upgrades (mop-up-22 metadata-only entries) ====
reg["src-eg-law108-1957"]["url"] = "https://manshurat.org/node/40157"
reg["src-eg-law108-1957"]["note"] = (
    "Mop-up-186 Pass C (text research 2026-11-06): READ FIRSTHAND from the "
    "Gazette plate (Zenodo 22727268, file "
    "01_1957-05-08_WM-36bisA_law-108-1957_TEXT.png) and manshurat node "
    "metadata (issued 7 May 1957, published 8 May 1957, in force 10 May "
    "1957). Law No. 108 of 1957, al-Waqa'i' al-Misriyya issue 36bisA, "
    "8 May 1957. Art. 1: legal time +60 min from 1 May to end of September "
    "each year — NO Ramadan clause, NO clock hour. Art. 2: in force from "
    "10 May 1957. The irregular 1957 start (10 May) is the law's own "
    "commencement, not a Ramadan deferral (Ramadan 1376 ending ~9 May 1957 "
    "is coincidence). PDF: https://manshurat.org/sites/default/files/"
    "108_44.pdf. (Mop-up-22 had registered the instrument metadata only.)")
reg["src-eg-law141-1988"]["url"] = "https://manshurat.org/node/31631"
reg["src-eg-law141-1988"]["note"] = (
    "Mop-up-186 Pass C (text research 2026-11-06): READ FIRSTHAND from the "
    "Gazette plate (Zenodo file 05_1988-05-12_JR-19-p751_law-141-1988_TEXT"
    ".png) and manshurat node metadata (issued 9 May 1988, published "
    "12 May 1988, in force 13 May 1988). Law No. 141 of 1988, al-Jarida "
    "al-Rasmiyya issue 19, 12 May 1988, p. 751. Art. 1: 1 May - end of "
    "September, +60 min. Art. 2: Ramadan excepted each year. Art. 3: in "
    "force the day after publication. Dual date on plate: 22 Ramadan 1408 "
    "= 9 May 1988 (fixes 1 Ramadan 1408 at 18 April 1988; Ramadan ended "
    "16 or 17 May 1988). Consequence: the 1988 season started 17 May, not "
    "1 May (see src-eg-usno-1989). PDF: "
    "https://manshurat.org/sites/default/files/141_88.pdf (per node). "
    "(Mop-up-22 had registered the instrument identity only.)")
reg["src-eg-law87-1975"]["url"] = "https://manshurat.org/node/30723"
reg["src-eg-law87-1975"]["note"] = (
    "Mop-up-186 Pass C (text research 2026-11-06): RE-VERIFIED FIRSTHAND "
    "from the Gazette plate (Zenodo file "
    "02_1975-08-30_JR-35bis-p4_law-87-1975_TEXT.png) and node metadata "
    "(issued 24 Aug 1975, published 30 Aug 1975, in force 1 Sep 1975). "
    "Art. 1 repeals Law 108/1957 unconditionally, no saving clause; Art. 2 "
    "in force from 1 Sep 1975. No clock hour in the statute. (Mop-up-22 "
    "anchor; re-verified this run.)")
reg["src-eg-law51-1982"]["url"] = "https://manshurat.org/node/32831"
reg["src-eg-law51-1982"]["note"] = (
    "Mop-up-186 Pass C (text research 2026-11-06): RE-VERIFIED FIRSTHAND "
    "from the Gazette plate (Zenodo file "
    "03b_1982-07-05_JR-26bis-p2_law-51-1982_TEXT.png) and node metadata "
    "(issued 30 Jun 1982, published 5 Jul 1982, in force 25 Jul 1982). "
    "Art. 1: 1 May - end of September, +60 min. Art. 2: Ramadan excepted "
    "each year. Art. 3: in force Sunday 25 Jul 1982. Dual date on plate: "
    "9 Ramadan 1402 = 30 June 1982 (fixes 1 Ramadan 1402 at 22 June 1982; "
    "Ramadan 1402 ended ~21 July 1982, before commencement, so Art. 2 had "
    "nothing to except in 1982). Plate also carries Dar al-Kutub deposit "
    "65/1982. (Mop-up-22 anchor; re-verified this run.)")
reg["src-eg-law4-1985"]["url"] = "https://manshurat.org/node/32973"
reg["src-eg-law4-1985"]["note"] = (
    "Mop-up-186 Pass C (text research 2026-11-06): READ FIRSTHAND from the "
    "Gazette plate (Zenodo file 04_1985-04-30_JR-17bis_law-4-1985_TEXT.png) "
    "and manshurat node metadata (issued 23 Apr 1985, published 30 Apr "
    "1985, in force 1 May 1985). Law No. 4 of 1985, al-Jarida al-Rasmiyya "
    "issue 17bis, 30 Apr 1985, p. 2. Art. 1 repeals Law 51/1982; Art. 2 in "
    "force the day after publication. Repeals ONLY Law 51/1982 and does not "
    "revive Law 108/1957 (already repealed 1975), so from 1 May 1985 "
    "nothing at all stood — the seed's 1985-1987 seasons are phantoms "
    "(already encoded as no-ops by mop-up-22). (Mop-up-22 had registered "
    "the instrument identity only; full citation recovered this run.)")

# ================= Row notes =================
NOTE_1900_CORR = (
    "Mop-up-186 (Pass A, 2026-11-06): Egypt's general adoption of standard "
    "time was 1 Sep 1900, NOT 1 Oct — Nature vol. 62 no. 1617 (25 Oct 1900) "
    "p. 626 reports a notice in the official journal that 'on and after "
    "September 1 universal time will be adopted in Egypt' (noonday signal "
    "at mean noon of the 30th meridian E = EET). The seed's 1 Oct date is "
    "the Alexandria/Port Said harbour time-ball switch, per the same "
    "notice; the later tables (NIE 1905; Gould/NIST Circular 406, 1935) "
    "repeat the harbour date. Instant 1900-08-31T21:54:51Z = 1 Sep 00:00 "
    "local at the old offset (midnight is the natural reading of 'on and "
    "after September 1'; no hour stated anywhere), hence probable. The "
    "notice's text/number/gazette issue remain unlocated "
    "(src_mop186_nature_1900). Offset before is this city's T11 "
    "longitude-derived LMT; Milne's reported observatory value for Cairo "
    "is 2:05:08.9 (7509s) — the T11 value is kept for global T11 "
    "consistency (see t9b-m4-milne-cairo-lmt).")
NOTE_1900_HARBOUR = (
    " The same Nature notice states the Alexandria and Port Said time balls "
    "were dropped by EET 'on and after October 1' — a harbour-signal "
    "change, not a civil-clock change; civil time in this city followed "
    "the 1 Sep general adoption, so no Oct-1 civil row is encoded.")
NOTE_1900_NOOP_TAIL = (
    " Mop-up-186 (Pass A): this city was already on +2:00 (EET) since "
    "1 Sep 1900 (see the 1900-08-31T21:54:51Z correction row), so no "
    "transition occurred at the seed's 1 Oct instant. The seed's "
    "1900-09-30T21:54:51Z instant encodes the Alexandria/Port Said harbour "
    "time-ball switch, not the general adoption (Nature 1900, "
    "src_mop186_nature_1900). Original T11 note: ")
NOTE_1942_START_NOOP = (
    "Mop-up-186 (Pass B): no transition at the seed's midnight instant — "
    "clocks had already advanced at 23:00 local on 31 Mar 1942 (see the "
    "1942-03-31T21:00:00Z correction row, Proclamation No. 237).")
NOTE_1942_START_CORR = (
    "Mop-up-186 (Pass B): Proclamation No. 237, Journal officiel No. 54 "
    "extraordinaire, 23 Mar 1942, read in full + visually verified from "
    "the CEAlex scan: 'à 23 heures de la nuit du 31 mars au 1er avril "
    "1942, l'heure actuelle sera avancée de soixante minutes' — clocks "
    "advanced 23:00 local 31 Mar 1942, one hour earlier than the seed's "
    "midnight. Season originally to 10 Sep 1942 (later extended; see the "
    "1942 end rows). Do not generalise the 23:00 hour to other years "
    "(1943 start was 00:01).")
NOTE_1942_END_NOOP = (
    "Mop-up-186 (Pass B): no return on 27 Oct 1942 — the seed's date "
    "matches no document. Proclamation 237's season (to 10 Sep) was "
    "extended by military order to 10 Oct (Palestine Post 1942-09-03), the "
    "return then postponed (Palestine Post 1942-10-13), and the return "
    "finally took place at midnight 31 Oct/1 Nov (see the "
    "1942-10-31T21:00:00Z row).")
if BROWSER_1942_END == "confirmed":
    NOTE_1942_END_CORR = (
        "Mop-up-186 (Pass B + live-browser leg, 2026-11-06): the real 1942 "
        "return — Palestine Post 1942-10-29/30, Palestine Railways notice, "
        "read FIRSTHAND in JPress: 'RETURN TO STANDARD TIME ON NOVEMBER 1, "
        "1942 ... at midnight on the 31st October/1st November, 1942, in "
        "Palestine, Egypt and Trans-Jordan'. 1942 joins the 1943-45 Nov-1 "
        "rule. See mop186-browser-findings.json.")
elif BROWSER_1942_END == "refuted":
    NOTE_1942_END_CORR = (
        "Mop-up-186 (Pass B): the real 1942 return per the Palestine Post "
        "1942-10-29/30 railway notice as transcribed by OCO — BUT the "
        "live-browser leg could not confirm the notice wording; see "
        "mop186-browser-findings.json. Treat as probable, not certain.")
else:
    NOTE_1942_END_CORR = (
        "Mop-up-186 (Pass B): the real 1942 return — Palestine Post "
        "1942-10-29/30, Palestine Railways notice, as transcribed verbatim "
        "by OCO (JPress text fetch 403'd; live-browser leg BLOCKED — see "
        "mop186-browser-findings.json): 'RETURN TO STANDARD TIME ON "
        "NOVEMBER 1, 1942 ... at midnight on the 31st October/1st November, "
        "1942, in Palestine, Egypt and Trans-Jordan'. 1942 joins the "
        "1943-45 Nov-1 rule.")
if BROWSER_1945 == "found":
    NOTE_1945_TAIL = (" Live-browser leg (2026-11-06, 27m, JPress): the "
                      "missing link was FOUND — Palestine Post 1945-10-23, "
                      "Palestine Railways notice (signed A. F. Kirby, Haifa "
                      "19 Oct 1945): 'RETURN TO STANDARD TIME ON NOVEMBER "
                      "1, 1945 ... at midnight on October 31 / November 1 "
                      "1945 in Palestine, Egypt, Syria, Lebanon and "
                      "Trans-Jordan'. The 1945-10-31 issue's 'PUT YOUR CLOCK "
                      "BACK TONIGHT' item covers Palestine only and no Egypt "
                      "item appears in the 31 Oct-1 Nov issues, but the "
                      "23 Oct railway notice names Egypt explicitly and "
                      "fixes the instant. timeofdate's +3-through-1949 claim "
                      "is REFUTED. The Egyptian Council decision's own text "
                      "remains unlocated, so the row stays probable, not "
                      "certain. See mop186-browser-findings.json.")
elif BROWSER_1945 == "not-found":
    NOTE_1945_TAIL = (" Live-browser leg (2026-11-06): the Palestine Post "
                      "1945-10-31 and 1945-11-01 issues were read and carry "
                      "NO report of a Nov-1-1945 reversion — the October "
                      "1945 Council decision remains the missing link; see "
                      "mop186-browser-findings.json.")
else:
    NOTE_1945_TAIL = (" Live-browser leg (2026-11-06): the Palestine Post "
                      "1945-10-31/11-01 check was BLOCKED (JPress "
                      "unreachable) — see mop186-browser-findings.json.")
NOTE_1945_ANNOT = (
    "Mop-up-186 (Pass B): the seed's Nov-1-1945 reversion STANDS as "
    "probable, not certain. Decree-Law 113/1945 (in force 6 Oct 1945) left "
    "season dates to a Council of Ministers decision, and the October 1945 "
    "decision is unlocated; the reversion rests on the 1942-44 Nov-1 "
    "pattern, the statute, and two independent compilations showing +2 for "
    "1946-49. timeofdate's +3-through-1949 claim is uncorroborated and "
    "contradicted by weight of evidence." + NOTE_1945_TAIL)
NOTE_1983_ANNOT = (
    "Mop-up-186 (Pass C): 12 Jul 1983 start is a Ramadan-deferral inference "
    "under Law 51/1982 Art. 2 (Ramadan 1403 ended ~10/11 Jul 1983); NO "
    "instrument located for the date, and whether Art. 2 was honoured by a "
    "late start or a mid-season suspension is unsettled. Seed instant kept, "
    "flagged probable.")
NOTE_1988_NOOP = (
    "Mop-up-186 (Pass C): no DST start on 1 May 1988 — no summer-time law "
    "was in force (Law 51/1982 repealed by Law 4/1985; Law 141/1988 in force "
    "only from 13 May 1988, and 13 May fell inside Ramadan 1408). See the "
    "1988-05-16T23:00:00Z correction row.")
NOTE_1988_CORR = (
    "Mop-up-186 (Pass C): 1988 season started 17 May 1988, not 1 May. Law "
    "141/1988 (JR 19, 12 May 1988, in force 13 May; Art. 2 excepts Ramadan) "
    "+ USNO list 1989-01-19: 'EGYPT 3 H AHEAD OF UTC MAY 17 - SEP 30 "
    "(AFTER RAMADAN)' (src-eg-usno-1989). 17 May 1988 was Eid al-Fitr 1408; "
    "17-vs-18 May ambiguity remains (Ramadan's last day 16 or 17 May), "
    "USNO says 17 May. Hour 01:00 local is convention (no hour in the "
    "statute).")
NOTE_1989_ANNOT = (
    "Mop-up-186 (Pass C): 6 May 1989 start is a Ramadan-deferral inference "
    "under Law 141/1988 Art. 2 (Ramadan 1409 ended ~5 May 1989; 6 May was "
    "Eid al-Fitr); NO instrument located for the date. Seed instant kept, "
    "flagged probable.")
NOTE_1976_81_APPEND = (
    " Mop-up-186 (Pass C): corroboration strengthened — Law 51/1982 (read "
    "firsthand from the Gazette plate) had to re-establish a summer-time "
    "system in 1982, and the manshurat summer-time index lists no act "
    "between Law 108/1957 and Law 51/1982 (src-eg-manshurat-tax1542). Stays "
    "probable: Decree-Law 113/1945's delegation is unrepealed on the record, "
    "and the Gazette Cabinet-decision series (the route to any season "
    "decisions) remains unsearched.")
NOTE_1985_87_APPEND = (
    " Mop-up-186 (Pass C): Law 4/1985 now read firsthand from the Gazette "
    "plate (JR 17bis, 30 Apr 1985, p. 2; issued 23 Apr, in force 1 May "
    "1985) — the repeal of Law 51/1982 is certain (registry entry "
    "upgraded). Stays probable: the Gazette Cabinet-decision series "
    "remains unsearched (see the 1976-81 rows' note on Decree-Law "
    "113/1945).")
NOTE_1975_APPEND = (
    " Mop-up-186 (Pass C): Law 87/1975 re-verified firsthand from the "
    "Gazette plate (JR 35bis, 30 Aug 1975, p. 4; Art. 1 repeals Law "
    "108/1957 unconditionally; Art. 2 in force 1 Sep 1975). Hour remains "
    "the conventional reading (no hour in the statute); stays probable.")

# ================= City rows =================
n_new_rows = 0
n_rewritten = 0
for k in EG:
    city = cities[k]
    ovs = city["overrides"]

    # --- 1900: rewrite the T11 row at the seed instant as a no-op ---
    rows_1900 = [o for o in ovs if o["at_utc"] == "1900-09-30T21:54:51Z"]
    assert len(rows_1900) == 1, (k, rows_1900)
    r1900 = rows_1900[0]
    lmt = r1900["offset_before_s"]
    assert r1900["offset_after_s"] == 7200 and r1900["source"] == "src_t11_lmt_longitude", (k, r1900)
    assert "Mop-up-186" not in r1900["note"]
    orig_note = r1900["note"]
    r1900["offset_before_s"] = 7200
    r1900["abbr_before"] = "EET"
    r1900["kind"] = "admin"
    r1900["certainty"] = "probable"
    r1900["source"] = "src_mop186_nature_1900"
    r1900["note"] = ("T11 backfill row, REWRITTEN as a no-op by mop-up-186: "
                     + NOTE_1900_NOOP_TAIL + orig_note)
    n_rewritten += 1

    # --- 1900: correction row at 1900-08-31T21:54:51Z ---
    note_1900 = NOTE_1900_CORR
    if k in ("alexandria-eg", "port-said-eg"):
        note_1900 += NOTE_1900_HARBOUR
    ovs.append({
        "at_utc": "1900-08-31T21:54:51Z",
        "offset_before_s": lmt,
        "offset_after_s": 7200,
        "abbr_before": "LMT",
        "abbr_after": "EET",
        "kind": "standard",
        "source": "src_mop186_nature_1900",
        "certainty": "probable",
        "note": note_1900,
    })
    n_new_rows += 1

    # --- 1942 start: no-op at seed midnight + correction at 23:00 local ---
    ovs.append({
        "at_utc": "1942-03-31T22:00:00Z",
        "offset_before_s": 10800,
        "offset_after_s": 10800,
        "abbr_before": "EEST",
        "abbr_after": "EEST",
        "kind": "admin",
        "source": "src_eg_proc237_1942",
        "certainty": "certain",
        "note": NOTE_1942_START_NOOP,
    })
    ovs.append({
        "at_utc": "1942-03-31T21:00:00Z",
        "offset_before_s": 7200,
        "offset_after_s": 10800,
        "abbr_before": "EET",
        "abbr_after": "EEST",
        "kind": "war",
        "source": "src_eg_proc237_1942",
        "certainty": "certain",
        "note": NOTE_1942_START_CORR,
    })
    n_new_rows += 2

    # --- 1942 end: no-op at seed Oct-27 + correction Nov 1 ---
    ovs.append({
        "at_utc": "1942-10-26T21:00:00Z",
        "offset_before_s": 10800,
        "offset_after_s": 10800,
        "abbr_before": "EEST",
        "abbr_after": "EEST",
        "kind": "admin",
        "source": "src_eg_palpost_1942_1945",
        "certainty": "probable",
        "note": NOTE_1942_END_NOOP,
    })
    ovs.append({
        "at_utc": "1942-10-31T21:00:00Z",
        "offset_before_s": 10800,
        "offset_after_s": 7200,
        "abbr_before": "EEST",
        "abbr_after": "EET",
        "kind": "war",
        "source": "src_eg_palpost_1942_1945",
        "certainty": "probable",
        "note": NOTE_1942_END_CORR,
    })
    n_new_rows += 2

    # --- 1945 reversion annotation (matches seed) ---
    ovs.append({
        "at_utc": "1945-10-31T21:00:00Z",
        "offset_before_s": 10800,
        "offset_after_s": 7200,
        "abbr_before": "EEST",
        "abbr_after": "EET",
        "kind": "dst",
        "source": "src_eg_law113_1945",
        "certainty": "probable",
        "note": NOTE_1945_ANNOT,
    })
    n_new_rows += 1

    # --- 1983 start annotation (matches seed) ---
    ovs.append({
        "at_utc": "1983-07-11T23:00:00Z",
        "offset_before_s": 7200,
        "offset_after_s": 10800,
        "abbr_before": "EET",
        "abbr_after": "EEST",
        "kind": "dst",
        "source": "src-eg-law51-1982",
        "certainty": "probable",
        "note": NOTE_1983_ANNOT,
    })
    n_new_rows += 1

    # --- 1988: no-op at seed May-1 + correction May 17 ---
    ovs.append({
        "at_utc": "1988-04-30T23:00:00Z",
        "offset_before_s": 7200,
        "offset_after_s": 7200,
        "abbr_before": "EET",
        "abbr_after": "EET",
        "kind": "admin",
        "source": "src-eg-law141-1988",
        "certainty": "probable",
        "note": NOTE_1988_NOOP,
    })
    ovs.append({
        "at_utc": "1988-05-16T23:00:00Z",
        "offset_before_s": 7200,
        "offset_after_s": 10800,
        "abbr_before": "EET",
        "abbr_after": "EEST",
        "kind": "dst",
        "source": "src-eg-law141-1988",
        "certainty": "probable",
        "note": NOTE_1988_CORR,
    })
    n_new_rows += 2

    # --- 1989 start annotation (matches seed) ---
    ovs.append({
        "at_utc": "1989-05-05T23:00:00Z",
        "offset_before_s": 7200,
        "offset_after_s": 10800,
        "abbr_before": "EET",
        "abbr_after": "EEST",
        "kind": "dst",
        "source": "src-eg-law141-1988",
        "certainty": "probable",
        "note": NOTE_1989_ANNOT,
    })
    n_new_rows += 1

    # --- Note appends to the mop-up-22 phantom-season no-ops ---
    for o in ovs:
        if o["at_utc"] in ("1976-04-30T23:00:00Z", "1976-10-01T00:00:00Z",
                           "1977-04-30T23:00:00Z", "1977-10-01T00:00:00Z",
                           "1978-04-30T23:00:00Z", "1978-10-01T00:00:00Z",
                           "1979-04-30T23:00:00Z", "1979-10-01T00:00:00Z",
                           "1980-04-30T23:00:00Z", "1980-10-01T00:00:00Z",
                           "1981-04-30T23:00:00Z", "1981-10-01T00:00:00Z"):
            assert "Mop-up-186" not in o["note"], (k, o["at_utc"])
            o["note"] += NOTE_1976_81_APPEND
        elif o["at_utc"] in ("1985-04-30T23:00:00Z", "1985-10-01T00:00:00Z",
                             "1986-04-30T23:00:00Z", "1986-10-01T00:00:00Z",
                             "1987-04-30T23:00:00Z", "1987-10-01T00:00:00Z"):
            assert "Mop-up-186" not in o["note"], (k, o["at_utc"])
            o["note"] += NOTE_1985_87_APPEND
        elif o["at_utc"] == "1975-08-31T21:00:00Z":
            assert "Mop-up-186" not in o["note"], (k, o["at_utc"])
            o["note"] += NOTE_1975_APPEND

    # Keep the override list sorted by at_utc (string sort works: the
    # -9999 marker sorts first, all other instants are 4-digit years).
    ovs.sort(key=lambda o: o["at_utc"])
    ats = [o["at_utc"] for o in ovs]
    assert len(ats) == len(set(ats)), (k, "duplicate at_utc")

# ================= Merged-chain check (zone + city overrides) ==============
def merged_chain(zone_name, city):
    merged = {}
    for t in zones[zone_name]["transitions"]:
        merged[t["at_utc"]] = dict(t)
    for o in city["overrides"]:
        merged[o["at_utc"]] = dict(o)
    rows = [merged[k] for k in sorted(merged)]
    prev = None
    for r in rows:
        if prev is not None:
            assert r["at_utc"] > prev["at_utc"], r
            assert r["offset_before_s"] == prev["offset_after_s"], (
                r["at_utc"], r["offset_before_s"], prev["offset_after_s"])
        prev = r
    return len(rows)

chain_lens = {}
for k in EG:
    chain_lens[k] = merged_chain("Africa/Cairo", cities[k])

with open(cities_p, "w", encoding="utf-8") as f:
    json.dump(cities, f, ensure_ascii=False, indent=1)
with open(reg_p, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=1)

# Re-verify on disk.
cities2 = json.load(open(cities_p))
reg2 = json.load(open(reg_p))
assert len(cities2) == n_keys_before, (len(cities2), n_keys_before)
assert sum(1 for v in cities2.values() if isinstance(v, dict)) == n_cities_before
assert len(reg2) == n_reg_before + 21, len(reg2)
for src in ("src_mop186_nature_1900", "src_mop186_nature_1908",
            "src_mop186_nist_1935", "src_mop186_lyons_1908",
            "src_mop186_cealex_pfe", "src_mop186_digegaz",
            "src_eg_proc237_1942", "src_eg_gtm_1942", "src_eg_law113_1945",
            "src_eg_hkdp_1940", "src_eg_railgaz_1940",
            "src_eg_volkskrant_1941", "src_eg_bataviaasch_1941",
            "src_eg_vaderland_1942", "src_eg_palpost_1942_1945",
            "src_eg_ahram_2025", "src-eg-usno-1989", "src-eg-oco-2026",
            "src-eg-tzdb-2026", "src-eg-manshurat-tax1542",
            "src-eg-banker-2023"):
    assert src in reg2, src
n_over = sum(len(v.get("overrides", [])) for k, v in cities2.items()
             if k != "_note")
assert n_over == n_over_before + n_new_rows, (n_over, n_new_rows)
assert n_new_rows == 70, n_new_rows
assert n_rewritten == 7, n_rewritten
print("mop-up-186 encode OK: %d new rows (+7 rewritten T11 rows); cities %d; "
      "sources %d (+21); overrides %d; chains %s"
      % (n_new_rows, len(cities2), len(reg2), n_over, chain_lens))

# Regenerate ATTRIBUTIONS.md (attributions only — no zone recompile).
sys.path.insert(0, os.path.join(DB, "tools"))
import compile_tzdata
compile_tzdata.regenerate_attributions(DB)
print("ATTRIBUTIONS.md regenerated")
