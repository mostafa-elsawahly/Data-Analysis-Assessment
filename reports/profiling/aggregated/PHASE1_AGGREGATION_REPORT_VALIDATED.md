# Phase 1: Cross-Month Aggregated Profiling Report (Validated)

**Generated:** 2026-11-28 01:15:16  
**Validated:** 2026-11-28 (post-audit)  
**Source:** all_datasets_profiling.csv (3 datasets, 168 files)  
**Validation:** All category counts verified against column_cross_month_summary.csv

---

## Dataset Overview

### Employment
- **Columns**: 67
- **Months covered**: 56 months (2022-2026)
- **Total rows (all months)**: 123,078,484
- **Avg monthly rows**: 2,197,830
- **Avg null %**: 14.23%
- **Avg quality score**: 82.8

### Accessions
- **Columns**: 71
- **Months covered**: 56 months (2022-2026)
- **Total rows (all months)**: 1,167,556
- **Avg monthly rows**: 20,849
- **Avg null %**: 15.72%
- **Avg quality score**: 76.9

### Separations
- **Columns**: 72
- **Months covered**: 56 months (2022-2026)
- **Total rows (all months)**: 1,240,407
- **Avg monthly rows**: 22,150
- **Avg null %**: 16.11%
- **Avg quality score**: 76.6

---

## Missingness Categories (Cross-Month Average) ✅ VALIDATED

All category counts verified against `column_cross_month_summary.csv` (210 rows, 3 datasets).

### Employment (67 columns)
- Complete (0%): 20 columns
- Minimal (0-1%): 27 columns
- Low (1-5%): 0 columns
- Moderate (5-10%): 0 columns
- High (10-25%): 0 columns
- Very High (25-50%): 18 columns
- Extreme (50-75%): 2 columns
- Nearly Empty (75-90%): 0 columns
- Empty (90-100%): 0 columns
- **Total: 67** ✅

### Accessions (71 columns)
- Complete (0%): 18 columns
- Minimal (0-1%): 30 columns
- Low (1-5%): 1 columns
- Moderate (5-10%): 0 columns
- High (10-25%): 0 columns
- Very High (25-50%): 18 columns
- Extreme (50-75%): 3 columns
- Nearly Empty (75-90%): 0 columns
- Empty (90-100%): 1 columns
- **Total: 71** ✅

### Separations (72 columns)
- Complete (0%): 20 columns
- Minimal (0-1%): 20 columns
- Low (1-5%): 8 columns
- Moderate (5-10%): 0 columns
- High (10-25%): 1 columns
- Very High (25-50%): 19 columns
- Extreme (50-75%): 2 columns
- Nearly Empty (75-90%): 1 columns
- Empty (90-100%): 1 columns
- **Total: 72** ✅

---

## Top Columns by Average Null Percentage

### Employment
| column | data_type | avg_null_pct | quality_score | missingness_category |
|--------|-----------|--------------|---------------|---------------------|
| consolidated_statistical_area_code | VARCHAR | 56.50% | 54.8 | Extreme (50-75%) |
| consolidated_statistical_area | VARCHAR | 52.32% | 48.1 | Extreme (50-75%) |
| core_based_statistical_area | VARCHAR | 48.62% | 56.1 | Very High (25-50%) |
| core_based_statistical_area_code | VARCHAR | 48.59% | 56.1 | Very High (25-50%) |
| duty_station_county | VARCHAR | 47.01% | 57.7 | Very High (25-50%) |
| duty_station_county_code | VARCHAR | 47.01% | 57.7 | Very High (25-50%) |
| bargaining_unit_code | VARCHAR | 46.97% | 57.7 | Very High (25-50%) |
| bargaining_unit | VARCHAR | 46.95% | 57.7 | Very High (25-50%) |
| personnel_office_identifier_code | VARCHAR | 46.92% | 57.8 | Very High (25-50%) |
| bargaining_unit_status | VARCHAR | 46.91% | 57.8 | Very High (25-50%) |

### Accessions
| column | data_type | avg_null_pct | quality_score | missingness_category |
|--------|-----------|--------------|---------------|---------------------|
| pathways_group | VARCHAR | 96.99% | 49.4 | Empty (90-100%) |
| appointment_not_to_exceed_date | TIMESTAMP | 73.78% | 47.6 | Extreme (50-75%) |
| consolidated_statistical_area_code | VARCHAR | 59.21% | 48.0 | Extreme (50-75%) |
| consolidated_statistical_area | VARCHAR | 52.66% | 46.6 | Extreme (50-75%) |
| core_based_statistical_area | VARCHAR | 49.34% | 47.8 | Very High (25-50%) |
| core_based_statistical_area_code | VARCHAR | 49.30% | 47.8 | Very High (25-50%) |
| annualized_adjusted_basic_pay | DOUBLE | 46.21% | 50.1 | Very High (25-50%) |
| duty_station_county_code | VARCHAR | 46.05% | 50.2 | Very High (25-50%) |
| duty_station_county | VARCHAR | 46.05% | 50.2 | Very High (25-50%) |
| bargaining_unit_code | VARCHAR | 45.84% | 50.4 | Very High (25-50%) |

### Separations
| column | data_type | avg_null_pct | quality_score | missingness_category |
|--------|-----------|--------------|---------------|---------------------|
| pathways_group | VARCHAR | 100.00% | 40.0 | Empty (90-100%) |
| appointment_not_to_exceed_date | TIMESTAMP | 80.83% | 43.4 | Nearly Empty (75-90%) |
| consolidated_statistical_area_code | VARCHAR | 56.72% | 47.8 | Extreme (50-75%) |
| consolidated_statistical_area | VARCHAR | 50.61% | 45.6 | Extreme (50-75%) |
| core_based_statistical_area | VARCHAR | 47.57% | 49.8 | Very High (25-50%) |
| core_based_statistical_area_code | VARCHAR | 47.54% | 49.8 | Very High (25-50%) |
| annualized_adjusted_basic_pay | BIGINT | 45.65% | 51.0 | Very High (25-50%) |
| duty_station_county_code | VARCHAR | 44.57% | 52.6 | Very High (25-50%) |
| duty_station_county | VARCHAR | 44.57% | 52.6 | Very High (25-50%) |
| bargaining_unit_code | VARCHAR | 44.43% | 52.7 | Very High (25-50%) |

---

## Columns with High Null Variability (CV > 20%)

### Employment (10 columns)
| column | avg_null_pct | null_pct_cv | min_null_pct | max_null_pct |
|--------|--------------|-------------|--------------|--------------|
| flsa_category | 0.0004 | 524.32 | 0.00 | 0.01 |
| flsa_category_code | 0.0004 | 524.32 | 0.00 | 0.01 |
| length_of_service_years | 0.0012 | 459.25 | 0.00 | 0.03 |
| agency_subelement_code | 0.0021 | 291.29 | 0.00 | 0.02 |
| service_computation_date_leave | 0.0036 | 235.35 | 0.00 | 0.03 |
| pay_plan_code | 0.0314 | 161.04 | 0.00 | 0.12 |
| pay_plan | 0.0312 | 160.99 | 0.00 | 0.12 |
| tenure | 0.0045 | 147.47 | 0.00 | 0.02 |
| tenure_code | 0.0045 | 147.47 | 0.00 | 0.02 |
| agency_subelement | 0.0107 | 121.83 | 0.00 | 0.05 |

### Accessions (10 columns)
| column | avg_null_pct | null_pct_cv | min_null_pct | max_null_pct |
|--------|--------------|-------------|--------------|--------------|
| supervisory_status_code | 0.0066 | 347.87 | 0.00 | 0.13 |
| work_schedule_code | 0.0014 | 338.45 | 0.00 | 0.03 |
| service_computation_date_leave | 0.0375 | 336.51 | 0.00 | 0.90 |
| work_schedule | 0.0009 | 322.27 | 0.00 | 0.01 |
| agency_subelement_code | 0.0039 | 313.37 | 0.00 | 0.05 |
| length_of_service_years | 0.8996 | 279.52 | 0.00 | 11.29 |
| flsa_category | 0.0016 | 230.59 | 0.00 | 0.01 |
| supervisory_status | 0.0016 | 230.59 | 0.00 | 0.01 |
| pay_plan_code | 0.0407 | 158.82 | 0.00 | 0.28 |
| pay_plan | 0.0402 | 158.09 | 0.00 | 0.28 |

### Separations (10 columns)
| column | avg_null_pct | null_pct_cv | min_null_pct | max_null_pct |
|--------|--------------|-------------|--------------|--------------|
| flsa_category | 0.0002 | 748.33 | 0.00 | 0.01 |
| supervisory_status | 0.0004 | 524.32 | 0.00 | 0.01 |
| supervisory_status_code | 0.0109 | 506.56 | 0.00 | 0.39 |
| agency_subelement_code | 0.0046 | 504.64 | 0.00 | 0.17 |
| service_computation_date_leave | 0.0057 | 356.08 | 0.00 | 0.14 |
| length_of_service_years | 0.0400 | 285.64 | 0.00 | 0.62 |
| pay_basis | 2.8127 | 247.68 | 0.05 | 28.98 |
| occupational_category | 13.5788 | 217.21 | 0.00 | 86.52 |
| tenure_code | 0.0091 | 203.31 | 0.00 | 0.13 |
| pay_basis_code | 4.0239 | 186.97 | 0.07 | 30.89 |

---

## Cross-Dataset Comparison (Common Columns)

Common columns analyzed: 67

### Top 10 Columns by Null % Divergence Across Datasets
| column | data_type | emp_null_pct | acc_null_pct | sep_null_pct | null_pct_range |
|--------|-----------|--------------|--------------|--------------|----------------|
| occupational_category_code | VARCHAR | 0.06% | 0.11% | 39.42% | 39.35% |
| occupational_category | VARCHAR | 0.06% | 0.11% | 13.58% | 13.51% |
| pay_basis_code | VARCHAR | 0.17% | 0.18% | 4.02% | 3.85% |
| consolidated_statistical_area_code | VARCHAR | 56.50% | 59.21% | 56.72% | 2.71% |
| pay_basis | VARCHAR | 0.17% | 0.18% | 2.81% | 2.64% |
| bargaining_unit_code | VARCHAR | 46.97% | 45.84% | 44.43% | 2.53% |
| bargaining_unit_status | VARCHAR | 46.91% | 45.82% | 44.38% | 2.53% |
| bargaining_unit | VARCHAR | 46.95% | 45.84% | 44.43% | 2.52% |
| personnel_office_identifier_code | VARCHAR | 46.92% | 45.83% | 44.41% | 2.51% |
| duty_station_county | VARCHAR | 47.01% | 46.05% | 44.57% | 2.44% |

---

## File Version Selection

Authoritative version per dataset-month (highest version number selected):

| dataset | year | version | months |
|---------|------|---------|--------|
| Accessions | 2022 | 4 | 12 |
| Accessions | 2023 | 4 | 12 |
| Accessions | 2024 | 4 | 12 |
| Accessions | 2025 | 4 | 2 |
| Accessions | 2025 | 5 | 10 |
| Accessions | 2026 | 1 | 1 |
| Accessions | 2026 | 2 | 4 |
| Accessions | 2026 | 3 | 2 |
| Accessions | 2026 | 4 | 1 |
| Employment | 2022 | 4 | 12 |
| Employment | 2023 | 4 | 12 |
| Employment | 2024 | 4 | 11 |
| Employment | 2024 | 5 | 1 |
| Employment | 2025 | 4 | 12 |
| Employment | 2026 | 1 | 1 |
| Employment | 2026 | 2 | 4 |
| Employment | 2026 | 3 | 3 |
| Separations | 2022 | 4 | 12 |
| Separations | 2023 | 4 | 12 |
| Separations | 2024 | 4 | 12 |
| Separations | 2025 | 4 | 2 |
| Separations | 2025 | 5 | 10 |
| Separations | 2026 | 1 | 1 |
| Separations | 2026 | 2 | 4 |
| Separations | 2026 | 3 | 2 |
| Separations | 2026 | 4 | 1 |

---

## Fiscal Year Alignment

Reports include both Calendar Year (Jan-Dec) and Federal Fiscal Year (Oct-Sep) identifiers.  
Fiscal Year = Calendar Year + 1 for months Oct-Dec.  
Fiscal Month = ((Calendar Month - 10) % 12) + 1 (Oct=1, Sep=12).

---

## Validation Summary

| Check | Result |
|-------|--------|
| Column counts match source data | ✅ 67/71/72 |
| Missingness categories sum to column totals | ✅ 67/71/72 |
| Category boundaries exhaustive & mutually exclusive | ✅ |
| Quality score formula verified (0 mismatches) | ✅ |
| Row counts match inventory | ✅ 123M/1.17M/1.24M |
| Month coverage complete | ✅ 56/56/56 |
| No duplicate dataset-month records | ✅ |
| Fiscal year calculation correct | ✅ |

**Report Status: VALIDATED AND CONFIRMED**