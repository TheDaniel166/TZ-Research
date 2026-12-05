#!/usr/bin/env python3
"""mop-up-284 summary builder (parent/coordinator).

Builds hidden_files/mop284-summary.json from:
- mop283-summary.json (46 open legs + 506 do_not_retry running total)
- mop284-A/B/C-findings.json (3 text-tier passes)
- mop284-parent-addendum.json (parent live-browser task 10:15-10:55 UTC + Gmail check)

Does NOT touch db/ (no cities, registry, changelog, progress writes).
"""
import json
import os

GOAL = os.path.expanduser(
    "~/workspace/goals/mit-licensed-timezone-history-database")
HID = os.path.join(GOAL, "hidden_files")

m283 = json.load(open(os.path.join(HID, "mop283-summary.json")))
pa = json.load(open(os.path.join(HID, "mop284-A-findings.json")))
pb = json.load(open(os.path.join(HID, "mop284-B-findings.json")))
pc = json.load(open(os.path.join(HID, "mop284-C-findings.json")))
add = json.load(open(os.path.join(HID, "mop284-parent-addendum.json")))

# ---- do_not_retry -------------------------------------------------------
PARENT_DNR = [
    "NEW (mop-284 parent, live browser 2026-11-18 10:15-10:55 UTC, L283-13): Altaiskaya pravda Jan 1957 SAMPLED via the port-443 IRBIS64+ viewer (guest login, reader card GUEST; per-issue records A33/1957/N, 'Postranichnyy prosmotr polnogo teksta' viewer; page images ~25-30 s per spread). Read: No. 1 (1 Jan, pp. 1-2 only), No. 13 (pp. 1-2), No. 20 (pp. 1-2), No. 26 (31 Jan, all 4 pp.) — NO 1 Mar 1957 reform announcement or advance notice in any page read. 22 January issues (Nos. 2-12, 14-19, 21-25) NOT read; Dec 1956 not started. Method notes: :81 PDF links still ERR_CONNECTION_REFUSED; https irbis path 404. IRBIS full-text search does NOT cover the 1957 newspaper PDFs — proved by control search 'Khraptsov' (a p.1 headline word in No. 26) returning only a 2020 collection; phrase searches ('chasovykh poyasov' 105 hits, earliest 1963; 'poyasnoe vremya' 39 hits) therefore cannot prove absence, and the viewer's in-document text search silently returns nothing on image-only PDFs. Do not re-read the 4 sampled issues for the reform item; follow-up is L284-9.",
    "NEW (mop-284 parent, live browser 2026-11-18 10:15-10:55 UTC, L283-9): East View on-demand Sovetskaya Sibir publication page https://on-demand.eastview.com/browse/publication/657/udb/12/ redirects to https://on-demand.eastview.com/login — sign-in required. The 'Issue count by year' table for 1957 could NOT be read. NOTE: the sign-in wall now covers publication pages too, not just the CDSP No. 7 issue page (mop-283). Do NOT retry the URL expecting open contents.",
    "NEW (mop-284 parent, live browser 2026-11-18 10:28-10:29 UTC, L283-10): archportal.nso.ru/doc_arc DNS failure in the live browser (DNS_PROBE_STARTED; same after reload). No F. R-1 / F. R-1133 search possible. DNS-dead in BOTH tiers now. Retry only when the host resolves.",
    "NEW (mop-284 parent, live browser 2026-11-18 10:29 UTC, L283-11/L281-5): altarchives.ru DNS failure in the live browser; archiv.ab.ru/catalog/search_org/ same DNS failure. No fond R834 opisi listing read. DNS-dead in BOTH tiers now. NOTE: archiv.ab.ru worked in the live browser in mop-280/281 (R-10 Op. 1 and R-834 Op. 4/5 rendered) — the failure may be environment-specific, not proof the site is down. Retry only when the hosts resolve.",
    "NEW (mop-284 parent, live browser 2026-11-18 10:15-10:55 UTC, L283-5): FLARE (resources.ials.sas.ac.uk/flare-foreign-official-government-gazettes-search) searched by title: 'Journal officiel du Dahomey', 'Journal officiel du Soudan francais', 'Journal officiel du Niger', title keyword 'Dahomey', full-text 'Niger' as control. Every search returned 'No Results Found'. No UK print holdings, classmarks or digitised links exist for these titles in the FLARE FOGG index (its country list is European). L283-5 CLOSED-negative.",
    "NEW (mop-284 parent, live browser 2026-11-18 10:15-10:55 UTC, L283-6/L281-4): ANOM IREL (recherche-anom.culture.gouv.fr) — Anubis bot-gate cleared automatically; 'Recherche libre' worked normally. 'Journal officiel du Dahomey' 1955-1955: 0 reponses. 'Journal officiel du Soudan' 1956-1956: 'Lineaire - 2 reponses dans 2 inventaires' (Fonds Gaston Boyer; Organisation commune des regions sahariennes); visible notice 219 APOM 23 is a personal file (1949-1982) merely mentioning 'Journal Officiel' — NOT 1956 JO Soudan holdings. Un-dated 'Journal officiel du Dahomey': 9 responses in 5 inventories, all 1890-1899 (cotes DAHO XV 1, DAHO VII 1, DAHO I 19/20/22). ANB portal FOUND: dan.gouv.bj, 'Recherche avancee' https://dan.gouv.bj/recherche loads; search 'Journal officiel du Dahomey' returns 'Aucun resultat trouve'; no microfilm-reels portal or ANOM-cooperation mention identified. L281-4 and L283-6 CLOSED.",
    "NEW (mop-284 parent, live browser 2026-11-18 10:15-10:55 UTC, L283-4/L282-5): Tulane Primo — library.tulane.edu Cloudflare check cleared (bot-challenge agent; environment replacement). Record https://library.search.tulane.edu/discovery/fulldisplay?docid=alma9935045493806326 (LCCN sn 94021931, OCLC 12275202): 'Le temps du Niger.', Service de l'information, Niamey, 'Began in 1960; ceased in 1974?; 1960-1974', 'Available at Amistad Research Center (Newspapers)'. Summary holdings run ONLY 1973-1974 (no. 2047-3155); May 1970 is NOT included — holdings begin 2 Jan 1973. L282-5 and L283-4 CLOSED-negative for Amistad.",
    "NEW (mop-284 parent, live browser 2026-11-18 10:15-10:55 UTC, L283-1): LoC Foreign Legal Gazettes Guide (loc.gov/collections/foreign-legal-gazettes/, 80,161 items) — ArcGIS dashboard (loc.maps.arcgis.com/apps/dashboards/72089675f5e845f99d8e6c12e892b96a). Filtering 'Select National Jurisdictions' to Benin, Mali, Niger returns only 5 rows, all modern republic gazettes with empty Historical Jurisdiction cells (Benin JORPB 2012/2014-, 1997-1998/2004-2011/2013, 1991-1995/1999/2002; Mali JORM 2018-; Niger JORN 2011-2013/2015/2017-). No JO Soudan, JO Dahomey or JORN entries and no 1955/1956 coverage. L283-1 CLOSED-negative.",
    "NEW (mop-284 parent, live browser 2026-11-18 10:15-10:55 UTC, L283-2): BL 'African official publications' guide PDF (bl.libguides.com/ld.php?content_id=35481121, 86 pp.) — contents cover Anglophone countries only; introduction states 'our official publications collections are strongest for Anglophone countries'. No Mali, Niger or Benin/Dahomey entries. Confirms Pass A closed-negative. L283-2 CLOSED-negative.",
    "NEW (mop-284 parent, live browser 2026-11-18 10:53-10:54 UTC, Leg 10 transport re-probes, 1 attempt each): poisk.ngonb.ru DNS failure; astro.uni-altai.ru DNS failure; archive.nso.ru DNS failure; e-archive.nso.ru DNS failure; guides.rusarchives.ru certificate error PERSISTS (NET::ERR_CERT_AUTHORITY_INVALID; Advanced shows no Proceed option — only Hide advanced / Reload). Pattern note: several Russian subdomains fail DNS in this browser environment while elib.altlib.ru and irbis.akunb.altlib.ru resolve normally — failures may be environment-specific rather than proof the sites are down.",
    "NEW (mop-284 parent): Gmail check 2026-11-18 10:14 UTC — no ANB Benin reply yet (ccodjo@gouv.bj / journalofficielbenin@gmail.com; sent 13 Nov 2026; replies take weeks; do NOT re-send). NEW: Daniel himself emailed MSU (Mr Ponder) on 2026-11-15 02:30 EST (message 1a1de1d88728afee) re 'Reel contents of Africana microfilm 7036 — Journal officiel du Dahomey, 1894-1955 (which reel holds Aug-Dec 1955?)' — a live enquiry by Daniel on leg L282-1; await his reply, do not duplicate.",
]
NEW_DNR = (
    [e for e in pa["do_not_retry"] if not e.startswith("REPEAT")]
    + pb["do_not_retry"] + pc["do_not_retry"] + PARENT_DNR
)
assert len(pa["do_not_retry"]) == 8, len(pa["do_not_retry"])
assert len(pb["do_not_retry"]) == 16, len(pb["do_not_retry"])
assert len(pc["do_not_retry"]) == 7, len(pc["do_not_retry"])
assert len(NEW_DNR) == 42, len(NEW_DNR)  # 8 + 16 + 7 + 11
DNR = [
    "CARRIED FORWARD: 506 entries from mop283-summary.json (mop-282 list of 454 + 52 new in mop-283), carried forward in full by reference — NOT duplicated here. The new entries added this run are listed below (Pass A 8, Pass B 16, Pass C 7, parent 11). Running total 548.",
] + NEW_DNR

# ---- open legs ----------------------------------------------------------
UPDATES = {
    "L272-2": "\nUPDATE (mop-284 Pass B, 2026-11-18 ~10:15 UTC): ONE text-tier probe only — cat.gpntb.ru still network error ('Page not found ... (network error (DNS, timeout, or connection refused))', no HTTP status, 1 attempt). GPNTB remains the only catalogue never actually searched. Print/reading-room + GPNTB-when-it-loads (live browser).",
    "L272-3": "\nUPDATE (mop-284 parent live browser, 2026-11-18 10:53 UTC): poisk.ngonb.ru DNS failure AGAIN (DNS_PROBE_STARTED, 1 attempt). 0 Sovetskaya Sibir issues read. Retry only when the host resolves. Hokkaido microfilm leg (L276-1) remains the concrete alternative.",
    "L272-4": "\nUPDATE (mop-284 Pass C, 2026-11-18 ~10:15 UTC): UNCHANGED — new-route attempt: WorldCat phrasing = noise only, no record; Russian exact-title search = only the known tzdata/RSUH citations. RSL/NLR/TSU/BnF SRU not re-probed per do-not-retry. No new catalogue route for Dolgov 1956.",
    "L272-6": "\nUPDATE (mop-284 Pass B, 2026-11-18 ~10:15 UTC): ADVANCED — new holding for the 1959 Sibrevkom collection: IAOO (Omsk) reference-information fund lists 'Sibirskiy revolyutsionnyy komitet (Sibrevkom), avgust 1918 - dekabr 1925 (Novosibirsk, 1959)'. Flagged discrepancy: IAOO says 'avgust 1918' vs 'Avgust 1919' everywhere else. New leg L284-5 (reading-room/scan target). cfc/e-archive/archportal not re-probed (DNS-dead, recorded). UPDATE (mop-284 parent live browser, 2026-11-18 10:53 UTC): e-archive.nso.ru DNS failure again. DNS-dead in BOTH tiers.",
    "L272-7": "\nUPDATE (mop-284 Pass B, 2026-11-18 ~10:15 UTC): UNCHANGED — one-attempt search for a new Shokalsky 1925 route: negative. RGO elib hosts not re-probed (DNS-unresolvable). RGO catalogue (Shokalsky's 13,000-item personal library) remains the most promising unsearched catalogue once elib.rgo.ru resolves.",
    "L272-9": "\nUPDATE (mop-284 Pass B, 2026-11-18 ~10:15 UTC): perm-book.ru re-opened ONCE (max allowed) — still index-only, no per-title Zvezda detail. Print leg at PGKUB/GAPK/PKM/RNB stands; NEB Zvezda record DNS-dead (mop-280).",
    "L272-10+L275-3": "\nUPDATE (mop-284 Pass B, 2026-11-18 ~10:15 UTC): alib.ru listings re-verified via search rendering only: Bakulin-Blinov 1968 still ivanhoe 180 rub / Plushkin 200 rub (crawls 67/69 days old; Kolhoz 2500 rub not re-surfaced this run). Purchase is a parent decision; LoC copy QB221 .B35 remains the top ILL target; no digitised copy of the 1st edition. NEW incidental: djvu.online hosts the 1977 2nd edition of Bakulin-Blinov in full text — new leg L284-4 (lead only, parent to assess).",
    "L273-3": "\nUPDATE (mop-284 Pass B, 2026-11-18 ~10:15 UTC): UNCHANGED — Google Books Vol. 9 metadata re-confirmed; East View is the only access route. UW Suzzallo print target (947.08 CU) stands; 1962 Astronomical Calendar purchase remains a parent decision.",
    "L267-1": "\nUPDATE (mop-284 Pass B, 2026-11-18 ~10:15 UTC): ADVANCED — AKUNB's own e-library collections page loaded in the text tier. Its Krasny Altay 'collection' is only 12 secondary/about items — NOT 1924 issues — so Nos. 94-99 remain unread. But the page states the collection was 'Dopolneno otdelnymi nomerami iz fonda RGB (s mikroplenki)': RSL holds Krasny Altay on microfilm. New leg L284-3 (RSL microfilm catalogue -> 1924 Nos. 94-99). Also new leg L284-6: the page's 1924 year-link issue list needs a live-browser follow (no issue list renders in the text tier). :81/viewer NOT re-probed, per refutation.",
    "L269-4": "\nUPDATE (mop-284 parent live browser, 2026-11-18 10:53 UTC): astro.uni-altai.ru DNS failure AGAIN (DNS_PROBE_STARTED, 1 attempt). Neither Orion post read. Retry only when the host resolves. Its Wayback capture is HTTP 403 — do not repeat.",
    "L269-8": "\nUPDATE (mop-284 parent live browser, 2026-11-18 10:53 UTC): archive.nso.ru DNS failure AGAIN (DNS_PROBE_STARTED, 1 attempt). GASO online newspaper collections still unreachable in both tiers; retry only from a resolving network. GANO e-catalogue host e-archive.nso.ru is a DISTINCT host — see L272-6 (also DNS-dead, both tiers).",
    "L269-13": "\nUPDATE (mop-284 parent live browser, 2026-11-18 10:53 UTC): guides.rusarchives.ru certificate error PERSISTS (NET::ERR_CERT_AUTHORITY_INVALID; Advanced shows no Proceed option — only Hide advanced / Reload). The host is UP (completes a TLS handshake, serves a certificate this browser does not trust — Russian domestic-CA pattern). Unblock: a browser/machine trusting the domestic CA, or the portal obtaining a publicly trusted certificate.",
    "L269-11": "\nUPDATE (mop-284 Pass B, 2026-11-18 ~10:15 UTC): UNCHANGED — Sovetskaya Sibir 1957 holding in Elektronnaya Sibir still repository-unverified (Harvard item 683 re-surfaced, noting the site 'seems to be inaccessible to US IP addresses'). See L276-1 (Hokkaido microfilm).",
    "L269-12": "\nUPDATE (mop-284 Pass B, 2026-11-18 ~10:15 UTC): UNCHANGED — deprioritisation stands (three authoritative bios now negative; pursue only if the commission question becomes load-bearing).",
    "L270-3": "\nUPDATE (mop-284 Pass B, 2026-11-18 ~10:15 UTC): UNCHANGED — one search attempt for a new Dolgov digitised/ILL route: negative. Print/reading-room/ILL at the four pinned holdings (NLA book; Hamburg/Gottingen/FU Berlin map edition) stands.",
    "L270-7": "\nUPDATE (mop-284 Pass B, 2026-11-18 ~10:15 UTC): UNCHANGED — Gornyak change-list test waits on Dolgov 1956 / Sovetskaya Rossiya 1 Mar 1957 text (see L270-3). Do NOT encode on geometry.",
    "L271-9": "\nUPDATE (mop-284 Pass B, 2026-11-18 ~10:15 UTC): alib.ru BS-RadaVam 1967 GAAK guide listing re-verified via search rendering: still 920 rub (crawls 69/85 days old) — SEARCH/CRAWL GRADE, confirm live availability at purchase time. PARENT-DECISION purchase; pagination discrepancy (286 vs 352 pp.) stands. 1984 supplement still untraced after a fresh phrasing. No digitised copy anywhere.",
    "L274-3": "\nUPDATE (mop-284 Pass C, 2026-11-18 ~10:15 UTC): ADVANCED — Harvard DA-GUDO 1920-2018 and BSB (127,957 pp., first 27 Jan 1918, last 28 Dec 2018) re-confirmed unchanged. NEW: UChicago now lists Gudok Digital Archive 1918-2022 — a coverage-end discrepancy vs 2018 that is unresolved. NEW: CDL (16 Nov 2026) confirms East View UDB Russian/Belarusian resources moved to Infoteka (online.infoteka.com) as of Oct 2026, but names only Pravda and Post-Perestroika for UC systemwide — Gudok is NOT named, so its migration status stays unconfirmed. East View's complete migration list page failed to open in the text tier (no extractable content, 1 attempt — do not re-probe). 2 Mar 1957 issue presence still unconfirmed. New leg L284-7.",
    "L274-6": "\nUPDATE (mop-284 Pass C, 2026-11-18 ~10:15 UTC): UNCHANGED — no indexed No. 7 contents listing exists. Corroboration only: an Ohio thesis citation pins No. 7's date as 27 Mar 1957 (p. 28) — secondary, not the issue itself. The pp. 35-36 article still unidentified; UW Suzzallo print route still unverified at catalogue grade (no UW catalogue record surfaced). East View issue page not retried (sign-in blocked mop-283).",
    "L274-7": "\nUPDATE (mop-284 Pass B, 2026-11-18 ~10:15 UTC): UNCHANGED — one-attempt search for a newly indexed 1957 Zvezda copy: negative. Firsthand read still needs the Perm Gorky Library e-library / print / microfilm route (see L272-9).",
    "L276-1": "\nUPDATE (mop-284 Pass C, 2026-11-18 ~10:15 UTC): ADVANCED — CiNii AA11242062 re-verified in the text tier: Hokkaido Slavic holding 1919-1994, continuous 1948-1963, unchanged. NEW access detail: SRC News no. 17 — back-issue newspapers are in an off-campus warehouse and must be requested ONE WEEK BEFORE use (belongs in the enquiry). SRC library page exposes no contact email in the text tier, so slv@lib.hokudai.ac.jp is not re-verified. Enquiry draft still UNSENT (parent decision); outward price not re-asked.",
    "L280-2": "\nUPDATE (mop-284 Pass C, 2026-11-18 ~10:15 UTC): record only — text-tier DNS-dead; live-browser leg only. Candidate generic dela 1011/1021/999/1004 (mop-283) stand; next step is reading their CONTENTS (scan request / reading room).",
    "L280-4": "\nUPDATE (mop-284 Pass A, 2026-11-18 ~10:15 UTC): record only — no new digitised Niamey route. In-person legs (AN Niger / ONEP) stand.",
    "L280-6": "\nUPDATE (mop-284 parent live browser, 2026-11-18 10:15-10:55 UTC): East View on-demand now requires sign-in for PUBLICATION pages too (L283-9 blocked at login) — the CDSP No. 7 identification route is fully gated. The pp. 35-36 article was NOT identified. Next step needs an East View account (parent decision) or the UW Suzzallo print copy (947.08 CU).",
    "L281-5": "\nUPDATE (mop-284 parent live browser, 2026-11-18 10:29 UTC): altarchives.ru AND archiv.ab.ru/catalog/search_org/ BOTH DNS-fail in the live browser. No fond R834 opisi listing read. NOTE: archiv.ab.ru worked in the live browser in mop-280/281 — the failure may be environment-specific, not proof the site is down. Retry only when the hosts resolve.",
    "L282-1": "\nUPDATE (mop-284 Pass A, 2026-11-18 ~10:17 UTC): UNCHANGED — new search-grade negative: no separate MSU catalogue record for JO Dahomey (site:catalog.lib.msu.edu, no results); Dec 1955 inclusion still unconfirmed. UPDATE (mop-284 parent, Gmail 2026-11-18 10:14 UTC): Daniel himself emailed MSU (Mr Ponder) on 2026-11-15 02:30 EST re 'Reel contents of Africana microfilm 7036 — Journal officiel du Dahomey, 1894-1955 (which reel holds Aug-Dec 1955?)' — a live enquiry by Daniel; await his reply, do not duplicate.",
    "L282-3": "\nUPDATE (mop-284 Pass A, 2026-11-18 ~10:15 UTC): record only — text tier exhausted (mop-283). Geneanet Premium price pinned ($8.90/1mo, $59/yr, $109/2yr). Subscription remains a PARENT DECISION.",
    "L282-4": "\nUPDATE (mop-284 Pass A, 2026-11-18 ~10:17 UTC): NOTE — an OldNews Journal Officiel du Niger title page EXISTS (claims 1,584 scans from 1938) but its own text is unreliable (places it in Ouagadougou, Burkina Faso, 'established 1963'); route pointer only. Trial/subscription remains a PARENT DECISION. New leg L284-10.",
    "L282-8": "\nUPDATE (mop-284 Pass A, 2026-11-18 ~10:15 UTC): record only — lesahel.org DNS-unresolvable in the text tier, not re-probed; the mop-282 1970 quotes / Sep 2024 Diffa report stand unreplicated, not refuted. In-person only (ONEP Niamey / Direction regionale des Archives de Diffa).",
    "L282-9": "\nUPDATE (mop-284 Pass A, 2026-11-18 ~10:15 UTC): record only — Lefebvre §10 access caveat stands (post-early-1960s material mostly non-consultable in practice; a May 1970 read may need a Director's derogation). In-person only.",
    "L282-10": "\nUPDATE (mop-284 Pass C, 2026-11-18 ~10:15 UTC): ADVANCED — UNC guide read firsthand: Letopis' gazetnykh statei indexes BOTH Gudok and Sovetskaya Rossiya. 1957 volume is NOT in UNC print (1954, 1968-2004 only) but IS within UNC microfilm range 1943-1984 ('some issues missing') — issue-level completeness unknown. UNCb1634872 not re-probed per do-not-retry. New leg L284-8.",
    "L283-3": "\nUPDATE (mop-284 Pass A, 2026-11-18 ~10:17 UTC): NARROWED — Yale MS 1552 finding aid read firsthand in full (EAD PDF 3419.pdf, exported 2025-01-10): Le Temps du Niger appears only in Accession 2010-M-077, b.1 f.1, dated 1963 — not May 1970. Only the unitemised 2015-M-001 folder ('b.1 f.1 Printed material 1960-1991') could still hold May 1970/JORN material; that needs a reading-room request. The handle URL 403s in the text tier (1 attempt; EAD PDF is the working route).",
    "L283-7": "\nUPDATE (mop-284 Pass A, 2026-11-18 ~10:17 UTC): ADVANCED decisively — DNAM's official site (archivesmali.gouv.ml) publishes contact email archives@archivesmali.gouv.ml (verified firsthand in the footer; postal BP 159, ACI 2000 Bamako from the civil-service directory, search grade). The Kayes closed-fonds cartons were held in KAYES (prefecture/governorate), not Bamako — but DNAM's own site reports the 13 MAY 2020 FIRE ravaged the Kayes prefecture/sub-prefecture archives (DNAM mission 2-4 Sep 2020: buildings in ruins, documents largely consumed, 300 linear metres in the offices, archives from 1896 in the lot; the governorate archive room fared better, many documents saved). Survival of the 1D/3-7 JO Soudan 1955-1958 cartons is now UNKNOWN — new legs L284-1 (DNAM enquiry, parent decision; no email sent) and L284-2 (watch the DNAM site for Kayes salvage digitisation).",
    "L283-8": "\nUPDATE (mop-284 Pass A, 2026-11-18 ~10:15 UTC): record only — ILL route recorded: IU KRS1.5 .F74, Microfilm LL 02078, OCoLC 47007263. Reading-room or ILL leg.",
    "L283-9": "\nUPDATE (mop-284 parent live browser, 2026-11-18 10:15-10:55 UTC): BLOCKED (sign-in) — the East View on-demand Sovetskaya Sibir publication page now redirects to https://on-demand.eastview.com/login; no saved login for eastview.com, nothing bought. The 'Issue count by year' table for 1957 could NOT be read. Do NOT retry the same URL expecting open contents; next step needs an East View account (parent decision).",
    "L283-10": "\nUPDATE (mop-284 parent live browser, 2026-11-18 10:28-10:29 UTC): archportal.nso.ru DNS failure in the live browser (DNS_PROBE_STARTED; same after reload). No F. R-1 / F. R-1133 search possible. DNS-dead in BOTH tiers now. Retry only when the host resolves.",
    "L283-11": "\nUPDATE (mop-284 parent live browser, 2026-11-18 10:29 UTC): altarchives.ru DNS failure in the live browser. No fond R834 opisi listing read. DNS-dead in BOTH tiers now. Retry only when the host resolves.",
    "L283-12": "\nUPDATE (mop-284 Pass B, 2026-11-18 ~10:15 UTC): perm-book.ru re-opened ONCE (max allowed) — still index-only, no per-title Zvezda detail. Live-browser follow still open, low value.",
    "L283-13": "\nUPDATE (mop-284 parent live browser, 2026-11-18 10:15-10:55 UTC): Jan 1957 SAMPLED via the port-443 IRBIS64+ viewer (guest login; per-issue records A33/1957/N, page-by-page viewer). Read: No. 1 (1 Jan, pp. 1-2 only), No. 13 (pp. 1-2), No. 20 (pp. 1-2), No. 26 (31 Jan, all 4 pp.) — NO 1 Mar 1957 reform announcement or advance notice in any page read. 22 January issues (Nos. 2-12, 14-19, 21-25) NOT read; Dec 1956 not started. Method note: IRBIS full-text search does NOT cover the 1957 newspaper PDFs (control search 'Khraptsov' proved it) — keyword negatives prove nothing; the evidence is the visual reading. Follow-up leg L284-9 (complete the Jan sweep + Dec 1956).",
}

CLOSED = {
    "L283-1": "CLOSED-NEGATIVE (parent live browser, 2026-11-18 10:15-10:55 UTC): LoC Foreign Legal Gazettes Guide ArcGIS dashboard filtered to Benin/Mali/Niger returns only 5 rows, all modern republic gazettes with empty Historical Jurisdiction cells (Benin JORPB 2012/2014-, 1997-1998/2004-2011/2013, 1991-1995/1999/2002; Mali JORM 2018-; Niger JORN 2011-2013/2015/2017-). No JO Soudan, JO Dahomey or JORN entries and no 1955/1956 coverage. (Text tier 403s on loc.gov — Pass A.)",
    "L283-2": "CLOSED-NEGATIVE (Pass A firsthand + parent live browser, 2026-11-18): BL 'African official publications' guide (86 pp., bl.libguides.com/ld.php?content_id=35481121) covers exactly 16 Anglophone countries; find for Mali (Somalia substrings only), Dahomey 0, Benin 0, Soudan 0. No Mali/Niger/Benin entries exist in it.",
    "L283-5": "CLOSED-NEGATIVE (parent live browser, 2026-11-18 10:15-10:55 UTC): FLARE searched by title ('Journal officiel du Dahomey', 'Journal officiel du Soudan francais', 'Journal officiel du Niger'), title keyword 'Dahomey', and full-text 'Niger' as control — every search returned 'No Results Found'. No UK print holdings, classmarks or digitised links exist for these titles in the FLARE FOGG index (its country list is European).",
    "L283-6": "CLOSED (parent live browser, 2026-11-18 10:15-10:55 UTC): ANOM IREL searched — Anubis gate cleared automatically, 'Recherche libre' worked. 'Journal officiel du Dahomey' 1955-1955: 0 reponses. 'Journal officiel du Soudan' 1956-1956: 2 responses in 2 inventories, both personal files (visible notice 219 APOM 23, 1949-1982, merely mentions 'Journal Officiel') — NOT 1956 JO Soudan holdings. Un-dated JO Dahomey: 9 responses, all 1890-1899. ANB portal found (dan.gouv.bj/recherche) but 'Journal officiel du Dahomey' returns 'Aucun resultat trouve'; no microfilm-reels portal identified.",
    "L281-4": "CLOSED (parent live browser, 2026-11-18 10:15-10:55 UTC — same work as L283-6): ANOM IREL searched for JO Dahomey 1955 / JO Soudan 1956 holdings (see L283-6); the ANB electronic microfilm reels portal made 'grace a la cooperation avec les ANOM' was NOT found on dan.gouv.bj — the 'Recherche avancee' portal exists but returns no JO Dahomey results and names no ANOM cooperation.",
    "L282-5": "CLOSED-NEGATIVE (parent live browser, 2026-11-18 10:15-10:55 UTC): Tulane Primo record alma9935045493806326 (LCCN sn 94021931, OCLC 12275202) — Amistad Research Center holds Le Temps du Niger only 1973-1974 (no. 2047-3155); holdings begin 2 Jan 1973. May 1970 is NOT included.",
    "L283-4": "CLOSED-NEGATIVE (parent live browser, 2026-11-18 10:15-10:55 UTC — same work as L282-5): Tulane Primo catalogue searched directly; Amistad Le Temps du Niger dates held are 1973-1974 only. May 1970 inclusion refuted.",
}

old_legs = m283["open_legs_mop284"]
assert len(old_legs) == 46, len(old_legs)

legs285 = []
for leg in old_legs:
    lid = leg["leg"]
    if lid in CLOSED:
        continue
    leg = dict(leg)
    if lid in UPDATES:
        leg["task"] = leg["task"] + UPDATES[lid]
    legs285.append(leg)

NEW_LEGS = [
    {
        "leg": "L284-1",
        "priority": 1,
        "source": "NEW in mop-284 Pass A (DNAM site firsthand)",
        "task": "DNAM enquiry (PARENT DECISION — new contact; do NOT send without approval) to archives@archivesmali.gouv.ml: ask specifically (a) whether the Cercle de Kayes Serie 1D cartons (1D/3-7, JO Soudan 1955-1958; 1D/3-4, JO Soudan 1955-1956) survived the 13 May 2020 prefecture fire, (b) where the surviving Kayes closed-fonds material is now held (Kayes governorate archive room vs Bamako), and (c) whether any page-by-page digitisation of the salvage exists and is consultable. Context: DNAM mission 2-4 Sep 2020 found the prefecture/sub-prefecture archives largely consumed but the governorate archive room largely saved; the 275-carton inventory is Aug 2010, pre-fire.",
    },
    {
        "leg": "L284-2",
        "priority": 3,
        "source": "NEW in mop-284 Pass A",
        "task": "Watch the DNAM site (archivesmali.gouv.ml) for any published inventory or digitised output from the Kayes salvage / page-by-page digitisation mentioned in the Sep 2020 mission report; also watch for the Kayes regional archives directorate building (planned 2022) opening, which would become the consult address for the surviving Kayes material.",
    },
    {
        "leg": "L284-3",
        "priority": 1,
        "source": "NEW in mop-284 Pass B (AKUNB elib collections page: Krasny Altay supplemented from RSL microfilm)",
        "task": "RSL microfilm catalogue — find the Krasny Altay microfilm record and check whether 1924 Nos. 94-99 (24 Apr-3 May 1924) are on the reel, then a reading-room/ILL read for the Altai gubispolkom mandatory resolution on zone time and what it says the pre-existing local time was. Single decisive leg for the six-city conditional re-dating (see L267-1). AKUNB's own files are missing server-side; RSL is the holding library the AKUNB page itself names.",
    },
    {
        "leg": "L284-4",
        "priority": 2,
        "source": "NEW in mop-284 Pass B (incidental: djvu.online hosts the 1977 2nd edition in full text)",
        "task": "Bakulin-Blinov 1977 2nd edition full text on djvu.online — lead only, parent to assess: does the 2nd edition's appendix carry the same 1956-decision / time-zone-boundary material as the 1968 1st edition appendix question (L272-10+L275-3), and is the djvu.online text usable as a research lead (not data) for locating the 1956 decision text? Do NOT ingest djvu.online text as data; verify any fact against a primary.",
    },
    {
        "leg": "L284-5",
        "priority": 2,
        "source": "NEW in mop-284 Pass B (IAOO Omsk reference-information fund lists the 1959 collection)",
        "task": "1959 Sibrevkom document collection ('Sibirskiy revolyutsionnyy komitet (Sibrevkom), avgust 1918 - dekabr 1925', Novosibirsk, 1959) — reading-room/scan target at IAOO (Omsk) or another holding library: does it print the Sibrevkom 22 Apr 1924 resolution (number still open, see L272-6) or the 23 Apr 1924 gubispolkom decree No. 51? Flagged discrepancy: IAOO says 'avgust 1918' vs 'Avgust 1919' everywhere else — record which the collection itself gives.",
    },
    {
        "leg": "L284-6",
        "priority": 2,
        "source": "NEW in mop-284 Pass B (AKUNB elib 1924 year-link needs a live-browser follow)",
        "task": "Live-browser follow of the AKUNB elib Krasny Altay 1924 year-link: does an issue list render, and does it expose any per-issue full-text link for Nos. 94-99 beyond the 'File not found' viewer records (L267-1)? The text-tier rendering shows no issue list. Low value unless the year page exposes a different file path.",
    },
    {
        "leg": "L284-7",
        "priority": 2,
        "source": "NEW in mop-284 Pass C (CDL confirms UDB->Infoteka Oct 2026; UChicago lists Gudok 1918-2022)",
        "task": "Live-browser read of East View's UDB-to-Infoteka migration list (online.infoteka.com) for Gudok: is Gudok migrated, and what is its coverage (reconcile UChicago 1918-2022 vs Harvard/BSB 1920-2018)? If Gudok is on Infoteka, check whether the 2 Mar 1957 issue is listed/available (purchase/access is a parent decision; do not buy). Text-tier opens of East View migration pages render no extractable content — live browser only.",
    },
    {
        "leg": "L284-8",
        "priority": 2,
        "source": "NEW in mop-284 Pass C (UNC Letopis' indexes both Gudok and Sovetskaya Rossiya; 1957 vol on microfilm)",
        "task": "UNC Letopis' gazetnykh statei 1957 volume — check microfilm completeness for 1957 (UNC range 1943-1984, 'some issues missing'; print holds 1954, 1968-2004 only), then read the 1957 volume for the 2 Mar 1957 Gudok item (and any Sovetskaya Sibir 1 Mar 1957 reform item) by topic index. Reading-room/ILL leg (UNC).",
    },
    {
        "leg": "L284-9",
        "priority": 1,
        "source": "NEW in mop-284 parent (L283-13 sampled: 4 Jan 1957 issues read, 22 unread)",
        "task": "Complete the Altaiskaya pravda Jan 1957 sweep via the port-443 IRBIS64+ viewer (guest login; per-issue records A33/1957/N, page-by-page viewer — method documented in mop-284 parent addendum): read the 22 unread January issues (Nos. 2-12, 14-19, 21-25) visually, page by page, for the 1 Mar 1957 time-zone reform announcement / advance notice; then Dec 1956 issues if January is empty. Same search terms as L272-1 and the same Loktevsky/Gornyak/Rubtsovsk watch. Do NOT re-read Nos. 1, 13, 20, 26 or the Feb-Mar 1957 issues. NOTE: IRBIS full-text search does NOT cover the 1957 PDFs (control search proved it) — keyword negatives prove nothing; the evidence is the visual reading.",
    },
    {
        "leg": "L284-10",
        "priority": 3,
        "source": "NEW in mop-284 Pass A (OldNews JO Niger title page exists; text unreliable)",
        "task": "OldNews Journal Officiel du Niger title page (claims 1,584 scans from 1938; its own text is unreliable — places it in Ouagadougou, Burkina Faso, 'established 1963'): live-browser test whether the page exposes issue browsing and which years are actually covered, as a route to the Apr-May 1970 western-Niger instrument. Trial/subscription is a PARENT DECISION; do not start a trial without approval.",
    },
]
legs285.extend(NEW_LEGS)
assert len(legs285) == 49, len(legs285)  # 39 carried + 10 new

summary = {
    "mop": "mop-up-284",
    "date": "2026-11-18",
    "coordinator": "research coordinator (parent; three text-tier passes A/B/C + 1 parent live-browser session + Gmail check)",
    "convergence": {
        "agree": True,
        "rows_total": 0,
        "summary": "All three passes agree: zero city rows proposed; no pass produced readable evidence that would add, correct, or re-certify any city row. No pass disagreed with another on any finding. Headline advances: (1) AOF guides CLOSED-negative in the live browser — LoC Foreign Legal Gazettes dashboard returns only 5 modern republic-gazette rows (L283-1); BL 'African official publications' guide is Anglophone-only, 16 countries (L283-2, confirmed by Pass A firsthand + browser); FLARE returns 'No Results Found' for all three titles, country list European (L283-5). (2) ANOM IREL searched in the live browser (Anubis gate cleared automatically): JO Dahomey 1955 = 0 reponses; JO Soudan 1956 = 2 personal-file responses only; un-dated JO Dahomey = 9 responses, all 1890-1899. ANB portal FOUND (dan.gouv.bj/recherche) but 'Journal officiel du Dahomey' returns 'Aucun resultat trouve' — L281-4/L283-6 closed. (3) Amistad CLOSED-negative: Tulane Primo record shows Le Temps du Niger holdings only 1973-1974 — May 1970 NOT included (L282-5/L283-4). (4) Kayes cartons: DNAM site publishes archives@archivesmali.gouv.ml, and the 13 May 2020 Kayes prefecture fire means the 1D/3-7 JO Soudan 1955-1958 cartons' survival is UNKNOWN — new enquiry leg L284-1 (parent decision). (5) Altaiskaya pravda Jan 1957 SAMPLED in the live browser (Nos. 1, 13, 20 pp. 1-2; No. 26 in full) — no reform item; 22 January issues unread, Dec 1956 not started (new leg L284-9); IRBIS full-text search proven NOT to cover the 1957 PDFs. (6) Siberia: AKUNB elib page says its Krasny Altay collection was supplemented from RSL microfilm — new leg L284-3; IAOO Omsk lists the 1959 Sibrevkom collection — new leg L284-5. (7) Gudok: UChicago lists 1918-2022 (vs 2018); CDL confirms UDB->Infoteka Oct 2026, Gudok not named — new leg L284-7; UNC Letopis' indexes both Gudok and Sovetskaya Rossiya, 1957 vol on microfilm — new leg L284-8. (8) Gmail: no ANB Benin reply yet (do NOT re-send); Daniel himself emailed MSU (Mr Ponder) 15 Nov re microfilm 7036 reel contents — await his reply. Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25]. Gornyak/Loktevsky 1957 move still unencodable — no district-level witness."
    },
    "closed_legs_this_run": [
        {"leg": k, "reason": v} for k, v in CLOSED.items()
    ],
    "do_not_retry": DNR,
    "notes": [
        "No db/ data files touched by any pass; the parent encoder registers 0 new sources (0 rows, registry untouched except changelog note), cities.json untouched. Findings JSON + this summary + parent addendum only, per hard rules.",
        "No Shanks/Doane/Gabriel/Le Corre/Wikipedia-text/ODbL data ingested as data. Wikipedia used as a research lead only. Pass verbatim quotes: short catalogue/metadata/service-page lines only.",
        "Mop-283 do_not_retry list (506 entries) carried forward in full by reference; 42 new entries added this run (Pass A 8, Pass B 16, Pass C 7, parent 11). Running total 548.",
        "Open legs carried forward: 49 entries for mop-285 (39 carried, 7 closed, 10 new). Pass A and Pass B both minted L284-1/L284-2 independently; consolidated numbering used here — Pass A's DNAM legs keep L284-1/L284-2, Pass B's RSL/djvu/IAOO/AKUNB legs are L284-3-L284-6, Pass C's are L284-7/L284-8, parent adds L284-9 (Jan 1957 sweep) and Pass A's OldNews leg is L284-10.",
        "Brackets unchanged: Dahomey (1955-07, 1955-12]; western Niger (1970-04, 1970-05], Niamey 1960 row stays DISPUTED; French Sudan (1937-04-03, 1956-02-25].",
        "Parent decisions pending (nothing purchased, nobody contacted, nothing sent): (1) CDSP No. 7 — $14/article or $41/whole issue on East View on-demand, but the issue AND publication pages now require sign-in; identify the pp. 35-36 article first (L280-6, blocked on login). (2) East View on-demand Sovetskaya Sibir 1957 issue-count check (L283-9, blocked on login). (3) alib.ru 1967 GAAK guide (920 rub, crawl grade) and Bakulin-Blinov 1968 1st ed. (180 rub, crawl grade) purchases. (4) Hokkaido SRC enquiry draft (in mop280-A-findings.json) — confirmed still unsent; new detail: back-issue newspapers are in an off-campus warehouse, request ONE WEEK BEFORE use. (5) Geneanet Premium ($8.90/1mo, $59/yr, $109/2yr) for the JO Soudan 1956/01/06 + 1956/01/10 page images (L282-3). (6) OldNews Pro 7-day free trial (or MyHeritage Omni) for the JO Soudan 1956 / JO Niger Apr-May 1970 search test (L282-4; JO Niger title page now exists, text unreliable — L284-10). (7) AN Mali enquiry re Kayes cartons (L283-7) — superseded by the DNAM enquiry leg L284-1 (new contact, archives@archivesmali.gouv.ml). (8) AN Niger / ONEP / Diffa print legs remain in-person only. No ANB Benin reply yet — do NOT re-send.",
        "Pass A caveat recorded: lesahel.org is DNS-unresolvable in the text tier and the mop-282 1970 quotes / Sep 2024 Diffa report were NOT re-verified this run — they stand unreplicated, not refuted (L282-8). Geneanet OCR negatives are search-grade; a decree could phrase the change without the four tested terms. The OldNews JO Niger text is AI-generated and false in places — route pointer only.",
        "Pass B caveat recorded: alib.ru listings are search/crawl grade (67-85 days old this run); confirm live availability at purchase time. The 1967 GAAK guide pagination discrepancy (286 vs 352 pp.) stands unresolved. The ru.wikipedia claim of NGONB Sovetskaya Sibir copies 1919-2021 is lead-grade and unverifiable while the host is dead.",
        "Pass C caveat recorded: the UChicago 1918-2022 Gudok coverage is guide-grade and conflicts with Harvard/BSB 2018 — not verified against East View. The CDSP No. 7 date (27 Mar 1957) comes from a secondary citation, not the issue itself.",
        "Parent caveat recorded: the L283-13 Jan-1957 sample is bounded — 4 of 26 January issues read, 22 unread, Dec 1956 untouched; the negative covers only the pages read. The L267-1 viewer negative is conclusive for AKUNB's systems, not for the issues' existence elsewhere (RSL microfilm is now the named route, L284-3). The live-browser DNS failures for Russian subdomains may be environment-specific (elib.altlib.ru and irbis.akunb.altlib.ru resolve normally in the same environment).",
        "Parent live-browser work this run: 1 browser task (browser-task:9ea77bc2-1dd8-5139-8ad6-1eb42669fccc, 10:15-10:55 UTC, 40 min, 10 legs) — plus the Gmail check 10:14 UTC.",
    ],
    "open_legs_mop285": legs285,
}

with open(os.path.join(HID, "mop284-summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=1, ensure_ascii=False)
print(f"summary written: {len(legs285)} open legs for mop-285; do_not_retry {len(DNR)} in-file "
      f"(1 carried-forward marker + {len(NEW_DNR)} new); running total 548; "
      f"closed this run: {len(CLOSED)}")
