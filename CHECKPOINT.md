# AGRI-DATASET — CHECKPOINT LOG

## Project
Bangladesh agriculture statistics dataset, 1970–2025, major crops (Aus, Aman, Boro, Jute, Potato, Wheat + others found).
Two levels: district-wise (64 districts) and division-wise (8 divisions). All private. Publish to Mendeley only after admin verifies.

## Status Legend
- [ ] not started
- [x] done
- [~] in progress
- [!] blocked

---

## Checkpoints

### 2026-12-15 (session start)
- [x] Kaggle API verified (local + VPS), token saved `~/.kaggle/access_token`
- [x] VPS (BPS) verified: AWS EC2 Debian Mumbai 3.111.214.209, SSH key `/home/admin/vps/LightsailDefaultKey-ap-south-1.pem`
- [x] OpenCode service running on VPS; free models listed
- [x] Cron health-check installed on VPS (every 6h → `agri-dataset/logs/health.log`)
- [x] CONTEXT.md written for OpenCode (`agri-dataset/CONTEXT.md`)
- [x] PDF source #1: BBS "45 Years Agriculture Statistics of Major Crops" (1970-71–2014-15), 216pp, downloaded + text-extracted (`sdg_doc.pdf` / `sdg_doc.txt`) — CONFIRMED contains district rows + division subtotals per table
- [x] PDF source #2: BBS Statistical Yearbook 2025 (45th ed.), 20pp, text-extracted — agriculture crop main tables are NATIONAL-level (district/division only in irrigation/census/wheat tables), so NOT a primary district crop source
- [x] PDF source #3: Download BBS Yearbook of Agricultural Statistics 2024 (36th series) — district+division crop tables (ybas2024.txt)
- [x] PDF source #4: Download BBS Yearbook of Agricultural Statistics 2022 (34th series) — (ybas2022.txt)
- [x] All source .txt files copied to VPS `agri-dataset/`
- [x] TASK_BRIEF.md written (extraction instructions for OpenCode)
- [x] **First extraction run completed (deepseek-v4.1-flash-free) — produced district_data.csv (27,978 rows) + division_data.csv (7,568 rows) + validate_report.txt (845 checks, 0 mismatches). Job stopped at free-quota limit before writing agent report.**
- [x] **Auto-switching runner built + deployed**: `run_opencode.sh` (model priority: deepseek → flint → nemotron-lightning → hy4 → mimo → subq → tidepool → iceman → muse → nemotron-super-vl; resumes same session on switch)
- [x] Source gap identified: 2015-16..2019-20 district/division data missing (not in 45-yr volume ending 2014-15, nor yearbooks 2022/2024 which cover 2020-21+)
- [~] Downloading Yearbooks 2016/2018/2020 (found official BBS objectstorage URLs) to fill 2015-16..2019-20
- [x] Yearbooks 2016/2018/2020 downloaded + text-extracted + on VPS; gap-fill task brief written
- [~] **Gap-fill OpenCode run active** (run_opencode.sh auto-switcher, deepseek first, session `agri-gapfill`) — inspecting existing CSVs, parsing ybas2016/2018/2020
- [x] SOURCES.md created (year→source mapping, URL list, known gaps) — on VPS + local
- [x] International/archival source research (subagent) complete — key leads:
  - **GitHub BD-AgriKG** (aukerul-shuvo): district production panel 2013-14..2024-25 extracted from BBS yearbooks, data CC BY 4.0 → candidate to fill 2024-25 all crops
  - Mendeley Data district set 1984-2023 (czp77g2kpp) — previously confirmed REMOVED by author; re-verify
  - FAOSTAT (1961+, Bangladesh from 1971, pre-1971 under "Pakistan"), World Bank DataBank, USDA PSD Online (national)
  - Pre-1970: HathiTrust "Abstract of agricultural statistics of East Pakistan" (1962-1970, print), World Bank 1963/1970 reports with East Pakistan annexes, Pakistan Planning Commission Annual Plans 1969-70, 1960 Agricultural Census
  - BBS Agricultural Census 2019 (64-district domain, FAO Microdata catalog)
- [x] **Yearbook 2025 URL found+downloaded** (37th series, June 2026, `ybas2025.txt`) — confirmed district/division tables for 2023-24→2024-25 all 6 crops → fills 2024-25 gap
- [x] **Yearbook 2015 URL found+downloaded** (27th series, `ybas2015.txt`) — confirmed Potato 2013-14 district/division table (3.10.3) → fills Potato 2013-14 gap
- [x] Yearbook 2014 also downloaded (ybas2014.txt) as backup
- [x] **Final extraction completed** (DeepSeek rc=0): 2024-25 ALL crops + Potato 2013-14 appended. district 33,354→34,506 rows; division 8,312→8,473. **947 validation checks, 0 mismatches.** Wheat 2024-25 identical in ybas2025 vs yearbook_new (deduped).
- [x] **Source-gap extraction completed** (DeepSeek rc=0): +210 district, +18 division/national rows (Aman 75-76/76-77 from CGPRT WP54 + WB 2761-BD; Boro HYV 04-05/05-06 from Dataverse QF6PJW; Jute 79-80/80-81 production from WB 4822-BD). district 34,716 / division 8,491 rows. Remaining documented: Jute 79-80/80-81 district AREA unavailable (production filled), Boro 04-05/05-06 HYV-district only, both without division/national rows (district-only source).
- [x] **Full coverage verified**: ALL 6 crops have district rows for every year 1969-70..2024-25 (56 years, 0 missing years).
- [x] **Private Kaggle dataset updated** with final CSVs (isPrivate=True) — version pushed
- [x] **Notebook built by OpenCode** (auto-switcher: DeepSeek→flint on quota; rc=0), delivered `kaggle_notebook/` with `is_private: true` metadata
- [x] **PROJECT_DOCUMENTATION.md created** (A→Z: sources S1-S11 with URLs, extraction methodology incl. unnumbered-table discovery, chronology of all 10 fixes, known limits, reproduction steps, data-quality summary, publication readiness) — on VPS + local
- [x] **Jute national/division 1979-80/80-81 fill completed** (DeepSeek rc=0): national rows from BBS 45-yr Table 2.1 (area 1,802,300/1,585,450 ac; prod 5,745,210/4,984,585 bales), 8-division rows aggregated from WB 4822 districts. Vintage gaps documented.
- [x] **Final dataset pushed to private Kaggle (v2)**: final district_data.csv (34,849 rows) + division_data.csv (8,507 rows) — includes jute national/division 1979-80/80-81, Aman/Boro unnumbered tables, Mymensingh division balance fix. Validated: division sum = national (0 diff).
- [x] **Analysis kernel v3 COMPLETED** on Kaggle (clean run, 56y/6 crops/65 district regions/8 divisions); re-pushed as **v4** on final data (running)
- [x] **Division balance fix**: Jute 2015-16 Dhaka 2,976,965→2,404,510 (was double-counting Mymensingh districts); 8 divisions now sum to national 7,558,935 (0 diff)
- [x] **Unnumbered-table gap found (user was right)**: Aman 1975-76/1976-77 + Boro 2004-05/2005-06 ARE in the 45-yr PDF as unnumbered tables (parser skipped them). Extraction job running (flint). Jute 1979-80/1980-81 confirmed truly absent from PDF.
- [x] **Missing-data audit (re-scan PDF + CSVs)**: confirmed Jute 1979-80/1980-81 tables absent from 45-yr volume (2.4=1978-79, 2.5=1981-82); Boro 2004-05/05-06 tables absent (1.3.36/37 missing). Real remaining gaps: Jute 79-80/80-81 district AREA + division/national rows; Boro 04-05/05-06 local/total + division/national rows. (7/8-division gaps pre-2015 are correct — Mymensingh division created 2015.)
- [x] **Jute 1979-80/1980-81 research complete** — national AREA found (BBS 45-yr Table 2.1: 1,802,300 & 1,585,450 acres; production 5,745,210 & 4,984,585 bales) + WB 4822 division subtotals. District area confirmed only in print yearbooks (1980/81/82) — not online. Fill task brief ready (`TASK_BRIEF_JUTE_FILL.md`), queued after unnumbered extraction.
- [x] Yield+name fix completed (DeepSeek rc=0): 34,472 yield cells filled; 0 name mismatches; 0 missing rows; remaining blanks are all legit (area=0 source rows)
- [x] **Remaining 3 gaps — sources verified + downloaded** (research subagent):
  - Aman 1975-76/1976-77 → CGPRT WP54 Tables 3.21/3.22 (district area+production) + World Bank 2761-BD Table 2.15 (confirmation) → `cgprt_wp54.txt`, `wb2761_aman.txt`
  - Boro (HYV) 2004-05/2005-06 → Harvard Dataverse QF6PJW (64 districts, area/prod/yield) → `boro_hyv_dv.tab`
  - Jute 1979-80/1980-81 → World Bank 4822-BD Table 7.15 (district production, bales) → `wb4822_jute.txt` (area not available at district level — will be noted)
- [x] Source-gap task brief written (`TASK_BRIEF_SOURCEGAPS.md`) — to launch after agri-final completes (avoid concurrent CSV writes)
- [x] Local supervision cron `agri-supervision` created (every 30m, `~/.hermes/scripts/agri_supervise.sh` → `supervision.log`)
- [x] VPS task-monitor cron (every 30m → `logs/task_status.log`)
- [x] **Gap-fill completed** (DeepSeek, rc=0): years 2015-16..2019-20 added (district +5,376, division +744 rows). Re-validated: 0 mismatches. 2024-25 only has wheat district/division tables in sources (others national-level) — documented.
- [~] **Yield + name-fix run active** (auto-switcher, session `agri-yieldfix`): fill yield_per_acre = production/area for non-wheat crops; verify canonical district/division names (no mismatches found in audit — 64 canonical districts + Chittagong Hill Tracts legacy, 8 divisions + Bangladesh)
- [x] **Private Kaggle dataset created**: `shihabdev20/bangladesh-agriculture-crops-1970-2025` (id 14439927, isPrivate=True) — holds pre-gapfill CSVs; to be updated after fixes
- [ ] Create private Kaggle notebook (analysis, auto-rerunnable)
- [ ] Methodology documentation (.md) — extraction, code, architecture
- [ ] Final: await admin verification → then publish to Mendeley (with permission)
