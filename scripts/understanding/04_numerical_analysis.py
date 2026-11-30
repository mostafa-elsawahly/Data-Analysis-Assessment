#!/usr/bin/env python
"""
Phase 4: Numerical Analysis of OPM Federal Workforce Data.

This script performs comprehensive numerical analysis across all three datasets
(Employment, Accessions, Separations) using DuckDB for memory-efficient processing.
"""

import os
import sys
import logging
import json
import pickle
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Tuple, Optional, Any
from collections import defaultdict

import pandas as pd
import numpy as np
import duckdb
from scipy import stats

# ============================================================
# CONFIGURATION
# ============================================================

PROJECT_ROOT = Path(r"E:\step one")
COLUMNS_BY_DATASET_CSV = PROJECT_ROOT / "reports" / "columns_by_dataset.csv"
FILE_INVENTORY_CSV = PROJECT_ROOT / "reports" / "file_inventory.csv"

OUTPUT_DIR = PROJECT_ROOT / "reports" / "numerical_analysis"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

HTML_DIR = PROJECT_ROOT / "reports" / "html"
HTML_DIR.mkdir(parents=True, exist_ok=True)

LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

CACHE_DIR = PROJECT_ROOT / "cache" / "phase3_parquet"
CACHE_DIR.mkdir(parents=True, exist_ok=True)

AUTHORITATIVE_VERSIONS_CSV = PROJECT_ROOT / "reports" / "profiling" / "aggregated" / "authoritative_file_versions.csv"

# ============================================================
# NUMERICAL COLUMN CLASSIFICATION
# Based on data dictionary and columns_by_dataset.csv
# ============================================================

# Continuous numerical measures (actual quantities with business meaning)
CONTINUOUS_MEASURES = {
    "annualized_adjusted_basic_pay": {
        "type": "continuous",
        "description": "Basic pay annualized and adjusted for locality pay (dollars)",
        "unit": "USD",
        "datasets": ["Employment", "Accessions", "Separations"],
        "note": "Employment/Separations: BIGINT (dollars); Accessions: DOUBLE"
    },
    "length_of_service_years": {
        "type": "continuous",
        "description": "Total creditable federal civilian service in years",
        "unit": "years",
        "datasets": ["Employment", "Accessions", "Separations"],
        "note": "Decimal years, 0.0 to 50+"
    },
}

# Discrete numerical measures (counts, integers with business meaning)
DISCRETE_MEASURES = {
    "count": {
        "type": "discrete",
        "description": "Record count/weight (typically 1 for microdata)",
        "unit": "count",
        "datasets": ["Employment", "Accessions", "Separations"],
        "note": "Positive integer, usually 1"
    },
}

# Temporal identifiers (not measures, but numerical)
TEMPORAL_IDENTIFIERS = {
    "data_year": {
        "type": "temporal_identifier",
        "description": "Calendar year of data snapshot (2022-2026)",
        "datasets": ["Employment", "Accessions", "Separations"]
    },
    "data_month": {
        "type": "temporal_identifier",
        "description": "Calendar month of data snapshot (1-12)",
        "datasets": ["Employment", "Accessions", "Separations"]
    },
}

# Date/time fields (temporal, not numerical measures)
DATE_TIME_FIELDS = {
    "appointment_not_to_exceed_date": {
        "type": "datetime",
        "description": "NTE date for temporary/term appointments",
        "datasets": ["Accessions", "Separations"]
    },
    "service_computation_date_leave": {
        "type": "datetime",
        "description": "SCD for leave accrual calculation",
        "datasets": ["Employment", "Accessions", "Separations"]
    },
}

# Numeric codes/identifiers that MUST NOT be treated as measures
# These are in VARCHAR in the data but conceptually numeric
NUMERIC_CODES = {
    "agency_code", "agency_subelement_code", "department_code",
    "duty_station_code", "duty_station_county_code", "duty_station_country_code",
    "duty_station_state_country_territory_code", "core_based_statistical_area_code",
    "consolidated_statistical_area_code", "locality_pay_area_code",
    "occupational_series_code", "occupational_group_code", "occupational_category_code",
    "pay_plan_code", "pay_basis_code", "step_or_rate_type_code",
    "appointment_type_code", "tenure_code", "work_schedule_code",
    "supervisory_status_code", "flsa_category_code", "bargaining_unit_code",
    "bargaining_unit_status_code", "cfo_act_agency_indicator",
    "education_level_code", "position_occupied_code", "personnel_office_identifier_code",
    "nsftp_indicator", "stem_occupation", "veteran_indicator", "drp_indicator",
    "pathways_group", "accession_category_code", "separation_category_code",
    "grade",  # VARCHAR but numeric-like (GS-01 to GS-15)
}

# All numerical columns to analyze (continuous + discrete)
NUMERICAL_MEASURES = {**CONTINUOUS_MEASURES, **DISCRETE_MEASURES}

# ============================================================
# LOGGING SETUP
# ============================================================

def setup_logging() -> logging.Logger:
    log_file = LOG_DIR / f"phase4_numerical_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    logger = logging.getLogger("phase4_numerical")
    logger.setLevel(logging.DEBUG)
    logger.handlers.clear()

    fh = logging.FileHandler(log_file, encoding='utf-8')
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(logging.Formatter(
        '%(asctime)s | %(levelname)-8s | %(name)s | %(funcName)s:%(lineno)d | %(message)s'
    ))

    ch = logging.StreamHandler(sys.stdout)
    ch.setLevel(logging.INFO)
    ch.setFormatter(logging.Formatter('%(levelname)-8s | %(message)s'))

    logger.addHandler(fh)
    logger.addHandler(ch)
    return logger

# ============================================================
# DATA LOADING
# ============================================================

def load_reference_data(logger: logging.Logger) -> Tuple[pd.DataFrame, pd.DataFrame]:
    logger.info("Loading reference data from CSV files...")
    cols_df = pd.read_csv(COLUMNS_BY_DATASET_CSV)
    logger.info(f"Loaded columns_by_dataset.csv: {cols_df.shape}")

    file_inventory = pd.read_csv(FILE_INVENTORY_CSV)
    logger.info(f"Loaded file_inventory.csv: {file_inventory.shape}")

    return cols_df, file_inventory

def get_authoritative_versions(logger: logging.Logger) -> pd.DataFrame:
    auth = pd.read_csv(AUTHORITATIVE_VERSIONS_CSV)
    logger.info(f"Loaded authoritative versions: {auth.shape[0]} files")
    return auth[['dataset', 'year', 'month', 'version']].sort_values(['dataset', 'year', 'month'])

def get_file_path(dataset: str, year: int, month: int, version: int) -> Path:
    return CACHE_DIR / f"{dataset}_{year}{month:02d}_{version}.parquet"

def get_numerical_columns_for_dataset(dataset: str) -> List[str]:
    """Get list of numerical measure columns for a dataset."""
    cols = []
    for col_name, info in NUMERICAL_MEASURES.items():
        if dataset in info["datasets"]:
            cols.append(col_name)
    return cols

# ============================================================
# DUCKDB QUERY BUILDING
# ============================================================

def build_union_query(dataset: str, columns: List[str], auth_versions: pd.DataFrame) -> str:
    """Build a UNION ALL query across all monthly files for a dataset."""
    ds_files = auth_versions[auth_versions['dataset'] == dataset]
    union_parts = []

    for _, row in ds_files.iterrows():
        year = row['year']
        month = row['month']
        version = row['version']
        file_path = get_file_path(dataset, year, month, version)

        if not file_path.exists():
            continue

        col_list = ", ".join([f'"{c}"' for c in columns])
        union_parts.append(f"""
            SELECT {col_list}
            FROM read_parquet('{file_path}')
        """)

    if not union_parts:
        return ""

    return f"({' UNION ALL '.join(union_parts)})"

# ============================================================
# ANALYSIS FUNCTIONS
# ============================================================

def analyze_numerical_profiling(
    con: duckdb.DuckDBPyConnection,
    auth_versions: pd.DataFrame,
    logger: logging.Logger
) -> List[Dict]:
    """Profile all numerical measures using DuckDB aggregation."""
    results = []

    for col_name, info in NUMERICAL_MEASURES.items():
        for ds in info["datasets"]:
            logger.info(f"  Profiling: {ds}.{col_name}")

            # Build query for this column and dataset
            union_query = build_union_query(ds, [col_name], auth_versions)
            if not union_query:
                logger.warning(f"    No files found for {ds}.{col_name}")
                continue

            # Full profiling query
            query = f"""
                WITH all_data AS {union_query},
                stats AS (
                    SELECT
                        COUNT(*) as total_count,
                        SUM(CASE WHEN "{col_name}" IS NULL THEN 1 ELSE 0 END) as null_count,
                        AVG("{col_name}") as mean_val,
                        MIN("{col_name}") as min_val,
                        MAX("{col_name}") as max_val,
                        STDDEV_SAMP("{col_name}") as stddev_val,
                        PERCENTILE_CONT(0.25) WITHIN GROUP (ORDER BY "{col_name}") as p25,
                        PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY "{col_name}") as median_val,
                        PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY "{col_name}") as p75,
                        SUM(CASE WHEN "{col_name}" = 0 THEN 1 ELSE 0 END) as zero_count,
                        SUM(CASE WHEN "{col_name}" < 0 THEN 1 ELSE 0 END) as negative_count
                    FROM all_data
                    WHERE "{col_name}" IS NOT NULL
                )
                SELECT * FROM stats
            """

            try:
                row = con.execute(query).fetchone()
                if row:
                    total_count = row[0] + row[1]  # including nulls
                    null_count = row[1]
                    mean_val = row[2]
                    min_val = row[3]
                    max_val = row[4]
                    stddev_val = row[5]
                    p25 = row[6]
                    median_val = row[7]
                    p75 = row[8]
                    zero_count = row[9]
                    negative_count = row[10]

                    iqr = p75 - p25 if p75 is not None and p25 is not None else None

                    results.append({
                        "dataset": ds,
                        "column": col_name,
                        "measure_type": info["type"],
                        "description": info["description"],
                        "unit": info.get("unit", ""),
                        "total_records": int(total_count),
                        "non_null_count": int(row[0]),
                        "null_count": int(null_count),
                        "null_pct": round(null_count / total_count * 100, 2) if total_count > 0 else 0,
                        "mean": round(mean_val, 4) if mean_val is not None else None,
                        "median": round(median_val, 4) if median_val is not None else None,
                        "stddev": round(stddev_val, 4) if stddev_val is not None else None,
                        "min": min_val,
                        "max": max_val,
                        "p25": round(p25, 4) if p25 is not None else None,
                        "p50": round(median_val, 4) if median_val is not None else None,
                        "p75": round(p75, 4) if p75 is not None else None,
                        "iqr": round(iqr, 4) if iqr is not None else None,
                        "zero_count": int(zero_count),
                        "zero_pct": round(zero_count / row[0] * 100, 2) if row[0] > 0 else 0,
                        "negative_count": int(negative_count),
                        "negative_pct": round(negative_count / row[0] * 100, 2) if row[0] > 0 else 0,
                        "note": info.get("note", "")
                    })

                    logger.info(f"    Done: n={row[0]:,}, mean={mean_val}, range=[{min_val}, {max_val}]")

            except Exception as e:
                logger.error(f"    Failed: {e}")
                results.append({
                    "dataset": ds,
                    "column": col_name,
                    "measure_type": info["type"],
                    "error": str(e)
                })

    return results

def analyze_distributions(
    con: duckdb.DuckDBPyConnection,
    auth_versions: pd.DataFrame,
    logger: logging.Logger
) -> List[Dict]:
    """Analyze distributions for continuous measures."""
    results = []

    # Set memory limit and single thread for large datasets
    con.execute("SET memory_limit='4GB';")
    con.execute("SET threads=1;")
    con.execute("SET preserve_insertion_order=false;")

    for col_name, info in CONTINUOUS_MEASURES.items():
        for ds in info["datasets"]:
            logger.info(f"  Distribution: {ds}.{col_name}")

            union_query = build_union_query(ds, [col_name], auth_versions)
            if not union_query:
                continue

            # For large datasets (Employment), use a more memory-efficient approach
            # First get base stats, then compute skewness/kurtosis in a separate query
            try:
                # Get base stats first
                base_query = f"""
                    WITH all_data AS {union_query},
                    valid_data AS (
                        SELECT "{col_name}" as val
                        FROM all_data
                        WHERE "{col_name}" IS NOT NULL
                    )
                    SELECT
                        COUNT(*) as n,
                        AVG(val) as mean_val,
                        STDDEV_SAMP(val) as std_val,
                        MIN(val) as min_val,
                        MAX(val) as max_val
                    FROM valid_data
                """
                base_row = con.execute(base_query).fetchone()
                if base_row is None or base_row[0] == 0:
                    logger.warning(f"    No data found")
                    continue

                n, mean_val, std_val, min_val, max_val = base_row

                # For skewness/kurtosis, use a streaming approach to avoid memory issues
                # For Employment (large), use a sample or simpler method
                is_large = (ds == "Employment" and col_name == "length_of_service_years")

                if is_large:
                    # Use a 1% sample for Employment length_of_service_years
                    sample_query = f"""
                        WITH all_data AS {union_query},
                        valid_data AS (
                            SELECT "{col_name}" as val
                            FROM all_data
                            WHERE "{col_name}" IS NOT NULL
                        ),
                        sampled AS (
                            SELECT val FROM valid_data
                            USING SAMPLE 1 PERCENT (bernoulli)
                        )
                        SELECT
                            AVG(POWER(val - {mean_val}, 3)) / POWER({std_val}, 3) as skew_val,
                            AVG(POWER(val - {mean_val}, 4)) / POWER({std_val}, 4) - 3 as kurt_val
                        FROM sampled
                    """
                    moment_row = con.execute(sample_query).fetchone()
                    if moment_row:
                        skew_val, kurt_val = moment_row
                    else:
                        skew_val, kurt_val = None, None
                else:
                    # For smaller datasets, use the CROSS JOIN approach
                    moment_query = f"""
                        WITH all_data AS {union_query},
                        valid_data AS (
                            SELECT "{col_name}" as val
                            FROM all_data
                            WHERE "{col_name}" IS NOT NULL
                        ),
                        base_stats AS (
                            SELECT
                                COUNT(*) as n,
                                AVG(val) as mean_val,
                                STDDEV_SAMP(val) as std_val,
                                MIN(val) as min_val,
                                MAX(val) as max_val
                            FROM valid_data
                        ),
                        moments AS (
                            SELECT
                                b.n,
                                b.mean_val,
                                b.std_val,
                                b.min_val,
                                b.max_val,
                                AVG(POWER(v.val - b.mean_val, 3)) / POWER(b.std_val, 3) as skew_val,
                                AVG(POWER(v.val - b.mean_val, 4)) / POWER(b.std_val, 4) - 3 as kurt_val
                            FROM valid_data v
                            CROSS JOIN base_stats b
                            GROUP BY b.n, b.mean_val, b.std_val, b.min_val, b.max_val
                        )
                        SELECT skew_val, kurt_val FROM moments
                    """
                    moment_row = con.execute(moment_query).fetchone()
                    if moment_row:
                        skew_val, kurt_val = moment_row
                    else:
                        skew_val, kurt_val = None, None

                # Get percentile details
                pct_query = f"""
                    WITH all_data AS {union_query},
                    valid_data AS (
                        SELECT "{col_name}" as val
                        FROM all_data
                        WHERE "{col_name}" IS NOT NULL
                    )
                    SELECT
                        PERCENTILE_CONT(0.01) WITHIN GROUP (ORDER BY val) as p1,
                        PERCENTILE_CONT(0.05) WITHIN GROUP (ORDER BY val) as p5,
                        PERCENTILE_CONT(0.10) WITHIN GROUP (ORDER BY val) as p10,
                        PERCENTILE_CONT(0.90) WITHIN GROUP (ORDER BY val) as p90,
                        PERCENTILE_CONT(0.95) WITHIN GROUP (ORDER BY val) as p95,
                        PERCENTILE_CONT(0.99) WITHIN GROUP (ORDER BY val) as p99
                    FROM valid_data
                """
                pct_row = con.execute(pct_query).fetchone()

                # Determine skew category
                if skew_val is not None:
                    if abs(skew_val) < 0.5:
                        skew_category = "approximately_symmetric"
                    elif abs(skew_val) < 1.0:
                        skew_category = "moderately_skewed"
                    else:
                        skew_category = "highly_skewed"
                else:
                    skew_category = "unknown"

                # Check for constant/near-constant
                # Note: min_val can be 0.0 which is falsy, so check explicitly for None
                range_val = (max_val - min_val) if (max_val is not None and min_val is not None) else 0
                cv = std_val / mean_val if mean_val is not None and mean_val != 0 else None

                results.append({
                    "dataset": ds,
                    "column": col_name,
                    "n": int(n),
                    "mean": round(mean_val, 4) if mean_val else None,
                    "stddev": round(std_val, 4) if std_val else None,
                    "cv": round(cv, 4) if cv else None,
                    "skewness": round(skew_val, 4) if skew_val else None,
                    "skew_category": skew_category,
                    "kurtosis": round(kurt_val, 4) if kurt_val else None,
                    "min": min_val,
                    "max": max_val,
                    "range": range_val,
                    "p1": round(pct_row[0], 4) if pct_row and pct_row[0] else None,
                    "p5": round(pct_row[1], 4) if pct_row and pct_row[1] else None,
                    "p10": round(pct_row[2], 4) if pct_row and pct_row[2] else None,
                    "p90": round(pct_row[3], 4) if pct_row and pct_row[3] else None,
                    "p95": round(pct_row[4], 4) if pct_row and pct_row[4] else None,
                    "p99": round(pct_row[5], 4) if pct_row and pct_row[5] else None,
                    "is_constant": range_val == 0,
                    "is_near_constant": cv is not None and cv < 0.001
                })

                logger.info(f"    skew={skew_val:.3f} ({skew_category}), cv={cv:.4f}, range={range_val}")

            except Exception as e:
                    logger.error(f"    Failed: {e}")
                    results.append({
                        "dataset": ds,
                        "column": col_name,
                        "error": str(e)
                    })

    return results

def analyze_outliers(
    con: duckdb.DuckDBPyConnection,
    auth_versions: pd.DataFrame,
    logger: logging.Logger
) -> List[Dict]:
    """Detect outliers using IQR method for continuous measures."""
    results = []

    for col_name, info in CONTINUOUS_MEASURES.items():
        for ds in info["datasets"]:
            logger.info(f"  Outliers: {ds}.{col_name}")

            union_query = build_union_query(ds, [col_name], auth_versions)
            if not union_query:
                continue

            # Get IQR bounds
            query = f"""
                WITH all_data AS {union_query},
                valid_data AS (
                    SELECT "{col_name}" as val
                    FROM all_data
                    WHERE "{col_name}" IS NOT NULL
                ),
                quantiles AS (
                    SELECT
                        PERCENTILE_CONT(0.25) WITHIN GROUP (ORDER BY val) as q1,
                        PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY val) as q3
                    FROM valid_data
                ),
                bounds AS (
                    SELECT
                        q1,
                        q3,
                        q3 - q1 as iqr,
                        q1 - 1.5 * (q3 - q1) as lower_bound,
                        q3 + 1.5 * (q3 - q1) as upper_bound,
                        q1 - 3.0 * (q3 - q1) as lower_extreme,
                        q3 + 3.0 * (q3 - q1) as upper_extreme
                    FROM quantiles
                )
                SELECT b.*,
                       (SELECT COUNT(*) FROM valid_data WHERE val < b.lower_bound) as outliers_lower,
                       (SELECT COUNT(*) FROM valid_data WHERE val > b.upper_bound) as outliers_upper,
                       (SELECT COUNT(*) FROM valid_data WHERE val < b.lower_extreme) as extreme_lower,
                       (SELECT COUNT(*) FROM valid_data WHERE val > b.upper_extreme) as extreme_upper,
                       (SELECT COUNT(*) FROM valid_data) as total_n
                FROM bounds b
            """

            try:
                row = con.execute(query).fetchone()
                if row:
                    q1, q3, iqr, lower_bound, upper_bound, lower_extreme, upper_extreme = row[:7]
                    outliers_lower = row[7]
                    outliers_upper = row[8]
                    extreme_lower = row[9]
                    extreme_upper = row[10]
                    total_n = row[11]

                    total_outliers = outliers_lower + outliers_upper
                    total_extreme = extreme_lower + extreme_upper

                    # Get sample of outlier values
                    sample_query = f"""
                        WITH all_data AS {union_query},
                        valid_data AS (
                            SELECT "{col_name}" as val
                            FROM all_data
                            WHERE "{col_name}" IS NOT NULL
                        ),
                        quantiles AS (
                            SELECT
                                PERCENTILE_CONT(0.25) WITHIN GROUP (ORDER BY val) as q1,
                                PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY val) as q3
                            FROM valid_data
                        ),
                        bounds AS (
                            SELECT
                                q1 - 1.5 * (q3 - q1) as lower_bound,
                                q3 + 1.5 * (q3 - q1) as upper_bound
                            FROM quantiles
                        )
                        SELECT val
                        FROM valid_data, bounds
                        WHERE val < lower_bound OR val > upper_bound
                        ORDER BY val
                        LIMIT 20
                    """
                    outlier_samples = [r[0] for r in con.execute(sample_query).fetchall()]

                    results.append({
                        "dataset": ds,
                        "column": col_name,
                        "total_n": int(total_n),
                        "q1": round(q1, 4) if q1 else None,
                        "q3": round(q3, 4) if q3 else None,
                        "iqr": round(iqr, 4) if iqr else None,
                        "lower_bound": round(lower_bound, 4) if lower_bound else None,
                        "upper_bound": round(upper_bound, 4) if upper_bound else None,
                        "outliers_lower_count": int(outliers_lower),
                        "outliers_upper_count": int(outliers_upper),
                        "total_outliers": int(total_outliers),
                        "outlier_pct": round(total_outliers / total_n * 100, 2) if total_n > 0 else 0,
                        "extreme_lower_count": int(extreme_lower),
                        "extreme_upper_count": int(extreme_upper),
                        "total_extreme": int(total_extreme),
                        "extreme_pct": round(total_extreme / total_n * 100, 2) if total_n > 0 else 0,
                        "outlier_samples": outlier_samples[:10],
                        "method": "IQR (1.5x for outliers, 3.0x for extremes)",
                        "note": "Statistical outliers only - not validated as data errors"
                    })

                    logger.info(f"    outliers: {total_outliers} ({total_outliers/total_n*100:.2f}%), extreme: {total_extreme}")

            except Exception as e:
                    logger.error(f"    Failed: {e}")
                    results.append({
                        "dataset": ds,
                        "column": col_name,
                        "error": str(e)
                    })

    return results

def analyze_temporal_trends(
    con: duckdb.DuckDBPyConnection,
    auth_versions: pd.DataFrame,
    logger: logging.Logger
) -> List[Dict]:
    """Analyze monthly trends for numerical measures."""
    results = []

    for col_name, info in NUMERICAL_MEASURES.items():
        for ds in info["datasets"]:
            logger.info(f"  Temporal: {ds}.{col_name}")

            ds_files = auth_versions[auth_versions['dataset'] == ds]
            monthly_results = []

            for _, row in ds_files.iterrows():
                year = row['year']
                month = row['month']
                version = row['version']
                file_path = get_file_path(ds, year, month, version)

                if not file_path.exists():
                    continue

                yyyymm = f"{year}{month:02d}"

                query = f"""
                    SELECT
                        COUNT(*) as total_count,
                        SUM(CASE WHEN "{col_name}" IS NULL THEN 1 ELSE 0 END) as null_count,
                        AVG("{col_name}") as mean_val,
                        MIN("{col_name}") as min_val,
                        MAX("{col_name}") as max_val,
                        STDDEV_SAMP("{col_name}") as stddev_val,
                        PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY "{col_name}") as median_val
                    FROM read_parquet('{file_path}')
                """

                try:
                    mrow = con.execute(query).fetchone()
                    if mrow:
                        monthly_results.append({
                            "yyyymm": yyyymm,
                            "year": year,
                            "month": month,
                            "total_count": int(mrow[0]),
                            "non_null_count": int(mrow[0] - mrow[1]),
                            "null_count": int(mrow[1]),
                            "null_pct": round(mrow[1] / mrow[0] * 100, 2) if mrow[0] > 0 else 0,
                            "mean": round(mrow[2], 4) if mrow[2] is not None else None,
                            "median": round(mrow[6], 4) if mrow[6] is not None else None,
                            "min": mrow[3],
                            "max": mrow[4],
                            "stddev": round(mrow[5], 4) if mrow[5] is not None else None
                        })
                except Exception as e:
                    logger.warning(f"    Month {yyyymm} failed: {e}")

            if monthly_results:
                # Calculate trend indicators
                df_monthly = pd.DataFrame(monthly_results)
                df_monthly = df_monthly.sort_values('yyyymm')

                # Month-over-month changes
                df_monthly['mean_pct_change'] = df_monthly['mean'].pct_change() * 100
                df_monthly['count_pct_change'] = df_monthly['non_null_count'].pct_change() * 100

                # Detect sudden changes (>20% MoM)
                sudden_mean = df_monthly[df_monthly['mean_pct_change'].abs() > 20]
                sudden_count = df_monthly[df_monthly['count_pct_change'].abs() > 50]

                results.append({
                    "dataset": ds,
                    "column": col_name,
                    "months_analyzed": len(monthly_results),
                    "monthly_data": monthly_results,
                    "sudden_mean_changes": sudden_mean[['yyyymm', 'mean_pct_change']].to_dict('records') if len(sudden_mean) > 0 else [],
                    "sudden_count_changes": sudden_count[['yyyymm', 'count_pct_change']].to_dict('records') if len(sudden_count) > 0 else [],
                    "overall_mean_trend": "increasing" if df_monthly['mean'].iloc[-1] > df_monthly['mean'].iloc[0] else "decreasing" if df_monthly['mean'].iloc[-1] < df_monthly['mean'].iloc[0] else "stable",
                    "note": f"Incomplete year 2026 (Jan-Aug only)" if 202608 in df_monthly['yyyymm'].values else ""
                })

                logger.info(f"    months: {len(monthly_results)}, trend: {results[-1]['overall_mean_trend']}")

    return results

def compare_cross_dataset(
    con: duckdb.DuckDBPyConnection,
    auth_versions: pd.DataFrame,
    logger: logging.Logger
) -> List[Dict]:
    """Compare numerical measures across datasets where applicable."""
    results = []

    # Only compare measures that exist in multiple datasets
    common_measures = {k: v for k, v in NUMERICAL_MEASURES.items() if len(v["datasets"]) > 1}

    for col_name, info in common_measures.items():
        logger.info(f"  Cross-dataset: {col_name}")

        dataset_stats = {}
        for ds in info["datasets"]:
            union_query = build_union_query(ds, [col_name], auth_versions)
            if not union_query:
                continue

            query = f"""
                WITH all_data AS {union_query},
                valid_data AS (
                    SELECT "{col_name}" as val
                    FROM all_data
                    WHERE "{col_name}" IS NOT NULL
                )
                SELECT
                    COUNT(*) as n,
                    AVG(val) as mean_val,
                    STDDEV_SAMP(val) as std_val,
                    MIN(val) as min_val,
                    MAX(val) as max_val,
                    PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY val) as median_val
                FROM valid_data
            """

            try:
                row = con.execute(query).fetchone()
                if row:
                    dataset_stats[ds] = {
                        "n": int(row[0]),
                        "mean": round(row[1], 4) if row[1] else None,
                        "stddev": round(row[2], 4) if row[2] else None,
                        "min": row[3],
                        "max": row[4],
                        "median": round(row[5], 4) if row[5] else None
                    }
            except Exception as e:
                logger.warning(f"    {ds} failed: {e}")

        if len(dataset_stats) > 1:
            # Compare means
            means = {ds: s["mean"] for ds, s in dataset_stats.items() if s["mean"] is not None}
            max_mean = max(means.values()) if means else None
            min_mean = min(means.values()) if means else None
            mean_diff_pct = ((max_mean - min_mean) / min_mean * 100) if min_mean and min_mean != 0 else None

            results.append({
                "column": col_name,
                "datasets_compared": list(dataset_stats.keys()),
                "dataset_stats": dataset_stats,
                "mean_difference_pct": round(mean_diff_pct, 2) if mean_diff_pct else None,
                "significant_difference": abs(mean_diff_pct) > 10 if mean_diff_pct else False,
                "note": "Datasets may have different populations (e.g., Accessions = new hires vs Employment = all)"
            })

            logger.info(f"    mean diff: {mean_diff_pct:.1f}%")

    return results

# ============================================================
# REPORT GENERATION
# ============================================================

def generate_classification_report(logger: logging.Logger) -> pd.DataFrame:
    """Generate the numerical column classification CSV."""
    rows = []

    for col_name, info in CONTINUOUS_MEASURES.items():
        for ds in info["datasets"]:
            rows.append({
                "column": col_name,
                "dataset": ds,
                "classification": "continuous_measure",
                "data_type": "DOUBLE/BIGINT",
                "description": info["description"],
                "unit": info.get("unit", ""),
                "include_in_analysis": True,
                "reason": "Actual continuous numerical quantity with business meaning"
            })

    for col_name, info in DISCRETE_MEASURES.items():
        for ds in info["datasets"]:
            rows.append({
                "column": col_name,
                "dataset": ds,
                "classification": "discrete_measure",
                "data_type": "BIGINT",
                "description": info["description"],
                "unit": info.get("unit", ""),
                "include_in_analysis": True,
                "reason": "Count/weight field with business meaning"
            })

    for col_name, info in TEMPORAL_IDENTIFIERS.items():
        for ds in info["datasets"]:
            rows.append({
                "column": col_name,
                "dataset": ds,
                "classification": "temporal_identifier",
                "data_type": "BIGINT",
                "description": info["description"],
                "unit": "",
                "include_in_analysis": False,
                "reason": "Temporal identifier, not a measure"
            })

    for col_name, info in DATE_TIME_FIELDS.items():
        for ds in info["datasets"]:
            rows.append({
                "column": col_name,
                "dataset": ds,
                "classification": "datetime_field",
                "data_type": "TIMESTAMP",
                "description": info["description"],
                "unit": "",
                "include_in_analysis": False,
                "reason": "Date/time field, not a numerical measure"
            })

    for col_name in NUMERIC_CODES:
        # Find which datasets have this column
        cols_df = pd.read_csv(COLUMNS_BY_DATASET_CSV)
        datasets = cols_df[(cols_df['column_name'] == col_name) & (cols_df['data_types'] != 'VARCHAR')]['dataset'].tolist()
        # Also check VARCHAR columns that are numeric codes
        ds_all = cols_df[cols_df['column_name'] == col_name]['dataset'].tolist()

        for ds in ds_all:
            rows.append({
                "column": col_name,
                "dataset": ds,
                "classification": "numeric_code",
                "data_type": "VARCHAR",
                "description": f"OPM code/identifier (not a measurable quantity)",
                "unit": "",
                "include_in_analysis": False,
                "reason": "Categorical code/identifier - treating as measure would be semantically incorrect"
            })

    df = pd.DataFrame(rows)
    path = OUTPUT_DIR / "numerical_column_classification.csv"
    df.to_csv(path, index=False)
    logger.info(f"Classification report saved: {path} ({len(df)} rows)")
    return df

def generate_markdown_report(
    profiling: List[Dict],
    distribution: List[Dict],
    outliers: List[Dict],
    temporal: List[Dict],
    cross: List[Dict],
    logger: logging.Logger
):
    md_path = OUTPUT_DIR / "NUMERICAL_ANALYSIS.md"

    lines = []
    lines.append("# Phase 4: Numerical Data Analysis Report")
    lines.append(f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"Total numerical measures analyzed: {len(set((p['dataset'], p['column']) for p in profiling))}")

    lines.append("\n## 1. Numerical Column Classification")
    lines.append("- **Continuous measures**: annualized_adjusted_basic_pay, length_of_service_years")
    lines.append("- **Discrete measures**: count")
    lines.append("- **Excluded (temporal identifiers)**: data_year, data_month")
    lines.append("- **Excluded (datetime fields)**: appointment_not_to_exceed_date, service_computation_date_leave")
    lines.append(f"- **Excluded (numeric codes)**: {len(NUMERIC_CODES)} code/identifier columns")

    lines.append("\n## 2. Numerical Profiling Summary")
    for ds in ['Employment', 'Accessions', 'Separations']:
        ds_prof = [p for p in profiling if p['dataset'] == ds and 'error' not in p]
        if ds_prof:
            lines.append(f"\n### {ds} ({len(ds_prof)} measures)")
            for p in ds_prof:
                lines.append(f"\n#### {p['column']} ({p['measure_type']})")
                lines.append(f"- **Description**: {p['description']}")
                lines.append(f"- **Total records**: {p['total_records']:,}")
                lines.append(f"- **Non-null**: {p['non_null_count']:,} ({100-p['null_pct']:.1f}%)")
                lines.append(f"- **Null**: {p['null_count']:,} ({p['null_pct']:.1f}%)")
                if p['mean'] is not None:
                    lines.append(f"- **Mean**: {p['mean']:,.4f}")
                    lines.append(f"- **Median**: {p['median']:,.4f}")
                    lines.append(f"- **StdDev**: {p['stddev']:,.4f}")
                    lines.append(f"- **Range**: [{p['min']:,.4f}, {p['max']:,.4f}]")
                    lines.append(f"- **IQR**: [{p['p25']:,.4f}, {p['p75']:,.4f}] (IQR={p['iqr']:,.4f})")
                    if p['zero_count'] > 0:
                        lines.append(f"- **Zeros**: {p['zero_count']:,} ({p['zero_pct']:.1f}%)")
                    if p['negative_count'] > 0:
                        lines.append(f"- **Negatives**: {p['negative_count']:,} ({p['negative_pct']:.1f}%)")

    lines.append("\n## 3. Distribution Analysis")
    for d in distribution:
        if 'error' not in d:
            lines.append(f"\n### {d['dataset']}.{d['column']}")
            lines.append(f"- **Skewness**: {d['skewness']:.4f} ({d['skew_category']})")
            lines.append(f"- **Kurtosis**: {d['kurtosis']:.4f}")
            lines.append(f"- **CV**: {d['cv']:.4f}")
            lines.append(f"- **Range**: {d['range']:.4f} [{d['min']:.4f} - {d['max']:.4f}]")
            if d['is_constant']:
                lines.append("- **⚠ CONSTANT COLUMN** (all values identical)")
            if d['is_near_constant']:
                lines.append("- **⚠ NEAR-CONSTANT** (CV < 0.001)")

    lines.append("\n## 4. Outlier Analysis (IQR Method)")
    for o in outliers:
        if 'error' not in o:
            lines.append(f"\n### {o['dataset']}.{o['column']}")
            lines.append(f"- **IQR bounds**: [{o['lower_bound']:,.4f}, {o['upper_bound']:,.4f}]")
            lines.append(f"- **Outliers**: {o['total_outliers']:,} ({o['outlier_pct']:.2f}%)")
            lines.append(f"  - Lower: {o['outliers_lower_count']:,}, Upper: {o['outliers_upper_count']:,}")
            lines.append(f"- **Extreme outliers (3x IQR)**: {o['total_extreme']:,} ({o['extreme_pct']:.2f}%)")
            if o['outlier_samples']:
                lines.append(f"- **Sample outlier values**: {o['outlier_samples'][:5]}")
            lines.append(f"- **Note**: {o['note']}")

    lines.append("\n## 5. Temporal Trends")
    for t in temporal:
        if t['monthly_data']:
            lines.append(f"\n### {t['dataset']}.{t['column']}")
            lines.append(f"- **Months analyzed**: {t['months_analyzed']}")
            lines.append(f"- **Overall trend**: {t['overall_mean_trend']}")
            if t['sudden_mean_changes']:
                lines.append(f"- **Sudden mean changes (>20% MoM)**: {len(t['sudden_mean_changes'])}")
                for sc in t['sudden_mean_changes'][:3]:
                    lines.append(f"  - {sc['yyyymm']}: {sc['mean_pct_change']:.1f}%")
            if t['sudden_count_changes']:
                lines.append(f"- **Sudden count changes (>50% MoM)**: {len(t['sudden_count_changes'])}")
            if t['note']:
                lines.append(f"- **Note**: {t['note']}")

    lines.append("\n## 6. Cross-Dataset Comparison")
    for c in cross:
        lines.append(f"\n### {c['column']}")
        lines.append(f"- **Datasets**: {', '.join(c['datasets_compared'])}")
        for ds, stats in c['dataset_stats'].items():
            mean_str = f"{stats['mean']:,.2f}" if stats['mean'] is not None else "N/A"
            median_str = f"{stats['median']:,.2f}" if stats['median'] is not None else "N/A"
            lines.append(f"  - **{ds}**: n={stats['n']:,}, mean={mean_str}, median={median_str}")
        if c['mean_difference_pct'] is not None:
            lines.append(f"- **Mean difference**: {c['mean_difference_pct']:.1f}%")
            if c['significant_difference']:
                lines.append(f"- **⚠ Significant difference (>10%)**")
        lines.append(f"- **Note**: {c['note']}")

    md_path.write_text("\n".join(lines), encoding='utf-8')
    logger.info(f"Markdown report saved: {md_path}")

def generate_html_dashboard(
    profiling: List[Dict],
    distribution: List[Dict],
    outliers: List[Dict],
    logger: logging.Logger
):
    """Generate Plotly HTML dashboard."""
    try:
        import plotly.graph_objects as go
        from plotly.subplots import make_subplots
    except ImportError:
        logger.warning("Plotly not available, skipping HTML dashboard")
        return

    html_path = HTML_DIR / "numerical_analysis.html"
    prof_df = pd.DataFrame([p for p in profiling if 'error' not in p])

    if len(prof_df) == 0:
        return

    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=(
            "Mean by Dataset & Measure",
            "Skewness Distribution",
            "Outlier Rates (IQR)",
            "Coefficient of Variation"
        ),
        specs=[[{"type": "bar"}, {"type": "bar"}],
               [{"type": "bar"}, {"type": "bar"}]]
    )

    # Mean values
    for ds in ['Employment', 'Accessions', 'Separations']:
        ds_data = prof_df[prof_df['dataset'] == ds]
        if len(ds_data) > 0:
            fig.add_trace(
                go.Bar(x=ds_data['column'], y=ds_data['mean'], name=ds),
                row=1, col=1
            )

    # Skewness
    dist_df = pd.DataFrame([d for d in distribution if 'error' not in d])
    if len(dist_df) > 0:
        colors = ['red' if abs(s) > 1 else 'orange' if abs(s) > 0.5 else 'green' for s in dist_df['skewness']]
        fig.add_trace(
            go.Bar(x=dist_df['column'], y=dist_df['skewness'],
                   marker_color=colors, name='Skewness'),
            row=1, col=2
        )

    # Outlier rates
    out_df = pd.DataFrame([o for o in outliers if 'error' not in o])
    if len(out_df) > 0:
        fig.add_trace(
            go.Bar(x=out_df['column'], y=out_df['outlier_pct'],
                   marker_color='orange', name='Outlier %'),
            row=2, col=1
        )

    # CV
    if len(dist_df) > 0:
        fig.add_trace(
            go.Bar(x=dist_df['column'], y=dist_df['cv'],
                   marker_color='blue', name='CV'),
            row=2, col=2
        )

    fig.update_layout(height=900, title_text="Numerical Analysis Dashboard", showlegend=True)
    fig.write_html(html_path, include_plotlyjs='cdn')
    logger.info(f"HTML dashboard saved: {html_path}")

def validate_outputs(
    profiling: List[Dict],
    distribution: List[Dict],
    outliers: List[Dict],
    temporal: List[Dict],
    cross: List[Dict],
    logger: logging.Logger
) -> Dict:
    results = {'passed': [], 'warnings': [], 'errors': []}

    # Check all expected measures present
    expected_measures = sum(len(v["datasets"]) for v in NUMERICAL_MEASURES.values())
    actual_measures = len([p for p in profiling if 'error' not in p])
    if actual_measures == expected_measures:
        results['passed'].append(f"All {expected_measures} numerical measures profiled")
    else:
        results['errors'].append(f"Expected {expected_measures} measures, got {actual_measures}")

    # Check no errors in profiling
    prof_errors = [p for p in profiling if 'error' in p]
    if not prof_errors:
        results['passed'].append("All profiling queries succeeded")
    else:
        results['errors'].append(f"{len(prof_errors)} profiling queries failed")

    # Check distribution analysis
    dist_errors = [d for d in distribution if 'error' in d]
    if not dist_errors:
        results['passed'].append("All distribution analyses succeeded")
    else:
        results['warnings'].append(f"{len(dist_errors)} distribution analyses failed")

    # Check outlier analysis
    out_errors = [o for o in outliers if 'error' in o]
    if not out_errors:
        results['passed'].append("All outlier analyses succeeded")
    else:
        results['warnings'].append(f"{len(out_errors)} outlier analyses failed")

    # Check temporal analysis
    if temporal:
        results['passed'].append(f"Temporal analysis completed for {len(temporal)} measure-dataset combinations")

    # Check cross-dataset
    if cross:
        results['passed'].append(f"Cross-dataset comparison completed for {len(cross)} common measures")

    # Check for constant columns
    const_cols = [d for d in distribution if d.get('is_constant')]
    if const_cols:
        const_msgs = [f"{c['dataset']}.{c['column']}" for c in const_cols]
        results['warnings'].append(f"Constant columns detected: {', '.join(const_msgs)}")

    # Check for high outlier rates
    high_outliers = [o for o in outliers if o.get('outlier_pct', 0) > 10]
    if high_outliers:
        out_msgs = [f"{o['dataset']}.{o['column']}" for o in high_outliers]
        results['warnings'].append(f"High outlier rates (>10%): {', '.join(out_msgs)}")

    # Check for excessive missingness
    high_missing = [p for p in profiling if p.get('null_pct', 0) > 50]
    if high_missing:
        miss_msgs = [f"{p['dataset']}.{p['column']}" for p in high_missing]
        results['warnings'].append(f"High missingness (>50%): {', '.join(miss_msgs)}")

    for msg in results['passed']:
        logger.info(f"[PASS] {msg}")
    for msg in results['warnings']:
        logger.warning(f"[WARN] {msg}")
    for msg in results['errors']:
        logger.error(f"[FAIL] {msg}")

    return results

# ============================================================
# MAIN EXECUTION
# ============================================================

def main():
    logger = setup_logging()
    logger.info("=" * 60)
    logger.info("PHASE 4: Numerical Analysis - START")
    logger.info("=" * 60)

    # Load reference data
    cols_df, file_inventory = load_reference_data(logger)
    auth_versions = get_authoritative_versions(logger)

    # Initialize DuckDB
    con = duckdb.connect()
    con.execute("PRAGMA threads=1;")
    con.execute("INSTALL httpfs; LOAD httpfs;")

    # ===== STEP 1: Classification =====
    logger.info("Step 1: Generating numerical column classification...")
    classification_df = generate_classification_report(logger)

    # ===== STEP 2: Profiling =====
    logger.info("Step 2: Numerical profiling...")
    profiling_results = analyze_numerical_profiling(con, auth_versions, logger)

    prof_csv = OUTPUT_DIR / "numerical_profiling.csv"
    pd.DataFrame(profiling_results).to_csv(prof_csv, index=False)
    logger.info(f"Profiling saved: {prof_csv}")

    # ===== STEP 3: Distribution Analysis =====
    logger.info("Step 3: Distribution analysis...")
    distribution_results = analyze_distributions(con, auth_versions, logger)

    dist_csv = OUTPUT_DIR / "numerical_distribution_analysis.csv"
    pd.DataFrame(distribution_results).to_csv(dist_csv, index=False)
    logger.info(f"Distribution analysis saved: {dist_csv}")

    # ===== STEP 4: Outlier Analysis =====
    logger.info("Step 4: Outlier analysis (IQR method)...")
    outlier_results = analyze_outliers(con, auth_versions, logger)

    out_csv = OUTPUT_DIR / "numerical_outliers.csv"
    pd.DataFrame(outlier_results).to_csv(out_csv, index=False)
    logger.info(f"Outlier analysis saved: {out_csv}")

    # ===== STEP 5: Temporal Analysis =====
    logger.info("Step 5: Temporal trend analysis...")
    temporal_results = analyze_temporal_trends(con, auth_versions, logger)

    temp_csv = OUTPUT_DIR / "monthly_numerical_trends.csv"
    pd.DataFrame(temporal_results).to_csv(temp_csv, index=False)
    logger.info(f"Temporal trends saved: {temp_csv}")

    # ===== STEP 6: Cross-Dataset Comparison =====
    logger.info("Step 6: Cross-dataset comparison...")
    cross_results = compare_cross_dataset(con, auth_versions, logger)

    cross_csv = OUTPUT_DIR / "cross_dataset_numerical_comparison.csv"
    pd.DataFrame(cross_results).to_csv(cross_csv, index=False)
    logger.info(f"Cross-dataset comparison saved: {cross_csv}")

    con.close()

    # ===== REPORTS =====
    logger.info("Generating reports...")
    generate_markdown_report(profiling_results, distribution_results, outlier_results, temporal_results, cross_results, logger)
    generate_html_dashboard(profiling_results, distribution_results, outlier_results, logger)

    # ===== VALIDATION =====
    logger.info("Validating outputs...")
    validation_results = validate_outputs(profiling_results, distribution_results, outlier_results, temporal_results, cross_results, logger)

    val_path = OUTPUT_DIR / "validation_results.json"
    val_path.write_text(json.dumps(validation_results, indent=2, default=str), encoding='utf-8')
    logger.info(f"Validation results saved: {val_path}")

    logger.info("=" * 60)
    logger.info("PHASE 4: Numerical Analysis - COMPLETE")
    logger.info("=" * 60)

    return 0

if __name__ == "__main__":
    import multiprocessing
    multiprocessing.freeze_support()
    sys.exit(main())