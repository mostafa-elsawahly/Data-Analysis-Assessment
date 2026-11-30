# Phase 5: Data Quality Assessment Report

Generated: 2026-11-30 01:06:00
Total issues identified: 270

## Issue Summary by Severity
- **High**: 175
- **Medium**: 57
- **Low**: 38

## Quality Dimensions Summary

### Employment
- **Completeness**: 86/100 - Average column completeness across all columns and months
- **Validity**: 100/100 - Domain validity based on confirmed violations
- **Consistency**: 60/100 - Internal and cross-dataset consistency
- **Uniqueness**: 50/100 - Record-level uniqueness (exact duplicates only)
- **Timeliness**: 75/100 - Monthly data through Aug 2026; 8/12 months for 2026
- **Accuracy**: nan/100 - Cannot be measured without reliable external reference source

### Accessions
- **Completeness**: 84/100 - Average column completeness across all columns and months
- **Validity**: 95/100 - Domain validity based on confirmed violations
- **Consistency**: 60/100 - Internal and cross-dataset consistency
- **Uniqueness**: 50/100 - Record-level uniqueness (exact duplicates only)
- **Timeliness**: 75/100 - Monthly data through Aug 2026; 8/12 months for 2026
- **Accuracy**: nan/100 - Cannot be measured without reliable external reference source

### Separations
- **Completeness**: 84/100 - Average column completeness across all columns and months
- **Validity**: 100/100 - Domain validity based on confirmed violations
- **Consistency**: 60/100 - Internal and cross-dataset consistency
- **Uniqueness**: 50/100 - Record-level uniqueness (exact duplicates only)
- **Timeliness**: 75/100 - Monthly data through Aug 2026; 8/12 months for 2026
- **Accuracy**: nan/100 - Cannot be measured without reliable external reference source

## Cross-Dataset Consistency (2 issues)

### : Cross-Dataset.annualized_adjusted_basic_pay
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Significant mean difference (53.2%) across datasets for annualized_adjusted_basic_pay
- **Evidence**: Datasets: ['Employment', 'Accessions', 'Separations'], Mean diff: 53.2%
- **Affected Records**: 
- **Business Impact**: Indicates different populations or definitions; affects cross-dataset comparisons
- **Recommended Action**: Document population differences (e.g., Accessions=new hires vs Employment=all); do not directly compare
- **Requires Confirmation**: False
- **Source**: Phase 4 - Cross-dataset numerical comparison

### : Cross-Dataset.length_of_service_years
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Significant mean difference (335.7%) across datasets for length_of_service_years
- **Evidence**: Datasets: ['Employment', 'Accessions', 'Separations'], Mean diff: 335.7%
- **Affected Records**: 
- **Business Impact**: Indicates different populations or definitions; affects cross-dataset comparisons
- **Recommended Action**: Document population differences (e.g., Accessions=new hires vs Employment=all); do not directly compare
- **Requires Confirmation**: False
- **Source**: Phase 4 - Cross-dataset numerical comparison

## Domain Violation (1 issues)

### : Accessions.length_of_service_years
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Negative service years found (min: -10.0)
- **Evidence**: Range: [-10.0, 125.2], Negatives: 7
- **Affected Records**: 7
- **Business Impact**: Negative service years are logically invalid
- **Recommended Action**: Investigate data entry or calculation errors
- **Requires Confirmation**: True
- **Source**: Phase 4 - Numerical profiling

## Duplicate Records (168 issues)

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202201 v4
- **Evidence**: Total rows: 2,155,201, Distinct: 1,404,484, Duplicates: 750,717
- **Affected Records**: 750,717
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202202 v4
- **Evidence**: Total rows: 2,155,179, Distinct: 1,406,435, Duplicates: 748,744
- **Affected Records**: 748,744
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202203 v4
- **Evidence**: Total rows: 2,155,624, Distinct: 1,409,880, Duplicates: 745,744
- **Affected Records**: 745,744
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202204 v4
- **Evidence**: Total rows: 2,159,973, Distinct: 1,410,800, Duplicates: 749,173
- **Affected Records**: 749,173
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202205 v4
- **Evidence**: Total rows: 2,168,992, Distinct: 1,412,504, Duplicates: 756,488
- **Affected Records**: 756,488
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202206 v4
- **Evidence**: Total rows: 2,169,629, Distinct: 1,414,624, Duplicates: 755,005
- **Affected Records**: 755,005
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202207 v4
- **Evidence**: Total rows: 2,170,128, Distinct: 1,419,095, Duplicates: 751,033
- **Affected Records**: 751,033
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202208 v4
- **Evidence**: Total rows: 2,176,754, Distinct: 1,425,410, Duplicates: 751,344
- **Affected Records**: 751,344
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202209 v4
- **Evidence**: Total rows: 2,180,296, Distinct: 1,427,983, Duplicates: 752,313
- **Affected Records**: 752,313
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202210 v4
- **Evidence**: Total rows: 2,180,453, Distinct: 1,427,079, Duplicates: 753,374
- **Affected Records**: 753,374
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202211 v4
- **Evidence**: Total rows: 2,182,101, Distinct: 1,427,183, Duplicates: 754,918
- **Affected Records**: 754,918
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202212 v4
- **Evidence**: Total rows: 2,176,983, Distinct: 1,424,542, Duplicates: 752,441
- **Affected Records**: 752,441
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202301 v4
- **Evidence**: Total rows: 2,179,108, Distinct: 1,429,174, Duplicates: 749,934
- **Affected Records**: 749,934
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202302 v4
- **Evidence**: Total rows: 2,183,992, Distinct: 1,435,634, Duplicates: 748,358
- **Affected Records**: 748,358
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202303 v4
- **Evidence**: Total rows: 2,191,361, Distinct: 1,442,932, Duplicates: 748,429
- **Affected Records**: 748,429
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202304 v4
- **Evidence**: Total rows: 2,202,913, Distinct: 1,447,393, Duplicates: 755,520
- **Affected Records**: 755,520
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202305 v4
- **Evidence**: Total rows: 2,218,699, Distinct: 1,453,694, Duplicates: 765,005
- **Affected Records**: 765,005
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202306 v4
- **Evidence**: Total rows: 2,232,092, Distinct: 1,461,085, Duplicates: 771,007
- **Affected Records**: 771,007
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202307 v4
- **Evidence**: Total rows: 2,244,245, Distinct: 1,469,437, Duplicates: 774,808
- **Affected Records**: 774,808
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202308 v4
- **Evidence**: Total rows: 2,250,661, Distinct: 1,479,870, Duplicates: 770,791
- **Affected Records**: 770,791
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202309 v4
- **Evidence**: Total rows: 2,261,016, Distinct: 1,489,596, Duplicates: 771,420
- **Affected Records**: 771,420
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202310 v4
- **Evidence**: Total rows: 2,262,474, Distinct: 1,489,869, Duplicates: 772,605
- **Affected Records**: 772,605
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202311 v4
- **Evidence**: Total rows: 2,265,644, Distinct: 1,491,133, Duplicates: 774,511
- **Affected Records**: 774,511
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202312 v4
- **Evidence**: Total rows: 2,261,282, Distinct: 1,488,655, Duplicates: 772,627
- **Affected Records**: 772,627
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202401 v4
- **Evidence**: Total rows: 2,264,960, Distinct: 1,498,418, Duplicates: 766,542
- **Affected Records**: 766,542
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202402 v5
- **Evidence**: Total rows: 2,271,498, Distinct: 1,504,863, Duplicates: 766,635
- **Affected Records**: 766,635
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202403 v4
- **Evidence**: Total rows: 2,278,730, Distinct: 1,511,863, Duplicates: 766,867
- **Affected Records**: 766,867
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202404 v4
- **Evidence**: Total rows: 2,280,603, Distinct: 1,511,028, Duplicates: 769,575
- **Affected Records**: 769,575
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202405 v4
- **Evidence**: Total rows: 2,290,825, Distinct: 1,512,936, Duplicates: 777,889
- **Affected Records**: 777,889
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202406 v4
- **Evidence**: Total rows: 2,300,688, Distinct: 1,513,726, Duplicates: 786,962
- **Affected Records**: 786,962
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202407 v4
- **Evidence**: Total rows: 2,306,875, Distinct: 1,518,012, Duplicates: 788,863
- **Affected Records**: 788,863
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202408 v4
- **Evidence**: Total rows: 2,310,761, Distinct: 1,524,107, Duplicates: 786,654
- **Affected Records**: 786,654
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202409 v4
- **Evidence**: Total rows: 2,313,216, Distinct: 1,527,042, Duplicates: 786,174
- **Affected Records**: 786,174
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202410 v4
- **Evidence**: Total rows: 2,313,562, Distinct: 1,526,036, Duplicates: 787,526
- **Affected Records**: 787,526
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202411 v4
- **Evidence**: Total rows: 2,311,322, Distinct: 1,521,561, Duplicates: 789,761
- **Affected Records**: 789,761
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202412 v4
- **Evidence**: Total rows: 2,312,301, Distinct: 1,521,069, Duplicates: 791,232
- **Affected Records**: 791,232
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202501 v4
- **Evidence**: Total rows: 2,304,585, Distinct: 1,516,286, Duplicates: 788,299
- **Affected Records**: 788,299
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202502 v4
- **Evidence**: Total rows: 2,272,018, Distinct: 1,501,742, Duplicates: 770,276
- **Affected Records**: 770,276
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202503 v4
- **Evidence**: Total rows: 2,289,192, Distinct: 1,506,816, Duplicates: 782,376
- **Affected Records**: 782,376
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202504 v4
- **Evidence**: Total rows: 2,271,969, Distinct: 1,492,182, Duplicates: 779,787
- **Affected Records**: 779,787
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202505 v4
- **Evidence**: Total rows: 2,255,056, Distinct: 1,478,070, Duplicates: 776,986
- **Affected Records**: 776,986
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202506 v4
- **Evidence**: Total rows: 2,241,780, Distinct: 1,467,792, Duplicates: 773,988
- **Affected Records**: 773,988
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202507 v4
- **Evidence**: Total rows: 2,224,444, Distinct: 1,456,799, Duplicates: 767,645
- **Affected Records**: 767,645
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202508 v4
- **Evidence**: Total rows: 2,218,561, Distinct: 1,453,124, Duplicates: 765,437
- **Affected Records**: 765,437
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202509 v4
- **Evidence**: Total rows: 2,190,219, Distinct: 1,438,236, Duplicates: 751,983
- **Affected Records**: 751,983
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202510 v4
- **Evidence**: Total rows: 2,097,534, Distinct: 1,373,533, Duplicates: 724,001
- **Affected Records**: 724,001
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202511 v4
- **Evidence**: Total rows: 2,084,618, Distinct: 1,360,112, Duplicates: 724,506
- **Affected Records**: 724,506
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202512 v4
- **Evidence**: Total rows: 2,074,649, Distinct: 1,353,439, Duplicates: 721,210
- **Affected Records**: 721,210
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202601 v3
- **Evidence**: Total rows: 2,035,344, Distinct: 1,326,050, Duplicates: 709,294
- **Affected Records**: 709,294
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202602 v3
- **Evidence**: Total rows: 2,027,301, Distinct: 1,329,259, Duplicates: 698,042
- **Affected Records**: 698,042
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202603 v2
- **Evidence**: Total rows: 2,023,318, Distinct: 1,366,746, Duplicates: 656,572
- **Affected Records**: 656,572
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202604 v2
- **Evidence**: Total rows: 2,021,167, Distinct: 1,365,641, Duplicates: 655,526
- **Affected Records**: 655,526
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202605 v2
- **Evidence**: Total rows: 2,025,993, Distinct: 1,363,457, Duplicates: 662,536
- **Affected Records**: 662,536
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202606 v3
- **Evidence**: Total rows: 2,035,533, Distinct: 1,363,163, Duplicates: 672,370
- **Affected Records**: 672,370
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202607 v2
- **Evidence**: Total rows: 2,020,230, Distinct: 1,364,852, Duplicates: 655,378
- **Affected Records**: 655,378
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Employment.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Employment 202608 v1
- **Evidence**: Total rows: 2,024,832, Distinct: 1,368,699, Duplicates: 656,133
- **Affected Records**: 656,133
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202201 v4
- **Evidence**: Total rows: 25,546, Distinct: 15,461, Duplicates: 10,085
- **Affected Records**: 10,085
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202202 v4
- **Evidence**: Total rows: 18,408, Distinct: 11,694, Duplicates: 6,714
- **Affected Records**: 6,714
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202203 v4
- **Evidence**: Total rows: 19,042, Distinct: 11,980, Duplicates: 7,062
- **Affected Records**: 7,062
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202204 v4
- **Evidence**: Total rows: 22,896, Distinct: 14,046, Duplicates: 8,850
- **Affected Records**: 8,850
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202205 v4
- **Evidence**: Total rows: 21,284, Distinct: 12,427, Duplicates: 8,857
- **Affected Records**: 8,857
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202206 v4
- **Evidence**: Total rows: 28,043, Distinct: 15,156, Duplicates: 12,887
- **Affected Records**: 12,887
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202207 v4
- **Evidence**: Total rows: 45,000, Distinct: 27,311, Duplicates: 17,689
- **Affected Records**: 17,689
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202208 v4
- **Evidence**: Total rows: 39,508, Distinct: 22,569, Duplicates: 16,939
- **Affected Records**: 16,939
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202209 v4
- **Evidence**: Total rows: 31,646, Distinct: 20,565, Duplicates: 11,081
- **Affected Records**: 11,081
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202210 v4
- **Evidence**: Total rows: 29,452, Distinct: 17,095, Duplicates: 12,357
- **Affected Records**: 12,357
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202211 v4
- **Evidence**: Total rows: 20,573, Distinct: 13,006, Duplicates: 7,567
- **Affected Records**: 7,567
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202212 v4
- **Evidence**: Total rows: 19,565, Distinct: 12,362, Duplicates: 7,203
- **Affected Records**: 7,203
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202301 v4
- **Evidence**: Total rows: 30,728, Distinct: 18,707, Duplicates: 12,021
- **Affected Records**: 12,021
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202302 v4
- **Evidence**: Total rows: 21,770, Distinct: 13,542, Duplicates: 8,228
- **Affected Records**: 8,228
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202303 v4
- **Evidence**: Total rows: 23,315, Distinct: 13,317, Duplicates: 9,998
- **Affected Records**: 9,998
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202304 v4
- **Evidence**: Total rows: 27,882, Distinct: 16,086, Duplicates: 11,796
- **Affected Records**: 11,796
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202305 v4
- **Evidence**: Total rows: 34,188, Distinct: 17,324, Duplicates: 16,864
- **Affected Records**: 16,864
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202306 v4
- **Evidence**: Total rows: 30,292, Distinct: 15,647, Duplicates: 14,645
- **Affected Records**: 14,645
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202307 v4
- **Evidence**: Total rows: 39,312, Distinct: 22,146, Duplicates: 17,166
- **Affected Records**: 17,166
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202308 v4
- **Evidence**: Total rows: 26,197, Distinct: 15,178, Duplicates: 11,019
- **Affected Records**: 11,019
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202309 v4
- **Evidence**: Total rows: 24,702, Distinct: 14,934, Duplicates: 9,768
- **Affected Records**: 9,768
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202310 v4
- **Evidence**: Total rows: 23,340, Distinct: 14,190, Duplicates: 9,150
- **Affected Records**: 9,150
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202311 v4
- **Evidence**: Total rows: 19,646, Distinct: 12,734, Duplicates: 6,912
- **Affected Records**: 6,912
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202312 v4
- **Evidence**: Total rows: 21,106, Distinct: 13,488, Duplicates: 7,618
- **Affected Records**: 7,618
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202401 v4
- **Evidence**: Total rows: 29,098, Distinct: 16,116, Duplicates: 12,982
- **Affected Records**: 12,982
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202402 v4
- **Evidence**: Total rows: 19,951, Distinct: 12,199, Duplicates: 7,752
- **Affected Records**: 7,752
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202403 v4
- **Evidence**: Total rows: 16,914, Distinct: 10,701, Duplicates: 6,213
- **Affected Records**: 6,213
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202404 v4
- **Evidence**: Total rows: 21,603, Distinct: 13,247, Duplicates: 8,356
- **Affected Records**: 8,356
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202405 v4
- **Evidence**: Total rows: 27,063, Distinct: 14,255, Duplicates: 12,808
- **Affected Records**: 12,808
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202406 v4
- **Evidence**: Total rows: 38,304, Distinct: 20,093, Duplicates: 18,211
- **Affected Records**: 18,211
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202407 v4
- **Evidence**: Total rows: 25,306, Distinct: 12,478, Duplicates: 12,828
- **Affected Records**: 12,828
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202408 v4
- **Evidence**: Total rows: 21,562, Distinct: 11,524, Duplicates: 10,038
- **Affected Records**: 10,038
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202409 v4
- **Evidence**: Total rows: 20,888, Distinct: 11,472, Duplicates: 9,416
- **Affected Records**: 9,416
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202410 v4
- **Evidence**: Total rows: 19,241, Distinct: 11,225, Duplicates: 8,016
- **Affected Records**: 8,016
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202411 v4
- **Evidence**: Total rows: 16,808, Distinct: 9,898, Duplicates: 6,910
- **Affected Records**: 6,910
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202412 v4
- **Evidence**: Total rows: 20,906, Distinct: 11,813, Duplicates: 9,093
- **Affected Records**: 9,093
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202501 v4
- **Evidence**: Total rows: 22,194, Distinct: 12,794, Duplicates: 9,400
- **Affected Records**: 9,400
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202502 v5
- **Evidence**: Total rows: 9,692, Distinct: 5,249, Duplicates: 4,443
- **Affected Records**: 4,443
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202503 v5
- **Evidence**: Total rows: 4,862, Distinct: 2,441, Duplicates: 2,421
- **Affected Records**: 2,421
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202504 v5
- **Evidence**: Total rows: 7,153, Distinct: 3,730, Duplicates: 3,423
- **Affected Records**: 3,423
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202505 v5
- **Evidence**: Total rows: 8,813, Distinct: 4,312, Duplicates: 4,501
- **Affected Records**: 4,501
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202506 v5
- **Evidence**: Total rows: 9,954, Distinct: 4,810, Duplicates: 5,144
- **Affected Records**: 5,144
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202507 v5
- **Evidence**: Total rows: 7,760, Distinct: 3,586, Duplicates: 4,174
- **Affected Records**: 4,174
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202508 v5
- **Evidence**: Total rows: 8,191, Distinct: 3,785, Duplicates: 4,406
- **Affected Records**: 4,406
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202509 v5
- **Evidence**: Total rows: 11,632, Distinct: 5,453, Duplicates: 6,179
- **Affected Records**: 6,179
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202510 v5
- **Evidence**: Total rows: 5,723, Distinct: 2,605, Duplicates: 3,118
- **Affected Records**: 3,118
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202511 v5
- **Evidence**: Total rows: 11,668, Distinct: 5,775, Duplicates: 5,893
- **Affected Records**: 5,893
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202512 v4
- **Evidence**: Total rows: 8,070, Distinct: 4,351, Duplicates: 3,719
- **Affected Records**: 3,719
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202601 v3
- **Evidence**: Total rows: 14,717, Distinct: 7,368, Duplicates: 7,349
- **Affected Records**: 7,349
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202602 v3
- **Evidence**: Total rows: 8,609, Distinct: 5,410, Duplicates: 3,199
- **Affected Records**: 3,199
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202603 v2
- **Evidence**: Total rows: 14,204, Distinct: 8,848, Duplicates: 5,356
- **Affected Records**: 5,356
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202604 v2
- **Evidence**: Total rows: 15,127, Distinct: 9,015, Duplicates: 6,112
- **Affected Records**: 6,112
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202605 v2
- **Evidence**: Total rows: 22,700, Distinct: 12,612, Duplicates: 10,088
- **Affected Records**: 10,088
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202606 v4
- **Evidence**: Total rows: 16,352, Distinct: 9,657, Duplicates: 6,695
- **Affected Records**: 6,695
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202607 v2
- **Evidence**: Total rows: 18,488, Distinct: 10,919, Duplicates: 7,569
- **Affected Records**: 7,569
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Accessions.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Accessions 202608 v1
- **Evidence**: Total rows: 20,562, Distinct: 12,133, Duplicates: 8,429
- **Affected Records**: 8,429
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202201 v4
- **Evidence**: Total rows: 22,069, Distinct: 20,586, Duplicates: 1,483
- **Affected Records**: 1,483
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202202 v4
- **Evidence**: Total rows: 17,618, Distinct: 16,152, Duplicates: 1,466
- **Affected Records**: 1,466
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202203 v4
- **Evidence**: Total rows: 20,632, Distinct: 18,764, Duplicates: 1,868
- **Affected Records**: 1,868
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202204 v4
- **Evidence**: Total rows: 19,168, Distinct: 17,694, Duplicates: 1,474
- **Affected Records**: 1,474
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202205 v4
- **Evidence**: Total rows: 16,051, Distinct: 15,090, Duplicates: 961
- **Affected Records**: 961
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202206 v4
- **Evidence**: Total rows: 24,095, Distinct: 20,472, Duplicates: 3,623
- **Affected Records**: 3,623
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202207 v4
- **Evidence**: Total rows: 34,430, Distinct: 29,796, Duplicates: 4,634
- **Affected Records**: 4,634
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202208 v4
- **Evidence**: Total rows: 23,384, Distinct: 19,691, Duplicates: 3,693
- **Affected Records**: 3,693
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202209 v4
- **Evidence**: Total rows: 19,628, Distinct: 17,690, Duplicates: 1,938
- **Affected Records**: 1,938
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202210 v4
- **Evidence**: Total rows: 33,270, Distinct: 26,672, Duplicates: 6,598
- **Affected Records**: 6,598
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202211 v4
- **Evidence**: Total rows: 17,616, Distinct: 15,046, Duplicates: 2,570
- **Affected Records**: 2,570
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202212 v4
- **Evidence**: Total rows: 27,367, Distinct: 25,355, Duplicates: 2,012
- **Affected Records**: 2,012
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202301 v4
- **Evidence**: Total rows: 19,557, Distinct: 17,465, Duplicates: 2,092
- **Affected Records**: 2,092
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202302 v4
- **Evidence**: Total rows: 14,827, Distinct: 13,701, Duplicates: 1,126
- **Affected Records**: 1,126
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202303 v4
- **Evidence**: Total rows: 17,183, Distinct: 15,778, Duplicates: 1,405
- **Affected Records**: 1,405
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202304 v4
- **Evidence**: Total rows: 16,751, Distinct: 15,232, Duplicates: 1,519
- **Affected Records**: 1,519
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202305 v4
- **Evidence**: Total rows: 17,230, Distinct: 15,410, Duplicates: 1,820
- **Affected Records**: 1,820
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202306 v4
- **Evidence**: Total rows: 21,577, Distinct: 18,690, Duplicates: 2,887
- **Affected Records**: 2,887
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202307 v4
- **Evidence**: Total rows: 20,972, Distinct: 18,316, Duplicates: 2,656
- **Affected Records**: 2,656
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202308 v4
- **Evidence**: Total rows: 20,805, Distinct: 16,773, Duplicates: 4,032
- **Affected Records**: 4,032
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202309 v4
- **Evidence**: Total rows: 21,758, Distinct: 18,388, Duplicates: 3,370
- **Affected Records**: 3,370
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202310 v4
- **Evidence**: Total rows: 20,934, Distinct: 17,253, Duplicates: 3,681
- **Affected Records**: 3,681
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202311 v4
- **Evidence**: Total rows: 16,119, Distinct: 13,678, Duplicates: 2,441
- **Affected Records**: 2,441
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202312 v4
- **Evidence**: Total rows: 25,760, Distinct: 24,260, Duplicates: 1,500
- **Affected Records**: 1,500
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202401 v4
- **Evidence**: Total rows: 19,115, Distinct: 17,948, Duplicates: 1,167
- **Affected Records**: 1,167
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202402 v4
- **Evidence**: Total rows: 13,675, Distinct: 12,781, Duplicates: 894
- **Affected Records**: 894
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202403 v4
- **Evidence**: Total rows: 15,232, Distinct: 14,180, Duplicates: 1,052
- **Affected Records**: 1,052
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202404 v4
- **Evidence**: Total rows: 17,813, Distinct: 16,343, Duplicates: 1,470
- **Affected Records**: 1,470
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202405 v4
- **Evidence**: Total rows: 18,403, Distinct: 16,859, Duplicates: 1,544
- **Affected Records**: 1,544
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202406 v4
- **Evidence**: Total rows: 21,097, Distinct: 18,856, Duplicates: 2,241
- **Affected Records**: 2,241
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202407 v4
- **Evidence**: Total rows: 17,724, Distinct: 15,508, Duplicates: 2,216
- **Affected Records**: 2,216
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202408 v4
- **Evidence**: Total rows: 21,044, Distinct: 16,919, Duplicates: 4,125
- **Affected Records**: 4,125
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202409 v4
- **Evidence**: Total rows: 20,311, Distinct: 17,434, Duplicates: 2,877
- **Affected Records**: 2,877
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202410 v4
- **Evidence**: Total rows: 18,598, Distinct: 15,685, Duplicates: 2,913
- **Affected Records**: 2,913
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202411 v4
- **Evidence**: Total rows: 17,965, Distinct: 15,737, Duplicates: 2,228
- **Affected Records**: 2,228
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202412 v4
- **Evidence**: Total rows: 23,916, Distinct: 21,858, Duplicates: 2,058
- **Affected Records**: 2,058
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202501 v4
- **Evidence**: Total rows: 22,259, Distinct: 20,813, Duplicates: 1,446
- **Affected Records**: 1,446
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202502 v5
- **Evidence**: Total rows: 15,604, Distinct: 14,209, Duplicates: 1,395
- **Affected Records**: 1,395
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202503 v5
- **Evidence**: Total rows: 22,061, Distinct: 20,018, Duplicates: 2,043
- **Affected Records**: 2,043
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202504 v5
- **Evidence**: Total rows: 24,088, Distinct: 21,827, Duplicates: 2,261
- **Affected Records**: 2,261
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202505 v5
- **Evidence**: Total rows: 26,415, Distinct: 23,541, Duplicates: 2,874
- **Affected Records**: 2,874
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202506 v5
- **Evidence**: Total rows: 19,947, Distinct: 17,820, Duplicates: 2,127
- **Affected Records**: 2,127
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202507 v5
- **Evidence**: Total rows: 22,640, Distinct: 20,558, Duplicates: 2,082
- **Affected Records**: 2,082
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202508 v5
- **Evidence**: Total rows: 18,253, Distinct: 16,302, Duplicates: 1,951
- **Affected Records**: 1,951
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202509 v5
- **Evidence**: Total rows: 120,540, Distinct: 105,963, Duplicates: 14,577
- **Affected Records**: 14,577
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202510 v5
- **Evidence**: Total rows: 12,407, Distinct: 10,733, Duplicates: 1,674
- **Affected Records**: 1,674
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202511 v5
- **Evidence**: Total rows: 19,357, Distinct: 16,829, Duplicates: 2,528
- **Affected Records**: 2,528
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202512 v4
- **Evidence**: Total rows: 29,908, Distinct: 26,702, Duplicates: 3,206
- **Affected Records**: 3,206
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202601 v3
- **Evidence**: Total rows: 37,597, Distinct: 33,186, Duplicates: 4,411
- **Affected Records**: 4,411
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202602 v3
- **Evidence**: Total rows: 16,627, Distinct: 15,067, Duplicates: 1,560
- **Affected Records**: 1,560
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202603 v2
- **Evidence**: Total rows: 21,531, Distinct: 20,002, Duplicates: 1,529
- **Affected Records**: 1,529
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202604 v2
- **Evidence**: Total rows: 15,312, Distinct: 14,095, Duplicates: 1,217
- **Affected Records**: 1,217
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202605 v2
- **Evidence**: Total rows: 17,105, Distinct: 15,787, Duplicates: 1,318
- **Affected Records**: 1,318
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202606 v4
- **Evidence**: Total rows: 16,271, Distinct: 14,318, Duplicates: 1,953
- **Affected Records**: 1,953
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202607 v2
- **Evidence**: Total rows: 16,521, Distinct: 14,591, Duplicates: 1,930
- **Affected Records**: 1,930
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

### : Separations.All
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Exact duplicate rows found in Separations 202608 v1
- **Evidence**: Total rows: 12,270, Distinct: 10,563, Duplicates: 1,707
- **Affected Records**: 1,707
- **Business Impact**: Inflates counts; may indicate data load issues
- **Recommended Action**: Investigate source of duplicates; deduplicate in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 5 - Exact row duplicate check per monthly file

## Missingness (8 issues)

### : Accessions.appointment_not_to_exceed_date
- **Severity**: Medium
- **Confidence**: Strong Evidence
- **Description**: High missingness (74.7%) - Conditional - High Missingness
- **Evidence**: Total nulls: 872,394 of 1,167,556 across 56 months. Std dev: 8.70%
- **Affected Records**: 872,394
- **Business Impact**: May affect aggregate reporting and analysis validity
- **Recommended Action**: Investigate root cause; document conditional missingness logic
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column monthly detail aggregation

### : Accessions.consolidated_statistical_area
- **Severity**: Medium
- **Confidence**: Strong Evidence
- **Description**: High missingness (54.1%) - Conditional - High Missingness
- **Evidence**: Total nulls: 631,970 of 1,167,556 across 56 months. Std dev: 8.95%
- **Affected Records**: 631,970
- **Business Impact**: May affect aggregate reporting and analysis validity
- **Recommended Action**: Investigate root cause; document conditional missingness logic
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column monthly detail aggregation

### : Accessions.consolidated_statistical_area_code
- **Severity**: Medium
- **Confidence**: Strong Evidence
- **Description**: High missingness (58.7%) - Conditional - High Missingness
- **Evidence**: Total nulls: 685,819 of 1,167,556 across 56 months. Std dev: 5.89%
- **Affected Records**: 685,819
- **Business Impact**: May affect aggregate reporting and analysis validity
- **Recommended Action**: Investigate root cause; document conditional missingness logic
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column monthly detail aggregation

### : Accessions.pathways_group
- **Severity**: High
- **Confidence**: Strong Evidence
- **Description**: High missingness (96.3%) - Conditional - High Missingness
- **Evidence**: Total nulls: 1,124,597 of 1,167,556 across 56 months. Std dev: 2.98%
- **Affected Records**: 1,124,597
- **Business Impact**: May affect aggregate reporting and analysis validity
- **Recommended Action**: Investigate root cause; document conditional missingness logic
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column monthly detail aggregation

### : Employment.consolidated_statistical_area
- **Severity**: Medium
- **Confidence**: Strong Evidence
- **Description**: High missingness (52.4%) - Conditional - High Missingness
- **Evidence**: Total nulls: 64,450,941 of 123,078,484 across 56 months. Std dev: 4.86%
- **Affected Records**: 64,450,941
- **Business Impact**: May affect aggregate reporting and analysis validity
- **Recommended Action**: Investigate root cause; document conditional missingness logic
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column monthly detail aggregation

### : Employment.consolidated_statistical_area_code
- **Severity**: Medium
- **Confidence**: Strong Evidence
- **Description**: High missingness (56.5%) - Structural - Consistently High
- **Evidence**: Total nulls: 69,502,593 of 123,078,484 across 56 months. Std dev: 0.69%
- **Affected Records**: 69,502,593
- **Business Impact**: May affect aggregate reporting and analysis validity
- **Recommended Action**: Investigate root cause; document conditional missingness logic
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column monthly detail aggregation

### : Separations.appointment_not_to_exceed_date
- **Severity**: High
- **Confidence**: Strong Evidence
- **Description**: High missingness (81.8%) - Conditional - High Missingness
- **Evidence**: Total nulls: 1,015,007 of 1,240,407 across 56 months. Std dev: 6.63%
- **Affected Records**: 1,015,007
- **Business Impact**: May affect aggregate reporting and analysis validity
- **Recommended Action**: Investigate root cause; document conditional missingness logic
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column monthly detail aggregation

### : Separations.consolidated_statistical_area_code
- **Severity**: Medium
- **Confidence**: Strong Evidence
- **Description**: High missingness (56.2%) - Conditional - High Missingness
- **Evidence**: Total nulls: 697,696 of 1,240,407 across 56 months. Std dev: 6.15%
- **Affected Records**: 697,696
- **Business Impact**: May affect aggregate reporting and analysis validity
- **Recommended Action**: Investigate root cause; document conditional missingness logic
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column monthly detail aggregation

## Numerical Anomaly (6 issues)

### : Accessions.length_of_service_years
- **Severity**: High
- **Confidence**: Strong Evidence
- **Description**: High outlier rate (21.01%) using IQR method
- **Evidence**: Total: 1,158,540, Outliers: 243,402, Extreme: 213,736 (18.45%)
- **Affected Records**: 243,402
- **Business Impact**: May indicate skewed distribution, data issues, or inappropriate outlier method
- **Recommended Action**: Review distribution context; consider alternative outlier methods (MAD, percentile-based)
- **Requires Confirmation**: True
- **Source**: Phase 4 - Outlier analysis (IQR method)

### : Accessions.length_of_service_years
- **Severity**: High
- **Confidence**: Confirmed
- **Description**: Negative service years: 7 records (0.00%)
- **Evidence**: Min value: -10.0, Negative count: 7
- **Affected Records**: 7
- **Business Impact**: Negative service years are logically invalid
- **Recommended Action**: Investigate data entry/calculation errors; verify with source system
- **Requires Confirmation**: True
- **Source**: Phase 4 - Numerical profiling

### : Accessions.length_of_service_years
- **Severity**: Medium
- **Confidence**: Confirmed
- **Description**: Zero-inflated distribution: 71.8% zeros (new hires with 0 service)
- **Evidence**: Q1=0, Q3=0.8, IQR=0.8; IQR method produces 21% outlier rate
- **Affected Records**: 
- **Business Impact**: IQR outlier method inappropriate for zero-inflated data; zeros are valid (new hires)
- **Recommended Action**: Document zero-inflation; use percentile-based or MAD methods for outlier detection
- **Requires Confirmation**: False
- **Source**: Phase 4/5 - Outlier investigation for Accessions.length_of_service_years

### : Accessions.annualized_adjusted_basic_pay
- **Severity**: Low
- **Confidence**: Confirmed
- **Description**: Highly skewed distribution (skewness=2.16)
- **Evidence**: Skewness: 2.16, Kurtosis: 7.0709, CV: 0.7249
- **Affected Records**: 
- **Business Impact**: Skewed distributions affect mean-based statistics; median preferred
- **Recommended Action**: Use median/IQR for central tendency; document skewness
- **Requires Confirmation**: False
- **Source**: Phase 4 - Distribution analysis

### : Accessions.length_of_service_years
- **Severity**: Low
- **Confidence**: Confirmed
- **Description**: Highly skewed distribution (skewness=8.91)
- **Evidence**: Skewness: 8.91, Kurtosis: 100.5521, CV: 3.5487
- **Affected Records**: 
- **Business Impact**: Skewed distributions affect mean-based statistics; median preferred
- **Recommended Action**: Use median/IQR for central tendency; document skewness
- **Requires Confirmation**: False
- **Source**: Phase 4 - Distribution analysis

### : Separations.length_of_service_years
- **Severity**: Low
- **Confidence**: Confirmed
- **Description**: Highly skewed distribution (skewness=4.40)
- **Evidence**: Skewness: 4.40, Kurtosis: 184.4804, CV: 1.2281
- **Affected Records**: 
- **Business Impact**: Skewed distributions affect mean-based statistics; median preferred
- **Recommended Action**: Use median/IQR for central tendency; document skewness
- **Requires Confirmation**: False
- **Source**: Phase 4 - Distribution analysis

## Schema/Data Type (36 issues)

### : Accessions.accession_category_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: accession_category_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.agency_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: agency_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.agency_subelement_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: agency_subelement_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Cross-Dataset.annualized_adjusted_basic_pay
- **Severity**: Medium
- **Confidence**: Confirmed
- **Description**: Column has different data types across datasets: DOUBLE, BIGINT
- **Evidence**: Types: DOUBLE, BIGINT in datasets: Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May cause join/merge issues; indicates schema evolution
- **Recommended Action**: Document type differences; standardize in downstream processing
- **Requires Confirmation**: False
- **Source**: Phase 1/5 - Column inventory cross-dataset comparison

### : Accessions, Employment, Separations.appointment_type_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: appointment_type_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.bargaining_unit_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: bargaining_unit_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.consolidated_statistical_area
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: consolidated_statistical_area
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.consolidated_statistical_area_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: consolidated_statistical_area_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.core_based_statistical_area_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: core_based_statistical_area_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.department_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: department_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.duty_station_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: duty_station_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.duty_station_country
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: duty_station_country
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.duty_station_country_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: duty_station_country_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.duty_station_county
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: duty_station_county
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.duty_station_county_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: duty_station_county_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.duty_station_state_country_territory_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: duty_station_state_country_territory_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.education_level_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: education_level_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.flsa_category_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: flsa_category_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.grade
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: grade
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.locality_pay_area
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: locality_pay_area
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.locality_pay_area_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: locality_pay_area_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.occupational_category_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: occupational_category_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.occupational_group_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: occupational_group_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.occupational_series_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: occupational_series_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.pay_basis
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: pay_basis
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.pay_basis_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: pay_basis_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.pay_plan
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: pay_plan
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.pay_plan_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: pay_plan_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.personnel_office_identifier_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: personnel_office_identifier_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.position_occupied_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: position_occupied_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.step_or_rate_type
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: step_or_rate_type
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.step_or_rate_type_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: step_or_rate_type_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.supervisory_status_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: supervisory_status_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.tenure_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: tenure_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Accessions, Employment, Separations.work_schedule_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: work_schedule_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Accessions, Employment, Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

### : Separations.separation_category_code
- **Severity**: Low
- **Confidence**: Potential
- **Description**: Potential numeric column stored as VARCHAR: separation_category_code
- **Evidence**: Column name suggests numeric but type is VARCHAR across Separations
- **Affected Records**: 
- **Business Impact**: May require casting for numerical operations
- **Recommended Action**: Verify if values are actually codes/identifiers vs measures
- **Requires Confirmation**: True
- **Source**: Phase 1/5 - Column inventory analysis

## Temporal Anomaly (49 issues)

### : Accessions.annualized_adjusted_basic_pay
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202601 (21.3%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.annualized_adjusted_basic_pay
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden count change >50% MoM: 202301 (59.8%)
- **Evidence**: Month-over-month record count change detected
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, data load issue, or population shift
- **Recommended Action**: Investigate data collection/reporting for affected month
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.annualized_adjusted_basic_pay
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden count change >50% MoM: 202502 (-78.5%)
- **Evidence**: Month-over-month record count change detected
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, data load issue, or population shift
- **Recommended Action**: Investigate data collection/reporting for affected month
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.annualized_adjusted_basic_pay
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden count change >50% MoM: 202504 (62.6%)
- **Evidence**: Month-over-month record count change detected
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, data load issue, or population shift
- **Recommended Action**: Investigate data collection/reporting for affected month
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.annualized_adjusted_basic_pay
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202212 (39.8%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.annualized_adjusted_basic_pay
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202312 (40.0%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.annualized_adjusted_basic_pay
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202412 (32.3%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.annualized_adjusted_basic_pay
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202512 (31.6%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.annualized_adjusted_basic_pay
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden count change >50% MoM: 202206 (74.9%)
- **Evidence**: Month-over-month record count change detected
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, data load issue, or population shift
- **Recommended Action**: Investigate data collection/reporting for affected month
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.annualized_adjusted_basic_pay
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden count change >50% MoM: 202210 (143.6%)
- **Evidence**: Month-over-month record count change detected
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, data load issue, or population shift
- **Recommended Action**: Investigate data collection/reporting for affected month
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.annualized_adjusted_basic_pay
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden count change >50% MoM: 202503 (52.6%)
- **Evidence**: Month-over-month record count change detected
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, data load issue, or population shift
- **Recommended Action**: Investigate data collection/reporting for affected month
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202205 (-22.8%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202207 (158.3%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202208 (20.5%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202210 (-53.0%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202307 (20.4%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202401 (-27.7%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202402 (29.9%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202408 (23.5%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202409 (144.5%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202410 (46.2%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202503 (-51.2%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202504 (-51.1%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202508 (20.8%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202509 (136.2%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202511 (-45.1%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202602 (57.8%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden count change >50% MoM: 202207 (60.5%)
- **Evidence**: Month-over-month record count change detected
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, data load issue, or population shift
- **Recommended Action**: Investigate data collection/reporting for affected month
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden count change >50% MoM: 202301 (57.1%)
- **Evidence**: Month-over-month record count change detected
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, data load issue, or population shift
- **Recommended Action**: Investigate data collection/reporting for affected month
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden count change >50% MoM: 202502 (-56.7%)
- **Evidence**: Month-over-month record count change detected
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, data load issue, or population shift
- **Recommended Action**: Investigate data collection/reporting for affected month
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202212 (100.7%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202301 (-38.7%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202312 (93.4%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202401 (-24.8%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202409 (55.7%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202412 (58.4%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202501 (-31.6%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202509 (27.1%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202510 (-27.8%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden mean change >20% MoM: 202512 (66.3%)
- **Evidence**: Month-over-month change detected in temporal trend analysis
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, population shift, or data issue
- **Recommended Action**: Investigate context of reporting period; verify with domain knowledge
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden count change >50% MoM: 202206 (50.1%)
- **Evidence**: Month-over-month record count change detected
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, data load issue, or population shift
- **Recommended Action**: Investigate data collection/reporting for affected month
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden count change >50% MoM: 202210 (69.5%)
- **Evidence**: Month-over-month record count change detected
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, data load issue, or population shift
- **Recommended Action**: Investigate data collection/reporting for affected month
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.length_of_service_years
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden count change >50% MoM: 202212 (55.4%)
- **Evidence**: Month-over-month record count change detected
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, data load issue, or population shift
- **Recommended Action**: Investigate data collection/reporting for affected month
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.count
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden count change >50% MoM: 202207 (60.5%)
- **Evidence**: Month-over-month record count change detected
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, data load issue, or population shift
- **Recommended Action**: Investigate data collection/reporting for affected month
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.count
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden count change >50% MoM: 202301 (57.1%)
- **Evidence**: Month-over-month record count change detected
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, data load issue, or population shift
- **Recommended Action**: Investigate data collection/reporting for affected month
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Accessions.count
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden count change >50% MoM: 202502 (-56.3%)
- **Evidence**: Month-over-month record count change detected
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, data load issue, or population shift
- **Recommended Action**: Investigate data collection/reporting for affected month
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.count
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden count change >50% MoM: 202206 (50.1%)
- **Evidence**: Month-over-month record count change detected
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, data load issue, or population shift
- **Recommended Action**: Investigate data collection/reporting for affected month
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.count
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden count change >50% MoM: 202210 (69.5%)
- **Evidence**: Month-over-month record count change detected
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, data load issue, or population shift
- **Recommended Action**: Investigate data collection/reporting for affected month
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

### : Separations.count
- **Severity**: Medium
- **Confidence**: Potential
- **Description**: Sudden count change >50% MoM: 202212 (55.4%)
- **Evidence**: Month-over-month record count change detected
- **Affected Records**: 
- **Business Impact**: May indicate reporting change, data load issue, or population shift
- **Recommended Action**: Investigate data collection/reporting for affected month
- **Requires Confirmation**: True
- **Source**: Phase 4 - Temporal trend analysis

## Missingness Assessment Summary
- **Structural - Consistently High**: 80 columns
- **None**: 73 columns
- **Conditional - Moderate Missingness**: 36 columns
- **Low - Minor Missingness**: 10 columns
- **Conditional - High Missingness**: 7 columns
- **Variable - Fluctuating**: 3 columns
- **Structural - All Null**: 1 columns