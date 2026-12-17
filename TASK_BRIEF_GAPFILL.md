# TASK BRIEF — Gap-fill (2015-16 .. 2019-20) — OpenCode Agent

You are the coding agent. The supervisor (Hermes) gives instructions; YOU write all code. Use the auto-switching runner (run_opencode.sh) which will restart you with another free model if the current one hits quota — do not stop on quota errors; just exit and let the runner switch.

## Mission
Fill the **2015-16 to 2019-20** gap in the Bangladesh agriculture dataset at **district and division level** for the six major crops: Aus, Aman, Boro, Jute, Potato, Wheat.

## Why this gap exists
The 45-year BBS volume covers 1969-70..2014-15. Yearbooks 2022 & 2024 cover 2020-21..2023-24. So 2015-16..2019-20 district data is missing from the CSVs.

## New sources (already on this VPS)
- `ybas2016.txt` — Yearbook of Agricultural Statistics-2016 (28th series, May 2017) → district tables for **2014-15 & 2015-16**
- `ybas2018.txt` — Yearbook of Agricultural Statistics-2018 (30th series, May 2019) → district tables for **2016-17 & 2017-18**
- `ybas2020.txt` — Yearbook of Agricultural Statistics-2020 (32nd series, May 2021) → district tables for **2018-19 & 2019-20**

These are the SAME style as ybas2022/ybas2024 (district rows + division subtotals, per-crop "Estimates ... 20XX-XX to 20YY-YY" tables). Follow the same parsing approach used for ybas2022/ybas2024 (see extract_yb.py).

## Existing output files (do NOT overwrite; extend)
- `district_data.csv` — append only rows for years 2015-16..2019-20 (and the missing 2014-15 duplicate if not already present — dedupe)
- `division_data.csv` — same

## Validation (REQUIRED)
- For each new table-year: sum districts per division == division subtotal; sum divisions == national (tolerance 0.5)
- Report counts of districts per year (should be 64 for these years)
- No empty cells unless source value is genuinely blank/zero
- After append: run a continuity check — every year 1969-70..2024-25 should now have data for each crop (with exceptions already documented in validate_report.txt: Aman 1975-76/76-77, Boro 2004-05/05-06, Jute 1979-80/80-81, Potato 2013-14 missing from 45-yr volume)

## Deliverables
- Updated `district_data.csv`, `division_data.csv`
- `gapfill_report.txt` — validation output for the new years
- Update `README_extraction.md` with these three new sources
- Write `AGENT_REPORT_gapfill.md` with summary

## Constraints (unchanged)
- Work only in /home/admin/agri-dataset/
- Nothing public, no uploads
- Do not touch other files/machines
- UTF-8, plain decimals
