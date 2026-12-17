# SOURCES & DATA PROVENANCE

Every value in `district_data.csv` and `division_data.csv` traces to an official BBS publication. This file documents the mapping.

## Source list (all official BBS / Government of Bangladesh)

| ID | Publication | Edition / Date | Years covered (district+division tables) | File on VPS |
|----|-------------|----------------|------------------------------------------|-------------|
| S1 | **45 Years Agriculture Statistics of Major Crops (Aus, Amon, Boro, Jute, Potato & Wheat)** | BBS, Jan 2018 | **1969-70 – 2014-15** | `sdg_doc.txt` |
| S2 | Yearbook of Agricultural Statistics-2016 | 28th series, May 2017 | **2014-15 – 2015-16** | `ybas2016.txt` |
| S3 | Yearbook of Agricultural Statistics-2018 | 30th series, May 2019 | **2016-17 – 2017-18** | `ybas2018.txt` |
| S4 | Yearbook of Agricultural Statistics-2020 | 32nd series, May 2021 | **2018-19 – 2019-20** | `ybas2020.txt` |
| S5 | Yearbook of Agricultural Statistics-2022 | 34th series, May 2023 | **2020-21 – 2021-22** | `ybas2022.txt` |
| S6 | Yearbook of Agricultural Statistics-2024 | 36th series, June 2025 | **2022-23 – 2023-24** | `ybas2024.txt` |
| S7 | Bangladesh Statistical Yearbook 2025 | 45th ed., June 2026 | 2024-25 (wheat table 4.34 only; rest national-level) | `yearbook_new.txt` |

## Coverage map (year → primary source for district/division crop tables)
- 1969-70 – 2014-15 → S1 (45-year volume)
- 2014-15 (also in S2, deduped)
- 2015-16 → S2
- 2016-17 – 2017-18 → S3
- 2018-19 – 2019-20 → S4
- 2020-21 – 2021-22 → S5
- 2022-23 – 2023-24 → S6
- 2024-25 → S7 (wheat only; other crops national-level in this source)

## Known source gaps (documented, NOT extraction errors)
These years/tables genuinely do not appear in any of the official BBS sources collected so far:
- **Aman rice 1975-76, 1976-77** — table absent from S1
- **Boro rice 2004-05, 2005-06** — table absent from S1
- **Jute 1979-80, 1980-81** — table absent from S1
- **Potato 2013-14** — table absent from S1
- Minor-crop tables in the yearbooks are national only; not included.

## Official source URLs
- S1: https://sdg.gov.bd/uploads/resources/attachment_a2a58baadb6c24399ef49150f268a92a.pdf
- S2: https://objectstorage.ap-dcc-gazipur-1.oraclecloud15.com/n/axvjbnqprylg/b/V2Ministry/o/office-bbs-pathorghata-barguna/2024/12/dd75d2d5a80b4d00ae4bc021736b042c.pdf
- S3: https://objectstorage.ap-dcc-gazipur-1.oraclecloud15.com/n/axvjbnqprylg/b/V2Ministry/o/office-bbs/2024/12/14091496465c4fc49d5adc56c459f057.pdf
- S4: https://objectstorage.ap-dcc-gazipur-1.oraclecloud15.com/n/axvjbnqprylg/b/V2Ministry/o/office-bbs/2024/12/4b0a4874dbbf461eb7aebb0a64348c1f.pdf
- S5: https://objectstorage.ap-dcc-gazipur-1.oraclecloud15.com/n/axvjbnqprylg/b/V2Ministry/o/office-bbs/2024/12/85216bc379fa443e837ffac3052a45dc.pdf
- S6: https://objectstorage.ap-dcc-gazipur-1.oraclecloud15.com/n/axvjbnqprylg/b/V2Ministry/o/office-bbs/2024/12/58f325576f9a47cc91e7d227e336e40f.pdf
- S7: https://objectstorage.ap-dcc-gazipur-1.oraclecloud15.com/n/axvjbnqprylg/b/V2Ministry/o/office-bbs/2026/7/49661c30-24aa-4c70-b22f-c5600836eacc.pdf
- BBS Yearbook listing page: https://bbs.gov.bd/site/page/3e838eb6-30a2-4709-be85-40484b0c16c6/Yearbook-of-Agricultural-Statistics

## Units
- Area: acres (except yearbook tables that report hectares for some crops — the extractor converts/normalizes to acres; verify per-crop in README_extraction.md)
- Production: metric tons for rice/potato/wheat; bales for jute
- Yield: t/ha or maunds/acre as printed (wheat only, in `yield_per_acre` column)
