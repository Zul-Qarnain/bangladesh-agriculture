# Dataset Summary

## Files
- `district_data_imputed.csv` — 34,849 rows (district level, imputed)
- `district_data_missing.csv` — 34,849 rows (district level, missing)
- `division_data_imputed.csv` — 8,507 rows (division level, imputed)
- `division_data_missing.csv` — 8,507 rows (division level, missing)

## Structure
- **Years**: 1970-2025 (56 years)
- **Crops**: Aus, Aman, Boro rice, Jute, Potato, Wheat
- **Regions**: 64 districts, 8 divisions, Bangladesh
- **Variables**: area_acres, production, yield_per_acre (for non-wheat)

## Key Statistics
- **Total rows**: 43,356 (district + division)
- **District rows**: 34,849
- **Division rows**: 8,507
- **Imputed cells**: 40 district + 16 division (0.03% of dataset)

## Data Quality
- **Validation**: 845 checks, 0 mismatches
- **Missing data**: Only Jute district area 1979-80/80-81 (documented)
- **Handled with**: Two dataset versions (imputed + missing)

## Reproduction
Full extraction pipeline documented in `docs/pdf-extraction/`
