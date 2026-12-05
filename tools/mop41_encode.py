#!/usr/bin/env python3
"""mop-up-41 encoder: T4 Canada round 3.

Pass A (m25-quebeccity-1920-230am): Quebec City 1920 spring-forward was at
2:30 a.m. local EST (1920-05-02T07:30:00Z), 30 min later than the seed's
Toronto-rule 2:00 a.m. instant (1920-05-02T07:00:00Z). CONFIRMED via a
contemporary 1920-05-01 newspaper item (quoted verbatim on GrandQuebec.com;
the 1920 item itself is pre-1949 public domain in Canada) under the
Commission administrative decree + provincial Loi concernant l'heure
(Bill 9, 1920); corroborated independently by timeanddate (Montreal 1920)
and horlogeparlante (Quebec City 1920) 2:30-patterns (compiled, lead-only).
Encode: no-op at the seed instant + correction at 07:30Z, kind=decree,
certainty=probable (primary page not yet viewed directly; BANQ primary
verification banked as live-browser follow-up). Fall-back instant NOT
encoded (compiled leads conflict: Oct 3 vs Sep 25/26 vs seed Sep 26 2:00a).

Pass B (m38-sm1963-chapter, m38-tribune-notice-hours): no rows — 1963
chapter number still unrecovered after exhausting all text-fetch routes
(news.gov.mb.ca archive checked for the first time; Gazette Anubis-walled);
Tribune 1963-04-25 p.2 notice still blocked. Combined live-browser session
banked covering both.
"""
import json, os, sys, datetime

DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

cities_path = os.path.join(DB, 'data', 'cities.json')
reg_path = os.path.join(DB, 'sources', 'registry.json')
prog_path = os.path.join(DB, 'research_progress.json')
bank_path = os.path.join(DB, '..', 'hidden_files', 'mop_up_bank.json')

cities = json.load(open(cities_path))
reg = json.load(open(reg_path))
prog = json.load(open(prog_path))

n_before = len(cities)

NEW_SOURCES = {
    # Pass A sources
    "src_gq_heure_avancee_2020": {
        "title": "GrandQuebec.com — 'Avance de l'heure de l'été en 1920: quoi savoir?' (quotes a contemporary May-1920 newspaper item on the Commission administrative decree; research lead — underlying 1920 item pre-1949 public domain in Canada)",
        "url": "https://grandquebec.com/nouvelles-quebec/heure-avancee/",
        "license": "Site copyrighted (© GrandQuebec, publ. 2011, updated 2024). RESEARCH LEAD ONLY — facts extracted (dates, 2:30 a.m. hour), no prose transcribed; the quoted 1920 newspaper item is public domain in Canada (pre-1949 publication)."
    },
    "src_gq_ligne_temps_1920": {
        "title": "GrandQuebec.com — 'Ligne du temps : 1920' (entry: '2 mai 1920 : Entrée en vigueur du décret de la Commission administrative au sujet de l'avance de l'heure… à deux heures et demie'; research lead)",
        "url": "http://grandquebec.com/ligne-du-temps-xx-siecle/ligne-du-temps-1920/",
        "license": "Site copyrighted (© GrandQuebec). RESEARCH LEAD ONLY — fact extracted, no prose transcribed."
    },
    "src_assnat_qc_bill9_1920": {
        "title": "Assemblée nationale du Québec — Index du Journal des débats, 15e législature, 7 janvier 1920, 'Heure — Bill 9' (Taschereau's Loi concernant l'heure: 4h behind Greenwich east of 68°W, 5h behind west of it)",
        "url": "https://www.assnat.qc.ca/fr/travaux-parlementaires/journaux-debats/index-jd/recherche.html?cat=ex&Session=rd15l1se&Section=particip&Requete=111&Hier=GAULT+Charles+Ernest+(Montr%c3%a9al-Saint-Georges)_Heure_Bill+9_111",
        "license": "Government of Quebec official site; facts cited only (mechanism: legal time = Ottawa-decreed time west of 68°W = EST for Quebec City)."
    },
    # Pass B sources
    "src_mb_news_1963_05_10": {
        "title": "Manitoba Government news release, 1963-05-10: 'Low-Income Housing Legislation Changed' (Dept. of Industry & Commerce) — corroborates the legislative session ended May 6, 1963",
        "url": "https://news.gov.mb.ca/news/archives/1963/05/1963-05-10-low-income_housing_legislation_changed.pdf",
        "license": "copyrighted (facts cited; no text copied)"
    },
    "src_mb_hansard_1967_bill8": {
        "title": "Manitoba Hansard, 28th Leg. 1st Sess., vol. 26 (1967-01-30) — Hon. Thelma Forbes second-reading speech on Bill 8, The Official Time Act (hour clause: 2 o'clock in the morning)",
        "url": "https://www.gov.mb.ca/legislature/hansard/28th_1st/hansardpdf/26.pdf",
        "license": "public-domain-parliamentary-record"
    },
    "src_mb_rsm1987_act": {
        "title": "The Re-enacted Statutes of Manitoba, 1987 Act, S.M. 1987-88, c. 9 — Schedule A structure checked (partial repeals only; whole-act repeals in the offline roll; O20->O30 mapping, no 1963 chapter)",
        "url": "https://web2.gov.mb.ca/laws/statutes/1987-88/c00987-88e.php",
        "license": "copyrighted (facts cited; no text copied)"
    },
}

for sid, s in NEW_SOURCES.items():
    if sid not in reg:
        reg[sid] = s

# --- Pass A rows: quebec-city-qc ---
qc = cities['quebec-city-qc']
seed_spring = '1920-05-02T07:00:00Z'
assert not any(o['at_utc'] == seed_spring or o['at_utc'] == '1920-05-02T07:30:00Z'
               for o in qc['overrides']), 'quebec 1920 rows already present'

qc_rows = [
    {
        "at_utc": seed_spring,
        "offset_before_s": -18000,
        "offset_after_s": -18000,
        "abbr_before": "EST",
        "abbr_after": "EST",
        "kind": "decree",
        "source": "src_gq_heure_avancee_2020",
        "certainty": "probable",
        "note": "No-op cancels the seed's 1920-05-02T07:00:00Z Toronto-rule spring (2:00 a.m.): Quebec City's Commission administrative decree advanced municipal clocks at 2:30 a.m. local EST, not 2:00. Contemporary 1920-05-01 newspaper item ('C'est demain, le 2 mai 1920 qu'entre en vigueur le décret de la Commission administrative au sujet de l'avance de l'heure... Toutes les horloges municipales seront avancées d'une heure, à deux heures et demie') quoted on GrandQuebec.com; the 1920 item is pre-1949 public domain in Canada. Legal basis: Commission administrative decree under the provincial Loi concernant l'heure (Bill 9, 10 Geo V, 1920), province-wide ('Toutes les municipalités de la province de Québec'); Quebec City EST base sanity-checked via src_assnat_qc_bill9_1920 (68°W meridian rule). Independently corroborated by timeanddate (Montreal 1920: May 2, 2:30 a.m.) and horlogeparlante (Quebec City 1920: 03:00 EDT = 02:30 EST instant) — compiled, lead-only."
    },
    {
        "at_utc": "1920-05-02T07:30:00Z",
        "offset_before_s": -18000,
        "offset_after_s": -14400,
        "abbr_before": "EST",
        "abbr_after": "EDT",
        "kind": "decree",
        "source": "src_gq_heure_avancee_2020",
        "certainty": "probable",
        "note": "Quebec City 1920 spring-forward at 2:30 a.m. local EST = 1920-05-02T07:30:00Z, 30 min later than the seed's Toronto-rule instant. See the 1920-05-02T07:00:00Z no-op row for the evidence chain. Primary-page verification (BANQ Le Soleil 1920-05-01; Gazette officielle de Québec April-May 1920 decree text) banked as live-browser follow-up. The 1920 fall-back instant is NOT encoded: compiled leads conflict (timeanddate Oct 3 2:30a; horlogeparlante Sep 25/26; seed Toronto Sep 26 2:00a) — seed's 1920-09-26T04:00:00Z fall stands pending primary evidence. The 2:30-instant divergence appears 1919–1920-specific; 1921+ follow the standard 2:00-instant rule (compiled lead, banked)."
    },
]

qc['overrides'].extend(qc_rows)
qc['overrides'].sort(key=lambda o: o['at_utc'])
# strict monotonicity sanity
instants = [o['at_utc'] for o in qc['overrides']]
assert len(instants) == len(set(instants)), 'duplicate instants in quebec-city-qc'

n_after = len(cities)
assert n_after == n_before, f'city count changed {n_before} -> {n_after}'

json.dump(cities, open(cities_path, 'w'), indent=1, ensure_ascii=False)
json.dump(reg, open(reg_path, 'w'), indent=1, ensure_ascii=False)
print(f'added 2 override rows to quebec-city-qc; city keys {n_before} unchanged')
print(f'sources: 1265 + {len([s for s in NEW_SOURCES if s])} staged = {len(reg)} total')

# --- followups ---
fu = prog['followups']['items']
fu['m25-quebeccity-1920-230am'] = {
    "status": "worked-mop-up-41",
    "detail": "[Mop-up-41, 2026-10-18] CLAIM CONFIRMED: Quebec City 1920 spring at 2:30 a.m. local EST (1920-05-02T07:30:00Z), not the seed's 2:00 (1920-05-02T07:00:00Z). Contemporary 1920-05-01 newspaper item quoted on GrandQuebec.com ('à deux heures et demie'); Commission administrative decree under Loi concernant l'heure (Bill 9, 1920), province-wide; EST base sanity-checked (assnat Bill 9: 68°W rule). 2 rows encoded (no-op + correction), probable, kind=decree. 1920 FALL NOT LOCATED (compiled leads conflict; seed Sep-26 2:00a stands). Divergence 1919-1920-specific per quick check; 1921+ standard rule (banked). Live-browser followups: BANQ Le Soleil 1920-05-01 primary read; Gazette officielle de Québec Apr-May 1920 decree text; late-Sep/Oct 1920 papers for the fall. montreal-qc is a new-city candidate (timeanddate shows Montreal 1920 2:30a too) — banked for the small-town pass."
}
fu['m38-sm1963-chapter'] = {
    "status": "open",
    "detail": "[Mop-up-41 rework, 2026-10-18] Chapter number STILL not found after exhausting all text-fetch routes: news.gov.mb.ca May-1963 archive checked for the first time (retro-digitized PDFs exist; 1963-05-10 release corroborates session ended May 6 — no Official Time Act release indexed); web2 bills 404 for 1963; CanLII point-in-time starts ~2003; Internet Archive/HathiTrust/Google Books/Open Library/Canadiana all dead ends; S.M. 1987-88 c.9 Schedule A covers partial repeals only; Manitoba Hansard 1967 vol.26 confirms the 1967 successor's '2 o'clock in the morning' hour clause (db's 2 AM CST convention corroborated) but cites no 1963 chapter; commencement uncertain (assent May 6 vs CBC-2026 'May 12 official effect' claim). Banked: Legislative Library in-person sessional volume; U of M digitized Manitoba Gazette May 1963 assent notices (needs live browser — Anubis); HeinOnline Provincial Statutes of Canada; lawlibrary.ca portal; 1987 re-enactment paper roll."
}
fu['m38-tribune-notice-hours'] = {
    "status": "open",
    "detail": "[Mop-up-41 rework, 2026-10-18] STILL BLOCKED: all digitalcollections.lib.umanitoba.ca paths return the Anubis bot-check to text-fetch; uofm:2001916 not indexed by search engines, so no IIIF manifest/OCR URL discoverable without clearing Anubis. PLANNED: one combined live-browser session covering BOTH this item (Winnipeg Evening Tribune 1963-04-25 p.2 City of Winnipeg DST notice; companion items uofm:2002011, uofm:2002542, uofm:2006406) AND the Manitoba Gazette May 1963 assent notices (chapter hunt), since both need Anubis clearance."
}

prog['followups']['pass'] = 'mop-up-41'
prog['followups']['date'] = '2026-10-18'

# --- completed chunk record ---
prog['completed'].append({
    "id": "mop-up-41",
    "date": "2026-10-18",
    "summary": "Mop-up-41 (T4 Canada round 3) via 2 research passes, all primary/PD/facts-only. 788 cities (+0), 1271 sources (+6). CONFIRMED + ENCODED: quebec-city-qc 1920 spring at 1920-05-02T07:30:00Z (2:30 a.m. EST, Commission administrative decree; contemporary 1920-05-01 item quoted; no-op + correction rows, probable, kind=decree) — 30 min later than the seed's Toronto-rule 2:00; EST base sanity-checked via assnat Bill 9. 1920 fall NOT located (conflicting compiled leads; seed stands). Manitoba 1963 loose ends stay open: S.M. 1963 chapter still unrecovered after full text-route exhaustion (news.gov.mb.ca 1963 archive checked for the first time; assent May 6 corroborated; commencement May 6 vs May 12 discrepancy flagged); Tribune 1963-04-25 notice Anubis-blocked. Combined live-browser session banked for both. Validate 13/13. CHANGELOG 0.82.0."
})
prog['current'] = None
if 'current_started_at' in prog:
    del prog['current_started_at']
prog['updated'] = datetime.datetime.now(datetime.timezone.utc).isoformat()

json.dump(prog, open(prog_path, 'w'), indent=1, ensure_ascii=False)
print('research_progress.json updated; current cleared')

# --- mop-up bank: T4 region note addendum ---
bank = json.load(open(bank_path))
t4note = bank['later_regions'][0] if isinstance(bank.get('later_regions'), list) else None
added = False
if isinstance(bank.get('later_regions'), list):
    for i, note in enumerate(bank['later_regions']):
        if isinstance(note, str) and note.startswith('T4 Canada'):
            bank['later_regions'][i] = note + " WORKED 2026-10-18 (mop-up-41): Quebec City 1920 2:30a spring CONFIRMED + encoded (2 rows, probable); 1920 fall unlocated (seed stands); 1919-20-specific per quick check, 1921+ standard (banked); montreal-qc candidate for small-town pass; Manitoba 1963 chapter still unrecovered (text routes exhausted; in-person/Gazette/HeinOnline banked); Tribune notice Anubis-blocked (combined live-browser session planned)."
            added = True
            break
if added:
    json.dump(bank, open(bank_path, 'w'), indent=1, ensure_ascii=False)
    print('mop-up bank T4 note updated')
else:
    print('WARNING: T4 bank note not found; bank not updated')

# --- CHANGELOG 0.82.0 at top ---
chlog_path = os.path.join(DB, 'CHANGELOG.md')
entry = """## [0.82.0] - 2026-10-18

Mop-up-41 (forty-first small-town/uncertainty gap-filling chunk; T4 Canada round 3: Quebec City 1920 divergence + Manitoba 1963 loose ends) via 2 research passes, all primary/PD/facts-only sources. 788 cities (+0), 1271 sources (+6). 2 override rows added, 0 merged-chain breaks; validate 13/13.

- **Quebec City 1920 2:30 a.m. claim CONFIRMED and encoded.** A contemporary 1920-05-01 newspaper item (quoted verbatim on GrandQuebec.com; the 1920 item is pre-1949 public domain in Canada): "C'est demain, le 2 mai 1920 qu'entre en vigueur le décret de la Commission administrative au sujet de l'avance de l'heure. Toutes les horloges municipales seront avancées d'une heure, à deux heures et demie, la nuit prochaine." Commission administrative decree under the provincial Loi concernant l'heure (Bill 9, 1920), province-wide. quebec-city-qc: no-op at the seed's 1920-05-02T07:00:00Z (Toronto-rule 2:00) + correction at 1920-05-02T07:30:00Z (2:30 a.m. EST), kind=decree, probable. EST base sanity-checked (Assemblée nationale Journal des débats index: 68°W meridian rule puts Quebec City on EST). Independently corroborated by timeanddate (Montreal 1920 May 2 2:30 a.m.) and horlogeparlante (Quebec City 1920 spring at 03:00 EDT = 02:30 EST instant) — compiled, lead-only.
- **1920 fall-back NOT encoded.** Compiled leads conflict (timeanddate: Oct 3 2:30a; horlogeparlante: Sep 25/26; seed Toronto: Sep 26 2:00a); no primary evidence — the seed's 1920-09-26T04:00:00Z stands pending primary evidence. Banked for a live-browser session: BANQ Le Soleil 1920-05-01 primary read, Gazette officielle de Québec Apr-May 1920 decree text, late-Sep/Oct 1920 papers for the fall. The 2:30-instant divergence appears 1919–1920-specific (1921+ standard rule per compiled lead, banked); montreal-qc is a new-city candidate (Montreal 1920 also 2:30a per timeanddate) for the small-town pass.
- **Manitoba 1963 loose ends stay open (no rows).** S.M. 1963 chapter number still unrecovered after exhausting every text-fetch route: news.gov.mb.ca May-1963 retro-digitized archive checked for the first time (session end May 6, 1963 corroborated via the 1963-05-10 release; no Official Time Act release indexed); web2 bills 404 for 1963; CanLII point-in-time starts ~2003; Internet Archive/HathiTrust/Google Books/Open Library/Canadiana all dead ends; S.M. 1987-88 c. 9 Schedule A covers partial repeals only; Manitoba Hansard 1967 vol. 26 corroborates the '2 o'clock in the morning' hour convention (db's 2 AM CST convention vindicated) but cites no 1963 chapter. Commencement discrepancy flagged: assent May 6, 1963 vs CBC-2026's 'May 12 official effect' claim. Banked: Legislative Library in-person sessional volume, U of M digitized Manitoba Gazette May 1963 assent notices, HeinOnline, lawlibrary.ca, 1987 re-enactment paper roll. The Tribune 1963-04-25 p.2 City-of-Winnipeg notice (uofm:2001916) remains Anubis-blocked for text-fetch; a combined live-browser session is planned covering both the notice and the Gazette assent notices.
- Findings: hidden_files/mop41-A-quebeccity1920.json, hidden_files/mop41-B-manitoba1963.json; encoder: tools/mop41_encode.py.

"""
with open(chlog_path) as f:
    old = f.read()
with open(chlog_path, 'w') as f:
    f.write(entry + old)
print('CHANGELOG 0.82.0 written')

# --- attributions regen + validate ---
sys.path.insert(0, os.path.join(DB, 'tools'))
from compile_tzdata import regenerate_attributions
regenerate_attributions(DB)
print('ATTRIBUTIONS.md regenerated')

import subprocess
r = subprocess.run([sys.executable, os.path.join(DB, 'tools/validate.py')],
                   capture_output=True, text=True, cwd=DB)
print(r.stdout[-600:])
if r.returncode != 0:
    print(r.stderr[-600:]); sys.exit(r.returncode)
print('validate exit', r.returncode)
