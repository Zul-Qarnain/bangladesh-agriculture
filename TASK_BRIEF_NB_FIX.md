# TASK BRIEF — Fix Kaggle notebook input loading — OpenCode Agent

You are the coding agent; supervisor gives instructions; YOU write all code.

## Problem
The notebook `/home/admin/agri-dataset/kaggle_notebook/bangladesh-agriculture-analysis.ipynb` runs on Kaggle and fails at cell 2 with:
```
FileNotFoundError: [Errno 2] No such file or directory: '/kaggle/input/bangladesh-agriculture-crops-1970-2025/district_data.csv'
```
The dataset `shihabdev20/bangladesh-agriculture-crops-1970-2025` exists, is private, is owned by the same user, and contains `district_data.csv` + `division_data.csv` (verified via `kaggle datasets files`).

## Goal
Make the notebook robustly locate and load the CSVs regardless of how Kaggle mounts the input path (the mount folder name can differ from the slug, e.g. when a dataset version/slug isn't exactly matched, or the folder could be `bangladesh-agriculture-crops-1970-2025` vs a variant). 

In cell 2, replace the hardcoded `pd.read_csv('/kaggle/input/...')` with a resilient loader:
1. Search `/kaggle/input/` recursively (os.walk) for files ending in `district_data.csv` and `division_data.csv`.
2. If exactly one match each → load them.
3. If not found → print `os.listdir('/kaggle/input')` and any subdir listing for debugging, then raise a clear error.
Keep the rest of the notebook unchanged.

## Also
- Re-verify the whole notebook still executes top-to-bottom logically (you can dry-run the loader logic locally against the real CSVs at `/home/admin/agri-dataset/` to confirm the glob/find logic works).
- Do NOT change anything else in the notebook or metadata.
- Keep `kernel-metadata.json` exactly as-is (id shihabdev20/bangladesh-agriculture-1970-2025-analysis, is_private: true).

## Deliverables
- Updated `/home/admin/agri-dataset/kaggle_notebook/bangladesh-agriculture-analysis.ipynb`
- Short `NOTEBOOK_FIX_REPORT.md` describing what changed and the verification done

## Constraints
- Work only in /home/admin/agri-dataset/. Nothing public.
- Do not touch the dataset files.
- UTF-8.
