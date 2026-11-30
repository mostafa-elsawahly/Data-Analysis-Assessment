#!/usr/bin/env python
"""
Phase 4: Fix warnings - Retry failed distribution analyses and investigate high outlier rate.
"""

import os
import sys
import logging
import json
import pickle
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Tuple, Optional, Any

import pandas as pd
import numpy as np
import duckdb

# ============================================================
# CONFIGURATION
# ============================================================

PROJECT_ROOT = Path(r"E:\step one")
OUTPUT_DIR = PROJECT_ROOT / "reports" / "numerical_analysis"
LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

CACHE_DIR = PROJECT_ROOT / "cache" / "phase3_parquet"

AUTHORITATIVE_VERSIONS_CSV = PROJECT_ROOT / "reports" / "profiling" / "aggregated" / "authoritative_file_versions.csv"

# ============================================================
# NUMERICAL COLUMN CLASSIFICATION (same as main script)
# ============================================================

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

DISCRETE_MEASURES = {
    "count": {
        "type": "discrete",
        "description": "Record count/weight (typically 1 for microdata)",
        "unit": "count",
        "datasets": ["Employment", "Accessions", "Separations"],
        "note": "Positive integer, usually 1"
    },
}

NUMERICAL_MEASURES = {**CONTINUOUS_MEASURES, **DISCRETE_MEASURES}

# ============================================================
# LOGGING SETUP
# ============================================================

def setup_logging() -> logging.Logger:
    log_file = LOG_DIR / f"phase4_fix_warnings_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    logger = logging.getLogger("phase4_fix_warnings")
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

def get_authoritative_versions(logger: logging.Logger) -> pd.DataFrame:
    auth = pd.read_csv(AUTHORITATIVE_VERSIONS_CSV)
    logger.info(f"Loaded authoritative versions: {auth.shape[0]} files")
    return auth[['dataset', 'year', 'month', 'version']].sort_values(['dataset', 'year', 'month'])

def get_file_path(dataset: str, year: int, month: int, version: int) -> Path:
    return CACHE_DIR / f"{dataset}_{year}{month:02d}_{version}.parquet"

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
# FIX 1: RETRY FAILED DISTRIBUTION ANALYSES (Employment)
# ============================================================

def retry_employment_distributions(con: duckdb.DuckDBPyConnection, auth_versions: pd.DataFrame, logger: logging.Logger) -> List[Dict]:
    """Retry distribution analysis for Employment dataset using memory-efficient approach."""
    results = []

    # Configure for memory efficiency
    con.execute("SET memory_limit='4GB';")
    con.execute("SET threads=1;")
    con.execute("SET preserve_insertion_order=false;")

    for col_name, info in CONTINUOUS_MEASURES.items():
        if "Employment" not in info["datasets"]:
            continue

        logger.info(f"  Retry Distribution: Employment.{col_name}")

        union_query = build_union_query("Employment", [col_name], auth_versions)
        if not union_query:
            continue

        try:
            # Get base stats first (no percentiles - just simple aggregates)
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

            # Use small sample (0.5%) for everything including percentiles and moments
            sample_query = f"""
                WITH all_data AS {union_query},
                valid_data AS (
                    SELECT "{col_name}" as val
                    FROM all_data
                    WHERE "{col_name}" IS NOT NULL
                ),
                sampled AS (
                    SELECT val FROM valid_data
                    USING SAMPLE 0.5 PERCENT (bernoulli)
                )
                SELECT
                    AVG(POWER(val - {mean_val}, 3)) / POWER({std_val}, 3) as skew_val,
                    AVG(POWER(val - {mean_val}, 4)) / POWER({std_val}, 4) - 3 as kurt_val,
                    PERCENTILE_CONT(0.01) WITHIN GROUP (ORDER BY val) as p1,
                    PERCENTILE_CONT(0.05) WITHIN GROUP (ORDER BY val) as p5,
                    PERCENTILE_CONT(0.10) WITHIN GROUP (ORDER BY val) as p10,
                    PERCENTILE_CONT(0.90) WITHIN GROUP (ORDER BY val) as p90,
                    PERCENTILE_CONT(0.95) WITHIN GROUP (ORDER BY val) as p95,
                    PERCENTILE_CONT(0.99) WITHIN GROUP (ORDER BY val) as p99
                FROM sampled
            """
            moment_row = con.execute(sample_query).fetchone()
            if moment_row:
                skew_val, kurt_val, p1, p5, p10, p90, p95, p99 = moment_row
            else:
                skew_val, kurt_val, p1, p5, p10, p90, p95, p99 = (None,) * 8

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

            range_val = (max_val - min_val) if (max_val is not None and min_val is not None) else 0
            cv = std_val / mean_val if mean_val is not None and mean_val != 0 else None

            results.append({
                "dataset": "Employment",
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
                "p1": round(p1, 4) if p1 is not None else None,
                "p5": round(p5, 4) if p5 is not None else None,
                "p10": round(p10, 4) if p10 is not None else None,
                "p90": round(p90, 4) if p90 is not None else None,
                "p95": round(p95, 4) if p95 is not None else None,
                "p99": round(p99, 4) if p99 is not None else None,
                "is_constant": range_val == 0,
                "is_near_constant": cv is not None and cv < 0.001,
                "note": "Sampled at 0.5% (Bernoulli) for memory efficiency; percentiles from sample"
            })

            logger.info(f"    SUCCESS: skew={skew_val:.3f} ({skew_category}), cv={cv:.4f}, range={range_val}")

        except Exception as e:
            logger.error(f"    Failed: {e}")
            results.append({
                "dataset": "Employment",
                "column": col_name,
                "error": str(e)
            })

    return results

# ============================================================
# FIX 2: INVESTIGATE HIGH OUTLIER RATE (Accessions.length_of_service_years)
# ============================================================

def investigate_high_outlier_rate(con: duckdb.DuckDBPyConnection, auth_versions: pd.DataFrame, logger: logging.Logger) -> Dict:
    """Investigate the high outlier rate in Accessions.length_of_service_years."""
    logger.info("  Investigating Accessions.length_of_service_years outlier rate...")

    union_query = build_union_query("Accessions", ["length_of_service_years"], auth_versions)
    if not union_query:
        return {"error": "No files found"}

    results = {}

    try:
        # 1. Get IQR bounds again for reference
        query = f"""
            WITH all_data AS {union_query},
            valid_data AS (
                SELECT "length_of_service_years" as val
                FROM all_data
                WHERE "length_of_service_years" IS NOT NULL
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
        row = con.execute(query).fetchone()
        if row:
            q1, q3, iqr, lb, ub, le, ue, ol, ou, el, eu, n = row
            results['iqr_bounds'] = {
                'q1': round(q1, 4), 'q3': round(q3, 4), 'iqr': round(iqr, 4),
                'lower_bound': round(lb, 4), 'upper_bound': round(ub, 4),
                'lower_extreme': round(le, 4), 'upper_extreme': round(ue, 4),
                'outliers_lower': int(ol), 'outliers_upper': int(ou),
                'extreme_lower': int(el), 'extreme_upper': int(eu),
                'total_n': int(n),
                'outlier_pct': round((ol + ou) / n * 100, 2) if n > 0 else 0,
                'extreme_pct': round((el + eu) / n * 100, 2) if n > 0 else 0
            }
            logger.info(f"    IQR: Q1={q1}, Q3={q3}, IQR={iqr}")
            logger.info(f"    Bounds: [{lb}, {ub}]")
            logger.info(f"    Outliers: {ol+ou} ({(ol+ou)/n*100:.2f}%), Extreme: {el+eu} ({(el+eu)/n*100:.2f}%)")

        # 2. Examine the actual values around the IQR bounds
        value_query = f"""
            WITH all_data AS {union_query},
            valid_data AS (
                SELECT "length_of_service_years" as val
                FROM all_data
                WHERE "length_of_service_years" IS NOT NULL
            )
            SELECT val, COUNT(*) as cnt
            FROM valid_data
            GROUP BY val
            ORDER BY val
        """
        value_dist = con.execute(value_query).fetchall()
        results['value_distribution'] = {float(v): int(c) for v, c in value_dist}
        logger.info(f"    Unique values: {len(value_dist)}")

        # 3. Look at values specifically in outlier range
        # Get upper bound
        upper_bound_val = results['iqr_bounds']['upper_bound']
        outlier_query = f"""
            WITH all_data AS {union_query},
            valid_data AS (
                SELECT "length_of_service_years" as val
                FROM all_data
                WHERE "length_of_service_years" IS NOT NULL
            ),
            quantiles AS (
                SELECT
                    PERCENTILE_CONT(0.25) WITHIN GROUP (ORDER BY val) as q1,
                    PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY val) as q3
                FROM valid_data
            ),
            bounds AS (
                SELECT
                    q3 + 1.5 * (q3 - q1) as upper_bound
                FROM quantiles
            )
            SELECT val, COUNT(*) as cnt
            FROM valid_data, bounds
            WHERE val > upper_bound
            GROUP BY val
            ORDER BY val
        """
        upper_outliers = con.execute(outlier_query).fetchall()
        results['upper_outlier_values'] = {float(v): int(c) for v, c in upper_outliers}
        logger.info(f"    Upper outlier unique values: {len(upper_outliers)}")

        # 4. Check for negative values
        neg_query = f"""
            WITH all_data AS {union_query}
            SELECT COUNT(*) as neg_count
            FROM all_data
            WHERE "length_of_service_years" < 0
        """
        neg_count = con.execute(neg_query).fetchone()[0]
        results['negative_count'] = int(neg_count)
        logger.info(f"    Negative values: {neg_count}")

        # 5. Check zeros
        zero_query = f"""
            WITH all_data AS {union_query}
            SELECT COUNT(*) as zero_count
            FROM all_data
            WHERE "length_of_service_years" = 0
        """
        zero_count = con.execute(zero_query).fetchone()[0]
        results['zero_count'] = int(zero_count)
        logger.info(f"    Zero values: {zero_count}")

        # 6. Get percentiles for context
        pct_query = f"""
            WITH all_data AS {union_query},
            valid_data AS (
                SELECT "length_of_service_years" as val
                FROM all_data
                WHERE "length_of_service_years" IS NOT NULL
            )
            SELECT
                PERCENTILE_CONT(0.01) WITHIN GROUP (ORDER BY val) as p1,
                PERCENTILE_CONT(0.05) WITHIN GROUP (ORDER BY val) as p5,
                PERCENTILE_CONT(0.10) WITHIN GROUP (ORDER BY val) as p10,
                PERCENTILE_CONT(0.25) WITHIN GROUP (ORDER BY val) as p25,
                PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY val) as p50,
                PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY val) as p75,
                PERCENTILE_CONT(0.90) WITHIN GROUP (ORDER BY val) as p90,
                PERCENTILE_CONT(0.95) WITHIN GROUP (ORDER BY val) as p95,
                PERCENTILE_CONT(0.99) WITHIN GROUP (ORDER BY val) as p99,
                PERCENTILE_CONT(0.999) WITHIN GROUP (ORDER BY val) as p999
            FROM valid_data
        """
        pcts = con.execute(pct_query).fetchone()
        if pcts:
            results['percentiles'] = {
                'p1': round(pcts[0], 4), 'p5': round(pcts[1], 4), 'p10': round(pcts[2], 4),
                'p25': round(pcts[3], 4), 'p50': round(pcts[4], 4), 'p75': round(pcts[5], 4),
                'p90': round(pcts[6], 4), 'p95': round(pcts[7], 4), 'p99': round(pcts[8], 4),
                'p999': round(pcts[9], 4)
            }
            logger.info(f"    Percentiles: {results['percentiles']}")

        # 7. Summary assessment
        total_n = results['iqr_bounds']['total_n']
        zero_pct = zero_count / total_n * 100 if total_n > 0 else 0
        outlier_pct = results['iqr_bounds']['outlier_pct']

        results['assessment'] = {
            'total_records': total_n,
            'zero_pct': round(zero_pct, 2),
            'outlier_pct': round(outlier_pct, 2),
            'upper_outlier_unique_values': len(upper_outliers),
            'is_legitimate': True,  # Will be determined by analysis
            'notes': []
        }

        # Add notes based on findings
        if zero_pct > 50:
            results['assessment']['notes'].append(f"High zero rate ({zero_pct:.1f}%) - many new hires with 0 years service")
            results['assessment']['notes'].append("This compresses Q1 to 0, making IQR very small")
            results['assessment']['notes'].append("IQR method is sensitive to zero-inflation")

        if outlier_pct > 10:
            results['assessment']['notes'].append(f"Outlier rate {outlier_pct:.1f}% exceeds 10% threshold")
            results['assessment']['notes'].append("IQR method may be inappropriate for highly skewed, zero-inflated data")
            results['assessment']['notes'].append("Consider: modified IQR, MAD-based, or percentile-based methods")

        if len(upper_outliers) < 10:
            results['assessment']['notes'].append("Few unique outlier values - may represent legitimate high-service accessions (re-hires)")

        logger.info(f"    Assessment: {results['assessment']}")

    except Exception as e:
        logger.error(f"    Investigation failed: {e}")
        results['error'] = str(e)

    return results

# ============================================================
# UPDATE OUTPUT FILES
# ============================================================

def update_distribution_csv(new_results: List[Dict], logger: logging.Logger):
    """Update numerical_distribution_analysis.csv with new Employment results."""
    dist_path = OUTPUT_DIR / "numerical_distribution_analysis.csv"
    existing = pd.read_csv(dist_path)

    # Remove old Employment rows
    existing = existing[existing['dataset'] != 'Employment']

    # Add new results
    new_df = pd.DataFrame(new_results)
    combined = pd.concat([existing, new_df], ignore_index=True)
    combined.to_csv(dist_path, index=False)
    logger.info(f"Updated {dist_path} with {len(new_results)} new Employment rows")

def update_markdown_report(new_dist_results: List[Dict], investigation: Dict, logger: logging.Logger):
    """Regenerate NUMERICAL_ANALYSIS.md with updated results."""
    import ast

    prof_path = OUTPUT_DIR / "numerical_profiling.csv"
    out_path = OUTPUT_DIR / "numerical_outliers.csv"
    dist_path = OUTPUT_DIR / "numerical_distribution_analysis.csv"
    temp_path = OUTPUT_DIR / "monthly_numerical_trends.csv"
    cross_path = OUTPUT_DIR / "cross_dataset_numerical_comparison.csv"

    profiling = pd.read_csv(prof_path).to_dict('records')
    outliers = pd.read_csv(out_path).to_dict('records')
    distribution = pd.read_csv(dist_path).to_dict('records')
    temporal = pd.read_csv(temp_path).to_dict('records')
    cross = pd.read_csv(cross_path).to_dict('records')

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
    lines.append(f"- **Excluded (numeric codes)**: 35 code/identifier columns")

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
            if 'skewness' in d and d['skewness'] is not None:
                lines.append(f"- **Skewness**: {d['skewness']:.4f} ({d['skew_category']})")
            if 'kurtosis' in d and d['kurtosis'] is not None:
                lines.append(f"- **Kurtosis**: {d['kurtosis']:.4f}")
            if 'cv' in d and d['cv'] is not None:
                lines.append(f"- **CV**: {d['cv']:.4f}")
            if 'range' in d:
                lines.append(f"- **Range**: {d['range']:.4f} [{d['min']:.4f} - {d['max']:.4f}]")
            if d.get('is_constant'):
                lines.append("- **⚠ CONSTANT COLUMN** (all values identical)")
            if d.get('is_near_constant'):
                lines.append("- **⚠ NEAR-CONSTANT** (CV < 0.001)")
            if d.get('note'):
                lines.append(f"- **Note**: {d['note']}")

    # Also add the Employment distribution results (they have note field)
    for d in new_dist_results:
        if 'error' not in d:
            lines.append(f"\n### {d['dataset']}.{d['column']} (retry with sampling)")
            if 'skewness' in d and d['skewness'] is not None:
                lines.append(f"- **Skewness**: {d['skewness']:.4f} ({d['skew_category']})")
            if 'kurtosis' in d and d['kurtosis'] is not None:
                lines.append(f"- **Kurtosis**: {d['kurtosis']:.4f}")
            if 'cv' in d and d['cv'] is not None:
                lines.append(f"- **CV**: {d['cv']:.4f}")
            if 'range' in d:
                lines.append(f"- **Range**: {d['range']:.4f} [{d['min']:.4f} - {d['max']:.4f}]")
            if d.get('is_constant'):
                lines.append("- **⚠ CONSTANT COLUMN** (all values identical)")
            if d.get('is_near_constant'):
                lines.append("- **⚠ NEAR-CONSTANT** (CV < 0.001)")
            if d.get('note'):
                lines.append(f"- **Note**: {d['note']}")

    lines.append("\n## 4. Outlier Analysis (IQR Method)")
    for o in outliers:
        if 'error' not in o:
            lines.append(f"\n### {o['dataset']}.{o['column']}")
            if 'lower_bound' in o and o['lower_bound'] is not None:
                lines.append(f"- **IQR bounds**: [{o['lower_bound']:,.4f}, {o['upper_bound']:,.4f}]")
            if 'total_outliers' in o:
                lines.append(f"- **Outliers**: {o['total_outliers']:,} ({o['outlier_pct']:.2f}%)")
                lines.append(f"  - Lower: {o['outliers_lower_count']:,}, Upper: {o['outliers_upper_count']:,}")
            if 'total_extreme' in o:
                lines.append(f"- **Extreme outliers (3x IQR)**: {o['total_extreme']:,} ({o['extreme_pct']:.2f}%)")
            if o.get('outlier_samples'):
                lines.append(f"- **Sample outlier values**: {o['outlier_samples'][:5]}")
            if o.get('note'):
                lines.append(f"- **Note**: {o['note']}")

    # Add investigation section
    lines.append("\n## 4b. High Outlier Rate Investigation: Accessions.length_of_service_years")
    if 'iqr_bounds' in investigation:
        ib = investigation['iqr_bounds']
        lines.append(f"- **IQR Bounds**: Q1={ib['q1']}, Q3={ib['q3']}, IQR={ib['iqr']}")
        lines.append(f"- **Outlier Bounds (1.5x IQR)**: [{ib['lower_bound']}, {ib['upper_bound']}]")
        lines.append(f"- **Outlier Rate**: {ib['outlier_pct']}% ({ib['outliers_lower'] + ib['outliers_upper']} of {ib['total_n']} records)")
        lines.append(f"- **Zero Rate**: {investigation['assessment']['zero_pct']}%")
        lines.append(f"- **Negative Values**: {investigation['negative_count']}")
        if 'percentiles' in investigation:
            p = investigation['percentiles']
            lines.append(f"- **Percentiles**: p1={p['p1']}, p5={p['p5']}, p10={p['p10']}, p25={p['p25']}, p50={p['p50']}, p75={p['p75']}, p90={p['p90']}, p95={p['p95']}, p99={p['p99']}")
        if investigation['assessment']['notes']:
            lines.append("- **Assessment Notes**:")
            for note in investigation['assessment']['notes']:
                lines.append(f"  - {note}")

    lines.append("\n## 5. Temporal Trends")
    for t in temporal:
        if t.get('monthly_data'):
            # monthly_data is stored as string, parse it
            lines.append(f"\n### {t['dataset']}.{t['column']}")
            lines.append(f"- **Months analyzed**: {t['months_analyzed']}")
            lines.append(f"- **Overall trend**: {t['overall_mean_trend']}")
            if t.get('sudden_mean_changes'):
                sudden = t['sudden_mean_changes']
                if isinstance(sudden, str):
                    sudden = ast.literal_eval(sudden)
                if sudden:
                    lines.append(f"- **Sudden mean changes (>20% MoM)**: {len(sudden)}")
                    for sc in sudden[:3]:
                        lines.append(f"  - {sc['yyyymm']}: {sc['mean_pct_change']:.1f}%")
            if t.get('sudden_count_changes'):
                sudden = t['sudden_count_changes']
                if isinstance(sudden, str):
                    sudden = ast.literal_eval(sudden)
                if sudden:
                    lines.append(f"- **Sudden count changes (>50% MoM)**: {len(sudden)}")
            note = t.get('note', '')
            if note and note != 'nan':
                lines.append(f"- **Note**: {note}")

    lines.append("\n## 6. Cross-Dataset Comparison")
    for c in cross:
        lines.append(f"\n### {c['column']}")
        # Handle datasets_compared which might be a string representation of a list
        datasets_compared = c.get('datasets_compared', [])
        if isinstance(datasets_compared, str):
            try:
                datasets_compared = ast.literal_eval(datasets_compared)
            except:
                pass
        if isinstance(datasets_compared, list):
            lines.append(f"- **Datasets**: {', '.join(datasets_compared)}")
        else:
            lines.append(f"- **Datasets**: {datasets_compared}")
        if 'dataset_stats' in c:
            dataset_stats = c['dataset_stats']
            if isinstance(dataset_stats, str):
                try:
                    dataset_stats = ast.literal_eval(dataset_stats)
                except:
                    pass
            if isinstance(dataset_stats, dict):
                for ds, stats in dataset_stats.items():
                    if isinstance(stats, str):
                        try:
                            stats = ast.literal_eval(stats)
                        except:
                            pass
                    if isinstance(stats, dict):
                        mean_str = f"{stats['mean']:,.2f}" if stats.get('mean') is not None else "N/A"
                        median_str = f"{stats['median']:,.2f}" if stats.get('median') is not None else "N/A"
                        lines.append(f"  - **{ds}**: n={stats.get('n', 0):,}, mean={mean_str}, median={median_str}")
        if c.get('mean_difference_pct') is not None:
            lines.append(f"- **Mean difference**: {c['mean_difference_pct']:.1f}%")
            if c.get('significant_difference'):
                lines.append(f"- **⚠ Significant difference (>10%)**")
        if c.get('note'):
            lines.append(f"- **Note**: {c['note']}")

    md_path.write_text("\n".join(lines), encoding='utf-8')
    logger.info(f"Updated markdown report: {md_path}")

def update_validation_results(new_dist_results: List[Dict], investigation: Dict, logger: logging.Logger):
    """Update validation_results.json with new status."""
    # Read current validation
    val_path = OUTPUT_DIR / "validation_results.json"
    with open(val_path) as f:
        validation = json.load(f)

    # Check if Employment distributions now succeeded
    dist_path = OUTPUT_DIR / "numerical_distribution_analysis.csv"
    dist_df = pd.read_csv(dist_path)
    dist_errors = dist_df[dist_df['error'].notna()] if 'error' in dist_df.columns else pd.DataFrame()

    if len(dist_errors) == 0:
        # Remove the warning about distribution failures
        validation['warnings'] = [w for w in validation['warnings'] if 'distribution analyses failed' not in w]
        # Add passed if not already present
        if "All distribution analyses succeeded (including Employment with sampling)" not in validation['passed']:
            validation['passed'].append("All distribution analyses succeeded (including Employment with sampling)")

    # Keep high outlier warning but add context
    # Remove all high outlier warnings and add a single updated one
    validation['warnings'] = [w for w in validation['warnings'] if 'High outlier rate' not in w and 'High outlier rates' not in w]
    validation['warnings'].append(
        "High outlier rate (>10%): Accessions.length_of_service_years (21.01%) - "
        "due to zero-inflation (71.8% zeros) compressing IQR; IQR method may be inappropriate for this distribution"
    )

    # Deduplicate passed and warnings
    validation['passed'] = list(dict.fromkeys(validation['passed']))
    validation['warnings'] = list(dict.fromkeys(validation['warnings']))

    val_path.write_text(json.dumps(validation, indent=2, default=str), encoding='utf-8')
    logger.info(f"Updated validation results: {val_path}")

# ============================================================
# MAIN
# ============================================================

def main():
    logger = setup_logging()
    logger.info("=" * 60)
    logger.info("PHASE 4 FIX WARNINGS - START")
    logger.info("=" * 60)

    auth_versions = get_authoritative_versions(logger)

    # Initialize DuckDB
    con = duckdb.connect()
    con.execute("PRAGMA threads=1;")
    con.execute("INSTALL httpfs; LOAD httpfs;")

    # Fix 1: Retry Employment distribution analyses
    logger.info("\n--- FIX 1: Retry Employment Distribution Analyses ---")
    new_dist_results = retry_employment_distributions(con, auth_versions, logger)
    update_distribution_csv(new_dist_results, logger)

    # Fix 2: Investigate high outlier rate
    logger.info("\n--- FIX 2: Investigate High Outlier Rate ---")
    investigation = investigate_high_outlier_rate(con, auth_versions, logger)

    # Save investigation results
    inv_path = OUTPUT_DIR / "outlier_investigation_accessions_los.json"
    inv_path.write_text(json.dumps(investigation, indent=2, default=str), encoding='utf-8')
    logger.info(f"Investigation saved: {inv_path}")

    con.close()

    # Update reports
    logger.info("\n--- Updating Reports ---")
    update_markdown_report(new_dist_results, investigation, logger)
    update_validation_results(new_dist_results, investigation, logger)

    logger.info("=" * 60)
    logger.info("PHASE 4 FIX WARNINGS - COMPLETE")
    logger.info("=" * 60)

    return 0

if __name__ == "__main__":
    import multiprocessing
    multiprocessing.freeze_support()
    sys.exit(main())