# Bangladesh Agriculture 1970-2025 Analysis

A self-contained, private Kaggle notebook (`bangladesh-agriculture-analysis.ipynb`)
for the dataset `shihabdev20/bangladesh-agriculture-crops-1970-2025`.

## What it does

1. **Loads** `district_data.csv` and `division_data.csv` from
   `/kaggle/input/bangladesh-agriculture-crops-1970-2025` (the path is the only
   data location; no local paths are used).
2. **Cleaning & QA** – normalizes key columns, coerces numeric columns, and
   reports shape, dtypes, missing values and duplicate keys for both frames.
3. **Coverage checks** – unique years (1969-70 … 2024-25), crops, district
   regions (64 present-day districts + the legacy `Chittagong Hill Tracts`
   unit), divisions (8) and national rows.
4. **Region-spelling check** – canonical region vocabulary and unknown
   spelling detection.
5. **Exploratory analysis** (matplotlib only, no seaborn dependency):
   - national production trend per crop (line chart),
   - Boro vs Aman vs Aus share of total rice production over time
     (stacked area),
   - district top producers in the latest year (bar) and per-district growth
     rates (CAGR),
   - division-level production: period totals per division (bar) and each
     division's production over time (line chart),
   - yield trends per crop (line chart),
   - crop-cycle/seasonality mapping (Aus = kharif-1, Aman = kharif-2,
     Boro = rabi).
6. **Findings** – a concise, data-driven summary printed at the end.

`kernel-metadata.json` marks the kernel as a private Python notebook with GPU
and internet access disabled.

## Files

- `bangladesh-agriculture-analysis.ipynb` – the notebook (with outputs from a
  local dry run; re-executed on Kaggle).
- `kernel-metadata.json` – kernel metadata for `kaggle kernels push`.
