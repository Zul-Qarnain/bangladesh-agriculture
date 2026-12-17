# TASK BRIEF — Source-gap extraction (Aman 75-77, Boro 04-06, Jute 79-81) — OpenCode Agent

You are the coding agent; supervisor gives instructions; YOU write all code. Run under `run_opencode.sh` (auto-switcher). Wait until the previous job (`agri-final`) has fully finished before touching the CSVs (check `logs/opencode_agri-final_switch.log` for SUCCESS, and that no other opencode run process exists).

## Mission
Extract the last three historically-missing tables and merge into the dataset. These were absent from the official BBS 45-year volume and are now sourced from independent official/research archives:

1. **Aman rice 1975-76 & 1976-77 (district + division + national)** from:
   - `cgprt_wp54.txt` — CGPRT Working Paper 54, "An Agricultural Statistical Profile of Bangladesh, 1947-1999" (Chowdhury & Zulfikar 2001). Tables **3.21 (Area under aman rice by district, acres)** and **3.22 (Production of aman rice by district, metric tons)**, years 1947/48–1997/98. Extract the 1975/76 and 1976/77 columns for all 20 districts.
   - Cross-check: `wb2761_aman.txt` — World Bank Report 2761-BD Table 2.15 "Production of Aman by District 1967/68–1978/79" (long tons) has 1975/76 & 1976/77 columns for confirmation.
2. **Boro rice (HYV) 2004-05 & 2005-06 (district only)** from:
   - `boro_hyv_dv.tab` — Harvard Dataverse 10.7910/DVN/QF6PJW "HYV Boro area, yield and production by Districts in Bangladesh, 2003-04 to 2014-15" (BBS+ICRISAT, 64 districts). Columns AREA.2004/PROD.2004 = 2003-04, AREA.2005/PROD.2005 = 2004-05, AREA.2006/PROD.2006 = 2005-06, etc. Units: area in 10,000 ha, production in 10,000 MT, yield MT/ha. Convert to acres (1 ha = 2.47105 acres) and metric tons to match the dataset schema. NOTE: this covers only HYV Boro — label variety `hyv`. The 45-year volume has no local/HYV split for these two years, so only hyv rows are added; do NOT fabricate local/total.
3. **Jute 1979-80 & 1980-81 (district production only)** from:
   - `wb4822_jute.txt` — World Bank Report 4822-BD Table 7.15 "Jute Production by District, 1967/68–1982/83" (bales), includes 1979/80 & 1980/81 columns. Add district production rows (variety `na`). Area (acres) for these two years is NOT available at district level in any public source — do NOT invent it; leave area_acres blank or 0 with a note.

## Existing data (extend, do NOT overwrite)
- `district_data.csv` (≈33,354 rows), `division_data.csv` (≈8,312 rows) — schema: year,crop,level,region,variety,area_acres,production,yield_per_acre
- After this job, the ONLY remaining documented gaps should be the jute district AREA for 1979-80/1980-81 (production filled) — everything else 1969-70..2024-25 should be complete.

## Validation (REQUIRED)
- For Aman 1975-76/1976-77: sum districts == division subtotal (if provided) == national; else report sum-of-districts as the total.
- For Boro HYV 2004-05/2005-06: verify all 64 districts present; spot-check a few against the .tab file values.
- For Jute 1979-80/1980-81: report district count; sum districts vs known national (1979/80=5,962,545 bales; 1980/81=4,942,520 bales per WB 4822).
- Print final coverage table (year × crop × level) and list any remaining gaps.

## Deliverables
- Updated `district_data.csv`, `division_data.csv`
- `sourcegap_report.txt` — validation + notes (units, conversions, what could not be filled)
- Update `README_extraction.md` + `SOURCES.md` (add CGPRT WP54, WB 2761-BD, WB 4822-BD, Dataverse QF6PJW as source S8-S11)
- `AGENT_REPORT_sourcegap.md`

## Constraints
- Work only in /home/admin/agri-dataset/. Nothing public, no uploads.
- Do not invent values; if a value is unavailable, leave blank and explain.
- Cite in the report which source file each added block came from.
- UTF-8, plain decimals.
