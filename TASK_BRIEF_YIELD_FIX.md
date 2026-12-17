# TASK BRIEF — Yield + Name-Consistency Fix — OpenCode Agent

You are the coding agent; the supervisor (Hermes) gives instructions; YOU write all code. Run under the auto-switcher (`run_opencode.sh`) — if a model hits quota, exit and let the runner switch; do not stop on quota errors.

## Background
The Bangladesh agriculture dataset (district_data.csv, division_data.csv) now covers 1969-70..2024-25 after gap-fill. Two issues remain for the supervisor's review:

## Issue 1 — yield_per_acre is empty for all crops except Wheat
- `yield_per_acre` is only filled for Wheat (from source). For Aus, Aman, Boro, Jute, Potato it is blank.
- Source tables provide **area_acres** and **production** for these crops. Yield can be computed:
  - `yield_per_acre = production / area_acres` (production in metric tons for rice/potato, bales for jute; area in acres)
  - Wheat already has source yield_per_acre — DO NOT overwrite wheat values.
  - For rows where area_acres == 0: leave yield blank (division by zero) or set 0 — use blank only if production is also 0, else investigate.
- Add the computed values for non-wheat crops in BOTH district_data.csv and division_data.csv.

## Issue 2 — Verify no name-mismatch / lost rows between district and division
- Run a name-consistency check:
  - District names must be one of the canonical 64 (list below) plus exactly "Chittagong Hill Tracts" (legacy region appearing in some 45-year-volume tables — keep as-is).
  - Division names must be exactly the 8 divisions: Barishal, Chattogram, Dhaka, Khulna, Mymensingh, Rajshahi, Rangpur, Sylhet. National row = "Bangladesh".
  - Flag ANY name not in the canonical list; normalize to canonical if it's a spelling variant (e.g. Chittagong→Chattogram, Jessore→Jashore, Comilla→Cumilla, Barisal→Barishal, Nawabganj→Chapai Nawabganj, etc.).
  - Cross-check: for every (year, crop, variety), the set of districts should match the source's row set; if a district row is missing for a year where other districts appear, report it (do NOT invent data).
- After normalization, re-run and confirm: district level = 64 canonical + (Chittagong Hill Tracts rows where applicable); division level = 8 + Bangladesh.

## Canonical districts (64)
Bagerhat, Bandarban, Barguna, Barishal, Bhola, Bogura, Brahmanbaria, Chandpur, Chapai Nawabganj, Chattogram, Chuadanga, Cox's Bazar, Cumilla, Dhaka, Dinajpur, Faridpur, Feni, Gaibandha, Gazipur, Gopalganj, Habiganj, Jamalpur, Jashore, Jhalokati, Jhenaidah, Joypurhat, Khagrachhari, Khulna, Kishoreganj, Kurigram, Kushtia, Lakshmipur, Lalmonirhat, Madaripur, Magura, Manikganj, Meherpur, Moulvibazar, Munshiganj, Mymensingh, Naogaon, Narail, Narayanganj, Narsingdi, Natore, Netrokona, Nilphamari, Noakhali, Pabna, Panchagarh, Patuakhali, Pirojpur, Rajbari, Rajshahi, Rangamati, Rangpur, Satkhira, Shariatpur, Sherpur, Sirajganj, Sunamganj, Sylhet, Tangail, Thakurgaon

## Deliverables
- Updated district_data.csv, division_data.csv (yield filled, names normalized)
- `fix_yield_report.txt` — summary: how many yield cells filled, how many names normalized, any remaining blanks with reason, any genuinely-missing district rows found
- Update README_extraction.md (note derived yield for non-wheat crops)

## Constraints (unchanged)
- Work only in /home/admin/agri-dataset/
- Nothing public, no uploads
- Do not touch other files/machines
- Do not invent numbers; if a value can't be computed, leave blank and explain
- UTF-8, plain decimals
