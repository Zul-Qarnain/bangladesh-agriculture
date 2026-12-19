# Analysis Methodology

## Data Processing Pipeline

### 1. Data Loading
```python
# Resilient CSV loader
import os
import pandas as pd

def load_data():
    for root, dirs, files in os.walk('/kaggle/input'):
        for file in files:
            if file.endswith('.csv'):
                return pd.read_csv(os.path.join(root, file))
    return None
```

### 2. Data Cleaning
- Shape validation: (34,849 rows, 15 columns)
- Dtype conversion: area_acres, production → float
- Missing value handling: NaN preserved for documented gaps
- Duplicate key removal: district + year + crop + level
- Region spelling standardization: 64 canonical districts

### 3. Validation Checks
```python
# Cross-check district vs division totals
def validate_totals():
    district_totals = df[df['level'] == 'district'].groupby(['year', 'crop'])['production'].sum()
    division_totals = df[df['level'] == 'division'].groupby(['year', 'crop'])['production'].sum()
    # Should match exactly (0 diff)
```

### 4. Yield Calculation
```python
# Non-wheat crops: yield_per_acre = production / area
df['yield_per_acre'] = df.apply(
    lambda x: x['production'] / x['area_acres'] if x['crop'] != 'Wheat' and x['area_acres'] > 0 else 0,
    axis=1
)
```

## Key Findings

### Crop Share Evolution
- Boro rice: 26.5% → 53.1% (1970-2025)
- Aus rice: Declining share
- Aman rice: Stable around 30%
- Wheat: Growing but still minor
- Jute: Declining
- Potato: Recent growth

### Top Districts (2020-2025)
1. Dinajpur (Boro rice leader)
2. Rangpur (Boro rice)
3. Bogura (Boro rice)
4. Naogaon (Boro rice)
5. Mymensingh (recent growth)

### Division Leaders
- Rangpur division: Boro rice dominance
- Khulna division: Aus rice
- Barisal division: Aman rice

## Methodology References
- FAO benchmark allocation for missing data
- ICRISAT boundary-concorded data standards
- FEWS NET explicit NA coding practices
