# TASK BRIEF — OpenCode Agent

You are the coding agent. The supervisor (Hermes) gives you instructions; YOU write all code. Do not ask the supervisor to write code.

## Project
Build a **Bangladesh agriculture statistics dataset, 1970–2025** from official BBS publications.
Two output CSVs (long format):
1. `district_data.csv` — district-level rows
2. `division_data.csv` — division-level rows

## Data sources (all on this VPS, in /home/admin/agri-dataset/)
- `sdg_doc.txt` — BBS "45 Years Agriculture Statistics of Major Crops" (1970-71 to 2014-15), the primary source. Extracted with `pdftotext -layout` from `sdg_doc.pdf`. Contains 140 tables.
- `ybas2024.txt` — Yearbook of Agricultural Statistics-2024 (36th series, June 2025), covers ~2021-22 to 2023-24. District + division crop tables.
- `ybas2022.txt` — Yearbook of Agricultural Statistics-2022 (34th series, May 2023), covers ~2019-20 to 2021-22.
- `yearbook_new.txt` — Statistical Yearbook 2025 (45th edition), national-level mostly; use only if it has district/division crop tables.

## The 6 major crops (all must be extracted)
Aus rice, Aman rice, Boro rice, Jute, Potato, Wheat
(extract other crops too if present in tables)

## Primary task: parse sdg_doc.txt
The 45-year PDF has 140 tables, each starting with a line `Table:X.Y.Z` where:
- 1.1.x = Aus rice, 1.2.x = Aman rice, 1.3.x = Boro rice
- 2.x = Jute, 3.x = Potato, 4.x = Wheat

CRITICAL: the table layouts vary by year and crop. You must inspect actual table samples before coding. Observed layouts:
1. **Multi-year tables** (early years, e.g. Table 1.1.1): one table contains 2–3 crop-years side by side; each year has columns like Local/HYV/Total × Area/Production. You must split each year into its own record.
2. **Single-year tables** (later years, e.g. 1.1.23): one year per table, columns Local/HYV/Total × Area/Production (M-tons).
3. **Aman tables** (1.2.x): columns Broadcast Aman / Local Transplant / HYV / Total.
4. **Boro tables** (1.3.x): columns Local Boro / HYV / Hybrid / Total.
5. **Jute tables** (2.x): columns Area/Production (sometimes Jute + Mesta).
6. **Potato tables** (3.x): Local/HYV/Total.
7. **Wheat tables** (4.x): Area (acres/hectares) / Yield per acre / Production (M.Ton) — different structure (yield is a separate metric).

Each table lists **districts as rows (serial number + district name + numbers)**, with **division subtotal rows mixed in** (named e.g. "Chittagong Division", "Sylhet Division", sometimes "Rangpur Region", serial numbers like 01, 02, 03...). Some tables end with a national "Bangladesh" total row.

## Row wrapping
District/division names sometimes wrap across lines (e.g. "Chittagong\n Division" — the name continues on the next line before the numbers). Your parser must join wrapped names correctly.

## Validation (REQUIRED — do not skip)
For every table + year:
- Sum of district rows within a division must equal that division's subtotal row
- Sum of division subtotal rows must equal the national "Bangladesh" row when present
- Print a report of every table/year with count of districts, divisions, and any mismatch
- No missing values: every district present in the source must appear in the CSV (unless the source itself has blanks/zeros, which are legitimate)

## Output format
Long-format CSV with columns:
`year, crop, level, region, variety, area_acres, production`
- `level`: district | division | national
- `variety`: local | hyv | hybrid | broadcast | transplant | total | na (for jute/wheat single-metric tables)
- `area_acres`: area in acres (0 if the metric is not area)
- `production`: production value (tons or bales; keep units consistent per crop — note in a README which units each crop uses)
- For wheat: keep area_acres, and put yield per acre in a column `yield_per_acre` and production in `production` (add these columns as needed)

## Deliverables in /home/admin/agri-dataset/
- `district_data.csv`
- `division_data.csv`
- `validate_report.txt` (the validation output)
- `README_extraction.md` (describe each source, its years, what you extracted, units used)
- Your source code (e.g. `extract_45.py`, plus scripts for the yearbooks)

## Order of work
1. Inspect samples of every table layout (print 20–40 lines of a few tables from each chapter)
2. Write the parser for sdg_doc.txt; run it; validate; iterate until validation passes with zero mismatches
3. Then parse ybas2022.txt and ybas2024.txt (district + division crop tables) and append to the CSVs (dedupe overlapping years)
4. Update the CSVs, validation report, README

## Constraints
- Work ONLY in /home/admin/agri-dataset/. Do not touch anything else on this machine.
- Do NOT make anything public. No uploads without explicit instruction.
- Do NOT print or leak tokens/secrets. There are none in these files, but be careful.
- All output CSVs must have headers; use UTF-8; numbers as plain decimals.

## Reporting
When you finish, write a final summary to `/home/admin/agri-dataset/AGENT_REPORT.md`: what you did, validation results, any data not extracted and why, file list.
