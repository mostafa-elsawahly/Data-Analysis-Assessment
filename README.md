# OPM Federal Workforce Data Analysis — Phases 1–6

**Complete end-to-end analysis of U.S. Office of Personnel Management (OPM) federal workforce data spanning January 2022 – August 2026.**

---

## 1. Project Overview

This project performs comprehensive data profiling, quality assessment, and cleaning of three OPM federal workforce datasets:

| Dataset | Description | Records (Raw) | Period |
|---------|-------------|---------------|--------|
| **Employment** | Monthly snapshot of all federal civilian employees | 123,078,484 | Jan 2022 – Aug 2026 |
| **Accessions** | New hires and rehires (accession actions) | 1,167,556 | Jan 2022 – Aug 2026 |
| **Separations** | Separations from federal service | 1,240,407 | Jan 2022 – Aug 2026 |

**Total**: 125,486,447 records across 168 monthly Parquet files (56 months × 3 datasets).

---

## 2. Objectives and Business Context

- **Understand** the structure, quality, and evolution of OPM workforce data
- **Profile** every column across all monthly files (schema, types, completeness, distributions)
- **Assess** data quality issues (duplicates, missingness, anomalies, schema drift)
- **Clean** data with full traceability — no raw data modification, original values preserved
- **Prepare** cleaned, analysis-ready datasets for downstream warehouse (Phase 7)

Business questions addressed:
- How has the federal workforce composition changed 2022–2026?
- What are the hiring (Accessions) and departure (Separations) patterns?
- Are there data quality issues affecting workforce analytics?
- Can we build a reliable longitudinal dataset for reporting?

---

## 3. Data Source

**Source**: U.S. Office of Personnel Management (OPM) — Federal Workforce Data  
**Access**: Provided assessment package (monthly files in CSV/ZIP, converted to Parquet in Phase 3)  
**Licensing**: U.S. Government work — public domain  
**Details**: See [DATA_SOURCE.md](DATA_SOURCE.md) for acquisition methods, dictionary, and versioning.

---

## 4. Dataset Overview and Date Coverage

| Dataset | Months | Raw Files | Columns | Key Metrics |
|---------|--------|-----------|---------|-------------|
| Employment | 56 | 56 (v1–v5) | 67 | ~2.1M rows/month |
| Accessions | 56 | 56 (v1–v5) | 71 | ~18K–45K rows/month |
| Separations | 56 | 56 (v1–v5) | 72 | ~12K–37K rows/month |

**Date range**: January 2022 (202201) through August 2026 (202608)  
**Frequency**: Monthly snapshots  
**Versioning**: Multiple versions per month; authoritative version selected per dataset/month (Phase 1)

---

## 5. Phases 1–6 Workflow

```
Phase 1: Data Inventory & Profiling
  ├── File discovery & version audit (168 files)
  ├── Column inventory per dataset (67–72 cols)
  ├── Authoritative version selection
  └── Phase 1 Aggregation Report

Phase 2: Schema Understanding
  ├── Cross-month schema consistency check
  ├── Data type mapping (VARCHAR, DOUBLE, BIGINT, TIMESTAMP)
  └── Schema differences cataloged

Phase 3: Data Conversion
  ├── CSV/ZIP → Parquet conversion
  ├── Cache: cache/phase3_parquet/ (168 files)
  └── Memory-efficient DuckDB processing

Phase 4: Exploratory Analysis
  ├── Categorical profiling (all 67–72 columns)
  ├── Numerical profiling (pay, service years, count)
  ├── Missingness analysis (monthly, cross-dataset)
  └── Temporal trend analysis

Phase 5: Data Quality Assessment
  ├── 270 issues identified across 7 categories
  ├── Issue register: duplicates, schema, domain, missingness, temporal, numerical, cross-dataset
  └── Quality dimensions scored (Completeness 84–86%, Validity 95–100%, Consistency 60%, Uniqueness 50%)

Phase 6: Data Cleaning Pipeline
  ├── 20 cleaning rules (13 Automatic, 4 Requires Review, 3 Deduplication)
  ├── Processed 168 files → 121,316,236 cleaned rows (3.32% removed)
  ├── All validations PASS (4,200 checks)
  └── Output: data/cleaned/{dataset}/{YYYYMM}/
```

---

## 6. Data Understanding and Profiling

### 6.1 Column Inventory
- **Employment**: 67 columns (demographics, pay, location, occupation, tenure)
- **Accessions**: 71 columns (+ accession_category, appointment_not_to_exceed_date, pathways_group)
- **Separations**: 72 columns (+ separation_category, drp_indicator, appointment_not_to_exceed_date)

### 6.2 Key Numerical Columns
| Column | Employment | Accessions | Separations |
|--------|------------|------------|-------------|
| `annualized_adjusted_basic_pay` | BIGINT → DOUBLE | DOUBLE | BIGINT → DOUBLE |
| `length_of_service_years` | DOUBLE (0–77) | DOUBLE (-10–50) | DOUBLE (0–1827) |
| `count` | BIGINT (1 per row) | BIGINT (1 per row) | BIGINT (1 per row) |

### 6.3 Categorical Columns (35 code columns)
All code columns stored as `VARCHAR` — leading zeros and semantic meaning preserved (CLN-006).  
Examples: `agency_code`, `occupational_series_code`, `duty_station_state_country_territory_code`, `grade`, `pay_plan_code`.

---

## 7. Categorical Analysis

**Reports**: `reports/categorical_analysis/`

Key findings:
- **35 code columns** with stable code/description mappings across 56 months
- **Cross-dataset comparison**: 49 columns common across all 3 datasets
- **Temporal stability**: Most categorical distributions stable; some MoM shifts flagged (CLN-008, 009, 010)
- **High-cardinality columns**: `occupational_series` (400+ values), `agency_subelement` (200+ values)

**Output files**:
- `categorical_profiling.csv` — distinct counts, top values per column/month
- `code_description_pair_analysis.csv` — code/description mapping consistency
- `cross_dataset_category_comparison.csv` — dataset alignment
- `temporal_category_changes.csv` — MoM distribution shifts
- `CATEGORICAL_ANALYSIS.md` — narrative report

---

## 8. Numerical Analysis

**Reports**: `reports/numerical_analysis/`

Key findings:

| Metric | Employment | Accessions | Separations |
|--------|------------|------------|-------------|
| **Pay range** | $0 – $480,654 | $0 – $289,000 | $0 – $480,000 |
| **Service years range** | 0 – 77.4 | -10.0 – 50.0 | 0 – 1,826.7 |
| **Pay zeros** | ~0% | 4.6% | ~0% |
| **Service years zeros** | 0.4% | 71.8% | 0.2% |
| **Skewness (pay)** | 1.2 | 1.8 | 1.5 |
| **Skewness (LOS)** | 0.95 | 8.91 | 4.40 |

**Anomalies detected**:
- Accessions: 7 records with negative `length_of_service_years` (CLN-001)
- Separations: Extreme `length_of_service_years` max 1,826.7 years (CLN-018 flag)
- Temporal MoM shifts in pay/count means (CLN-008, 009, 010)

**Output files**:
- `numerical_profiling.csv` — min/max/mean/std/quantiles per column/month
- `numerical_distribution_analysis.csv` — skewness, kurtosis, IQR
- `numerical_outliers.csv` — IQR-based outliers
- `monthly_numerical_trends.csv` — MoM trend analysis
- `cross_dataset_numerical_comparison.csv` — dataset comparisons
- `NUMERICAL_ANALYSIS.md` — narrative report

---

## 9. Data Quality Assessment

**Reports**: `reports/data_quality/`

### 9.1 Issue Register (270 Total Issues)

| Category | Count | Action Taken |
|----------|-------|--------------|
| Duplicate Records | 168 | Deduped per monthly file (CLN-003/004/005) |
| Schema/Data Type | 36 | Pay dtype standardized to DOUBLE (CLN-002) |
| Domain Violation | 1 | Negative service years → NULL (CLN-001) |
| Missingness | 8 | Indicators added (CLN-011/012/013) |
| Temporal Anomaly | 49 | Flags added (CLN-008/009/010) |
| Numerical Anomaly | 6 | Extreme flags added (CLN-018) |
| Cross-Dataset Consistency | 2 | Documented (CLN-020) |

### 9.2 Quality Dimensions (Phase 5)

| Dimension | Employment | Accessions | Separations |
|-----------|------------|------------|-------------|
| **Completeness** | 85.1% | 84.5% | 83.3% |
| **Validity** | 100% | 95.2% | 98.7% |
| **Consistency** | 60% | 60% | 60% |
| **Uniqueness** | 50% | 50% | 50% |
| **Timeliness** | 75% | 75% | 75% |
| **Accuracy** | N/A | N/A | N/A |

**Output files**:
- `data_quality_issue_register.csv` — all 270 issues with severity
- `duplicate_assessment.csv` — exact-row duplicate counts per month
- `missingness_assessment.csv` — null rates per column
- `schema_quality_assessment.csv` — cross-month schema drift
- `temporal_quality_assessment.csv` — MoM anomaly detection
- `numerical_quality_assessment.csv` — range/domain violations
- `cross_dataset_quality_assessment.csv` — dataset alignment
- `DATA_QUALITY_ASSESSMENT.md` — narrative report

---

## 10. Cleaning Methodology and Rules

**Reports**: `reports/cleaning/`

### 10.1 Rule Registry (20 Rules)

| Rule | Type | Action |
|------|------|--------|
| CLN-001 | Automatic | Negative `length_of_service_years` → NULL; preserve in `_raw` |
| CLN-002 | Automatic | Cast `annualized_adjusted_basic_pay` to DOUBLE (all datasets) |
| CLN-003/004/005 | Automatic | Exact-row deduplication per monthly file |
| CLN-006 | Automatic (meta) | Code columns remain VARCHAR; add metadata |
| CLN-007 | Documentation | Zero-inflated LOS documented (71.8% zeros in Accessions) |
| CLN-008 | **Requires Review** | `pay_temporal_flag` for 4 anomalous Accessions months |
| CLN-009 | **Requires Review** | `los_temporal_flag` for 9 anomalous Accessions months |
| CLN-010 | **Requires Review** | `count_temporal_flag` for 3 anomalous Separations months |
| CLN-011 | Automatic | `appt_not_to_exceed_missing` indicator (Accessions) |
| CLN-012 | Automatic | `pathways_group_missing` indicator (Accessions) |
| CLN-013 | Automatic | 13 geographic `_missing` indicators (all datasets) |
| CLN-014 | Automatic | `pay_zero_indicator` (all datasets) |
| CLN-015 | Automatic | Schema consistency enforcement |
| CLN-016 | Automatic | Traceability: `source_file`, `source_month`, `source_version` |
| CLN-017 | Documentation | Accessions LOS skewness documented |
| CLN-018 | **Requires Review** | `los_extreme_flag` for Separations LOS > 50 years |
| CLN-019 | Documentation | Employment LOS skewness documented |
| CLN-020 | Documentation | Cross-dataset population differences documented |

### 10.2 Cleaning Results

| Dataset | Pre-Cleaning | Post-Cleaning | Removed | % Removed | Validation |
|---------|-------------|---------------|---------|-----------|------------|
| Employment | 123,078,484 | 119,026,386 | 4,052,098 | 3.29% | PASS |
| Accessions | 1,167,556 | 1,063,537 | 104,019 | 8.91% | PASS |
| Separations | 1,240,407 | 1,226,313 | 14,094 | 1.14% | PASS |
| **Total** | **125,486,447** | **121,316,236** | **4,170,211** | **3.32%** | **PASS** |

**All 4,200 validation checks PASSED (0 failures)**

### 10.3 Guiding Principles
- ✅ Raw Parquet files **untouched**
- ✅ No record deletion without justification (only exact duplicates)
- ✅ No arbitrary imputation
- ✅ Original values preserved in `_raw` columns
- ✅ Full traceability on every record
- ✅ Memory-efficient streaming (one monthly file at a time, DuckDB 4GB limit)

**Output files**:
- `cleaning_rules.csv` — 20-rule registry with justification
- `CLEANING_STRATEGY.md` — full methodology document
- `cleaning_summary.csv` — per-month record counts
- `cleaning_validation.csv` — per-rule validation details
- `validation_results.json` — PASS/FAIL status
- `CLEANING_REPORT.md` — narrative summary

---

## 11. Technologies and Tools

| Category | Tools |
|----------|-------|
| **Data Engine** | DuckDB 2.0 (in-process analytical SQL, 4GB memory limit, single-threaded) |
| **Language** | Python 3.11+ |
| **Core Libraries** | pandas 3.1, numpy 2.5, pyarrow 26.0 |
| **Notebooks** | JupyterLab 4.6, ipykernel 7.4 |
| **Visualization** | plotly 7.2 |
| **Version Control** | Git, GitHub |
| **Dependencies** | See [requirements.txt](requirements.txt) |

---

## 12. Project Structure

```
E:\step one\
├── .gitignore                 # Excludes data/, cache/, venv/, logs/, *.parquet, *.zip
├── requirements.txt           # Python dependencies
├── DATA_SOURCE.md             # Data source documentation
├── README.md                  # This file
├── DATA_UNDERSTANDING_PLAN.md # Phase 1-4 analysis plan
├── LICENSE                    # MIT License
├── 
├── scripts/
│   ├── cleaning/              # Phase 6 cleaning pipeline
│   │   ├── run_pipeline.py    # Main orchestration (168 files)
│   │   ├── cleaning_rules.py  # 20 rule implementations
│   │   ├── validation.py      # Pre/post validation
│   │   └── utils.py           # DuckDB, paths, helpers
│   ├── bronze/                # Bronze layer DDL/load procs
│   ├── silver/                # Silver layer DDL/load procs
│   └── gold/                  # Gold layer DDL
│
├── reports/                   # All analysis outputs
│   ├── profiling/             # Phase 1-3 profiling
│   │   └── aggregated/        # Cross-month summaries
│   ├── categorical_analysis/  # Phase 4 categorical
│   ├── numerical_analysis/    # Phase 4 numerical
│   ├── data_quality/          # Phase 5 quality assessment
│   ├── cleaning/              # Phase 6 cleaning reports
│   ├── data_dictionary/       # Comprehensive data dictionary
│   ├── columns_by_dataset.csv # Column inventory (212 rows)
│   ├── dataset_summary.csv    # Monthly row counts
│   └── file_inventory.csv     # 168 file catalog
│
├── data/                      # (gitignored)
│   └── cleaned/               # Cleaned Parquet output (168 files)
│
├── cache/                     # (gitignored)
│   └── phase3_parquet/        # Raw Parquet cache (168 files)
│
├── logs/                      # (gitignored) Pipeline logs
├── cleaned_data/              # (gitignored) Legacy output
├── datasets/                  # (gitignored) Raw input files
│
├── 01_data_inventory.py       # Phase 1: file discovery
├── 02_schema_understanding.py # Phase 2: schema analysis
├── 03_employment_profiling.py # Phase 3: employment profiling
├── 04_monthly_missing_analysis.py # Phase 4: missingness
├── 05_missingness_relationships.ipynb # Phase 4: notebook
├── github_inventory.py        # Utility
├── monthly_missing_analysis.ipynb # Phase 4: notebook
└── test_*.py                  # Test scripts
```

---

## 13. Reproducibility Instructions

### Prerequisites
```bash
# Python 3.11+
pip install -r requirements.txt
```

### Run Full Pipeline (Phases 1–6)
```bash
# Phase 1: Data inventory & profiling
python 01_data_inventory.py
python 02_schema_understanding.py

# Phase 3: Convert to Parquet (if starting from raw CSV/ZIP)
# (Parquet cache already in cache/phase3_parquet/)

# Phase 4: Exploratory analysis
python 03_employment_profiling.py
python 04_monthly_missing_analysis.py
jupyter lab monthly_missing_analysis.ipynb
jupyter lab 05_missingness_relationships.ipynb

# Phase 5: Data quality assessment
# (Run profiling aggregation scripts in scripts/cleaning/profiling.ipynb)

# Phase 6: Cleaning pipeline
cd scripts/cleaning
python run_pipeline.py
```

### Outputs
- Cleaned data: `data/cleaned/{dataset}/{YYYYMM}/{dataset}_{YYYYMM}_{version}_cleaned.parquet`
- Reports: `reports/` (all Phases)
- Validation: `reports/cleaning/validation_results.json` — confirms PASS

### Memory Requirements
- DuckDB configured with `memory_limit='4GB'`, `threads=1`
- Processes one monthly file at a time (streaming)
- Employment files ~2M rows each fit comfortably in 4GB

---

## 14. Limitations and Assumptions

### Known Limitations
1. **No person-level identifier** — cannot track individuals across months/datasets; deduplication is exact-row only
2. **Version selection** — authoritative version per month chosen by highest version number; not validated against OPM release notes
3. **Temporal flags (CLN-008/009/010/018)** — flagged months require domain expert review; flags are metadata only, no value changes
4. **Missingness indicators** — structural missingness (e.g., foreign duty stations) not imputed; indicators provided for downstream filtering
5. **Cross-dataset population differences** — Accessions=new hires, Employment=all, Separations=departing; direct comparison of means not meaningful without context (CLN-020)
6. **Extreme Separations LOS values** — max 1,826.7 years likely data errors or rehires; flagged not corrected (CLN-018)

### Assumptions
- Exact-row duplicates are load artifacts (safe to deduplicate)
- Negative service years in Accessions are data errors (new hires cannot have negative service)
- Pay dtype inconsistency (BIGINT vs DOUBLE) is a schema artifact; DOUBLE preserves cents
- Zero pay values may represent unpaid positions; indicator added for downstream awareness
- OPM reporting changes (e.g., pathways_group 96% missing) are structural, not quality issues

### Deferred to Phase 7 / Domain Review
- Temporal anomaly investigation (CLN-008, 009, 010) — coordinate with OPM reporting calendar
- Extreme Separations LOS values (CLN-018) — verify rehire logic vs data errors
- Zero pay interpretation (CLN-014) — clarify unpaid position codes
- Cross-dataset population alignment for longitudinal analysis

---

## 15. License

MIT License — see [LICENSE](LICENSE)

Copyright (c) 2026 Mostafa Elsawahly, Gaser Naiem, Hana Faisal, Yara Mohamed, Mohamed Hossam

---

## 16. Contact

For questions about this analysis, please refer to the project repository:  
https://github.com/mostafa-elsawahly/Data-Analysis-Assessment