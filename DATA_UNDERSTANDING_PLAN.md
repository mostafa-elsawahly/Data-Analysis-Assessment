# Data Understanding Phase - Implementation Plan (Updated)

## Project Overview
This plan covers comprehensive data understanding for three federal workforce datasets from **January 2022 through August 2026**:

- **Employment**: ~123M rows, 67 columns, 56 monthly files (3.5 GB)
- **Accessions**: ~1.17M rows, 71 columns, 56 monthly files (40 MB)
- **Separations**: ~1.24M rows, 72 columns, 56 monthly files (47 MB)

**Total: ~125.5M rows across 168 Parquet files**

---

## Verified Dataset Inventory

### Time Coverage (GitHub Repository: `mostafa-elsawahly/Data-Analysis-Assessment`)

| Dataset | 2022 | 2023 | 2024 | 2025 | 2026 | Total |
|---------|------|------|------|------|------|-------|
| Employment | 12 | 12 | 12 | 12 | 8 | **56** |
| Accessions | 12 | 12 | 12 | 12 | 8 | **56** |
| Separations | 12 | 12 | 12 | 12 | 8 | **56** |
| **Total** | **36** | **36** | **36** | **36** | **24** | **168** |

### File Version Notes
- **2022-2024**: Mostly version `_4` (some `_5` in 2024 Employment)
- **2025**: Mixed `_4` and `_5` versions
- **2026**: Versions `_1`, `_2`, `_3`, `_4` (incomplete year, only Jan-Aug)

### Schema Consistency ✅
- **All 168 files profiled** in `reports/profiling/all_datasets_profiling.csv`
- **Zero schema differences** across months (`schema_differences.csv` is empty)
- **All columns present in all 56 files** per dataset
- **No data type changes** over time

---

## Column Inventory

### Common Columns (66) - Present in all 3 datasets
```
age_bracket, agency, agency_code, agency_subelement, agency_subelement_code,
annualized_adjusted_basic_pay, appointment_type, appointment_type_code,
bargaining_unit, bargaining_unit_code, bargaining_unit_status,
cfo_act_agency_indicator, consolidated_statistical_area, consolidated_statistical_area_code,
core_based_statistical_area, core_based_statistical_area_code,
count, data_month, data_year, department, department_code,
duty_station_city, duty_station_code, duty_station_country, duty_station_country_code,
duty_station_county, duty_station_county_code, duty_station_state, duty_station_state_abbreviation,
duty_station_state_country_territory_code, education_level, education_level_bracket, education_level_code,
flsa_category, flsa_category_code, grade, length_of_service_years,
locality_pay_area, locality_pay_area_code, nsftp_indicator,
occupational_category, occupational_category_code, occupational_group, occupational_group_code,
occupational_series, occupational_series_code, pay_basis, pay_basis_code,
pay_plan, pay_plan_code, personnel_office_identifier_code,
position_occupied, position_occupied_code, service_computation_date_leave,
source_file, stem_occupation, stem_occupation_type,
step_or_rate_type, step_or_rate_type_code, supervisory_status, supervisory_status_code,
tenure, tenure_code, veteran_indicator, work_schedule, work_schedule_code
```

### Dataset-Specific Columns
| Dataset | Unique Columns |
|---------|----------------|
| **Employment** | `snapshot_yyyymm` |
| **Accessions** | `accession_category`, `accession_category_code` |
| **Separations** | `separation_category`, `separation_category_code`, `drp_indicator` |
| **Accessions & Separations** | `appointment_not_to_exceed_date`, `pathways_group`, `personnel_action_effective_date_yyyymm` |

---

## Current State Assessment

### ✅ Already Completed
1. **Schema inventory** (`01_data_inventory.py`, `02_schema_understanding.py`) - All 168 files cataloged
2. **File-level metadata** - Row counts, file sizes, column counts per file (`file_inventory.csv`)
3. **Column-level summary** - Data types, presence across files (`columns_by_dataset.csv`)
4. **Schema consistency check** - No structural differences found
5. **Complete per-file profiling** - All 168 files profiled (`all_datasets_profiling.csv` - 11,760 rows)

### ❌ Gaps to Address
1. **No cross-month aggregation** - Profiling is per-file, need aggregated statistics
2. **No temporal trend analysis** - Monthly trends, seasonality, structural breaks
3. **No cross-dataset relationship analysis** - Employment ↔ Accessions ↔ Separations reconciliation
4. **No business context documentation** - Column meanings from OPM references
5. **No categorical distribution deep-dives** - Value distributions, top/bottom values, changes over time
6. **No numeric column statistical analysis** - Salary, tenure distributions, outliers
7. **No data quality scoring** - Invalid values, referential integrity, consistency checks
8. **No comprehensive data dictionary** - Business glossary with official definitions

---

## Implementation Plan (8 Phases)

### Phase 1: Cross-Month Aggregated Profiling (Priority: HIGH)

**Objective**: Aggregate per-file profiling into cross-month statistics per column per dataset

**Input**: `reports/profiling/all_datasets_profiling.csv` (already complete)

**Approach**: 
- Use existing profiling data - no new full scans needed
- Compute aggregates: mean, min, max, std of null_pct, distinct_count, row_count per column
- Identify columns with changing data quality over time

**Outputs**:
- `reports/profiling/aggregated/{dataset}_column_summary.csv` - Aggregated stats per column
- `reports/profiling/aggregated/{dataset}_monthly_trends.csv` - Monthly null_pct, row_count, distinct trends
- `reports/profiling/aggregated/combined_column_comparison.csv` - Cross-dataset column comparison

**Key Metrics per Column**:
- Null percentage: mean, min, max, std, trend (increasing/decreasing)
- Distinct count: mean, min, max, trend
- Row count: monthly series, total, growth rate
- Data quality flags: columns with >5% null variance, >10% distinct variance

---

### Phase 2: Comprehensive Data Dictionary (Priority: HIGH)

**Objective**: Document every column with official OPM definitions, valid values, business rules

**Sources** (in priority order):
1. **OPM Guide to Federal Workforce Data** (official)
2. **OPM Data Dictionary** / Enterprise Human Resources Integration (EHRI) specs
3. **Column name patterns** (code/description pairs, standard abbreviations)
4. **Observed value distributions** (inferred - clearly labeled)

**Structure per Column**:
| Field | Description | Source |
|-------|-------------|--------|
| `column_name` | Technical name | Data |
| `business_name` | Human-readable name | OPM/Inferred |
| `dataset(s)` | Which dataset(s) | Data |
| `data_type` | DuckDB/SQL type | Data |
| `description` | Official business definition | OPM/Inferred* |
| `valid_values` | Enum values, ranges, formats | OPM/Observed |
| `null_percentage` | Aggregated across all months | Phase 1 |
| `key_relationships` | Foreign keys, join columns | Analysis |
| `code_description_pair` | If column has *_code counterpart | Pattern |
| `business_rules` | Known constraints (e.g., grade 01-15) | OPM/Inferred* |
| `data_quality_notes` | Observed issues | Phase 1/7 |
| `definition_source` | "OPM", "Inferred", "Pattern" | Tracking |

**Output**: `reports/data_dictionary/comprehensive_data_dictionary.csv`

---

### Phase 3: Categorical Distribution Analysis (Priority: HIGH)

**Objective**: Deep-dive into categorical columns - value distributions, top/bottom values, changes over time

**Target Columns** (high-value categoricals):
| Category | Columns |
|----------|---------|
| **Organization** | agency, agency_code, agency_subelement, agency_subelement_code, department, department_code |
| **Occupation** | occupational_series, occupational_series_code, occupational_group, occupational_group_code, occupational_category, occupational_category_code |
| **Compensation** | grade, pay_plan, pay_plan_code, step_or_rate_type, step_or_rate_type_code, pay_basis, pay_basis_code |
| **Location** | duty_station_state, duty_station_state_abbreviation, duty_station_city, duty_station_county, duty_station_county_code, core_based_statistical_area, core_based_statistical_area_code, consolidated_statistical_area, consolidated_statistical_area_code |
| **Employment Type** | appointment_type, appointment_type_code, tenure, tenure_code, work_schedule, work_schedule_code, position_occupied, position_occupied_code, supervisory_status, supervisory_status_code, flsa_category, flsa_category_code |
| **Demographics** | age_bracket, education_level, education_level_bracket, education_level_code, veteran_indicator |
| **Dataset-Specific** | accession_category/accession_category_code, separation_category/separation_category_code, drp_indicator, pathways_group |

**Approach**:
- Use DuckDB for exact counts on Accessions/Separations (small)
- Use `APPROX_COUNT_DISTINCT` + `APPROX_QUANTILE` for Employment (123M rows)
- Sample-based exact counts for top-N values in Employment

**Outputs**:
- `reports/profiling/categorical/{dataset}_{column}_distribution.csv` - Value counts, percentages
- `reports/profiling/categorical/{dataset}_{column}_monthly_trends.csv` - Top values over time
- `reports/profiling/categorical/summary.md` - Cross-column summary

---

### Phase 4: Numeric Column Deep Analysis (Priority: MEDIUM)

**Objective**: Statistical analysis of numeric columns

**Target Columns**:
1. `annualized_adjusted_basic_pay` - Salary (high missingness ~48%)
2. `length_of_service_years` - Tenure
3. `count` - Weighting factor

**Analyses**:
- Distribution stats (min, max, median, quartiles, mean, std, skewness)
- Outlier detection (IQR method, z-score > 3)
- Missingness patterns by agency/occupation/location/grade
- Temporal trends (inflation adjustment, policy changes)
- Grade/step vs pay consistency

**Approach**:
- DuckDB `APPROX_QUANTILE` for Employment
- Exact for Accessions/Separations

**Outputs**:
- `reports/profiling/numeric/{dataset}_{column}_stats.csv`
- `reports/profiling/numeric/{dataset}_{column}_outliers.csv`
- `reports/profiling/numeric/{dataset}_{column}_by_dimension.csv` (e.g., by agency, grade)

---

### Phase 5: Temporal & Trend Analysis (Priority: HIGH)

**Objective**: Understand monthly patterns, seasonality, structural breaks

**Analyses**:
1. **Row count trends** - Monthly workforce size, hiring/firing cycles, fiscal year patterns (Oct-Sep)
2. **Missingness trends** - Data quality over time per column
3. **Key metric trends** - Avg pay, avg tenure, accession/separation rates
4. **Seasonality** - Monthly patterns (hiring surges, fiscal year-end)
5. **Structural breaks** - Version changes, schema notes

**Outputs**:
- `reports/temporal/monthly_row_counts.csv` - All datasets, all months
- `reports/temporal/missingness_trends.csv` - Per column per dataset
- `reports/temporal/key_metric_trends.csv` - Avg pay, tenure, rates
- `reports/temporal/seasonality_analysis.md` - Findings

---

### Phase 6: Cross-Dataset Relationship Analysis (Priority: HIGH)

**Objective**: Agency-level reconciliation and workforce flow analysis

**Join Keys** (common across all datasets):
- `agency_code`, `agency_subelement_code`
- `data_year`, `data_month`
- `duty_station_code`, `duty_station_state_code`
- `occupational_series_code`, `occupational_group_code`
- `pay_plan_code`, `grade`

**Analyses**:
1. **Net Change Validation**: 
   - Employment(t) ≈ Employment(t-1) + Accessions(t) - Separations(t)
   - Per agency, per month
2. **Agency-Level Reconciliation**: 
   - Headcount consistency across datasets
   - Identify agencies with discrepancies
3. **Workforce Composition Comparison**: 
   - Demographics (age, education, veteran) across datasets
   - Occupation/grade distribution comparison
4. **Flow Rates**:
   - Accession rate = Accessions / Employment
   - Separation rate = Separations / Employment
   - Net growth rate
5. **Inflow/Outflow Characterization**:
   - Who is entering (accessions demographics) vs leaving (separations demographics) vs staying (employment)

**Constraint**: No employee IDs - only aggregate/agency-level analysis

**Outputs**:
- `reports/relationships/net_change_analysis.csv` - Per agency per month
- `reports/relationships/agency_reconciliation.csv` - Discrepancy scores
- `reports/relationships/demographic_comparison.csv` - Cross-dataset
- `reports/relationships/flow_rates.csv` - Monthly rates
- `reports/relationships/flow_analysis.md` - Narrative findings

---

### Phase 7: Data Quality Assessment & Scoring (Priority: MEDIUM)

**Objective**: Systematic data quality evaluation with scoring

**Dimensions**:
1. **Completeness** - Null percentages (Phase 1)
2. **Consistency** - Cross-column validation (code/description pairs match)
3. **Validity** - Values in expected ranges/enums (Phase 3/4)
4. **Accuracy** - Cross-dataset reconciliation (Phase 6)
5. **Timeliness** - Reporting lag, version currency

**Validation Rules to Check**:
- Code/description pairs consistent (e.g., `agency` ↔ `agency_code`)
- Grade format (01-15, SES, etc.)
- Pay plan valid values (GS, GL, ES, etc.)
- Date fields reasonable (service_computation_date_leave not future)
- Salary ranges by grade/step
- State/county codes valid FIPS

**Outputs**:
- `reports/quality/data_quality_scorecard.csv` - Per column per dataset (0-100 score)
- `reports/quality/validation_rules.md` - Documented rules with results
- `reports/quality/issue_catalog.csv` - Specific issues with severity

---

### Phase 8: Documentation & Reporting (Priority: HIGH)

**Objective**: Professional deliverables for stakeholders

**Deliverables**:
1. **Executive Summary** - `reports/DATA_UNDERSTANDING_EXECUTIVE_SUMMARY.md`
2. **Technical Data Dictionary** - `reports/data_dictionary/comprehensive_data_dictionary.csv`
3. **Profiling Report** - `reports/PROFILING_REPORT.md`
4. **Data Quality Report** - `reports/DATA_QUALITY_REPORT.md`
5. **Relationship Analysis** - `reports/RELATIONSHIP_ANALYSIS.md`
6. **HTML Dashboard** - `reports/html/index.html` (interactive exploration)
7. **Jupyter Notebook** - `notebooks/01_data_understanding.ipynb`

**HTML Dashboard Components**:
- Dataset overview cards
- Monthly trend charts (Plotly)
- Null percentage heatmaps
- Categorical distribution treemaps
- Cross-dataset comparison tables
- Data quality scorecards

---

## Technical Implementation Strategy

### Efficiency Principles
1. **Reuse existing profiling** - `all_datasets_profiling.csv` has all 168 files
2. **Single-pass aggregation** - Compute multiple metrics in one DuckDB query
3. **Partitioned reads** - DuckDB glob: `datasets/2022/Employment/*.parquet`
4. **Column pruning** - Only SELECT needed columns
5. **Approximate algorithms** - `APPROX_COUNT_DISTINCT`, `APPROX_QUANTILE` for Employment
6. **Exact for small datasets** - Accessions/Separations fit in memory
7. **Parallel by dataset** - Independent processing

### DuckDB Query Patterns
```sql
-- Read all monthly files for a dataset at once
FROM read_parquet('https://raw.githubusercontent.com/mostafa-elsawahly/Data-Analysis-Assessment/main/datasets/2022/Employment/*.parquet')

-- Add source file tracking
SELECT *, filename() as source_file FROM ...

-- Efficient aggregation with multiple metrics
SELECT 
    dataset, data_year, data_month, column_name,
    COUNT(*) as n,
    SUM(CASE WHEN col IS NULL THEN 1 ELSE 0 END) as nulls,
    APPROX_COUNT_DISTINCT(col) as distinct_est,
    APPROX_QUANTILE(col, 0.5) as median
FROM ...
GROUP BY dataset, data_year, data_month, column_name
```

### File Organization
```
reports/
├── profiling/
│   ├── aggregated/
│   ├── categorical/
│   └── numeric/
├── temporal/
├── relationships/
├── quality/
├── data_dictionary/
├── html/
│   ├── index.html
│   ├── assets/
│   └── data/
├── DATA_UNDERSTANDING_EXECUTIVE_SUMMARY.md
├── PROFILING_REPORT.md
├── DATA_QUALITY_REPORT.md
└── RELATIONSHIP_ANALYSIS.md

notebooks/
└── 01_data_understanding.ipynb

scripts/
└── understanding/
    ├── 01_monthly_aggregation.py
    ├── 02_data_dictionary.py
    ├── 03_categorical_analysis.py
    ├── 04_numeric_analysis.py
    ├── 05_temporal_analysis.py
    ├── 06_cross_dataset_analysis.py
    ├── 07_quality_assessment.py
    └── 08_generate_reports.py
```

---

## Execution Order & Dependencies

```
Phase 1 (Monthly Aggregation) ← Uses existing all_datasets_profiling.csv
    │
    ├──→ Phase 2 (Data Dictionary) ← Uses Phase 1 aggregates + OPM refs
    │
    ├──→ Phase 3 (Categorical) ← Uses DuckDB on raw files
    │
    ├──→ Phase 4 (Numeric) ← Uses DuckDB on raw files
    │
    ├──→ Phase 5 (Temporal) ← Uses Phase 1 + raw file scans
    │
    └──→ Phase 6 (Cross-Dataset) ← Uses Phases 1, 2, 3, 5
           │
           └──→ Phase 7 (Quality) ← Uses all prior phases
                  │
                  └──→ Phase 8 (Reports) ← Final synthesis
```

---

## Computational Requirements

| Phase | Data Scanned | Est. Time | Resources |
|-------|-------------|-----------|-----------|
| 1. Aggregation | None (uses CSV) | < 1 min | Low |
| 2. Data Dictionary | None | 2-3 hrs | Manual research |
| 3. Categorical | Full (all 168 files) | 30-60 min | Medium (DuckDB) |
| 4. Numeric | Full (all 168 files) | 20-30 min | Medium |
| 5. Temporal | Full (all 168 files) | 15-20 min | Medium |
| 6. Cross-Dataset | Full (all 168 files) | 30-45 min | High (joins) |
| 7. Quality | Aggregated data | 10-15 min | Low |
| 8. Reports | Generated files | 30-60 min | Low |

**Total**: ~2-3 hours compute + research time

---

## Questions for Final Approval

1. **OPM References**: Do you have access to OPM Guide to Federal Workforce Data / EHRI specs, or should I use publicly available documentation?

2. **HTML Dashboard**: Simple static HTML with Plotly charts, or a more interactive dashboard (requires additional dependencies)?

3. **Approximation Threshold**: For Employment categorical distributions, use `APPROX_COUNT_DISTINCT` + sampling for top-N, or full exact counts (slower)?

4. **Version Handling**: Note file version differences (_1, _2, _3, _4, _5) in data dictionary, or treat as implementation detail?

5. **Fiscal Year Alignment**: Analyze on calendar year (Jan-Dec) or federal fiscal year (Oct-Sep)?

6. **Priority Adjustment**: Any phases to accelerate/defer based on downstream needs?

---

## Next Steps

Upon approval, I will:
1. Create `scripts/understanding/` directory structure
2. Implement Phase 1 (Monthly Aggregation) - fast, uses existing data
3. Build incrementally with validation at each phase
4. Generate comprehensive deliverables

**Ready to proceed when you approve the final execution plan.**