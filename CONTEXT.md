# AGRI-DATASET PROJECT — CONTEXT FOR OPENCODE MODELS

## Mission
Build a **Bangladesh agriculture statistics dataset, 1970–2025**, covering **major crops**:
Aus rice, Aman rice, Boro rice, Jute, Potato, Wheat (plus any other crops found in the source PDFs).

Two levels of aggregation, both required:
1. **District-wise** (64 districts, whatever is available per year)
2. **Division-wise** (8 divisions)

## Workflow (current stage)
1. **Extract** from official BBS PDFs (all data from official/trusted sources only).
   - First extract ALL district-wise data → CSV
   - Then extract ALL division-wise data → CSV
2. **Document** methodology: which PDF, which pages/tables, how extraction was done, code architecture.
3. **Analyze** on Kaggle (CPU/GPU). All private.
4. User **verifies**. Fix errors if any.
5. Only after user's explicit confirmation → publish on Mendeley. NEVER before.

## Data sources (official)
- BBS "45 Years Agriculture Statistics of Major Crops" (1970-71 to 2014-15): https://sdg.gov.bd/uploads/resources/attachment_a2a58baadb6c24399ef49150f268a92a.pdf
- BBS Yearbook of Agricultural Statistics (various years, 2011–2025)
- BBS Statistical Yearbook 2025
- BBS static page: https://bbs.gov.bd/pages/static-pages/6922de79933eb65569e1ae07
- (More links provided by admin as available)

## Critical rules
- **PRIVACY / SECURITY (hard constraint):**
  - NEVER share, print, leak, or commit the admin's API tokens, secrets, credentials, or personal info.
  - NEVER make any dataset, notebook, or file public on Kaggle or anywhere else.
  - NEVER publish anything without the admin's explicit permission.
  - Never delete the admin's pre-existing data — only touch the working dataset files.
- All Kaggle datasets/notebooks must be PRIVATE.
- All work happens on this VPS; analysis runs on Kaggle (private).

## Outputs expected
- `district_data.csv` (district-wise, all years/crops available)
- `division_data.csv` (division-wise, all years/crops available)
- Methodology docs (markdown)
- Kaggle notebook(s) — PRIVATE — for analysis/verification

## Environment
- VPS: Debian, Python 3.13, OpenCode CLI available at /home/admin/.opencode/bin/opencode
- Kaggle CLI: /home/admin/.local/bin/kaggle (token in ~/.kaggle/access_token)
- Work dir: /home/admin/agri-dataset/
- Logs: /home/admin/agri-dataset/logs/
