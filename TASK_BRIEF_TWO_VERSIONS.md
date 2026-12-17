# TASK BRIEF — Create TWO published dataset versions (imputed + missing) — OpenCode Agent

You are the coding agent; supervisor gives instructions; YOU write all code. Run under `run_opencode.sh`.

## Background
`district_data.csv` (34,849 rows) and `division_data.csv` (8,507 rows) are final and validated. The only true gap: **Jute district-level AREA for 1979-80 and 1980-81** (exists only in print BBS Statistical Yearbooks 1980/81/82; not online). National Jute area for those years is known: 1979-80 = 1,802,300 acres; 1980-81 = 1,585,450 acres. District production is filled (WB 4822-BD). District area is blank (NaN).

We will publish TWO versions, per user decision:
1. **Imputed version** — fill those blank district areas using the FAO-standard benchmark-allocation method (each district's area share from the nearest available years, applied to the known national total), and FLAG every imputed cell.
2. **Missing version** — keep the blanks exactly as-is (zero imputation), with documentation stating the print-only source.

## Deliverables
Create in `/home/admin/agri-dataset/`:

### A. Imputed version
- `district_data_imputed.csv` — copy of district_data.csv, PLUS:
  - `is_imputed` column: `1` for every cell that was imputed, `0` otherwise (only the Jute district-area cells for 1979-80 and 1980-81 should be 1).
  - For each of the 2 years × ~23 districts: fill `area_acres` via benchmark allocation:
    - For each district, compute its share of total area from the nearest adjacent years where district area exists: **1978-79 (Table 2.4)** and **1981-82 (Table 2.5)** — average the district's share across those two years (if a district appears in only one, use that year's share).
    - Allocate: district_area_1979-80 = share × 1,802,300; district_area_1980-81 = share × 1,585,450.
    - Round to whole acres; then **renormalize** so the 23 district areas sum exactly to the national total (adjust the largest district by the residual).
    - Recompute `yield_per_acre = production / area` for those filled cells (production already present).
    - Do NOT touch any other rows.
- `division_data_imputed.csv` — copy of division_data.csv; same fill logic for the Jute 1979-80/1980-81 division rows (allocate national area to the 8 modern divisions using district→division mapping; flag imputed cells). If division rows for those years currently have blank area, fill them the same way; if they already have area, leave unchanged.

### B. Missing version
- `district_data_missing.csv` — byte-identical copy of the current district_data.csv (blanks preserved). No flags column.
- `division_data_missing.csv` — byte-identical copy of current division_data.csv.

### C. Documentation
- `TWO_VERSIONS_README.md` — explains:
  - Why two versions (source gap: print-only BBS Yearbooks 1980/81/82).
  - Exactly which cells differ between versions (Jute area 1979-80 & 1980-81, district + division).
  - Imputation method (benchmark allocation, nearest-year shares, renormalization to national total), source of national totals (BBS 45-yr Table 2.1).
  - How many cells imputed (count), fraction of total dataset.
  - Usage guidance: use imputed version for analysis needing complete panels; use missing version for strict provenance.
  - Citation of FAO imputation-standard precedent.

## Validation (must pass before you report SUCCESS)
1. `district_data_imputed.csv` — every Jute 1979-80 row has non-null area; sum of the 23 district areas for 1979-80 == 1,802,300 (tolerance 1.0); same for 1980-81 == 1,585,450.
2. `is_imputed` is 1 ONLY on the imputed cells (count them).
3. All non-target rows byte-identical between `district_data.csv` and `district_data_imputed.csv` (except the added column).
4. `district_data_missing.csv` sha256 == source district_data.csv sha256; `division_data_missing.csv` sha256 == source division_data.csv sha256.
5. Report all numbers in `TWO_VERSIONS_REPORT.txt`.

## Constraints
- Work only in /home/admin/agri-dataset/. Nothing public.
- Do not alter the original district_data.csv / division_data.csv.
- No invented values beyond the documented imputation. UTF-8, plain decimals.
