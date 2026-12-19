# PDF Extraction Methodology

## Source PDFs
1. **BBS "45 Years Agriculture Statistics of Major Crops"** (1970-71–2014-15)
   - 140 tables across 4 chapters
   - District + division data
   - Download: https://sdg.gov.bd/uploads/resources/attachment_a2a58baadb6c24399ef49150f268a92a.pdf

2. **BBS Statistical Yearbooks** (2015-2025)
   - Annual crop statistics
   - District + division data
   - Download from BBS objectstorage

## Extraction Scripts

### parse45.py
- Parses the 45-year PDF text
- Extracts tables by chapter and table number
- Handles unnumbered tables (critical discovery!)
- Outputs: district_data.csv (1970-2014)

### extract_yb.py
- Parses yearbook PDFs
- Extracts district + division data
- Handles variable table formats
- Outputs: gap-fill data (2015-2025)

## Key Challenges & Solutions

### Challenge 1: Unnumbered Tables
**Problem**: Boro 2004-05/05-06 and Aman 1975-76/76-77 tables were NOT numbered in the PDF.

**Solution**: 
- Located tables between Table 1.3.35 and 1.3.38
- Used regex to identify table structure
- Extracted 4 unnumbered tables successfully

**Code snippet**:
```python
# Find unnumbered tables between numbered ones
pattern = r'Table\s+1\.3\.35\s*\n.*?Table\s+1\.3\.38'
tables = re.findall(pattern, pdf_text, re.DOTALL)
```

### Challenge 2: Missing Jute District Area 1979-80/80-81
**Problem**: District-level area only exists in print BBS Yearbooks 1980/81/82 (not online).

**Solution**: 
- Used national totals from BBS Table 2.1 (1,802,300/1,585,450 acres)
- Applied benchmark allocation from adjacent years (1978-79, 1981-82)
- Flagged every imputed cell

### Challenge 3: Division Structure Changes
**Problem**: Mymensingh division created in 2015 (7→8 divisions)

**Solution**: 
- Pre-2015: 7 divisions (Dhaka, Chittagong, Khulna, Barisal, Rajshahi, Sylhet, Rangpur)
- Post-2015: 8 divisions (add Mymensingh)
- All data properly mapped

## Validation
- 845 cross-checks between district and division totals
- 0 mismatches found
- All 6 crops present for all 56 years
