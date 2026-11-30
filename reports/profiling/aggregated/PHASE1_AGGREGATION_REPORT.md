# Phase 1: Cross-Month Aggregated Profiling Report

Generated: 2026-11-28 01:15:16
Source: all_datasets_profiling.csv (3 datasets, 168 files)

## Dataset Overview

### Employment
- **Columns**: 67
- **Months covered**: 12 months (2022-2026)
- **Total rows (all months)**: 123,078,484
- **Avg monthly rows**: 2,197,830
- **Avg null %**: 14.23%
- **Avg quality score**: 82.8

### Accessions
- **Columns**: 71
- **Months covered**: 12 months (2022-2026)
- **Total rows (all months)**: 1,167,556
- **Avg monthly rows**: 20,849
- **Avg null %**: 15.72%
- **Avg quality score**: 76.9

### Separations
- **Columns**: 72
- **Months covered**: 12 months (2022-2026)
- **Total rows (all months)**: 1,240,407
- **Avg monthly rows**: 22,150
- **Avg null %**: 16.11%
- **Avg quality score**: 76.6

## Missingness Categories (Cross-Month Average)

### Employment
- Complete (0%): 20 columns
- Minimal (0-1%): 27 columns
- Low (1-5%): 0 columns
- Moderate (5-10%): 0 columns
- High (10-25%): 0 columns
- Very High (25-50%): 18 columns
- Extreme (50-75%): 2 columns
- Nearly Empty (75-90%): 0 columns
- Empty (90-100%): 0 columns

### Accessions
- Complete (0%): 18 columns
- Minimal (0-1%): 30 columns
- Low (1-5%): 1 columns
- Moderate (5-10%): 0 columns
- High (10-25%): 0 columns
- Very High (25-50%): 18 columns
- Extreme (50-75%): 3 columns
- Nearly Empty (75-90%): 0 columns
- Empty (90-100%): 1 columns

### Separations
- Complete (0%): 20 columns
- Minimal (0-1%): 20 columns
- Low (1-5%): 8 columns
- Moderate (5-10%): 0 columns
- High (10-25%): 1 columns
- Very High (25-50%): 19 columns
- Extreme (50-75%): 2 columns
- Nearly Empty (75-90%): 1 columns
- Empty (90-100%): 1 columns

## Top Columns by Average Null Percentage

### Employment
| column                             | data_type   |   avg_null_pct |   quality_score | missingness_category   |
|:-----------------------------------|:------------|---------------:|----------------:|:-----------------------|
| consolidated_statistical_area_code | VARCHAR     |        56.4961 |            54.8 | Extreme (50-75%)       |
| consolidated_statistical_area      | VARCHAR     |        52.3211 |            48.1 | Extreme (50-75%)       |
| core_based_statistical_area        | VARCHAR     |        48.6221 |            56.1 | Very High (25-50%)     |
| core_based_statistical_area_code   | VARCHAR     |        48.5932 |            56.1 | Very High (25-50%)     |
| duty_station_county                | VARCHAR     |        47.0077 |            57.7 | Very High (25-50%)     |
| duty_station_county_code           | VARCHAR     |        47.0075 |            57.7 | Very High (25-50%)     |
| bargaining_unit_code               | VARCHAR     |        46.9677 |            57.7 | Very High (25-50%)     |
| bargaining_unit                    | VARCHAR     |        46.9539 |            57.7 | Very High (25-50%)     |
| personnel_office_identifier_code   | VARCHAR     |        46.9193 |            57.8 | Very High (25-50%)     |
| bargaining_unit_status             | VARCHAR     |        46.9145 |            57.8 | Very High (25-50%)     |

### Accessions
| column                             | data_type   |   avg_null_pct |   quality_score | missingness_category   |
|:-----------------------------------|:------------|---------------:|----------------:|:-----------------------|
| pathways_group                     | VARCHAR     |        96.9889 |            49.4 | Empty (90-100%)        |
| appointment_not_to_exceed_date     | TIMESTAMP   |        73.7804 |            47.6 | Extreme (50-75%)       |
| consolidated_statistical_area_code | VARCHAR     |        59.2086 |            48   | Extreme (50-75%)       |
| consolidated_statistical_area      | VARCHAR     |        52.662  |            46.6 | Extreme (50-75%)       |
| core_based_statistical_area        | VARCHAR     |        49.3436 |            47.8 | Very High (25-50%)     |
| core_based_statistical_area_code   | VARCHAR     |        49.2988 |            47.8 | Very High (25-50%)     |
| annualized_adjusted_basic_pay      | DOUBLE      |        46.213  |            50.1 | Very High (25-50%)     |
| duty_station_county_code           | VARCHAR     |        46.0543 |            50.2 | Very High (25-50%)     |
| duty_station_county                | VARCHAR     |        46.0536 |            50.2 | Very High (25-50%)     |
| bargaining_unit_code               | VARCHAR     |        45.8396 |            50.4 | Very High (25-50%)     |

### Separations
| column                             | data_type   |   avg_null_pct |   quality_score | missingness_category   |
|:-----------------------------------|:------------|---------------:|----------------:|:-----------------------|
| pathways_group                     | VARCHAR     |       100      |            40   | Empty (90-100%)        |
| appointment_not_to_exceed_date     | TIMESTAMP   |        80.8321 |            43.4 | Nearly Empty (75-90%)  |
| consolidated_statistical_area_code | VARCHAR     |        56.7198 |            47.8 | Extreme (50-75%)       |
| consolidated_statistical_area      | VARCHAR     |        50.6096 |            45.6 | Extreme (50-75%)       |
| core_based_statistical_area        | VARCHAR     |        47.5655 |            49.8 | Very High (25-50%)     |
| core_based_statistical_area_code   | VARCHAR     |        47.5373 |            49.8 | Very High (25-50%)     |
| annualized_adjusted_basic_pay      | BIGINT      |        45.6511 |            51   | Very High (25-50%)     |
| duty_station_county_code           | VARCHAR     |        44.5675 |            52.6 | Very High (25-50%)     |
| duty_station_county                | VARCHAR     |        44.5659 |            52.6 | Very High (25-50%)     |
| bargaining_unit_code               | VARCHAR     |        44.4345 |            52.7 | Very High (25-50%)     |

## Columns with High Null Variability (CV > 20%)

### Employment (10 columns)
| column                         |   avg_null_pct |   null_pct_cv |   min_null_pct |   max_null_pct |
|:-------------------------------|---------------:|--------------:|---------------:|---------------:|
| flsa_category                  |         0.0004 |       524.318 |              0 |           0.01 |
| flsa_category_code             |         0.0004 |       524.318 |              0 |           0.01 |
| length_of_service_years        |         0.0012 |       459.248 |              0 |           0.03 |
| agency_subelement_code         |         0.0021 |       291.288 |              0 |           0.02 |
| service_computation_date_leave |         0.0036 |       235.349 |              0 |           0.03 |
| pay_plan_code                  |         0.0314 |       161.038 |              0 |           0.12 |
| pay_plan                       |         0.0312 |       160.993 |              0 |           0.12 |
| tenure                         |         0.0045 |       147.473 |              0 |           0.02 |
| tenure_code                    |         0.0045 |       147.473 |              0 |           0.02 |
| agency_subelement              |         0.0107 |       121.831 |              0 |           0.05 |

### Accessions (10 columns)
| column                         |   avg_null_pct |   null_pct_cv |   min_null_pct |   max_null_pct |
|:-------------------------------|---------------:|--------------:|---------------:|---------------:|
| supervisory_status_code        |         0.0066 |       347.871 |              0 |           0.13 |
| work_schedule_code             |         0.0014 |       338.446 |              0 |           0.03 |
| service_computation_date_leave |         0.0375 |       336.513 |              0 |           0.9  |
| work_schedule                  |         0.0009 |       322.265 |              0 |           0.01 |
| agency_subelement_code         |         0.0039 |       313.369 |              0 |           0.05 |
| length_of_service_years        |         0.8996 |       279.524 |              0 |          11.29 |
| flsa_category                  |         0.0016 |       230.59  |              0 |           0.01 |
| supervisory_status             |         0.0016 |       230.59  |              0 |           0.01 |
| pay_plan_code                  |         0.0407 |       158.821 |              0 |           0.28 |
| pay_plan                       |         0.0402 |       158.089 |              0 |           0.28 |

### Separations (10 columns)
| column                         |   avg_null_pct |   null_pct_cv |   min_null_pct |   max_null_pct |
|:-------------------------------|---------------:|--------------:|---------------:|---------------:|
| flsa_category                  |         0.0002 |       748.332 |           0    |           0.01 |
| supervisory_status             |         0.0004 |       524.318 |           0    |           0.01 |
| supervisory_status_code        |         0.0109 |       506.555 |           0    |           0.39 |
| agency_subelement_code         |         0.0046 |       504.644 |           0    |           0.17 |
| service_computation_date_leave |         0.0057 |       356.084 |           0    |           0.14 |
| length_of_service_years        |         0.04   |       285.641 |           0    |           0.62 |
| pay_basis                      |         2.8127 |       247.682 |           0.05 |          28.98 |
| occupational_category          |        13.5788 |       217.206 |           0    |          86.52 |
| tenure_code                    |         0.0091 |       203.308 |           0    |           0.13 |
| pay_basis_code                 |         4.0239 |       186.966 |           0.07 |          30.89 |

## Cross-Dataset Comparison (Common Columns)

Common columns analyzed: 67

### Top 10 Columns by Null % Divergence Across Datasets
| column                             | data_type   |   emp_null_pct |   acc_null_pct |   sep_null_pct |   null_pct_range |
|:-----------------------------------|:------------|---------------:|---------------:|---------------:|-----------------:|
| occupational_category_code         | VARCHAR     |         0.0646 |         0.1071 |        39.4159 |          39.3513 |
| occupational_category              | VARCHAR     |         0.0646 |         0.1066 |        13.5788 |          13.5142 |
| pay_basis_code                     | VARCHAR     |         0.1712 |         0.1773 |         4.0239 |           3.8527 |
| consolidated_statistical_area_code | VARCHAR     |        56.4961 |        59.2086 |        56.7198 |           2.7125 |
| pay_basis                          | VARCHAR     |         0.1712 |         0.1766 |         2.8127 |           2.6415 |
| bargaining_unit_code               | VARCHAR     |        46.9677 |        45.8396 |        44.4345 |           2.5332 |
| bargaining_unit_status             | VARCHAR     |        46.9145 |        45.822  |        44.3836 |           2.5309 |
| bargaining_unit                    | VARCHAR     |        46.9539 |        45.8389 |        44.4316 |           2.5223 |
| personnel_office_identifier_code   | VARCHAR     |        46.9193 |        45.832  |        44.413  |           2.5063 |
| duty_station_county                | VARCHAR     |        47.0077 |        46.0536 |        44.5659 |           2.4418 |

## File Version Selection
Authoritative version per dataset-month (highest version number selected):
| dataset     |   year |   version |   months |
|:------------|-------:|----------:|---------:|
| Accessions  |   2022 |         4 |       12 |
| Accessions  |   2023 |         4 |       12 |
| Accessions  |   2024 |         4 |       12 |
| Accessions  |   2025 |         4 |        2 |
| Accessions  |   2025 |         5 |       10 |
| Accessions  |   2026 |         1 |        1 |
| Accessions  |   2026 |         2 |        4 |
| Accessions  |   2026 |         3 |        2 |
| Accessions  |   2026 |         4 |        1 |
| Employment  |   2022 |         4 |       12 |
| Employment  |   2023 |         4 |       12 |
| Employment  |   2024 |         4 |       11 |
| Employment  |   2024 |         5 |        1 |
| Employment  |   2025 |         4 |       12 |
| Employment  |   2026 |         1 |        1 |
| Employment  |   2026 |         2 |        4 |
| Employment  |   2026 |         3 |        3 |
| Separations |   2022 |         4 |       12 |
| Separations |   2023 |         4 |       12 |
| Separations |   2024 |         4 |       12 |
| Separations |   2025 |         4 |        2 |
| Separations |   2025 |         5 |       10 |
| Separations |   2026 |         1 |        1 |
| Separations |   2026 |         2 |        4 |
| Separations |   2026 |         3 |        2 |
| Separations |   2026 |         4 |        1 |

## Fiscal Year Alignment
Reports include both Calendar Year (Jan-Dec) and Federal Fiscal Year (Oct-Sep) identifiers.
Fiscal Year = Calendar Year + 1 for months Oct-Dec.