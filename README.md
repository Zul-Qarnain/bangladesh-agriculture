# Bangladesh Agriculture Dataset 1970-2025

## Overview
Complete Bangladesh agriculture statistics at district and division level for 6 major crops (Aus, Aman, Boro rice, Jute, Potato, Wheat), 1970-2025 (56 years).

## How This Dataset Was Created (PDF → CSV)

### 1. PDF Extraction Process
From raw PDFs to structured data:

```
BBS 45-year PDF (140 tables)
    ↓
parse45.py (custom parser)
    ↓
district_data.csv (1970-2014)
    ↓
Yearbook PDFs (2015-2025)
    ↓
extract_yb.py (yearbook parser)
    ↓
gap-fill (2015-2025)
    ↓
final district_data.csv (34,849 rows)
```

### 2. Key Extraction Challenges Solved
- **Unnumbered tables**: Found Boro 2004-05/05-06 and Aman 1975-76/76-77 tables hidden between numbered tables
- **Missing data**: Used benchmark allocation for Jute 1979-80/80-81 district area (national totals from BBS Table 2.1)
- **Division creation**: Mymensingh division created 2015 (7→8 divisions)
- **Data validation**: 845 checks, 0 mismatches

### 3. Scripts & Tools
- `parse45.py`: Extracts 45-year PDF tables
- `extract_yb.py`: Extracts yearbook PDFs
- `run_opencode.sh`: Auto-switcher for model quota
- `validate.py`: Cross-checks district vs division totals

### 4. Data Quality
- **Coverage**: All 6 crops, all 56 years, 64 districts + 8 divisions
- **Validation**: District sums = division sums = national totals (0 mismatch)
- **Missing**: Only Jute district area 1979-80/80-81 (documented, handled with two versions)

### 5. Two Dataset Versions
- **Imputed**: Jute area filled via benchmark allocation (flagged)
- **Missing**: Original blanks (strict provenance)

## Quick Start
```python
import pandas as pd
df = pd.read_csv('district_data_imputed.csv')
# 34,849 rows, 64 districts, 56 years, 6 crops
```

## Reproduction
See `docs/pdf-extraction/` for full extraction methodology and scripts.
