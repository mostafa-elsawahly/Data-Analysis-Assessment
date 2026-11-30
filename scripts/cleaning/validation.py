#!/usr/bin/env python
"""
Validation module for Phase 6 Data Cleaning Pipeline.

Performs pre- and post-cleaning validation checks.
"""

from typing import Dict, List, Optional, Any, Tuple
from pathlib import Path
import pandas as pd
import duckdb
from datetime import datetime

import sys
sys.path.insert(0, str(Path(__file__).parent))
from utils import (get_duckdb_connection, count_rows, count_distinct_rows,
                   get_null_counts, get_numeric_stats, validate_schema,
                   get_expected_columns, write_json_report, append_csv_report,
                   CLEANED_DIR, REPORTS_DIR)


# ============================================================
# PRE-CLEANING BASELINE
# ============================================================

def capture_pre_cleaning_baseline(dataset: str, year: int, month: int, version: int,
                                   raw_file: Path, con: duckdb.DuckDBPyConnection) -> Dict:
    """Capture baseline metrics before cleaning."""
    expected_cols = get_expected_columns(dataset)

    # Schema validation
    schema_check = validate_schema(con, raw_file, expected_cols)

    # Row counts
    total_rows = count_rows(con, raw_file)
    distinct_rows = count_distinct_rows(con, raw_file)
    duplicate_rows = total_rows - distinct_rows

    # Null counts for key columns (dataset-specific)
    common_key_columns = ['length_of_service_years', 'annualized_adjusted_basic_pay',
                          'consolidated_statistical_area', 'consolidated_statistical_area_code',
                          'core_based_statistical_area', 'core_based_statistical_area_code',
                          'duty_station_city', 'duty_station_code', 'duty_station_county',
                          'duty_station_county_code', 'duty_station_country',
                          'duty_station_country_code', 'duty_station_state_country_territory_code',
                          'locality_pay_area', 'locality_pay_area_code']

    dataset_specific = {
        'Accessions': ['appointment_not_to_exceed_date', 'pathways_group'],
        'Separations': [],
        'Employment': []
    }

    key_columns = common_key_columns + dataset_specific.get(dataset, [])
    null_counts = get_null_counts(con, raw_file, key_columns)

    # Numeric stats
    numeric_columns = ['length_of_service_years', 'annualized_adjusted_basic_pay']
    numeric_stats = get_numeric_stats(con, raw_file, numeric_columns)

    # Check for negative service years in raw data (for Accessions)
    negative_service_years_raw = 0
    if dataset == 'Accessions':
        negative_service_years_raw = con.execute(f"""
            SELECT COUNT(*) FROM read_parquet('{raw_file}')
            WHERE "length_of_service_years" < 0
        """).fetchone()[0]

    return {
        'dataset': dataset,
        'year': year,
        'month': month,
        'version': version,
        'source_file': raw_file.name,
        'total_rows': total_rows,
        'distinct_rows': distinct_rows,
        'duplicate_rows': duplicate_rows,
        'duplicate_pct': round(duplicate_rows / total_rows * 100, 2) if total_rows > 0 else 0,
        'schema_valid': schema_check['valid'],
        'schema_missing_columns': schema_check['missing_columns'],
        'schema_extra_columns': schema_check['extra_columns'],
        'null_counts': null_counts,
        'numeric_stats': numeric_stats,
        'negative_service_years_raw': negative_service_years_raw,
        'timestamp': datetime.now().isoformat()
    }


# ============================================================
# POST-CLEANING VALIDATION
# ============================================================

def validate_cleaned_file(dataset: str, year: int, month: int, version: int,
                           cleaned_file: Path, con: duckdb.DuckDBPyConnection,
                           pre_baseline: Dict) -> Dict:
    """Validate cleaned file against expectations and baseline."""
    expected_cols = get_expected_columns(dataset)
    # Add new columns from cleaning rules - dataset specific
    added_columns = [
        'source_file', 'source_month', 'source_version',  # CLN-016 (all datasets)
        'pay_zero_indicator',  # CLN-014 (all datasets)
        'consolidated_statistical_area_missing', 'consolidated_statistical_area_code_missing',
        'core_based_statistical_area_missing', 'core_based_statistical_area_code_missing',
        'duty_station_city_missing', 'duty_station_code_missing', 'duty_station_county_missing',
        'duty_station_county_code_missing', 'duty_station_country_missing',
        'duty_station_country_code_missing', 'duty_station_state_country_territory_code_missing',
        'locality_pay_area_missing', 'locality_pay_area_code_missing',  # CLN-013 (all datasets)
    ]

    # Dataset-specific added columns
    if dataset == 'Accessions':
        added_columns.extend([
            'length_of_service_years_raw', 'length_of_service_years',  # CLN-001
            'pay_temporal_flag', 'los_temporal_flag',  # CLN-008/009
            'appt_not_to_exceed_missing', 'pathways_group_missing',  # CLN-011/012
        ])
    elif dataset == 'Separations':
        added_columns.extend([
            'count_temporal_flag',  # CLN-010
            'los_extreme_flag',  # CLN-018
        ])
    # Employment only gets common columns (no dataset-specific rules)

    all_expected = expected_cols + added_columns

    results = {
        'dataset': dataset,
        'year': year,
        'month': month,
        'version': version,
        'cleaned_file': cleaned_file.name,
        'checks': {}
    }

    # 1. Schema validation
    schema_check = validate_schema(con, cleaned_file, all_expected)
    results['checks']['schema'] = {
        'valid': schema_check['valid'],
        'missing_columns': schema_check['missing_columns'],
        'extra_columns': schema_check['extra_columns'],
        'expected_count': len(all_expected),
        'actual_count': schema_check['actual_count']
    }

    # 2. Row counts
    cleaned_rows = count_rows(con, cleaned_file)
    cleaned_distinct = count_distinct_rows(con, cleaned_file)
    results['checks']['row_counts'] = {
        'pre_total': pre_baseline['total_rows'],
        'pre_distinct': pre_baseline['distinct_rows'],
        'pre_duplicates': pre_baseline['duplicate_rows'],
        'post_total': cleaned_rows,
        'post_distinct': cleaned_distinct,
        'post_duplicates': cleaned_rows - cleaned_distinct,
        'rows_removed': pre_baseline['total_rows'] - cleaned_rows,
        'dedup_effective': (pre_baseline['duplicate_rows'] > 0) and (cleaned_rows - cleaned_distinct == 0)
    }

    # 3. Negative service years check (CLN-001)
    if dataset == 'Accessions':
        neg_check = con.execute(f"""
            SELECT COUNT(*) FROM read_parquet('{cleaned_file}')
            WHERE "length_of_service_years" < 0
        """).fetchone()[0]
        raw_preserved = con.execute(f"""
            SELECT COUNT(*) FROM read_parquet('{cleaned_file}')
            WHERE "length_of_service_years_raw" < 0
        """).fetchone()[0]
        # Get expected negatives from pre-baseline for this specific month
        expected_raw_negatives = pre_baseline.get('negative_service_years_raw', 0)
        results['checks']['negative_service_years'] = {
            'cleaned_column_negatives': neg_check,
            'raw_column_preserved_negatives': raw_preserved,
            'expected_raw_negatives': expected_raw_negatives,
            'pass': neg_check == 0 and raw_preserved == expected_raw_negatives
        }

    # 4. Pay dtype check (CLN-002)
    pay_type = con.execute(f"""
        SELECT typeof("annualized_adjusted_basic_pay") FROM read_parquet('{cleaned_file}') LIMIT 1
    """).fetchone()[0]
    results['checks']['pay_dtype'] = {
        'actual_type': pay_type,
        'expected_type': 'DOUBLE',
        'pass': pay_type == 'DOUBLE'
    }

    # 5. Traceability columns (CLN-016)
    trace_cols = ['source_file', 'source_month', 'source_version']
    trace_checks = {}
    for col in trace_cols:
        nulls = con.execute(f'SELECT SUM(CASE WHEN "{col}" IS NULL THEN 1 ELSE 0 END) FROM read_parquet(\'{cleaned_file}\')').fetchone()[0]
        trace_checks[col] = {'nulls': nulls, 'pass': nulls == 0}
    results['checks']['traceability'] = trace_checks

    # 6. Indicator columns are boolean (CLN-008/009/010/011/012/013/014/018)
    # Only check indicator columns that were actually added for this dataset
    if dataset == 'Accessions':
        indicator_cols = [c for c in added_columns if c.endswith('_missing') or c.endswith('_indicator') or c.endswith('_flag')]
    elif dataset == 'Separations':
        indicator_cols = [c for c in added_columns if c.endswith('_missing') or c.endswith('_indicator') or c.endswith('_flag')]
    else:  # Employment
        indicator_cols = [c for c in added_columns if c.endswith('_missing') or c.endswith('_indicator')]

    indicator_checks = {}
    for col in indicator_cols:
        try:
            distinct_vals = con.execute(f'SELECT DISTINCT "{col}" FROM read_parquet(\'{cleaned_file}\') LIMIT 10').fetchall()
            vals = [v[0] for v in distinct_vals]
            # Check if all values are boolean-like or flag values
            valid_values = [True, False, 'true', 'false', 'normal', 'sudden_mean_change', 'sudden_count_change']
            is_boolean = all(v in valid_values for v in vals)
            indicator_checks[col] = {'distinct_values': vals, 'pass': is_boolean}
        except Exception as e:
            indicator_checks[col] = {'distinct_values': [], 'pass': False, 'error': str(e)}
    results['checks']['indicators'] = indicator_checks

    # 7. Numeric ranges preserved (except CLN-001 NULLs)
    numeric_cols = ['annualized_adjusted_basic_pay']
    if dataset == 'Separations':
        numeric_cols.append('length_of_service_years')
    elif dataset == 'Employment':
        numeric_cols.append('length_of_service_years')

    range_checks = {}
    for col in numeric_cols:
        pre_min = pre_baseline['numeric_stats'].get(col, {}).get('min')
        pre_max = pre_baseline['numeric_stats'].get(col, {}).get('max')
        post_min = con.execute(f'SELECT MIN("{col}") FROM read_parquet(\'{cleaned_file}\')').fetchone()[0]
        post_max = con.execute(f'SELECT MAX("{col}") FROM read_parquet(\'{cleaned_file}\')').fetchone()[0]

        # For length_of_service_years in Accessions, min should be >= 0 (or NULL)
        if dataset == 'Accessions' and col == 'length_of_service_years':
            range_checks[col] = {
                'pre_min': pre_min,
                'pre_max': pre_max,
                'post_min': post_min,
                'post_max': post_max,
                'pass': (post_min is None or post_min >= 0) and post_max == pre_max
            }
        else:
            range_checks[col] = {
                'pre_min': pre_min,
                'pre_max': pre_max,
                'post_min': post_min,
                'post_max': post_max,
                'pass': post_min == pre_min and post_max == pre_max
            }
    results['checks']['numeric_ranges'] = range_checks

    # 8. Overall pass/fail
    checks = [
        results['checks']['schema']['valid'],
        results['checks']['row_counts']['dedup_effective'] or pre_baseline['duplicate_rows'] == 0,
        results['checks'].get('negative_service_years', {}).get('pass', True),
        results['checks']['pay_dtype']['pass'],
    ]
    checks.extend(v['pass'] for v in results['checks']['traceability'].values())
    checks.extend(v['pass'] for v in results['checks']['indicators'].values())
    checks.extend(v['pass'] for v in results['checks']['numeric_ranges'].values())
    all_pass = all(checks)
    results['overall_pass'] = all_pass

    return results


# ============================================================
# AGGREGATE VALIDATION REPORTS
# ============================================================

def generate_cleaning_summary(pre_baselines: List[Dict], post_validations: List[Dict]) -> pd.DataFrame:
    """Generate summary DataFrame of cleaning results."""
    summary_rows = []

    for pre, post in zip(pre_baselines, post_validations):
        summary_rows.append({
            'dataset': pre['dataset'],
            'year': pre['year'],
            'month': pre['month'],
            'version': pre['version'],
            'source_file': pre['source_file'],
            'cleaned_file': post['cleaned_file'],
            'pre_total_rows': pre['total_rows'],
            'pre_distinct_rows': pre['distinct_rows'],
            'pre_duplicate_rows': pre['duplicate_rows'],
            'pre_duplicate_pct': pre['duplicate_pct'],
            'post_total_rows': post['checks']['row_counts']['post_total'],
            'post_distinct_rows': post['checks']['row_counts']['post_distinct'],
            'post_duplicate_rows': post['checks']['row_counts']['post_duplicates'],
            'rows_removed': post['checks']['row_counts']['rows_removed'],
            'schema_valid': post['checks']['schema']['valid'],
            'negative_service_years_fixed': post['checks'].get('negative_service_years', {}).get('pass', True),
            'pay_dtype_standardized': post['checks']['pay_dtype']['pass'],
            'traceability_complete': all(v['pass'] for v in post['checks']['traceability'].values()),
            'indicators_valid': all(v['pass'] for v in post['checks']['indicators'].values()),
            'numeric_ranges_preserved': all(v['pass'] for v in post['checks']['numeric_ranges'].values()),
            'overall_pass': post['overall_pass']
        })

    return pd.DataFrame(summary_rows)


def generate_validation_details(post_validations: List[Dict]) -> pd.DataFrame:
    """Generate detailed validation checks DataFrame."""
    detail_rows = []

    for post in post_validations:
        base = {
            'dataset': post['dataset'],
            'year': post['year'],
            'month': post['month'],
            'version': post['version'],
            'cleaned_file': post['cleaned_file']
        }

        # Schema checks
        for col in post['checks']['schema']['missing_columns']:
            detail_rows.append({**base, 'check': 'schema_missing_column', 'detail': col, 'pass': False})
        for col in post['checks']['schema']['extra_columns']:
            detail_rows.append({**base, 'check': 'schema_extra_column', 'detail': col, 'pass': False})
        if not post['checks']['schema']['valid']:
            detail_rows.append({**base, 'check': 'schema_overall', 'detail': 'FAIL', 'pass': False})
        else:
            detail_rows.append({**base, 'check': 'schema_overall', 'detail': 'PASS', 'pass': True})

        # Row count checks
        rc = post['checks']['row_counts']
        detail_rows.append({**base, 'check': 'deduplication', 'detail': f"Removed {rc['rows_removed']} rows", 'pass': rc['dedup_effective'] or rc['pre_duplicates'] == 0})

        # Negative service years
        if 'negative_service_years' in post['checks']:
            nsv = post['checks']['negative_service_years']
            detail_rows.append({**base, 'check': 'negative_service_years', 'detail': f"Cleaned: {nsv['cleaned_column_negatives']}, Raw preserved: {nsv['raw_column_preserved_negatives']}", 'pass': nsv['pass']})

        # Pay dtype
        pdc = post['checks']['pay_dtype']
        detail_rows.append({**base, 'check': 'pay_dtype', 'detail': f"Type: {pdc['actual_type']}", 'pass': pdc['pass']})

        # Traceability
        for col, tc in post['checks']['traceability'].items():
            detail_rows.append({**base, 'check': f'traceability_{col}', 'detail': f"Nulls: {tc['nulls']}", 'pass': tc['pass']})

        # Indicators
        for col, ic in post['checks']['indicators'].items():
            detail_rows.append({**base, 'check': f'indicator_{col}', 'detail': f"Values: {ic['distinct_values']}", 'pass': ic['pass']})

        # Numeric ranges
        for col, nc in post['checks']['numeric_ranges'].items():
            detail_rows.append({**base, 'check': f'numeric_range_{col}', 'detail': f"Pre:[{nc['pre_min']},{nc['pre_max']}] Post:[{nc['post_min']},{nc['post_max']}]", 'pass': nc['pass']})

        # Overall
        detail_rows.append({**base, 'check': 'overall', 'detail': 'PASS' if post['overall_pass'] else 'FAIL', 'pass': post['overall_pass']})

    return pd.DataFrame(detail_rows)


def write_validation_results(summary_df: pd.DataFrame, detail_df: pd.DataFrame,
                              pre_baselines: List[Dict], post_validations: List[Dict]):
    """Write all validation output files."""
    # Summary CSV
    summary_path = REPORTS_DIR / "cleaning_summary.csv"
    summary_df.to_csv(summary_path, index=False)

    # Detail CSV
    detail_path = REPORTS_DIR / "cleaning_validation.csv"
    detail_df.to_csv(detail_path, index=False)

    # Validation results JSON
    overall_pass = all(p['overall_pass'] for p in post_validations)
    total_pre_rows = sum(p['total_rows'] for p in pre_baselines)
    total_post_rows = sum(p['checks']['row_counts']['post_total'] for p in post_validations)
    total_removed = total_pre_rows - total_post_rows

    val_results = {
        'timestamp': datetime.now().isoformat(),
        'overall_pass': overall_pass,
        'datasets_processed': list(set(p['dataset'] for p in pre_baselines)),
        'months_processed': len(pre_baselines),
        'total_pre_rows': total_pre_rows,
        'total_post_rows': total_post_rows,
        'total_rows_removed': total_removed,
        'removal_pct': round(total_removed / total_pre_rows * 100, 2) if total_pre_rows > 0 else 0,
        'per_dataset_summary': summary_df.groupby('dataset').agg({
            'pre_total_rows': 'sum',
            'post_total_rows': 'sum',
            'rows_removed': 'sum',
            'overall_pass': 'all'
        }).to_dict('index'),
        'checks_passed': int(detail_df[detail_df['pass'] == True].shape[0]),
        'checks_failed': int(detail_df[detail_df['pass'] == False].shape[0])
    }

    write_json_report(val_results, REPORTS_DIR / "validation_results.json")

    # Markdown report
    md_lines = [
        "# Phase 6: Data Cleaning Validation Report",
        f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"\n## Overall Status: {'PASS' if overall_pass else 'FAIL'}",
        f"\n## Summary",
        f"- **Datasets**: {', '.join(val_results['datasets_processed'])}",
        f"- **Months Processed**: {val_results['months_processed']}",
        f"- **Total Pre-Cleaning Rows**: {total_pre_rows:,}",
        f"- **Total Post-Cleaning Rows**: {total_post_rows:,}",
        f"- **Total Rows Removed**: {total_removed:,} ({val_results['removal_pct']:.2f}%)",
        f"- **Checks Passed**: {val_results['checks_passed']}",
        f"- **Checks Failed**: {val_results['checks_failed']}",
        "\n## Per-Dataset Summary"
    ]

    for ds, stats in val_results['per_dataset_summary'].items():
        md_lines.append(f"\n### {ds}")
        md_lines.append(f"- Pre-cleaning rows: {stats['pre_total_rows']:,}")
        md_lines.append(f"- Post-cleaning rows: {stats['post_total_rows']:,}")
        md_lines.append(f"- Rows removed: {stats['rows_removed']:,} ({stats['rows_removed']/stats['pre_total_rows']*100:.2f}%)")
        md_lines.append(f"- All checks passed: {stats['overall_pass']}")

    md_lines.append("\n## Failed Checks Detail")
    failed = detail_df[detail_df['pass'] == False]
    if len(failed) > 0:
        for _, row in failed.iterrows():
            md_lines.append(f"- **{row['dataset']} {row['year']}{row['month']:02d}**: {row['check']} - {row['detail']}")
    else:
        md_lines.append("\nNo failed checks.")

    md_path = REPORTS_DIR / "CLEANING_REPORT.md"
    md_path.write_text("\n".join(md_lines), encoding='utf-8')

    print(f"Validation reports written to {REPORTS_DIR}")