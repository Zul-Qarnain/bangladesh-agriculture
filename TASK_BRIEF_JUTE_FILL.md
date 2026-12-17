# TASK BRIEF — Jute 1979-80/1980-81 national+division fill — OpenCode Agent

You are the coding agent; supervisor gives instructions; YOU write all code. Run under `run_opencode.sh` (auto-switcher). Launch only after `agri-unnumbered` has fully finished (check `logs/opencode_agri-unnumbered_switch.log` shows SUCCESS and no opencode run process remains).

## Mission
Fill the remaining Jute 1979-80 and 1980-81 gaps now that sources are confirmed. Today the CSV has only DISTRICT PRODUCTION rows for these years (variety `na`), no national row, no area.

## What to add (official/verified sources)
1. **National rows** (level=national, region=Bangladesh, variety=`na`) for Jute 1979-80 and 1980-81:
   - 1979-80: area = **1,802,300 acres**, production = **5,745,210 bales** (BBS 45-Year Agriculture Statistics Table 2.1)
   - 1980-81: area = **1,585,450 acres**, production = **4,984,585 bales** (BBS 45-Year Table 2.1)
   - (These national production figures are the BBS series; WB 4822 National row reads 5,962,545 / 4,942,520 bales — note both, keep BBS 45-year values as primary since they're from the same source volume as the rest of the dataset. Add a note in the report.)
2. **Division production rows** for these two years from WB 4822-BD Table 7.15 subtotals (4-division vintage):
   - 1979/80: Rajshahi 1,888,725 / Khulna 1,028,320 / Dhaka 2,597,150 / Chittagong 448,550 (total 5,962,545)
   - 1980/81: Rajshahi 1,784,000 / Khulna 854,605 / Dhaka 1,929,240 / Chittagong 374,675 (total 4,942,520)
   - IMPORTANT: these are the historical **4-division** subtotals (pre-2015 divisions), not the current 8. To stay consistent with the dataset's current 8-division schema, DO NOT add these as modern division rows. Instead: decide and document. Recommended: add them with level=division but with a clear note is NOT cleanly mappable to the 8-division schema; better: aggregate the existing DISTRICT production rows into the *current* 8 divisions using the same region mapping the rest of the dataset uses (see regions.py), and leave area blank (district area unavailable). If a district maps to a modern division, sum production. This gives consistent 8-division rows.
3. District rows: already present (production), area blank — leave as-is. Do NOT invent district area.

## Validation
- National row production should approximately equal sum of district productions (they're different vintages; report the gap).
- Division production sums (8-division version) should equal national production from the same vintage (district-sum based), tolerance 0.5.
- Only add rows for the two years; do not touch other years.

## Deliverables
- Updated `district_data.csv`, `division_data.csv`
- `jute_fill_report.txt` — what was added, vintage notes, validation
- Update `README_extraction.md` / `SOURCES.md` (note: BBS 45-yr Table 2.1 national jute series; WB 4822-BD division subtotals)
- `AGENT_REPORT_jute.md`

## Constraints
- Work only in /home/admin/agri-dataset/. Nothing public.
- No invented values; where a number is unavailable leave blank + note.
- UTF-8, plain decimals.
