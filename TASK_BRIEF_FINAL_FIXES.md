# TASK BRIEF — Final fixes: Jute 2015-16 Mymensingh division + notebook loader — OpenCode Agent

You are the coding agent; supervisor gives instructions; YOU write all code. Run under `run_opencode.sh` (auto-switcher).

## Task 1 — Jute 2015-16: add missing Mymensingh division row
The dataset is nearly complete. One gap: **Jute 2015-16** has all 64 district rows and 7 of 8 division subtotal rows — the **Mymensingh division** subtotal is missing (Mymensingh division exists since 2015).

- Compute the Mymensingh division subtotal for Jute 2015-16 by summing its districts (those that map to Mymensingh division in `regions.py`: Mymensingh, Jamalpur, Sherpur, Netrokona, Kishoreganj).
- Add one row to `division_data.csv`: level=division, region=Mymensingh, crop=Jute, year=2015-16, variety=na (consistent with other Jute rows), production=sum of districts, area_acres blank, yield blank.
- Validate: the 8 division divisions now sum to the national Jute 2015-16 row (within tolerance), or report the difference.

## Task 2 — Fix the Kaggle analysis notebook loader
`/home/admin/agri-dataset/kaggle_notebook/bangladesh-agriculture-analysis.ipynb` fails on Kaggle at cell 2:
```
FileNotFoundError: [Errno 2] No such file or directory: '/kaggle/input/bangladesh-agriculture-crops-1970-2025/district_data.csv'
```
- Replace the hardcoded read paths with a resilient loader: walk `/kaggle/input/` (os.walk) to find the CSV files, print the listing if not found, and error clearly.
- Keep `kernel-metadata.json` unchanged (id shihabdev20/bangladesh-agriculture-1970-2025-analysis, is_private: true).
- Do not change analysis content.

## Deliverables
- Updated `division_data.csv` (+1 row)
- Updated `kaggle_notebook/bangladesh-agriculture-analysis.ipynb`
- `final_fix_report.txt` — both fixes + validation
- `NOTEBOOK_FIX_REPORT.md`

## Constraints
- Work only in /home/admin/agri-dataset/. Nothing public.
- Do not invent values; if Mymensingh sum can't be verified, report.
- UTF-8.
