# TASK BRIEF — Extract unnumbered tables from 45-year PDF (official BBS) — OpenCode Agent

You are the coding agent; supervisor gives instructions; YOU write all code. Run under `run_opencode.sh` (auto-switcher).

## Background / correction
Our first parser only captured tables that begin with a `Table:X.Y.Z` line. But the BBS 45-year volume contains FOUR data tables that are **unnumbered** (no Table: line) and were therefore MISSED. We previously filled these from secondary sources; now we must extract them from the official BBS PDF and replace the secondary-source rows.

The unnumbered tables in `/home/admin/agri-dataset/sdg_doc.txt` are:

1. **Aman rice 1975-76** — starts around line 2008 (header "1975-76" after "Estimates of Aman Rice"). Columns: Broadcast Aman / Local Transplant / HYV / Total, area (acres) + production (tons). District rows + Bangladesh national row. 20 districts.
2. **Aman rice 1976-77** — starts ~line 2042 (header "1976-77"). Same layout. 21 districts (Jamalpur row all zeros). + Bangladesh national row.
3. **Boro rice 2004-05** — starts ~line 5244 (header "Estimates of Boro Rice", year 2004-05). Columns: Local Boro / HYV / Total, area (acres) + production (tons). 23 former districts + Bangladesh national row.
4. **Boro rice 2005-06** — starts ~line 5276 (header "2005-06"). Same layout. 23 former districts + Bangladesh national row.

(Note: these are the same tables the research agent located; national totals for Boro: 2004-05 = 10,042,030 acres / 13,837,060 tons; 2005-06 = 10,047,020 acres / 13,975,317 tons.)

## What to do
1. Inspect those exact sections to confirm layout.
2. Extend the parser (extract_45.py or a new `extract_unnumbered.py`) to detect these unnumbered tables by scanning for "Estimates of Aman Rice"/"Estimates of Boro Rice" followed by a year line that is NOT attached to a Table: header.
   - Heuristic: a section header line "Estimates of <Crop> Rice" (or "Estimates of Boro Rice") at a page break, followed by a bare year line (e.g. 2004-05), followed by a table body. The body is identical in format to the neighboring numbered tables.
3. Extract into the SAME long-format schema: `year,crop,level,region,variety,area_acres,production,yield_per_acre`.
   - crop = `Aman rice` / `Boro rice`
   - variety = `broadcast`, `transplant`, `hyv`, `total` (Aman); `local`, `hyv`, `total` (Boro)
   - level = district / national (Bangladesh row). DO NOT invent division rows (the 23 former districts don't map cleanly to modern divisions; these tables have no division subtotals).
4. **Merge policy** (important):
   - Aman 1975-76 / 1976-77: currently our CSV has these years filled from CGPRT WP54 (variety `total` only, 21 districts). REPLACE those rows with the official BBS rows (which include broadcast/transplant/hyv/total). If the `total` district values differ between CGPRT and BBS, keep the OFFICIAL BBS values and note the CGPRT numbers in the report.
   - Boro 2004-05 / 2005-06: currently only `hyv` district rows from Dataverse QF6PJW exist. ADD the official `local` and `total` rows from the PDF and keep/reconcile `hyv` (official PDF hyv should match; where they differ, prefer official BBS PDF, note the Dataverse values).
   - Regenerate validation; dist sums must match the national row exactly (tolerance 0.5).
5. District name mapping: the 23 former districts use old names (Kishoregonj, Mymensingh, Barisal, Chittagong, Comilla, Sylhet, Rajshahi, Rangpur, Bogra, Pabna, Dinajpur, Khulna, Jessore, Kushtia, Faridpur, Tangail, Jamalpur, Noakhali, Patuakhali, Bandarban, Khagrachari, Rangamati, Dhaka). Map to canonical names per `regions.py`; keep the same canonical set used elsewhere (e.g. Kishoregonj → Kishoreganj per existing CSV conventions — CHECK what the existing CSV uses and stay consistent).

## Deliverables
- Updated `district_data.csv`, `division_data.csv`
- `unnumbered_report.txt` — what was extracted, replacements made, validation results
- Update `README_extraction.md` / `SOURCES.md` (note unnumbered tables now included; CGPRT/Dataverse remain as cross-check sources)
- `AGENT_REPORT_unnumbered.md`

## Constraints
- Work only in /home/admin/agri-dataset/. Nothing public.
- Do not invent values. Do not remove unrelated rows. Preserve all other years exactly.
- UTF-8, plain decimals.
