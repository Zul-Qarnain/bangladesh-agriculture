# TASK BRIEF — Final gap extraction (2024-25 all crops + Potato 2013-14) — OpenCode Agent

You are the coding agent; the supervisor gives instructions; YOU write all code. Run under `run_opencode.sh` (auto-switcher) — exit on quota, let the runner switch models.

## Mission
Extract the last missing district/division tables and merge them into the dataset:

1. **2024-25 for ALL six crops** (Aus, Aman, Boro, Jute, Potato, Wheat) from `ybas2025.txt`
   (Yearbook of Agricultural Statistics-2025, 37th series, June 2026 — district+division tables for 2023-24 to 2024-25).
2. **Potato 2013-14** (district + division) from `ybas2015.txt`
   (Yearbook of Agricultural Statistics-2015, 27th series — Table 3.10.3 "Estimates of Total Potato by District, 2013-14 to 2014-15").
   NOTE: the 45-year volume lacked Potato 2013-14; this fills it.

## What to append (only these)
- From ybas2025.txt: all crop tables for year **2024-25** (district + division + national rows). Skip 2023-24 (already present from ybas2024, dedupe if duplicated).
- From ybas2015.txt: **Potato 2013-14** only (district + division + national). Skip 2014-15 (already present).

## Existing data (do NOT overwrite; extend)
- `district_data.csv` (33,354 rows) and `division_data.csv` (8,312 rows) — now include yield_per_acre filled for all crops.
- Wheat 2024-25 already exists (from yearbook_new.txt table 4.34). If ybas2025 duplicates it with identical values, dedupe keeping one copy; if values differ, keep BOTH? NO — keep the ybas2025 copy only if it is the same or newer official source, and note any discrepancy in the report.

## Validation (REQUIRED)
- For each new table-year: districts sum per division == division subtotal; divisions sum == national (tolerance 0.5).
- District count per year should be 64.
- Re-run the full continuity check 1969-70..2024-25: every crop should now have data for every year EXCEPT the four remaining documented 45-year-volume gaps (Aman 1975-76/76-77, Boro 2004-05/05-06, Jute 1979-80/80-81).
- Report the final coverage table (year × crop × level).

## Deliverables
- Updated `district_data.csv`, `division_data.csv`
- `final_extract_report.txt` — validation + coverage
- Update `README_extraction.md` + `SOURCES.md` (add ybas2025, ybas2015 sources)
- `AGENT_REPORT_final.md` — summary

## Constraints
- Work only in /home/admin/agri-dataset/. Nothing public, no uploads.
- Do not invent values; if a row can't be parsed, leave it out and list it.
- UTF-8, plain decimals.
