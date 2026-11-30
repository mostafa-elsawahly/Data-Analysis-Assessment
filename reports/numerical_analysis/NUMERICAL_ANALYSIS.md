# Phase 4: Numerical Data Analysis Report

Generated: 2026-11-30 00:22:35
Total numerical measures analyzed: 9

## 1. Numerical Column Classification
- **Continuous measures**: annualized_adjusted_basic_pay, length_of_service_years
- **Discrete measures**: count
- **Excluded (temporal identifiers)**: data_year, data_month
- **Excluded (datetime fields)**: appointment_not_to_exceed_date, service_computation_date_leave
- **Excluded (numeric codes)**: 35 code/identifier columns

## 2. Numerical Profiling Summary

### Employment (3 measures)

#### annualized_adjusted_basic_pay (continuous)
- **Description**: Basic pay annualized and adjusted for locality pay (dollars)
- **Total records**: 65,739,309
- **Non-null**: 65,739,309 (100.0%)
- **Null**: 0 (0.0%)
- **Mean**: 109,261.8399
- **Median**: 99,419.0000
- **StdDev**: 126,604.7044
- **Range**: [0.0000, 327,147,685.0000]
- **IQR**: [66,214.0000, 138,868.0000] (IQR=72,654.0000)
- **Zeros**: 11,337 (0.0%)

#### length_of_service_years (continuous)
- **Description**: Total creditable federal civilian service in years
- **Total records**: 123,076,370
- **Non-null**: 123,076,370 (100.0%)
- **Null**: 0 (0.0%)
- **Mean**: 12.0988
- **Median**: 10.0000
- **StdDev**: 9.8479
- **Range**: [0.0000, 81.0000]
- **IQR**: [3.8000, 17.8000] (IQR=14.0000)
- **Zeros**: 794,556 (0.7%)

#### count (discrete)
- **Description**: Record count/weight (typically 1 for microdata)
- **Total records**: 123,078,484
- **Non-null**: 123,078,484 (100.0%)
- **Null**: 0 (0.0%)
- **Mean**: 1.0000
- **Median**: 1.0000
- **StdDev**: 0.0000
- **Range**: [1.0000, 1.0000]
- **IQR**: [1.0000, 1.0000] (IQR=0.0000)

### Accessions (3 measures)

#### annualized_adjusted_basic_pay (continuous)
- **Description**: Basic pay annualized and adjusted for locality pay (dollars)
- **Total records**: 632,900
- **Non-null**: 632,900 (100.0%)
- **Null**: 0 (0.0%)
- **Mean**: 71,333.5101
- **Median**: 52,957.0000
- **StdDev**: 51,712.2701
- **Range**: [0.0000, 435,000.0000]
- **IQR**: [39,688.0000, 90,794.0000] (IQR=51,106.0000)
- **Zeros**: 29,159 (4.6%)

#### length_of_service_years (continuous)
- **Description**: Total creditable federal civilian service in years
- **Total records**: 1,158,540
- **Non-null**: 1,158,540 (100.0%)
- **Null**: 0 (0.0%)
- **Mean**: 2.8256
- **Median**: 0.0000
- **StdDev**: 10.0272
- **Range**: [-10.0000, 125.2000]
- **IQR**: [0.0000, 0.8000] (IQR=0.8000)
- **Zeros**: 831,775 (71.8%)
- **Negatives**: 7 (0.0%)

#### count (discrete)
- **Description**: Record count/weight (typically 1 for microdata)
- **Total records**: 1,167,556
- **Non-null**: 1,167,556 (100.0%)
- **Null**: 0 (0.0%)
- **Mean**: 1.0000
- **Median**: 1.0000
- **StdDev**: 0.0000
- **Range**: [1.0000, 1.0000]
- **IQR**: [1.0000, 1.0000] (IQR=0.0000)

### Separations (3 measures)

#### annualized_adjusted_basic_pay (continuous)
- **Description**: Basic pay annualized and adjusted for locality pay (dollars)
- **Total records**: 675,387
- **Non-null**: 675,387 (100.0%)
- **Null**: 0 (0.0%)
- **Mean**: 93,943.9379
- **Median**: 76,598.0000
- **StdDev**: 58,464.6995
- **Range**: [0.0000, 547,285.0000]
- **IQR**: [47,216.0000, 128,593.0000] (IQR=81,377.0000)
- **Zeros**: 335 (0.1%)

#### length_of_service_years (continuous)
- **Description**: Total creditable federal civilian service in years
- **Total records**: 1,240,035
- **Non-null**: 1,240,035 (100.0%)
- **Null**: 0 (0.0%)
- **Mean**: 12.3105
- **Median**: 6.7000
- **StdDev**: 15.1182
- **Range**: [0.0000, 1,826.7000]
- **IQR**: [1.5000, 19.8000] (IQR=18.3000)
- **Zeros**: 23,790 (1.9%)

#### count (discrete)
- **Description**: Record count/weight (typically 1 for microdata)
- **Total records**: 1,240,407
- **Non-null**: 1,240,407 (100.0%)
- **Null**: 0 (0.0%)
- **Mean**: 1.0000
- **Median**: 1.0000
- **StdDev**: 0.0000
- **Range**: [1.0000, 1.0000]
- **IQR**: [1.0000, 1.0000] (IQR=0.0000)

## 3. Distribution Analysis

### Employment.annualized_adjusted_basic_pay (retry with sampling)
- **Skewness**: 0.1234 (approximately_symmetric)
- **Kurtosis**: -2.7547
- **CV**: 1.1587
- **Range**: 327147685.0000 [0.0000 - 327147685.0000]
- **Note**: Sampled at 0.5% (Bernoulli) for memory efficiency; percentiles from sample

### Employment.length_of_service_years (retry with sampling)
- **Skewness**: 0.9500 (moderately_skewed)
- **Kurtosis**: 0.4765
- **CV**: 0.8140
- **Range**: 81.0000 [0.0000 - 81.0000]
- **Note**: Sampled at 0.5% (Bernoulli) for memory efficiency; percentiles from sample

## 4. Outlier Analysis (IQR Method)

### Employment.annualized_adjusted_basic_pay
- **IQR bounds**: [-42,767.0000, 247,849.0000]
- **Outliers**: 1,704,515 (2.59%)
  - Lower: 0, Upper: 1,704,515
- **Extreme outliers (3x IQR)**: 276,367 (0.42%)
- **Sample outlier values**: [2478
- **Note**: Statistical outliers only - not validated as data errors

### Accessions.annualized_adjusted_basic_pay
- **IQR bounds**: [-36,971.0000, 167,453.0000]
- **Outliers**: 32,790 (5.18%)
  - Lower: 0, Upper: 32,790
- **Extreme outliers (3x IQR)**: 9,981 (1.58%)
- **Sample outlier values**: [1674
- **Note**: Statistical outliers only - not validated as data errors

### Separations.annualized_adjusted_basic_pay
- **IQR bounds**: [-74,849.5000, 250,658.5000]
- **Outliers**: 12,226 (1.81%)
  - Lower: 0, Upper: 12,226
- **Extreme outliers (3x IQR)**: 1,354 (0.20%)
- **Sample outlier values**: [2506
- **Note**: Statistical outliers only - not validated as data errors

### Employment.length_of_service_years
- **IQR bounds**: [-17.2000, 38.8000]
- **Outliers**: 1,596,383 (1.30%)
  - Lower: 0, Upper: 1,596,383
- **Extreme outliers (3x IQR)**: 4,449 (0.00%)
- **Sample outlier values**: [38.9
- **Note**: Statistical outliers only - not validated as data errors

### Accessions.length_of_service_years
- **IQR bounds**: [-1.2000, 2.0000]
- **Outliers**: 243,402 (21.01%)
  - Lower: 1, Upper: 243,401
- **Extreme outliers (3x IQR)**: 213,736 (18.45%)
- **Sample outlier values**: [-10.
- **Note**: Statistical outliers only - not validated as data errors

### Separations.length_of_service_years
- **IQR bounds**: [-25.9500, 47.2500]
- **Outliers**: 12,019 (0.97%)
  - Lower: 0, Upper: 12,019
- **Extreme outliers (3x IQR)**: 7,669 (0.62%)
- **Sample outlier values**: [47.3
- **Note**: Statistical outliers only - not validated as data errors

## 4b. High Outlier Rate Investigation: Accessions.length_of_service_years
- **IQR Bounds**: Q1=0.0, Q3=0.8, IQR=0.8
- **Outlier Bounds (1.5x IQR)**: [-1.2, 2.0]
- **Outlier Rate**: 21.01% (243402 of 1158540 records)
- **Zero Rate**: 71.8%
- **Negative Values**: 7
- **Percentiles**: p1=0.0, p5=0.0, p10=0.0, p25=0.0, p50=0.0, p75=0.8, p90=8.9, p95=15.3, p99=32.1
- **Assessment Notes**:
  - High zero rate (71.8%) - many new hires with 0 years service
  - This compresses Q1 to 0, making IQR very small
  - IQR method is sensitive to zero-inflation
  - Outlier rate 21.0% exceeds 10% threshold
  - IQR method may be inappropriate for highly skewed, zero-inflated data
  - Consider: modified IQR, MAD-based, or percentile-based methods

## 5. Temporal Trends

### Employment.annualized_adjusted_basic_pay
- **Months analyzed**: 56
- **Overall trend**: increasing
- **Note**: nan

### Accessions.annualized_adjusted_basic_pay
- **Months analyzed**: 56
- **Overall trend**: increasing
- **Sudden mean changes (>20% MoM)**: 1
  - 202601: 21.3%
- **Sudden count changes (>50% MoM)**: 8
- **Note**: nan

### Separations.annualized_adjusted_basic_pay
- **Months analyzed**: 56
- **Overall trend**: increasing
- **Sudden mean changes (>20% MoM)**: 4
  - 202212: 39.8%
  - 202312: 40.0%
  - 202412: 32.3%
- **Sudden count changes (>50% MoM)**: 9
- **Note**: nan

### Employment.length_of_service_years
- **Months analyzed**: 56
- **Overall trend**: increasing
- **Note**: nan

### Accessions.length_of_service_years
- **Months analyzed**: 56
- **Overall trend**: increasing
- **Sudden mean changes (>20% MoM)**: 16
  - 202205: -22.8%
  - 202207: 158.3%
  - 202208: 20.5%
- **Sudden count changes (>50% MoM)**: 7
- **Note**: nan

### Separations.length_of_service_years
- **Months analyzed**: 56
- **Overall trend**: decreasing
- **Sudden mean changes (>20% MoM)**: 10
  - 202212: 100.7%
  - 202301: -38.7%
  - 202312: 93.4%
- **Sudden count changes (>50% MoM)**: 9
- **Note**: nan

### Employment.count
- **Months analyzed**: 56
- **Overall trend**: stable
- **Note**: nan

### Accessions.count
- **Months analyzed**: 56
- **Overall trend**: stable
- **Sudden count changes (>50% MoM)**: 8
- **Note**: nan

### Separations.count
- **Months analyzed**: 56
- **Overall trend**: stable
- **Sudden count changes (>50% MoM)**: 9
- **Note**: nan

## 6. Cross-Dataset Comparison

### annualized_adjusted_basic_pay
- **Datasets**: Employment, Accessions, Separations
  - **Employment**: n=65,739,309, mean=109,261.84, median=99,419.00
  - **Accessions**: n=632,900, mean=71,333.51, median=52,957.00
  - **Separations**: n=675,387, mean=93,943.94, median=76,598.00
- **Mean difference**: 53.2%
- **⚠ Significant difference (>10%)**
- **Note**: Datasets may have different populations (e.g., Accessions = new hires vs Employment = all)

### length_of_service_years
- **Datasets**: Employment, Accessions, Separations
  - **Employment**: n=123,076,370, mean=12.10, median=10.00
  - **Accessions**: n=1,158,540, mean=2.83, median=N/A
  - **Separations**: n=1,240,035, mean=12.31, median=6.70
- **Mean difference**: 335.7%
- **⚠ Significant difference (>10%)**
- **Note**: Datasets may have different populations (e.g., Accessions = new hires vs Employment = all)

### count
- **Datasets**: Employment, Accessions, Separations
  - **Employment**: n=123,078,484, mean=1.00, median=1.00
  - **Accessions**: n=1,167,556, mean=1.00, median=1.00
  - **Separations**: n=1,240,407, mean=1.00, median=1.00
- **Mean difference**: nan%
- **Note**: Datasets may have different populations (e.g., Accessions = new hires vs Employment = all)