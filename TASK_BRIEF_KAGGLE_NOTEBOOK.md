# TASK BRIEF — Kaggle Analysis Notebook (PRIVATE) — OpenCode Agent

You are the coding agent; supervisor gives instructions; YOU write all code. This task produces a **Kaggle notebook** (`.ipynb` + `kernel-metadata.json`) that will be pushed to Kaggle as a **PRIVATE notebook** and executed on Kaggle's CPU/GPU. Run under `run_opencode.sh` (auto-switcher) — exit on quota, let the runner switch models.

## Input data (on this VPS, `agri-dataset/`)
- `district_data.csv` — district-level: year, crop, level, region, variety, area_acres, production, yield_per_acre
- `division_data.csv` — division + national rows, same schema
- (These are the FINAL versions produced by the extraction jobs; if a later job updates them, the notebook reads from the private Kaggle dataset version instead.)

## Goal
Produce a proper data-analysis notebook titled **"Bangladesh Agriculture 1970-2025: district & division analysis"** that:

1. **Loads data** from the private Kaggle dataset `shihabdev20/bangladesh-agriculture-crops-1970-2025`:
   ```python
   import pandas as pd
   dist = pd.read_csv('/kaggle/input/bangladesh-agriculture-crops-1970-2025/district_data.csv')
   div  = pd.read_csv('/kaggle/input/bangladesh-agriculture-crops-1970-2025/division_data.csv')
   ```
   (Never hardcode local paths; the notebook must run on Kaggle.)

2. **Cleaning & QA**:
   - Report shape, dtypes, missing values, duplicate keys.
   - Verify coverage: unique years (min/max), crops, districts (target 64), divisions (8), national rows.
   - Normalize region name spellings check.

3. **Exploratory analysis** (the meat):
   - National production trend 1970→2025 per crop (line chart).
   - Boro vs Aman vs Aus production share over time (stacked area / share chart).
   - District-level top producers (recent year) and growth rates.
   - Division-level production across the 8 divisions (bar / map if geometry available — use a simple division grouping otherwise).
   - Yield trends (yield_per_acre) per crop.
   - Seasonality / crop-cycle insight (Aus = kharif-1, Aman = kharif-2, Boro = rabi).

4. **Insights & summary**:
   - Key takeaways (e.g. Boro dominance, which divisions dominate which crop, fastest-growing districts).
   - Print a concise findings section.

## Output notebook details
- **Language:** Python 3, kernel "python"
- **Accelerator:** `NvidiaTeslaT4` (GPU) — optional but available; can fall back to CPU. Use GPU only if code uses it; else leave accelerator None to save quota.
- **Must be PRIVATE.** In `kernel-metadata.json` set:
  ```json
  {
    "id": "shihabdev20/bangladesh-agriculture-analysis",
    "title": "Bangladesh Agriculture 1970-2025 Analysis",
    "code_file": "bangladesh-agriculture-analysis.ipynb",
    "language": "python",
    "kernel_type": "notebook",
    "is_private": true,
    "enable_gpu": false,
    "enable_internet": false,
    "competition_sources": [],
    "dataset_sources": ["shihabdev20/bangladesh-agriculture-crops-1970-2025"],
    "kernel_sources": []
  }
  ```
  Do NOT set anything that makes it public.
- Keep the notebook self-contained and reproducible.

## Deliverables (in `agri-dataset/kaggle_notebook/`)
- `bangladesh-agriculture-analysis.ipynb`
- `kernel-metadata.json` (as above, is_private=true)
- `NOTEBOOK_README.md` — short explanation of what the notebook does

## Constraints
- Do NOT upload/push to Kaggle yourself — the supervisor will push it with `kaggle kernels push` after you deliver the files.
- Nothing public. No tokens. No other files touched.
- Workbook cells must run top-to-bottom without error (validate locally with papermill/nbconvert if available; otherwise dry-run the logic on local CSVs in a scratch copy).
